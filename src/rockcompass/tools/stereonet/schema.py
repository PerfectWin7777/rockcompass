"""Specification of the ``stereonet`` tool (stereographic projection of structural data).

Planes and lines measured in the field are drawn on a Schmidt (equal-area) or
Wulff (equal-angle) net, lower hemisphere by default: planes as great circles
and poles, lines as points. The tool computes the poles, the lines of
intersection of pairs of planes and the angles between them, and, for a set
of measurements, the mean orientation with its Fisher statistics, the best-fit
girdle with its axis (the fold axis of a pi diagram) and density contours.

Orientations follow the usual geological conventions: azimuths are measured
clockwise from north (0 to 360), dips and plunges downwards from the
horizontal (0 to 90). A plane is written ``"120/30"`` (dip direction, then
dip) unless ``notation`` says ``"strike/dip"`` (right-hand rule), and can
always be given as ``"N30E/40SE"`` (strike, dip and the side it dips to). A
line is written ``"120/30"`` (trend, then plunge).
"""

import re
from typing import List, Literal, Optional, Union

from pydantic import Field, field_validator, model_validator

from .._base import FigureSpec, Spec

COLORS = {
    "black": "black!85", "blue": "blue!70!black", "red": "red!75!black", "green": "green!50!black",
    "orange": "orange!90!black", "purple": "violet!75!black", "teal": "teal!80!black",
    "brown": "brown!80!black", "magenta": "magenta!70!black", "gray": "gray!70!black",
}
PALETTE = ("blue", "red", "green", "orange", "purple", "teal", "brown", "magenta")
MARKERS = ("dot", "square", "triangle", "diamond", "circle", "cross")
MAX_PLANES = 24
MAX_LINES = 24
MAX_VALUES = 600

_COLOR_ALIASES = {"grey": "gray", "bleu": "blue", "rouge": "red", "vert": "green", "violet": "purple",
                  "marron": "brown", "gris": "gray", "noir": "black"}
_NET_ALIASES = {"equal_area": "schmidt", "equal-area": "schmidt", "lambert": "schmidt", "schmidt_net": "schmidt",
                "equal_angle": "wulff", "equal-angle": "wulff", "stereographic": "wulff", "wulff_net": "wulff"}
_NOTATION_ALIASES = {"dip_direction": "dip_direction/dip", "dipdir/dip": "dip_direction/dip",
                     "dip direction/dip": "dip_direction/dip", "dd/dip": "dip_direction/dip",
                     "strike": "strike/dip", "rhr": "strike/dip", "right_hand_rule": "strike/dip",
                     "strike_dip": "strike/dip"}
_QUADRANT = re.compile(r"^([NS])\s*(\d+(?:\.\d+)?)?\s*([EW])?$")
_SIDES = {"N": 0, "NE": 45, "E": 90, "SE": 135, "S": 180, "SW": 225, "W": 270, "NW": 315,
          "NNE": 22.5, "ENE": 67.5, "ESE": 112.5, "SSE": 157.5, "SSW": 202.5, "WSW": 247.5, "WNW": 292.5,
          "NNW": 337.5}
_PAIR = re.compile(r"^\s*([NSEW0-9.\s]+?)\s*[/,;\s]\s*(\d+(?:\.\d+)?)\s*([NSEW]{1,3})?\s*$", re.I)


def parse_color(value):
    if value is None:
        return None
    key = _COLOR_ALIASES.get(str(value).strip().lower(), str(value).strip().lower())
    if key not in COLORS:
        raise ValueError(f"unknown colour '{value}' (use {', '.join(COLORS)})")
    return key


def parse_azimuth(value) -> float:
    """An azimuth in degrees from a number, ``"045"``, ``"N45E"``, ``"S30W"`` or a compass point."""
    if isinstance(value, bool):
        raise ValueError(f"'{value}' is not an azimuth")
    if isinstance(value, (int, float)):
        az = float(value)
    else:
        text = str(value).strip().upper().replace(" ", "").replace("°", "")
        if not text:
            raise ValueError("empty azimuth")
        try:
            az = float(text)
        except ValueError:
            if text in _SIDES:
                az = float(_SIDES[text])
            else:
                m = _QUADRANT.match(text)
                if not m or m.group(2) is None or m.group(3) is None:
                    raise ValueError(f"'{value}' is not an azimuth (write 120 or N60E)") from None
                angle = float(m.group(2))
                if angle > 90:
                    raise ValueError(f"'{value}': a quadrant angle is at most 90 degrees") from None
                az = {("N", "E"): angle, ("S", "E"): 180 - angle, ("S", "W"): 180 + angle,
                      ("N", "W"): 360 - angle}[(m.group(1), m.group(3))]
    if not -360 <= az <= 720:
        raise ValueError(f"azimuth {az} is out of range (0 to 360)")
    return az % 360.0


def _dip(value, what="dip") -> float:
    v = float(value)
    if not 0 <= v <= 90:
        raise ValueError(f"{what} {v} is out of range (0 to 90)")
    return v


def dip_direction_from_side(strike: float, side: str) -> float:
    """The dip direction of a plane of given strike that dips towards a compass side such as ``SE``."""
    key = str(side).strip().upper()
    if key not in _SIDES:
        raise ValueError(f"'{side}' is not a compass side (use N, NE, E, SE, S, SW, W or NW)")
    target = _SIDES[key]
    candidates = [(strike + 90) % 360, (strike - 90) % 360]

    def gap(a):
        d = abs(a - target) % 360
        return min(d, 360 - d)

    best = min(candidates, key=gap)
    if abs(gap(candidates[0]) - gap(candidates[1])) < 1e-9:
        raise ValueError(f"a plane striking {strike:g} cannot dip towards {key}")
    return best


def parse_plane_text(text: str, notation: str) -> dict:
    m = _PAIR.match(str(text))
    if not m:
        raise ValueError(f"'{text}' is not a plane (write 120/30, or N30E/40SE)")
    first, dip, side = m.group(1), _dip(m.group(2)), m.group(3)
    az = parse_azimuth(first)
    if side:
        return {"dip_direction": dip_direction_from_side(az, side), "dip": dip}
    if notation == "strike/dip":
        return {"dip_direction": (az + 90) % 360, "dip": dip}
    return {"dip_direction": az, "dip": dip}


def parse_line_text(text: str) -> dict:
    m = _PAIR.match(str(text))
    if not m or m.group(3):
        raise ValueError(f"'{text}' is not a line (write trend/plunge, e.g. 120/30)")
    return {"trend": parse_azimuth(m.group(1)), "plunge": _dip(m.group(2), "plunge")}


def _plane_dict(value, notation: str) -> dict:
    if isinstance(value, str):
        return parse_plane_text(value, notation)
    if isinstance(value, (list, tuple)):
        if len(value) != 2:
            raise ValueError(f"{list(value)} is not a plane (give two numbers)")
        first = parse_azimuth(value[0])
        if notation == "strike/dip":
            return {"dip_direction": (first + 90) % 360, "dip": _dip(value[1])}
        return {"dip_direction": first, "dip": _dip(value[1])}
    if isinstance(value, dict):
        data = dict(value)
        for alias in ("dipdir", "dip_dir", "dd", "azimuth", "dip_azimuth"):
            if alias in data and "dip_direction" not in data:
                data["dip_direction"] = data.pop(alias)
        if "name" in data and "label" not in data:
            data["label"] = data.pop("name")
        if "orientation" in data:
            parsed = parse_plane_text(data.pop("orientation"), notation)
            data.update(parsed)
        if "strike" in data:
            strike = parse_azimuth(data.pop("strike"))
            side = data.pop("dip_side", None) or data.pop("dips_to", None)
            if "dip_direction" in data:
                raise ValueError("give either a strike or a dip direction, not both")
            data["dip_direction"] = (dip_direction_from_side(strike, side) if side else (strike + 90) % 360)
        if "dip_direction" in data:
            data["dip_direction"] = parse_azimuth(data["dip_direction"])
        return data
    raise ValueError(f"{value!r} is not a plane")


def _line_dict(value) -> dict:
    if isinstance(value, str):
        return parse_line_text(value)
    if isinstance(value, (list, tuple)):
        if len(value) != 2:
            raise ValueError(f"{list(value)} is not a line (give trend and plunge)")
        return {"trend": parse_azimuth(value[0]), "plunge": _dip(value[1], "plunge")}
    if isinstance(value, dict):
        data = dict(value)
        for alias in ("azimuth", "direction", "plunge_direction"):
            if alias in data and "trend" not in data:
                data["trend"] = data.pop(alias)
        if "name" in data and "label" not in data:
            data["label"] = data.pop("name")
        if "orientation" in data:
            data.update(parse_line_text(data.pop("orientation")))
        if "trend" in data:
            data["trend"] = parse_azimuth(data["trend"])
        return data
    raise ValueError(f"{value!r} is not a line")


class Plane(Spec):
    """A plane (bedding, foliation, fault, joint...) drawn as a great circle and/or its pole."""

    dip_direction: float = Field(..., ge=0, lt=360, description="Azimuth of the dip, degrees clockwise from north.")
    dip: float = Field(..., ge=0, le=90, description="Dip, degrees down from the horizontal.")
    label: Optional[str] = Field(None, max_length=24, description="Short name, e.g. 'S0' or 'F1'.")
    color: Optional[str] = Field(None, description=f"One of {', '.join(COLORS)}.")
    draw: Optional[Literal["great_circle", "pole", "both"]] = Field(
        None, description="What to draw; by default the spec's 'plane_style'.")

    @field_validator("color", mode="before")
    @classmethod
    def _color(cls, value):
        return parse_color(value)

    @field_validator("draw", mode="before")
    @classmethod
    def _draw(cls, value):
        aliases = {"circle": "great_circle", "plane": "great_circle", "cyclographic": "great_circle",
                   "trace": "great_circle", "point": "pole", "poles": "pole", "all": "both"}
        return aliases.get(str(value).lower(), value) if value is not None else None


class Line(Spec):
    """A line (lineation, fold axis, striation...) drawn as a point."""

    trend: float = Field(..., ge=0, lt=360, description="Azimuth of the plunge, degrees clockwise from north.")
    plunge: float = Field(..., ge=0, le=90, description="Plunge, degrees down from the horizontal.")
    label: Optional[str] = Field(None, max_length=24, description="Short name, e.g. 'L1'.")
    color: Optional[str] = Field(None, description=f"One of {', '.join(COLORS)}.")

    @field_validator("color", mode="before")
    @classmethod
    def _color(cls, value):
        return parse_color(value)


class Dataset(Spec):
    """A set of measurements plotted as points, with statistics and density contours."""

    kind: Literal["planes", "lines"] = Field("planes", description="'planes': the poles are plotted; "
                                                                   "'lines': the lines themselves.")
    values: List[Union[str, List[Union[float, str]], dict]] = Field(
        ..., min_length=1, max_length=MAX_VALUES, description="The measurements, as '120/30' or [120, 30].")
    label: Optional[str] = Field(None, max_length=40, description="Name shown in the legend, e.g. 'Bedding'.")
    color: Optional[str] = Field(None, description=f"One of {', '.join(COLORS)}.")
    marker: Literal["dot", "square", "triangle", "diamond", "circle", "cross"] = "dot"
    points: bool = Field(True, description="Draw the measurements.")
    contours: bool = Field(False, description="Draw density contours (exponential Kamb method).")
    levels: Optional[List[float]] = Field(None, max_length=10, description="Contour levels in multiples of a "
                                                                          "uniform distribution; chosen if omitted.")
    mean: bool = Field(False, description="Mark the mean orientation (and the mean plane for poles).")
    cone: bool = Field(False, description="Draw the 95 % cone of confidence around the mean.")
    girdle: bool = Field(False, description="Draw the best-fit great circle and its axis (pi diagram).")

    @field_validator("color", mode="before")
    @classmethod
    def _color(cls, value):
        return parse_color(value)

    @field_validator("kind", mode="before")
    @classmethod
    def _kind(cls, value):
        aliases = {"plane": "planes", "poles": "planes", "pole": "planes", "line": "lines",
                   "lineations": "lines", "lineation": "lines", "axes": "lines"}
        return aliases.get(str(value).lower(), value)

    @field_validator("marker", mode="before")
    @classmethod
    def _marker(cls, value):
        aliases = {"point": "dot", "disc": "dot", "ring": "circle", "plus": "cross", "x": "cross"}
        return aliases.get(str(value).lower(), value)

    @model_validator(mode="after")
    def _check_values(self):
        keys = ("trend", "plunge") if self.kind == "lines" else ("dip_direction", "dip")
        clean = []
        for i, v in enumerate(self.values):
            if not isinstance(v, dict) or any(k not in v for k in keys):
                raise ValueError(f"values[{i}]: write '120/30' or [120, 30]")
            extra = set(v) - set(keys)
            if extra:
                raise ValueError(f"values[{i}]: unknown field(s) {', '.join(sorted(extra))}")
            az, dip = parse_azimuth(v[keys[0]]), _dip(v[keys[1]], keys[1])
            clean.append({keys[0]: az, keys[1]: dip})
        self.values = clean
        return self

    @field_validator("levels")
    @classmethod
    def _levels(cls, value):
        if value is not None:
            if any(v <= 0 for v in value):
                raise ValueError("contour levels are positive")
            value = sorted(set(value))
        return value


class StereonetShow(Spec):
    """Parts of the figure that can be hidden."""

    grid: bool = Field(True, description="The net: great and small circles every 'grid_step' degrees.")
    labels: bool = Field(True, description="Labels of the planes, lines and computed elements.")
    ticks: bool = Field(True, description="Ticks every 10 degrees around the primitive circle.")
    azimuths: bool = Field(False, description="Azimuth values every 30 degrees around the primitive circle.")
    table: bool = Field(True, description="The table of measurements and results beside the net.")
    legend: bool = Field(True, description="The legend of the datasets and contours.")
    center: bool = Field(True, description="A small cross at the centre.")


class StereonetSpec(FigureSpec):
    """A stereographic projection of planes and lines."""

    title: Optional[str] = Field(None, max_length=80)
    net: Literal["schmidt", "wulff"] = Field("schmidt", description="'schmidt' (equal-area) or 'wulff' "
                                                                   "(equal-angle).")
    hemisphere: Literal["lower", "upper"] = "lower"
    notation: Literal["dip_direction/dip", "strike/dip"] = Field(
        "dip_direction/dip", description="How plane strings such as '120/30' are read; 'strike/dip' uses the "
                                         "right-hand rule.")
    planes: List[Plane] = Field(default_factory=list, max_length=MAX_PLANES)
    lines: List[Line] = Field(default_factory=list, max_length=MAX_LINES)
    datasets: List[Dataset] = Field(default_factory=list, max_length=4)
    plane_style: Literal["great_circle", "pole", "both"] = Field(
        "great_circle", description="Default drawing of the planes.")
    intersections: Union[bool, List[List[str]]] = Field(
        False, description="true: the lines of intersection of every pair of planes; or a list of pairs of "
                           "plane labels, e.g. [['S0', 'S1']].")
    statement: bool = Field(False, description="An exercise: the empty net and the table of measurements, "
                                               "with blanks for the results.")
    grid_step: Literal[2, 5, 10] = Field(10, description="Degrees between the lines of the net.")
    radius: float = Field(4.5, ge=2.5, le=8, description="Radius of the net in cm.")
    show: StereonetShow = Field(default_factory=StereonetShow)

    @model_validator(mode="before")
    @classmethod
    def _read_orientations(cls, data):
        if not isinstance(data, dict):
            return data
        data = dict(data)
        for alias, field in (("stereonet", "net"), ("projection", "net"), ("planes_notation", "notation"),
                             ("structures", "planes"), ("lineations", "lines"), ("data", "datasets")):
            if alias in data and field not in data:
                data[field] = data.pop(alias)
        if isinstance(data.get("net"), str):
            key = data["net"].strip().lower()
            data["net"] = _NET_ALIASES.get(key, key)
        if isinstance(data.get("notation"), str):
            key = data["notation"].strip().lower()
            data["notation"] = _NOTATION_ALIASES.get(key, key)
        notation = data.get("notation", "dip_direction/dip")
        if isinstance(data.get("planes"), list):
            data["planes"] = [_plane_dict(p, notation) for p in data["planes"]]
        if isinstance(data.get("lines"), list):
            data["lines"] = [_line_dict(p) for p in data["lines"]]
        if isinstance(data.get("datasets"), dict):
            data["datasets"] = [data["datasets"]]
        if isinstance(data.get("datasets"), list):
            sets = []
            for d in data["datasets"]:
                if isinstance(d, dict) and isinstance(d.get("values"), list):
                    d = dict(d)
                    kind = str(d.get("kind", "planes")).lower()
                    is_line = kind in ("lines", "line", "lineations", "lineation", "axes")
                    d["values"] = [_line_dict(v) if is_line else _plane_dict(v, notation) for v in d["values"]]
                sets.append(d)
            data["datasets"] = sets
        return data

    @model_validator(mode="after")
    def _check(self):
        labels = [p.label for p in self.planes if p.label]
        if len(set(labels)) != len(labels):
            raise ValueError("two planes have the same label")
        if isinstance(self.intersections, list):
            known = set(labels)
            for pair in self.intersections:
                if len(pair) != 2 or pair[0] == pair[1]:
                    raise ValueError(f"an intersection is a pair of two different plane labels, not {pair}")
                for name in pair:
                    if name not in known:
                        raise ValueError(f"no plane is labelled '{name}' (labels: {', '.join(labels) or 'none'})")
            if len(self.intersections) > 15:
                raise ValueError("at most 15 intersections")
        elif self.intersections and len(self.planes) > 6:
            raise ValueError("'intersections': true needs 6 planes at most; list the pairs instead")
        if sum(1 for d in self.datasets if d.contours) > 1:
            raise ValueError("only one dataset can have density contours")
        for d in self.datasets:
            if d.contours and len(d.values) < 3:
                raise ValueError("density contours need at least 3 measurements")
            if (d.mean or d.cone) and len(d.values) < 2:
                raise ValueError("a mean needs at least 2 measurements")
            if d.girdle and len(d.values) < 3:
                raise ValueError("a girdle needs at least 3 measurements")
        return self
