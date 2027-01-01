"""Specification of the ``punnett_square`` tool (crosses in genetics).

A cross is given by the genotypes of the two parents. The tool finds the
gametes of each parent with their frequencies (independent assortment),
fills the Punnett square, and computes the genotypic and phenotypic ratios
of the offspring.

Genotypes are written as in class:

- autosomal genes as pairs of letters, one gene per letter: ``"Aa"``,
  ``"AaBb"``, ``"AaBbCc"`` (an upper-case allele is dominant);
- an X-linked gene with the sex chromosomes: ``"XAXa"`` (female) and
  ``"XaY"`` (male), possibly with autosomal genes before them:
  ``"Bb XAXa"``;
- several alleles as explicit pairs: ``[["IA", "i"]]`` for the ABO blood
  groups, with the gene described in ``genes``.
"""

import re
from typing import Dict, List, Literal, Optional, Union

from pydantic import Field, field_validator, model_validator

from .._base import FigureSpec, Spec

MAX_GENES = 3
COLORS_PHEN = ("blue", "orange", "green", "purple", "teal", "red", "brown", "magenta", "gray")


class Gene(Spec):
    """How the alleles of a gene act on the phenotype."""

    symbol: str = Field(..., min_length=1, max_length=4,
                        description="The letter of the gene ('A' for alleles A and a), or 'X' for the "
                                    "X-linked gene.")
    name: Optional[str] = Field(None, max_length=40, description="The character, e.g. 'seed shape'.")
    mode: Literal["complete", "incomplete", "codominant"] = Field(
        "complete", description="'complete': the dominant allele hides the recessive one; 'incomplete': the "
                                "heterozygote is intermediate; 'codominant': both alleles show.")
    dominant: Optional[str] = Field(None, max_length=30, description="Phenotype given by the dominant allele, "
                                                                     "e.g. 'round'.")
    recessive: Optional[str] = Field(None, max_length=30, description="Phenotype of the recessive homozygote, "
                                                                      "e.g. 'wrinkled'.")
    intermediate: Optional[str] = Field(None, max_length=30, description="Phenotype of the heterozygote when "
                                                                         "dominance is incomplete, e.g. 'pink'.")
    alleles: Optional[List[str]] = Field(None, min_length=2, max_length=6,
                                         description="For several alleles: the alleles from the most dominant "
                                                     "to the most recessive, e.g. ['IA', 'IB', 'i'].")
    codominant: Optional[List[List[str]]] = Field(None, description="Pairs of alleles that are codominant, "
                                                                    "e.g. [['IA', 'IB']].")
    phenotypes: Optional[Dict[str, str]] = Field(None, description="Phenotype of each allele when it is "
                                                                   "expressed, e.g. {'IA': 'A', 'IB': 'B', "
                                                                   "'i': 'O'}.")


class PunnettShow(Spec):
    gametes: bool = Field(True, description="The gametes of each parent with their frequencies.")
    phenotypes: bool = Field(True, description="The phenotype under the genotype in every cell.")
    colors: bool = Field(True, description="Colour the cells by phenotype.")
    ratios: bool = Field(True, description="The table of genotypic and phenotypic ratios.")
    probabilities: bool = Field(False, description="The probability of each cell in its corner.")


Genotype = Union[str, List[List[str]]]


class PunnettSpec(FigureSpec):
    """A cross between two parents."""

    title: Optional[str] = Field(None, max_length=80)
    parents: List[Genotype] = Field(..., min_length=2, max_length=2,
                                    description="Genotypes of the two parents, e.g. ['AaBb', 'AaBb'] or "
                                                "['XAXa', 'XAY'].")
    parent_labels: Optional[List[str]] = Field(None, min_length=2, max_length=2,
                                               description="Names of the parents, e.g. ['Mother', 'Father'].")
    genes: List[Gene] = Field(default_factory=list, max_length=MAX_GENES)
    merge_gametes: bool = Field(True, description="List each kind of gamete once with its frequency; false "
                                                  "repeats identical gametes (AA gives A and A).")
    statement: bool = Field(False, description="An exercise: the gametes and an empty square, with blanks for "
                                               "the ratios.")
    cell: Optional[float] = Field(None, ge=0.9, le=3.0, description="Size of a cell in cm.")
    show: PunnettShow = Field(default_factory=PunnettShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for alias in ("cross", "genotypes", "parent_genotypes"):
                if alias in data and "parents" not in data:
                    data["parents"] = data.pop(alias)
            if isinstance(data.get("parents"), str):
                parts = re.split(r"\s+[x×*]\s+|\s*[×*]\s*", data["parents"].strip(), maxsplit=1)
                if len(parts) == 2:
                    data["parents"] = parts
            for alias in ("labels", "names"):
                if alias in data and "parent_labels" not in data:
                    data["parent_labels"] = data.pop(alias)
            for alias in ("characters", "traits", "loci"):
                if alias in data and "genes" not in data:
                    data["genes"] = data.pop(alias)
        return data

    @model_validator(mode="after")
    def _check(self):
        from .engine import parse_parents
        parse_parents(self)
        return self
