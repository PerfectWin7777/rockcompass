"""Specification of the ``reinforced_concrete`` tool.

You describe the formwork (in cm) and the steel (number and diameter of the
bars, stirrup spacings); the tool places every bar and every stirrup, computes
the steel areas, the effective depth, the ratios and the number of stirrups,
and refuses a reinforcement that cannot be built (bars that do not fit, a
cover larger than the section).

Units: centimetres for the formwork, the cover and the spacings; millimetres
for the bar diameters (a 12 mm bar is ``12``).
"""

import math
from typing import List, Literal, Optional

from pydantic import Field, field_validator, model_validator

from ...render.escape import safe_text
from .._base import Spec

BAR_DIAMETERS = [6, 8, 10, 12, 14, 16, 20, 25, 32, 40]

_ELEMENT_ALIASES = {
    "beam": "beam", "girder": "beam",
    "column": "column", "pillar": "column", "post": "column",
    "footing": "footing", "pad_footing": "footing", "spread_footing": "footing", "isolated_footing": "footing",
}
_VIEW_ALIASES = {"plan_view": "plan", "section_and_plan_view": "section_and_plan", "cross_section": "section"}


def bar_area_cm2(count: int, diameter_mm: float) -> float:
    return count * math.pi * (diameter_mm / 10) ** 2 / 4


def _diameter(value) -> int:
    text = str(value).upper()
    for mark in ("HA", "Ø", "PHI", "#", "T", "H", "Y", "R"):
        text = text.replace(mark, "")
    try:
        d = int(round(float(text.strip())))
    except ValueError:
        raise ValueError(f"'{value}' is not a bar diameter; give it in mm, for example 12") from None
    if d not in BAR_DIAMETERS:
        raise ValueError(f"there is no {d} mm reinforcing bar; usual diameters: {BAR_DIAMETERS}")
    return d


class BarGroup(Spec):
    count: Optional[int] = Field(None, ge=1, le=40, description="Number of bars.")
    diameter: int = Field(..., description="Diameter in mm (6 to 40).")
    spacing: Optional[float] = Field(None, gt=4, le=40,
                                     description="Footing meshes only: spacing in cm instead of a count.")

    @field_validator("diameter", mode="before")
    @classmethod
    def _bar(cls, value):
        return _diameter(value)

    @model_validator(mode="after")
    def _count_or_spacing(self):
        if (self.count is None) == (self.spacing is None):
            raise ValueError("give either the number of bars ('count') or, for a footing mesh, their 'spacing'")
        return self

    @property
    def area(self) -> float:
        return bar_area_cm2(self.count or 0, self.diameter)


class SpacingRun(Spec):
    count: Optional[int] = Field(None, ge=1, le=60, description="Number of spaces; absent: up to mid-span.")
    spacing: float = Field(..., gt=2, le=60, description="Spacing in cm.")


class Stirrups(Spec):
    diameter: int = Field(6, description="Stirrup (link, tie) diameter in mm.")
    first: Optional[float] = Field(None, gt=0, le=30, description="From the face of the support to the first stirrup "
                                                                   "(cm); default half the first spacing.")
    spacings: List[SpacingRun] = Field(default_factory=lambda: [SpacingRun(spacing=20)], min_length=1, max_length=6,
                                       description="Runs from each support toward mid-span, e.g. 3 x 12 then 20.")

    @field_validator("diameter", mode="before")
    @classmethod
    def _bar(cls, value):
        return _diameter(value)


class ConcreteShow(Spec):
    dimensions: bool = Field(True, description="Formwork dimensions and the cover.")
    bar_labels: bool = Field(True, description="Bar marks such as '3 Ø14' on leader lines.")
    stirrup_spacing: bool = Field(True, description="Chain of stirrup spacings under an elevation.")
    steel_area: bool = Field(False, description="Computed steel area and stirrup count written on the figure.")


class ReinforcedConcreteSpec(Spec):
    element: Literal["beam", "column", "footing"]
    view: Literal["section", "elevation", "section_and_elevation", "plan", "section_and_plan"] = "section"
    title: Optional[str] = Field(None, max_length=80)
    section_name: str = Field("A", description="Letter of the cutting plane (A gives 'Section A-A').")
    # Formwork (cm)
    width: float = Field(..., gt=5, le=600, description="Beam or column: width b. Footing: width B.")
    height: float = Field(..., gt=5, le=600, description="Beam: depth h. Column: other side. Footing: thickness.")
    length: Optional[float] = Field(None, gt=10, le=3000, description="Beam: clear span between supports. "
                                                                       "Column: height. Footing: length A.")
    circular: bool = Field(False, description="Circular column (diameter = width).")
    support_width: float = Field(20, gt=5, le=100, description="Beam: width of the supports (cm).")
    column_width: Optional[float] = Field(None, gt=5, le=200, description="Footing: side a of the column (along A).")
    column_depth: Optional[float] = Field(None, gt=5, le=200, description="Footing: side b of the column (along B).")
    cover: Optional[float] = Field(None, ge=1, le=10, description="Concrete cover (cm); default 3, 5 for a footing.")
    blinding: bool = Field(True, description="Footing: 5 cm of blinding concrete drawn under it.")
    # Steel
    bottom: List[BarGroup] = Field(default_factory=list, max_length=3,
                                   description="Beam: bottom layers, the first layer first.")
    top: Optional[BarGroup] = Field(None, description="Beam: top bars.")
    longitudinal: Optional[BarGroup] = Field(None, description="Column: longitudinal bars.")
    mesh_a: Optional[BarGroup] = Field(None, description="Footing: bottom bars parallel to the length A.")
    mesh_b: Optional[BarGroup] = Field(None, description="Footing: bottom bars parallel to the width B.")
    starters: Optional[BarGroup] = Field(None, description="Footing: starter bars of the column.")
    stirrups: Stirrups = Field(default_factory=Stirrups)
    show: ConcreteShow = Field(default_factory=ConcreteShow)
    bar_notation: Literal["phi", "HA", "H", "T"] = Field(
        "phi", description="How bars are written: '3 Ø14', '3 HA 14' (France), '3H14' or '3T14' (UK).")
    decimal_sign: Literal[".", ","] = Field(".", description="Decimal sign of the numbers on the figure.")

    @field_validator("element", mode="before")
    @classmethod
    def _element(cls, value):
        key = str(value or "").strip().lower().replace(" ", "_").replace("-", "_")
        return _ELEMENT_ALIASES.get(key, key)

    @field_validator("view", mode="before")
    @classmethod
    def _view(cls, value):
        key = str(value or "").strip().lower().replace(" ", "_").replace("-", "_")
        return _VIEW_ALIASES.get(key, key)

    @field_validator("title")
    @classmethod
    def _title(cls, value):
        if value is not None and any(ch in value for ch in "\\{}%#&~$"):
            raise ValueError("the title cannot contain \\ { } % # & ~ $")
        return value

    @field_validator("section_name", mode="before")
    @classmethod
    def _section(cls, value):
        text = "".join(ch for ch in str(value or "A").upper() if ch.isalnum() and safe_text(ch))[:2]
        return text or "A"

    @property
    def c(self) -> float:
        return self.cover if self.cover is not None else (5.0 if self.element == "footing" else 3.0)

    @model_validator(mode="after")
    def _check(self):
        el = self.element
        groups = [("bottom", g) for g in self.bottom] + [
            (n, getattr(self, n)) for n in ("top", "longitudinal", "starters") if getattr(self, n)]
        for name, g in groups:
            if g.spacing is not None:
                raise ValueError(f"'{name}': give the number of bars ('count'); a spacing is only for footing meshes")
        unused = {"beam": ("longitudinal", "mesh_a", "mesh_b", "starters"),
                  "column": ("top", "mesh_a", "mesh_b", "starters"),
                  "footing": ("top", "longitudinal")}[el]
        for name in unused:
            if getattr(self, name):
                raise ValueError(f"a {el} has no '{name}' bars")
        if el != "beam" and self.bottom:
            raise ValueError(f"a {el} has no 'bottom' layers" + (" (use mesh_a and mesh_b)" if el == "footing" else ""))
        if el == "beam":
            if not self.bottom:
                raise ValueError("beam: give at least one bottom layer ('bottom')")
            if self.view in ("plan", "section_and_plan"):
                raise ValueError("beam: the view is 'section', 'elevation' or 'section_and_elevation'")
            if "elevation" in self.view and not self.length:
                raise ValueError("beam elevation: give the clear span between supports ('length', in cm)")
            for g in self.bottom:
                if g.count < 2:
                    raise ValueError("beam: at least 2 bars per bottom layer (one in each corner of the stirrup)")
        elif el == "column":
            if not self.longitudinal:
                raise ValueError("column: give the longitudinal bars ('longitudinal')")
            n = self.longitudinal.count
            if self.circular and n < 6:
                raise ValueError("circular column: at least 6 longitudinal bars")
            if not self.circular and (n < 4 or n % 2):
                raise ValueError("rectangular column: an even number of bars, at least 4 (one in each corner)")
            if self.view in ("plan", "section_and_plan"):
                raise ValueError("column: the view is 'section', 'elevation' or 'section_and_elevation'")
            if "elevation" in self.view and not self.length:
                raise ValueError("column elevation: give its height ('length', in cm)")
        else:
            if not self.length:
                raise ValueError("footing: give the length A ('length'), the width B ('width') and the "
                                 "thickness ('height'), in cm")
            if not self.mesh_a or not self.mesh_b:
                raise ValueError("footing: give the bottom bars parallel to A ('mesh_a') and to B ('mesh_b')")
            if not (self.column_width and self.column_depth):
                raise ValueError("footing: give the sides of the column ('column_width', 'column_depth')")
            if self.column_width >= self.length or self.column_depth >= self.width:
                raise ValueError("footing: the column must be smaller than the footing")
            if "elevation" in self.view:
                raise ValueError("footing: the view is 'section', 'plan' or 'section_and_plan'")
        if 2 * self.c >= min(self.width, self.height):
            raise ValueError("the cover is too large for the section")
        return self
