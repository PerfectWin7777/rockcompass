"""Specification of the ``charged_particle`` tool.

One ``scene``, chosen by its ``type``: ``deflection`` (between two charged
plates, then to a screen), ``magnetic`` (circle in a uniform magnetic field),
``spectrograph``, ``velocity_selector`` (crossed fields), ``cyclotron`` and
``hall`` (Hall effect in a plate).
"""

import math
from typing import Annotated, Any, List, Literal, Optional, Union

from pydantic import Field, model_validator

from .._physics import E_CHARGE, LENGTH, Completion, Label, Particle, PhysicsSpec, flatten, renamed
from .._units import Measured

LengthUnit = Literal["m", "cm", "mm", "um"]
Direction = Literal["out", "in"]


def _named(name: str) -> Any:
    return lambda: Particle(name=name)


class DeflectionShow(Measured):
    trajectory: bool = True
    field: bool = True
    force: bool = True
    exit_angle: bool = True
    deflections: bool = Field(True, description="The deflection at the exit and on the screen.")
    exit_velocity: bool = Field(False, description="The velocity at the exit and its components.")
    axes: bool = Field(False, description="The axes Ox and Oy.")


class DeflectionScene(Measured):
    """A charged particle between two parallel plates, then in a straight line to a screen."""

    type: Literal["deflection"] = "deflection"
    particle: Particle = Field(default_factory=_named("electron"))
    speed: Optional[float] = Field(None, gt=0, description="Speed v0 at the entrance, in m/s.")
    accelerating_voltage: Optional[float] = Field(None, gt=0, description="Or the voltage that accelerated the "
                                                                          "particle from rest, in V.")
    voltage: Optional[float] = Field(None, gt=0, description="Voltage U between the plates, in V.")
    gap: Optional[float] = Field(None, gt=0, description="Distance d between the plates.")
    length: Optional[float] = Field(None, gt=0, description="Length L of the plates.")
    screen_distance: Optional[float] = Field(None, ge=0, description="Distance D from the end of the plates to the "
                                                                     "screen; no screen when omitted.")
    screen: Optional[bool] = Field(None, description="Draw a screen (a qualitative figure without distances). Drawn by itself "
                                                     "when 'show.deflections' is asked for in a qualitative figure.")
    positive_plate: Optional[Literal["top", "bottom"]] = Field(
        None, description="Which plate is positive: 'top' when omitted, or what deviation asks for.")
    deviation: Optional[Literal["up", "down"]] = Field(
        None, description="Where the particle is deflected, given instead of positive_plate, which follows from the sign "
                          "of its charge.")
    enters_from: Literal["left", "right"] = Field("left", description="Side of the page the particle comes from.")
    height_scale: Optional[float] = Field(None, ge=0.2, le=20, description="How much more the heights are enlarged than "
                                                                           "the lengths; chosen by the tool when omitted.")
    gun: bool = Field(False, description="Draw the plates that accelerate the particle.")
    length_unit: LengthUnit = "cm"
    show: DeflectionShow = Field(default_factory=DeflectionShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, v0="speed", U="voltage", d="gap", L="length", D="screen_distance",
                       U0="accelerating_voltage")

    @model_validator(mode="after")
    def _senses(self) -> "DeflectionScene":
        """The particle goes to the plate of the other sign."""
        if self.deviation is not None:
            plate = "top" if (self.deviation == "up") == (self.particle.q < 0) else "bottom"
            if self.positive_plate not in (None, plate):
                raise ValueError(f"this particle goes {self.deviation} when the {plate} plate is the positive one: leave "
                                 "positive_plate out, or change it")
            self.positive_plate = plate
        elif self.positive_plate is None:
            self.positive_plate = "top"
        return self


class MagneticShow(Measured):
    trajectory: bool = True
    vectors: bool = Field(True, description="The velocity and the force at a few points.")
    radius: bool = True
    center: bool = True


class MagneticScene(Measured):
    """A charged particle entering a uniform magnetic field at right angles to it."""

    type: Literal["magnetic"] = "magnetic"
    particle: Particle = Field(default_factory=_named("proton"))
    speed: Optional[float] = Field(None, gt=0, description="Speed in m/s.")
    accelerating_voltage: Optional[float] = Field(None, gt=0, description="Or the accelerating voltage, in V.")
    radius: Optional[float] = Field(None, gt=0, description="Or the radius of the circle; then the speed (or the "
                                                            "field, when the speed is given) is computed.")
    field: Optional[float] = Field(None, gt=0, description="Magnetic field B, in T.")
    direction: Direction = Field("out", description="B towards the reader (dots) or away (crosses).")
    region: Literal["plane", "half_plane", "strip"] = Field(
        "half_plane", description="Where the field is: everywhere (a full circle), beyond a boundary (a half turn) "
                                  "or in a strip of given width (a deviation).")
    strip_width: Optional[float] = Field(None, gt=0, description="Width of the strip, in the length unit.")
    screen_distance: Optional[float] = Field(None, gt=0, description="Strip: distance from its entrance to a screen; "
                                                                     "the magnetic deflection on it is computed.")
    length_unit: LengthUnit = "cm"
    show: MagneticShow = Field(default_factory=MagneticShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, v="speed", v0="speed", B="field", U="accelerating_voltage", R="radius", D="screen_distance")

    @model_validator(mode="after")
    def _strip(self) -> "MagneticScene":
        if self.region == "strip" and self.strip_width is None:
            raise ValueError("a 'strip' region needs its 'strip_width'")
        return self


class SpectrographShow(Measured):
    trajectories: bool = True
    impacts: bool = Field(True, description="The impacts and their distances to the slit.")
    source: bool = Field(True, description="The ion source and the accelerating voltage.")


class SpectrographScene(Measured):
    """Ions accelerated by a voltage, then sorted on half circles by a magnetic field (Dempster)."""

    type: Literal["spectrograph"] = "spectrograph"
    ions: List[Particle] = Field(..., min_length=1, max_length=4)
    accelerating_voltage: Optional[float] = Field(None, gt=0, description="Voltage between the source and the slit, V.")
    speed: Optional[float] = Field(None, gt=0, description="Or one speed for every ion (after a velocity filter), m/s.")
    field: Optional[float] = Field(None, gt=0, description="Magnetic field B, in T.")
    direction: Optional[Direction] = Field(None, description="Direction of B; chosen so that the ions turn to the "
                                                             "right when omitted.")
    length_unit: LengthUnit = "cm"
    show: SpectrographShow = Field(default_factory=SpectrographShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, U="accelerating_voltage", B="field", isotopes="ions", particles="ions", v="speed")

    @model_validator(mode="after")
    def _signs(self) -> "SpectrographScene":
        if len({i.q > 0 for i in self.ions}) > 1:
            raise ValueError("the ions of a spectrograph have charges of the same sign")
        return self


class SelectorShow(Measured):
    trajectories: bool = True
    forces: bool = True
    fields: bool = True


class SelectorScene(Measured):
    """Crossed electric and magnetic fields: only the particles at v = E/B go straight (Wien filter)."""

    type: Literal["velocity_selector"] = "velocity_selector"
    particle: Particle = Field(default_factory=_named("proton"))
    voltage: Optional[float] = Field(None, gt=0, description="Voltage between the plates, in V.")
    electric_field: Optional[float] = Field(None, gt=0, description="Or the electric field, in V/m.")
    field: Optional[float] = Field(None, gt=0, description="Magnetic field B, in T.")
    gap: Optional[float] = Field(None, gt=0, description="Distance between the plates.")
    length: Optional[float] = Field(None, gt=0, description="Length of the plates.")
    direction: Optional[Direction] = Field(None, description="Direction of B; the one that opposes the two forces "
                                                             "when omitted.")
    speeds: Optional[List[float]] = Field(None, min_length=1, max_length=4, description="Speeds of the particles "
                                          "drawn, in m/s. Default: E/B, and one slower and one faster.")
    positive_plate: Literal["top", "bottom"] = "top"
    length_unit: LengthUnit = "cm"
    show: SelectorShow = Field(default_factory=SelectorShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, U="voltage", d="gap", E="electric_field", B="field", L="length")

    @model_validator(mode="after")
    def _positive(self) -> "SelectorScene":
        if self.speeds and min(self.speeds) <= 0:
            raise ValueError("speeds are positive")
        return self


class CyclotronScene(Measured):
    """A cyclotron: half circles that grow at each crossing of the gap between the dees."""

    type: Literal["cyclotron"] = "cyclotron"
    particle: Particle = Field(default_factory=_named("proton"))
    field: Optional[float] = Field(None, gt=0, description="Magnetic field B, in T.")
    voltage: Optional[float] = Field(None, gt=0, description="Peak voltage between the dees, in V.")
    radius: Optional[float] = Field(None, gt=0, description="Radius of the dees, in the length unit.")
    energy: Optional[float] = Field(None, gt=0, description="Final kinetic energy, in J ('20 MeV' is read too): the "
                                                            "radius, or the field, is computed.")
    turns: float = Field(4, ge=1, le=8, description="Turns drawn (a real particle makes many more).")
    direction: Direction = "in"
    length_unit: LengthUnit = "cm"
    show_trajectory: bool = True

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, B="field", U="voltage", R="radius", Ec="energy", kinetic_energy="energy")

    def complete(self, found: Completion) -> None:
        """p = |q| B R at the last turn."""
        if self.energy is None:
            return
        unit, q = LENGTH[self.length_unit], abs(self.particle.q)
        p = math.sqrt(2 * self.particle.m * self.energy)
        found.give("E_c", self.energy / E_CHARGE, "eV")
        if self.field is not None and self.radius is not None:
            found.agree("R", p / (q * self.field) / unit, self.radius, self.length_unit)
        elif self.field is not None:
            R = p / (q * self.field) / unit
            found.derive("radius", R, "R", R, self.length_unit)
        elif self.radius is not None:
            B = p / (q * self.radius * unit)
            found.derive("field", B, "B", B, "T")


class HallScene(Measured):
    """The Hall effect in a thin plate carrying a current, with the field across it."""

    type: Literal["hall"] = "hall"
    carriers: Literal["electrons", "holes"] = Field("electrons", description="Charge carriers of the plate.")
    current: Optional[float] = Field(None, gt=0, description="Current I, in A.")
    field: Optional[float] = Field(None, gt=0, description="Magnetic field B, in T.")
    thickness: Optional[float] = Field(None, gt=0, description="Thickness of the plate along B, in the length unit.")
    width_of_plate: Optional[float] = Field(None, gt=0, description="Width between the two edges, for the Hall field.")
    density: Optional[float] = Field(None, gt=0, description="Carriers per cubic metre.")
    hall_voltage: Optional[float] = Field(None, gt=0, description="Or the Hall voltage, in V; then the density is "
                                                                  "computed.")
    direction: Direction = "in"
    current_direction: Literal["right", "left"] = "right"
    length_unit: LengthUnit = "mm"
    material: Optional[Label] = None

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, I="current", B="field", n="density", e="thickness", U_H="hall_voltage",
                       plate_width="width_of_plate")


Scene = Annotated[Union[DeflectionScene, MagneticScene, SpectrographScene, SelectorScene, CyclotronScene, HallScene],
                  Field(discriminator="type")]

_KINDS = {"plates": "deflection", "electric_deflection": "deflection", "electric": "deflection",
          "circular": "magnetic", "magnetic_field": "magnetic", "magnetic_deflection": "magnetic",
          "mass_spectrograph": "spectrograph", "mass_spectrometer": "spectrograph", "dempster": "spectrograph",
          "wien_filter": "velocity_selector", "wien": "velocity_selector", "selector": "velocity_selector",
          "velocity_filter": "velocity_selector", "crossed_fields": "velocity_selector", "hall_effect": "hall"}


def _guess(data: dict) -> Optional[str]:
    if "ions" in data or "isotopes" in data:
        return "spectrograph"
    if "carriers" in data or "hall_voltage" in data:
        return "hall"
    return None


class ChargedParticleSpec(PhysicsSpec):
    """The motion of a charged particle in electric and magnetic fields."""

    scene: Scene

    @model_validator(mode="before")
    @classmethod
    def _flat(cls, data: Any) -> Any:
        return flatten(cls, data, _KINDS, _guess)
