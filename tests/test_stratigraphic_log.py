"""Layers, facts, layout and drawing of the ``stratigraphic_log`` tool."""

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.stratigraphic_log.engine import Section, ics_color, nice_step, pack, width_fraction
from rockcompass.tools.stratigraphic_log.schema import (CARBONATE_GRAINS, FOSSILS, LITHOLOGIES, STRUCTURES, Layer,
                                                         StratigraphicLogSpec, grain_name, lithology_name, norm)
from rockcompass.tools.stratigraphic_log.symbols import glyph, pattern
from rockcompass.tools.stratigraphic_log.tool import trend_lanes


def draw(**data):
    return rc.draw("stratigraphic_log", data)


def facts(**data):
    return draw(**data).facts


def simple():
    return [{"thickness": 2, "lithology": "sandstone", "grain": "medium"},
            {"thickness": 3, "lithology": "shale"},
            {"thickness": 5, "lithology": "limestone", "grain": "packstone"}]


# -- vocabulary ----------------------------------------------------------------
def test_names_and_aliases():
    assert norm("Gr\u00e8s fin") == "gres_fin"
    assert lithology_name("gres") == "sandstone"
    assert lithology_name("Calcaire") == "limestone"
    assert lithology_name("marne") == "marl"
    assert grain_name("mudstone") == "lime_mudstone"
    assert grain_name("Very fine") == "very_fine"
    assert "wackestone" in CARBONATE_GRAINS
    with pytest.raises(ValueError):
        lithology_name("unobtainium")


def test_layer_shorthands():
    lay = Layer(thickness=2, lithology="sandstone/shale")
    assert (lay.lithology, lay.secondary, lay.mix) == ("sandstone", "shale", "interbedded")
    lay = Layer(thickness=2, lithology="limestone+shale")
    assert (lay.lithology, lay.secondary, lay.mix) == ("limestone", "shale", "mixed")
    lay = Layer(hiatus="Cenomanian missing")
    assert lay.hiatus and lay.label == "Cenomanian missing" and lay.thickness == 0
    lay = Layer(thickness=1, lithology="gres", base_contact="ravinement", structures=["stratification oblique"])
    assert lay.base_contact == "erosional" and lay.structures == ["cross_bedding"]


def test_layer_errors():
    with pytest.raises(ValueError):
        Layer(thickness=0, lithology="shale")
    with pytest.raises(ValueError):
        Layer(thickness=1, lithology="shale", structures=["no_such_structure"])
    with pytest.raises(ValueError):
        Layer(thickness=1, lithology="shale", age_base=10, age_top=20)


def test_every_lithology_has_a_pattern_in_both_sets():
    for lith in LITHOLOGIES:
        for symbols in ("usgs", "french"):
            assert isinstance(pattern(lith, 0.0, 0.0, 3.0, 1.0, symbols, 1), list)


def test_every_structure_and_fossil_has_a_glyph():
    for name in list(STRUCTURES) + list(FOSSILS):
        assert glyph(name, 0.0, 0.0, 0.3), name


# -- engine --------------------------------------------------------------------
def test_helpers():
    assert width_fraction(0) < width_fraction(5) < width_fraction(10) <= 1.0
    assert nice_step(100, 5) in (20, 25)
    ys = pack([(1.0, 0.3), (1.05, 0.3), (1.1, 0.3)], 0.0, 5.0, 0.02)
    assert all(b - a >= 0.3 - 1e-9 for a, b in zip(ys, ys[1:]))
    assert ics_color("Cretaceous") is not None
    assert ics_color("Upper Cretaceous") is not None
    assert ics_color("Cretace superieur") == ics_color("Upper Cretaceous")
    assert ics_color("Mundeck") is None


def test_section_heights_and_scale():
    spec = StratigraphicLogSpec(layers=simple(), height=10)
    sec = Section(spec)
    sec.layout()
    assert sec.total == 10
    assert [(b.base, b.top) for b in sec.beds] == [(0, 2), (2, 5), (5, 10)]
    assert sec.beds[-1].y1 == pytest.approx(10, abs=0.05)


def test_top_down_and_depth():
    spec = StratigraphicLogSpec(layers=simple(), order="top_down", axis="depth", origin=1200)
    sec = Section(spec)
    assert sec.beds[0].layer.lithology == "limestone"
    assert sec.label(0.0) == 1210 and sec.label(sec.total) == 1200


def test_ages_must_not_grow_upward():
    with pytest.raises(SpecError):
        draw(layers=[{"thickness": 1, "lithology": "shale", "age_base": 50},
                     {"thickness": 1, "lithology": "shale", "age_base": 80}])


def test_marks_and_trends_inside_the_section():
    with pytest.raises(SpecError):
        draw(layers=simple(), marks=[{"height": 50, "label": "X"}])
    with pytest.raises(SpecError):
        draw(layers=simple(), trends=[{"base": 0, "top": 30, "kind": "fining"}])


# -- facts ---------------------------------------------------------------------
def test_lithology_shares():
    f = facts(layers=simple())
    assert f["total_thickness"] == 10
    assert f["lithologies"]["limestone"]["percent_of_section"] == 50
    assert f["carbonate_percent"] == 50
    assert f["sand_percent_of_clastics"] == 40
    assert f["sand_to_shale_ratio"] == pytest.approx(0.67, abs=0.01)


def test_interbedded_layer_split_by_ratio():
    f = facts(layers=[{"thickness": 10, "lithology": "sandstone/shale", "ratio": 0.3}])
    assert f["lithologies"]["sandstone"]["thickness"] == pytest.approx(7)
    assert f["lithologies"]["shale"]["thickness"] == pytest.approx(3)


def test_hiatus_and_surfaces():
    f = facts(layers=[{"thickness": 2, "lithology": "granite"},
                      {"hiatus": "Paleozoic missing", "age_base": 540, "age_top": 130},
                      {"thickness": 3, "lithology": "conglomerate", "base_contact": "unconformity"},
                      {"thickness": 2, "lithology": "sandstone", "base_contact": "erosional"}])
    assert f["hiatuses"][0]["missing_time_myr"] == 410
    kinds = sorted(s["contact"] for s in f["surfaces"])
    assert kinds == ["erosional", "unconformity"]


def test_grain_size_sequences():
    f = facts(layers=[{"thickness": 1, "lithology": "conglomerate", "grain": "pebble"},
                      {"thickness": 1, "lithology": "sandstone", "grain": "coarse"},
                      {"thickness": 1, "lithology": "sandstone", "grain": "fine"},
                      {"thickness": 1, "lithology": "siltstone", "grain": "silt"}])
    seq = f["grain_size_sequences"][0]
    assert seq["trend"] == "fining upward" and seq["beds"] == [1, 4]


def test_graded_bed_listed():
    f = facts(layers=[{"thickness": 2, "lithology": "sandstone", "grain": "coarse", "grain_top": "fine"}])
    assert f["graded_beds"][0]["trend"] == "fining upward"


def test_groups_and_rates():
    f = facts(layers=[{"thickness": 10, "lithology": "shale", "stage": "Albian", "series": "Lower Cretaceous",
                       "age_base": 110, "age_top": 105},
                      {"thickness": 20, "lithology": "marl", "stage": "Cenomanian", "series": "Upper Cretaceous",
                       "age_base": 100, "age_top": 95}])
    assert [s["name"] for s in f["stages"]] == ["Albian", "Cenomanian"]
    assert [s["name"] for s in f["series"]] == ["Lower Cretaceous", "Upper Cretaceous"]
    assert f["sedimentation_rates"]


def test_thin_beds_reported():
    f = facts(layers=[{"thickness": 100, "lithology": "shale"}, {"thickness": 0.05, "lithology": "coal"}])
    assert f["beds_drawn_thicker_than_scale"]


# -- drawing -------------------------------------------------------------------
def test_columns_follow_the_data():
    tikz = draw(layers=simple()).tikz
    assert "Facies" not in tikz and "Environment" not in tikz
    tikz = draw(layers=[dict(simple()[0], facies="F1", environment="Shoreface")]).tikz
    assert "Facies" in tikz and "Environment" in tikz


def test_french_headers():
    tikz = draw(layers=simple(), language="fr", symbols="french").tikz
    assert "Lithologie" in tikz and "gende" in tikz


def test_statement_hides_the_answers():
    layers = [dict(simple()[0], structures=["cross_bedding"])] + simple()[1:]
    full = draw(layers=layers)
    st = draw(layers=layers, statement=True)
    assert "Legend" in full.tikz and "Legend" not in st.tikz
    assert len(st.tikz) < len(full.tikz)
    assert st.facts["lithologies"] == full.facts["lithologies"]


def test_curves_and_trends_drawn():
    tikz = draw(layers=simple(),
                curves=[{"name": "GR", "unit": "API", "fill": True, "points": [[0, 20], [5, 80], [10, 40]]}],
                trends=[{"base": 0, "top": 5, "kind": "fining"}, {"base": 2, "top": 10, "kind": "deepening"}]).tikz
    assert "GR (API)" in tikz


def test_overlapping_trends_get_their_own_lane():
    class T:
        def __init__(self, base, top):
            self.base, self.top = base, top
    assert trend_lanes([T(0, 5), T(5, 10), T(0, 10), T(2, 3)]) == [0, 0, 1, 2]


@pytest.mark.parametrize("scale", ["auto", "clastic", "carbonate", "both", "none"])
def test_grain_scales(scale):
    assert draw(layers=simple(), grain_scale=scale).tikz


def test_every_contact_draws():
    layers = [{"thickness": 1, "lithology": "sandstone"}]
    for c in ("sharp", "gradational", "erosional", "unconformity", "fault", "uncertain"):
        layers.append({"thickness": 1, "lithology": "shale", "base_contact": c})
    assert draw(layers=layers).tikz


def test_lenses_nodules_and_mixed():
    assert draw(layers=[{"thickness": 3, "lithology": "limestone", "secondary": "chert", "mix": "nodules"},
                        {"thickness": 3, "lithology": "mudstone", "secondary": "coal", "mix": "lenses"},
                        {"thickness": 3, "lithology": "sandstone", "secondary": "clay", "mix": "mixed"}]).tikz


def test_alias_names():
    assert rc.draw("strat_log", {"layers": simple()}).facts["total_thickness"] == 10
    assert rc.draw("log_stratigraphique", {"layers": simple()}).facts["total_thickness"] == 10
