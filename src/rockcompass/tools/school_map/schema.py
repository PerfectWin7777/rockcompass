"""Specification of the ``school_map`` tool (outline maps for geography lessons).

Three base maps are built in: the ``world`` (countries, Equal Earth
projection), ``africa`` (countries) and ``cameroon`` (its ten regions with the
neighbouring countries). The outlines come from Natural Earth, which is in the
public domain.

On top of a base map a specification can fill places, number places to
locate (countries, regions, rivers, lakes, cities or any point given by its
longitude and latitude), mark reference cities, and show rivers, lakes, a
graticule, a north arrow and a scale bar. The statement leaves the numbered
places blank for pupils to name; the solution lists their names.
"""

from typing import List, Literal, Optional, Union

from pydantic import Field, field_validator, model_validator

from .._base import FigureSpec, Spec

COLORS = {
    "gray": "gray!45", "yellow": "yellow!55", "orange": "orange!55", "red": "red!45", "green": "green!40",
    "blue": "blue!35", "purple": "violet!40", "pink": "pink!80", "brown": "brown!45", "teal": "teal!40",
}
PALETTE = ("orange", "green", "blue", "red", "purple", "yellow", "teal", "brown", "pink", "gray")
MAX_MARKERS = 30
MAX_HIGHLIGHTS = 30
MAX_CITIES = 30

_MAP_ALIASES = {
    "monde": "world", "world_countries": "world", "monde_pays": "world", "planisphere": "world",
    "afrique": "africa", "africa_countries": "africa", "afrique_pays": "africa", "afrique_physique": "africa",
    "afrique_muet": "africa", "cameroun": "cameroon", "cameroun_regions": "cameroon",
    "cameroun_muet": "cameroon", "cameroon_regions": "cameroon",
}
_COLOR_ALIASES = {"grey": "gray", "jaune": "yellow", "rouge": "red", "vert": "green", "bleu": "blue",
                  "violet": "purple", "rose": "pink", "marron": "brown", "gris": "gray"}


def parse_color(value):
    if value is None:
        return None
    key = str(value).strip().lower()
    key = _COLOR_ALIASES.get(key, key)
    if key not in COLORS:
        raise ValueError(f"unknown colour '{value}'; use one of: {', '.join(COLORS)}")
    return key


class MapPlace(Spec):
    """A place to fill or to number: a country, a region, a river, a lake, a city or a point."""

    place: Optional[str] = Field(None, description="Country (name or ISO 3166 alpha-3 code), Cameroon region, "
                                 "river, lake or city of the base map.")
    lon: Optional[float] = Field(None, ge=-180, le=180, description="Longitude in degrees (east positive), "
                                 "for a point that is not in the built-in data.")
    lat: Optional[float] = Field(None, ge=-90, le=90, description="Latitude in degrees (north positive).")
    kind: Optional[Literal["country", "region", "river", "lake", "city"]] = Field(
        None, description="Kind of place, when a name is shared (the Niger river and the country Niger). "
        "\"Lake Chad\" and \"Niger River\" also say it.")
    name: Optional[str] = Field(None, max_length=40, description="Name shown in the solution. Defaults to the "
                                "place's own name.")
    color: Optional[str] = Field(None, description="Fill colour of a highlighted place.")

    @field_validator("color", mode="before")
    @classmethod
    def _color(cls, value):
        return parse_color(value)

    @model_validator(mode="before")
    @classmethod
    def _shorthand(cls, data):
        if isinstance(data, str):
            return {"place": data}
        if isinstance(data, dict):
            data = dict(data)
            for alias in ("river", "lake", "city", "country", "region"):
                if alias in data and "kind" not in data:
                    data["kind"] = alias
            for alias in ("id", "country", "region", "river", "lake", "city", "target"):
                if alias in data and "place" not in data:
                    data["place"] = data.pop(alias)
            for alias, field in (("longitude", "lon"), ("lng", "lon"), ("latitude", "lat"), ("label", "name")):
                if alias in data and field not in data:
                    data[field] = data.pop(alias)
            if "point" in data and isinstance(data["point"], (list, tuple)) and len(data["point"]) == 2:
                data["lon"], data["lat"] = data.pop("point")
        return data

    @model_validator(mode="after")
    def _check(self):
        has_point = self.lon is not None or self.lat is not None
        if has_point and (self.lon is None or self.lat is None):
            raise ValueError("a point needs both lon and lat")
        if self.place is None and not has_point:
            raise ValueError("give a place or a point (lon and lat)")
        if self.place is not None and has_point:
            raise ValueError("give either a place or a point (lon and lat), not both")
        if has_point and not self.name:
            raise ValueError("a point given by lon and lat needs a name")
        if has_point and self.kind not in (None, "city"):
            raise ValueError("a point given by lon and lat can only be a city")
        return self


class MapShow(Spec):
    """What is drawn besides the base map."""

    borders: bool = Field(True, description="Borders between the countries (or regions) of the map. False "
                          "draws the outline only.")
    place_names: bool = Field(False, description="Write the name of every country or region of the map.")
    rivers: bool = Field(False, description="Main rivers.")
    lakes: Optional[bool] = Field(None, description="Main lakes. Defaults to the value of rivers.")
    graticule: bool = Field(False, description="Lines of latitude and longitude with their degrees.")
    north_arrow: Optional[bool] = Field(None, description="North arrow. Default: on for Africa and Cameroon.")
    scale_bar: Optional[bool] = Field(None, description="Scale bar in km. Default: on for Africa and Cameroon "
                                      "(the world map has no single scale).")
    legend: bool = Field(True, description="Legend of the numbered places under the map.")


class SchoolMapSpec(FigureSpec):
    """An outline map for a geography lesson, a test or its correction."""

    map: Literal["world", "africa", "cameroon"] = Field(..., description="Base map.")
    title: Optional[str] = Field(None, max_length=90)
    highlight: List[MapPlace] = Field(default_factory=list, max_length=MAX_HIGHLIGHTS,
                                      description="Countries or regions filled in colour.")
    markers: List[MapPlace] = Field(default_factory=list, max_length=MAX_MARKERS,
                                    description="Places to locate, numbered (or lettered) on the map.")
    marker_style: Literal["numbers", "letters"] = "numbers"
    cities: List[MapPlace] = Field(default_factory=list, max_length=MAX_CITIES,
                                   description="Reference cities, drawn as dots with their names.")
    statement: bool = Field(False, description="Statement: the numbered places are left blank to be named.")
    style: Literal["color", "blank"] = Field("color", description="color: light sea and land colours; blank: "
                                             "black on white, for printing.")
    show: MapShow = Field(default_factory=MapShow)
    width: Optional[float] = Field(None, ge=8, le=24, description="Width of the map in cm. Default: 16 for "
                                   "the world, 13 for Africa, 11 for Cameroon.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for alias, field in (("base_map", "map"), ("highlights", "highlight"), ("mark", "markers"),
                                 ("numbered", "markers"), ("points", "cities"), ("towns", "cities"),
                                 ("blank", "statement"), ("options", "show")):
                if alias in data and field not in data:
                    data[field] = data.pop(alias)
            if isinstance(data.get("map"), str):
                key = data["map"].strip().lower().replace(" ", "_").replace("-", "_")
                data["map"] = _MAP_ALIASES.get(key, key)
                if key in ("cameroun_muet", "afrique_muet"):
                    show = dict(data.get("show") or {})
                    show.setdefault("borders", key != "cameroun_muet")
                    data["show"] = show
                if key == "afrique_physique":
                    show = dict(data.get("show") or {})
                    show.setdefault("rivers", True)
                    data["show"] = show
            for key in ("highlight", "markers", "cities"):
                if isinstance(data.get(key), (str, dict)):
                    data[key] = [data[key]]
        return data

    @model_validator(mode="after")
    def _check(self):
        for item in self.highlight:
            if item.place is None:
                raise ValueError("highlight takes countries or regions, not points")
        if self.width is None:
            self.width = {"world": 16.0, "africa": 13.0, "cameroon": 11.0}[self.map]
        for item in self.cities:
            if item.color is not None:
                raise ValueError("cities take no colour")
        return self
