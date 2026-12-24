"""Specification of the ``ac_circuit`` tool: the sinusoidal regime.

One ``scene``, chosen by its ``type``: ``phasors`` (Fresnel's construction),
``signals`` (voltage and current against time), ``resonance`` (current against
frequency), ``power`` (triangle of powers, power factor correction) and
``three_phase``.
"""

import math
from typing import Annotated, Any, List, Literal, Optional, Union

from pydantic import Field, model_validator

from .._physics import Completion, Label, PhysicsSpec, flatten, renamed
from .._units import Measured


class _Rlc(Measured):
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

    def complete(self, found: Completion) -> None:
        """U and I give the impedance, and the element that is missing."""
        U = self.voltage if self.voltage is not None else self.peak_voltage and self.peak_voltage / math.sqrt(2)
        f = getattr(self, "frequency", None)
        if not U or not self.current or not f or getattr(self, "association", "series") != "series" \
                or getattr(self, "phase", None) is not None:
            return
        Z, w = U / self.current, 2 * math.pi * f
        xl = self.inductance * w if self.inductance else 0.0
        xc = 1 / (self.capacitance * w) if self.capacitance else 0.0
        R = (self.resistance or 0.0) + self.coil_resistance
        if self.resistance is None and "L" not in found.asked and "C" not in found.asked:
            rest = Z ** 2 - (xl - xc) ** 2
            if rest > 1e-6 * Z ** 2 and math.sqrt(rest) > self.coil_resistance * 1.0001:
                x = math.sqrt(rest) - self.coil_resistance
                found.derive("resistance", x, "R", x, "\\Omega")
            return
        if Z <= R:
            return
        x = math.sqrt(Z ** 2 - R ** 2)
        if "L" in found.asked and self.inductance is None:
            found.derive("inductance", (x + xc) / w, "L", (x + xc) / w, "H")
        elif "C" in found.asked and self.capacitance is None:
            found.derive("capacitance", 1 / (w * (x + xl)), "C", 1 / (w * (x + xl)), "F")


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


class ResonanceShow(Measured):
    maximum: bool = Field(True, description="The resonance frequency, marked under the maximum.")
    bandwidth: bool = Field(True, description="The construction of the bandwidth.")


class ResonanceScene(_Rlc):
    """I against the frequency in a series RLC circuit: resonance, bandwidth, quality factor."""

    type: Literal["resonance"] = "resonance"
    other_resistances: List[float] = Field(default_factory=list, max_length=3, description="More curves, for other "
                                                                                           "values of R, in ohms.")
    f_range: Optional[List[float]] = Field(None, min_length=2, max_length=2, description="Frequencies shown, in Hz.")
    resonance_frequency: Optional[float] = Field(None, gt=0, description="f0 in Hz, given instead of L or C, which is "
                                                                         "then computed.")
    show: ResonanceShow = Field(default_factory=ResonanceShow)

    @model_validator(mode="before")
    @classmethod
    def _frequency(cls, data: Any) -> Any:
        return renamed(data, f0="resonance_frequency", f_0="resonance_frequency", N0="resonance_frequency")

    def complete(self, found: Completion) -> None:
        """L C w0^2 = 1."""
        f0, L, C = self.resonance_frequency, self.inductance, self.capacitance
        if f0 is None:
            return
        found.give("f_0", f0, "Hz")
        square = (2 * math.pi * f0) ** 2
        if L is not None and C is not None:
            found.agree("f_0", 1 / (2 * math.pi * math.sqrt(L * C)), f0, "Hz")
        elif L is not None:
            found.derive("capacitance", 1 / (L * square), "C", 1 / (L * square), "F")
        elif C is not None:
            found.derive("inductance", 1 / (C * square), "L", 1 / (C * square), "H")


class Load(Measured):
    """A load on the line."""

    power: Optional[float] = Field(None, gt=0, description="Active power P, in W.")
    power_factor: Optional[float] = Field(None, gt=0, le=1, description="cos(phi); 1 when nothing else is given.")
    apparent_power: Optional[float] = Field(None, gt=0, description="S in VA, instead of P or of cos(phi).")
    reactive_power: Optional[float] = Field(None, ge=0, description="Q in var, instead of cos(phi).")
    leading: bool = Field(False, description="A capacitive load.")
    label: Optional[Label] = None

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, P="power", cos_phi="power_factor", S="apparent_power", Q="reactive_power", name="label")

    @model_validator(mode="after")
    def _enough(self) -> "Load":
        given = [self.power is not None, self.apparent_power is not None, self.reactive_power is not None,
                 self.power_factor is not None]
        if self.power is None and sum(given) < 2:
            raise ValueError("a load needs its 'power', or two of 'apparent_power', 'reactive_power' and 'power_factor'")
        P, S, Q = self.power, self.apparent_power, self.reactive_power
        if P and S and S < P:
            raise ValueError(f"the apparent power ({S:g} VA) cannot be smaller than the active power ({P:g} W)")
        if S and Q and S <= Q:
            raise ValueError(f"the reactive power ({Q:g} var) must be smaller than the apparent power ({S:g} VA)")
        return self

    @property
    def P(self) -> float:
        S, Q, k = self.apparent_power, self.reactive_power, self.power_factor
        if self.power is not None:
            return self.power
        if S is not None:
            return S * k if k is not None else math.sqrt(S ** 2 - (Q or 0.0) ** 2)
        return (Q or 0.0) / math.tan(math.acos(min(k or 0.8, 0.999999)))

    @property
    def cos_phi(self) -> float:
        if self.power_factor is not None:
            return self.power_factor
        if self.apparent_power is not None:
            return min(1.0, self.P / self.apparent_power)
        return self.P / math.hypot(self.P, self.reactive_power or 0.0)


class PowerScene(Measured):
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
            data = renamed(data, S="apparent_power", Q="reactive_power")
            own = {k: data.pop(k) for k in ("power", "power_factor", "leading", "apparent_power", "reactive_power") if k in data}
            if own:
                data["loads"] = [own]
        if isinstance(data, dict) and isinstance(data.get("loads"), dict):
            data["loads"] = [data["loads"]]
        return data


class ThreePhaseScene(Measured):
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
