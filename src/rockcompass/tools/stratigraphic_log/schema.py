"""Specification of the ``stratigraphic_log`` tool (sedimentary logs and stratigraphic columns).

A log lists the layers of a section from the base to the top. Each layer has
a thickness, a lithology and a grain size, which sets the width of the column
as on a field log. Optional fields add the base contact, a second lithology
(mixed, interbedded or as lenses), sedimentary structures, fossils, colours,
ages and the names of the units. Margin columns give the chronostratigraphy
(system, series, stage), the lithostratigraphy (formation, member), facies,
environments, curves and trends, and a legend is built from what is drawn.
"""

from __future__ import annotations

import re
import unicodedata
from typing import Any, Dict, List, Literal, Optional, Tuple, Union

from pydantic import Field, field_validator, model_validator

from .._base import Spec

# --------------------------------------------------------------------------
# vocabularies
# --------------------------------------------------------------------------

#: Lithologies: (default grain index, family).
LITHOLOGIES: Dict[str, Tuple[float, str]] = {
    "claystone": (0, "clastic"), "shale": (0, "clastic"), "mudstone": (0.5, "clastic"),
    "siltstone": (1, "clastic"), "sandstone": (4, "clastic"), "conglomerate": (8, "clastic"),
    "breccia": (8, "clastic"), "arkose": (5, "clastic"), "greywacke": (3, "clastic"),
    "clay": (0, "loose"), "silt": (1, "loose"), "sand": (4, "loose"), "gravel": (7, "loose"),
    "soil": (1, "loose"), "laterite": (2, "loose"), "till": (6, "loose"),
    "limestone": (3, "carbonate"), "chalk": (2, "carbonate"), "dolomite": (4, "carbonate"),
    "marl": (0.5, "carbonate"), "oolitic_limestone": (5, "carbonate"), "bioclastic_limestone": (5, "carbonate"),
    "reef_limestone": (6, "carbonate"), "travertine": (4, "carbonate"),
    "gypsum": (2, "evaporite"), "anhydrite": (2, "evaporite"), "halite": (2, "evaporite"),
    "chert": (3, "chemical"), "ironstone": (3, "chemical"), "phosphorite": (3, "chemical"),
    "coal": (0, "organic"), "lignite": (0, "organic"), "black_shale": (0, "organic"),
    "tuff": (3, "volcanic"), "basalt": (6, "volcanic"), "andesite": (6, "volcanic"), "rhyolite": (6, "volcanic"),
    "volcanic_breccia": (8, "volcanic"), "granite": (10, "plutonic"), "gabbro": (10, "plutonic"),
    "diorite": (10, "plutonic"), "schist": (10, "metamorphic"), "gneiss": (10, "metamorphic"),
    "quartzite": (10, "metamorphic"), "marble": (10, "metamorphic"), "slate": (10, "metamorphic"),
    "basement": (10, "metamorphic"), "covered": (2, "none"),
}

LITHOLOGY_ALIASES = {
    "clay_stone": "claystone", "argilite": "claystone", "argillite": "claystone", "argile": "clay",
    "argiles": "clay", "mud": "mudstone", "mudrock": "mudstone", "pelite": "mudstone", "schiste_argileux": "shale",
    "silt_stone": "siltstone", "aleurolite": "siltstone", "siltite": "siltstone", "limon": "silt",
    "sand_stone": "sandstone", "gres": "sandstone", "sable": "sand", "sables": "sand",
    "conglomerat": "conglomerate", "poudingue": "conglomerate", "breche": "breccia", "graviers": "gravel",
    "gravier": "gravel", "galets": "gravel", "sol": "soil", "paleosol": "soil", "lateritic": "laterite",
    "cuirasse": "laterite", "moraine": "till", "lime_stone": "limestone", "calcaire": "limestone",
    "craie": "chalk", "dolostone": "dolomite", "dolomie": "dolomite", "marne": "marl", "marnes": "marl",
    "marlstone": "marl", "oolite": "oolitic_limestone", "oolitic": "oolitic_limestone",
    "calcaire_oolithique": "oolitic_limestone", "bioclastic": "bioclastic_limestone",
    "calcaire_bioclastique": "bioclastic_limestone", "coquina": "bioclastic_limestone",
    "lumachelle": "bioclastic_limestone", "reef": "reef_limestone", "calcaire_recifal": "reef_limestone",
    "boundstone": "reef_limestone", "tufa": "travertine", "gypse": "gypsum", "sel": "halite", "salt": "halite",
    "rock_salt": "halite", "sel_gemme": "halite", "silex": "chert", "flint": "chert", "jasper": "chert",
    "radiolarite": "chert", "banded_iron": "ironstone", "bif": "ironstone", "fer": "ironstone",
    "phosphate": "phosphorite", "charbon": "coal", "houille": "coal", "anthracite": "coal", "peat": "lignite",
    "tourbe": "lignite", "organic_shale": "black_shale", "schiste_noir": "black_shale", "ash": "tuff",
    "volcanic_ash": "tuff", "cendres": "tuff", "tuf": "tuff", "cinerite": "tuff", "lava": "basalt",
    "lave": "basalt", "dolerite": "basalt", "trachyte": "andesite", "dacite": "rhyolite",
    "ignimbrite": "rhyolite", "breche_volcanique": "volcanic_breccia", "agglomerate": "volcanic_breccia",
    "granodiorite": "granite", "syenite": "granite", "pluton": "granite", "schiste": "schist",
    "micaschiste": "schist", "phyllite": "slate", "ardoise": "slate", "quartzite_rock": "quartzite",
    "marbre": "marble", "socle": "basement", "crystalline_basement": "basement", "socle_cristallin": "basement",
    "no_exposure": "covered", "not_exposed": "covered", "unexposed": "covered", "gap_in_exposure": "covered",
    "recouvert": "covered", "non_affleurant": "covered", "lacune_d_affleurement": "covered",
}

#: Grain-size classes and their index on the width axis.
GRAINS: Dict[str, float] = {
    "clay": 0, "silt": 1, "very_fine": 2, "fine": 3, "medium": 4, "coarse": 5, "very_coarse": 6,
    "granule": 7, "pebble": 8, "cobble": 9, "boulder": 10,
    # Dunham (1962) carbonate textures, on the carbonate row of the axis
    "lime_mudstone": 2, "wackestone": 3, "packstone": 4, "grainstone": 5, "boundstone": 6,
    "floatstone": 6, "rudstone": 7, "crystalline": 6,
}
CLASTIC_ROW = ("cl", "si", "vf", "f", "m", "c", "vc", "gr", "pb", "cb", "bd")
CARBONATE_ROW = {2: "M", 3: "W", 4: "P", 5: "G", 6: "B", 7: "R"}
GRAIN_ALIASES = {
    "cl": "clay", "argile": "clay", "si": "silt", "limon": "silt", "vf": "very_fine", "very_fine_sand": "very_fine",
    "tres_fin": "very_fine", "f": "fine", "fine_sand": "fine", "fin": "fine", "m": "medium", "medium_sand": "medium",
    "moyen": "medium", "c": "coarse", "coarse_sand": "coarse", "grossier": "coarse", "vc": "very_coarse",
    "very_coarse_sand": "very_coarse", "tres_grossier": "very_coarse", "gr": "granule", "gravel": "granule",
    "gravier": "granule", "pb": "pebble", "galet": "pebble", "cb": "cobble", "bd": "boulder", "bloc": "boulder",
    "mudstone": "lime_mudstone", "carbonate_mudstone": "lime_mudstone", "micrite": "lime_mudstone",
    "wacke": "wackestone", "pack": "packstone", "grain": "grainstone", "bound": "boundstone",
    "float": "floatstone", "rud": "rudstone", "sparite": "crystalline", "crystalline_carbonate": "crystalline",
}
CARBONATE_GRAINS = {"lime_mudstone", "wackestone", "packstone", "grainstone", "boundstone", "floatstone",
                    "rudstone", "crystalline"}

CONTACTS = ("sharp", "gradational", "erosional", "unconformity", "fault", "uncertain")
CONTACT_ALIASES = {
    "net": "sharp", "planar": "sharp", "conformable": "sharp", "normal": "sharp", "transitional": "gradational",
    "progressive": "gradational", "graduel": "gradational", "transition": "gradational", "erosive": "erosional",
    "erosion": "erosional", "ravinement": "erosional", "channelled": "erosional", "scoured": "erosional",
    "discordance": "unconformity", "angular_unconformity": "unconformity", "disconformity": "unconformity",
    "nonconformity": "unconformity", "discordant": "unconformity", "faille": "fault", "faulted": "fault",
    "unknown": "uncertain", "inferred": "uncertain", "incertain": "uncertain",
}

STRUCTURES = (
    "planar_lamination", "cross_bedding", "trough_cross_bedding", "current_ripples", "wave_ripples",
    "climbing_ripples", "hummocky", "herringbone", "graded_bedding", "reverse_grading", "flaser", "lenticular",
    "wavy_bedding", "convolute", "load_casts", "flute_casts", "mud_cracks", "rain_prints", "bioturbation",
    "burrows", "rootlets", "nodules", "concretions", "stylolites", "slump", "imbrication", "massive",
    "mud_clasts", "dish", "fenestrae", "karst", "hardground",
)
STRUCTURE_ALIASES = {
    "lamination": "planar_lamination", "laminations": "planar_lamination", "parallel_lamination": "planar_lamination",
    "horizontal_lamination": "planar_lamination", "laminae": "planar_lamination", "stratification_plane":
    "planar_lamination", "cross_bedded": "cross_bedding", "cross_stratification": "cross_bedding",
    "planar_cross_bedding": "cross_bedding", "tabular_cross_bedding": "cross_bedding",
    "stratification_oblique": "cross_bedding", "trough": "trough_cross_bedding",
    "trough_cross_stratification": "trough_cross_bedding", "ripples": "current_ripples",
    "ripple_marks": "current_ripples", "rides": "current_ripples", "oscillation_ripples": "wave_ripples",
    "symmetric_ripples": "wave_ripples", "hcs": "hummocky", "hummocky_cross_stratification": "hummocky",
    "swaley": "hummocky", "graded": "graded_bedding", "normal_grading": "graded_bedding",
    "granoclassement": "graded_bedding", "inverse_grading": "reverse_grading", "flaser_bedding": "flaser",
    "lenticular_bedding": "lenticular", "wavy": "wavy_bedding", "convolute_lamination": "convolute",
    "load_structures": "load_casts", "flutes": "flute_casts", "sole_marks": "flute_casts",
    "desiccation_cracks": "mud_cracks", "fentes_de_dessiccation": "mud_cracks", "raindrop_imprints": "rain_prints",
    "bioturbated": "bioturbation", "terriers": "burrows", "traces": "burrows", "trace_fossils": "burrows",
    "roots": "rootlets", "racines": "rootlets", "nodule": "nodules", "concretion": "concretions",
    "stylolite": "stylolites", "slumps": "slump", "slumping": "slump", "imbricated": "imbrication",
    "massive_bedding": "massive", "rip_up_clasts": "mud_clasts", "intraclasts": "mud_clasts",
    "dish_structures": "dish", "birdseyes": "fenestrae", "birds_eyes": "fenestrae", "karstification": "karst",
    "hard_ground": "hardground", "surface_durcie": "hardground",
}

FOSSILS = (
    "ammonite", "belemnite", "bivalve", "gastropod", "brachiopod", "crinoid", "echinoid", "coral",
    "colonial_coral", "bryozoan", "sponge", "trilobite", "graptolite", "foraminifera", "nummulite", "ostracod",
    "radiolaria", "plant", "leaf", "wood", "spores", "fish", "bone", "tooth", "shell_fragments", "stromatolite",
    "rudist", "algae",
)
FOSSIL_ALIASES = {
    "ammonites": "ammonite", "belemnites": "belemnite", "bivalves": "bivalve", "lamellibranche": "bivalve",
    "clam": "bivalve", "oyster": "bivalve", "huitre": "bivalve", "pelecypod": "bivalve", "gasteropode": "gastropod",
    "gastropods": "gastropod", "snail": "gastropod", "brachiopods": "brachiopod", "crinoids": "crinoid",
    "crinoide": "crinoid", "oursin": "echinoid", "sea_urchin": "echinoid", "echinoids": "echinoid",
    "solitary_coral": "coral", "corals": "coral", "corail": "coral", "polypier": "colonial_coral",
    "bryozoa": "bryozoan", "sponges": "sponge", "eponge": "sponge", "trilobites": "trilobite",
    "graptolites": "graptolite", "forams": "foraminifera", "foraminifers": "foraminifera",
    "foraminiferes": "foraminifera", "nummulites": "nummulite", "ostracods": "ostracod", "ostracodes": "ostracod",
    "radiolarians": "radiolaria", "radiolaires": "radiolaria", "plants": "plant", "plante": "plant",
    "vegetaux": "plant", "leaves": "leaf", "feuille": "leaf", "bois": "wood", "logs": "wood", "pollen": "spores",
    "fishes": "fish", "poisson": "fish", "bones": "bone", "os": "bone", "vertebrate": "bone", "teeth": "tooth",
    "dent": "tooth", "shells": "shell_fragments", "bioclasts": "shell_fragments", "debris": "shell_fragments",
    "stromatolites": "stromatolite", "microbial_mat": "stromatolite", "rudists": "rudist", "rudiste": "rudist",
    "algues": "algae", "calcareous_algae": "algae",
}

TRENDS = ("fining", "coarsening", "deepening", "shallowing", "transgressive", "regressive", "thinning",
          "thickening")
TREND_ALIASES = {
    "fining_upward": "fining", "fining_up": "fining", "fu": "fining", "granodecroissant": "fining",
    "coarsening_upward": "coarsening", "coarsening_up": "coarsening", "cu": "coarsening",
    "granocroissant": "coarsening", "retrograding": "transgressive", "retrogradation": "transgressive",
    "transgression": "transgressive", "prograding": "regressive", "progradation": "regressive",
    "regression": "regressive", "thinning_upward": "thinning", "thickening_upward": "thickening",
}

MIX_MODES = ("mixed", "interbedded", "lenses", "nodules")
MIX_ALIASES = {"mix": "mixed", "mixture": "mixed", "admixture": "mixed", "interbeds": "interbedded",
               "alternating": "interbedded", "alternance": "interbedded", "alternations": "interbedded",
               "interlayered": "interbedded", "lens": "lenses", "lenticular": "lenses", "lentilles": "lenses",
               "nodular": "nodules", "concretions": "nodules"}

COLUMNS = ("chronostratigraphy", "lithostratigraphy", "marks", "axis", "lithology", "trends", "structures",
           "curves", "facies", "environment", "description")
BLANKS = ("lithology", "limits", "grain", "structures", "description", "chronostratigraphy", "lithostratigraphy",
          "facies", "environment", "curves", "trends", "legend")


def norm(value: Any) -> str:
    """Lower case, no accents, words joined by underscores."""
    text = unicodedata.normalize("NFKD", str(value))
    text = "".join(c for c in text if not unicodedata.combining(c)).lower().strip()
    return re.sub(r"[^a-z0-9]+", "_", text).strip("_")


def _lookup(value: Any, names, aliases: Dict[str, str], what: str) -> str:
    key = norm(value)
    if key in names:
        return key
    if key in aliases:
        return aliases[key]
    if key.endswith("s") and key[:-1] in names:
        return key[:-1]
    raise ValueError(f"unknown {what} '{value}'; known: {', '.join(sorted(names))}")


def lithology_name(value: Any) -> str:
    return _lookup(value, LITHOLOGIES, LITHOLOGY_ALIASES, "lithology")


def grain_name(value: Any) -> str:
    if isinstance(value, (int, float)):
        raise ValueError("give a grain-size class by name, e.g. 'fine' or 'pebble'")
    return _lookup(value, GRAINS, GRAIN_ALIASES, "grain size")


# --------------------------------------------------------------------------
# models
# --------------------------------------------------------------------------

class Layer(Spec):
    """One bed or unit of the section, or a hiatus (``hiatus: true``, no thickness)."""

    thickness: float = Field(0.0, ge=0, le=1e5, description="Thickness in the unit of the log (m by default).")
    lithology: str = Field("covered", description="Main lithology, e.g. 'sandstone', 'limestone', 'shale', "
                                                  "'conglomerate', 'coal', 'covered' (no exposure). French names "
                                                  "are accepted. 'a/b' means a interbedded with b, 'a+b' a mixed "
                                                  "with b.")
    secondary: Optional[str] = Field(None, description="Second lithology of a mixed layer, e.g. 'shale'.")
    mix: str = Field("mixed", description="How the second lithology occurs: 'mixed' (its symbols spread "
                                          "through the layer, e.g. marly limestone), 'interbedded' (alternating "
                                          "beds), 'lenses' or 'nodules'.")
    ratio: Optional[float] = Field(None, gt=0, lt=1, description="Share of the second lithology (0.3 mixed, "
                                                                  "0.5 interbedded by default).")
    beds: Optional[int] = Field(None, ge=2, le=40, description="Number of beds of an interbedded layer.")
    grain: Optional[str] = Field(None, description="Grain size, which sets the width of the column: clay, silt, "
                                                   "very_fine, fine, medium, coarse, very_coarse, granule, pebble, "
                                                   "cobble, boulder, or a Dunham texture (lime_mudstone, wackestone, "
                                                   "packstone, grainstone, boundstone, rudstone).")
    grain_top: Optional[str] = Field(None, description="Grain size at the top, for a graded layer (fining or "
                                                       "coarsening upward): the edge of the column slopes.")
    base_contact: Optional[str] = Field(None, description="Contact at the base of the layer: sharp, gradational, "
                                                          "erosional, unconformity, fault, uncertain.")
    structures: List[str] = Field(default_factory=list, description="Sedimentary structures, e.g. "
                                                                    "'cross_bedding', 'current_ripples'.")
    fossils: List[str] = Field(default_factory=list, description="Fossils, e.g. 'ammonite', 'bivalve'.")
    color: Optional[str] = Field(None, max_length=40, description="Colour of the rock, written in the "
                                                                  "description, e.g. 'grey', 'red'.")
    name: Optional[str] = Field(None, max_length=40, description="Short label written in the column, e.g. a "
                                                                 "bed number.")
    description: Optional[str] = Field(None, max_length=300, description="Text of the description column.")
    system: Optional[str] = Field(None, max_length=40, description="Chronostratigraphic system, e.g. "
                                                                   "'Cretaceous'. Neighbouring layers with the same "
                                                                   "value are grouped.")
    series: Optional[str] = Field(None, max_length=40, description="Series, e.g. 'Upper Cretaceous'.")
    stage: Optional[str] = Field(None, max_length=40, description="Stage, e.g. 'Turonian'.")
    formation: Optional[str] = Field(None, max_length=60)
    member: Optional[str] = Field(None, max_length=60)
    facies: Optional[str] = Field(None, max_length=60, description="Facies code or name.")
    environment: Optional[str] = Field(None, max_length=60, description="Depositional environment, e.g. "
                                                                        "'braided river'.")
    age_base: Optional[float] = Field(None, ge=0, le=4600, description="Age of the base in Ma.")
    age_top: Optional[float] = Field(None, ge=0, le=4600, description="Age of the top in Ma.")
    hiatus: bool = Field(False, description="A gap in time between the layer below and the layer above, with no "
                                            "thickness: drawn as an unconformity.")
    label: Optional[str] = Field(None, max_length=80, description="Text of a hiatus, e.g. 'Cenomanian missing'.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, str):
            data = {"lithology": data}
        if isinstance(data, dict):
            data = dict(data)
            for alias, key in (("h", "thickness"), ("thick", "thickness"), ("epaisseur", "thickness"),
                               ("lith", "lithology"), ("rock", "lithology"), ("litho", "lithology"),
                               ("type", "lithology"), ("lithologie", "lithology"), ("grain_size", "grain"),
                               ("grainsize", "grain"), ("texture", "grain"), ("granulometrie", "grain"),
                               ("grain_base", "grain"), ("contact", "base_contact"), ("base", "base_contact"),
                               ("structure", "structures"), ("sedimentary_structures", "structures"),
                               ("fossil", "fossils"), ("colour", "color"), ("couleur", "color"),
                               ("text", "description"), ("desc", "description"), ("period", "system"),
                               ("epoch", "series"), ("age", "stage"), ("etage", "stage"), ("fm", "formation"),
                               ("mbr", "member"), ("env", "environment"), ("milieu", "environment"),
                               ("with", "secondary"), ("second", "secondary"), ("mode", "mix"),
                               ("interbeds", "secondary"), ("gap", "hiatus"), ("lacune", "hiatus"),
                               ("bed", "name"), ("id", "name")):
                if alias in data and key not in data:
                    data[key] = data.pop(alias)
            for key in ("structures", "fossils"):
                if isinstance(data.get(key), str):
                    data[key] = [s for s in re.split(r"[,;]", data[key]) if s.strip()]
            hiatus = data.get("hiatus")
            if isinstance(hiatus, str):
                data["hiatus"] = True
                data.setdefault("label", hiatus)
            lith = data.get("lithology")
            if isinstance(lith, str) and data.get("secondary") is None:
                for sep, mode in (("/", "interbedded"), ("+", "mixed")):
                    if sep in lith:
                        a, b = lith.split(sep, 1)
                        data["lithology"], data["secondary"] = a.strip(), b.strip()
                        data.setdefault("mix", mode)
                        break
        return data

    @field_validator("lithology", "secondary")
    @classmethod
    def _lith(cls, v):
        return None if v is None else lithology_name(v)

    @field_validator("grain", "grain_top")
    @classmethod
    def _grain(cls, v):
        return None if v is None else grain_name(v)

    @field_validator("base_contact")
    @classmethod
    def _contact(cls, v):
        return None if v is None else _lookup(v, CONTACTS, CONTACT_ALIASES, "contact")

    @field_validator("mix")
    @classmethod
    def _mix(cls, v):
        return _lookup(v, MIX_MODES, MIX_ALIASES, "mix mode")

    @field_validator("structures")
    @classmethod
    def _structures(cls, v):
        return [_lookup(s, STRUCTURES, STRUCTURE_ALIASES, "structure") for s in v][:6]

    @field_validator("fossils")
    @classmethod
    def _fossils(cls, v):
        return [_lookup(s, FOSSILS, FOSSIL_ALIASES, "fossil") for s in v][:6]

    @model_validator(mode="after")
    def _check(self):
        if self.hiatus:
            if self.thickness > 0:
                raise ValueError("a hiatus has no thickness: give the missing time with 'label' or the ages")
        elif self.thickness <= 0:
            raise ValueError("a layer needs a thickness above 0 (or 'hiatus': true)")
        if self.age_base is not None and self.age_top is not None and self.age_top > self.age_base:
            raise ValueError(f"age_top ({self.age_top} Ma) is older than age_base ({self.age_base} Ma)")
        if self.secondary == self.lithology:
            self.secondary = None
        return self


class Curve(Spec):
    """A measured curve along the section, e.g. gamma ray or carbon isotopes."""

    name: str = Field(..., max_length=30)
    unit: Optional[str] = Field(None, max_length=20)
    points: List[Tuple[float, float]] = Field(..., min_length=2, max_length=2000,
                                              description="[height, value] pairs, height from the base.")
    range: Optional[Tuple[float, float]] = Field(None, description="Range of the axis; automatic if absent.")
    style: Literal["line", "points", "line_points", "bars"] = "line"
    fill: bool = Field(False, description="Shade the area left of the curve (e.g. a gamma-ray log).")
    reverse: bool = Field(False, description="Values grow to the left.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for alias, key in (("data", "points"), ("values", "points"), ("label", "name")):
                if alias in data and key not in data:
                    data[key] = data.pop(alias)
        return data


class Trend(Spec):
    """A trend over an interval, drawn as a triangle."""

    base: float = Field(..., description="Height of the base of the interval.")
    top: float
    kind: str = Field(..., description="fining, coarsening, deepening, shallowing, transgressive, regressive, "
                                       "thinning or thickening (upward).")
    label: Optional[str] = Field(None, max_length=30)

    @field_validator("kind")
    @classmethod
    def _kind(cls, v):
        return _lookup(v, TRENDS, TREND_ALIASES, "trend")

    @model_validator(mode="after")
    def _check(self):
        if self.top <= self.base:
            raise ValueError("a trend needs top above base")
        return self


class Mark(Spec):
    """A point of the section: a sample, a photo, a fault, a key bed..."""

    height: float = Field(..., description="Height from the base of the log.")
    label: Optional[str] = Field(None, max_length=30)
    kind: Literal["sample", "photo", "fault", "fossil_bed", "key_bed", "note"] = "sample"

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for alias, key in (("h", "height"), ("at", "height"), ("id", "label"), ("name", "label"),
                               ("type", "kind")):
                if alias in data and key not in data:
                    data[key] = data.pop(alias)
            if isinstance(data.get("kind"), str):
                data["kind"] = {"echantillon": "sample", "photograph": "photo", "faille": "fault",
                                "fossils": "fossil_bed", "marker": "key_bed", "marker_bed": "key_bed",
                                "niveau_repere": "key_bed"}.get(norm(data["kind"]), norm(data["kind"]))
        return data


class LogShow(Spec):
    chronostratigraphy: bool = Field(True, description="System, series and stage columns, when the layers "
                                                       "give them.")
    lithostratigraphy: bool = Field(True, description="Formation and member columns, when given.")
    axis: bool = Field(True, description="The height scale.")
    grain_axis: bool = Field(True, description="The grain-size scale under the column.")
    structures: bool = Field(True)
    description: bool = Field(True)
    facies: bool = Field(True)
    environment: bool = Field(True)
    legend: bool = Field(True)
    names: bool = Field(True, description="Write the layer names (bed numbers) in the column.")
    headers: bool = Field(True, description="Titles of the columns.")
    thickness: bool = Field(False, description="Write each layer's thickness in the description.")
    color: bool = Field(True, description="Write the colour of the rock in the description.")
    ages: bool = Field(True, description="Write the ages (Ma) of the boundaries in the margin when given.")


class StratigraphicLogSpec(Spec):
    """A sedimentary log or stratigraphic column, from the base to the top."""

    title: Optional[str] = Field(None, max_length=80)
    location: Optional[str] = Field(None, max_length=80, description="Section, locality or well.")
    layers: List[Layer] = Field(..., min_length=1, max_length=80, description="Layers from the base to the top.")
    order: Literal["bottom_up", "top_down"] = Field("bottom_up", description="Order of the list: 'top_down' for a "
                                                                            "well or a description from the top.")
    unit: Literal["m", "cm", "km", "ft"] = Field("m", description="Unit of the thicknesses.")
    axis: Literal["height", "depth"] = Field("height", description="'depth' numbers the scale downward from the "
                                                                    "top, as in a well.")
    origin: float = Field(0.0, description="Value of the scale at the base (height) or at the top (depth).")
    symbols: Literal["usgs", "french"] = Field("usgs", description="Patterns after the USGS (FGDC) standard, or "
                                                                   "after the conventions of francophone courses.")
    colors: bool = Field(True, description="Tint the lithologies.")
    language: Literal["en", "fr"] = Field("en", description="Language of the headers and of the legend.")
    decimal_sign: Optional[Literal[".", ","]] = Field(
        None, description="Decimal sign; a comma in French and a point in English when omitted.")
    grain_scale: Literal["auto", "clastic", "carbonate", "both", "none"] = Field(
        "auto", description="Rows of the grain-size axis; 'auto' adds the Dunham row when a carbonate texture is "
                            "used. 'none' gives every layer the same width (a stratigraphic column).")
    curves: List[Curve] = Field(default_factory=list, max_length=4)
    trends: List[Trend] = Field(default_factory=list, max_length=30)
    marks: List[Mark] = Field(default_factory=list, max_length=60)
    statement: bool = Field(False, description="An exercise: some columns are left blank (see 'blank').")
    blank: Optional[List[str]] = Field(None, description="Columns left blank in a statement: lithology, limits, "
                                                         "grain, structures, description, chronostratigraphy, "
                                                         "lithostratigraphy, facies, environment, curves, trends, "
                                                         "legend. Default: the lithology, the grain sizes (the "
                                                         "column keeps one width), the structures, the trends and "
                                                         "the legend; the layer limits are kept.")
    height: float = Field(16.0, ge=6, le=40, description="Height of the column in cm (without headers).")
    scale: Optional[float] = Field(None, gt=0, description="Vertical scale in cm per unit of thickness "
                                                          "(e.g. 0.5 cm per m); overrides 'height'.")
    column_width: float = Field(4.5, ge=2, le=10, description="Width of the column at the coarsest grain, in cm.")
    description_width: float = Field(5.5, ge=2, le=12, description="Width of the description column in cm.")
    curve_width: float = Field(2.6, ge=1.2, le=6, description="Width of each curve column (GR, isotopes...) in cm.")
    min_thickness: float = Field(0.12, ge=0, le=1, description="Thinnest drawn layer in cm: thinner layers are "
                                                               "drawn at this size, and the scale stays honest "
                                                               "elsewhere.")
    show: LogShow = Field(default_factory=LogShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for alias, key in (("beds", "layers"), ("units", "layers"), ("couches", "layers"),
                               ("section", "location"), ("locality", "location"), ("well", "location"),
                               ("name", "title"), ("pattern_set", "symbols"), ("symbology", "symbols"),
                               ("lang", "language"), ("samples", "marks"), ("blanks", "blank")):
                if alias in data and key not in data:
                    data[key] = data.pop(alias)
            if isinstance(data.get("symbols"), str):
                data["symbols"] = {"fgdc": "usgs", "usgs_fgdc": "usgs", "us": "usgs", "francophone": "french",
                                   "fr": "french", "francais": "french", "france": "french"}.get(
                    norm(data["symbols"]), norm(data["symbols"]))
            if isinstance(data.get("order"), str):
                data["order"] = {"top_to_bottom": "top_down", "from_top": "top_down", "descending": "top_down",
                                 "bottom_to_top": "bottom_up", "from_base": "bottom_up", "ascending": "bottom_up"}.get(
                    norm(data["order"]), norm(data["order"]))
        return data

    @field_validator("blank")
    @classmethod
    def _blank(cls, v):
        if v is None:
            return v
        out = []
        for b in v:
            key = norm(b)
            key = {"column": "lithology", "lithologies": "lithology", "boundaries": "limits", "layers": "limits",
                   "chrono": "chronostratigraphy", "litho": "lithostratigraphy", "descriptions": "description",
                   "grain_size": "grain"}.get(key, key)
            if key not in BLANKS:
                raise ValueError(f"unknown blank column '{b}'; known: {', '.join(BLANKS)}")
            out.append(key)
        return out

    @model_validator(mode="after")
    def _check(self):
        if self.order == "top_down":
            self.layers = list(reversed(self.layers))
            self.order = "bottom_up"
        if all(layer.hiatus for layer in self.layers):
            raise ValueError("the log has no layer with a thickness")
        from .engine import Section  # checks the ages and the heights of curves, trends and marks
        Section(self)
        return self

    def blanks(self) -> set:
        if not self.statement:
            return set()
        return set(self.blank if self.blank is not None else ("lithology", "grain", "structures", "trends", "legend"))
