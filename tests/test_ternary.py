"""Fields, classification, normalisation and drawing of the ``ternary`` tool."""

import random

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.ternary.engine import (field_shapes, normalise, piece_polygon, point_in_polygon,
                                               polygon_area_centroid, xy)
from rockcompass.tools.ternary.schema import TernarySpec
from rockcompass.tools.ternary.templates import TEMPLATES, satisfied, usda_class
from rockcompass.tools.ternary.tool import chem


def facts(**data):
    return rc.draw("ternary", data).facts


def fields_of(template, points):
    f = facts(template=template, points=points)
    return [p["field_id"] for p in f["points"]]


def names_of(template, points):
    f = facts(template=template, points=points)
    return [p["field"] for p in f["points"]]


def test_qapf_plutonic_names():
    pts = [
        {"Q": 95, "A": 3, "P": 2}, {"Q": 70, "A": 15, "P": 15}, {"Q": 30, "A": 65, "P": 5},
        {"Q": 30, "A": 50, "P": 20}, {"Q": 30, "A": 30, "P": 40}, {"Q": 25, "A": 15, "P": 60},
        {"Q": 25, "A": 2, "P": 73}, {"Q": 10, "A": 85, "P": 5}, {"Q": 10, "A": 60, "P": 30},
        {"Q": 10, "A": 45, "P": 45}, {"Q": 10, "A": 20, "P": 70}, {"Q": 10, "A": 4, "P": 86},
        {"Q": 2, "A": 93, "P": 5}, {"Q": 2, "A": 70, "P": 28}, {"Q": 2, "A": 49, "P": 49},
        {"Q": 2, "A": 20, "P": 78}, {"Q": 2, "A": 3, "P": 95},
        {"A": 90, "P": 5, "F": 5}, {"A": 65, "P": 30, "F": 5}, {"A": 45, "P": 50, "F": 5},
        {"A": 20, "P": 75, "F": 5}, {"A": 3, "P": 92, "F": 5},
        {"A": 70, "P": 5, "F": 25}, {"A": 45, "P": 30, "F": 25}, {"A": 20, "P": 55, "F": 25},
        {"A": 3, "P": 72, "F": 25}, {"A": 10, "P": 10, "F": 80},
    ]
    assert fields_of("qapf_plutonic", pts) == [
        "1a", "1b", "2", "3a", "3b", "4", "5", "6*", "7*", "8*", "9*", "10*", "6", "7", "8", "9", "10",
        "6'", "7'", "8'", "9'", "10'", "11", "12", "13", "14", "15"]


def test_qapf_volcanic_names():
    pts = [{"Q": 30, "A": 65, "P": 5}, {"Q": 30, "A": 40, "P": 30}, {"Q": 30, "A": 10, "P": 60},
           {"Q": 10, "A": 60, "P": 30}, {"Q": 2, "A": 10, "P": 88}, {"A": 10, "P": 85, "F": 5},
           {"A": 70, "P": 5, "F": 25}, {"A": 45, "P": 30, "F": 25}, {"A": 20, "P": 55, "F": 25},
           {"A": 3, "P": 72, "F": 25}, {"A": 20, "P": 5, "F": 75}, {"A": 5, "P": 20, "F": 75},
           {"A": 2, "P": 3, "F": 95}, {"Q": 80, "A": 10, "P": 10}]
    assert names_of("qapf_volcanic", pts) == [
        "alkali-feldspar rhyolite", "rhyolite", "dacite", "quartz trachyte", "andesite / basalt",
        "andesite / basalt", "phonolite", "tephritic phonolite", "phonolitic basanite / phonolitic tephrite",
        "basanite / tephrite", "phonolitic foidite", "tephritic foidite", "foidite", None]
    assert facts(template="qapf_volcanic", points=[{"Q": 80, "A": 10, "P": 10, "label": "X"}])["unclassified"] == ["X"]


def test_limits_go_to_the_upper_side():
    # Q exactly 20 % and P / (A + P) exactly 35 %
    ids = fields_of("qapf_plutonic", [{"Q": 20, "A": 52, "P": 28}, {"Q": 60, "A": 20, "P": 20},
                                      {"Q": 5, "A": 61.75, "P": 33.25}, {"A": 45, "P": 45, "F": 10}])
    assert ids == ["3b", "1b", "8*", "13"]


def test_every_point_has_exactly_one_field():
    rnd = random.Random(3)
    for name, tpl in TEMPLATES.items():
        if name == "usda_soil":
            continue
        for _ in range(3000):
            a, b, c = rnd.random(), rnd.random(), rnd.random()
            x = (a / (a + b + c), b / (a + b + c), c / (a + b + c))
            halves = ("upper", "lower") if tpl.double else ("upper",)
            for half in halves:
                hits = [f.id for f in tpl.fields for p in f.pieces if p.half == half and satisfied(p.constraints, x)]
                if name == "qapf_volcanic" and half == "upper" and x[0] >= 0.6:
                    assert hits == []
                else:
                    assert len(hits) == 1, (name, half, x, hits)


def test_field_polygons_tile_the_triangle():
    s = 9.0
    full = abs(polygon_area_centroid([xy("upper", v, s) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))])[0])
    for name, tpl in TEMPLATES.items():
        for half in (("upper", "lower") if tpl.double else ("upper",)):
            area = 0.0
            for f in tpl.fields:
                for p in f.pieces:
                    if p.half == half:
                        area += abs(polygon_area_centroid([xy(half, v, s) for v in piece_polygon(p)])[0])
            expected = full * (1 - 0.4 ** 2) if (name == "qapf_volcanic" and half == "upper") else full
            assert area == pytest.approx(expected, rel=1e-9), (name, half)


def test_usda_rules_and_polygons_agree():
    # classes of familiar soils
    assert usda_class((20, 40, 40)) == "loam"
    assert usda_class((5, 90, 5)) == "sand"
    assert usda_class((5, 80, 15)) == "loamy sand"
    assert usda_class((10, 65, 25)) == "sandy loam"
    assert usda_class((15, 20, 65)) == "silt loam"
    assert usda_class((5, 8, 87)) == "silt"
    assert usda_class((25, 60, 15)) == "sandy clay loam"
    assert usda_class((33, 32, 35)) == "clay loam"
    assert usda_class((33, 10, 57)) == "silty clay loam"
    assert usda_class((40, 50, 10)) == "sandy clay"
    assert usda_class((45, 5, 50)) == "silty clay"
    assert usda_class((60, 20, 20)) == "clay"
    tpl = TEMPLATES["usda_soil"]
    s = 9.0
    polys = {f.name: [xy("upper", v, s) for v in f.pieces[0].polygon] for f in tpl.fields}
    rnd = random.Random(5)
    checked = 0
    for _ in range(4000):
        a, b, c = rnd.random(), rnd.random(), rnd.random()
        x = (a / (a + b + c), b / (a + b + c), c / (a + b + c))
        name = usda_class(tuple(100 * v for v in x))
        inside = [n for n, poly in polys.items() if point_in_polygon(xy("upper", x, s), poly)]
        if len(inside) == 1:
            assert inside == [name], (x, name, inside)
            checked += 1
    assert checked > 3900
    total = sum(abs(polygon_area_centroid(p)[0]) for p in polys.values())
    full = abs(polygon_area_centroid([xy("upper", v, s) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))])[0])
    assert total == pytest.approx(full, rel=1e-9)


def test_folk_and_shepard():
    assert names_of("folk_sandstone", [{"Q": 97, "F": 2, "R": 1}, {"Q": 85, "F": 10, "R": 5},
                                       {"Q": 85, "F": 5, "R": 10}, {"Q": 50, "F": 45, "R": 5},
                                       {"Q": 50, "F": 30, "R": 20}, {"Q": 50, "F": 20, "R": 30},
                                       {"Q": 50, "F": 5, "R": 45}]) == [
        "quartzarenite", "subarkose", "sublitharenite", "arkose", "lithic arkose", "feldspathic litharenite",
        "litharenite"]
    assert names_of("shepard", [{"sand": 80, "silt": 10, "clay": 10}, {"sand": 60, "silt": 30, "clay": 10},
                                {"sand": 60, "silt": 10, "clay": 30}, {"sand": 30, "silt": 60, "clay": 10},
                                {"sand": 10, "silt": 60, "clay": 30}, {"sand": 30, "silt": 10, "clay": 60},
                                {"sand": 10, "silt": 30, "clay": 60}, {"sand": 34, "silt": 33, "clay": 33},
                                {"sand": 5, "silt": 90, "clay": 5}, {"sand": 5, "silt": 5, "clay": 90}]) == [
        "sand", "silty sand", "clayey sand", "sandy silt", "clayey silt", "sandy clay", "silty clay",
        "sand-silt-clay", "silt", "clay"]
    f = facts(template="folk", points=[{"Q": 50, "F": 30, "R": 20}])
    assert f["points"][0]["ratio"] == pytest.approx(40.0)


def test_normalisation_and_facts():
    f = facts(template="qapf", points=[{"label": "G", "quartz": 3, "alkali_feldspar": 3.5, "plagioclase": 3.5}])
    p = f["points"][0]
    assert p["composition"] == {"Q": 30.0, "A": 35.0, "P": 35.0, "F": 0.0}
    assert p["raw_total"] == 10 and p["field"] == "monzogranite" and p["triangle"] == "QAP"
    assert p["P_over_A_plus_P"] == pytest.approx(50.0)
    f = facts(template="qapf", points=[[0, 40, 20, 40]])
    assert f["points"][0]["triangle"] == "FAP" and f["points"][0]["field_id"] == "12"
    assert f["points"][0]["position_cm"][1] < 0
    tpl = TEMPLATES["usda_soil"]
    half, fr, pct, total = normalise(tpl, [20, 40, 40])
    assert half == "upper" and fr == pytest.approx((0.2, 0.4, 0.4)) and total == 100


def test_string_and_list_points():
    f = facts(apices=["SiO2", "MgO", "FeO"], points=["50/25/25", [2, 1, 1], {"values": "1,1,2", "name": "x"},
                                                     {"sio2": 1, "MgO": 1, "feo": 0}])
    comps = [p["composition"] for p in f["points"]]
    assert comps[0] == {"SiO2": 50.0, "MgO": 25.0, "FeO": 25.0}
    assert comps[1] == comps[0]
    assert comps[2]["FeO"] == 50.0 and f["points"][2]["label"] == "x"
    assert comps[3] == {"SiO2": 50.0, "MgO": 50.0, "FeO": 0.0}
    assert f["unclassified"] == []


def test_custom_fields():
    f = facts(apices=["A", "B", "C"], fields=[{"name": "rich in A", "vertices": [[1, 0, 0], [0.5, 0.5, 0], [0.5, 0, 0.5]]}],
              points=[{"label": "p", "values": [80, 10, 10]}, {"label": "q", "values": [10, 45, 45]}])
    assert [p["field"] for p in f["points"]] == ["rich in A", None]
    assert f["unclassified"] == ["q"]
    assert f["fields"] == [{"id": "1", "name": "rich in A"}]


def test_drawing():
    tikz = rc.draw("ternary", rc.examples("ternary")["qapf_granitoids"]).tikz
    assert r"\begin{tikzpicture}" in tikz and "monzogranite" in tikz and "foidolite" in tikz
    tikz = rc.draw("ternary", rc.examples("ternary")["cas_system"]).tikz
    assert r"SiO\textsubscript{2}" in tikz and "dashed" in tikz
    tikz = rc.draw("ternary", rc.examples("ternary")["usda_soil_textures"]).tikz
    assert "Sand / Silt / Clay" in tikz and r"Clay (\%)" in tikz and "silty clay" in tikz
    tikz = rc.draw("ternary", rc.examples("ternary")["shepard_estuary"]).tikz
    assert "Stealth" in tikz  # connected points


def test_statement():
    spec = rc.examples("ternary")["qapf_statement"]
    tikz = rc.draw("ternary", spec).tikz
    assert tikz.count(r"\rule{2.2cm}") == len(spec["points"])
    assert "R1" in tikz and r"\fill[rcred" not in tikz
    plain = rc.draw("ternary", dict(spec, statement=False)).tikz
    assert "granodiorite" in plain and r"\rule{2.2cm}" not in plain


def test_chem():
    assert chem("Al2O3") == r"Al\textsubscript{2}O\textsubscript{3}"
    assert chem("Na2O+K2O") == r"Na\textsubscript{2}O+K\textsubscript{2}O"
    assert chem("G1") == "G1" and chem("Q / A / P") == "Q / A / P" and chem("CaO") == "CaO"


def test_field_shapes_have_labels():
    for name in TEMPLATES:
        spec = TernarySpec.model_validate({"template": name})
        shapes = field_shapes(spec)
        assert len(shapes) == len(TEMPLATES[name].fields)
        assert all(len(sh.polygons) >= 1 for sh in shapes)


@pytest.mark.parametrize("data, message", [
    ({"template": "qapf", "points": [{"Q": 10, "A": 40, "P": 40, "F": 10}]}, "cannot both"),
    ({"template": "qapf", "points": [[1, 2, 3]]}, "4 values"),
    ({"template": "shepard", "points": [[1, 2, 3, 4]]}, "3 values"),
    ({"points": [[1, 2, 3]]}, "three apices"),
    ({"template": "shepard", "fields": [{"name": "x", "vertices": [[1, 0, 0], [0, 1, 0], [0, 0, 1]]}]}, "custom"),
    ({"template": "shepard", "points": [{"label": "a", "values": [1, 1, 1]}, {"label": "a", "values": [1, 2, 1]}]},
     "duplicate"),
    ({"template": "shepard", "statement": True}, "statement"),
    ({"template": "shepard", "points": [[-1, 2, 3]]}, "negative"),
    ({"template": "shepard", "points": [[0, 0, 0]]}, "positive"),
    ({"template": "shepard", "points": [{"sand": 1, "gravel": 2}]}, "gravel"),
    ({"template": "shepard", "points": ["a/b/c"]}, "composition"),
    ({"template": "qapf", "lines": [{"from": [1, 0, 0, 1], "to": [0, 1, 1, 0]}]}, "Q and F"),
])
def test_validation(data, message):
    with pytest.raises(SpecError, match=message):
        rc.draw("ternary", data)


def test_aliases():
    a = facts(diagram="Streckeisen", samples=[{"q": 30, "a": 35, "p": 35}])
    assert a["template"] == "qapf_plutonic" and a["points"][0]["field"] == "monzogranite"
    assert facts(template="soil texture", points=[{"sand": 40, "silt": 40, "clay": 20}])["points"][0]["field"] == "loam"
    assert facts(template="folk", points=[{"quartz": 90, "feldspar": 5, "lithics": 5}])["template"] == "folk_sandstone"
    assert rc.draw("diagramme_ternaire", {"template": "volcanic", "points": [[30, 40, 30, 0]]}).facts["points"][0][
        "field"] == "rhyolite"
