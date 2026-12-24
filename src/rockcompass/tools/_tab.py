"""Tables of signs and variations drawn as scenes, laid out as tkz-tab does.

The LaTeX engine keeps tkz-tab for these tables. The Typst engine draws them
from this module, which follows tkz-tab's own geometry (``\\tkzTabInit`` and
``\\tkzTabLine`` in tkz-tab 2.12c) so both engines give the same table:

* the first column is ``lgt`` cm wide; each interval between two x values is
  ``espcl`` cm, with ``deltacl`` cm of margin at both ends;
* row ``i`` is ``h_i`` cm high; the x row comes first;
* a row title is centred in the first column, ``lgt - 0.4`` cm wide;
* under each x value a row shows a zero (dotted line and 0), a double bar, a
  dotted line or nothing, and each interval a sign or a hatched band;
* a variation row (``\\tkzTabVar``) puts each value at the top or the bottom
  of the row, 2pt from the corner of its cell, in a white box with 2pt of
  inner and outer sep, and joins the boxes with ``latex'`` arrows that stop
  2pt short of them; an intermediate value (``\\tkzTabVal``) sits where the
  vertical through its x crosses the line between the two boxes' centres.
"""

import re
from typing import Dict, List, Optional, Sequence, Tuple

from ..scene import Between, Ref, Scene
from ..style import part

#: tkz-tab's defaults.
LGT, ESPCL, DELTACL, LW = 2.0, 3.0, 0.5, "0.4pt"
_PT_PER_CM = 72.27 / 2.54


def _number(value: str) -> float:
    match = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*(cm|mm|pt)?\s*", value)
    if not match:
        raise ValueError(value)
    number, unit = float(match.group(1)), match.group(2)
    return number / 10 if unit == "mm" else number / _PT_PER_CM if unit == "pt" else number


class TabLayout:
    """The grid of a tkz-tab table: where each row, column and cell is."""

    def __init__(self, labels: Sequence[Tuple[str, float]], x_values: Sequence[str],
                 options: Optional[Sequence[str]] = None) -> None:
        self.labels = list(labels)
        self.x_values = list(x_values)
        keys: Dict[str, str] = {}
        for option in options or []:
            key, _, value = (part.strip() for part in str(option).partition("="))
            keys[key] = value
        self.keys = keys
        self.lgt = _number(keys["lgt"]) if "lgt" in keys else LGT
        self.espcl = _number(keys["espcl"]) if "espcl" in keys else ESPCL
        self.deltacl = _number(keys["deltacl"]) if "deltacl" in keys else DELTACL
        self.lw = keys.get("lw") or LW
        if re.fullmatch(r"\d+(\.\d+)?", self.lw):
            self.lw += "cm"
        self.nocadre = "nocadre" in keys
        self.colored = "color" in keys
        self.intervals = len(self.x_values) - 1
        self.width = self.lgt + 2 * self.deltacl + self.espcl * self.intervals
        self._names: set = set()
        self._heights: Dict[str, bool] = {}
        self.tops: List[float] = [0.0]
        for _, height in self.labels:
            self.tops.append(self.tops[-1] + height)

    def y(self, row: int) -> float:
        """Height of the line above row ``row`` (row 0 is the x row)."""
        return -self.tops[row]

    def x(self, column: int) -> float:
        """Abscissa of the x value number ``column`` (from 0)."""
        return self.lgt + self.deltacl + self.espcl * column

    def frame(self, scene: Scene) -> None:
        """Backgrounds, row titles, frame and x values, as \\tkzTabInit draws them."""
        rows = len(self.labels)
        lw = f"line width={self.lw}"
        with part("background"):
            if self.colored:
                fills = {name: self.keys.get(name) or "white" for name in ("colorC", "colorL", "colorT", "colorV")}
                scene.rect((0, self.y(1)), (self.lgt, self.y(rows)), f"fill={fills['colorC']}")
                scene.rect((self.lgt, self.y(1)), (self.width, 0), f"fill={fills['colorL']}")
                scene.rect((self.lgt, self.y(1)), (self.width, self.y(rows)), f"fill={fills['colorT']}")
                scene.rect((0, 0), (self.lgt, self.y(1)), f"fill={fills['colorV']}")
        text_width = self.lgt - 0.4
        for row, (label, height) in enumerate(self.labels):
            centre = (self.lgt / 2, self.y(row) - height / 2)
            with part("row_titles", f"title_{row}"):
                scene.node(centre, label, f"text width={_cm(text_width)}cm, align=center, inner sep=0pt")
        last = rows - 1 if self.nocadre else rows
        with part("frame"):
            if self.nocadre:
                scene.line([(self.lgt, 0), (self.lgt, self.y(rows - 1))], lw)
                for row in range(1, last + 1):
                    scene.line([(0, self.y(row)), (self.width, self.y(row))], lw)
            else:
                for row in range(1, last + 1):
                    scene.line([(0, self.y(row)), (self.width, self.y(row))], lw)
                scene.rect((0, 0), (self.width, self.y(rows)), lw)
                scene.line([(self.lgt, 0), (self.lgt, self.y(rows))], lw)
        middle = self.y(0) - self.labels[0][1] / 2
        for column, value in enumerate(self.x_values):
            with part("x_values", f"x_value_{column + 1}"):
                scene.node((round(self.x(column), 4), middle), value)

    def sign_line(self, scene: Scene, row: int, items: Sequence[str]) -> None:
        """One \\tkzTabLine: ``items`` alternate a mark under an x value and a sign."""
        top, bottom = self.y(row), self.y(row + 1)
        middle = (top + bottom) / 2
        lw = f"line width={self.lw}"
        with part("background"):
            if self.colored:
                scene.rect((self.lgt, top), (self.width, bottom))
        for index, raw in enumerate(items):
            item = raw.strip()
            if index % 2 == 0:
                x = self.x(index // 2)
                with part(*_MARKS.get(item, ("marks",))):
                    if item == "z":
                        scene.line([(x, top), (x, bottom)], f"{lw}, dotted")
                        scene.node((x, middle), "$0$")
                    elif item == "t":
                        scene.line([(x, top), (x, bottom)], f"{lw}, dotted")
                    elif item == "d":
                        scene.line([(x, top - _half(self.lw)), (x, bottom + _half(self.lw))],
                                   f"{lw}, draw=black, double=white")
                    elif item:
                        scene.node((x, middle), f"${item}$")
            else:
                left, right = self.x(index // 2), self.x(index // 2 + 1)
                with part(*_SIGNS.get(item, ("signs",))[:2], f"sign_{index // 2 + 1}"):
                    if item == "h":
                        dx = (0.5 + _points(self.lw)) / _PT_PER_CM
                        scene.fill([(left + dx, top - _half(self.lw)), (right - dx, top - _half(self.lw)),
                                    (right - dx, bottom + _half(self.lw)), (left + dx, bottom + _half(self.lw))],
                                   "pattern=north west lines, pattern color=black")
                    else:
                        scene.node(((left + right) / 2, middle), f"${item}$")


    def variation_line(self, scene: Scene, row: int, items: Sequence[str]) -> None:
        """One \\tkzTabVar: each item is ``kind/value`` or ``kind/left/right``."""
        top, bottom = self.y(row), self.y(row + 1)
        half = _half(self.lw)
        with part("background"):
            if self.colored:
                scene.rect((self.lgt, top), (self.width, bottom))
        arrows, zone = 0, 0
        for index, raw in enumerate(items):
            parts = [part.strip() for part in raw.split("/", 2)]
            kind = parts[0]
            left = parts[1] if len(parts) > 1 else ""
            right = parts[2] if len(parts) > 2 else left   # pgffor repeats the last field
            entry = _VARIATION_KINDS.get(kind)
            x = self.x(index)
            if entry is not None:
                double, fl, fr, hatch = entry
                if double:
                    width = f"line width={self.lw}" if kind == "-D+" else "line width=0.4pt"
                    with part("double_bars"):
                        scene.line([(x, top - half), (x, bottom + half)], f"{width}, draw=black, double=white")
                for name, where, text in (("FL", fl, left), ("FR", fr, left if fl == fr else right)):
                    if where is not None:
                        with part("function_values", f"value_{index + 1}"):
                            self._value(scene, f"{name}{index + 1}r{row}", x, top, bottom, where, text)
                with part("hatching"):
                    if hatch:
                        dx = (0.5 + _points(self.lw)) / _PT_PER_CM
                        scene.fill([(x + dx, top), (self.x(index + 1), top), (self.x(index + 1), bottom),
                                    (x + dx, bottom)], "pattern=north west lines, pattern color=black")
                if arrows:
                    if zone == 0:
                        start, end = f"FR{index}r{row}", f"FL{index + 1}r{row}"
                        if start in self._names and end in self._names:
                            with part("arrows", self._slope(start, end), f"arrow_{index}"):
                                scene.link([Ref(start, ""), Ref(end, "")], _ARROW)
                    else:
                        zone = 0
                if hatch:
                    zone += 1
            arrows += 1

    def _value(self, scene: Scene, name: str, x: float, top: float, bottom: float,
               where: str, text: str) -> None:
        """A value box 2pt from the top (``high``) or bottom (``low``) of the row."""
        sep = _SEP / _PT_PER_CM
        high = where.startswith("high")
        anchor = ("north" if high else "south") + (" east" if "left" in where else " west" if "right" in where else "")
        dx = -sep if "left" in where else sep if "right" in where else 0.0
        at = (x + dx, (top - sep) if high else (bottom + sep))
        scene.node(at, text, f"{_VALUE}, anchor={anchor}", name)
        self._names.add(name)
        self._heights[name] = high

    def _slope(self, start: str, end: str) -> str:
        """The name of an arrow between two values: ``rising`` or ``falling``."""
        return "rising" if self._heights[end] else "falling"

    def intermediate(self, scene: Scene, row: int, start: int, end: int, position: float,
                     x_text: str, y_text: str, number: int = 0) -> None:
        """One \\tkzTabVal[draw]: an x between the x values ``start`` and ``end`` (from 1)
        and its image on the arrow of variation row ``row``, joined by a dotted arrow."""
        x = self.x(start - 1) + self.espcl * position * (end - start)
        middle = self.y(0) - self.labels[0][1] / 2
        fill_x = (self.keys.get("colorL") or "white") if self.colored else "white"
        fill_y = (self.keys.get("colorT") or "white") if self.colored else "white"
        with part("intermediate_values", f"intermediate_{number}"):
            scene.node((round(x, 4), middle), x_text, f"inner sep=0pt, fill={fill_x}")
        a, b = f"FR{start}r{row}", f"FL{end}r{row}"
        if a not in self._names or b not in self._names:
            return
        name = f"VAL{number}r{row}"
        with part("intermediate_values", f"intermediate_{number}"):
            scene.node(Between(Ref(a), Ref(b), x=x), y_text, f"{_VALUE}, fill={fill_y}", name)
            scene.link([(x, self.y(1)), Ref(name, "")], _FROM)


#: The names of what a sign row holds: under an x value, and between two of them.
_MARKS = {"z": ("marks", "zeros"), "t": ("marks", "separators"), "d": ("marks", "double_bars")}
_SIGNS = {"+": ("signs", "plus"), "-": ("signs", "minus"), "h": ("signs", "hatching")}
#: tkzTabVar's value kinds: (double bar, FL box, FR box, hatched interval after).
_VARIATION_KINDS = {
    "+": (False, "high", "high", False), "-": (False, "low", "low", False),
    "+V+": (False, "high left", "high right", False), "-V-": (False, "low left", "low right", False),
    "-V+": (False, "low left", "high right", False), "+V-": (False, "high left", "low right", False),
    "D+": (True, None, "high right", False), "D-": (True, None, "low right", False),
    "+D": (True, "high left", None, False), "-D": (True, "low left", None, False),
    "+C": (True, "high", "high", False), "-C": (True, "low", "low", False),
    "+D-": (True, "high left", "low right", False), "-D+": (True, "low left", "high right", False),
    "+D+": (True, "high left", "high right", False), "-D-": (True, "low left", "low right", False),
    "+CD+": (True, "high", "high right", False), "-CD+": (True, "low", "high right", False),
    "-CD-": (True, "low", "low right", False), "+CD-": (True, "high", "low right", False),
    "-DC+": (True, "low left", "high", False), "+DC-": (True, "high left", "low", False),
    "-DC-": (True, "low left", "low", False), "+DC+": (True, "high left", "high", False),
    "+DH": (True, "high left", None, True), "-DH": (True, "low left", None, True),
}
_SEP = 2.0   # tkz-tab's \tkzTabDefaultSep, in points
_VALUE = "inner sep=2pt, outer sep=2pt, fill=white"
_ARROW = "->, >=latex', shorten >=2pt, shorten <=2pt, draw=black"
_FROM = "->, >=latex', shorten >=2pt, shorten <=2pt, line width=0.4pt, draw=black, dotted"


def _cm(value: float) -> str:
    return f"{round(value, 4):g}"


def _points(width: str) -> float:
    number = re.match(r"\d+(?:\.\d+)?", width)
    value = float(number.group(0)) if number else 0.4
    if width.endswith("cm"):
        value *= _PT_PER_CM
    elif width.endswith("mm"):
        value *= _PT_PER_CM / 10
    return value


def _half(width: str) -> float:
    """Half a line width, in cm."""
    return _points(width) / 2 / _PT_PER_CM
