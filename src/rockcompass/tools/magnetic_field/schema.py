"""Specification of the ``magnetic_field`` tool.

One ``scene``, chosen by its ``type``: ``wires`` (long straight parallel
wires, seen end on), ``coils`` (coaxial loops, flat coils and solenoids, cut
along their axis), ``magnets`` (bar and horseshoe magnets) and ``compass``
(the field of a coil added to the Earth's).
"""

from typing import Annotated, Any, List, Literal, Optional, Tuple, Union

from pydantic import Field, model_validator

from .._base import Spec
from .._physics import Label, PhysicsSpec, flatten, renamed

Pair = Tuple[float, float]
LengthUnit = Literal["m", "cm", "mm"]
Direction = Literal["out", "in"]


class FieldPoint(Spec):
    """A point where the field is computed and drawn."""

    at: Pair
    label: Optional[Label] = None

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, name="label", position="at")


class Wire(Spec):
    """A long straight wire across the page."""

    at: Pair = (0.0, 0.0)
    current: Optional[float] = Field(None, gt=0, description="Current, in A.")
    direction: Direction = Field("out", description="Current towards the reader ('out') or away ('in').")
    label: Optional[Label] = None

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, I="current", name="label", position="at")


class WiresShow(Spec):
    field_lines: bool = True
    contributions: bool = Field(True, description="The field of each wire at the points, dashed.")
    forces: bool = Field(False, description="The force between the wires, per metre.")
    currents: bool = Field(True, description="The value of each current.")


class WiresScene(Spec):
    """Long parallel wires seen end on: circular field lines, the field at points, the forces."""

    type: Literal["wires"] = "wires"
    wires: List[Wire] = Field(..., min_length=1, max_length=6)
    points: List[FieldPoint] = Field(default_factory=list, max_length=6)
    x_range: Optional[Pair] = None
    y_range: Optional[Pair] = None
    lines: int = Field(6, ge=2, le=14, description="Number of field lines around the strongest wire.")
    length_unit: LengthUnit = "cm"
    show: WiresShow = Field(default_factory=WiresShow)

    @model_validator(mode="after")
    def _apart(self) -> "WiresScene":
        if len({w.at for w in self.wires}) < len(self.wires):
            raise ValueError("two wires are at the same place")
        return self


class Coil(Spec):
    """A loop, a flat coil (no length) or a solenoid, its axis along x."""

    radius: float = Field(..., gt=0, description="Radius of the turns.")
    length: float = Field(0.0, ge=0, description="Length along the axis: 0 for a loop or a flat coil.")
    turns: int = Field(1, ge=1, le=1000000)
    current: Optional[float] = Field(None, gt=0, description="Current, in A.")
    position: float = Field(0.0, description="Abscissa of its centre on the axis.")
    top_current: Direction = Field("out", description="Current in the upper half of the turns: towards the reader "
                                                      "('out', the field points right) or away ('in', left).")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, R="radius", L="length", N="turns", I="current", direction="top_current")


class CoilsShow(Spec):
    field_lines: bool = True
    faces: bool = Field(True, description="The names of the north and south faces.")
    axis_field: bool = Field(True, description="The field vector at the centre.")
    dimensions: bool = True
    graph: bool = Field(False, description="The curve of B along the axis, under the figure.")


class CoilsScene(Spec):
    """Coaxial coils cut by a plane through their axis: exact field lines and field values."""

    type: Literal["coils"] = "coils"
    coils: List[Coil] = Field(..., min_length=1, max_length=4)
    points: List[FieldPoint] = Field(default_factory=list, max_length=6)
    lines: int = Field(7, ge=2, le=14, description="Field lines through the first coil.")
    core_permeability: Optional[float] = Field(None, gt=1, description="Relative permeability of an iron core that "
                                               "fills a long solenoid; its field is multiplied by it.")
    length_unit: LengthUnit = "cm"
    show: CoilsShow = Field(default_factory=CoilsShow)

    @model_validator(mode="before")
    @classmethod
    def _single(cls, data: Any) -> Any:
        """One coil may be given by its fields."""
        if isinstance(data, dict) and "coils" not in data:
            keys = {"radius", "R", "length", "L", "turns", "N", "current", "I", "top_current", "direction", "position"}
            data = dict(data)
            coil = {k: data.pop(k) for k in list(data) if k in keys}
            if coil:
                data["coils"] = [coil]
        return data


class Magnet(Spec):
    """A bar magnet, or a horseshoe magnet."""

    kind: Literal["bar", "horseshoe"] = "bar"
    at: Pair = Field((0.0, 0.0), description="Its centre, in cm on the figure (between the arms for a horseshoe).")
    angle: float = Field(0.0, description="Direction of its north pole, in degrees from the x axis; for a horseshoe, "
                                          "the direction it opens to (north arm on the left of that direction).")
    length: float = Field(4.0, gt=0, le=20, description="Length, in cm.")
    width: float = Field(1.1, gt=0, le=10, description="Width of a bar or of an arm, in cm.")
    gap: float = Field(2.2, gt=0, le=10, description="Horseshoe: distance between the arms, in cm.")
    strength: float = Field(1.0, gt=0, description="Relative strength.")


class MagnetsShow(Spec):
    field_lines: bool = True
    pole_names: bool = True


class MagnetsScene(Spec):
    """Bar and horseshoe magnets, their field lines and compass needles."""

    type: Literal["magnets"] = "magnets"
    magnets: List[Magnet] = Field(..., min_length=1, max_length=4)
    needles: List[Pair] = Field(default_factory=list, max_length=20, description="Places of compass needles, in cm.")
    points: List[FieldPoint] = Field(default_factory=list, max_length=6)
    lines: int = Field(14, ge=4, le=40, description="Field lines of the strongest north pole.")
    x_range: Optional[Pair] = None
    y_range: Optional[Pair] = None
    show: MagnetsShow = Field(default_factory=MagnetsShow)


class CompassScene(Spec):
    """A compass at the centre of a coil: the coil's field added to the Earth's horizontal component."""

    type: Literal["compass"] = "compass"
    earth_field: float = Field(2.0e-5, gt=0, description="Horizontal component of the Earth's field, in T.")
    coil_field: Optional[float] = Field(None, gt=0, description="Field of the coil at the compass, in T.")
    turns: Optional[int] = Field(None, ge=1, description="Or the coil: its turns,")
    current: Optional[float] = Field(None, gt=0, description="its current in A,")
    radius: Optional[float] = Field(None, gt=0, description="and its radius (flat coil),")
    length: Optional[float] = Field(None, gt=0, description="or its length (long solenoid).")
    deviation: Optional[float] = Field(None, gt=0, lt=90, description="Or the angle turned by the needle, in degrees; "
                                       "the coil's field is then computed.")
    coil_direction: Literal["east", "west"] = "east"
    length_unit: LengthUnit = "cm"

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, B_H="earth_field", N="turns", I="current", R="radius", L="length", theta="deviation",
                       alpha="deviation")


Scene = Annotated[Union[WiresScene, CoilsScene, MagnetsScene, CompassScene], Field(discriminator="type")]

_KINDS = {"wire": "wires", "straight_wire": "wires", "parallel_wires": "wires", "solenoid": "coils", "coil": "coils",
          "loop": "coils", "helmholtz": "coils", "magnet": "magnets", "bar_magnet": "magnets",
          "horseshoe": "magnets", "earth": "compass", "tangent_galvanometer": "compass"}


def _guess(data: dict) -> Optional[str]:
    for key, kind in (("wires", "wires"), ("coils", "coils"), ("magnets", "magnets"), ("earth_field", "compass")):
        if key in data:
            return kind
    return None


class MagneticFieldSpec(PhysicsSpec):
    """Magnetic fields of wires, coils and magnets."""

    scene: Scene

    @model_validator(mode="before")
    @classmethod
    def _flat(cls, data: Any) -> Any:
        return flatten(cls, data, _KINDS, _guess)
