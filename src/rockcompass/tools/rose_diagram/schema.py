"""Specification of the ``rose_diagram`` tool (rose of directions).

A rose diagram counts directions (strikes of fractures, trends of
lineations, current directions, wind directions...) in classes of equal
width and draws each class as a petal. Directions are axes by default (a
fracture striking 030 also strikes 210), so the rose is symmetric; set
``"axial": false`` for oriented directions such as palaeocurrents.

The tool computes the counts and percentages of the classes, the modal
class and the mean direction with its mean resultant length.
"""

from typing import List, Literal, Optional, Union

from pydantic import Field, field_validator, model_validator

from .._base import FigureSpec, Spec
from ..stereonet.schema import COLORS, parse_azimuth, parse_color

MAX_VALUES = 2000


class RoseShow(Spec):
    """Parts of the figure that can be hidden."""

    circles: bool = Field(True, description="Concentric circles of the frequency scale, with their values.")
    spokes: bool = Field(True, description="Radial lines every 30 degrees.")
    azimuths: bool = Field(True, description="Azimuth values every 30 degrees around the rose.")
    mean: bool = Field(True, description="The mean direction as a dashed line.")
    table: bool = Field(True, description="The table of results beside the rose.")
    values: bool = Field(False, description="The count of each petal at its tip.")


class RoseSpec(FigureSpec):
    """A rose diagram of directions."""

    title: Optional[str] = Field(None, max_length=80)
    values: List[Union[float, str]] = Field(..., min_length=1, max_length=MAX_VALUES,
                                             description="Directions in degrees, or as 'N30E'.")
    weights: Optional[List[float]] = Field(None, description="A weight per direction (e.g. the length of each "
                                                             "fracture); every direction counts 1 if omitted.")
    label: Optional[str] = Field(None, max_length=40, description="What the directions are, e.g. 'Joint strikes'.")
    axial: bool = Field(True, description="true: directions are axes (a strike of 030 is also 210), "
                                          "the rose is symmetric; false: oriented directions over 360 degrees.")
    bin_width: Literal[5, 10, 15, 20, 30, 45] = Field(10, description="Width of a class in degrees.")
    scale: Literal["linear", "area"] = Field("linear", description="'linear': the length of a petal is "
                                                                    "proportional to its count; 'area': its area is.")
    unit: Literal["count", "percent"] = Field("percent", description="Values of the frequency scale.")
    color: str = Field("blue", description=f"One of {', '.join(COLORS)}.")
    statement: bool = Field(False, description="An exercise: the empty graduated frame and the list of "
                                               "measurements, with blanks for the results.")
    radius: float = Field(4.0, ge=2.0, le=8.0, description="Radius of the rose in cm.")
    show: RoseShow = Field(default_factory=RoseShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for alias in ("directions", "azimuths", "strikes", "trends", "data", "measurements"):
                if alias in data and "values" not in data:
                    data["values"] = data.pop(alias)
            for alias in ("class_width", "bin", "bins", "sector", "petal_width"):
                if alias in data and "bin_width" not in data:
                    data["bin_width"] = data.pop(alias)
            for alias in ("lengths",):
                if alias in data and "weights" not in data:
                    data["weights"] = data.pop(alias)
            if "bidirectional" in data and "axial" not in data:
                data["axial"] = data.pop("bidirectional")
            if isinstance(data.get("scale"), str):
                data["scale"] = {"equal_area": "area", "equal-area": "area", "sqrt": "area",
                                 "length": "linear"}.get(data["scale"].lower(), data["scale"].lower())
            if isinstance(data.get("unit"), str):
                data["unit"] = {"counts": "count", "frequency": "count", "number": "count", "%": "percent",
                                "percentage": "percent"}.get(data["unit"].lower(), data["unit"].lower())
        return data

    @field_validator("values")
    @classmethod
    def _values(cls, value):
        return [parse_azimuth(v) for v in value]

    @field_validator("color", mode="before")
    @classmethod
    def _color(cls, value):
        return parse_color(value)

    @model_validator(mode="after")
    def _check(self):
        if self.weights is not None:
            if len(self.weights) != len(self.values):
                raise ValueError(f"{len(self.weights)} weights for {len(self.values)} directions")
            if any(w < 0 for w in self.weights) or sum(self.weights) <= 0:
                raise ValueError("weights are positive")
        return self
