"""Specification of the ``wiring_diagram`` tool: the circuits of a dwelling, drawn in three ways."""

from typing import Annotated, Any, Dict, List, Literal, Optional, Union

from pydantic import Field, model_validator

from .._chem import aliases
from .._installation import HouseSpec, kind_of, standard_of

CIRCUITS = {
    "simple": "single_switch", "one_way": "single_switch", "simple_allumage": "single_switch", "switch": "single_switch", "one_way_switch":
    "single_switch", "single": "single_switch", "double": "double_switch", "double_allumage": "double_switch", "two_gang": "double_switch",
    "va_et_vient": "two_way", "vaetvient": "two_way", "two_way_switching": "two_way", "2_way": "two_way", "three_way": "two_way", "staircase": "two_way",
    "permutateur": "intermediate", "intermediate_switching": "intermediate", "intermediate_switch": "intermediate", "3_way": "intermediate",
    "va_et_vient_permutateur": "intermediate", "four_way": "intermediate", "telerupteur": "impulse_relay", "télérupteur": "impulse_relay",
    "latching_relay": "impulse_relay", "push_buttons": "impulse_relay", "minuterie": "timer", "staircase_timer": "timer", "prises": "sockets",
    "socket": "sockets", "socket_circuit": "sockets", "prise_commandee": "switched_sockets", "prise_commandée": "switched_sockets",
    "switched_socket": "switched_sockets",
}
VIEWS = {"multifilaire": "multi_line", "multiline": "multi_line", "wiring": "multi_line", "cablage": "multi_line", "câblage": "multi_line",
         "unifilaire": "single_line", "one_line": "single_line", "singleline": "single_line", "developpe": "developed", "développé": "developed",
         "schematic": "developed", "circuit": "developed", "ladder": "developed", "developed_view": "developed"}


def _word(value: Any, names: Dict[str, str]) -> Any:
    if not isinstance(value, str):
        return value
    key = value.strip().lower().replace("-", "_").replace(" ", "_")
    return names.get(key, key)


class WiringDiagramSpec(HouseSpec):
    """A circuit of a dwelling."""

    units_of = {"rating": "A", "section": "mm2", "lamp_power": "W", "voltage": "V"}

    circuit: Literal["single_switch", "double_switch", "two_way", "intermediate", "impulse_relay", "timer", "sockets", "switched_sockets"] = Field(
        ..., description="single_switch; double_switch (two lamps, one switch with two keys); two_way (one lamp from two places); intermediate "
                         "(from three places or more); impulse_relay (push buttons); timer (push buttons, the light goes out by itself); sockets; "
                         "switched_sockets.")
    view: Literal["multi_line", "single_line", "developed"] = Field("multi_line", description=(
        "multi_line: every conductor; single_line: one line with the number of conductors; developed: the principle, between phase and neutral."))
    mirror: bool = Field(False, description="The supply on the right, the lamps on the left.")
    orientation: Literal["horizontal", "vertical"] = Field("horizontal", description=(
        "vertical: the developed diagram from top to bottom, the phase above and the neutral below."))
    lamps: Union[int, List[int]] = Field(1, description="Number of lamps in parallel; for a double switch, a list: lamps of each key.")
    sockets: int = Field(3, ge=1, le=8)
    switches: Optional[int] = Field(None, ge=1, le=6, description="Places of control: 3 and more for 'intermediate', push buttons of a relay.")
    state: Optional[List[Union[int, bool]]] = Field(None, max_length=6, description=(
        "Position of each switch, 0 or 1: the live path is drawn thicker and the lamps that are on are filled. For a relay, one value: its contact."))
    rating: Optional[float] = Field(None, gt=0, le=125, description="Breaker, in A; the standard's when omitted.")
    section: Optional[float] = Field(None, gt=0, le=35, description="Copper section, in mm2; the standard's when omitted.")
    lamp_power: Optional[float] = Field(None, gt=0, description="Power of a lamp, in W: the current is computed.")
    voltage: float = Field(230.0, gt=0, le=1000, description="In V.")
    show_ratings: bool = Field(True, description="The breaker and the section written.")
    show_names: bool = Field(True, description="The names of the devices under their references.")
    show_conductors: bool = Field(True, description="The names of the conductors: phase, neutral, earth, travellers.")
    earth: bool = Field(True, description="The protective conductor.")
    width: float = Field(14.0, ge=6, le=30, description="Width of the figure, in cm.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        data = aliases(data, {"type": "circuit", "scene": "circuit", "kind": "circuit", "positions": "state", "buttons": "switches", "push_buttons":
                              "switches", "places": "switches", "norm": "standard", "norme": "standard", "breaker": "rating", "cable": "section",
                              "U": "voltage", "P": "lamp_power", "power": "lamp_power", "reversed": "mirror", "schema": "view", "representation": "view"})
        if isinstance(data, dict):
            if isinstance(data.get("circuit"), dict):
                inner = data.pop("circuit")
                data = {**{k: v for k, v in aliases(inner, {"type": "circuit"}).items()}, **data}
            data["circuit"] = _word(data.get("circuit"), CIRCUITS)
            if "view" in data:
                data["view"] = _word(data["view"], VIEWS)
            if "standard" in data:
                data["standard"] = standard_of(data["standard"])
        return data

    @model_validator(mode="after")
    def _sizes(self) -> "WiringDiagramSpec":
        if self.orientation == "vertical" and self.view != "developed":
            raise ValueError("orientation 'vertical' is for the 'developed' view; 'mirror' turns the others the other way round")
        n = self.lamps if isinstance(self.lamps, list) else [self.lamps]
        if self.circuit == "double_switch":
            n = n if len(n) == 2 else [n[0], n[0]]
        elif len(n) != 1:
            raise ValueError("a list of lamps is for a double switch: one number for each of its two keys")
        if any(q < 1 for q in n) or sum(n) > 8:
            raise ValueError("1 to 8 lamps can be drawn")
        if self.circuit == "intermediate" and self.switches is not None and self.switches < 3:
            raise ValueError("two places need two two-way switches ('two_way'); an intermediate switch comes with the third place")
        if self.circuit in ("two_way", "single_switch", "double_switch") and self.switches not in (None, {"two_way": 2}.get(self.circuit, 1)):
            raise ValueError(f"'{self.circuit}' has {2 if self.circuit == 'two_way' else 1} switch(es); for more places use 'intermediate' (switches) or "
                             "'impulse_relay' (push buttons)")
        if self.state is not None:
            if any(int(x) not in (0, 1) for x in self.state):
                raise ValueError("the position of a switch is 0 or 1")
            wanted = self.controls()
            if self.circuit == "sockets":
                raise ValueError("a circuit of sockets has no switch: leave 'state' out")
            if len(self.state) != wanted:
                raise ValueError(f"'state' needs {wanted} value(s) here, one for each position; {len(self.state)} given")
        return self

    def lamp_groups(self) -> List[int]:
        n = self.lamps if isinstance(self.lamps, list) else [self.lamps]
        return (n if len(n) == 2 else [n[0], n[0]]) if self.circuit == "double_switch" else [n[0]]

    def places(self) -> int:
        """How many switches or push buttons."""
        if self.circuit == "intermediate":
            return self.switches or 3
        if self.circuit in ("impulse_relay", "timer"):
            return self.switches or 2
        return {"two_way": 2, "sockets": 0}.get(self.circuit, 1)

    def controls(self) -> int:
        """How many positions describe a state."""
        return {"double_switch": 2, "impulse_relay": 1, "timer": 1, "sockets": 0}.get(self.circuit, self.places())


__all__ = ["Annotated", "WiringDiagramSpec", "kind_of"]
