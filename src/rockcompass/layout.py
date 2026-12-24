"""Print layout: fit a figure to a print width and set its body font size.

A figure is drawn at its natural size: real centimetres, 10 pt text. A
:class:`Layout` asks for something else:

* ``print_width``: the width of the exported file (its 1 mm margin included),
  so that the figure drops into a column at 100 %;
* ``font_size``: the size of the figure's normal text, to match the body type
  of the document. The other sizes (``\\small``, ``\\footnotesize``...) keep
  their ratio to it.

Only the geometry follows the width: text, line widths, arrow tips and
markers keep their physical size. Each tool says how its width is met
(:attr:`~rockcompass.tools._base.BaseTool.layout_strategy`):

* ``"scale"``: the picture's coordinates are scaled (TikZ ``scale``, which
  leaves text, strokes and tips alone);
* ``"width"``: the tool lays itself out at a width of its own (pgfplots
  charts, optics), so that axes and ticks are placed for that width;
* ``"drafting"``: technical drawings take the largest standard scale
  (1:1, 1:2, 1:5...) that fits, so the printed "Scale 1:x" stays true;
* ``"text"``: tables, whose width is that of their text.

The width is found by measuring the PDF: a few compilations, each one
correcting the previous guess. With the ``"scale"`` strategy the labels of
the fitted figure are compared with those of the natural one, and the scale
is not reduced to the point where labels that were apart start to overlap,
unless :attr:`Layout.allow_overlap` says so.

The layout can be given in the call, in the specification under the reserved
key ``"layout"``, or in a profile file: the call wins over the specification,
which wins over the profile.
"""

import math
import json
import re
import warnings
from pathlib import Path
from typing import TYPE_CHECKING, Any, Callable, Dict, List, Literal, Mapping, Optional, Tuple, Union

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator

from .errors import RockCompassWarning, SpecError

if TYPE_CHECKING:  # pragma: no cover
    from .figure import Figure

#: The reserved key of a specification that holds its layout.
LAYOUT_KEY = "layout"

#: Millimetres per unit. ``pt`` is the TeX point (1/72.27 in), as in LaTeX;
#: ``bp`` is the PostScript point (1/72 in) used by most desktop publishing programs.
UNITS_MM = {"mm": 1.0, "cm": 10.0, "in": 25.4, "pt": 25.4 / 72.27, "bp": 25.4 / 72.0, "pc": 12 * 25.4 / 72.27}

#: The font sizes of LaTeX's 10 pt classes (size10.clo): size and baseline skip, in pt.
LATEX_SIZES = (("tiny", 5.0, 6.0), ("scriptsize", 7.0, 8.0), ("footnotesize", 8.0, 9.5), ("small", 9.0, 11.0),
               ("normalsize", 10.0, 12.0), ("large", 12.0, 14.0), ("Large", 14.4, 18.0), ("LARGE", 17.28, 22.0),
               ("huge", 20.74, 25.0), ("Huge", 24.88, 30.0))

#: Width tolerance of the fit, in millimetres.
TOLERANCE_MM = 0.2
#: Largest scale a figure is enlarged to with ``fit="exact"``.
MAX_SCALE = 4.0

_LENGTH = re.compile(r"^\s*([0-9]*\.?[0-9]+)\s*([a-z]*)\s*$")


def length_mm(value: Union[str, float, int], default_unit: str = "mm") -> float:
    """A length such as ``"80mm"``, ``"8 cm"``, ``"226.8pt"`` or ``80`` (in ``default_unit``), in mm."""
    if isinstance(value, bool):
        raise ValueError("a length is a number or a text such as '80mm'")
    if isinstance(value, (int, float)):
        return float(value) * UNITS_MM[default_unit]
    match = _LENGTH.match(str(value).lower())
    if not match:
        raise ValueError(f"'{value}' is not a length; write for example '80mm', '8cm' or '226pt'")
    number, unit = float(match.group(1)), match.group(2) or default_unit
    if unit not in UNITS_MM:
        raise ValueError(f"unknown unit '{unit}' in '{value}'; use mm, cm, in, pt, bp or pc")
    return number * UNITS_MM[unit]


class Layout(BaseModel):
    """How a figure is laid out for print. Every field is optional.

    Attributes:
        print_width: width of the exported file, its 1 mm margin included, in
            mm. Accepts ``"80mm"``, ``"8cm"``, ``"3.15in"``, ``"226.8pt"``
            (TeX points), ``"226bp"`` (PostScript points) or a number of mm.
        font_size: size of the figure's normal text, in pt (5 to 20). Accepts
            ``9``, ``"9pt"`` or ``"9.5 pt"``.
        fit: ``"shrink"`` (default) only reduces a figure wider than
            ``print_width``; ``"exact"`` also enlarges a narrower one.
        allow_overlap: fit the width even when labels that were apart start
            to overlap (by default the figure stops at the narrowest width
            where they do not, with a warning).
    """

    model_config = ConfigDict(extra="forbid")

    print_width: Optional[float] = Field(
        None, description="Width of the exported file (1 mm margin included): '80mm', '8cm', '3.15in', '226pt' "
                          "or a number of millimetres. Only the geometry follows it; text, lines and arrow tips "
                          "keep their size.")
    font_size: Optional[float] = Field(
        None, description="Size of the figure's normal text in points (5 to 20), for example 9 to match a "
                          "book set in 9 pt. Smaller and larger texts of the figure keep their ratio to it.")
    fit: Optional[Literal["shrink", "exact"]] = Field(
        None, description="'shrink' (default): only reduce a figure wider than print_width. 'exact': also "
                          "enlarge a narrower one.")
    allow_overlap: Optional[bool] = Field(
        None, description="Reach print_width even if labels that were apart start to overlap (default: no, "
                          "the figure stops at the narrowest width where they stay apart, with a warning).")

    @field_validator("print_width", mode="before")
    @classmethod
    def _width(cls, value: Any) -> Any:
        if value is None:
            return None
        mm = length_mm(value, "mm")
        if not 10 <= mm <= 2000:
            raise ValueError(f"print_width must be between 10 mm and 2 m, not {mm:g} mm")
        return mm

    @field_validator("font_size", mode="before")
    @classmethod
    def _font(cls, value: Any) -> Any:
        if value is None:
            return None
        size = length_mm(value, "pt") / UNITS_MM["pt"]
        if not 5 <= size <= 20:
            raise ValueError(f"font_size must be between 5 and 20 pt, not {size:g} pt")
        return round(size, 4)

    # -- building -----------------------------------------------------------------
    @classmethod
    def from_any(cls, value: Union["Layout", Mapping[str, Any], str, Path, None]) -> Optional["Layout"]:
        """A layout from a :class:`Layout`, a dict, a JSON text or the path of a JSON file."""
        if value is None or isinstance(value, Layout):
            return value
        try:
            if isinstance(value, Mapping):
                return cls.model_validate(dict(value))
            text = str(value)
            if not text.lstrip().startswith("{"):
                return cls.load(text)
            data = json.loads(text)
        except ValidationError as exc:
            raise SpecError(_layout_error(exc)) from None
        except json.JSONDecodeError as exc:
            raise SpecError(f"The layout is not valid JSON: {exc}") from None
        return cls.from_any(data.get(LAYOUT_KEY, data) if isinstance(data, dict) else data)

    @classmethod
    def load(cls, path: Union[str, Path]) -> "Layout":
        """Read a layout profile: a JSON file holding the layout object (or ``{"layout": {...}}``)."""
        file = Path(path)
        if not file.is_file():
            raise SpecError(f"Layout profile '{path}' not found.")
        try:
            data = json.loads(file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise SpecError(f"Layout profile '{path}' is not valid JSON: {exc}") from None
        if isinstance(data, dict) and isinstance(data.get(LAYOUT_KEY), dict):
            data = data[LAYOUT_KEY]
        if not isinstance(data, dict):
            raise SpecError(f"Layout profile '{path}' must hold a JSON object.")
        try:
            return cls.model_validate(data)
        except ValidationError as exc:
            raise SpecError(_layout_error(exc)) from None

    def over(self, other: Optional["Layout"]) -> "Layout":
        """This layout, with the fields it leaves unset taken from ``other``."""
        if other is None:
            return self
        values = {name: getattr(self, name) if getattr(self, name) is not None else getattr(other, name)
                  for name in type(self).model_fields}
        return Layout.model_construct(**values)

    @property
    def empty(self) -> bool:
        return self.print_width is None and self.font_size is None

    @property
    def body_size(self) -> float:
        """The normal text size in pt (10 when not set)."""
        return self.font_size if self.font_size is not None else 10.0

    def describe(self) -> Dict[str, Any]:
        return {k: v for k, v in self.model_dump().items() if v is not None}


def _layout_error(exc: ValidationError) -> str:
    lines = [f"Invalid layout ({exc.error_count()} problem(s)):"]
    for error in exc.errors():
        where = ".".join(str(p) for p in error["loc"]) or "layout"
        lines.append(f"  - {where}: {error['msg']}")
    lines.append("  Accepted fields: print_width, font_size, fit, allow_overlap.")
    return "\n".join(lines)


def split_spec(spec: Any) -> Tuple[Any, Optional[Layout]]:
    """Take the reserved ``"layout"`` key out of a specification.

    Returns the specification without it (a dict when the specification was a
    JSON text holding a layout) and the layout, or ``None``.
    """
    data = spec
    if isinstance(spec, (str, bytes)):
        text = spec.decode("utf-8") if isinstance(spec, bytes) else spec
        if f'"{LAYOUT_KEY}"' not in text:
            return spec, None
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            return spec, None  # the tool reports the error
    if not isinstance(data, Mapping) or LAYOUT_KEY not in data:
        return spec, None
    rest = {k: v for k, v in data.items() if k != LAYOUT_KEY}
    raw = data[LAYOUT_KEY]
    if raw is None:
        return rest, None
    if not isinstance(raw, Mapping):
        raise SpecError("The 'layout' of a specification must be an object, for example "
                        '{"print_width": "80mm", "font_size": 9}.')
    return rest, Layout.from_any(raw)


def resolve(call: Optional[Layout], spec: Optional[Layout], profile: Optional[Layout]) -> Optional[Layout]:
    """The layout that applies: the call's fields, then the specification's, then the profile's."""
    result: Optional[Layout] = None
    for layer in (profile, spec, call):
        if layer is not None:
            result = layer if result is None else layer.over(result)
    if result is None or result.empty:
        return None
    return result


# -- LaTeX --------------------------------------------------------------------------

def latex_font(size: float) -> str:
    """Preamble lines that make ``size`` the normal text size (other sizes keep their ratio)."""
    k = size / 10.0
    lines = ["\\makeatletter"]
    for name, font, skip in LATEX_SIZES:
        lines.append(f"\\renewcommand\\{name}{{\\@setfontsize\\{name}{{{font * k:.4g}}}{{{skip * k:.4g}}}}}")
    lines += ["\\makeatother", "\\AtBeginDocument{\\normalsize}"]
    return "\n".join(lines) + "\n"


def latex_scale(scale: float) -> str:
    """Preamble lines that scale the coordinates of the outermost pictures (not their text or lines)."""
    return (
        "\\makeatletter\n"
        "\\newif\\ifrc@layout@inside\n"
        "\\tikzset{rc layout/.code={\\ifrc@layout@inside\\else\\rc@layout@insidetrue"
        f"\\pgfkeysalso{{/tikz/scale={scale:.6g}}}\\fi}}}}\n"
        "\\tikzset{every picture/.append style={rc layout}}\n"
        "\\makeatother\n"
    )


ARABIC_FONT = Path(__file__).resolve().parent / "typst_assets" / "fonts" / "Amiri-Regular.ttf"
#: Arabic glyphs look smaller than Latin Modern at the same size: this brings their x-heights together.
ARABIC_SCALE = 1.15


def latex_arabic() -> str:
    """Preamble lines for Arabic labels (LuaLaTeX): babel finds Arabic letters and sets them right to left in Amiri."""
    folder = ARABIC_FONT.parent.as_posix() + "/"
    return (
        "\\usepackage[bidi=basic]{babel}\n"
        "\\babelprovide[import, main]{english}\n"
        "\\babelprovide[import, onchar=ids fonts]{arabic}\n"
        f"\\babelfont[arabic]{{rm}}[Path={folder}, Scale={ARABIC_SCALE}]{{{ARABIC_FONT.name}}}\n"
        "\\newcommand\\rcarabic[1]{\\ifmmode\\text{\\foreignlanguage{arabic}{#1}}"
        "\\else\\foreignlanguage{arabic}{#1}\\fi}\n"
    )


def latex_preamble(base: str, font_size: Optional[float], scale: float, arabic: bool = False) -> str:
    """The default preamble with the layout's additions (the base itself when there are none)."""
    extra = latex_arabic() if arabic else ""
    if font_size is not None and abs(font_size - 10.0) > 1e-9:
        extra += latex_font(font_size)
    if abs(scale - 1.0) > 1e-9:
        extra += latex_scale(scale)
    return base + extra if extra else base


# -- measuring ---------------------------------------------------------------------

def pdf_width_mm(pdf: bytes) -> float:
    """The width of the first page of a PDF, in mm."""
    from .render.raster import open_pdf

    with open_pdf(pdf) as document:
        return document[0].get_width() * 25.4 / 72.0


def char_boxes(pdf: bytes) -> List[Tuple[float, float, float, float]]:
    """The boxes (left, bottom, right, top, in bp) of the visible characters of a PDF's first page."""
    return _chars(pdf)[1]


def _chars(pdf: bytes) -> Tuple[str, List[Tuple[float, float, float, float]]]:
    """The visible characters of a PDF's first page, in the order they are drawn, and their boxes."""
    from .render.raster import open_pdf

    with open_pdf(pdf) as document:
        page = document[0]
        text = page.get_textpage()
        chars, boxes = [], []
        count, index = text.count_chars(), -1
        while index + 1 < count:
            index += 1
            char = text.get_text_range(index, 1)
            if not char and index + 1 < count:
                # a character outside the basic plane (Typst's math letters, U+1D400...)
                # takes two places, as UTF-16 does
                pair = text.get_text_range(index, 2)
                if len(pair) == 1:
                    char = pair
                    left, bottom, right, top = text.get_charbox(index)
                    index += 1
                    if right - left > 0.05 and top - bottom > 0.05:
                        chars.append(char)
                        boxes.append((left, bottom, right, top))
                    continue
            if not char.strip():
                continue
            left, bottom, right, top = text.get_charbox(index)
            if right - left > 0.05 and top - bottom > 0.05:
                chars.append(char[0])
                boxes.append((left, bottom, right, top))
        return "".join(chars), boxes


#: Space kept around each character when looking for labels that touch, in bp.
CLEARANCE_BP = 0.6


def overlap_pairs(boxes: List[Tuple[float, float, float, float]], threshold: float = 0.0,
                  clearance: float = CLEARANCE_BP) -> int:
    """How many pairs of character boxes overlap by more than ``threshold`` of the smaller one.

    Each box is grown by ``clearance`` sideways first, so labels that touch count too
    (the letters of one word touch the same way at every width, so they cancel
    out in :func:`new_overlaps`).
    """
    import numpy as np

    return len(_touching(boxes, threshold, clearance))


def _touching(boxes: List[Tuple[float, float, float, float]], threshold: float = 0.0,
              clearance: float = CLEARANCE_BP) -> List[Tuple[int, int]]:
    """The pairs (i < j) of character boxes that overlap or touch, as in :func:`overlap_pairs`."""
    import numpy as np

    if len(boxes) < 2:
        return []
    # Wrapped lines of one text sit closer than that above each other: the
    # clearance applies across (labels side by side), barely up and down.
    a = np.array(boxes) + np.array([-clearance, -0.2 * clearance, clearance, 0.2 * clearance])
    area = np.maximum((a[:, 2] - a[:, 0]) * (a[:, 3] - a[:, 1]), 1e-9)
    n, found = len(a), []
    order = np.arange(n)
    for start in range(0, n, 256):
        rows = order[start:start + 256]
        w = np.minimum(a[rows, None, 2], a[None, :, 2]) - np.maximum(a[rows, None, 0], a[None, :, 0])
        h = np.minimum(a[rows, None, 3], a[None, :, 3]) - np.maximum(a[rows, None, 1], a[None, :, 1])
        share = np.clip(w, 0, None) * np.clip(h, 0, None) / np.minimum(area[rows, None], area[None, :])
        hit_rows, hit_cols = np.nonzero((share > threshold) & (rows[:, None] < order[None, :]))
        found.extend(zip((rows[hit_rows]).tolist(), hit_cols.tolist()))
    return found


def new_overlaps(reference: bytes, candidate: bytes) -> int:
    """How many pairs of characters touch in ``candidate`` that did not in ``reference``.

    The characters of the two figures are matched by their text, in drawing
    order, so a subscript under its letter or the letters of one word, which
    touch the same way at every width, never count, even when a label's text
    changes with the width (a drawing scale "1/100" that becomes "1/200").
    """
    import difflib

    ref_text, ref_boxes = _chars(reference)
    text, boxes = _chars(candidate)
    before = set(_touching(ref_boxes))
    match: Dict[int, int] = {}
    for block in difflib.SequenceMatcher(None, ref_text, text, autojunk=False).get_matching_blocks():
        for k in range(block.size):
            match[block.b + k] = block.a + k
    def offset(boxes_, a, b):
        return (boxes_[b][0] - boxes_[a][0], boxes_[b][1] - boxes_[a][1])

    new = 0
    for i, j in _touching(boxes):
        if i in match and j in match:
            if (match[i], match[j]) in before:
                continue
            if j == i + 1 and match[j] == match[i] + 1:
                # two letters of one word, as far apart in both (the word may turn: a
                # dimension written along its line): only rounding differs
                if abs(math.hypot(*offset(boxes, i, j)) - math.hypot(*offset(ref_boxes, match[i], match[j]))) < 1.0:
                    continue
            new += 1
        elif j - i > 3:  # a character the reference does not have, touching another label
            new += 1
    return new


#: How far (grey levels out of 255) a pixel must be from its label's background to count as a line under it.
INK_CONTRAST = 90
#: Share of a character's box that a line must cover for the character to count as crossed.
INK_SHARE = 0.08


def _inked(pdf: bytes, dpi: int = 200) -> List[bool]:
    """For each visible character of a PDF (in the order of :func:`_chars`), whether a line runs through it.

    The page is rendered without its text; a character is crossed when the
    drawing left under its box is not of one even colour. A label on a white
    or tinted background of its own is therefore not crossed.
    """
    import numpy as np
    import pypdfium2.raw as pdfium_c

    from .render.raster import open_pdf

    boxes = char_boxes(pdf)
    if not boxes:
        return []
    with open_pdf(pdf) as document:
        page = document[0]
        for item in list(page.get_objects(filter=[pdfium_c.FPDF_PAGEOBJ_TEXT], max_depth=1)):
            page.remove_obj(item)
        page.gen_content()
        k = dpi / 72.0
        left0, bottom0, _, _ = page.get_mediabox()
        image = np.asarray(page.render(scale=k, grayscale=True).to_numpy()).astype(int)
        if image.ndim == 3:
            image = image[:, :, 0]
        height = page.get_height()
    found = []
    for left, bottom, right, top in boxes:
        # the middle of the box: a line that only brushes its edge does not hurt reading
        dx, dy = 0.1 * (right - left), 0.12 * (top - bottom)
        x0, x1 = (left - left0 + dx) * k, (right - left0 - dx) * k
        y0, y1 = (height - (top - bottom0) + dy) * k, (height - (bottom - bottom0) - dy) * k
        area = image[max(0, int(y0)):max(0, int(math.ceil(y1))), max(0, int(x0)):max(0, int(math.ceil(x1)))]
        if area.size == 0:
            found.append(False)
            continue
        ground = np.median(area)
        found.append(bool((np.abs(area - ground) > INK_CONTRAST).mean() > INK_SHARE))
    return found


def new_crossings(reference: bytes, candidate: bytes) -> int:
    """How many labels of ``candidate`` have a line through them that they do not have in ``reference``.

    Characters are matched as in :func:`new_overlaps`; the crossed characters
    of one label count once.
    """
    import difflib

    crossed = _inked(candidate)
    if not any(crossed):
        return 0
    before = _inked(reference)
    ref_text, text = _chars(reference)[0], _chars(candidate)[0]
    for block in difflib.SequenceMatcher(None, ref_text, text, autojunk=False).get_matching_blocks():
        for i in range(block.size):
            if before[block.a + i]:
                crossed[block.b + i] = False
    labels, last = 0, -10
    for i, hit in enumerate(crossed):
        if hit:
            if i - last > 3:
                labels += 1
            last = i
    return labels


# -- fitting -------------------------------------------------------------------------

class Fitter:
    """Finds the value of one parameter (a scale, a width) that gives a print width.

    Args:
        build: makes the figure for a value of the parameter.
        natural: the value the figure is drawn with when no width is asked for.
        low, high: the range of the parameter.
    """

    def __init__(self, build: Callable[[float], "Figure"], natural: float, low: float, high: float) -> None:
        self.build = build
        self.natural = natural
        self.low = min(low, natural)
        self.high = max(high, natural)
        self.cache: Dict[float, Tuple["Figure", float]] = {}

    def width(self, value: float) -> float:
        return self.at(value)[1]

    def at(self, value: float) -> Tuple["Figure", float]:
        key = round(value, 6)
        if key not in self.cache:
            figure = self.build(key)
            self.cache[key] = (figure, pdf_width_mm(figure.pdf()))
        return self.cache[key]

    def solve(self, target: float) -> float:
        """The value whose width is ``target`` (within the tolerance); else the one that came closest."""
        found = self._search(target)
        if abs(self.width(found) - target) <= TOLERANCE_MM:
            return found
        # Not reached (a bound, or a width that does not follow): keep the closest
        # figure that fits, else the narrowest one.
        if target < self.natural_width and not self._fitting(target):
            self._descend(target)
        fitting = self._fitting(target)
        if fitting:
            return min(fitting)[1]
        return min((w, p) for p, (_, w) in self.cache.items())[1]

    @property
    def natural_width(self) -> float:
        return self.width(self.natural)

    def _fitting(self, target: float) -> List[Tuple[float, float]]:
        return [(abs(w - target), p) for p, (_, w) in self.cache.items() if w <= target + TOLERANCE_MM]

    def _descend(self, target: float) -> None:
        """Past a range where the width does not change (a height at its limit): smaller, until it fits."""
        above = min(self.cache)
        while above > self.low:
            below = max(self.low, 0.8 * above)
            if self.width(below) <= target + TOLERANCE_MM:
                for _ in range(4):
                    middle = (above + below) / 2
                    if self.width(middle) <= target + TOLERANCE_MM:
                        below = middle
                    else:
                        above = middle
                return
            above = below

    def _search(self, target: float) -> float:
        p0, w0 = self.natural, self.width(self.natural)
        if abs(w0 - target) <= TOLERANCE_MM:
            return p0
        # first guess: the whole width changes with the parameter
        p1 = min(self.high, max(self.low, p0 * target / w0))
        w1 = self.width(p1)
        for _ in range(6):
            if abs(w1 - target) <= TOLERANCE_MM:
                return p1
            if abs(w1 - w0) < 1e-6:
                return p1  # the width does not follow this parameter
            p2 = p1 + (target - w1) * (p1 - p0) / (w1 - w0)
            p2 = min(self.high, max(self.low, p2))
            if abs(p2 - p1) < 1e-5:
                return p1
            p0, w0, p1 = p1, w1, p2
            w1 = self.width(p1)
        return p1


def _warn(message: str) -> None:
    warnings.warn(message, RockCompassWarning, stacklevel=4)


def fit(tool: Any, spec: Any, layout: Layout, build: Callable[..., "Figure"]) -> "Figure":
    """Draw ``spec`` with ``tool`` laid out by ``layout``.

    ``build(spec, scale=..., scale_cap=...)`` (``scale_cap``: standard scale
    steps below each view's own) draws one candidate figure with
    the layout's font size.
    """
    target = layout.print_width
    facts: Dict[str, Any] = {"font_size_pt": layout.body_size}
    if target is None:
        figure = build(spec)
        figure.facts["layout"] = facts
        return figure
    shrink_only = (layout.fit or "shrink") == "shrink"
    strategy = getattr(tool, "layout_strategy", "scale")
    facts.update(print_width_mm=round(target, 2), strategy=strategy)

    natural = build(spec)
    natural_width = pdf_width_mm(natural.pdf())
    facts["natural_width_mm"] = round(natural_width, 2)
    if shrink_only and natural_width <= target + TOLERANCE_MM:
        natural.facts["layout"] = dict(facts, width_mm=round(natural_width, 2))
        return natural

    if strategy == "text":
        figure = natural
        _warn(f"The '{tool.name}' figure is set by its text: its width ({natural_width:.1f} mm) does not follow "
              f"print_width ({target:.1f} mm). Use a smaller font_size to make it narrower.")
    elif strategy == "drafting":
        figure = _fit_drafting(tool, spec, layout, target, natural, natural_width, build, facts)
    elif strategy == "width":
        figure = _fit_width(tool, spec, layout, target, natural, natural_width, build, facts)
    else:
        figure = _fit_scale(tool, spec, layout, target, natural, natural_width, build, facts)
    width = pdf_width_mm(figure.pdf())
    facts["width_mm"] = round(width, 2)
    if strategy != "text" and width > target + 0.5 and "min_width_mm" not in facts:
        facts["min_width_mm"] = round(width, 1)
        _warn(f"The '{tool.name}' figure cannot be made narrower than {width:.1f} mm "
              f"(print_width {target:.1f} mm).")
    if figure is not natural:
        facts["crossed_labels"] = new_crossings(natural.pdf(), figure.pdf())
    figure.facts["layout"] = facts
    return figure


def _avoid_overlaps(tool, layout, fitter, natural, value, target, facts):
    """Move ``value`` back towards the natural size until no new labels overlap (unless allowed)."""
    figure, width = fitter.at(value)
    if value == fitter.natural or width >= pdf_width_mm(natural.pdf()) - TOLERANCE_MM:
        return value

    def spoilt(candidate):
        """Labels that overlap and, for the tools that ask for it, labels that a line runs through."""
        found = new_overlaps(natural.pdf(), candidate.pdf())
        if not found and getattr(tool, "layout_clear_labels", False):
            found = new_crossings(natural.pdf(), candidate.pdf())
        return found

    overlaps = spoilt(figure)
    if overlaps and not layout.allow_overlap:
        good, bad = fitter.natural, value
        for _ in range(5):
            middle = (good + bad) / 2
            if spoilt(fitter.at(middle)[0]):
                bad = middle
            else:
                good = middle
        value = good
        width = fitter.at(value)[1]
        facts["min_width_mm"] = round(width, 1)
        _warn(f"At {target:.1f} mm some labels of the '{tool.name}' figure would overlap or be crossed by a line: it stops at "
              f"{width:.1f} mm. Use a smaller font_size, or allow_overlap to force the width.")
        overlaps = 0
    facts["overlaps"] = overlaps
    return value


def _fit_scale(tool, spec, layout, target, natural, natural_width, build, facts):
    low = float(getattr(tool, "layout_min_scale", 0.25))
    fitter = Fitter(lambda s: natural if s == 1.0 else build(spec, scale=s), 1.0, low, MAX_SCALE)
    fitter.cache[1.0] = (natural, natural_width)
    scale = _avoid_overlaps(tool, layout, fitter, natural, fitter.solve(target), target, facts)
    figure, width = fitter.at(scale)
    if scale <= low + 1e-6 and width > target + 0.5:
        facts["min_width_mm"] = round(width, 1)
        _warn(f"The symbols of the '{tool.name}' figure would become too small below {width:.1f} mm "
              f"(print_width {target:.1f} mm): it stops there.")
    facts["scale"] = round(scale, 4)
    return figure


def _get(model: Any, path: str) -> Any:
    for name in path.split("."):
        model = getattr(model, name)
    return model


def _field_info(model: Any, path: str) -> Any:
    names = path.split(".")
    for name in names[:-1]:
        model = getattr(model, name)
    return type(model).model_fields[names[-1]]


def _with(model: Any, updates: Dict[str, Any]) -> Any:
    """A copy of a pydantic model with dotted fields replaced (not validated: a layout may go past a bound)."""
    direct: Dict[str, Any] = {}
    nested: Dict[str, Dict[str, Any]] = {}
    for path, value in updates.items():
        head, _, rest = path.partition(".")
        if rest:
            nested.setdefault(head, {})[rest] = value
        else:
            direct[head] = value
    for head, inner in nested.items():
        direct[head] = _with(getattr(model, head), inner)
    return model.model_copy(update=direct)


def _fit_width(tool, spec, layout, target, natural, natural_width, build, facts):
    """Draw the tool again at another size of its own (one field, or several moved together)."""
    names = tool.layout_width_field
    names = (names,) if isinstance(names, str) else tuple(names)
    starts = {name: float(_get(spec, name)) for name in names}
    bounds = {name: _bounds(_field_info(spec, name), starts[name]) for name in names}
    height_field = getattr(tool, "layout_height_field", None)
    start_height = _get(spec, height_field) if height_field else None
    # the parameter is a ratio to the natural size; each field stops at its own bounds
    low = min(bounds[n][0] / starts[n] for n in names)
    high = max(bounds[n][1] / starts[n] for n in names)

    def make(ratio: float):
        update = {n: min(bounds[n][1], max(bounds[n][0], starts[n] * ratio)) for n in names}
        if height_field and start_height is not None:
            update[height_field] = start_height * update[names[0]] / starts[names[0]]
        update.update(getattr(tool, "layout_resets", {}))
        return build(_with(spec, update))

    fitter = Fitter(lambda v: natural if v == 1.0 else make(v), 1.0, low, high)
    fitter.cache[1.0] = (natural, natural_width)
    ratio = _avoid_overlaps(tool, layout, fitter, natural, fitter.solve(target), target, facts)
    facts["tool_width_cm"] = round(min(bounds[names[0]][1], max(bounds[names[0]][0], starts[names[0]] * ratio)), 3)
    return fitter.at(ratio)[0]


def _bounds(info: Any, start: float) -> Tuple[float, float]:
    """The range a width field may take while fitting: down to 60 % of its minimum, up to its maximum."""
    low, high = start * 0.1, start * 4
    for meta in info.metadata:
        for attr in ("ge", "gt"):
            bound = getattr(meta, attr, None)
            if bound is not None:
                low = max(float(bound) * 0.6, 0.5)
        for attr in ("le", "lt"):
            bound = getattr(meta, attr, None)
            if bound is not None:
                high = float(bound)
    return low, high


def _fit_drafting(tool, spec, layout, target, natural, natural_width, build, facts):
    """Step every view down the standard drawing scales until the drawing fits, without new overlapping labels.

    A tool that can (``layout_stacks``) puts its views under each other when
    they do not fit side by side, and steps down from there.
    """
    best, best_width, best_facts = _step_drafting(tool, spec, layout, target, natural, natural_width, build, False)
    if best_width > target + TOLERANCE_MM and getattr(tool, "layout_stacks", False):
        stacked = build(spec, stacked=True)
        candidate = _step_drafting(tool, spec, layout, target, stacked, pdf_width_mm(stacked.pdf()), build, True)
        if candidate[1] < best_width - TOLERANCE_MM:
            best, best_width, best_facts = candidate
            best_facts["stacked_views"] = True
    facts.update(best_facts)
    if best_width > target + TOLERANCE_MM:
        facts["min_width_mm"] = round(best_width, 1)
        reason = best_facts.pop("_reason", "scale")
        if reason == "overlap":
            _warn(f"At {target:.1f} mm some labels of the '{tool.name}' drawing would overlap: it stops at "
                  f"{best_width:.1f} mm. Use a smaller font_size, or allow_overlap to force the width.")
        else:
            _warn(f"The '{tool.name}' drawing cannot be made narrower than {best_width:.1f} mm at a readable "
                  f"standard scale (print_width {target:.1f} mm). Use a wider print_width, or draw fewer views.")
    facts.pop("_reason", None)
    return best


def _step_drafting(tool, spec, layout, target, natural, natural_width, build, stacked):
    """Go down the standard scales from ``natural``: the narrowest drawing found, its width and facts."""
    from .drafting.scales import STANDARD_SCALES, scale_label

    facts: Dict[str, Any] = {}
    chosen = getattr(natural, "_drawing_scales", None) or []
    if not chosen:
        return natural, natural_width, facts
    floor = min(chosen) * float(getattr(tool, "layout_min_scale", 0.25))
    best, best_width = natural, natural_width
    for steps in range(1, len(STANDARD_SCALES)):
        figure = build(spec, scale_cap=steps, stacked=stacked)
        used = getattr(figure, "_drawing_scales", None) or []
        if not used or min(used) < floor - 1e-12:
            facts["_reason"] = "scale"  # the drawing would shrink too much for its labels and symbols
            break
        width = pdf_width_mm(figure.pdf())
        if width >= best_width - TOLERANCE_MM:
            continue  # this step does not make the drawing narrower (its text sets the width)
        if not layout.allow_overlap and new_overlaps(natural.pdf(), figure.pdf()):
            facts["_reason"] = "overlap"
            break
        best, best_width = figure, width
        largest = max(used)
        facts["drawing_scale"] = scale_label(next(s for s in STANDARD_SCALES if abs(s[0] / s[1] - largest) < 1e-12))
        facts["drawing_scales"] = sorted({scale_label(s) for s in STANDARD_SCALES
                                          for r in used if abs(s[0] / s[1] - r) < 1e-12})
        if width <= target + TOLERANCE_MM:
            break
    return best, best_width, facts
