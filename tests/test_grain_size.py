"""Sieve analysis, curve reading, classifications and drawing of the ``grain_size`` tool."""

import json
from pathlib import Path

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.grain_size.engine import Curve, a_line, fines_class, u_line
from rockcompass.tools.grain_size.schema import sieve_size

EXAMPLES = Path(rc.__file__).parent / "tools" / "grain_size" / "examples"


def draw(**data):
    return rc.draw("grain_size", data)


def sample_facts(**sample):
    extra = sample.pop("_spec", {})
    return draw(samples=[sample], **extra).facts["samples"][0]


def sand(**more):
    base = {"name": "S1", "total_mass": 2000,
            "sieves": [[20, 0], [10, 85], [5, 210], [2, 330], [1, 280], [0.5, 300], [0.25, 260], [0.125, 180],
                       [0.08, 95]], "pan": 255}
    base.update(more)
    return base


def passing(points, **more):
    return dict({"name": "P", "passing": points}, **more)


# -- inputs --------------------------------------------------------------------
def test_sieve_names():
    assert sieve_size("No. 200") == 0.075
    assert sieve_size("#40") == 0.425
    assert sieve_size("3/4 in") == 19.0
    assert sieve_size("1.5in") == 37.5
    assert sieve_size(4) == 4.0
    assert sieve_size("0,08") == 0.08
    with pytest.raises(ValueError):
        sieve_size("tiny")


@pytest.mark.parametrize("sample, message", [
    ({"name": "x", "sieves": [[2, 10], {"size": 1, "passing": 50}]}, "all the sieves"),
    ({"name": "x", "sieves": [[2, 10], [2, 5]]}, "twice"),
    ({"name": "x", "passing": [[2, 50], [1, 60]]}, "larger"),
    ({"name": "x", "total_mass": 10, "sieves": [[2, 10], [1, 5]]}, "more than the total"),
    ({"name": "x"}, "give its sieves"),
    ({"name": "x", "liquid_limit": 30, "plastic_limit": 40}, "plastic limit is above"),
])
def test_invalid_samples(sample, message):
    with pytest.raises(SpecError, match=message):
        draw(samples=[sample])


def test_aliases_and_forms():
    f = draw(samples=[{"label": "A", "tamis": [{"opening": "No. 4", "refus": 40}, {"d": 2, "mass": 60}],
                       "pan": 100, "LL": 40, "PL": 25}]).facts["samples"][0]
    assert f["name"] == "A"
    assert f["table"][0]["size"] == 4.75
    assert f["plasticity"]["plasticity_index"] == 15
    single = rc.draw("grain_size", {"name": "solo", "passing": [[2, 100], [0.08, 20]]}).facts
    assert single["samples"][0]["name"] == "solo"


# -- sieve table and curve -------------------------------------------------------
def test_table_by_mass():
    f = sample_facts(**sand())
    rows = f["table"]
    assert rows[1] == {"size": 10.0, "retained": 85.0, "retained_percent": 4.25,
                       "cumulative_retained_percent": 4.25, "passing": 95.75}
    assert rows[-1]["size"] == 0 and rows[-1]["retained"] == 255
    assert rows[-2]["passing"] == 13.0
    assert f["dmax_mm"] == 20.0
    assert f["passing_percent"]["80um"] == 13.0


def test_mass_loss_warning():
    s = sand(total_mass=2100)
    f = sample_facts(**s)
    assert any("missing after sieving" in w for w in f["warnings"])
    assert f["table"][-2]["passing"] == pytest.approx(100 * (2100 - 1740) / 2100, abs=0.01)


def test_washed_mass():
    s = sand(total_mass=2300, washed_mass=2000)
    f = sample_facts(**s)
    assert "warnings" not in f
    assert f["table"][-2]["passing"] == pytest.approx(100 * (2300 - 1740) / 2300, abs=0.01)


def test_curve_is_monotone_and_exact_at_points():
    c = Curve([(10, 100), (2, 60), (0.5, 30), (0.08, 10)])
    assert c.passing(2) == pytest.approx(60)
    assert c.size(30) == pytest.approx(0.5)
    vals = [p for _, p in c.sampled(20)]
    assert all(b >= a - 1e-9 for a, b in zip(vals, vals[1:]))
    for p in (12, 45, 80):
        assert c.passing(c.size(p)) == pytest.approx(p, abs=1e-6)


def test_d_values_and_coefficients():
    f = sample_facts(**passing([[20, 100], [6, 60], [1.5, 30], [0.5, 10], [0.08, 2]]))
    pct = f["percentiles_mm"]
    assert pct["D10"] == pytest.approx(0.5)
    assert pct["D30"] == pytest.approx(1.5)
    assert pct["D60"] == pytest.approx(6)
    assert f["cu"] == pytest.approx(12)
    assert f["cc"] == pytest.approx(0.75)
    assert f["grading"].startswith("gap graded")


def test_cu_undefined_without_d10():
    f = sample_facts(**sand())
    assert f["cu"] is None and "finer sieve" in f["cu_note"]


def test_hazen_only_for_clean_uniform_sand():
    f = sample_facts(**passing([[2, 100], [0.6, 60], [0.4, 30], [0.25, 10], [0.08, 1]]))
    assert f["hazen_permeability_m_per_s"] == pytest.approx(0.01 * 0.25 ** 2, rel=1e-3)
    g = sample_facts(**passing([[20, 100], [6, 60], [1.5, 30], [0.5, 10], [0.08, 2]]))
    assert "hazen_permeability_m_per_s" not in g and "hazen_note" in g


def test_hydrometer_merged_and_capped():
    f = sample_facts(**passing([[2, 100], [0.08, 80]], hydrometer=[[0.05, 85], [0.01, 50], [0.002, 30]]))
    assert any("more than at a larger size" in w for w in f["warnings"])
    assert f["percentiles_mm"]["D30"] == pytest.approx(0.002, rel=1e-3)
    assert f["fractions_percent"]["clay"] == pytest.approx(30)


def test_fractions_in_three_standards():
    f = sample_facts(**passing([[63, 100], [20, 80], [4.75, 60], [2, 50], [0.075, 20], [0.063, 18], [0.002, 5],
                                [0.001, 2]]))
    fr = f["fractions_percent"]
    assert fr["gravel"] == pytest.approx(50)
    assert fr["sand"] == pytest.approx(32)
    assert fr["silt"] == pytest.approx(13)
    assert fr["clay"] == pytest.approx(5)
    astm = f["fractions_other_standards"]["astm"]
    assert astm["gravel"] == pytest.approx(40)
    assert astm["sand"] == pytest.approx(40)
    assert astm["fines"] == pytest.approx(20)


def test_fraction_split_at_the_finest_sieve():
    fr = sample_facts(**sand())["fractions_percent"]
    assert fr["sand"] is None
    assert fr["sand down to 0.08 mm"] == pytest.approx(55.75)
    assert fr["finer than 0.08 mm"] == 13.0


# -- plasticity ---------------------------------------------------------------------
def test_chart_lines():
    assert a_line(50) == pytest.approx(21.9)
    assert u_line(50) == pytest.approx(37.8)


@pytest.mark.parametrize("ll, pi, organic, zone", [
    (40, 20, False, "CL"), (60, 35, False, "CH"), (40, 8, False, "ML"), (70, 20, False, "MH"),
    (20, 5, False, "CL-ML"), (40, 8, True, "OL"), (70, 20, True, "OH"),
])
def test_fines_class(ll, pi, organic, zone):
    assert fines_class(ll, pi, organic) == zone


def test_plasticity_facts():
    f = sample_facts(**passing([[2, 100], [0.08, 90], [0.002, 40]], liquid_limit=60, plastic_limit=25,
                               water_content=45))
    pl = f["plasticity"]
    assert pl["plasticity_index"] == 35
    assert pl["position"] == "above the A-line"
    assert pl["activity"] == pytest.approx(35 / 40, rel=1e-3)
    assert pl["consistency_index"] == pytest.approx((60 - 45) / 35, abs=1e-3)
    assert pl["consistency"] == "soft"
    above = sample_facts(name="u", liquid_limit=30, plasticity_index=29)
    assert "U-line" in above["plasticity"]["warning"]


# -- classifications ---------------------------------------------------------------
@pytest.mark.parametrize("points, limits, symbol", [
    ([[20, 100], [6, 60], [4.75, 55], [1.5, 30], [0.5, 10], [0.075, 2]], {"non_plastic": True}, "SP"),
    ([[4.75, 100], [1, 60], [0.35, 30], [0.12, 10], [0.075, 3]], {"non_plastic": True}, "SW"),
    ([[4.75, 100], [0.5, 60], [0.3, 30], [0.2, 10], [0.075, 4]], {"non_plastic": True}, "SP"),
    ([[50, 100], [20, 60], [5, 30], [1, 10], [0.075, 3]], {"non_plastic": True}, "GW"),
    ([[50, 100], [20, 60], [5, 30], [1, 10], [0.075, 8]], {"liquid_limit": 22, "plastic_limit": 19}, "GW-GM"),
    ([[4.75, 100], [2, 80], [0.075, 30]], {"liquid_limit": 35, "plastic_limit": 18}, "SC"),
    ([[4.75, 100], [2, 80], [0.075, 30]], {"liquid_limit": 30, "plastic_limit": 27}, "SM"),
    ([[2, 100], [0.075, 85]], {"liquid_limit": 45, "plastic_limit": 20}, "CL"),
    ([[2, 100], [0.075, 85]], {"liquid_limit": 70, "plastic_limit": 30}, "CH"),
    ([[2, 100], [0.075, 85]], {"liquid_limit": 65, "plastic_limit": 40}, "MH"),
])
def test_uscs(points, limits, symbol):
    f = sample_facts(**passing(points, **limits), _spec={"classification": ["uscs"]})
    assert f["uscs"]["symbol"] == symbol


def test_uscs_group_name_and_stand_in_sieve():
    u = sample_facts(**sand(liquid_limit=32, plastic_limit=21))["uscs"]
    assert u["symbol"] == "SC"
    assert u["name"] == "clayey sand with gravel"
    assert "80 um" in u["note"]


def test_uscs_missing_inputs():
    u = sample_facts(**passing([[4.75, 100], [2, 80], [0.075, 30]]))["uscs"]
    assert u["symbol"] is None and "limits" in u["missing"]
    v = sample_facts(**passing([[4.75, 100], [2, 80], [0.5, 60]]))["uscs"]
    assert "0.075" in v["missing"]
    w = sample_facts(name="fine", liquid_limit=45, plastic_limit=20)["uscs"]
    assert w["symbol"] == "CL" and "limits only" in w["basis"]


@pytest.mark.parametrize("points, limits, group, gi", [
    ([[37.5, 100], [2, 28], [0.425, 14], [0.075, 6]], {"liquid_limit": 22, "plastic_limit": 19}, "A-1-a", 0),
    ([[9.5, 100], [2, 88], [0.425, 62], [0.075, 4]], {"non_plastic": True}, "A-3", 0),
    ([[2, 100], [0.425, 96], [0.075, 72]], {"liquid_limit": 36, "plastic_limit": 21}, "A-6", 10),
    ([[2, 100], [0.425, 98], [0.075, 84]], {"liquid_limit": 48, "plastic_limit": 22}, "A-7-6", 23),
    ([[2, 100], [0.425, 98], [0.075, 84]], {"liquid_limit": 60, "plastic_limit": 40}, "A-7-5", None),
    ([[2, 100], [0.425, 80], [0.075, 25]], {"liquid_limit": 35, "plastic_limit": 27}, "A-2-4", 0),
])
def test_aashto(points, limits, group, gi):
    a = sample_facts(**passing(points, **limits), _spec={"classification": ["aashto"]})["aashto"]
    assert a["group"] == group
    if gi is not None:
        assert a["group_index"] == gi


@pytest.mark.parametrize("points, more, cls", [
    ([[2, 100], [0.08, 80]], {"plasticity_index": 8, "liquid_limit": 30}, "A1"),
    ([[2, 100], [0.08, 80]], {"plasticity_index": 18, "liquid_limit": 40}, "A2"),
    ([[2, 100], [0.08, 80]], {"plasticity_index": 30, "liquid_limit": 55}, "A3"),
    ([[2, 100], [0.08, 80]], {"plasticity_index": 45, "liquid_limit": 80}, "A4"),
    ([[2, 100], [0.08, 80]], {"vbs": 3}, "A2"),
    ([[20, 100], [2, 60], [0.08, 20]], {"vbs": 1.0}, "B5"),
    ([[20, 100], [2, 60], [0.08, 20]], {"vbs": 2.0}, "B6"),
    ([[5, 100], [2, 90], [0.08, 4]], {"vbs": 0.05}, "D1"),
    ([[20, 100], [2, 40], [0.08, 4]], {"vbs": 0.05}, "D2"),
    ([[5, 100], [2, 90], [0.08, 8]], {"vbs": 0.15}, "B1"),
    ([[5, 100], [2, 90], [0.08, 8]], {"vbs": 0.5}, "B2"),
    ([[20, 100], [2, 40], [0.08, 8]], {"vbs": 0.15}, "B3"),
    ([[20, 100], [2, 40], [0.08, 8]], {"vbs": 0.5}, "B4"),
    ([[150, 100], [50, 90], [2, 40], [0.08, 20]], {"vbs": 1.0}, "C1B5"),
    ([[150, 100], [50, 50], [2, 20], [0.08, 4]], {"vbs": 0.05}, "D3"),
])
def test_gtr(points, more, cls):
    g = sample_facts(**passing(points, **more), _spec={"classification": ["gtr"]})["gtr"]
    assert g["class"] == cls


def test_gtr_candidates_without_vbs():
    g = sample_facts(**passing([[20, 100], [2, 40], [0.08, 8]]))["gtr"]
    assert g["class"] is None
    assert g["candidates"] == ["D2", "B3", "B4"]
    assert "VBS" in g["missing"]
    c = sample_facts(**passing([[150, 100], [50, 50], [2, 20], [0.08, 4]]))["gtr"]
    assert c["class"] == "C2"


# -- sedimentology ------------------------------------------------------------------
def test_folk_ward_symmetric_sand():
    # a symmetric curve in phi: equal steps of passing around the median
    pts = [[2, 100], [1, 99], [0.5, 84], [0.354, 50], [0.25, 16], [0.125, 1], [0.0625, 0]]
    fw = sample_facts(**passing(pts), _spec={"standard": "wentworth", "folk_ward": True})["folk_ward"]
    assert fw["mean_phi"] == pytest.approx(1.5, abs=0.05)
    assert fw["skewness_class"] == "symmetrical"
    assert fw["sorting"] == pytest.approx(0.5, abs=0.12)
    assert fw["mean_class"] == "medium sand"


def test_folk_ward_off_the_curve():
    fw = sample_facts(**sand())["folk_ward"]
    assert "phi95" in fw["percentiles_off_the_curve"]
    assert "graphic_sorting" in fw


# -- drawing ------------------------------------------------------------------------
def test_chart_with_casagrande_and_results():
    tikz = draw(samples=[sand(liquid_limit=32, plastic_limit=21)], show={"table": True, "histogram": True}).tikz
    assert "Plasticity chart" in tikz and "A-line" in tikz
    assert r"$D_{60}=1.29$" in tikz
    assert "Sieve (mm)" in tikz and "Retained (\\%)" in tikz
    assert "USCS \\textbf{SC}" in tikz and "GTR \\textbf{B5}" in tikz


def test_no_chart_without_limits():
    tikz = draw(samples=[sand()]).tikz
    assert "Plasticity chart" not in tikz


def test_limits_only_draws_the_chart_alone():
    tikz = draw(samples=[{"name": "C", "liquid_limit": 50, "plastic_limit": 20}]).tikz
    assert "Plasticity chart" in tikz and "Particle size" not in tikz


def test_statement_hides_answers():
    sol = draw(samples=[sand(liquid_limit=32, plastic_limit=21)]).tikz
    st = draw(samples=[sand(liquid_limit=32, plastic_limit=21)], statement=True)
    assert "D_{60}" in sol and "D_{60}" not in st.tikz
    assert "USCS" not in st.tikz
    assert "Sieve (mm)" in st.tikz and "{330}" in st.tikz
    assert "{68.8}" not in st.tikz
    assert st.facts["samples"][0]["uscs"]["symbol"] == "SC"
    shown = draw(samples=[sand()], statement=True, blank=["curve"]).tikz
    assert "{68.8}" in shown


def test_french_and_decreasing():
    tikz = draw(samples=[sand(liquid_limit=32, plastic_limit=21)], language="fr", direction="decreasing").tikz
    assert "Tamisats cumul" in tikz and "Abaque de Casagrande" in tikz
    assert "LCPC \\textbf{Ap}" in tikz
    assert "jusqu" in tikz


def test_astm_sieve_numbers():
    tikz = draw(samples=[passing([[4.75, 100], [0.425, 50], [0.075, 10]])], standard="astm",
                show={"sieve_numbers": True}).tikz
    assert r"\#200" in tikz and "fines" in tikz


def test_several_samples_have_their_own_marks():
    tikz = draw(samples=[sand(), passing([[20, 100], [6, 60], [1.5, 30], [0.5, 10], [0.08, 2]])]).tikz
    assert "red!75!black" in tikz and "blue!75!black" in tikz


def test_aliases_resolve():
    assert rc.draw("granulometrie", {"samples": [sand()]}).facts["samples"][0]["dmax_mm"] == 20


@pytest.mark.parametrize("path", sorted(EXAMPLES.glob("*.json")), ids=lambda p: p.stem)
def test_examples_draw(path):
    fig = rc.draw("grain_size", json.loads(path.read_text()))
    assert fig.tikz.startswith(r"\begin{tikzpicture}")
    assert fig.facts["samples"]
