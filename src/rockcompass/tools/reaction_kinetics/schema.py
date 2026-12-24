"""Specification of the ``reaction_kinetics`` tool.

One ``scene``, chosen by its ``type``: ``progress`` (a concentration against time), ``linear`` (the
straight line that tells the order), ``arrhenius`` and ``boltzmann``.
"""

import re
from typing import Annotated, Any, Dict, List, Literal, Optional, Tuple, Union

from pydantic import Field, field_validator, model_validator

from .._base import Spec
from .._chem import LAB_UNITS, LabPart, LabSpec, aliases, lab_value, points_field, unit_key
from .._physics import flatten
from .._units import read_number

Points = List[Tuple[float, float]]
TimeUnit = Literal["s", "ms", "min", "h", "day", "year"]
_TIMES = {"seconds": "s", "sec": "s", "minutes": "min", "minute": "min", "mn": "min", "hours": "h", "hour": "h", "d": "day",
          "days": "day", "jour": "day", "jours": "day", "heures": "h", "heure": "h", "secondes": "s", "years": "year",
          "an": "year", "ans": "year"}


def _time(value: Any) -> Any:
    return _TIMES.get(value.strip().lower(), value.strip()) if isinstance(value, str) else value


_PER_TIME = re.compile(r"(?:^(?:1/)?|[/.]?)(s|sec|ms|min|mn|h|hours?|days?|d|jours?|years?|ans?)(?:-1)?$")


def _timed(data: Any, unit: str) -> Any:
    """Durations and rate constants given with their own unit, in the time unit of the axis."""
    size = LAB_UNITS["s"]
    out = dict(data)
    for name in ("half_life", "duration", "tangents", "x_step"):
        value = out.get(name)
        if isinstance(value, str) or isinstance(value, list) and any(isinstance(v, str) for v in value):
            read = [v if not isinstance(v, str) else v if not (read_number(v) or ("", ""))[1] else lab_value(v, "s", name) / size[unit]
                    for v in (value if isinstance(value, list) else [value])]
            out[name] = read if isinstance(value, list) else read[0]
    value = out.get("rate_constant")
    if isinstance(value, str):
        found = read_number(value)
        if found is None:
            raise ValueError(f"rate_constant: '{value}' is not a number")
        out["rate_constant"] = found[0]
        if found[1]:
            m = _PER_TIME.search(unit_key(found[1]))
            if m is None:
                raise ValueError(f"rate_constant: '{value}' needs a unit per time, such as s^-1 or L/mol/min")
            out["rate_constant"] = found[0] * size[unit] / size[m[1]]
    return out


def _time_of(data: Any) -> Optional[str]:
    """The time unit written with the first duration, or with the rate constant."""
    for name in ("duration", "half_life", "rate_constant"):
        value = data.get(name)
        found = read_number(value) if isinstance(value, str) else None
        m = _PER_TIME.search(unit_key(found[1])) if found and found[1] else None
        if m:
            return str(_time(m[1]))
    return None


class Run(LabPart):
    """Another curve of the same reaction."""

    units = {"temperature": "degC"}

    rate_constant: Optional[float] = Field(None, gt=0)
    initial: Optional[float] = Field(None, gt=0)
    temperature: Optional[float] = Field(None, gt=-273.15, description="In degrees C: k is computed from the main curve's with "
                                                                         "'activation_energy'.")
    label: Optional[str] = Field(None, max_length=60)

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        return aliases(data, {"k": "rate_constant", "C0": "initial", "T": "temperature"})


class ProgressShow(Spec):
    half_life: bool = Field(True, description="The half-life, or the time when half of the change is done.")
    half_lives: int = Field(1, ge=1, le=5, description="How many successive half-lives.")
    limit: bool = Field(True, description="The final value, as a dashed line.")
    points: bool = True
    curve: bool = Field(True, description="The curve; false for the points alone.")
    grid: bool = True


class ProgressScene(LabPart):
    """A concentration (or an amount, a volume, a pressure) against time."""

    units = {"temperature": "degC", "activation_energy": "kJ/mol"}

    type: Literal["progress"] = "progress"
    species: Optional[str] = Field(None, max_length=40, description="Formula of the species followed: 'H2O2' gives the axis [H2O2].")
    symbol: Optional[str] = Field(None, max_length=40, description="Or another name of the vertical axis: 'n(I_2)', 'V', 'x'.")
    unit: Optional[str] = Field(None, max_length=20, description="Unit of the vertical axis: 'mol/L' (default), 'mmol/L', 'mol', "
                                                                 "'mL', 'kPa'.")
    order: Literal[0, 1, 2] = Field(1, description="Order of the reaction.")
    rate_constant: Optional[float] = Field(None, gt=0, description="k, in the units of the axes: per time unit for order 1.")
    half_life: Optional[float] = Field(None, gt=0, description="Or the half-life: k is computed.")
    initial: Optional[float] = Field(None, gt=0, description="Value at t = 0.")
    coefficient: float = Field(1.0, gt=0, le=12, description="Coefficient of the species in the equation: rate = -1/a d[A]/dt.")
    product: Optional[str] = Field(None, max_length=40, description="A product drawn too, from its formula.")
    product_coefficient: float = Field(1.0, gt=0, le=12)
    measurements: Points = Field(default_factory=list, max_length=200, description="Measured points [t, value]. Without a "
                                                                                   "rate constant the curve goes through them.")
    final: Optional[float] = Field(None, ge=0, description="Measured points: the value reached at the end, when it is known.")
    tangents: List[float] = Field(default_factory=list, max_length=4, description="Times where the tangent is drawn and the "
                                                                                  "rate computed; 0 for the initial rate.")
    others: List[Run] = Field(default_factory=list, max_length=4, description="More curves: another k, concentration or "
                                                                              "temperature.")
    temperature: Optional[float] = Field(None, gt=-273.15, description="Temperature of the main curve, in degrees C.")
    activation_energy: Optional[float] = Field(None, gt=0, description="In kJ/mol, for the curves at other temperatures.")
    label: Optional[str] = Field(None, max_length=60, description="Name of the main curve, when there are several.")
    time_unit: TimeUnit = "s"
    duration: Optional[float] = Field(None, gt=0, description="End of the time axis.")
    x_step: Optional[float] = Field(None, gt=0, description="Graduations of the horizontal axis every so many units of time; chosen when omitted.")
    y_step: Optional[float] = Field(None, gt=0, description="Graduations of the vertical axis every so many units.")
    show: ProgressShow = Field(default_factory=ProgressShow)

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        data = aliases(data, {"k": "rate_constant", "C0": "initial", "c0": "initial", "initial_concentration": "initial",
                              "points": "measurements", "data": "measurements", "t_half": "half_life", "T": "temperature",
                              "Ea": "activation_energy", "tangent": "tangents", "reactant": "species", "t_max": "duration", "time_step": "x_step"})
        if not isinstance(data, dict):
            return data
        if isinstance(data.get("initial"), str):
            found = read_number(data["initial"])
            if found is None:
                raise ValueError(f"initial: '{data['initial']}' is not a number")
            data["initial"] = found[0]
            if found[1]:
                data.setdefault("unit", found[1])
        unit = _time(data.get("time_unit")) if data.get("time_unit") else _time_of(data)
        if unit in LAB_UNITS["s"]:
            data = _timed(dict(data, time_unit=unit), unit)
            if isinstance(data.get("others"), list):
                data["others"] = [_timed(aliases(r, {"k": "rate_constant"}), unit) if isinstance(r, dict) else r for r in data["others"]]
        return data

    @field_validator("measurements", mode="before")
    @classmethod
    def _points(cls, value: Any) -> Any:
        return points_field(value)

    @field_validator("tangents", mode="before")
    @classmethod
    def _list(cls, value: Any) -> Any:
        return value if isinstance(value, (list, tuple)) or value is None else [value]

    @field_validator("time_unit", mode="before")
    @classmethod
    def _unit(cls, value: Any) -> Any:
        return _time(value)

    @model_validator(mode="after")
    def _enough(self) -> "ProgressScene":
        if self.measurements:
            self.measurements = sorted(self.measurements)
            if len({t for t, _ in self.measurements}) != len(self.measurements):
                raise ValueError("two measurements have the same time")
            if len(self.measurements) < 3:
                raise ValueError("a curve needs at least three measurements")
        if self.rate_constant is None and self.half_life is None:
            if not self.measurements:
                raise ValueError("give the 'rate_constant' or the 'half_life' and the 'initial' value, or 'measurements'; for a curve "
                                 "without values, set 'qualitative' to true")
        elif self.initial is None:
            raise ValueError("give the 'initial' value")
        if self.rate_constant is not None and self.half_life is not None:
            c = self.initial
            half = {0: c / 2, 1: 0.6931471805599453, 2: 1 / c}[self.order] / (self.rate_constant * self.coefficient)
            if abs(half - self.half_life) > 0.02 * self.half_life:
                raise ValueError(f"the data disagree: with this 'rate_constant' the half-life is {half:.3g}, not {self.half_life:g}; give one of them")
        for run in self.others:
            if run.temperature is not None and run.rate_constant is None and (
                    self.temperature is None or self.activation_energy is None):
                raise ValueError("a curve at another temperature needs the 'temperature' of the main curve and the "
                                 "'activation_energy'")
        return self


class LinearScene(Spec):
    """C, ln C or 1/C against time: the straight one tells the order."""

    type: Literal["linear"] = "linear"
    measurements: Points = Field(..., min_length=3, max_length=100, description="Measured points [t, concentration].")
    orders: List[Literal[0, 1, 2]] = Field(default_factory=lambda: [1], min_length=1, max_length=3, description=(
        "Orders tried, one graph for each."))
    species: Optional[str] = Field(None, max_length=40)
    unit: Optional[str] = Field(None, max_length=20)
    coefficient: float = Field(1.0, gt=0, le=12)
    time_unit: TimeUnit = "s"
    grid: bool = True

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        return aliases(data, {"points": "measurements", "data": "measurements", "order": "orders"})

    @field_validator("measurements", mode="before")
    @classmethod
    def _points(cls, value: Any) -> Any:
        return points_field(value)

    @field_validator("orders", mode="before")
    @classmethod
    def _list(cls, value: Any) -> Any:
        return value if isinstance(value, (list, tuple)) else [value]

    @field_validator("time_unit", mode="before")
    @classmethod
    def _unit(cls, value: Any) -> Any:
        return _time(value)

    @model_validator(mode="after")
    def _positive(self) -> "LinearScene":
        if any(c <= 0 for _, c in self.measurements):
            raise ValueError("ln C and 1/C need concentrations above zero")
        self.measurements = sorted(self.measurements)
        return self


class ArrheniusScene(Spec):
    """ln k against 1/T: the slope gives the activation energy."""

    type: Literal["arrhenius"] = "arrhenius"
    measurements: Points = Field(..., min_length=2, max_length=60, description="Points [temperature, k].")
    temperature_unit: Literal["C", "K"] = Field("C", description="Unit of the temperatures given.")
    rate_unit: Optional[str] = Field(None, max_length=30, description="Unit of k, written with the results: 's-1', 'L/mol/s'.")
    grid: bool = True

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        return aliases(data, {"points": "measurements", "data": "measurements"})

    @field_validator("measurements", mode="before")
    @classmethod
    def _points(cls, value: Any) -> Any:
        return points_field(value)

    @field_validator("temperature_unit", mode="before")
    @classmethod
    def _unit(cls, value: Any) -> Any:
        return {"°c": "C", "c": "C", "celsius": "C", "kelvin": "K", "k": "K"}.get(str(value).lower(), value)

    @model_validator(mode="after")
    def _range(self) -> "ArrheniusScene":
        shift = 273.15 if self.temperature_unit == "C" else 0.0
        if any(t + shift <= 0 or k <= 0 for t, k in self.measurements):
            raise ValueError("temperatures must be above absolute zero and rate constants above zero")
        if len({t for t, _ in self.measurements}) < 2:
            raise ValueError("a line needs two temperatures")
        return self


class BoltzmannScene(LabPart):
    """How many molecules have each energy, and the share above the activation energy."""

    units = {"temperatures": "degC", "activation_energy": "kJ/mol", "catalysed_energy": "kJ/mol"}

    type: Literal["boltzmann"] = "boltzmann"
    temperatures: List[float] = Field(..., min_length=1, max_length=3, description="In degrees C.")
    activation_energy: Optional[float] = Field(None, gt=0, le=1000, description="In kJ/mol.")
    catalysed_energy: Optional[float] = Field(None, gt=0, le=1000, description="Activation energy with a catalyst, in kJ/mol.")
    shade: bool = Field(True, description="Fill the area of the molecules that can react.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        data = aliases(data, {"temperature": "temperatures", "Ea": "activation_energy", "T": "temperatures",
                              "Ea_catalysed": "catalysed_energy", "catalyzed_energy": "catalysed_energy"})
        if isinstance(data, dict) and isinstance(data.get("temperatures"), (int, float)):
            data["temperatures"] = [data["temperatures"]]
        return data

    @model_validator(mode="after")
    def _order(self) -> "BoltzmannScene":
        if any(t <= -273.15 for t in self.temperatures):
            raise ValueError("a temperature is above -273.15 degrees C")
        if self.catalysed_energy is not None and (self.activation_energy is None or self.catalysed_energy >= self.activation_energy):
            raise ValueError("a catalyst lowers the activation energy: 'catalysed_energy' must be below 'activation_energy'")
        return self


Scene = Annotated[Union[ProgressScene, LinearScene, ArrheniusScene, BoltzmannScene], Field(discriminator="type")]
_KINDS = {"concentration": "progress", "kinetics": "progress", "decay": "progress", "curve": "progress", "order": "linear",
          "linearised": "linear", "linearized": "linear", "maxwell_boltzmann": "boltzmann", "distribution": "boltzmann"}


def _guess(data: Dict[str, Any]) -> Optional[str]:
    if "temperatures" in data:
        return "boltzmann"
    if "orders" in data:
        return "linear"
    return "progress" if set(data) & {"rate_constant", "k", "half_life", "measurements", "points", "initial", "C0"} else None


class ReactionKineticsSpec(LabSpec):
    """How fast a reaction goes."""

    scene: Scene

    @model_validator(mode="before")
    @classmethod
    def _flat(cls, data: Any) -> Any:
        data = flatten(cls, data, _KINDS, _guess)
        scene = data.get("scene") if isinstance(data, dict) and data.get("qualitative") else None
        if isinstance(scene, dict) and scene.get("type", "progress") == "progress" and not {
                "rate_constant", "k", "half_life", "t_half", "initial", "C0", "c0", "measurements", "points", "data"} & set(scene):
            data = {**data, "scene": {**scene, "rate_constant": 1.0, "initial": 1.0}}      # only the shape: never written
        return data
