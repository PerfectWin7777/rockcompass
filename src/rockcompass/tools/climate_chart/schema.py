"""Specification of the ``climate_chart`` tool (climate diagrams of a station).

A climate diagram shows, month by month, the precipitation as bars and the
mean temperature as a curve, with the two axes scaled so that P = 2T
(Gaussen and Bagnouls): a month is dry when its precipitation falls below
twice its temperature. The tool also gives the annual totals and the
Koppen-Geiger climate type.
"""

from typing import List, Literal, Optional

from pydantic import Field, model_validator

from .._base import FigureSpec, Spec

MONTHS_EN = ("J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D")
MONTH_NAMES = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
               "November", "December")


class ClimateShow(Spec):
    dry_season: bool = Field(True, description="Shade the dry months (P < ratio x T).")
    values: bool = Field(False, description="Write the value of every bar and point.")
    table: bool = Field(True, description="The table of the monthly values under the chart.")
    summary: bool = Field(True, description="Mean temperature, annual precipitation and climate type under the "
                                            "title.")
    koppen: bool = Field(True, description="Give the Koppen-Geiger type in the summary.")
    grid: bool = Field(True)


class ClimateSpec(FigureSpec):
    """The monthly normals of one station."""

    title: Optional[str] = Field(None, max_length=80)
    station: Optional[str] = Field(None, max_length=60, description="Name of the station, e.g. 'Douala'.")
    location: Optional[str] = Field(None, max_length=60, description="Coordinates or altitude, e.g. '4.0 N, 9.7 E, "
                                                                     "13 m'.")
    temperature: List[float] = Field(..., min_length=12, max_length=12,
                                     description="Mean temperature of each month from January, in degrees C.")
    precipitation: List[float] = Field(..., min_length=12, max_length=12,
                                       description="Precipitation of each month from January, in mm.")
    t_min: Optional[List[float]] = Field(None, min_length=12, max_length=12,
                                         description="Mean minimum temperatures: a band around the curve.")
    t_max: Optional[List[float]] = Field(None, min_length=12, max_length=12,
                                         description="Mean maximum temperatures.")
    ratio: float = Field(2.0, gt=0, le=5, description="Scale of the two axes: P = ratio x T (2 for Gaussen).")
    precipitation_style: Literal["bars", "line"] = Field("bars", description="'line' fills the dry area between "
                                                                             "the two curves, as Gaussen drew it.")
    compress: Literal["auto", "none", "above_100"] = Field(
        "auto", description="'above_100' draws precipitation above 100 mm at one tenth of the scale (Walter and "
                            "Lieth); 'auto' does so when a month passes 250 mm and would dwarf the temperature curve.")
    start_month: int = Field(1, ge=1, le=12, description="First month on the axis (7 starts in July, for the "
                                                         "southern hemisphere).")
    month_labels: Optional[List[str]] = Field(None, min_length=12, max_length=12,
                                              description="Labels of the months from January, e.g. French initials.")
    latitude: Optional[float] = Field(None, ge=-90, le=90, description="Latitude in degrees (negative south): "
                                                                       "sets the hemisphere.")
    hemisphere: Literal["auto", "north", "south"] = Field(
        "auto", description="For the Koppen summer half-year: 'auto' uses the latitude, or else the warmer half of "
                            "the year.")
    statement: bool = Field(False, description="An exercise: the table of values and empty axes to draw on.")
    width: float = Field(12.0, ge=7, le=20, description="Width of the chart in cm.")
    height: float = Field(7.0, ge=4, le=14)
    show: ClimateShow = Field(default_factory=ClimateShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for alias, key in (("T", "temperature"), ("temperatures", "temperature"), ("temp", "temperature"),
                               ("mean_temperature", "temperature"), ("P", "precipitation"),
                               ("precipitations", "precipitation"), ("rainfall", "precipitation"),
                               ("rain", "precipitation"), ("tmin", "t_min"), ("tmax", "t_max"),
                               ("place", "station"), ("city", "station"), ("name", "station"), ("lat", "latitude")):
                if alias in data and key not in data:
                    data[key] = data.pop(alias)
            months = data.pop("months", None)
            if isinstance(months, list) and months and isinstance(months[0], dict):
                rows = months
                data.setdefault("temperature", [r.get("T", r.get("temperature")) for r in rows])
                data.setdefault("precipitation", [r.get("P", r.get("precipitation")) for r in rows])
            elif months is not None:
                data["month_labels"] = months
        return data

    @model_validator(mode="after")
    def _check(self):
        for v in self.precipitation:
            if v < 0:
                raise ValueError("precipitation cannot be negative")
        for t in self.temperature:
            if not -70 <= t <= 50:
                raise ValueError(f"temperature {t} is out of range (-70 to 50 degrees C)")
        if self.t_min is not None and self.t_max is not None:
            for lo, hi in zip(self.t_min, self.t_max):
                if lo > hi:
                    raise ValueError("t_min is above t_max for a month")
        return self
