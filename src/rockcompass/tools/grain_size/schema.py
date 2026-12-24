"""Specification of the ``grain_size`` tool (particle-size distribution and soil classification).

A sample is given by its sieve analysis (masses retained on each sieve, and
in the pan) or directly by its passing percentages, with hydrometer points
for the fines if any. The tool draws the cumulative curve on a semi-log
grid, reads D10, D30, D60 and the other percentiles, computes the
coefficients of uniformity and curvature, the gravel, sand, silt and clay
fractions, the Folk and Ward parameters, and classifies the soil (USCS,
AASHTO, GTR) with the Atterberg limits when they are given. The Casagrande
plasticity chart is drawn beside the curve when limits are given.
"""

from typing import List, Literal, Optional, Tuple

from pydantic import Field, field_validator, model_validator

from .._base import Color, Spec

STANDARDS = ("astm", "afnor", "wentworth")
CLASSIFICATIONS = ("uscs", "aashto", "gtr")
BLANKS = ("curve", "points", "d_values", "results", "table", "plasticity")

#: ASTM sieve numbers and their openings in mm.
ASTM_SIEVES = {"no4": 4.75, "no8": 2.36, "no10": 2.0, "no16": 1.18, "no20": 0.85, "no30": 0.6, "no40": 0.425,
               "no50": 0.3, "no60": 0.25, "no80": 0.18, "no100": 0.15, "no140": 0.106, "no200": 0.075,
               "no270": 0.053, "no325": 0.045, "3in": 75.0, "2in": 50.0, "1.5in": 37.5, "1in": 25.0,
               "3/4in": 19.0, "1/2in": 12.5, "3/8in": 9.5}


def sieve_size(value) -> float:
    """Opening in mm from a number or an ASTM sieve name ('No. 200', '#40', '3/4 in')."""
    if isinstance(value, (int, float)):
        return float(value)
    key = str(value).strip().lower().replace(" ", "").replace("no.", "no").replace("#", "no").replace('"', "in")
    key = key.replace("number", "no").replace("inch", "in")
    if key.startswith("no") is False and key.isdigit():
        key = "no" + key
    if key in ASTM_SIEVES:
        return ASTM_SIEVES[key]
    try:
        return float(str(value).replace(",", "."))
    except ValueError:
        raise ValueError(f"unknown sieve '{value}': give its opening in mm or an ASTM name such as 'No. 200'") \
            from None


class Sieve(Spec):
    """One sieve of the analysis."""

    size: float = Field(..., gt=0, description="Opening in mm, or an ASTM name ('No. 40', '3/4 in').")
    retained: Optional[float] = Field(None, ge=0, description="Mass retained on the sieve (any mass unit).")
    passing: Optional[float] = Field(None, ge=0, le=100, description="Or the percentage passing the sieve.")

    @model_validator(mode="before")
    @classmethod
    def _forms(cls, data):
        if isinstance(data, (list, tuple)):
            if len(data) != 2:
                raise ValueError("a sieve as a list is [size, retained mass]")
            data = {"size": data[0], "retained": data[1]}
        if isinstance(data, dict):
            data = dict(data)
            for alias, field in (("opening", "size"), ("d", "size"), ("mass", "retained"),
                                 ("refus", "retained"), ("tamisat", "passing"), ("percent_passing", "passing")):
                if alias in data and field not in data:
                    data[field] = data.pop(alias)
            if "size" in data:
                data["size"] = sieve_size(data["size"])
        return data

    @model_validator(mode="after")
    def _one(self):
        if (self.retained is None) == (self.passing is None):
            raise ValueError(f"sieve {self.size:g} mm: give either 'retained' or 'passing'")
        return self


class Limits(Spec):
    """Atterberg limits and other tests of the fines."""

    liquid_limit: Optional[float] = Field(None, ge=0, le=1000, description="Liquid limit LL (wL), in %.")
    plastic_limit: Optional[float] = Field(None, ge=0, le=1000, description="Plastic limit PL (wP), in %.")
    plasticity_index: Optional[float] = Field(None, ge=0, le=1000, description="Plasticity index PI (Ip); "
                                                                               "LL - PL when absent.")
    non_plastic: bool = Field(False, description="The fines are non-plastic (NP).")
    vbs: Optional[float] = Field(None, ge=0, le=50, description="Methylene blue value VBS (g per 100 g of "
                                                                "the 0/50 mm fraction), for the GTR.")
    organic: bool = Field(False, description="Organic fines (LL after oven drying below 0.75 of LL).")
    water_content: Optional[float] = Field(None, ge=0, le=1000, description="Natural water content w, in %: "
                                                                             "gives the liquidity and consistency "
                                                                             "indices.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for alias, field in (("ll", "liquid_limit"), ("wl", "liquid_limit"), ("pl", "plastic_limit"),
                                 ("wp", "plastic_limit"), ("pi", "plasticity_index"), ("ip", "plasticity_index"),
                                 ("np", "non_plastic"), ("w", "water_content")):
                for key in (alias, alias.upper()):
                    if key in data and field not in data:
                        data[field] = data.pop(key)
        return data

    @model_validator(mode="after")
    def _pi(self):
        if self.plasticity_index is None and self.liquid_limit is not None and self.plastic_limit is not None:
            if self.plastic_limit > self.liquid_limit:
                raise ValueError("the plastic limit is above the liquid limit")
            self.plasticity_index = round(self.liquid_limit - self.plastic_limit, 3)
        if self.non_plastic:
            self.plasticity_index = 0.0
        if self.plasticity_index is not None and self.liquid_limit is not None and \
                self.plasticity_index > self.liquid_limit:
            raise ValueError("the plasticity index cannot exceed the liquid limit")
        return self

    @property
    def has_plasticity(self) -> bool:
        return self.liquid_limit is not None and self.plasticity_index is not None


class Sample(Limits):
    """One soil or sediment sample."""

    name: str = Field("Sample", max_length=40)
    sieves: List[Sieve] = Field(default_factory=list, max_length=40, description="Sieve analysis, any order: "
                                                                               "[size, retained] pairs or objects.")
    pan: Optional[float] = Field(None, ge=0, description="Mass in the pan, under the finest sieve.")
    total_mass: Optional[float] = Field(None, gt=0, description="Dry mass of the sample before sieving; the "
                                                                "sum of the masses when absent.")
    washed_mass: Optional[float] = Field(None, ge=0, description="Dry mass after washing on the finest sieve, "
                                                                 "when the fines were washed out.")
    hydrometer: List[Tuple[float, float]] = Field(default_factory=list, max_length=40,
                                                  description="Hydrometer (sedimentation) points [diameter mm, "
                                                              "% passing of the whole sample].")
    color: Optional[Color] = Field(None, max_length=30)

    @model_validator(mode="before")
    @classmethod
    def _sample_aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for alias, field in (("sieve_analysis", "sieves"), ("tamis", "sieves"), ("label", "name"),
                                 ("sedimentometry", "hydrometer"), ("sedimentometrie", "hydrometer"),
                                 ("mass", "total_mass")):
                if alias in data and field not in data:
                    data[field] = data.pop(alias)
            if "passing" in data and "sieves" not in data:
                data["sieves"] = [{"size": p[0], "passing": p[1]} for p in data.pop("passing")]
        return data

    @model_validator(mode="after")
    def _check(self):
        if not self.sieves and not self.hydrometer and not self.has_plasticity:
            raise ValueError(f"sample '{self.name}': give its sieves, its passing percentages or its limits")
        kinds = {s.retained is None for s in self.sieves}
        if len(kinds) > 1:
            raise ValueError(f"sample '{self.name}': give all the sieves as masses retained or all as percentages "
                             "passing")
        sizes = [s.size for s in self.sieves]
        if len(set(sizes)) != len(sizes):
            raise ValueError(f"sample '{self.name}': a sieve size is given twice")
        if self.sieves and self.sieves[0].retained is not None:
            total = sum(s.retained for s in self.sieves) + (self.pan or 0)
            if total <= 0:
                raise ValueError(f"sample '{self.name}': the masses retained add up to zero")
            if self.total_mass is not None and total > self.total_mass * 1.02:
                raise ValueError(f"sample '{self.name}': the masses add up to {total:g}, more than the total "
                                 f"mass {self.total_mass:g}")
        else:
            ordered = sorted(self.sieves, key=lambda s: -s.size)
            for a, b in zip(ordered, ordered[1:]):
                if b.passing > a.passing + 1e-9:
                    raise ValueError(f"sample '{self.name}': {b.passing:g} % passes {b.size:g} mm but only "
                                     f"{a.passing:g} % passes the larger {a.size:g} mm")
        return self

    @property
    def by_mass(self) -> bool:
        return bool(self.sieves) and self.sieves[0].retained is not None


class GrainShow(Spec):
    points: bool = Field(True, description="Mark the measured points.")
    d_values: bool = Field(True, description="Read D10, D30 and D60 on the curve with dashed lines.")
    fractions: bool = Field(True, description="Band of the size classes over the chart.")
    results: bool = Field(True, description="Box of the results of each sample under the chart.")
    table: bool = Field(False, description="Table of the sieve analysis beside the chart.")
    plasticity_chart: Optional[bool] = Field(None, description="Casagrande plasticity chart; drawn when a sample "
                                                               "has its limits.")
    histogram: bool = Field(False, description="Histogram of the percentage retained in each size interval.")
    sieve_numbers: bool = Field(False, description="ASTM sieve numbers along the top of the chart.")
    grid: bool = True


class GrainSizeSpec(Spec):
    """Particle-size distribution curves, Casagrande chart and classification of soils and sediments."""

    title: Optional[str] = Field(None, max_length=80)
    samples: List[Sample] = Field(..., min_length=1, max_length=6)
    standard: Literal["astm", "afnor", "wentworth"] = Field(
        "afnor", description="Size classes: 'afnor' (ISO 14688 / NF: gravel 2-63 mm, sand 0.063-2, silt "
                             "0.002-0.063, clay), 'astm' (USCS: gravel 4.75-75 mm, sand 0.075-4.75, fines) or "
                             "'wentworth' (sedimentology, phi scale).")
    classification: List[Literal["uscs", "aashto", "gtr"]] = Field(
        default_factory=lambda: ["uscs", "gtr"], description="Classifications computed and written.")
    folk_ward: Optional[bool] = Field(None, description="Folk and Ward graphic parameters (phi); computed when the "
                                                        "curve covers them, written for the 'wentworth' standard.")
    direction: Literal["increasing", "decreasing"] = Field(
        "increasing", description="Sizes growing to the right ('increasing', the French habit) or to the left "
                                  "('decreasing', the ASTM habit).")
    x_range: Optional[Tuple[float, float]] = Field(None, description="Sizes shown, in mm, e.g. [0.001, 100].")
    width: float = Field(15.0, ge=8, le=30)
    height: float = Field(8.0, ge=4, le=20)
    language: Literal["en", "fr"] = "en"
    decimal_sign: Optional[Literal[".", ","]] = Field(
        None, description="Decimal sign; a comma in French and a point in English when omitted.")
    statement: bool = Field(False, description="An exercise: see 'blank'.")
    blank: Optional[List[str]] = Field(None, description="What a statement leaves to the student: curve, points, "
                                                         "d_values, results, table (its percentage columns), plasticity.")
    show: GrainShow = Field(default_factory=GrainShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            if "sample" in data and "samples" not in data:
                data["samples"] = [data.pop("sample")]
            if "samples" not in data and ("sieves" in data or "passing" in data or "liquid_limit" in data):
                keys = [k for k in list(data) if k in Sample.model_fields or k in (
                    "passing", "ll", "pi", "pl", "ip", "wl", "wp", "LL", "PI", "PL", "IP", "tamis", "mass")]
                data["samples"] = [{k: data.pop(k) for k in keys}]
            for alias, field in (("classifications", "classification"), ("norm", "standard"),
                                 ("scale", "standard")):
                if alias in data and field not in data:
                    data[field] = data.pop(alias)
            if isinstance(data.get("classification"), str):
                data["classification"] = [data["classification"]]
            std = str(data.get("standard", "afnor")).lower()
            data["standard"] = {"iso": "afnor", "nf": "afnor", "gtr": "afnor", "uscs": "astm",
                                "udden": "wentworth", "phi": "wentworth"}.get(std, std)
        return data

    @field_validator("blank")
    @classmethod
    def _blank(cls, v):
        if v is None:
            return v
        bad = [b for b in v if b not in BLANKS]
        if bad:
            raise ValueError(f"unknown blank {bad}; known: {', '.join(BLANKS)}")
        return v

    @model_validator(mode="after")
    def _range(self):
        if self.x_range is not None and not 0 < self.x_range[0] < self.x_range[1]:
            raise ValueError("x_range goes from a smaller to a larger positive size in mm")
        names = [s.name for s in self.samples]
        if len(set(names)) != len(names):
            raise ValueError("two samples have the same name")
        return self

    def blanks(self) -> Tuple[str, ...]:
        if not self.statement:
            return ()
        if self.blank is not None:
            return tuple(self.blank)
        return ("curve", "d_values", "results", "table", "plasticity")
