"""Specification of the ``geometry2d`` tool.

A figure is a list of steps run in order. Construction steps define points,
lines and circles by an id; drawing steps draw and mark what was defined.
"""

from typing import Annotated, Any, Dict, List, Literal, Optional, Tuple, Union

from pydantic import Field, PrivateAttr, model_validator

from .._base import Anchor, Color, FigureSpec, Spec

Id = Annotated[str, Field(min_length=1, max_length=40, pattern=r"^[A-Za-z][A-Za-z0-9_']*$")]
Pair = Tuple[Id, Id]
Triple = Tuple[Id, Id, Id]
Side = Literal["left", "right"]
LineStyle = Literal["solid", "dashed", "dotted", "dashdotted"]
Thickness = Literal["thin", "semithick", "thick", "very thick"]
Hatch = Literal["north east lines", "north west lines", "crosshatch", "grid", "dots"]


class Style(Spec):
    """How a line, circle or polygon looks."""

    color: Color = Field("black", description="Any xcolor name or mix, e.g. 'blue', 'red!70!black'.")
    thickness: Thickness = "semithick"
    line: LineStyle = "solid"


class FillStyle(Style):
    fill: Optional[Color] = Field(None, description="Fill colour.")
    opacity: float = Field(0.25, ge=0, le=1, description="Fill opacity.")
    hatch: Optional[Hatch] = Field(None, description="Hatching pattern.")


# --------------------------------------------------------------------- points
class PointStep(Spec):
    """A point given by its coordinates."""

    type: Literal["point"] = "point"
    id: Id
    at: Tuple[float, float]


class PolarPointStep(Spec):
    """A point at a distance and direction (degrees, counter-clockwise from the x axis) from another."""

    type: Literal["polar_point"] = "polar_point"
    id: Id
    origin: Id
    distance: float = Field(..., gt=0)
    angle: float


class MidpointStep(Spec):
    type: Literal["midpoint"] = "midpoint"
    id: Id
    of: Pair


class PointOnLineStep(Spec):
    """The point P + ratio x (Q - P) of the line through P and Q (ratio 0.5 is the midpoint)."""

    type: Literal["point_on_line"] = "point_on_line"
    id: Id
    through: Pair
    ratio: float


class PointOnCircleStep(Spec):
    """The point of a circle seen from its centre at an angle (degrees)."""

    type: Literal["point_on_circle"] = "point_on_circle"
    id: Id
    circle: Id
    angle: float


class ProjectionStep(Spec):
    """The foot of the perpendicular from a point to a line."""

    type: Literal["projection"] = "projection"
    id: Id
    point: Id
    line: Id


class ReflectionStep(Spec):
    """The image of a point by the reflection over a line, or by the point symmetry about a centre."""

    type: Literal["reflection"] = "reflection"
    id: Id
    point: Id
    over_line: Optional[Id] = None
    center: Optional[Id] = None

    @model_validator(mode="after")
    def _one_axis(self) -> "ReflectionStep":
        if (self.over_line is None) == (self.center is None):
            raise ValueError("a reflection needs exactly one of 'over_line' (a line id) and 'center' (a point id)")
        return self


class RotationStep(Spec):
    type: Literal["rotation"] = "rotation"
    id: Id
    point: Id
    center: Id
    angle: float = Field(..., description="Degrees, counter-clockwise.")


class TranslationStep(Spec):
    """The image of a point by the translation of vector PQ."""

    type: Literal["translation"] = "translation"
    id: Id
    point: Id
    vector: Pair


class HomothetyStep(Spec):
    type: Literal["homothety"] = "homothety"
    id: Id
    point: Id
    center: Id
    ratio: float


class IntersectionStep(Spec):
    """Where two lines, a line and a circle, or two circles meet."""

    type: Literal["intersection"] = "intersection"
    ids: List[Id] = Field(..., min_length=1, max_length=2, description="One or two ids for the points found.")
    of: Pair = Field(..., description="Two line or circle ids.")
    exclude: Optional[Id] = Field(None, description="A point already known to be on both, to skip.")


class TriangleCenterStep(Spec):
    type: Literal["triangle_center"] = "triangle_center"
    id: Id
    kind: Literal["centroid", "orthocenter", "circumcenter", "incenter"]
    triangle: Triple


class ThirdVertexStep(Spec):
    """The third vertex C of a triangle built on the side AB."""

    type: Literal["third_vertex"] = "third_vertex"
    id: Id
    base: Pair
    kind: Literal["equilateral", "isosceles_right", "angles", "sides"]
    angles: Optional[Tuple[float, float]] = Field(None, description="Angles at A and at B, in degrees (kind 'angles').")
    sides: Optional[Tuple[float, float]] = Field(None, description="Lengths AC and BC (kind 'sides').")
    side: Side = Field("left", description="Side of AB, walking from A to B, where C is built.")

    @model_validator(mode="after")
    def _data_for_kind(self) -> "ThirdVertexStep":
        if self.kind == "angles":
            if self.angles is None:
                raise ValueError("kind 'angles' needs 'angles': [angle at A, angle at B]")
            if min(self.angles) <= 0 or sum(self.angles) >= 180:
                raise ValueError("the two angles must be positive and add up to less than 180 degrees")
        if self.kind == "sides":
            if self.sides is None:
                raise ValueError("kind 'sides' needs 'sides': [AC, BC]")
            if min(self.sides) <= 0:
                raise ValueError("side lengths must be positive")
        return self


class SquareStep(Spec):
    """The two other vertices C, D of the square ABCD built on AB."""

    type: Literal["square"] = "square"
    ids: Pair
    base: Pair
    side: Side = "left"


class RectangleStep(Spec):
    """The two other vertices C, D of the rectangle ABCD built on AB, with BC = width."""

    type: Literal["rectangle"] = "rectangle"
    ids: Pair
    base: Pair
    width: float = Field(..., gt=0)
    side: Side = "left"


class ParallelogramStep(Spec):
    """The fourth vertex D of the parallelogram ABCD from A, B, C."""

    type: Literal["parallelogram"] = "parallelogram"
    id: Id
    vertices: Triple


class RegularPolygonStep(Spec):
    """The vertices of a regular polygon, one id per vertex, counter-clockwise."""

    type: Literal["regular_polygon"] = "regular_polygon"
    ids: List[Id] = Field(..., min_length=3, max_length=24)
    center: Id
    radius: float = Field(..., gt=0, description="Distance from the centre to each vertex.")
    start_angle: float = Field(90, description="Direction of the first vertex, in degrees.")


# --------------------------------------------------------------------- lines
class LineStep(Spec):
    type: Literal["line"] = "line"
    id: Id
    through: Pair


class ParallelStep(Spec):
    type: Literal["parallel"] = "parallel"
    id: Id
    to: Id
    through: Id


class PerpendicularStep(Spec):
    type: Literal["perpendicular"] = "perpendicular"
    id: Id
    to: Id
    through: Id


class PerpendicularBisectorStep(Spec):
    type: Literal["perpendicular_bisector"] = "perpendicular_bisector"
    id: Id
    of: Pair


class AngleBisectorStep(Spec):
    """The bisector of the angle AOB, given as [A, O, B]."""

    type: Literal["angle_bisector"] = "angle_bisector"
    id: Id
    angle: Triple


class TangentStep(Spec):
    """The tangent to a circle at one of its points."""

    type: Literal["tangent"] = "tangent"
    id: Id
    circle: Id
    at: Id


class TangentsFromStep(Spec):
    """The two points where the tangents from an outside point touch a circle."""

    type: Literal["tangents_from"] = "tangents_from"
    ids: Pair
    circle: Id
    point: Id


# --------------------------------------------------------------------- circles
class CircleStep(Spec):
    """A circle by its centre and either a point on it or its radius."""

    type: Literal["circle"] = "circle"
    id: Id
    center: Id
    through: Optional[Id] = None
    radius: Optional[float] = Field(None, gt=0)

    @model_validator(mode="after")
    def _one_size(self) -> "CircleStep":
        if (self.through is None) == (self.radius is None):
            raise ValueError("a circle needs exactly one of 'through' (a point id) and 'radius'")
        return self


class CircleDiameterStep(Spec):
    type: Literal["circle_diameter"] = "circle_diameter"
    id: Id
    diameter: Pair


class CircumcircleStep(Spec):
    type: Literal["circumcircle"] = "circumcircle"
    id: Id
    triangle: Triple


class IncircleStep(Spec):
    type: Literal["incircle"] = "incircle"
    id: Id
    triangle: Triple


# --------------------------------------------------------------------- drawing
class DrawPointsStep(Spec):
    """Dots with their names. Labels are placed automatically away from the drawn lines."""

    type: Literal["draw_points"] = "draw_points"
    points: List[Id] = Field(..., min_length=1)
    labels: bool = Field(True, description="Write the point names.")
    names: Dict[str, str] = Field(default_factory=dict, description="Text to show instead of an id, e.g. {'Ap': \"A'\"}.")
    positions: Dict[str, str] = Field(
        default_factory=dict,
        description="Force a label side: 'above', 'below', 'left', 'right', 'above left'...",
    )
    color: Color = "black"


class DrawSegmentsStep(Spec):
    type: Literal["draw_segments"] = "draw_segments"
    segments: List[Pair] = Field(..., min_length=1)
    style: Style = Field(default_factory=Style)


class DrawPolygonStep(Spec):
    type: Literal["draw_polygon"] = "draw_polygon"
    vertices: List[Id] = Field(..., min_length=3)
    style: FillStyle = Field(default_factory=FillStyle)


class DrawLinesStep(Spec):
    """Lines drawn across the whole figure."""

    type: Literal["draw_lines"] = "draw_lines"
    lines: List[Id] = Field(..., min_length=1)
    labels: Dict[str, str] = Field(default_factory=dict, description="Name written at the end of a line, e.g. {'d': '(d)'}.")
    style: Style = Field(default_factory=Style)


class DrawRaysStep(Spec):
    """Half-lines [O, P): from O through P to the edge of the figure."""

    type: Literal["draw_rays"] = "draw_rays"
    rays: List[Pair] = Field(..., min_length=1)
    style: Style = Field(default_factory=Style)


class DrawCirclesStep(Spec):
    type: Literal["draw_circles"] = "draw_circles"
    circles: List[Id] = Field(..., min_length=1)
    labels: Dict[str, str] = Field(default_factory=dict, description="Name written next to a circle, e.g. {'c': '\\\\mathcal{C}'}.")
    style: FillStyle = Field(default_factory=FillStyle)


class DrawArcStep(Spec):
    """The arc of centre O from A to B, counter-clockwise; its radius is OA."""

    type: Literal["draw_arc"] = "draw_arc"
    center: Id
    start: Id
    end: Id
    style: Style = Field(default_factory=Style)


class DrawSectorStep(Spec):
    """The circular sector of centre O from A to B, counter-clockwise."""

    type: Literal["draw_sector"] = "draw_sector"
    center: Id
    start: Id
    end: Id
    style: FillStyle = Field(default_factory=lambda: FillStyle(fill="blue"))


class DrawVectorsStep(Spec):
    type: Literal["draw_vectors"] = "draw_vectors"
    vectors: List[Pair] = Field(..., min_length=1)
    labels: Optional[List[str]] = Field(None, description="One name per vector, e.g. '\\\\vec{u}'.")
    style: Style = Field(default_factory=lambda: Style(thickness="thick"))


class MarkAngleStep(Spec):
    """An arc marking the angle AOB, given as [A, O, B]."""

    type: Literal["mark_angle"] = "mark_angle"
    angle: Triple
    label: Optional[str] = Field(None, description="Text of the label; 'measure' writes the angle in degrees.")
    arcs: int = Field(1, ge=1, le=3, description="Number of arcs, to show equal angles.")
    radius: float = Field(0.6, gt=0)
    fill: Optional[Color] = None
    color: Color = "black"


class MarkRightAngleStep(Spec):
    type: Literal["mark_right_angle"] = "mark_right_angle"
    angle: Triple
    size: float = Field(0.25, gt=0)
    color: Color = "black"


class MarkEqualStep(Spec):
    """Tick marks showing that segments have the same length."""

    type: Literal["mark_equal"] = "mark_equal"
    segments: List[Pair] = Field(..., min_length=1)
    ticks: int = Field(1, ge=1, le=3)
    color: Color = "black"


class LabelSegmentStep(Spec):
    """Text written along a segment; 'length' writes its length."""

    type: Literal["label_segment"] = "label_segment"
    segment: Pair
    text: str = "length"
    side: Literal["left", "right", "above", "below"] = Field("left", description=(
        "Side of the segment: 'left' or 'right' walking from its first point to its second, 'above' or 'below' on the page."))
    color: Color = "black"


class TextStep(Spec):
    type: Literal["text"] = "text"
    text: str = Field(..., description="Text; math goes between dollars.")
    at: Union[Id, Tuple[float, float]]
    anchor: Anchor = "center"
    color: Color = "black"


GeometryStep = Annotated[
    Union[
        PointStep, PolarPointStep, MidpointStep, PointOnLineStep, PointOnCircleStep, ProjectionStep,
        ReflectionStep, RotationStep, TranslationStep, HomothetyStep, IntersectionStep, TriangleCenterStep,
        ThirdVertexStep, SquareStep, RectangleStep, ParallelogramStep, RegularPolygonStep,
        LineStep, ParallelStep, PerpendicularStep, PerpendicularBisectorStep, AngleBisectorStep,
        TangentStep, TangentsFromStep,
        CircleStep, CircleDiameterStep, CircumcircleStep, IncircleStep,
        DrawPointsStep, DrawSegmentsStep, DrawPolygonStep, DrawLinesStep, DrawRaysStep, DrawCirclesStep,
        DrawArcStep, DrawSectorStep, DrawVectorsStep, MarkAngleStep, MarkRightAngleStep, MarkEqualStep,
        LabelSegmentStep, TextStep,
    ],
    Field(discriminator="type"),
]


class GeometryConfig(Spec):
    scale: float = Field(1.0, gt=0, le=5, description="Centimetres per unit.")
    window: Optional[Tuple[Tuple[float, float], Tuple[float, float]]] = Field(
        None, description="[[xmin, ymin], [xmax, ymax]]; computed from the drawn objects when omitted."
    )
    grid: bool = False
    axes: bool = False
    decimals: int = Field(2, ge=0, le=6, description="Decimals of the measures written on the figure.")
    unit: str = Field("", description="Unit written after lengths, e.g. 'cm'.")


class GeometrySpec(FigureSpec):
    config: GeometryConfig = Field(default_factory=GeometryConfig)
    steps: List[GeometryStep] = Field(..., min_length=1)

    _scene: Any = PrivateAttr(None)

    @model_validator(mode="after")
    def _construct(self) -> "GeometrySpec":
        from .construct import build

        self._scene = build(self)
        return self
