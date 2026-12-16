"""Indicators and drawing of the ``age_pyramid`` tool."""

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.age_pyramid.schema import default_groups, parse_group

VILLAGE = {"groups": ["0-14", "15-29", "30-44", "45-59", "60-74", "75+"],
           "male": [410, 330, 240, 170, 90, 30], "female": [400, 340, 250, 180, 110, 50]}


def facts(**data):
    return rc.draw("age_pyramid", data).facts


def test_group_labels():
    assert parse_group("0-4") == (0, 5)
    assert parse_group("80+") == (80, None)
    assert parse_group("85 and over") == (85, None)
    assert parse_group("under 5") == (0, 5)
    assert parse_group("15–24") == (15, 25)
    assert default_groups(4) == ["0-4", "5-9", "10-14", "15+"]


def test_totals_sex_ratio_and_broad_groups():
    f = facts(**VILLAGE)
    assert f["total"] == 2600
    assert f["male_total"] == 1270 and f["female_total"] == 1330
    assert f["sex_ratio"] == pytest.approx(95.5, abs=0.05)
    assert f["percent_under_15"] == pytest.approx(31.2, abs=0.05)
    # 15-64: 15-59 plus a third of 60-74
    adult = 670 + 490 + 350 + 200 / 3
    assert f["percent_15_64"] == pytest.approx(100 * adult / 2600, abs=0.05)
    assert f["percent_under_15"] + f["percent_15_64"] + f["percent_65_and_over"] == pytest.approx(100, abs=0.15)


def test_dependency_ratios():
    f = facts(**VILLAGE)
    adult = 670 + 490 + 350 + 200 / 3
    young, old = 810, 2600 - 810 - adult
    assert f["young_dependency_ratio"] == pytest.approx(100 * young / adult, abs=0.05)
    assert f["old_dependency_ratio"] == pytest.approx(100 * old / adult, abs=0.05)
    assert f["dependency_ratio"] == pytest.approx(100 * (young + old) / adult, abs=0.06)


def test_median_is_interpolated_in_its_group():
    # 1300 is reached inside 15-29: 810 below it, 670 in it
    f = facts(**VILLAGE)
    assert f["median_age"] == pytest.approx(15 + (1300 - 810) / 670 * 15, abs=0.05)
    even = facts(male=[50, 50], female=[50, 50], groups=["0-9", "10-19"])
    assert even["median_age"] == pytest.approx(10.0)
    assert even["mean_age"] == pytest.approx(10.0)


def test_open_group_width_changes_the_mean():
    a = facts(**VILLAGE)
    b = facts(open_width=20, **VILLAGE)
    assert b["mean_age"] > a["mean_age"]
    assert a["open_group_width_assumed"] == 10


def test_straddling_groups_are_split():
    f = facts(groups=["0-9", "10-19", "20-59", "60-69", "70+"], male=[10, 10, 40, 10, 5], female=[10, 10, 40, 10, 5])
    assert f["percent_under_15"] == pytest.approx(100 * (20 + 10) / 150, abs=0.05)
    assert f["percent_65_and_over"] == pytest.approx(100 * (10 + 10) / 150, abs=0.05)


def test_shapes():
    assert facts(male=[10, 8, 6, 4, 2], female=[10, 8, 6, 4, 2])["shape"] == "expansive"
    assert facts(male=[4, 5, 6, 7, 6], female=[4, 5, 6, 7, 6])["shape"] == "constrictive"
    assert facts(male=[6, 6, 6, 6, 5], female=[6, 6, 6, 6, 5])["shape"] == "stationary"


def test_percent_input_and_default_groups():
    f = facts(unit="percent", male=[10, 9, 8, 7, 6, 5, 4, 1], female=[10, 9, 8, 7, 6, 5, 4, 1])
    assert f["total"] == 100
    assert f["groups"] == 8 and f["largest_group"] == "0-4"


def test_comparison():
    f = facts(compare={"label": 2000, "male": [500, 300, 200, 100, 50, 10], "female": [490, 300, 210, 110, 60, 20]},
              **VILLAGE)
    assert f["compare"]["label"] == "2000"
    assert f["compare"]["total"] == 2350
    assert f["compare"]["change_percent"] == pytest.approx(100 * 250 / 2350, abs=0.05)
    assert f["compare"]["percent_under_15"] > f["percent_under_15"]


def test_drawing():
    tikz = rc.draw("age_pyramid", dict(title="Village", **VILLAGE)).tikz
    assert "Males" in tikz and "Females" in tikz and "{75+}" in tikz
    assert "median age" in tikz and "rectangle" in tikz
    pct = rc.draw("age_pyramid", dict(display="percent", **VILLAGE)).tikz
    assert r"\% of the population" in pct


def test_statement_has_axes_and_table_but_no_bars():
    tikz = rc.draw("age_pyramid", dict(statement=True, **VILLAGE)).tikz
    assert "tabular" in tikz and "{0-14}" in tikz
    assert "!45!white" not in tikz and "median age" not in tikz


def test_comparison_outline_and_values():
    tikz = rc.draw("age_pyramid", dict(compare={"male": [1] * 6, "female": [1] * 6, "label": "1990"},
                                       show={"values": True}, **VILLAGE)).tikz
    assert "line width=1.1pt" in tikz and "1990" in tikz and "{410}" in tikz


def test_aliases_and_rows():
    f = rc.draw("population_pyramid", {"men": [5, 4], "women": [5, 4], "ages": ["0-19", "20+"]}).facts
    assert f["total"] == 18
    rows = [{"age": "0-14", "male": 3, "female": 3}, {"age": "15+", "male": 2, "female": 2}]
    assert facts(data=rows)["total"] == 10
    assert rc.draw("pyramide_des_ages", {"hommes": [1, 1], "femmes": [1, 1]}).facts["total"] == 4


@pytest.mark.parametrize("bad", [
    {"male": [1, 2, 3], "female": [1, 2]},
    {"male": [1, 2], "female": [1, 2], "groups": ["0-4"]},
    {"male": [1, -2], "female": [1, 2]},
    {"male": [0, 0], "female": [0, 0]},
    {"male": [1, 2], "female": [1, 2], "groups": ["10-19", "0-9"]},
    {"male": [1, 2, 3], "female": [1, 2, 3], "groups": ["0-9", "10+", "20-29"]},
    {"male": [1, 2], "female": [1, 2], "groups": ["young", "old"]},
    {"male": [1, 2], "female": [1, 2], "compare": {"male": [1], "female": [1]}},
    {"male": [1, 2], "female": [1, 2], "colors": ["blue", "chartreuse"]},
    {"male": [1, 2], "female": [1, 2], "colour": "red"},
])
def test_validation(bad):
    with pytest.raises(SpecError):
        rc.draw("age_pyramid", bad)
