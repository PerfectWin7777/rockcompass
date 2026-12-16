"""Solid model of a machined part, its orthographic views with hidden edges, its volume; no drawing here.

The part is a solid built from boxes, vertical cylinders and a solid of
revolution about x (constructive solid geometry: what is added, less what is
cut). Every edge such a solid can have lies on a candidate curve: lines along
the axes through the levels of the features, circles of the cylinders,
intersections of the cylinders with the planes of the features, and the
silhouette lines of the cylinders for each view. Each candidate is sampled and
every sample is classified: is it on an edge of the solid (the solid around it
is not a flat face), and is it seen (a ray towards the viewer meets no
material)? Runs of samples are refined by bisection and projected; hidden runs
that fall on visible lines are dropped. Everything is computed in Python with
numpy, exactly from the parameters.
"""

import math
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np

from .schema import DENSITY, MechanicalDrawingSpec

EXT = 1.0          # cutting tools overshoot the part by this much (mm)
OVERLAP = 1e-3     # a boss sinks this much into the part it stands on (a clean union)

# direction towards the viewer, and the horizontal axis of the sheet, for each view
VIEW_DIRECTIONS = {
    "front": ((0.0, -1.0, 0.0), (1.0, 0.0, 0.0)),
    "top": ((0.0, 0.0, 1.0), (1.0, 0.0, 0.0)),
    "left": ((-1.0, 0.0, 0.0), (0.0, -1.0, 0.0)),
    "right": ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0)),
    "bottom": ((0.0, 0.0, -1.0), (1.0, 0.0, 0.0)),
    "iso": ((1.0, -1.0, 1.0), (1.0, 1.0, 0.0)),
}


def view_axes(view: str) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(towards the viewer, sheet x, sheet y) as unit vectors."""
    d, u = (np.array(a, float) for a in VIEW_DIRECTIONS[view])
    d /= np.linalg.norm(d)
    u /= np.linalg.norm(u)
    return d, u, np.cross(d, u)


def project(view: str, P: np.ndarray) -> np.ndarray:
    """Sheet coordinates (mm) of model points in a view."""
    _, u, v = view_axes(view)
    return np.stack([P @ u, P @ v], axis=-1)


# ---------------------------------------------------------------------- primitives
class Box:
    def __init__(self, lo, hi):
        self.lo, self.hi = np.array(lo, float), np.array(hi, float)

    def contains(self, P: np.ndarray, tol: float) -> np.ndarray:
        return np.all((P > self.lo + tol) & (P < self.hi - tol), axis=1)

    def crossings(self, O: np.ndarray, d: np.ndarray) -> List[np.ndarray]:
        out = []
        for i in range(3):
            if abs(d[i]) > 1e-12:
                out += [(self.lo[i] - O[:, i]) / d[i], (self.hi[i] - O[:, i]) / d[i]]
        return out


class ZCylinder:
    """Cylinder of vertical axis through (cx, cy), from z0 to z1."""

    def __init__(self, cx, cy, r, z0, z1):
        self.cx, self.cy, self.r, self.z0, self.z1 = float(cx), float(cy), float(r), float(z0), float(z1)

    def contains(self, P: np.ndarray, tol: float) -> np.ndarray:
        rr = max(self.r - tol, 0.0)
        return (((P[:, 0] - self.cx) ** 2 + (P[:, 1] - self.cy) ** 2 < rr * rr)
                & (P[:, 2] > self.z0 + tol) & (P[:, 2] < self.z1 - tol))

    def crossings(self, O: np.ndarray, d: np.ndarray) -> List[np.ndarray]:
        out = []
        a = d[0] ** 2 + d[1] ** 2
        if a > 1e-12:
            ox, oy = O[:, 0] - self.cx, O[:, 1] - self.cy
            b = 2 * (ox * d[0] + oy * d[1])
            c = ox * ox + oy * oy - self.r ** 2
            disc = b * b - 4 * a * c
            sq = np.sqrt(np.where(disc >= 0, disc, np.nan))
            out += [(-b - sq) / (2 * a), (-b + sq) / (2 * a)]
        if abs(d[2]) > 1e-12:
            out += [(self.z0 - O[:, 2]) / d[2], (self.z1 - O[:, 2]) / d[2]]
        return out


class Revolution:
    """Solid of revolution about the line y = z = rm, from a profile of (x, radius) points, x non-decreasing."""

    def __init__(self, rm: float, profile: Sequence[Tuple[float, float]]):
        self.rm = float(rm)
        self.xs = np.array([p[0] for p in profile], float)
        self.rs = np.array([p[1] for p in profile], float)
        self.x0, self.x1 = float(self.xs[0]), float(self.xs[-1])

    def radius(self, x: np.ndarray) -> np.ndarray:
        return np.interp(x, self.xs, self.rs)

    def contains(self, P: np.ndarray, tol: float) -> np.ndarray:
        rho = np.hypot(P[:, 1] - self.rm, P[:, 2] - self.rm)
        return (P[:, 0] > self.x0 + tol) & (P[:, 0] < self.x1 - tol) & (rho < self.radius(P[:, 0]) - tol)

    def crossings(self, O: np.ndarray, d: np.ndarray) -> List[np.ndarray]:
        out = []
        oy, oz = O[:, 1] - self.rm, O[:, 2] - self.rm
        q2 = d[1] ** 2 + d[2] ** 2
        q1 = 2 * (oy * d[1] + oz * d[2])
        q0 = oy * oy + oz * oz
        for xa, xb, ra, rb in zip(self.xs, self.xs[1:], self.rs, self.rs[1:]):
            if xb - xa < 1e-9:
                continue
            m = (rb - ra) / (xb - xa)
            k = m * d[0]
            r0 = ra + m * (O[:, 0] - xa)
            A = q2 - k * k
            B = q1 - 2 * r0 * k
            C = q0 - r0 * r0
            if abs(A) > 1e-12:
                disc = B * B - 4 * A * C
                sq = np.sqrt(np.where(disc >= 0, disc, np.nan))
                out += [(-B - sq) / (2 * A), (-B + sq) / (2 * A)]
            elif np.any(np.abs(B) > 1e-12):
                with np.errstate(divide="ignore", invalid="ignore"):
                    out.append(np.where(np.abs(B) > 1e-12, -C / B, np.nan))
        if abs(d[0]) > 1e-12:
            out += [(x - O[:, 0]) / d[0] for x in np.unique(self.xs)]
        return out


class HalfSpaceY:
    """The half-space y > c: what is kept behind the cutting plane of a section."""

    def __init__(self, c: float):
        self.c = float(c)

    def contains(self, P: np.ndarray, tol: float) -> np.ndarray:
        return P[:, 1] > self.c + tol

    def crossings(self, O: np.ndarray, d: np.ndarray) -> List[np.ndarray]:
        return [(self.c - O[:, 1]) / d[1]] if abs(d[1]) > 1e-12 else []


@dataclass
class Solid:
    adds: list
    cuts: list
    keeps: list = field(default_factory=list)
    size: float = 100.0

    def inside(self, P: np.ndarray, tol: float = 0.0) -> np.ndarray:
        """Points strictly inside the solid shrunk by ``tol``."""
        a = np.zeros(len(P), bool)
        for p in self.adds:
            a |= p.contains(P, tol)
        for p in self.cuts:
            a &= ~p.contains(P, -tol)
        for p in self.keeps:
            a &= p.contains(P, tol)
        return a

    def ray_material(self, O: np.ndarray, d: np.ndarray, start: float, tol: float,
                     lengths: bool = False) -> np.ndarray:
        """Along each ray O + s d, s > start: whether it meets material (or the length of material met)."""
        out = np.zeros(len(O), float if lengths else bool)
        prims = self.adds + self.cuts + self.keeps
        far = 4 * self.size + 10
        for i in range(0, len(O), 2000):
            Oc = O[i:i + 2000]
            cols = [t for p in prims for t in p.crossings(Oc, d)]
            T = np.stack(cols + [np.full(len(Oc), start), np.full(len(Oc), far)], axis=1)
            T = np.where((T >= start) & (T <= far), T, np.nan)
            T = np.sort(T, axis=1)
            mid = (T[:, :-1] + T[:, 1:]) / 2
            gap = T[:, 1:] - T[:, :-1]
            ok = np.isfinite(mid) & (gap > 1e-9 * self.size)
            rows, cols_ = np.nonzero(ok)
            Q = Oc[rows] + mid[rows, cols_][:, None] * d
            hit = self.inside(Q, tol)
            if lengths:
                acc = np.zeros(len(Oc))
                np.add.at(acc, rows[hit], gap[rows[hit], cols_[hit]])
                out[i:i + 2000] = acc
            else:
                acc = np.zeros(len(Oc), bool)
                acc[rows[hit]] = True
                out[i:i + 2000] = acc
        return out


# ---------------------------------------------------------------------- candidate curves
class Curve:
    """A line or a circle, evaluated at parameters t in [0, 1]. ``silhouette``: a line on a smooth surface,
    kept wherever it lies on the surface (it is an outline, not a crease)."""

    def __init__(self, kind: str, a, b=None, r: float = 0.0, axis: int = 2, silhouette: bool = False):
        self.kind, self.silhouette = kind, silhouette
        self.a = np.array(a, float)
        self.b = None if b is None else np.array(b, float)
        self.r, self.axis = float(r), axis

    def length(self) -> float:
        return float(np.linalg.norm(self.b - self.a)) if self.kind == "line" else 2 * math.pi * self.r

    def at(self, t: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        t = np.asarray(t, float)
        if self.kind == "line":
            d = self.b - self.a
            return self.a + t[:, None] * d, np.repeat(d[None, :], len(t), axis=0)
        th = 2 * math.pi * t
        c, s = np.cos(th), np.sin(th)
        P = np.repeat(self.a[None, :], len(t), axis=0)
        T = np.zeros_like(P)
        i, j = (0, 1) if self.axis == 2 else (1, 2)
        P[:, i] += self.r * c
        P[:, j] += self.r * s
        T[:, i], T[:, j] = -s, c
        return P, T


@dataclass
class Model:
    solid: Solid
    curves: List[Curve]
    cylinders: List[ZCylinder]
    revolution: Optional[Revolution]
    levels: Tuple[List[float], List[float], List[float]]
    bounds: Tuple[np.ndarray, np.ndarray]


def _unique(values, tol=1e-6) -> List[float]:
    out: List[float] = []
    for v in sorted(values):
        if not out or v - out[-1] > tol:
            out.append(float(v))
    return out


def shaft_profile(spec: MechanicalDrawingSpec) -> List[Tuple[float, float]]:
    """(x, radius) outline of a shaft with its steps, end chamfers and grooves."""
    b = spec.base
    ch = b.chamfer
    grooves = sorted((f for f in spec.features if f.type == "groove"), key=lambda g: g.x)
    pts: List[Tuple[float, float]] = []
    x = 0.0
    n = len(b.segments)
    for i, s in enumerate(b.segments):
        r = s.diameter / 2
        end = x + s.length
        if i == 0 and ch:
            pts += [(x, r - ch), (x + ch, r)]
        else:
            pts.append((x, r))
        for g in grooves:
            ga, gb = g.x - g.width / 2, g.x + g.width / 2
            if x - 1e-9 <= ga and gb <= end + 1e-9:
                pts += [(ga, r), (ga, r - g.depth), (gb, r - g.depth), (gb, r)]
        if i == n - 1 and ch:
            pts += [(end - ch, r), (end, r - ch)]
        else:
            pts.append((end, r))
        x = end
    return pts


def build(spec: MechanicalDrawingSpec) -> Model:
    b = spec.base
    L, W, H = b.extent
    adds: list = []
    cuts: list = []
    cyl: List[ZCylinder] = []
    X, Y, Z = [0.0, L], [0.0, W], [0.0, H]
    rev = None
    if b.type == "shaft":
        rm = W / 2
        profile = shaft_profile(spec)
        rev = Revolution(rm, profile)
        adds.append(rev)
        X += [p[0] for p in profile]
        Y, Z = [], []
        for f in spec.features:
            if f.type == "keyway":
                seg = spec.segment_at(f.x)
                top = rm + seg.diameter / 2
                cuts.append(Box((f.x - f.length / 2, rm - f.width / 2, top - f.depth),
                                (f.x + f.length / 2, rm + f.width / 2, W + EXT)))
                X += [f.x - f.length / 2, f.x + f.length / 2]
                Y += [rm - f.width / 2, rm + f.width / 2]
                Z.append(top - f.depth)
        lo, hi = np.array([0.0, 0.0, 0.0]), np.array([L, W, W])
    else:
        top = H
        if b.type == "block":
            adds.append(Box((0, 0, 0), (L, W, H)))
            center = (L / 2, W / 2)
        else:
            R = L / 2
            base = ZCylinder(R, R, R, 0, H)
            adds.append(base)
            cyl.append(base)
            center = (R, R)
            X, Y = [], []
        zmax = H

        def drill(x, y, d, depth, f=None):
            z0 = top - depth if depth else -EXT
            c = ZCylinder(x, y, d / 2, z0, top + EXT)
            cuts.append(c)
            cyl.append(c)
            Z.append(max(z0, 0.0))
            if f is not None and f.counterbore_diameter:
                cb = ZCylinder(x, y, f.counterbore_diameter / 2, top - f.counterbore_depth, top + EXT)
                cuts.append(cb)
                cyl.append(cb)
                Z.append(top - f.counterbore_depth)

        for f in spec.features:
            if f.type == "hole":
                drill(f.x, f.y, f.diameter, f.depth, f)
            elif f.type == "counterbore":
                drill(f.x, f.y, f.diameter, f.depth)
            elif f.type == "bore":
                drill(center[0], center[1], f.diameter, None)
            elif f.type == "hole_circle":
                for k in range(f.count):
                    a = math.radians(f.start_angle + 360 * k / f.count)
                    drill(center[0] + f.pitch_diameter / 2 * math.cos(a),
                          center[1] + f.pitch_diameter / 2 * math.sin(a), f.diameter, None, f)
            elif f.type == "pocket":
                x0, x1, y0, y1 = f.x - f.length / 2, f.x + f.length / 2, f.y - f.width / 2, f.y + f.width / 2
                cuts.append(Box((x0, y0, top - f.depth), (x1, y1, top + EXT)))
                X += [x0, x1]
                Y += [y0, y1]
                Z.append(top - f.depth)
            elif f.type == "slot":
                x0, x1 = f.x - f.width / 2, f.x + f.width / 2
                cuts.append(Box((x0, -EXT, top - f.depth), (x1, W + EXT, top + EXT)))
                X += [x0, x1]
                Z.append(top - f.depth)
            elif f.type == "boss":
                x0, x1, y0, y1 = f.x - f.length / 2, f.x + f.length / 2, f.y - f.width / 2, f.y + f.width / 2
                adds.append(Box((x0, y0, top - OVERLAP), (x1, y1, top + f.height)))
                X += [x0, x1]
                Y += [y0, y1]
                Z.append(top + f.height)
                zmax = max(zmax, top + f.height)
        lo, hi = np.array([0.0, 0.0, 0.0]), np.array([L, W, zmax])
    size = float(np.max(hi - lo))
    solid = Solid(adds, cuts, [], size)
    X, Y, Z = _unique(X), _unique(Y), _unique(Z)
    model = Model(solid, [], cyl, rev, (X, Y, Z), (lo, hi))
    model.curves = _candidates(model)
    return model


def _candidates(m: Model, extra_y: Sequence[float] = ()) -> List[Curve]:
    """Every line and circle that can carry an edge of the solid (silhouettes are added per view)."""
    X, Y, Z = m.levels
    Y = _unique(list(Y) + list(extra_y))
    lo, hi = m.bounds
    out: List[Curve] = []
    for y in Y:
        for z in Z:
            out.append(Curve("line", (lo[0], y, z), (hi[0], y, z)))
    for x in X:
        for z in Z:
            out.append(Curve("line", (x, lo[1], z), (x, hi[1], z)))
        for y in Y:
            out.append(Curve("line", (x, y, lo[2]), (x, y, hi[2])))
    for c in m.cylinders:
        z0, z1 = max(c.z0, lo[2]), min(c.z1, hi[2])
        for z in Z:
            if z0 - 1e-9 <= z <= z1 + 1e-9:
                out.append(Curve("circle", (c.cx, c.cy, z), r=c.r, axis=2))
        for x in X:                           # the cylinder cut by the plane x = const
            if abs(x - c.cx) < c.r - 1e-9:
                h = math.sqrt(c.r ** 2 - (x - c.cx) ** 2)
                for s in (-1, 1):
                    out.append(Curve("line", (x, c.cy + s * h, z0), (x, c.cy + s * h, z1)))
        for y in Y:
            if abs(y - c.cy) < c.r - 1e-9:
                h = math.sqrt(c.r ** 2 - (y - c.cy) ** 2)
                for s in (-1, 1):
                    out.append(Curve("line", (c.cx + s * h, y, z0), (c.cx + s * h, y, z1)))
    rev = m.revolution
    if rev is not None:
        rm = rev.rm
        for x in _unique(list(X) + list(rev.xs)):
            radii = set()
            for xa, ra in zip(rev.xs, rev.rs):
                if abs(xa - x) < 1e-9 and ra > 1e-9:
                    radii.add(round(float(ra), 9))
            r = float(rev.radius(np.array([x]))[0])
            if r > 1e-9:
                radii.add(round(r, 9))
            for r in radii:
                out.append(Curve("circle", (x, rm, rm), r=r, axis=0))
        for xa, xb, ra, rb in zip(rev.xs, rev.xs[1:], rev.rs, rev.rs[1:]):
            if xb - xa < 1e-9 or abs(ra - rb) > 1e-9:
                continue
            for y in Y:                         # a keyway side meets the cylinder
                if abs(y - rm) < ra - 1e-9:
                    h = math.sqrt(ra ** 2 - (y - rm) ** 2)
                    for s in (-1, 1):
                        out.append(Curve("line", (xa, y, rm + s * h), (xb, y, rm + s * h)))
            for z in Z:                         # a keyway bottom meets the cylinder
                if abs(z - rm) < ra - 1e-9:
                    h = math.sqrt(ra ** 2 - (z - rm) ** 2)
                    for s in (-1, 1):
                        out.append(Curve("line", (xa, rm + s * h, z), (xb, rm + s * h, z)))
    return out


def silhouettes(m: Model, view: str) -> List[Curve]:
    """Outline lines of the cylinders and of the shaft, as seen in a view."""
    d, _, _ = view_axes(view)
    lo, hi = m.bounds
    out: List[Curve] = []
    if math.hypot(d[0], d[1]) > 1e-9:
        phi = math.atan2(d[1], d[0])
        for c in m.cylinders:
            z0, z1 = max(c.z0, lo[2]), min(c.z1, hi[2])
            for th in (phi + math.pi / 2, phi - math.pi / 2):
                p = (c.cx + c.r * math.cos(th), c.cy + c.r * math.sin(th))
                out.append(Curve("line", (p[0], p[1], z0), (p[0], p[1], z1), silhouette=True))
    rev = m.revolution
    rho = math.hypot(d[1], d[2])
    if rev is not None and rho > 1e-9:
        phi = math.atan2(d[2], d[1])
        rm = rev.rm
        for xa, xb, ra, rb in zip(rev.xs, rev.xs[1:], rev.rs, rev.rs[1:]):
            if xb - xa < 1e-9:
                continue
            c = (rb - ra) / (xb - xa) * d[0] / rho
            if abs(c) > 1:
                continue
            for th in (phi + math.acos(c), phi - math.acos(c)):
                out.append(Curve("line", (xa, rm + ra * math.cos(th), rm + ra * math.sin(th)),
                                 (xb, rm + rb * math.cos(th), rm + rb * math.sin(th)), silhouette=True))
    return out


# ---------------------------------------------------------------------- hidden line removal
_ANGLES = np.radians(22.5 + 45 * np.arange(8))


def _status(solid: Solid, P: np.ndarray, T: np.ndarray, sil: np.ndarray, d: np.ndarray) -> np.ndarray:
    """0: no edge there; 1: visible edge; 2: hidden edge."""
    n = len(P)
    if n == 0:
        return np.zeros(0, int)
    eps = solid.size * 2e-4
    T = T / np.linalg.norm(T, axis=1)[:, None]
    helper = np.where((np.abs(T[:, 0]) > 0.9)[:, None], np.array([0.0, 1.0, 0.0]), np.array([1.0, 0.0, 0.0]))
    u = np.cross(T, helper)
    u /= np.linalg.norm(u, axis=1)[:, None]
    v = np.cross(T, u)
    offs = np.cos(_ANGLES)[None, :, None] * u[:, None, :] + np.sin(_ANGLES)[None, :, None] * v[:, None, :]
    Q = (P[:, None, :] + eps * offs).reshape(-1, 3)
    flags = solid.inside(Q, 0.0).reshape(n, 8)
    k = flags.sum(axis=1)
    turns = (flags != np.roll(flags, 1, axis=1)).sum(axis=1)
    mixed = (k > 0) & (k < 8)
    flat = (k == 4) & (turns == 2)
    exists = mixed & (sil | ~flat)
    code = np.zeros(n, int)
    idx = np.nonzero(exists)[0]
    if len(idx):
        tol = solid.size * 1e-6
        seen = ~solid.ray_material(P[idx], d, start=solid.size * 1e-5, tol=tol)
        code[idx] = np.where(seen, 1, 2)
    return code


@dataclass
class ViewLines:
    visible: List[List[Tuple[float, float]]]
    hidden: List[List[Tuple[float, float]]]

    def bbox(self) -> Tuple[float, float, float, float]:
        pts = [p for line in self.visible + self.hidden for p in line]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        return min(xs), min(ys), max(xs), max(ys)


def compute_view(m: Model, view: str, solid: Optional[Solid] = None, curves: Optional[List[Curve]] = None
                 ) -> ViewLines:
    solid = solid or m.solid
    d, _, _ = view_axes(view)
    curves = (curves if curves is not None else m.curves) + silhouettes(m, view)
    keep = []
    for c in curves:
        if c.kind == "line":
            t = c.b - c.a
            n = np.linalg.norm(t)
            if n < 1e-9 or abs(t @ d) / n > 0.999:        # seen end on: a point
                continue
        keep.append(c)
    # sample
    ts, ids = [], []
    for i, c in enumerate(keep):
        if c.kind == "line":
            n = int(min(160, max(8, c.length() / solid.size * 160)))
            t = np.linspace(0, 1, n + 1)
        else:
            t = np.linspace(0, 1, 73)
        ts.append(t)
        ids.append(np.full(len(t), i))
    P, T, S = _eval_many(keep, ids, ts)
    codes = _status(solid, P, T, S, d)
    # split into runs and refine the transitions by bisection
    pos = 0
    pending = []          # [curve index, t_lo, t_hi, code_lo, code_hi]
    runs_raw = []
    for i, t in enumerate(ts):
        c = codes[pos:pos + len(t)]
        pos += len(t)
        runs_raw.append((t, c))
        for j in np.nonzero(c[1:] != c[:-1])[0]:
            pending.append([i, t[j], t[j + 1], c[j], c[j + 1]])
    for _ in range(14):
        if not pending:
            break
        mids = [np.array([(p[1] + p[2]) / 2]) for p in pending]
        Pm, Tm, Sm = _eval_many(keep, [np.array([p[0]]) for p in pending], mids)
        cm = _status(solid, Pm, Tm, Sm, d)
        for p, tm, c in zip(pending, mids, cm):
            if c == p[3]:
                p[1] = tm[0]
            else:
                p[2] = tm[0]
    cuts: Dict[int, List[Tuple[float, int, int]]] = {}
    for p in pending:
        cuts.setdefault(p[0], []).append(((p[1] + p[2]) / 2, p[3], p[4]))
    visible: List[List[Tuple[float, float]]] = []
    hidden: List[List[Tuple[float, float]]] = []
    for i, (t, c) in enumerate(runs_raw):
        bounds = [0.0] + [x[0] for x in sorted(cuts.get(i, []))] + [1.0]
        for a, b in zip(bounds, bounds[1:]):
            if b - a < 1e-6:
                continue
            mid_code = _code_between(t, c, a, b)
            if mid_code == 0:
                continue
            curve = keep[i]
            n = 2 if curve.kind == "line" else max(3, int(math.ceil((b - a) * 180)) + 1)
            Pp, _ = curve.at(np.linspace(a, b, n))
            pts = [tuple(map(float, q)) for q in project(view, Pp)]
            (visible if mid_code == 1 else hidden).append(pts)
    visible = [p for p in visible if _length(p) > solid.size * 2e-3]
    hidden = _drop_covered(hidden, visible, solid.size)
    return ViewLines(visible, hidden)


def _code_between(t: np.ndarray, c: np.ndarray, a: float, b: float) -> int:
    inner = np.nonzero((t > a + 1e-9) & (t < b - 1e-9))[0]
    if len(inner):
        return int(c[inner[len(inner) // 2]])
    j = int(np.clip(np.searchsorted(t, (a + b) / 2), 1, len(t) - 1))
    return int(c[j - 1] if abs(t[j - 1] - a) < abs(t[j] - b) else c[j])


def _eval_many(curves: List[Curve], ids: List[np.ndarray], ts: List[np.ndarray]):
    Ps, Ts, Ss = [], [], []
    for i, t in zip(ids, ts):
        c = curves[int(i[0])]
        P, T = c.at(t)
        Ps.append(P)
        Ts.append(T)
        Ss.append(np.full(len(t), c.silhouette))
    if not Ps:
        return np.zeros((0, 3)), np.zeros((0, 3)), np.zeros(0, bool)
    return np.concatenate(Ps), np.concatenate(Ts), np.concatenate(Ss)


def _length(pts) -> float:
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))


def _drop_covered(hidden, visible, size: float):
    """Hidden runs that lie on visible lines are not drawn (the visible line already shows the edge)."""
    h = size / 700
    cells = set()
    for line in visible:
        for a, b in zip(line, line[1:]):
            n = max(1, int(math.dist(a, b) / h * 2))
            for k in range(n + 1):
                x = a[0] + (b[0] - a[0]) * k / n
                y = a[1] + (b[1] - a[1]) * k / n
                cells.add((round(x / h), round(y / h)))

    def covered(p):
        i, j = round(p[0] / h), round(p[1] / h)
        return any((i + di, j + dj) in cells for di in (-1, 0, 1) for dj in (-1, 0, 1))

    out = []
    for line in hidden:
        pts = []
        for a, b in zip(line, line[1:]):
            n = max(1, int(math.dist(a, b) / h))
            for k in range(n + (1 if (a, b) == (line[-2], line[-1]) else 0)):
                pts.append((a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n))
        run: List[Tuple[float, float]] = []
        for p in pts:
            if covered(p):
                if _length(run) > 3 * h:
                    out.append(_simplify(run))
                run = []
            else:
                run.append(p)
        if _length(run) > 3 * h:
            out.append(_simplify(run))
    return out


def _simplify(pts):
    """Drop the intermediate points of straight runs."""
    if len(pts) <= 2:
        return pts
    out = [pts[0]]
    for p, q in zip(pts[1:-1], pts[2:]):
        a = out[-1]
        cross = (p[0] - a[0]) * (q[1] - a[1]) - (p[1] - a[1]) * (q[0] - a[0])
        if abs(cross) > 1e-9 * (1 + math.dist(a, q) ** 2):
            out.append(p)
    out.append(pts[-1])
    return out


# ---------------------------------------------------------------------- section A-A
def section_plane(spec: MechanicalDrawingSpec) -> float:
    return spec.base.extent[1] / 2


def compute_section(m: Model, c: float) -> Tuple[ViewLines, List[Tuple[float, float, float, float]]]:
    """The front view of what lies behind the plane y = c, and the cut faces as (x0, z0, x1, z1) cells."""
    solid = Solid(m.solid.adds, m.solid.cuts, [HalfSpaceY(c)], m.solid.size)
    lines = compute_view(m, "front", solid, _candidates(m, [c]))
    X, _, Z = m.levels
    xs = list(X)
    for cy in m.cylinders:
        if abs(c - cy.cy) < cy.r:
            h = math.sqrt(cy.r ** 2 - (c - cy.cy) ** 2)
            xs += [cy.cx - h, cy.cx + h]
    zs = list(Z) + [z for cy in m.cylinders for z in (cy.z0, cy.z1)]
    lo, hi = m.bounds
    xs = [x for x in _unique(xs) if lo[0] - 1e-9 <= x <= hi[0] + 1e-9]
    zs = [z for z in _unique(zs) if lo[2] - 1e-9 <= z <= hi[2] + 1e-9]
    centers = np.array([((a + b) / 2, c + m.solid.size * 1e-4, (p + q) / 2)
                        for a, b in zip(xs, xs[1:]) for p, q in zip(zs, zs[1:])])
    cells = [(a, p, b, q) for a, b in zip(xs, xs[1:]) for p, q in zip(zs, zs[1:])]
    filled = m.solid.inside(centers, 0.0) if len(centers) else []
    return lines, [cell for cell, f in zip(cells, filled) if f]


# ---------------------------------------------------------------------- volume and facts
_GX, _GW = np.polynomial.legendre.leggauss(20)


def volume_mm3(spec: MechanicalDrawingSpec, m: Optional[Model] = None) -> float:
    m = m or build(spec)
    if spec.base.type == "shaft":
        rev = m.revolution
        v = 0.0
        for xa, xb, ra, rb in zip(rev.xs, rev.xs[1:], rev.rs, rev.rs[1:]):
            v += math.pi * (xb - xa) * (ra * ra + ra * rb + rb * rb) / 3
        for f in spec.features:
            if f.type == "keyway":
                r = spec.segment_at(f.x).diameter / 2
                v -= f.length * keyway_area(r, f.width, f.depth)
        return v
    solid = m.solid
    _, _, Z = m.levels
    lo, hi = m.bounds
    total = 0.0
    for z0, z1 in zip(Z, Z[1:]):
        zm = (z0 + z1) / 2
        breaks = [lo[0], hi[0]]
        circles = [c for c in m.cylinders if c.z0 < zm < c.z1]
        boxes = [p for p in solid.adds + solid.cuts if isinstance(p, Box) and p.lo[2] < zm < p.hi[2]]
        for c in circles:
            breaks += [c.cx - c.r, c.cx + c.r]
            for p in boxes:
                for yb in (p.lo[1], p.hi[1]):
                    if abs(yb - c.cy) < c.r:
                        h = math.sqrt(c.r ** 2 - (yb - c.cy) ** 2)
                        breaks += [c.cx - h, c.cx + h]
            for e in circles:
                breaks += _circle_crossings_x(c, e)
        for p in boxes:
            breaks += [p.lo[0], p.hi[0]]
        breaks = [x for x in _unique(breaks, 1e-9) if lo[0] - 1e-9 <= x <= hi[0] + 1e-9]
        area = 0.0
        for a, b in zip(breaks, breaks[1:]):
            xs = (a + b) / 2 + (b - a) / 2 * _GX
            O = np.stack([xs, np.full_like(xs, lo[1] - 2 * EXT), np.full_like(xs, zm)], axis=1)
            Ls = solid.ray_material(O, np.array([0.0, 1.0, 0.0]), 0.0, 0.0, lengths=True)
            area += float(np.sum(_GW * Ls)) * (b - a) / 2
        total += area * (z1 - z0)
    return total


def _circle_crossings_x(a: ZCylinder, b: ZCylinder) -> List[float]:
    dx, dy = b.cx - a.cx, b.cy - a.cy
    dist = math.hypot(dx, dy)
    if dist < 1e-9 or dist > a.r + b.r or dist < abs(a.r - b.r):
        return []
    t = (a.r ** 2 - b.r ** 2 + dist ** 2) / (2 * dist)
    h = math.sqrt(max(a.r ** 2 - t * t, 0.0))
    px = a.cx + t * dx / dist
    return [px - h * dy / dist, px + h * dy / dist]


def keyway_area(r: float, w: float, depth: float) -> float:
    """Cross-section of a keyway: the part of a disc of radius r within |u| < w/2 above v = r - depth."""
    d = r - depth
    umax = min(w / 2, math.sqrt(max(r * r - d * d, 0.0)))

    def F(u):
        return (u * math.sqrt(r * r - u * u) + r * r * math.asin(u / r)) / 2

    return 2 * (F(umax) - d * umax)


def hole_list(spec: MechanicalDrawingSpec) -> List[str]:
    out = []
    for f in spec.features:
        cb = (f", counterbored diameter {f.counterbore_diameter:g} depth {f.counterbore_depth:g}"
              if f.counterbore_diameter else "")
        if f.type == "hole":
            out.append(f"diameter {f.diameter:g} at x = {f.x:g}, y = {f.y:g}, "
                       + (f"depth {f.depth:g}" if f.depth else "through") + cb)
        elif f.type == "hole_circle":
            out.append(f"{f.count} holes diameter {f.diameter:g} on a pitch circle of {f.pitch_diameter:g}" + cb)
        elif f.type == "bore":
            out.append(f"central bore diameter {f.diameter:g}")
        elif f.type == "counterbore":
            out.append(f"counterbore diameter {f.diameter:g} depth {f.depth:g} at x = {f.x:g}, y = {f.y:g}")
    return out


def facts(spec: MechanicalDrawingSpec, m: Optional[Model] = None) -> Dict[str, Any]:
    v = volume_mm3(spec, m)
    L, W, H = spec.base.extent
    if spec.base.type == "block":
        H = max([H] + [H + f.height for f in spec.features if f.type == "boss"])
    out: Dict[str, Any] = {
        "unit": "mm", "part": spec.name, "material": spec.material,
        "density_kg_m3": DENSITY[spec.material],
        "overall_dimensions_mm": [round(L, 2), round(W, 2), round(H, 2)],
        "volume_cm3": round(v / 1000, 2),
        "mass_kg": round(v * 1e-9 * DENSITY[spec.material], 3),
        "views": list(spec.views) + (["section A-A (front view)"] if spec.section else []),
    }
    if spec.blank_views:
        out["blank_views"] = list(spec.blank_views)
    holes = hole_list(spec)
    if holes:
        out["holes"] = holes
    return out
