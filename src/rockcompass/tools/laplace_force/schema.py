"""Specification of the ``laplace_force`` tool: the force of a magnetic field on a current.

One ``scene``, chosen by its ``type``: ``rails`` (a rod on two rails, seen
from above), ``inclined_rails`` (seen from the side), ``hanging_rod``,
``pivoted_rod``, ``barlow_wheel``, ``coil`` (the couple on a frame),
``balance`` (Cotton's balance) and ``parallel_conductors``.
"""

import math
from typing import Annotated, Any, Literal, Optional, Union

from pydantic import Field, model_validator

from .._physics import LENGTH, Completion, PhysicsSpec, flatten, renamed
from .._units import Measured

LengthUnit = Literal["m", "cm", "mm"]
Direction = Literal["out", "in"]


class _Base(Measured):
    current: Optional[float] = Field(None, gt=0, description="Current I, in A.")
    field: Optional[float] = Field(None, gt=0, description="Magnetic field B, in T.")
    length_unit: LengthUnit = "cm"

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, I="current", B="field", L="length", l="length", m="mass", alpha="angle", theta="angle",
                       R="radius", N="turns", d="distance")


class RailsScene(_Base):
    """A rod free to move on two horizontal rails joined to a generator, seen from above."""

    type: Literal["rails"] = "rails"
    length: Optional[float] = Field(None, gt=0, description="Distance between the rails.")
    direction: Direction = Field("out", description="B towards the reader or away.")
    current_direction: Literal["up", "down"] = Field("down", description="Direction of the current in the rod.")
    mass: Optional[float] = Field(None, gt=0, description="Mass of the rod in kg: its acceleration is computed.")
    friction: float = Field(0.0, ge=0, description="Friction force on the rod, in N.")
    distance: Optional[float] = Field(None, gt=0, description="Distance travelled from rest: work, time, final speed.")
    force: Optional[float] = Field(None, gt=0, description="The Laplace force in N, given instead of the current, the "
                                                           "field or the length, which is then computed.")
    emf: Optional[float] = Field(None, gt=0, description="Emf of the generator, in V.")
    resistance: Optional[float] = Field(None, gt=0, description="Resistance of the circuit, in ohms: I = E / R.")

    @model_validator(mode="before")
    @classmethod
    def _rail_aliases(cls, data: Any) -> Any:
        if isinstance(data, dict) and "R" in data and "resistance" not in data:
            data = dict(data)
            data["resistance"] = data.pop("R")
        return renamed(data, E="emf", f="friction", F="force")

    def complete(self, found: Completion) -> None:
        """F = I L B."""
        if self.force is None:
            return
        unit = LENGTH[self.length_unit]
        current = self.emf / self.resistance if self.current is None and self.emf and self.resistance else self.current
        parts = {"current": current, "field": self.field, "length": self.length and self.length * unit}
        missing = [name for name, x in parts.items() if x is None]
        found.give("F", self.force, "N")
        if not missing:
            found.agree("F", math.prod(parts.values()), self.force, "N")
        elif len(missing) == 1:
            x = self.force / math.prod(v for v in parts.values() if v is not None)
            symbol, scale, si = {"current": ("I", 1.0, "A"), "field": ("B", 1.0, "T"),
                                 "length": ("L", unit, self.length_unit)}[missing[0]]
            found.derive(missing[0], x / scale, symbol, x / scale, si)


class InclinedRailsScene(_Base):
    """A rod held on inclined rails by the Laplace force, seen from the side."""

    type: Literal["inclined_rails"] = "inclined_rails"
    length: Optional[float] = Field(None, gt=0, description="Length of the rod in the field.")
    mass: Optional[float] = Field(None, gt=0, description="Mass of the rod, in kg.")
    angle: float = Field(20.0, gt=0, lt=80, description="Slope of the rails, in degrees.")
    field_orientation: Literal["vertical", "perpendicular"] = Field(
        "vertical", description="B vertical, or at right angles to the rails.")
    g: float = Field(9.8, gt=0)


class HangingRodScene(_Base):
    """A horizontal rod hung from two threads or leads, seen end on, in a vertical field."""

    type: Literal["hanging_rod"] = "hanging_rod"
    length: Optional[float] = Field(None, gt=0, description="Length of the rod in the field.")
    mass: Optional[float] = Field(None, gt=0, description="Mass of the rod, in kg.")
    field_direction: Literal["up", "down"] = "up"
    current_direction: Direction = Field("in", description="Current in the rod, towards the reader or away.")
    angle: Optional[float] = Field(None, gt=0, lt=85, description="Measured angle, in degrees: the missing one of "
                                                                  "current, field and mass is computed.")
    g: float = Field(9.8, gt=0)


class PivotedRodScene(_Base):
    """A vertical rod that turns around its top O, its foot in mercury, in a horizontal band of field."""

    type: Literal["pivoted_rod"] = "pivoted_rod"
    length: Optional[float] = Field(None, gt=0, description="Length of the rod.")
    band_top: Optional[float] = Field(None, ge=0, description="Depth of the top of the field band below O.")
    band_height: Optional[float] = Field(None, gt=0, description="Height of the field band.")
    mass: Optional[float] = Field(None, gt=0, description="Mass of the rod, in kg.")
    direction: Direction = "out"
    current_direction: Literal["up", "down"] = "down"
    g: float = Field(9.8, gt=0)


class BarlowScene(_Base):
    """Barlow's wheel: a conducting disc in a field, the current from its axle to its rim."""

    type: Literal["barlow_wheel"] = "barlow_wheel"
    radius: Optional[float] = Field(None, gt=0, description="Radius of the wheel.")
    direction: Direction = "out"
    current_direction: Literal["down", "up"] = Field("down", description="From the axle to the mercury, or back.")
    speed_rpm: Optional[float] = Field(None, gt=0, description="Speed in turns per minute: power, induced emf.")


class CoilScene(_Base):
    """The couple of the Laplace forces on a rectangular coil, seen along its axis of rotation."""

    type: Literal["coil"] = "coil"
    turns: int = Field(1, ge=1)
    height: Optional[float] = Field(None, gt=0, description="Length of the sides that cut the field.")
    coil_width: Optional[float] = Field(None, gt=0, description="Distance between those sides.")
    angle: float = Field(50.0, ge=0, le=180, description="Angle between B and the normal of the coil, in degrees.")
    radial_field: bool = Field(False, description="A moving coil meter: curved poles and an iron core, the field "
                                                  "always in the plane of the coil.")
    torsion_constant: Optional[float] = Field(None, gt=0, description="Torsion constant of the spring, in N m/rad: "
                                                                      "the angle turned by the coil is computed.")

    @model_validator(mode="before")
    @classmethod
    def _coil_aliases(cls, data: Any) -> Any:
        return renamed(data, C="torsion_constant", a="height", b="coil_width", length="height")


class BalanceScene(_Base):
    """Cotton's balance: a mass balances the force on a short conductor."""

    type: Literal["balance"] = "balance"
    length: Optional[float] = Field(None, gt=0, description="Length of the conductor in the field.")
    mass: Optional[float] = Field(None, gt=0, description="Mass on the pan, in kg.")
    arm_field: float = Field(1.0, gt=0, description="Arm on the side of the conductor.")
    arm_mass: float = Field(1.0, gt=0, description="Arm on the side of the pan.")
    direction: Direction = "out"
    g: float = Field(9.8, gt=0)


class ConductorsScene(Measured):
    """Two long parallel conductors that attract or repel each other."""

    type: Literal["parallel_conductors"] = "parallel_conductors"
    current_1: Optional[float] = Field(None, gt=0, description="Current in the first conductor, in A.")
    current_2: Optional[float] = Field(None, gt=0, description="Current in the second conductor, in A.")
    distance: Optional[float] = Field(None, gt=0, description="Distance between them.")
    length: Optional[float] = Field(None, gt=0, description="Length considered; one metre when omitted.")
    same_direction: bool = True
    length_unit: LengthUnit = "cm"

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, I1="current_1", I2="current_2", d="distance", L="length")


Scene = Annotated[Union[RailsScene, InclinedRailsScene, HangingRodScene, PivotedRodScene, BarlowScene, CoilScene,
                        BalanceScene, ConductorsScene], Field(discriminator="type")]

_KINDS = {"rod_on_rails": "rails", "incline": "inclined_rails", "inclined_plane": "inclined_rails",
          "suspended_rod": "hanging_rod", "swing": "hanging_rod", "barlow": "barlow_wheel", "frame": "coil",
          "galvanometer": "coil", "motor": "coil", "torque": "coil", "cotton_balance": "balance",
          "cotton": "balance", "parallel_wires": "parallel_conductors", "ampere": "parallel_conductors",
          "conductors": "parallel_conductors", "wires": "parallel_conductors", "two_wires": "parallel_conductors"}


class LaplaceForceSpec(PhysicsSpec):
    """The force of a magnetic field on a current."""

    scene: Scene

    @model_validator(mode="before")
    @classmethod
    def _flat(cls, data: Any) -> Any:
        return flatten(cls, data, _KINDS)
