"""Read TikZ-like option lists for the Typst translator.

Every option a scene uses must be known here. The reader turns an option
list into a :class:`State` (colours, line width, dashes, arrow tips, node
settings, transformation) the same way TikZ would. An option the reader does
not know is collected in :attr:`State.unknown`, so a test can list them.
"""

import math
import re
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, field, replace
from typing import Dict, Iterator, List, Optional, Sequence, Tuple

from ..render.colors import BASE_COLORS, code_rgb

RGB = Tuple[float, float, float]

# -- lengths --------------------------------------------------------------------

_UNITS = {"pt": 1.0, "mm": 72.27 / 25.4, "cm": 72.27 / 2.54, "in": 72.27, "bp": 72.27 / 72, "sp": 1 / 65536}
_LENGTH = re.compile(r"^\s*([-+]?\d*\.?\d+(?:e[-+]?\d+)?)\s*(pt|mm|cm|in|bp|sp|em|ex)?\s*$", re.I)


def length(text: str, em: float = 10.0, default_unit: str = "pt") -> float:
    """A TeX length in points (``em`` gives the size of an em in points)."""
    text = str(text).strip().replace("\\pgflinewidth", "")
    total = 0.0
    # Sums such as "1.9mm+0.4pt" or "2pt + 0.5em".
    for part in re.findall(r"[-+]?[^-+]+", text.replace(" ", "")):
        match = _LENGTH.match(part)
        if not match:
            raise ValueError(f"not a length: {text!r}")
        value, unit = float(match.group(1)), (match.group(2) or default_unit).lower()
        if unit == "em":
            total += value * em
        elif unit == "ex":
            total += value * em * 0.431
        else:
            total += value * _UNITS[unit]
    return total


CM = _UNITS["cm"]


# -- colours -----------------------------------------------------------------------

class CMYKColor(tuple):
    """An RGB triple for a colour that xcolor keeps in the CMYK model (``cyan!10``): the PDF
    then holds the CMYK values, and viewers show them differently from the RGB ones."""

    cmyk: Tuple[float, float, float, float]

    def __new__(cls, cmyk: Tuple[float, float, float, float]) -> "CMYKColor":
        c, m, y, k = cmyk
        color = super().__new__(cls, (1 - min(1.0, c + k), 1 - min(1.0, m + k), 1 - min(1.0, y + k)))
        color.cmyk = tuple(cmyk)  # type: ignore[assignment]
        return color


# xcolor's base colours defined in the CMYK model.
_CMYK_BASE = {"cyan": (1.0, 0.0, 0.0, 0.0), "magenta": (0.0, 1.0, 0.0, 0.0), "yellow": (0.0, 0.0, 1.0, 0.0)}


def _as_cmyk(color: Sequence[float]) -> Tuple[float, ...]:
    """xcolor's conversion into CMYK, with its default undercolour removal."""
    if isinstance(color, CMYKColor):
        return color.cmyk
    c, m, y = (1 - v for v in color)
    k = min(c, m, y)
    return (c - k, m - k, y - k, k)


def mix(expression: str, defined: Optional[Dict[str, RGB]] = None) -> RGB:
    """RGB of an xcolor expression: ``blue``, ``red!60!black``, ``gray!30``, ``-green``.

    An expression that starts with a CMYK colour is mixed in CMYK, as xcolor does,
    and comes back as a :class:`CMYKColor`.
    """
    text = expression.strip()
    complement = text.startswith("-")
    text = text.lstrip("-")
    parts = text.split("!")

    def base(name: str) -> RGB:
        name = name.strip()
        if ":" in name and ";" in name or re.match(r"^rgb\s*(,\s*[\d.]+)?\s*:", name):
            return _extended(name)
        if defined and name in defined:
            return defined[name]
        if name in BASE_COLORS:
            return tuple(float(c) for c in BASE_COLORS[name])  # type: ignore[return-value]
        code = code_rgb(name)
        if code is not None:
            return code
        if name in ("none", "."):
            return (0.0, 0.0, 0.0)
        raise ValueError(f"unknown colour {name!r}")

    first = parts[0].strip()
    if not complement and ((defined and isinstance(defined.get(first), CMYKColor))
                           or (first in _CMYK_BASE and not (defined and first in defined))):
        cmyk = defined[first].cmyk if defined and first in defined else _CMYK_BASE[first]
        i = 1
        while i < len(parts):
            p = float(parts[i]) / 100
            other = _as_cmyk(base(parts[i + 1])) if i + 1 < len(parts) else (0.0, 0.0, 0.0, 0.0)
            cmyk = tuple(p * a + (1 - p) * b for a, b in zip(cmyk, other))
            i += 2
        return CMYKColor(cmyk)  # type: ignore[arg-type]
    rgb = base(parts[0])
    i = 1
    while i < len(parts):
        p = float(parts[i]) / 100
        other = base(parts[i + 1]) if i + 1 < len(parts) else (1.0, 1.0, 1.0)
        rgb = tuple(p * a + (1 - p) * b for a, b in zip(rgb, other))  # type: ignore[assignment]
        i += 2
    if complement:
        rgb = tuple(1 - c for c in rgb)  # type: ignore[assignment]
    return rgb


def _extended(expression: str) -> RGB:
    """xcolor's extended syntax: ``rgb,255:red,247;green,67;blue,112`` (a weighted sum of colours)."""
    model, _, body = expression.partition(":")
    head = [p.strip() for p in model.split(",")]
    if head[0] != "rgb":
        raise ValueError(f"unknown colour {expression!r}")
    total = 0.0
    acc = [0.0, 0.0, 0.0]
    for part in body.split(";"):
        name, _, weight = part.partition(",")
        w = float(weight)
        c = mix(name)
        acc = [a + w * x for a, x in zip(acc, c)]
        total += w
    divisor = float(head[1]) if len(head) > 1 else (total or 1.0)
    return tuple(min(1.0, a / divisor) for a in acc)  # type: ignore[return-value]


def is_color(text: str, defined: Optional[Dict[str, RGB]] = None) -> bool:
    try:
        mix(text, defined)
        return True
    except (ValueError, IndexError):
        return False


# -- option lists --------------------------------------------------------------------

def split(options: str) -> List[Tuple[str, Optional[str]]]:
    """``"a=1, b={x, y}, c"`` -> ``[("a", "1"), ("b", "x, y"), ("c", None)]``."""
    items: List[str] = []
    depth, start = 0, 0
    text = options or ""
    for i, ch in enumerate(text):
        if ch in "{(":
            depth += 1
        elif ch in "})":
            depth -= 1
        elif ch == "," and depth == 0:
            items.append(text[start:i])
            start = i + 1
    items.append(text[start:])
    out: List[Tuple[str, Optional[str]]] = []
    for item in items:
        item = item.strip()
        if not item:
            continue
        depth = 0
        cut = -1
        for i, ch in enumerate(item):
            if ch in "{(":
                depth += 1
            elif ch in "})":
                depth -= 1
            elif ch == "=" and depth == 0:
                cut = i
                break
        if cut < 0:
            out.append((re.sub(r"\s+", " ", item), None))
        else:
            out.append((re.sub(r"\s+", " ", item[:cut].strip()), _unbrace(item[cut + 1:].strip())))
    return out


def _unbrace(text: str) -> str:
    if text.startswith("{") and text.endswith("}"):
        depth = 0
        for i, ch in enumerate(text):
            depth += {"{": 1, "}": -1}.get(ch, 0)
            if depth == 0 and i < len(text) - 1:
                return text
        return text[1:-1].strip()
    return text


# -- arrow tips ---------------------------------------------------------------------

@dataclass(frozen=True)
class Tip:
    kind: str                  # stealth, latex, to, triangle, bar, circle
    length: Optional[float] = None
    width: Optional[float] = None
    inset: Optional[float] = None
    open: bool = False
    reversed: bool = False
    side: str = ""             # "left" or "right" for half a tip (a harpoon)


_TIP_NAMES = {
    ">": "to", "to": "to", "To": "to", "stealth": "stealth-legacy", "Stealth": "stealth",
    "latex": "latex", "Latex": "latex", "triangle 45": "triangle", "triangle 60": "triangle",
    "triangle 90": "triangle", "Triangle": "triangle", "|": "bar", "Bar": "bar", "Circle": "circle",
    "o": "circle", "*": "circle", "Kite": "kite", "Straight Barb": "barb", "Classical TikZ Rightarrow": "to",
    "Computer Modern Rightarrow": "to", "Rays": "to", ">>": "to2", "Implies": "implies",
    "latex'": "latex-legacy",
}


def _parse_tip(text: str) -> List[Tip]:
    text = text.strip()
    if not text:
        return []
    if text.startswith("{") and text.endswith("}"):
        text = text[1:-1].strip()
    if text == ">>":
        return [Tip("to"), Tip("to")]
    match = re.match(r"^([A-Za-z|>*o ]+?'?|[|>*o<])\s*(\[(.*)\])?$", text)
    if not match:
        raise ValueError(text)
    name, params = match.group(1).strip(), match.group(3) or ""
    reverse = False
    if name == "<":
        name, reverse = ">", True
    kind = _TIP_NAMES.get(name)
    if kind is None:
        raise ValueError(f"arrow tip {name!r}")
    values: Dict[str, Optional[float]] = {"length": None, "width": None, "inset": None}
    opened = name == "o"
    side = ""
    for key, value in split(params):
        if key in ("length", "width", "inset") and value:
            values[key] = length(value.split()[0])
        elif key == "open":
            opened = True
        elif key in ("left", "right"):
            side = key
        elif key in ("scale", "sep", "round", "fill", "color", "line width", "angle", "bend", "flex",
                     "harpoon", "reversed"):
            if key == "reversed":
                reverse = not reverse
        else:
            raise ValueError(f"arrow option {key!r}")
    return [Tip(kind, values["length"], values["width"], values["inset"], opened, reverse, side)]


def _default_tips(marks: str, default: str, at_start: bool) -> List[Tip]:
    """``>`` and ``<`` tips drawn as the ``>=`` default tip, pointing the way each mark does."""
    tips = []
    for mark in marks:
        outward = mark == ("<" if at_start else ">")
        for tip in _parse_tip(default):
            tips.append(tip if outward else replace(tip, reversed=not tip.reversed))
    return tips


def parse_arrows(spec: str, default: Optional[str] = None) -> Tuple[List[Tip], List[Tip]]:
    """``->`` / ``-{Stealth[length=2mm]}`` / ``<->`` / ``|-|`` into start and end tips.

    ``default`` is the tip that ``>=`` set, used for ``>`` and ``<`` marks.
    """
    text = spec.strip()
    depth = 0
    cut = -1
    for i, ch in enumerate(text):
        if ch in "{[":
            depth += 1
        elif ch in "}]":
            depth -= 1
        elif ch == "-" and depth == 0:
            cut = i
            # the last top-level hyphen that is not part of a name
    if cut < 0:
        raise ValueError(spec)
    # Take the first top-level hyphen that separates the two tips.
    depth = 0
    for i, ch in enumerate(text):
        if ch in "{[":
            depth += 1
        elif ch in "}]":
            depth -= 1
        elif ch == "-" and depth == 0:
            cut = i
            break
    start, end = text[:cut].strip(), text[cut + 1:]
    if default is not None:
        tips_start = _default_tips(start, default, True) if start and set(start) <= {"<", ">"} else None
        tips_end = _default_tips(end.strip(), default, False) if end.strip() and set(end.strip()) <= {"<", ">"} \
            else None
        if tips_start is not None or tips_end is not None:
            return (tips_start if tips_start is not None else parse_arrows(f"{start}-", None)[0],
                    tips_end if tips_end is not None else parse_arrows(f"-{end}", None)[1])
    # A tip at the start is written as seen from the path: "<" points outward.
    if start and set(start) <= {"<"}:
        start_tips = [Tip("to") for _ in start]
    elif start and set(start) <= {">"}:
        start_tips = [Tip("to", reversed=True) for _ in start]
    else:
        start_tips = _parse_tip(start)
    end_tips = _parse_tip(end)
    return start_tips, end_tips


_ARROW_SHORTCUTS = {"->", "<-", "<->", "-", "|-|", "->>", "<<-", "-|", "|-", "-latex", "latex-", "latex-latex",
                    "-stealth", "stealth-", "stealth-stealth", "-Stealth", "Stealth-", "Stealth-Stealth",
                    "-Latex", "Latex-", "Latex-Latex", "-Triangle", "Triangle-", "-to", "to-", "<-|", "|->",
                    "-o", "o-", "o-o", "*-*", "-*", "*-", "-Circle", "Circle-", "|<->|", "-|<", ">-<"}


def looks_like_arrows(key: str) -> bool:
    if key in _ARROW_SHORTCUTS:
        return True
    if key.startswith("--") or "-" not in key:
        return False
    depth = 0
    top_hyphen = False
    for ch in key:
        if ch in "{[":
            depth += 1
        elif ch in "}]":
            depth -= 1
        elif depth == 0 and ch == "-":
            top_hyphen = True
        elif depth == 0 and ch == " ":
            return False
    if not top_hyphen:
        return False
    try:
        parse_arrows(key)
    except (ValueError, IndexError):
        return False
    return True


# -- the state ------------------------------------------------------------------------

LINE_WIDTHS = {"ultra thin": 0.1, "very thin": 0.2, "thin": 0.4, "semithick": 0.6, "thick": 0.8,
               "very thick": 1.2, "ultra thick": 1.6}

FONT_SIZES = {"tiny": 5.0, "scriptsize": 7.0, "footnotesize": 8.0, "small": 9.0, "normalsize": 10.0,
              "large": 12.0, "Large": 14.4, "LARGE": 17.28, "huge": 20.74, "Huge": 24.88}

_ANCHOR_WORDS = {"center", "north", "south", "east", "west", "north east", "north west", "south east",
                 "south west", "base", "base west", "base east", "mid", "mid west", "mid east", "text"}


#: Size of the normal text (``\\normalsize``) of the figure being written, in pt.
_BASE_SIZE: ContextVar[float] = ContextVar("rockcompass_base_size", default=10.0)


def base_size() -> float:
    """The normal text size of the figure being written (10 pt unless a layout sets it)."""
    return _BASE_SIZE.get()


def size_ratio() -> float:
    """The normal text size over LaTeX's default of 10 pt."""
    return _BASE_SIZE.get() / 10.0


@contextmanager
def body_size(size: Optional[float]) -> Iterator[None]:
    """Write the figure with ``size`` pt as its normal text size (other sizes keep their ratio)."""
    token = _BASE_SIZE.set(10.0 if size is None else float(size))
    try:
        yield
    finally:
        _BASE_SIZE.reset(token)


@dataclass
class Font:
    size: float = field(default_factory=base_size)
    family: str = "serif"      # serif, sans, mono
    bold: bool = False
    italic: bool = False
    smallcaps: bool = False
    upright: bool = False


@dataclass
class State:
    """What a list of options means, accumulated from the picture down to one item."""

    color: RGB = (0.0, 0.0, 0.0)          # current colour (color=, or a bare colour name)
    draw: Optional[RGB] = None            # draw=; None: the current colour
    draw_none: bool = False
    fill: Optional[RGB] = None            # fill=
    fill_set: bool = False
    #: ``fill=none`` was written: ``\\filldraw`` then only draws the outline.
    fill_none: bool = False
    ball: Optional[RGB] = None            # ball color= (a shaded sphere, filling the item)
    text: Optional[RGB] = None            # text=
    line_width: float = 0.4
    dash: Optional[Tuple[Tuple[float, ...], float]] = None   # (on/off lengths in pt, phase)
    dash_rel: Optional[str] = None         # dotted styles whose "on" length is the line width
    cap: str = "butt"
    join: str = "miter"
    opacity: float = 1.0
    draw_opacity: Optional[float] = None
    fill_opacity: Optional[float] = None
    text_opacity: Optional[float] = None
    even_odd: bool = False
    rounded: float = 0.0
    arrow_default: Optional[str] = None
    arrow_spec: Optional[str] = None
    start_tips: Tuple[Tip, ...] = ()
    end_tips: Tuple[Tip, ...] = ()
    shorten_start: float = 0.0
    shorten_end: float = 0.0
    double: Optional[RGB] = None
    double_distance: float = 0.6
    # nodes
    font: Font = field(default_factory=Font)
    anchor: object = "center"              # anchor name or angle (degrees)
    node_shift: Tuple[float, float] = (0.0, 0.0)   # pt, from above= / below=... on a node
    inner_xsep: Optional[float] = None     # pt; None: 0.3333em
    inner_ysep: Optional[float] = None
    outer_sep: Optional[float] = None      # pt; None: half the line width
    shape: str = "rectangle"
    minimum_width: float = 0.0
    minimum_height: float = 0.0
    text_width: Optional[float] = None
    text_height: Optional[float] = None    # pt: TikZ's text height / text depth
    text_depth: Optional[float] = None
    align: Optional[str] = None
    node_draw: bool = False
    node_fill: bool = False
    transform_shape: bool = False
    star_points: int = 5
    star_ratio: float = 1.5
    regular_sides: int = 5
    shape_border_rotate: float = 0.0
    # picture
    x_unit: Tuple[float, float] = (CM, 0.0)
    y_unit: Tuple[float, float] = (0.0, CM)
    matrix: Tuple[float, float, float, float, float, float] = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    styles: Dict[str, str] = field(default_factory=dict)
    every_node: str = ""
    colors: Dict[str, RGB] = field(default_factory=dict)
    unknown: List[str] = field(default_factory=list)
    pattern: Optional[str] = None
    pattern_color: Optional[RGB] = None

    def copy(self) -> "State":
        new = replace(self)
        new.font = replace(self.font)
        new.styles = dict(self.styles)
        new.colors = dict(self.colors)
        new.unknown = self.unknown  # shared on purpose: one list per scene
        return new

    # -- reading options -----------------------------------------------------------
    def apply(self, options: str, *, node: bool = False) -> "State":
        """A new state with ``options`` applied (``node``: the options of a node)."""
        state = self.copy()
        if node:
            state.anchor = "center"
            state.node_shift = (0.0, 0.0)
            state.node_draw = False
            state.node_fill = False
            state.fill_set = False
            state.fill = None
            state.fill_none = False
            state.draw = None
            state.draw_none = False
            if self.every_node:
                state._read(self.every_node, node=True, depth=0)
        state._read(options, node=node, depth=0)
        return state

    def _read(self, options: str, node: bool, depth: int) -> None:
        if depth > 20:
            raise ValueError("styles nest too deeply")
        for key, value in split(options):
            self._one(key, value, node, depth)

    def em(self) -> float:
        return self.font.size

    def _one(self, key: str, value: Optional[str], node: bool, depth: int) -> None:  # noqa: C901
        k = key.strip()
        # style definitions and uses
        if k.endswith("/.style") or k.endswith("/.append style"):
            name = k.rsplit("/", 1)[0].strip()
            if name == "every node":
                self.every_node = (self.every_node + ", " if k.endswith("append style") and self.every_node else "") \
                    + (value or "")
            else:
                old = self.styles.get(name, "") if k.endswith("append style") else ""
                self.styles[name] = (old + ", " if old else "") + (value or "")
            return
        if value is None and k in self.styles:
            self._read(self.styles[k], node, depth + 1)
            return
        if value is None and k.startswith("every ") is False and k in LINE_WIDTHS:
            self.line_width = LINE_WIDTHS[k]
            return
        if value is None and k in _DASHES:
            self._dash_style(k)
            return
        if value is None and looks_like_arrows(k):
            self._arrows(k)
            return
        if value is None and node and k in ("above", "below", "left", "right", "above left", "above right",
                                            "below left", "below right"):
            self._place(k, None)
            return
        if value is not None and k in ("above", "below", "left", "right", "above left", "above right",
                                       "below left", "below right"):
            self._place(k, value)
            return
        if value is None and is_color(k, self.colors):
            self.color = mix(k, self.colors)
            self.draw = None
            self.text = None
            return
        handler = _HANDLERS.get(k)
        if handler is not None:
            handler(self, value)
            return
        if k in _IGNORED:
            return
        self.unknown.append(k if value is None else f"{k}={value}")

    # -- groups ----------------------------------------------------------------------------
    def _dash_style(self, name: str) -> None:
        self.dash, self.dash_rel = _DASHES[name]

    def _arrows(self, spec: str) -> None:
        start, end = parse_arrows(spec, self.arrow_default)
        self.start_tips, self.end_tips = tuple(start), tuple(end)
        self.arrow_spec = spec

    def _place(self, where: str, value: Optional[str]) -> None:
        anchors = {"above": "south", "below": "north", "left": "east", "right": "west",
                   "above left": "south east", "above right": "south west",
                   "below left": "north east", "below right": "north west"}
        self.anchor = anchors[where]
        d = length(value, self.em()) if value else 0.0
        dx = d if "right" in where else (-d if "left" in where else 0.0)
        dy = d if "above" in where else (-d if "below" in where else 0.0)
        self.node_shift = (dx, dy)

    # -- transformations -------------------------------------------------------------------
    def concat(self, a: float, b: float, c: float, d: float, e: float, f: float) -> None:
        """Post-multiply the transformation: later options act first on coordinates, as in TikZ."""
        A, B, C, D, E, F = self.matrix
        self.matrix = (A * a + C * b, B * a + D * b, A * c + C * d, B * c + D * d, A * e + C * f + E,
                       B * e + D * f + F)

    def point(self, x: float, y: float) -> Tuple[float, float]:
        """A picture coordinate in points (after units and transformations)."""
        px = x * self.x_unit[0] + y * self.y_unit[0]
        py = x * self.x_unit[1] + y * self.y_unit[1]
        A, B, C, D, E, F = self.matrix
        return (A * px + C * py + E, B * px + D * py + F)

    def coordinate(self, text: str) -> Tuple[float, float]:
        """``(1,2)`` or ``(30:2)`` in picture units, unscaled, as a vector in points."""
        inner = text.strip().strip("()")
        if ":" in inner:
            angle, radius = inner.split(":")
            a = math.radians(float(angle))
            r = float(radius) if not _has_unit(radius) else length(radius) / CM
            x, y = r * math.cos(a), r * math.sin(a)
        else:
            xs, ys = inner.split(",")
            if _has_unit(xs) or _has_unit(ys):
                return (length(xs, default_unit="cm"), length(ys, default_unit="cm"))
            x, y = float(xs), float(ys)
        return (x * self.x_unit[0] + y * self.y_unit[0], x * self.x_unit[1] + y * self.y_unit[1])

    # -- the colours an item uses -----------------------------------------------------------
    def stroke_rgb(self) -> RGB:
        return self.draw if self.draw is not None else self.color

    def fill_rgb(self) -> RGB:
        return self.fill if self.fill is not None else self.color

    def text_rgb(self) -> RGB:
        return self.text if self.text is not None else self.color

    def dash_lengths(self) -> Optional[Tuple[Tuple[float, ...], float]]:
        if self.dash is None:
            return None
        on_off, phase = self.dash
        if self.dash_rel:
            on_off = tuple(self.line_width if v < 0 else v for v in on_off)
        return on_off, phase


def _has_unit(text: str) -> bool:
    return bool(re.search(r"[a-z]", text.strip(), re.I))


#: Dash styles: (on/off lengths, phase), and a flag when "on" is the line width (written -1).
_DASHES = {
    "solid": (None, None),
    "dashed": (((3.0, 3.0), 0.0), None),
    "densely dashed": (((3.0, 2.0), 0.0), None),
    "loosely dashed": (((3.0, 6.0), 0.0), None),
    "dotted": (((-1.0, 2.0), 0.0), "lw"),
    "densely dotted": (((-1.0, 1.0), 0.0), "lw"),
    "loosely dotted": (((-1.0, 4.0), 0.0), "lw"),
    "dash dot": (((3.0, 2.0, -1.0, 2.0), 0.0), "lw"),
    "dashdotted": (((3.0, 2.0, -1.0, 2.0), 0.0), "lw"),
    "densely dashdotted": (((3.0, 1.0, -1.0, 1.0), 0.0), "lw"),
    "loosely dashdotted": (((3.0, 4.0, -1.0, 4.0), 0.0), "lw"),
    "densely dash dot": (((3.0, 1.0, -1.0, 1.0), 0.0), "lw"),
    "loosely dash dot": (((3.0, 4.0, -1.0, 4.0), 0.0), "lw"),
    "dash dot dot": (((3.0, 2.0, -1.0, 2.0, -1.0, 2.0), 0.0), "lw"),
    "densely dash dot dot": (((3.0, 1.0, -1.0, 1.0, -1.0, 1.0), 0.0), "lw"),
}


def _dash_pattern(state: State, value: Optional[str]) -> None:
    text = (value or "").replace("\\pgflinewidth", "LW")
    parts = re.findall(r"(on|off)\s+([^\s]+)", text)
    lengths = []
    rel = None
    for _, amount in parts:
        if "LW" in amount:
            lengths.append(-1.0)
            rel = "lw"
        else:
            lengths.append(length(amount, state.em()))
    state.dash = (tuple(lengths), 0.0) if lengths else None
    state.dash_rel = rel


def _set_color(attr: str):
    def handler(state: State, value: Optional[str]) -> None:
        if value is None:
            if attr == "draw":
                state.node_draw = True
                state.draw_none = False
            elif attr == "fill":
                state.node_fill = True
                state.fill_none = False
                state.fill_set = True
            return
        if value.strip() == "none":
            if attr == "draw":
                state.draw_none = True
                state.node_draw = False
            elif attr == "fill":
                state.fill_set = False
                state.fill = None
                state.fill_none = True
                state.node_fill = False
            return
        rgb = mix(value, state.colors)
        if attr == "color":
            state.color, state.draw, state.text = rgb, None, None
        elif attr == "draw":
            state.draw, state.node_draw, state.draw_none = rgb, True, False
        elif attr == "fill":
            state.fill, state.fill_set, state.node_fill = rgb, True, True
            state.fill_none = False
        elif attr == "text":
            state.text = rgb
    return handler


def _ball_color(state: State, value: Optional[str]) -> None:
    state.ball = mix(value or "white", state.colors)
    state.fill_none = False
    state.fill_set = state.node_fill = True


def _float(attr: str):
    def handler(state: State, value: Optional[str]) -> None:
        setattr(state, attr, float(value or 0))
    return handler


def _length(attr: str):
    def handler(state: State, value: Optional[str]) -> None:
        setattr(state, attr, length(value or "0", state.em()))
    return handler


def _inner_sep(state: State, value: Optional[str]) -> None:
    state.inner_xsep = state.inner_ysep = length(value or "0", state.em())


def _minimum_size(state: State, value: Optional[str]) -> None:
    state.minimum_width = state.minimum_height = length(value or "0", state.em(), "pt")


def _font(state: State, value: Optional[str]) -> None:
    from .latex import font_switches

    # TikZ's font= replaces the font of the picture; it does not add to it.
    state.font = font_switches(value or "", Font())


def _shift(state: State, value: Optional[str]) -> None:
    vx, vy = state.coordinate(value or "(0,0)")
    state.concat(1, 0, 0, 1, vx, vy)


def _xshift(state: State, value: Optional[str]) -> None:
    state.concat(1, 0, 0, 1, length(value or "0", state.em()), 0)


def _yshift(state: State, value: Optional[str]) -> None:
    state.concat(1, 0, 0, 1, 0, length(value or "0", state.em()))


def _rotate(state: State, value: Optional[str]) -> None:
    a = math.radians(float(value or 0))
    state.concat(math.cos(a), math.sin(a), -math.sin(a), math.cos(a), 0, 0)


def _scale(state: State, value: Optional[str]) -> None:
    s = float(value or 1)
    state.concat(s, 0, 0, s, 0, 0)


def _xscale(state: State, value: Optional[str]) -> None:
    state.concat(float(value or 1), 0, 0, 1, 0, 0)


def _yscale(state: State, value: Optional[str]) -> None:
    state.concat(1, 0, 0, float(value or 1), 0, 0)


def _unit(axis: str):
    def handler(state: State, value: Optional[str]) -> None:
        text = (value or "1cm").strip()
        if text.startswith("("):
            vec = state.coordinate(text)
        else:
            d = length(text, state.em(), "cm")
            vec = (d, 0.0) if axis == "x" else (0.0, d)
        if axis == "x":
            state.x_unit = vec
        else:
            state.y_unit = vec
    return handler


def _anchor(state: State, value: Optional[str]) -> None:
    text = (value or "center").strip()
    if text in _ANCHOR_WORDS:
        state.anchor = text
    else:
        state.anchor = float(text)


def _shape(name: str):
    def handler(state: State, value: Optional[str]) -> None:
        state.shape = name
    return handler


def _rounded(state: State, value: Optional[str]) -> None:
    state.rounded = length(value, state.em()) if value else 4.0


def _arrow_default_key(state: State, value: Optional[str]) -> None:
    _parse_tip(value or "")  # an unknown tip is reported now, not when a path uses it
    state.arrow_default = (value or "").strip() or None
    if state.arrow_spec is not None:  # TikZ draws ">" with the tip in force when the path is drawn
        state._arrows(state.arrow_spec)


def _arrows_key(state: State, value: Optional[str]) -> None:
    state._arrows(value or "-")


def _line_cap(state: State, value: Optional[str]) -> None:
    state.cap = {"round": "round", "rect": "square", "butt": "butt"}[(value or "butt").strip()]


def _line_join(state: State, value: Optional[str]) -> None:
    state.join = {"round": "round", "bevel": "bevel", "miter": "miter"}[(value or "miter").strip()]


def _align(state: State, value: Optional[str]) -> None:
    state.align = (value or "left").strip()


def _text_width(state: State, value: Optional[str]) -> None:
    state.text_width = length(value or "0", state.em(), "pt")


def _even_odd(state: State, value: Optional[str]) -> None:
    state.even_odd = True


def _nonzero(state: State, value: Optional[str]) -> None:
    state.even_odd = False


def _transform_shape(state: State, value: Optional[str]) -> None:
    state.transform_shape = True


def _opacity(attr: str):
    def handler(state: State, value: Optional[str]) -> None:
        v = float(value or 1)
        if attr == "opacity":
            state.opacity = v
            state.draw_opacity = state.fill_opacity = state.text_opacity = None
        else:
            setattr(state, attr, v)
    return handler


def _double(state: State, value: Optional[str]) -> None:
    state.double = mix(value, state.colors) if value else (1.0, 1.0, 1.0)


def _pattern(state: State, value: Optional[str]) -> None:
    state.pattern = (value or "").strip().strip("{}")


def _pattern_color(state: State, value: Optional[str]) -> None:
    state.pattern_color = mix(value or "black", state.colors)


def _star_points(state: State, value: Optional[str]) -> None:
    state.star_points = int(float(value or 5))


def _regular_sides(state: State, value: Optional[str]) -> None:
    state.regular_sides = int(float(value or 5))


def _rotate_around(state: State, value: Optional[str]) -> None:
    angle, _, rest = (value or "0:(0,0)").partition(":")
    cx, cy = state.coordinate(rest)
    a = math.radians(float(angle))
    state.concat(1, 0, 0, 1, cx, cy)
    state.concat(math.cos(a), math.sin(a), -math.sin(a), math.cos(a), 0, 0)
    state.concat(1, 0, 0, 1, -cx, -cy)


def _set_shorten(attr: str):
    def handler(state: State, value: Optional[str]) -> None:
        setattr(state, attr, length(value or "0", state.em()))
    return handler


_HANDLERS = {
    "color": _set_color("color"), "draw": _set_color("draw"), "fill": _set_color("fill"),
    "text": _set_color("text"), "ball color": _ball_color,
    "line width": _length("line_width"), "dash pattern": _dash_pattern,
    "dash phase": lambda s, v: setattr(s, "dash", (s.dash[0], length(v or "0")) if s.dash else None),
    "line cap": _line_cap, "line join": _line_join,
    "opacity": _opacity("opacity"), "draw opacity": _opacity("draw_opacity"),
    "fill opacity": _opacity("fill_opacity"), "text opacity": _opacity("text_opacity"),
    "even odd rule": _even_odd, "nonzero rule": _nonzero,
    "rounded corners": _rounded, "sharp corners": lambda s, v: setattr(s, "rounded", 0.0),
    "arrows": _arrows_key, ">": _arrow_default_key, "shorten <": _set_shorten("shorten_start"), "shorten >": _set_shorten("shorten_end"),
    "double": _double, "double distance": _length("double_distance"),
    "font": _font, "anchor": _anchor, "inner sep": _inner_sep, "inner xsep": _length("inner_xsep"),
    "inner ysep": _length("inner_ysep"), "outer sep": _length("outer_sep"),
    "minimum width": _length("minimum_width"), "minimum height": _length("minimum_height"),
    "text height": _length("text_height"), "text depth": _length("text_depth"),
    "minimum size": _minimum_size, "text width": _text_width, "align": _align,
    "rectangle": _shape("rectangle"), "circle": _shape("circle"), "ellipse": _shape("ellipse"),
    "star": _shape("star"), "regular polygon": _shape("regular polygon"), "diamond": _shape("diamond"),
    "star points": _star_points, "star point ratio": _float("star_ratio"),
    "regular polygon sides": _regular_sides, "shape border rotate": _float("shape_border_rotate"),
    "shift": _shift, "xshift": _xshift, "yshift": _yshift, "rotate": _rotate, "scale": _scale,
    "xscale": _xscale, "yscale": _yscale, "x": _unit("x"), "y": _unit("y"), "rotate around": _rotate_around,
    "transform shape": _transform_shape, "pattern": _pattern, "pattern color": _pattern_color,
}

#: Options with no visible effect for the Typst translator.
_IGNORED = {"baseline", "local bounding box", "every picture/.style", "trim left", "trim right", "outer xsep", "outer ysep",
            "execute at begin node", "execute at end node", "node distance",
            "on grid", "remember picture", "overlay", "line join=round", "every path/.style", "name",
            "use as bounding box", "label", "pin", "solid"}
