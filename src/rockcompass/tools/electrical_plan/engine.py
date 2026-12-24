"""Where each device goes, which lights each switch controls, and the counts."""

import math
from typing import Any, Dict, List, NamedTuple, Optional, Tuple

from ...errors import SpecError
from .._installation import SOURCES
from ..building_plan.engine import opening_geometry, room_inner, walls
from .schema import CEILING, LIGHTS, SOCKETS, SWITCHES, Device, ElectricalPlanSpec, PlanRoom

WAY = {"north": 270.0, "south": 90.0, "east": 180.0, "west": 0.0}
SIDES = ("south", "east", "north", "west")


class Placed(NamedTuple):
    """A device at its place (m); ``angle`` points into the room, None on the ceiling."""

    ref: str
    kind: str
    room: str
    x: float
    y: float
    angle: Optional[float]
    circuit: Optional[str]
    controls: Optional[Tuple[str, ...]]


def requested(spec: ElectricalPlanSpec) -> List[Device]:
    """The devices listed, and those the rooms ask for by number."""
    out: List[Device] = []
    for r in spec.rooms:
        if r.lights:
            out.append(Device(kind="light", room=r.name, count=r.lights))
            if r.switch:
                out.append(Device(kind=r.switch, room=r.name, count=2 if r.switch == "two_way_switch" else 1))
        if r.sockets:
            out.append(Device(kind="socket", room=r.name, count=r.sockets))
    return out + list(spec.devices)


def holes(spec: ElectricalPlanSpec, room: PlanRoom, side: str) -> List[Tuple[float, float, str, str]]:
    """The openings of a wall of the room: start, end, type, and the end that carries the handle ('a' or 'b')."""
    orient = "h" if side in ("north", "south") else "v"
    c = {"north": room.y1, "south": room.y0, "east": room.x1, "west": room.x0}[side]
    low, high = (room.x0, room.x1) if orient == "h" else (room.y0, room.y1)
    out = []
    by = {r.name: r for r in spec.rooms}
    for o in spec.openings:
        way, axis, a, b = opening_geometry(by[o.room], o)
        if way == orient and abs(axis - c) < 1e-6 and a < high and b > low:
            out.append((a - low, b - low, o.type, "b" if o.hinge == "left" else "a"))
    return out


def placed(spec: ElectricalPlanSpec, k: float) -> List[Placed]:
    """Every device at its place, ``k`` being the centimetres of paper for a metre."""
    ws = walls(spec.building())
    plan = spec.building()
    by = {r.name: r for r in spec.rooms}
    inner = {r.name: room_inner(plan, r, ws) for r in spec.rooms}
    gap = 0.62 / k                                                    # m between two devices, for their symbols and names
    numbers: Dict[str, int] = {}
    wanted = requested(spec)
    taken = {d.ref for d in wanted if d.ref}
    out: List[Placed] = []

    def at(room: PlanRoom, side: str, s: float) -> Tuple[float, float]:
        x0, y0, x1, y1 = inner[room.name]
        if side in ("north", "south"):
            return min(max(room.x0 + s, x0), x1), y1 if side == "north" else y0
        return x1 if side == "east" else x0, min(max(room.y0 + s, y0), y1)

    def spots(room: PlanRoom, side: Optional[str]) -> List[Tuple[str, float, float, float]]:
        """The free places on the walls of a room."""
        found = []
        for one in ([side] if side else SIDES):
            length = room.x1 - room.x0 if one in ("north", "south") else room.y1 - room.y0
            edge = min(0.32 / k + 0.1, length / 3)
            closed = holes(spec, room, one)
            n = max(2, int((length - 2 * edge) / 0.05))
            for i in range(n + 1):
                s = edge + (length - 2 * edge) * i / n
                if all(s < a - 0.12 or s > b + 0.12 for a, b, _, _ in closed):
                    found.append((one, s, *at(room, one, s)))
        return found

    def name(d: Device, index: int) -> str:
        if d.ref:
            return d.ref if d.count == 1 else f"{d.ref}.{index + 1}"
        letter = "E" if d.kind in LIGHTS else "S" if d.kind in SWITCHES else "X" if d.kind in SOCKETS else {
            "board": "TD" if spec.language == "fr" else "DB", "data_socket": "J", "television_socket": "J"}.get(d.kind, "")
        if not letter or d.kind == "board":
            return letter
        while True:
            numbers[letter] = numbers.get(letter, 0) + 1
            if f"{letter}{numbers[letter]}" not in taken:
                return f"{letter}{numbers[letter]}"

    order = {id(d): i for i, d in enumerate(wanted)}
    todo: List[Tuple[Device, int]] = [(d, i) for d in wanted for i in range(d.count)]
    refs = {(id(d), i): name(d, i) for d, i in todo}
    # fixed places first, then switches at the doors, then what is spread
    rank = {**{kind: 1 for kind in SWITCHES}, "board": 2}
    todo.sort(key=lambda t: (0 if t[0].position is not None else rank.get(t[0].kind, 3), order[id(t[0])], t[1]))
    on_walls: Dict[str, List[Tuple[float, float, str]]] = {r.name: [] for r in spec.rooms}
    lights: Dict[str, List[Tuple[int, int]]] = {}
    for d, i in todo:
        if d.kind == "light" and d.x is None and d.y is None and d.side is None:
            lights.setdefault(d.room, []).append((order[id(d)], i))
    for v in lights.values():
        v.sort()
    done: Dict[Tuple[int, int], Placed] = {}
    for d, i in todo:
        room = by[d.room]
        x0, y0, x1, y1 = inner[d.room]
        key = (order[id(d)], i)
        ref = refs[(id(d), i)]
        links = tuple(d.controls) if d.controls is not None else None
        if d.kind in CEILING and d.side is None:
            x, y = d.x if d.x is not None else (x0 + x1) / 2, d.y if d.y is not None else (y0 + y1) / 2
            if key in lights.get(d.room, []):
                n, j = len(lights[d.room]), lights[d.room].index(key)
                if x1 - x0 >= y1 - y0:
                    x = x0 + (x1 - x0) * (j + 0.5) / n
                else:
                    y = y1 - (y1 - y0) * (j + 0.5) / n
            elif d.x is None and d.y is None:
                x, y = x0 + (x1 - x0) * 0.72, y0 + (y1 - y0) * (0.74 if d.kind == "smoke_detector" else 0.26)
            done[key] = Placed(ref, d.kind, d.room, x, y, None, d.circuit, links)
            continue
        others = on_walls[d.room]
        if d.position is not None and d.side is not None:
            s = d.position + i * gap
            for a, b, what, _ in holes(spec, room, d.side):
                if a < s < b and not (what == "window" and d.kind in SOCKETS):
                    raise SpecError(f"the {d.kind} of '{d.room}' at {d.position:g} m on the {d.side} wall falls on a {what.replace('_', ' ')} "
                                    f"({a:.2f} to {b:.2f} m)")
            side, (x, y) = d.side, at(room, d.side, s)
        else:
            free = [p for p in spots(room, d.side) if all(math.dist(p[2:4], q[:2]) >= gap for q in others)]
            if not free:
                free = [p for p in spots(room, d.side) if all(math.dist(p[2:4], q[:2]) >= 0.6 * gap for q in others)]
            if not free:
                raise SpecError(f"no free place left on the walls of '{d.room}' for a {d.kind}: give fewer devices, or a larger 'width'")
            doors = [(one, h) for one in SIDES for h in holes(spec, room, one) if h[2] != "window"]
            goals = [(one, at(room, one, b + 0.15 if handle == "b" else a - 0.15)) for one, (a, b, _, handle) in doors]
            if d.kind in SWITCHES:                                    # one door for each: not two switches side by side
                goals = [g for g in goals if all(math.dist(g[1], q[:2]) > 1.2 for q in others if q[2] in SWITCHES)]
            if (d.kind in SWITCHES or d.kind == "board") and goals:
                one, goal = goals[0]
                side, s, x, y = min(free, key=lambda p: math.dist(p[2:4], goal) + (0 if p[0] == one else 0.35))
            elif others:                                              # as far as possible from the others of its kind, then from all
                same = [q for q in others if q[2] == d.kind] or others
                side, s, x, y = max(free, key=lambda p: (round(min(math.dist(p[2:4], q[:2]) for q in same), 3) +
                                                         0.2 * min(math.dist(p[2:4], q[:2]) for q in others)))
            else:
                middle = [p for p in free if p[0] == free[0][0]]
                side, s, x, y = middle[len(middle) // 2]
        others.append((x, y, d.kind))
        done[key] = Placed(ref, d.kind, d.room, x, y, WAY[side], d.circuit, links)
    out = [done[key] for key in sorted(done)]
    known = {p.ref for p in out if p.kind in LIGHTS}
    for p in out:
        for ref in p.controls or ():
            if ref not in known:
                raise SpecError(f"the switch {p.ref} controls '{ref}', which is not a light of the plan; the lights are "
                                f"{', '.join(sorted(known)) or 'missing'}")
    return out


def controlled(items: List[Placed]) -> Dict[str, List[str]]:
    """The lights of each switch: those named, or those of its room that no switch names."""
    named = {ref for p in items for ref in p.controls or ()}
    out = {}
    for p in items:
        if p.kind in SWITCHES:
            out[p.ref] = list(p.controls) if p.controls is not None else [q.ref for q in items if q.kind in LIGHTS and q.room == p.room and q.ref not in named]
    return out


def facts(spec: ElectricalPlanSpec) -> Dict[str, Any]:
    items = placed(spec, 1.6)
    total: Dict[str, int] = {}
    rooms: Dict[str, Dict[str, int]] = {r.name: {} for r in spec.rooms}
    circuits: Dict[str, Dict[str, int]] = {}
    for p in items:
        total[p.kind] = total.get(p.kind, 0) + 1
        rooms[p.room][p.kind] = rooms[p.room].get(p.kind, 0) + 1
        if p.circuit:
            what = "lights" if p.kind in LIGHTS else "sockets" if p.kind in SOCKETS else p.kind
            row = circuits.setdefault(p.circuit, {})
            row[what] = row.get(what, 0) + 1
    links = controlled(items)
    out: Dict[str, Any] = {"devices": total, "by_room": rooms, "switches": {k: v for k, v in links.items()}}
    remarks = []
    if circuits:
        out["circuits"] = circuits
        for name, row in circuits.items():
            for what, kind in (("lights", "lighting"), ("sockets", "sockets")):
                limit = spec.table.get(kind)
                if limit and limit.points and row.get(what, 0) > limit.points:
                    remarks.append(f"circuit {name}: {row[what]} {what}, {limit.points} at most ({SOURCES[spec.standard]})")
    lit = {ref for refs in links.values() for ref in refs}
    dark = [p.ref for p in items if p.kind in LIGHTS and p.ref not in lit]
    if dark:
        remarks.append(f"no switch controls {', '.join(dark)}")
    for ref in lit:
        ways = [p.kind for p in items if ref in links.get(p.ref, [])]
        if len(ways) == 1 and ways[0] == "two_way_switch":
            remarks.append(f"{ref}: one two-way switch alone; two-way switches go in pairs")
        if len(ways) > 1 and "switch" in ways:
            remarks.append(f"{ref}: {len(ways)} switches control it, and one of them is a simple switch; use two-way switches")
    if remarks:
        out["remarks"] = remarks
    out["note"] = "teaching diagram: places not checked against the standard (bathroom zones, heights, minimum number of sockets)"
    return out
