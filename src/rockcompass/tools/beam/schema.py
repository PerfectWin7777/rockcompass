"""Specification of the ``beam`` tool.

You describe the beam only: its length, its supports and its loads, and what
the figure should show. The reactions, the shear force V(x), the bending
moment M(x), their extreme values and, when asked, the deflection are
computed by the tool, never written by hand.
"""

from typing import Annotated, List, Literal, Optional

from pydantic import Field, field_validator, model_validator

from .._base import Spec

Name = Annotated[str, Field(min_length=1, max_length=12, pattern=r"^[A-Za-z][A-Za-z0-9_']*$")]

MAX_LOADS = 16
MAX_SUPPORTS = 6

_SUPPORT_ALIASES = {
    "hinge": "pin", "pinned": "pin", "pin": "pin",
    "roller": "roller", "simple": "roller", "sliding": "roller",
    "fixed": "fixed", "clamped": "fixed", "built_in": "fixed", "encastre": "fixed",
}


class Support(Spec):
    name: Name = Field(..., description="Name of the support point (A, B...).")
    x: float = Field(..., ge=0, description="Position from the left end of the beam.")
    type: Literal["pin", "roller", "fixed"] = Field(
        "roller", description="'pin' (hinge), 'roller', or 'fixed' (built-in end, at x = 0 or x = length)."
    )

    @field_validator("type", mode="before")
    @classmethod
    def _alias(cls, value):
        key = str(value or "").strip().lower().replace(" ", "_").replace("-", "_")
        return _SUPPORT_ALIASES.get(key, key)


class PointLoad(Spec):
    name: Optional[Name] = None
    x: float = Field(..., ge=0)
    value: float = Field(..., description="Magnitude; positive acts downward, negative upward.")

    @field_validator("value")
    @classmethod
    def _nonzero(cls, value):
        if abs(value) < 1e-12:
            raise ValueError("a point load of zero draws nothing")
        return value


class DistributedLoad(Spec):
    name: Optional[Name] = None
    x_start: float = Field(..., ge=0)
    x_end: float = Field(..., ge=0)
    q_start: float = Field(..., description="Intensity at the start, per unit length, positive downward.")
    q_end: Optional[float] = Field(
        None, description="Intensity at the end (triangular or trapezoidal load). Omitted: uniform load."
    )

    @model_validator(mode="after")
    def _check(self):
        if self.x_end <= self.x_start:
            raise ValueError("x_end must be greater than x_start")
        if self.q_end is None:
            self.q_end = self.q_start
        if abs(self.q_start) < 1e-12 and abs(self.q_end) < 1e-12:
            raise ValueError("a distributed load of zero draws nothing")
        if self.q_start * self.q_end < 0:
            raise ValueError("a distributed load changes direction: split it into two loads")
        return self


class Couple(Spec):
    name: Optional[Name] = None
    x: float = Field(..., ge=0)
    value: float = Field(..., description="Applied moment; positive is counterclockwise.")

    @field_validator("value")
    @classmethod
    def _nonzero(cls, value):
        if abs(value) < 1e-12:
            raise ValueError("a couple of zero draws nothing")
        return value


class BeamShow(Spec):
    """What the figure shows: the statement of an exercise or its solution."""

    load_values: bool = Field(True, description="Write the load values; false keeps only their names.")
    dimensions: bool = Field(True, description="Dimension lines for the supports and the loads.")
    reactions: Literal["none", "unknown", "values"] = Field(
        "none", description="Reaction arrows: none, named without a value (to be computed), or with values."
    )
    shear: Literal["drawn", "blank", "none"] = Field("drawn", description="Shear force diagram V(x).")
    moment: Literal["drawn", "blank", "none"] = Field("drawn", description="Bending moment diagram M(x).")
    deflection: Literal["drawn", "none"] = Field(
        "none", description="Deflected shape v(x); its values need 'EI'."
    )
    values: bool = Field(True, description="Write the remarkable values on the drawn diagrams.")
    max_moment: bool = Field(True, description="Mark the maximum moment, its value and position.")


class BeamSpec(Spec):
    title: Optional[str] = Field(None, max_length=80)
    length: float = Field(..., gt=0, le=1000)
    length_unit: Literal["m", "cm", "mm", "ft", "in"] = "m"
    force_unit: Literal["kN", "daN", "N", "MN", "kip", "lbf"] = "kN"
    supports: List[Support] = Field(..., min_length=1, max_length=MAX_SUPPORTS)
    point_loads: List[PointLoad] = Field(default_factory=list)
    distributed_loads: List[DistributedLoad] = Field(default_factory=list)
    couples: List[Couple] = Field(default_factory=list)
    EI: Optional[float] = Field(
        None, gt=0, description="Flexural rigidity in force_unit x length_unit^2 (for example kN m^2). "
        "Needed for deflection values; statically indeterminate beams are solved without it."
    )
    show: BeamShow = Field(default_factory=BeamShow)
    moment_positive_down: bool = Field(
        True, description="Draw positive (sagging) moments below the axis, on the tension side, as in civil "
        "engineering. false draws them above."
    )
    shear_convention: Literal["left", "right"] = Field(
        "left", description="'left': V(x) is the sum of the forces left of the section, upward positive. "
        "'right': the opposite sign."
    )
    shear_symbol: str = Field("V", pattern=r"^[A-Za-z]$", description="Letter of the shear force (V, or T "
                              "in French courses).")
    decimal_sign: Literal[".", ","] = Field(".", description="Decimal sign of the numbers on the figure.")
    decimals: int = Field(2, ge=0, le=4)

    @field_validator("title")
    @classmethod
    def _title(cls, value):
        if value is not None and any(ch in value for ch in "\\{}%#&~$"):
            raise ValueError("the title cannot contain \\ { } % # & ~ $")
        return value

    @model_validator(mode="after")
    def _check(self):
        length = self.length
        problems = []
        count = len(self.point_loads) + len(self.distributed_loads) + len(self.couples)
        if count == 0:
            problems.append("no load: add a point load, a distributed load or a couple")
        if count > MAX_LOADS:
            problems.append(f"at most {MAX_LOADS} loads")
        for s in self.supports:
            if s.x > length + 1e-9:
                problems.append(f"support {s.name} (x = {s.x}) is outside the beam (length {length})")
            if s.type == "fixed" and not (abs(s.x) < 1e-9 or abs(s.x - length) < 1e-9):
                problems.append(f"fixed support {s.name} must be at an end of the beam (x = 0 or x = {length})")
        for p in self.point_loads:
            if p.x > length + 1e-9:
                problems.append(f"point load at x = {p.x} is outside the beam (length {length})")
        for c in self.couples:
            if c.x > length + 1e-9:
                problems.append(f"couple at x = {c.x} is outside the beam (length {length})")
        for d in self.distributed_loads:
            if d.x_end > length + 1e-9:
                problems.append(f"distributed load up to x = {d.x_end} is outside the beam (length {length})")
        names = [s.name for s in self.supports]
        if len(set(names)) != len(names):
            problems.append("two supports have the same name")
        xs = sorted(s.x for s in self.supports)
        if any(b - a < 1e-9 for a, b in zip(xs, xs[1:])):
            problems.append("two supports are at the same place")
        if not any(s.type == "fixed" for s in self.supports) and len(self.supports) < 2:
            problems.append("unstable beam: use two supports or more, or a fixed end")
        if problems:
            raise ValueError("; ".join(problems))
        return self
