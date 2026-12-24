"""The drawing kernel: ISO 128 lines, ISO 129 dimensions, hatching, symbols and text placement.

All coordinates are paper centimetres. A tool converts its model (mm, m)
with :func:`rockcompass.drafting.paper_factor`, then calls these primitives.
Every text goes through :meth:`Drawing.place_text`: several candidate
positions are tried and the one that touches no other text and crosses the
fewest lines wins, so values and dimensions never overlap.
"""

import math
import random
import re
from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

from ..render.escape import safe_text
from ..style import POSITIONS, Ink, Parts, current, hidden, label_font, node_options, note_moved, part, record, reserved, symbol_name, text_names, write_label
from .numbers import pt, tikz
from .scales import explicit_size, physical, picture_scale, text_factor

Point = Tuple[float, float]

#: Line styles (ISO 128 widths for an A4 print that photocopies well in black and white).
STYLES = (
    "rc thick/.style={line width=0.7pt, line cap=round, line join=round},"
    "rc medium/.style={line width=0.45pt, line join=round},"
    "rc thin/.style={line width=0.25pt},"
    "rc hidden/.style={line width=0.35pt, dash pattern=on 2.4pt off 1.2pt},"
    "rc axis/.style={line width=0.22pt, dash pattern=on 7pt off 1.3pt on 0.9pt off 1.3pt},"
    "rc cut/.style={line width=0.6pt, dash pattern=on 7pt off 1.3pt on 0.9pt off 1.3pt},"
    "rc rebar/.style={line width=1.1pt, line cap=round, line join=round},"
    "rc arrow/.style={-{Stealth[length=1.9mm,width=0.75mm]}},"
    "rc dim/.style={line width=0.22pt, {Stealth[length=1.9mm,width=0.75mm]}-{Stealth[length=1.9mm,width=0.75mm]}}"
)

#: Mean character width and line height (cm) per font size, for a 10 pt document.
_FONT = {
    r"\scriptsize": (0.125, 0.26),
    r"\footnotesize": (0.145, 0.30),
    r"\small": (0.165, 0.34),
    r"\normalsize": (0.18, 0.38),
}
_ANCHORS = {
    "center": (0.5, 0.5), "north": (0.5, 1.0), "south": (0.5, 0.0), "east": (1.0, 0.5), "west": (0.0, 0.5),
    "north east": (1.0, 1.0), "north west": (0.0, 1.0), "south east": (1.0, 0.0), "south west": (0.0, 0.0),
    "base": (0.5, 0.22),                             # about, by the depth of a line of text
}
_LATEX_CMD = re.compile(r"\\[a-zA-Z]+\*?|[{}$^_]")


@dataclass
class Box:
    """An axis-aligned box (paper centimetres)."""

    x0: float
    y0: float
    x1: float
    y1: float

    def overlap(self, other: "Box") -> float:
        w = min(self.x1, other.x1) - max(self.x0, other.x0)
        h = min(self.y1, other.y1) - max(self.y0, other.y0)
        return w * h if w > 0 and h > 0 else 0.0

    def grow(self, m: float) -> "Box":
        return Box(self.x0 - m, self.y0 - m, self.x1 + m, self.y1 + m)


def text_size(label: str, font: str = r"\footnotesize") -> Tuple[float, float]:
    """Approximate size (cm) of a LaTeX text: close enough to avoid overlaps."""
    size = explicit_size(font)
    if size is not None:
        w_char, h_line = 0.18 * size / 10.0, 0.38 * size / 10.0
    else:
        w_char, h_line = _FONT.get(font, _FONT[r"\footnotesize"])
    visible = _LATEX_CMD.sub("", label.replace(r"\times", "x").replace(r"\varnothing", "O")
                             .replace("{,}", ","))
    lines = visible.split(r"\\") if r"\\" in label else [visible]
    width = max(len(line.strip()) for line in lines) * w_char + 0.08
    k = text_factor()   # a print layout: the text keeps its size while the picture is scaled
    return width * k, h_line * len(lines) * k


def _turned(candidates: Sequence[Tuple], look: Dict[str, Any]) -> List[Tuple]:
    """The places of a text on the side of its element, and at the angle, that a look asks for."""
    found = list(candidates)
    if "label_position" in look:
        anchor = POSITIONS[look["label_position"]]
        exact = [c for c in found if c[1] == anchor]
        near = exact or [c for c in found if anchor in c[1]]
        if not near:
            x = sum(c[0][0] for c in found) / len(found)
            y = sum(c[0][1] for c in found) / len(found)
            ax, ay = _ANCHORS[anchor]
            g = physical(0.12)
            near = [((x + (0.5 - ax) * 2 * g, y + (0.5 - ay) * 2 * g), anchor, *found[0][2:])]
        found = near
    if "label_angle" in look:
        found = [(c[0], c[1], look["label_angle"]) for c in found]
    return found


_TIP_LENGTH = re.compile(r"length=([\d.]+)mm")


def _text_gap() -> float:
    """Room kept between two texts, in picture units.

    0.3 mm as drawn; under a print layout 0.5 mm on paper, the gap the layout's
    overlap check asks for (see :func:`rockcompass.layout.overlap_pairs`).
    """
    if picture_scale() == 1.0 and text_factor() == 1.0:
        return 0.03
    return physical(0.05)


def _fitted_head(head: str, length: float) -> str:
    """An arrow tip no longer than its arrow allows.

    A print layout scales an arrow (picture units) but not its tip (mm): a
    short arrow would end in a tip longer than itself. The tip is made smaller
    to fit, and left out when the arrow is too short for any.
    """
    s = picture_scale()
    if s >= 1.0:
        return head
    match = _TIP_LENGTH.search(head)
    if not match:
        return head
    tip_mm = float(match.group(1))
    room_mm = length * s * 10.0
    if room_mm >= 1.6 * tip_mm:
        return head
    if room_mm < 0.8:
        return ""
    k = max(0.35, room_mm / (1.6 * tip_mm))
    return head[:-1] + f",scale={k:.3f}]" if head.endswith("]") else f"{head}[scale={k:.3f}]"


def _segment_hits_box(a: Point, b: Point, box: Box) -> bool:
    """Liang-Barsky: does the segment [a, b] cross the box?"""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, a[0] - box.x0), (dx, box.x1 - a[0]), (-dy, a[1] - box.y0), (dy, box.y1 - a[1])):
        if abs(p) < 1e-12:
            if q < 0:
                return False
            continue
        t = q / p
        if p < 0:
            t0 = max(t0, t)
        else:
            t1 = min(t1, t)
        if t0 > t1:
            return False
    return True


def polygon_area(pts: Sequence[Point]) -> float:
    """Signed area (positive when the points turn counterclockwise)."""
    return 0.5 * sum(pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1] for i in range(len(pts)))


class _Shown(List[Box]):
    """The boxes of what is drawn: a hidden element takes no place."""

    def append(self, box: Box) -> None:
        if not hidden():
            super().append(box)

    def pop(self, index: int = -1) -> Box:  # type: ignore[override]
        return Box(0.0, 0.0, 0.0, 0.0) if hidden() else super().pop(index)


class Drawing:
    """A technical figure: TikZ commands plus a record of lines and texts used to place new texts."""

    def __init__(self) -> None:
        self.commands: Parts = Parts()
        self.dimension_count = 0       # the dimensions drawn so far: they are named by their rank
        self.segments: List[Tuple[Point, Point]] = []
        self.texts: List[Box] = _Shown()
        self._grounds: Dict[Tuple[Point, ...], str] = {}   # polygons filled for the style: by their outline, or under hatching
        self.soft: List[Box] = []      # hatched areas: a text is readable there but better elsewhere
        self._look: Optional[Dict[str, Any]] = None      # the look of the text being placed

    # ------------------------------------------------------------------ lines
    def raw(self, command: str) -> None:
        self.commands.append(command)

    def _register(self, pts: Sequence[Point], closed: bool = False) -> None:
        if hidden("lines"):
            return
        for a, b in zip(pts, pts[1:]):
            self.segments.append((tuple(a), tuple(b)))
        if closed and len(pts) > 2:
            self.segments.append((tuple(pts[-1]), tuple(pts[0])))

    def line(self, pts: Sequence[Point], style: str = "rc thick", closed: bool = False,
             register: bool = True) -> None:
        if len(pts) < 2:
            return
        command = rf"\draw[{style}] " + " -- ".join(pt(p) for p in pts) + (" -- cycle" if closed else "") + ";"
        if closed:
            key = tuple(map(tuple, pts))
            if self._grounds.get(key) == "hatching":              # filled already, under its hatching
                command = Ink(command)
            elif current(kind="lines").get("fill"):
                self._grounds[key] = "outline"
        self.commands.append(command)
        if register:
            self._register(pts, closed)

    def segment(self, a: Point, b: Point, style: str = "rc thick", register: bool = True) -> None:
        self.line([a, b], style, register=register)

    def segment_around_texts(self, a: Point, b: Point, style: str = "rc thin") -> None:
        """A thin helper line (an extension line) that stops on each side of the texts it would cross."""
        length = math.hypot(b[0] - a[0], b[1] - a[1])
        if length < 1e-9:
            return
        u = ((b[0] - a[0]) / length, (b[1] - a[1]) / length)
        count = max(2, int(length / 0.02))
        hidden = [box.grow(physical(0.04)) for box in self.texts]
        start = None
        for i in range(count + 1):
            t = length * i / count
            p = (a[0] + u[0] * t, a[1] + u[1] * t)
            free = not any(box.x0 <= p[0] <= box.x1 and box.y0 <= p[1] <= box.y1 for box in hidden)
            if free and start is None:
                start = p
            if start is not None and (not free or i == count):
                if math.hypot(p[0] - start[0], p[1] - start[1]) > physical(0.08):
                    self.segment(start, p, style, register=False)
                start = None

    def rect(self, a: Point, b: Point, style: str = "rc thick", fill: Optional[str] = None) -> None:
        pts = [a, (b[0], a[1]), b, (a[0], b[1])]
        if fill:
            self.commands.append(rf"\fill[{fill}] {pt(a)} rectangle {pt(b)};")
        self.line(pts, style, closed=True)

    def polygon(self, pts: Sequence[Point], style: str = "rc thick", fill: Optional[str] = None) -> None:
        if fill:
            self.commands.append(rf"\fill[{fill}] " + " -- ".join(pt(p) for p in pts) + " -- cycle;")
        self.line(pts, style, closed=True)

    def circle(self, c: Point, r: float, style: str = "rc thick", fill: Optional[str] = None) -> None:
        opts = style + (f", fill={fill}" if fill else "")
        self.commands.append(rf"\draw[{opts}] {pt(c)} circle ({tikz(r)});")
        n = 16
        self._register([(c[0] + r * math.cos(2 * math.pi * i / n), c[1] + r * math.sin(2 * math.pi * i / n))
                        for i in range(n + 1)])

    def dot(self, c: Point, r: float) -> None:
        self.commands.append(rf"\fill {pt(c)} circle ({tikz(r)});")
        self._register([(c[0] - r, c[1]), (c[0] + r, c[1])])

    def arrow(self, a: Point, b: Point, style: str = "rc medium",
              head: str = "Stealth[length=2.2mm,width=1.2mm]") -> None:
        head = _fitted_head(head, math.hypot(b[0] - a[0], b[1] - a[1]))
        tip = f", -{{{head}}}" if head else ""
        self.commands.append(rf"\draw[{style}{tip}] {pt(a)} -- {pt(b)};")
        self._register([a, b])

    def arc(self, c: Point, r: float, a0: float, a1: float, style: str = "rc medium", arrow: bool = False) -> None:
        """Circular arc (angles in degrees), with an arrow head at its end for a couple or a moment."""
        tip = _fitted_head("Stealth[length=2mm,width=1.1mm]", r * math.radians(abs(a1 - a0))) if arrow else ""
        head = f", -{{{tip}}}" if tip else ""
        start = (c[0] + r * math.cos(math.radians(a0)), c[1] + r * math.sin(math.radians(a0)))
        self.commands.append(
            rf"\draw[{style}{head}] {pt(start)} arc[start angle={tikz(a0)}, end angle={tikz(a1)}, radius={tikz(r)}];")
        n = 10
        self._register([(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                         c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)])

    def axis(self, a: Point, b: Point, extension: float = 0.25) -> None:
        """Axis of symmetry or revolution (thin chain line), extended by ``extension`` at both ends."""
        with part(family=("center_lines",)):
            d = (b[0] - a[0], b[1] - a[1])
            n = math.hypot(*d) or 1.0
            u = (d[0] / n, d[1] / n)
            self.segment((a[0] - u[0] * extension, a[1] - u[1] * extension),
                         (b[0] + u[0] * extension, b[1] + u[1] * extension), "rc axis", register=False)

    def center_mark(self, c: Point, r: float) -> None:
        """Centre lines of a hole or a circle."""
        self.axis((c[0] - r, c[1]), (c[0] + r, c[1]), 0.15)
        self.axis((c[0], c[1] - r), (c[0], c[1] + r), 0.15)

    # ------------------------------------------------------------------ hatching
    def hatch(self, pts: Sequence[Point], material: str = "steel", holes: Iterable[Sequence[Point]] = (),
              spacing: Optional[float] = None) -> None:
        """Standard hatching (ISO 128-50 and building practice) inside a polygon, holes left out."""
        with part(family=("hatching",)):
            holes = list(holes)
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            box = Box(min(xs), min(ys), max(xs), max(ys))
            path = " -- ".join(pt(p) for p in pts) + " -- cycle"
            for h in holes:
                path += " " + " -- ".join(pt(p) for p in h) + " -- cycle"
            key, before = tuple(map(tuple, pts)), len(self.commands)
            if current(kind="fills").get("fill") and key not in self._grounds:     # asked for by the style, under the lines
                self.commands.append(r"\fill[white, even odd rule] " + path + ";")
                if len(self.commands) > before:
                    self._grounds[key] = "hatching"
            self.commands.append(r"\begin{scope}[even odd rule]\clip " + path + ";")
            size = max(box.x1 - box.x0, box.y1 - box.y0)
            step = spacing or min(0.14, max(0.06, size / 14))
            if material in ("steel", "metal"):
                self._hatch_lines(box, 45, step)
            elif material in ("light_metal", "aluminium"):
                self._hatch_lines(box, 45, step * 1.4)
                self._hatch_lines(box, 45, step * 1.4, offset=0.035)
            elif material == "masonry":
                self._hatch_lines(box, 45, step * 0.8)
            elif material == "wood":
                self._hatch_lines(box, 45, step * 1.3)
                self._hatch_lines(box, -45, step * 2.6)
            elif material in ("concrete", "reinforced_concrete"):
                self._concrete_pattern(box)
            elif material == "earth":
                self._hatch_lines(box, 45, step * 1.6)
                self._hatch_lines(box, -45, step * 1.6)
            else:
                self._hatch_lines(box, 45, step)
            self.commands.append(r"\end{scope}")
            self.soft.append(box)

    def _hatch_lines(self, box: Box, angle: float, step: float, offset: float = 0.0) -> None:
        cx, cy = (box.x0 + box.x1) / 2, (box.y0 + box.y1) / 2
        r = math.hypot(box.x1 - box.x0, box.y1 - box.y0) / 2 + step
        a = math.radians(angle)
        d, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
        k = -r + offset
        lines = []
        while k <= r:
            o = (cx + n[0] * k, cy + n[1] * k)
            lines.append(f"{pt((o[0] - d[0] * r, o[1] - d[1] * r))} -- {pt((o[0] + d[0] * r, o[1] + d[1] * r))}")
            k += step
        if lines:
            self.commands.append(Ink(r"\draw[rc thin] " + " ".join(lines) + ";"))

    def _concrete_pattern(self, box: Box) -> None:
        """Concrete: dots and small triangles (fixed seed: the same drawing every time)."""
        rng = random.Random(round(box.x0 * 100) * 7919 + round(box.y0 * 100))
        area = (box.x1 - box.x0) * (box.y1 - box.y0)
        count = int(min(600, max(6, area * 9)))
        for i in range(count):
            x, y = rng.uniform(box.x0, box.x1), rng.uniform(box.y0, box.y1)
            if i % 3 == 0:
                s, a = 0.05, rng.uniform(0, 2 * math.pi)
                tri = [(x + s * math.cos(a + k * 2.094), y + s * math.sin(a + k * 2.094)) for k in range(3)]
                self.commands.append(Ink(r"\draw[rc thin] " + " -- ".join(pt(p) for p in tri) + " -- cycle;"))
            else:
                self.commands.append(Ink(rf"\fill {pt((x, y))} circle (0.012);"))

    # ------------------------------------------------------------------ texts
    def _box(self, p: Point, label: str, anchor: str, font: str, rotate: float) -> Box:
        w, h = text_size(label, font)
        if abs(abs(rotate) - 90) < 1:
            w, h = h, w
            ax, ay = _ANCHORS.get(anchor, (0.5, 0.5))
            if rotate > 0:   # a text turned by +90 degrees has its "south" on the right
                ax, ay = 1 - ay, ax
            else:
                ax, ay = ay, 1 - ax
        else:
            ax, ay = _ANCHORS.get(anchor, (0.5, 0.5))
        return Box(p[0] - ax * w, p[1] - ay * h, p[0] + (1 - ax) * w, p[1] + (1 - ay) * h)

    def cost(self, box: Box) -> float:
        """How bad a text box is: touching a text is forbidden, crossing lines is penalised."""
        cost = 0.0
        for other in self.texts:
            ov = box.grow(_text_gap()).overlap(other)
            if ov > 0:
                cost += 1000 + ov * 1000
        if self._look is not None and not {"label_position", "label_shift"} & set(self._look):
            for other in reserved():
                ov = box.grow(_text_gap()).overlap(other)
                if ov > 0:
                    cost += 1000 + ov * 1000
        inner = box.grow(-physical(0.02))
        cost += 10 * sum(1 for a, b in self.segments if _segment_hits_box(a, b, inner))
        cost += 3 * sum(1 for s in self.soft if inner.overlap(s) > 0)
        return cost

    def place_text(self, candidates: Sequence[Tuple], label: str, font: str = r"\footnotesize",
                   rotate: float = 0.0, options: str = "", raw: bool = True) -> Tuple[Point, str]:
        """Write ``label`` at the best candidate ``(point, anchor[, rotation])``.

        The best candidate touches no text and crosses the fewest lines; on a
        tie the first one wins, so candidates are listed by preference. When
        every candidate touches a text, rings of growing size around the first
        one are searched for the nearest free place.
        """
        text = label if raw else safe_text(label)
        with part(*text_names(text)):
            look = current(kind="text")
            if look:
                text = write_label(text, look)
                if not text:
                    return candidates[0][0], candidates[0][1]
                font = label_font(font, look)
                candidates = _turned(candidates, look)
            self._look = look
            try:
                return self._place(candidates, text, font, rotate, options, "label_position" in look)
            finally:
                self._look = None

    def _place(self, candidates: Sequence[Tuple], text: str, font: str, rotate: float, options: str,
               fixed: bool) -> Tuple[Point, str]:
        """Write a text at its best place (``fixed``: one of the candidates, whatever is there)."""
        best, best_cost = None, None
        for cand in candidates:
            p, anchor = cand[0], cand[1]
            rot = cand[2] if len(cand) > 2 else rotate
            c = self.cost(self._box(p, text, anchor, font, rot))
            if best_cost is None or c < best_cost - 1e-9:
                best, best_cost = (p, anchor, rot), c
            if c == 0:
                break
        if best_cost >= 1000 and not fixed:
            rot = best[2]
            origin = candidates[0][0]
            _, h = text_size(text, font)
            nearest = None
            for ring in range(1, 15):
                r = ring * (h + physical(0.05))
                for i in range(16):
                    ang = 2 * math.pi * i / 16 + math.pi / 2
                    p = (origin[0] + r * math.cos(ang) * 1.6, origin[1] + r * math.sin(ang))
                    c = self.cost(self._box(p, text, "center", font, rot))
                    if c < 1000:
                        c += 6 * ring   # a little farther is better than across a line
                        if nearest is None or c < nearest[0]:
                            nearest = (c, p)
                if nearest and nearest[0] <= 6 * (ring + 1):
                    break
            if nearest:
                best = (nearest[1], "center", rot)
        self.put_text(best[0], text, best[1], font, best[2], options)
        return best[0], best[1]

    def put_text(self, p: Point, text: str, anchor: str = "center", font: str = r"\footnotesize",
                 rotate: float = 0.0, options: str = "") -> None:
        """A text at a fixed place (titles, marks); later texts avoid it."""
        if self._look is None:
            with part(*text_names(text)):
                look = current(kind="text")
                if look:
                    text, font = write_label(text, look), label_font(font, look)
                    if not text:
                        return
                    (p, anchor, *turn), = _turned([(p, anchor, rotate)], look)
                    rotate = turn[0] if turn else rotate
                self._look = look
                try:
                    self.put_text(p, text, anchor, font, rotate, options)
                finally:
                    self._look = None
            return
        look = self._look
        record(text)
        if "label_shift" in look:
            p = (p[0] + physical(look["label_shift"][0] / 10), p[1] + physical(look["label_shift"][1] / 10))
        opts = [f"anchor={anchor}", f"font={font}", "inner sep=1pt"]
        if rotate:
            opts.append(f"rotate={tikz(rotate)}")
        if options:
            opts.append(options)
        listed = ", ".join(opts)
        if look:
            listed = node_options(listed, {k: v for k, v in look.items() if k in ("color", "label_color", "opacity")},
                                  placed=True)
        self.commands.plain(rf"\node[{listed}] at {pt(p)} {{{text}}};")
        self.texts.append(self._box(p, text, anchor, font, rotate))
        if "label_position" in look or "label_shift" in look:
            note_moved(self._box(p, text, anchor, font, rotate).grow(-physical(0.02)))

    def label(self, p: Point, text: str, prefer: str = "above", distance: float = 0.12,
              font: str = r"\footnotesize", raw: bool = True) -> Tuple[Point, str]:
        """Label of a point (a value, a name): eight places around it, starting with ``prefer``."""
        d = physical(distance)
        around = {
            "above": ((p[0], p[1] + d), "south"), "below": ((p[0], p[1] - d), "north"),
            "right": ((p[0] + d, p[1]), "west"), "left": ((p[0] - d, p[1]), "east"),
            "above right": ((p[0] + d, p[1] + d), "south west"), "above left": ((p[0] - d, p[1] + d), "south east"),
            "below right": ((p[0] + d, p[1] - d), "north west"), "below left": ((p[0] - d, p[1] - d), "north east"),
        }
        order = [prefer] + [k for k in around if k != prefer]
        candidates = [around[k] for k in order if k in around]
        near = list(candidates)
        for k in (2.5, 4.5):
            candidates += [((p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k), a) for q, a in near]
        return self.place_text(candidates, text, font, raw=raw)

    # ------------------------------------------------------------------ dimensions
    def _dimension_name(self, label: str) -> str:
        """The symbol of a dimension (``$L = 3$``), else its rank: ``dimension_3``."""
        self.dimension_count += 1
        return symbol_name(label) if re.match(r"\$\\?[A-Za-z]", label) else f"dimension_{self.dimension_count}"

    def dimension(self, a: Point, b: Point, offset: float, label: str, style: str = "arrows",
                  font: str = r"\footnotesize", gap: float = 0.1, extension: float = 0.15,
                  extension_lines: bool = True) -> None:
        """ISO 129 linear dimension between a and b, offset by ``offset`` cm on the left normal of a->b.

        ``style`` is ``arrows`` (mechanical drawing) or ``ticks`` (building
        drawing, oblique strokes). The text goes above the middle, else along
        the line, else outside.
        """
        with part(self._dimension_name(label), family=("dimensions",)):
            d = (b[0] - a[0], b[1] - a[1])
            length = math.hypot(*d)
            if length < 1e-9:
                return
            u = (d[0] / length, d[1] / length)
            n = (-u[1], u[0])
            s = 1 if offset >= 0 else -1
            A = (a[0] + n[0] * offset, a[1] + n[1] * offset)
            B = (b[0] + n[0] * offset, b[1] + n[1] * offset)
            if extension_lines and abs(offset) > gap:
                for p, q in ((a, A), (b, B)):
                    self.segment((p[0] + n[0] * gap * s, p[1] + n[1] * gap * s),
                                 (q[0] + n[0] * extension * s, q[1] + n[1] * extension * s), "rc thin")
            if style == "ticks":
                self.segment(A, B, "rc thin")
                for Q in (A, B):
                    self.segment((Q[0] - 0.09 * (u[0] + n[0]), Q[1] - 0.09 * (u[1] + n[1])),
                                 (Q[0] + 0.09 * (u[0] + n[0]), Q[1] + 0.09 * (u[1] + n[1])), "rc medium")
            elif length < 0.55:   # short dimension: arrows outside
                for Q, sign in ((A, -1), (B, 1)):
                    self.commands.append(
                        rf"\draw[rc thin, rc arrow] {pt((Q[0] + sign * u[0] * 0.45, Q[1] + sign * u[1] * 0.45))} -- {pt(Q)};")
                self.segment(A, B, "rc thin")
            else:
                self.commands.append(rf"\draw[rc dim] {pt(A)} -- {pt(B)};")
                self._register([A, B])
            angle = math.degrees(math.atan2(u[1], u[0]))
            if angle > 90.01 or angle <= -90:
                angle -= 180 if angle > 0 else -180
            # The text reads from below or from the right: its reading normal points up or left.
            up = (-math.sin(math.radians(angle)), math.cos(math.radians(angle)))
            mid = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
            w, _ = text_size(label, font)
            candidates: List[Tuple] = []
            for t in (0.0, 0.3, -0.3):
                if abs(t) > 0 and length < w + 0.4:
                    continue
                m = (mid[0] + u[0] * t * length, mid[1] + u[1] * t * length)
                candidates.append(((m[0] + up[0] * 0.03, m[1] + up[1] * 0.03), "south"))
            for t in (0.0, 0.3, -0.3):
                m = (mid[0] + u[0] * t * length, mid[1] + u[1] * t * length)
                candidates.append(((m[0] - up[0] * 0.05, m[1] - up[1] * 0.05), "north"))
            if length < w + 0.4 and abs(u[0]) < 0.9:   # short, not horizontal: horizontal text beside it
                side = (n[0] * s, n[1] * s)
                horiz = "west" if side[0] > 0.3 else "east" if side[0] < -0.3 else ("south" if side[1] > 0 else "north")
                candidates[0:0] = [((mid[0] + side[0] * k, mid[1] + side[1] * k), horiz, 0.0) for k in (0.1, 0.45)]
            out = length / 2 + w / 2 + (0.5 if length < 0.55 else 0.25)   # beyond one end, past the outside arrow
            candidates += [((mid[0] + u[0] * out, mid[1] + u[1] * out), "south"),
                           ((mid[0] - u[0] * out, mid[1] - u[1] * out), "south")]
            self.place_text(candidates, label, font, rotate=angle)

    def chain_dimensions(self, points: Sequence[Point], offset: float, labels: Sequence[str],
                         style: str = "arrows", font: str = r"\footnotesize") -> None:
        """Chained dimensions along a line of aligned points."""
        for (a, b), lab in zip(zip(points, points[1:]), labels):
            self.dimension(a, b, offset, lab, style, font)

    def diameter(self, c: Point, r: float, label: str, angle: float = 45.0) -> None:
        """Diameter dimension with a leader line, the text outside the circle."""
        with part(self._dimension_name(label), family=("dimensions",)):
            a = math.radians(angle)
            p = (c[0] + r * math.cos(a), c[1] + r * math.sin(a))
            q = (c[0] + (r + 0.6) * math.cos(a), c[1] + (r + 0.6) * math.sin(a))
            self.commands.append(rf"\draw[rc thin, {{Stealth[length=1.9mm,width=0.75mm]}}-] {pt(p)} -- {pt(q)};")
            self._register([p, q])
            side = "west" if math.cos(a) >= 0 else "east"
            self.place_text([(q, side), (q, "south"), (q, "north")], label)

    def leader(self, target: Point, label: str, toward: Point, font: str = r"\footnotesize",
               dot: bool = True) -> None:
        """Leader line from a point (a bar, a part) to a label near ``toward``; the label moves up or
        down step by step when the place is taken."""
        with part(family=("labels", "leaders",)):
            side = "west" if toward[0] >= target[0] else "east"
            h = text_size(label, font)[1] + 0.05
            candidates = [((toward[0], toward[1] + k * h), side) for k in (0, -1, 1, -2, 2, -3, 3, -4, 4)]
            q, anchor = self._best(candidates, label, font)
            start = "{Circle[length=0.8mm]}-" if dot else "-"
            self.commands.append(rf"\draw[rc thin, {start}] {pt(target)} -- {pt(q)};")
            self._register([target, q])
            self.put_text(q, label, anchor, font)

    def _best(self, candidates, label, font):
        scored = [(self.cost(self._box(p, label, a, font, 0)), i, (p, a)) for i, (p, a) in enumerate(candidates)]
        return min(scored)[2]

    # ------------------------------------------------------------------ standard symbols
    def ground(self, a: Point, b: Point, depth: float = 0.12) -> None:
        """Ground or frame: a line with short hatches under it."""
        with part(family=("ground",)):
            self.segment(a, b, "rc medium")
            length = math.hypot(b[0] - a[0], b[1] - a[1])
            n = max(3, int(length / 0.12))
            lines = []
            for i in range(n + 1):
                x = a[0] + (b[0] - a[0]) * i / n
                y = a[1] + (b[1] - a[1]) * i / n
                lines.append(f"{pt((x, y))} -- {pt((x - depth, y - depth))}")
            self.commands.append(r"\draw[rc thin] " + " ".join(lines) + ";")

    def support_pin(self, p: Point, size: float = 0.42) -> float:
        """Pin support under a point of a beam; returns the height of the ground line."""
        with part(family=("supports",)):
            self.polygon([p, (p[0] - size * 0.66, p[1] - size), (p[0] + size * 0.66, p[1] - size)], "rc medium")
            y = p[1] - size
            self.ground((p[0] - size, y), (p[0] + size, y))
            return y

    def support_roller(self, p: Point, size: float = 0.42) -> float:
        """Roller support; returns the height of the ground line."""
        with part(family=("supports",)):
            self.polygon([p, (p[0] - size * 0.66, p[1] - size * 0.8), (p[0] + size * 0.66, p[1] - size * 0.8)],
                         "rc medium")
            y = p[1] - size * 0.8
            for dx in (-size * 0.36, size * 0.36):
                self.circle((p[0] + dx, y - 0.08), 0.08, "rc medium")
            y -= 0.16
            self.ground((p[0] - size, y), (p[0] + size, y))
            return y

    def support_fixed(self, p: Point, height: float = 0.9, side: int = -1) -> None:
        """Fixed support: a hatched vertical wall on the ``side`` of the point (-1: left)."""
        with part(family=("supports",)):
            x = p[0]
            top, bottom = (x, p[1] + height / 2), (x, p[1] - height / 2)
            self.segment(top, bottom, "rc thick")
            n = max(4, int(height / 0.12))
            lines = []
            for i in range(n + 1):
                y = bottom[1] + height * i / n
                lines.append(f"{pt((x, y))} -- {pt((x + side * 0.15, y - 0.15))}")
            self.commands.append(r"\draw[rc thin] " + " ".join(lines) + ";")

    def section_marks(self, a: Point, b: Point, name: str, direction: Point) -> None:
        """Cutting plane A-A: thick end strokes, arrows in the viewing direction, letters."""
        with part(family=("section_marks",)):
            for p in (a, b):
                d = (b[0] - a[0], b[1] - a[1]) if p is a else (a[0] - b[0], a[1] - b[1])
                n = math.hypot(*d) or 1
                q = (p[0] - d[0] / n * 0.35, p[1] - d[1] / n * 0.35)
                self.segment(q, p, "line width=1.1pt")
                tip = (q[0] + direction[0] * 0.5, q[1] + direction[1] * 0.5)
                self.arrow(q, tip, "rc medium")
                self.label(tip, rf"\textbf{{{name}}}", "right" if direction[0] >= 0 else "left", font=r"\small")
            self.segment(a, b, "rc cut", register=False)

    def title_block(self, origin: Point, rows: Sequence[Tuple[str, str]], width: float = 8.0,
                    row_height: float = 0.5) -> None:
        """Title block: rows of ``label | value``, its lower right corner at ``origin``."""
        with part(family=("title_block",)):
            x1, y0 = origin
            x0 = x1 - width
            y1 = y0 + row_height * len(rows)
            self.rect((x0, y0), (x1, y1), "rc medium")
            split = x0 + width * 0.32
            self.segment((split, y0), (split, y1), "rc thin")
            for i, (key, value) in enumerate(reversed(list(rows))):
                y = y0 + row_height * i
                if i:
                    self.segment((x0, y), (x1, y), "rc thin")
                self.put_text((x0 + 0.1, y + row_height / 2), safe_text(key, 40), "west", r"\scriptsize")
                self.put_text((split + 0.1, y + row_height / 2), safe_text(value, 60), "west", r"\footnotesize")

    # ------------------------------------------------------------------ output
    def to_tikz(self) -> str:
        """The figure body: one ``tikzpicture`` that carries its own line styles."""
        return "\\begin{tikzpicture}[" + STYLES + "]\n" + "\n".join(self.commands) + "\n\\end{tikzpicture}"
