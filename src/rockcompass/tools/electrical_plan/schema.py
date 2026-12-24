"""Specification of the ``electrical_plan`` tool: lights, switches and sockets on the plan of a dwelling."""

from typing import Annotated, Any, Dict, List, Literal, Optional, Union

from pydantic import Field, ValidationError, field_validator, model_validator

from ..building_plan.schema import _SIDE_ALIASES, BuildingPlanSpec, Opening, Room, _key
from .._base import Spec
from .._chem import aliases
from .._installation import HouseSpec, standard_of

Kind = Literal["light", "wall_light", "switch", "two_way_switch", "double_switch", "intermediate_switch", "two_pole_switch", "dimmer", "push_button",
               "socket", "double_socket", "cooker_socket", "data_socket", "television_socket", "board", "junction_box", "smoke_detector", "bell"]
KINDS = {
    "lampe": "light", "lampes": "light", "lamps": "light", "lamp": "light", "ceiling_light": "light", "dcl": "light", "point_lumineux": "light", "lights": "light", "luminaire": "light", "plafonnier": "light",
    "applique": "wall_light", "interrupteur": "switch", "single_switch": "switch", "simple_switch": "switch", "va_et_vient": "two_way_switch",
    "two_way": "two_way_switch", "interrupteur_double": "double_switch", "double": "double_switch", "permutateur": "intermediate_switch",
    "intermediate": "intermediate_switch", "variateur": "dimmer", "bouton_poussoir": "push_button", "prise": "socket", "prises": "socket",
    "sockets": "socket", "outlet": "socket", "power_socket": "socket", "prise_double": "double_socket", "double_outlet": "double_socket",
    "cooker": "cooker_socket", "prise_32a": "cooker_socket", "prise_cuisson": "cooker_socket", "rj45": "data_socket", "prise_rj45": "data_socket",
    "ethernet": "data_socket", "network_socket": "data_socket", "tv": "television_socket", "prise_tv": "television_socket", "tableau": "board",
    "consumer_unit": "board", "distribution_board": "board", "panel": "board", "boite_de_derivation": "junction_box", "smoke_alarm": "smoke_detector",
    "detecteur_de_fumee": "smoke_detector", "sonnette": "bell", "doorbell": "bell",
}
SWITCHES = ("switch", "two_way_switch", "double_switch", "intermediate_switch", "two_pole_switch", "dimmer", "push_button")
LIGHTS = ("light", "wall_light")
CEILING = ("light", "smoke_detector", "junction_box")
SOCKETS = ("socket", "double_socket", "cooker_socket")


def plan_kind(value: Any) -> Any:
    if not isinstance(value, str):
        return value
    key = _key(value).replace("é", "e").replace("î", "i").replace("'", "_")
    return KINDS.get(key, key)


class PlanRoom(Room):
    """A room, and the quick way to equip it: how many lights and sockets."""

    lights: int = Field(0, ge=0, le=6, description="Ceiling lights, spread and controlled by a switch at the door.")
    sockets: int = Field(0, ge=0, le=12, description="Sockets, spread along the walls.")
    switch: Optional[Kind] = Field("switch", description="The switch of the lights; 'two_way_switch' draws two; null for none.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        return aliases(data, {"light": "lights", "outlets": "sockets", "prises": "sockets", "interrupteur": "switch"})

    @field_validator("switch", mode="before")
    @classmethod
    def _switch(cls, value: Any) -> Any:
        return plan_kind(value)


class Device(Spec):
    """A device of the installation."""

    kind: Kind
    room: str = Field(..., max_length=24)
    side: Optional[Literal["north", "south", "east", "west"]] = Field(None, description="The wall that carries it; found when omitted: switches at the "
                                                                                          "door, sockets spread. North is the top of the plan.")
    position: Optional[float] = Field(None, ge=0, description="Distance (m) along the wall, from the left or the bottom corner of the room.")
    x: Optional[float] = Field(None, description="On the ceiling: x on the plan (m), like the walls; the middle when omitted.")
    y: Optional[float] = None
    count: int = Field(1, ge=1, le=12)
    ref: Optional[Annotated[str, Field(max_length=12)]] = Field(None, description="S1, E1, X1... when omitted.")
    controls: Optional[List[Annotated[str, Field(max_length=12)]]] = Field(None, description=(
        "Switch: the references of the lights it controls, those of its room when omitted; [] for none."))
    circuit: Optional[Annotated[str, Field(max_length=6)]] = Field(None, description="Number of its circuit, written beside it.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        data = aliases(data, {"type": "kind", "wall": "side", "name": "ref", "id": "ref", "reference": "ref", "lights": "controls", "quantity": "count"})
        if isinstance(data, dict):
            if isinstance(data.get("controls"), str):
                data["controls"] = [data["controls"]]
            if isinstance(data.get("circuit"), int):
                data["circuit"] = str(data["circuit"])
        return data

    @field_validator("kind", mode="before")
    @classmethod
    def _kind(cls, value: Any) -> Any:
        return plan_kind(value)

    @field_validator("side", mode="before")
    @classmethod
    def _side(cls, value: Any) -> Any:
        return None if value is None else _SIDE_ALIASES.get(_key(value), _key(value))


class ElectricalPlanSpec(HouseSpec):
    """The installation drawn on the plan of the dwelling."""

    rooms: List[PlanRoom] = Field(..., min_length=1, max_length=16, description="Rectangular rooms: name, x0, y0, x1, y1 in m, y towards the top.")
    openings: List[Opening] = Field(default_factory=list, max_length=40, description="Doors and windows: room, side, position, width, type.")
    devices: List[Device] = Field(default_factory=list, max_length=80)
    exterior_wall: float = Field(0.20, ge=0.1, le=0.6)
    interior_wall: float = Field(0.12, ge=0.05, le=0.4)
    show_links: bool = Field(True, description="Dashed lines from the switches to their lights.")
    show_references: bool = Field(True, description="S1, E1, X1... beside the devices.")
    show_room_names: bool = True
    legend: Union[bool, List[Kind]] = Field(True, description="The symbols used and their names; or the list of the symbols to explain, for a plan to complete.")
    dimensions: bool = Field(False, description="Dimensions of the rooms, in m.")
    width: float = Field(14.0, ge=6, le=30, description="Width of the plan, in cm.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        data = aliases(data, {"norm": "standard", "norme": "standard", "show_legend": "legend", "links": "show_links", "references": "show_references",
                              "equipment": "devices", "doors": "openings", "pieces": "rooms", "scene": "rooms"})
        if isinstance(data, dict):
            if "standard" in data:
                data["standard"] = standard_of(data["standard"])
            if isinstance(data.get("legend"), list):
                data["legend"] = [plan_kind(k) for k in data["legend"]]
        return data

    @model_validator(mode="after")
    def _check(self) -> "ElectricalPlanSpec":
        try:
            self.building()
        except ValidationError as exc:
            raise ValueError("; ".join(e["msg"].replace("Value error, ", "") for e in exc.errors())) from None
        by: Dict[str, PlanRoom] = {r.name: r for r in self.rooms}
        for d in self.devices:
            r = by.get(d.room)
            if r is None:
                raise ValueError(f"a {d.kind} is in an unknown room '{d.room}'; the rooms are {', '.join(by)}")
            if d.x is not None and not r.x0 < d.x < r.x1 or d.y is not None and not r.y0 < d.y < r.y1:
                raise ValueError(f"the {d.kind} of '{d.room}' is outside the room: x from {r.x0:g} to {r.x1:g} m, y from {r.y0:g} to {r.y1:g} m")
            if d.position is not None:
                if d.side is None:
                    raise ValueError(f"the {d.kind} of '{d.room}' has a position along a wall: give its 'side' (north, south, east or west)")
                length = r.x1 - r.x0 if d.side in ("north", "south") else r.y1 - r.y0
                if d.position > length:
                    raise ValueError(f"the {d.kind} of '{d.room}' is at {d.position:g} m on a wall of {length:g} m")
        from .engine import placed
        placed(self, 1.6)
        return self

    def building(self) -> BuildingPlanSpec:
        """The plan without its installation."""
        return BuildingPlanSpec(
            rooms=[Room(name=r.name, x0=r.x0, y0=r.y0, x1=r.x1, y1=r.y1) for r in self.rooms], openings=self.openings,
            exterior_wall=self.exterior_wall, interior_wall=min(self.interior_wall, self.exterior_wall),
            decimal_sign="," if self.comma else ".")
