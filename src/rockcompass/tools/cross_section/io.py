"""Readers for elevation grids and vector maps, in pure Python (numpy, Pillow and sqlite3 only).

Supported:

- elevation grids: GeoTIFF (single band, read with Pillow and its GeoTIFF tags) and ESRI ASCII grids (.asc);
- vector maps: GeoJSON, ESRI shapefiles (.shp with its .dbf) and GeoPackage (.gpkg).

Vector features come back as ``Feature(kind, parts, props)``: ``kind`` is ``polygon`` (``parts`` is a list of
polygons, each a list of rings), ``line`` (a list of polylines) or ``point`` (a list of points).
"""

from __future__ import annotations

import json
import math
import os
import sqlite3
import struct
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np

from ...errors import SpecError

Point = Tuple[float, float]


# ----------------------------------------------------------------------------
# rasters
# ----------------------------------------------------------------------------

@dataclass
class Raster:
    """A grid of elevations. ``x0, y0`` is the centre of the upper-left cell; rows go south."""

    values: np.ndarray
    x0: float
    y0: float
    dx: float
    dy: float
    nodata: Optional[float] = None
    geographic: bool = False

    def sample(self, xs: Sequence[float], ys: Sequence[float]) -> np.ndarray:
        """Bilinear values at map points (NaN outside the grid or on no-data cells)."""
        v = self.values
        cols = (np.asarray(xs, float) - self.x0) / self.dx
        rows = (self.y0 - np.asarray(ys, float)) / self.dy
        nr, nc = v.shape
        out = np.full(cols.shape, np.nan)
        ok = (cols >= -0.5) & (cols <= nc - 0.5) & (rows >= -0.5) & (rows <= nr - 0.5)
        c = np.clip(cols[ok], 0, nc - 1)
        r = np.clip(rows[ok], 0, nr - 1)
        c0 = np.clip(np.floor(c).astype(int), 0, max(nc - 2, 0))
        r0 = np.clip(np.floor(r).astype(int), 0, max(nr - 2, 0))
        fc = c - c0
        fr = r - r0
        c1 = np.minimum(c0 + 1, nc - 1)
        r1 = np.minimum(r0 + 1, nr - 1)
        q = [v[r0, c0], v[r0, c1], v[r1, c0], v[r1, c1]]
        val = (q[0] * (1 - fc) * (1 - fr) + q[1] * fc * (1 - fr) + q[2] * (1 - fc) * fr + q[3] * fc * fr)
        if self.nodata is not None:
            bad = np.zeros(val.shape, bool)
            for corner in q:
                bad |= np.isclose(corner, self.nodata)
            val = np.where(bad, np.nan, val)
        out[ok] = val
        return out


def grid_raster(origin: Point, cell: float, values: List[List[float]], nodata: Optional[float] = None,
                geographic: bool = False) -> Raster:
    return Raster(np.asarray(values, float), float(origin[0]), float(origin[1]), float(cell), float(cell),
                  nodata, geographic)


def read_ascii_grid(path: str) -> Raster:
    head: Dict[str, str] = {}
    with open(path, "r", encoding="ascii", errors="replace") as fh:
        lines = fh.read().split("\n")
    i = 0
    while i < len(lines) and lines[i].strip() and lines[i].strip()[0].isalpha():
        k, v = lines[i].split()[:2]
        head[k.lower()] = v
        i += 1
    try:
        nc, nr, cell = int(head["ncols"]), int(head["nrows"]), float(head["cellsize"])
    except KeyError as exc:
        raise SpecError(f"{path}: not an ESRI ASCII grid (missing {exc})") from None
    data = np.array(" ".join(lines[i:]).split(), float)
    if data.size < nc * nr:
        raise SpecError(f"{path}: the grid holds {data.size} values, {nc * nr} expected")
    vals = data[:nc * nr].reshape(nr, nc)
    if "xllcorner" in head:
        x0 = float(head["xllcorner"]) + cell / 2
    else:
        x0 = float(head["xllcenter"])
    if "yllcorner" in head:
        y0 = float(head["yllcorner"]) + (nr - 0.5) * cell
    else:
        y0 = float(head["yllcenter"]) + (nr - 1) * cell
    nod = float(head["nodata_value"]) if "nodata_value" in head else None
    geo = abs(x0) <= 360 and abs(y0) <= 90 and cell < 1
    return Raster(vals, x0, y0, cell, cell, nod, geo)


def read_geotiff(path: str) -> Raster:
    try:
        from PIL import Image
    except ImportError:  # pragma: no cover - Pillow is a dependency
        raise SpecError("reading a GeoTIFF needs Pillow") from None
    Image.MAX_IMAGE_PIXELS = None
    try:
        img = Image.open(path)
        tags = img.tag_v2
        vals = np.array(img, dtype=float)
    except Exception as exc:  # noqa: BLE001 - Pillow raises many kinds of errors
        raise SpecError(f"{path}: cannot read this GeoTIFF ({exc}); save it as an uncompressed or LZW GeoTIFF, "
                        "single band, or as an ASCII grid (.asc)") from None
    if vals.ndim == 3:
        vals = vals[:, :, 0]
    scale = tags.get(33550)
    tie = tags.get(33922)
    matrix = tags.get(34264)
    keys = tags.get(34735) or ()
    geokeys = {int(keys[i]): keys[i + 3] for i in range(4, len(keys) - 3, 4)} if len(keys) >= 4 else {}
    area = geokeys.get(1025, 1) != 2
    if scale and tie:
        sx, sy = float(scale[0]), float(scale[1])
        i, j, x, y = float(tie[0]), float(tie[1]), float(tie[3]), float(tie[4])
        x0 = x - i * sx + (sx / 2 if area else 0)
        y0 = y + j * sy - (sy / 2 if area else 0)
    elif matrix and len(matrix) >= 8:
        sx, sy = float(matrix[0]), -float(matrix[5])
        if abs(float(matrix[1])) > 1e-12 or abs(float(matrix[4])) > 1e-12:
            raise SpecError(f"{path}: rotated GeoTIFFs are not supported; reproject it to a north-up grid")
        x0 = float(matrix[3]) + (sx / 2 if area else 0)
        y0 = float(matrix[7]) - (sy / 2 if area else 0)
    else:
        raise SpecError(f"{path}: this TIFF has no georeferencing (ModelPixelScale and ModelTiepoint tags)")
    nod = tags.get(42113)
    nodata = None
    if nod is not None:
        try:
            nodata = float(str(nod).strip().strip("\x00"))
        except ValueError:
            nodata = None
    geographic = geokeys.get(1024) == 2 or (abs(x0) <= 360 and abs(y0) <= 90 and sx < 0.1)
    return Raster(vals, x0, y0, sx, abs(sy), nodata, geographic)


def read_raster(path: str) -> Raster:
    if not os.path.isfile(path):
        raise SpecError(f"DEM file not found: {path}")
    ext = os.path.splitext(path)[1].lower()
    if ext in (".asc", ".txt"):
        return read_ascii_grid(path)
    if ext in (".tif", ".tiff", ".gtiff"):
        return read_geotiff(path)
    raise SpecError(f"{path}: unsupported DEM format '{ext}' (use a GeoTIFF or an ESRI ASCII grid)")


# ----------------------------------------------------------------------------
# vector features
# ----------------------------------------------------------------------------

@dataclass
class Feature:
    kind: str  # polygon, line or point
    parts: list
    props: Dict[str, Any] = field(default_factory=dict)


def _from_geojson_geometry(geom: Dict[str, Any], props: Dict[str, Any]) -> List[Feature]:
    if not geom:
        return []
    t = geom.get("type")
    c = geom.get("coordinates")

    def xy(p):
        return (float(p[0]), float(p[1]))

    if t == "Polygon":
        return [Feature("polygon", [[[xy(p) for p in ring] for ring in c]], props)]
    if t == "MultiPolygon":
        return [Feature("polygon", [[[xy(p) for p in ring] for ring in poly] for poly in c], props)]
    if t == "LineString":
        return [Feature("line", [[xy(p) for p in c]], props)]
    if t == "MultiLineString":
        return [Feature("line", [[xy(p) for p in line] for line in c], props)]
    if t == "Point":
        return [Feature("point", [xy(c)], props)]
    if t == "MultiPoint":
        return [Feature("point", [xy(p) for p in c], props)]
    if t == "GeometryCollection":
        out: List[Feature] = []
        for g in geom.get("geometries", []):
            out.extend(_from_geojson_geometry(g, props))
        return out
    return []


def from_geojson(data: Any) -> List[Feature]:
    if isinstance(data, list):
        return [f for item in data for f in from_geojson(item)]
    if not isinstance(data, dict):
        raise SpecError("GeoJSON must be an object (a FeatureCollection, a Feature or a geometry)")
    t = data.get("type")
    if t == "FeatureCollection":
        return [f for item in data.get("features", []) for f in from_geojson(item)]
    if t == "Feature":
        return _from_geojson_geometry(data.get("geometry") or {}, dict(data.get("properties") or {}))
    return _from_geojson_geometry(data, {})


# -- shapefile ----------------------------------------------------------------

def _read_dbf(path: str) -> List[Dict[str, Any]]:
    if not os.path.isfile(path):
        return []
    enc = "latin-1"
    cpg = os.path.splitext(path)[0] + ".cpg"
    if os.path.isfile(cpg):
        with open(cpg, "r", encoding="ascii", errors="ignore") as fh:
            name = fh.read().strip().lower()
        enc = "utf-8" if "utf" in name and "8" in name else enc
    with open(path, "rb") as fh:
        raw = fh.read()
    n, hlen, rlen = struct.unpack("<IHH", raw[4:12])
    fields = []
    pos = 32
    while pos + 32 <= hlen and raw[pos] != 0x0D:
        name = raw[pos:pos + 11].split(b"\x00")[0].decode(enc, "replace")
        ftype = chr(raw[pos + 11])
        flen = raw[pos + 16]
        fields.append((name, ftype, flen))
        pos += 32
    rows = []
    for r in range(n):
        start = hlen + r * rlen
        rec = raw[start:start + rlen]
        if not rec:
            break
        off = 1
        row: Dict[str, Any] = {}
        for name, ftype, flen in fields:
            text = rec[off:off + flen].decode(enc, "replace").strip()
            off += flen
            if ftype in "NF":
                try:
                    row[name] = float(text) if text else None
                except ValueError:
                    row[name] = None
            elif ftype == "L":
                row[name] = text.upper() in ("Y", "T")
            else:
                row[name] = text
        rows.append(row)
    return rows


def read_shapefile(path: str) -> List[Feature]:
    with open(path, "rb") as fh:
        raw = fh.read()
    if len(raw) < 100 or struct.unpack(">i", raw[:4])[0] != 9994:
        raise SpecError(f"{path}: not an ESRI shapefile")
    props = _read_dbf(os.path.splitext(path)[0] + ".dbf")
    out: List[Feature] = []
    pos = 100
    index = 0
    while pos + 8 <= len(raw):
        _, length = struct.unpack(">ii", raw[pos:pos + 8])
        body = raw[pos + 8:pos + 8 + 2 * length]
        pos += 8 + 2 * length
        p = props[index] if index < len(props) else {}
        index += 1
        if len(body) < 4:
            continue
        st = struct.unpack("<i", body[:4])[0]
        base = st % 10
        if st == 0:
            continue
        if base == 1:
            x, y = struct.unpack("<dd", body[4:20])
            out.append(Feature("point", [(x, y)], p))
        elif base == 8:
            npts = struct.unpack("<i", body[36:40])[0]
            pts = [struct.unpack("<dd", body[40 + 16 * i:56 + 16 * i]) for i in range(npts)]
            out.append(Feature("point", pts, p))
        elif base in (3, 5):
            nparts, npts = struct.unpack("<ii", body[36:44])
            starts = list(struct.unpack(f"<{nparts}i", body[44:44 + 4 * nparts]))
            ptpos = 44 + 4 * nparts
            pts = [struct.unpack("<dd", body[ptpos + 16 * i:ptpos + 16 * i + 16]) for i in range(npts)]
            rings = [pts[a:b] for a, b in zip(starts, starts[1:] + [npts])]
            if base == 3:
                out.append(Feature("line", rings, p))
            else:
                out.append(Feature("polygon", _group_rings(rings), p))
    return out


def _signed_area(ring: Sequence[Point]) -> float:
    return 0.5 * sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(ring, list(ring[1:]) + [ring[0]]))


def _group_rings(rings: List[List[Point]]) -> List[List[List[Point]]]:
    """Shapefile rings: clockwise outer rings, each followed by its holes."""
    polys: List[List[List[Point]]] = []
    for ring in rings:
        if _signed_area(ring) <= 0 or not polys:
            polys.append([ring])
        else:
            polys[-1].append(ring)
    return polys


# -- GeoPackage ---------------------------------------------------------------

class _Wkb:
    def __init__(self, data: bytes, pos: int = 0) -> None:
        self.d = data
        self.p = pos

    def geom(self):
        order = "<" if self.d[self.p] == 1 else ">"
        t = struct.unpack(order + "I", self.d[self.p + 1:self.p + 5])[0]
        self.p += 5
        dims = 2
        if t & 0x80000000:
            dims += 1
        if t & 0x40000000:
            dims += 1
        t &= 0x0FFFFFFF
        if t >= 3000:
            dims, t = 4, t - 3000
        elif t >= 2000:
            dims, t = 3, t - 2000
        elif t >= 1000:
            dims, t = 3, t - 1000

        def u32():
            v = struct.unpack(order + "I", self.d[self.p:self.p + 4])[0]
            self.p += 4
            return v

        def pts(n):
            fmt = order + "d" * dims
            size = 8 * dims
            out = []
            for _ in range(n):
                vals = struct.unpack(fmt, self.d[self.p:self.p + size])
                out.append((vals[0], vals[1]))
                self.p += size
            return out

        if t == 1:
            return ("point", pts(1))
        if t == 2:
            return ("line", [pts(u32())])
        if t == 3:
            return ("polygon", [[pts(u32()) for _ in range(u32())]])
        if t in (4, 5, 6, 7):
            n = u32()
            kinds = []
            parts: list = []
            for _ in range(n):
                k, ps = self.geom()
                kinds.append(k)
                parts.extend(ps)
            kind = kinds[0] if kinds else {4: "point", 5: "line", 6: "polygon"}.get(t, "point")
            return (kind, parts)
        raise SpecError(f"unsupported geometry type {t} in the GeoPackage")


def _gpkg_geometry(blob: bytes):
    if not blob:
        return None
    if blob[:2] != b"GP":
        return _Wkb(blob).geom()
    flags = blob[3]
    if flags & 0x10:
        return None
    env = (flags >> 1) & 0x07
    env_size = {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}.get(env, 0)
    return _Wkb(blob, 8 + env_size).geom()


def gpkg_layers(path: str) -> List[str]:
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        rows = con.execute("SELECT table_name FROM gpkg_contents WHERE data_type='features'").fetchall()
    except sqlite3.DatabaseError as exc:
        raise SpecError(f"{path}: not a GeoPackage ({exc})") from None
    finally:
        con.close()
    return [r[0] for r in rows]


def read_geopackage(path: str, layer: Optional[str] = None, want: Optional[str] = None) -> List[Feature]:
    layers = gpkg_layers(path)
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        geomcols = dict(con.execute("SELECT table_name, column_name FROM gpkg_geometry_columns").fetchall())
        chosen = None
        if layer:
            if layer not in layers:
                raise SpecError(f"{path}: no layer '{layer}'; layers: {', '.join(layers)}")
            chosen = layer
        if chosen is None:
            for name in layers:
                feats = _gpkg_table(con, name, geomcols.get(name, "geom"))
                if want is None or any(f.kind == want for f in feats):
                    return feats
            return []
        return _gpkg_table(con, chosen, geomcols.get(chosen, "geom"))
    finally:
        con.close()


def _gpkg_table(con, table: str, gcol: str) -> List[Feature]:
    cur = con.execute(f'SELECT * FROM "{table}"')
    names = [d[0] for d in cur.description]
    out: List[Feature] = []
    for row in cur.fetchall():
        props = {n: v for n, v in zip(names, row) if n != gcol and not isinstance(v, bytes)}
        g = _gpkg_geometry(row[names.index(gcol)]) if gcol in names else None
        if g:
            out.append(Feature(g[0], g[1], props))
    return out


def read_vector(source: Any, layer: Optional[str] = None, want: Optional[str] = None,
                base_path: Optional[str] = None) -> List[Feature]:
    """Features from a path, a GeoPackage table name (with ``base_path``), GeoJSON or a list of points."""
    if isinstance(source, (dict, list)):
        if isinstance(source, list) and source and isinstance(source[0], dict) and "type" not in source[0]:
            out = []
            for item in source:
                item = dict(item)
                try:
                    x, y = float(item.pop("x")), float(item.pop("y"))
                except KeyError:
                    raise SpecError("a measurement in a list needs 'x' and 'y' (map coordinates)") from None
                out.append(Feature("point", [(x, y)], item))
            return out
        return from_geojson(source)
    path = str(source)
    if not os.path.isfile(path):
        if base_path and base_path.lower().endswith(".gpkg") and os.path.isfile(base_path):
            return read_geopackage(base_path, path, want)
        raise SpecError(f"map file not found: {path}")
    ext = os.path.splitext(path)[1].lower()
    if ext in (".geojson", ".json"):
        with open(path, "r", encoding="utf-8") as fh:
            return from_geojson(json.load(fh))
    if ext == ".shp":
        return read_shapefile(path)
    if ext == ".gpkg":
        return read_geopackage(path, layer, want)
    raise SpecError(f"{path}: unsupported map format '{ext}' (use GeoJSON, a shapefile or a GeoPackage)")


# ----------------------------------------------------------------------------
# geometry on the line
# ----------------------------------------------------------------------------

def _seg_cross(a: Point, b: Point, c: Point, d: Point) -> Optional[Tuple[float, float]]:
    """Parameters (t on ab, u on cd) where two segments cross, or None."""
    rx, ry = b[0] - a[0], b[1] - a[1]
    sx, sy = d[0] - c[0], d[1] - c[1]
    den = rx * sy - ry * sx
    if abs(den) < 1e-15:
        return None
    qx, qy = c[0] - a[0], c[1] - a[1]
    t = (qx * sy - qy * sx) / den
    u = (qx * ry - qy * rx) / den
    if -1e-12 <= t <= 1 + 1e-12 and -1e-12 <= u <= 1 + 1e-12:
        return t, u
    return None


def inside(pt: Point, rings: Sequence[Sequence[Point]]) -> bool:
    """Even-odd test over all rings of a polygon."""
    x, y = pt
    hit = False
    for ring in rings:
        n = len(ring)
        for i in range(n):
            x0, y0 = ring[i]
            x1, y1 = ring[(i + 1) % n]
            if (y0 > y) != (y1 > y):
                xc = x0 + (y - y0) * (x1 - x0) / (y1 - y0)
                if xc > x:
                    hit = not hit
    return hit


def runs_along(start: Point, end: Point, polygons: Sequence[Tuple[str, list]]) -> List[Tuple[float, float, Optional[str]]]:
    """Pieces of the line ``start``-``end`` in each polygon: (t0, t1, value), t from 0 to 1."""
    ts = {0.0, 1.0}
    for _, parts in polygons:
        for rings in parts:
            for ring in rings:
                for i in range(len(ring)):
                    hit = _seg_cross(start, end, ring[i], ring[(i + 1) % len(ring)])
                    if hit:
                        ts.add(min(1.0, max(0.0, hit[0])))
    ts_sorted = sorted(ts)
    runs: List[Tuple[float, float, Optional[str]]] = []
    for t0, t1 in zip(ts_sorted, ts_sorted[1:]):
        if t1 - t0 < 1e-9:
            continue
        tm = (t0 + t1) / 2
        pm = (start[0] + tm * (end[0] - start[0]), start[1] + tm * (end[1] - start[1]))
        value = None
        for name, parts in polygons:
            if any(inside(pm, rings) for rings in parts):
                value = name
                break
        if runs and runs[-1][2] == value:
            runs[-1] = (runs[-1][0], t1, value)
        else:
            runs.append((t0, t1, value))
    return runs


def crossings(start: Point, end: Point, lines: Sequence[Sequence[Point]]) -> List[Tuple[float, Point, Point]]:
    """Where polylines cross the line: (t, crossing point, direction of the crossed segment)."""
    out = []
    for line in lines:
        for a, b in zip(line, line[1:]):
            hit = _seg_cross(start, end, a, b)
            if hit:
                t = hit[0]
                p = (start[0] + t * (end[0] - start[0]), start[1] + t * (end[1] - start[1]))
                out.append((t, p, (b[0] - a[0], b[1] - a[1])))
    out.sort(key=lambda h: h[0])
    return out


EARTH_RADIUS = 6371008.8


def distance(a: Point, b: Point, geographic: bool) -> float:
    """Distance in metres (map units when not geographic)."""
    if not geographic:
        return math.hypot(b[0] - a[0], b[1] - a[1])
    lon1, lat1, lon2, lat2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 2 * EARTH_RADIUS * math.asin(min(1.0, math.sqrt(h)))


def bearing(a: Point, b: Point, geographic: bool) -> float:
    """Azimuth of the line from a to b, in degrees."""
    if not geographic:
        return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) % 360
    lon1, lat1, lon2, lat2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    y = math.sin(lon2 - lon1) * math.cos(lat2)
    x = math.cos(lat1) * math.sin(lat2) - math.sin(lat1) * math.cos(lat2) * math.cos(lon2 - lon1)
    return math.degrees(math.atan2(y, x)) % 360
