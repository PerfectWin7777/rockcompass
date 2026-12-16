"""Build the compact map data of the ``school_map`` tool from Natural Earth.

Natural Earth (https://www.naturalearthdata.com) is in the public domain. This
script reads its GeoJSON files, keeps the features the school maps need,
simplifies the outlines (Douglas-Peucker), clips them to each map's frame,
rounds the coordinates and writes small JSON files into
``src/rockcompass/tools/school_map/data``.

Usage::

    python scripts/build_map_data.py DIRECTORY

where DIRECTORY holds these Natural Earth files (GeoJSON, as published in the
``nvkelso/natural-earth-vector`` repository):

    ne_110m_admin_0_countries.geojson   ne_50m_admin_0_countries.geojson
    ne_10m_admin_0_countries.geojson    ne_10m_admin_1_states_provinces.geojson
    ne_50m_rivers_lake_centerlines.geojson  ne_10m_rivers_lake_centerlines.geojson
    ne_50m_lakes.geojson                ne_10m_lakes.geojson
    ne_10m_populated_places_simple.geojson

Only the standard library is used. The files are read as data with ``json``.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

OUT = Path(__file__).resolve().parent.parent / "src" / "rockcompass" / "tools" / "school_map" / "data"
SOURCE = "Natural Earth (public domain), https://www.naturalearthdata.com"

Point = Tuple[float, float]
Ring = List[Point]

# Frames (west, south, east, north) of the regional maps, a little larger than what is drawn.
AFRICA_BOX = (-27.0, -40.0, 60.0, 40.0)
CAMEROON_BOX = (6.5, 0.0, 18.5, 15.0)


# ---------------------------------------------------------------------------
# Geometry helpers
# ---------------------------------------------------------------------------
def _perp(p: Point, a: Point, b: Point) -> float:
    (x, y), (x1, y1), (x2, y2) = p, a, b
    dx, dy = x2 - x1, y2 - y1
    if dx == 0 and dy == 0:
        return ((x - x1) ** 2 + (y - y1) ** 2) ** 0.5
    t = max(0.0, min(1.0, ((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy)))
    return ((x - x1 - t * dx) ** 2 + (y - y1 - t * dy) ** 2) ** 0.5


def simplify(points: Sequence[Point], tol: float) -> List[Point]:
    """Douglas-Peucker simplification, iterative."""
    n = len(points)
    if n < 3:
        return list(points)
    keep = [False] * n
    keep[0] = keep[-1] = True
    stack = [(0, n - 1)]
    while stack:
        i, j = stack.pop()
        best, index = 0.0, -1
        for k in range(i + 1, j):
            d = _perp(points[k], points[i], points[j])
            if d > best:
                best, index = d, k
        if best > tol and index > 0:
            keep[index] = True
            stack.append((i, index))
            stack.append((index, j))
    return [p for p, k in zip(points, keep) if k]


def simplify_ring(ring: Sequence[Point], tol: float) -> Optional[Ring]:
    ring = [tuple(p[:2]) for p in ring]
    if len(ring) < 4:
        return None
    # Split the closed ring at its farthest point so that both halves simplify well.
    far = max(range(len(ring)), key=lambda k: (ring[k][0] - ring[0][0]) ** 2 + (ring[k][1] - ring[0][1]) ** 2)
    a = simplify(ring[: far + 1], tol)
    b = simplify(ring[far:], tol)
    out = a[:-1] + b
    if out[0] != out[-1]:
        out.append(out[0])
    return out if len(out) >= 4 else None


def ring_area(ring: Sequence[Point]) -> float:
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(ring, ring[1:]))) / 2


def clip_ring(ring: Sequence[Point], box: Tuple[float, float, float, float]) -> Optional[Ring]:
    """Sutherland-Hodgman clipping of a closed ring to a rectangle."""
    west, south, east, north = box
    pts = list(ring[:-1])

    def clip(pts, inside, cross):
        out = []
        for k, cur in enumerate(pts):
            prev = pts[k - 1]
            if inside(cur):
                if not inside(prev):
                    out.append(cross(prev, cur))
                out.append(cur)
            elif inside(prev):
                out.append(cross(prev, cur))
        return out

    def cx(x0):
        return lambda p, q: (x0, p[1] + (q[1] - p[1]) * (x0 - p[0]) / (q[0] - p[0]))

    def cy(y0):
        return lambda p, q: (p[0] + (q[0] - p[0]) * (y0 - p[1]) / (q[1] - p[1]), y0)

    for inside, cross in ((lambda p: p[0] >= west, cx(west)), (lambda p: p[0] <= east, cx(east)),
                          (lambda p: p[1] >= south, cy(south)), (lambda p: p[1] <= north, cy(north))):
        if not pts:
            return None
        pts = clip(pts, inside, cross)
    if len(pts) < 3:
        return None
    return pts + [pts[0]]


def clip_line(line: Sequence[Point], box) -> List[List[Point]]:
    """Cut a polyline into the runs that enter the box (one point beyond each end is kept)."""
    west, south, east, north = box
    inside = [west <= x <= east and south <= y <= north for x, y in line]
    runs, cur = [], []
    for k, p in enumerate(line):
        near = inside[k] or (k > 0 and inside[k - 1]) or (k + 1 < len(line) and inside[k + 1])
        if near:
            cur.append(p)
        elif cur:
            runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    return [r for r in runs if len(r) >= 2]


def polygons(geometry) -> List[List[Ring]]:
    if geometry is None:
        return []
    if geometry["type"] == "Polygon":
        return [geometry["coordinates"]]
    if geometry["type"] == "MultiPolygon":
        return list(geometry["coordinates"])
    return []


def lines(geometry) -> List[List[Point]]:
    if geometry is None:
        return []
    if geometry["type"] == "LineString":
        return [geometry["coordinates"]]
    if geometry["type"] == "MultiLineString":
        return list(geometry["coordinates"])
    return []


def bbox_of(rings: Iterable[Sequence[Point]]):
    xs, ys = [], []
    for r in rings:
        for x, y in r:
            xs.append(x)
            ys.append(y)
    return min(xs), min(ys), max(xs), max(ys)


def overlaps(a, b) -> bool:
    return not (a[2] < b[0] or a[0] > b[2] or a[3] < b[1] or a[1] > b[3])


def rnd(ring: Sequence[Point], digits: int) -> List[List[float]]:
    out: List[List[float]] = []
    for x, y in ring:
        p = [round(x, digits), round(y, digits)]
        if not out or out[-1] != p:
            out.append(p)
    return out


def shapes(geometry, tol: float, digits: int, box=None, min_area: float = 0.0, outer_only: bool = True):
    """Outer rings of a (multi)polygon, simplified, clipped and rounded. Holes are dropped."""
    out = []
    polys = polygons(geometry)
    biggest = max((ring_area(p[0]) for p in polys), default=0.0)
    for poly in polys:
        rings = poly[:1] if outer_only else poly
        for ring in rings:
            area = ring_area(ring)
            if area < min_area and area < biggest:
                continue
            r = simplify_ring(ring, tol)
            if r is None:
                continue
            if box is not None:
                r = clip_ring(r, box)
                if r is None:
                    continue
            r = rnd(r, digits)
            if len(r) >= 4:
                out.append(r)
    return out


def load(directory: Path, name: str):
    with open(directory / name, encoding="utf-8") as handle:
        return json.load(handle)["features"]


def iso3(props) -> str:
    code = props.get("ISO_A3_EH") or props.get("ISO_A3")
    if not code or code == "-99":
        code = props.get("ADM0_A3")
    return code


COUNTRY_RENAME = {"People's Republic of China": "China", "Turkish Republic of Northern Cyprus": "Northern Cyprus",
                  "Republic of China": "Taiwan"}


def country_record(props, rings, label=True):
    name = props.get("NAME_EN") or props.get("NAME")
    name = COUNTRY_RENAME.get(name, name)
    rec = {"id": iso3(props), "name": name, "name_fr": props.get("NAME_FR") or props.get("NAME"),
           "continent": props.get("CONTINENT")}
    alt = sorted({props.get(k) for k in ("NAME", "NAME_LONG", "FORMAL_EN", "NAME_EN")} - {None, "", name})
    if alt:
        rec["alt"] = alt
    if label:
        rec["label"] = [round(props["LABEL_X"], 2), round(props["LABEL_Y"], 2)]
    rec["rings"] = rings
    return rec


RENAME = {"B\u00e9nou\u00e9": "Benue", "El Bahr el Abyad": "White Nile", "Bahr el Jebel": "White Nile",
          "Albert Nile": "White Nile", "Victoria Nile": "White Nile", "El Bahr el Azraq": "Blue Nile",
          "Abay": "Blue Nile", "Rosetta Branch": "Nile", "Damietta Branch": "Nile", "Cubango": "Okavango",
          "Lualaba": "Congo", "Amazonas": "Amazon", "Chang Jiang": "Yangtze", "Huang": "Yellow River",
          "Nyanza": "Victoria", "Bafing": "Senegal", "S\u00e9n\u00e9gal": "Senegal", "Mouhoun": "Volta",
          "Nakanb\u00e9": "Volta", "Kad\u00e9\u00ef": "Kadei"}


def river_records(features, tol, digits, box=None, max_rank=6, names: Optional[set] = None):
    grouped: Dict[str, list] = {}
    for f in features:
        p = f["properties"]
        name = p.get("name_en") or p.get("name")
        if names is not None and name not in names:
            continue
        name = RENAME.get(name, name)
        if not name or p.get("featurecla") != "River" or p.get("scalerank", 99) > max_rank:
            continue
        for line in lines(f["geometry"]):
            line = [tuple(q[:2]) for q in line]
            pieces = clip_line(line, box) if box else [line]
            for piece in pieces:
                s = rnd(simplify(piece, tol), digits)
                if len(s) >= 2:
                    grouped.setdefault(name, []).append(s)
    return [{"name": k, "lines": v} for k, v in sorted(grouped.items())]


def lake_records(features, tol, digits, box=None, max_rank=6, min_area=0.0):
    out = []
    for f in features:
        p = f["properties"]
        if p.get("scalerank", 99) > max_rank:
            continue
        rings = shapes(f["geometry"], tol, digits, box=box, min_area=min_area)
        rings = [r for r in rings if ring_area(r) >= min_area]
        if rings:
            name = p.get("name_en") or p.get("name") or ""
            out.append({"name": RENAME.get(name, name), "rings": rings})
    return out


def write(name: str, payload) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / name
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, ensure_ascii=False, separators=(",", ":"))
    print(f"{path.name}: {path.stat().st_size / 1024:.0f} KB")


# ---------------------------------------------------------------------------
# Maps
# ---------------------------------------------------------------------------
WORLD_RIVERS = {"Amazonas", "Nile", "Congo", "Niger", "Mississippi", "Missouri", "Chang Jiang", "Yangtze", "Huang",
                "Ganges", "Indus", "Mekong", "Danube", "Volga", "Ob", "Yenisey", "Lena", "Paran\u00e1", "Zambezi",
                "Orinoco", "St. Lawrence", "Mackenzie", "Yukon", "Amur", "Tigris", "Euphrates", "Murray"}
AFRICA_RIVERS = {"Nile", "El Bahr el Abyad", "El Bahr el Azraq", "Bahr el Jebel", "Albert Nile", "Victoria Nile",
                 "Abay", "Atbara", "Congo", "Lualaba", "Ubangi", "Uele", "Kasai", "Sangha", "Niger", "Benue", "B\u00e9nou\u00e9",
                 "Zambezi", "Orange", "Vaal", "Limpopo", "S\u00e9n\u00e9gal", "Bafing", "Volta", "Mouhoun", "Nakanb\u00e9", "Chari",
                 "Okavango", "Cubango", "Kafue", "Shire", "Ruvuma", "Jubba", "Omo", "Sanaga", "Kagera", "Rosetta Branch",
                 "Damietta Branch", "Logone", "Sassandra", "Kwango"}


def build_world(src: Path):
    features = load(src, "ne_110m_admin_0_countries.geojson")
    countries = []
    for f in features:
        p = f["properties"]
        if p.get("CONTINENT") == "Antarctica":
            continue
        rings = shapes(f["geometry"], 0.12, 2, min_area=0.6)
        if rings:
            countries.append(country_record(p, rings))
    rivers = river_records(load(src, "ne_50m_rivers_lake_centerlines.geojson"), 0.25, 1, max_rank=4,
                           names=WORLD_RIVERS)
    lakes = lake_records(load(src, "ne_50m_lakes.geojson"), 0.15, 2, max_rank=1, min_area=2.0)
    write("world.json", {"source": SOURCE, "scale": "1:110m", "countries": countries, "rivers": rivers,
                         "lakes": lakes})


def build_africa(src: Path):
    features = load(src, "ne_50m_admin_0_countries.geojson")
    countries, context = [], []
    for f in features:
        p = f["properties"]
        rings = polygons(f["geometry"])
        if not rings:
            continue
        box = bbox_of(r[0] for r in rings)
        if p.get("CONTINENT") == "Africa":
            rings = shapes(f["geometry"], 0.04, 2, min_area=0.02)
            countries.append(country_record(p, rings))
        elif overlaps(box, AFRICA_BOX):
            rings = shapes(f["geometry"], 0.08, 2, box=AFRICA_BOX, min_area=0.2)
            if rings:
                context.append({"id": iso3(p), "name": COUNTRY_RENAME.get(p.get("NAME_EN"), p.get("NAME_EN")),
                                "rings": rings})
    rivers = river_records(load(src, "ne_50m_rivers_lake_centerlines.geojson"), 0.06, 2, box=AFRICA_BOX,
                           max_rank=6, names=AFRICA_RIVERS)
    lakes = lake_records(load(src, "ne_50m_lakes.geojson"), 0.04, 2, box=AFRICA_BOX, max_rank=4, min_area=0.1)
    write("africa.json", {"source": SOURCE, "scale": "1:50m", "box": AFRICA_BOX, "countries": countries,
                          "context": context, "rivers": rivers, "lakes": lakes})


CAMEROON_RIVERS = {"Sanaga", "Benue", "B\u00e9nou\u00e9", "Logone", "Chari", "Nyong", "Ntem", "Dja", "Sangha", "Mb\u00e9r\u00e9",
                   "Vina", "Lom", "Dj\u00e9rem", "Mayo K\u00e9bi", "Faro", "Wouri", "Mbam", "Kad\u00e9\u00ef", "Boumba", "Niger",
                   "Cross", "Katsina Ala", "Ubangi", "Mungo", "Mayo Tsanaga"}


def build_cameroon(src: Path):
    regions = []
    for f in load(src, "ne_10m_admin_1_states_provinces.geojson"):
        p = f["properties"]
        if p.get("adm0_a3") != "CMR":
            continue
        rings = shapes(f["geometry"], 0.006, 3, min_area=0.0005)
        regions.append({"id": p["iso_3166_2"], "name": p.get("name_en") or p["name"], "name_fr": p["name"],
                        "label": [round(p["longitude"], 3), round(p["latitude"], 3)], "rings": rings})
    context = []
    for f in load(src, "ne_10m_admin_0_countries.geojson"):
        p = f["properties"]
        rings = polygons(f["geometry"])
        if not rings or iso3(p) == "CMR":
            continue
        if overlaps(bbox_of(r[0] for r in rings), CAMEROON_BOX):
            rings = shapes(f["geometry"], 0.01, 3, box=CAMEROON_BOX, min_area=0.002)
            if rings:
                context.append({"id": iso3(p), "name": COUNTRY_RENAME.get(p.get("NAME_EN"), p.get("NAME_EN")),
                                "name_fr": p.get("NAME_FR"),
                                "label": [round(p["LABEL_X"], 2), round(p["LABEL_Y"], 2)], "rings": rings})
    rivers = river_records(load(src, "ne_10m_rivers_lake_centerlines.geojson"), 0.01, 3, box=CAMEROON_BOX,
                           max_rank=10, names=CAMEROON_RIVERS)
    lakes = lake_records(load(src, "ne_10m_lakes.geojson"), 0.008, 3, box=CAMEROON_BOX, max_rank=10, min_area=0.004)
    write("cameroon.json", {"source": SOURCE, "scale": "1:10m", "box": CAMEROON_BOX, "regions": regions,
                            "context": context, "rivers": rivers, "lakes": lakes})


def build_places(src: Path):
    capitals: Dict[str, dict] = {}
    cities = []
    for f in load(src, "ne_10m_populated_places_simple.geojson"):
        p = f["properties"]
        rec = {"name": p["name"], "country": p["adm0_a3"], "lon": round(p["longitude"], 3),
               "lat": round(p["latitude"], 3), "population": int(p.get("pop_max") or 0)}
        if p.get("adm0cap") == 1:
            old = capitals.get(p["adm0_a3"])
            if old is None or rec["population"] > old["population"]:
                capitals[p["adm0_a3"]] = dict(rec, capital=True)
        if p["adm0_a3"] == "CMR" and rec["population"] >= 30000:
            cities.append(dict(rec, capital=p.get("adm0cap") == 1, region_capital=p.get("featurecla") == "Admin-1 capital"))
    write("places.json", {"source": SOURCE, "capitals": sorted(capitals.values(), key=lambda r: r["country"]),
                          "cameroon": sorted(cities, key=lambda r: -r["population"])})


def main(argv: Sequence[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    src = Path(argv[1])
    build_world(src)
    build_africa(src)
    build_cameroon(src)
    build_places(src)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
