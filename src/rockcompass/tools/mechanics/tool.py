"""The ``mechanics`` tool: free-body diagrams, pulleys and ropes, inclines, springs, beams and supports,
projectiles and orbits, with the physics computed (rope tangents, force components and resultants,
support reactions, trajectories)."""

import math
import re
from typing import Any, Dict, List, Optional

import numpy as np

from ...registry import register
from ...style import Parts, part, symbol_name, wanted
from ...render.escape import math_label, safe_math, safe_mixed
from ...words import decimal, word
from .._base import BaseTool
from . import schema as s
from .construct import Block, Incline, Round, VectorObj
from .geometry import Vec, angle_of, direction, fmt, hatch, unit, v
from .statics import SIDE_PUSH, support_side

KIND_COLORS = {"force": "red!80!black", "velocity": "blue!75!black", "acceleration": "green!50!black", "other": "black"}
ARROW = "-{Stealth[length=2.6mm, width=1.8mm]}"


#: The sides of a point where its name can go, in degrees.
SIDES = {"above": 90, "below": -90, "left": 180, "right": 0, "above left": 135, "above right": 45, "below left": -135,
         "below right": -45}


def _n(x: float) -> str:
    return fmt(float(x), 4)


def _xy(p: Vec) -> str:
    return f"({_n(p[0])},{_n(p[1])})"


def _math(text: Optional[str]) -> str:
    """A name such as ``m``, ``\\vec{P}`` or ``T_1``: written in math mode. Text with dollars is kept as given."""
    if not text:
        return ""
    if "$" in text:
        return safe_mixed(text)
    return math_label(text)


def _text(text: Optional[str]) -> str:
    return safe_mixed(text) if text else ""


def _hatch_lines(a: Vec, b: Vec, side: Vec, color: str = "black") -> List[str]:
    strokes = hatch(a, b, side)
    if not strokes:
        return []
    path = " ".join(f"{_xy(p)} -- {_xy(q)}" for p, q in strokes)
    return [f"  \\draw[{color}, thin] {path};", f"  \\draw[{color}, thick] {_xy(a)} -- {_xy(b)};"]


def _label_anchor(d: Vec) -> str:
    """The anchor that puts a node beyond the end of a vector pointing along d."""
    return _n((angle_of(d) + 180) % 360)


def _crosses(a: Vec, b: Vec, box: Any) -> bool:
    """Whether the segment ab enters the box (Liang-Barsky)."""
    t0, t1 = 0.0, 1.0
    for k in (0, 1):
        d, low, high = float(b[k] - a[k]), box[k] - float(a[k]), box[k + 2] - float(a[k])
        if abs(d) < 1e-12:
            if low > 0 or high < 0:
                return False
            continue
        t0, t1 = max(t0, min(low / d, high / d)), min(t1, max(low / d, high / d))
    return t0 < t1


def _names(st: Any) -> List[str]:
    """What a step answers to: its kind (``vector``), its ``id`` and the symbol of its label."""
    names = ["center_of_mass" if st.type == "center_of_mass" else "notes" if st.type == "text" else st.type]
    if st.type == "vector":
        names = ["vectors", st.kind] if st.kind != "other" else ["vectors"]
    own = getattr(st, "id", None)
    if own and str(own) != names[-1]:
        names.append(str(own))
    label = getattr(st, "label", None)
    if label and st.type != "text":
        symbol = symbol_name(label if "$" in label else f"${label}$") if len(label) < 25 else ""
        if symbol and symbol not in names and re.search("[A-Za-z]", symbol):
            names.append(symbol)
    return names


class _Drawing:
    def __init__(self, spec: s.MechanicsSpec) -> None:
        self.spec = spec
        self.config = spec.config
        self.scene = spec._scene
        self.d = spec.config.decimals
        self.layers: Dict[int, Parts] = {k: Parts() for k in range(7)}
        self.lines = self._drawn_lines()
        self.boxes: List[Any] = []                       # the texts already placed: (x0, y0, x1, y1)

    def _hidden(self, st: Any) -> bool:
        """What an exercise leaves to the reader: the forces, the accelerations and what is drawn from them."""
        if not self.spec.statement:
            return False
        if isinstance(st, s.VectorStep):
            load = st.value is not None and self.obj(st.on).kind in ("beam", "rod")
            return st.kind in ("force", "acceleration") and not st.given and not load
        if isinstance(st, s.ComponentsStep):
            return self._hidden(self.obj(st.vector).step)
        if isinstance(st, s.AngleStep):
            return any(isinstance(ref, str) and self._hidden(self.obj(ref).step) for ref in st.between)
        return False

    def _hatched(self) -> List[Any]:
        """The hatched lines, with the side of their hatching: a name written there is illegible."""
        out = []
        for o in self.scene.objects.values():
            if o.kind == "ground" and o.x_range:
                out.append((v(o.x_range[0], o.y), v(o.x_range[1], o.y), v(0, -1)))
            elif o.kind == "ceiling":
                out.append((o.p - v(o.width / 2, 0), o.p + v(o.width / 2, 0), v(0, 1)))
            elif o.kind == "wall":
                out.append((v(o.x, o.y0), v(o.x, o.y1), v(-1, 0) if o.side == "left" else v(1, 0)))
            elif o.kind == "profile":
                out += [(a, b, v((b - a)[1], -(b - a)[0])) for a, b in zip(o.points, o.points[1:])]
            elif o.kind == "track":
                pts = o.extent()
                out += [(a, b, (-1 if o.inside else 1) * ((a + b) / 2 - o.c)) for a, b in zip(pts, pts[1:])]
        return out

    def _name_side(self, p: Vec, position: str) -> str:
        """The side asked for the name of a point, turned away from a hatched line that runs on that side."""
        where = direction(SIDES[position])
        for a, b, side in self._hatched():
            ab = b - a
            on = [float(np.clip((q - a) @ ab / max(float(ab @ ab), 1e-12), 0, 1)) for q in (p, p + 0.3 * where)]
            if all(float(np.hypot(*(q - a - t * ab))) < 0.06 for q, t in zip((p, p + 0.3 * where), on)):
                turned = where - unit(side)
                return max(SIDES, key=lambda name: float(direction(SIDES[name]) @ unit(turned)))
        return position

    def _gap(self, p: Vec, position: str) -> float:
        """The gap of a name beside a point, in points: across the hatching when the name is on that side."""
        where = direction(SIDES[position])
        for a, b, side in self._hatched():
            ab = b - a
            t = float(np.clip((p - a) @ ab / max(float(ab @ ab), 1e-12), 0, 1))
            if float(np.hypot(*(p - a - t * ab))) < 0.06 and float(unit(side) @ where) > 0.5:
                return 2 + 0.2 * self.config.scale * 28.45
        return 2

    def _drawn_lines(self) -> List[Any]:
        """The lines that a label keeps clear of."""
        out: List[Any] = []
        for o in self.scene.objects.values():
            if isinstance(o, Incline):
                out += [(o.foot, o.top), (o.top, o.corner), (o.corner, o.foot)]
            elif isinstance(o, Block):
                corners = o.corners()
                out += list(zip(corners, [*corners[1:], corners[0]]))
            elif isinstance(o, VectorObj):
                if not self._hidden(o.step):
                    out.append((o.tail, o.tip))
            elif o.kind in ("profile", "track"):
                pts = o.extent()
                out += list(zip(pts, pts[1:]))
            elif o.kind == "axes":
                for k, d in enumerate(o.directions()):
                    if o.step.draw in ("both", "xy"[k]):
                        out.append((o.origin - self._back(o, d) * d, o.origin + o.step.length * d))
            elif o.kind == "ground" and o.x_range:
                out.append((v(o.x_range[0], o.y), v(o.x_range[1], o.y)))
            elif o.kind == "rope":
                out += [(piece[1], piece[2]) for piece in o.pieces if piece[0] == "line"]
        for st, data in self.scene.items:
            if st.type == "components" and not self._hidden(st):
                vec, parts = data
                for piece in parts:
                    out.append((vec.tail, vec.tail + piece))
                    if st.construction_lines:
                        out.append((vec.tail + piece, vec.tip))
        return out

    def _back(self, ax: Any, d: Vec) -> float:
        """How far an axis goes back: it stops under the component that ends near there, and leaves its name alone."""
        if not ax.step.both_ways:
            return 0.0
        half = ax.step.length * 0.5
        for st, data in self.scene.items:
            if st.type == "components":
                for piece in data[1]:
                    size = float(np.hypot(*piece))
                    if float(np.hypot(*(data[0].tail - ax.origin))) < 1e-6 and float(piece @ d) < -0.999 * size and abs(half - size) < 0.6:
                        return 0.8 * size
        return half

    def _label_box(self, end: Vec, angle: float, label: str) -> Any:
        """The place of a label whose border, at ``angle`` degrees, is on ``end`` (``inner sep=2pt``)."""
        plain = re.sub(r"\\(?:vec|overrightarrow|mathrm|text)|[{}$\s]", "", label)
        base, _, low = plain.partition("_")
        count = lambda t: len(re.sub(r"\\[A-Za-z]+", "x", t))                              # noqa: E731
        k = 1 / self.config.scale
        w, h = (0.24 * count(base) + 0.15 * count(low) + 0.02) * k, ((0.42 if "vec" in label else 0.28) + (0.12 if low else 0.0)) * k
        dx, dy = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        W, H = w / 2 + 0.07 * k, h / 2 + 0.07 * k
        reach = min(W / abs(dx) if abs(dx) > 1e-9 else 1e9, H / abs(dy) if abs(dy) > 1e-9 else 1e9)
        x, y = end[0] - reach * dx, end[1] - reach * dy
        m = 0.04 * k                                                       # a hair of white around it
        return x - w / 2 - m, y - h / 2 - m, x + w / 2 + m, y + h / 2 + m

    def _cost(self, box: Any) -> int:
        """How many texts (tenfold) and lines a box touches."""
        touched = sum(1 for b in self.boxes if box[0] < b[2] and b[0] < box[2] and box[1] < b[3] and b[1] < box[3])
        return 10 * touched + sum(1 for a, b in self.lines if _crosses(a, b, box))

    def _clear(self, end: Vec, wanted_angle: float, label: str) -> str:
        """The anchor of a label: ``wanted_angle`` when nothing is there, else the nearest one that touches nothing."""
        best = None
        for turn in (0, 30, -30, 60, -60, 90, -90, 120, -120, 150, -150):
            box = self._label_box(end, wanted_angle + turn, label)
            c = self._cost(box)
            if best is None or c < best[0]:
                best = (c, wanted_angle + turn, box)
            if c == 0:
                break
        self.boxes.append(best[2])
        return _n(best[1] % 360)

    def obj(self, name: str):
        return self.scene.objects[name]

    # ---------------------------------------------------------------- render
    def tikz(self) -> str:
        for st, data in self.scene.items:
            if self._hidden(st):
                continue
            with part(*_names(st)):
                getattr(self, "_" + st.type)(st, data)
        self._reactions()
        scale = self.config.scale
        head = f"\\begin{{tikzpicture}}[x={_n(scale)}cm, y={_n(scale)}cm, line cap=round, line join=round]"
        body = [line for k in sorted(self.layers) for line in self.layers[k]]
        return "\n".join([head] + body + [r"\end{tikzpicture}"])

    def add(self, layer: int, *lines: str) -> None:
        self.layers[layer].extend(lines)

    def add_parts(self, layer: int, lines: Parts) -> None:
        """Add commands that have their looks already."""
        for line in lines:
            self.layers[layer].plain(line)

    # ---------------------------------------------------------------- supports
    def _ground(self, st: s.GroundStep, data) -> None:
        g = self.obj(st.id)
        x0, x1 = g.x_range
        self.add(0, *_hatch_lines(v(x0, g.y), v(x1, g.y), v(0, -1)))

    def _ceiling(self, st: s.CeilingStep, data) -> None:
        c = self.obj(st.id)
        a, b = c.p - v(c.width / 2, 0), c.p + v(c.width / 2, 0)
        self.add(0, *_hatch_lines(a, b, v(0, 1)))

    def _wall(self, st: s.WallStep, data) -> None:
        w = self.obj(st.id)
        side = v(-1, 0) if w.side == "left" else v(1, 0)
        self.add(0, *_hatch_lines(v(w.x, w.y0), v(w.x, w.y1), side))

    def _incline(self, st: s.InclineStep, data) -> None:
        p = self.obj(st.id)
        self.add(0, f"  \\filldraw[fill={st.fill}, draw=black, thick] {_xy(p.foot)} -- {_xy(p.top)} -- {_xy(p.corner)} -- cycle;")
        with part("angle"):
            if wanted("angle", st.show_angle):
                r = min(1.0, 0.3 * st.length)
                start = 0.0 if st.rises == "right" else 180 - st.angle
                end = st.angle if st.rises == "right" else 180.0
                label = _math(st.angle_label) if st.angle_label else f"${decimal(fmt(st.angle, self.d))}^\\circ$"
                mid = direction((start + end) / 2)
                self.add(0, f"  \\draw {_xy(p.foot + r * direction(start))} arc[start angle={_n(start)}, end angle={_n(end)}, radius={_n(r)}];",
                         f"  \\node[font=\\small] at {_xy(p.foot + (r + 0.28) * mid)} {{{label}}};")
        # a small right-angle mark at the corner
        with part("right_angle"):
            q = 0.22
            dx = -q if st.rises == "right" else q
            c = p.corner
            self.add(0, f"  \\draw[thin] {_xy(c + v(dx, 0))} -- {_xy(c + v(dx, q))} -- {_xy(c + v(0, q))};")

    def _point(self, st: s.PointStep, data) -> None:
        if st.label:
            p = self.obj(st.id).p
            side = self._name_side(p, st.label_position)
            self.add(6, f"  \\fill {_xy(p)} circle[radius=1.4pt] node[{side}, inner sep={_n(self._gap(p, side))}pt] {{{_math(st.label)}}};")

    def _profile(self, st: s.ProfileStep, data) -> None:
        pts = self.obj(st.id).points
        self._relief([(a, b, v((b - a)[1], -(b - a)[0])) for a, b in zip(pts, pts[1:])])

    def _relief(self, pieces) -> None:
        """Hatching along a broken line or an arc, and the line itself in one stroke."""
        strokes = []
        for a, b, side in pieces:
            strokes += hatch(a, b, side)[:-1] if len(strokes) or len(pieces) > 1 else hatch(a, b, side)
        line = " -- ".join(_xy(p) for p in [pieces[0][0], *(piece[1] for piece in pieces)])
        with part("hatching"):
            self.add(0, "  \\draw[black, thin] " + " ".join(f"{_xy(p)} -- {_xy(q)}" for p, q in strokes) + ";")
        self.add(0, f"  \\draw[black, thick, line join=round] {line};")

    def _track(self, st: s.TrackStep, data) -> None:
        t = self.obj(st.id)
        turn = t.end - t.start
        count = max(2, int(abs(math.radians(turn)) * t.r / 0.2))
        pts = [t.c + t.r * direction(t.start + turn * i / count) for i in range(count + 1)]
        out = -1 if t.inside else 1
        self._relief([(a, b, out * ((a + b) / 2 - t.c)) for a, b in zip(pts, pts[1:])])
        with part("center"):
            if wanted("center", st.show_center):
                self.add(1, f"  \\draw[dashed, thin, gray] {_xy(pts[0])} -- {_xy(t.c)} -- {_xy(pts[-1])};")
                away = -unit(direction(t.start) + direction(t.end)) if abs(abs(turn) % 360 - 180) > 1 and abs(turn) < 359 else v(0, 1)
                if st.center_label:
                    self.add(6, f"  \\fill {_xy(t.c)} circle[radius=1.4pt] node[anchor={_label_anchor(away)}, inner sep=2.5pt] {{{_math(st.center_label)}}};")
                if st.radius_label:
                    n = direction(t.start + (90 if turn > 0 else -90))
                    self.add(6, f"  \\node[anchor={_label_anchor(-n)}, inner sep=2pt, font=\\small] at {_xy(t.c + 0.5 * t.r * direction(t.start))} {{{_math(st.radius_label)}}};")
        for p, name, sign in ((pts[0], st.labels[0], -1), (pts[-1], st.labels[1], 1)):
            if name:
                along = sign * (1 if turn > 0 else -1) * v(-(p - t.c)[1], (p - t.c)[0])
                along = unit(along) - 0.8 * out * unit(p - t.c)                       # away from the track and its hatching
                self.add(6, f"  \\fill {_xy(p)} circle[radius=1.4pt] node[anchor={_label_anchor(along)}, inner sep=2.5pt] {{{_math(name)}}};")

    def _pivot(self, st: s.PivotStep, data) -> None:
        p = self.obj(st.id).p
        size = 0.35
        a, b = p + v(-size * 0.7, -size), p + v(size * 0.7, -size)
        self.add(3, f"  \\filldraw[fill=gray!25, draw=black, thick] {_xy(p)} -- {_xy(a)} -- {_xy(b)} -- cycle;",
                 *_hatch_lines(a - v(0.12, 0), b + v(0.12, 0), v(0, -1)),
                 f"  \\filldraw[fill=white, draw=black] {_xy(p)} circle[radius=2pt];")
        if st.label:
            self.add(6, f"  \\node[{st.label_position}, inner sep=3pt] at {_xy(p)} {{{_math(st.label)}}};")

    # ---------------------------------------------------------------- bodies
    def _block(self, st: s.BlockStep, data) -> None:
        b: Block = self.obj(st.id)
        corners = " -- ".join(_xy(c) for c in b.corners())
        self.add(3, f"  \\filldraw[fill={st.fill}, draw=black, thick] {corners} -- cycle;")
        if st.label:
            spot = self._block_label_spot(b)
            self.boxes.append((spot[0] - 0.15, spot[1] - 0.18, spot[0] + 0.15, spot[1] + 0.18))
            self.add(3, f"  \\node[rotate={_n(angle_of(b.u))}] at {_xy(spot)} {{{_math(st.label)}}};")

    def _block_label_spot(self, b) -> Vec:
        """The block's centre, or the quarter of the block farthest from the arrows drawn on it."""
        arrows = [(o.tail, o.tip) for o in self.scene.objects.values()
                  if isinstance(o, VectorObj) and o.on == b.id and not self._hidden(o.step)]
        if not any(float(np.hypot(*(t - b.center))) < 0.3 * b.h or float(np.hypot(*(h - b.center))) < 0.3 * b.h
                   for t, h in arrows):
            return b.center

        def clearance(q: Vec) -> float:
            best = 1e9
            for t, h in arrows:
                seg = h - t
                k = float(np.clip((q - t) @ seg / max(float(seg @ seg), 1e-12), 0, 1))
                best = min(best, float(np.hypot(*(q - t - k * seg))))
            return best
        spots = [b.center + su * 0.27 * b.w * b.u + sn * 0.22 * b.h * b.n for su in (-1, 1) for sn in (1, -1)]
        return max(spots, key=clearance)

    def _ball(self, st: s.BallStep, data) -> None:
        b: Round = self.obj(st.id)
        with part("string"):
            if b.string:
                self.add(2, f"  \\draw[thick] {_xy(b.string[0])} -- {_xy(b.string[1])};")
        self.add(3, f"  \\filldraw[fill={st.fill}, draw=black, thick] {_xy(b.c)} circle[radius={_n(b.r)}];")
        if st.label:
            self.add(6, f"  \\node[{st.label_position}, inner sep={_n(2 + 28 * b.r)}pt] at {_xy(b.c)} {{{_math(st.label)}}};")

    def _pulley(self, st: s.PulleyStep, data) -> None:
        p: Round = self.obj(st.id)
        with part("mount"):
            if p.mount:
                self.add(2, f"  \\draw[very thick, gray!60!black] {_xy(p.mount[0])} -- {_xy(p.mount[1])};")
                if st.top_of:
                    self.add(2, f"  \\fill[gray!60!black] {_xy(p.mount[0])} circle[radius=1.6pt];")
        self.add(3, f"  \\filldraw[fill=gray!10, draw=black, thick] {_xy(p.c)} circle[radius={_n(p.r)}];",
                 f"  \\filldraw[fill=gray!60, draw=black] {_xy(p.c)} circle[radius={_n(min(0.08, p.r / 3))}];")
        if st.label:
            self.add(6, f"  \\node[{st.label_position}, inner sep={_n(2 + 28 * p.r)}pt] at {_xy(p.c)} {{{_math(st.label)}}};")

    # ---------------------------------------------------------------- connectors
    def _rope(self, st: s.RopeStep, data) -> None:
        rope = self.obj(st.id)
        parts = []
        for piece in rope.pieces:
            if piece[0] == "line":
                parts.append(f"  \\draw[{st.color}, thick] {_xy(piece[1])} -- {_xy(piece[2])};")
            else:
                _, c, r, a0, a1 = piece
                start = c + r * direction(a0)
                parts.append(f"  \\draw[{st.color}, thick] {_xy(start)} arc[start angle={_n(a0)}, end angle={_n(a1)}, radius={_n(r)}];")
        self.add(4, *parts)
        if st.label:
            longest = max((pc for pc in rope.pieces if pc[0] == "line"), key=lambda pc: float(np.hypot(*(pc[2] - pc[1]))))
            mid = (longest[1] + longest[2]) / 2
            normal = v(-(longest[2] - longest[1])[1], (longest[2] - longest[1])[0])
            normal = unit(normal) if normal[1] >= 0 else -unit(normal)
            self.add(6, f"  \\node[font=\\small, anchor={_label_anchor(normal)}] at {_xy(mid + 0.08 * normal)} {{{_math(st.label)}}};")

    def _spring(self, st: s.SpringStep, data) -> None:
        sp = self.obj(st.id)
        a, b = sp.a, sp.b
        length = float(np.hypot(*(b - a)))
        t = (b - a) / length
        n = v(-t[1], t[0])
        lead = min(0.25, 0.15 * length)
        coil_len = length - 2 * lead
        points = [a, a + lead * t]
        count = 2 * st.coils
        for i in range(1, count + 1):
            frac = (i - 0.5) / count
            side = 1 if i % 2 else -1
            points.append(a + (lead + frac * coil_len) * t + side * st.width / 2 * n)
        points += [b - lead * t, b]
        self.add(2, f"  \\draw[thick] {' -- '.join(_xy(p) for p in points)};")
        if st.label:
            side = n if n[1] >= 0 or abs(n[1]) < 1e-9 and n[0] < 0 else -n
            self.add(6, f"  \\node[anchor={_label_anchor(side)}] at {_xy((a + b) / 2 + (st.width / 2 + 0.08) * side)} {{{_math(st.label)}}};")

    def _rod(self, st: s.RodStep, data) -> None:
        r = self.obj(st.id)
        self.add(2, f"  \\draw[line width=2.2pt, gray!55!black] {_xy(r.a)} -- {_xy(r.b)};")
        if st.label:
            t = unit(r.b - r.a)
            n = v(-t[1], t[0])
            n = n if n[1] >= 0 else -n
            self.add(6, f"  \\node[anchor={_label_anchor(n)}] at {_xy((r.a + r.b) / 2 + 0.1 * n)} {{{_math(st.label)}}};")

    # ---------------------------------------------------------------- statics
    def _beam(self, st: s.BeamStep, data) -> None:
        bm = self.obj(st.id)
        t = unit(bm.b - bm.a)
        n = v(-t[1], t[0]) * st.thickness / 2
        corners = [bm.a - n, bm.b - n, bm.b + n, bm.a + n]
        self.add(2, f"  \\filldraw[fill=gray!20, draw=black, thick] {' -- '.join(_xy(c) for c in corners)} -- cycle;")
        if st.label:
            nn = unit(n) if n[1] >= 0 else -unit(n)
            self.add(6, f"  \\node[anchor={_label_anchor(nn)}] at {_xy((bm.a + bm.b) / 2 + (st.thickness / 2 + 0.05) * nn)} {{{_text(st.label)}}};")

    def _support(self, st: s.SupportStep, data) -> None:
        p = self.obj(st.id).p
        side = support_side(st)
        out = -SIDE_PUSH[side]                 # from the point toward the ground or wall
        across = v(-out[1], out[0])
        size = st.size
        if st.kind == "fixed":
            a, b = p - across * size, p + across * size
            self.add(1, f"  \\draw[very thick] {_xy(a)} -- {_xy(b)};", *_hatch_lines(a, b, out)[:1])
            return
        base = p + out * size
        a, b = base - across * size * 0.6, base + across * size * 0.6
        self.add(3, f"  \\filldraw[fill=gray!25, draw=black, thick] {_xy(p)} -- {_xy(a)} -- {_xy(b)} -- cycle;")
        if st.kind == "roller":
            r = size * 0.13
            wheels = [base + out * r + across * size * k for k in (-0.35, 0.35)]
            self.add(3, *[f"  \\draw[thick] {_xy(w)} circle[radius={_n(r)}];" for w in wheels])
            base = base + out * 2 * r
            a, b = base - across * size * 0.75, base + across * size * 0.75
        else:
            a, b = a - across * 0.12, b + across * 0.12
        self.add(3, *_hatch_lines(a, b, out), f"  \\filldraw[fill=white, draw=black] {_xy(p)} circle[radius=1.8pt];")

    def _load(self, st: s.LoadStep, data) -> None:
        bm = data
        f0, f1 = sorted(st.span)
        a = bm.a + f0 * (bm.b - bm.a)
        b = bm.a + f1 * (bm.b - bm.a)
        lift = bm.step.thickness / 2
        top = st.length + lift
        arrows = []
        for i in range(st.arrows):
            p = a + (b - a) * i / (st.arrows - 1)
            arrows.append(f"  \\draw[red!80!black, {ARROW}, thick] {_xy(p + v(0, top))} -- {_xy(p + v(0, lift))};")
        self.add(5, *arrows, f"  \\draw[red!80!black, thick] {_xy(a + v(0, top))} -- {_xy(b + v(0, top))};")
        if st.label:
            self.add(6, f"  \\node[above, red!80!black] at {_xy((a + b) / 2 + v(0, top))} {{{_text(st.label)}}};")

    def _moment(self, st: s.MomentStep, data) -> None:
        self._arc_arrow(data, st.radius, st.direction == "counterclockwise", st.label, "red!80!black")

    def _arc_arrow(self, p: Vec, r: float, ccw: bool, label: Optional[str], color: str,
                   facing: Optional[float] = None) -> None:
        """A curved couple arrow around p. With ``facing`` (an angle), the arc stays on that side."""
        if facing is None:
            a0, a1 = (200, 470) if ccw else (520, 250)
        else:
            a0, a1 = (facing - 100, facing + 100) if ccw else (facing + 100, facing - 100)
        start = p + r * direction(a0)
        self.add(5, f"  \\draw[{color}, thick, {ARROW}] {_xy(start)} arc[start angle={_n(a0)}, end angle={_n(a1)}, radius={_n(r)}];")
        if label:
            where = 40 if facing is None else facing + 45
            self.add(6, f"  \\node[{color}, anchor={_label_anchor(direction(where))}, inner sep=1pt] "
                        f"at {_xy(p + (r + 0.05) * direction(where))} {{{_math(label)}}};")

    def _dimension(self, st: s.DimensionStep, data) -> None:
        a, b = data
        t = unit(b - a)
        n = v(-t[1], t[0])
        pa, pb = a + st.offset * n, b + st.offset * n
        side = n if st.offset >= 0 else -n
        with part("dimensions"):
            self.add(5, f"  \\draw[thin, gray] {_xy(a)} -- {_xy(pa + 0.1 * side)};",
                     f"  \\draw[thin, gray] {_xy(b)} -- {_xy(pb + 0.1 * side)};",
                     f"  \\draw[{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}, thin] {_xy(pa)} -- {_xy(pb)} "
                     f"node[midway, fill=white, inner sep=1.5pt, font=\\small] {{{_text(st.text)}}};")

    # ---------------------------------------------------------------- vectors
    def _beyond(self, end: Vec, d: Vec, busy: Optional[Vec] = None) -> float:
        """The anchor of the label at the end of a vector: beyond it, or beside it when an axis goes on there,
        away from the other axis or from the side that is `busy`."""
        for ax in self.scene.objects.values():
            if ax.kind != "axes":
                continue
            st, across = ax.step, end - ax.origin
            for k, e in enumerate(ax.directions()):
                along, other = float(across @ e), ax.directions()[1 - k]
                reach = st.length if along > 0 else self._back(ax, e)
                if (st.draw in ("both", "xy"[k]) and abs(float(d @ e)) > 0.999 and float(across @ d) > 0
                        and abs(float(across @ v(-e[1], e[0]))) < 0.05 and reach > abs(along) + 0.1):
                    side = v(-d[1], d[0])
                    return angle_of(unit(d + (side if float(side @ (other if busy is None else busy)) < 0 else -side))) + 180
        return angle_of(d) + 180

    def _vector(self, st: s.VectorStep, data) -> None:
        vec = self.obj(st.id)
        color = st.color or KIND_COLORS[st.kind]
        self.add(6, f"  \\draw[{color}, very thick, {ARROW}] {_xy(vec.tail)} -- {_xy(vec.tip)};")
        if not vec.pushes:
            self.add(6, f"  \\fill[{color}] {_xy(vec.tail)} circle[radius=1.3pt];")
        if st.label:
            # the label goes beyond the free end: the tip, or the tail of a load pressing on a beam
            end, d = (vec.tail, -vec.d) if vec.pushes else (vec.tip, vec.d)
            if st.label_position:
                self.add(6, f"  \\node[{color}, {st.label_position}, inner sep=2pt] at {_xy(end)} {{{_math(st.label)}}};")
            else:
                self.add(6, f"  \\node[{color}, anchor={self._clear(end, self._beyond(end, d), st.label)}, inner sep=2pt] at {_xy(end)} {{{_math(st.label)}}};")

    def _components(self, st: s.ComponentsStep, data) -> None:
        vec, parts = data
        color = (vec.step.color or KIND_COLORS[vec.step.kind]) + "!70"
        for piece, label in zip(parts, st.labels):
            if float(np.hypot(*piece)) < 1e-9:
                continue
            tip = vec.tail + piece
            self.add(5, f"  \\draw[{color}, thick, {ARROW}] {_xy(vec.tail)} -- {_xy(tip)};")
            if st.construction_lines:
                with part("construction_lines"):
                    self.add(5, f"  \\draw[gray, dashed, thin] {_xy(tip)} -- {_xy(vec.tip)};")
            if label:
                self.add(6, f"  \\node[{color}, anchor={self._clear(tip, self._beyond(tip, unit(piece), vec.tip - tip), label)}, inner sep=2pt] at {_xy(tip)} {{{_math(label)}}};")

    def _axes(self, st: s.AxesStep, data) -> None:
        ax = self.obj(st.id)
        for k, label in enumerate(st.labels):
            if st.draw != "both" and st.draw != "xy"[k]:
                continue
            d = ax.directions()[k]
            start = ax.origin - self._back(ax, d) * d
            self.add(5, f"  \\draw[{ARROW}, thin] {_xy(start)} -- {_xy(ax.origin + st.length * d)};")
            if label:
                self.add(6, f"  \\node[anchor={_label_anchor(d)}, inner sep=2pt, font=\\small] at {_xy(ax.origin + st.length * d)} {{{_math(label)}}};")

    def _angle(self, st: s.AngleStep, data) -> None:
        c, a0, a1 = data
        r = st.radius
        self.add(5, f"  \\draw[thin] {_xy(c + r * direction(a0))} arc[start angle={_n(a0)}, end angle={_n(a1)}, radius={_n(r)}];")
        if st.reference_line:
            with part("reference_line"):
                self.add(5, f"  \\draw[dashed, thin, gray] {_xy(c)} -- {_xy(c + (r + 0.6) * direction(a0))};")
        if st.label:
            mid = direction((a0 + a1) / 2)
            self.add(6, f"  \\node[font=\\small] at {_xy(c + (r + 0.25) * mid)} {{{_math(st.label)}}};")

    def _center_of_mass(self, st: s.CenterOfMassStep, data) -> None:
        side = "below right"
        if self.lines and st.label:
            sides = {"below right": 135, "below left": 45, "above left": 315, "above right": 225, "left": 0, "right": 180,
                     "above": 270, "below": 90}
            crossed = {name: self._cost(self._label_box(data, angle, st.label)) for name, angle in sides.items()}
            side = min(sides, key=crossed.get)
        self.add(6, f"  \\fill {_xy(data)} circle[radius=1.6pt] node[{side}, inner sep=1.5pt, font=\\small] {{{_math(st.label)}}};")

    def _trajectory(self, st: s.TrajectoryStep, data) -> None:
        opts = [st.color, "thick"] + (["dashed"] if st.dashed else []) + ([ARROW] if st.arrow else [])
        pts = " ".join(_xy(p) for p in data)
        cmd = f"plot[smooth] coordinates {{{pts}}}" if st.smooth and len(data) > 2 else " -- ".join(_xy(p) for p in data)
        self.add(5, f"  \\draw[{', '.join(opts)}] {cmd};")

    def _text(self, st: s.TextStep, data) -> None:
        self.add(6, f"  \\node[anchor={st.anchor}] at {_xy(data)} {{{_text(st.text)}}};")

    # ---------------------------------------------------------------- scenes
    def _projectile(self, st: s.ProjectileStep, data) -> None:
        o, launch, pts, k = data["o"], data["launch"], data["points"], data["k"]
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        right, top = max(xs) + 0.8, max(ys) + 0.8
        out = Parts()
        with part("ground"):
            out += _hatch_lines(v(o[0] - 0.5, o[1]), v(right, o[1]), v(0, -1))
        if wanted("axes", st.show_axes):
            with part("axes"):
                out += [f"  \\draw[{ARROW}, thin] {_xy(o)} -- {_xy(v(right + 0.3, o[1]))} node[above left, inner sep=2pt] {{{_math(st.axis_labels[0])}}};",
                        f"  \\draw[{ARROW}, thin] {_xy(o)} -- {_xy(v(o[0], top))} node[below left] {{{_math(st.axis_labels[1])}}};",
                        f"  \\node[below left, fill=white, inner sep=1pt] at {_xy(o)} {{$O$}};"]
        with part("trajectory"):
            out.append(f"  \\draw[blue!70!black, thick] plot coordinates {{{' '.join(_xy(p) for p in pts)}}};")
        d = direction(st.angle)
        if st.velocity_label is not None:
            with part("velocity"):
                out.append(f"  \\draw[blue!75!black, very thick, {ARROW}] {_xy(launch)} -- {_xy(launch + 1.6 * d)} "
                           f"node[anchor={_label_anchor(d)}, inner sep=2pt] {{{_math(st.velocity_label)}}};")
        if st.angle_label and abs(st.angle) > 1:
            a0, a1 = (0, st.angle) if st.angle > 0 else (st.angle, 0)
            with part("angle"):
                out += [f"  \\draw[dashed, gray, thin] {_xy(launch)} -- {_xy(launch + v(1.2, 0))};",
                        f"  \\draw[thin] {_xy(launch + 0.9 * direction(a0))} arc[start angle={_n(a0)}, end angle={_n(a1)}, radius=0.9];",
                        f"  \\node[font=\\small] at {_xy(launch + 1.2 * direction((a0 + a1) / 2))} {{{_math(st.angle_label)}}};"]
        if st.apex_label and data["apex_inside"]:
            ap = data["apex"]
            with part("apex"):
                out += [f"  \\draw[dashed, gray, thin] {_xy(ap)} -- {_xy(v(ap[0], o[1]))};",
                        f"  \\draw[dashed, gray, thin] {_xy(ap)} -- {_xy(v(o[0], ap[1]))};",
                        f"  \\fill {_xy(ap)} circle[radius=1.5pt] node[above, inner sep=3pt] {{{_math(st.apex_label)}}};"]
        if st.impact_label:
            with part("impact"):
                out.append(f"  \\fill {_xy(data['impact'])} circle[radius=1.5pt] node[above right, inner sep=2pt] {{{_math(st.impact_label)}}};")
        if st.height > 0:
            with part("launch_point"):
                out.append(f"  \\fill {_xy(launch)} circle[radius=1.5pt] node[left, inner sep=3pt] {{$A$}};")
        if wanted("gravity", st.show_gravity):
            with part("gravity"):
                g0 = v(right - 0.4, top - 0.2)
                out.append(f"  \\draw[green!50!black, very thick, {ARROW}] {_xy(g0)} -- {_xy(g0 + v(0, -1))} node[right] {{$\\vec{{g}}$}};")
        self.add_parts(2, out)

    def _orbit(self, st: s.OrbitStep, data) -> None:
        c, p = data
        out = Parts()
        with part("body"):
            out.append(f"  \\filldraw[fill={st.body_fill}, draw=black, thick] {_xy(c)} circle[radius={_n(st.body_radius)}];")
        with part("orbit_path"):
            out.append(f"  \\draw[dashed, gray] {_xy(c)} circle[radius={_n(st.orbit_radius)}];")
        if st.body_label:
            with part("body"):
                out.append(f"  \\node[font=\\small] at {_xy(c + v(0, -0.45 * st.body_radius))} {{{_text(word(st.body_label))}}};")
        if st.center_label:
            rays = [270.0]                                                  # the name of the body, then the radii
            rays += [st.satellite_angle] if st.show_radius else []
            rays += [st.satellite_angle + (100 if 0 <= st.satellite_angle % 360 <= 110 else -100)] if st.show_body_radius else []
            clear = max((45, 135, 0, 180, 90), key=lambda a: min(40, *(abs((a - r + 180) % 360 - 180) for r in rays)))
            with part("center"):
                out.append(f"  \\fill {_xy(c)} circle[radius=1.4pt] node[anchor={_label_anchor(direction(clear))}, inner sep=1.5pt] {{{_math(st.center_label)}}};")
        if st.motion != "none":
            with part("motion"):
                a = st.satellite_angle + (70 if st.motion == "counterclockwise" else -70)
                b = a + (25 if st.motion == "counterclockwise" else -25)
                out.append(f"  \\draw[{ARROW}, thick, gray!70!black] {_xy(c + st.orbit_radius * direction(a))} "
                           f"arc[start angle={_n(a)}, end angle={_n(b)}, radius={_n(st.orbit_radius)}];")
        radial = unit(p - c)
        if wanted("radius", st.show_radius):
            with part("radius"):
                outer = st.show_altitude and not (st.force_label and not self.spec.statement)
                share = st.body_radius + 0.4 * (st.orbit_radius - st.body_radius) if outer else 0.5 * (
                    st.body_radius if st.show_altitude else st.orbit_radius)
                across = v(radial[1], -radial[0]) if st.show_altitude else v(-radial[1], radial[0])
                out += [f"  \\draw[thin] {_xy(c)} -- {_xy(p)};",
                        f"  \\node[anchor={_label_anchor(across)}, inner sep=2.5pt, font=\\small] at {_xy(c + share * radial)} {{{_math(st.radius_label)}}};"]
        if wanted("body_radius", st.show_body_radius):
            with part("body_radius"):
                ray = direction(st.satellite_angle + (100 if 0 <= st.satellite_angle % 360 <= 110 else -100))
                across = v(-ray[1], ray[0]) if ray[1] >= 0 else v(ray[1], -ray[0])
                out += [f"  \\draw[{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}, thin] {_xy(c)} -- {_xy(c + st.body_radius * ray)};",
                        f"  \\node[anchor={_label_anchor(across)}, inner sep=2.5pt, font=\\small] at {_xy(c + 0.55 * st.body_radius * ray)} {{{_math(st.body_radius_label)}}};"]
        if wanted("altitude", st.show_altitude):
            with part("altitude"):
                surface = c + st.body_radius * radial
                side = v(-radial[1], radial[0]) * 0.25
                out.append(f"  \\draw[{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}, thin] {_xy(surface + side)} -- {_xy(p + side)} "
                           f"node[midway, anchor={_label_anchor(unit(side))}, font=\\small] {{{_math(st.altitude_label)}}};")
        with part("satellite"):
            out.append(f"  \\filldraw[fill=gray!60, draw=black] {_xy(p)} circle[radius=0.12];")
            if st.satellite_label:
                out.append(f"  \\node[anchor={_label_anchor(radial)}, inner sep=4pt] at {_xy(p)} {{{_math(st.satellite_label)}}};")
        if st.velocity_label:
            with part("velocity"):
                t = v(-radial[1], radial[0]) * (1 if st.motion != "clockwise" else -1)
                out.append(f"  \\draw[blue!75!black, very thick, {ARROW}] {_xy(p)} -- {_xy(p + 1.2 * t)} "
                           f"node[anchor={_label_anchor(t)}, inner sep=2pt] {{{_math(st.velocity_label)}}};")
        if st.force_label and not self.spec.statement:
            free = v(radial[1], -radial[0]) if st.show_altitude else v(-radial[1], radial[0])       # not on the altitude
            with part("force"):
                out.append(f"  \\draw[red!80!black, very thick, {ARROW}] {_xy(p)} -- {_xy(p - 0.9 * radial)} "
                           f"node[anchor={_label_anchor(free)}, inner sep=3pt] {{{_math(st.force_label)}}};")
        self.add_parts(2, out)

    def _fluid(self, st: s.FluidStep, data) -> None:
        x0, y0 = st.corner
        w, h = st.size
        top = y0 + st.level
        if st.wavy:
            waves = max(2, int(w / 0.6))
            surface = " ".join(_xy(v(x0 + w * i / (4 * waves), top + 0.05 * math.sin(math.pi * i / 2)))
                               for i in range(4 * waves + 1))
            fill = f"  \\fill[{st.fill}] {_xy(v(x0, y0))} -- plot[smooth] coordinates {{{surface}}} -- {_xy(v(x0 + w, y0))} -- cycle;"
            line = f"  \\draw[blue!60!black] plot[smooth] coordinates {{{surface}}};"
        else:
            fill = f"  \\fill[{st.fill}] {_xy(v(x0, y0))} rectangle {_xy(v(x0 + w, top))};"
            line = f"  \\draw[blue!60!black] {_xy(v(x0, top))} -- {_xy(v(x0 + w, top))};"
        with part("liquid"):
            self.add(0, fill, line)
        with part("container"):
            self.add(0, f"  \\draw[very thick] {_xy(v(x0, y0 + h))} -- {_xy(v(x0, y0))} -- {_xy(v(x0 + w, y0))} -- {_xy(v(x0 + w, y0 + h))};")
        if st.label:
            self.add(6, f"  \\node[anchor=north east, font=\\small] at {_xy(v(x0 + w - 0.1, top - 0.1))} {{{_text(st.label)}}};")

    # ---------------------------------------------------------------- reactions
    def _reactions(self) -> None:
        beams = self.scene.facts.get("beams", {})
        drawn = [b for b in beams if self.obj(b).step.show_reactions and beams[b].get("status") == "solved"]
        if not drawn or self.spec.statement:
            return
        sizes = [r["magnitude"] for b in drawn for r in beams[b]["reactions"].values() if r["magnitude"] > 1e-9]
        scale = self.config.force_scale or (self.scene.force_scale if self.scene.force_scale != 1.0 else
                                            (1.6 / max(sizes) if sizes else 1.0))
        for b in drawn:
            for sid, r in beams[b]["reactions"].items():
                sup = self.obj(sid)
                name = self._support_name(sid)
                f = v(r["x"], r["y"])
                size = float(np.hypot(*f))
                with part("reactions", f"R_{name}"):
                    if size > 1e-9:
                        d = f / size
                        length = max(size * scale, 0.5)
                        if sup.step.kind == "fixed":
                            tail = sup.p - d * length + SIDE_PUSH[support_side(sup.step)] * 0.85
                        else:
                            tail = sup.p - d * (length + sup.step.size)
                        tip = tail + d * length
                        label = f"$\\vec{{R}}_{{{name}}}$"
                        self.add(6, f"  \\draw[green!50!black, very thick, {ARROW}] {_xy(tail)} -- {_xy(tip)};",
                                 f"  \\node[green!50!black, anchor={_label_anchor(-d)}, inner sep=2pt] at {_xy(tail)} {{{label}}};")
                with part("reactions", f"M_{name}"):
                    if abs(r.get("moment", 0.0)) > 1e-9:
                        facing = angle_of(SIDE_PUSH[support_side(sup.step)]) if sup.step.kind == "fixed" else None
                        self._arc_arrow(sup.p, 0.5, r["moment"] > 0, f"M_{{{name}}}", "green!50!black", facing)

    def _support_name(self, sid: str) -> str:
        at = self.obj(sid).step.at
        if not isinstance(at, str):
            return safe_math(sid)
        point = self.scene.objects.get(at)
        if point is not None and getattr(point.step, "label", None):
            return safe_math(point.step.label)
        return safe_math(at)

    # ---------------------------------------------------------------- facts
    def facts(self) -> Dict[str, Any]:
        return dict(self.scene.facts)


@register
class MechanicsTool(BaseTool):
    name = "mechanics"
    reads_tikz = True
    aliases = ("physics_mechanics", "mechanics_diagram", "free_body_diagram")
    domain = "physics"
    summary = ("Mechanics diagrams: inclines, blocks, pulleys and ropes, springs, beams and supports, forces, "
               "projectiles and orbits, with components, resultants and support reactions computed.")
    spec_model = s.MechanicsSpec

    def to_tikz(self, spec: s.MechanicsSpec) -> str:
        return _Drawing(spec).tikz()

    def facts(self, spec: s.MechanicsSpec) -> Dict[str, Any]:
        return _Drawing(spec).facts()
