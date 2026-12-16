"""Volumes, views, validation and drawing of the ``mechanical_drawing`` tool, checked against hand calculations."""

import json
import math
from pathlib import Path

import numpy as np
import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.mechanical_drawing.engine import build, compute_section, compute_view, keyway_area
from rockcompass.tools.mechanical_drawing.schema import MechanicalDrawingSpec

EXAMPLES = Path(rc.__file__).parent / "tools" / "mechanical_drawing" / "examples"
BLOCK = {"type": "block", "length": 100, "width": 60, "height": 20}


def example(name):
    return json.loads((EXAMPLES / f"{name}.json").read_text())


def draw(spec):
    return rc.draw("mechanical_drawing", spec)


def facts(spec):
    return draw(spec).facts


def volume_cm3(spec):
    return facts(spec)["volume_cm3"]


# ------------------------------------------------------------------ volumes and masses by hand
def test_plain_block():
    f = facts({"base": BLOCK})
    assert f["volume_cm3"] == pytest.approx(120.0, abs=0.01)
    assert f["mass_kg"] == pytest.approx(120e-6 * 7850 * 1000 / 1000, abs=0.001)    # 0.942 kg
    assert f["overall_dimensions_mm"] == [100, 60, 20]


def test_support_with_boss_by_hand():
    f = facts(example("support_with_boss"))
    v = 120 * 80 * 15 - 2 * math.pi * 6 ** 2 * 15 + 70 * 15 * 40
    assert f["volume_cm3"] == pytest.approx(v / 1000, abs=0.01)
    assert f["mass_kg"] == pytest.approx(v * 1e-9 * 7850, abs=0.001)
    assert f["overall_dimensions_mm"] == [120, 80, 55]                       # the boss counts in the height
    assert len(f["holes"]) == 2 and "through" in f["holes"][0]


def test_flange_by_hand():
    f = facts(example("flange_section"))
    v = math.pi * (80 ** 2 - 40 ** 2) * 15 - 8 * math.pi * 6 ** 2 * 15
    assert f["volume_cm3"] == pytest.approx(v / 1000, abs=0.01)
    assert f["mass_kg"] == pytest.approx(v * 1e-9 * 7200, abs=0.001)          # cast iron
    assert f["views"] == ["front", "top", "section A-A (front view)"]


def test_counterbored_circle_by_hand():
    f = facts(example("cover_counterbored_circle"))
    v = math.pi * (60 ** 2 - 20 ** 2) * 18 - 6 * math.pi * (4.5 ** 2 * 9 + 7.5 ** 2 * 9)
    assert f["volume_cm3"] == pytest.approx(v / 1000, abs=0.01)
    assert f["mass_kg"] == pytest.approx(v * 1e-9 * 8500, abs=0.001)          # brass


def test_blind_hole_counterbore_pocket_slot_by_hand():
    spec = {"base": BLOCK, "features": [
        {"type": "hole", "x": 15, "y": 15, "diameter": 8, "depth": 12},
        {"type": "counterbore", "x": 85, "y": 15, "diameter": 16, "depth": 5},
        {"type": "pocket", "x": 50, "y": 40, "length": 30, "width": 20, "depth": 6},
        {"type": "slot", "x": 85, "width": 10, "depth": 4}]}
    # the slot (x 80 to 90, z 16 to 20) and the counterbore (z 15 to 20) share a part of the recess
    slot = 10 * 60 * 4
    shared = 4 * _circle_strip_area(8, 5)        # the counterbore circle within |x - 85| < 5, over the slot depth
    v = 100 * 60 * 20 - math.pi * 16 * 12 - math.pi * 64 * 5 - 30 * 20 * 6 - slot + shared
    assert volume_cm3(spec) == pytest.approx(v / 1000, abs=0.01)


def _circle_strip_area(r, half):
    """Area of a disc of radius r inside a strip |x| < half (numerical, independent of the engine)."""
    x = np.linspace(-half, half, 200001)
    return float(np.trapezoid(2 * np.sqrt(np.maximum(r * r - x * x, 0)), x))


def test_shaft_with_keyway_by_hand():
    f = facts(example("shaft_with_keyway"))
    cyl = math.pi * (15 ** 2 * 40 + 20 ** 2 * 70 + 12.5 ** 2 * 35)
    chamfers = math.pi * (15 ** 2 - (14 ** 2 + 14 * 15 + 15 ** 2) / 3) \
        + math.pi * (12.5 ** 2 - (11.5 ** 2 + 11.5 * 12.5 + 12.5 ** 2) / 3)
    u = np.linspace(-6, 6, 200001)
    keyway = 40 * float(np.trapezoid(np.maximum(np.sqrt(400 - u * u) - 15, 0), u))
    v = cyl - chamfers - keyway
    assert f["volume_cm3"] == pytest.approx(v / 1000, abs=0.01)
    assert f["mass_kg"] == pytest.approx(v * 1e-9 * 7850, abs=0.001)
    assert f["overall_dimensions_mm"] == [145, 40, 40]


def test_keyway_area_closed_form():
    u = np.linspace(-6, 6, 200001)
    assert keyway_area(20, 12, 5) == pytest.approx(float(np.trapezoid(np.sqrt(400 - u * u) - 15, u)), rel=1e-6)


def test_groove_by_hand():
    spec = {"base": {"type": "shaft", "segments": [{"length": 60, "diameter": 30}]},
            "features": [{"type": "groove", "x": 30, "width": 4, "depth": 2}]}
    v = math.pi * 15 ** 2 * 60 - math.pi * (15 ** 2 - 13 ** 2) * 4
    assert volume_cm3(spec) == pytest.approx(v / 1000, abs=0.01)


def test_materials_and_aliases():
    spec = {"material": "laiton", "base": {"type": "plate", "length": 50, "width": 50, "height": 10},
            "features": [{"type": "percage", "x": 25, "y": 25, "diameter": 10}]}
    f = facts(spec)
    assert f["material"] == "brass" and f["density_kg_m3"] == 8500
    v = 50 * 50 * 10 - math.pi * 25 * 10
    assert f["mass_kg"] == pytest.approx(v * 1e-9 * 8500, abs=0.001)


# ------------------------------------------------------------------ views
def _spec(spec):
    return MechanicalDrawingSpec.model_validate(spec)


def test_plain_block_views_are_rectangles():
    m = build(_spec({"base": BLOCK}))
    front = compute_view(m, "front")
    assert front.hidden == []
    assert front.bbox() == pytest.approx((0, 0, 100, 20), abs=1e-6)
    assert compute_view(m, "top").bbox() == pytest.approx((0, 0, 100, 60), abs=1e-6)
    assert compute_view(m, "left").bbox() == pytest.approx((-60, 0, 0, 20), abs=1e-6)


def test_through_hole_is_hidden_in_front_and_visible_on_top():
    m = build(_spec({"base": BLOCK, "features": [{"type": "hole", "x": 30, "y": 30, "diameter": 10}]}))
    front = compute_view(m, "front")
    xs = sorted({round(p[0], 3) for line in front.hidden for p in line})
    assert xs == [25, 35]                                     # two dashed lines, the sides of the hole
    top = compute_view(m, "top")
    on_circle = [p for line in top.visible for p in line if abs(math.hypot(p[0] - 30, p[1] - 30) - 5) < 1e-3]
    assert len(on_circle) > 30                                # the hole is a visible circle from the top


def test_boss_outline_is_visible_in_every_view():
    m = build(_spec(example("support_with_boss")))
    assert compute_view(m, "front").bbox() == pytest.approx((0, 0, 120, 55), abs=1e-6)
    left = compute_view(m, "left")
    top_edges = [line for line in left.visible if all(abs(p[1] - 55) < 1e-6 for p in line)]
    assert top_edges                                          # the top of the boss, seen from the left
    xs = sorted(p[0] for line in top_edges for p in line)
    assert xs[0] == pytest.approx(-67.5) and xs[-1] == pytest.approx(-52.5)


def test_section_shows_the_cut_material():
    m = build(_spec(example("flange_section")))
    lines, cells = compute_section(m, 80)
    assert lines.bbox() == pytest.approx((0, 0, 160, 15), abs=1e-6)
    area = sum((x1 - x0) * (z1 - z0) for x0, z0, x1, z1 in cells)
    assert area == pytest.approx(2 * 40 * 15, abs=1e-6)       # two rims 40 mm wide (bore 80 in 160), 15 thick


def test_shaft_silhouette():
    m = build(_spec(example("shaft_with_keyway")))
    front = compute_view(m, "front")
    assert front.bbox() == pytest.approx((0, 0, 145, 40), abs=1e-6)
    left = compute_view(m, "left")
    radii = {round(math.hypot(p[0] + 20, p[1] - 20), 1) for line in left.visible for p in line}
    assert {20.0, 15.0, 14.0} <= radii                       # outer step, first step and its chamfer


# ------------------------------------------------------------------ drawing options
def test_statement_blank_view_and_mass():
    spec = example("bracket_statement")
    fig = draw(spec)
    assert fig.facts["blank_views"] == ["left"]
    assert "Left view" in fig.tikz and r"\textbf{Mass}" not in fig.tikz
    assert " kg" not in fig.tikz                              # the mass cell is empty
    full = draw({**spec, "blank_views": [], "show": {}})
    assert " kg" in full.tikz
    assert full.tikz.count("rc thick") > fig.tikz.count("rc thick")


def test_section_marks_and_title():
    tikz = draw(example("flange_section")).tikz
    assert "Section A-A" in tikz and r"\textbf{A}" in tikz
    assert "Front view" not in tikz


def test_dimension_notes():
    tikz = draw(example("guide_plate_iso_comma")).tikz
    assert r"4 holes $\varnothing$9, counterbored $\varnothing$15 depth 8" in tikz
    assert "pocket 50 $\\times$ 30 depth 8" in tikz and "slot 16 $\\times$ 6" in tikz
    assert "Isometric view" in tikz and "0,609 kg" in tikz
    shaft = draw(example("shaft_with_keyway")).tikz
    assert "keyway 12 $\\times$ 5, length 40" in shaft and "chamfers 1 $\\times$ 45$^\\circ$" in shaft
    for d in ("30", "40", "25"):
        assert rf"$\varnothing${d}" in shaft


def test_hiding_options():
    spec = example("support_with_boss")
    bare = draw({**spec, "show": {"dimensions": False, "axes": False, "hidden_edges": False, "title_block": False}})
    assert "[rc dim]" not in bare.tikz and "[rc axis]" not in bare.tikz and "[rc hidden]" not in bare.tikz
    assert "Material" not in bare.tikz
    full = draw(spec).tikz
    assert "[rc dim]" in full and "[rc axis]" in full and "[rc hidden]" in full


def test_views_are_ordered_and_front_added():
    f = facts({"base": BLOCK, "views": ["dessus", "gauche"]})
    assert f["views"] == ["front", "top", "left"]


# ------------------------------------------------------------------ validation
@pytest.mark.parametrize("spec, message", [
    ({"base": {"type": "block", "length": 10, "width": 10}}, "length, width and height"),
    ({"base": {"type": "disc", "diameter": 50}}, "diameter and thickness"),
    ({"base": {"type": "shaft"}}, "segments"),
    ({"base": {"type": "shaft", "chamfer": 5, "segments": [{"length": 20, "diameter": 16}]}}, "chamfer"),
    ({"name": "50% off", "base": BLOCK}, "name"),
    ({"base": BLOCK, "views": ["front"], "blank_views": ["top"]}, "not among the views"),
    ({"base": {"type": "shaft", "segments": [{"length": 20, "diameter": 16}]}, "section": True}, "shaft"),
    ({"base": BLOCK, "section": True, "blank_views": ["front"]}, "both the section"),
    ({"base": BLOCK, "features": [{"type": "keyway", "x": 10, "length": 5, "width": 3, "depth": 1}]}, "goes on"),
    ({"base": BLOCK, "features": [{"type": "hole", "x": 10, "y": 10}]}, "missing diameter"),
    ({"base": BLOCK, "features": [{"type": "hole", "x": 10, "y": 10, "diameter": 6,
                                   "counterbore_diameter": 10}]}, "counterbore_diameter and counterbore_depth"),
    ({"base": BLOCK, "features": [{"type": "hole", "x": 10, "y": 10, "diameter": 6, "counterbore_diameter": 5,
                                   "counterbore_depth": 3}]}, "wider than the hole"),
    ({"base": BLOCK, "features": [{"type": "hole", "x": 3, "y": 10, "diameter": 10}]}, "leaves"),
    ({"base": BLOCK, "features": [{"type": "hole", "x": 30, "y": 30, "diameter": 10, "depth": 25}]}, "thickness"),
    ({"base": BLOCK, "features": [{"type": "bore", "diameter": 70}]}, "too large"),
    ({"base": {"type": "disc", "diameter": 100, "thickness": 10},
      "features": [{"type": "hole_circle", "count": 12, "diameter": 20, "pitch_diameter": 60}]}, "overlap"),
    ({"base": BLOCK, "features": [{"type": "pocket", "x": 95, "y": 30, "length": 20, "width": 10, "depth": 5}]},
     "leaves the part"),
    ({"base": BLOCK, "features": [{"type": "slot", "x": 50, "width": 10, "depth": 25}]}, "deeper than the part"),
    ({"base": BLOCK, "features": [{"type": "slot", "x": 20, "width": 10, "depth": 5},
                                  {"type": "boss", "x": 60, "y": 30, "length": 10, "width": 10, "height": 10}]},
     "slot and a boss"),
    ({"base": {"type": "shaft", "segments": [{"length": 50, "diameter": 30}]},
      "features": [{"type": "groove", "x": 80, "width": 3, "depth": 1}]}, "off the shaft"),
    ({"base": {"type": "shaft", "segments": [{"length": 50, "diameter": 30}]},
      "features": [{"type": "groove", "x": 25, "width": 3, "depth": 10}]}, "too deep"),
    ({"base": {"type": "shaft", "segments": [{"length": 50, "diameter": 30}]},
      "features": [{"type": "keyway", "x": 25, "length": 20, "width": 28, "depth": 3}]}, "too wide"),
    ({"base": {"type": "shaft", "segments": [{"length": 50, "diameter": 30}]},
      "features": [{"type": "groove", "x": 25, "width": 4, "depth": 1},
                   {"type": "groove", "x": 27, "width": 4, "depth": 1}]}, "two grooves overlap"),
])
def test_validation(spec, message):
    with pytest.raises(SpecError, match=message):
        draw(spec)


def test_examples_render():
    for path in sorted(EXAMPLES.glob("*.json")):
        fig = draw(json.loads(path.read_text()))
        assert fig.tikz and fig.facts["mass_kg"] > 0
