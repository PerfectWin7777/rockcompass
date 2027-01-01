"""Specification of the ``transient`` tool: what a circuit does after a switch turns.

One ``scene``, chosen by its ``type``: ``rc``, ``rl`` and ``rlc`` (the free
oscillations of a charged capacitor in a coil, damped or not).
"""

import math
from typing import Annotated, Any, List, Literal, Optional, Tuple, Union

from pydantic import Field, model_validator

from .._physics import Completion, PhysicsSpec, flatten, renamed
from .._units import Measured


class RcShow(Measured):
    tangent: bool = Field(True, description="The tangent at the origin, which meets the asymptote at t = tau.")
    marks: bool = Field(True, description="The value at t = tau (63 % or 37 %).")
    circuit: bool = Field(True, description="The circuit beside the curves.")
    curve: Optional[bool] = Field(None, description="With 'statement': true gives the curve and its graduations, for the pupils to read "
                                                    "(tau, E, the tangent); by default the axes are left blank.")


class RcScene(Measured):
    """A capacitor charged or discharged through a resistor."""

    units_of = {"points": ("s", "V")}

    type: Literal["rc"] = "rc"
    process: Literal["charge", "discharge", "charge_discharge"] = "charge"
    emf: Optional[float] = Field(None, gt=0, description="E in V: the source, or the voltage at the start of a "
                                                         "discharge.")
    resistance: Optional[float] = Field(None, gt=0, description="R, in ohms.")
    discharge_resistance: Optional[float] = Field(None, gt=0, description="Another R for the discharge that follows "
                                                                          "the charge.")
    capacitance: Optional[float] = Field(None, gt=0, description="C, in F.")
    time_constant: Optional[float] = Field(None, gt=0, description="tau in s: the missing R or C is computed.")
    curves: List[Literal["u_C", "u_R", "i", "q"]] = Field(default_factory=lambda: ["u_C", "i"], min_length=1, max_length=4)
    duration: Optional[float] = Field(None, gt=0, description="Time shown, in s; five time constants when omitted.")
    other_resistances: List[float] = Field(default_factory=list, max_length=3, description="More curves, for other "
                                                                                           "values of R, in ohms.")
    points: List[Tuple[float, float]] = Field(default_factory=list, max_length=60, description="Measured [t, value] "
                                              "points of the first curve, in s and in V or A.")
    view: Literal["both", "circuit", "graph"] = Field("both", description="The circuit and the curves, or one of them.")
    show: RcShow = Field(default_factory=RcShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, E="emf", U0="emf", R="resistance", C="capacitance", tau="time_constant")


class RlScene(Measured):
    """The current that settles in a coil, or dies out."""

    units_of = {"points": ("s", "A")}

    type: Literal["rl"] = "rl"
    process: Literal["on", "off", "on_off"] = "on"
    emf: Optional[float] = Field(None, gt=0, description="E, in V.")
    resistance: Optional[float] = Field(None, gt=0, description="R in ohms, without the coil's.")
    coil_resistance: float = Field(0.0, ge=0, description="Resistance r of the coil, in ohms.")
    inductance: Optional[float] = Field(None, gt=0, description="L, in H.")
    time_constant: Optional[float] = Field(None, gt=0, description="tau in s: the missing L is computed.")
    curves: List[Literal["i", "u_L", "u_R"]] = Field(default_factory=lambda: ["i", "u_L"], min_length=1, max_length=3)
    duration: Optional[float] = Field(None, gt=0)
    other_resistances: List[float] = Field(default_factory=list, max_length=3, description="More curves, for other "
                                                                                           "values of R, in ohms.")
    points: List[Tuple[float, float]] = Field(default_factory=list, max_length=60, description="Measured [t, value] "
                                              "points of the first curve, in s and in V or A.")
    view: Literal["both", "circuit", "graph"] = Field("both", description="The circuit and the curves, or one of them.")
    show: RcShow = Field(default_factory=RcShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, E="emf", R="resistance", r="coil_resistance", L="inductance", tau="time_constant")


class RlcShow(Measured):
    envelope: bool = Field(True, description="The two exponentials that hold the damped oscillations.")
    period: bool = Field(True, description="The pseudo-period between two maxima.")
    circuit: bool = True
    curve: Optional[bool] = Field(None, description="With 'statement': true gives the curves and their graduations, for the pupils "
                                                    "to read; by default the axes are left blank.")


class RlcScene(Measured):
    """A charged capacitor joined to a coil: oscillations, damped by the resistance."""

    type: Literal["rlc"] = "rlc"
    initial_voltage: Optional[float] = Field(None, gt=0, description="Voltage of the capacitor at t = 0, in V.")
    resistance: float = Field(0.0, ge=0, description="Total resistance R, in ohms; 0 for an ideal LC circuit.")
    other_resistances: List[float] = Field(default_factory=list, max_length=3, description="More curves of u_C, for "
                                                                                           "other resistances.")
    inductance: Optional[float] = Field(None, gt=0, description="L, in H.")
    capacitance: Optional[float] = Field(None, gt=0, description="C, in F.")
    curves: List[Literal["u_C", "i", "energies"]] = Field(default_factory=lambda: ["u_C"], min_length=1, max_length=3)
    duration: Optional[float] = Field(None, gt=0)
    view: Literal["both", "circuit", "graph"] = Field("both", description="The circuit and the curves, or one of them.")
    period: Optional[float] = Field(None, gt=0, description="Natural period T0 = 2 pi sqrt(L C) in s, given instead of L "
                                                            "or C, which is then computed.")
    show: RlcShow = Field(default_factory=RlcShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, U0="initial_voltage", E="initial_voltage", emf="initial_voltage", R="resistance",
                       L="inductance", C="capacitance", T0="period", T_0="period", T="period")

    def complete(self, found: Completion) -> None:
        """T0 = 2 pi sqrt(L C)."""
        T, L, C = self.period, self.inductance, self.capacitance
        if T is None:
            return
        found.give("T_0", T, "s")
        square = (T / (2 * math.pi)) ** 2
        if L is not None and C is not None:
            found.agree("T_0", 2 * math.pi * math.sqrt(L * C), T, "s")
        elif C is not None:
            found.derive("inductance", square / C, "L", square / C, "H")
        elif L is not None:
            found.derive("capacitance", square / L, "C", square / L, "F")


Scene = Annotated[Union[RcScene, RlScene, RlcScene], Field(discriminator="type")]

_KINDS = {"RC": "rc", "RL": "rl", "RLC": "rlc", "lc": "rlc", "LC": "rlc", "oscillations": "rlc",
          "capacitor_charge": "rc"}


class TransientSpec(PhysicsSpec):
    """The transient regime of a circuit."""

    scene: Scene

    @model_validator(mode="before")
    @classmethod
    def _flat(cls, data: Any) -> Any:
        return flatten(cls, data, _KINDS)
