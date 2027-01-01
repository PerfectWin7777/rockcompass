"""Specification of the ``pedigree`` tool (family trees in genetics).

A pedigree is a list of individuals, each with its sex, whether it shows the
trait, and its father and mother when they are in the tree. The tool lays the
generations out, numbers the individuals (I-1, II-3, ...), tests which modes
of inheritance can explain the tree, and deduces the genotypes for a given
mode.
"""

import re
import unicodedata
from typing import Any, Dict, List, Literal, Optional

from pydantic import Field, field_validator, model_validator

from .._base import FigureSpec, Spec

MAX_INDIVIDUALS = 80

MODES = ("autosomal_recessive", "autosomal_dominant", "x_linked_recessive", "x_linked_dominant",
         "y_linked", "mitochondrial")

MODE_ALIASES = {
    "ar": "autosomal_recessive", "recessive": "autosomal_recessive", "autosomal_recessive": "autosomal_recessive",
    "ad": "autosomal_dominant", "dominant": "autosomal_dominant", "autosomal_dominant": "autosomal_dominant",
    "xr": "x_linked_recessive", "xlr": "x_linked_recessive", "x_linked_recessive": "x_linked_recessive",
    "x_recessive": "x_linked_recessive", "sex_linked_recessive": "x_linked_recessive",
    "xd": "x_linked_dominant", "xld": "x_linked_dominant", "x_linked_dominant": "x_linked_dominant",
    "x_dominant": "x_linked_dominant", "sex_linked_dominant": "x_linked_dominant",
    "y": "y_linked", "y_linked": "y_linked", "holandric": "y_linked",
    "mitochondrial": "mitochondrial", "mt": "mitochondrial", "maternal": "mitochondrial",
    "autosomique_recessif": "autosomal_recessive", "autosomique_dominant": "autosomal_dominant",
    "recessif_lie_a_x": "x_linked_recessive", "dominant_lie_a_x": "x_linked_dominant",
    "lie_a_y": "y_linked", "mitochondrial_maternel": "mitochondrial",
}

SEX_ALIASES = {
    "male": "male", "m": "male", "man": "male", "boy": "male", "father": "male", "son": "male", "h": "male",
    "homme": "male", "masculin": "male",
    "female": "female", "f": "female", "woman": "female", "girl": "female", "mother": "female",
    "daughter": "female", "femme": "female", "feminin": "female",
    "unknown": "unknown", "u": "unknown", "?": "unknown",
}


def norm_mode(value: Any) -> Any:
    if not isinstance(value, str):
        return value
    plain = unicodedata.normalize("NFKD", value.strip().lower()).encode("ascii", "ignore").decode()
    key = re.sub(r"[\s\-]+", "_", plain)
    return MODE_ALIASES.get(key, value)


class Individual(Spec):
    """One person of the pedigree."""

    id: str = Field(..., min_length=1, max_length=20, description="A short identifier, e.g. 'grandpa' or 'p7'.")
    sex: Literal["male", "female", "unknown"] = Field(..., description="'male' (square), 'female' (circle) or "
                                                                       "'unknown' (diamond).")
    affected: bool = Field(False, description="Shows the trait: filled symbol.")
    carrier: bool = Field(False, description="Known heterozygous carrier who does not show the trait.")
    deceased: bool = Field(False, description="Crossed by a slash.")
    proband: bool = Field(False, description="The person through whom the family was found: an arrow.")
    father: Optional[str] = Field(None, description="Identifier of the father, if he is in the tree.")
    mother: Optional[str] = Field(None, description="Identifier of the mother, if she is in the tree.")
    name: Optional[str] = Field(None, max_length=30, description="A name written under the symbol.")
    genotype: Optional[str] = Field(None, max_length=12, description="A genotype to write under the symbol, "
                                                                     "e.g. 'Aa'.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for alias, key in (("gender", "sex"), ("sick", "affected"), ("ill", "affected"),
                               ("malade", "affected"), ("dead", "deceased"), ("heterozygous", "carrier"),
                               ("label", "name"), ("dad", "father"), ("mum", "mother"), ("mom", "mother"),
                               ("pere", "father"), ("mere", "mother")):
                if alias in data and key not in data:
                    data[key] = data.pop(alias)
            if isinstance(data.get("sex"), str):
                data["sex"] = SEX_ALIASES.get(data["sex"].strip().lower(), data["sex"])
            if "id" in data and not isinstance(data["id"], str):
                data["id"] = str(data["id"])
            for key in ("father", "mother"):
                if key in data and data[key] is not None and not isinstance(data[key], str):
                    data[key] = str(data[key])
        return data


class Couple(Spec):
    """A couple with no child in the tree, or a couple whose partners are related."""

    partners: List[str] = Field(..., min_length=2, max_length=2)
    consanguineous: bool = Field(False, description="The partners are related: double line.")

    @field_validator("partners", mode="before")
    @classmethod
    def _str(cls, v):
        return [str(x) for x in v] if isinstance(v, list) else v


class PedigreeShow(Spec):
    numbers: bool = Field(True, description="Number of each individual (II-3) under its symbol.")
    generations: bool = Field(True, description="Roman numerals of the generations on the left.")
    names: bool = Field(True, description="The names given to the individuals.")
    genotypes: Literal["auto", "deduced", "given", "none"] = Field(
        "auto", description="'deduced': the genotypes found for the chosen mode; 'given': only those written "
                            "in the individuals; 'none'; 'auto': deduced when a mode is chosen and it is not a "
                            "statement, else given.")
    analysis: Optional[bool] = Field(None, description="The table of the modes of inheritance that can or cannot "
                                                       "explain the tree. Default: shown when no mode is chosen and "
                                                       "it is not a statement.")
    legend: bool = Field(True)
    carrier_style: Literal["auto", "dot", "half"] = Field(
        "auto", description="How a carrier is drawn: a dot (X-linked use) or a half-filled symbol; 'auto' takes the "
                            "dot for X-linked modes.")


class PedigreeSpec(FigureSpec):
    """A family tree."""

    title: Optional[str] = Field(None, max_length=80)
    trait: Optional[str] = Field(None, max_length=40, description="The trait or disease, e.g. 'albinism'.")
    individuals: List[Individual] = Field(..., min_length=1, max_length=MAX_INDIVIDUALS)
    couples: List[Couple] = Field(default_factory=list, description="Couples with no child in the tree, and "
                                                                    "consanguineous couples.")
    inheritance: Optional[Literal["autosomal_recessive", "autosomal_dominant", "x_linked_recessive",
                                  "x_linked_dominant", "y_linked", "mitochondrial"]] = Field(
        None, description="The mode of inheritance used to deduce the genotypes.")
    symbol: str = Field("A", min_length=1, max_length=2, description="Letter of the gene: A (dominant) and a.")
    color: str = Field("black", description="Fill of the affected symbols.")
    statement: bool = Field(False, description="An exercise: the tree without genotypes nor analysis.")
    show: PedigreeShow = Field(default_factory=PedigreeShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for alias in ("people", "persons", "members", "family", "individus"):
                if alias in data and "individuals" not in data:
                    data["individuals"] = data.pop(alias)
            for alias in ("mode", "transmission", "inheritance_mode"):
                if alias in data and "inheritance" not in data:
                    data["inheritance"] = data.pop(alias)
            for alias in ("disease", "character", "phenotype"):
                if alias in data and "trait" not in data:
                    data["trait"] = data.pop(alias)
            for alias in ("marriages", "unions"):
                if alias in data and "couples" not in data:
                    data["couples"] = data.pop(alias)
            if "inheritance" in data:
                data["inheritance"] = norm_mode(data["inheritance"])
            if isinstance(data.get("individuals"), dict):
                data["individuals"] = [dict(v, id=str(k)) if isinstance(v, dict) else v
                                       for k, v in data["individuals"].items()]
            if isinstance(data.get("couples"), list):
                data["couples"] = [{"partners": c} if isinstance(c, list) else c for c in data["couples"]]
        return data

    @field_validator("symbol")
    @classmethod
    def _symbol(cls, v: str) -> str:
        if not v[0].isalpha():
            raise ValueError("the symbol of the gene is a letter")
        return v[0].upper() + v[1:]

    @model_validator(mode="after")
    def _check(self):
        from ..stereonet.schema import parse_color
        parse_color(self.color)
        ids = [p.id for p in self.individuals]
        seen = set()
        for i in ids:
            if i in seen:
                raise ValueError(f"two individuals have the id '{i}'")
            seen.add(i)
        by = {p.id: p for p in self.individuals}
        for p in self.individuals:
            if (p.father is None) != (p.mother is None):
                raise ValueError(f"'{p.id}': give both parents or none (add the missing parent to the tree)")
            for role, pid, sex in (("father", p.father, "male"), ("mother", p.mother, "female")):
                if pid is None:
                    continue
                if pid not in by:
                    raise ValueError(f"'{p.id}': the {role} '{pid}' is not in the individuals")
                if pid == p.id:
                    raise ValueError(f"'{p.id}' cannot be its own {role}")
                if by[pid].sex != sex:
                    raise ValueError(f"'{p.id}': the {role} '{pid}' must be {sex}")
            if p.carrier and p.affected and self.inheritance in ("autosomal_recessive", "x_linked_recessive"):
                raise ValueError(f"'{p.id}' cannot be both affected and a healthy carrier")
        for c in self.couples:
            for pid in c.partners:
                if pid not in by:
                    raise ValueError(f"the couple {c.partners} names '{pid}', who is not in the individuals")
            if c.partners[0] == c.partners[1]:
                raise ValueError("a couple needs two different individuals")
        from .engine import generations
        generations(self)  # detects cycles
        return self
