r"""The appearance of a figure, element by element: colours, widths, sizes, texts, what is shown.

Every tool accepts a ``"style"`` object. Its keys name the elements of the
figure, or groups of them, and its values say how they look::

    {"scene": {...},
     "style": {
         "force": {"color": "blue", "width": 1.5, "label": "F_e", "position": "below"},
         "field_lines": false,
         "vectors": {"head": 1.4},
         "text": {"size": 9}}}

* An element is a word (``screen``, ``trajectory``, ``rod``) or the symbol
  written on the figure (``F``, ``v_0``, ``y_S``). ``rockcompass elements TOOL
  SPEC.json`` lists those of a figure.
* A group holds several elements: ``text``, ``lines``, ``fills``, ``vectors``,
  ``dimensions``, ``points``... The most precise name wins.
* ``"force": "blue"`` is short for ``{"color": "blue"}``, ``"force": false``
  for ``{"show": false}``.

A style only changes how the figure looks. What it says (a direction, the side
a particle comes from) belongs to the tool's own fields, from which the physics
is computed again.

For the authors of tools: draw each element inside ``with part("screen"):``.
The three places where a figure is recorded, :class:`Parts` (a list of TikZ
commands), the drafting kernel and :class:`~rockcompass.scene.Scene`, then
apply the style by themselves, for LaTeX and Typst alike.
"""

import difflib
import json
import re
import unicodedata
import warnings
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, Iterator, List, Literal, Mapping, Optional, Sequence, Set, Tuple, Union

from pydantic import Field, ValidationError, field_validator

from .errors import RockCompassWarning, SpecError
from .render.colors import clean_color
from .render.escape import safe_math, safe_mixed, safe_text

STYLE_KEY = "style"
THEME_KEY = "theme"
COLORS_KEY = "colors"

#: Line widths by name, in pt.
WIDTHS = {"ultra thin": 0.1, "very thin": 0.2, "thin": 0.4, "semithick": 0.6, "normal": 0.6, "thick": 0.8,
          "very thick": 1.2, "ultra thick": 1.6}
LINES = {"solid": "solid", "dashed": "dashed", "dotted": "densely dotted", "dash_dot": "dash dot"}
POSITIONS = {"above": "south", "below": "north", "left": "east", "right": "west", "above right": "south west",
             "above left": "south east", "below right": "north west", "below left": "north east", "center": "center"}

#: Groups every tool knows, from the most general to the most precise.
GENERAL = {"all": "everything", "lines": "every line", "fills": "every filled area", "text": "every text",
           "values": "every text with a value"}
#: Elements that are texts only: ``color`` and ``size`` are those of the text.
TEXTS = {"text", "title", "results", "data", "values", "words", "labels", "legend", "names", "tick_labels", "notes",
         "caption", "header", "headers"}
#: The options that make an empty node visible.
_DRAWN = {"draw", "fill", "shade", "ball color", "double", "pattern", "path picture"}
#: Of these, the blocks: hidden, they go with their frames and their samples of colour.
BLOCKS = {"title", "legend", "notes", "tick_labels", "caption", "header", "headers"}

_GREEK = {"alpha", "beta", "gamma", "delta", "epsilon", "theta", "lambda", "mu", "nu", "rho", "sigma", "tau", "phi",
          "varphi", "omega", "eta", "pi", "psi", "xi", "kappa", "chi", "zeta", "Delta", "Phi", "Omega", "Psi", "Sigma",
          "Theta", "Lambda", "Gamma", "Pi", "ell"}

#: Themes that a specification can name.
THEMES: Dict[str, Dict[str, Any]] = {
    "mono": {"all": {"color": "black"}},
    "mute": {"text": False},
    "symbols": {"text": {"write": "symbol"}},
    "blanks": {"text": {"write": "blank"}},
}


# -- one look ------------------------------------------------------------------------------

def _spec_base() -> Any:
    from .tools._base import Spec

    return Spec


_LABEL_WORDS = {"text": "label", "name": "label", "text_color": "label_color", "font_color": "label_color",
                "text_size": "label_size", "font_size": "label_size", "bold": "label_bold", "italic": "label_italic",
                "font": "label_font", "position": "label_position", "side": "label_position", "shift": "label_shift",
                "offset": "label_shift", "text_position": "label_position", "text_bold": "label_bold",
                "hidden": "hide", "visible": "show", "line_width": "width", "thickness": "width", "line_style": "line",
                "dash": "line", "scale": "size", "arrow_size": "head", "head_size": "head", "alpha": "opacity",
                "stroke": "color", "fill_color": "fill", "content": "write", "label_text": "label", "rotate": "label_angle",
                "rotation": "label_angle", "angle": "label_angle", "arrows": "heads", "label_rotate": "label_angle"}


def _looks() -> Any:
    """The pydantic model of one element's look (built late: the tools import this module)."""
    global _LOOK
    if _LOOK is not None:
        return _LOOK

    class Look(_spec_base()):  # type: ignore[misc]
        """How one element, or a group of them, is drawn. Every field is optional."""

        show: Optional[bool] = Field(None, description="false hides the element; true draws one that is off by default.")
        color: Optional[str] = Field(None, description="Colour of its lines, symbols and name.")
        fill: Optional[str] = Field(None, description="Colour inside its closed shapes, under their hatching; 'none' leaves them empty.")
        width: Optional[Union[float, str]] = Field(None, description="Line width in pt (0.1 to 10), or 'thin', "
                                                                     "'semithick', 'thick', 'very thick'.")
        line: Optional[Literal["solid", "dashed", "dotted", "dash_dot"]] = Field(None, description="Line pattern.")
        opacity: Optional[float] = Field(None, ge=0, le=1, description="0 (invisible) to 1.")
        size: Optional[float] = Field(None, gt=0, le=40, description="Size factor of a symbol (a particle, a point): 2 "
                                                                     "draws it twice as large. For a text, its size in pt.")
        head: Optional[float] = Field(None, gt=0, le=6, description="Size factor of the arrow heads.")
        heads: Optional[Literal["none", "start", "end", "both"]] = Field(None, description="Which ends of a line have an "
                                                                                           "arrow head.")
        count: Optional[int] = Field(None, ge=1, le=200, description="How many of them (field lines, signs on a plate).")
        spacing: Optional[float] = Field(None, gt=0.1, le=10, description="Distance between the symbols of a pattern, in cm.")
        second_color: Optional[str] = Field(None, description="Second colour of an element drawn in two (an earth wire).")
        marker: Optional[Literal["dot", "circle", "square", "cross", "plus", "star"]] = Field(
            None, description="Shape of a point, for the tools that plot points.")
        length: Optional[float] = Field(None, gt=0, le=30, description="Length of a vector, in cm.")
        label: Optional[Union[bool, str]] = Field(None, description="Another text or symbol for its name; false hides it.")
        write: Optional[Literal["both", "symbol", "value", "blank", "none"]] = Field(
            None, description="For 'd = 2 cm': 'symbol' writes d, 'value' 2 cm, 'blank' a dotted line to fill in, "
                              "'none' nothing.")
        label_color: Optional[str] = Field(None, description="Colour of its name, when not that of the element.")
        label_size: Optional[float] = Field(None, ge=4, le=40, description="Size of its name, in pt.")
        label_bold: Optional[bool] = None
        label_italic: Optional[bool] = None
        label_font: Optional[Literal["serif", "sans", "mono"]] = None
        label_position: Optional[Literal["above", "below", "left", "right", "above left", "above right", "below left",
                                         "below right", "center"]] = Field(None, description="Side of the element its "
                                                                                             "name goes to.")
        label_angle: Optional[float] = Field(None, ge=-360, le=360, description="Turns the name, in degrees.")
        label_shift: Optional[Tuple[float, float]] = Field(None, description="Moves the name by [x, y] millimetres.")

        @field_validator("color", "fill", "label_color", "second_color", mode="before")
        @classmethod
        def _color(cls, value: Any, info: Any) -> Any:
            if info.field_name == "fill" and (value is False or value == "none"):
                return "none"
            return clean_color(value)

        @field_validator("width")
        @classmethod
        def _width(cls, value: Any) -> Any:
            if value is None:
                return None
            if isinstance(value, str):
                text = value.strip().lower().replace("_", " ")
                text = text[:-2].strip() if text.endswith("pt") else text
                if text in WIDTHS:
                    return WIDTHS[text]
                try:
                    value = float(text)
                except ValueError:
                    raise ValueError("a line width is a number of pt or one of " + ", ".join(WIDTHS)) from None
            if not 0.05 <= value <= 10:
                raise ValueError("a line width goes from 0.05 to 10 pt")
            return float(value)

        @field_validator("label")
        @classmethod
        def _label(cls, value: Any) -> Any:
            if isinstance(value, str) and len(value) > 200:
                raise ValueError("a label holds at most 200 characters")
            return None if value is True else value

        @field_validator("label_shift")
        @classmethod
        def _shift(cls, value: Any) -> Any:
            if value is not None and max(abs(value[0]), abs(value[1])) > 300:
                raise ValueError("a shift is given in millimetres, at most 300")
            return value

        def fields(self) -> Dict[str, Any]:
            return {k: getattr(self, k) for k in self.model_fields_set if getattr(self, k) is not None}

    _LOOK = Look
    return Look


def _long_form(data: Any) -> Any:
    """A look as an object with the names of its fields: ``"blue"``, ``false`` and ``{"text": "symbol"}`` are read."""
    if isinstance(data, bool):
        return {"show": data}
    if isinstance(data, str):
        return {"color": data}
    if not isinstance(data, Mapping):
        return data
    fields = _looks().model_fields
    out: Dict[str, Any] = {}
    for key, value in data.items():
        name = re.sub(r"[\s\-]+", "_", str(key).strip().lower()).replace("colour", "color")
        if name in ("text", "label") and value in ("symbol", "value", "both", "blank", "none"):
            name = "write"
        name = name if name in fields else _LABEL_WORDS.get(name, name)
        if name == "hide":
            name, value = "show", not value
        if name in ("line", "label_position") and isinstance(value, str):
            value = value.strip().lower().replace("-", "_" if name == "line" else " ")
            value = value.replace(" ", "_") if name == "line" else value.replace("_", " ")
            if name == "label_position":                                   # "top left", "left above"
                words = [{"top": "above", "bottom": "below", "under": "below", "over": "above", "centre": "center",
                          "middle": "center"}.get(word, word) for word in value.split()]
                value = " ".join(sorted(words, key=lambda word: word in ("left", "right")))
        out[name] = value
    return out


_LOOK: Any = None


# -- names ---------------------------------------------------------------------------------

def symbol_name(text: str) -> str:
    """One spelling for a symbol: ``$\\vec{F}_{1} = 3$``, ``F_1`` and ``F1`` are ``F_1``."""
    s = text.strip()
    if s.startswith("$"):
        s = s[1:].split("$")[0]
    s = s.split(" = ")[0].split("=")[0].strip()
    s = re.sub(r"\\(?:vec|overrightarrow|bar|overline)\{((?:[^{}]|\{[^{}]*\})*)\}|\\vec\s*", lambda m: m[1] or "", s)
    s = re.sub(r"\\(?:mathrm|mathbf|text|textbf|mathit|mathcal|mathbb)\{((?:[^{}]|\{[^{}]*\})*)\}", r"\1", s)
    s = re.sub(r"\\(?:left|right)(?![A-Za-z])|\|", "", s)
    s = re.sub(r"\\(?:x?(?:long)?rightarrow|to|ce\{->\})(?![A-Za-z])", "->", s)
    s = re.sub(r"\\[dt]?frac\{((?:[^{}]|\{[^{}]*\})*)\}\{((?:[^{}]|\{[^{}]*\})*)\}", r"\1/\2", s)
    s = re.sub(r"\\(ln|log|exp|sin|cos|tan)\s*(?=[\\{]|(?<=\s)[A-Za-z])", r"\1_", s)
    s = re.sub(r"\\(" + "|".join(sorted(_GREEK, key=len, reverse=True)) + r")\s*(?=\\?[A-Za-z])", r"\1_", s)
    s = re.sub(r"[{}\s]|\\[,;:!]", "", s).replace("\\", "")
    m = re.fullmatch(r"([A-Za-z]+?)_?(\d+)", s)
    if m and (len(m[1]) == 1 or m[1] in _GREEK):
        s = f"{m[1]}_{m[2]}"
    return s


def _key(name: str) -> str:
    """The key of an element name: a symbol keeps its case, a word is lower case with underscores."""
    text = str(name).strip()
    plain = symbol_name(text)
    head = plain.split("_")[0].rstrip("'")
    if len(head) <= 1 or head in _GREEK or text.startswith(("$", "\\")) or len(head) == 2 and head != head.lower():
        return plain
    if re.fullmatch(r"[A-Za-z]{2,8}", text) and re.search(r"[A-Z]", text[1:]) and not text.isupper():
        return text                                                       # a genotype XRXr, a formula NaCl
    if re.fullmatch(r"[A-Z][A-Z0-9']{2,}(?:_[0-9.]+)?", plain):            # the triangle ABC
        return plain
    if not re.search(r"[\\$=+^]", text) and re.search(r"[^\W\d_]{4}", text) and re.search(r"[,;:/()]", text):
        text = re.sub(r"[\s,;:/()]+", "_", text).strip("_")                # round, yellow; basanite / tephrite
    if re.match(r"[^\W\d_]['\u2019][^\W\d_]{3,}", text):         # N'Kapa: a word
        text = text.replace("'", "").replace("\u2019", "")
    elif re.search(r"[^\w\s\-]", text):                     # e^-, O'
        return plain
    text = "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))
    return re.sub(r"[\s\-]+", "_", text.lower()).replace("colour", "color").replace("centre", "center")


def _same_word(name: str) -> Set[str]:
    """A word, its singular and its plural."""
    if len(name) < 3 or "_" in name and len(name.split("_")[0]) == 1:
        return {name}
    out = {name, name + "s"}
    if name.endswith("ies"):
        out.add(name[:-3] + "y")
    elif name.endswith("s") and not name.endswith("ss"):
        out |= {name[:-1], name[:-2] if name.endswith("es") else name[:-1]}
    if name.endswith("y"):
        out.add(name[:-1] + "ies")
    return out


# -- a style ---------------------------------------------------------------------------------

class Style:
    """A validated style: one look per element or group name."""

    def __init__(self, looks: Optional[Dict[str, Dict[str, Any]]] = None, asked: Iterable[str] = ()) -> None:
        self.looks: Dict[str, Dict[str, Any]] = looks or {}
        #: The names the caller wrote, as opposed to those of a theme: they must exist.
        self.asked: Dict[str, str] = {_key(name): str(name) for name in asked}
        #: An order for lists: ``{"results": ["F", "a"]}``.
        self.lists: Dict[str, List[str]] = {}

    def __bool__(self) -> bool:
        return bool(self.looks or self.lists)

    @classmethod
    def from_any(cls, value: Any, strict: bool = True) -> "Style":
        """A style from a dict, a JSON text, the path of a JSON file or the name of a theme."""
        if value is None:
            return cls()
        if isinstance(value, Style):
            return value
        if isinstance(value, (str, Path)):
            value = _read_theme(value)
        if not isinstance(value, Mapping):
            raise SpecError("A style must be an object whose keys name elements of the figure, for example "
                            '{"force": {"color": "blue"}, "text": {"size": 9}}.')
        look_model = _looks()
        style = cls(asked=[k for k in value if k not in GENERAL] if strict else ())
        problems = []
        for name, raw in value.items():
            key = _key(name)
            if raw is None:
                continue
            if isinstance(raw, (list, tuple)) and all(isinstance(x, str) for x in raw):
                style.lists[key] = [_key(x) for x in raw]
                continue
            try:
                look = look_model.model_validate(_long_form(raw)).fields()
            except ValidationError as exc:
                for item in exc.errors():
                    place = ".".join([str(name), *[str(p) for p in item.get("loc", ()) if not str(p).startswith("function")]])
                    message = item.get("msg", "invalid value")
                    message = message[len("Value error, "):] if message.startswith("Value error, ") else message
                    if item.get("type") == "extra_forbidden":
                        word = str(item["loc"][-1])
                        close = difflib.get_close_matches(word, list(look_model.model_fields), n=1, cutoff=0.6)
                        message = "unknown setting" + (f"; did you mean '{close[0]}'?" if close else
                                                       "; the settings are " + ", ".join(look_model.model_fields))
                    problems.append(f"- style.{place}: {message}")
                continue
            if key == "values" and look.get("show") is False:           # the symbols stay, the numbers go
                look = {**{k: v for k, v in look.items() if k != "show"}, "write": "symbol", "numbers": False}
            style.looks[key] = _as_text(look, key in BLOCKS) if key in TEXTS else look
        if problems:
            raise SpecError(f"Invalid style ({len(problems)} problem(s)):\n" + "\n".join(problems))
        return style

    def over(self, base: Optional["Style"]) -> "Style":
        """This style, completed with what ``base`` says and it does not."""
        if not base:
            return self
        out = Style({k: dict(v) for k, v in base.looks.items()})
        for key, look in self.looks.items():
            out.looks.setdefault(key, {}).update(look)
        out.lists = {**base.lists, **self.lists}
        out.asked = dict(self.asked, **base.asked)
        return out


def _as_text(look: Dict[str, Any], block: bool = False) -> Dict[str, Any]:
    """The look of a group of texts: its colour and size are those of the texts (a ``block`` is hidden whole)."""
    out = dict(look)
    if "color" in out:
        out.setdefault("label_color", out.pop("color"))
    if "size" in out:
        out.setdefault("label_size", max(4.0, out.pop("size")))
    if "show" in out:
        out["label"] = out.get("show") or False
        if out["show"] is False:
            out["boxed"] = False                       # the box around a text of the group goes with it
        if not block:
            out.pop("show")
    return out


def _read_theme(value: Union[str, Path]) -> Any:
    text = str(value).strip()
    if isinstance(value, str) and text.startswith("{"):
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise SpecError(f"The style is not valid JSON: {exc}") from None
    elif text in THEMES:
        return THEMES[text]
    else:
        file = Path(text)
        if not file.is_file():
            raise SpecError(f"There is no theme '{text}': give one of {', '.join(THEMES)}, or the path of a JSON file "
                            "holding a style.")
        try:
            data = json.loads(file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise SpecError(f"The theme {text} is not valid JSON: {exc}") from None
    if isinstance(data, Mapping) and isinstance(data.get(STYLE_KEY), Mapping):
        data = data[STYLE_KEY]
    return data


def split_style(tool: Any, spec: Any) -> Tuple[Any, Style]:
    """Take the ``style``, ``colors`` and ``theme`` of a specification out of it.

    A tool may have a field of its own with one of these names (the ``style``
    of a table is ``"modern"`` or ``"classic_grid"``): it keeps every value
    that is not an object, and ``{"preset": "modern", "lines": "blue"}`` gives
    both at once.
    """
    data = spec
    if isinstance(spec, (str, bytes)):
        text = spec.decode("utf-8") if isinstance(spec, bytes) else spec
        if not any(f'"{key}"' in text for key in (STYLE_KEY, THEME_KEY, COLORS_KEY)):
            return spec, Style()
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            return spec, Style()                                  # the tool reports the error
    if not isinstance(data, Mapping):
        return spec, Style()
    own = tool.spec_model.model_fields
    rest = dict(data)
    raw, colors, theme = rest.get(STYLE_KEY), rest.get(COLORS_KEY), rest.get(THEME_KEY)
    base = Style()
    if THEME_KEY not in own and THEME_KEY in rest:
        rest.pop(THEME_KEY)
        if isinstance(theme, str) and theme not in THEMES:
            raise SpecError(f"There is no theme '{theme[:40]}': a specification can name {', '.join(THEMES)}. A theme of "
                            "your own goes in the call: draw(tool, spec, theme=\"my_theme.json\").")
        base = Style.from_any(theme, strict=False)
    looks: Dict[str, Any] = {}
    if isinstance(colors, Mapping):
        rest.pop(COLORS_KEY)
        looks = {k: {"color": v} for k, v in colors.items()}
    if isinstance(raw, Mapping):
        rest.pop(STYLE_KEY)
        raw = dict(raw)
        if STYLE_KEY in own and "preset" in raw:
            rest[STYLE_KEY] = raw.pop("preset")
        for name, look in raw.items():
            if name in looks and not isinstance(look, (str, list)):
                look = {**looks[name], **({"show": look} if isinstance(look, bool) else look or {})}
            looks[name] = look
    elif STYLE_KEY in rest and STYLE_KEY not in own:
        if raw is not None and raw not in THEMES:
            raise SpecError("The 'style' of a specification must be an object whose keys name elements of the figure, "
                            'for example {"force": {"color": "blue"}, "text": {"size": 9}}.')
        rest.pop(STYLE_KEY)
        base = Style.from_any(raw, strict=False).over(base)
    if len(rest) == len(data) and not looks and not base:
        return spec, Style()
    return rest, Style.from_any(looks).over(base)


# -- while a figure is drawn --------------------------------------------------------------------

@dataclass
class Element:
    """One element of a figure, as listed by :meth:`rockcompass.Figure.elements`."""

    name: str
    groups: List[str] = field(default_factory=list)
    texts: List[str] = field(default_factory=list)
    drawn: bool = True


class Styling:
    """The style at work while a tool draws, and the names of what it draws."""

    def __init__(self, style: Optional[Style] = None, reserved: Sequence[Any] = (), exact: Iterable[str] = ()) -> None:
        #: The names meant as they are written: the figure has both a ``bond`` and ``bonds``.
        self.exact = set(exact)
        self.style = style or Style()
        #: The places of the texts that the style moves: the others keep out of them.
        self.reserved = list(reserved)
        self.moved: List[Any] = []
        self.stack: List[str] = []
        self.elements: Dict[str, Element] = {}
        #: The node styles that the figure defines and that draw or fill a shape: ``rc marker``.
        self.frames: Dict[str, str] = {}
        self.used: Set[Tuple[str, str]] = set()
        #: What is drawn now is a mark inside a shape (see :func:`ink`): the names whose ``fill`` it takes.
        self.ink: Optional[Tuple[str, ...]] = None
        #: The grounds of the outlines in ``CONTAINERS``, to put under the whole figure.
        self.behind: List[Any] = []
        self._cache: Dict[Tuple[str, ...], Dict[str, Any]] = {}
        self._words = {w: key for key in self.style.looks if key not in self.exact for w in _same_word(key)}

    def names(self, kind: str = "") -> Tuple[str, ...]:
        """From the most general name to the most precise, for a command of this kind."""
        return ("all", kind, *self.stack) if kind else ("all", *self.stack)

    def look(self, names: Sequence[str]) -> Dict[str, Any]:
        """What the style says of an element known by all these names, the last one winning."""
        if not self.style.looks:
            return {}
        names = tuple(names)
        found = self._cache.get(names)
        if found is None:
            found = {}
            for name in names:
                key = name if name in self.style.looks else self._words.get(name)
                if key is not None:
                    look = self.style.looks[key]
                    if look.get("show") is True and found.get("label") is False:      # shown again, with its name
                        found.pop("label")
                    found.update(look)
                    if "color" in look and "label_color" not in look and name not in ("all", "lines", "fills"):
                        found.pop("label_color", None)
            self._cache[names] = found
        return found

    def record(self, text: str = "") -> None:
        """Note the element being drawn."""
        if not self.stack:
            return
        name = next((n for n in reversed(self.stack) if n not in GENERAL), "")
        if not name:
            return
        element = self.elements.get(name)
        if element is None:
            element = self.elements[name] = Element(name)
        for group in self.stack[:-1]:
            if group != name and group not in element.groups:
                element.groups.append(group)
                if group in self.elements:
                    self.elements[group].drawn = True
        element.drawn = True
        if text and text not in element.texts:
            element.texts.append(text)

    def both(self) -> Set[str]:
        """The names asked for that the figure has, along with the same word in the singular or the plural."""
        known = self.known() if self.style.looks else set()
        return {key for key in self.style.looks if key in self.elements and self.elements[key].drawn
                and (_same_word(key) - {key}) & known}

    def known(self) -> Set[str]:
        """Every name that this figure answers to."""
        names = set(self.elements) | set(GENERAL)
        for element in self.elements.values():
            names.update(element.groups)
        return names


_STYLING: ContextVar[Optional[Styling]] = ContextVar("rockcompass_styling", default=None)


@contextmanager
def styling(style: Optional[Style] = None, reserved: Sequence[Any] = (), exact: Iterable[str] = ()) -> Iterator[Styling]:
    """Draw with ``style``; the names of the elements drawn are gathered in the object yielded."""
    active = Styling(style, reserved, exact)
    token = _STYLING.set(active)
    try:
        yield active
    finally:
        _STYLING.reset(token)


@contextmanager
def no_styling() -> Iterator[None]:
    """Record a scene as it is (a scene read back from TikZ that is already styled)."""
    token = _STYLING.set(None)
    try:
        yield
    finally:
        _STYLING.reset(token)


@contextmanager
def part(*names: str, family: Sequence[str] = ()) -> Iterator[None]:
    """What is drawn inside belongs to the element ``names[-1]``, of the groups before it.

    ``with part("vectors", "force", "F"):`` answers to the three names, the
    last one being the most precise. Parts nest. The names of ``family`` are
    those of a drawing primitive (``points``, ``dimensions``): less precise
    than every part that is open.
    """
    active = _STYLING.get()
    if active is None:
        yield
        return
    kept = active.stack
    keys = [k for k in (_key(n) for n in names if n) if k]
    under = [k for k in (_key(n) for n in family if n) if k not in kept]
    active.stack = under + kept + keys
    try:
        yield
    finally:
        active.stack = kept


#: Outlines drawn over what they hold: the colour asked for inside them goes under the figure.
CONTAINERS = {"frame", "frames", "outer_circle", "enclosure", "orbit_path", "contours"}


class Ink(str):
    """A command that draws a mark inside a shape: see :func:`ink`."""


@contextmanager
def ink(*own: str) -> Iterator[None]:
    """What is drawn inside is a mark on a shape: the dot of a current, the holes of a socket.

    It keeps its colour when its element is filled, or it would be lost; the
    ``fill`` of the elements ``own`` still reaches it.
    """
    active = _STYLING.get()
    if active is None:
        yield
        return
    kept, active.ink = active.ink, tuple(_key(n) for n in own)
    try:
        yield
    finally:
        active.ink = kept


def _marked(look: Dict[str, Any], active: Styling) -> Dict[str, Any]:
    """The look of a mark inside a shape: without the ``fill`` meant for the shape."""
    if active.ink is None or "fill" not in look:
        return look
    own = active.look(active.ink).get("fill")
    look = {k: v for k, v in look.items() if k != "fill"}
    return {**look, "fill": own} if own is not None else look


def _grounded(out: Any, behind: Sequence[Any]) -> Any:
    """The figure with the grounds of its outlines under it."""
    if isinstance(out, str):
        i = out.find("\\begin{tikzpicture}")
        a, b = _options_at(out, i + len("\\begin{tikzpicture}")) if i >= 0 else (0, 0)
        end = max(b, i + len("\\begin{tikzpicture}"))
        texts = "\n".join(c for c in behind if isinstance(c, str))
        return out[:end] + "\n" + texts + out[end:] if i >= 0 and texts else out
    if hasattr(out, "items"):
        out.items[:0] = [item for item in behind if not isinstance(item, str)]
    return out


def stack() -> Tuple[str, ...]:
    """The parts being drawn, to come back to them later with :func:`part`."""
    active = _STYLING.get()
    return tuple(active.stack) if active is not None else ()


@contextmanager
def restored(names: Sequence[str]) -> Iterator[None]:
    """Draw in the parts ``names``, whatever part is open now (something kept to be drawn at the end)."""
    active = _STYLING.get()
    if active is None:
        yield
        return
    kept, active.stack = active.stack, list(names)
    try:
        yield
    finally:
        active.stack = kept


def current(*names: str, kind: str = "") -> Dict[str, Any]:
    """The look of the element being drawn (or of the element ``names`` inside it)."""
    active = _STYLING.get()
    if active is None:
        return {}
    return active.look((*active.names(kind), *(_key(n) for n in names if n)))


def wanted(name: str, default: bool = True, *groups: str) -> bool:
    """Whether to draw an element that a tool may leave out: the style decides, else ``default``.

    The name is known afterwards even when the element is not drawn, so that a
    style can ask for it.
    """
    active = _STYLING.get()
    if active is None:
        return default
    key = _key(name)
    element = active.elements.setdefault(key, Element(key, [_key(g) for g in groups], drawn=False))
    look = active.look((*(_key(g) for g in groups), key)) if active.style.looks else {}
    show = look.get("show")
    if show is None and key in TEXTS and isinstance(look.get("label"), bool):        # a group of texts: see _as_text
        show = look["label"]
    return default if show is None else show


def record(text: str = "") -> None:
    """Note that the part being drawn writes ``text``."""
    active = _STYLING.get()
    if active is not None:
        active.record(text)


def reserved() -> List[Any]:
    """The places taken by the texts that the style moves, for the texts that it does not."""
    active = _STYLING.get()
    return active.reserved if active is not None else []


def note_moved(box: Any) -> None:
    active = _STYLING.get()
    if active is not None:
        active.moved.append(box)


def drawn(call: Any, style: Optional[Style] = None) -> Tuple[Any, Styling]:
    """What ``call()`` returns when it draws with ``style``, and the names it met.

    When the style moves some texts, the figure is drawn twice: the second
    time, the other texts know the places that are taken. So it is when it has
    both a ``bond`` and ``bonds``: each name is then the one that is written.
    """
    with styling(style) as active:
        out = call()
    exact = active.both()
    if exact:
        with styling(style, exact=exact) as active:
            out = call()
    if active.moved:
        with styling(style, active.moved, exact) as active:
            out = call()
    if active.behind:
        out = _grounded(out, active.behind)
    return out, active


def hidden(kind: str = "") -> bool:
    """Whether the element being drawn is hidden."""
    return current(kind=kind).get("show") is False


def ordered(group: str, items: Sequence[str]) -> List[str]:
    """The texts of a group (the results, the data) in the order the style asks for, the others left out."""
    active = _STYLING.get()
    if active is None:
        return list(items)
    found = {_key(symbol_name(item)): item for item in items if symbol_name(item)}
    for name in found:
        active.elements.setdefault(name, Element(name, [group]))
    chosen = active.style.lists.get(group)
    if chosen is None:
        return list(items)
    missing = [name for name in chosen if name not in found]
    if missing and group in active.style.asked:
        raise SpecError(f"The {group} of this figure do not hold {', '.join(missing)}. They are: "
                        + (", ".join(found) or "none") + ".")
    return [found[name] for name in chosen if name in found]


def is_number(text: str) -> bool:
    """Whether a text is a number, alone or with its unit."""
    return bool(re.match(r"\$?\s*[-+\u2212]?\s*\d", text)) and "=" not in text


def text_names(text: str) -> Tuple[str, ...]:
    """The names that a text answers to by itself: ``values`` when it holds one, and the symbol it writes."""
    active = _STYLING.get()
    if active is None:
        return ()
    if active.stack and active.stack[-1].startswith("not_"):                 # the complement of an input
        return ()
    names = ["values"] if " = " in text or is_number(text) else []
    symbol = symbol_name(text) if text.startswith("$") and "\\quad" not in text and not is_number(text) else ""
    if symbol and len(symbol) <= 24 and re.search(r"[A-Za-z]", symbol) and symbol not in active.stack:
        names.append(symbol)
    if not names and (not active.stack or active.stack[-1] in _LISTS_OF_TEXTS):               # a word, by itself
        word = _plain_cell(text).strip()
        if re.fullmatch(r"[^\W\d_][\w' \-]{1,30}", word):
            names.append(word)
    return tuple(names)


#: Groups whose texts have no other name than the words they write.
_LISTS_OF_TEXTS = {"labels", "leaders", "legend", "notes", "text"}


# -- texts ----------------------------------------------------------------------------------------

class Ready(str):
    """A text to which the style has been applied: it is not applied twice."""


def write_label(text: str, look: Mapping[str, Any]) -> str:
    """A text of the figure as the look asks for it: renamed, symbol or value alone, a line to fill, or nothing."""
    if isinstance(text, Ready) or not look:
        return text
    if look.get("show") is False or look.get("label") is False or look.get("write") == "none":
        return Ready("")
    if look.get("numbers") is False and is_number(text):
        return Ready("")
    whole = re.fullmatch(r"\\(textbf|textit|shortstack)\{(.*)\}", text, re.S)
    if whole and _group(text, text.index("{"), "{", "}") == len(text):
        inner = whole[2]
        if whole[1] == "shortstack":                      # a name over its value: the name is what changes
            first, *others = inner.split(r"\\")
            return Ready("\\shortstack{" + r"\\".join([str(write_label(first, look)), *others]) + "}")
        new = str(write_label(inner, look))
        return Ready(rf"\{whole[1]}{{{new}}}" if new else "")
    united = re.fullmatch(r"(\$[^$]+ = [^$]+\$)( [^$]+)", text)            # "$q = 10$ kN/m"
    if united:
        new = str(write_label(united[1], look))
        kept = new and look.get("write") != "symbol" and "=" not in str(look.get("label") or "") and (
            " = " in new or look.get("write") == "value")
        return Ready(new + united[2] if kept else new)
    math = text.startswith("$") and text.endswith("$") and text.count("$") == 2
    label, write = look.get("label"), look.get("write")
    if isinstance(label, str):
        if not label.strip():
            return Ready("")
        if "$" in label:
            new = safe_mixed(label)
        elif math and " " in label and "\\" not in label and re.search(r"[^\W\d_]{3,}", label):       # words, not a symbol
            new = safe_text(label)
        elif math:
            body = safe_math(label)
            if re.fullmatch(r"\$\\mathrm\{.*\}\$", text) and "\\mathrm" not in body and body:       # a formula stays upright
                body = f"\\mathrm{{{body}}}"
            if text.startswith("$\\vec{") and "\\vec" not in body and re.fullmatch(r"(\\[A-Za-z]+|[A-Za-z])(_.+|'*)?", body):
                head = re.match(r"\\[A-Za-z]+|[A-Za-z]", body)
                body = f"\\vec{{{head[0]}}}{body[head.end():]}" if head else body
            if " = " in text and "=" not in body and re.fullmatch(r"\\?[A-Za-z]+(_\{?[^\s]+\}?|'+)?", body):
                body += " = " + text[1:-1].split(" = ", 1)[1]
            new = f"${re.sub(r'= *[?]', '= ,?', body).replace('= ,?', '= ' + chr(92) + ',?')}$" if body else ""
        else:
            new = safe_text(label)
        text, math = new, new.startswith("$") and new.endswith("$") and new.count("$") == 2
    if write in ("symbol", "value", "blank") and math and " = " in text:
        symbol, value = text[1:-1].split(" = ", 1)
        value = value.rsplit(" = ", 1)[-1] if write == "value" else value
        text = {"symbol": f"${symbol}$", "value": f"${value}$",
                "blank": f"${symbol} = \\ldots\\ldots\\ldots$"}[write]
    if look.get("label_bold"):
        text = "$".join(rf"\boldsymbol{{{p}}}" if i % 2 and p.strip() else p for i, p in enumerate(re.split(r"(?<!\\)\$", text)))
    return Ready(text)


def label_font(font: str, look: Mapping[str, Any]) -> str:
    """A ``font=`` value with the size, weight and family that the look asks for."""
    size = look.get("label_size") or (look["size"] if look.get("size", 0) >= 4 else None)
    if size is not None:
        size = float(size)
        font = re.sub(r"\\(?:tiny|scriptsize|footnotesize|small|normalsize|large|Large|LARGE|huge|Huge)(?![A-Za-z])"
                      r"|\\fontsize\{[^{}]*\}\{[^{}]*\}\\selectfont", "", font)
        font = f"\\fontsize{{{size:g}}}{{{size * 1.2:.4g}}}\\selectfont" + font
    if look.get("label_bold") is not None:
        font = font.replace("\\bfseries", "") + ("\\bfseries" if look["label_bold"] else "")
    if look.get("label_italic"):
        font += "\\itshape"
    if look.get("label_font"):
        font = re.sub(r"\\(?:sf|rm|tt)family", "", font) + {"serif": "\\rmfamily", "sans": "\\sffamily",
                                                           "mono": "\\ttfamily"}[look["label_font"]]
    return font


def table_cell(text: str, *names: str, hide: bool = False, ground: bool = True) -> str:
    """The content of a table's cell with its look: a hidden one is left blank, at its size (``hide``: nothing at all).

    ``ground=False`` for a line of a text that is not in a table: it has no background.
    """
    active = _STYLING.get()
    if active is None:
        return text
    with part(*names):
        if text:
            active.record(_plain_cell(text))
        elif active.stack:                                        # an empty cell: only its ground can be seen
            active.elements.setdefault(active.stack[-1], Element(active.stack[-1], active.stack[:-1], drawn=False))
        look = active.look(active.names("text"))
    if not look:
        return text
    if not text and look.get("fill") not in (None, "none"):
        return f"\\cellcolor{{{look['fill']}}}"
    gone = look.get("show") is False or look.get("label") is False
    new = "" if gone else str(write_label(text, look))
    if not new:
        return "" if hide or not text else f"\\phantom{{{text}}}"
    color = look.get("label_color") or look.get("color")
    if color:
        new = f"\\textcolor{{{color}}}{{{_TEXTCOLOR.sub('', new) if new.startswith(chr(92) + 'textcolor') else new}}}"
    if look.get("label_size") or look.get("size", 0) >= 4 or look.get("label_font"):
        new = f"{{{label_font('', {k: v for k, v in look.items() if k != 'label_bold'})} {new}}}"
    if look.get("label_bold"):
        new = f"\\textbf{{{new}}}"
    if look.get("label_italic"):
        new = f"\\textit{{{new}}}"
    if ground and look.get("fill") and look["fill"] != "none":
        new = f"\\cellcolor{{{look['fill']}}}{new}"
    return new


def ruled(tabular: str) -> str:
    """A ``tabular`` whose lines (the element ``rules``) take their colour and width, or go."""
    active = _STYLING.get()
    if active is None:
        return tabular
    with part("rules"):
        active.record()
        look = active.look(active.names("lines"))
    if look.get("show") is False:
        head = tabular.index("\\begin{tabular}") + len("\\begin{tabular}")
        end = _group(tabular, head, "{", "}")
        return tabular[:head] + tabular[head:end].replace("|", "") + re.sub(
            r"\\(?:hline|toprule|midrule|bottomrule)(?![A-Za-z])\s?", "", tabular[end:])
    lines = ""
    if look.get("color"):
        lines += f"\\arrayrulecolor{{{look['color']}}}"
    if look.get("width"):
        width = float(look["width"])
        lines += "".join(f"\\setlength{{\\{name}}}{{{w:g}pt}}" for name, w in (
            ("arrayrulewidth", width), ("lightrulewidth", width), ("heavyrulewidth", 1.6 * width)))
    return lines + tabular


def swatch(picture: str, *names: str) -> str:
    """A small ``\\tikz`` sample written in a text (a legend), with the look of the element it stands for."""
    active = _STYLING.get()
    if active is None:
        return picture
    with part(*names):
        return "" if active.look(active.names()).get("show") is False else restyled(picture, active)


#: A colour written by the tool itself around the text of a cell.
_TEXTCOLOR = re.compile(r"\\textcolor\{[^{}]*\}")


def _plain_cell(text: str) -> str:
    return re.sub(r"\\(?:textcolor\{[^{}]*\}|textbf|textit|phantom)\{([^{}]*)\}", r"\1", text)


def current_group() -> Dict[str, Any]:
    """The look of the group that holds the text being written (its line of data or results)."""
    active = _STYLING.get()
    if active is None:
        return {}
    names = [n for n in active.stack if n in TEXTS]
    return active.look(("all", "text", *active.stack[:active.stack.index(names[-1]) + 1])) if names else {}


def ground_color(color: str, look: Mapping[str, Any]) -> str:
    """The colour that a tinted ground takes with a look, for the texts written over it."""
    if "fill" in look:
        return "white" if look["fill"] == "none" else look["fill"]
    return _tinted(look["color"], color) if "color" in look else color


# -- TikZ options --------------------------------------------------------------------------------------

_TIP_SIZE = re.compile(r"\b(length|width)\s*=\s*([\d.]+)(mm|pt|cm)")
_TINT = re.compile(r"^([a-z]+(?:![\d.]+![a-z]+)*)!([\d.]+)$")
_PLAIN = {"white", "none", "black"}


def _pairs(options: str) -> List[Tuple[str, Optional[str]]]:
    from .scene.options import split

    return split(options)


def _joined(pairs: Sequence[Tuple[str, Optional[str]]]) -> str:
    out = []
    for key, value in pairs:
        if value is None:
            out.append(key)
        else:
            out.append(f"{key}={{{value}}}" if re.search(r"[,=\[\]]", value) else f"{key}={value}")
    return ", ".join(out)


def _bare_color(key: str) -> bool:
    from .scene.options import is_color

    return is_color(key)


def _tinted(color: str, old: Optional[str]) -> str:
    """The new colour of an area filled with ``old``: as light as it was."""
    tint = _TINT.match(old or "")
    if tint and float(tint.group(2)) < 60:
        return f"{color}!{tint.group(2)}"
    return color


def shape_options(options: str, look: Mapping[str, Any], command: str = "draw", closed: bool = False) -> str:
    """The options of a line or an area with the look applied to them."""
    keys = [k for k in ("color", "fill", "width", "line", "opacity", "head", "heads") if k in look]
    if not keys:
        return options
    pairs = _pairs(options)
    if command == "fill" and any(key == "draw" and value != "none" for key, value in pairs):        # it has an outline too
        command = "filldraw"
    if any(key == "pattern" for key, _ in pairs):                 # a hatched area: its lines take the colour
        if look.get("fill"):
            pairs = [p for p in pairs if not p[0].startswith("pattern")] + [("fill", look["fill"])]
        elif "color" in look:
            pairs = [p for p in pairs if p[0] != "pattern color"] + [("pattern color", look["color"])]
        if "opacity" in look:
            pairs.append(("opacity", f"{look['opacity']:g}"))
        return _joined(pairs)
    ball = look.get("fill") or look.get("color")
    if ball and any(key == "ball color" for key, _ in pairs):     # a shaded ball
        pairs = [(key, ball if key == "ball color" else value) for key, value in pairs]
    if "color" in look and any(key == "double" and value not in (None, "white") for key, value in pairs):
        pairs = [(key, look["color"] if key == "double" else value) for key, value in pairs]
        look = {k: v for k, v in look.items() if k != "color"}
    stroke = fill = None
    for key, value in pairs:
        if value is None and _bare_color(key):
            stroke = fill = key
            if command == "draw":
                fill = None
        elif key == "color":
            stroke = value
            fill = value if command != "draw" else fill
        elif key == "draw":
            stroke = value
        elif key == "fill":
            fill = value
    if command == "fill" and fill is None:
        fill = "black"
    extra: List[Tuple[str, Optional[str]]] = []
    color = look.get("color")
    filled = fill is not None and fill not in ("white", "none")
    if color:
        if command in ("draw", "filldraw") and stroke not in ("white", "none") and not (
                "fill" not in look and filled and (stroke or "black") == "black" and fill != "black"):
            extra.append(("draw", color))
        if filled:
            extra.append(("fill", _tinted(color, fill)))
    if "fill" in look and (fill is not None or closed):
        extra = [p for p in extra if p[0] != "fill"] + [("fill", look["fill"])]
    if command == "fill" and color and look.get("fill"):          # inside and outline both asked for
        extra += [("draw", color), ("line width", f"{look.get('width', 0.6):g}pt")]
    if "width" in look and command != "fill":
        extra.append(("line width", f"{look['width']:g}pt"))
    if "line" in look and command != "fill":
        extra.append((LINES[look["line"]], None))
    if "opacity" in look:
        extra.append(("opacity", f"{look['opacity']:g}"))
    if "head" in look:
        k = float(look["head"])
        scaled = [(_TIP_SIZE.sub(lambda m: f"{m[1]}={float(m[2]) * k:.4g}{m[3]}", key), value) for key, value in pairs]
        if scaled == pairs and any(key in ("rc dim", "rc arrow") for key, _ in pairs):
            tip = f"{{Stealth[length={1.9 * k:.4g}mm,width={0.75 * k:.4g}mm]}}"
            extra.append(((tip if any(key == "rc dim" for key, _ in pairs) else "") + "-" + tip, None))
        pairs = scaled
    if "heads" in look and command != "fill":
        k = float(look.get("head", 1.0))
        tip = f"{{Stealth[length={2.2 * k:.4g}mm, width={1.6 * k:.4g}mm]}}"
        for key, _ in pairs:                                     # the tip the line has already, when it has one
            m = re.search(r"\{(?:Stealth|Latex|Circle)[^{}]*\}", key)
            tip = m.group(0) if m else tip
        extra.append((("" if look["heads"] in ("none", "end") else tip) + "-"
                      + ("" if look["heads"] in ("none", "start") else tip), None))
    if not extra and pairs == _pairs(options):
        return options
    return _joined([*pairs, *extra])


_LENGTH = re.compile(r"([\d.]+)\s*(cm|mm|pt|em|ex)")


def _sized(pairs: List[Tuple[str, Optional[str]]], look: Mapping[str, Any]) -> List[Tuple[str, Optional[str]]]:
    """A symbol made larger or smaller: ``size`` is a factor on the size of its node."""
    size = look.get("size", 1)
    if not 0 < size < 4 or size == 1:
        return pairs
    return [(key, _LENGTH.sub(lambda m: f"{float(m[1]) * size:.4g}{m[2]}", value))
            if value and key in ("minimum size", "minimum width", "minimum height") else (key, value) for key, value in pairs]


def node_options(options: str, look: Mapping[str, Any], default_font: str = "", placed: bool = False) -> str:
    """The options of a text with the look applied to them (``placed``: its position is already the one asked for)."""
    pairs = _sized(_pairs(options), look)
    extra: List[Tuple[str, Optional[str]]] = []
    color = look.get("label_color") or look.get("color")
    if color:
        pairs = [p for p in pairs if p[0] != "text"]
        extra.append(("text", color))
    if any(k in look for k in ("label_size", "label_bold", "label_italic", "label_font")) or look.get("size", 0) >= 4:
        font = next((v for k, v in pairs if k == "font"), None)
        pairs = [p for p in pairs if p[0] != "font"]
        extra.append(("font", label_font(font if font is not None else default_font, look)))
    if not placed:
        if "label_position" in look:
            anchor = POSITIONS[look["label_position"]]
            pairs = [p for p in pairs if p[0] != "anchor" and p[0] not in POSITIONS]
            extra.append(("anchor", anchor))
        if "label_angle" in look:
            pairs = [p for p in pairs if p[0] != "rotate"]
            extra.append(("rotate", f"{look['label_angle']:g}"))
        if "label_shift" in look:
            x, y = look["label_shift"]
            extra += [("xshift", f"{x:g}mm"), ("yshift", f"{y:g}mm")]
    if "opacity" in look:
        extra.append(("text opacity", f"{look['opacity']:g}"))
    if any(k == "draw" and v not in ("none",) for k, v in pairs) or any(k == "fill" for k, _ in pairs):
        framed = {k: look[k] for k in ("fill", "width", "line") if k in look}
        if "color" in look and any(k == "draw" for k, _ in pairs):
            framed["color"] = look["color"]
        shaped = shape_options(_joined(pairs), framed, "draw", True) if framed else ""
        if shaped:
            pairs = _pairs(shaped)
    return _joined([*pairs, *extra]) if extra else (_joined(pairs) if pairs != _pairs(options) else options)


def _boxed(options: str, look: Mapping[str, Any]) -> bool:
    """Whether a text loses its name only (``"label": false``) while the line around it stays."""
    return look.get("show") is not False and look.get("boxed") is not False and any(
        key == "draw" and value != "none" for key, value in _pairs(options))


def _without_ground(look: Dict[str, Any], options: str, active: "Styling") -> Dict[str, Any]:
    """The look of a text without the ``fill`` of the shape it names: only a name of texts colours the ground of a text."""
    if "fill" not in look:
        return look
    keys = {key for key, _ in _pairs(options)}
    if "fill" not in keys or "draw" in keys:
        return look
    own = [n for n in active.stack if n in TEXTS or n in _LISTS_OF_TEXTS or n.endswith(("_names", "_labels", "_name"))
           or n.startswith("label_")]
    if any("fill" in active.look((n,)) for n in own):
        return look
    return {k: v for k, v in look.items() if k != "fill"}


# -- TikZ commands ------------------------------------------------------------------------------------

_COMMAND = re.compile(r"\\(draw|filldraw|fill|shadedraw|shade|pattern|path|node|clip|coordinate)(?![A-Za-z])")
_NODE_STYLE = re.compile(r"([A-Za-z][\w ]*)/\.style=(?=\{)")
_INNER_NODE = re.compile(r"\bnode\b\s*(?=[\[({]|at\b)")


def _group(text: str, i: int, open_: str, close: str) -> int:
    """The index just past the group that opens at ``text[i]``."""
    depth, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch == "\\":
            i += 2
            continue
        if ch == open_:
            depth += 1
        elif ch == close:
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return n


def _end(text: str, i: int) -> int:
    from .scene.reader import TikzReadError, _statement_end

    try:
        return _statement_end(text, i)
    except TikzReadError:
        return len(text)


def _options_at(text: str, i: int) -> Tuple[int, int]:
    """Where the ``[...]`` that starts at or after ``i`` opens and ends (``i, i`` when there is none)."""
    j = i
    while j < len(text) and text[j].isspace():
        j += 1
    if j < len(text) and text[j] == "[":
        depth, k = 0, j
        while k < len(text):
            if text[k] == "\\":
                k += 2
                continue
            if text[k] == "{":
                k = _group(text, k, "{", "}")
                continue
            depth += {"[": 1, "]": -1}.get(text[k], 0)
            k += 1
            if depth == 0:
                return j, k
    return i, i


class Parts(List[str]):
    """The TikZ commands of a figure: each one takes the style of the part it is drawn in."""

    def __init__(self, items: Iterable[str] = ()) -> None:
        super().__init__()
        self.font = ""
        for item in items:
            self.append(item)

    def append(self, command: str) -> None:
        active = _STYLING.get()
        if active is None:
            super().append(command)
            return
        if "\\begin{tikzpicture}" in command and not self.font:
            m = re.search(r"(?<![\w.])font=((?:\\[A-Za-z]+)+)", command)
            self.font = m.group(1) if m else ""
        if "/.style=" in command:
            for m in _NODE_STYLE.finditer(command):
                body = command[m.end() + 1:_group(command, m.end(), "{", "}") - 1]
                kept = [(k, v) for k, v in _pairs(body) if k in ("draw", "fill", "line width")]
                if any(k != "line width" for k, _ in kept):
                    active.frames[m.group(1).strip()] = _joined(kept)
        out = restyled(command, active, self.font)
        if out:
            super().append(out)

    def extend(self, commands: Iterable[str]) -> None:
        if isinstance(commands, Parts):                                      # they took their looks already
            super().extend(commands)
            return
        for command in commands:
            self.append(command)

    def __iadd__(self, commands: Iterable[str]) -> "Parts":  # type: ignore[misc,override]
        self.extend(commands)
        return self

    def insert(self, index: int, command: str) -> None:  # type: ignore[override]
        end = len(self)
        self.append(command)
        if len(self) > end:
            super().insert(index, self.pop())

    def plain(self, command: str) -> None:
        """Add a command whose texts and lines have been styled already."""
        super().append(command)


def _kind(command: str) -> str:
    return {"draw": "lines", "node": "text", "path": ""}.get(command, "fills" if "fill" in command or command in (
        "shade", "pattern") else "")


def restyled(command: str, active: Styling, font: str = "") -> str:
    """A TikZ command (or several) with the look of the part being drawn; ``""`` when nothing is left of it."""
    if isinstance(command, Ink):
        with ink():
            return restyled(str(command), active, font)
    match = _COMMAND.search(command)
    if match is None:
        return command
    plain = not active.style.looks
    if plain:
        if match.group(1) not in ("clip", "coordinate"):
            _named(active, _kind(match.group(1)))
        return command
    out, i = [], 0
    while match is not None:
        out.append(command[i:match.start()])
        end = _end(command, match.end())
        out.append(_statement(match.group(1), command[match.start():end], match.end() - match.start(), active, font))
        i = end
        match = _COMMAND.search(command, i)
    out.append(command[i:])
    return "".join(out).strip("\n") if any(p.strip() for p in out) else ""


def _named(active: Styling, kind: str, text: str = "") -> None:
    if active.stack:
        active.record(text)


def _statement(name: str, text: str, i: int, active: Styling, font: str) -> str:
    if name in ("clip", "coordinate"):
        return text
    if name == "node":
        new = _node(text[i:], active, font)
        return "" if new is None else "\\node" + new
    kind = _kind(name)
    a, b = _options_at(text, i)
    options, rest = text[a + 1:b - 1] if b > a else "", text[b:]
    if name == "path":
        keys = {key for key, _ in _pairs(options)}
        kind = "lines" if "draw" in keys else "fills" if "fill" in keys else ""
    if kind:
        _named(active, kind)
    look = _marked(active.look(active.names(kind)), active)
    body = _inner_nodes(rest, active, font)
    if look.get("show") is False and kind:
        return "\\path" + body if _INNER_NODE.search(body) else ""
    if name == "fill" and look.get("fill") == "none":
        return ""
    if kind and look:
        closed = "cycle" in rest or "circle" in rest or "rectangle" in rest or "ellipse" in rest
        if closed and _is_container(options, look, name, active):
            if not _INNER_NODE.search(rest) and look["fill"] != "none":
                active.behind.append(f"\\fill[{_ground(look)}]{rest}")
            look = {k: v for k, v in look.items() if k != "fill"}
        under = ""
        if _hatched(options, look) and not _INNER_NODE.search(rest):
            under, look = f"\\fill[{_ground(look)}]{rest}\n", {k: v for k, v in look.items() if k != "fill"}
        new = shape_options(options, look, name, closed)
        if under or new != options:
            return f"{under}\\{name}[{new}]{body}"
    return text[:b] + body


def _hatched(options: str, look: Mapping[str, Any]) -> bool:
    """Whether a colour asked for goes under a hatching, which says what the area is made of."""
    return look.get("fill") not in (None, "none") and any(key == "pattern" for key, _ in _pairs(options))


def _is_container(options: str, look: Mapping[str, Any], command: str, active: Styling) -> bool:
    """Whether to fill an outline from below: it is empty, and drawn over what it holds."""
    return (command == "draw" and look.get("fill") is not None and bool(CONTAINERS.intersection(active.stack))
            and not any(key in ("fill", "pattern") for key, _ in _pairs(options)))


def _ground(look: Mapping[str, Any]) -> str:
    return look["fill"] + (f", opacity={look['opacity']:g}" if "opacity" in look else "")


def _inner_nodes(text: str, active: Styling, font: str) -> str:
    """The nodes written along a path, with their look."""
    out, i = [], 0
    for match in iter(lambda: _INNER_NODE.search(text, i), None):
        out.append(text[i:match.start()])
        end = match.end()
        a, b = _options_at(text, end)
        end = b if b > a else end
        brace = text.find("{", end)
        if brace < 0:
            out.append(text[match.start():])
            return "".join(out)
        stop = _group(text, brace, "{", "}")
        new = _node(text[match.end():stop], active, font)
        if new is not None:
            out.append("node" + new)
        i = stop
    out.append(text[i:])
    return "".join(out)


_NODE_NAME = re.compile(r"^\s*\(([^()]*)\)")


def _node(text: str, active: Styling, font: str) -> Optional[str]:
    """What follows ``\\node`` or ``node``: options, name, place and content; ``None`` when it is hidden."""
    a, b = _options_at(text, 0)
    options, rest = text[a + 1:b - 1] if b > a else "", text[b:]
    brace = rest.find("{")
    if brace < 0:
        return text
    close = _group(rest, brace, "{", "}")
    where, content, tail = rest[:brace], rest[brace + 1:close - 1], rest[close:]
    frame = next((active.frames[k] for k, _ in _pairs(options) if k in active.frames), "") if active.frames else ""
    if not content.strip():                       # a symbol: a logic gate, a dot
        _named(active, "lines")
        look = active.look(active.names("lines"))
        if not look:
            return text
        gone = [("opacity", "0")] if look.get("show") is False else []
        if not frame and " port" not in options and not _DRAWN & {k for k, _ in _pairs(options)}:
            return text                                                  # nothing to see: a place, an empty text
        if ("fill", None) in _pairs(frame):                              # a dot of the current colour
            color = look.get("fill") or look.get("color")
            return f"[{_joined([*_sized(_pairs(options), look), *([(color, None)] if color else []), *gone])}]{where}{{{content}}}{tail}"
        new = shape_options(f"{options}, {frame}" if frame else options, look, "draw", True)
        if " port" in options and "color" in look:                       # circuitikz draws its symbols in ``color``
            gone.append(("color", look["color"]))
        if " port" in options and "width" in look:                       # and twice as thick as the line width
            gone.append(("line width", f"{look['width'] / 2:g}pt"))
        return f"[{_joined([*_sized(_pairs(new), look), *gone])}]{where}{{{content}}}{tail}"
    with part(*text_names(content)):
        _named(active, "text", content)
        look = active.look(active.names("text"))
    if not look:
        return text
    if frame and any(k in look for k in ("color", "fill", "width", "line")):
        options = f"{options}, {frame}"
    look = _without_ground(look, options, active)
    if "\\begin{" in content:                     # a table or a small picture: moved or hidden as a whole
        new = "" if look.get("show") is False or look.get("label") is False else content
    else:
        new = write_label(content, look)
    if not new and content:
        if _boxed(options, look):                      # its name goes, its circle or its box stays
            return f"[{_joined([*_pairs(node_options(options, look, font)), ('text opacity', '0')])}]{where}{{{content}}}{tail}"
        if not _NODE_NAME.match(where):               # a hidden node with a name still gives its place to others
            return None
        return f"[{_joined([*_pairs(options), ('text opacity', '0'), ('draw', 'none'), ('fill', 'none')])}]{where}{{{content}}}{tail}"
    return f"[{node_options(options, look, font)}]{where}{{{new}}}{tail}"


# -- items of a scene -------------------------------------------------------------------------------------

def styled_item(item: Any) -> Any:
    """An item of a :class:`~rockcompass.scene.Scene` with the look of its part; ``None`` when it is hidden."""
    active = _STYLING.get()
    if active is None or getattr(item, "options", None) is None:
        return item
    if hasattr(item, "path") or hasattr(item, "points"):                     # a path or a link
        command = item.command
        if command == "clip":
            return item
        kind = _kind(command)
        if kind:
            active.record()
        if hasattr(item, "labels"):
            item.labels = [new for new in (_styled_label(label, active) for label in item.labels) if new]
        look = _marked(active.look(active.names(kind)), active) if kind else {}
        if not look:
            return item
        if look.get("show") is False:
            if getattr(item, "labels", None):
                item.command = "path"
                return item
            return None
        if command == "fill" and look.get("fill") == "none":
            return None
        closed = any(op[0] in ("close", "circle", "ellipse", "rect") for op in getattr(item.path, "ops", ())) \
            if hasattr(item, "path") else False
        if closed and _is_container(item.options, look, command, active):
            if look["fill"] != "none":
                active.behind.append(type(item)(item.path, _ground(look), "fill"))
            look = {k: v for k, v in look.items() if k != "fill"}
        if hasattr(item, "path") and _hatched(item.options, look):
            item.under = type(item)(item.path, _ground(look), "fill")
            look = {k: v for k, v in look.items() if k != "fill"}
        item.options = shape_options(item.options, look, command, closed)
        return item
    if hasattr(item, "content"):                                             # a text, a table or a small picture
        content = item.content
        if isinstance(content, str) and not content.strip() and " port" not in item.options and \
                not _DRAWN & {k for k, _ in _pairs(item.options)}:
            return item                                                      # only a place
        with part(*(text_names(content) if isinstance(content, str) else ())):
            active.record(content if isinstance(content, str) else "")
            look = active.look(active.names("text"))
        if not look:
            return item
        gone = look.get("show") is False or look.get("label") is False
        new = write_label(content, look) if isinstance(content, str) else ("" if gone else content)
        if isinstance(content, str) and "\\begin{" in content:
            new = "" if gone else content
        if not new and content:
            if _boxed(item.options, look):
                item.options = _joined([*_pairs(node_options(item.options, look)), ("text opacity", "0")])
                return item
            if item.name is None:
                return None
            item.options = _joined([*_pairs(item.options), ("text opacity", "0"), ("draw", "none"), ("fill", "none")])
            return item
        item.content = str(new) if isinstance(new, str) else new
        item.options = node_options(item.options, _without_ground(look, item.options, active))
        return item
    if active.stack:
        active.record()
    return None if active.look(active.names()).get("show") is False else item


def _styled_label(label: tuple, active: Styling) -> Optional[tuple]:
    """A text along a link: ``(position, content, options)``."""
    at, content, options = label
    if not isinstance(content, str):
        return label
    with part("weights", *text_names(content)):
        active.record(content)
        look = active.look(active.names("text"))
    if not look:
        return label
    new = write_label(content, look)
    return (at, str(new), node_options(options, _without_ground(look, options, active))) if new else None


# -- the names of a figure ----------------------------------------------------------------------------------

def unknown_names(style: Style, known: Iterable[str]) -> List[Tuple[str, List[str]]]:
    """The names of a style that no element of the figure has, each with the closest ones."""
    names = set(known)
    words = {w for n in names for w in _same_word(n)}
    out = []
    for key, written in style.asked.items():
        if key in names or key in words or _same_word(key) & names:
            continue
        lower = {n.lower(): n for n in names}
        close = difflib.get_close_matches(key.lower(), list(lower), n=3, cutoff=0.55)
        out.append((written, [lower[c] for c in close]))
    return out


def undrawn_names(style: Style, active: Styling) -> List[str]:
    """The names a style gives a look to, though the figure leaves them out."""
    out = []
    for key, written in style.asked.items():
        look = style.looks.get(key)
        if not look or "show" in look or look.get("label") is not None:
            continue
        same = [e for name, e in active.elements.items() if name == key or name in _same_word(key)]
        if same and not any(e.drawn for e in same) and not any(_same_word(key) & set(e.groups) for e in active.elements.values()):
            out.append(written)
    return out


def unknown_message(tool: str, bad: Sequence[Tuple[str, List[str]]], known: Iterable[str]) -> str:
    lines = [f"Unknown element(s) in the style of this '{tool}' figure:"]
    for name, close in bad:
        lines.append(f"- {name}" + (f": did you mean {' or '.join(repr(c) for c in close)}?" if close else ""))
    lines.append("Its elements and groups are: " + ", ".join(sorted(set(known), key=str.lower)) + ".")
    return "\n".join(lines)


def warn(message: str) -> None:
    warnings.warn(message, RockCompassWarning, stacklevel=4)


def add_style_schema(schema: Dict[str, Any]) -> None:
    """Add the ``style`` and ``theme`` that every tool accepts to the JSON Schema of a tool."""
    look = _looks().model_json_schema()
    look.pop("title", None)
    look["description"] = "How one element, or a group of them, looks."
    style = {
        "type": "object",
        "description": ("How the elements of the figure look, by name. A key is an element (a word such as 'screen' or "
                        "the symbol written on the figure, 'F', 'v_0') or a group ('text', 'lines', 'vectors', "
                        "'dimensions', 'all'); the most precise one wins. A value is an object, a colour, or false to "
                        "hide the element. The guide of the tool names its elements."),
        "additionalProperties": {"anyOf": [look, {"type": "string", "description": "Its colour."},
                                           {"type": "boolean", "description": "false hides it, true draws it."},
                                           {"type": "array", "items": {"type": "string"},
                                            "description": "For 'results' and 'data': which ones, in this order."}]},
    }
    properties = schema.setdefault("properties", {})
    own = properties.get(STYLE_KEY)
    if own is not None:
        style["description"] += " An object may also hold 'preset', the tool's own style."
        properties[STYLE_KEY] = {"anyOf": [own, style], "description": own.get("description", "")}
    else:
        properties[STYLE_KEY] = style
    if THEME_KEY not in properties:
        properties[THEME_KEY] = {"type": "string", "enum": list(THEMES),
                                 "description": "A ready-made style: 'mono' (black), 'mute' (no text), 'symbols' (no "
                                                "values), 'blanks' (dotted lines to fill in)."}
