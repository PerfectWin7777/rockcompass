"""The ``geometry2d`` tool: plane geometry computed with NumPy and drawn with plain TikZ."""

import math
import re
from typing import Any, Dict, List, Optional, Set, Tuple

import numpy as np

from ...drafting.drawing import text_size
from ...registry import register
from ...style import Parts, part, wanted
from ...render.escape import math_label, safe_mixed
from ...words import decimal
from .._axis import _crosses
from .._base import BaseTool
from . import engine as g
from . import schema as s

_SIDES = {
    "right": 0, "above right": 45, "above": 90, "above left": 135,
    "left": 180, "below left": 225, "below": 270, "below right": 315,
}


def _n(value: float) -> str:
    text = f"{float(value):.4f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


def _xy(p: np.ndarray) -> str:
    return f"({_n(p[0])},{_n(p[1])})"


def _math(text: str) -> str:
    return math_label(text)


def _point_name(name: str) -> str:
    """``A`` stays ``A``; ``A1`` becomes ``A_{1}``."""
    match = re.fullmatch(r"([A-Za-z]+)(\d+)('*)", name)
    if match:
        return f"{match.group(1)}_{{{match.group(2)}}}{match.group(3)}"
    return name


def _style(style: s.Style, extra: Optional[List[str]] = None) -> str:
    options = [style.color, style.thickness]
    if style.line != "solid":
        options.append(style.line)
    if isinstance(style, s.FillStyle):
        if style.fill:
            options += [f"fill={style.fill}", f"fill opacity={style.opacity:g}"]
        if style.hatch:
            options += [f"pattern={style.hatch}", f"pattern color={style.color}"]
    return ", ".join(options + (extra or []))


class _Drawing:
    def __init__(self, spec: s.GeometrySpec) -> None:
        self.spec = spec
        self.config = spec.config
        self.scene: g.Scene = spec._scene
        self.cm = 1 / self.config.scale  # one centimetre in figure units
        self.window = self._window()

    # -- geometry helpers ---------------------------------------------------
    def P(self, name: str) -> np.ndarray:
        return self.scene.points[name]

    def _window(self) -> Tuple[float, float, float, float]:
        if self.config.window:
            (x0, y0), (x1, y1) = self.config.window
            return (x0, y0, x1, y1)
        xs: List[float] = []
        ys: List[float] = []

        def add(p):
            xs.append(float(p[0]))
            ys.append(float(p[1]))

        for st in self.spec.steps:
            for name in _referenced_points(st):
                add(self.P(name))
            if isinstance(st, s.DrawCirclesStep):
                for name in st.circles:
                    c = self.scene.circles[name]
                    add(c.c - c.r)
                    add(c.c + c.r)
            if isinstance(st, (s.DrawArcStep, s.DrawSectorStep)):
                o = self.P(st.center)
                r = g.distance(o, self.P(st.start))
                add(o - r)
                add(o + r)
        if not xs:
            for p in self.scene.points.values():
                add(p)
        if not xs:
            return (-1, -1, 1, 1)
        span = max(max(xs) - min(xs), max(ys) - min(ys), 1.0)
        margin = 0.12 * span + 0.4 * self.cm
        return (min(xs) - margin, min(ys) - margin, max(xs) + margin, max(ys) + margin)

    # -- label placement ----------------------------------------------------
    def _incident_directions(self) -> Dict[str, List[float]]:
        """Directions (degrees) of the drawn lines leaving each point, to keep labels off them."""
        found: Dict[str, List[float]] = {name: [] for name in self.scene.points}
        self.on_side: Set[str] = set()
        self.room: Dict[str, float] = {}                 # half the angle that is free around a point, where its name goes

        def edge(a: str, b: str) -> None:
            pa, pb = self.P(a), self.P(b)
            if g.distance(pa, pb) > g.EPS:
                found[a].append(g.direction_deg(pb - pa))
                found[b].append(g.direction_deg(pa - pb))
                for name, p in self.scene.points.items():              # a point on the side: a midpoint, the foot of a height
                    along = float((p - pa) @ (pb - pa)) / g.distance(pa, pb) ** 2
                    if name not in (a, b) and 1e-6 < along < 1 - 1e-6 and g.distance(p, pa + along * (pb - pa)) < 1e-6:
                        found[name] += [g.direction_deg(pb - pa), g.direction_deg(pa - pb)]
                        self.on_side.add(name)

        for st in self.spec.steps:
            if isinstance(st, s.DrawSegmentsStep):
                for a, b in st.segments:
                    edge(a, b)
            elif isinstance(st, s.DrawVectorsStep):
                for a, b in st.vectors:
                    edge(a, b)
            elif isinstance(st, s.DrawPolygonStep):
                for i, a in enumerate(st.vertices):
                    edge(a, st.vertices[(i + 1) % len(st.vertices)])
            elif isinstance(st, s.DrawRaysStep):
                for a, b in st.rays:
                    found[a].append(g.direction_deg(self.P(b) - self.P(a)))
                    found[b] += [g.direction_deg(self.P(b) - self.P(a)), g.direction_deg(self.P(a) - self.P(b))]
            elif isinstance(st, s.DrawLinesStep):
                for name in st.lines:
                    line = self.scene.lines[name]
                    for point_name, p in self.scene.points.items():
                        if abs(g.cross(p - line.p, line.d)) < 1e-6:
                            found[point_name] += [g.direction_deg(line.d), g.direction_deg(-line.d)]
            elif isinstance(st, s.DrawCirclesStep):
                for name in st.circles:
                    c = self.scene.circles[name]
                    for point_name, p in self.scene.points.items():
                        if abs(g.distance(p, c.c) - c.r) < 1e-6:
                            tangent = g.rotate(p - c.c, 90)
                            found[point_name] += [g.direction_deg(tangent), g.direction_deg(-tangent)]
                        if g.distance(p, c.c) < 1e-9:
                            pass
            elif isinstance(st, (s.MarkAngleStep, s.MarkRightAngleStep)):
                a, o, b = st.angle
                u = g.direction_deg(self.P(a) - self.P(o))
                v = g.direction_deg(self.P(b) - self.P(o))
                found[o].append(_mid_angle(u, v))
        if self.config.axes:                                                     # the axes cross the names too
            for name, p in self.scene.points.items():
                if abs(p[1]) < 1e-9:
                    found[name] += [0.0, 180.0] + ([270.0] if abs(p[0]) > 1e-9 else [])          # the numbers are below
                if abs(p[0]) < 1e-9:
                    found[name] += [90.0, 270.0] + ([180.0] if abs(p[1]) > 1e-9 else [])          # and on the left
        return found

    def label_angle(self, name: str, drawn: List[str], directions: Dict[str, List[float]]) -> float:
        taken = sorted(d % 360 for d in directions.get(name, []))

        def outside(angle: float) -> float:
            """How much a direction leaves the figure."""
            away = self.P(name) - (np.mean([self.P(n) for n in drawn], axis=0) if drawn else np.zeros(2))
            return round(float(away @ np.array([math.cos(math.radians(angle)), math.sin(math.radians(angle))])), 6)

        if taken:
            if len(taken) == 1:
                return (taken[0] + 180) % 360
            best, best_gap = 0.0, -1.0
            for i, d in enumerate(taken):
                nxt = taken[(i + 1) % len(taken)] + (360 if i == len(taken) - 1 else 0)
                middle = (d + (nxt - d) / 2) % 360
                if nxt - d > best_gap + 1e-6 or (name in self.on_side and nxt - d > best_gap - 1e-6 and outside(middle) > outside(best)):
                    best_gap, best = nxt - d, middle
            self.room[name] = best_gap / 2
            return best
        centre = np.mean([self.P(n) for n in drawn], axis=0) if drawn else np.zeros(2)
        away = self.P(name) - centre
        return g.direction_deg(away) if np.hypot(*away) > 1e-6 else 45.0

    def label_shift(self, name: str, theta: float, text: str) -> float:
        """How far (pt) the name of a point goes from it, so that its corners stay between the lines around it."""
        room = self.room.get(name, 90.0)
        if room >= 89:
            return 1.5
        a, b = (0.5 * 28.45 * v for v in text_size(re.sub(r"[_^{}]", "", text), "\\normalsize"))
        a, b = a - 1.1, min(b, 3.6)                      # the ink: no side bearing, no line spacing
        ux, uy = math.cos(math.radians(theta)), math.sin(math.radians(theta))
        reach = min((a + 1.5) / abs(ux) if abs(ux) > 1e-9 else 1e9, (b + 1.5) / abs(uy) if abs(uy) > 1e-9 else 1e9)
        slope = math.tan(math.radians(room))
        centre = max(abs(y * ux - x * uy) / slope - (x * ux + y * uy) for x in (-a, a) for y in (-b, b))
        return min(max(1.5, centre + 0.8 - reach), 12.0)

    # -- output -------------------------------------------------------------
    def tikz(self) -> str:
        out = Parts([f"\\begin{{tikzpicture}}[scale={_n(self.config.scale)}, line cap=round, line join=round, "
                     f">={{Stealth[length=2.4mm]}}]"])
        for line in self._background():
            out.plain(line)
        drawn_points = [n for st in self.spec.steps if isinstance(st, s.DrawPointsStep) for n in st.points]
        directions = self._incident_directions()
        for st in self.spec.steps:
            method = getattr(self, "_" + st.type, None)
            if method is not None:
                kind = st.type.split("_", 1)[-1]
                with part({"text": "notes", "segment": "segment_labels", "equal": "equal_marks"}.get(kind, kind)):
                    for line in method(st, drawn_points, directions) if st.type == "draw_points" else method(st):
                        out.plain(line)
        out.append("\\end{tikzpicture}")
        return "\n".join(out)

    def _background(self) -> List[str]:
        x0, y0, x1, y1 = self.window
        lines = Parts()
        if wanted("grid", self.config.grid):
            with part("grid"):
                lines.append(
                    f"  \\draw[gray!25, very thin, step=1] ({math.floor(x0)},{math.floor(y0)}) grid ({math.ceil(x1)},{math.ceil(y1)});"
                )
        if wanted("axes", self.config.axes):
            with part("axes"):
                if x0 <= 0 <= x1:
                    lines.append(f"  \\draw[->, gray!70!black] (0,{_n(y0)}) -- (0,{_n(y1)}) node[above] {{$y$}};")
                if y0 <= 0 <= y1:
                    lines.append(f"  \\draw[->, gray!70!black] ({_n(x0)},0) -- ({_n(x1)},0) node[right] {{$x$}};")
            with part("axes", "ticks"):
                if x1 - x0 <= 30 and y0 <= 0 <= y1:
                    for k in range(math.ceil(x0), math.floor(x1) + 1):
                        if k:
                            lines.append(f"  \\draw[gray!70!black] ({k},{_n(-0.06 * self.cm)}) -- ({k},{_n(0.06 * self.cm)}) "
                                         f"node[below=2pt, font=\\scriptsize] {{${k}$}};")
                if y1 - y0 <= 30 and x0 <= 0 <= x1:
                    for k in range(math.ceil(y0), math.floor(y1) + 1):
                        if k:
                            lines.append(f"  \\draw[gray!70!black] ({_n(-0.06 * self.cm)},{k}) -- ({_n(0.06 * self.cm)},{k}) "
                                         f"node[left=2pt, font=\\scriptsize] {{${k}$}};")
            named = any(isinstance(st, s.DrawPointsStep) and st.labels and any(float(np.hypot(*self.P(n))) < 1e-9 for n in st.points)
                        for st in self.spec.steps)                                  # the origin has its name already
            if x0 <= 0 <= x1 and y0 <= 0 <= y1 and not named:
                with part("O"):
                    lines.append("  \\node[below left, font=\\scriptsize] at (0,0) {$O$};")
        return lines

    # -- drawing steps ------------------------------------------------------
    def _draw_points(self, st: s.DrawPointsStep, drawn: List[str], directions) -> List[str]:
        out = Parts()
        for name in st.points:
            with part(name):
                p = self.P(name)
                out.append(f"  \\fill[{st.color}] {_xy(p)} circle[radius={_n(0.045 * self.cm)}];")
                if st.labels:
                    side = st.positions.get(name)
                    theta = _SIDES.get(side, None) if side else None
                    text = _math(st.names.get(name, _point_name(name)))
                    lift = 1.5
                    if theta is None:
                        theta = self.label_angle(name, drawn, directions)
                        lift = self.label_shift(name, theta, text)
                    out.append(f"  \\node[{st.color}, anchor={_n((theta + 180) % 360)}, shift={{({_n(theta)}:{_n(lift)}pt)}}, "
                               f"inner sep=1.5pt] at {_xy(p)} {{{text}}};")
        return out

    def _draw_segments(self, st: s.DrawSegmentsStep) -> List[str]:
        out = Parts()
        for a, b in st.segments:
            with part(a + b):
                out.append(f"  \\draw[{_style(st.style)}] {_xy(self.P(a))} -- {_xy(self.P(b))};")
        return out

    def _draw_polygon(self, st: s.DrawPolygonStep) -> List[str]:
        path = " -- ".join(_xy(self.P(n)) for n in st.vertices)
        command = "\\filldraw" if (st.style.fill or st.style.hatch) else "\\draw"
        with part("".join(st.vertices)):
            return Parts([f"  {command}[{_style(st.style)}] {path} -- cycle;"])

    def _draw_lines(self, st: s.DrawLinesStep) -> List[str]:
        out = Parts()
        for name in st.lines:
            with part(name):
                piece = g.clip_line(self.scene.lines[name], self.window)
                if piece is None:
                    continue
                a, b = sorted(piece, key=lambda p: (round(p[0], 9), p[1]))
                label = f" node[pos=0.96, above, sloped] {{{_math(st.labels[name])}}}" if name in st.labels else ""
                out.append(f"  \\draw[{_style(st.style)}] {_xy(a)} -- {_xy(b)}{label};")
        return out

    def _draw_rays(self, st: s.DrawRaysStep) -> List[str]:
        out = Parts()
        for a, b in st.rays:
            with part(a + b):
                piece = g.clip_ray(self.P(a), self.P(b), self.window)
                if piece is not None:
                    out.append(f"  \\draw[{_style(st.style)}] {_xy(piece[0])} -- {_xy(piece[1])};")
        return out

    def _draw_circles(self, st: s.DrawCirclesStep) -> List[str]:
        out = Parts()
        command = "\\filldraw" if (st.style.fill or st.style.hatch) else "\\draw"
        for name in st.circles:
            with part(name):
                c = self.scene.circles[name]
                out.append(f"  {command}[{_style(st.style)}] {_xy(c.c)} circle[radius={_n(c.r)}];")
                if name in st.labels:
                    p = c.c + c.r * np.array([math.cos(math.radians(40)), math.sin(math.radians(40))])
                    out.append(f"  \\node[{st.style.color}, anchor=220, inner sep=2pt] at {_xy(p)} {{{_math(st.labels[name])}}};")
        return out

    def _arc_angles(self, st) -> Tuple[np.ndarray, float, float, float]:
        o, a, b = self.P(st.center), self.P(st.start), self.P(st.end)
        start = g.direction_deg(a - o)
        end = g.direction_deg(b - o)
        if end <= start:
            end += 360
        return o, g.distance(o, a), start, end

    def _draw_arc(self, st: s.DrawArcStep) -> List[str]:
        o, r, a0, a1 = self._arc_angles(st)
        begin = o + r * np.array([math.cos(math.radians(a0)), math.sin(math.radians(a0))])
        return Parts([f"  \\draw[{_style(st.style)}] {_xy(begin)} arc[start angle={_n(a0)}, end angle={_n(a1)}, radius={_n(r)}];"])

    def _draw_sector(self, st: s.DrawSectorStep) -> List[str]:
        o, r, a0, a1 = self._arc_angles(st)
        begin = o + r * np.array([math.cos(math.radians(a0)), math.sin(math.radians(a0))])
        return Parts([f"  \\filldraw[{_style(st.style)}] {_xy(o)} -- {_xy(begin)} "
                f"arc[start angle={_n(a0)}, end angle={_n(a1)}, radius={_n(r)}] -- cycle;"])

    def _draw_vectors(self, st: s.DrawVectorsStep) -> List[str]:
        out = Parts()
        for i, (a, b) in enumerate(st.vectors):
            with part(a + b, *([st.labels[i]] if st.labels and st.labels[i] else [])):
                pa, pb = self.P(a), self.P(b)
                out.append(f"  \\draw[->, {_style(st.style)}] {_xy(pa)} -- {_xy(pb)};")
                if st.labels and st.labels[i]:
                    normal = g.rotate((pb - pa) / g.distance(pa, pb), 90)
                    theta = g.direction_deg(normal)
                    out.append(f"  \\node[{st.style.color}, anchor={_n((theta + 180) % 360)}, inner sep=2pt] at "
                               f"{_xy((pa + pb) / 2)} {{{_math(st.labels[i])}}};")
        return out

    def _mark_angle(self, st: s.MarkAngleStep) -> List[str]:
        a, o, b = (self.P(n) for n in st.angle)
        u, v = g.direction_deg(a - o), g.direction_deg(b - o)
        start, sweep = _short_arc(u, v)
        with part("".join(st.angle)):
            r = st.radius * self.cm
            out = Parts()
            if st.fill:
                first = o + r * _unit(start)
                out.append(f"  \\fill[{st.fill}, opacity=0.35] {_xy(o)} -- {_xy(first)} "
                           f"arc[start angle={_n(start)}, end angle={_n(start + sweep)}, radius={_n(r)}] -- cycle;")
            for k in range(st.arcs):
                rk = r + k * 0.07 * self.cm
                first = o + rk * _unit(start)
                out.append(f"  \\draw[{st.color}] {_xy(first)} arc[start angle={_n(start)}, end angle={_n(start + sweep)}, "
                           f"radius={_n(rk)}];")
            if st.label:
                text = f"{decimal(g.fmt(g.angle_at(a, o, b), self.config.decimals))}^\\circ" if st.label == "measure" else st.label
                middle = start + sweep / 2
                where = o + (r + (st.arcs - 1) * 0.07 * self.cm + 0.12 * self.cm) * _unit(middle)
                out.append(f"  \\node[{st.color}, anchor={_n((middle + 180) % 360)}, inner sep=1pt, font=\\small, "
                           f"fill=white, fill opacity=0.8, text opacity=1] at {_xy(where)} "
                           f"{{{_math(text)}}};")
        return out

    def _mark_right_angle(self, st: s.MarkRightAngleStep) -> List[str]:
        a, o, b = (self.P(n) for n in st.angle)
        size = st.size * self.cm
        u = (a - o) / g.distance(a, o) * size
        v = (b - o) / g.distance(b, o) * size
        return Parts([f"  \\draw[{st.color}] {_xy(o + u)} -- {_xy(o + u + v)} -- {_xy(o + v)};"])

    def _mark_equal(self, st: s.MarkEqualStep) -> List[str]:
        out = Parts()
        for a, b in st.segments:
            pa, pb = self.P(a), self.P(b)
            d = (pb - pa) / g.distance(pa, pb)
            normal = g.rotate(d, 90) * 0.09 * self.cm
            middle = (pa + pb) / 2
            for k in range(st.ticks):
                shift = (k - (st.ticks - 1) / 2) * 0.06 * self.cm * d
                c = middle + shift
                with part(a + b):
                    out.append(f"  \\draw[{st.color}, semithick] {_xy(c - normal)} -- {_xy(c + normal)};")
        return out

    def _drawn_lines(self) -> List[List[Tuple[float, float]]]:
        """Every line of the figure as a polyline, in units of the figure."""
        out: List[List[Any]] = []
        for st in self.spec.steps:
            if isinstance(st, (s.DrawSegmentsStep, s.DrawVectorsStep)):
                out += [[self.P(a), self.P(b)] for a, b in (st.segments if isinstance(st, s.DrawSegmentsStep) else st.vectors)]
            elif isinstance(st, s.DrawPolygonStep):
                out.append([self.P(n) for n in (*st.vertices, st.vertices[0])])
            elif isinstance(st, s.DrawLinesStep):
                out += [piece for piece in (g.clip_line(self.scene.lines[n], self.window) for n in st.lines) if piece is not None]
            elif isinstance(st, s.DrawRaysStep):
                out += [piece for piece in (g.clip_ray(self.P(a), self.P(b), self.window) for a, b in st.rays) if piece is not None]
            elif isinstance(st, s.DrawCirclesStep):
                for name in st.circles:
                    c = self.scene.circles[name]
                    out.append([(c.c[0] + c.r * math.cos(math.pi * k / 36), c.c[1] + c.r * math.sin(math.pi * k / 36)) for k in range(73)])
        return [[(float(p[0]), float(p[1])) for p in line] for line in out]

    def _clear_place(self, pa, pb, normal, lift: float, text: str):
        """Where a text goes along a segment so that no line crosses it: the middle, else a little further, else the
        other side."""
        w, h = (self.cm * v for v in text_size(text, "\\small"))
        w, h = 0.9 * w, 0.75 * h
        gap = self.cm * (lift + 1.5) * 2.54 / 72.27
        lines = self._drawn_lines()
        for side in (normal, -normal):
            for t in (0.5, 0.58, 0.42, 0.66, 0.34, 0.74, 0.26):
                p = pa + t * (pb - pa)
                reach = min(w / 2 / abs(side[0]) if abs(side[0]) > 1e-9 else 1e9, h / 2 / abs(side[1]) if abs(side[1]) > 1e-9 else 1e9)
                away = w / 2 * abs(side[0]) + h / 2 * abs(side[1]) + 0.6 * gap          # its corners off the segment
                away = max(away, gap + reach)
                c = p + away * side
                box = (c[0] - w / 2, c[1] - h / 2, c[0] + w / 2, c[1] + h / 2)
                if not any(_crosses(line, box, 0.0) for line in lines):
                    return p, side, (away - reach) * 72.27 / 2.54 / self.cm - 1.5
        return (pa + pb) / 2, normal, lift

    def _label_segment(self, st: s.LabelSegmentStep) -> List[str]:
        pa, pb = self.P(st.segment[0]), self.P(st.segment[1])
        d = (pb - pa) / g.distance(pa, pb)
        left = g.rotate(d, 90)
        if st.side in ("above", "below"):
            upward = left if left[1] > 1e-9 or (abs(left[1]) <= 1e-9 and left[0] < 0) else -left
            normal = upward if st.side == "above" else -upward
        else:
            normal = left if st.side == "left" else -left
        if st.text == "length":
            text = decimal(g.fmt(g.distance(pa, pb), self.config.decimals))
            if self.config.unit:
                text += f"\\,\\mathrm{{{self.config.unit}}}"
        else:
            text = st.text
        # a wide label beside a sloping segment needs room for its far corner
        slope = abs(d[0] * d[1])
        lift = 2 + 6 * slope
        at, normal, lift = self._clear_place(pa, pb, normal, lift, text)
        theta = g.direction_deg(normal)
        with part("".join(st.segment)):
            return Parts([f"  \\node[{st.color}, anchor={_n((theta + 180) % 360)}, shift={{({_n(theta)}:{_n(lift)}pt)}}, "
                    f"inner sep=1.5pt, font=\\small] at {_xy(at)} {{{_math(text)}}};"])

    def _text(self, st: s.TextStep) -> List[str]:
        at = self.P(st.at) if isinstance(st.at, str) else g.point(st.at)
        return Parts([f"  \\node[{st.color}, anchor={st.anchor}] at {_xy(at)} {{{safe_mixed(st.text)}}};"])

    # -- facts ----------------------------------------------------------------
    def facts(self) -> Dict[str, Any]:
        r = lambda v: round(float(v), 4) + 0.0  # noqa: E731
        sc = self.scene
        facts: Dict[str, Any] = {
            "points": {name: [r(p[0]), r(p[1])] for name, p in sc.points.items()},
        }
        if sc.lines:
            facts["lines"] = {name: line.equation(4) for name, line in sc.lines.items()}
        if sc.circles:
            facts["circles"] = {
                name: {"center": [r(c.c[0]), r(c.c[1])], "radius": r(c.r),
                       "circumference": r(2 * math.pi * c.r), "area": r(math.pi * c.r ** 2)}
                for name, c in sc.circles.items()
            }
        segments: Dict[str, float] = {}
        polygons, angles, vectors = [], {}, {}
        for st in self.spec.steps:
            pairs = []
            if isinstance(st, (s.DrawSegmentsStep, s.MarkEqualStep)):
                pairs = st.segments
            elif isinstance(st, s.LabelSegmentStep):
                pairs = [st.segment]
            for a, b in pairs:
                segments[a + b] = r(g.distance(self.P(a), self.P(b)))
            if isinstance(st, s.DrawPolygonStep):
                pts = [self.P(n) for n in st.vertices]
                perimeter = sum(g.distance(p, pts[(i + 1) % len(pts)]) for i, p in enumerate(pts))
                polygons.append({"vertices": "".join(st.vertices), "perimeter": r(perimeter),
                                 "area": r(g.polygon_area(pts))})
            if isinstance(st, (s.MarkAngleStep, s.MarkRightAngleStep)):
                angles["".join(st.angle)] = r(g.angle_at(*(self.P(n) for n in st.angle)))
            if isinstance(st, s.DrawVectorsStep):
                for a, b in st.vectors:
                    d = self.P(b) - self.P(a)
                    vectors[a + b] = [r(d[0]), r(d[1])]
        for key, value in (("segments", segments), ("polygons", polygons), ("angles", angles), ("vectors", vectors)):
            if value:
                facts[key] = value
        return facts


def _unit(degrees: float) -> np.ndarray:
    return np.array([math.cos(math.radians(degrees)), math.sin(math.radians(degrees))])


def _short_arc(u: float, v: float) -> Tuple[float, float]:
    """Start and sweep (both in degrees, sweep in [0, 180]) of the short arc between two directions."""
    sweep = (v - u) % 360
    if sweep <= 180:
        return u, sweep
    return v, 360 - sweep


def _mid_angle(u: float, v: float) -> float:
    start, sweep = _short_arc(u, v)
    return (start + sweep / 2) % 360


def _referenced_points(st) -> List[str]:
    if isinstance(st, s.DrawPointsStep):
        return list(st.points)
    if isinstance(st, (s.DrawSegmentsStep, s.MarkEqualStep)):
        return [n for pair in st.segments for n in pair]
    if isinstance(st, s.DrawVectorsStep):
        return [n for pair in st.vectors for n in pair]
    if isinstance(st, s.DrawRaysStep):
        return [n for pair in st.rays for n in pair]
    if isinstance(st, s.DrawPolygonStep):
        return list(st.vertices)
    if isinstance(st, (s.DrawArcStep, s.DrawSectorStep)):
        return [st.center, st.start, st.end]
    if isinstance(st, (s.MarkAngleStep, s.MarkRightAngleStep)):
        return list(st.angle)
    if isinstance(st, s.LabelSegmentStep):
        return list(st.segment)
    if isinstance(st, s.TextStep) and isinstance(st.at, str):
        return [st.at]
    return []


@register
class Geometry2DTool(BaseTool):
    name = "geometry2d"
    reads_tikz = True
    aliases = ("geometry", "geometry_2d", "plane_geometry")
    domain = "mathematics"
    summary = "Plane geometry constructions (points, lines, circles, triangles, transformations) with measures."
    spec_model = s.GeometrySpec

    def to_tikz(self, spec: s.GeometrySpec) -> str:
        return _Drawing(spec).tikz()

    def facts(self, spec: s.GeometrySpec) -> Dict[str, Any]:
        return _Drawing(spec).facts()
