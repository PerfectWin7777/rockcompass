"""Specification of the ``cross_section`` tool (topographic profiles and geological cross-sections).

The tool draws what its inputs allow, in three levels:

1. a topographic profile, from points along the line (read on contour lines or
   measured) or from a digital elevation model sampled along the line;
2. a geological cross-section, when the contacts met along the line are given
   with their dips: the boundaries are continued at depth, folded where a
   boundary crops out more than once, offset by faults and cut by
   unconformities;
3. the same section built from a vector geological map: the tool finds the
   contacts and faults on the line by itself, and takes the dips from the
   structural measurements of the map.

Distances run along the line from its start (A) to its end (A'), elevations are
heights above the datum, in metres unless stated otherwise.
"""

from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional, Tuple, Union

from pydantic import Field, field_validator, model_validator

from .._base import Color, Spec
from ..stratigraphic_log.schema import lithology_name, norm
from ..stereonet.schema import parse_azimuth

#: Kinds of fault.
FAULT_KINDS = ("normal", "reverse", "thrust", "vertical", "unknown")
_FAULT_ALIASES = {"normale": "normal", "inverse": "reverse", "chevauchement": "thrust", "overthrust": "thrust",
                  "verticale": "vertical", "strike_slip": "vertical", "decrochement": "vertical", "inconnue": "unknown"}
def _fault_key(value: Any) -> str:
    key = norm(value)
    for cut in ("faille_", "fault_"):
        if key.startswith(cut):
            key = key[len(cut):]
    if key.endswith("_fault"):
        key = key[:-6]
    return _FAULT_ALIASES.get(key, key)


_TOWARD = {"right": 1, "left": -1, "droite": 1, "gauche": -1, "end": 1, "start": -1}
BLANKS = ("topography", "geology", "depth", "faults", "legend", "labels", "dips", "wells")

Pair = Tuple[float, float]


def _toward(value: Any) -> Optional[int]:
    if value is None:
        return None
    if isinstance(value, (int, float)) and value in (1, -1):
        return int(value)
    key = norm(value)
    if key not in _TOWARD:
        raise ValueError(f"'toward' is 'right' (toward the end of the line) or 'left', not '{value}'")
    return _TOWARD[key]


class _Dipping(Spec):
    """Something that dips: by its true dip and dip direction, or by its apparent dip in the section."""

    dip: float = Field(..., ge=0, le=90, description="Dip in degrees.")
    dip_direction: Optional[float] = Field(None, description="Dip direction (azimuth, or N, NE, SW...). The "
                                                             "apparent dip in the section is computed from it.")
    toward: Optional[int] = Field(None, description="Side the dip goes down to in the section, 'right' (toward the "
                                                    "end of the line) or 'left'; the dip is then an apparent dip.")

    @field_validator("dip_direction", mode="before")
    @classmethod
    def _dd(cls, v):
        return None if v is None else parse_azimuth(v)

    @field_validator("toward", mode="before")
    @classmethod
    def _tw(cls, v):
        return _toward(v)

    @model_validator(mode="after")
    def _side(self):
        if 0 < self.dip < 90 and self.dip_direction is None and self.toward is None:
            raise ValueError("give 'dip_direction' (with the azimuth of the section) or 'toward' "
                             "('left' or 'right') for a dip between 0 and 90")
        return self


class Unit(Spec):
    """A unit of the section. Units are listed from the oldest (bottom) to the youngest."""

    name: str = Field(..., max_length=40, description="Name or code of the unit, as used by the contacts and the "
                                                      "map.")
    lithology: Optional[str] = Field(None, description="Lithology, for the pattern (as in stratigraphic_log: "
                                                       "'sandstone', 'limestone', 'granite'...).")
    label: Optional[str] = Field(None, max_length=60, description="Text of the legend, e.g. 'Turonian marls'.")
    age: Optional[str] = Field(None, max_length=40, description="Age written in the legend, e.g. 'Cenomanian'.")
    thickness: Optional[float] = Field(None, gt=0, description="True thickness, used to draw the base of the unit "
                                                               "where no contact gives it.")
    unconformity: bool = Field(False, description="The base of the unit is an unconformity: it cuts the older "
                                                  "units.")
    color: Optional[Color] = Field(None, max_length=30, description="Fill, as a TikZ colour such as 'orange!30'; "
                                                                  "by default the lithology's tint.")

    @field_validator("lithology", mode="before")
    @classmethod
    def _lith(cls, v):
        return None if v is None else lithology_name(v)

    @field_validator("color")
    @classmethod
    def _color(cls, v):
        if v is not None and not all(c.isalnum() or c in "!. " for c in v):
            raise ValueError("a colour is letters, digits and '!', e.g. 'orange!30'")
        return v


class Contact(_Dipping):
    """A geological boundary crossed by the line: the base of a unit, at a distance along the line."""

    x: float = Field(..., description="Distance along the line, in the distance unit.")
    base_of: str = Field(..., max_length=40, description="The unit whose base this is (the younger unit above).")
    label: Optional[str] = Field(None, max_length=30)
    measured_at: Optional[str] = Field(None, exclude=True)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for alias, field in (("at", "x"), ("distance", "x"), ("unit", "base_of"), ("base", "base_of"),
                                 ("direction", "dip_direction"), ("azimuth", "dip_direction")):
                if alias in data and field not in data:
                    data[field] = data.pop(alias)
        return data


class Fault(_Dipping):
    """A fault crossed by the line."""

    x: float = Field(..., description="Distance along the line where the fault meets the surface.")
    kind: str = Field("normal", description="normal, reverse, thrust, vertical or unknown.")
    throw: Optional[float] = Field(None, ge=0, description="Vertical offset of the boundaries, in the elevation "
                                                           "unit; computed from the contacts if absent.")
    label: Optional[str] = Field(None, max_length=30)
    dip: float = Field(70.0, ge=1, le=90, description="Dip in degrees (90 for a vertical fault).")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for alias, field in (("at", "x"), ("distance", "x"), ("type", "kind"), ("offset", "throw"),
                                 ("direction", "dip_direction"), ("azimuth", "dip_direction")):
                if alias in data and field not in data:
                    data[field] = data.pop(alias)
            if _fault_key(data.get("kind", "normal")) == "vertical":
                data["dip"] = 90.0
        return data

    @field_validator("kind", mode="before")
    @classmethod
    def _kind(cls, v):
        key = _fault_key(v)
        if key not in FAULT_KINDS:
            raise ValueError(f"unknown fault kind '{v}'; known: {', '.join(FAULT_KINDS)}")
        return key


class Dyke(_Dipping):
    """A dyke or sill: a band of a unit that cuts the others."""

    x: float = Field(..., description="Distance along the line where the dyke crops out.")
    width: float = Field(..., gt=0, description="Thickness of the dyke, in the distance unit.")
    unit: str = Field(..., max_length=40, description="Name of the unit of the dyke (listed in 'units').")
    dip: float = Field(90.0, ge=0, le=90)


class Body(Spec):
    """A body drawn as a polygon in the section: pluton, salt dome, lens, ore body."""

    unit: str = Field(..., max_length=40, description="Name of the unit of the body (listed in 'units').")
    points: List[Pair] = Field(..., min_length=3, max_length=400, description="Vertices [distance, elevation].")


class ProfilePoint(Spec):
    x: float
    z: float
    label: Optional[str] = Field(None, max_length=30)


class Place(Spec):
    """A named place on the profile (summit, village, river), placed on the topography."""

    x: float
    label: str = Field(..., max_length=30)
    kind: Literal["summit", "village", "river", "road", "point"] = "point"


class Well(Spec):
    """A borehole: the depth of every boundary met is computed."""

    x: float
    label: Optional[str] = Field(None, max_length=30)
    depth: Optional[float] = Field(None, gt=0, description="Total depth below the surface; to the bottom of "
                                                           "the section by default.")


class Grid(Spec):
    """A small elevation grid given in the specification (rows from north to south)."""

    origin: Pair = Field(..., description="Map coordinates [x, y] of the centre of the upper-left cell.")
    cell: float = Field(..., gt=0, description="Size of a cell in map units.")
    values: List[List[float]] = Field(..., min_length=2, max_length=500)
    nodata: Optional[float] = None

    @model_validator(mode="after")
    def _rect(self):
        n = len(self.values[0])
        if n < 2 or any(len(r) != n for r in self.values):
            raise ValueError("the rows of 'values' must all have the same length, at least 2")
        return self


class Dem(Spec):
    """A digital elevation model sampled along the line."""

    path: Optional[str] = Field(None, description="GeoTIFF (.tif) or ESRI ASCII grid (.asc) on disk, single band, "
                                                  "in a projected (metres) or geographic (degrees) system.")
    grid: Optional[Grid] = Field(None, description="Or a small grid given inline.")
    samples: int = Field(300, ge=10, le=5000, description="Number of points sampled along the line.")
    nodata: Optional[float] = None

    @model_validator(mode="after")
    def _one(self):
        if (self.path is None) == (self.grid is None):
            raise ValueError("give the DEM as 'path' or as 'grid'")
        return self


class Line(Spec):
    """The line of section on the map, in the coordinates of the DEM and the map."""

    start: Pair
    end: Pair
    geographic: Optional[bool] = Field(None, description="Coordinates are longitude and latitude in degrees; "
                                                         "read from the DEM when possible.")


class GeoMap(Spec):
    """A vector geological map crossed by the line."""

    path: Optional[str] = Field(None, description="GeoJSON (.geojson, .json), shapefile (.shp) or GeoPackage "
                                                  "(.gpkg) with the polygons of the units.")
    layer: Optional[str] = Field(None, description="Table of a GeoPackage, when it has several.")
    features: Optional[Dict[str, Any]] = Field(None, description="Or a GeoJSON FeatureCollection given inline.")
    unit_field: Optional[str] = Field(None, description="Attribute that names the unit of each polygon; guessed "
                                                        "from usual names (unit, code, name, formation...).")
    faults: Optional[Union[str, Dict[str, Any]]] = Field(None, description="Lines of the faults: a path, a "
                                                                           "GeoPackage table name, or GeoJSON.")
    measurements: Optional[Union[str, Dict[str, Any], List[Dict[str, Any]]]] = Field(
        None, description="Dip measurements: a path, a GeoPackage table name, GeoJSON points, or a list of "
                          "{x, y, dip, dip_direction}.")
    dip_field: str = Field("dip", description="Attribute of the dip of a measurement.")
    direction_field: str = Field("dip_direction", description="Attribute of its dip direction (azimuth).")
    fault_dip_field: str = Field("dip", description="Attribute of the dip of a fault, if any.")
    fault_kind_field: str = Field("kind", description="Attribute of the kind of a fault, if any.")
    max_distance: Optional[float] = Field(None, gt=0, description="Farthest measurement used for a contact, in map "
                                                                  "units; a quarter of the line by default.")

    @model_validator(mode="after")
    def _one(self):
        if (self.path is None) == (self.features is None):
            raise ValueError("give the map as 'path' or as 'features'")
        return self


class SectionShow(Spec):
    grid: bool = Field(True, description="Light grid of elevations and distances.")
    slopes: bool = Field(False, description="Write the slope of each segment of the profile, in per cent.")
    points: bool = Field(False, description="Mark the profile points.")
    legend: bool = True
    scale_bar: bool = True
    exaggeration: bool = Field(True, description="Write the vertical exaggeration.")
    surface_dips: bool = Field(True, description="Dip ticks with their values at the contacts on the surface.")
    labels: bool = Field(True, description="Names of the units in the section.")
    right_axis: bool = Field(True, description="Elevation axis on the right side too.")
    surface_geology: bool = Field(True, description="Coloured strip of the outcropping units under the "
                                                    "topography when the units are known but not their depth.")


class CrossSectionSpec(Spec):
    """A topographic profile, or a geological cross-section when the geology is given."""

    title: Optional[str] = Field(None, max_length=80)
    location: Optional[str] = Field(None, max_length=80)
    start_label: str = Field("A", max_length=12, description="Name of the start of the line.")
    end_label: str = Field("A'", max_length=12, description="Name of the end of the line.")
    distance_unit: Literal["m", "km", "map_cm"] = Field("m", description="Unit of the distances along the line; "
                                                                         "'map_cm' are centimetres measured on a "
                                                                         "map of scale 'map_scale'.")
    map_scale: Optional[int] = Field(None, ge=100, le=10_000_000, description="Denominator of the map scale, "
                                                                              "e.g. 50000 for 1:50 000.")
    elevation_unit: Literal["m", "ft"] = "m"
    profile: List[ProfilePoint] = Field(default_factory=list, max_length=5000,
                                        description="Points of the topography: [distance, elevation], or "
                                                    "{x, z, label}.")
    dem: Optional[Dem] = None
    line: Optional[Line] = None
    map: Optional[GeoMap] = None
    azimuth: Optional[float] = Field(None, description="Azimuth of the line from A to A'; computed from 'line' "
                                                       "when given.")
    length: Optional[float] = Field(None, gt=0, description="Length of the line, when no profile, DEM or map "
                                                            "gives it.")
    units: List[Unit] = Field(default_factory=list, max_length=40, description="Units from the oldest (bottom) to "
                                                                               "the youngest.")
    units_order: Literal["oldest_first", "youngest_first"] = "oldest_first"
    contacts: List[Contact] = Field(default_factory=list, max_length=200)
    faults: List[Fault] = Field(default_factory=list, max_length=20)
    dykes: List[Dyke] = Field(default_factory=list, max_length=20)
    bodies: List[Body] = Field(default_factory=list, max_length=20)
    places: List[Place] = Field(default_factory=list, max_length=40)
    wells: List[Well] = Field(default_factory=list, max_length=10)
    bottom: Optional[float] = Field(None, description="Elevation of the base of the drawing.")
    vertical_exaggeration: Optional[float] = Field(None, gt=0, le=100, description="Vertical scale over horizontal "
                                                                                   "scale; chosen if absent.")
    style: Literal["smooth", "kink"] = Field("smooth", description="How a boundary bends between its outcrops: "
                                                                   "smooth curves, or straight dip domains "
                                                                   "(kink method).")
    width: float = Field(16.0, ge=6, le=30, description="Width of the section in cm.")
    height: Optional[float] = Field(None, ge=2, le=24, description="Height of the section in cm; from the "
                                                                   "exaggeration if absent.")
    symbols: Literal["usgs", "french"] = "usgs"
    language: Literal["en", "fr"] = "en"
    decimal_sign: Optional[Literal[".", ","]] = Field(
        None, description="Decimal sign; a comma in French and a point in English when omitted.")
    colors: bool = True
    statement: bool = Field(False, description="An exercise: see 'blank'.")
    blank: Optional[List[str]] = Field(None, description="What a statement leaves to the student: topography, "
                                                         "geology, depth, faults, legend, labels, dips, wells.")
    show: SectionShow = Field(default_factory=SectionShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for alias, field in (("topography", "profile"), ("points", "profile"), ("geology", "map"),
                                 ("geological_map", "map"), ("exaggeration", "vertical_exaggeration"),
                                 ("ve", "vertical_exaggeration"), ("scale", "map_scale"), ("layers", "units")):
                if alias in data and field not in data:
                    data[field] = data.pop(alias)
            prof = data.get("profile")
            if isinstance(prof, list):
                data["profile"] = [{"x": p[0], "z": p[1], **({"label": p[2]} if len(p) > 2 else {})}
                                   if isinstance(p, (list, tuple)) else p for p in prof]
        return data

    @field_validator("azimuth", mode="before")
    @classmethod
    def _az(cls, v):
        return None if v is None else parse_azimuth(v)

    @field_validator("blank", mode="before")
    @classmethod
    def _blank(cls, v):
        if v is None:
            return None
        if isinstance(v, str):
            v = [v]
        out = []
        for item in v:
            key = norm(item)
            if key not in BLANKS:
                raise ValueError(f"unknown blank '{item}'; known: {', '.join(BLANKS)}")
            out.append(key)
        return out

    @model_validator(mode="after")
    def _check(self):
        if self.units_order == "youngest_first":
            self.units = list(reversed(self.units))
            self.units_order = "oldest_first"
        if self.distance_unit == "map_cm" and not self.map_scale:
            raise ValueError("distances in 'map_cm' need 'map_scale' (e.g. 50000 for 1:50 000)")
        if (self.dem is not None or self.map is not None) and self.line is None:
            raise ValueError("a DEM or a map needs the 'line' of section (start and end on the map)")
        names = [u.name for u in self.units]
        if len(set(names)) != len(names):
            raise ValueError("two units have the same name")
        known = set(names)
        if (self.contacts or self.dykes or self.bodies) and not names:
            raise ValueError("contacts, dykes and bodies need 'units', listed from the oldest to the youngest")
        for c in self.contacts:
            if known and c.base_of not in known:
                raise ValueError(f"contact at {c.x}: unit '{c.base_of}' is not in 'units'")
            if c.base_of == names[0]:
                raise ValueError(f"contact at {c.x}: '{c.base_of}' is the oldest unit, it has no base in the section")
        for d in self.dykes:
            if d.unit not in known:
                raise ValueError(f"dyke at {d.x}: unit '{d.unit}' is not in 'units'")
        for b in self.bodies:
            if b.unit not in known:
                raise ValueError(f"body: unit '{b.unit}' is not in 'units'")
        if len(self.profile) == 1:
            raise ValueError("a profile needs at least two points")
        xs = [p.x for p in self.profile]
        if any(b <= a for a, b in zip(xs, xs[1:])):
            raise ValueError("the profile distances must grow from the start to the end of the line")
        return self

    def blanks(self) -> Tuple[str, ...]:
        if not self.statement:
            return ()
        if self.blank is not None:
            return tuple(self.blank)
        return ()  # the default depends on the level reached, decided by the engine
