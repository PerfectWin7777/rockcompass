"""Specification of the ``plot`` tool (graphs of functions)."""

from typing import Annotated, Any, List, Literal, Optional, Tuple, Union

from pydantic import Field, field_validator, model_validator


from .._base import Anchor, Color, FigureSpec, Spec


def parse(text: str):
    """Parse an expression (the parser, and sympy, are loaded on first use)."""
    from .expression import parse as _parse

    return _parse(text)

LineStyle = Literal["solid", "dashed", "dotted", "dashdotted"]
Hatch = Literal["north east lines", "north west lines", "crosshatch", "grid", "dots"]
Thickness = Literal["thin", "semithick", "thick", "very thick"]
Mark = Literal["*", "o", "x", "+", "square*", "diamond*", "triangle*"]


class Style(Spec):
    """How a curve, line, area or point looks."""

    color: Color = Field("blue", description="Any xcolor name or mix, e.g. 'red', 'blue!60!black'.")
    thickness: Thickness = "thick"
    line: LineStyle = Field("solid", description="Line pattern.")
    fill: Optional[Color] = Field(None, description="Fill colour of an area.")
    opacity: Optional[float] = Field(None, ge=0, le=1, description="Fill opacity, 0 to 1.")
    hatch: Optional[Hatch] = Field(None, description="Hatching pattern of an area.")
    mark: Optional[Mark] = Field(None, description="Marker of a point.")


def _style(**values) -> Style:
    return Style(**values)


class InlineLabel(Spec):
    """A label written along a curve, an asymptote or a tangent."""

    text: str = Field(..., description="LaTeX math without dollars, e.g. '\\mathcal{C}_f' or 'y = 3'.")
    pos: float = Field(0.85, ge=0, le=1, description="Where along the visible part of the line: 0 is the start, 1 the end.")
    anchor: Anchor = Field("above", description="Side of the line: 'above', 'below', 'above left', 'right'...")
    color: Optional[Color] = Field(None, description="Text colour; defaults to the line colour.")
    rotate: Optional[float] = Field(None, description="Rotation of the text in degrees.")


def _check_expression(value: str) -> str:
    parse(value)
    return value


def _check_interval(value: Tuple[float, float]) -> Tuple[float, float]:
    if not value[0] < value[1]:
        raise ValueError(f"the interval [{value[0]:g}, {value[1]:g}] must go from a smaller to a larger number")
    return value


class FunctionElement(Spec):
    """The graph of a function of x."""

    type: Literal["function"] = "function"
    expression: str = Field(..., description="Expression of x, e.g. 'x^2 - 3x + 1', 'ln(x)/x', 'e^(-x)'.")
    domain: Optional[Tuple[float, float]] = Field(None, description="Interval drawn; defaults to the whole x range.")
    style: Style = Field(default_factory=Style)
    legend: Optional[str] = Field(None, description="Legend entry, shown when the legend is on.")
    label: Optional[InlineLabel] = None
    samples: int = Field(200, ge=10, le=2000, description="Number of points computed.")

    _expression = field_validator("expression")(classmethod(lambda cls, v: _check_expression(v)))
    _domain = field_validator("domain")(classmethod(lambda cls, v: v if v is None else _check_interval(v)))


class AsymptoteElement(Spec):
    """A vertical, horizontal or oblique asymptote."""

    type: Literal["asymptote"] = "asymptote"
    orientation: Literal["vertical", "horizontal", "oblique"]
    position: Optional[float] = Field(None, description="x of a vertical asymptote, y of a horizontal one.")
    expression: Optional[str] = Field(None, description="Equation y = ... of an oblique asymptote, e.g. '2x + 1'.")
    style: Style = Field(default_factory=lambda: _style(color="red", line="dashed", thickness="semithick"))
    legend: Optional[str] = None
    label: Optional[InlineLabel] = None

    @model_validator(mode="after")
    def _fields_match_orientation(self) -> "AsymptoteElement":
        if self.orientation == "oblique":
            if self.expression is None:
                raise ValueError("an oblique asymptote needs 'expression' (its equation y = ...)")
            if self.position is not None:
                raise ValueError("an oblique asymptote takes 'expression', not 'position'")
            _check_expression(self.expression)
        else:
            if self.position is None:
                raise ValueError(f"a {self.orientation} asymptote needs 'position'")
            if self.expression is not None:
                raise ValueError(f"a {self.orientation} asymptote takes 'position', not 'expression'")
        return self


class TangentElement(Spec):
    """The tangent to a curve at a point; its equation is computed."""

    type: Literal["tangent"] = "tangent"
    expression: str = Field(..., description="Expression of the function, e.g. 'x^2'.")
    at_x: float = Field(..., description="Abscissa of the point of tangency.")
    domain: Optional[Tuple[float, float]] = Field(None, description="Interval drawn; defaults to the x range.")
    style: Style = Field(default_factory=lambda: _style(color="teal", line="dashed", thickness="semithick"))
    legend: Optional[str] = None
    label: Optional[InlineLabel] = None
    mark_point: bool = Field(True, description="Draw the point of tangency.")

    _expression = field_validator("expression")(classmethod(lambda cls, v: _check_expression(v)))

    @model_validator(mode="after")
    def _differentiable_at_point(self) -> "TangentElement":
        import math

        import sympy

        from .expression import X

        expr = parse(self.expression)
        try:
            value = complex(expr.subs(X, self.at_x).evalf())
            slope = complex(sympy.diff(expr, X).subs(X, self.at_x).evalf())
        except (TypeError, ValueError):
            value = slope = complex("nan")
        smooth = True
        if all(math.isfinite(n.real) and abs(n.imag) < 1e-12 for n in (value, slope)):
            derivative = sympy.lambdify(X, sympy.diff(expr, X), modules=["math"])
            for side in (-1, 1):
                try:
                    near = float(derivative(self.at_x + side * 1e-7))
                except (ValueError, ZeroDivisionError, OverflowError, TypeError):
                    smooth = False
                    break
                if abs(near - slope.real) > 1e-3 * max(1.0, abs(slope.real)):
                    smooth = False
        for number in (value, slope, complex(0 if smooth else "nan")):
            if not (math.isfinite(number.real) and abs(number.imag) < 1e-12):
                raise ValueError(
                    f"'{self.expression}' has no tangent at x = {self.at_x:g} (not defined or not differentiable there)"
                )
        return self


class AreaElement(Spec):
    """The area between a curve and the x axis (or a second curve) over [a, b]."""

    type: Literal["area"] = "area"
    expression: str = Field(..., description="Upper curve, e.g. 'x^2'.")
    domain: Tuple[float, float] = Field(..., description="Interval [a, b].")
    lower_expression: Optional[str] = Field(None, description="Lower curve; defaults to the x axis (y = 0).")
    style: Style = Field(default_factory=lambda: _style(color="blue", fill="blue", opacity=0.2, thickness="thin"))
    legend: Optional[str] = None
    label: Optional[str] = Field(None, description="Text placed in the middle of the area, e.g. '\\mathcal{A}'.")
    samples: int = Field(100, ge=10, le=2000)

    _label = field_validator("label", mode="before")(classmethod(lambda cls, v: v.get("text") if isinstance(v, dict) else v))
    _expression = field_validator("expression")(classmethod(lambda cls, v: _check_expression(v)))
    _lower = field_validator("lower_expression")(classmethod(lambda cls, v: v if v is None else _check_expression(v)))
    _domain = field_validator("domain")(classmethod(lambda cls, v: _check_interval(v)))


class PointsElement(Spec):
    """Marked points, with optional labels."""

    type: Literal["points"] = "points"
    coordinates: List[Tuple[float, float]] = Field(..., min_length=1)
    labels: Optional[List[str]] = Field(None, description="One label per point, LaTeX math without dollars.")
    label_anchor: Anchor = Field("north east", description="Where labels sit relative to their point.")
    projections: bool = Field(False, description="Draw dotted lines from each point to both axes.")
    style: Style = Field(default_factory=lambda: _style(color="black", mark="*"))

    @field_validator("coordinates", mode="before")
    @classmethod
    def _values(cls, value: Any) -> Any:
        """A coordinate may be an expression: ``"e^(-2)"``, ``"sqrt(2)"``."""
        def number(v: Any) -> Any:
            if not isinstance(v, str):
                return v
            try:
                return float(v.replace(",", "."))
            except ValueError:
                found = parse(v)
                if found.free_symbols:
                    raise ValueError(f"the coordinate '{v}' is not a number")
                return float(found)

        if not isinstance(value, (list, tuple)):
            return value
        return [[number(v) for v in point] if isinstance(point, (list, tuple)) else point for point in value]

    @model_validator(mode="after")
    def _one_label_per_point(self) -> "PointsElement":
        if self.labels is not None and len(self.labels) != len(self.coordinates):
            raise ValueError(
                f"'labels' has {len(self.labels)} items but there are {len(self.coordinates)} points"
            )
        return self


class TextElement(Spec):
    """Free text at a position of the plot."""

    type: Literal["text"] = "text"
    text: str = Field(..., description="Text; math goes between dollars, e.g. '$D_f = \\mathbb{R}^*$'.")
    at: Tuple[float, float]
    anchor: Anchor = Field("center")
    color: Color = "black"
    rotate: Optional[float] = None


PlotElement = Annotated[
    Union[FunctionElement, AsymptoteElement, TangentElement, AreaElement, PointsElement, TextElement],
    Field(discriminator="type"),
]


class PlotConfig(Spec):
    """The axes of the plot."""

    title: Optional[str] = None
    x_label: str = "$x$"
    y_label: str = "$y$"
    x_range: Tuple[float, float] = Field(..., description="Visible x interval.")
    y_range: Optional[Tuple[float, float]] = Field(
        None, description="Visible y interval; computed from the curves when omitted."
    )
    axes: Literal["middle", "box", "left", "none"] = Field(
        "middle", description="'middle': axes cross at the origin; 'box': a frame; 'left': axes on the left and bottom."
    )
    grid: Literal["major", "minor", "both", "none"] = "major"
    x_step: Optional[float] = Field(None, gt=0, description="Distance between x ticks.")
    y_step: Optional[float] = Field(None, gt=0, description="Distance between y ticks.")
    x_ticks: Optional[List[Tuple[float, str]]] = Field(
        None, description="Explicit x ticks as [value, LaTeX label] pairs, e.g. [[3.14159, \"\\\\pi\"]]; replaces x_step."
    )
    y_ticks: Optional[List[Tuple[float, str]]] = Field(
        None, description="Explicit y ticks as [value, LaTeX label] pairs; replaces y_step."
    )
    width: float = Field(10, gt=2, le=30, description="Width of the plot in centimetres.")
    height: Optional[float] = Field(None, gt=2, le=30, description="Height in centimetres; defaults to 0.75 x width.")
    equal_axes: bool = Field(False, description="Same scale on both axes (circles look round).")
    legend: bool = Field(False, description="Show the legend.")
    legend_position: Literal["north east", "north west", "south east", "south west", "outer north east"] = "north east"

    _x = field_validator("x_range")(classmethod(lambda cls, v: _check_interval(v)))
    _y = field_validator("y_range")(classmethod(lambda cls, v: v if v is None else _check_interval(v)))


class PlotSpec(FigureSpec):
    """A plot: axes and the elements drawn on them, in order."""

    config: PlotConfig
    elements: List[PlotElement] = Field(..., min_length=1)
