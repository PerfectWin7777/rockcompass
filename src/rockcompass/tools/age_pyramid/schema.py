"""Specification of the ``age_pyramid`` tool (population pyramids)."""

import re
from typing import List, Literal, Optional, Tuple

from pydantic import Field, model_validator

from .._base import FigureSpec, Spec

_NUM = re.compile(r"\d+(?:\.\d+)?")


def parse_group(label: str) -> Tuple[float, Optional[float]]:
    """Lower age and upper age (excluded) of a group: '0-4' is (0, 5), '80+' is (80, None)."""
    nums = [float(n) for n in _NUM.findall(str(label))]
    text = str(label).lower()
    if not nums:
        raise ValueError(f"age group {label!r} has no age in it")
    if len(nums) == 1:
        if "+" in text or "over" in text or "plus" in text or "more" in text:
            return nums[0], None
        if "under" in text or "<" in text or "less" in text:
            return 0.0, nums[0]
        return nums[0], nums[0] + 1
    lo, hi = nums[0], nums[1]
    if hi < lo:
        raise ValueError(f"age group {label!r} ends before it starts")
    return lo, hi + 1


def default_groups(n: int, width: int = 5) -> List[str]:
    return [f"{width * i}-{width * i + width - 1}" for i in range(n - 1)] + [f"{width * (n - 1)}+"]


class Comparison(Spec):
    """An outline of another population or year over the bars."""

    label: str = Field("Comparison", max_length=40)
    male: List[float] = Field(..., min_length=2, max_length=40)
    female: List[float] = Field(..., min_length=2, max_length=40)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for a, k in (("men", "male"), ("males", "male"), ("women", "female"), ("females", "female"),
                         ("year", "label"), ("name", "label")):
                if a in data and k not in data:
                    data[k] = data.pop(a)
            if "label" in data:
                data["label"] = str(data["label"])
        return data


class PyramidShow(Spec):
    values: bool = Field(False, description="Write the value at the end of each bar.")
    summary: bool = Field(True, description="Total, shares of the broad age groups, median age and sex ratio "
                                            "under the title.")
    table: bool = Field(False, description="The table of the values beside the pyramid (always in a statement).")
    legend: bool = Field(True)
    grid: bool = Field(True)


class PyramidSpec(FigureSpec):
    """The population of each age group, by sex, youngest first."""

    title: Optional[str] = Field(None, max_length=80)
    subtitle: Optional[str] = Field(None, max_length=80, description="Place, year or source under the title.")
    groups: Optional[List[str]] = Field(None, min_length=2, max_length=40,
                                        description="Age groups, e.g. ['0-4', '5-9', ..., '80+']; default 5-year "
                                                    "groups with an open last group.")
    male: List[float] = Field(..., min_length=2, max_length=40)
    female: List[float] = Field(..., min_length=2, max_length=40)
    unit: Literal["count", "percent"] = Field("count", description="What the numbers are: people, or per cent of "
                                                                     "the whole population.")
    display: Literal["auto", "count", "percent"] = Field("auto", description="Draw the bars as counts or as per "
                                                                               "cent of the total; 'auto' keeps the "
                                                                               "unit.")
    unit_label: Optional[str] = Field(None, max_length=30, description="Unit of the counts, e.g. 'thousands'.")
    compare: Optional[Comparison] = Field(None, description="Outline of another year or place, same groups and unit.")
    open_width: float = Field(10.0, gt=0, le=40, description="Assumed width in years of the open last group, for "
                                                             "the mean and median ages.")
    labels: Tuple[str, str] = Field(("Males", "Females"))
    colors: Tuple[str, str] = Field(("blue", "red"))
    statement: bool = Field(False, description="An exercise: the table of values and empty axes to draw on.")
    width: float = Field(12.0, ge=6, le=20)
    height: float = Field(8.0, ge=4, le=16)
    show: PyramidShow = Field(default_factory=PyramidShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for a, k in (("men", "male"), ("males", "male"), ("hommes", "male"), ("women", "female"),
                         ("females", "female"), ("femmes", "female"), ("ages", "groups"), ("age_groups", "groups"),
                         ("comparison", "compare"), ("place", "subtitle"), ("country", "subtitle")):
                if a in data and k not in data:
                    data[k] = data.pop(a)
            rows = data.pop("data", None)
            if isinstance(rows, list) and rows and isinstance(rows[0], dict):
                data.setdefault("groups", [str(r.get("age", r.get("group"))) for r in rows])
                data.setdefault("male", [r.get("male", r.get("men")) for r in rows])
                data.setdefault("female", [r.get("female", r.get("women")) for r in rows])
            if data.get("unit") in ("%", "percentage", "pct"):
                data["unit"] = "percent"
        return data

    @model_validator(mode="after")
    def _check(self):
        from ..stereonet.schema import parse_color

        n = len(self.male)
        if len(self.female) != n:
            raise ValueError("male and female must have the same number of age groups")
        if self.groups is not None and len(self.groups) != n:
            raise ValueError(f"{len(self.groups)} groups for {n} values")
        if any(v < 0 for v in self.male + self.female):
            raise ValueError("a population cannot be negative")
        if sum(self.male) + sum(self.female) <= 0:
            raise ValueError("the population is empty")
        if self.compare is not None and (len(self.compare.male) != n or len(self.compare.female) != n):
            raise ValueError("compare must have the same age groups as the population")
        bounds = [parse_group(g) for g in self.group_labels()]
        for (lo1, hi1), (lo2, _hi2) in zip(bounds, bounds[1:]):
            if hi1 is None:
                raise ValueError("only the last age group can be open ('80+')")
            if lo2 < lo1:
                raise ValueError("give the age groups from the youngest to the oldest")
        for c in self.colors:
            parse_color(c)
        return self

    def group_labels(self) -> List[str]:
        return list(self.groups) if self.groups else default_groups(len(self.male))
