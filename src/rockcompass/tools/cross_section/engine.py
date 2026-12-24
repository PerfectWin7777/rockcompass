"""Computation of topographic profiles and geological cross-sections (no drawing here).

Internally, distances along the line and elevations share one unit (the elevation unit), so that slopes and
dips keep their true values. Boundaries are sampled on a grid of distances, one array per boundary and per
fault block; boundary ``k`` is the base of unit ``k`` (units counted from the oldest, 0).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np

from ...errors import SpecError
from .io import Raster, bearing, crossings, distance, grid_raster, inside, read_raster, read_vector, runs_along
from .schema import CrossSectionSpec

N_SAMPLES = 700
MAX_SLOPE = math.tan(math.radians(87))
UNIT_FIELDS = ("unit", "units", "code", "unit_code", "formation", "lithology", "name", "label", "symbol",
               "litho", "unite", "nom", "notation", "legend", "age")
POINT_DIRS = ("N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW")


def compass(az: float) -> str:
    return POINT_DIRS[int(((az % 360) + 11.25) // 22.5) % 16]


def nice(value: float, mode: str = "round") -> float:
    """A round number near ``value``: 1, 2, 2.5 or 5 times a power of ten."""
    if value <= 0:
        return 1.0
    mag = 10 ** math.floor(math.log10(value))
    steps = (1, 2, 2.5, 5, 10)
    if mode == "up":
        return next(k * mag for k in steps if k * mag >= value - 1e-12)
    if mode == "down":
        return max(k * mag for k in steps if k * mag <= value + 1e-12)
    return min((k * mag for k in steps), key=lambda v: abs(math.log(v / value)))


def nice_step(span: float, target: int = 6) -> float:
    return nice(span / target, "up") if span > 0 else 1.0


VE_STEPS = (1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100)


def _r(v: float, nd: int = 2) -> float:
    out = round(float(v), nd)
    return 0.0 if out == 0 else out


@dataclass
class Contact:
    x: float  # internal distance
    k: int  # boundary index: base of unit k
    slope: Optional[float]  # dz/dx in the section
    dip: Optional[float] = None
    apparent: Optional[float] = None
    label: Optional[str] = None
    source: str = "spec"
    z: float = 0.0
    side: Optional[str] = None  # side the contact dips toward in the section


@dataclass
class Fault:
    x: float
    kind: str
    dip: float
    apparent: float
    direction: int  # +1: dips toward the end of the line, -1 toward the start, 0 vertical
    throw: Optional[float]
    label: Optional[str] = None
    source: str = "spec"
    z0: float = 0.0
    delta: Optional[float] = None  # elevation of the right block minus the left block
    measured: Optional[float] = None

    def x_at(self, z):
        if self.direction == 0 or self.apparent >= 89.999:
            return np.full(np.shape(z), self.x) if np.ndim(z) else self.x
        return self.x + self.direction * (self.z0 - np.asarray(z, float)) / math.tan(math.radians(self.apparent))


@dataclass
class Section:
    spec: CrossSectionSpec
    warnings: List[str] = field(default_factory=list)
    missing: List[str] = field(default_factory=list)

    # ------------------------------------------------------------------
    def __post_init__(self) -> None:
        spec = self.spec
        self.zm = 0.3048 if spec.elevation_unit == "ft" else 1.0
        self.u2m = {"m": 1.0, "km": 1000.0}.get(spec.distance_unit, (spec.map_scale or 1) / 100.0)
        self.f = self.u2m / self.zm  # user distance -> internal
        self.names = [u.name for u in spec.units]
        layered = {c.base_of for c in spec.contacts}
        self.intrusive = {d.unit for d in spec.dykes} | {b.unit for b in spec.bodies}
        self.intrusive -= layered
        self.index = {n: i for i, n in enumerate(self.names)}
        self.n = len(self.names)
        self.azimuth = spec.azimuth
        self.geographic = False
        self.map_runs: List[Tuple[float, float, Optional[str]]] = []
        self.inputs: List[str] = []
        self.raster: Optional[Raster] = None
        self.line_length_m: Optional[float] = None
        self._line()
        self._topography()
        self._extent()
        self.contacts: List[Contact] = []
        self.faults: List[Fault] = []
        self.map_units: List[str] = []
        if spec.map is not None:
            self._read_map()
        self._spec_contacts()
        self._spec_faults()
        self.faults.sort(key=lambda fl: fl.x)
        self._dips()
        self.X = np.linspace(self.x0, self.x1, N_SAMPLES)
        self.T = self.topo(self.X)
        self.zmin = float(np.min(self.pz)) if self.px is not None else 0.0
        self.zmax = float(np.max(self.pz)) if self.px is not None else 0.0
        for fl in self.faults:
            fl.z0 = float(self.topo(fl.x))
        for c in self.contacts:
            c.z = float(self.topo(c.x))
        self.geology = bool(self.contacts) or (self.n == 1)
        self.depth_known = self.geology
        self.level = 1
        if self.geology:
            self.level = 3 if any(c.source == "map" for c in self.contacts) else 2
        self._boundaries()
        self._frame()
        self._missing()

    # -- inputs ---------------------------------------------------------
    def to_user(self, x: float) -> float:
        return x / self.f

    def _line(self) -> None:
        spec = self.spec
        if spec.line is None:
            return
        geo = spec.line.geographic
        if spec.dem is not None:
            if spec.dem.path:
                self.raster = read_raster(spec.dem.path)
            else:
                g = spec.dem.grid
                gg = bool(geo) if geo is not None else (abs(g.origin[0]) <= 360 and abs(g.origin[1]) <= 90
                                                         and g.cell < 0.1)
                self.raster = grid_raster(g.origin, g.cell, g.values, g.nodata if g.nodata is not None
                                          else spec.dem.nodata, gg)
            if spec.dem.nodata is not None:
                self.raster.nodata = spec.dem.nodata
            if geo is None:
                geo = self.raster.geographic
        if geo is None:
            s, e = spec.line.start, spec.line.end
            geo = all(abs(v) <= 180 for v in (s[0], e[0])) and all(abs(v) <= 90 for v in (s[1], e[1])) and \
                math.hypot(e[0] - s[0], e[1] - s[1]) < 5
        self.geographic = bool(geo)
        self.line_length_m = distance(spec.line.start, spec.line.end, self.geographic)
        if self.line_length_m <= 0:
            raise SpecError("the start and the end of the line are the same point")
        az = bearing(spec.line.start, spec.line.end, self.geographic)
        if self.azimuth is not None and abs(((self.azimuth - az + 180) % 360) - 180) > 2:
            self.warnings.append(f"'azimuth' {self.azimuth:g} differs from the azimuth of the line ({az:.0f}); "
                                 "the line wins")
        self.azimuth = az

    def _topography(self) -> None:
        spec = self.spec
        self.topo_known = True
        if spec.dem is not None:
            n = spec.dem.samples
            t = np.linspace(0, 1, n)
            (sx, sy), (ex, ey) = spec.line.start, spec.line.end
            xs, ys = sx + t * (ex - sx), sy + t * (ey - sy)
            zs = self.raster.sample(xs, ys)
            ok = ~np.isnan(zs)
            if ok.sum() < 2:
                raise SpecError("the line does not cross the DEM (or only no-data cells); check that the line and "
                                "the DEM use the same coordinates")
            if (~ok).any():
                self.warnings.append(f"{int((~ok).sum())} of {n} DEM samples were outside the grid or on no-data "
                                     "cells and were skipped")
            d = t * self.line_length_m / self.zm
            if spec.elevation_unit == "ft":
                pass
            self.px, self.pz = d[ok], zs[ok]
            self.plabels: List[Tuple[float, str]] = []
            self.inputs.append("dem")
            if spec.profile:
                self.warnings.append("both 'profile' and 'dem' are given; the DEM is used")
        elif spec.profile:
            self.px = np.array([p.x for p in spec.profile]) * self.f
            self.pz = np.array([p.z for p in spec.profile], float)
            self.plabels = [(p.x * self.f, p.label) for p in spec.profile if p.label]
            self.inputs.append("profile")
        else:
            self.topo_known = False
            self.px = self.pz = None
            self.plabels = []

    def _extent(self) -> None:
        spec = self.spec
        if self.px is not None:
            self.x0, self.x1 = float(self.px[0]), float(self.px[-1])
            return
        if self.line_length_m:
            self.x0, self.x1 = 0.0, self.line_length_m / self.zm
            return
        xs = [c.x for c in spec.contacts] + [fl.x for fl in spec.faults] + [d.x for d in spec.dykes] + \
             [p.x for p in spec.places] + [w.x for w in spec.wells]
        if spec.length:
            self.x0, self.x1 = 0.0, spec.length * self.f
        elif xs:
            span = max(xs) - min(min(xs), 0)
            self.x0, self.x1 = 0.0, (max(xs) + 0.15 * max(span, 1)) * self.f
        else:
            raise SpecError("nothing to draw: give a 'profile', a 'dem' with its 'line', or 'contacts' with "
                            "'units'")
        if self.x1 <= self.x0:
            raise SpecError("the section has no length")

    def topo(self, x):
        if self.px is None:
            return np.zeros(np.shape(x)) if np.ndim(x) else 0.0
        return np.interp(x, self.px, self.pz)

    # -- the map --------------------------------------------------------
    def _read_map(self) -> None:
        m = self.spec.map
        line = self.spec.line
        base = m.path
        feats = read_vector(m.path if m.path else m.features, m.layer, "polygon")
        polys = [f for f in feats if f.kind == "polygon"]
        if not polys:
            raise SpecError("the geological map has no polygons")
        fieldname = m.unit_field
        keys = list(polys[0].props.keys())
        if fieldname is None:
            lower = {k.lower(): k for k in keys}
            fieldname = next((lower[c] for c in UNIT_FIELDS if c in lower), None)
            if fieldname is None:
                raise SpecError(f"cannot tell which attribute names the units; give 'unit_field' (attributes: "
                                f"{', '.join(keys) or 'none'})")
        elif fieldname not in keys and not any(fieldname in f.props for f in polys):
            raise SpecError(f"the map has no attribute '{fieldname}' (attributes: {', '.join(keys)})")
        named = [(str(f.props.get(fieldname)) if f.props.get(fieldname) is not None else None, f.parts)
                 for f in polys]
        runs = runs_along(line.start, line.end, [(n, p) for n, p in named if n is not None])
        L = self.line_length_m / self.zm
        self.map_runs = [(t0 * L, t1 * L, v) for t0, t1, v in runs]
        self.inputs.append("map")
        seen = []
        for _, _, v in self.map_runs:
            if v is not None and v not in seen:
                seen.append(v)
        self.map_units = seen
        unknown = [v for v in seen if v not in self.index]
        if self.n and unknown:
            self.warnings.append(f"units of the map not listed in 'units': {', '.join(unknown)}; their contacts "
                                 "are skipped")
        # faults of the map
        map_faults: List[Fault] = []
        if m.faults is not None:
            ff = read_vector(m.faults, None, "line", base)
            lines = [(f, part) for f in ff if f.kind == "line" for part in f.parts]
            for f, part in lines:
                for t, p, d in crossings(line.start, line.end, [part]):
                    dip = _num(f.props.get(m.fault_dip_field))
                    ddir = _num(f.props.get(m.direction_field) or f.props.get("dip_direction") or
                                f.props.get("dipdir"))
                    kind = str(f.props.get(m.fault_kind_field) or "unknown").lower()
                    kind = {"normale": "normal", "inverse": "reverse", "chevauchement": "thrust"}.get(kind, kind)
                    if kind not in ("normal", "reverse", "thrust", "vertical", "unknown"):
                        kind = "unknown"
                    map_faults.append(self._make_fault(t * L, kind, dip if dip is not None else 90.0, ddir, None,
                                                       None, None, "map"))
                    if dip is None or (ddir is None and dip < 90):
                        self.missing.append(f"the dip and dip direction of the fault crossing the line at "
                                            f"{self._fmt(t * L)} (drawn vertical)")
        self.faults.extend(map_faults)
        # measurements
        meas = []
        if m.measurements is not None:
            pts = read_vector(m.measurements, None, "point", base)
            for f in pts:
                dip = _num(f.props.get(m.dip_field))
                dd = _num(f.props.get(m.direction_field))
                if dip is None or dd is None:
                    continue
                for p in f.parts:
                    meas.append((p, dip, dd))
        maxd = m.max_distance if m.max_distance else 0.25 * self.line_length_m * (1 if not self.geographic else 1)
        if not self.n:
            self.missing.append("the order of the units ('units', from the oldest) to build the section at depth")
            return
        sx, sy = line.start
        ex, ey = line.end
        for (a0, a1, va), (b0, b1, vb) in zip(self.map_runs, self.map_runs[1:]):
            if va not in self.index or vb not in self.index or va == vb:
                continue
            x = a1
            if any(abs(fl.x - x) < 0.01 * L for fl in self.faults) or \
                    any(abs(fl.x * self.f - x) < 0.01 * L for fl in self.spec.faults):
                continue
            ia, ib = self.index[va], self.index[vb]
            k = max(ia, ib)
            t = x / L
            pt = (sx + t * (ex - sx), sy + t * (ey - sy))
            best = None
            for p, dip, dd in meas:
                dist = distance(pt, p, self.geographic)
                if dist <= maxd and (best is None or dist < best[0]):
                    best = (dist, dip, dd)
            if best is None:
                self.contacts.append(Contact(x, k, None, None, None, None, "map"))
            else:
                self.contacts.append(Contact(x, k, self._slope(best[1], best[2], None), best[1], None, None, "map"))
        if any(c.slope is None for c in self.contacts if c.source == "map"):
            self.missing.append("dip measurements near the contacts of the map (layers were given the dip of the "
                                "nearest measured contact)")

    # -- dips -------------------------------------------------------------
    def _slope(self, dip: float, direction: Optional[float], toward: Optional[int]) -> float:
        if dip <= 0:
            return 0.0
        t = math.tan(math.radians(min(dip, 89.9)))
        if direction is not None:
            if self.azimuth is None:
                raise SpecError("a 'dip_direction' needs the orientation of the section: give 'azimuth' (or the "
                                "'line'), or give 'toward' instead")
            c = math.cos(math.radians(direction - self.azimuth))
            s = -t * c
        else:
            s = -(toward or 0) * t
        return max(-MAX_SLOPE, min(MAX_SLOPE, s))

    def _make_fault(self, x, kind, dip, direction, toward, throw, label, source) -> Fault:
        if dip >= 89.999:
            d, app = (toward or 0), 90.0
        elif direction is not None:
            if self.azimuth is None:
                raise SpecError("a fault 'dip_direction' needs the orientation of the section: give 'azimuth' "
                                "(or the 'line'), or 'toward'")
            c = math.cos(math.radians(direction - self.azimuth))
            app = math.degrees(math.atan(math.tan(math.radians(dip)) * abs(c)))
            d = 0 if abs(c) < 1e-6 else (1 if c > 0 else -1)
            if app >= 89.9:
                app, d = 90.0, (toward or 0)
        else:
            app, d = dip, (toward or 0)
        return Fault(x, kind, dip, app, d, throw, label, source)

    def _spec_contacts(self) -> None:
        for c in self.spec.contacts:
            k = self.index[c.base_of]
            s = self._slope(c.dip, c.dip_direction, c.toward)
            self.contacts.append(Contact(c.x * self.f, k, s, c.dip, None, c.label, "spec"))
        if self.spec.contacts:
            self.inputs.append("contacts")

    def _spec_faults(self) -> None:
        for fl in self.spec.faults:
            self.faults.append(self._make_fault(fl.x * self.f, fl.kind, fl.dip, fl.dip_direction, fl.toward,
                                                fl.throw, fl.label, "spec"))
            if fl.dip >= 89.999 and fl.throw and not fl.toward:
                self.warnings.append(f"vertical fault at {fl.x:g}: give 'toward' (the downthrown side) to use "
                                     "its throw")
        if self.spec.faults:
            self.inputs.append("faults")

    def _dips(self) -> None:
        known = [c for c in self.contacts if c.slope is not None]
        for c in self.contacts:
            if c.slope is None:
                if known:
                    near = min(known, key=lambda o: abs(o.x - c.x))
                    c.slope, c.dip = near.slope, near.dip
                else:
                    c.slope = 0.0
        for c in self.contacts:
            c.apparent = math.degrees(math.atan(abs(c.slope)))
            c.side = None if abs(c.slope) < 1e-9 else ("end" if c.slope < 0 else "start")
        xs = sorted((c.k, round(c.x, 6)) for c in self.contacts)
        if len(set(xs)) != len(xs):
            raise SpecError("the same boundary is given twice at the same distance")

    # -- boundaries ---------------------------------------------------------
    def block_of(self, x, z):
        x = np.asarray(x, float)
        b = np.zeros(np.broadcast(x, np.asarray(z)).shape, int)
        for fl in self.faults:
            b = b + (fl.x_at(z) <= x)
        return b

    def _curve(self, pts: List[Contact]) -> np.ndarray:
        X = self.X
        pts = sorted(pts, key=lambda c: c.x)
        if len(pts) == 1:
            c = pts[0]
            return c.z + c.slope * (X - c.x)
        out = np.empty_like(X)
        first, last = pts[0], pts[-1]
        left = X <= first.x
        out[left] = first.z + first.slope * (X[left] - first.x)
        right = X >= last.x
        out[right] = last.z + last.slope * (X[right] - last.x)
        for a, b in zip(pts, pts[1:]):
            m = (X > a.x) & (X < b.x)
            if not m.any():
                continue
            h = b.x - a.x
            if self.spec.style == "kink" and abs(a.slope - b.slope) > 1e-9:
                xk = (b.z - a.z + a.slope * a.x - b.slope * b.x) / (a.slope - b.slope)
                if a.x < xk < b.x:
                    xx = X[m]
                    out[m] = np.where(xx <= xk, a.z + a.slope * (xx - a.x), b.z + b.slope * (xx - b.x))
                    continue
                out[m] = a.z + (b.z - a.z) * (X[m] - a.x) / h
                continue
            t = (X[m] - a.x) / h
            h00 = 2 * t ** 3 - 3 * t ** 2 + 1
            h10 = t ** 3 - 2 * t ** 2 + t
            h01 = -2 * t ** 3 + 3 * t ** 2
            h11 = t ** 3 - t ** 2
            out[m] = h00 * a.z + h10 * h * a.slope + h01 * b.z + h11 * h * b.slope
        return out

    def _boundaries(self) -> None:
        nb = len(self.faults) + 1
        self.nblocks = nb
        n = self.n
        self.raw: List[List[Optional[np.ndarray]]] = [[None] * (n + 1) for _ in range(nb)]
        self.eff: List[List[np.ndarray]] = []
        self.unknown_blocks: List[int] = []
        if not self.geology:
            return
        surface_x = [fl.x for fl in self.faults]
        groups: Dict[Tuple[int, int], List[Contact]] = {}
        for c in self.contacts:
            b = sum(1 for sx in surface_x if sx <= c.x)
            groups.setdefault((b, c.k), []).append(c)
        own = set()
        for (b, k), pts in groups.items():
            self.raw[b][k] = self._curve(pts)
            own.add((b, k))
        # a boundary seen once follows the shape of the nearest folded boundary of its block (similar folds)
        for (b, k), pts in groups.items():
            if len(pts) != 1:
                continue
            c = pts[0]
            folded = [j for (bb, j), pp in groups.items() if bb == b and len(pp) >= 2]
            if not folded:
                continue
            j = min(folded, key=lambda j: abs(j - k))
            tmpl = self.raw[b][j]
            g = float(np.interp(c.x, self.X, np.gradient(tmpl, self.X)))
            if abs(math.degrees(math.atan(g)) - math.degrees(math.atan(c.slope))) <= 20:
                self.raw[b][k] = tmpl + (c.z - float(np.interp(c.x, self.X, tmpl)))
        # true thicknesses measured between two boundaries known from contacts
        self.thicknesses: Dict[int, List[float]] = {}
        for (b, k), pts in groups.items():
            below = k - 1
            if below < 1 or (b, below) not in own or self.spec.units[k].unconformity:
                continue
            for c in pts:
                gap = c.z - float(np.interp(c.x, self.X, self.raw[b][below]))
                g = float(np.interp(c.x, self.X, np.gradient(self.raw[b][below], self.X)))
                self.thicknesses.setdefault(below, []).append(gap * math.cos(math.atan(g)))
        for k, vals in self.thicknesses.items():
            given = self.spec.units[k].thickness
            mean = float(np.mean(vals))
            if mean <= 0:
                self.warnings.append(f"the contacts put the base of '{self.names[k + 1]}' below the base of "
                                     f"'{self.names[k]}': check their positions and dips")
            elif given and abs(mean - given) > 0.3 * given:
                self.warnings.append(f"the contacts give '{self.names[k]}' a thickness of about {mean:.0f}, "
                                     f"not {given:g} as given; the contacts are used")
        # throws measured from boundaries seen on both sides
        for i, fl in enumerate(self.faults):
            ds = []
            for k in range(1, n):
                if (i, k) in own and (i + 1, k) in own:
                    zl = float(np.interp(fl.x, self.X, self.raw[i][k]))
                    zr = float(np.interp(fl.x, self.X, self.raw[i + 1][k]))
                    ds.append(zr - zl)
            if ds:
                fl.measured = float(np.mean(ds))
            fl.delta = self._delta(fl)
        thick = [u.thickness for u in self.spec.units]
        for _ in range(4 * (n + nb) + 4):
            changed = False
            for i, fl in enumerate(self.faults):
                if fl.delta is None:
                    continue
                for k in range(1, n):
                    L, R = self.raw[i][k], self.raw[i + 1][k]
                    if L is not None and R is None:
                        self.raw[i + 1][k] = L + fl.delta
                        changed = True
                    elif R is not None and L is None:
                        self.raw[i][k] = R - fl.delta
                        changed = True
            if changed:
                continue
            for b in range(nb):
                for k in range(1, n):
                    if self.raw[b][k] is not None or self.names[k] in self.intrusive:
                        continue
                    above = self.raw[b][k + 1] if k + 1 < n else None
                    below = self.raw[b][k - 1] if k - 1 >= 1 else None
                    if above is not None and thick[k]:
                        g = np.gradient(above, self.X)
                        self.raw[b][k] = above - thick[k] * np.sqrt(1 + g ** 2)
                        changed = True
                    elif below is not None and thick[k - 1] and k - 1 >= 1:
                        g = np.gradient(below, self.X)
                        self.raw[b][k] = below + thick[k - 1] * np.sqrt(1 + g ** 2)
                        changed = True
            if not changed:
                break
        # effective boundaries: younger boundaries cut older ones
        inf = np.full(self.X.shape, np.inf)
        for b in range(nb):
            if n > 1 and all(self.raw[b][k] is None for k in range(1, n) if self.names[k] not in self.intrusive):
                self.unknown_blocks.append(b)
            eff = [None] * (n + 1)
            eff[n] = inf
            for k in range(n - 1, 0, -1):
                r = self.raw[b][k]
                eff[k] = np.minimum(r if r is not None else inf, eff[k + 1])
            eff[0] = np.full(self.X.shape, -np.inf)
            self.eff.append(eff)
        for b in range(nb):
            if b in self.unknown_blocks:
                continue
            for k in range(1, n):
                if self.raw[b][k] is None and n > 1 and self.names[k] not in self.intrusive:
                    self.warnings.append(f"the base of '{self.names[k]}' is unknown{self._in_block(b)}: give a "
                                         f"contact or the thickness of '{self.names[k]}' or '{self.names[k - 1]}'")
        for b in self.unknown_blocks:
            self.warnings.append(f"no boundary is known{self._in_block(b)}: give a contact there or the throw of "
                                 "the fault")
        self._check_crossings()

    def _in_block(self, b: int) -> str:
        if self.nblocks == 1:
            return ""
        lo = self.faults[b - 1].x if b > 0 else self.x0
        hi = self.faults[b].x if b < len(self.faults) else self.x1
        return f" between {self._fmt(lo)} and {self._fmt(hi)}"

    def _delta(self, fl: Fault) -> Optional[float]:
        sign = {"normal": -1, "vertical": -1, "reverse": 1, "thrust": 1}.get(fl.kind)
        if fl.throw is not None and sign is not None and fl.direction != 0:
            return sign * fl.throw * fl.direction  # the hanging wall is on the side the fault dips toward
        if fl.measured is not None:
            if sign is not None and fl.direction != 0 and fl.measured * sign * fl.direction < 0:
                self.warnings.append(f"fault at {self._fmt(fl.x)} is '{fl.kind}', but the contacts show the "
                                     f"hanging wall {'raised' if sign < 0 else 'lowered'}")
            return fl.measured
        return None

    def _check_crossings(self) -> None:
        under = self.X
        for b, eff in enumerate(self.eff):
            if b in self.unknown_blocks:
                continue
            for k in range(1, self.n - 1):
                r0, r1 = self.raw[b][k], self.raw[b][k + 1]
                if self.names[k] in self.intrusive or self.names[k + 1] in self.intrusive:
                    continue
                if r0 is None or r1 is None or self.spec.units[k + 1].unconformity:
                    continue
                bad = (r0 > r1 + 1e-6) & (r1 < eff[k + 2]) & (r1 < self.T)
                bad &= self.block_of(under, np.minimum(r1, self.T)) == b
                if bad.any():
                    x = float(under[np.argmax(bad)])
                    self.warnings.append(f"the base of '{self.names[k]}' rises above the base of "
                                         f"'{self.names[k + 1]}' near {self._fmt(x)}: check the dips, or mark "
                                         f"'{self.names[k + 1]}' as an unconformity")

    # -- frame ----------------------------------------------------------------
    def _frame(self) -> None:
        spec = self.spec
        L = self.x1 - self.x0
        relief = max(self.zmax - self.zmin, 1e-9)
        if spec.bottom is not None:
            bottom = spec.bottom
        else:
            if self.geology or self.spec.wells:
                depth = max(0.2 * L, 1.2 * relief) if self.topo_known else 0.3 * L
                lows = [float(np.min(r)) for row in self.raw for r in row[1:] if r is not None]
                if lows:
                    deepest = max(min(lows), self.zmin - 0.4 * L)
                    depth = max(0.6 * relief, 0.06 * L, self.zmin - deepest + 0.15 * max(self.zmax - deepest, 1))
                    depth = min(depth, max(0.2 * L, 1.2 * relief))
                deepest = [self.topo(w.x * self.f) - (w.depth or 0) for w in spec.wells]
                pts = [p[1] for b in spec.bodies for p in b.points]
                lo = min([self.zmin - depth] + [d - 0.05 * relief for d in deepest] + pts)
            else:
                lo = self.zmin - (0.15 * relief if self.topo_known else 0.1 * L)
            step = nice_step(self.zmax - lo, 6)
            bottom = math.floor(lo / step) * step
        if bottom >= self.zmin:
            raise SpecError(f"'bottom' ({bottom:g}) must be below the lowest point of the topography "
                            f"({self.zmin:g})")
        step = nice_step(self.zmax - bottom, 6)
        top = math.ceil((self.zmax + 0.04 * (self.zmax - bottom)) / step) * step
        if top - self.zmax < 0.02 * (top - bottom):
            top += step
        self.bottom, self.top, self.zstep = bottom, top, step
        W = spec.width
        if spec.distance_unit == "map_cm" and "width" not in spec.model_fields_set:
            W = min(30.0, max(6.0, self.to_user(L)))  # drawn at the scale of the map
        elif "width" not in spec.model_fields_set:
            cm = L * self.zm * 100
            fits = [cm / (k * 10 ** e) for e in range(0, 9) for k in (1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6, 7.5, 8)
                    if 11.5 <= cm / (k * 10 ** e) <= W + 1e-9]
            if fits:
                W = max(fits)  # a round horizontal scale
        natural = (top - bottom) / L * W
        if spec.height is not None:
            ve = spec.height / natural
        elif spec.vertical_exaggeration is not None:
            ve = spec.vertical_exaggeration
        else:
            target = 4.5 if self.geology else 5.0
            ve = 1.0
            if natural < target * 0.6 or (not self.geology and natural < target):
                raw = target / natural
                ve = max([v for v in VE_STEPS if v <= raw] or [1])
            if natural * ve > 16:
                ve = max(natural and 16 / natural, 0.05)
            # a round vertical scale: 1:5 000 rather than 1:7 812
            hscale = L * self.zm * 100 / W
            vs = hscale / ve
            nice_vs = min((k * 10 ** e for e in range(0, 9) for k in (1, 2, 2.5, 5)
                           if 0.75 * vs <= k * 10 ** e <= 1.34 * vs), key=lambda v: abs(math.log(v / vs)),
                          default=None)
            h_nice = any(abs(hscale - k * 10 ** e) < 1e-6 * hscale for e in range(0, 9)
                         for k in (1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6, 7.5, 8))
            if nice_vs and ve > 1 and h_nice and abs(round(hscale / nice_vs, 2) - hscale / nice_vs) < 1e-9:
                ve = max(1.0, hscale / nice_vs)
        height = natural * ve
        if height > 24:
            raise SpecError(f"the section would be {height:.0f} cm high; lower 'vertical_exaggeration', raise "
                            "'bottom' or give 'height'")
        if height < 1.2:
            raise SpecError("the section would be too flat to read; give a larger 'vertical_exaggeration' or "
                            "'height'")
        self.sx = W / L
        self.sy = height / (top - bottom)
        # the names of the faults, the dips and the rocks of a statement are written above the ground: the frame leaves them their room (cm)
        written = [fl.z0 + 0.62 / self.sy for fl in self.faults if fl.z0 is not None] + [
            c.z + 0.36 / self.sy for c in self.contacts if c.z is not None and c.dip is not None] + (
            [self.zmax + 0.62 / self.sy] if spec.statement and self.contacts else [])            # the rocks named on the ground
        if spec.height is None and written and max(written) > top:
            top = self.top = max(written)
            height = self.sy * (top - bottom)
        self.ve, self.height, self.W, self.L = ve, height, W, L
        self.hscale = L * self.zm * 100 / W  # 1 : hscale
        self.vscale = (top - bottom) * self.zm * 100 / height
        if self.geology and ve > 1.05:
            self.warnings.append(f"the vertical scale is exaggerated {ve:g} times: dips look steeper than they are")

    def XY(self, x, z) -> Tuple[float, float]:
        return (x - self.x0) * self.sx, (z - self.bottom) * self.sy

    # -- what is missing ----------------------------------------------------------
    def _missing(self) -> None:
        miss = self.missing
        if not self.topo_known:
            miss.insert(0, "the topography: a 'profile' of points, or a 'dem' with the 'line' (a flat surface is "
                           "drawn)")
        if not self.geology:
            if self.map_runs and self.n:
                pass
            elif self.n > 1 or self.spec.map is None:
                miss.append("the contacts crossed by the line with their dips ('units' and 'contacts'), or a "
                            "geological map ('map') with dip measurements, to draw the geological section")
        elif self.level == 2 and self.spec.line is None:
            miss.append("the line on a vector geological map ('line' and 'map'), to find the contacts "
                        "automatically")
        for fl in self.faults:
            if fl.delta is None:
                miss.append(f"the throw of the fault at {self._fmt(fl.x)}, or a boundary seen on both sides")

    # -- helpers ---------------------------------------------------------------------
    def _fmt(self, x: float) -> str:
        return f"{_num_str(self.to_user(x))} {self.unit_label()}"

    def unit_label(self) -> str:
        return {"m": "m", "km": "km"}.get(self.spec.distance_unit, "cm on the map")

    def unit_interval(self, b: int, k: int, x_index) -> Tuple[np.ndarray, np.ndarray]:
        eff = self.eff[b]
        lo = eff[k][x_index] if k > 0 else np.full(np.shape(x_index), self.bottom)
        hi = eff[k + 1][x_index]
        return np.maximum(lo, self.bottom), np.minimum(hi, self.T[x_index])

    def unit_at(self, x: float, z: float) -> Optional[int]:
        """Unit at a point of the section, or None outside the geology."""
        if not self.geology:
            return None
        b = int(self.block_of(x, z))
        if b in self.unknown_blocks:
            return None
        for k in range(self.n - 1, 0, -1):
            e = self.eff[b][k]
            lo = float(np.interp(x, self.X, e)) if np.isfinite(e).all() else (
                -np.inf if np.isneginf(e).all() else float(np.interp(x, self.X, np.where(np.isfinite(e), e, 1e300))))
            if z >= lo:
                return k
        return 0

    def surface_runs(self) -> List[Tuple[float, float, Optional[str]]]:
        """Outcrops along the surface: (from, to, unit), internal distances."""
        if self.map_runs and (not self.geology or self.level == 3):
            return [(max(a, self.x0), min(b, self.x1), v) for a, b, v in self.map_runs if b > self.x0 and a < self.x1]
        if not self.geology:
            return []
        eps = 1e-6 * max(self.zmax - self.bottom, 1)
        runs: List[Tuple[float, float, Optional[str]]] = []
        for i, x in enumerate(self.X):
            k = self.unit_at(float(x), float(self.T[i]) - eps)
            name = self.names[k] if k is not None else None
            if runs and runs[-1][2] == name:
                runs[-1] = (runs[-1][0], float(x), name)
            else:
                start = float(x) if not runs else runs[-1][1]
                runs.append((start, float(x), name))
        return runs

    def well_tops(self, x: float, depth: Optional[float]) -> List[Dict[str, Any]]:
        collar = float(self.topo(x))
        floor = collar - depth if depth else self.bottom
        hits: List[Tuple[float, str, Optional[int]]] = []
        if self.geology:
            for b, eff in enumerate(self.eff):
                if b in self.unknown_blocks:
                    continue
                for k in range(1, self.n):
                    if self.raw[b][k] is None:
                        continue
                    z = float(np.interp(x, self.X, eff[k]))
                    if not (floor <= z < collar) or int(self.block_of(x, z)) != b:
                        continue
                    above = self.unit_at(x, z + 1e-6)
                    below = self.unit_at(x, z - 1e-6)
                    if above == below:
                        continue
                    hits.append((z, "contact", (above, below)))
        for fl in self.faults:
            if fl.direction == 0 or fl.apparent >= 89.999:
                continue
            z = fl.z0 - (x - fl.x) * fl.direction * math.tan(math.radians(fl.apparent))
            if floor <= z < collar:
                hits.append((z, "fault", None))
        for body in self.spec.bodies:
            pts = [(px * self.f, pz) for px, pz in body.points]
            k = self.index[body.unit]
            for (x0, z0), (x1, z1) in zip(pts, pts[1:] + pts[:1]):
                if (x0 <= x < x1) or (x1 <= x < x0):
                    z = z0 + (x - x0) * (z1 - z0) / (x1 - x0)
                    if floor <= z < collar:
                        hits.append((z, "body", k))
        hits_body = sorted(z for z, kind, _ in hits if kind == "body")
        hits.sort(key=lambda h: -h[0])
        out = []
        seen = set()
        for z, kind, k in hits:
            key = (round(z, 3), kind)
            if key in seen:
                continue
            seen.add(key)
            item = {"depth": _r(collar - z, 1), "elevation": _r(z, 1)}
            if kind == "fault":
                item["fault"] = True
            elif kind == "body":
                inside_after = sum(1 for zb in hits_body if zb >= z) % 2 == 1  # entering when going down
                item["top_of" if inside_after else "base_of"] = self.names[k]
            else:
                up, down = k
                item["top_of"] = self.names[down] if down is not None else None
                if up is not None:
                    item["base_of"] = self.names[up]
            out.append(item)
        return out


def _num(v: Any) -> Optional[float]:
    if v is None or v == "":
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        try:
            from ..stereonet.schema import parse_azimuth
            return parse_azimuth(v)
        except (ValueError, ImportError):
            return None


def _num_str(v: float) -> str:
    if abs(v - round(v)) < 1e-6:
        return str(int(round(v)))
    return f"{v:.2f}".rstrip("0").rstrip(".")


# ----------------------------------------------------------------------------
# facts
# ----------------------------------------------------------------------------

def facts(spec: CrossSectionSpec) -> Dict[str, Any]:
    s = Section(spec)
    unit = s.unit_label()
    zu = spec.elevation_unit
    out: Dict[str, Any] = {"level": s.level,
                           "level_name": {1: "topographic profile", 2: "geological cross-section",
                                          3: "geological cross-section from a map"}[s.level],
                           "inputs": s.inputs or ["contacts"] if s.geology else s.inputs,
                           "missing": s.missing}
    L_user = s.to_user(s.L)
    out["length"] = _r(L_user, 3)
    out["distance_unit"] = unit
    out["length_m"] = _r(s.L * s.zm, 1)
    if s.azimuth is not None:
        out["azimuth"] = _r(s.azimuth, 1)
        out["direction"] = f"{compass(s.azimuth + 180)} to {compass(s.azimuth)}"
    if s.topo_known:
        px, pz = s.px, s.pz
        dx = np.diff(px)
        dz = np.diff(pz)
        true_len = float(np.sum(np.hypot(dx, dz)))
        slopes = dz / dx
        i_max = int(np.argmax(np.abs(slopes)))
        out["topography"] = {
            "points": int(len(px)),
            "min_elevation": _r(s.zmin, 1), "min_at": _r(s.to_user(float(px[int(np.argmin(pz))])), 3),
            "max_elevation": _r(s.zmax, 1), "max_at": _r(s.to_user(float(px[int(np.argmax(pz))])), 3),
            "relief": _r(s.zmax - s.zmin, 1), "elevation_unit": zu,
            "start_elevation": _r(float(pz[0]), 1), "end_elevation": _r(float(pz[-1]), 1),
            "true_length": _r(s.to_user(true_len), 3),
            "mean_slope_percent": _r(100 * float(np.sum(np.abs(dz))) / float(np.sum(dx)), 1),
            "overall_gradient_percent": _r(100 * float(pz[-1] - pz[0]) / float(px[-1] - px[0]), 2),
            "steepest_slope_percent": _r(100 * abs(float(slopes[i_max])), 1),
            "steepest_slope_degrees": _r(math.degrees(math.atan(abs(float(slopes[i_max])))), 1),
            "steepest_between": [_r(s.to_user(float(px[i_max])), 3), _r(s.to_user(float(px[i_max + 1])), 3)],
            "total_climb": _r(float(np.sum(dz[dz > 0])), 1),
            "total_descent": _r(float(-np.sum(dz[dz < 0])), 1),
        }
        if "profile" in s.inputs and len(px) <= 60:
            out["topography"]["segments"] = [
                {"from": _r(s.to_user(float(a)), 3), "to": _r(s.to_user(float(b)), 3),
                 "slope_percent": _r(100 * float(z1 - z0) / float(b - a), 1)}
                for a, b, z0, z1 in zip(px, px[1:], pz, pz[1:])]
    out["vertical_exaggeration"] = _r(s.ve, 2)
    out["horizontal_scale"] = f"1:{int(round(s.hscale)):,}".replace(",", " ")
    out["vertical_scale"] = f"1:{int(round(s.vscale)):,}".replace(",", " ")
    out["bottom"] = _r(s.bottom, 1)
    runs = s.surface_runs()
    if runs:
        out["outcrops"] = [{"unit": v, "from": _r(s.to_user(a), 3), "to": _r(s.to_user(b), 3),
                            "width": _r(s.to_user(b - a), 3)} for a, b, v in runs if v is not None and b > a]
    if s.contacts:
        out["contacts"] = [{"at": _r(s.to_user(c.x), 3), "base_of": s.names[c.k], "elevation": _r(c.z, 1),
                            "dip": _r(c.dip, 1) if c.dip is not None else None,
                            "apparent_dip": _r(c.apparent, 1),
                            "dips_toward": {"end": spec.end_label, "start": spec.start_label}.get(c.side or "",
                                                                                               "horizontal"),
                            "source": c.source}
                           for c in sorted(s.contacts, key=lambda c: c.x)]
    if s.faults:
        fl_out = []
        for fl in s.faults:
            item: Dict[str, Any] = {"at": _r(s.to_user(fl.x), 3), "kind": fl.kind, "dip": _r(fl.dip, 1),
                                    "apparent_dip": _r(fl.apparent, 1)}
            if fl.direction:
                item["dips_toward"] = spec.end_label if fl.direction > 0 else spec.start_label
                item["hanging_wall"] = "end side" if fl.direction > 0 else "start side"
            if fl.delta is not None:
                item["throw"] = _r(abs(fl.delta), 1)
                item["downthrown_side"] = "end side" if fl.delta < 0 else ("start side" if fl.delta > 0 else "none")
                if fl.direction and fl.kind == "unknown":
                    hw_down = (fl.delta < 0) == (fl.direction > 0)
                    item["movement"] = "normal" if hw_down else "reverse"
            fl_out.append(item)
        out["faults"] = fl_out
    if spec.wells:
        out["wells"] = [{"label": w.label, "at": w.x, "collar_elevation": _r(float(s.topo(w.x * s.f)), 1),
                         "tops": s.well_tops(w.x * s.f, w.depth)} for w in spec.wells]
    if s.geology and s.n:
        present = []
        for k in range(s.n):
            for b in range(s.nblocks):
                if b in s.unknown_blocks:
                    continue
                lo, hi = s.unit_interval(b, k, slice(None))
                if np.any(hi - lo > 1e-6):
                    present.append(s.names[k])
                    break
        if getattr(s, "thicknesses", None):
            out["thicknesses"] = [{"unit": s.names[k], "measured": _r(float(np.mean(v)), 1),
                                   "given": spec.units[k].thickness, "from_contacts": len(v)}
                                  for k, v in sorted(s.thicknesses.items()) if np.mean(v) > 0]
        out["units_in_section"] = present
        absent = [n for n in s.names if n not in present]
        if absent:
            out["units_not_in_section"] = absent
        unc = [u.name for u in spec.units if u.unconformity]
        if unc:
            out["unconformities"] = [f"base of {n}" for n in unc]
    if s.warnings:
        out["warnings"] = s.warnings
    return out
