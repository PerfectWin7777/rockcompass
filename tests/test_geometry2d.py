"""Construction, validation and facts of the ``geometry2d`` tool."""

import math

import numpy as np
import pytest

import rockcompass as rc
from rockcompass.tools.geometry2d import engine as g



def pt(name, x, y):
    return {"type": "point", "id": name, "at": [x, y]}


def draw(steps, **config):
    return rc.draw("geometry2d", {"config": config, "steps": steps})


def triangle():
    return [pt("A", 0, 0), pt("B", 6, 0), pt("C", 1.6, 4)]


# ----------------------------------------------------------------- engine
def test_line_intersection_and_equation():
    d1 = g.Line.through(np.array([0.0, 0.0]), np.array([2.0, 2.0]))
    d2 = g.Line.through(np.array([0.0, 4.0]), np.array([4.0, 0.0]))
    assert np.allclose(g.intersect_lines(d1, d2), [2, 2])
    assert d1.equation(2) == "y = x"
    assert g.Line.through(np.array([3.0, 0.0]), np.array([3.0, 5.0])).equation(2) == "x = 3"


def test_parallel_lines_do_not_meet():
    d1 = g.Line.through(np.array([0.0, 0.0]), np.array([1.0, 1.0]))
    d2 = g.Line.through(np.array([0.0, 1.0]), np.array([1.0, 2.0]))
    with pytest.raises(g.GeometryError, match="parallel"):
        g.intersect_lines(d1, d2)


def test_circle_intersections():
    c1 = g.Circle(np.array([0.0, 0.0]), 2.0)
    c2 = g.Circle(np.array([2.0, 0.0]), 2.0)
    first, second = g.intersect_circles(c1, c2)
    assert np.allclose(first, [1, math.sqrt(3)])  # left of the direction c1 -> c2
    assert np.allclose(second, [1, -math.sqrt(3)])


def test_triangle_centers():
    a, b, c = np.array([0.0, 0.0]), np.array([4.0, 0.0]), np.array([0.0, 3.0])
    assert np.allclose(g.triangle_center("circumcenter", a, b, c), [2, 1.5])
    assert np.allclose(g.triangle_center("orthocenter", a, b, c), [0, 0])
    assert np.allclose(g.triangle_center("incenter", a, b, c), [1, 1])
    assert np.allclose(g.triangle_center("centroid", a, b, c), [4 / 3, 1])


# ------------------------------------------------------------ construction
def test_circumcenter_is_on_the_perpendicular_bisectors():
    f = draw(triangle() + [
        {"type": "perpendicular_bisector", "id": "m1", "of": ["A", "B"]},
        {"type": "perpendicular_bisector", "id": "m2", "of": ["B", "C"]},
        {"type": "intersection", "ids": ["O"], "of": ["m1", "m2"]},
        {"type": "circumcircle", "id": "c", "triangle": ["A", "B", "C"]},
        {"type": "draw_circles", "circles": ["c"]},
        {"type": "draw_points", "points": ["O"]},
    ])
    assert f.facts["points"]["O"] == pytest.approx(f.facts["circles"]["c"]["center"], abs=1e-4)
    assert f.facts["lines"]["m1"] == "x = 3"


def test_tangents_from_a_point_are_perpendicular_to_the_radius():
    f = draw([
        pt("O", 0, 0), pt("P", 5, 0),
        {"type": "circle", "id": "c", "center": "O", "radius": 3},
        {"type": "tangents_from", "ids": ["T1", "T2"], "circle": "c", "point": "P"},
        {"type": "draw_segments", "segments": [["P", "T1"], ["P", "T2"]]},
        {"type": "mark_right_angle", "angle": ["O", "T1", "P"]},
        {"type": "draw_points", "points": ["T1", "T2"]},
    ])
    assert f.facts["segments"]["PT1"] == pytest.approx(4)
    assert f.facts["angles"]["OT1P"] == pytest.approx(90)


def test_transformations():
    f = draw([
        pt("O", 0, 0), pt("A", 2, 1), pt("B", 1, 1),
        {"type": "rotation", "id": "R", "point": "A", "center": "O", "angle": 90},
        {"type": "homothety", "id": "H", "point": "A", "center": "O", "ratio": -2},
        {"type": "translation", "id": "T", "point": "A", "vector": ["O", "B"]},
        {"type": "reflection", "id": "S", "point": "A", "center": "B"},
        {"type": "draw_points", "points": ["R", "H", "T", "S"]},
    ])
    points = f.facts["points"]
    assert points["R"] == pytest.approx([-1, 2])
    assert points["H"] == pytest.approx([-4, -2])
    assert points["T"] == pytest.approx([3, 2])
    assert points["S"] == pytest.approx([0, 1])


def test_square_and_regular_polygon_areas():
    f = draw([
        pt("A", 0, 0), pt("B", 3, 0), pt("O", 10, 0),
        {"type": "square", "ids": ["C", "D"], "base": ["A", "B"]},
        {"type": "regular_polygon", "ids": ["P1", "P2", "P3", "P4", "P5", "P6"], "center": "O", "radius": 2},
        {"type": "draw_polygon", "vertices": ["A", "B", "C", "D"]},
        {"type": "draw_polygon", "vertices": ["P1", "P2", "P3", "P4", "P5", "P6"]},
    ])
    square, hexagon = f.facts["polygons"]
    assert square["area"] == pytest.approx(9) and square["perimeter"] == pytest.approx(12)
    assert hexagon["area"] == pytest.approx(6 * math.sqrt(3), abs=1e-3)


def test_third_vertex_by_sides():
    f = draw([
        pt("A", 0, 0), pt("B", 5, 0),
        {"type": "third_vertex", "id": "C", "base": ["A", "B"], "kind": "sides", "sides": [3, 4]},
        {"type": "draw_polygon", "vertices": ["A", "B", "C"]},
        {"type": "mark_right_angle", "angle": ["A", "C", "B"]},
    ])
    assert f.facts["points"]["C"][1] > 0  # on the left of AB
    assert f.facts["angles"]["ACB"] == pytest.approx(90)


def test_figure_compiles_to_tikz():
    f = draw(triangle() + [{"type": "draw_polygon", "vertices": ["A", "B", "C"]},
                           {"type": "mark_angle", "angle": ["B", "A", "C"], "label": "measure"},
                           {"type": "draw_points", "points": ["A", "B", "C"]}], grid=True, axes=True)
    assert f.tikz.startswith("\\begin{tikzpicture}")
    assert "^\\circ" in f.tikz


# -------------------------------------------------------------- validation
def errors(steps, **config):
    with pytest.raises(rc.SpecError) as error:
        draw(steps, **config)
    return str(error.value)


def test_undefined_and_duplicate_ids():
    message = errors([pt("A", 0, 0), pt("A", 1, 1), {"type": "midpoint", "id": "M", "of": ["A", "Z"]},
                      {"type": "draw_points", "points": ["A"]}])
    assert "'A' is already defined" in message
    assert "'Z' is not defined by an earlier step" in message


def test_wrong_kind():
    message = errors([pt("A", 0, 0), pt("B", 1, 0),
                      {"type": "line", "id": "d", "through": ["A", "B"]},
                      {"type": "midpoint", "id": "M", "of": ["A", "d"]},
                      {"type": "draw_points", "points": ["A"]}])
    assert "'d' is a line, but a point is needed here" in message


def test_parallel_lines_are_reported():
    message = errors([pt("A", 0, 0), pt("B", 1, 1), pt("C", 0, 1), pt("D", 1, 2),
                      {"type": "line", "id": "d1", "through": ["A", "B"]},
                      {"type": "line", "id": "d2", "through": ["C", "D"]},
                      {"type": "intersection", "ids": ["I"], "of": ["d1", "d2"]},
                      {"type": "draw_points", "points": ["I"]}])
    assert "parallel" in message
    # the drawing step that uses I is skipped, not reported again
    assert "'I' is not defined" not in message


def test_triangle_inequality():
    message = errors([pt("A", 0, 0), pt("B", 10, 0),
                      {"type": "third_vertex", "id": "C", "base": ["A", "B"], "kind": "sides", "sides": [3, 4]},
                      {"type": "draw_points", "points": ["A"]}])
    assert "triangle inequality" in message


def test_right_angle_mark_is_checked():
    message = errors(triangle() + [{"type": "mark_right_angle", "angle": ["B", "A", "C"]}])
    assert "not 90" in message


def test_tangent_point_must_be_on_the_circle():
    message = errors([pt("O", 0, 0), pt("A", 5, 5),
                      {"type": "circle", "id": "c", "center": "O", "radius": 1},
                      {"type": "tangent", "id": "t", "circle": "c", "at": "A"},
                      {"type": "draw_lines", "lines": ["t"]}])
    assert "is not on the circle" in message


def test_errors_are_reported_together():
    message = errors([pt("A", 0, 0), pt("B", 0, 0), pt("C", 1, 1),
                      {"type": "line", "id": "d", "through": ["A", "B"]},
                      {"type": "circumcircle", "id": "c", "triangle": ["A", "C", "Q"]},
                      {"type": "draw_vectors", "vectors": [["A", "C"]], "labels": ["u", "v"]}])
    assert "3 construction problems" in message
    assert "same, so they do not define a line" in message
    assert "'Q' is not defined" in message
    assert "'labels' has 2 items for 1 vectors" in message


def test_a_drawing_step_is_required():
    assert "drawing step" in errors([pt("A", 0, 0)])
