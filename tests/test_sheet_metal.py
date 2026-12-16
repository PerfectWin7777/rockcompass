"""Developments, validation and drawing of the ``sheet_metal`` tool, checked against hand calculations."""

import json
import math
from pathlib import Path

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.sheet_metal.engine import generatrix_label

EXAMPLES = Path(rc.__file__).parent / "tools" / "sheet_metal" / "examples"


def example(name):
    return json.loads((EXAMPLES / f"{name}.json").read_text())


def facts(spec):
    return rc.draw("sheet_metal", spec).facts


def test_cylinder_inside_diameter_uses_the_mean_diameter():
    f = facts(example("cylinder_inside_diameter"))
    assert f["mean_diameter_mm"] == 304                      # 300 inside + 4 mm sheet
    assert f["developed_length_mm"] == pytest.approx(math.pi * 304, abs=0.05)
    assert f["blank_mm"] == [f["developed_length_mm"], 400]
    assert set(f["generatrix_lengths_mm"].values()) == {400}


def test_diameter_types():
    base = {"part": "cylinder", "diameter": 200, "height": 100, "thickness": 5}
    assert facts(base)["mean_diameter_mm"] == 200
    assert facts({**base, "diameter_type": "outside"})["mean_diameter_mm"] == 195
    assert facts({**base, "diameter_type": "inside"})["mean_diameter_mm"] == 205


def test_oblique_cylinder_by_hand():
    f = facts(example("oblique_cylinder_table"))
    t = math.tan(math.radians(30))
    h = f["generatrix_lengths_mm"]
    assert h["0"] == 60
    assert h["1"] == pytest.approx(60 + 80 * (1 - math.cos(math.radians(30))) * t, abs=0.05)
    assert h["3"] == pytest.approx(60 + 80 * t, abs=0.05)
    assert h["6"] == pytest.approx(60 + 160 * t, abs=0.05)
    assert f["developed_length_mm"] == pytest.approx(math.pi * 160, abs=0.05)


def test_frustum_by_hand():
    f = facts(example("frustum_statement"))                  # 400 / 200, height 250
    g = math.hypot(250, 100)
    Rg = g * 200 / 100
    assert f["slant_height_g_mm"] == pytest.approx(g, abs=0.05)
    assert f["development_outer_radius_R_mm"] == pytest.approx(Rg, abs=0.05)
    assert f["development_inner_radius_r_mm"] == pytest.approx(Rg - g, abs=0.05)
    assert f["sector_angle_theta_deg"] == pytest.approx(360 * 200 / Rg, abs=0.01)


def test_frustum_outside_diameters_and_wide_sector():
    f = facts(example("frustum_outside_diameters"))
    assert f["mean_diameters_mm"] == [497, 147]
    g = math.hypot(300, 175)
    assert f["development_outer_radius_R_mm"] == pytest.approx(g * 248.5 / 175, abs=0.05)
    assert f["sector_angle_theta_deg"] > 180                  # drawn as more than a half disc


def test_branch_by_hand():
    f = facts(example("branch_pipe"))                         # branch 100 on main 200, height 220
    h = f["generatrix_lengths_mm"]
    assert h["0"] == pytest.approx(220 - math.sqrt(100 ** 2 - 50 ** 2), abs=0.05)
    assert h["3"] == 120                                      # on top of the main pipe
    assert h["6"] == h["0"]
    assert f["main_mean_diameter_mm"] == 200


def test_elbow_by_hand():
    f = facts(example("elbow_three_elements"))
    beta = 90 / (2 * (3 - 1))
    assert f["cut_angle_beta_deg"] == beta == 22.5
    t = math.tan(math.radians(beta))
    assert f["generatrix_lengths_mm"]["0"] == pytest.approx((250 - 75) * t, abs=0.05)
    assert f["generatrix_lengths_mm"]["6"] == pytest.approx((250 + 75) * t, abs=0.05)
    assert (f["half_elements"], f["full_elements"]) == (2, 1)


def test_bent_part_by_hand():
    f = facts(example("bent_part_comma"))
    allowance = math.pi / 2 * (4 + 0.5 * 3)
    assert f["neutral_radius_mm"] == 5.5
    assert f["bend_allowances_mm"] == [pytest.approx(allowance, abs=0.05)] * 2
    assert f["developed_length_mm"] == pytest.approx(130 + 2 * allowance, abs=0.05)
    assert f["blank_mm"][1] == 50


def test_neutral_factor_changes_the_allowance():
    spec = {"part": "bent_part", "straight_lengths": [50, 50], "bend_angles": [90], "thickness": 2,
            "inner_radius": 2, "neutral_factor": 0.33}
    assert facts(spec)["bend_allowances_mm"][0] == pytest.approx(math.pi / 2 * (2 + 0.66), abs=0.05)


def test_symmetric_numbering():
    assert [generatrix_label(i, 12) for i in range(13)] == [str(i) for i in (0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1, 0)]


def test_statement_hides_the_values():
    t = rc.draw("sheet_metal", example("frustum_statement")).tikz
    assert "R = " not in t and "538" not in t and r"$\theta$" in t
    t = rc.draw("sheet_metal", {**example("bent_part_comma"), "show": {"values": False}}).tikz
    assert "L = ?" in t and "147" not in t


def test_values_shown_by_default():
    t = rc.draw("sheet_metal", example("frustum_outside_diameters")).tikz
    assert "R = 493.2" in t and "181.39" in t


def test_table_of_generatrices():
    t = rc.draw("sheet_metal", example("oblique_cylinder_table")).tikz
    assert "Generatrix" in t and "152.4" in t
    t = rc.draw("sheet_metal", {**example("oblique_cylinder_table"), "show": {"table": False}}).tikz
    assert "Generatrix" not in t


def test_comma_decimal_sign():
    t = rc.draw("sheet_metal", example("bent_part_comma")).tikz
    assert "147,3" in t and "147.3" not in t


def test_figure_choice():
    spec = example("oblique_cylinder_table")
    both = rc.draw("sheet_metal", spec).tikz
    part = rc.draw("sheet_metal", {**spec, "figure": "part"}).tikz
    dev = rc.draw("sheet_metal", {**spec, "figure": "development"}).tikz
    assert "Development" in both and "Development" not in part and "Elevation" not in dev


def test_french_aliases():
    f = facts({"part": "tronc_de_cone", "large_diameter": 400, "small_diameter": 200, "height": 250})
    assert f["part"] == "frustum"


@pytest.mark.parametrize("spec, message", [
    ({"part": "cylinder", "diameter": 100}, "needs height"),
    ({"part": "cylinder", "diameter": 100, "height": 50, "cut_angle": 30}, "do not belong"),
    ({"part": "cylinder", "diameter": 100, "height": 50, "generatrices": 10}, "multiple of 4"),
    ({"part": "cylinder", "diameter": 10, "height": 50, "thickness": 12}, "too thick"),
    ({"part": "frustum", "large_diameter": 200, "small_diameter": 300, "height": 50}, "less than"),
    ({"part": "branch", "diameter": 300, "main_diameter": 200, "height": 300}, "larger than the main"),
    ({"part": "branch", "diameter": 100, "main_diameter": 200, "height": 90}, "must exceed"),
    ({"part": "elbow", "diameter": 200, "bend_radius": 80}, "bend radius"),
    ({"part": "bent_part", "straight_lengths": [10, 20, 30], "bend_angles": [90]}, "n - 1"),
    ({"part": "bent_part", "straight_lengths": [10, 20], "bend_angles": [0]}, "between 0 and 180"),
    ({"part": "bent_part", "straight_lengths": [10, -5], "bend_angles": [90]}, "lengths"),
    ({"part": "cylinder", "diameter": 100, "height": 50, "title": "50% off"}, "title"),
])
def test_validation(spec, message):
    with pytest.raises(SpecError, match=message):
        rc.draw("sheet_metal", spec)


def test_examples_render():
    for path in sorted(EXAMPLES.glob("*.json")):
        fig = rc.draw("sheet_metal", json.loads(path.read_text()))
        assert fig.tikz and fig.facts["part"]
