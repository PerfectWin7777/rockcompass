"""Specification of the ``ac_circuit`` tool: the sinusoidal regime.

One ``scene``, chosen by its ``type``: ``phasors`` (Fresnel's construction),
``signals`` (voltage and current against time), ``resonance`` (current against
frequency), ``power`` (triangle of powers, power factor correction) and
``three_phase``.
"""

from typing import Annotated, Any, List, Literal, Optional, Union

from pydantic import Field, model_validator

from .._base import Spec
from .._physics import Label, PhysicsSpec, flatten, renamed


class _Rlc(Spec):
    """R, L, C and their source."""

    resistance: Optional[float] = Field(None, ge=0, description="R, in ohms.")
    inductance: Optional[float] = Field(None, gt=0, description="L, in H.")
    coil_resistance: float = Field(0.0, ge=0, description="Resistance r of the coil, in ohms.")
    capacitance: Optional[float] = Field(None, gt=0, description="C, in F.")
    voltage: Optional[float] = Field(None, gt=0, description="RMS voltage U of the source, in V.")
    peak_voltage: Optional[float] = Field(None, gt=0, description="Or its peak value.")
    current: Optional[float] = Field(None, gt=0, description="Or the RMS current I, in A.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, R="resistance", L="inductance", C="capacitance", r="coil_resistance", U="voltage",
                       I="current", f="frequency", N="frequency")

    @model_validator(mode="after")
    def _one_voltage(self) -> "_Rlc":
        if self.voltage is not None and self.peak_voltage is not None:
            raise ValueError("give 'voltage' (RMS) or 'peak_voltage', not both")
        return self


class PhasorsScene(_Rlc):
    """Fresnel's construction of a series or parallel circuit."""

    type: Literal["phasors"] = "phasors"
    frequency: Optional[float] = Field(None, gt=0, description="In Hz.")
    association: Literal["series", "parallel"] = "series"
    scale: Literal["voltages", "impedances"] = Field("voltages", description="Series: vectors of the voltages, or of "
                                                                             "the impedances R, L omega, 1/(C omega).")


class SignalsScene(_Rlc):
    """u(t) and i(t), with their phase difference."""

    type: Literal["signals"] = "signals"
    frequency: Optional[float] = Field(None, gt=0, description="In Hz.")
    phase: Optional[float] = Field(None, ge=-180, le=180, description="Phase of u over i in degrees, instead of a "
                                                                      "circuit.")
    periods: float = Field(2.0, ge=1, le=5)
    show_power: bool = Field(False, description="The instantaneous power p = u i below.")


class ResonanceScene(_Rlc):
    """I against the frequency in a series RLC circuit: resonance, bandwidth, quality factor."""

    type: Literal["resonance"] = "resonance"
    other_resistances: List[float] = Field(default_factory=list, max_length=3, description="More curves, for other "
                                                                                           "values of R, in ohms.")
    f_range: Optional[List[float]] = Field(None, min_length=2, max_length=2, description="Frequencies shown, in Hz.")


class Load(Spec):
    """A load on the line."""

    power: float = Field(..., gt=0, description="Active power P, in W.")
    power_factor: float = Field(1.0, gt=0, le=1, description="cos(phi).")
    leading: bool = Field(False, description="A capacitive load.")
    label: Optional[Label] = None

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, P="power", cos_phi="power_factor", name="label")


class PowerScene(Spec):
    """The triangle of powers of one or more loads, and the capacitor that raises the power factor."""

    type: Literal["power"] = "power"
    loads: List[Load] = Field(default_factory=list, max_length=6)
    voltage: Optional[float] = Field(None, gt=0, description="RMS voltage, in V.")
    frequency: float = Field(50.0, gt=0)
    target_power_factor: Optional[float] = Field(None, gt=0, le=1, description="Power factor wanted: the capacitor "
                                                                               "is computed.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        data = renamed(data, U="voltage", f="frequency", load="loads", target="target_power_factor")
        if isinstance(data, dict) and "loads" not in data:         # one load, given in the scene itself
            data = renamed(data, active_power="power", P="power", cos_phi="power_factor")
            own = {k: data.pop(k) for k in ("power", "power_factor", "leading") if k in data}
            if own:
                data["loads"] = [own]
        if isinstance(data, dict) and isinstance(data.get("loads"), dict):
            data["loads"] = [data["loads"]]
        return data


class ThreePhaseScene(Spec):
    """A balanced three-phase system: phasors, voltages against time, load in star or delta."""

    type: Literal["three_phase"] = "three_phase"
    phase_voltage: Optional[float] = Field(None, gt=0, description="RMS voltage V between a phase and the neutral.")
    line_voltage: Optional[float] = Field(None, gt=0, description="Or the RMS voltage U between two phases.")
    frequency: float = Field(50.0, gt=0)
    connection: Literal["star", "delta"] = "star"
    impedance: Optional[float] = Field(None, gt=0, description="Impedance of each branch of the load, in ohms.")
    power_factor: float = Field(1.0, gt=0, le=1)
    view: Literal["both", "phasors", "signals"] = "both"

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, V="phase_voltage", U="line_voltage", f="frequency", Z="impedance", cos_phi="power_factor")


Scene = Annotated[Union[PhasorsScene, SignalsScene, ResonanceScene, PowerScene, ThreePhaseScene],
                  Field(discriminator="type")]

_KINDS = {"fresnel": "phasors", "phasor": "phasors", "impedance": "phasors", "waveforms": "signals",
          "phase_shift": "signals", "bandwidth": "resonance", "powers": "power", "power_triangle": "power",
          "power_factor": "power", "threephase": "three_phase"}


class AcCircuitSpec(PhysicsSpec):
    """A circuit in the sinusoidal regime."""

    scene: Scene

    @model_validator(mode="before")
    @classmethod
    def _flat(cls, data: Any) -> Any:
        return flatten(cls, data, _KINDS)
