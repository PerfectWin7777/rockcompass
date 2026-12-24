"""The circuit as a list of devices whose terminals share nets: what is connected, what is live, how many conductors go where."""

import itertools
from typing import Any, Dict, List, NamedTuple, Optional, Sequence, Set, Tuple

from .._installation import SOURCES, Circuit
from .schema import WiringDiagramSpec


class Device(NamedTuple):
    """A device: its reference, its kind, and the net of each terminal in the order they are drawn."""

    ref: str
    kind: str
    nets: Tuple[str, ...]


def devices(spec: WiringDiagramSpec) -> List[Device]:
    """The devices after the breaker, from left to right."""
    out: List[Device] = []
    earth = ("PE",) if spec.earth else ()

    def lamps(net: str, count: int) -> None:
        for _ in range(count):
            n = 1 + sum(d.kind == "lamp" for d in out)
            out.append(Device(f"E{n}", "lamp", (net, "N") + earth))

    groups = spec.lamp_groups()
    if spec.circuit == "sockets":
        out += [Device(f"X{k + 1}", "socket", ("L", "N") + earth) for k in range(spec.sockets)]
    elif spec.circuit in ("single_switch", "switched_sockets"):
        out.append(Device("S1", "switch", ("L", "R1")))
        if spec.circuit == "single_switch":
            lamps("R1", groups[0])
        else:
            out += [Device(f"X{k + 1}", "socket", ("R1", "N") + earth) for k in range(spec.sockets)]
    elif spec.circuit == "double_switch":
        out.append(Device("S1", "double_switch", ("R1", "L", "R2")))
        lamps("R1", groups[0])
        lamps("R2", groups[1])
    elif spec.circuit in ("two_way", "intermediate"):
        n = spec.places()
        out.append(Device("S1", "two_way_switch", ("T1", "L", "T2")))
        for k in range(n - 2):
            a = 2 * k + 1
            out.append(Device(f"S{k + 2}", "intermediate_switch", (f"T{a + 1}", f"T{a}", f"T{a + 2}", f"T{a + 3}")))
        a = 2 * (n - 2) + 1
        out.append(Device(f"S{n}", "two_way_switch", (f"T{a}", "R1", f"T{a + 1}")))
        lamps("R1", groups[0])
    else:
        out.append(Device("K1", "relay", ("L", "R1", "C", "N")))
        out += [Device(f"S{k + 1}", "push_button", ("L", "C")) for k in range(spec.places())]
        lamps("R1", groups[0])
    return out


def links(d: Device, position: int) -> List[Tuple[str, str]]:
    """The nets a switch joins in one of its positions."""
    if d.kind == "switch":
        return [(d.nets[0], d.nets[1])] if position else []
    if d.kind == "two_way_switch":
        return [(d.nets[1], d.nets[2 if position else 0])]
    if d.kind == "intermediate_switch":
        two, one, three, four = d.nets
        return [(one, four), (two, three)] if position else [(one, three), (two, four)]
    return []


def joined(spec: WiringDiagramSpec, state: Sequence[int]) -> List[Tuple[str, str]]:
    """Every pair of nets joined by the switches."""
    out: List[Tuple[str, str]] = []
    k = 0
    for d in devices(spec):
        if d.kind == "double_switch":
            out += [(d.nets[1], d.nets[0])] * bool(state[0]) + [(d.nets[1], d.nets[2])] * bool(state[1])
        elif d.kind == "relay":
            out += [(d.nets[0], d.nets[1])] * bool(state[0])
        elif d.kind in ("switch", "two_way_switch", "intermediate_switch"):
            out += links(d, int(state[k]))
            k += 1
    return out


def live(spec: WiringDiagramSpec, state: Sequence[int]) -> Set[str]:
    """The nets at the potential of the phase."""
    found = {"L"}
    pairs = joined(spec, state)
    while True:
        more = {b for a, b in pairs if a in found} | {a for a, b in pairs if b in found}
        if more <= found:
            return found
        found |= more


def lit(spec: WiringDiagramSpec, state: Sequence[int]) -> List[str]:
    """The references of the lamps that are on."""
    hot = live(spec, state)
    return [d.ref for d in devices(spec) if d.kind in ("lamp", "socket") and d.nets[0] in hot]


def rest(spec: WiringDiagramSpec) -> List[int]:
    """Positions with every lamp off."""
    n = spec.controls()
    for state in itertools.product((0, 1), repeat=n):
        if not lit(spec, state) or spec.circuit == "sockets":
            return list(state)
    return [0] * n


def protection(spec: WiringDiagramSpec) -> Tuple[Optional[float], Optional[float], Optional[Circuit]]:
    """Breaker, section and the standard's row for this circuit."""
    kind = {"sockets": "sockets", "switched_sockets": "switched_sockets"}.get(spec.circuit, "lighting")
    row = spec.table.get(kind) or (spec.table.get("sockets") if kind == "switched_sockets" else None)
    return spec.rating or (row.rating if row else None), spec.section or (row.section if row else None), row


def cuts(items: Sequence[Device], supply: Sequence[str]) -> List[int]:
    """Conductors on each stretch of the line drawn once: before the first device, then after each one but the last."""
    out = []
    for k in range(len(items)):
        after: Set[str] = {n for d in items[k:] for n in d.nets}
        before: Set[str] = {n for d in items[:k] for n in d.nets} | set(supply)
        out.append(len(after & before))
    return out


def facts(spec: WiringDiagramSpec) -> Dict[str, Any]:
    items = devices(spec)
    rating, section, row = protection(spec)
    out: Dict[str, Any] = {"circuit": spec.circuit, "devices": {d.ref: d.kind for d in items}, "standard": SOURCES[spec.standard]}
    if rating:
        out["breaker_A"] = rating
    if section:
        out["section_mm2"] = section
    out["conductors_at_each_device"] = {d.ref: len(set(d.nets)) for d in items}
    n = spec.controls()
    if n:
        names = {"double_switch": ["S1 left", "S1 right"], "impulse_relay": ["K1"], "timer": ["K1"]}.get(spec.circuit, [
            d.ref for d in items if d.kind in ("switch", "two_way_switch", "intermediate_switch")])
        out["truth_table"] = {"positions_of": names, "on": [{"positions": list(st), "lamps_on": lit(spec, st)} for st in itertools.product((0, 1), repeat=n)]
                              if n <= 4 else "more than four switches: any change of one of them changes the lamp"}
    if spec.state is not None:
        out["on"] = lit(spec, [int(x) for x in spec.state])
    count = sum(d.kind == "lamp" for d in items)
    if spec.lamp_power and count:
        out["current_A"] = round(count * spec.lamp_power / spec.voltage, 4)
        out["power_W"] = count * spec.lamp_power
    remarks = []
    if row and spec.rating and spec.rating > row.rating:
        remarks.append(f"{SOURCES[spec.standard]}: {row.rating:g} A at most for this circuit, {spec.rating:g} A given")
    if row and spec.section and spec.section < row.section:
        remarks.append(f"{SOURCES[spec.standard]}: {row.section:g} mm2 at least for this circuit, {spec.section:g} mm2 given")
    if row and row.points and max(count, sum(d.kind == "socket" for d in items)) > row.points:
        remarks.append(f"{SOURCES[spec.standard]}: {row.points} points at most on this circuit")
    if out.get("current_A") and rating and out["current_A"] > rating:
        remarks.append(f"the current, {out['current_A']:g} A, is above the rating of the breaker, {rating:g} A")
    if remarks:
        out["remarks"] = remarks
    out["note"] = "teaching diagram: not a document of conformity"
    return out
