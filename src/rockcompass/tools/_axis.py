"""A two-dimensional axis the way PGFPlots draws it, built as a scene.

The ``plot`` and ``chart`` tools keep PGFPlots for the LaTeX engine (pixel
identity with the earlier releases). For the Typst engine they describe the
same figure with :class:`Axis`, which follows PGFPlots' own rules: the axis
box is the requested size minus 45pt, the automatic ticks use PGFPlots'
spacing algorithm (at most 35pt between ticks, at least 4 ticks, distances of
1, 2 or 5 times a power of ten), tick labels are numbers printed like
``\\pgfmathprintnumber``, the grid is ``thin`` and the ticks ``very thin,
gray``. Lengths given in points are TeX points.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from typing import Callable, Dict, Iterable, List, Optional, Sequence, Tuple

from ..scene import P, Ref, Scene, Table
from ..style import current, part, restored, stack, table_cell
from ..words import decimal, thousands

PT = 2.54 / 72.27                 # centimetres per TeX point
TICK_LENGTH = 0.15                # major tick length, cm
MARK_SIZE = 2.0                   # default mark size, pt
GROUP_X = "rc-xticklabels"
GROUP_Y = "rc-yticklabels"

Tick = Tuple[float, Optional[str]]     # value, LaTeX text of the label (None: print the number)


def auto_tick_step(low: float, high: float, length_pt: float, try_min: int = 4) -> float:
    """PGFPlots' default tick distance for an axis ``length_pt`` long."""
    span = high - low
    if span <= 0:
        return 1.0
    while True:
        wanted = max(try_min, int(length_pt / 35.0) + 1)
        step = span / (wanted - 1)
        exponent = math.floor(math.log10(step))
        mantissa = step / 10 ** exponent
        if mantissa < 1.5:
            mantissa = 1.0
        elif mantissa < 3.5:
            mantissa = 2.0
        elif mantissa < 7.5:
            mantissa = 5.0
        else:
            mantissa = 10.0
        step = mantissa * 10 ** exponent
        if len(step_ticks(low, high, step)) >= 2 or try_min >= 15:
            return step
        try_min += 1


def step_ticks(low: float, high: float, step: float) -> List[float]:
    """Multiples of ``step`` inside ``[low, high]``."""
    eps = 1e-6 * step
    start = math.ceil((low - eps) / step)
    end = math.floor((high + eps) / step)
    values = []
    for k in range(start, end + 1):
        value = k * step
        if abs(value) < eps:
            value = 0.0
        values.append(round(value, 12))
    return values


def print_number(value: float, precision: int = 2) -> str:
    """``\\pgfmathprintnumber`` with its defaults: fixed between 1e-1 and 1e4, else scientific."""
    if value == 0:
        return "0"
    exponent = math.floor(math.log10(abs(value)))
    if exponent > 4 or exponent < -1:
        mantissa = round(value / 10 ** exponent, precision)
        if abs(mantissa) >= 10:
            mantissa /= 10
            exponent += 1
        text = _fixed(mantissa, precision)
        if text in ("1", "-1"):
            return f"{'-' if text == '-1' else ''}10^{{{exponent}}}"
        return f"{text}\\cdot 10^{{{exponent}}}"
    return _fixed(value, precision)


def _fixed(value: float, precision: int) -> str:
    text = f"{round(value, precision):.{precision}f}".rstrip("0").rstrip(".")
    if text in ("-0", ""):
        text = "0"
    negative = text.startswith("-")
    digits = text.lstrip("-")
    whole, _, frac = digits.partition(".")
    if len(whole) > 3:
        groups = []
        while len(whole) > 3:
            groups.insert(0, whole[-3:])
            whole = whole[:-3]
        whole = thousands().join([whole] + groups)
    out = whole + (decimal("." + frac) if frac else "")
    return ("-" if negative else "") + out


#: How far along its axis a tick label may go (cm), the nearest place first.
_SHIFTS = [0.0] + [side * step / 100 for step in range(4, 41, 3) for side in (-1, 1)]


def _label_size(text: str, font: str) -> Tuple[float, float]:
    from ..drafting.drawing import text_size

    w, h = text_size(text, font or "\\normalsize")
    return w, min(h, 0.25) if re.fullmatch(r"\$-?[\d.,{}]+\$", text) else h


def _overlap(a: Sequence[float], b: Sequence[float]) -> bool:
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def _crosses(line: Sequence[Tuple[float, float]], box: Sequence[float], margin: float = 0.03) -> bool:
    """Whether a polyline goes through a box (Liang and Barsky's clipping)."""
    x0, y0, x1, y1 = box[0] - margin, box[1] - margin, box[2] + margin, box[3] + margin
    for (ax, ay), (bx, by) in zip(line, line[1:]):
        if max(ax, bx) < x0 or min(ax, bx) > x1 or max(ay, by) < y0 or min(ay, by) > y1:
            continue
        t0, t1, dx, dy = 0.0, 1.0, bx - ax, by - ay
        for p, q in ((-dx, ax - x0), (dx, x1 - ax), (-dy, ay - y0), (dy, y1 - ay)):
            if abs(p) < 1e-12:
                if q < 0:
                    t0 = 2.0
                    break
            elif p < 0:
                t0 = max(t0, q / p)
            else:
                t1 = min(t1, q / p)
        if t0 <= t1:
            return True
    return False


def drawn_lines(items: Iterable) -> List[List[Tuple[float, float]]]:
    """The lines of a scene as polylines (the curves and segments of its paths, scopes included)."""
    out: List[List[Tuple[float, float]]] = []
    for item in items:
        if hasattr(item, "items") and not hasattr(item, "path"):
            out += drawn_lines(item.items)
        if getattr(item, "command", "") not in ("draw", "filldraw") or not hasattr(item, "path"):
            continue
        line: List[Tuple[float, float]] = []
        for op in item.path.ops:
            if op[0] == "move":
                line = [op[1]]
                out.append(line)
            elif op[0] == "line" and line:
                line.append(op[1])
            elif op[0] == "curve" and line:
                (ax, ay), (bx, by), (cx, cy), (dx, dy) = line[-1], op[1], op[2], op[3]
                for i in range(1, 9):
                    t = i / 8
                    a, b, c, d = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3
                    line.append((a * ax + b * bx + c * cx + d * dx, a * ay + b * by + c * cy + d * dy))
            elif op[0] == "close" and line:
                line.append(line[0])
    return out


@dataclass
class AxisTicks:
    """How one axis gets its ticks: explicit pairs, a step, or PGFPlots' choice."""

    explicit: Optional[List[Tick]] = None
    step: Optional[float] = None


@dataclass
class LegendEntry:
    text: str                 # LaTeX (text mode, math between dollars)
    image: str = "line"       # "line" or "mark"
    options: str = ""         # line options of the image
    mark: Optional[str] = None
    mark_options: str = ""
    mark_size: float = MARK_SIZE
    names: Tuple[str, ...] = ()   # the element it stands for: its sample takes the same look


@dataclass
class Axis:
    """A 2D axis box: limits, size and decorations, mapped to scene centimetres.

    ``lines`` is ``"box"``, ``"left"``, ``"middle"`` or ``"none"``.
    """

    width: float
    height: float
    x_range: Tuple[float, float]
    y_range: Tuple[float, float]
    lines: str = "box"
    equal: bool = False
    x_ticks: AxisTicks = field(default_factory=AxisTicks)
    y_ticks: AxisTicks = field(default_factory=AxisTicks)
    grid: str = "none"                  # "major", "minor", "both", "none"
    grid_options: str = "thin, black!25"
    tick_label_font: str = ""           # e.g. "\\small"
    grid_axes: str = "both"             # which axes have grid lines: "x", "y" or "both"
    arrows: bool = True                 # arrow tips on "left" and "middle" axis lines
    x_tick_marks: bool = True           # False: PGFPlots' major x tick style={draw=none}
    y_tick_marks: bool = True
    x_tick_label_options: str = ""      # extra options of the x tick labels

    def __post_init__(self) -> None:
        self.x_min, self.x_max = self.x_range
        self.y_min, self.y_max = self.y_range
        w = self.width - 45 * PT
        h = self.height - 45 * PT
        dx, dy = self.x_max - self.x_min, self.y_max - self.y_min
        if self.equal:
            unit = min(w / dx, h / dy)
            w, h = unit * dx, unit * dy
        self.w, self.h = w, h
        self.sx, self.sy = w / dx, h / dy
        self.x0 = self._crossing(self.x_min, self.x_max)   # x where the y axis line stands (middle)
        self.y0 = self._crossing(self.y_min, self.y_max)
        self.xticks = self._ticks(self.x_ticks, self.x_min, self.x_max, w / PT)
        self.yticks = self._ticks(self.y_ticks, self.y_min, self.y_max, h / PT)
        self.legend: List[LegendEntry] = []
        #: Tick labels moved out of the way of a curve: ``("x", value)`` to a shift (cm) and an anchor.
        self.moved: Dict[Tuple[str, float], Tuple[float, float, str]] = {}

    # -- coordinates -----------------------------------------------------------------
    def p(self, x: float, y: float) -> Tuple[float, float]:
        """Scene point (cm) of the data point (x, y)."""
        return ((x - self.x_min) * self.sx, (y - self.y_min) * self.sy)

    def rel(self, u: float, v: float) -> Tuple[float, float]:
        """Scene point of the axis fraction (u, v), PGFPlots' ``rel axis cs``."""
        return (u * self.w, v * self.h)

    @staticmethod
    def _crossing(low: float, high: float) -> float:
        return min(max(0.0, low), high)

    @staticmethod
    def _ticks(spec: AxisTicks, low: float, high: float, length_pt: float) -> List[Tick]:
        if spec.explicit is not None:
            eps = 1e-9 * (high - low)
            return [(v, label) for v, label in spec.explicit if low - eps <= v <= high + eps]
        step = spec.step or auto_tick_step(low, high, length_pt)
        return [(v, None) for v in step_ticks(low, high, step)]

    # -- decorations ---------------------------------------------------------------------
    @property
    def boxed(self) -> bool:
        return self.lines == "box"

    def _tick_offset(self) -> float:
        """How far tick labels sit from the axis line (cm): half a tick when ticks are centred."""
        return 0.0 if self.boxed else TICK_LENGTH / 2

    def draw_background(self, scene: Scene) -> None:
        """The axis box in the bounding box, the grid, ticks, axis lines and tick labels."""
        scene.path(P().rect((0, 0), (self.w, self.h)))
        with part("grid"):
            if self.grid in ("major", "both"):
                if self.grid_axes in ("x", "both"):
                    for x, _ in self.xticks:
                        px = self.p(x, 0)[0]
                        scene.line([(px, 0), (px, self.h)], self.grid_options)
                if self.grid_axes in ("y", "both"):
                    for y, _ in self.yticks:
                        py = self.p(0, y)[1]
                        scene.line([(0, py), (self.w, py)], self.grid_options)
        if self.lines == "none":
            return
        with part("axis", "ticks"):
            self._draw_ticks(scene)
        self._draw_axis_lines(scene)
        self._draw_tick_labels(scene)

    def _draw_ticks(self, scene: Scene) -> None:
        t = TICK_LENGTH
        style = "very thin, gray"
        if self.boxed:
            for x, _ in self.xticks:
                px = self.p(x, 0)[0]
                if px < 1e-6 or px > self.w - 1e-6:
                    continue
                scene.line([(px, 0), (px, t)], style)
                scene.line([(px, self.h), (px, self.h - t)], style)
            for y, _ in self.yticks:
                py = self.p(0, y)[1]
                if py < 1e-6 or py > self.h - 1e-6:
                    continue
                scene.line([(0, py), (t, py)], style)
                scene.line([(self.w, py), (self.w - t, py)], style)
            return
        ax, ay = self._axis_position()
        for x, _ in self.xticks if self.x_tick_marks else ():
            px = self.p(x, 0)[0]
            scene.line([(px, ay - t / 2), (px, ay + t / 2)], style)
        for y, _ in self.yticks if self.y_tick_marks else ():
            py = self.p(0, y)[1]
            scene.line([(ax - t / 2, py), (ax + t / 2, py)], style)

    def _axis_position(self) -> Tuple[float, float]:
        """Scene x of the y axis line and scene y of the x axis line."""
        if self.lines == "middle":
            return self.p(self.x0, 0)[0], self.p(0, self.y0)[1]
        return 0.0, 0.0

    def _draw_axis_lines(self, scene: Scene) -> None:
        with part("axis"):
            if self.boxed:
                scene.draw(P().rect((0, 0), (self.w, self.h)))
                return
        ax, ay = self._axis_position()
        tip = "-stealth" if self.arrows else ""
        with part("axis", "x_axis"):
            scene.line([(0, ay), (self.w, ay)], tip)
        with part("axis", "y_axis"):
            scene.line([(ax, 0), (ax, self.h)], tip)

    def _label_text(self, value: float, label: Optional[str]) -> str:
        if label is not None:
            return label
        return f"${print_number(value)}$"

    def _draw_tick_labels(self, scene: Scene) -> None:
        font = f"font={self.tick_label_font}, " if self.tick_label_font else ""
        off = self._tick_offset()
        ax, ay = self._axis_position()
        middle = self.lines == "middle"
        with scene.scope(f"local bounding box={GROUP_X}"):
            for x, label in self.xticks:
                if middle and abs(x - self.x0) < 1e-9 * (self.x_max - self.x_min) and label is None:
                    continue
                px = self.p(x, 0)[0]
                extra = f", {self.x_tick_label_options}" if self.x_tick_label_options else ""
                dx, up, anchor = self.moved.get(("x", x), (0.0, -off, "north"))
                with part("axis", "x_axis", "tick_labels"):
                    scene.node((px + dx, ay + up), self._label_text(x, label), f"{font}anchor={anchor}{extra}")
        with scene.scope(f"local bounding box={GROUP_Y}"):
            for y, label in self.yticks:
                if middle and abs(y - self.y0) < 1e-9 * (self.y_max - self.y_min) and label is None:
                    continue
                py = self.p(0, y)[1]
                right, dy, anchor = self.moved.get(("y", y), (-off, 0.0, "east"))
                with part("axis", "y_axis", "tick_labels"):
                    scene.node((ax + right, py + dy), self._label_text(y, label), f"{font}anchor={anchor}")

    def clear_tick_labels(self, lines: Sequence[Sequence[Tuple[float, float]]]) -> None:
        """Move the tick labels that a curve crosses: along the axis first, else to its other side.

        ``lines`` are the polylines drawn (cm). Only for axes in the middle of
        the figure: elsewhere the labels are outside.
        """
        if self.lines != "middle":
            return
        off, sep = self._tick_offset(), 0.3333 * self._em()
        ax, ay = self._axis_position()
        boxes: Dict[Tuple[str, float], List[Tuple[Tuple[float, float, str], Tuple[float, float, float, float]]]] = {}
        for x, label in self.xticks:
            if label is None and abs(x - self.x0) < 1e-9 * (self.x_max - self.x_min):
                continue
            w, h = _label_size(self._label_text(x, label), self.tick_label_font)
            px, places = self.p(x, 0)[0], []
            for up in (False, True):
                y = ay + off + sep if up else ay - off - sep - h
                for dx in _SHIFTS:
                    if abs(dx) <= w / 2 + 0.2:
                        places.append(((dx, off if up else -off, "south" if up else "north"),
                                       (px + dx - w / 2, y, px + dx + w / 2, y + h)))
            boxes["x", x] = places
        for y, label in self.yticks:
            if label is None and abs(y - self.y0) < 1e-9 * (self.y_max - self.y_min):
                continue
            w, h = _label_size(self._label_text(y, label), self.tick_label_font)
            py, places = self.p(0, y)[1], []
            for right in (False, True):
                x = ax + off + sep if right else ax - off - sep - w
                for dy in _SHIFTS:
                    if abs(dy) <= h / 2 + 0.12:
                        places.append(((off if right else -off, dy, "west" if right else "east"),
                                       (x, py + dy - h / 2, x + w, py + dy + h / 2)))
            boxes["y", y] = places
        lines = [*lines, [(ax, 0.0), (ax, self.h)], [(0.0, ay), (self.w, ay)]]
        taken = {key: places[0][1] for key, places in boxes.items()}
        for key, places in boxes.items():
            for place, box in places:
                others = (b for k, b in taken.items() if k != key)
                if not any(_crosses(line, box) for line in lines) and not any(_overlap(box, b) for b in others):
                    if place != places[0][0]:
                        self.moved[key], taken[key] = place, box
                    break

    def _em(self) -> float:
        return {"\\tiny": 5.0, "\\scriptsize": 7.0, "\\footnotesize": 8.0, "\\small": 9.0}.get(self.tick_label_font, 10.0) * PT

    def has_tick_labels(self, axis: str) -> bool:
        ticks = self.xticks if axis == "x" else self.yticks
        if self.lines == "none" or not ticks:
            return False
        if self.lines != "middle":
            return True
        cross = self.x0 if axis == "x" else self.y0
        span = (self.x_max - self.x_min) if axis == "x" else (self.y_max - self.y_min)
        return any(abs(v - cross) >= 1e-9 * span or lab is not None for v, lab in ticks)

    # -- descriptions --------------------------------------------------------------------
    def draw_labels(self, scene: Scene, xlabel: str, ylabel: str, middle_style: bool = True) -> None:
        """Axis labels. ``middle``: at the arrow ends (the ``plot`` tool's style)."""
        if not xlabel and not ylabel:
            return
        if self.lines == "middle" and middle_style:
            ax, ay = self._axis_position()
            off = TICK_LENGTH / 2
            with part("axis_labels", "x_label"):
                if xlabel:
                    scene.node((self.w, ay - off), xlabel, "anchor=west")
            with part("axis_labels", "y_label"):
                if ylabel:
                    scene.node((ax - off, self.h), ylabel, "anchor=south")
            return
        with part("axis_labels", "x_label"):
            if xlabel:
                if self.has_tick_labels("x"):
                    at = Ref(GROUP_X, "south", x=self.w / 2)
                else:
                    at = (self.w / 2, -self._tick_offset())
                scene.node(at, xlabel, "anchor=north")
        with part("axis_labels", "y_label"):
            if ylabel:
                if self.has_tick_labels("y"):
                    at = Ref(GROUP_Y, "west", y=self.h / 2)
                else:
                    at = (-self._tick_offset(), self.h / 2)
                scene.node(at, ylabel, "anchor=south, rotate=90")

    def draw_title(self, scene: Scene, title: str, yshift_pt: float = 6.0) -> None:
        if title:
            with part("title"):
                scene.node((self.w / 2, self.h + yshift_pt * PT), title, "anchor=south")

    def add_legend(self, entry: LegendEntry) -> None:
        entry.names = entry.names or stack()
        self.legend.append(entry)

    def draw_legend(self, scene: Scene, position: str = "north east", align: str = "left",
                    font: str = "") -> None:
        """The legend box: PGFPlots' matrix of small images and texts.

        The spaces are PGFPlots' own, measured from its output: 3pt from the frame to an
        image, 2pt from the image to its text, 5pt from the text to the frame (a line's
        image is half its line width longer at each end).
        """
        entries = []
        for k, entry in enumerate(self.legend, start=1):
            with restored(entry.names):
                if current().get("show") is False:                           # its curve is hidden
                    continue
                image = legend_image(entry)
            entries.append((image, table_cell(entry.text, "legend", f"legend_{k}")))
        if not entries:
            return
        with part("legend"):
            self._legend_box(scene, entries, position, align, font)

    def _legend_box(self, scene: Scene, entries: List[Tuple[Scene, str]], position: str, align: str, font: str) -> None:
        cell = {"left": "l", "right": "r"}.get(align, "c")
        box = "draw=black, fill=white, inner xsep=0pt, inner ysep=2pt" + (f", font={font}" if font else "")
        if position == "below":
            # One row: image and text pairs, 0.4cm apart (legend columns=-1, column sep=0.4cm).
            columns = "@{\\hspace{0.4cm}}".join(f"c@{{\\hspace{{2pt}}}}{cell}" for _ in entries)
            table = Table("@{\\hspace{3pt}}" + columns + "@{\\hspace{5pt}}", tabcolsep="2pt")
            row = []
            for entry in entries:
                row += entry
            table.add(*row)
            scene.node(self.rel(0.5, -0.2), table, f"anchor=north, {box}")
            return
        # tabcolsep only bounds a coloured text's ground here: no further than the image beside it
        table = Table("@{\\hspace{3pt}}c@{\\hspace{2pt}}" + cell + "@{\\hspace{5pt}}", tabcolsep="2pt")
        for entry in entries:
            table.add(*entry)
        places = {
            "north east": ((0.97, 0.97), "north east"),
            "north west": ((0.03, 0.97), "north west"),
            "south east": ((0.97, 0.03), "south east"),
            "south west": ((0.03, 0.03), "south west"),
            "outer north east": ((1.03, 1.0), "north west"),
        }
        (u, v), anchor = places.get(position, places["north east"])
        scene.node(self.rel(u, v), table, f"anchor={anchor}, {box}")

    def clip(self, scene: Scene) -> None:
        scene.clip(P().rect((0, 0), (self.w, self.h)))


def legend_image(entry: LegendEntry) -> Scene:
    """The small picture of a legend row: a 0.6cm line, a mark in its middle."""
    image = Scene(baseline="-0.25em")
    if entry.image == "area":
        # PGFPlots' area legend: a 0.6cm by 0.2cm box.
        image.rect((0, -0.1), (0.6, 0.1), entry.options, "filldraw")
        return image
    if entry.image == "line":
        from ..scene.options import State

        half = State().apply(entry.options).line_width / 2 * PT
        image.path(P().move((-half, 0)).line((0.6 + half, 0)))
        image.line([(0, 0), (0.3, 0), (0.6, 0)], entry.options)
    if entry.mark:
        draw_mark(image, entry.mark, (0.3, 0), entry.mark_size, entry.mark_options)
    return image


def draw_mark(scene: Scene, mark: str, at: Sequence[float], size_pt: float, options: str) -> None:
    """A PGF plot mark centred at ``at``: ``*``, ``o``, ``x``, ``+``, ``square*``, ``diamond*``, ``triangle*``..."""
    s = size_pt * PT
    x, y = at
    filled = mark.endswith("*")
    name = mark.rstrip("*") if mark != "*" else "*"
    if name in ("*", "o"):
        path = P().circle((x, y), s)
    elif name == "square":
        path = P().rect((x - s, y - s), (x + s, y + s))
    elif name == "triangle":
        a = math.radians(30)
        path = P.poly([(x, y + s), (x + s * math.cos(a), y - s * math.sin(a)),
                       (x - s * math.cos(a), y - s * math.sin(a))], closed=True)
    elif name == "diamond":
        path = P.poly([(x, y + s), (x + 0.75 * s, y), (x, y - s), (x - 0.75 * s, y)], closed=True)
    elif name == "x":
        k = 0.70710678 * s
        path = P().move((x - k, y - k)).line((x + k, y + k)).move((x - k, y + k)).line((x + k, y - k))
        filled = False
    elif name == "+":
        path = P().move((x - s, y)).line((x + s, y)).move((x, y + s)).line((x, y - s))
        filled = False
    else:
        path = P().circle((x, y), s)
        filled = mark == "*"
    if mark == "*" or filled:
        scene.filldraw(path, options)
    else:
        scene.draw(path, options)


def smooth_path(points: Sequence[Tuple[float, float]], tension: float = 0.55) -> P:
    """TikZ's ``smooth`` plot handler: Bezier segments through ``points``."""
    path = P()
    if not points:
        return path
    path.move(points[0])
    if len(points) == 1:
        return path
    k = 0.2775 * tension
    support = points[0]
    for i in range(1, len(points) - 1):
        p0, p1, p2 = points[i - 1], points[i], points[i + 1]
        d = (k * (p2[0] - p0[0]), k * (p2[1] - p0[1]))
        path.curve(support, (p1[0] - d[0], p1[1] - d[1]), p1)
        support = (p1[0] + d[0], p1[1] + d[1])
    path.curve(support, points[-1], points[-1])
    return path


def sample_pieces(f: Callable, a: float, b: float, samples: int,
                  restrict: Optional[Tuple[float, float]] = None) -> List[List[Tuple[float, float]]]:
    """PGFPlots' samples of ``f`` on ``[a, b]``: pieces split where ``f`` is not finite
    (``unbounded coords=jump``), values clamped to ``restrict`` (``restrict y to domain*``)."""
    import numpy as np

    xs = np.linspace(a, b, samples) if samples > 1 else np.array([a])
    with np.errstate(all="ignore"):
        ys = np.asarray(f(xs), dtype=float)
    if ys.shape != xs.shape:
        ys = np.full_like(xs, float(ys))
    pieces: List[List[Tuple[float, float]]] = [[]]
    for x, y in zip(xs, ys):
        if not math.isfinite(y):
            if pieces[-1]:
                pieces.append([])
            continue
        if restrict is not None:
            y = min(max(y, restrict[0]), restrict[1])
        pieces[-1].append((float(x), float(y)))
    return [piece for piece in pieces if piece]
