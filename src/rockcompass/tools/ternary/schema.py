"""Specification of the ``ternary`` tool (triangular diagrams and classification triangles).

A ternary diagram plots compositions of three components that sum to 100 %.
Templates draw the classical classification diagrams and name the field of
every point:

- ``qapf_plutonic`` and ``qapf_volcanic``: the QAPF double triangle of
  Streckeisen for igneous rocks (points give Q, A, P and F);
- ``folk_sandstone``: Folk's Q-F-R classification of sandstones;
- ``shepard``: Shepard's sand-silt-clay classification of sediments;
- ``usda_soil``: the USDA soil texture triangle;
- ``custom``: any three components, with optional fields of your own.
"""

from typing import Any, Dict, List, Literal, Optional, Union

from pydantic import Field, field_validator, model_validator

from .._base import FigureSpec, Spec
from ..stereonet.schema import COLORS, parse_color
from .templates import TEMPLATE_ALIASES, TEMPLATES

MAX_POINTS = 300
MARKERS = ("dot", "circle", "square", "triangle", "diamond", "cross", "star")
TEMPLATE_NAMES = ("custom",) + tuple(TEMPLATES)


class TernaryPoint(Spec):
    """A composition. ``values`` are in the order of the components; they are normalised to 100 %."""

    values: List[float] = Field(..., min_length=3, max_length=4,
                                description="Three values (top, left, right components), or four (Q, A, P, F) "
                                            "for the QAPF templates. Any positive amounts; they are normalised.")
    label: Optional[str] = Field(None, max_length=30)
    color: Optional[str] = Field(None, description=f"One of {', '.join(COLORS)}.")
    marker: Optional[Literal["dot", "circle", "square", "triangle", "diamond", "cross", "star"]] = None
    position: Literal["above right", "above left", "below right", "below left", "above", "below", "left",
                      "right"] = Field("above right", description="Where the label goes around the point (default: "
                                                                 "the first place that is free, from above right).")

    @field_validator("color", mode="before")
    @classmethod
    def _color(cls, value):
        return parse_color(value)

    @field_validator("values")
    @classmethod
    def _values(cls, value):
        if any(v < 0 for v in value):
            raise ValueError("composition values cannot be negative")
        if sum(value) <= 0:
            raise ValueError("a composition needs at least one positive value")
        return value


class TernaryField(Spec):
    """A field of a custom diagram: a name and its polygon, as compositions (top, left, right)."""

    name: str = Field(..., min_length=1, max_length=40)
    vertices: List[List[float]] = Field(..., min_length=3, max_length=40)

    @field_validator("vertices")
    @classmethod
    def _vertices(cls, value):
        out = []
        for v in value:
            if len(v) != 3 or any(c < 0 for c in v) or sum(v) <= 0:
                raise ValueError("each vertex is three non-negative values (top, left, right)")
            t = float(sum(v))
            out.append([c / t for c in v])
        return out


class TernaryLine(Spec):
    """A straight line between two compositions (a tie-line, a mixing line, a trend)."""

    start: List[float] = Field(..., min_length=3, max_length=4, alias="from")
    end: List[float] = Field(..., min_length=3, max_length=4, alias="to")
    label: Optional[str] = Field(None, max_length=30)
    color: str = Field("black")
    style: Literal["solid", "dashed", "dotted", "arrow"] = "solid"

    model_config = {"extra": "forbid", "populate_by_name": True}

    @field_validator("color", mode="before")
    @classmethod
    def _color(cls, value):
        return parse_color(value)


class TernaryShow(Spec):
    """Parts of the figure that can be hidden or forced."""

    fields: bool = Field(True, description="Boundaries of the classification fields.")
    field_labels: Literal["auto", "names", "numbers", "none"] = Field(
        "auto", description="Write the name or the number of each field ('auto': numbers on QAPF, names elsewhere).")
    fill: bool = Field(True, description="Light colours in the fields.")
    grid: Optional[bool] = Field(None, description="Grid lines every 10 % (default: on for usda_soil and custom).")
    ticks: Optional[bool] = Field(None, description="Percentages along the edges (default: on for usda_soil and "
                                                    "custom).")
    key: Optional[bool] = Field(None, description="The list of field numbers and names (default: on with numbers).")
    table: bool = Field(True, description="The table of points with their compositions and fields.")
    point_labels: bool = Field(True, description="The label of each point beside it.")


class TernarySpec(FigureSpec):
    """A ternary diagram."""

    title: Optional[str] = Field(None, max_length=80)
    template: Literal["custom", "qapf_plutonic", "qapf_volcanic", "folk_sandstone", "shepard", "usda_soil"] = Field(
        "custom", description="The classification diagram to draw.")
    apices: Optional[List[str]] = Field(None, min_length=3, max_length=4,
                                        description="Labels of the apices (top, left, right), e.g. "
                                                    "['SiO2', 'MgO', 'FeO']; required for 'custom'.")
    points: List[TernaryPoint] = Field(default_factory=list, max_length=MAX_POINTS)
    fields: Optional[List[TernaryField]] = Field(None, max_length=30,
                                                 description="Fields of a custom diagram.")
    lines: List[TernaryLine] = Field(default_factory=list, max_length=20)
    connect: bool = Field(False, description="Join the points in their order with arrows (an evolution trend).")
    color: str = Field("red", description="Default colour of the points.")
    marker: Literal["dot", "circle", "square", "triangle", "diamond", "cross", "star"] = "dot"
    statement: bool = Field(False, description="An exercise: the diagram and the table of compositions, with the "
                                               "points not plotted and blanks for their names.")
    side: Optional[float] = Field(None, ge=5.0, le=14.0, description="Length of a side of the triangle in cm.")
    show: TernaryShow = Field(default_factory=TernaryShow)

    @model_validator(mode="before")
    @classmethod
    def _prepare(cls, data):
        if not isinstance(data, dict):
            return data
        data = dict(data)
        for alias in ("diagram", "classification", "type", "kind"):
            if alias in data and "template" not in data:
                data["template"] = data.pop(alias)
        if isinstance(data.get("template"), str):
            key = data["template"].strip().lower().replace("-", "_").replace(" ", "_")
            data["template"] = TEMPLATE_ALIASES.get(key, key)
        for alias in ("samples", "data", "compositions", "analyses"):
            if alias in data and "points" not in data:
                data["points"] = data.pop(alias)
        for alias in ("vertices", "corners", "components", "labels"):
            if alias in data and "apices" not in data:
                data["apices"] = data.pop(alias)
        for alias in ("tie_lines", "tielines", "paths"):
            if alias in data and "lines" not in data:
                data["lines"] = data.pop(alias)
        tpl_name = data.get("template", "custom")
        keys, aliases = _keys_for(tpl_name, data.get("apices"))
        if isinstance(data.get("points"), list):
            data["points"] = [_point(p, keys, aliases) for p in data["points"]]
        if isinstance(data.get("lines"), list):
            lines = []
            for ln in data["lines"]:
                if isinstance(ln, dict):
                    ln = dict(ln)
                    for k in ("from", "start", "to", "end"):
                        if k in ln:
                            ln[k] = _values(ln[k], keys, aliases)
                lines.append(ln)
            data["lines"] = lines
        return data

    @field_validator("color", mode="before")
    @classmethod
    def _color(cls, value):
        return parse_color(value)

    @model_validator(mode="after")
    def _check(self):
        double = self.template in ("qapf_plutonic", "qapf_volcanic")
        n = 4 if double else 3
        if self.template == "custom":
            if not self.apices or len(self.apices) != 3:
                raise ValueError("a custom ternary diagram needs three apices, e.g. ['SiO2', 'MgO', 'FeO']")
        else:
            if self.fields:
                raise ValueError("fields are only for template 'custom'; the template draws its own")
            if self.apices is not None and len(self.apices) != n:
                raise ValueError(f"template '{self.template}' has {n} apices")
        for i, p in enumerate(self.points):
            if len(p.values) != n:
                raise ValueError(f"point {p.label or i + 1}: {n} values expected for template '{self.template}'")
            if double and p.values[0] > 0 and p.values[3] > 0:
                raise ValueError(f"point {p.label or i + 1}: quartz and feldspathoids cannot both be present "
                                 "(Q and F > 0)")
        for i, ln in enumerate(self.lines):
            for v in (ln.start, ln.end):
                if len(v) != n:
                    raise ValueError(f"line {i + 1}: {n} values expected for each end")
                if any(c < 0 for c in v) or sum(v) <= 0:
                    raise ValueError(f"line {i + 1}: an end is not a composition")
                if double and v[0] > 0 and v[3] > 0:
                    raise ValueError(f"line {i + 1}: Q and F cannot both be present")
        labels = [p.label for p in self.points if p.label]
        dup = sorted({x for x in labels if labels.count(x) > 1})
        if dup:
            raise ValueError(f"duplicate point labels: {', '.join(dup)}")
        if self.statement and not self.points:
            raise ValueError("a statement needs points to classify")
        return self


def _keys_for(template: Any, apices: Any):
    if template in TEMPLATES:
        tpl = TEMPLATES[template]
        keys = list(tpl.keys)
        aliases = dict(tpl.aliases)
    else:
        keys = [str(a) for a in apices] if isinstance(apices, list) else []
        aliases = {}
    for k in keys:
        aliases.setdefault(k.lower(), k)
    return keys, aliases


def _values(value: Any, keys: List[str], aliases: Dict[str, str]) -> Any:
    if isinstance(value, str):
        parts = [p for p in value.replace(",", "/").replace(";", "/").split("/") if p.strip()]
        try:
            return [float(p) for p in parts]
        except ValueError:
            raise ValueError(f"'{value}' is not a composition such as '30/40/30'") from None
    if isinstance(value, dict) and keys:
        found: Dict[str, float] = {}
        for k, v in value.items():
            key = aliases.get(str(k).strip().lower())
            if key is None:
                raise ValueError(f"unknown component '{k}' (use {', '.join(keys)})")
            found[key] = v
        return [found.get(k, 0.0) for k in keys]
    return value


def _point(p: Any, keys: List[str], aliases: Dict[str, str]) -> Any:
    if isinstance(p, (list, tuple, str)):
        return {"values": _values(p, keys, aliases)}
    if isinstance(p, dict):
        p = dict(p)
        if "name" in p and "label" not in p:
            p["label"] = p.pop("name")
        for alias in ("label_position", "anchor", "pos"):
            if alias in p and "position" not in p:
                p["position"] = p.pop(alias)
        if isinstance(p.get("position"), str):
            p["position"] = p["position"].strip().lower().replace("_", " ").replace("-", " ")
        if "values" not in p:
            for alias in ("composition", "mode", "modes", "value"):
                if alias in p:
                    p["values"] = p.pop(alias)
                    break
        if "values" in p:
            p["values"] = _values(p["values"], keys, aliases)
        else:
            comps = {k: p.pop(k) for k in list(p) if str(k).strip().lower() in aliases}
            if comps:
                p["values"] = _values(comps, keys, aliases)
        return p
    return p
