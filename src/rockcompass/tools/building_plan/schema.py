"""Specification of the ``building_plan`` tool.

A building is described by rectangular rooms, given by the coordinates of the
axes of their walls (in metres, y towards the north, the top of the sheet),
and by openings (doors, windows) placed on a side of a room. The engine
deduces the exterior walls and the partitions, the chained dimensions, the
floor areas, the wall lengths and the quantities.
"""

from typing import List, Literal, Optional

from pydantic import Field, field_validator, model_validator

from .._base import Spec

MAX_ROOMS = 16
MAX_OPENINGS = 40
CORNER_CLEARANCE = 0.10    # m kept between an opening and the axis of the perpendicular wall
_BAD = "\\{}%#&~$"

_SIDE_ALIASES = {"n": "north", "s": "south", "e": "east", "w": "west", "top": "north", "bottom": "south",
                 "right": "east", "left": "west", "nord": "north", "sud": "south", "est": "east", "ouest": "west"}
_TYPE_ALIASES = {"porte": "door", "fenetre": "window", "porte_fenetre": "french_window", "patio_door": "french_window",
                 "glazed_door": "french_window", "doors": "door", "windows": "window"}
_HINGE_ALIASES = {"gauche": "left", "droite": "right"}
_FIGURE_ALIASES = {"floor_plan": "plan", "fondations": "foundations", "foundation": "foundations",
                   "foundation_plan": "foundations"}


def _key(value) -> str:
    return str(value or "").strip().lower().replace(" ", "_").replace("-", "_")


def _check_name(value: str, what: str) -> str:
    value = str(value).strip()
    if not value:
        raise ValueError(f"{what} cannot be empty")
    if any(ch in value for ch in _BAD):
        raise ValueError(f"{what} cannot contain \\ {{ }} % # & ~ $")
    return value


class Room(Spec):
    name: str = Field(..., max_length=24, description="Room name, unique: 'Living room', 'Bedroom 1'.")
    x0: float = Field(..., ge=0, le=100, description="x of the axis of the left (west) wall, m.")
    y0: float = Field(..., ge=0, le=100, description="y of the axis of the bottom (south) wall, m.")
    x1: float = Field(..., gt=0, le=100, description="x of the axis of the right (east) wall, m.")
    y1: float = Field(..., gt=0, le=100, description="y of the axis of the top (north) wall, m.")

    @field_validator("name")
    @classmethod
    def _name(cls, value):
        return _check_name(value, "a room name")

    @model_validator(mode="after")
    def _order(self):
        if self.x1 - self.x0 < 0.8 or self.y1 - self.y0 < 0.8:
            raise ValueError(f"room '{self.name}': x1 must exceed x0 and y1 exceed y0 by 0.80 m at least")
        return self


class Opening(Spec):
    room: str = Field(..., description="Name of the room whose side carries the opening.")
    side: Literal["north", "south", "east", "west"] = Field(..., description="Side of the room; north is the "
                                                                              "top of the plan.")
    position: float = Field(..., ge=0, description="Distance (m), along the wall axis, from the room's left "
                                                   "corner (north and south sides) or bottom corner (east and west "
                                                   "sides) to the edge of the opening.")
    width: float = Field(..., gt=0.3, le=6, description="Opening width (m).")
    type: Literal["door", "window", "french_window"] = Field("door", description="A door (with its swing), a "
                                                                                  "window, or a glazed door.")
    hinge: Literal["left", "right"] = Field("left", description="Door hinge, seen from the room's left or bottom "
                                                                "corner: the end of the opening nearer to it "
                                                                "(left) or farther (right).")
    opens_inside: bool = Field(True, description="A door opens into the room that carries it.")
    sill: float = Field(1.0, ge=0, le=2.5, description="Window: sill height (m).")
    height: Optional[float] = Field(None, gt=0.3, le=3, description="Opening height (m) for the quantities; "
                                                                    "default 2.10 for a door, 1.20 for a window, "
                                                                    "2.20 for a french window.")

    @field_validator("room")
    @classmethod
    def _room(cls, value):
        return _check_name(value, "the room of an opening")

    @field_validator("side", mode="before")
    @classmethod
    def _side(cls, value):
        return _SIDE_ALIASES.get(_key(value), _key(value))

    @field_validator("type", mode="before")
    @classmethod
    def _type(cls, value):
        return _TYPE_ALIASES.get(_key(value), _key(value))

    @field_validator("hinge", mode="before")
    @classmethod
    def _hinge(cls, value):
        return _HINGE_ALIASES.get(_key(value), _key(value))


class PlanShow(Spec):
    dimensions: bool = Field(True, description="Chained dimensions at the wall axes and the overall dimensions.")
    room_names: bool = Field(True, description="Room names.")
    areas: bool = Field(True, description="Floor areas written in the rooms; false when the student computes them.")
    opening_widths: bool = Field(False, description="The width of every opening written beside it.")
    north: bool = Field(True, description="North arrow.")


class BuildingPlanSpec(Spec):
    figure: Literal["plan", "foundations"] = Field("plan", description="Floor plan, or foundation plan (strip "
                                                                       "footings under the walls).")
    title: Optional[str] = Field(None, max_length=80)
    rooms: List[Room] = Field(..., min_length=1, max_length=MAX_ROOMS)
    openings: List[Opening] = Field(default_factory=list, max_length=MAX_OPENINGS)
    exterior_wall: float = Field(0.20, ge=0.1, le=0.6, description="Thickness of the exterior walls (m).")
    interior_wall: float = Field(0.15, ge=0.05, le=0.4, description="Thickness of the partitions (m).")
    wall_height: float = Field(3.0, gt=2, le=6, description="Storey height (m), for the wall quantities.")
    footing_width: float = Field(0.60, ge=0.3, le=2, description="Foundations: width of the strip footings (m).")
    footing_depth: float = Field(0.30, ge=0.15, le=1.5, description="Foundations: depth of the strip footings (m).")
    show: PlanShow = Field(default_factory=PlanShow)
    decimal_sign: Literal[".", ","] = Field(".", description="Decimal sign of the numbers on the figure.")

    @field_validator("figure", mode="before")
    @classmethod
    def _figure(cls, value):
        return _FIGURE_ALIASES.get(_key(value), _key(value))

    @field_validator("title")
    @classmethod
    def _title(cls, value):
        if value is not None and any(ch in value for ch in _BAD):
            raise ValueError("the title cannot contain \\ { } % # & ~ $")
        return value

    @model_validator(mode="after")
    def _check(self):
        names = [r.name for r in self.rooms]
        if len(set(names)) != len(names):
            raise ValueError("two rooms have the same name")
        if self.interior_wall > self.exterior_wall:
            raise ValueError("the partitions cannot be thicker than the exterior walls")
        for i, a in enumerate(self.rooms):
            for b in self.rooms[i + 1:]:
                if min(a.x1, b.x1) - max(a.x0, b.x0) > 1e-6 and min(a.y1, b.y1) - max(a.y0, b.y0) > 1e-6:
                    raise ValueError(f"rooms '{a.name}' and '{b.name}' overlap")
        by_name = {r.name: r for r in self.rooms}
        placed = {}
        for o in self.openings:
            r = by_name.get(o.room)
            if r is None:
                raise ValueError(f"an opening is on an unknown room '{o.room}'; the rooms are {names}")
            length = (r.x1 - r.x0) if o.side in ("north", "south") else (r.y1 - r.y0)
            if o.position < CORNER_CLEARANCE or o.position + o.width > length - CORNER_CLEARANCE + 1e-9:
                raise ValueError(f"opening of '{o.room}' on the {o.side} side: it must lie on the wall "
                                 f"({length:.2f} m long), at least {CORNER_CLEARANCE:.2f} m from each corner")
            if o.side in ("north", "south"):
                key = ("h", round(r.y0 if o.side == "south" else r.y1, 6))
                span = (r.x0 + o.position, r.x0 + o.position + o.width)
            else:
                key = ("v", round(r.x0 if o.side == "west" else r.x1, 6))
                span = (r.y0 + o.position, r.y0 + o.position + o.width)
            for other in placed.get(key, []):
                if min(span[1], other[1]) - max(span[0], other[0]) > -0.05:
                    raise ValueError(f"two openings overlap on the {o.side} wall of '{o.room}'")
            placed.setdefault(key, []).append(span)
        return self
