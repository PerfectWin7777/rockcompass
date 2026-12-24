"""Specification of the ``induction`` tool: electromagnetic induction.

One ``scene``, chosen by its ``type``: ``moving_rod`` (a rod on rails),
``magnet_coil`` (Lenz's law), ``moving_loop`` (a frame that crosses a field
region), ``rotating_coil`` (the alternator), ``changing_field`` (a coil in a
field that varies), ``self_induction`` (a coil whose current varies) and
``transformer``.
"""

import math
from typing import Annotated, Any, List, Literal, Optional, Tuple, Union

from pydantic import Field, model_validator

from .._physics import LENGTH, Completion, PhysicsSpec, flatten, renamed
from .._units import Measured

LengthUnit = Literal["m", "cm", "mm"]
AreaUnit = Literal["m2", "cm2", "mm2"]
Direction = Literal["out", "in"]


class _Base(Measured):
    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, B="field", N="turns", v="speed", R="resistance", S="area", L="length", l="length",
                       m="mass", F="pulling_force")


class MovingRodScene(_Base):
    """A rod pulled along two rails joined by a resistor, seen from above."""

    type: Literal["moving_rod"] = "moving_rod"
    field: Optional[float] = Field(None, gt=0, description="B, in T.")
    length: Optional[float] = Field(None, gt=0, description="Distance between the rails.")
    length_unit: LengthUnit = "cm"
    speed: Optional[float] = Field(None, gt=0, description="Constant speed of the rod, in m/s.")
    resistance: Optional[float] = Field(None, gt=0, description="Resistance of the circuit, in ohms.")
    direction: Direction = Field("out", description="B towards the reader or away.")
    motion: Literal["right", "left"] = "right"
    mass: Optional[float] = Field(None, gt=0, description="Mass of the rod in kg: time constant of the braking.")
    emf: Optional[float] = Field(None, gt=0, description="Size of the induced emf in V, given instead of the speed, the "
                                                         "field or the length, which is then computed.")
    pulling_force: Optional[float] = Field(None, gt=0, description="Constant pulling force in N, instead of the "
                                                                   "speed: the limit speed is computed.")
    open_circuit: bool = Field(False, description="A voltmeter instead of the resistor: an emf, no current.")

    def complete(self, found: Completion) -> None:
        """|e| = B L v."""
        if self.emf is None:
            return
        unit = LENGTH[self.length_unit]
        parts = {"field": self.field, "length": self.length and self.length * unit, "speed": self.speed}
        missing = [name for name, x in parts.items() if x is None]
        found.give("e", self.emf, "V")
        if not missing:
            found.agree("e", math.prod(parts.values()), self.emf, "V")
        elif len(missing) == 1:
            x = self.emf / math.prod(v for v in parts.values() if v is not None)
            symbol, scale, name = {"field": ("B", 1.0, "T"), "length": ("L", unit, self.length_unit),
                                   "speed": ("v", 1.0, "m/s")}[missing[0]]
            found.derive(missing[0], x / scale, symbol, x / scale, name)


class MagnetCoilScene(_Base):
    """A magnet moved towards or away from a coil joined to a galvanometer."""

    type: Literal["magnet_coil"] = "magnet_coil"
    pole: Literal["N", "S"] = Field("N", description="Pole that faces the coil.")
    motion: Literal["towards", "away", "still"] = "towards"
    turns: Optional[int] = Field(None, ge=1, le=100000)
    flux_change: Optional[float] = Field(None, description="Change of the flux through one turn, in Wb.")
    duration: Optional[float] = Field(None, gt=0, description="Duration of that change, in s: the mean emf is "
                                                              "computed.")
    resistance: Optional[float] = Field(None, gt=0)


class MovingLoopScene(_Base):
    """A rectangular frame that crosses a region of uniform field at constant speed."""

    type: Literal["moving_loop"] = "moving_loop"
    field: Optional[float] = Field(None, gt=0, description="B, in T.")
    loop_width: float = Field(4.0, gt=0, description="Side along the motion.")
    loop_height: float = Field(3.0, gt=0, description="Side that cuts the field.")
    region: float = Field(10.0, gt=0, description="Width of the field region along the motion.")
    length_unit: LengthUnit = "cm"
    speed: Optional[float] = Field(None, gt=0, description="Speed, in m/s.")
    turns: int = Field(1, ge=1)
    resistance: Optional[float] = Field(None, gt=0, description="In ohms: the current is drawn too.")
    direction: Direction = "in"
    graphs: bool = Field(True, description="Flux, emf (and current) against time below the setup.")

    @model_validator(mode="before")
    @classmethod
    def _loop_aliases(cls, data: Any) -> Any:
        return renamed(data, a="loop_width", b="loop_height", D="region", strip="region")


class RotatingCoilScene(_Base):
    """A coil that turns in a uniform field: the alternator, seen along its axis, with its flux and emf."""

    type: Literal["rotating_coil"] = "rotating_coil"
    field: Optional[float] = Field(None, gt=0, description="B, in T.")
    turns: int = Field(1, ge=1)
    area: Optional[float] = Field(None, gt=0, description="Area of one turn.")
    area_unit: AreaUnit = "cm2"
    speed_rpm: Optional[float] = Field(None, gt=0, description="Speed in turns per minute.")
    frequency: Optional[float] = Field(None, gt=0, description="Or the frequency, in Hz.")
    angle: float = Field(35.0, ge=0, lt=360, description="Angle between B and the normal in the drawing, in degrees.")
    initial_angle: float = Field(0.0, ge=0, lt=360, description="That angle at t = 0, for the graphs.")
    resistance: Optional[float] = Field(None, gt=0, description="Resistance of the circuit: current and power.")
    graphs: bool = True
    view: Literal["both", "drawing", "graph"] = Field("both", description="The machine and the curves, or one of them.")

    @model_validator(mode="before")
    @classmethod
    def _coil_aliases(cls, data: Any) -> Any:
        return renamed(data, f="frequency", rpm="speed_rpm", theta="angle")


class ChangingFieldScene(_Base):
    """A coil in a field that varies by straight pieces: B(t), then e(t)."""

    type: Literal["changing_field"] = "changing_field"
    points: List[Tuple[float, float]] = Field(..., min_length=2, max_length=40, description="[t, B] points, joined by "
                                                                                           "straight lines.")
    quantity: Literal["field", "flux"] = Field("field", description="'flux': the points are [t, flux through one turn], "
                                                                    "in Wb; no area is needed.")
    time_unit: Literal["s", "ms", "us"] = "s"
    field_unit: Literal["T", "mT"] = "T"
    turns: int = Field(1, ge=1)
    area: Optional[float] = Field(None, gt=0, description="Area of one turn.")
    area_unit: AreaUnit = "cm2"
    angle: float = Field(0.0, ge=0, le=180, description="Angle between B and the normal, in degrees.")
    resistance: Optional[float] = Field(None, gt=0)
    show_flux: bool = False

    @classmethod
    def units_for(cls, data: Any) -> dict:
        return {"points": (data.get("time_unit", "s"), "Wb" if data.get("quantity") == "flux" else data.get("field_unit", "T"))}

    @model_validator(mode="after")
    def _area(self) -> "ChangingFieldScene":
        if self.area is None and self.quantity == "field":
            raise ValueError("'area' is missing; or set 'quantity' to 'flux' when the points are values of the flux")
        return self


class SelfInductionScene(_Base):
    """An inductor whose current varies by straight pieces: i(t), then e(t) = -L di/dt or u(t) = r i + L di/dt."""

    type: Literal["self_induction"] = "self_induction"
    points: List[Tuple[float, float]] = Field(..., min_length=2, max_length=40, description="[t, i] points.")
    time_unit: Literal["s", "ms", "us"] = "ms"
    current_unit: Literal["A", "mA"] = "A"
    inductance: float = Field(..., gt=0, description="In H.")
    resistance: float = Field(0.0, ge=0, description="Resistance of the coil, in ohms.")
    quantity: Literal["emf", "voltage"] = Field("emf", description="Curve drawn: e = -L di/dt, or the voltage "
                                                                   "u = r i + L di/dt.")

    @model_validator(mode="before")
    @classmethod
    def _self_aliases(cls, data: Any) -> Any:
        return renamed(data, L="inductance", r="resistance")

    @classmethod
    def units_for(cls, data: Any) -> dict:
        return {"points": (data.get("time_unit", "ms"), data.get("current_unit", "A"))}


class TransformerScene(Measured):
    """A transformer: iron core, two windings, source and load."""

    type: Literal["transformer"] = "transformer"
    primary_turns: Optional[int] = Field(None, ge=1)
    secondary_turns: Optional[int] = Field(None, ge=1)
    primary_voltage: Optional[float] = Field(None, gt=0, description="RMS value, in V.")
    secondary_voltage: Optional[float] = Field(None, gt=0, description="RMS value, in V.")
    load: Optional[float] = Field(None, gt=0, description="Resistance of the load, in ohms.")
    secondary_current: Optional[float] = Field(None, gt=0, description="RMS value, in A.")
    efficiency: float = Field(1.0, gt=0, le=1, description="P2 / P1.")
    power_factor: float = Field(1.0, gt=0, le=1, description="cos(phi), taken equal on both sides.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, N1="primary_turns", N2="secondary_turns", U1="primary_voltage", U2="secondary_voltage",
                       I2="secondary_current", R="load", eta="efficiency")


Scene = Annotated[Union[MovingRodScene, MagnetCoilScene, MovingLoopScene, RotatingCoilScene, ChangingFieldScene,
                        SelfInductionScene, TransformerScene], Field(discriminator="type")]

_KINDS = {"rod": "moving_rod", "rails": "moving_rod", "rod_on_rails": "moving_rod", "lenz": "magnet_coil",
          "magnet_and_coil": "magnet_coil", "loop": "moving_loop", "frame": "moving_loop", "alternator": "rotating_coil",
          "generator": "rotating_coil", "changing_flux": "changing_field", "flux_graph": "changing_field", "flux": "changing_field", "inductor": "self_induction"}


class InductionSpec(PhysicsSpec):
    """Electromagnetic induction."""

    scene: Scene

    @model_validator(mode="before")
    @classmethod
    def _flat(cls, data: Any) -> Any:
        return flatten(cls, data, _KINDS)
