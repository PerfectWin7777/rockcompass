"""The base class every figure tool derives from."""

import difflib
import json
import re
from pathlib import Path
from typing import TYPE_CHECKING, Any, ClassVar, Dict, List, Literal, Mapping, Optional, Set, Tuple, Type, Union

from pydantic import AfterValidator, BaseModel, ConfigDict, Field, ValidationError, model_validator

from ..errors import SpecError
from ..render.colors import clean_color
from ..render.options import clean_anchor

if TYPE_CHECKING:  # pragma: no cover
    from ..scene import Scene

try:  # Python 3.9+
    from typing import Annotated
except ImportError:  # pragma: no cover
    from typing_extensions import Annotated

# A colour field: any xcolor expression, a common colour name or a hex code,
# turned into an expression that LaTeX accepts (see ``render.colors``).
Color = Annotated[str, AfterValidator(clean_color)]

# A side or anchor (``above``, ``north east``...), checked before it reaches a TikZ option.
Anchor = Annotated[str, AfterValidator(clean_anchor)]


# British spellings, read as the field names use them.
_SPELLINGS = (("colour", "color"), ("centre", "center"), ("grey", "gray"))
# Words that mean the same thing in a field name. A key is read as its
# synonym only when the model has the synonym and not the key itself.
_SYNONYMS = (
    {"label", "text"},
    {"coords", "coordinates", "coord", "coordinate"},
    {"pos", "position"},
    {"title", "caption"},
)


def _squash(name: str) -> str:
    """``xLabel``, ``x-label``, ``X Label`` and ``x_label`` all give ``xlabel``."""
    text = name.lower()
    for british, american in _SPELLINGS:
        text = text.replace(british, american)
    return re.sub(r"[^a-z0-9]", "", text)


def _forms(squashed: str) -> Set[str]:
    """A name, its plural and its singular."""
    forms = {squashed, squashed + "s", squashed + "es"}
    if squashed.endswith("ies"):
        forms.add(squashed[:-3] + "y")
    elif squashed.endswith("es"):
        forms.update({squashed[:-2], squashed[:-1]})
    elif squashed.endswith("s"):
        forms.add(squashed[:-1])
    if squashed.endswith("y"):
        forms.add(squashed[:-1] + "ies")
    for group in _SYNONYMS:
        if squashed in group:
            forms |= group
    return forms


class Spec(BaseModel):
    """Base class of tool specifications.

    Field names are read with some tolerance, since specifications are often
    written by hand or by a language model: ``xValues``, ``x-values`` and
    ``X Values`` are read as ``x_values``, ``label`` as ``labels`` (or the
    other way round), ``colour`` as ``color`` and a few synonyms such as
    ``text``/``label`` are understood. A key is renamed only when exactly one
    field of the model matches it and that field is not given too, so nothing
    is ever guessed between two fields. Any other unknown field is rejected: a
    typo is reported, with the closest field name, instead of being ignored.
    The specification, its schema and its output always use the canonical
    names.
    """

    model_config = ConfigDict(extra="forbid")

    @model_validator(mode="wrap")
    @classmethod
    def _tolerant_names(cls, data: Any, handler: Any) -> Any:
        if isinstance(data, Mapping):
            data = _rename_keys(cls, data)
        return handler(data)


class FigureSpec(Spec):
    """The specification of a figure whose words and numbers follow a language (see :mod:`rockcompass.words`)."""

    language: Literal["en", "fr"] = Field("en", description="Language of the words written by the tool.")
    decimal_sign: Optional[Literal[".", ","]] = Field(
        None, description="Decimal sign; a comma in French and a point in English when omitted.")

    @model_validator(mode="before")
    @classmethod
    def _from_config(cls, data: Any) -> Any:
        """``language``, ``decimal_sign``, ``statement`` and ``title`` are understood in ``config`` too."""
        config = data.get("config") if isinstance(data, dict) else None
        if not isinstance(config, dict):
            return data
        own = getattr(cls.model_fields["config"].annotation, "model_fields", {})
        moved = {k: config[k] for k in ("language", "decimal_sign", "statement", "title")
                 if k in config and k in cls.model_fields and k not in own}
        if not moved:
            return data
        return {**moved, **data, "config": {k: v for k, v in config.items() if k not in moved}}

    @property
    def sign(self) -> str:
        """The decimal sign of the figure."""
        return self.decimal_sign or ("," if self.language == "fr" else ".")


def _accepted_names(model: Type[BaseModel]) -> Dict[str, str]:
    """The squashed form of every key the model accepts, and that key."""
    names: Dict[str, str] = {}
    for name, info in model.model_fields.items():
        key = info.alias or name
        names.setdefault(_squash(key.rstrip("_")), key)
    return names


def _rename_keys(model: Type[BaseModel], data: Mapping) -> Dict[str, Any]:
    accepted = _accepted_names(model)
    keys = set(accepted.values())
    out: Dict[str, Any] = {}
    unknown = []
    for key, value in data.items():
        if not isinstance(key, str) or key in keys:
            out[key] = value
        else:
            unknown.append((key, value))
    for key, value in unknown:
        squashed = _squash(key)
        exact = accepted.get(squashed)
        matches = {exact} if exact else {accepted[f] for f in _forms(squashed) if f in accepted}
        if len(matches) == 1:
            target = matches.pop()
            if target not in out and target not in data:
                out[target] = value
                continue
        out[key] = value  # left as it is: reported as an unknown field
    return out


def format_validation_error(tool: str, error: ValidationError, known_fields: Optional[Set[str]] = None) -> str:
    """Turn a pydantic error into a short list that names every problem."""
    lines = [f"Invalid specification for the '{tool}' tool ({error.error_count()} problem(s)):"]
    for item in error.errors():
        location = ".".join(str(part) for part in item.get("loc", ())) or "(root)"
        message = item.get("msg", "invalid value")
        if message.startswith("Value error, "):
            message = message[len("Value error, "):]
        if item.get("type") == "extra_forbidden" and known_fields:
            loc = item.get("loc", ())
            name = str(loc[-1]) if loc else ""
            close = difflib.get_close_matches(name, sorted(known_fields - {name}), n=1, cutoff=0.6)
            if name in known_fields:
                message = "this field belongs to another part of the specification, not here"
            elif close:
                message = f"unknown field; did you mean '{close[0]}'?"
            else:
                message = "unknown field"
        lines.append(f"- {location}: {message}")
    return "\n".join(lines)


def field_names(model: Type[BaseModel]) -> Set[str]:
    """Every field name of a model and of the models nested in it."""
    names: Set[str] = set()
    seen: Set[Any] = set()

    def walk(m: Any) -> None:
        if m in seen:
            return
        seen.add(m)
        for name, info in m.model_fields.items():
            names.add(name)
            for inner in _models_in(info.annotation):
                walk(inner)

    walk(model)
    return names


def _models_in(annotation: Any) -> List[Any]:
    found = []
    if isinstance(annotation, type) and issubclass(annotation, BaseModel):
        found.append(annotation)
    for arg in getattr(annotation, "__args__", ()) or ():
        found.extend(_models_in(arg))
    origin = getattr(annotation, "__origin__", None)
    if origin is not None and getattr(annotation, "__metadata__", None) is not None:
        found.extend(_models_in(origin))
    return found


class BaseTool:
    """A figure tool: a validated specification in, a LaTeX figure body out.

    Subclasses set :attr:`name`, :attr:`spec_model` and :attr:`summary`, and
    implement :meth:`to_tikz`. They may override :meth:`facts` to return
    values computed from the specification.
    """

    #: Canonical name, used by :func:`rockcompass.draw`.
    name: ClassVar[str] = ""
    #: Other accepted names.
    aliases: ClassVar[Tuple[str, ...]] = ()
    #: One-line description shown by ``rockcompass list``.
    summary: ClassVar[str] = ""
    #: The pydantic model that validates a specification.
    spec_model: ClassVar[Type[Spec]]
    #: Subject area, used to group tools in listings.
    domain: ClassVar[str] = "general"

    # -- print layout (see rockcompass.layout) ---------------------------
    #: How a print width is met: ``"scale"`` (the picture's coordinates are
    #: scaled, text and lines keep their size), ``"width"`` (the tool lays
    #: itself out at the width held by :attr:`layout_width_field`),
    #: ``"drafting"`` (the largest standard drawing scale that fits) or
    #: ``"text"`` (the width is that of the text: only the font size applies).
    layout_strategy: ClassVar[str] = "scale"
    #: For ``"width"``: the specification field holding the width in cm (or
    #: several, made smaller or larger together; dotted for a nested field).
    layout_width_field: ClassVar[Union[str, Tuple[str, ...], None]] = None
    #: For ``"width"``: a height field scaled with the width (keeps the proportions).
    layout_height_field: ClassVar[Optional[str]] = None
    #: For ``"width"``: fields set while fitting (a scale that would override the width).
    layout_resets: ClassVar[Dict[str, Any]] = {}
    #: Smallest picture scale: symbols drawn in picture units (resistors,
    #: gates, bonds) never get smaller than this share of their size.
    layout_min_scale: ClassVar[float] = 0.25
    #: A drawing tool that can put its views under each other when a print
    #: width is too narrow for them side by side (see ``stacked_views``).
    layout_stacks: ClassVar[bool] = False

    # -- specification -------------------------------------------------

    # -- specification -------------------------------------------------
    def validate(self, spec: Union[Mapping[str, Any], str, BaseModel]) -> Spec:
        """Validate a specification given as a dict, a JSON string or a model.

        Raises:
            SpecError: the specification does not match the schema.
        """
        if isinstance(spec, self.spec_model):
            return spec
        if isinstance(spec, BaseModel):
            spec = spec.model_dump()
        try:
            if isinstance(spec, (str, bytes)):
                return self.spec_model.model_validate_json(spec)
            return self.spec_model.model_validate(spec)
        except ValidationError as exc:
            raise SpecError(format_validation_error(self.name, exc, field_names(self.spec_model))) from None

    def json_schema(self) -> Dict[str, Any]:
        """The JSON Schema of the specification, with the optional ``"layout"`` object every tool accepts."""
        from ..layout import LAYOUT_KEY, Layout
        from ..style import add_style_schema

        schema = self.spec_model.model_json_schema()
        layout = Layout.model_json_schema()
        layout["description"] = ("Optional print layout, shared by every tool: width of the exported file and "
                                 "size of the normal text. Only the geometry follows the width.")
        for name in ("print_width", "font_size"):
            layout["properties"][name] = {
                "anyOf": [{"type": "number"}, {"type": "string"}, {"type": "null"}],
                "default": None,
                "description": layout["properties"][name]["description"],
                "title": layout["properties"][name].get("title", name),
            }
        properties = schema.setdefault("properties", {})
        properties[LAYOUT_KEY] = layout
        add_style_schema(schema)
        return schema

    # -- output ----------------------------------------------------------
    def to_tikz(self, spec: Any) -> str:
        """Return the LaTeX body of the figure for a validated specification.

        A tool that implements :meth:`to_scene` gets this for free: the scene
        is written as TikZ. A tool may still write its own LaTeX (a sign table
        keeps tkz-tab, for instance); its scene then only serves Typst.
        """
        if self.has_scene():
            return self.to_scene(spec).tikz()
        raise NotImplementedError

    #: The tool writes its LaTeX itself and Typst reads that TikZ back
    #: (:func:`rockcompass.scene.reader.from_tikz`) instead of a scene of its own.
    reads_tikz: ClassVar[bool] = False

    def to_scene(self, spec: Any) -> "Scene":
        """Return the figure as a :class:`~rockcompass.scene.Scene`.

        Tools that implement it can be drawn by both engines, LaTeX and Typst.
        A tool with ``reads_tikz`` gets the scene read from its own TikZ; the
        reader raises :class:`~rockcompass.scene.reader.TikzReadError` on
        TikZ it does not know.
        """
        if self.reads_tikz:
            from ..scene.reader import from_tikz

            return from_tikz(self.to_tikz(spec))
        raise NotImplementedError

    @classmethod
    def own_tikz(cls) -> bool:
        """Whether the tool writes its LaTeX itself instead of from its scene."""
        return cls.to_tikz is not BaseTool.to_tikz

    @classmethod
    def has_scene(cls) -> bool:
        """Whether the tool describes its figures as scenes (and so supports Typst)."""
        return cls.reads_tikz or cls.to_scene is not BaseTool.to_scene

    def facts(self, spec: Any) -> Dict[str, Any]:
        """Values computed from the specification (none by default)."""
        return {}

    # -- documentation -------------------------------------------------
    @classmethod
    def folder(cls) -> Path:
        """The folder holding the tool's guide and examples."""
        import inspect

        return Path(inspect.getfile(cls)).parent

    def guide(self) -> str:
        """The tool's guide, written for people and for language models."""
        path = self.folder() / "guide.md"
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def examples(self) -> Dict[str, Dict[str, Any]]:
        """The tool's example specifications, by name."""
        folder = self.folder() / "examples"
        if not folder.is_dir():
            return {}
        return {
            path.stem: json.loads(path.read_text(encoding="utf-8"))
            for path in sorted(folder.glob("*.json"))
        }

    def example_names(self) -> List[str]:
        return list(self.examples())

    def __repr__(self) -> str:
        return f"<{type(self).__name__} name={self.name!r}>"
