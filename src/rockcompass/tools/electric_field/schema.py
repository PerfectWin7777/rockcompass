"""Specification of the ``electric_field`` tool.

A figure is one ``scene``, chosen by its ``type``: ``charges`` (point
charges), ``capacitor`` (two parallel plates), ``pendulum`` (a charged ball or
rod in equilibrium) or ``dipole`` (a dipole turning in a uniform field).
"""

from typing import Annotated, Any, List, Literal, Optional, Tuple, Union

from pydantic import Field, model_validator

from .._physics import EPS_0, LENGTH, Completion, PhysicsSpec, flatten
from .._units import Measured

Pair = Tuple[float, float]
Label = Annotated[str, Field(max_length=40)]
LengthUnit = Literal["m", "cm", "mm", "nm"]


class Charge(Measured):
    """A point charge."""

    q: float = Field(..., description="Charge in coulombs (2e-9), or a relative value in a qualitative figure.")
    at: Pair = Field(..., description="Position, in the scene's length unit.")
    label: Optional[Label] = Field(None, description="Name beside it, e.g. 'q_A'. Default: q_1, q_2...")

    @model_validator(mode="before")
    @classmethod
    def _forms(cls, data: Any) -> Any:
        if isinstance(data, dict):
            data = dict(data)
            for alias, field in (("charge", "q"), ("position", "at"), ("name", "label")):
                if alias in data and field not in data:
                    data[field] = data.pop(alias)
        return data

    @model_validator(mode="after")
    def _nonzero(self) -> "Charge":
        if self.q == 0:
            raise ValueError("a point charge cannot be zero")
        return self


class Probe(Measured):
    """A point where the field and the potential are computed."""

    at: Pair
    label: Optional[Label] = Field(None, description="Name of the point, e.g. 'M'.")
    charge: Optional[float] = Field(None, description="A charge q0 placed there, in C: the force on it is drawn.")


class ChargesShow(Measured):
    field_lines: bool = True
    equipotentials: bool = False
    potentials: bool = Field(True, description="The potential written on each equipotential.")
    field_vectors: bool = Field(True, description="The field vector at each probe.")
    contributions: bool = Field(True, description="The field of each charge at the probes, dashed.")
    forces: bool = Field(True, description="The Coulomb force on each charge.")
    null_point: bool = Field(True, description="The point where the field vanishes.")
    values: bool = Field(True, description="The value of each charge beside its name.")
    distances: bool = Field(False, description="The distances between the charges (always drawn in a statement).")
    grid: bool = False


class ChargesScene(Measured):
    """Point charges, their field lines and equipotentials, the field at probes, the forces."""

    type: Literal["charges"] = "charges"
    charges: List[Charge] = Field(..., min_length=1, max_length=8)
    probes: List[Probe] = Field(default_factory=list, max_length=6)
    lines_per_charge: int = Field(12, ge=4, le=32, description="Field lines of the largest charge; the others in "
                                                                "proportion to their charge.")
    potential_levels: Optional[List[float]] = Field(None, max_length=16, description="Potentials of the "
                                                    "equipotentials, in V. Chosen when omitted.")
    x_range: Optional[Pair] = None
    y_range: Optional[Pair] = None
    length_unit: LengthUnit = "cm"
    show: ChargesShow = Field(default_factory=ChargesShow)

    @model_validator(mode="after")
    def _apart(self) -> "ChargesScene":
        seen = set()
        for c in self.charges:
            if c.at in seen:
                raise ValueError(f"two charges are at the same place {c.at}")
            seen.add(c.at)
        for r in (self.x_range, self.y_range):
            if r is not None and r[1] <= r[0]:
                raise ValueError("a range goes from its smaller to its larger value")
        return self


class CapacitorPoint(Measured):
    """A point between the plates."""

    distance: float = Field(..., ge=0, description="Distance from the negative plate, in the length unit.")
    along: float = Field(0.5, ge=0, le=1, description="Place along the plates, from 0 to 1.")
    label: Optional[Label] = None


class CapacitorCharge(Measured):
    """A charged body between the plates (an oil drop, an electron, a dust grain)."""

    q: float = Field(..., description="Its charge, in C.")
    mass: Optional[float] = Field(None, gt=0, description="Its mass in kg: its weight is drawn, and the voltage "
                                                          "that holds it still is computed.")
    distance: Optional[float] = Field(None, ge=0, description="Distance from the negative plate; the middle when "
                                                              "omitted.")
    along: float = Field(0.72, ge=0, le=1)
    label: Optional[Label] = None

    @model_validator(mode="after")
    def _nonzero(self) -> "CapacitorCharge":
        if self.q == 0:
            raise ValueError("the body must be charged")
        return self


class CapacitorShow(Measured):
    field_lines: bool = True
    fringe: bool = Field(False, description="The curved field lines at the ends of the plates.")
    equipotentials: bool = False
    circuit: bool = Field(False, description="The battery and the wires that charge the plates.")
    forces: bool = Field(True, description="The forces on the charged body.")


class CapacitorScene(Measured):
    """Two parallel charged plates: uniform field, equipotentials, capacitance, a charged body between them."""

    type: Literal["capacitor"] = "capacitor"
    voltage: Optional[float] = Field(None, gt=0, description="Voltage between the plates, in V.")
    gap: Optional[float] = Field(None, gt=0, description="Distance between the plates, in the length unit.")
    electric_field: Optional[float] = Field(None, gt=0, description="Field between the plates, in V/m, given instead "
                                            "of the voltage or of the distance, which is then computed.")
    area: Optional[float] = Field(None, gt=0, description="Area of a plate in cm2: capacitance, charge and energy.")
    capacitance: Optional[float] = Field(None, gt=0, description="In F, given instead of the distance or of the area, "
                                                                 "which is then computed.")
    relative_permittivity: float = Field(1.0, ge=1, description="Relative permittivity of the insulator.")
    dielectric: Optional[Label] = Field(None, description="Name of the insulator between the plates.")
    orientation: Literal["horizontal", "vertical"] = Field("horizontal", description="The plates lie flat or stand.")
    positive_plate: Literal["top", "bottom", "left", "right"] = "top"
    points: List[CapacitorPoint] = Field(default_factory=list, max_length=4)
    body: Optional[CapacitorCharge] = None
    plate_labels: Optional[Tuple[Label, Label]] = Field(None, description="Names of the positive and negative "
                                                                          "plates, e.g. ['A', 'B'].")
    length_unit: LengthUnit = "cm"
    g: float = Field(9.8, gt=0)
    show: CapacitorShow = Field(default_factory=CapacitorShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        if isinstance(data, dict):
            data = dict(data)
            for alias, field in (("U", "voltage"), ("d", "gap"), ("S", "area"), ("E", "electric_field"), ("field", "electric_field"),
                                 ("C", "capacitance"), ("epsilon_r", "relative_permittivity"),
                                 ("charge", "body"), ("distance", "gap")):
                if alias in data and field not in data:
                    data[field] = data.pop(alias)
            side = data.get("positive_plate")
            if side in ("left", "right") and "orientation" not in data:
                data["orientation"] = "vertical"
        return data

    @model_validator(mode="after")
    def _sides(self) -> "CapacitorScene":
        standing = self.orientation == "vertical"
        if standing and self.positive_plate == "top":
            object.__setattr__(self, "positive_plate", "left")
        if standing != (self.positive_plate in ("left", "right")):
            raise ValueError("'positive_plate' is 'top' or 'bottom' for horizontal plates, 'left' or 'right' for "
                             "vertical ones")
        if self.gap is not None:
            for p in self.points:
                if p.distance > self.gap:
                    raise ValueError("a point lies outside the plates: its 'distance' is larger than the 'gap'")
            if self.body and self.body.distance is not None and self.body.distance > self.gap:
                raise ValueError("the body lies outside the plates")
        return self


    def complete(self, found: Completion) -> None:
        """E = U / d and C = eps0 epsr S / d."""
        unit = LENGTH[self.length_unit]
        U, d, E, S, C = self.voltage, self.gap, self.electric_field, self.area, self.capacitance
        k = EPS_0 * self.relative_permittivity * 1e-4 / unit                    # C = k S / d in the units of the fields
        if C is not None:
            found.give("C", C, "F")
            if d is not None and S is not None:
                found.agree("C", k * S / d, C, "F")
            elif d is not None:
                S = C * d / k
                found.derive("area", S, "S", S, "cm2")
            elif S is not None:
                d = k * S / C
                found.derive("gap", d, "d", d, self.length_unit)
        if E is not None:
            found.give("E", E, "V/m")
            if U is not None and d is not None:
                found.agree("E", U / (d * unit), E, "V/m")
            elif U is not None:
                d = U / E / unit
                found.derive("gap", d, "d", d, self.length_unit)
            elif d is not None:
                U = E * d * unit
                found.derive("voltage", U, "U", U, "V")
        body = self.body
        if U is None and E is None and d is not None and body is not None and body.mass is not None and \
                self.orientation == "horizontal":                               # the voltage that holds the body still
            U = body.mass * self.g * d * unit / abs(body.q)
            found.derive("voltage", U, "U", U, "V")


class PendulumShow(Measured):
    forces: bool = True
    force_triangle: bool = Field(False, description="The three forces put end to end beside the figure.")
    angle: bool = True


class PendulumScene(Measured):
    """A charged ball on a thread, or a rod with a charged end, in equilibrium in an electric field."""

    type: Literal["pendulum"] = "pendulum"
    support: Literal["thread", "rod"] = Field("thread", description="A light thread, or a uniform rod that turns "
                                                                     "around O with the charge at its end.")
    charge: Optional[float] = Field(None, description="Charge of the ball, in C.")
    mass: Optional[float] = Field(None, gt=0, description="Mass of the ball (of the rod), in kg.")
    electric_field: Optional[float] = Field(None, gt=0, description="Uniform field, in V/m.")
    field_direction: Literal["right", "left"] = "right"
    voltage: Optional[float] = Field(None, gt=0, description="Or the voltage between two vertical plates, in V.")
    gap: Optional[float] = Field(None, gt=0, description="And their distance, in the length unit.")
    angle: Optional[float] = Field(None, gt=0, lt=90, description="Angle at equilibrium, in degrees; then the one "
                                                                  "missing among charge, mass and field is computed.")
    length: Optional[float] = Field(None, gt=0, description="Length of the thread or rod, in the length unit.")
    length_unit: LengthUnit = "cm"
    g: float = Field(9.8, gt=0)
    sign: Literal["+", "-"] = Field("+", description="Sign of the charge when its value is not given.")
    show: PendulumShow = Field(default_factory=PendulumShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        if isinstance(data, dict):
            data = dict(data)
            for alias, field in (("q", "charge"), ("m", "mass"), ("E", "electric_field"), ("U", "voltage"),
                                 ("d", "gap"), ("alpha", "angle"), ("L", "length")):
                if alias in data and field not in data:
                    data[field] = data.pop(alias)
        return data

    @model_validator(mode="after")
    def _nonzero(self) -> "PendulumScene":
        if self.charge == 0:
            raise ValueError("the ball must be charged")
        return self


class DipoleScene(Measured):
    """An electric dipole in a uniform field: forces, couple, energy."""

    type: Literal["dipole"] = "dipole"
    charge: Optional[float] = Field(None, gt=0, description="Size q of each charge, in C.")
    separation: Optional[float] = Field(None, gt=0, description="Distance between the charges, in the length unit.")
    moment: Optional[float] = Field(None, gt=0, description="Or the dipole moment p = q d, in C m.")
    electric_field: Optional[float] = Field(None, gt=0, description="Uniform field, in V/m.")
    angle: float = Field(50.0, ge=-180, le=180, description="Angle from the field to the dipole moment, in degrees.")
    length_unit: LengthUnit = "cm"

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        if isinstance(data, dict):
            data = dict(data)
            for alias, field in (("q", "charge"), ("d", "separation"), ("p", "moment"), ("E", "electric_field"),
                                 ("theta", "angle")):
                if alias in data and field not in data:
                    data[field] = data.pop(alias)
        return data


Scene = Annotated[Union[ChargesScene, CapacitorScene, PendulumScene, DipoleScene], Field(discriminator="type")]

_KINDS = {"point_charges": "charges", "plates": "capacitor", "parallel_plates": "capacitor", "millikan": "capacitor",
          "condenser": "capacitor", "electrostatic_pendulum": "pendulum"}


class ElectricFieldSpec(PhysicsSpec):
    """Electric fields: point charges, a plane capacitor, a charged pendulum, a dipole."""

    scene: Scene

    @model_validator(mode="before")
    @classmethod
    def _flat(cls, data: Any) -> Any:
        """Accept the scene's fields at the top level, with its ``type``."""
        return flatten(cls, data, _KINDS, lambda d: "charges" if "charges" in d else None)
