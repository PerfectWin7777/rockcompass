"""Geometry and quantities of a building plan; no drawing here.

Every side of a room is a piece of a wall axis. On one axis line, the pieces
carried by two rooms are partitions (interior walls); those carried by one
room only are exterior walls.
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Tuple

from .schema import BuildingPlanSpec, Opening, Room

EPS = 1e-6
DEFAULT_HEIGHTS = {"door": 2.10, "window": 1.20, "french_window": 2.20}


@dataclass
class Wall:
    orient: str           # "h" (horizontal, y constant) or "v" (vertical, x constant)
    c: float              # y of a horizontal axis, x of a vertical one
    a: float              # start of the axis (x or y)
    b: float              # end of the axis
    exterior: bool

    def length(self) -> float:
        return self.b - self.a


def _edges(room: Room):
    yield "h", room.y0, room.x0, room.x1
    yield "h", room.y1, room.x0, room.x1
    yield "v", room.x0, room.y0, room.y1
    yield "v", room.x1, room.y0, room.y1


def walls(spec: BuildingPlanSpec) -> List[Wall]:
    """Cut every axis line into pieces and count the rooms that carry each piece."""
    lines: Dict[Tuple[str, float], List[Tuple[float, float]]] = {}
    for r in spec.rooms:
        for orient, c, a, b in _edges(r):
            lines.setdefault((orient, round(c, 6)), []).append((a, b))
    out: List[Wall] = []
    for (orient, c), spans in sorted(lines.items()):
        cuts = sorted({v for s in spans for v in s})
        pieces: List[List] = []
        for a, b in zip(cuts, cuts[1:]):
            mid = (a + b) / 2
            count = sum(1 for s in spans if s[0] - EPS <= mid <= s[1] + EPS)
            if count:
                pieces.append([a, b, count >= 2])
        merged: List[List] = []      # contiguous pieces of the same kind make one wall
        for p in pieces:
            if merged and abs(merged[-1][1] - p[0]) < EPS and merged[-1][2] == p[2]:
                merged[-1][1] = p[1]
            else:
                merged.append(p)
        out += [Wall(orient, c, a, b, not interior) for a, b, interior in merged]
    return out


def _side_axis(room: Room, side: str) -> Tuple[str, float, float, float]:
    return {"south": ("h", room.y0, room.x0, room.x1), "north": ("h", room.y1, room.x0, room.x1),
            "west": ("v", room.x0, room.y0, room.y1), "east": ("v", room.x1, room.y0, room.y1)}[side]


def is_exterior(ws: List[Wall], orient: str, c: float, a: float, b: float) -> bool:
    """True when part of the axis piece [a, b] on line c is an exterior wall."""
    return any(w.orient == orient and abs(w.c - c) < EPS and w.exterior and w.a < b - EPS and w.b > a + EPS
               for w in ws)


def side_thickness(spec: BuildingPlanSpec, room: Room, side: str, ws: List[Wall]) -> float:
    """Thickness of the wall on one side of a room (exterior if any part of it is)."""
    return spec.exterior_wall if is_exterior(ws, *_side_axis(room, side)) else spec.interior_wall


def room_inner(spec: BuildingPlanSpec, room: Room, ws: List[Wall]) -> Tuple[float, float, float, float]:
    """Inside faces of the room's walls: (x0, y0, x1, y1)."""
    t = {s: side_thickness(spec, room, s, ws) / 2 for s in ("south", "north", "west", "east")}
    return room.x0 + t["west"], room.y0 + t["south"], room.x1 - t["east"], room.y1 - t["north"]


def opening_geometry(room: Room, o: Opening) -> Tuple[str, float, float, float]:
    """(orientation, axis, start, end) of the opening on its wall axis."""
    orient, c, a, _ = _side_axis(room, o.side)
    return orient, c, a + o.position, a + o.position + o.width


def opening_height(o: Opening) -> float:
    return o.height or DEFAULT_HEIGHTS[o.type]


def _r(value: float) -> float:
    return round(value, 2) + 0.0


def facts(spec: BuildingPlanSpec) -> Dict[str, Any]:
    ws = walls(spec)
    rooms = {}
    for r in spec.rooms:
        x0, y0, x1, y1 = room_inner(spec, r, ws)
        rooms[r.name] = {"inner_dimensions_m": [_r(x1 - x0), _r(y1 - y0)], "area_m2": _r((x1 - x0) * (y1 - y0))}
    ext = sum(w.length() for w in ws if w.exterior)
    inner = sum(w.length() for w in ws if not w.exterior)
    xs = [v for r in spec.rooms for v in (r.x0, r.x1)]
    ys = [v for r in spec.rooms for v in (r.y0, r.y1)]
    te = spec.exterior_wall
    axis_area = sum((r.x1 - r.x0) * (r.y1 - r.y0) for r in spec.rooms)
    out: Dict[str, Any] = {
        "unit": "m",
        "rooms": rooms,
        "total_floor_area_m2": _r(sum(v["area_m2"] for v in rooms.values())),
        # area at the axes, plus half a wall all around the perimeter, plus the four net outer corners
        # of a right-angled outline (convex corners minus concave ones)
        "gross_floor_area_m2": _r(axis_area + ext * te / 2 + 4 * (te / 2) ** 2),
        "overall_dimensions_m": [_r(max(xs) - min(xs) + te), _r(max(ys) - min(ys) + te)],
        "exterior_walls_length_m": _r(ext),
        "partitions_length_m": _r(inner),
    }
    counts: Dict[str, int] = {}
    openings_area = 0.0
    for o in spec.openings:
        counts[o.type] = counts.get(o.type, 0) + 1
        openings_area += o.width * opening_height(o)
    out["openings"] = counts
    wall_area = (ext + inner) * spec.wall_height
    out["walls"] = {"height_m": spec.wall_height, "gross_area_m2": _r(wall_area),
                    "openings_area_m2": _r(openings_area), "net_area_m2": _r(wall_area - openings_area)}
    if spec.figure == "foundations":
        length = ext + inner
        out["foundations"] = {
            "footings_length_m": _r(length), "width_m": spec.footing_width, "depth_m": spec.footing_depth,
            "concrete_m3": _r(length * spec.footing_width * spec.footing_depth),
            "note": "volumes on the length measured at the wall axes",
        }
    return out
