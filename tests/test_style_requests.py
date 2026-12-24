"""What teachers ask of a figure once it is drawn, tool by tool, in both engines.

``style_requests.json`` holds the words of the request, the example it is about,
the ``style`` that answers it and, for a request on the physics ("the other way"),
the fields of the specification that change. The tools of chemistry and
installation have theirs in ``style_requests_chemistry.json``.
"""

import copy
import json
from pathlib import Path

import pytest

import rockcompass as rc
from rockcompass.render import typst as typst_engine

REQUESTS = json.loads(Path(__file__).with_name("style_requests.json").read_text(encoding="utf-8"))
CASES = [pytest.param(t, item, id=f"{t}-{n}") for t, items in REQUESTS.items() for n, item in enumerate(items, 1)]
#: Asked of every figure.
ANY = {"no text": {"text": False}, "larger texts": {"text": {"size": 13}}, "thicker lines": {"lines": {"width": 1.3}},
       "in black": {"all": {"color": "black"}}, "blue texts": {"text": "blue"}}


def changed(spec, fields):
    """``spec`` with some fields replaced; ``None`` takes one off, a number is a place in a list."""
    out = copy.deepcopy(spec)
    for key, value in fields.items():
        key = int(key) if isinstance(out, list) else key
        old = out[key] if isinstance(out, list) else out.get(key)
        if isinstance(value, dict) and isinstance(old, (dict, list)):
            out[key] = changed(old, value)
        elif value is None:
            out.pop(key, None)
        else:
            out[key] = value
    return out


def drawn(tool, spec, style):
    """The figure in LaTeX and in Typst; the field ``style`` of a tool goes on as ``preset``."""
    own = spec.get("style")
    if isinstance(own, str) and style and "preset" not in style:
        style = {"preset": own, **style}
    spec = {**spec, "style": style} if style else spec
    tikz = rc.draw(tool, spec, engine="latex").tikz
    figure = rc.draw(tool, spec, engine="typst")
    return tikz, figure.svg() if typst_engine.available() else figure.typ()


@pytest.mark.parametrize("tool, item", CASES)
def test_a_request_changes_the_figure(tool, item):
    spec = changed(rc.examples(tool)[item["example"]], item.get("spec", {}))
    before, after = drawn(tool, spec, None), drawn(tool, spec, item["style"])
    assert before[0] != after[0] and before[1] != after[1], item["text"]
    if "spec" in item:
        assert before != drawn(tool, rc.examples(tool)[item["example"]], None), item["text"]


@pytest.mark.parametrize("request_", ANY)
@pytest.mark.parametrize("tool", list(REQUESTS))
def test_what_is_asked_of_every_figure(tool, request_):
    spec = rc.examples(tool)[REQUESTS[tool][0]["example"]]
    before, after = drawn(tool, spec, None), drawn(tool, spec, ANY[request_])
    if request_ != "in black":                                    # a black and white table is already so
        assert before[0] != after[0] and before[1] != after[1]


def test_there_are_enough_requests():
    assert all(len(items) + len(ANY) >= 10 for items in REQUESTS.values())
    other = json.loads(Path(__file__).with_name("style_requests_chemistry.json").read_text(encoding="utf-8"))
    assert sorted([*REQUESTS, *other]) == sorted(rc.list_tools())


def test_the_simplified_expression_does_not_need_its_groups():
    """Hiding the groups of a Karnaugh map leaves its result: it used to become F = 0."""
    spec = rc.examples("karnaugh_map")["with_dont_cares"]
    assert "F = 0" not in rc.draw("karnaugh_map", {**spec, "style": {"groups": False}}, engine="latex").tikz
    assert "F = 0" not in rc.draw("karnaugh_map", {**spec, "show": {"groups": False}}, engine="latex").tikz


def test_a_vertex_keeps_its_circle_without_its_name():
    spec = {**rc.examples("graph")["directed_cycle"], "style": {"vertices": {"label": False}}}
    assert rc.draw("graph", spec, engine="latex").tikz.count("minimum size") == 3


def test_an_outline_alone_is_not_filled():
    spec = {**rc.examples("geometry2d")["circumcircle"], "style": {"ABC": {"fill": "none"}}}
    assert "fill: rgb(0%, 0%, 0%, 60%)" not in rc.draw("geometry2d", spec, engine="typst").typ()


def test_a_room_takes_a_colour_and_a_name():
    out = rc.draw("building_plan", {**rc.examples("building_plan")["two_bedroom_house"], "style": {
        "kitchen": {"fill": "orange!20", "label": "Cook"}, "room_names": {"size": 11}}}, engine="latex").tikz
    assert "fill=orange!20" in out and out.count("Cook") == 1 and "6.57 m$^2$" in out and "cellcolor" not in out
