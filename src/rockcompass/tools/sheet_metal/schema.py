"""Specification of the ``sheet_metal`` tool.

A sheet metal part (a cylindrical shell, a cylinder cut by an oblique plane, a
frustum of a cone, a branch pipe on a main pipe, a segmented elbow or a bent
part) with its dimensions in millimetres. The engine computes its flat
pattern (development) on the mean diameter: radii, sector angle, generatrix
lengths, developed length.
"""

from typing import List, Literal, Optional

from pydantic import Field, field_validator, model_validator

from .._base import Spec

PARTS = ("cylinder", "oblique_cylinder", "frustum", "branch", "elbow", "bent_part")
PART_FIELDS = {
    "cylinder": {"diameter", "height"},
    "oblique_cylinder": {"diameter", "min_height", "cut_angle"},
    "frustum": {"large_diameter", "small_diameter", "height"},
    "branch": {"diameter", "main_diameter", "height"},
    "elbow": {"diameter", "bend_radius", "bend_angle", "elements"},
    "bent_part": {"straight_lengths", "bend_angles", "inner_radius", "neutral_factor", "width"},
}
REQUIRED = {
    "cylinder": ("diameter", "height"),
    "oblique_cylinder": ("diameter", "min_height", "cut_angle"),
    "frustum": ("large_diameter", "small_diameter", "height"),
    "branch": ("diameter", "main_diameter", "height"),
    "elbow": ("diameter", "bend_radius"),
    "bent_part": ("straight_lengths", "bend_angles"),
}
COMMON_FIELDS = {"part", "figure", "title", "thickness", "diameter_type", "generatrices", "show", "decimal_sign"}

_PART_ALIASES = {
    "shell": "cylinder", "virole": "cylinder", "cylindrical_shell": "cylinder",
    "cut_cylinder": "oblique_cylinder", "truncated_cylinder": "oblique_cylinder",
    "cylindre_coupe_biais": "oblique_cylinder",
    "truncated_cone": "frustum", "cone": "frustum", "tronc_de_cone": "frustum",
    "branch_pipe": "branch", "tee": "branch", "piquage": "branch",
    "segmented_elbow": "elbow", "lobster_back_bend": "elbow", "bend": "elbow", "coude": "elbow",
    "bent": "bent_part", "folded_part": "bent_part", "piece_pliee": "bent_part",
}
_FIGURE_ALIASES = {"piece": "part", "developpement": "development", "flat_pattern": "development",
                   "piece_et_developpement": "part_and_development", "both": "part_and_development"}
_DIAMETER_ALIASES = {"moyen": "mean", "interieur": "inside", "inner": "inside", "internal": "inside",
                     "exterieur": "outside", "outer": "outside", "external": "outside"}
_BAD = "\\{}%#&~$"


def _key(value) -> str:
    return str(value or "").strip().lower().replace(" ", "_").replace("-", "_")


class SheetShow(Spec):
    dimensions: bool = Field(True, description="Dimensions of the part and of its development.")
    generatrices: bool = Field(True, description="Numbered generatrices, on the part and on the development.")
    values: bool = Field(True, description="Computed values written on the development (R, r, theta, pi D, "
                                           "lengths); false leaves them for the student to compute.")
    table: bool = Field(False, description="Table of the generatrix lengths under the development.")


class SheetMetalSpec(Spec):
    part: Literal["cylinder", "oblique_cylinder", "frustum", "branch", "elbow", "bent_part"] = Field(
        ..., description="cylinder (shell), oblique_cylinder (cut by an oblique plane), frustum (of a right cone), "
                         "branch (pipe on a main pipe, perpendicular axes that meet), elbow (segmented), bent_part.")
    figure: Literal["part", "development", "part_and_development"] = "part_and_development"
    title: Optional[str] = Field(None, max_length=80)
    thickness: float = Field(2.0, gt=0, le=40, description="Sheet thickness e (mm).")
    diameter_type: Literal["mean", "inside", "outside"] = Field(
        "mean", description="The diameters given are mean (default), inside or outside diameters; the "
                            "development always uses the mean diameter.")
    generatrices: int = Field(12, ge=8, le=24, description="Number of generatrices, a multiple of 4.")
    diameter: Optional[float] = Field(None, gt=5, le=5000, description="Cylinder, oblique cylinder, elbow: "
                                                                        "diameter. Branch: diameter of the branch.")
    height: Optional[float] = Field(None, gt=1, le=10000, description="Cylinder and frustum: height. Branch: "
                                                                        "height of the top of the branch above "
                                                                        "the axis of the main pipe.")
    min_height: Optional[float] = Field(None, ge=0, le=10000, description="Oblique cylinder: shortest generatrix.")
    cut_angle: Optional[float] = Field(None, gt=0, lt=75, description="Oblique cylinder: angle of the cutting "
                                                                      "plane with the horizontal (degrees).")
    large_diameter: Optional[float] = Field(None, gt=5, le=10000, description="Frustum: large diameter.")
    small_diameter: Optional[float] = Field(None, gt=0, le=10000, description="Frustum: small diameter.")
    main_diameter: Optional[float] = Field(None, gt=5, le=10000, description="Branch: diameter of the main pipe.")
    bend_radius: Optional[float] = Field(None, gt=0, le=20000, description="Elbow: bend radius, at the axis.")
    bend_angle: float = Field(90, gt=0, le=180, description="Elbow: total angle (degrees).")
    elements: int = Field(3, ge=2, le=8, description="Elbow: number of elements, the two end half-elements "
                                                     "included.")
    straight_lengths: List[float] = Field(default_factory=list, max_length=12,
                                          description="Bent part: lengths of the flat portions, in order, "
                                                      "between the bends.")
    bend_angles: List[float] = Field(default_factory=list, max_length=11,
                                     description="Bent part: angle of each bend (degrees), positive to the left, "
                                                 "negative to the right.")
    inner_radius: float = Field(2.0, ge=0, le=500, description="Bent part: inside bend radius.")
    neutral_factor: float = Field(0.5, gt=0, le=0.5, description="Bent part: position of the neutral fibre, k "
                                                                 "times e from the inside; 0.5 = mid-thickness.")
    width: float = Field(60, gt=1, le=5000, description="Bent part: width of the strip (blank).")
    show: SheetShow = Field(default_factory=SheetShow)
    decimal_sign: Literal[".", ","] = Field(".", description="Decimal sign of the numbers on the figure.")

    @field_validator("part", mode="before")
    @classmethod
    def _part(cls, value):
        return _PART_ALIASES.get(_key(value), _key(value))

    @field_validator("figure", mode="before")
    @classmethod
    def _figure(cls, value):
        return _FIGURE_ALIASES.get(_key(value), _key(value))

    @field_validator("diameter_type", mode="before")
    @classmethod
    def _dtype(cls, value):
        return _DIAMETER_ALIASES.get(_key(value), _key(value))

    @field_validator("title")
    @classmethod
    def _title(cls, value):
        if value is not None and any(ch in value for ch in _BAD):
            raise ValueError("the title cannot contain \\ { } % # & ~ $")
        return value

    @field_validator("generatrices")
    @classmethod
    def _multiple_of_four(cls, value):
        if value % 4:
            raise ValueError("the number of generatrices must be a multiple of 4 (8, 12, 16, 20 or 24)")
        return value

    def mean(self, d: float) -> float:
        """Mean diameter from a diameter of the given type."""
        if self.diameter_type == "inside":
            return d + self.thickness
        if self.diameter_type == "outside":
            return d - self.thickness
        return d

    @model_validator(mode="after")
    def _check(self):
        p = self.part
        foreign = sorted(f for f in self.model_fields_set - COMMON_FIELDS - PART_FIELDS[p])
        if foreign:
            raise ValueError(f"{', '.join(foreign)} do not belong to a {p}; its fields are "
                             f"{', '.join(sorted(PART_FIELDS[p]))}")
        missing = [f for f in REQUIRED[p] if getattr(self, f) is None or (isinstance(getattr(self, f), list)
                                                                         and not getattr(self, f))]
        if missing:
            raise ValueError(f"a {p} needs {', '.join(missing)}")
        for name in ("diameter", "large_diameter", "small_diameter", "main_diameter"):
            value = getattr(self, name)
            if value is not None and self.mean(value) <= 2 * self.thickness:
                raise ValueError(f"the sheet is too thick for {name} {value:g} mm")
        if p == "frustum" and self.small_diameter >= self.large_diameter:
            raise ValueError("the small diameter of a frustum must be less than its large diameter")
        if p == "branch":
            if self.diameter > self.main_diameter:
                raise ValueError("the branch cannot be larger than the main pipe")
            if self.height <= self.mean(self.main_diameter) / 2:
                raise ValueError("the height of the branch, from the axis of the main pipe, must exceed the "
                                 "radius of the main pipe")
        if p == "elbow" and self.bend_radius <= self.mean(self.diameter) / 2:
            raise ValueError("the bend radius must exceed the radius of the pipe")
        if p == "bent_part":
            if len(self.straight_lengths) < 2 or len(self.bend_angles) != len(self.straight_lengths) - 1:
                raise ValueError("a bent part needs n flat portions and n - 1 bend angles")
            if any(a == 0 or abs(a) > 180 for a in self.bend_angles):
                raise ValueError("each bend angle is between 0 and 180 degrees, signed")
            if any(length <= 0 or length > 10000 for length in self.straight_lengths):
                raise ValueError("the flat portions have lengths between 0 and 10000 mm")
        return self
