"""The look of the chemistry and installation figures: 114 requests of teachers, and the figures that are turned."""

import copy
import json
import re
from pathlib import Path

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.registry import get_tool
from rockcompass.render import typst as typst_engine
from rockcompass.style import drawn

REQUESTS = json.loads(Path(__file__).with_name("style_requests_chemistry.json").read_text(encoding="utf-8"))
CASES = [pytest.param(tool, item, id=f"{tool}-{n}") for tool, items in REQUESTS.items() for n, item in enumerate(items, 1)]


def tikz(tool, spec, style=None):
    return rc.draw(tool, {**copy.deepcopy(spec), **({"style": style} if style else {})}, engine="latex").tikz


@pytest.mark.parametrize("tool, item", CASES)
def test_a_request_changes_the_figure(tool, item):
    """Each request is drawn, by both engines, and is not the figure without a style."""
    spec, style = item["spec"], item["style"]
    if style:
        assert tikz(tool, spec, style) != tikz(tool, spec)
    figure = rc.draw(tool, {**copy.deepcopy(spec), "style": style}, engine="typst")
    assert figure.typ().strip()
    if typst_engine.available():
        assert figure.svg().lstrip().startswith("<")


@pytest.mark.parametrize("tool", list(REQUESTS))
def test_an_unknown_name_is_refused(tool):
    with pytest.raises(SpecError, match="Unknown element"):
        tikz(tool, REQUESTS[tool][0]["spec"], {"flying_saucer": "red"})


@pytest.mark.parametrize("tool", list(REQUESTS))
def test_every_element_can_be_hidden(tool):
    """``false`` works on each name of a figure, and leaves fewer strokes or texts."""
    name = next(iter(rc.examples(tool)))
    spec = rc.validate(tool, copy.deepcopy(rc.examples(tool)[name]))
    plain, active = drawn(lambda: get_tool(tool).to_tikz(spec))
    from rockcompass.style import Style

    for element in active.elements.values():
        if element.drawn:
            hidden, _ = drawn(lambda: get_tool(tool).to_tikz(spec), Style.from_any({element.name: False}, strict=False))
            assert hidden != plain, element.name


def texts(source):
    return re.findall(r"\\node\[[^]]*\] at \(([-\d.]+),([-\d.]+)\) \{(.*)\};", source)


def place(source, text):
    return next((float(x), float(y)) for x, y, t in texts(source) if text in t)


def test_left_is_the_left_of_the_page_on_a_mirrored_setup():
    spec = {"scene": {"type": "titration", "beaker": "CH3COOH", "burette": "NaOH"}, "mirror": True}
    middle = place(tikz("lab_apparatus", spec), "beaker")[0]
    left = place(tikz("lab_apparatus", spec, {"beaker": {"label_position": "left"}}), "beaker")[0]
    assert left < 0 < abs(middle) and left != middle


def test_a_shift_is_that_of_the_page_on_a_figure_that_goes_up():
    spec = {"circuits": ["lighting", "sockets"], "direction": "up"}
    before = place(tikz("distribution_board", spec), "Q1")
    after = place(tikz("distribution_board", spec, {"Q1": {"label_shift": [0, 5]}}), "Q1")
    assert after[1] == pytest.approx(before[1] + 0.5, abs=0.06) and after[0] == pytest.approx(before[0], abs=0.01)


def test_a_new_name_stays_on_its_own_text():
    """Renaming a circuit or a device leaves its rating, its section and the letters of its symbol."""
    spec = {"circuits": [{"kind": "lighting", "points": 5}, "sockets"], "view": "panel"}
    out = tikz("distribution_board", spec, {"lighting": {"label": "Lamps"}, "Q1": {"label": "D1"}})
    assert out.count("Lamps") == 1 and out.count("D1") == 1 and "\\textbf{D1}" in out
    plan = {"rooms": [{"name": "Hall", "x0": 0, "y0": 0, "x1": 4, "y1": 3}],
            "devices": [{"kind": "data_socket", "room": "Hall", "side": "north", "position": 1}], "legend": False}
    out = tikz("electrical_plan", plan, {"J1": {"label": "Desk"}})
    assert out.count("Desk") == 1 and "RJ45" in out


def test_the_conductors_keep_their_colour_in_a_coloured_device():
    spec = {"circuit": "two_way"}
    out = tikz("wiring_diagram", spec, {"E1": {"color": "magenta"}})
    wires = [line for line in tikz("wiring_diagram", spec).splitlines() if "line width=0.9pt] " in line and "--" in line and not line.startswith("\\draw[black")]
    assert wires and all(line in out for line in wires)


def test_an_earth_wire_in_two_colours():
    out = tikz("wiring_diagram", {"circuit": "two_way"}, {"earth": {"color": "green", "second_color": "yellow"}})
    assert re.search(r"\\draw\[yellow, line width=0.9pt, dashed\]", out)


@pytest.mark.parametrize("wedge", ["right", "left"])
@pytest.mark.parametrize("hand", ["R", "S"])
def test_the_side_of_the_wedge_keeps_the_configuration(hand, wedge):
    """The arrow of the ranks turns clockwise for R, on the side where the wedge is."""
    spec = {"scene": {"type": "center", "groups": ["CH3", "OH", "COOH", "H"], "configuration": hand, "wedge": wedge,
                      "show_rotation": True, "show_priorities": True}}
    out = tikz("stereochemistry", spec)
    arrow = re.search(r"\\draw\[[^]]*Stealth[^]]*\]\s*(.*);", out).group(1)
    points = [tuple(map(float, p)) for p in re.findall(r"\(([-\d.]+),([-\d.]+)\)", arrow)]
    turn = sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(points, points[1:]))
    assert (turn < 0) == (hand == "R")
    solid = next(line for line in out.splitlines() if line.startswith("\\fill[black]"))
    tip = re.findall(r"\(([-\d.]+),", solid)[1]
    assert (float(tip) < 0) == (wedge == "left")
    # the ranks met in the order 1, 2, 3 on the page say the same
    ranks = {t: (float(x), float(y)) for x, y, t in texts(out) if t in "123"}
    a, b, c = ranks["1"], ranks["2"], ranks["3"]
    assert ((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) < 0) == (hand == "R")
    assert rc.draw("stereochemistry", spec, engine="latex").facts["configuration"] == hand


def test_a_legend_goes_to_the_side_asked_for():
    plan = rc.examples("electrical_plan")["bedroom_two_way"]
    below, right = tikz("electrical_plan", plan), tikz("electrical_plan", plan, {"legend": {"label_position": "right"}})
    edge = max(float(x) for x, _, t in texts(right) if t.startswith("X"))
    assert place(right, "light point")[0] > edge > place(below, "light point")[0]


def test_numbers_of_the_parts_in_circles():
    spec = {"scene": {"type": "titration"}, "parts": "numbers"}
    assert tikz("lab_apparatus", spec, {"part_numbers": {"marker": "circle"}}).count("circle (") > tikz("lab_apparatus", spec).count("circle (") + 5


def _looks(tool, name="complete", **style):
    spec = {k: v for k, v in rc.examples(tool)[name].items() if k != "style"}
    return rc.draw(tool, {**spec, "style": style}, engine="latex").tikz


@pytest.mark.parametrize("tool, name, element, old", [
    ("titration", "complete", "species_1", None), ("titration", "complete", "equivalence_point", "{$E$}"),
    ("electrochemical_cell", "complete", "electrode_left", None), ("electrochemical_cell", "complete", "bridge", "salt bridge"),
    ("energy_profile", "complete", "curve", "{without a catalyst}"), ("energy_profile", "complete", "catalysed_curve", "with iodide ions"),
    ("reaction_kinetics", "reactant_and_product", "product_curve", None)])
def test_the_label_of_an_element_is_its_name_on_the_figure(tool, name, element, old):
    source = _looks(tool, name, **{element: {"label": "new name"}})
    assert source.count("{new name}") == 1                              # in the key or beside the curve, not both
    assert old is None or old not in source


def test_a_renamed_volume_is_renamed_at_the_half_equivalence():
    source = _looks("titration", V_E={"label": "V_{eq}"})
    assert "$V_{eq}/2$" in source and "V_E/2" not in source


def test_a_point_takes_the_marker_asked_for():
    assert "rectangle" in _looks("titration", species=False, indicators=False, equivalence_point={"marker": "square"})


def test_a_row_of_the_key_can_be_hidden_and_the_note_of_the_circuits_follows_their_names():
    assert "{without a catalyst}" not in _looks("energy_profile", legend_1=False)
    assert "circuit of the board" in _looks("electrical_plan")
    assert "circuit of the board" not in _looks("electrical_plan", circuit_names=False)


def test_the_word_curve_is_about_the_main_curve():
    one = _looks("energy_profile", curve={"color": "green", "label": "alone"})
    both = _looks("energy_profile", curves="green")
    assert 0 < one.count("draw=green") < both.count("draw=green") and one.count("{alone}") == 1


def test_no_name_is_crossed_by_the_line_of_a_ph_that_is_read():
    spec = rc.examples("acid_base_diagram")["complete"]
    line = re.search(r"dash dot[^;]*\] \(([\d.]+),", rc.draw("acid_base_diagram", spec, engine="latex").tikz)
    x = float(line.group(1))
    for name in ("COOH", "2.35"):
        at = re.search(r"\\node\[anchor=west[^;]*?at \(([\d.]+),[^;]*" + name, rc.draw("acid_base_diagram", spec, engine="latex").tikz)
        assert float(at.group(1)) > x


@pytest.mark.parametrize("tool", list(REQUESTS))
def test_the_guide_opens_on_the_complete_example(tool):
    guide = (Path(rc.__file__).parent / "tools" / tool / "guide.md").read_text(encoding="utf-8")
    assert json.loads(re.search(r"```json\n(.*?)```", guide, re.S).group(1)) == rc.examples(tool)["complete"]
