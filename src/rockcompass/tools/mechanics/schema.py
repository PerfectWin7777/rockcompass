"""Specification of the ``mechanics`` tool.

A figure is a list of steps run in order. Each step defines an object with an
``id`` (a support, a body, a connector, a vector, an annotation) or draws a
complete scene (a projectile, an orbit). Later steps refer to earlier objects
by their id: a block sits ``on`` an incline, a rope runs along a ``path`` of
ids, a force acts ``on`` a body.
"""

from typing import Annotated, Any, List, Literal, Optional, Tuple, Union

from pydantic import Field, PrivateAttr, model_validator

from .._base import Anchor, Color, FigureSpec, Spec

Id = Annotated[str, Field(min_length=1, max_length=40, pattern=r"^[A-Za-z][A-Za-z0-9_']*$")]
Pair = Tuple[float, float]
Place = Union[Pair, Id]
LabelPosition = Literal["above", "below", "left", "right", "above left", "above right", "below left", "below right"]
Side = Literal["below", "above", "left", "right"]


class MechanicsConfig(Spec):
    scale: float = Field(1.0, gt=0, le=5, description="Centimetres per drawing unit.")
    force_scale: Optional[float] = Field(
        None, gt=0, description="Centimetres per unit of force for vectors given a 'value' and no 'length'. "
        "When omitted, the largest force is drawn 2 cm long and the others in proportion."
    )
    g: float = Field(9.81, gt=0, description="Gravitational field strength, in m/s².")
    force_unit: str = Field("N", max_length=12)
    length_unit: str = Field("m", max_length=12)
    decimals: int = Field(2, ge=0, le=6, description="Decimals of the numbers written on the figure.")


# ---------------------------------------------------------------- supports
class GroundStep(Spec):
    """A horizontal hatched ground. Without 'x_range' it spans the objects drawn above it."""

    type: Literal["ground"] = "ground"
    id: Id
    y: float = 0.0
    x_range: Optional[Pair] = None


class CeilingStep(Spec):
    """A short hatched ceiling, a fixed point to hang things from."""

    type: Literal["ceiling"] = "ceiling"
    id: Id
    at: Pair = Field(..., description="Middle of the ceiling's lower edge.")
    width: float = Field(2.0, gt=0, le=20)


class WallStep(Spec):
    """A vertical hatched wall."""

    type: Literal["wall"] = "wall"
    id: Id
    x: float
    y_range: Pair = (0.0, 3.0)
    side: Literal["left", "right"] = Field("left", description="Side of the line where the wall's material is.")


class InclineStep(Spec):
    """An inclined plane: a right triangle resting on the ground."""

    type: Literal["incline"] = "incline"
    id: Id
    foot: Pair = Field((0.0, 0.0), description="Lower end of the slope, where the slope meets the ground.")
    angle: float = Field(..., gt=0, lt=90, description="Angle of the slope with the horizontal, in degrees.")
    length: float = Field(..., gt=0, le=40, description="Length of the slope.")
    rises: Literal["right", "left"] = Field("right", description="Direction in which the slope goes up.")
    show_angle: bool = True
    angle_label: str = Field("\\alpha", description="Label of the angle; the empty string writes its value.")
    fill: Color = "gray!12"


class ProfileStep(Spec):
    """A relief seen from the side (cliff, steps, hill, ditch): a hatched line whose ground is on its right-hand side,
    below it when it is given from left to right."""

    type: Literal["profile"] = "profile"
    id: Id
    points: List[Union[Pair, Id]] = Field(..., min_length=2, max_length=60, description=(
        "The relief from left to right. A cliff: [[0, 3], [4, 3], [4, 0], [10, 0]]."))


class TrackStep(Spec):
    """A track in an arc of a circle: a bowl, a hump, a loop."""

    type: Literal["track"] = "track"
    id: Id
    center: Union[Pair, Id] = Field(..., description="Centre of the circle.")
    radius: float = Field(..., gt=0, le=20)
    start: float = Field(180, ge=-360, le=720, description="First end, in degrees (0 to the right, 90 up, -90 down).")
    end: float = Field(270, ge=-360, le=720, description="Other end, in degrees. 180 to 270 is a quarter of a bowl.")
    side: Literal["outside", "inside"] = Field(
        "outside", description="Side of the material: 'outside' for a bowl or a loop, 'inside' for a hump.")
    show_center: bool = Field(True, description="Draw the centre and the radii of the two ends.")
    center_label: str = "O"
    radius_label: str = Field("r", description="The empty string hides it.")
    labels: Tuple[str, str] = Field(("", ""), description="Names of the two ends.")

    @model_validator(mode="after")
    def _arc(self) -> "TrackStep":
        if not 0 < abs(self.end - self.start) <= 360:
            raise ValueError("'start' and 'end' are two different angles, 360 degrees apart at most")
        return self


class PointStep(Spec):
    """A named point, drawn as a dot when it has a label."""

    type: Literal["point"] = "point"
    id: Id
    at: Place
    label: Optional[str] = None
    label_position: LabelPosition = "above left"


# ------------------------------------------------------------------ bodies
class BlockStep(Spec):
    """A rectangular solid, placed by its centre ('at') or resting 'on' the ground, an incline or another block."""

    type: Literal["block"] = "block"
    id: Id
    at: Optional[Place] = Field(None, description="Centre of the block.")
    on: Optional[Id] = Field(None, description="Ground, incline, relief, track or block it rests on.")
    position: Optional[float] = Field(
        None, description="On the ground: x of the centre. On an incline: distance from the foot of the slope to the "
        "middle of the block's base. On a relief: x of the base. On a track: angle in degrees. Default: the middle."
    )
    angle: float = Field(0, description="Rotation in degrees, with 'at' only. On an incline the block follows the slope.")
    width: float = Field(1.4, gt=0, le=20)
    height: float = Field(0.9, gt=0, le=20)
    label: Optional[str] = None
    mass: Optional[float] = Field(None, gt=0, description="Mass in kg; adds its weight m g to the facts.")
    fill: Color = "gray!15"

    @model_validator(mode="after")
    def _placement(self) -> "BlockStep":
        if (self.at is None) == (self.on is None):
            raise ValueError(f"give the block either 'at' (its centre) or 'on' (what it rests on){_both_or_none(self.at, self.on)}")
        if self.on is None and self.position is not None:
            raise ValueError("'position' only places a block that is 'on' something")
        return self


def _both_or_none(first, second) -> str:
    return ", not both" if first is not None else ", one of them is needed"


class BallStep(Spec):
    """A small sphere (a point mass), placed by its centre or hanging below a pulley, a ceiling or a point."""

    type: Literal["ball"] = "ball"
    id: Id
    at: Optional[Place] = None
    on: Optional[Id] = Field(None, description="Ground, incline, relief or track it rests on.")
    position: Optional[float] = Field(None, description="Place on what it rests on, as for a block.")
    hang_from: Optional[Id] = Field(None, description="Pulley, ceiling or point it hangs below.")
    side: Literal["left", "right", "center"] = Field(
        "right", description="Below a pulley: the side of the pulley the rope comes down from."
    )
    drop: float = Field(2.0, gt=0, le=30, description="Vertical distance from what it hangs from to its centre.")
    radius: float = Field(0.25, gt=0, le=5)
    label: Optional[str] = None
    label_position: LabelPosition = "right"
    mass: Optional[float] = Field(None, gt=0)
    fill: Color = "gray!45"

    @model_validator(mode="after")
    def _placement(self) -> "BallStep":
        if [self.at, self.on, self.hang_from].count(None) != 2:
            first = self.at or self.on or self.hang_from
            raise ValueError(f"give the ball either 'at' (its centre), 'on' or 'hang_from'{_both_or_none(first, None)}")
        return self


class PulleyStep(Spec):
    """A pulley. 'top_of' an incline puts it just past the top, so that a rope from a block on the slope stays
    parallel to the slope and a mass can hang from its far side."""

    type: Literal["pulley"] = "pulley"
    id: Id
    at: Optional[Place] = Field(None, description="Centre of the pulley.")
    top_of: Optional[Id] = Field(None, description="Incline at whose top the pulley is fixed.")
    mount: Optional[Id] = Field(None, description="Ceiling, wall or point the pulley's strap is fixed to.")
    radius: float = Field(0.4, gt=0, le=5)
    label: Optional[str] = None
    label_position: LabelPosition = "above right"

    @model_validator(mode="after")
    def _placement(self) -> "PulleyStep":
        if (self.at is None) == (self.top_of is None):
            raise ValueError(f"give the pulley either 'at' (its centre) or 'top_of' (an incline){_both_or_none(self.at, self.top_of)}")
        return self


class PivotStep(Spec):
    """A fixed pivot (a hinge), drawn as a small hatched triangle."""

    type: Literal["pivot"] = "pivot"
    id: Id
    at: Place
    label: Optional[str] = None
    label_position: LabelPosition = "above left"


# -------------------------------------------------------------- connectors
class RopeStep(Spec):
    """A rope along a path of objects. It wraps around every pulley on the way, leaving it along a tangent."""

    type: Literal["rope"] = "rope"
    id: Id
    path: List[Id] = Field(..., min_length=2)
    label: Optional[str] = None
    color: Color = "black"


class SpringStep(Spec):
    type: Literal["spring"] = "spring"
    id: Id
    between: Tuple[Id, Id]
    coils: int = Field(8, ge=2, le=40)
    width: float = Field(0.3, gt=0, le=2, description="Width of the coils.")
    label: Optional[str] = None
    stiffness: Optional[float] = Field(None, gt=0, description="Spring constant k in N/m, for the facts.")
    rest_length: Optional[float] = Field(None, gt=0, description="Natural length in metres, for the facts.")
    length_value: Optional[float] = Field(None, gt=0, description="Actual length in metres; the drawn length by default.")


class RodStep(Spec):
    """A rigid rod between two objects, such as the arm of a pendulum."""

    type: Literal["rod"] = "rod"
    id: Id
    between: Tuple[Id, Id]
    label: Optional[str] = None


# ----------------------------------------------------------------- statics
class BeamStep(Spec):
    """A beam between two points. Supports, loads and moments on it are solved for the support reactions."""

    type: Literal["beam"] = "beam"
    id: Id
    between: Tuple[Id, Id] = Field(..., description="Two point ids, the ends of the beam.")
    thickness: float = Field(0.3, ge=0.05, le=1)
    label: Optional[str] = None
    length_value: Optional[float] = Field(
        None, gt=0, description="Real length of the beam (in the length unit); the drawn length by default."
    )
    show_reactions: bool = Field(False, description="Draw the computed support reactions.")


class SupportStep(Spec):
    type: Literal["support"] = "support"
    id: Id
    at: Place = Field(..., description="A point id, or coordinates.")
    kind: Literal["fixed", "pin", "roller"]
    side: Optional[Side] = Field(None, description="Where the ground or wall is. Default: below, or left for 'fixed'.")
    size: float = Field(0.6, gt=0.2, le=3)


class LoadStep(Spec):
    """A distributed load on a beam."""

    type: Literal["load"] = "load"
    id: Id
    beam: Id
    span: Pair = Field((0.0, 1.0), description="Part of the beam loaded, as fractions of its length from its first end.")
    value: Optional[float] = Field(None, gt=0, description="Load per unit length (N/m), downwards.")
    label: Optional[str] = None
    arrows: int = Field(7, ge=2, le=20)
    length: float = Field(0.8, gt=0, le=3)


class MomentStep(Spec):
    type: Literal["moment"] = "moment"
    id: Id
    at: Place = Field(..., description="A point id, or coordinates.")
    direction: Literal["counterclockwise", "clockwise"] = "counterclockwise"
    value: Optional[float] = Field(None, gt=0, description="Size of a couple applied to a beam, in N·m.")
    label: Optional[str] = None
    radius: float = Field(0.5, gt=0.1, le=3)


class DimensionStep(Spec):
    type: Literal["dimension"] = "dimension"
    id: Optional[Id] = None
    between: Tuple[Place, Place]
    text: str
    offset: float = Field(-0.6, ge=-5, le=5, description="Distance from the measured segment; negative is below a "
                          "segment drawn from left to right.")


# ----------------------------------------------------------------- vectors
Direction = Union[float, Literal["up", "down", "left", "right", "normal", "up_slope", "down_slope", "toward"]]
Where = Literal["center", "contact", "top", "bottom", "front", "back", "rope"]


class VectorStep(Spec):
    """A force, velocity or acceleration acting on an object."""

    type: Literal["vector"] = "vector"
    id: Id
    on: Id = Field(..., description="Object the vector acts on.")
    at: Union[Where, Id] = Field("center", description="Application point: a keyword or a point id.")
    fraction: Optional[float] = Field(None, ge=0, le=1, description="On a beam or rod: position from its first end.")
    direction: Direction = Field(..., description="Angle in degrees (0 to the right, 90 up) or a keyword.")
    toward: Optional[Id] = Field(None, description="With direction 'toward': a rope (along the rope) or an object.")
    value: Optional[float] = Field(None, gt=0, description="Size of the vector, e.g. a force in newtons.")
    length: Optional[float] = Field(None, gt=0, le=20, description="Drawn length in centimetres.")
    label: Optional[str] = None
    label_position: Optional[LabelPosition] = None
    kind: Literal["force", "velocity", "acceleration", "other"] = "force"
    color: Optional[Color] = None
    given: bool = Field(False, description="A datum of the exercise: stays drawn with 'statement'.")

    @model_validator(mode="after")
    def _toward(self) -> "VectorStep":
        if (self.direction == "toward") != (self.toward is not None):
            raise ValueError("use direction 'toward' together with 'toward' (a rope or an object id)")
        return self


class ComponentsStep(Spec):
    """The components of a vector along a system of axes (or the x and y directions)."""

    type: Literal["components"] = "components"
    id: Optional[Id] = None
    vector: Id
    axes: Optional[Id] = Field(None, description="Axes id; the horizontal and vertical when omitted.")
    labels: Tuple[str, str] = ("", "")
    construction_lines: bool = True


class AxesStep(Spec):
    type: Literal["axes"] = "axes"
    id: Id
    origin: Union[Id, Pair]
    angle: Optional[float] = Field(None, description="Rotation in degrees; follows the incline under 'origin' by default.")
    labels: Tuple[str, str] = ("x", "y")
    length: float = Field(1.6, gt=0, le=20)
    both_ways: bool = Field(False, description="Draw the negative half of each axis too.")
    draw: Literal["both", "x", "y"] = Field("both", description="Which axes to draw.")


class AngleStep(Spec):
    type: Literal["angle"] = "angle"
    id: Optional[Id] = None
    at: Union[Id, Pair]
    between: Tuple[Union[float, Id], Union[float, Id]] = Field(
        ..., description="Two directions in degrees, or vector ids, from the first to the second counter-clockwise."
    )
    label: Optional[str] = None
    radius: float = Field(0.8, gt=0.1, le=5)
    reference_line: bool = Field(False, description="Dashed line along the first direction (e.g. a vertical).")


class CenterOfMassStep(Spec):
    type: Literal["center_of_mass"] = "center_of_mass"
    id: Optional[Id] = None
    on: Id
    label: str = "G"


class TrajectoryStep(Spec):
    type: Literal["trajectory"] = "trajectory"
    id: Optional[Id] = None
    points: List[Place] = Field(..., min_length=2, description="Coordinates or ids of points.")
    smooth: bool = True
    arrow: bool = True
    color: Color = "blue!70!black"
    dashed: bool = True


class TextStep(Spec):
    type: Literal["text"] = "text"
    id: Optional[Id] = None
    text: str = Field(..., description="Text; math goes between dollars.")
    at: Place
    anchor: Anchor = "center"


# ------------------------------------------------------------------ scenes
class ProjectileStep(Spec):
    """A launch in a uniform gravitational field, computed from the speed and angle and drawn to scale."""

    type: Literal["projectile"] = "projectile"
    id: Id
    speed: float = Field(..., gt=0, description="Launch speed v0 in m/s.")
    angle: float = Field(45, ge=-80, le=89, description="Launch angle with the horizontal, in degrees.")
    height: float = Field(0, ge=0, description="Launch height above the ground, in metres.")
    origin: Pair = (0.0, 0.0)
    width: float = Field(8, gt=2, le=20, description="Largest drawn size, in centimetres.")
    show_axes: bool = True
    axis_labels: Tuple[str, str] = ("x", "y")
    velocity_label: Optional[str] = "\\vec{v}_0"
    angle_label: Optional[str] = "\\alpha"
    apex_label: Optional[str] = "S"
    impact_label: Optional[str] = "P"
    show_gravity: bool = True


class OrbitStep(Spec):
    """A body (planet, moon, star) and a satellite on a circular orbit."""

    type: Literal["orbit"] = "orbit"
    id: Id
    center: Pair = (0.0, 0.0)
    body_radius: float = Field(1.1, gt=0.2, le=10)
    orbit_radius: float = Field(2.4, gt=0.3, le=15)
    body_label: Optional[str] = "Earth"
    body_fill: Color = "blue!25"
    satellite_angle: float = 40.0
    satellite_label: Optional[str] = "S"
    center_label: Optional[str] = "O"
    motion: Literal["none", "counterclockwise", "clockwise"] = "counterclockwise"
    velocity_label: Optional[str] = None
    force_label: Optional[str] = None
    show_radius: bool = Field(False, description="Draw the radius of the orbit.")
    radius_label: str = "r"
    show_body_radius: bool = Field(False, description="Draw the radius of the central body.")
    body_radius_label: str = "R"
    show_altitude: bool = False
    altitude_label: str = "h"
    central_mass: Optional[float] = Field(None, gt=0, description="Mass of the central body in kg, for the facts.")
    orbit_radius_value: Optional[float] = Field(None, gt=0, description="Real orbit radius in metres, for the facts.")

    @model_validator(mode="after")
    def _outside(self) -> "OrbitStep":
        if self.orbit_radius <= self.body_radius:
            raise ValueError("the orbit radius must be larger than the body radius")
        return self


class FluidStep(Spec):
    """An open container partly filled with a liquid."""

    type: Literal["fluid"] = "fluid"
    id: Id
    corner: Pair = Field((0.0, 0.0), description="Bottom left corner of the container.")
    size: Pair = Field((4.0, 3.0), description="Width and height of the container.")
    level: float = Field(2.0, gt=0, description="Height of the liquid above the bottom.")
    label: Optional[str] = None
    fill: Color = "blue!20"
    wavy: bool = True

    @model_validator(mode="after")
    def _level(self) -> "FluidStep":
        if self.size[0] <= 0 or self.size[1] <= 0:
            raise ValueError("the container needs a positive width and height")
        if self.level > self.size[1]:
            raise ValueError("the liquid level is above the top of the container")
        return self


MechanicsStep = Annotated[
    Union[
        GroundStep, CeilingStep, WallStep, InclineStep, ProfileStep, TrackStep, PointStep,
        BlockStep, BallStep, PulleyStep, PivotStep,
        RopeStep, SpringStep, RodStep,
        BeamStep, SupportStep, LoadStep, MomentStep, DimensionStep,
        VectorStep, ComponentsStep, AxesStep, AngleStep, CenterOfMassStep, TrajectoryStep, TextStep,
        ProjectileStep, OrbitStep, FluidStep,
    ],
    Field(discriminator="type"),
]


class MechanicsSpec(FigureSpec):
    statement: bool = Field(False, description=(
        "The figure of an exercise: the forces, the accelerations, their components and the reactions are not drawn. "
        "Velocities, loads and forces with a 'value' on a beam, and vectors marked 'given' stay."))
    config: MechanicsConfig = Field(default_factory=MechanicsConfig)
    steps: List[MechanicsStep] = Field(..., min_length=1)

    _scene: Any = PrivateAttr(None)

    @model_validator(mode="after")
    def _construct(self) -> "MechanicsSpec":
        from .construct import build

        self._scene = build(self)
        return self
