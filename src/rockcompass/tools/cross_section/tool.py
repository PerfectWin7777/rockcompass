"""The ``cross_section`` tool: topographic profiles and geological cross-sections, drawn with TikZ."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np

from ...drafting.numbers import signed
from ...registry import register
from ...style import Ink, Parts, part, wanted
from ...render.escape import safe_text
from .._base import BaseTool
from ..stratigraphic_log.symbols import TINTS, pattern
from ..stratigraphic_log.tool import _f, _p, ground, name_of, texture
from .engine import Section, compass, facts, nice, nice_step
from .schema import CrossSectionSpec

WORDS = {
    "en": {"elevation": "Elevation", "distance": "Distance", "legend": "Legend", "fault": "Fault",
           "unconformity": "Unconformity", "contact": "Geological boundary", "ve": "Vertical exaggeration",
           "hscale": "Horizontal scale", "vscale": "vertical scale", "unknown": "?", "well": "Well",
           "topography": "Topographic surface", "dip": "Dip at the surface", "dyke": "Dyke"},
    "fr": {"elevation": "Altitude", "distance": "Distance", "legend": r"L\'egende", "fault": "Faille",
           "unconformity": "Discordance", "contact": r"Limite g\'eologique", "ve": "Exag\\'eration verticale",
           "hscale": r"\'Echelle horizontale", "vscale": r"\'echelle verticale", "unknown": "?", "well": "Forage",
           "topography": "Surface topographique", "dip": "Pendage en surface", "dyke": "Filon"},
}
FAULT_COLOR = "red!75!black"
PALETTE = ("orange!30", "yellow!40", "green!25", "cyan!25", "violet!20", "brown!30", "magenta!18", "lime!35",
           "teal!25", "pink!40", "olive!30", "blue!18")


def _fmt(v: float) -> str:
    if abs(v - round(v)) < 1e-6:
        return f"{int(round(v)):,}".replace(",", r"\,")
    return f"{v:.2f}".rstrip("0").rstrip(".")


def simplify(pts: Sequence[Tuple[float, float]], tol: float = 0.008) -> List[Tuple[float, float]]:
    """Drop points that lie (within ``tol`` cm) on the line through their neighbours (Douglas-Peucker)."""
    pts = [(round(x, 3), round(y, 3)) for x, y in pts]
    dedup = [pts[0]] if pts else []
    for q in pts[1:]:
        if q != dedup[-1]:
            dedup.append(q)
    if len(dedup) < 3:
        return dedup
    keep = [False] * len(dedup)
    keep[0] = keep[-1] = True
    stack = [(0, len(dedup) - 1)]
    while stack:
        i, j = stack.pop()
        (x0, y0), (x1, y1) = dedup[i], dedup[j]
        dx, dy = x1 - x0, y1 - y0
        n = math.hypot(dx, dy)
        best, bi = -1.0, -1
        for m in range(i + 1, j):
            x, y = dedup[m]
            d = abs(dy * (x - x0) - dx * (y - y0)) / n if n > 1e-12 else math.hypot(x - x0, y - y0)
            if d > best:
                best, bi = d, m
        if bi > 0 and best > tol:
            keep[bi] = True
            stack.append((i, bi))
            stack.append((bi, j))
    return [q for q, k in zip(dedup, keep) if k]


def _path(pts: Sequence[Tuple[float, float]]) -> str:
    return " -- ".join(_p(q) for q in simplify(pts))


class _Draw:
    def __init__(self, spec: CrossSectionSpec) -> None:
        self.spec = spec
        self.s = Section(spec)
        self.lang = spec.language
        self.w = WORDS[self.lang]
        self.out: List[str] = Parts()
        blanks = spec.blanks()
        if spec.statement and spec.blank is None:
            blanks = ("topography",) if not self.s.geology else ("depth",)
        self.blank = set(blanks)
        self.colors: Dict[int, str] = {}
        for k, u in enumerate(spec.units):
            if not spec.colors:
                c = "white"
            elif u.color:
                c = u.color
            elif u.lithology and u.lithology in TINTS:
                c = TINTS[u.lithology]
            else:
                c = PALETTE[k % len(PALETTE)]
            self.colors[k] = c
        self.map_colors: Dict[str, str] = {}

    # -- coordinates ---------------------------------------------------------
    def fmt(self, v: float) -> str:
        return signed(_fmt(v), self.spec)

    def XY(self, x, z) -> Tuple[float, float]:
        return self.s.XY(x, z)

    def clamp(self, z):
        s = self.s
        span = s.top - s.bottom
        return np.clip(z, s.bottom - 0.5 * span, s.top + 0.5 * span)

    @property
    def Hf(self) -> float:
        return self.s.height

    @property
    def Wf(self) -> float:
        return self.s.W

    def surface_pts(self, step: int = 1) -> List[Tuple[float, float]]:
        s = self.s
        if s.px is not None and len(s.px) <= 2 * len(s.X):
            return [self.XY(x, z) for x, z in zip(s.px, s.pz)]
        return [self.XY(x, z) for x, z in zip(s.X[::step], s.T[::step])]

    # -- drawing -----------------------------------------------------------------
    def draw(self) -> str:
        s, spec, out = self.s, self.spec, self.out
        out.append(r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily]")
        if wanted("grid", spec.show.grid):
            with part("grid"):
                self.grid()
        show_geo = s.geology and "geology" not in self.blank and "depth" not in self.blank
        if show_geo:
            self.geology()
        elif "topography" not in self.blank and not s.geology:
            with part("ground"):
                self.ground()
        if wanted("surface_geology", spec.show.surface_geology) and not show_geo and "geology" not in self.blank and \
                "topography" not in self.blank:
            with part("surface_geology"):
                self.strip()
        if s.faults and "geology" not in self.blank:
            self.faults(full=show_geo and "faults" not in self.blank)
        if "topography" not in self.blank:
            with part("topography"):
                out.append(r"\draw[line width=1.1pt, line join=round] " + _path(self.surface_pts(2)) + ";")
            self.profile_marks()
            self.surface_marks(show_geo)
            self.places()
        elif "profile" in s.inputs and len(s.px) <= 60:
            with part("paper_strip"):
                self.paper_strip()
        self.wells()
        self.frame()
        bottom = self.notes()
        if wanted("legend", spec.show.legend) and "legend" not in self.blank:
            self.legend(bottom - 0.25)
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)

    def grid(self) -> None:
        s, out = self.s, self.out
        z = math.ceil(s.bottom / s.zstep) * s.zstep
        lines = []
        while z <= s.top + 1e-9:
            y = self.XY(s.x0, z)[1]
            lines.append(f"{_p((0, y))} -- {_p((self.Wf, y))}")
            z += s.zstep
        dstep, conv = self.dist_step()
        d = 0.0
        while d <= s.L * conv + 1e-9:
            x = d / conv * s.sx
            lines.append(f"{_p((x, 0))} -- {_p((x, self.Hf))}")
            d += dstep
        out.append(r"\draw[black!12, line width=0.3pt] " + " ".join(lines) + ";")

    def dist_unit(self) -> Tuple[str, float]:
        """Unit of the distance axis and its factor from internal units."""
        s = self.s
        meters = s.L * s.zm
        if self.spec.distance_unit == "km" or (self.spec.distance_unit == "map_cm" and meters >= 5000):
            return "km", s.zm / 1000
        if self.spec.elevation_unit == "ft" and self.spec.distance_unit == "m":
            return "m", s.zm
        return "m", s.zm

    def dist_step(self) -> Tuple[float, float]:
        unit, conv = self.dist_unit()
        span = self.s.L * conv
        step = nice_step(span, max(5, int(self.Wf / 1.6)))
        return step, conv

    def ground(self) -> None:
        pts = self.surface_pts(2)
        fill = "brown!12" if self.spec.colors else "black!6"
        self.out.append(rf"\fill[{fill}] {_path(pts)} -- {_p((pts[-1][0], 0))} -- {_p((pts[0][0], 0))} -- cycle;")

    def strip(self) -> None:
        """Outcropping units along the surface, when their depth is unknown."""
        s, out = self.s, self.out
        runs = s.surface_runs()
        if not runs:
            return
        band = 0.22
        for a, b, v in runs:
            if v is None or b <= a:
                continue
            xs = np.linspace(a, b, max(3, int((b - a) / s.L * 120)))
            top = [self.XY(x, float(s.topo(x))) for x in xs]
            bot = [(x, y - band) for x, y in reversed(top)]
            with part("units", v):
                out.append(rf"\filldraw[fill={self.unit_color(v)}, draw=black, line width=0.3pt] "
                           f"{_path(top + bot)} -- cycle;")

    def unit_names(self, k: int) -> List[str]:
        """The names of a unit: its rock, then its own name."""
        unit = self.spec.units[k]
        return ["units"] + ([unit.lithology] if unit.lithology else []) + [unit.name]

    def unit_color(self, name: str) -> str:
        s = self.s
        if name in s.index:
            return self.colors[s.index[name]]
        if name not in self.map_colors:
            self.map_colors[name] = PALETTE[len(self.map_colors) % len(PALETTE)] if self.spec.colors else "white"
        return self.map_colors[name]

    def block_poly(self, b: int) -> List[Tuple[float, float]]:
        s = self.s
        span = s.top - s.bottom
        zt, zb = s.top + 0.6 * span, s.bottom - 0.05 * span
        big = 2 * self.Wf + 10
        if b == 0:
            left = [(-big, self.XY(0, zt)[1]), (-big, self.XY(0, zb)[1])]
        else:
            fl = s.faults[b - 1]
            left = [self.XY(float(fl.x_at(zt)), zt), self.XY(float(fl.x_at(zb)), zb)]
        if b == len(s.faults):
            right = [(big, self.XY(0, zb)[1]), (big, self.XY(0, zt)[1])]
        else:
            fl = s.faults[b]
            right = [self.XY(float(fl.x_at(zb)), zb), self.XY(float(fl.x_at(zt)), zt)]
        return left + right

    def geology(self) -> None:
        s, spec, out = self.s, self.spec, self.out
        surf = self.surface_pts(2)
        out.append(r"\begin{scope}")
        out.append(rf"\clip {_path(surf)} -- {_p((surf[-1][0], 0))} -- {_p((surf[0][0], 0))} -- cycle;")
        idx = np.arange(0, len(s.X), 2)
        if idx[-1] != len(s.X) - 1:
            idx = np.append(idx, len(s.X) - 1)
        X = s.X[idx]
        self.label_spots: List[Tuple[float, float, float, int]] = []
        for b in range(s.nblocks):
            out.append(r"\begin{scope}")
            out.append(rf"\clip {_path(self.block_poly(b))} -- cycle;")
            if b in s.unknown_blocks:
                with part("unknown_block"):
                    out.append(rf"\fill[black!6] {_p((0, 0))} rectangle {_p((self.Wf, self.Hf))};")
                out.append(r"\end{scope}")
                continue
            for k in range(s.n):
                lo, hi = s.unit_interval(b, k, idx)
                if not np.any(hi - lo > 1e-6):
                    continue
                lo_c, hi_c = np.maximum(lo, s.bottom), np.minimum(np.maximum(hi, lo), s.top)
                lo_c = np.minimum(lo_c, hi_c)
                thick = hi - lo > 1e-6
                poly = [self.XY(x, z) for x, z in zip(X, hi_c)] + [self.XY(x, z) for x, z in
                                                                   zip(X[::-1], lo_c[::-1])]
                ys = [p[1] for p in poly]
                path = _path(poly) + " -- cycle"
                col = self.colors[k]
                with part(*self.unit_names(k)):
                    out.extend(ground(col, path))
                    lith = spec.units[k].lithology
                    if lith:
                        out.append(rf"\begin{{scope}}\clip {path};")
                        xs_t = X[thick]
                        x_lo = max(0.0, self.XY(float(xs_t.min()), 0)[0] - 0.1)
                        x_hi = min(self.Wf, self.XY(float(xs_t.max()), 0)[0] + 0.1)
                        y_lo = max(0.0, self.XY(0, float(lo_c[thick].min()))[1])
                        y_hi = min(self.Hf, self.XY(0, float(hi_c[thick].max()))[1])
                        if x_hi > x_lo and y_hi > y_lo:
                            ink = "white" if lith in ("coal", "lignite") else "black!80"
                            out.extend(texture(pattern(lith, x_lo, y_lo, x_hi, y_hi, symbols=spec.symbols,
                                                       seed=7 + k + 13 * b), ink))
                        out.append(r"\end{scope}")
                self.spot(b, k, idx)
            for k in range(1, s.n):
                if s.raw[b][k] is None:
                    continue
                z = self.clamp(s.eff[b][k][idx])
                uncon = spec.units[k].unconformity
                style = "line width=1.1pt, decorate, decoration={snake, amplitude=0.5pt, segment length=4pt}" \
                    if uncon else "line width=0.55pt"
                with part("contacts", "unconformity" if uncon else f"base_{spec.units[k].name}"):
                    out.append(rf"\draw[{style}] " + _path([self.XY(x, v) for x, v in zip(X, z)]) + ";")
            out.append(r"\end{scope}")
        for d in spec.dykes:
            self.dyke(d)
        for body in spec.bodies:
            k = s.index[body.unit]
            pts = [self.XY(x * s.f, z) for x, z in body.points]
            path = _path(pts) + " -- cycle"
            with part("bodies", *self.unit_names(k)):
                out.append(rf"\fill[{self.colors[k]}] {path};")
                lith = spec.units[k].lithology
                if lith:
                    xs = [p[0] for p in pts]
                    ys = [p[1] for p in pts]
                    out.append(rf"\begin{{scope}}\clip {path};")
                    out.extend(texture(pattern(lith, min(xs), min(ys), max(xs), max(ys), symbols=spec.symbols,
                                               seed=31 + k), "black!80"))
                    out.append(r"\end{scope}")
            with part("bodies", "contacts"):
                out.append(Ink(rf"\draw[line width=0.7pt] {path};"))
            cx, cy = sum(xs := [p[0] for p in pts]) / len(pts), sum(p[1] for p in pts) / len(pts)
            if wanted("labels", spec.show.labels) and "labels" not in self.blank:
                with part("labels", f"label_{body.unit}"):
                    out.append(rf"\node[font=\scriptsize\bfseries, fill=white, fill opacity=0.7, text opacity=1, "
                               rf"inner sep=1pt] at {_p((cx, cy))} {{{safe_text(body.unit, 20)}}};")
        out.append(r"\end{scope}")
        if wanted("labels", spec.show.labels) and "labels" not in self.blank:
            self.unit_labels()

    def spot(self, b: int, k: int, idx) -> None:
        """Remember the thickest place of a unit in a block, for its label."""
        s = self.s
        lo, hi = s.unit_interval(b, k, idx)
        th = (hi - lo) * s.sy
        for i in np.argsort(-th)[:40]:
            if th[i] < 0.38:
                return
            x = float(s.X[idx][i])
            zm = float((hi[i] + lo[i]) / 2)
            X, Y = self.XY(x, zm)
            if not (0.5 < X < self.Wf - 0.5 and 0.2 < Y < self.Hf - 0.2):
                continue
            if int(s.block_of(x, zm)) != b:
                continue
            self.label_spots.append((th[i], X, Y, k))
            return

    def unit_labels(self) -> None:
        best: Dict[Tuple[int, int], Tuple[float, float, float]] = {}
        placed: List[Tuple[float, float]] = []
        for th, X, Y, k in sorted(self.label_spots, reverse=True):
            if any(abs(X - px) < 1.0 and abs(Y - py) < 0.4 for px, py in placed):
                continue
            placed.append((X, Y))
            name = safe_text(self.spec.units[k].name, 20)
            with part("labels", f"label_{self.spec.units[k].name}"):
                self.out.append(rf"\node[font=\scriptsize\bfseries, fill=white, fill opacity=0.75, text opacity=1, "
                                rf"inner sep=1pt, rounded corners=1pt] at {_p((X, Y))} {{{name}}};")

    def dyke(self, d) -> None:
        s, out = self.s, self.out
        k = s.index[d.unit]
        x0 = d.x * s.f
        fl = s._make_fault(x0, "unknown", max(d.dip, 1e-3) if d.dip < 90 else 90.0, d.dip_direction, d.toward,
                           None, None, "dyke")
        fl.z0 = float(s.topo(x0))
        app = math.radians(fl.apparent if fl.apparent > 0 else 90)
        half = d.width * s.f / max(math.sin(app), 0.05) / 2
        zt, zb = s.top + 0.5 * (s.top - s.bottom), s.bottom
        pts = [self.XY(float(fl.x_at(zt)) - half, zt), self.XY(float(fl.x_at(zt)) + half, zt),
               self.XY(float(fl.x_at(zb)) + half, zb), self.XY(float(fl.x_at(zb)) - half, zb)]
        path = _path(pts) + " -- cycle"
        with part("dykes", *self.unit_names(k)):
            out.append(rf"\fill[{self.colors[k]}] {path};")
            lith = self.spec.units[k].lithology
            if lith:
                xs = [p[0] for p in pts]
                out.append(rf"\begin{{scope}}\clip {path};")
                out.extend(texture(pattern(lith, min(xs), 0, max(xs), self.Hf, symbols=self.spec.symbols, seed=3 + k),
                                   "black!80"))
                out.append(r"\end{scope}")
        with part("dykes", "contacts"):
            out.append(rf"\draw[line width=0.6pt] {_path(pts[:1] + pts[3:])} {_path(pts[1:3])};".replace(
                ") (", ") (", 1))

    def faults(self, full: bool) -> None:
        s, out = self.s, self.out
        surf = self.surface_pts(2)
        for fl in s.faults:
            with part("faults", fl.label or ("F" if len(s.faults) == 1 else f"F_{s.faults.index(fl) + 1}")):
                if full:
                    zs = np.linspace(fl.z0, s.bottom, 40)
                    pts = [self.XY(float(fl.x_at(z)), z) for z in zs]
                    pts = [(min(max(x, 0), self.Wf), y) for x, y in pts]
                    out.append(r"\begin{scope}")
                    out.append(rf"\clip {_path(surf)} -- {_p((surf[-1][0], 0))} -- {_p((surf[0][0], 0))} -- cycle;")
                    out.append(rf"\draw[{FAULT_COLOR}, line width=1.4pt] {_path(pts)};")
                    out.append(r"\end{scope}")
                    if fl.delta is not None and abs(fl.delta) > 1e-9:
                        with part("fault_arrows"):
                            self.fault_arrows(fl)
                    elif fl.delta is None:
                        zm = fl.z0 - 0.35 * (fl.z0 - s.bottom)
                        X, Y = self.XY(float(fl.x_at(zm)), zm)
                        out.append(rf"\node[font=\scriptsize\bfseries, text={FAULT_COLOR}, fill=white, inner sep=1pt] "
                                   rf"at {_p((X, Y))} {{?}};")
                else:
                    X, Y = self.XY(fl.x, fl.z0)
                    out.append(rf"\draw[{FAULT_COLOR}, line width=1.4pt] {_p((X, Y + 0.05))} -- {_p((X, Y - 0.35))};")
                X, Y = self.XY(fl.x, fl.z0)
                label = safe_text(fl.label, 20) if fl.label else ("F" if len(s.faults) == 1 else
                                                                  f"F{s.faults.index(fl) + 1}")
                out.append(rf"\node[font=\scriptsize\bfseries, text={FAULT_COLOR}, anchor=south] at "
                           rf"{_p((X, Y + 0.12))} {{{label}}};")

    def fault_arrows(self, fl) -> None:
        """Half arrows on both sides of a fault, showing which block went down."""
        s, out = self.s, self.out
        zm = fl.z0 - 0.4 * (fl.z0 - s.bottom)
        dz = 0.12 * (fl.z0 - s.bottom)
        a = self.XY(float(fl.x_at(zm + dz)), zm + dz)
        b = self.XY(float(fl.x_at(zm - dz)), zm - dz)
        vx, vy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(vx, vy) or 1
        ux, uy = vx / n, vy / n
        off = 0.16
        px, py = uy, -ux  # normal pointing right of the downward direction
        if px < 0:
            px, py = -px, -py
        right_down = fl.delta < 0
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        half = 0.32
        for side, down in ((1, right_down), (-1, not right_down)):
            cx, cy = mid[0] + side * off * px, mid[1] + side * off * py
            sgn = 1 if down else -1
            p0 = (cx - sgn * half * ux, cy - sgn * half * uy)
            p1 = (cx + sgn * half * ux, cy + sgn * half * uy)
            out.append(rf"\draw[-{{Stealth[length=4pt, width=3pt]}}, line width=0.8pt, {FAULT_COLOR}] "
                       rf"{_p(p0)} -- {_p(p1)};")

    def profile_marks(self) -> None:
        """Profile points and the slope of each segment, for a profile given by points."""
        s, spec, out = self.s, self.spec, self.out
        if "profile" not in s.inputs:
            return
        pts = [self.XY(x, z) for x, z in zip(s.px, s.pz)]
        if wanted("points", spec.show.points):
            with part("points"):
                out.append(r"\fill " + " ".join(f"{_p(q)} circle (0.045)" for q in pts) + ";")
        if wanted("slopes", spec.show.slopes) and len(pts) <= 60:
            for (x0, z0), (x1, z1), a, b in zip(zip(s.px, s.pz), zip(s.px[1:], s.pz[1:]), pts, pts[1:]):
                if b[0] - a[0] < 0.55:
                    continue
                pct = 100 * (z1 - z0) / (x1 - x0)
                ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
                mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                with part("slopes"):
                    out.append(rf"\node[font=\tiny, rotate={_f(ang)}, anchor=south, inner sep=1.5pt, "
                               rf"text=black!70] at {_p(mid)} {{{signed(f'{pct:+.1f}', self.spec)}\,\%}};")

    def paper_strip(self) -> None:
        """The points of the profile on a strip along the distance axis, to plot the profile by hand."""
        s, out = self.s, self.out
        ticks = []
        for x, z in zip(s.px, s.pz):
            X = self.XY(x, z)[0]
            ticks.append(f"{_p((X, 0))} -- {_p((X, 0.14))}")
            with part("altitudes"):
                out.append(rf"\node[font=\tiny, rotate=90, anchor=west, inner sep=1pt] at {_p((X, 0.15))} {{{self.fmt(z)}}};")
        out.append(r"\draw[line width=0.4pt, black!80] " + " ".join(ticks) + ";")

    def surface_marks(self, show_geo: bool) -> None:
        s, spec, out = self.s, self.spec, self.out
        if not s.contacts:
            return
        for c in s.contacts:
            X, Y = self.XY(c.x, c.z)
            if wanted("surface_dips", spec.show.surface_dips) and "dips" not in self.blank:
                ang = math.atan(c.slope * s.sy / s.sx)
                dx, dy = 0.45 * math.cos(ang), 0.45 * math.sin(ang)
                if dy > 0:
                    dx, dy = -dx, -dy
                with part("surface_dips"):
                    if not show_geo:
                        out.append(rf"\draw[line width=0.9pt] {_p((X, Y))} -- {_p((X + dx, Y + dy))};")
                    else:
                        out.append(rf"\draw[line width=0.5pt, densely dotted] {_p((X, Y))} -- {_p((X + dx, Y + dy))};")
                    if c.dip is not None:
                        out.append(rf"\node[font=\tiny, anchor=south, inner sep=1pt] at {_p((X, Y + 0.08))} "
                                   rf"{{{self.fmt(round(c.dip))}\textdegree}};")
            elif not show_geo:
                with part("contacts"):
                    out.append(rf"\draw[line width=0.6pt] {_p((X, Y + 0.08))} -- {_p((X, Y - 0.12))};")
        if not show_geo and wanted("labels", spec.show.labels) and "labels" not in self.blank and "geology" not in self.blank:
            for a, b, v in s.surface_runs():
                if v is None or (b - a) * s.sx < 0.45:
                    continue
                xm = (a + b) / 2
                near = [fl.x for fl in s.faults if abs(fl.x - xm) * s.sx < 0.45]
                if near:                                                    # beside the name of the fault, not under it
                    xm = near[0] + (0.45 if xm > near[0] or b - near[0] > near[0] - a else -0.45) / s.sx
                X, Y = self.XY(xm, float(s.topo(xm)))
                with part("labels", f"label_{v}"):
                    out.append(rf"\node[font=\tiny\bfseries, anchor=south, inner sep=1pt] at {_p((X, Y + 0.32))} "
                               rf"{{{safe_text(v, 16)}}};")

    def places(self) -> None:
        s, out = self.s, self.out
        items = [(x, lab, "point") for x, lab in s.plabels] + \
                [(p.x * s.f, p.label, p.kind) for p in self.spec.places]
        for x, label, kind in items:
            with part("places", kind, label):
                if not (s.x0 - 1e-9 <= x <= s.x1 + 1e-9):
                    continue
                X, Y = self.XY(x, float(s.topo(x)))
                if kind == "summit":
                    out.append(rf"\fill {_p((X - 0.09, Y + 0.08))} -- {_p((X + 0.09, Y + 0.08))} -- "
                               rf"{_p((X, Y + 0.24))} -- cycle;")
                    dy = 0.28
                elif kind == "village":
                    out.append(rf"\filldraw[fill=white, line width=0.5pt] {_p((X - 0.08, Y + 0.06))} rectangle "
                               rf"{_p((X + 0.08, Y + 0.22))};")
                    dy = 0.26
                elif kind == "river":
                    out.append(rf"\fill[blue!70] {_p((X, Y))} circle (0.07);")
                    dy = 0.12
                elif kind == "road":
                    out.append(rf"\draw[line width=0.6pt] {_p((X - 0.06, Y + 0.04))} -- {_p((X - 0.06, Y + 0.2))} "
                               rf"{_p((X + 0.06, Y + 0.04))} -- {_p((X + 0.06, Y + 0.2))};")
                    dy = 0.24
                else:
                    out.append(rf"\draw[line width=0.5pt] {_p((X, Y))} -- {_p((X, Y + 0.18))};")
                    dy = 0.2
                out.append(rf"\node[font=\tiny, anchor=south, inner sep=1pt, align=center] at {_p((X, Y + dy + 0.18))} "
                           rf"{{{safe_text(label, 30)}}};")

    def wells(self) -> None:
        s, spec, out = self.s, self.spec, self.out
        for w in spec.wells:
            with part("wells", *([w.label] if w.label else [])):
                x = w.x * s.f
                collar = float(s.topo(x))
                floor = collar - w.depth if w.depth else s.bottom
                X, Y0 = self.XY(x, collar)
                _, Y1 = self.XY(x, max(floor, s.bottom))
                out.append(rf"\draw[line width=1.3pt, blue!60!black] {_p((X, Y0 + 0.25))} -- {_p((X, Y1))};")
                out.append(rf"\fill[blue!60!black] {_p((X, Y0 + 0.25))} circle (0.07);")
                if w.label:
                    out.append(rf"\node[font=\tiny\bfseries, anchor=south, text=blue!60!black] at "
                               rf"{_p((X, Y0 + 0.3))} {{{safe_text(w.label, 20)}}};")
                if "wells" in self.blank or "depth" in self.blank or "geology" in self.blank:
                    continue
                for t in s.well_tops(x, w.depth):
                    with part("well_tops"):
                        _, Y = self.XY(x, t["elevation"])
                        out.append(rf"\draw[line width=0.5pt] {_p((X - 0.1, Y))} -- {_p((X + 0.1, Y))};")
                        out.append(rf"\node[font=\tiny, anchor=west, fill=white, fill opacity=0.75, text opacity=1, "
                                   rf"inner sep=0.5pt] at {_p((X + 0.12, Y))} {{{self.fmt(round(t['depth']))}}};")

    def frame(self) -> None:
        s, spec, out = self.s, self.spec, self.out
        W, H = self.Wf, self.Hf
        with part("frame"):
            out.append(rf"\draw[line width=0.6pt] {_p((0, 0))} rectangle {_p((W, H))};")
        zu = spec.elevation_unit
        z = math.ceil(s.bottom / s.zstep) * s.zstep
        ticks = []
        while z <= s.top + 1e-9:
            y = self.XY(s.x0, z)[1]
            ticks.append(f"{_p((0, y))} -- {_p((-0.1, y))}")
            with part("axis", "tick_labels"):
                out.append(rf"\node[font=\tiny, anchor=east] at {_p((-0.12, y))} {{{self.fmt(z)}}};")
            if wanted("right_axis", spec.show.right_axis):
                ticks.append(f"{_p((W, y))} -- {_p((W + 0.1, y))}")
                with part("axis", "tick_labels", "right_axis"):
                    out.append(rf"\node[font=\tiny, anchor=west] at {_p((W + 0.12, y))} {{{self.fmt(z)}}};")
            z += s.zstep
        dstep, conv = self.dist_step()
        unit = self.dist_unit()[0]
        d = 0.0
        while d <= s.L * conv + 1e-9:
            x = d / conv * s.sx
            ticks.append(f"{_p((x, 0))} -- {_p((x, -0.1))}")
            with part("axis", "tick_labels"):
                out.append(rf"\node[font=\tiny, anchor=north] at {_p((x, -0.12))} {{{self.fmt(round(d, 6))}}};")
            d += dstep
        with part("axis", "ticks"):
            out.append(r"\draw[line width=0.5pt] " + " ".join(ticks) + ";")
        with part("axis", "elevation_axis"):
            out.append(rf"\node[font=\scriptsize, rotate=90, anchor=south] at {_p((-0.85, H / 2))} "
                       rf"{{{self.w['elevation']} ({zu})}};")
        with part("axis", "distance_axis"):
            out.append(rf"\node[font=\scriptsize, anchor=north] at {_p((W / 2, -0.42))} "
                       rf"{{{self.w['distance']} ({unit})}};")
        a, b = safe_text(spec.start_label, 12), safe_text(spec.end_label, 12)
        if s.azimuth is not None:
            a += rf" \footnotesize({compass(s.azimuth + 180)})"
            b += rf" \footnotesize({compass(s.azimuth)})"
        with part("ends", "start_label"):
            out.append(rf"\node[font=\bfseries, anchor=south west] at {_p((0, H + 0.05))} {{{a}}};")
        with part("ends", "end_label"):
            out.append(rf"\node[font=\bfseries, anchor=south east] at {_p((W, H + 0.05))} {{{b}}};")
        if spec.title or spec.location:
            text = safe_text(spec.title or "", 80)
            if spec.location:
                text += (r" \quad " if text else "") + rf"{{\normalfont\footnotesize {safe_text(spec.location, 80)}}}"
            with part("title"):
                out.append(rf"\node[font=\bfseries, anchor=south] at {_p((W / 2, H + 0.5))} {{{text}}};")

    def notes(self) -> float:
        s, spec, out = self.s, self.spec, self.out
        y = -0.95
        parts = []
        if wanted("exaggeration", spec.show.exaggeration):
            parts.append(rf"{self.w['ve']} $\times${self.fmt(round(s.ve, 2))}")
            parts.append(rf"{self.w['hscale']} 1:{self.fmt(nice(s.hscale) if abs(nice(s.hscale) - s.hscale) < 0.005 * s.hscale else round(s.hscale))}, "
                         rf"{self.w['vscale']} 1:{self.fmt(round(s.vscale))}")
        if wanted("scale_bar", spec.show.scale_bar):
            unit, conv = self.dist_unit()
            target = s.L * conv / 4
            length = nice(target, "down")
            cm = length / conv * s.sx
            x0 = 0.0
            with part("scale_bar"):
                out.append(rf"\draw[line width=0.4pt] {_p((x0, y))} rectangle {_p((x0 + cm, y - 0.08))};")
                out.append(Ink(rf"\fill {_p((x0, y))} rectangle {_p((x0 + cm / 2, y - 0.08))};"))
                out.append(rf"\node[font=\tiny, anchor=north] at {_p((x0, y - 0.1))} {{0}};")
                out.append(rf"\node[font=\tiny, anchor=north] at {_p((x0 + cm, y - 0.1))} {{{self.fmt(length)} {unit}}};")
            if parts:
                with part("exaggeration"):
                    out.append(rf"\node[font=\tiny, anchor=west] at {_p((x0 + cm + 0.6, y - 0.04))} "
                               rf"{{{'; '.join(parts)}}};")
            return y - 0.45
        if parts:
            with part("exaggeration"):
                out.append(rf"\node[font=\tiny, anchor=west] at {_p((0, y))} {{{'; '.join(parts)}}};")
            return y - 0.3
        return y + 0.3

    def legend(self, top: float) -> None:
        s, spec, out = self.s, self.spec, self.out
        entries: List[Tuple[str, Any]] = []
        show_geo = s.geology and "geology" not in self.blank and "depth" not in self.blank
        names: List[str] = []
        if s.n:
            facts_units = []
            if show_geo:
                for k in range(s.n):
                    for b in range(s.nblocks):
                        if b in s.unknown_blocks:
                            continue
                        lo, hi = s.unit_interval(b, k, slice(None))
                        if np.any(hi - lo > 1e-6):
                            facts_units.append(k)
                            break
                for d in spec.dykes + spec.bodies:
                    k = s.index[d.unit]
                    if k not in facts_units:
                        facts_units.append(k)
            else:
                seen = {v for _, _, v in s.surface_runs()}
                facts_units = [k for k in range(s.n) if s.names[k] in seen] or list(range(s.n))
            for k in sorted(set(facts_units), reverse=True):
                entries.append(("unit", k))
        elif s.map_units:
            names = s.map_units
            for v in names:
                entries.append(("map", v))
        if show_geo and any(u.unconformity for u in spec.units):
            entries.append(("unconformity", None))
        if s.faults and "geology" not in self.blank:
            entries.append(("fault", None))
        if not entries:
            return
        def chars(kind, key) -> int:
            if kind == "unit":
                u = spec.units[key]
                return len(u.name) + 1 + len(u.label or (u.lithology or "")) + (len(u.age) + 3 if u.age else 0)
            return len(str(key)) if kind == "map" else 12
        longest = max(chars(kind, key) for kind, key in entries)
        cell = min(max(self.Wf, 8), max(3.2, 1.0 + 0.155 * longest))
        per_row = max(1, int(max(self.Wf, 8) // cell))
        with part("legend", "legend_title"):
            out.append(rf"\node[font=\scriptsize\bfseries, anchor=north west] at {_p((0, top))} {{{self.w['legend']}}};")
        y = top - 0.45
        for i, (kind, key) in enumerate(entries):
            with part("legend", *(self.unit_names(key) if kind == "unit" else [key if kind == "map" else {"fault": "faults"}.get(kind, kind)])):
                r, c = divmod(i, per_row)
                x = c * cell
                yy = y - r * 0.55
                bx0, by0, bx1, by1 = x, yy - 0.4, x + 0.7, yy
                ym = (by0 + by1) / 2
                if kind in ("unit", "map"):
                    col = self.colors[key] if kind == "unit" else self.unit_color(key)
                    out.append(rf"\begin{{scope}}\clip {_p((bx0, by0))} rectangle {_p((bx1, by1))};")
                    out.extend(ground(col, rf"{_p((bx0, by0))} rectangle {_p((bx1, by1))}"))
                    if kind == "unit" and spec.units[key].lithology:
                        lith = spec.units[key].lithology
                        out.extend(texture(pattern(lith, bx0, by0, bx1, by1, symbols=spec.symbols, seed=1),
                                           "white" if lith in ("coal", "lignite") else "black!80"))
                    out.append(r"\end{scope}")
                    out.append(Ink(rf"\draw[line width=0.4pt] {_p((bx0, by0))} rectangle {_p((bx1, by1))};"))
                    if kind == "unit":
                        u = spec.units[key]
                        text = rf"\textbf{{{safe_text(u.name, 20)}}}"
                        if u.label:
                            text += " " + safe_text(u.label, 60)
                        elif u.lithology:
                            text += " " + name_of(u.lithology, self.lang).lower()
                        if u.age:
                            text += rf" \textit{{({safe_text(u.age, 40)})}}"
                    else:
                        text = safe_text(key, 40)
                elif kind == "fault":
                    out.append(rf"\draw[{FAULT_COLOR}, line width=1.4pt] {_p((bx0 + 0.15, by0))} -- "
                               rf"{_p((bx1 - 0.15, by1))};")
                    text = self.w["fault"]
                else:
                    out.append(rf"\draw[line width=1.1pt, decorate, decoration={{snake, amplitude=0.5pt, "
                               rf"segment length=4pt}}] {_p((bx0, ym))} -- {_p((bx1, ym))};")
                    text = self.w["unconformity"]
                out.append(rf"\node[anchor=west, font=\scriptsize, align=flush left, text width={_f(cell - 0.95)}cm, inner sep=0] at "
                           rf"{_p((bx1 + 0.12, ym))} {{{text}}};")


@register
class CrossSectionTool(BaseTool):
    name = "cross_section"
    reads_tikz = True
    aliases = ("topographic_profile", "geological_cross_section", "geological_section", "geologic_cross_section",
               "topo_profile", "elevation_profile", "coupe_geologique", "profil_topographique")
    domain = "geology"
    layout_strategy = "width"
    layout_width_field = "width"
    layout_height_field = "height"
    summary = ("Topographic profiles and geological cross-sections, built from what is given: points or a DEM for "
               "the profile; contacts with dips, faults, unconformities, dykes and wells for the section; or a "
               "vector geological map that the tool reads along the line")
    spec_model = CrossSectionSpec

    def to_tikz(self, spec: Any) -> str:
        return _Draw(self.validate(spec)).draw()

    def facts(self, spec: Any) -> Dict[str, Any]:
        return facts(self.validate(spec))
