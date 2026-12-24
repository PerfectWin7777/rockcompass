"""Specification of the ``dipole_characteristic`` tool: current-voltage curves and operating points."""

from typing import Any, List, Literal, Optional, Tuple

from pydantic import Field, model_validator

from .._base import Spec
from .._physics import Label, PhysicsSpec, renamed


class Dipole(Spec):
    """A two-terminal component and its characteristic."""

    kind: Literal["resistor", "generator", "current_generator", "receiver", "diode", "led", "zener", "lamp",
                  "measured"] = Field(..., description=(
                      "'generator': U = E - r I; 'receiver' (motor, electrolyser): U = E' + r' I; 'lamp' and "
                      "'measured' go through their 'points'."))
    resistance: Optional[float] = Field(None, ge=0, description="R, or the internal resistance r, in ohms.")
    emf: Optional[float] = Field(None, gt=0, description="E of a generator, E' of a receiver, in V.")
    current: Optional[float] = Field(None, gt=0, description="Current of a current generator, in A.")
    threshold: Optional[float] = Field(None, ge=0, description="Threshold voltage of a diode, in V (0.6; 1.8 for an "
                                                               "LED); voltage of a Zener diode.")
    points: List[Tuple[float, float]] = Field(default_factory=list, max_length=60, description="Measured [U, I] points, "
                                                                                               "in V and A.")
    fit: bool = Field(False, description="'measured': the straight line through the points (least squares), with the "
                                         "R, or the E and r, that it gives.")
    label: Optional[Label] = None

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        data = renamed(data, type="kind", R="resistance", r="resistance", E="emf", U0="threshold", Uz="threshold",
                       name="label", I="current")
        if isinstance(data, dict):
            kinds = {"motor": "receiver", "electrolyser": "receiver", "battery": "generator", "cell": "generator",
                     "bulb": "lamp", "points": "measured"}
            if data.get("kind") in kinds:
                data["kind"] = kinds[data["kind"]]
        return data

    @model_validator(mode="after")
    def _points(self) -> "Dipole":
        if self.kind in ("lamp", "measured") and len(self.points) < 2:
            raise ValueError(f"a '{self.kind}' needs at least two 'points' [U, I]")
        return self


class CharacteristicShow(Spec):
    operating_point: bool = Field(True, description="Where a generator and a receiver meet.")
    intercepts: bool = Field(True, description="E and the short-circuit current on the axes.")
    grid: bool = True


class DipoleCharacteristicSpec(PhysicsSpec):
    """Current-voltage characteristics on one graph."""

    dipoles: List[Dipole] = Field(..., min_length=1, max_length=5)
    axes: Literal["I(U)", "U(I)"] = Field("I(U)", description="What is on the vertical axis.")
    series: Optional[Label] = Field(None, description="Name of the curve of the receivers in series: their voltages "
                                                      "are added and the sum is drawn.")
    voltage_range: Optional[Tuple[float, float]] = None
    current_range: Optional[Tuple[float, float]] = None
    show: CharacteristicShow = Field(default_factory=CharacteristicShow)
    width: float = Field(11.0, ge=5, le=30, description="Width of the figure, in cm.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, components="dipoles", curves="dipoles")

    @model_validator(mode="after")
    def _ranges(self) -> "DipoleCharacteristicSpec":
        for r in (self.voltage_range, self.current_range):
            if r is not None and r[1] <= r[0]:
                raise ValueError("a range goes from its smaller to its larger value")
        return self
