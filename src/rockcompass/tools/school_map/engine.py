"""Computation of the ``school_map`` tool: data, projections, places and marker positions.

The outlines are Natural Earth data (public domain), stored in compact JSON
files next to this module. The world map uses the Equal Earth projection; the
maps of Africa and Cameroon use a Lambert azimuthal equal-area projection
centred on the map, whose scale is exact at the centre (used for the scale bar).
"""

from __future__ import annotations

import heapq
import json
import math
import unicodedata
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from ...errors import SpecError

DATA = Path(__file__).resolve().parent / "data"
EARTH_RADIUS_KM = 6371.0
SOURCE = "Natural Earth (public domain)"

Point = Tuple[float, float]


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------
@lru_cache(maxsize=None)
def load_map(name: str) -> dict:
    with open(DATA / f"{name}.json", encoding="utf-8") as handle:
        return json.load(handle)


def norm(text: str) -> str:
    """Lower case, no accents, no punctuation: the key used to look places up."""
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    for prefix in ("region du ", "region de l'", "region de l ", "region de ", "region ", "the ", "lake ", "lac ",
                   "republic of ", "republique du ", "republique de "):
        if text.startswith(prefix):
            text = text[len(prefix):]
    for suffix in (" region", " river", " fleuve"):
        if text.endswith(suffix):
            text = text[: -len(suffix)]
    return "".join(ch for ch in text if ch.isalnum())


# Common other names of countries and regions (keys are normalised).
EXTRA_NAMES = {
    "drc": "COD", "rdc": "COD", "drcongo": "COD", "congokinshasa": "COD", "democraticrepublicofcongo": "COD",
    "congo": "COG", "congobrazzaville": "COG", "cotedivoire": "CIV", "ivorycoast": "CIV", "car": "CAF",
    "rca": "CAF", "centrafrique": "CAF", "usa": "USA", "unitedstates": "USA", "etatsunis": "USA", "uk": "GBR",
    "royaumeuni": "GBR", "greatbritain": "GBR", "russia": "RUS", "russie": "RUS", "southafrica": "ZAF",
    "afriquedusud": "ZAF", "eswatini": "SWZ", "swaziland": "SWZ", "capeverde": "CPV", "caboverde": "CPV",
    "gambia": "GMB", "guineaequatoriale": "GNQ", "equatorialguinea": "GNQ", "westernsahara": "ESH",
    "somaliland": "SOL", "farnorth": "CM-EN", "extremenord": "CM-EN", "extremnord": "CM-EN", "north": "CM-NO",
    "nord": "CM-NO", "adamawa": "CM-AD", "adamaoua": "CM-AD", "northwest": "CM-NW", "nordouest": "CM-NW",
    "southwest": "CM-SW", "sudouest": "CM-SW", "east": "CM-ES", "est": "CM-ES", "west": "CM-OU",
    "ouest": "CM-OU", "centre": "CM-CE", "center": "CM-CE", "south": "CM-SU", "sud": "CM-SU",
    "littoral": "CM-LT", "lakechad": "Chad", "victoria": "Victoria", "lakevictoria": "Victoria",
}


@dataclass
class Area:
    """A country or a region of the base map."""

    id: str
    name: str
    name_fr: str
    rings: List[List[Point]]          # projected, in cm
    label: Optional[Point] = None     # projected, in cm
    alt: Tuple[str, ...] = ()         # other names

    def keys(self) -> set:
        return {norm(t) for t in (self.id, self.name, self.name_fr) + self.alt if t}


@dataclass
class BaseMap:
    name: str
    width: float
    height: float
    areas: List[Area]                 # the countries or regions of the map
    context: List[Area]               # neighbouring land, drawn in grey
    outline: List[List[Point]]        # national outline (Cameroon only)
    rivers: List[Tuple[str, List[List[Point]]]]
    lakes: List[Tuple[str, List[List[Point]]]]
    project: object = None            # (lon, lat) -> (x, y) in cm
    km_per_cm: Optional[float] = None
    lon_range: Tuple[float, float] = (-180.0, 180.0)
    lat_range: Tuple[float, float] = (-90.0, 90.0)


# ---------------------------------------------------------------------------
# Projections
# ---------------------------------------------------------------------------
_A1, _A2, _A3, _A4 = 1.340264, -0.081106, 0.000893, 0.003796
_M = math.sqrt(3) / 2


def equal_earth(lon: float, lat: float) -> Point:
    """Equal Earth projection on a unit sphere."""
    lam, phi = math.radians(lon), math.radians(lat)
    th = math.asin(_M * math.sin(phi))
    th2 = th * th
    th6 = th2 ** 3
    x = 2 * math.sqrt(3) * lam * math.cos(th) / (3 * (9 * _A4 * th6 * th2 + 7 * _A3 * th6 + 3 * _A2 * th2 + _A1))
    y = th * (_A4 * th6 * th2 + _A3 * th6 + _A2 * th2 + _A1)
    return x, y


def laea(lon0: float, lat0: float):
    """Lambert azimuthal equal-area projection centred on (lon0, lat0), unit sphere."""
    l0, p0 = math.radians(lon0), math.radians(lat0)
    sp0, cp0 = math.sin(p0), math.cos(p0)

    def project(lon: float, lat: float) -> Point:
        lam, phi = math.radians(lon) - l0, math.radians(lat)
        sp, cp, cl = math.sin(phi), math.cos(phi), math.cos(lam)
        k = math.sqrt(2 / max(1e-12, 1 + sp0 * sp + cp0 * cp * cl))
        return k * cp * math.sin(lam), k * (cp0 * sp - sp0 * cp * cl)

    return project


def great_circle_km(a: Point, b: Point) -> float:
    """Distance in km between two (lon, lat) points."""
    (l1, p1), (l2, p2) = [(math.radians(x), math.radians(y)) for x, y in (a, b)]
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin((l2 - l1) / 2) ** 2
    return 2 * EARTH_RADIUS_KM * math.asin(min(1.0, math.sqrt(h)))


# ---------------------------------------------------------------------------
# Geometry
# ---------------------------------------------------------------------------
def ring_area(ring: Sequence[Point]) -> float:
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(ring, ring[1:]))) / 2


def _seg_dist2(p: Point, a: Point, b: Point) -> float:
    (x, y), (x1, y1), (x2, y2) = p, a, b
    dx, dy = x2 - x1, y2 - y1
    if dx or dy:
        t = max(0.0, min(1.0, ((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy)))
        x1, y1 = x1 + t * dx, y1 + t * dy
    return (x - x1) ** 2 + (y - y1) ** 2


def point_in_ring(p: Point, ring: Sequence[Point]) -> bool:
    x, y = p
    inside = False
    for (x1, y1), (x2, y2) in zip(ring, ring[1:]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            inside = not inside
    return inside


def signed_distance(p: Point, ring: Sequence[Point]) -> float:
    d = math.sqrt(min(_seg_dist2(p, a, b) for a, b in zip(ring, ring[1:])))
    return d if point_in_ring(p, ring) else -d


def polylabel(ring: Sequence[Point], precision: float = 0.02) -> Tuple[Point, float]:
    """Pole of inaccessibility of a ring: the inner point farthest from its edge, and that distance."""
    xs = [p[0] for p in ring]
    ys = [p[1] for p in ring]
    x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    size = min(x1 - x0, y1 - y0)
    if size <= 0:
        return (x0, y0), 0.0
    h = size / 2
    heap: list = []

    def push(cx, cy, h):
        d = signed_distance((cx, cy), ring)
        heapq.heappush(heap, (-(d + h * math.sqrt(2)), d, cx, cy, h))

    x = x0
    while x < x1:
        y = y0
        while y < y1:
            push(x + h, y + h, h)
            y += size
        x += size
    # centroid as a first guess
    cx = sum(xs) / len(xs)
    cy = sum(ys) / len(ys)
    best = (signed_distance((cx, cy), ring), cx, cy)
    while heap:
        _, d, cx, cy, h = heapq.heappop(heap)
        if d > best[0]:
            best = (d, cx, cy)
        if d + h * math.sqrt(2) - best[0] <= precision:
            continue
        h /= 2
        for dx in (-h, h):
            for dy in (-h, h):
                push(cx + dx, cy + dy, h)
    return (best[1], best[2]), best[0]


def polyline_midpoint(lines: Sequence[Sequence[Point]]) -> Point:
    """The point halfway along the longest line."""
    line = max(lines, key=lambda l: sum(math.dist(a, b) for a, b in zip(l, l[1:])))
    total = sum(math.dist(a, b) for a, b in zip(line, line[1:]))
    run = 0.0
    for a, b in zip(line, line[1:]):
        step = math.dist(a, b)
        if run + step >= total / 2 and step > 0:
            t = (total / 2 - run) / step
            return a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])
        run += step
    return line[len(line) // 2]


# ---------------------------------------------------------------------------
# Base maps
# ---------------------------------------------------------------------------
REGIONAL = {
    # map: (data file, projection centre, window west, south, east, north in degrees)
    "africa": ("africa", (17.0, 2.0), (-19.0, -36.0, 52.5, 38.5)),
    "cameroon": ("cameroon", (12.6, 7.3), (7.9, 1.4, 16.9, 13.4)),
}


def _scaler(points: Sequence[Point], width: float):
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    x0, y0 = min(xs), min(ys)
    k = width / (max(xs) - x0)
    return (lambda p: ((p[0] - x0) * k, (p[1] - y0) * k)), k, (max(ys) - y0) * k


@lru_cache(maxsize=16)
def base_map(name: str, width: float) -> BaseMap:
    if name == "world":
        data = load_map("world")
        edge = [equal_earth(lon, lat) for lon in (-180, 180) for lat in range(-60, 86, 5)]
        to_cm, k, height = _scaler(edge, width)

        def project(lon: float, lat: float) -> Point:
            return to_cm(equal_earth(lon, lat))

        km = None
        lon_range, lat_range = (-180.0, 180.0), (-60.0, 85.0)
    else:
        file, (lon0, lat0), (west, south, east, north) = REGIONAL[name]
        data = load_map(file)
        unit = laea(lon0, lat0)
        frame = [unit(lon, lat) for lon in (west, east) for lat in range(int(south), int(north) + 1)]
        frame += [unit(lon, lat) for lat in (south, north) for lon in range(int(west), int(east) + 1)]
        to_cm, k, height = _scaler(frame, width)
        project = lambda lon, lat: to_cm(unit(lon, lat))  # noqa: E731
        km = EARTH_RADIUS_KM / k
        lon_range, lat_range = (west, east), (south, north)

    def rings(items):
        return [[project(lon, lat) for lon, lat in ring] for ring in items]

    key = "regions" if name == "cameroon" else "countries"
    areas = [Area(a["id"], a["name"], a.get("name_fr") or a["name"], rings(a["rings"]),
                  project(*a["label"]) if a.get("label") else None, tuple(a.get("alt", ()))) for a in data[key]]
    context = [Area(a["id"], a["name"] or a["id"], a.get("name_fr") or a["name"] or a["id"], rings(a["rings"]),
                    project(*a["label"]) if a.get("label") else None) for a in data.get("context", [])]
    outline: List[List[Point]] = []
    if name == "cameroon":
        world = load_map("africa")
        cmr = next(c for c in world["countries"] if c["id"] == "CMR")
        outline = rings(cmr["rings"])
    rivers = [(r["name"], [[project(lon, lat) for lon, lat in line] for line in r["lines"]]) for r in data["rivers"]]
    lakes = [(l["name"], rings(l["rings"])) for l in data["lakes"]]
    return BaseMap(name, width, height, areas, context, outline, rivers, lakes, project, km, lon_range, lat_range)


# ---------------------------------------------------------------------------
# Places
# ---------------------------------------------------------------------------
@dataclass
class Resolved:
    kind: str                       # country, region, river, lake, city, point
    name: str
    anchor: Point                   # projected position of the marker, in cm
    room: float = 0.0               # radius of free room inside the place, in cm
    area: Optional[Area] = None
    river: Optional[str] = None
    lake: Optional[str] = None
    lonlat: Optional[Point] = None
    color: Optional[str] = None


def _area_anchor(area: Area) -> Tuple[Point, float]:
    ring = max(area.rings, key=ring_area)
    return polylabel(ring)


@lru_cache(maxsize=1)
def gazetteer() -> Dict[str, dict]:
    data = load_map("places")
    out: Dict[str, dict] = {}
    for rec in data["capitals"]:
        out.setdefault(norm(rec["name"]), rec)
    for rec in data["cameroon"]:
        out[norm(rec["name"])] = rec
    return out


def wanted_kind(item) -> Optional[str]:
    """The kind of place the text asks for: "Lake Chad" is a lake, "Niger River" a river."""
    if item.kind:
        return item.kind
    text = unicodedata.normalize("NFKD", item.place).encode("ascii", "ignore").decode().lower().strip()
    if text.startswith(("lake ", "lac ")) or text.endswith(" lake"):
        return "lake"
    if text.startswith(("river ", "fleuve ", "rio ")) or text.endswith((" river", " fleuve")):
        return "river"
    return None


def resolve(base: BaseMap, item, kind_hint: str = "any") -> Resolved:
    """Find a place of the specification on the base map."""
    if item.place is None:
        x, y = base.project(item.lon, item.lat)
        _check_inside(base, (x, y), item.name)
        return Resolved("point", item.name, (x, y), lonlat=(item.lon, item.lat), color=item.color)
    key = norm(item.place)
    if not key:
        raise SpecError(f"'{item.place}' is not a place name")
    target = EXTRA_NAMES.get(key)
    area_kind = "region" if base.name == "cameroon" else "country"
    kind = wanted_kind(item)
    if kind_hint == "area":
        if kind in ("river", "lake", "city"):
            raise SpecError(f"unknown country or region '{item.place}': highlight takes countries or regions, "
                            f"not a {kind}")
        kind = "area"
    if kind in ("country", "region"):
        kind = "area"

    def areas(pool, kind_name):
        for area in pool:
            if key in area.keys() or target == area.id:
                anchor, room = _area_anchor(area)
                return Resolved(kind_name, item.name or area.name, anchor, room, area=area, color=item.color)
        return None

    def river():
        for name, lines in base.rivers:
            if key == norm(name):
                label = name if "Nile" in name or "River" in name else f"{name} River"
                return Resolved("river", item.name or label, polyline_midpoint(lines), 0.0, river=name)
        return None

    def lake():
        for name, rings in base.lakes:
            if key == norm(name) or target == name:
                anchor, room = polylabel(max(rings, key=ring_area))
                return Resolved("lake", item.name or f"Lake {name}", anchor, room, lake=name)
        return None

    def city():
        rec = gazetteer().get(key)
        if rec is None:
            return None
        xy = base.project(rec["lon"], rec["lat"])
        _check_inside(base, xy, rec["name"])
        return Resolved("city", item.name or rec["name"], xy, lonlat=(rec["lon"], rec["lat"]))

    searches = {
        "area": [lambda: areas(base.areas, area_kind), lambda: areas(base.context, "country")],
        "river": [river],
        "lake": [lake],
        "city": [city],
        None: [lambda: areas(base.areas, area_kind), river, lake, lambda: areas(base.context, "country"), city],
    }[kind]
    for search in searches:
        found = search()
        if found is not None:
            return found
    what = {"area": "country or region", "river": "river", "lake": "lake", "city": "city"}.get(kind, "place")
    raise SpecError(_unknown(base, item.place, what))


def _unknown(base: BaseMap, text: str, what: str) -> str:
    names = sorted(a.name for a in base.areas)
    sample = ", ".join(names[:12]) + (", ..." if len(names) > 12 else "")
    return (f"unknown {what} '{text}' on the {base.name} map. Places of this map include: {sample}. Rivers: "
            f"{', '.join(n for n, _ in base.rivers)}. Lakes: {', '.join(sorted({n for n, _ in base.lakes}))}. "
            "A city that is not in the built-in list can be given with lon, lat and name.")


def _check_inside(base: BaseMap, xy: Point, name: str) -> None:
    x, y = xy
    if not (-0.05 <= x <= base.width + 0.05 and -0.05 <= y <= base.height + 0.05):
        raise SpecError(f"'{name}' lies outside the {base.name} map")


# ---------------------------------------------------------------------------
# Markers
# ---------------------------------------------------------------------------
MARKER_R = 0.24   # radius of a marker disc, cm


@dataclass
class Marker:
    label: str
    place: Resolved
    at: Point                       # centre of the disc
    leader: bool = False            # drawn outside the place, with a leader line


def marker_labels(count: int, style: str) -> List[str]:
    if style == "letters":
        return [chr(ord("A") + k) if k < 26 else "A" + chr(ord("A") + k - 26) for k in range(count)]
    return [str(k + 1) for k in range(count)]


def place_markers(base: BaseMap, places: Sequence[Resolved], style: str) -> List[Marker]:
    labels = marker_labels(len(places), style)
    markers: List[Marker] = []
    cx, cy = base.width / 2, base.height / 2
    for label, place in zip(labels, places):
        x, y = place.anchor
        fits = place.kind in ("country", "region", "lake") and place.room >= MARKER_R * 1.05
        if place.kind in ("city", "point", "river"):
            fits = False
        markers.append(Marker(label, place, (x, y), leader=not fits))
    taken = [m.at for m in markers if not m.leader]
    taken_all = [m.place.anchor for m in markers]
    for m in markers:
        if not m.leader:
            continue
        ax, ay = m.place.anchor
        dx, dy = ax - cx, ay - cy
        n = math.hypot(dx, dy) or 1.0
        base_angle = math.atan2(dy / n, dx / n)
        best = None
        for step in range(16):
            angle = base_angle + (math.pi / 8) * ((step + 1) // 2) * (1 if step % 2 else -1)
            for dist in (0.8, 1.1, 1.5):
                px, py = ax + dist * math.cos(angle), ay + dist * math.sin(angle)
                if not (MARKER_R <= px <= base.width - MARKER_R and MARKER_R <= py <= base.height - MARKER_R):
                    continue
                clear = min([math.dist((px, py), t) for t in taken + taken_all if t != (ax, ay)] or [9.0])
                if clear >= 2.3 * MARKER_R:
                    best = (px, py)
                    break
            if best:
                break
        m.at = best or (ax + 0.8, ay + 0.8)
        taken.append(m.at)
    return markers


# ---------------------------------------------------------------------------
# Graticule and scale bar
# ---------------------------------------------------------------------------
def graticule_step(base: BaseMap) -> int:
    span = base.lon_range[1] - base.lon_range[0]
    for step in (2, 5, 10, 15, 20, 30):
        if span / step <= 12:
            return step
    return 30


def nice_scale(km_per_cm: float, max_cm: float = 3.5) -> Tuple[float, float]:
    """A round distance in km for the scale bar, and its length in cm."""
    target = km_per_cm * max_cm
    power = 10 ** math.floor(math.log10(target))
    for factor in (5, 2, 1):
        if factor * power <= target:
            km = factor * power
            return km, km / km_per_cm
    return power, power / km_per_cm


# ---------------------------------------------------------------------------
# Facts
# ---------------------------------------------------------------------------
def facts(spec, base: BaseMap, highlights: List[Resolved], markers: List[Marker], cities: List[Resolved]) -> dict:
    out: Dict[str, object] = {
        "map": spec.map,
        "projection": "Equal Earth" if spec.map == "world" else "Lambert azimuthal equal-area",
        "source": SOURCE,
    }
    if base.km_per_cm:
        out["km_per_cm"] = round(base.km_per_cm, 1)
        denominator = base.km_per_cm * 100000
        digits = 1 - int(math.floor(math.log10(denominator)))
        out["scale"] = f"1:{round(denominator, digits):,.0f}"
    if highlights:
        out["highlighted"] = [h.name for h in highlights]
    if markers:
        out["markers"] = [{"label": m.label, "name": m.place.name, "kind": m.place.kind} for m in markers]
    if cities:
        out["cities"] = [{"name": c.name, "lon": c.lonlat[0], "lat": c.lonlat[1]} for c in cities]
        if 2 <= len(cities) <= 6:
            out["distances_km"] = [
                {"from": a.name, "to": b.name, "km": round(great_circle_km(a.lonlat, b.lonlat))}
                for i, a in enumerate(cities) for b in cities[i + 1:]
            ]
    return out
