"""Specification of the ``building_section`` tool.

Schematic sections (not to scale) of building elements, as in construction
technology exercises: a rib-and-block floor, a solid slab floor, a timber
floor on battens, a flat roof with its layers, and a timber roof truss. Parts
carry circled numbers for the student to name, or their names. Sizes are in
centimetres for the floors and the roof layers, in metres for the spans.
"""

from typing import List, Literal, Optional

from pydantic import Field, field_validator, model_validator

from .._base import Spec

ROOF_LAYERS = ("screed_to_falls", "vapour_barrier", "insulation", "waterproofing", "protection")

_KIND_ALIASES = {
    "hollow_block_floor": "rib_and_block_floor", "beam_and_block_floor": "rib_and_block_floor",
    "rib_and_block": "rib_and_block_floor", "block_and_beam_floor": "rib_and_block_floor",
    "plancher_corps_creux": "rib_and_block_floor",
    "solid_slab": "solid_slab_floor", "slab_floor": "solid_slab_floor", "plancher_dalle_pleine": "solid_slab_floor",
    "wood_floor": "timber_floor", "floor_on_battens": "timber_floor", "plancher_bois": "timber_floor",
    "roof_terrace": "flat_roof", "terrace_roof": "flat_roof", "toiture_terrasse": "flat_roof",
    "roof_truss": "timber_truss", "king_post_truss": "timber_truss", "wooden_truss": "timber_truss",
    "ferme_bois": "timber_truss",
}
_LAYER_ALIASES = {
    "screed": "screed_to_falls", "falls": "screed_to_falls", "sloped_screed": "screed_to_falls",
    "forme_de_pente": "screed_to_falls",
    "vapor_barrier": "vapour_barrier", "vapour_control_layer": "vapour_barrier", "pare_vapeur": "vapour_barrier",
    "thermal_insulation": "insulation", "isolant": "insulation",
    "membrane": "waterproofing", "waterproofing_membrane": "waterproofing", "etancheite": "waterproofing",
}
_LABEL_ALIASES = {"number": "numbers", "numbered": "numbers", "numeros": "numbers", "name": "names",
                  "noms": "names", "off": "none", "aucun": "none"}
_FINISH_ALIASES = {"tile": "tiles", "tiling": "tiles", "carrelage": "tiles", "chape": "screed", "aucun": "none"}
_PROTECTION_ALIASES = {"gravels": "gravel", "gravillons": "gravel", "paving_slabs": "paving", "slabs": "paving",
                       "pavers": "paving", "dallettes": "paving"}
_TRUSS_ALIASES = {"king_post_only": "king_post", "poincon": "king_post", "struts": "king_post_and_struts",
                  "with_struts": "king_post_and_struts", "contrefiches": "king_post_and_struts"}
_BAD = "\\{}%#&~$"

#: The fields that belong to each kind (besides the common ones).
KIND_FIELDS = {
    "rib_and_block_floor": {"block_height", "topping", "joist_spacing", "show_mesh", "show_wall"},
    "solid_slab_floor": {"slab_thickness", "floor_finish", "show_wall"},
    "timber_floor": {"batten_width", "batten_height", "batten_spacing", "board_thickness", "batten_insulation"},
    "flat_roof": {"roof_layers", "protection", "slope_percent", "parapet", "upstand", "roof_length",
                  "min_thickness"},
    "timber_truss": {"truss", "span", "rise", "purlins_per_side", "ridge_purlin", "walls"},
}
COMMON_FIELDS = {"kind", "labels", "dimensions", "title", "decimal_sign"}


def _key(value) -> str:
    return str(value or "").strip().lower().replace(" ", "_").replace("-", "_")


class BuildingSectionSpec(Spec):
    kind: Literal["rib_and_block_floor", "solid_slab_floor", "timber_floor", "flat_roof", "timber_truss"] = \
        Field(..., description="The section to draw.")
    labels: Literal["numbers", "names", "none"] = Field(
        "numbers", description="Circled numbers for the student to name, the names written, or nothing.")
    dimensions: bool = Field(True, description="Usual dimensions (cm for floors, m for the truss).")
    title: Optional[str] = Field(None, max_length=80, description="Title under the figure; leave it out in a "
                                                                   "statement that has its own caption.")
    decimal_sign: Literal[".", ","] = Field(".", description="Decimal sign of the numbers on the figure.")

    # Rib-and-block floor (cm)
    block_height: float = Field(16, ge=8, le=30, description="Height of the hollow blocks (cm): 12, 16, 20, 25.")
    topping: float = Field(4, ge=3, le=8, description="Thickness of the concrete topping (cm).")
    joist_spacing: float = Field(60, ge=40, le=80, description="Centre-to-centre spacing of the joists (cm).")
    show_mesh: bool = Field(True, description="Welded mesh in the topping.")
    # Solid slab floor (cm)
    slab_thickness: float = Field(15, ge=8, le=30, description="Thickness of the solid slab (cm).")
    floor_finish: Literal["tiles", "screed", "none"] = Field("tiles", description="Finish on the slab: tiles on a "
                                                                                  "mortar bed, a screed, or none.")
    # Floors: support
    show_wall: bool = Field(True, description="Load-bearing wall (and ring beam) on the left; else a break line.")
    # Timber floor on battens (cm)
    batten_width: float = Field(7, ge=4, le=15, description="Batten width (cm).")
    batten_height: float = Field(5, ge=3, le=16, description="Batten height (cm).")
    batten_spacing: float = Field(40, ge=25, le=80, description="Centre-to-centre spacing of the battens (cm).")
    board_thickness: float = Field(2.7, ge=1.5, le=5, description="Thickness of the floorboards (cm).")
    batten_insulation: bool = Field(False, description="Insulation between the battens.")
    # Flat roof
    roof_layers: List[str] = Field(
        default_factory=lambda: ["screed_to_falls", "insulation", "waterproofing", "protection"],
        description=f"Layers on the roof slab, among {list(ROOF_LAYERS)}; they are put back in physical order.")
    protection: Literal["gravel", "paving"] = Field("gravel", description="Protection of the waterproofing: "
                                                                          "gravel (non-accessible roof) or paving "
                                                                          "slabs (accessible roof).")
    slope_percent: float = Field(2, ge=0.5, le=10, description="Fall of the screed (%).")
    parapet: bool = Field(True, description="Parapet at the edge of the roof.")
    upstand: bool = Field(True, description="Waterproofing turned up against the parapet.")
    roof_length: float = Field(7.5, gt=0, le=60, description="Length of the roof along the fall (m), for the rise "
                                                             "of the screed.")
    min_thickness: float = Field(4, ge=1, le=15, description="Thickness of the screed at its low point (cm).")
    # Timber truss (m)
    truss: Literal["king_post", "king_post_and_struts"] = Field(
        "king_post_and_struts", description="A king post truss, with or without struts.")
    span: float = Field(8.0, ge=3, le=20, description="Span of the truss (m), between the wall faces.")
    rise: float = Field(2.5, ge=0.5, le=8, description="Height of the truss (m), from the top of the tie beam "
                                                      "to the ridge.")
    purlins_per_side: int = Field(3, ge=0, le=6, description="Purlins on each slope, the ridge purlin aside.")
    ridge_purlin: bool = Field(True, description="Ridge purlin.")
    walls: bool = Field(True, description="Supporting walls under the tie beam.")

    @field_validator("kind", mode="before")
    @classmethod
    def _kind(cls, value):
        return _KIND_ALIASES.get(_key(value), _key(value))

    @field_validator("labels", mode="before")
    @classmethod
    def _labels(cls, value):
        if value is False:
            return "none"
        if value is True:
            return "names"
        return _LABEL_ALIASES.get(_key(value), _key(value))

    @field_validator("floor_finish", mode="before")
    @classmethod
    def _finish(cls, value):
        return _FINISH_ALIASES.get(_key(value), _key(value))

    @field_validator("protection", mode="before")
    @classmethod
    def _protection(cls, value):
        return _PROTECTION_ALIASES.get(_key(value), _key(value))

    @field_validator("truss", mode="before")
    @classmethod
    def _truss(cls, value):
        return _TRUSS_ALIASES.get(_key(value), _key(value))

    @field_validator("roof_layers", mode="before")
    @classmethod
    def _layers(cls, value):
        if not isinstance(value, (list, tuple)):
            raise ValueError("give a list of layers")
        names = [_LAYER_ALIASES.get(_key(v), _key(v)) for v in value]
        bad = [v for v, n in zip(value, names) if n not in ROOF_LAYERS]
        if bad:
            raise ValueError(f"unknown layer(s) {bad}: choose among {list(ROOF_LAYERS)}")
        return [layer for layer in ROOF_LAYERS if layer in names]

    @field_validator("title")
    @classmethod
    def _title(cls, value):
        if value is not None and any(ch in value for ch in _BAD):
            raise ValueError("the title cannot contain \\ { } % # & ~ $")
        return value

    @model_validator(mode="after")
    def _check(self):
        stray = sorted(self.model_fields_set - COMMON_FIELDS - KIND_FIELDS[self.kind])
        if stray:
            raise ValueError(f"{stray} do not belong to a {self.kind.replace('_', ' ')}")
        if self.kind == "flat_roof" and self.upstand and self.parapet and "waterproofing" not in self.roof_layers \
                and "upstand" in self.model_fields_set:
            raise ValueError("an upstand needs the 'waterproofing' layer")
        return self
