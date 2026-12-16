"""Specification of the ``foundation_section`` tool.

The cross-section of a masonry wall on a strip footing, as drawn in quantity
surveying (bill of quantities) exercises: lean concrete blinding, footing,
sloped top, wall, ring beam, trench, backfill, natural ground level and, if
wanted, a slab on grade over hardcore. Every size is in centimetres; the wall
length, for the quantities, is in metres.
"""

from typing import Literal, Optional

from pydantic import Field, field_validator, model_validator

from .._base import Spec

_MATERIAL_ALIASES = {
    "block": "blocks", "concrete_blocks": "blocks", "hollow_blocks": "blocks", "cinder_blocks": "blocks",
    "agglos": "blocks", "parpaings": "blocks",
    "brick": "bricks", "briques": "bricks",
    "stone": "rubble", "rubble_stone": "rubble", "stones": "rubble", "moellons": "rubble",
    "reinforced_concrete": "concrete", "concrete_wall": "concrete", "beton": "concrete",
}
_LABEL_ALIASES = {"name": "names", "number": "numbers", "numbered": "numbers", "off": "none", "no": "none"}
_SIDE_ALIASES = {"inside_right": "right", "inside_left": "left"}
_BAD = "\\{}%#&~$"


def _key(value) -> str:
    return str(value or "").strip().lower().replace(" ", "_").replace("-", "_")


class SlabOnGrade(Spec):
    """A ground-floor slab on hardcore, on one side of the wall (inside the building)."""
    side: Literal["right", "left"] = Field("right", description="Side of the wall the slab is on.")
    hardcore: float = Field(15, ge=0, le=40, description="Thickness of the hardcore (stone fill), cm; 0 = none.")
    thickness: float = Field(8, gt=0, le=25, description="Thickness of the concrete slab (cm).")
    width: float = Field(80, gt=10, le=300, description="Length of slab drawn from the wall face (cm).")

    @field_validator("side", mode="before")
    @classmethod
    def _side(cls, value):
        return _SIDE_ALIASES.get(_key(value), _key(value))


class FoundationSectionSpec(Spec):
    title: Optional[str] = Field(None, max_length=80, description="Title over the figure, e.g. 'Section A-A'.")
    lean_thickness: float = Field(5, ge=0, le=20, description="Lean concrete blinding: thickness (cm); 0 = none.")
    lean_overhang: float = Field(5, ge=0, le=30, description="Blinding overhang on each side of the footing (cm).")
    footing_width: float = Field(60, gt=10, le=400, description="Strip footing: width (cm).")
    footing_height: float = Field(20, gt=5, le=150, description="Strip footing: height of its rectangular part (cm).")
    sloped_top_height: float = Field(15, ge=0, le=60, description="Sloped top of the footing, from its edges up "
                                                                  "to the wall faces (cm); 0 = flat top.")
    wall_thickness: float = Field(20, gt=5, le=100, description="Wall thickness (cm).")
    wall_height: float = Field(320, gt=10, le=1500, description="Wall height from the top of the footing to the "
                                                               "ring beam (cm). A tall wall is drawn broken, with "
                                                               "its true height dimensioned.")
    wall_material: Literal["blocks", "bricks", "rubble", "concrete"] = Field(
        "blocks", description="Concrete blocks, bricks, rubble stone or a concrete wall.")
    ring_beam_height: float = Field(20, ge=0, le=60, description="Reinforced concrete ring beam on top of the "
                                                                 "wall (cm); 0 = none.")
    ground_above_footing: float = Field(10, ge=-60, le=200, description="Natural ground level above the top of "
                                                                        "the footing (cm): the buried height of "
                                                                        "the wall.")
    trench_overwidth: float = Field(0, ge=0, le=60, description="Working space dug on each side of the blinding (cm).")
    slab: Optional[SlabOnGrade] = Field(None, description="Ground-floor slab on hardcore (optional).")
    labels: Literal["names", "numbers", "none"] = Field("names", description="Part names with leader lines, "
                                                                            "circled numbers to quote in a "
                                                                            "statement, or nothing.")
    dimensions: bool = Field(True, description="Dimensions in cm.")
    wall_length: float = Field(10.0, gt=0, le=1000, description="Length of the wall (m), for the quantities.")
    cement_reinforced: float = Field(350, ge=150, le=500, description="Cement content of the reinforced "
                                                                      "concrete (kg/m3).")
    cement_lean: float = Field(150, ge=100, le=400, description="Cement content of the blinding (kg/m3).")
    cement_bag: float = Field(50, gt=0, le=100, description="Mass of a bag of cement (kg).")
    units_per_m2: Optional[float] = Field(None, gt=0, le=200, description="Masonry units per m2 of wall: "
                                                                          "12.5 for 20 x 40 cm blocks by "
                                                                          "default; give it for bricks.")
    decimal_sign: Literal[".", ","] = Field(".", description="Decimal sign of the numbers on the figure.")

    @field_validator("wall_material", mode="before")
    @classmethod
    def _material(cls, value):
        return _MATERIAL_ALIASES.get(_key(value), _key(value))

    @field_validator("labels", mode="before")
    @classmethod
    def _labels(cls, value):
        if value is False:
            return "none"
        if value is True:
            return "names"
        return _LABEL_ALIASES.get(_key(value), _key(value))

    @field_validator("title")
    @classmethod
    def _title(cls, value):
        if value is not None and any(ch in value for ch in _BAD):
            raise ValueError("the title cannot contain \\ { } % # & ~ $")
        return value

    @model_validator(mode="after")
    def _check(self):
        if self.wall_thickness >= self.footing_width:
            raise ValueError("the wall must be thinner than the footing (wall_thickness < footing_width)")
        if self.ground_above_footing < -self.sloped_top_height:
            raise ValueError("the natural ground cannot be below the top of the rectangular part of the footing "
                             "(ground_above_footing >= -sloped_top_height)")
        if self.ground_above_footing >= self.wall_height:
            raise ValueError("the natural ground must stay below the top of the wall "
                             "(ground_above_footing < wall_height)")
        if self.wall_material == "concrete" and self.units_per_m2 is not None:
            raise ValueError("'units_per_m2' counts masonry units; a concrete wall has none")
        return self
