"""Specification of the ``geometry3d`` tool.

A figure is a list of steps run in order. Construction steps define points and
solids by an id; drawing steps draw segments, vectors, planes, sections and
marks. Every line is split into its visible and hidden parts by the engine.
"""

from typing import Annotated, List, Literal, Optional, Tuple, Union

from pydantic import Field, PrivateAttr, model_validator

from .._base import Color, FigureSpec, Spec

Id = Annotated[str, Field(min_length=1, max_length=40, pattern=r"^[A-Za-z][A-Za-z0-9_']*$")]
Vec = Tuple[float, float, float]
Pair = Tuple[Id, Id]
Triple = Tuple[Id, Id, Id]
LineStyle = Literal["solid", "dashed", "dotted"]
Thickness = Literal["thin", "semithick", "thick", "very thick"]
Visibility = Literal["auto", "visible", "hidden"]
Hatch = Literal["north east lines", "north west lines", "crosshatch", "grid", "dots"]
Anchor = Literal["auto", "above", "below", "left", "right", "above left", "above right", "below left", "below right"]


class View(Spec):
    projection: Literal["cavalier", "orthographic", "isometric"] = Field(
        "cavalier", description="'cavalier': oblique projection of school textbooks, the depth axis drawn at 'angle' "
                                "and shortened by 'ratio'. 'orthographic': seen from 'azimuth' and 'elevation'. "
                                "'isometric': the three axes at 120 degrees.")
    angle: float = Field(30.0, gt=0, lt=90, description="Cavalier: angle of the depth (y) axis on the page, degrees.")
    ratio: float = Field(0.5, gt=0, le=1, description="Cavalier: shortening of the depth (y) axis.")
    azimuth: float = Field(30.0, ge=-180, le=180, description="Orthographic: direction the viewer stands in, measured "
                                                               "in the xy plane from the x axis, degrees.")
    elevation: float = Field(20.0, ge=-89, le=89, description="Orthographic: height of the viewer above the xy plane, "
                                                              "degrees.")


class Axes(Spec):
    show: bool = True
    origin: Vec = (0.0, 0.0, 0.0)
    length: Tuple[float, float, float] = Field((1.0, 1.0, 1.0), description="Length of each axis arrow.")
    labels: Tuple[str, str, str] = ("x", "y", "z")
    origin_label: Optional[str] = "O"
    unit_vectors: bool = Field(False, description="Draw the unit vectors i, j, k instead of plain axes.")
    unit_vector_labels: Tuple[str, str, str] = ("\\vec{\\imath}", "\\vec{\\jmath}", "\\vec{k}")


class Config(Spec):
    view: View = Field(default_factory=View)
    scale: float = Field(1.0, gt=0, le=10, description="Centimetres per unit of length on the page.")
    axes: Optional[Axes] = Field(None, description="A coordinate system (O; x, y, z).")
    unit: str = Field("cm", max_length=12, description="Unit of the lengths, for the facts.")
    labels: bool = Field(True, description="Write the names of the points.")
    hidden_style: LineStyle = Field("dashed", description="How hidden lines are drawn.")
    decimals: int = Field(2, ge=0, le=6)


class Style(Spec):
    color: Color = Field("black", max_length=40)
    thickness: Thickness = "semithick"
    line: LineStyle = "solid"
    visibility: Visibility = Field("auto", description="'auto': hidden parts are found by the engine and dashed.")


# ----------------------------------------------------------------- points
class PointStep(Spec):
    type: Literal["point"] = "point"
    id: Id
    at: Vec
    label: Optional[str] = Field(None, max_length=40, description="Name written next to the point; defaults to the id.")
    label_position: Anchor = "auto"
    dot: bool = False


class MidpointStep(Spec):
    type: Literal["midpoint"] = "midpoint"
    id: Id
    of: Pair
    label: Optional[str] = None
    label_position: Anchor = "auto"
    dot: bool = True


class PointOnSegmentStep(Spec):
    """The point A + t (B - A)."""

    type: Literal["point_on_segment"] = "point_on_segment"
    id: Id
    segment: Pair
    t: float = Field(..., description="0 is the first point, 1 the second, 0.5 the midpoint.")
    label: Optional[str] = None
    label_position: Anchor = "auto"
    dot: bool = True


class CentroidStep(Spec):
    type: Literal["centroid"] = "centroid"
    id: Id
    of: List[Id] = Field(..., min_length=2, max_length=12)
    label: Optional[str] = None
    label_position: Anchor = "auto"
    dot: bool = True


class TranslateStep(Spec):
    """The point P + vector, the vector given by coordinates or by two points."""

    type: Literal["translate"] = "translate"
    id: Id
    point: Id
    vector: Optional[Vec] = None
    by: Optional[Pair] = Field(None, description="Vector from the first point to the second.")
    label: Optional[str] = None
    label_position: Anchor = "auto"
    dot: bool = True

    @model_validator(mode="after")
    def _one(self):
        if (self.vector is None) == (self.by is None):
            raise ValueError("give either 'vector' or 'by'" + (", not both" if self.vector is not None else ""))
        return self


class ProjectionStep(Spec):
    """Orthogonal projection of a point onto a plane (three points) or a line (two points)."""

    type: Literal["projection"] = "projection"
    id: Id
    point: Id
    onto: List[Id] = Field(..., min_length=2, max_length=3, description="Two points (a line) or three (a plane).")
    label: Optional[str] = None
    label_position: Anchor = "auto"
    dot: bool = True


class IntersectionStep(Spec):
    """Point where a line (two points) meets a plane (three points) or another line (two points)."""

    type: Literal["intersection"] = "intersection"
    id: Id
    line: Pair
    with_: List[Id] = Field(..., alias="with", min_length=2, max_length=3)
    label: Optional[str] = None
    label_position: Anchor = "auto"
    dot: bool = True

    model_config = {"populate_by_name": True, "extra": "forbid"}


# ----------------------------------------------------------------- solids
class SolidStyle(Spec):
    color: Color = Field("black", max_length=40)
    thickness: Thickness = "semithick"
    fill: Optional[Color] = Field(None, max_length=40, description="Colour of the visible faces.")
    opacity: float = Field(0.15, ge=0, le=1)


class CuboidStep(Spec):
    """A rectangular box (cuboid) with edges along the axes. Names: the four base vertices counter-clockwise from
    'origin', then the four top vertices above them."""

    type: Literal["cuboid"] = "cuboid"
    id: Id
    origin: Vec = (0.0, 0.0, 0.0)
    size: Vec = Field(..., description="Lengths along x, y and z.")
    names: Optional[List[Id]] = Field(None, min_length=8, max_length=8, description="Default: A B C D E F G H.")
    style: SolidStyle = Field(default_factory=SolidStyle)


class CubeStep(Spec):
    type: Literal["cube"] = "cube"
    id: Id
    origin: Vec = (0.0, 0.0, 0.0)
    side: float = Field(..., gt=0)
    names: Optional[List[Id]] = Field(None, min_length=8, max_length=8, description="Default: A B C D E F G H.")
    style: SolidStyle = Field(default_factory=SolidStyle)


class RegularPolygonStep(Spec):
    """The vertices of a regular polygon in a horizontal plane, a base for a prism or a pyramid."""

    type: Literal["regular_polygon"] = "regular_polygon"
    id: Id
    center: Vec = (0.0, 0.0, 0.0)
    sides: int = Field(..., ge=3, le=12)
    radius: float = Field(..., gt=0, description="Distance from the centre to each vertex.")
    rotation: float = Field(0.0, description="Angle of the first vertex, degrees from the x axis.")
    names: Optional[List[Id]] = Field(None, description="One name per vertex. Default: A, B, C...")
    draw: bool = Field(False, description="Draw the polygon itself (it is drawn anyway as the base of a solid).")


class PrismStep(Spec):
    """A prism: a base polygon of existing points moved along a vector."""

    type: Literal["prism"] = "prism"
    id: Id
    base: List[Id] = Field(..., min_length=3, max_length=12, description="Vertices of the base, in order.")
    vector: Vec = Field(..., description="Translation from the base to the top face.")
    top_names: Optional[List[Id]] = Field(None, description="Names of the top vertices. Default: base names with a "
                                                            "prime (A').")
    style: SolidStyle = Field(default_factory=SolidStyle)


class PyramidStep(Spec):
    """A pyramid (a tetrahedron for a triangular base): a base polygon of existing points and an apex."""

    type: Literal["pyramid"] = "pyramid"
    id: Id
    base: List[Id] = Field(..., min_length=3, max_length=12)
    apex: Id = Field(..., description="Name of the apex: an existing point, or a new one placed by 'apex_at' or "
                                      "'height'.")
    apex_at: Optional[Vec] = None
    height: Optional[float] = Field(None, gt=0, description="Places the apex above the centroid of the base.")
    style: SolidStyle = Field(default_factory=SolidStyle)

    @model_validator(mode="after")
    def _apex(self):
        if self.apex_at is not None and self.height is not None:
            raise ValueError("give 'apex_at' or 'height', not both")
        return self


class FrustumStep(Spec):
    """A frustum of a pyramid: the pyramid on 'base' with apex 'apex' cut at the fraction 'cut' of its height."""

    type: Literal["pyramid_frustum"] = "pyramid_frustum"
    id: Id
    base: List[Id] = Field(..., min_length=3, max_length=12)
    apex: Vec = Field(..., description="Apex of the whole pyramid (not drawn).")
    cut: float = Field(0.5, gt=0, lt=1, description="Height of the cut, as a fraction of the pyramid's height.")
    top_names: Optional[List[Id]] = None
    style: SolidStyle = Field(default_factory=SolidStyle)


class RoundStep(Spec):
    """Shared fields of the solids of revolution."""

    id: Id
    base_center: Vec = (0.0, 0.0, 0.0)
    axis: Vec = Field((0.0, 0.0, 1.0), description="Direction of the axis (any length).")
    height: float = Field(..., gt=0)
    style: SolidStyle = Field(default_factory=SolidStyle)
    show_axis: bool = Field(True, description="Draw the axis (height) and its end points.")
    show_radius: bool = Field(True, description="Draw a radius of the base.")


class CylinderStep(RoundStep):
    type: Literal["cylinder"] = "cylinder"
    radius: float = Field(..., gt=0)
    names: Tuple[str, str, str] = Field(("O", "O'", "A"), description="Base centre, top centre, a point of the base "
                                                                     "circle.")


class ConeStep(RoundStep):
    type: Literal["cone"] = "cone"
    radius: float = Field(..., gt=0)
    top_radius: float = Field(0.0, ge=0, description="Above 0: a frustum of a cone.")
    names: Tuple[str, str, str] = Field(("O", "S", "A"), description="Base centre, apex (or top centre), a point of "
                                                                    "the base circle.")

    @model_validator(mode="after")
    def _radii(self):
        if self.top_radius >= self.radius:
            raise ValueError("'top_radius' must be smaller than 'radius' (the base is the large end)")
        return self


class SphereStep(Spec):
    type: Literal["sphere"] = "sphere"
    id: Id
    center: Vec = (0.0, 0.0, 0.0)
    radius: float = Field(..., gt=0)
    equator: bool = Field(True, description="Draw the equator (horizontal great circle).")
    show_radius: bool = True
    names: Tuple[str, str] = Field(("O", "A"), description="Centre and the end of the drawn radius.")
    style: SolidStyle = Field(default_factory=SolidStyle)


# ----------------------------------------------------------------- drawing
class SegmentStep(Spec):
    """A segment, or a broken line through several points."""

    type: Literal["segment"] = "segment"
    points: List[Id] = Field(..., min_length=2, max_length=24)
    closed: bool = False
    style: Style = Field(default_factory=Style)
    label: Optional[str] = Field(None, max_length=60, description="Text written at the middle of the first segment.")


class LineStep(Spec):
    """The line through two points, drawn beyond them."""

    type: Literal["line"] = "line"
    through: Pair
    extend: float = Field(0.3, ge=0, le=5, description="How far beyond each point, as a fraction of their distance.")
    style: Style = Field(default_factory=Style)
    label: Optional[str] = None


class VectorStep(Spec):
    type: Literal["vector"] = "vector"
    id: Optional[Id] = None
    start: Id
    end: Optional[Id] = None
    components: Optional[Vec] = None
    label: Optional[str] = None
    color: Color = Field("blue!70!black", max_length=40)

    @model_validator(mode="after")
    def _one(self):
        if (self.end is None) == (self.components is None):
            raise ValueError("give either 'end' or 'components'" + (", not both" if self.end is not None else ""))
        return self


class PlaneStep(Spec):
    """A plane through three points, drawn as a parallelogram around them."""

    type: Literal["plane"] = "plane"
    id: Id
    through: Triple
    label: Optional[str] = Field("\\mathcal{P}", max_length=40)
    margin: float = Field(0.4, ge=0, le=3, description="How far the drawn patch extends beyond the points, as a "
                                                       "fraction of their size.")
    fill: Color = Field("blue", max_length=40)
    opacity: float = Field(0.12, ge=0, le=1)
    normal: bool = Field(False, description="Draw a normal vector at the centre of the patch.")
    normal_label: str = "\\vec{n}"


class SectionStep(Spec):
    """The section of a polyhedron by the plane through three points: the polygon is computed."""

    type: Literal["section"] = "section"
    id: Id
    solid: Id
    plane: Triple
    names: Optional[List[Id]] = Field(None, description="Names of the vertices of the section that are not "
                                                        "points already, in the order the facts list them.")
    fill: Color = Field("red", max_length=40)
    opacity: float = Field(0.25, ge=0, le=1)
    hatch: Optional[Hatch] = None
    color: Color = Field("red!80!black", max_length=40)


class FaceStep(Spec):
    """Fill a polygon of existing points (a face or any flat polygon)."""

    type: Literal["face"] = "face"
    points: List[Id] = Field(..., min_length=3, max_length=24)
    fill: Color = Field("blue", max_length=40)
    opacity: float = Field(0.2, ge=0, le=1)
    hatch: Optional[Hatch] = None
    outline: bool = False


class RightAngleStep(Spec):
    """The right-angle mark at a vertex, between two points."""

    type: Literal["right_angle"] = "right_angle"
    at: Id
    between: Pair
    size: float = Field(0.25, gt=0, le=3)


class LabelStep(Spec):
    """Write or move the name of a point."""

    type: Literal["label"] = "label"
    point: Id
    text: Optional[str] = None
    position: Anchor = "auto"


class TextStep(Spec):
    type: Literal["text"] = "text"
    text: str = Field(..., max_length=200)
    at: Optional[Vec] = None
    near: Optional[Id] = None
    position: Anchor = "right"
    color: Color = "black"

    @model_validator(mode="after")
    def _one(self):
        if (self.at is None) == (self.near is None):
            raise ValueError("give either 'at' or 'near'" + (", not both" if self.at is not None else ""))
        return self


class MeasureStep(Spec):
    """Ask for a value in the facts: a distance, an angle, an area or a volume."""

    type: Literal["measure"] = "measure"
    name: str = Field(..., max_length=60, description="Key of the value in the facts.")
    distance: Optional[List[Id]] = Field(None, min_length=2, max_length=4, description="Between two points; a point "
                                         "and a line (3 points: point, then the line); a point and a plane (4).")
    angle: Optional[List[Id]] = Field(None, min_length=3, max_length=6, description="Three points: the angle at the "
                                      "middle one. Four: between lines AB and CD. Five: between line AB and plane "
                                      "CDE. Six: between planes ABC and DEF.")

    @model_validator(mode="after")
    def _one(self):
        if (self.distance is None) == (self.angle is None):
            raise ValueError("give either 'distance' or 'angle'" + (", not both" if self.distance else ""))
        if self.angle is not None and len(self.angle) not in (3, 4, 5, 6):
            raise ValueError("'angle' takes 3, 4, 5 or 6 points")
        return self


Step = Annotated[Union[
    PointStep, MidpointStep, PointOnSegmentStep, CentroidStep, TranslateStep, ProjectionStep, IntersectionStep,
    CuboidStep, CubeStep, RegularPolygonStep, PrismStep, PyramidStep, FrustumStep, CylinderStep, ConeStep,
    SphereStep, SegmentStep, LineStep, VectorStep, PlaneStep, SectionStep, FaceStep, RightAngleStep, LabelStep,
    TextStep, MeasureStep,
], Field(discriminator="type")]


class Geometry3DSpec(FigureSpec):
    config: Config = Field(default_factory=Config)
    steps: List[Step] = Field(..., min_length=1, max_length=200)
    _scene: object = PrivateAttr(None)

    @model_validator(mode="after")
    def _construct(self) -> "Geometry3DSpec":
        from .construct import Builder

        builder = Builder(self.config)
        builder.run(self.steps)
        self._scene = builder.scene
        return self
