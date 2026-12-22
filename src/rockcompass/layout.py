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
    import pypdfium2 as pdfium

    document = pdfium.PdfDocument(pdf)
    try:
        return document[0].get_width() * 25.4 / 72.0
    finally:
        document.close()


def char_boxes(pdf: bytes) -> List[Tuple[float, float, float, float]]:
    """The boxes (left, bottom, right, top, in bp) of the visible characters of a PDF's first page."""
    import pypdfium2 as pdfium

    document = pdfium.PdfDocument(pdf)
    try:
        page = document[0]
        text = page.get_textpage()
        boxes = []
        for index in range(text.count_chars()):
            if not text.get_text_range(index, 1).strip():
                continue
            left, bottom, right, top = text.get_charbox(index)
            if right - left > 0.05 and top - bottom > 0.05:
                boxes.append((left, bottom, right, top))
        return boxes
    finally:
        document.close()


#: Space kept around each character when looking for labels that touch, in bp.
CLEARANCE_BP = 1.0


def overlap_pairs(boxes: List[Tuple[float, float, float, float]], threshold: float = 0.0,
                  clearance: float = CLEARANCE_BP) -> int:
    """How many pairs of character boxes overlap by more than ``threshold`` of the smaller one.

    Each box is grown by ``clearance`` first, so labels that touch count too
    (the letters of one word touch the same way at every width, so they cancel
    out in :func:`new_overlaps`).
    """
    import numpy as np

    if len(boxes) < 2:
        return 0
    a = np.array(boxes) + np.array([-clearance, -clearance, clearance, clearance])
    area = np.maximum((a[:, 2] - a[:, 0]) * (a[:, 3] - a[:, 1]), 1e-9)
    n, count = len(a), 0
    order = np.arange(n)
    for start in range(0, n, 256):
        rows = order[start:start + 256]
        w = np.minimum(a[rows, None, 2], a[None, :, 2]) - np.maximum(a[rows, None, 0], a[None, :, 0])
        h = np.minimum(a[rows, None, 3], a[None, :, 3]) - np.maximum(a[rows, None, 1], a[None, :, 1])
        share = np.clip(w, 0, None) * np.clip(h, 0, None) / np.minimum(area[rows, None], area[None, :])
        count += int(((share > threshold) & (rows[:, None] < order[None, :])).sum())
    return count


def new_overlaps(reference: bytes, candidate: bytes) -> int:
    """How many more pairs of characters overlap in ``candidate`` than in ``reference``.

    Characters of one label (a subscript under its letter, an accent) overlap
    the same way in both, so only labels pushed onto each other count.
    """
    return max(0, overlap_pairs(char_boxes(candidate)) - overlap_pairs(char_boxes(reference)))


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
        fitting = [(abs(w - target), p) for p, (_, w) in self.cache.items() if w <= target + TOLERANCE_MM]
        if fitting:
            return min(fitting)[1]
        return min((w, p) for p, (_, w) in self.cache.items())[1]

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

    ``build(spec, scale=..., scale_cap=...)`` draws one candidate figure with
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
    figure.facts["layout"] = facts
    return figure


def _avoid_overlaps(tool, layout, fitter, natural, value, target, facts):
    """Move ``value`` back towards the natural size until no new labels overlap (unless allowed)."""
    figure, width = fitter.at(value)
    if value == fitter.natural or width >= pdf_width_mm(natural.pdf()) - TOLERANCE_MM:
        return value
    overlaps = new_overlaps(natural.pdf(), figure.pdf())
    if overlaps and not layout.allow_overlap:
        good, bad = fitter.natural, value
        for _ in range(5):
            middle = (good + bad) / 2
            if new_overlaps(natural.pdf(), fitter.at(middle)[0].pdf()):
                bad = middle
            else:
                good = middle
        value = good
        width = fitter.at(value)[1]
        facts["min_width_mm"] = round(width, 1)
        _warn(f"At {target:.1f} mm some labels of the '{tool.name}' figure would overlap: it stops at "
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
    field = tool.layout_width_field
    height_field = getattr(tool, "layout_height_field", None)
    start = float(_get(spec, field))
    low, high = _bounds(_field_info(spec, field), start)
    start_height = _get(spec, height_field) if height_field else None

    def make(value: float):
        update = {field: value}
        if height_field and start_height is not None:
            update[height_field] = start_height * value / start
        update.update(getattr(tool, "layout_resets", {}))
        return build(_with(spec, update))

    fitter = Fitter(lambda v: natural if v == start else make(v), start, low, high)
    fitter.cache[round(start, 6)] = (natural, natural_width)
    value = _avoid_overlaps(tool, layout, fitter, natural, fitter.solve(target), target, facts)
    facts["tool_width_cm"] = round(value, 3)
    return fitter.at(value)[0]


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
    """Step down the standard drawing scales until the drawing fits, without new overlapping labels."""
    from .drafting.scales import STANDARD_SCALES, scale_label

    chosen = getattr(natural, "_drawing_scales", None) or []
    current = max(chosen) if chosen else None
    smallest = min(chosen) if chosen else None
    best, best_width, best_scale = natural, natural_width, None
    for num, den in STANDARD_SCALES:
        ratio = num / den
        if current is not None and ratio >= current - 1e-12:
            continue
        if smallest is not None and ratio < smallest * float(getattr(tool, "layout_min_scale", 0.25)) - 1e-12:
            # the drawing would shrink too much for its labels and symbols
            if best_width > target + TOLERANCE_MM:
                facts["min_width_mm"] = round(best_width, 1)
                _warn(f"The '{tool.name}' drawing cannot be made narrower than {best_width:.1f} mm at a readable "
                      f"standard scale (print_width {target:.1f} mm). Use a smaller font_size.")
            break
        figure = build(spec, scale_cap=ratio)
        width = pdf_width_mm(figure.pdf())
        if width >= best_width - TOLERANCE_MM:
            continue  # this scale does not make the drawing narrower (its text sets the width)
        if not layout.allow_overlap and new_overlaps(natural.pdf(), figure.pdf()):
            _warn(f"At {target:.1f} mm some labels of the '{tool.name}' drawing would overlap: it stops at "
                  f"{best_width:.1f} mm (scale {facts.get('drawing_scale') or 'as drawn'}). Use a smaller "
                  f"font_size, or allow_overlap to force the width.")
            facts["min_width_mm"] = round(best_width, 1)
            break
        best, best_width, best_scale = figure, width, scale_label((num, den))
        facts["drawing_scale"] = best_scale
        if width <= target + TOLERANCE_MM:
            break
    return best
