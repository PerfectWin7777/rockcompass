"""Orientations, projections, intersections, statistics and contours of the ``stereonet`` tool."""

import math

import numpy as np
import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.stereonet.engine import (
    angle_between_lines, auto_levels, dataset_stats, density_grid, great_circle, intersection, kamb_k, line_vector,
    marching_squares, plane_normal, plane_of_pole, pole_of_plane, project, projected_radius, small_circle,
    trend_plunge, unproject,
)
from rockcompass.tools.stereonet.schema import StereonetSpec, dip_direction_from_side, parse_azimuth


def spec(**data):
    return StereonetSpec.model_validate(data)


def facts(**data):
    return rc.draw("stereonet", data).facts


# -- reading orientations ---------------------------------------------------------
@pytest.mark.parametrize("text, value", [("N30E", 30), ("S30E", 150), ("S30W", 210), ("N30W", 330), ("045", 45),
                                         ("SE", 135), (" n 10 e ", 10), (370, 10), ("120.5", 120.5)])
def test_azimuths(text, value):
    assert parse_azimuth(text) == pytest.approx(value)


@pytest.mark.parametrize("text", ["N95E", "E30N", "abc", "", "N30"])
def test_bad_azimuths(text):
    with pytest.raises(ValueError):
        parse_azimuth(text)


def test_dip_side():
    assert dip_direction_from_side(30, "SE") == 120
    assert dip_direction_from_side(30, "NW") == 300
    assert dip_direction_from_side(0, "E") == 90
    with pytest.raises(ValueError):
        dip_direction_from_side(0, "N")


def test_plane_notations_agree():
    s = spec(planes=["120/30", "N30E/30SE", {"strike": 30, "dip": 30}, {"strike": "N30E", "dip": 30, "dip_side": "SE"},
                     {"dip_direction": "S60E", "dip": 30}, [120, 30], {"orientation": "120/30"}])
    assert {(p.dip_direction, p.dip) for p in s.planes} == {(120.0, 30.0)}
    s = spec(notation="strike/dip", planes=["030/30", [30, 30]])
    assert {(p.dip_direction, p.dip) for p in s.planes} == {(120.0, 30.0)}
    s = spec(notation="rhr", planes=["N30E/30NW"])
    assert s.planes[0].dip_direction == 300


def test_lines():
    s = spec(lines=["120/30", [120, 30], {"trend": "S60E", "plunge": 30}, {"orientation": "120/30", "label": "L"}])
    assert {(ln.trend, ln.plunge) for ln in s.lines} == {(120.0, 30.0)}


@pytest.mark.parametrize("bad", [["120/95"], ["N30E/40SE/2"], [{"dip": 30}], ["000/30N"]])
def test_bad_planes(bad):
    with pytest.raises(SpecError):
        rc.draw("stereonet", {"planes": bad})


def test_bad_line_with_side():
    with pytest.raises(SpecError):
        rc.draw("stereonet", {"lines": ["120/30SE"]})


# -- vectors and projections ----------------------------------------------------
def test_line_vector_and_back():
    for t, p in [(0, 0), (45, 30), (120, 60), (300, 89), (359, 10)]:
        tt, pp = trend_plunge(line_vector(t, p))
        assert pp == pytest.approx(p)
        assert tt == pytest.approx(t % 360) or p == 0
    assert trend_plunge(np.array([0, 0, 1.0])) == (0.0, 90.0)
    assert trend_plunge(np.array([-1.0, 0, 0]))[0] == pytest.approx(90)  # horizontal: end between 0 and 180


def test_pole_and_plane():
    assert pole_of_plane(120, 30) == (300, 60)
    assert plane_of_pole(300, 60) == (120, 30)
    assert pole_of_plane(10, 90) == (190, 0)


def test_projection_radii():
    for net in ("schmidt", "wulff"):
        assert project(line_vector(0, 90), net) == pytest.approx((0, 0))
        assert math.hypot(*project(line_vector(77, 0), net)) == pytest.approx(1)
    assert projected_radius(30, "schmidt") == pytest.approx(math.sqrt(2) * math.sin(math.radians(30)))
    assert projected_radius(30, "wulff") == pytest.approx(math.tan(math.radians(30)))
    x, y = project(line_vector(90, 30), "schmidt")
    assert y == pytest.approx(0, abs=1e-12) and x == pytest.approx(projected_radius(30, "schmidt"))


def test_equal_area_property():
    # A cap of half-angle a around the vertical covers 1 - cos a of the hemisphere,
    # and its image is a disc of radius r: r^2 must equal that fraction.
    for a in (10, 30, 60, 89):
        r = projected_radius(90 - a, "schmidt")
        assert r * r == pytest.approx(1 - math.cos(math.radians(a)))


def test_wulff_maps_circles_to_circles():
    axis = line_vector(60, 40)
    (run,) = small_circle(axis, 20, "wulff", "lower", step=10)
    pts = np.array(run)
    # fit a circle through three points and check all the others
    (x1, y1), (x2, y2), (x3, y3) = pts[0], pts[len(pts) // 3], pts[2 * len(pts) // 3]
    A = np.array([[x2 - x1, y2 - y1], [x3 - x1, y3 - y1]]) * 2
    b = np.array([x2 ** 2 - x1 ** 2 + y2 ** 2 - y1 ** 2, x3 ** 2 - x1 ** 2 + y3 ** 2 - y1 ** 2])
    c = np.linalg.solve(A, b)
    radii = np.hypot(pts[:, 0] - c[0], pts[:, 1] - c[1])
    assert radii.max() - radii.min() < 1e-9


@pytest.mark.parametrize("net", ["schmidt", "wulff"])
@pytest.mark.parametrize("hemisphere", ["lower", "upper"])
def test_unproject_inverts_project(net, hemisphere):
    for t, p in [(10, 5), (100, 45), (250, 80), (333, 20)]:
        v = line_vector(t, p)
        X, Y = project(v, net, hemisphere)
        assert unproject(X, Y, net, hemisphere) == pytest.approx(v)


def test_upper_hemisphere_is_rotated():
    lo = project(line_vector(40, 30), "schmidt", "lower")
    up = project(line_vector(40, 30), "schmidt", "upper")
    assert up == pytest.approx((-lo[0], -lo[1]))


def test_great_circle_ends_on_strike_and_passes_the_dip():
    pts = great_circle(120, 30, "schmidt", "lower", step=1)
    assert pts[0] == pytest.approx(project(line_vector(30, 0), "schmidt"), abs=1e-9)
    assert math.hypot(*pts[-1]) == pytest.approx(1)
    assert pts[90] == pytest.approx(project(line_vector(120, 30), "schmidt"))


def test_vertical_plane_is_a_diameter():
    pts = great_circle(90, 90, "wulff", "lower", step=5)
    assert all(abs(x) < 1e-9 for x, _ in pts)


def test_cone_crossing_the_primitive_is_cut():
    runs = small_circle(line_vector(0, 5), 20, "schmidt", "lower")
    assert len(runs) == 2
    for run in runs:
        assert all(math.hypot(x, y) <= 1 + 1e-9 for x, y in run)


# -- intersections and angles ----------------------------------------------------
def test_intersection_of_symmetric_planes():
    v = intersection(90, 45, 270, 45)
    t, p = trend_plunge(v)
    assert p == pytest.approx(0, abs=1e-9) and t == pytest.approx(0, abs=1e-9)
    assert angle_between_lines(plane_normal(90, 45), plane_normal(270, 45)) == pytest.approx(90)


def test_intersection_lies_in_both_planes():
    for a, b in [((120, 30), (240, 60)), ((10, 75), (300, 20)), ((45, 89), (46, 10))]:
        v = intersection(*a, *b)
        assert np.dot(v, plane_normal(*a)) == pytest.approx(0, abs=1e-12)
        assert np.dot(v, plane_normal(*b)) == pytest.approx(0, abs=1e-12)
        assert v[2] <= 0


def test_intersection_facts():
    f = facts(planes=[{"orientation": "120/30", "label": "S0"}, {"orientation": "240/60", "label": "F1"},
                      {"orientation": "120/30", "label": "S0b"}],
              intersections=[["S0", "F1"], ["S0", "S0b"]])
    first, second = f["intersections"]
    assert first["planes"] == ["S0", "F1"] and not first["parallel"]
    v = line_vector(first["trend"], first["plunge"])
    assert abs(np.dot(v, plane_normal(120, 30))) < 0.01
    assert second["parallel"] and second["trend"] is None and second["angle_between_planes"] == 0


def test_all_pairs():
    f = facts(planes=["120/30", "240/60", "010/75", "300/45"], intersections=True)
    assert [i["name"] for i in f["intersections"]] == ["I1", "I2", "I3", "I4", "I5", "I6"]
    assert f["intersections"][0]["planes"] == ["P1", "P2"]


def test_plane_facts():
    (p,) = facts(planes=["N30E/40SE"])["planes"]
    assert p == {"label": "P1", "dip_direction": 120.0, "dip": 40.0, "strike_rhr": 30.0, "pole_trend": 300.0,
                 "pole_plunge": 50.0}


# -- statistics ---------------------------------------------------------------------
def test_identical_measurements():
    st = dataset_stats([{"dip_direction": 120, "dip": 30}] * 5, "planes")
    assert trend_plunge(st.mean) == pytest.approx((300, 60))
    assert st.alpha95 == 0 and math.isinf(st.kappa)
    f = facts(datasets=[{"values": ["120/30"] * 5, "mean": True}])
    d = f["datasets"][0]
    assert d["mean_plane"] == {"dip_direction": 120.0, "dip": 30.0}
    assert d["fisher_kappa"] is None and d["alpha95"] == 0


def test_fisher_statistics():
    values = [{"trend": t, "plunge": p} for t, p in [(40, 30), (35, 25), (48, 35), (30, 28), (44, 22)]]
    st = dataset_stats(values, "lines")
    vecs = np.array([line_vector(v["trend"], v["plunge"]) for v in values])
    R = np.linalg.norm(vecs.sum(axis=0))
    assert st.resultant == pytest.approx(R)
    assert st.kappa == pytest.approx(4 / (5 - R))
    expected = math.degrees(math.acos(1 - (5 - R) / R * (20 ** 0.25 - 1)))
    assert st.alpha95 == pytest.approx(expected)
    assert np.allclose(st.mean, vecs.sum(axis=0) / R)


def test_axial_data_across_the_primitive():
    # nearly horizontal lines on both sides of north are one cluster
    st = dataset_stats([{"trend": 2, "plunge": 3}, {"trend": 178, "plunge": 4}, {"trend": 359, "plunge": 2}], "lines")
    t, p = trend_plunge(st.mean)
    assert min(t, 180 - t, abs(t - 180)) < 5 or t > 355
    assert st.resultant > 2.9


def test_girdle_axis_of_a_cylindrical_fold():
    axis = (30.0, 15.0)
    a = line_vector(*axis)
    # poles of planes that all contain the axis lie on the great circle normal to it
    helper = np.cross(a, [0, 0, 1.0])
    helper /= np.linalg.norm(helper)
    other = np.cross(a, helper)
    values = []
    for ang in range(-70, 75, 10):
        n = math.cos(math.radians(ang)) * other + math.sin(math.radians(ang)) * helper
        t, p = trend_plunge(n)
        dd, dip = plane_of_pole(t, p)
        values.append({"dip_direction": dd, "dip": dip})
    st = dataset_stats(values, "planes")
    gt, gp = trend_plunge(st.eigenvectors[2])
    assert angle_between_lines(line_vector(gt, gp), a) < 1e-6
    assert st.eigenvalues[2] == pytest.approx(0, abs=1e-12)
    f = facts(datasets=[{"values": [f"{v['dip_direction']:.6f}/{v['dip']:.6f}" for v in values], "girdle": True}])
    g = f["datasets"][0]["girdle_axis"]
    assert (g["trend"], g["plunge"]) == pytest.approx(axis, abs=0.05)


def test_woodcock_shape():
    cluster = dataset_stats([{"trend": t, "plunge": p} for t, p in [(40, 30), (36, 30), (44, 30), (40, 27),
                                                                   (40, 33)]], "lines")
    assert cluster.shape > 1
    girdle = dataset_stats([{"trend": t, "plunge": 0} for t in range(0, 180, 15)], "lines")
    assert girdle.shape < 1


# -- density contours ----------------------------------------------------------------
def fibonacci(n):
    out = []
    for i in range(n):
        z = -(i + 0.5) / n
        r = math.sqrt(1 - z * z)
        a = i * math.pi * (3 - math.sqrt(5))
        out.append([r * math.cos(a), r * math.sin(a), z])
    return np.array(out)


@pytest.mark.parametrize("net", ["schmidt", "wulff"])
def test_uniform_data_have_density_one(net):
    X, Y, D = density_grid(fibonacci(400), net, "lower", cells=40)
    inside = np.hypot(X, Y) <= 0.95
    assert D[inside].mean() == pytest.approx(1, abs=0.03)
    assert D[inside].max() < 1.3


def test_density_maximum_on_the_cluster():
    f = facts(datasets=[{"values": ["120/30", "122/31", "118/29", "121/33", "119/28", "300/80"], "contours": True}])
    c = f["datasets"][0]["contours"]
    assert angle_between_lines(line_vector(c["max_at"]["trend"], c["max_at"]["plunge"]),
                               line_vector(300, 60)) < 5
    assert c["levels"] == sorted(c["levels"]) and c["levels"][-1] < c["max_density"]
    assert c["k"] == pytest.approx(kamb_k(6), abs=0.01)


def test_auto_levels():
    assert auto_levels(9.5) == [2, 4, 6, 8]
    assert auto_levels(3.5) == [1, 2, 3]
    assert auto_levels(15) == [3, 6, 9, 12]
    assert auto_levels(1.3) == [0.5, 1.0]
    assert all(len(auto_levels(m)) <= 6 for m in (1.1, 2.2, 7.9, 13, 47, 99, 640))


def test_marching_squares_closes_a_circle():
    xs = np.linspace(-1, 1, 41)
    X, Y = np.meshgrid(xs, xs)
    D = 1 - np.hypot(X, Y)
    (loop,) = marching_squares(X, Y, D, 0.5)
    assert loop[0] == pytest.approx(loop[-1])
    radii = [math.hypot(x, y) for x, y in loop]
    assert min(radii) == pytest.approx(0.5, abs=0.01) and max(radii) == pytest.approx(0.5, abs=0.01)


# -- drawing --------------------------------------------------------------------------
def test_drawing_has_the_elements():
    fig = rc.draw("stereonet", {"planes": [{"orientation": "120/30", "label": "S0", "draw": "both"}],
                                "lines": ["300/20"], "intersections": False,
                                "datasets": [{"values": ["090/40", "100/45", "085/35"], "contours": True,
                                              "mean": True, "girdle": True, "cone": True}]})
    t = fig.tikz
    assert "Schmidt net (equal-area), lower hemisphere" in t
    assert r"\clip (0,0) circle" in t and "star" in t and "dash dot" in t
    assert "S0" in t and "L1" in t and "pole 300/60" in t


def test_statement_hides_the_answers():
    data = {"planes": [{"orientation": "120/30", "label": "S0"}, {"orientation": "240/60", "label": "F1"}],
            "intersections": True, "datasets": [{"label": "Joints", "values": ["090/80", "095/85"], "mean": True}]}
    solution = rc.draw("stereonet", data)
    statement = rc.draw("stereonet", dict(data, statement=True))
    assert "164/23" in solution.tikz and "164/23" not in statement.tikz
    assert "pole 300/60" not in statement.tikz and r"\rule{1.5cm}" in statement.tikz
    assert "090/80, 095/85" in statement.tikz
    assert statement.facts["intersections"] == solution.facts["intersections"]


def test_wulff_and_options():
    t = rc.draw("stereonet", {"net": "equal_angle", "grid_step": 5, "show": {"azimuths": True, "grid": True},
                              "radius": 3}).tikz
    assert "Wulff net (equal-angle)" in t and "{330}" in t
    t = rc.draw("stereonet", {"show": {"grid": False, "ticks": False, "center": False}}).tikz
    assert "gray!35" not in t


def test_validation():
    with pytest.raises(SpecError, match="same label"):
        rc.draw("stereonet", {"planes": [{"orientation": "120/30", "label": "A"}, {"orientation": "130/30", "label": "A"}]})
    with pytest.raises(SpecError, match="no plane is labelled"):
        rc.draw("stereonet", {"planes": [{"orientation": "120/30", "label": "A"}], "intersections": [["A", "B"]]})
    with pytest.raises(SpecError, match="6 planes"):
        rc.draw("stereonet", {"planes": ["120/30"] * 7, "intersections": True})
    with pytest.raises(SpecError, match="at least 3"):
        rc.draw("stereonet", {"datasets": [{"values": ["120/30", "121/30"], "contours": True}]})
    with pytest.raises(SpecError, match="only one dataset"):
        rc.draw("stereonet", {"datasets": [{"values": ["120/30"] * 3, "contours": True},
                                           {"values": ["120/30"] * 3, "contours": True}]})
    with pytest.raises(SpecError, match="strike or a dip direction"):
        rc.draw("stereonet", {"planes": [{"strike": 30, "dip_direction": 120, "dip": 30}]})
    with pytest.raises(SpecError):
        rc.draw("stereonet", {"planes": ["120/30"], "colour": "red"})


def test_aliases():
    assert rc.draw("stereogram", {"planes": ["120/30"]}).facts["planes"][0]["pole_trend"] == 300
    assert rc.draw("schmidt_net", {"stereonet": "lambert"}).facts["net"].startswith("Schmidt")
