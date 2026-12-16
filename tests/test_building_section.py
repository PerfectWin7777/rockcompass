"""Parts, values, validation and drawing of the ``building_section`` tool."""

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.building_section.schema import BuildingSectionSpec


def facts(spec):
    return rc.draw("building_section", spec).facts


def test_rib_and_block_floor():
    f = facts({"kind": "rib_and_block_floor", "block_height": 20, "topping": 5, "joist_spacing": 60})
    assert f["designation"] == "20+5"
    assert f["total_depth_cm"] == 25
    assert f["joists_per_metre"] == pytest.approx(1.67)
    assert f["topping_concrete_m3_per_m2"] == pytest.approx(0.05)
    assert f["part_numbers"] == {"1": "concrete topping", "2": "welded mesh", "3": "hollow block",
                                 "4": "precast joist", "5": "ring beam", "6": "load-bearing wall"}
    bare = facts({"kind": "rib_and_block_floor", "show_mesh": False, "show_wall": False})
    assert list(bare["part_numbers"].values()) == ["concrete topping", "hollow block", "precast joist"]


@pytest.mark.parametrize("finish, names", [
    ("tiles", ["floor tiles", "mortar bed", "reinforced concrete slab", "bottom reinforcement", "load-bearing wall"]),
    ("screed", ["screed", "reinforced concrete slab", "bottom reinforcement", "load-bearing wall"]),
    ("none", ["reinforced concrete slab", "bottom reinforcement", "load-bearing wall"]),
])
def test_solid_slab_floor(finish, names):
    f = facts({"kind": "solid_slab_floor", "floor_finish": finish, "slab_thickness": 18})
    assert list(f["part_numbers"].values()) == names
    assert f["concrete_m3_per_m2"] == pytest.approx(0.18)


def test_timber_floor():
    f = facts({"kind": "timber_floor", "batten_height": 5, "board_thickness": 2.7, "batten_spacing": 40,
               "batten_insulation": True})
    assert f["total_depth_cm"] == pytest.approx(7.7)
    assert f["battens_per_metre"] == 2.5
    assert "insulation" in f["part_numbers"].values()


def test_flat_roof_screed_by_hand():
    f = facts({"kind": "flat_roof", "slope_percent": 2, "roof_length": 7.5, "min_thickness": 4})
    s = f["screed_to_falls"]
    assert s["fall_cm"] == 15 and s["thickness_high_cm"] == 19 and s["mean_thickness_cm"] == 11.5
    assert f["roof"] == "non-accessible"
    assert f["part_numbers"]["6"] == "waterproofing upstand"
    assert f["layers_bottom_to_top"] == ["roof slab", "screed to falls", "thermal insulation",
                                         "waterproofing membrane", "protection (gravel)"]


def test_flat_roof_layers_are_sorted_and_aliased():
    spec = BuildingSectionSpec(kind="toiture_terrasse", roof_layers=["protection", "membrane", "forme_de_pente",
                                                                     "Vapor barrier"])
    assert spec.kind == "flat_roof"
    assert spec.roof_layers == ["screed_to_falls", "vapour_barrier", "waterproofing", "protection"]
    f = facts({"kind": "flat_roof", "roof_layers": ["insulation"], "parapet": False, "protection": "paving"})
    assert f["roof"] == "accessible"
    assert "screed_to_falls" not in f and "upstand" not in f
    assert list(f["part_numbers"].values()) == ["roof slab", "thermal insulation", "wall"]


def test_timber_truss_geometry():
    f = facts({"kind": "timber_truss", "span": 8, "rise": 3})
    assert f["rafter_length_m"] == pytest.approx(5.0)
    assert f["pitch_deg"] == pytest.approx(36.9)
    assert f["slope_percent"] == 75
    assert f["purlins"] == 7
    plain = facts({"kind": "timber_truss", "truss": "king post", "purlins_per_side": 0, "ridge_purlin": False,
                   "walls": False})
    assert list(plain["part_numbers"].values()) == ["tie beam", "principal rafter", "king post"]


@pytest.mark.parametrize("spec, message", [
    ({"kind": "timber_truss", "slab_thickness": 15}, "do not belong to a timber truss"),
    ({"kind": "flat_roof", "roof_layers": ["tar"]}, "unknown layer"),
    ({"kind": "flat_roof", "roof_layers": ["insulation"], "upstand": True}, "needs the 'waterproofing' layer"),
    ({"kind": "chimney"}, "kind"),
    ({"kind": "timber_floor", "title": "a & b"}, "title"),
])
def test_errors(spec, message):
    with pytest.raises(SpecError, match=message):
        rc.draw("building_section", spec)


@pytest.mark.parametrize("kind", ["rib_and_block_floor", "solid_slab_floor", "timber_floor", "flat_roof",
                                  "timber_truss"])
def test_every_kind_draws_its_marks(kind):
    numbered = rc.draw("building_section", {"kind": kind}).tikz
    count = len(facts({"kind": kind})["part_numbers"])
    assert numbered.count(r"\node[num]") == count
    named = rc.draw("building_section", {"kind": kind, "labels": "names"})
    for name in facts({"kind": kind})["part_numbers"].values():
        assert name in named.tikz
    bare = rc.draw("building_section", {"kind": kind, "labels": "none", "dimensions": False})
    assert "part_numbers" not in bare.facts and r"\node[num]" not in bare.tikz


def test_dimensions_and_decimal_comma():
    tikz = rc.draw("building_section", {"kind": "timber_truss", "span": 9, "rise": 3.2, "decimal_sign": ","}).tikz
    assert "{3,2 m}" in tikz and "{9 m}" in tikz
    assert "dimensions in cm" in rc.draw("building_section", {"kind": "rib_and_block_floor"}).tikz
    assert "{fall 2 \\%}" in rc.draw("building_section", {"kind": "flat_roof"}).tikz


@pytest.mark.parametrize("alias", ["construction_section", "floor_section", "roof_section"])
def test_tool_aliases(alias):
    assert rc.draw(alias, {"kind": "hollow block floor"}).facts["designation"] == "16+4"
