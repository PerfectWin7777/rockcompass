"""Bar placement, detailing checks, facts and validation of the ``reinforced_concrete`` tool."""

import math

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.reinforced_concrete.engine import beam_section, beam_stirrups, column_section, column_stirrups
from rockcompass.tools.reinforced_concrete.schema import ReinforcedConcreteSpec

BEAM = {"element": "beam", "width": 20, "height": 40, "length": 400,
        "bottom": [{"count": 3, "diameter": 14}], "top": {"count": 2, "diameter": 10},
        "stirrups": {"diameter": 6, "first": 7, "spacings": [{"count": 3, "spacing": 12}, {"spacing": 20}]}}
COLUMN = {"element": "column", "width": 25, "height": 25, "length": 300,
          "longitudinal": {"count": 4, "diameter": 12}, "stirrups": {"diameter": 6, "spacings": [{"spacing": 15}]}}
FOOTING = {"element": "footing", "length": 120, "width": 100, "height": 30, "column_width": 25, "column_depth": 25,
           "mesh_a": {"count": 7, "diameter": 12}, "mesh_b": {"count": 8, "diameter": 12},
           "starters": {"count": 4, "diameter": 12}}


def facts(spec):
    return rc.draw("reinforced_concrete", spec).facts


def test_beam_steel_area_effective_depth_and_spacing():
    f = facts(BEAM)
    assert f["As_bottom_cm2"] == pytest.approx(3 * math.pi * 1.4 ** 2 / 4, abs=0.01)
    # d = h - cover - stirrup - half a bar = 40 - 3 - 0.6 - 0.7
    assert f["effective_depth_d_cm"] == pytest.approx(35.7)
    assert f["steel_ratio_As_over_bd_percent"] == pytest.approx(100 * 4.618 / (20 * 35.7), abs=0.01)
    # clear spacing: (20 - 2*3 - 2*0.6 - 3*1.4) / 2
    assert f["clear_spacing_cm"]["layer 1"] == pytest.approx(4.3)
    assert f["bottom_bars"][0]["bars"] == "3 Ø14"


def test_two_layers_lower_the_effective_depth():
    spec = {**BEAM, "width": 30, "height": 60,
            "bottom": [{"count": 4, "diameter": 20}, {"count": 2, "diameter": 16}]}
    lay = beam_section(ReinforcedConcreteSpec(**spec))
    ys = sorted({round(b.y, 3) for b in lay.bars})
    assert ys[0] == pytest.approx(3 + 0.6 + 1.0)
    # second layer: 2 cm clear above the first one
    assert ys[1] == pytest.approx(3 + 0.6 + 2.0 + 2.0 + 0.8)
    single = facts({**spec, "bottom": [{"count": 4, "diameter": 20}]})["effective_depth_d_cm"]
    assert facts(spec)["effective_depth_d_cm"] < single


def test_stirrups_are_symmetric_with_their_runs():
    pos = beam_stirrups(ReinforcedConcreteSpec(**BEAM))
    assert pos[:5] == pytest.approx([7, 19, 31, 43, 63])
    assert [400 - p for p in reversed(pos)] == pytest.approx(pos)
    assert facts(BEAM)["number_of_stirrups"] == len(pos)


def test_column_bars_and_ties():
    lay = column_section(ReinforcedConcreteSpec(**COLUMN))
    assert len(lay.bars) == 4
    f = facts(COLUMN)
    assert f["concrete_area_cm2"] == 625
    assert f["steel_ratio_percent"] == pytest.approx(100 * 4.524 / 625, abs=0.01)
    ties = column_stirrups(ReinforcedConcreteSpec(**COLUMN))
    assert ties[0] == pytest.approx(7.5) and ties[1] - ties[0] == pytest.approx(15)
    assert f["number_of_ties"] == len(ties)


def test_eight_bar_column_and_circular_column():
    lay = column_section(ReinforcedConcreteSpec(**{**COLUMN, "width": 30, "height": 40,
                                                    "longitudinal": {"count": 8, "diameter": 16}}))
    assert len(lay.bars) == 8
    circ = {**COLUMN, "circular": True, "width": 40, "longitudinal": {"count": 8, "diameter": 16}}
    lay = column_section(ReinforcedConcreteSpec(**circ))
    radii = {round(math.hypot(b.x - 20, b.y - 20), 6) for b in lay.bars}
    assert len(radii) == 1
    assert facts(circ)["concrete_area_cm2"] == pytest.approx(math.pi * 400, abs=0.01)


def test_footing_mesh_from_count_or_spacing():
    f = facts(FOOTING)
    assert f["bars_parallel_to_A"]["count"] == 7
    assert f["bars_parallel_to_A"]["spacing_cm"] == pytest.approx((100 - 10 - 1.2) / 6, abs=0.01)
    g = facts({**FOOTING, "mesh_a": {"diameter": 12, "spacing": 15}})
    assert g["bars_parallel_to_A"]["count"] == 7
    assert g["bars_parallel_to_A"]["spacing_cm"] <= 15


@pytest.mark.parametrize("change,message", [
    ({"bottom": [{"count": 6, "diameter": 20}]}, "clear spacing"),
    ({"bottom": [{"count": 1, "diameter": 20}]}, "at least 2 bars"),
    ({"bottom": []}, "bottom layer"),
    ({"bottom": [{"count": 2, "diameter": 15}]}, "no 15 mm"),
    ({"cover": 10, "width": 18}, "cover"),
    ({"view": "elevation", "length": None}, "clear span"),
    ({"view": "plan"}, "view"),
    ({"longitudinal": {"count": 4, "diameter": 12}}, "no 'longitudinal'"),
    ({"bottom": [{"diameter": 12, "spacing": 10}]}, "spacing is only"),
])
def test_beam_errors(change, message):
    with pytest.raises(SpecError, match=message):
        rc.draw("reinforced_concrete", {**BEAM, **change})


@pytest.mark.parametrize("change,message", [
    ({"longitudinal": {"count": 5, "diameter": 12}}, "even number"),
    ({"longitudinal": {"count": 16, "diameter": 25}}, "clear spacing"),
    ({"circular": True, "longitudinal": {"count": 4, "diameter": 12}}, "at least 6"),
    ({"longitudinal": None}, "longitudinal"),
])
def test_column_errors(change, message):
    with pytest.raises(SpecError, match=message):
        rc.draw("reinforced_concrete", {**COLUMN, **change})


@pytest.mark.parametrize("change,message", [
    ({"mesh_a": {"count": 3, "diameter": 12}}, "over 25 cm"),
    ({"mesh_a": {"count": 40, "diameter": 12}}, "too close"),
    ({"column_width": 130}, "smaller than the footing"),
    ({"mesh_b": None}, "mesh_b"),
    ({"view": "elevation"}, "view"),
    ({"bottom": [{"count": 3, "diameter": 12}]}, "mesh_a"),
])
def test_footing_errors(change, message):
    with pytest.raises(SpecError, match=message):
        rc.draw("reinforced_concrete", {**FOOTING, **change})


def test_views_labels_and_notations():
    t = rc.draw("reinforced_concrete", {**BEAM, "view": "section_and_elevation"}).tikz
    assert "Section A-A" in t and "Half elevation" in t and "Stirrup Ø6" in t and "3×12" in t
    full = rc.draw("reinforced_concrete", {**BEAM, "height": 60, "width": 30, "length": 300,
                                            "view": "elevation"}).tikz
    assert "Elevation, reinforcement" in full and "Half" not in full and "Section A-A" not in full
    ha = rc.draw("reinforced_concrete", {**BEAM, "bar_notation": "HA", "decimal_sign": ",",
                                          "show": {"steel_area": True}}).tikz
    assert "3 HA 14" in ha and "4{,}62" in ha
    uk = rc.draw("reinforced_concrete", {**COLUMN, "bar_notation": "H", "view": "section_and_elevation"}).tikz
    assert "4H12" in uk and "Ties H6" in uk
    plain = rc.draw("reinforced_concrete", {**BEAM, "show": {"bar_labels": False, "dimensions": False}}).tikz
    assert "Ø14" not in plain and "{20}" not in plain
    plan = rc.draw("reinforced_concrete", {**FOOTING, "view": "section_and_plan"}).tikz
    assert "Plan view, bottom bars" in plan and "starter bars" in plan and "parallel to A" in plan


def test_aliases_and_diameter_spellings():
    f = rc.draw("rebar", {**BEAM, "element": "girder", "bottom": [{"count": 3, "diameter": "HA14"}],
                          "top": {"count": 2, "diameter": "Ø10"}}).facts
    assert f["element"] == "beam" and f["As_bottom_cm2"] == pytest.approx(4.62)
    assert rc.draw("concrete", {**FOOTING, "element": "pad footing"}).facts["element"] == "footing"
