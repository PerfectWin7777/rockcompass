"""Quantities, geometry, validation and drawing of the ``foundation_section`` tool."""

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.foundation_section.engine import area, clip_below, levels, outlines
from rockcompass.tools.foundation_section.schema import FoundationSectionSpec

BASE = {"wall_length": 24}


def facts(spec):
    return rc.draw("foundation_section", spec).facts


def test_default_section_quantities_by_hand():
    f = facts(BASE)
    v = f["volumes_m3"]
    assert f["trench_width_m"] == pytest.approx(0.70)
    assert f["trench_depth_m"] == pytest.approx(0.50)       # 5 + 20 + 15 + 10 cm
    assert v["excavation"] == pytest.approx(0.70 * 0.50 * 24)
    assert v["lean_concrete"] == pytest.approx(0.70 * 0.05 * 24)
    assert v["footing"] == pytest.approx(0.60 * 0.20 * 24)
    assert v["sloped_top"] == pytest.approx((0.60 + 0.20) / 2 * 0.15 * 24)
    assert v["ring_beam"] == pytest.approx(0.20 * 0.20 * 24)
    assert v["reinforced_concrete_total"] == pytest.approx(v["footing"] + v["sloped_top"] + v["ring_beam"])
    buried_wall = 0.20 * 0.10
    expected = (0.35 - 0.035 - 0.12 - 0.06 - buried_wall) * 24
    assert v["backfill"] == pytest.approx(expected)
    assert v["surplus_spoil"] == pytest.approx(v["excavation"] - v["backfill"])
    assert f["masonry_area_m2"] == pytest.approx(3.20 * 24)
    assert f["masonry_units"] == 960                          # 76.8 m2 x 12.5
    assert f["cement_kg"] == pytest.approx(5.28 * 350 + 0.84 * 150)
    assert f["cement_bags"] == 40


def test_ground_below_the_wall_base_cuts_the_sloped_top():
    spec = {"ground_above_footing": -5, "wall_length": 1}
    f = facts(spec)
    # Ground 5 cm under the top of the sloped part: only its lower 10 cm are buried.
    depth = 5 + 20 + 10
    assert f["trench_depth_m"] == pytest.approx(depth / 100)
    width_at_ground = 60 + (20 - 60) * 10 / 15
    buried = 0.70 * 0.05 + 0.60 * 0.20 + (0.60 + width_at_ground / 100) / 2 * 0.10
    assert f["volumes_m3"]["backfill"] == pytest.approx(0.70 * depth / 100 - buried, abs=1e-4)


def test_trench_overwidth_widens_excavation_and_backfill():
    narrow = facts({"wall_length": 1})
    wide = facts({"wall_length": 1, "trench_overwidth": 20})
    assert wide["trench_width_m"] == pytest.approx(1.10)
    extra = 0.40 * 0.50
    assert wide["volumes_m3"]["excavation"] - narrow["volumes_m3"]["excavation"] == pytest.approx(extra)
    assert wide["volumes_m3"]["backfill"] - narrow["volumes_m3"]["backfill"] == pytest.approx(extra)


def test_optional_parts_disappear():
    f = facts({"lean_thickness": 0, "sloped_top_height": 0, "ring_beam_height": 0, "lean_overhang": 0,
               "wall_length": 2})
    v = f["volumes_m3"]
    assert v["lean_concrete"] == v["sloped_top"] == v["ring_beam"] == 0
    assert v["reinforced_concrete_total"] == pytest.approx(v["footing"])
    assert f["cement_kg"] == pytest.approx(v["footing"] * 350)


def test_concrete_wall_counts_as_reinforced_concrete():
    f = facts({"wall_material": "concrete", "wall_length": 1})
    v = f["volumes_m3"]
    assert v["concrete_wall"] == pytest.approx(0.20 * 3.20)
    assert v["reinforced_concrete_total"] == pytest.approx(0.12 + 0.06 + 0.04 + 0.64)
    assert "masonry_area_m2" not in f and "masonry_units" not in f


def test_bricks_are_counted_only_when_their_rate_is_given():
    assert "masonry_units" not in facts({"wall_material": "bricks"})
    f = facts({"wall_material": "bricks", "units_per_m2": 60, "wall_height": 250, "wall_length": 4})
    assert f["masonry_units"] == 600


def test_slab_quantities_and_cement_bag():
    f = facts({"slab": {"hardcore": 20, "thickness": 10, "width": 100}, "cement_bag": 25})
    assert f["slab_m3_per_m"] == pytest.approx(0.10)
    assert f["hardcore_m3_per_m"] == pytest.approx(0.20)
    assert f["cement_bags"] == -(-f["cement_kg"] // 25)


def test_part_numbers_for_a_statement():
    f = facts({"labels": "numbers", "slab": {}})
    assert f["part_numbers"] == {"1": "lean concrete", "2": "footing", "3": "sloped top", "4": "block wall",
                                 "5": "ring beam", "6": "backfill", "7": "hardcore", "8": "slab on grade"}
    assert "part_numbers" not in facts(BASE)


def test_levels_and_outlines():
    spec = FoundationSectionSpec(**BASE)
    lv = levels(spec)
    assert (lv.lean_top, lv.footing_top, lv.sloped_top, lv.wall_top, lv.ring_beam_top, lv.ground) == \
        (5, 25, 40, 360, 380, 50)
    parts = outlines(spec)
    assert area(parts["sloped_top"]) == pytest.approx((60 + 20) / 2 * 15)
    assert area(clip_below(parts["wall"], lv.ground)) == pytest.approx(20 * 10)
    assert clip_below(parts["wall"], 0) == []


@pytest.mark.parametrize("spec, message", [
    ({"wall_thickness": 60}, "thinner than the footing"),
    ({"ground_above_footing": -20}, "below the top of the rectangular part"),
    ({"ground_above_footing": 100, "wall_height": 80}, "below the top of the wall"),
    ({"wall_material": "concrete", "units_per_m2": 10}, "concrete wall has none"),
    ({"title": "50% off"}, "title"),
    ({"footing_widht": 60}, "footing_widht"),
])
def test_errors(spec, message):
    with pytest.raises(SpecError, match=message):
        rc.draw("foundation_section", spec)


def test_aliases_of_values():
    spec = FoundationSectionSpec(wall_material="Agglos", labels="numbered", slab={"side": "inside left"})
    assert (spec.wall_material, spec.labels, spec.slab.side) == ("blocks", "numbers", "left")
    assert FoundationSectionSpec(wall_material="stone").wall_material == "rubble"
    assert FoundationSectionSpec(labels=False).labels == "none"


def test_drawing_contents():
    tikz = rc.draw("foundation_section", {"wall_length": 24}).tikz
    for text in ("block wall", "ring beam", "lean concrete", "sloped top", "backfill", "NGL",
                 "Scale 1/20, dimensions in cm", "Section through the wall foundation", "{320}", "{60}"):
        assert text in tikz
    numbered = rc.draw("foundation_section", {"labels": "numbers"}).tikz
    assert "block wall" not in numbered and "circle, draw" in numbered
    bare = rc.draw("foundation_section", {"labels": "none", "dimensions": False}).tikz
    assert "backfill" not in bare and "{320}" not in bare


def test_tall_wall_is_broken_short_wall_is_not():
    assert r"\fill[white]" in rc.draw("foundation_section", {"wall_height": 300}).tikz
    assert r"\fill[white]" not in rc.draw("foundation_section", {"wall_height": 50}).tikz


def test_decimal_comma_and_mirrored_slab():
    tikz = rc.draw("foundation_section", {"sloped_top_height": 12.5, "decimal_sign": ",",
                                          "slab": {"side": "left"}}).tikz
    assert "{12,5}" in tikz and "slab on grade" in tikz


@pytest.mark.parametrize("alias", ["wall_foundation", "strip_footing", "footing_section"])
def test_tool_aliases(alias):
    assert rc.draw(alias, BASE).facts["masonry_units"] == 960
