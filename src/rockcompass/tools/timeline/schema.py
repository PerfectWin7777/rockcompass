"""Specification of the ``timeline`` tool (history timelines).

A timeline is described by its range of years, its periods (coloured bands)
and its events (dated pins). Positions, the scale of the axis, the step of its
graduations and the placement of the labels are computed by the tool.

Years before the common era are negative numbers: -500 is 500 BC. An event can
also be given by an exact date, ``"1945-05-08"``, placed at that day of the
year.
"""

import re
from datetime import date
from typing import List, Literal, Optional

from pydantic import Field, field_validator, model_validator

from .._base import FigureSpec, Spec

COLORS = {
    "blue": "blue!60!black", "red": "red!70!black", "green": "green!45!black", "orange": "orange!85!black",
    "purple": "violet!75!black", "teal": "teal!80!black", "brown": "brown!80!black", "gray": "gray!70!black",
    "olive": "olive!85!black", "cyan": "cyan!55!black", "magenta": "magenta!65!black", "black": "black!85",
}
PALETTE = ("blue", "red", "green", "orange", "purple", "teal", "brown", "olive")
MAX_EVENTS = 24
MAX_PERIODS = 12
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]

_COLOR_ALIASES = {"grey": "gray", "bleu": "blue", "rouge": "red", "vert": "green", "violet": "purple",
                  "marron": "brown", "gris": "gray", "noir": "black"}
_POSITION_ALIASES = {"top": "above", "up": "above", "dessus": "above", "haut": "above", "bottom": "below",
                     "down": "below", "dessous": "below", "bas": "below"}
_DATE = re.compile(r"^(-?\d{1,4})(?:-(\d{1,2})(?:-(\d{1,2}))?)?$")


def parse_color(value):
    if value is None:
        return None
    key = str(value).strip().lower()
    key = _COLOR_ALIASES.get(key, key)
    if key not in COLORS:
        raise ValueError(f"unknown colour '{value}' (use {', '.join(COLORS)})")
    return key


class TimelinePeriod(Spec):
    """A period drawn as a coloured band over the axis."""

    name: str = Field(..., min_length=1, max_length=60, description="Name of the period, e.g. 'Second World War'.")
    start: float = Field(..., description="First year of the period (negative before the common era).")
    end: float = Field(..., description="Last year of the period.")
    color: Optional[str] = Field(None, description=f"One of {', '.join(COLORS)}; by default the next colour of "
                                                   "the palette.")

    @field_validator("color", mode="before")
    @classmethod
    def _check_color(cls, value):
        return parse_color(value)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for old, new in (("start_year", "start"), ("end_year", "end"), ("label", "name"), ("title", "name")):
                if old in data and new not in data:
                    data[new] = data.pop(old)
        return data

    @model_validator(mode="after")
    def _order(self):
        if self.end <= self.start:
            raise ValueError(f"period '{self.name}' ends ({self.end:g}) before it starts ({self.start:g})")
        return self


class TimelineEvent(Spec):
    """A dated event drawn as a pin on the axis with its label."""

    year: Optional[float] = Field(None, description="Year of the event (negative before the common era).")
    date: Optional[str] = Field(None, description="Exact date instead of the year: 'YYYY', 'YYYY-MM' or "
                                                  "'YYYY-MM-DD'.")
    title: str = Field(..., min_length=1, max_length=60, description="What happened, e.g. 'Creation of the UN'.")
    subtitle: Optional[str] = Field(None, max_length=60, description="Optional detail, in italics.")
    position: Literal["above", "below", "auto"] = Field("auto", description="Side of the label; auto avoids "
                                                                            "the periods and the other labels.")
    color: Optional[str] = Field(None, description=f"One of {', '.join(COLORS)}; red by default.")

    @field_validator("color", mode="before")
    @classmethod
    def _check_color(cls, value):
        return parse_color(value)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            if "label" in data and "title" not in data:
                data["title"] = data.pop("label")
            if isinstance(data.get("year"), str):
                data.setdefault("date", data.pop("year"))
        return data

    @field_validator("position", mode="before")
    @classmethod
    def _position(cls, value):
        key = str(value).strip().lower()
        return _POSITION_ALIASES.get(key, key)

    @field_validator("date")
    @classmethod
    def _date(cls, value):
        if value is None:
            return None
        text = str(value).strip()
        m = _DATE.match(text)
        if not m:
            raise ValueError(f"date '{value}' is not YYYY, YYYY-MM or YYYY-MM-DD")
        year, month, day = int(m.group(1)), m.group(2), m.group(3)
        if month is not None and not 1 <= int(month) <= 12:
            raise ValueError(f"date '{value}': month {month} does not exist")
        if day is not None:
            if year < 1:
                raise ValueError(f"date '{value}': exact days are only accepted from year 1")
            try:
                date(year, int(month), int(day))
            except ValueError:
                raise ValueError(f"date '{value}' does not exist") from None
        return text

    @model_validator(mode="after")
    def _when(self):
        if (self.year is None) == (self.date is None):
            raise ValueError(f"event '{self.title}': give either a year or a date")
        return self

    def parts(self):
        """(year, month or None, day or None)."""
        if self.date is None:
            return self.year, None, None
        m = _DATE.match(self.date)
        return (int(m.group(1)), int(m.group(2)) if m.group(2) else None,
                int(m.group(3)) if m.group(3) else None)


class TimelineShow(Spec):
    """What is written: leave out the answers for a statement."""

    event_titles: bool = Field(True, description="Titles of the events (false: numbered empty boxes).")
    event_years: bool = Field(True, description="Dates of the events.")
    period_names: bool = Field(True, description="Names of the periods (false: numbered bands).")
    period_years: bool = Field(True, description="First and last years under the name of each period.")
    graduations: bool = Field(True, description="Years along the axis.")


class TimelineSpec(FigureSpec):
    """A timeline: periods as coloured bands, events as pins, on an axis of years."""

    title: Optional[str] = Field(None, max_length=80, description="Title over the timeline.")
    start: int = Field(..., ge=-100000, le=3000, description="First year of the axis.")
    end: int = Field(..., ge=-100000, le=3000, description="Last year of the axis.")
    step: Optional[int] = Field(None, gt=0, description="Years between two graduations (chosen if left out).")
    periods: List[TimelinePeriod] = Field(default_factory=list, description="Periods, drawn as bands.")
    events: List[TimelineEvent] = Field(default_factory=list, description="Events, drawn as pins.")
    era: Literal["bc_ad", "bce_ce", "signed"] = Field("bc_ad", description="How years before the common era are "
                                                                           "written: 500 BC, 500 BCE or -500.")
    statement: bool = Field(False, description="Shortcut for a statement: titles, dates and period names "
                                               "become numbered blanks.")
    show: TimelineShow = Field(default_factory=TimelineShow)
    width: float = Field(16.0, ge=8, le=24, description="Length of the axis, cm.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for old, new in (("start_year", "start"), ("end_year", "end"), ("step_years", "step")):
                if old in data and new not in data:
                    data[new] = data.pop(old)
        return data

    @model_validator(mode="after")
    def _check(self):
        if self.end <= self.start:
            raise ValueError(f"the axis ends ({self.end}) before it starts ({self.start})")
        if len(self.events) > MAX_EVENTS:
            raise ValueError(f"too many events ({len(self.events)}): {MAX_EVENTS} at most, so that the labels "
                             "stay readable")
        if len(self.periods) > MAX_PERIODS:
            raise ValueError(f"too many periods ({len(self.periods)}): {MAX_PERIODS} at most")
        if not self.events and not self.periods:
            raise ValueError("give at least one event or one period")
        if self.step is not None and (self.end - self.start) / self.step > 40:
            raise ValueError(f"step {self.step} gives more than 40 graduations; choose a larger step")
        for e in self.events:
            y = e.parts()[0]
            if not self.start <= y <= self.end:
                raise ValueError(f"event '{e.title}' ({y}) is outside the axis {self.start} to {self.end}")
        for p in self.periods:
            if p.end <= self.start or p.start >= self.end:
                raise ValueError(f"period '{p.name}' ({p.start:g} to {p.end:g}) is outside the axis "
                                 f"{self.start} to {self.end}")
        if self.statement:
            self.show = self.show.model_copy(update={"event_titles": False, "event_years": False,
                                                     "period_names": False, "period_years": False})
        return self
