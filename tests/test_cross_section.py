"""Profiles, sections, map readers and drawing of the ``cross_section`` tool."""

import json
import math
import sqlite3
import struct

import numpy as np
import pytest
from PIL import Image, TiffImagePlugin

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.cross_section.engine import compass, nice, nice_step
from rockcompass.tools.cross_section.io import (bearing, crossings, distance, from_geojson, grid_raster, inside,
                                                read_ascii_grid, read_geopackage, read_geotiff, read_shapefile,
                                                read_vector, runs_along)
from rockcompass.tools.cross_section.schema import CrossSectionSpec
from rockcompass.tools.cross_section.tool import simplify


def draw(**data):
    return rc.draw("cross_section", data)


def facts(**data):
    return draw(**data).facts


PROFILE = [[0, 300], [500, 340], [1000, 400], [1500, 380], [2000, 320], [2500, 300], [3000, 330]]
UNITS = [{"name": "a", "lithology": "shale", "thickness": 200},
         {"name": "b", "lithology": "sandstone", "thickness": 100},
         {"name": "c", "lithology": "limestone"}]


def layered(**extra):
    data = {"profile": PROFILE, "units": UNITS,
            "contacts": [{"x": 800, "base_of": "b", "dip": 20, "toward": "right"},
                         {"x": 1300, "base_of": "c", "dip": 20, "toward": "right"}]}
    data.update(extra)
    return data


# -- helpers -------------------------------------------------------------------
def test_compass_and_nice_numbers():
    assert compass(0) == "N" and compass(135) == "SE" and compass(359) == "N" and compass(247.5) == "WSW"
    assert nice(7812) in (7500, 8000, 10000)
    assert nice_step(1000, 5) in (200, 250)


def test_simplify_keeps_ends_and_drops_collinear_points():
    pts = [(i * 0.1, 0.0) for i in range(50)] + [(5.0, 1.0)]
    out = simplify(pts)
    assert out[0] == pts[0] and out[-1] == pts[-1] and len(out) <= 4


# -- schema ----------------------------------------------------------------------
def test_aliases_and_order():
    spec = CrossSectionSpec.model_validate({"topography": PROFILE, "layers": list(reversed(UNITS)),
                                             "units_order": "youngest_first", "ve": 2})
    assert [u.name for u in spec.units] == ["a", "b", "c"]
    assert spec.vertical_exaggeration == 2 and len(spec.profile) == 7


@pytest.mark.parametrize("data, message", [
    ({"profile": [[0, 1], [0, 2]]}, "must grow"),
    ({"distance_unit": "map_cm", "profile": PROFILE}, "map_scale"),
    ({"profile": PROFILE, "contacts": [{"x": 1, "base_of": "b", "dip": 0}]}, "units"),
    ({"profile": PROFILE, "units": UNITS, "contacts": [{"x": 1, "base_of": "a", "dip": 0}]}, "oldest"),
    ({"profile": PROFILE, "units": UNITS, "contacts": [{"x": 1, "base_of": "b", "dip": 30}]}, "toward"),
    ({"profile": PROFILE, "faults": [{"x": 1, "kind": "sideways"}]}, "fault kind"),
    ({"dem": {"path": "dem.tif"}}, "line"),
])
def test_invalid_specs(data, message):
    with pytest.raises(SpecError, match=message):
        draw(**data)


def test_vertical_fault_alias_sets_dip_90():
    spec = CrossSectionSpec.model_validate({"profile": PROFILE, "faults": [{"x": 1000, "kind": "faille verticale"}]})
    assert spec.faults[0].kind == "vertical" and spec.faults[0].dip == 90


# -- topographic profile ---------------------------------------------------------
def test_topographic_profile_facts():
    f = facts(profile=PROFILE, azimuth=90)
    assert f["level"] == 1 and f["direction"] == "W to E"
    t = f["topography"]
    assert t["min_elevation"] == 300 and t["max_elevation"] == 400 and t["max_at"] == 1000
    assert t["relief"] == 100
    assert t["total_climb"] == pytest.approx(130) and t["total_descent"] == pytest.approx(100)
    assert t["steepest_slope_percent"] == pytest.approx(12.0)
    assert "units" in " ".join(f["missing"])


def test_map_distances_and_round_scales():
    f = facts(profile=[[0, 620], [4, 700], [10, 640]], distance_unit="map_cm", map_scale=50000)
    assert f["length_m"] == 5000
    assert f["horizontal_scale"] == "1:50 000"
    assert f["vertical_scale"].replace(" ", "")[2:].isdigit()
    v = int(f["vertical_scale"].split(":")[1].replace(" ", ""))
    assert v % 500 == 0 and f["vertical_exaggeration"] >= 1


def test_feet_and_given_exaggeration():
    f = facts(profile=PROFILE, elevation_unit="ft", vertical_exaggeration=10)
    assert f["vertical_exaggeration"] == 10
    assert f["topography"]["elevation_unit"] == "ft"


def test_profile_statement_strip():
    fig = draw(profile=PROFILE, statement=True)
    assert "rotate=90" in fig.tikz and "line width=1.1pt" not in fig.tikz
    assert fig.facts["topography"]["max_elevation"] == 400


# -- geological section ---------------------------------------------------------
def test_apparent_dip():
    f = facts(**layered(contacts=[{"x": 800, "base_of": "b", "dip": 40, "dip_direction": 60},
                                  {"x": 1300, "base_of": "c", "dip": 40, "dip_direction": 60}], azimuth=90))
    c = f["contacts"][0]
    expected = math.degrees(math.atan(math.tan(math.radians(40)) * math.cos(math.radians(30))))
    assert c["apparent_dip"] == pytest.approx(expected, abs=0.1)
    assert c["dips_toward"] == "A'"


def test_dip_perpendicular_to_the_line_is_flat():
    f = facts(**layered(contacts=[{"x": 800, "base_of": "b", "dip": 40, "dip_direction": 0}], azimuth=90))
    assert f["contacts"][0]["apparent_dip"] == pytest.approx(0, abs=0.01)


def test_section_level_outcrops_and_wells():
    f = facts(**layered(wells=[{"x": 2000, "label": "W"}]))
    assert f["level"] == 2
    assert [o["unit"] for o in f["outcrops"]][:3] == ["a", "b", "c"]
    tops = f["wells"][0]["tops"]
    assert [t["top_of"] for t in tops] == ["b", "a"] and tops[0]["base_of"] == "c"
    # both bases come from the contacts: 12 m of relief and 500 m apart at 20 degrees
    gap = 388 - 376 + 500 * math.tan(math.radians(20))
    assert tops[1]["depth"] - tops[0]["depth"] == pytest.approx(gap, rel=0.02)
    th = f["thicknesses"][0]
    assert th["unit"] == "b" and th["measured"] == pytest.approx(gap * math.cos(math.radians(20)), rel=0.05)
    assert "thickness of about" in " ".join(f["warnings"])


def test_missing_base_from_thickness():
    f = facts(**layered(contacts=[{"x": 1300, "base_of": "c", "dip": 20, "toward": "right"}],
                        wells=[{"x": 2500}]))
    tops = f["wells"][0]["tops"]
    assert [t["top_of"] for t in tops] == ["b", "a"]


def test_fault_throw_and_sides():
    f = facts(**layered(faults=[{"x": 1700, "kind": "normal", "dip": 60, "toward": "right", "throw": 50}]))
    fl = f["faults"][0]
    assert fl["kind"] == "normal" and fl["throw"] == 50 and fl["downthrown_side"] == "end side"
    assert fl["hanging_wall"] == "end side"
    f2 = facts(**layered(faults=[{"x": 1700, "kind": "reverse", "dip": 60, "toward": "right", "throw": 50}]))
    assert f2["faults"][0]["downthrown_side"] == "start side"


def test_unconformity_cuts_older_boundaries():
    units = UNITS + [{"name": "d", "lithology": "conglomerate", "unconformity": True}]
    f = facts(**layered(units=units, contacts=[
        {"x": 800, "base_of": "b", "dip": 40, "toward": "right"},
        {"x": 1300, "base_of": "c", "dip": 40, "toward": "right"},
        {"x": 1800, "base_of": "d", "dip": 2, "toward": "right"}]))
    assert f["unconformities"] and "d" in json.dumps(f["unconformities"])


def test_intrusions_are_not_layers():
    units = UNITS + [{"name": "g", "lithology": "granite"}, {"name": "dk", "lithology": "basalt"}]
    f = facts(**layered(units=units, bodies=[{"unit": "g", "points": [[1800, 0], [2600, 0], [2200, 250]]}],
                        dykes=[{"x": 600, "width": 40, "unit": "dk"}], wells=[{"x": 2200}]))
    text = json.dumps(f.get("warnings", []))
    assert "'g'" not in text and "'dk'" not in text
    kinds = [t.get("top_of") or t.get("base_of") for t in f["wells"][0]["tops"]]
    assert "g" in kinds


def test_inconsistent_contacts_warn():
    f = facts(**layered(contacts=[{"x": 800, "base_of": "c", "dip": 10, "toward": "left"},
                                  {"x": 900, "base_of": "b", "dip": 60, "toward": "right"}]))
    assert f["warnings"]


def test_section_statement_hides_depth():
    full = draw(**layered())
    st = draw(**layered(statement=True))
    assert len(st.tikz) < len(full.tikz)
    assert st.facts["contacts"] == full.facts["contacts"]


def test_kink_style_and_french():
    fig = draw(**layered(style="kink", language="fr", symbols="french"))
    assert "Altitude" in fig.tikz and "gende" in fig.tikz


def test_tikz_stays_small():
    fig = draw(**layered(profile=[[i * 10, 300 + 50 * math.sin(i / 20)] for i in range(301)]))
    assert len(fig.tikz) < 400_000


# -- rasters ------------------------------------------------------------------------
def _write_tif(path, values, x0, y0, cell):
    img = Image.fromarray(np.asarray(values, dtype=np.float32), mode="F")
    info = TiffImagePlugin.ImageFileDirectory_v2()
    info[33550] = (float(cell), float(cell), 0.0)
    info[33922] = (0.0, 0.0, 0.0, float(x0), float(y0), 0.0)
    info.tagtype[33550] = 12  # DOUBLE
    info.tagtype[33922] = 12
    img.save(str(path), tiffinfo=info)


def ramp(nr=20, nc=30):
    return [[100 + 10 * c for c in range(nc)] for _ in range(nr)]


def test_geotiff_and_ascii_grid(tmp_path):
    tif = tmp_path / "dem.tif"
    _write_tif(tif, ramp(), 1000, 2000, 10)
    r = read_geotiff(str(tif))
    assert r.dx == 10 and r.x0 == pytest.approx(1005) and r.y0 == pytest.approx(1995)
    assert r.sample([1005, 1015], [1990, 1990]) == pytest.approx([100, 110])
    asc = tmp_path / "dem.asc"
    rows = ramp(4, 5)
    asc.write_text("ncols 5\nnrows 4\nxllcorner 0\nyllcorner 0\ncellsize 10\nNODATA_value -9999\n"
                   + "\n".join(" ".join(str(v) for v in row) for row in rows))
    a = read_ascii_grid(str(asc))
    assert a.x0 == pytest.approx(5) and a.y0 == pytest.approx(35)
    assert a.sample([10], [20]) == pytest.approx([105])


def test_section_from_dem_file(tmp_path):
    tif = tmp_path / "dem.tif"
    _write_tif(tif, ramp(), 1000, 2000, 10)
    f = facts(dem={"path": str(tif)}, line={"start": [1010, 1900], "end": [1280, 1900]})
    assert f["level"] == 1 and f["azimuth"] == 90
    assert f["length_m"] == pytest.approx(270)
    assert f["topography"]["min_elevation"] == pytest.approx(105, abs=1)


def test_inline_grid():
    r = grid_raster((0, 30), 10, [[0, 10], [20, 30], [40, 50], [60, 70]])
    assert r.sample([5], [15]) == pytest.approx([35])


# -- vector maps -----------------------------------------------------------------
def band(x0, x1, code):
    return {"type": "Feature", "properties": {"CODE": code},
            "geometry": {"type": "Polygon", "coordinates": [[[x0, 0], [x1, 0], [x1, 100], [x0, 100], [x0, 0]]]}}


BANDS = {"type": "FeatureCollection", "features": [band(0, 40, "a"), band(40, 70, "b"), band(70, 100, "c")]}


def test_geometry_helpers():
    feats = from_geojson(BANDS)
    assert inside((50, 50), feats[1].parts[0]) and not inside((10, 50), feats[1].parts[0])
    runs = runs_along((0, 50), (100, 50), [(f.props["CODE"], f.parts) for f in feats])
    assert [r[2] for r in runs] == ["a", "b", "c"]
    assert runs[1][0] == pytest.approx(0.4) and runs[1][1] == pytest.approx(0.7)
    assert crossings((0, 50), (100, 50), [[(60, 0), (60, 100)]])[0][0] == pytest.approx(0.6)
    assert distance((0, 0), (3, 4), False) == 5
    assert distance((0, 0), (1, 0), True) == pytest.approx(111195, rel=0.01)
    assert bearing((0, 0), (0, 10), False) == pytest.approx(0)
    assert bearing((0, 0), (10, 0), False) == pytest.approx(90)


def test_section_from_inline_map():
    grid = {"origin": [0, 100], "cell": 10, "values": [[200 + c for c in range(11)] for _ in range(11)]}
    f = facts(dem={"grid": grid}, line={"start": [0, 50], "end": [100, 50]},
              map={"features": BANDS, "measurements": [{"x": 40, "y": 52, "dip": 30, "dip_direction": 90},
                                                       {"x": 70, "y": 48, "dip": 30, "dip_direction": 90}]},
              units=[{"name": "a"}, {"name": "b"}, {"name": "c"}])
    assert f["level"] == 3
    assert [c["base_of"] for c in f["contacts"]] == ["b", "c"]
    assert all(c["dip"] == 30 for c in f["contacts"])


def test_map_without_units_draws_outcrops():
    grid = {"origin": [0, 100], "cell": 10, "values": [[200 + c for c in range(11)] for _ in range(11)]}
    fig = draw(dem={"grid": grid}, line={"start": [0, 50], "end": [100, 50]}, map={"features": BANDS})
    assert [o["unit"] for o in fig.facts["outcrops"]] == ["a", "b", "c"]


def _shp(path, polygons, codes):
    records = b""
    for i, ring in enumerate(polygons, start=1):
        xs, ys = [p[0] for p in ring], [p[1] for p in ring]
        body = struct.pack("<i4d2i", 5, min(xs), min(ys), max(xs), max(ys), 1, len(ring)) + struct.pack("<i", 0)
        body += b"".join(struct.pack("<2d", *p) for p in ring)
        records += struct.pack(">2i", i, len(body) // 2) + body
    header = struct.pack(">7i", 9994, 0, 0, 0, 0, 0, (100 + len(records)) // 2) + struct.pack("<2i", 1000, 5)
    header += struct.pack("<8d", 0, 0, 100, 100, 0, 0, 0, 0)
    path.write_bytes(header + records)
    fields = struct.pack("<11sc4xBB14x", b"CODE", b"C", 10, 0)
    hlen = 32 + len(fields) + 1
    dbf = struct.pack("<4BIHH20x", 3, 126, 1, 1, len(codes), hlen, 11) + fields + b"\r"
    dbf += b"".join(b" " + c.ljust(10).encode() for c in codes) + b"\x1a"
    path.with_suffix(".dbf").write_bytes(dbf)


def test_shapefile_reader(tmp_path):
    shp = tmp_path / "geology.shp"
    rings = [[(x0, 0), (x0, 100), (x1, 100), (x1, 0), (x0, 0)] for x0, x1 in ((0, 40), (40, 70), (70, 100))]
    _shp(shp, rings, ["a", "b", "c"])
    feats = read_shapefile(str(shp))
    assert [f.props["CODE"] for f in feats] == ["a", "b", "c"]
    assert feats[0].kind == "polygon"
    assert [f.props["CODE"] for f in read_vector(str(shp))] == ["a", "b", "c"]


def _wkb_polygon(ring):
    return struct.pack("<BIII", 1, 3, 1, len(ring)) + b"".join(struct.pack("<2d", *p) for p in ring)


def _wkb_point(x, y):
    return struct.pack("<BI2d", 1, 1, x, y)


def test_geopackage_reader(tmp_path):
    path = tmp_path / "geology.gpkg"
    con = sqlite3.connect(str(path))
    con.execute("CREATE TABLE gpkg_contents (table_name TEXT, data_type TEXT)")
    con.execute("CREATE TABLE gpkg_geometry_columns (table_name TEXT, column_name TEXT)")
    con.execute("CREATE TABLE units (fid INTEGER PRIMARY KEY, geom BLOB, CODE TEXT)")
    con.execute("CREATE TABLE dips (fid INTEGER PRIMARY KEY, geom BLOB, dip REAL, dip_direction REAL)")
    gp = b"GP\x00\x01" + struct.pack("<i", 0)  # header, no envelope
    for x0, x1, code in ((0, 40, "a"), (40, 70, "b"), (70, 100, "c")):
        ring = [(x0, 0), (x1, 0), (x1, 100), (x0, 100), (x0, 0)]
        con.execute("INSERT INTO units (geom, CODE) VALUES (?, ?)", (gp + _wkb_polygon(ring), code))
    con.execute("INSERT INTO dips (geom, dip, dip_direction) VALUES (?, 25, 90)", (gp + _wkb_point(41, 50),))
    for t in ("units", "dips"):
        con.execute("INSERT INTO gpkg_contents VALUES (?, 'features')", (t,))
        con.execute("INSERT INTO gpkg_geometry_columns VALUES (?, 'geom')", (t,))
    con.commit()
    con.close()
    feats = read_geopackage(str(path), "units")
    assert [f.props["CODE"] for f in feats] == ["a", "b", "c"] and feats[0].kind == "polygon"
    assert read_geopackage(str(path), want="point")[0].props["dip"] == 25
    grid = {"origin": [0, 100], "cell": 10, "values": [[200] * 11 for _ in range(11)]}
    f = facts(dem={"grid": grid}, line={"start": [0, 50], "end": [100, 50]},
              map={"path": str(path), "layer": "units", "measurements": "dips"},
              units=[{"name": "a"}, {"name": "b", "thickness": 50}, {"name": "c"}])
    assert f["contacts"][0]["dip"] == 25
    with pytest.raises(SpecError, match="no layer"):
        read_geopackage(str(path), "faults")


def test_unknown_map_format(tmp_path):
    bad = tmp_path / "map.kml"
    bad.write_text("<kml/>")
    with pytest.raises(SpecError, match="unsupported"):
        read_vector(str(bad))


# -- examples ----------------------------------------------------------------------
def test_examples_render():
    from rockcompass.registry import get_tool
    tool = get_tool("cross_section")
    for name, data in tool.examples().items():
        fig = rc.draw("cross_section", data)
        assert fig.tikz.startswith("\\begin{tikzpicture}"), name
        assert len(fig.tikz) < 400_000, name
