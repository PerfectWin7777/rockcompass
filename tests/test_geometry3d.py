"""Projection, hidden lines, solids, sections and measures of the ``geometry3d`` tool."""

import json
import math
from pathlib import Path

import numpy as np
import pytest

import rockcompass as rc
from rockcompass.tools.geometry3d import engine as g
from rockcompass.tools.geometry3d import schema as s
from rockcompass.tools.geometry3d.tool import _Figure

EXAMPLES = Path(rc.__file__).parent / "tools" / "geometry3d" / "examples"


def draw(steps, **config):
    return rc.draw("geometry3d", {"config": config, "steps": steps} if config else {"steps": steps})


def scene(steps, **config):
    spec = s.Geometry3DSpec.model_validate({"config": config, "steps": steps})
    return spec, spec._scene


def visibility(spec, sc):
    fig = _Figure(spec)
    return fig.vis, fig.proj


def P(proj, x):
    return np.array(proj(np.array(x, dtype=float)))


CUBE = [{"type": "cube", "id": "cube", "side": 4}]


# ------------------------------------------------------------------ projection
def test_cavalier_projection_keeps_the_front_face():
    proj = g.Projector(s.View())
    a, b = P(proj, np.array([0.0, 0, 0])), P(proj, np.array([4.0, 0, 3]))
    assert b - a == pytest.approx([4, 3])
    depth = P(proj, np.array([0.0, 1, 0])) - a
    assert np.linalg.norm(depth) == pytest.approx(0.5)
    assert math.degrees(math.atan2(depth[1], depth[0])) == pytest.approx(30)


@pytest.mark.parametrize("view", [
    {"projection": "cavalier"},
    {"projection": "orthographic", "azimuth": 40, "elevation": 25},
    {"projection": "isometric"},
])
def test_view_direction_is_not_seen(view):
    proj = g.Projector(s.View(**view))
    x = np.array([1.0, 2.0, 3.0])
    assert P(proj, x + 5 * proj.d) == pytest.approx(P(proj, x))


def test_isometric_axes_have_equal_length():
    proj = g.Projector(s.View(projection="isometric"))
    o = P(proj, np.zeros(3))
    lengths = [np.linalg.norm(P(proj, e) - o) for e in np.eye(3)]
    assert lengths == pytest.approx([lengths[0]] * 3)


# ------------------------------------------------------------------ hidden lines
def test_cavalier_cube_hides_the_back_bottom_left_corner():
    spec, sc = scene(CUBE)
    vis, _ = visibility(spec, sc)
    p = sc.points
    assert vis.hidden(p["D"])
    for name in "ABCEFGH":
        assert not vis.hidden(p[name]), name


def test_edges_at_the_hidden_corner_are_dashed_and_the_others_solid():
    spec, sc = scene(CUBE)
    vis, _ = visibility(spec, sc)
    p = sc.points
    for a, b in ("DA", "DC", "DH"):
        runs = vis.split([p[a], p[b]])
        assert any(not visible for visible, _ in runs), a + b
    for a, b in ("AB", "BC", "EF", "FG", "GH", "HE", "AE", "BF", "CG"):
        runs = vis.split([p[a], p[b]])
        assert all(visible for visible, _ in runs), a + b


def test_space_diagonal_is_hidden_inside_the_cube():
    spec, sc = scene(CUBE)
    vis, _ = visibility(spec, sc)
    mid = (sc.points["A"] + sc.points["G"]) / 2
    assert vis.hidden(mid)


def test_hidden_edges_are_drawn_in_the_hidden_style():
    tikz = draw(CUBE).tikz
    assert "dashed" in tikz
    assert "dotted" not in tikz
    assert "dotted" in draw(CUBE, hidden_style="dotted").tikz


def test_visibility_override():
    steps = CUBE + [{"type": "segment", "points": ["A", "G"], "style": {"visibility": "visible", "color": "red"}}]
    spec, sc = scene(steps)
    tikz = draw(steps).tikz
    red = [line for line in tikz.splitlines() if "red" in line]
    assert red and not any("dashed" in line for line in red)


def test_sphere_back_of_equator_is_hidden():
    spec, sc = scene([{"type": "sphere", "id": "b", "radius": 2, "show_radius": False}],
                     view={"projection": "orthographic", "azimuth": 0, "elevation": 20})
    vis, proj = visibility(spec, sc)
    front = 2 * proj.d / np.linalg.norm(proj.d)
    front[2] = 0
    front = 2 * front / np.linalg.norm(front)
    assert not vis.hidden(front * 1.0001)
    assert vis.hidden(-front * 0.999)


# ------------------------------------------------------------------ solids
def test_cube_facts():
    facts = draw(CUBE).facts["solids"]["cube"]
    assert (facts["vertices"], facts["edges"], facts["faces"]) == (8, 12, 6)
    assert facts["volume"] == pytest.approx(64)
    assert facts["surface_area"] == pytest.approx(96)
    assert facts["space_diagonal"] == pytest.approx(4 * math.sqrt(3))


def test_cube_naming_convention():
    p = draw(CUBE).facts["points"]
    assert p["A"] == [0, 0, 0] and p["C"] == [4, 4, 0] and p["E"] == [0, 0, 4] and p["G"] == [4, 4, 4]


def test_cuboid_volume_and_area():
    facts = draw([{"type": "cuboid", "id": "b", "size": [2, 3, 4]}]).facts["solids"]["b"]
    assert facts["volume"] == pytest.approx(24)
    assert facts["surface_area"] == pytest.approx(2 * (6 + 8 + 12))


def test_second_solid_takes_free_letters():
    facts = draw(CUBE + [{"type": "cube", "id": "c2", "side": 1, "origin": [6, 0, 0]}]).facts
    assert facts["points"]["I"] == [6, 0, 0] and "P" in facts["points"]


def test_regular_prism():
    steps = [{"type": "regular_polygon", "id": "base", "sides": 6, "radius": 2},
             {"type": "prism", "id": "P", "base": list("ABCDEF"), "vector": [0, 0, 5]}]
    facts = draw(steps).facts
    solid = facts["solids"]["P"]
    assert (solid["vertices"], solid["edges"], solid["faces"]) == (12, 18, 8)
    assert solid["volume"] == pytest.approx(3 * math.sqrt(3) / 2 * 4 * 5)
    assert "A'" in facts["points"]


def test_pyramid_height_places_the_apex_above_the_centroid():
    steps = [{"type": "point", "id": n, "at": at} for n, at in
             zip("ABCD", ([0, 0, 0], [4, 0, 0], [4, 4, 0], [0, 4, 0]))]
    steps.append({"type": "pyramid", "id": "P", "base": list("ABCD"), "apex": "S", "height": 5})
    steps.append({"type": "measure", "name": "SA", "distance": ["S", "A"]})
    facts = draw(steps).facts
    assert facts["points"]["S"] == [2, 2, 5]
    assert facts["solids"]["P"]["volume"] == pytest.approx(16 * 5 / 3)
    assert facts["measures"]["SA"]["value"] == pytest.approx(math.sqrt(33))
    assert facts["measures"]["SA"]["exact"] == "sqrt(33)"


def test_regular_tetrahedron():
    steps = [{"type": "point", "id": "A", "at": [0, 0, 0]}, {"type": "point", "id": "B", "at": [2, 0, 0]},
             {"type": "point", "id": "C", "at": [1, math.sqrt(3), 0]},
             {"type": "pyramid", "id": "T", "base": ["A", "B", "C"], "apex": "D",
              "apex_at": [1, math.sqrt(3) / 3, math.sqrt(8 / 3)]}]
    solid = draw(steps).facts["solids"]["T"]
    assert (solid["vertices"], solid["edges"], solid["faces"]) == (4, 6, 4)
    assert solid["volume"] == pytest.approx(2 ** 3 / (6 * math.sqrt(2)), rel=1e-5)


def test_pyramid_frustum_volume():
    steps = [{"type": "point", "id": n, "at": at} for n, at in
             zip("ABCD", ([0, 0, 0], [4, 0, 0], [4, 4, 0], [0, 4, 0]))]
    steps.append({"type": "pyramid_frustum", "id": "F", "base": list("ABCD"), "apex": [2, 2, 6], "cut": 0.5})
    solid = draw(steps).facts["solids"]["F"]
    assert solid["volume"] == pytest.approx(16 * 6 / 3 * (1 - 0.5 ** 3))


def test_cylinder_cone_and_frustum():
    cyl = draw([{"type": "cylinder", "id": "c", "radius": 2, "height": 5}]).facts["solids"]["c"]
    assert cyl["volume"] == pytest.approx(math.pi * 4 * 5)
    assert cyl["surface_area"] == pytest.approx(2 * math.pi * 2 * 5 + 2 * math.pi * 4)
    cone = draw([{"type": "cone", "id": "k", "radius": 3, "height": 4}]).facts["solids"]["k"]
    assert cone["volume"] == pytest.approx(math.pi * 9 * 4 / 3)
    assert cone["slant_height"] == pytest.approx(5)
    assert cone["lateral_area"] == pytest.approx(math.pi * 3 * 5)
    fr = draw([{"type": "cone", "id": "f", "radius": 3, "top_radius": 1, "height": 3,
                "names": ["O", "O'", "A"]}]).facts["solids"]["f"]
    assert fr["volume"] == pytest.approx(math.pi * 3 / 3 * (9 + 3 + 1))


def test_sphere_facts():
    solid = draw([{"type": "sphere", "id": "b", "radius": 3}]).facts["solids"]["b"]
    assert solid["volume"] == pytest.approx(4 / 3 * math.pi * 27)
    assert solid["surface_area"] == pytest.approx(4 * math.pi * 9)


def test_tilted_cylinder_axis():
    solid = draw([{"type": "cylinder", "id": "c", "radius": 1, "height": 3, "axis": [1, 0, 0]}]).facts
    assert solid["points"]["O'"] == pytest.approx([3, 0, 0])


# ------------------------------------------------------------------ points
def test_point_constructions():
    steps = CUBE + [
        {"type": "midpoint", "id": "I", "of": ["A", "G"]},
        {"type": "point_on_segment", "id": "P", "segment": ["A", "B"], "t": 0.25},
        {"type": "centroid", "id": "K", "of": ["B", "D", "E"]},
        {"type": "translate", "id": "T", "point": "A", "by": ["B", "C"]},
        {"type": "translate", "id": "U", "point": "A", "vector": [1, 1, 1]},
        {"type": "projection", "id": "R", "point": "G", "onto": ["A", "B"]},
        {"type": "projection", "id": "Q", "point": "A", "onto": ["B", "D", "E"]},
        {"type": "intersection", "id": "M", "line": ["A", "G"], "with": ["B", "D", "E"]},
    ]
    p = draw(steps).facts["points"]
    assert p["I"] == pytest.approx([2, 2, 2])
    assert p["P"] == pytest.approx([1, 0, 0])
    assert p["K"] == pytest.approx([4 / 3] * 3)
    assert p["T"] == pytest.approx([0, 4, 0])
    assert p["U"] == pytest.approx([1, 1, 1])
    assert p["R"] == pytest.approx([4, 0, 0])
    assert p["Q"] == pytest.approx([4 / 3] * 3)
    assert p["M"] == pytest.approx([4 / 3] * 3)


def test_intersection_of_two_lines():
    steps = [{"type": "point", "id": n, "at": at} for n, at in
             zip("ABCD", ([0, 0, 0], [2, 2, 2], [2, 0, 0], [0, 2, 2]))]
    steps.append({"type": "intersection", "id": "I", "line": ["A", "B"], "with": ["C", "D"]})
    assert draw(steps).facts["points"]["I"] == pytest.approx([1, 1, 1])


# ------------------------------------------------------------------ sections
def test_section_triangle_of_the_cube():
    steps = CUBE + [{"type": "section", "id": "t", "solid": "cube", "plane": ["E", "B", "D"]}]
    sec = draw(steps).facts["sections"]["t"]
    assert sec["shape"] == "equilateral triangle"
    assert sorted(sec["vertices"]) == ["B", "D", "E"]
    assert sec["area"] == pytest.approx(math.sqrt(3) / 4 * 32)


def test_section_regular_hexagon_names_only_new_vertices():
    steps = CUBE + [
        {"type": "midpoint", "id": "I", "of": ["B", "F"]},
        {"type": "midpoint", "id": "J", "of": ["E", "H"]},
        {"type": "midpoint", "id": "K", "of": ["B", "C"]},
        {"type": "section", "id": "h", "solid": "cube", "plane": ["I", "J", "K"], "names": ["L", "M", "N"]},
    ]
    facts = draw(steps).facts
    sec = facts["sections"]["h"]
    assert sec["shape"] == "regular hexagon"
    assert sorted(sec["vertices"]) == list("IJKLMN")
    assert sec["area"] == pytest.approx(3 * math.sqrt(3) / 2 * 8)
    assert {"L", "M", "N"} <= set(facts["points"])


def test_section_rectangle_and_square():
    rect = draw(CUBE + [{"type": "section", "id": "r", "solid": "cube", "plane": ["A", "C", "G"]}]).facts
    assert rect["sections"]["r"]["shape"] == "rectangle"
    assert rect["sections"]["r"]["area"] == pytest.approx(4 * 4 * math.sqrt(2))
    steps = CUBE + [{"type": "point", "id": "P", "at": [0, 0, 1]}, {"type": "point", "id": "Q", "at": [1, 0, 1]},
                    {"type": "point", "id": "R", "at": [0, 1, 1]},
                    {"type": "section", "id": "s", "solid": "cube", "plane": ["P", "Q", "R"],
                     "names": ["S1", "S2", "S3"]}]
    sec = draw(steps).facts["sections"]["s"]
    assert sec["shape"] == "square" and sec["area"] == pytest.approx(16)


def test_round_sections_are_discs():
    sphere = draw([{"type": "sphere", "id": "b", "radius": 3},
                   {"type": "point", "id": "P", "at": [0, 0, 1.5], "label": ""},
                   {"type": "point", "id": "Q", "at": [1, 0, 1.5], "label": ""},
                   {"type": "point", "id": "R", "at": [0, 1, 1.5], "label": ""},
                   {"type": "section", "id": "c", "solid": "b", "plane": ["P", "Q", "R"]}]).facts["sections"]["c"]
    assert sphere["shape"] == "circle"
    assert sphere["radius"] == pytest.approx(math.sqrt(9 - 2.25))
    cone = draw([{"type": "cone", "id": "k", "radius": 2.5, "height": 5},
                 {"type": "point", "id": "P", "at": [0, 0, 2]}, {"type": "point", "id": "Q", "at": [1, 0, 2]},
                 {"type": "point", "id": "R", "at": [0, 1, 2]},
                 {"type": "section", "id": "c", "solid": "k", "plane": ["P", "Q", "R"]}]).facts["sections"]["c"]
    assert cone["radius"] == pytest.approx(1.5)


# ------------------------------------------------------------------ measures, vectors, planes
def test_measures_with_exact_forms():
    steps = [{"type": "point", "id": "O", "at": [0, 0, 0]}, {"type": "point", "id": "A", "at": [3, 0, 0]},
             {"type": "point", "id": "B", "at": [0, 4, 0]}, {"type": "point", "id": "C", "at": [0, 0, 3]},
             {"type": "measure", "name": "d_plane", "distance": ["O", "A", "B", "C"]},
             {"type": "measure", "name": "d_line", "distance": ["O", "A", "B"]},
             {"type": "measure", "name": "AB", "distance": ["A", "B"]},
             {"type": "measure", "name": "angle_AOB", "angle": ["A", "O", "B"]},
             {"type": "measure", "name": "lines", "angle": ["O", "A", "O", "C"]},
             {"type": "measure", "name": "line_plane", "angle": ["O", "C", "O", "A", "B"]},
             {"type": "measure", "name": "planes", "angle": ["O", "A", "B", "O", "A", "C"]}]
    m = draw(steps).facts["measures"]
    assert m["d_plane"]["value"] == pytest.approx(12 / math.sqrt(41))
    assert m["d_plane"]["exact"] == "12*sqrt(41)/41"
    assert m["d_line"]["value"] == pytest.approx(12 / 5)
    assert m["AB"]["value"] == pytest.approx(5)
    assert m["angle_AOB"]["value"] == pytest.approx(90)
    assert m["lines"]["value"] == pytest.approx(90)
    assert m["line_plane"]["value"] == pytest.approx(90)
    assert m["planes"]["value"] == pytest.approx(90)


def test_vectors_and_plane_equation():
    facts = draw([{"type": "point", "id": "O", "at": [0, 0, 0]},
                  {"type": "vector", "id": "u", "start": "O", "components": [1, 2, 2]},
                  {"type": "point", "id": "A", "at": [1, 0, 0]}, {"type": "point", "id": "B", "at": [0, 1, 0]},
                  {"type": "point", "id": "C", "at": [0, 0, 1]},
                  {"type": "plane", "id": "P", "through": ["A", "B", "C"], "normal": True}]).facts
    assert facts["vectors"]["u"]["norm"] == pytest.approx(3)
    assert facts["planes"]["P"]["equation"] == "x + y + z - 1 = 0"


def test_axes_and_unit_vectors_are_drawn():
    tikz = draw([{"type": "point", "id": "M", "at": [1, 2, 3]}], axes={"unit_vectors": True}).tikz
    assert "\\vec{k}" in tikz
    tikz = draw([{"type": "point", "id": "M", "at": [1, 2, 3]}], axes={"labels": ["x", "y", "z"]}).tikz
    assert "$z$" in tikz


# ------------------------------------------------------------------ validation
@pytest.mark.parametrize("steps,message", [
    ([{"type": "midpoint", "id": "M", "of": ["A", "Z"]}], "not defined by an earlier step"),
    (CUBE + [{"type": "cube", "id": "c2", "side": 1, "names": list("ABCDEFGH")}], "already defined"),
    (CUBE + [{"type": "intersection", "id": "I", "line": ["A", "B"], "with": ["D", "C"]}], "parallel"),
    ([{"type": "point", "id": n, "at": at} for n, at in
      zip("ABCD", ([0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0.5]))]
     + [{"type": "prism", "id": "p", "base": list("ABCD"), "vector": [0, 0, 1]}], "not flat"),
    ([{"type": "cylinder", "id": "c", "radius": 1, "height": 2},
      {"type": "point", "id": "P", "at": [0, 0, 1]}, {"type": "point", "id": "Q", "at": [1, 0, 1.5]},
      {"type": "point", "id": "R", "at": [0, 1, 1]},
      {"type": "section", "id": "s", "solid": "c", "plane": ["P", "Q", "R"]}], "perpendicular to its axis"),
    (CUBE + [{"type": "section", "id": "s", "solid": "cube", "plane": ["E", "B", "D"], "names": ["X"]}],
     "new vertices"),
    ([{"type": "text", "text": "hi"}], "give either 'at' or 'near'"),
    ([{"type": "measure", "name": "x", "distance": ["A", "B"], "angle": ["A", "B", "C"]}], "not both"),
])
def test_validation_errors(steps, message):
    with pytest.raises(rc.SpecError) as err:
        draw(steps)
    assert message in str(err.value)


def test_skipped_steps_report_only_the_first_problem():
    with pytest.raises(rc.SpecError) as err:
        draw([{"type": "midpoint", "id": "M", "of": ["A", "Z"]}, {"type": "midpoint", "id": "N", "of": ["M", "M"]}])
    assert "1 problem" in str(err.value)


# ------------------------------------------------------------------ examples
@pytest.mark.parametrize("path", sorted(EXAMPLES.glob("*.json")), ids=lambda p: p.stem)
def test_examples_draw(path):
    fig = rc.draw("geometry3d", json.loads(path.read_text()))
    assert "\\begin{tikzpicture}" in fig.tikz
    assert fig.facts["points"]


def test_aliases():
    assert rc.draw("solid_geometry", {"steps": CUBE}).facts["solids"]["cube"]["volume"] == pytest.approx(64)
