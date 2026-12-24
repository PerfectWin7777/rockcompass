"""Specification of the ``magnetic_field`` tool.

One ``scene``, chosen by its ``type``: ``wires`` (long straight parallel
wires, seen end on), ``coils`` (coaxial loops, flat coils and solenoids, cut
along their axis), ``magnets`` (bar and horseshoe magnets) and ``compass``
(the field of a coil added to the Earth's).
"""

import math
from typing import Annotated, Any, List, Literal, Optional, Tuple, Union

from pydantic import Field, model_validator

from ...errors import SpecError
from .._physics import LENGTH, MU_0, Completion, Label, PhysicsSpec, flatten, renamed
from .._units import Measured

Pair = Tuple[float, float]
LengthUnit = Literal["m", "cm", "mm"]
Direction = Literal["out", "in"]


class FieldPoint(Measured):
    """A point where the field is computed and drawn."""

    at: Pair
    label: Optional[Label] = None

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, name="label", position="at")


class Wire(Measured):
    """A long straight wire across the page."""

    at: Pair = (0.0, 0.0)
    current: Optional[float] = Field(None, gt=0, description="Current, in A.")
    direction: Direction = Field("out", description="Current towards the reader ('out') or away ('in').")
    label: Optional[Label] = None

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, I="current", name="label", position="at")


class WiresShow(Measured):
    field_lines: bool = True
    contributions: bool = Field(True, description="The field of each wire at the points, dashed.")
    forces: bool = Field(False, description="The force between the wires, per metre.")
    currents: bool = Field(True, description="The value of each current.")


class WiresScene(Measured):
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


class Coil(Measured):
    """A loop, a flat coil (no length) or a solenoid, its axis along x."""

    radius: float = Field(..., gt=0, description="Radius of the turns.")
    length: float = Field(0.0, ge=0, description="Length along the axis: 0 for a loop or a flat coil.")
    turns: Optional[int] = Field(1, ge=1, le=1000000)
    current: Optional[float] = Field(None, gt=0, description="Current, in A.")
    position: float = Field(0.0, description="Abscissa of its centre on the axis.")
    top_current: Direction = Field("out", description="Current in the upper half of the turns: towards the reader "
                                                      "('out', the field points right) or away ('in', left).")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, R="radius", L="length", N="turns", I="current", direction="top_current")


class CoilsShow(Measured):
    field_lines: bool = True
    faces: bool = Field(True, description="The names of the north and south faces.")
    axis_field: bool = Field(True, description="The field vector at the centre.")
    dimensions: bool = True
    graph: bool = Field(False, description="The curve of B along the axis, under the figure.")


class CoilsScene(Measured):
    """Coaxial coils cut by a plane through their axis: exact field lines and field values."""

    type: Literal["coils"] = "coils"
    coils: List[Coil] = Field(..., min_length=1, max_length=4)
    points: List[FieldPoint] = Field(default_factory=list, max_length=6)
    field: Optional[float] = Field(None, gt=0, description="Field wanted at the centre, in T: what is missing of one "
                                                           "coil, its turns or its current, is computed.")
    view: Literal["field", "graph", "both"] = Field("field", description="The coils and their field, the curve of B "
                                                                          "along the axis, or both.")
    lines: int = Field(7, ge=2, le=14, description="Field lines through the first coil.")
    formula: Literal["auto", "long", "exact"] = Field("auto", description=(
        "Field at the centre of a solenoid: 'long' for the school formula mu0 N I / L, 'exact' for the one with its "
        "radius, mu0 N I / sqrt(L^2 + 4 R^2). By default the first when L is at least 10 R (they differ by less than "
        "2 %). The one used is written with the results."))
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
        return renamed(data, B="field")

    @model_validator(mode="after")
    def _turns(self) -> "CoilsScene":
        if self.field is None and any(c.turns is None for c in self.coils):
            raise ValueError("the turns of a coil are missing: give 'turns', or 'field' (B wanted at the centre) and "
                             "they are computed")
        return self

    @model_validator(mode="after")
    def _formula(self) -> "CoilsScene":
        if self.formula == "long":
            if len(self.coils) > 1 or self.points or self.view != "field" or self.show.graph:
                raise ValueError("formula 'long' gives one field for the whole inside of one solenoid: leave it out with "
                                 "several coils, with points or with the graph, whose values are exact")
            if not self.coils[0].length:
                raise ValueError("formula 'long' is for a solenoid: give its length")
        return self

    @property
    def used(self) -> str:
        """The formula of the field at the centre of a single coil: flat, long or exact."""
        c = self.coils[0]
        if not c.length:
            return "flat"
        if self.formula != "auto":
            return self.formula
        whole = bool(self.points) or self.view != "field" or self.show.graph               # exact values beside it
        return "exact" if whole or (c.length < 10 * c.radius and not self.core_permeability) else "long"

    def per_ampere_turn(self, formula: str) -> float:
        """Field at the centre of the first coil for N I = 1 A."""
        c = self.coils[0]
        size = {"flat": 2 * c.radius, "long": c.length, "exact": math.hypot(c.length, 2 * c.radius)}[formula]
        return MU_0 / (size * LENGTH[self.length_unit]) * (self.core_permeability or 1.0)

    def complete(self, found: Completion) -> None:
        """B is proportional to N I."""
        c = self.coils[0]
        if self.field is None:
            return
        if len(self.coils) > 1:
            raise SpecError("'field' is the field wanted from one coil: leave it out with several coils")
        one = self.per_ampere_turn(self.used)
        found.give("B", self.field, "T")
        if c.current is None:
            if c.turns is None:
                raise SpecError("Missing data: give the turns of the coil or its current, and the other is computed.")
            current = self.field / (one * c.turns)
            found.derive("coils", [c.model_copy(update={"current": current})], "I", current, "A")
        elif c.turns in (None, 1):
            turns = max(1, round(self.field / (one * c.current)))
            found.derive("coils", [c.model_copy(update={"turns": turns})], "N", turns, "")
        else:                                              # given by either formula of a solenoid
            known = [self.per_ampere_turn(f) * c.turns * c.current for f in (("long", "exact") if c.length else ("flat",))]
            found.agree("B", min(known, key=lambda x: abs(x - self.field)), self.field, "T")


class Magnet(Measured):
    """A bar magnet, or a horseshoe magnet."""

    kind: Literal["bar", "horseshoe"] = "bar"
    at: Pair = Field((0.0, 0.0), description="Its centre, in cm on the figure (between the arms for a horseshoe).")
    angle: float = Field(0.0, description="Direction of its north pole, in degrees from the x axis; for a horseshoe, "
                                          "the direction it opens to (north arm on the left of that direction).")
    length: float = Field(4.0, gt=0, le=20, description="Length, in cm.")
    width: float = Field(1.1, gt=0, le=10, description="Width of a bar or of an arm, in cm.")
    gap: float = Field(2.2, gt=0, le=10, description="Horseshoe: distance between the arms, in cm.")
    strength: float = Field(1.0, gt=0, description="Relative strength.")


class MagnetsShow(Measured):
    field_lines: bool = True
    pole_names: bool = True


class MagnetsScene(Measured):
    """Bar and horseshoe magnets, their field lines and compass needles."""

    type: Literal["magnets"] = "magnets"
    magnets: List[Magnet] = Field(..., min_length=1, max_length=4)
    needles: List[Pair] = Field(default_factory=list, max_length=20, description="Places of compass needles, in cm.")
    points: List[FieldPoint] = Field(default_factory=list, max_length=6)
    lines: int = Field(14, ge=4, le=40, description="Field lines of the strongest north pole.")
    x_range: Optional[Pair] = None
    y_range: Optional[Pair] = None
    show: MagnetsShow = Field(default_factory=MagnetsShow)


class CompassScene(Measured):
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

    def complete(self, found: Completion) -> None:
        """The current that turns the needle by the angle given."""
        if self.deviation is None or self.current is not None or self.coil_field is not None or self.turns is None:
            return
        size = self.length if self.length else 2 * self.radius if self.radius else None
        if size:
            current = self.earth_field * math.tan(math.radians(self.deviation)) * size * LENGTH[self.length_unit] / (
                MU_0 * self.turns)
            found.derive("current", current, "I", current, "A")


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
