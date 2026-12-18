"""Tables of signs and variations drawn as scenes, laid out as tkz-tab does.

The LaTeX engine keeps tkz-tab for these tables. The Typst engine draws them
from this module, which follows tkz-tab's own geometry (``\\tkzTabInit`` and
``\\tkzTabLine`` in tkz-tab 2.12c) so both engines give the same table:

* the first column is ``lgt`` cm wide; each interval between two x values is
  ``espcl`` cm, with ``deltacl`` cm of margin at both ends;
* row ``i`` is ``h_i`` cm high; the x row comes first;
* a row title is centred in the first column, ``lgt - 0.4`` cm wide;
* under each x value a row shows a zero (dotted line and 0), a double bar, a
  dotted line or nothing, and each interval a sign or a hatched band.
"""

import re
from typing import Dict, List, Optional, Sequence, Tuple

from ..scene import Scene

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
        if self.colored:
            fills = {name: self.keys.get(name) or "white" for name in ("colorC", "colorL", "colorT", "colorV")}
            scene.rect((0, self.y(1)), (self.lgt, self.y(rows)), f"fill={fills['colorC']}")
            scene.rect((self.lgt, self.y(1)), (self.width, 0), f"fill={fills['colorL']}")
            scene.rect((self.lgt, self.y(1)), (self.width, self.y(rows)), f"fill={fills['colorT']}")
            scene.rect((0, 0), (self.lgt, self.y(1)), f"fill={fills['colorV']}")
        text_width = self.lgt - 0.4
        for row, (label, height) in enumerate(self.labels):
            centre = (self.lgt / 2, self.y(row) - height / 2)
            scene.node(centre, label, f"text width={_cm(text_width)}cm, align=center, inner sep=0pt")
        last = rows - 1 if self.nocadre else rows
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
            scene.node((round(self.x(column), 4), middle), value)

    def sign_line(self, scene: Scene, row: int, items: Sequence[str]) -> None:
        """One \\tkzTabLine: ``items`` alternate a mark under an x value and a sign."""
        top, bottom = self.y(row), self.y(row + 1)
        middle = (top + bottom) / 2
        lw = f"line width={self.lw}"
        if self.colored:
            scene.rect((self.lgt, top), (self.width, bottom))
        for index, raw in enumerate(items):
            item = raw.strip()
            if index % 2 == 0:
                x = self.x(index // 2)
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
                if item == "h":
                    dx = (0.5 + _points(self.lw)) / _PT_PER_CM
                    scene.fill([(left + dx, top - _half(self.lw)), (right - dx, top - _half(self.lw)),
                                (right - dx, bottom + _half(self.lw)), (left + dx, bottom + _half(self.lw))],
                               "pattern=north west lines, pattern color=black")
                else:
                    scene.node(((left + right) / 2, middle), f"${item}$")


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
