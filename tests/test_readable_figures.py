"""What a teacher noticed on figures asked for in French: words, legends, names, hidden lines, statements."""

import re

import pytest

import rockcompass as rc
from rockcompass.render.escape import math_label


def tikz(tool, spec):
    return rc.draw(tool, spec).tikz


def refused(tool, spec):
    with pytest.raises(rc.SpecError) as error:
        rc.draw(tool, spec)
    return str(error.value)


# ------------------------------------------------------------------ language
@pytest.mark.parametrize("tool", rc.list_tools())
def test_every_tool_takes_a_language_and_a_decimal_sign(tool):
    spec = next(iter(rc.examples(tool).values()))
    for language in ("en", "fr"):
        rc.draw(tool, {**spec, "language": language})
    assert "language" in rc.guide(tool)


def test_french_words():
    map_ = next(iter(rc.examples("timeline").values()))
    assert "Temps" in tikz("timeline", {**map_, "language": "fr"})
    net = next(iter(rc.examples("stereonet").values()))
    assert "Canevas de Schmidt" in tikz("stereonet", {**net, "net": "schmidt", "language": "fr"})


def test_accented_words_in_math():
    assert math_label(r"\text{Yaoundé}") == r"$\text{Yaoundé}$"
    assert r"\text{" in math_label("é")


# ------------------------------------------------------------------ chart
CLOUD = [[1, 12], [2, 15], [3, 17], [4, 21], [5, 24], [6, 26]]


def scatter(**config):
    return {"config": config, "chart": {"type": "scatter", "series": [{"name": "Bénéfice", "points": CLOUD}],
                                        "regression": {}}}


def test_the_legend_hides_no_point():
    assert "legend pos=north west" in tikz("chart", scatter())
    assert "legend pos=north east" in tikz("chart", scatter(legend_position="north east"))


def test_a_full_chart_has_its_legend_outside():
    series = [{"name": "A", "points": [[0, 0], [1, 9], [2, 0], [3, 9], [4, 0]]},
              {"name": "B", "points": [[0, 9], [1, 0], [2, 9], [3, 0], [4, 9]]}]
    assert "at={(1.03,1)}" in tikz("chart", {"chart": {"type": "line", "series": series}})


# ------------------------------------------------------------------ graph
def towns():
    return {"nodes": [{"id": "d", "label": "Douala", "x": 0, "y": 0}, {"id": "k", "label": r"\text{Yaoundé}", "x": 1.5, "y": 0}],
            "edges": [{"source": "d", "target": "k", "weight": "250", "directed": False}]}


def test_long_names_get_room():
    figure = tikz("graph", towns())
    assert r"\text{Douala}" in figure and r"\text{Yaoundé}" in figure
    assert "minimum size=" in figure
    xs = [float(x) for x in re.findall(r"x=(-?[\d.]+)", figure)]
    assert max(xs) > 1.6                                              # spread out: the weight has its place


def test_short_names_keep_the_usual_vertices():
    spec = {"nodes": [{"id": "a", "label": "a", "x": 0, "y": 0}, {"id": "b", "label": "B_1", "x": 3, "y": 0}],
            "edges": [{"source": "a", "target": "b"}]}
    assert "minimum size" not in tikz("graph", spec)


# ------------------------------------------------------------------ circuit
def nodes(**places):
    return [{"id": name, "coords": list(at)} for name, at in places.items()]


def test_a_voltmeter_across_a_wire_is_refused():
    spec = {"nodes": nodes(A=(0, 3), B=(4, 3), C=(4, 0), D=(0, 0), P=(4, -2), Q=(0, -2)), "branches": [
        {"from_node": "D", "to_node": "A", "component": "battery", "label": "E"},
        {"from_node": "A", "to_node": "B", "component": "resistor", "label": "R"},
        {"from_node": "B", "to_node": "C"}, {"from_node": "C", "to_node": "D"}, {"from_node": "C", "to_node": "P"},
        {"from_node": "P", "to_node": "Q", "component": "voltmeter", "label": "V"}, {"from_node": "Q", "to_node": "D"}]}
    assert "reads 0" in refused("circuit", spec)


def test_components_on_each_other_are_told():
    spec = {"nodes": nodes(A=(0, 4), B=(4, 2), C=(0, 0), D=(-4, 2)), "branches": [
        {"from_node": "C", "to_node": "A", "component": "battery", "label": "E"},
        {"from_node": "D", "to_node": "B", "component": "galvanometer", "label": "G"}]}
    with pytest.warns(rc.RockCompassWarning, match="drawn on each other"):
        rc.draw("circuit", spec)


# ------------------------------------------------------------------ geometry
def test_hidden_side_of_a_section_is_dashed():
    spec = {"steps": [{"type": "section", "id": "s", "solid": "c", "plane": ["A", "I", "J"], "color": "orange"},
                      {"type": "cube", "id": "c", "side": 4, "names": list("ABCDEFGH")},
                      {"type": "midpoint", "id": "I", "of": ["E", "F"]}, {"type": "midpoint", "id": "J", "of": ["F", "G"]}]}
    lines = [line for line in tikz("geometry3d", spec).splitlines() if "draw[orange" in line]      # any order of the steps
    assert sum("dashed" in line for line in lines) == 1 and len(lines) == 4


def test_unknown_point_tells_what_to_do():
    spec = {"steps": [{"type": "pyramid", "id": "S", "base": ["A", "B", "C", "D"], "apex": "S", "height": 8}]}
    assert "'regular_polygon'" in refused("geometry3d", spec)


def plane(*steps, **config):
    points = [{"type": "point", "id": n, "at": at} for n, at in (("O", [0, 0]), ("A", [6, 0]), ("B", [0, 8]))]
    return {"config": config, "steps": [*points, *steps]}


def test_the_origin_is_named_once():
    spec = plane({"type": "draw_points", "points": ["O", "A"]}, axes=True)
    assert tikz("geometry2d", spec).count("$O$") == 1


def test_measures_above_and_below():
    step = {"type": "label_segment", "segment": ["A", "O"]}
    draw = {"type": "draw_segments", "segments": [["O", "A"]]}
    above, below = (tikz("geometry2d", plane(draw, {**step, "side": side})) for side in ("above", "below"))
    assert "anchor=270" in above and "anchor=90" in below


# ------------------------------------------------------------------ plot, optics
def test_point_values():
    spec = {"config": {"x_range": [-1, 3], "y_range": [-0.5, 1.5], "y_step": 0.5}, "elements": [
        {"type": "function", "expression": "e^(-x)"}, {"type": "area", "expression": "e^(-x)", "domain": [0, 2], "label": {"text": "S"}},
        {"type": "points", "coordinates": [[0, 1], [2, "e^(-2)"]], "labels": ["$1$", "$e^{-2}$"]}]}
    figure = tikz("plot", spec)
    assert "(2,0.135335" in figure and "red] at" not in figure and "(axis cs:0,1) {$1$}" not in figure and "{$e^{-2}$}" in figure
    spec["elements"][2]["coordinates"][1][1] = "x + 1"
    assert "not a number" in refused("plot", spec)


def test_the_index_is_written_once():
    scene = {"type": "refraction", "first": {"index": 1, "label": "air (n = 1)"}, "second": {"index": 1.5, "label": "verre"},
             "incidence": 40}
    figure = tikz("optics", {"scene": scene, "language": "fr"})
    assert "n_1" not in figure and "$n_2 = 1{,}5$" in figure


# ------------------------------------------------------------------ mechanics
def slope(**more):
    return {**more, "steps": [
        {"type": "vector", "id": "P", "on": "b", "direction": "down", "label": "\\vec{P}"},
        {"type": "vector", "id": "v", "on": "b", "direction": "up_slope", "kind": "velocity", "label": "\\vec{v}"},
        {"type": "block", "id": "b", "on": "i", "position": 2}, {"type": "incline", "id": "i", "foot": [0, 0], "angle": 30, "length": 5}]}


def test_a_statement_leaves_the_forces_out():
    assert "vec{P}" in tikz("mechanics", slope())
    statement = tikz("mechanics", slope(statement=True))
    assert "vec{P}" not in statement and "vec{v}" in statement
    given = slope(statement=True)
    given["steps"][0]["given"] = True
    assert "vec{P}" in tikz("mechanics", given)


def test_names_keep_off_the_line_of_the_ground():
    spec = {"steps": [{"type": "ground", "id": "g", "y": 0, "x_range": [-1, 7]},
                      {"type": "point", "id": "A", "at": [0, 0], "label": "A", "label_position": "left"}]}
    assert "node[above left, inner sep=2pt] {$A$}" in tikz("mechanics", spec)


def test_cliff_and_track():
    spec = {"steps": [{"type": "profile", "id": "cliff", "points": [[0, 3], [4, 3], [4, 0], [9, 0]]},
                      {"type": "track", "id": "t", "center": [12, 3], "radius": 3, "labels": ["A", "B"]},
                      {"type": "ball", "id": "m", "on": "cliff", "position": 2}, {"type": "ball", "id": "n", "on": "t", "position": 200}]}
    figure = tikz("mechanics", spec)
    assert "$A$" in figure and "$B$" in figure


def test_a_rope_tied_to_the_end_of_a_beam_pulls_it():
    spec = {"steps": [{"type": "point", "id": "O", "at": [0, 0]}, {"type": "point", "id": "A", "at": [5, 0]},
                      {"type": "point", "id": "C", "at": [0, 3]}, {"type": "beam", "id": "OA", "between": ["O", "A"]},
                      {"type": "rope", "id": "r", "path": ["A", "C"]},
                      {"type": "vector", "id": "T", "on": "OA", "at": "A", "direction": "toward", "toward": "r"}]}
    assert rc.draw("mechanics", spec).facts["vectors"]["T"]["direction_deg"] == pytest.approx(149.04, abs=0.01)


# ------------------------------------------------------------------ laboratory, electromagnetism
def test_calorimeter():
    scene = {"type": "calorimètre", "liquid": "eau, 200 g", "object": "bloc de cuivre", "temperature": "24,5 °C"}
    figure = tikz("lab_apparatus", {"scene": scene, "language": "fr"})
    for word in ("couvercle", "agitateur", "bloc de cuivre", "24{,}5"):
        assert word in figure.replace("~", " ")
    numbers = rc.draw("lab_apparatus", {"scene": {"type": "calorimeter", "resistor": True}, "parts": "numbers"})
    assert "heating resistor" in numbers.facts["key"].values()


def test_the_rod_has_its_letters():
    scene = {"type": "rails", "current": 5, "field": 0.2, "length": 20, "rod_name": "MN"}
    figure = tikz("laplace_force", {"scene": scene, "statement": True})
    assert "$M$" in figure and "$N$" in figure


def test_deflection_on_a_screen():
    scene = {"type": "deflection", "show": {"deflections": True}}
    assert "écran" in tikz("charged_particle", {"scene": scene, "qualitative": True, "language": "fr"})
    assert "écran" not in tikz("charged_particle", {"scene": {"type": "deflection"}, "qualitative": True, "language": "fr"})


def test_a_curve_to_read():
    scene = {"type": "rc", "emf": 10, "time_constant": 0.002, "curves": ["u_C"], "view": "graph"}
    blank = tikz("transient", {"scene": scene, "statement": True})
    read = tikz("transient", {"scene": {**scene, "show": {"curve": True}}, "statement": True})
    assert "very thick" in read and "very thick" not in blank and "{$5$}" in read and r"\tau" not in read and r"\tau" in blank
    assert "largest_current_A" not in rc.draw("transient", {"scene": scene}).facts
