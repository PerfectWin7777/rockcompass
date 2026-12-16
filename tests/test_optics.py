"""Images, rays, angles and validation of the ``optics`` tool."""

import json
import math
from pathlib import Path

import pytest

import rockcompass as rc

EXAMPLES = Path(rc.__file__).parent / "tools" / "optics" / "examples"


def lens(kind="converging", f=3.0, at=0.0, **extra):
    return {"id": extra.pop("id", "L"), "kind": kind, "focal_length": f, "at": at, **extra}


def lenses(lens_list, obj=None, source=None, **scene):
    sc = {"type": "lenses", "lenses": lens_list, **scene}
    if obj is not None:
        sc["object"] = {"at": obj[0], "height": obj[1]}
    if source is not None:
        sc["source_at_infinity"] = {"angle": source}
    return rc.draw("optics", {"scene": sc})


def thin_lens_image(p, f):
    return p * f / (p + f)


# ------------------------------------------------------------------ lenses
@pytest.mark.parametrize("p,f", [(-7, 3), (-4.5, 3), (-2.5, 4), (-6, -3), (-1, -2)])
def test_conjugation_and_magnification(p, f):
    kind = "converging" if f > 0 else "diverging"
    facts = lenses([lens(kind, abs(f))], obj=(p, 2)).facts["lenses"]["L"]
    q = thin_lens_image(p, f)
    assert facts["image"]["OA'"] == pytest.approx(q, abs=1e-5)
    assert facts["magnification"] == pytest.approx(q / p, abs=1e-5)
    assert facts["image"]["height"] == pytest.approx(2 * q / p, abs=1e-5)
    assert facts["image"]["real"] is (q > 0)
    assert 1 / q - 1 / p == pytest.approx(1 / f)


def test_signs_of_foci_and_vergence():
    conv = lenses([lens("converging", 2)], obj=(-5, 1)).facts["lenses"]["L"]
    div = lenses([lens("diverging", 2)], obj=(-5, 1)).facts["lenses"]["L"]
    assert (conv["F"], conv["F'"], conv["vergence_dioptres"]) == (-2, 2, 50)
    assert (div["F"], div["F'"], div["vergence_dioptres"]) == (2, -2, -50)


def test_virtual_image_is_dashed_with_back_extensions():
    fig = lenses([lens("converging", 4)], obj=(-2.5, 1.2))
    assert fig.facts["lenses"]["L"]["image"]["real"] is False
    assert "dashed" in fig.tikz


def test_rays_pass_through_the_image():
    fig = lenses([lens("converging", 3)], obj=(-7, 2), rays={"focus": True})
    from rockcompass.tools.optics import engine
    from rockcompass.tools.optics.schema import OpticsSpec
    spec = OpticsSpec.model_validate({"scene": {"type": "lenses", "lenses": [lens("converging", 3)],
                                                "object": {"at": -7, "height": 2}, "rays": {"focus": True}}})
    sol = engine.solve_lenses(spec.scene, spec.config)
    img = sol.stages[0].img
    assert len(sol.rays) == 3
    for ray in sol.rays:
        (x0, y0), (x1, y1) = ray.points[1], ray.points[2]
        y_at_image = y0 + (y1 - y0) * (img.x - x0) / (x1 - x0)
        assert y_at_image == pytest.approx(img.h, abs=1e-6)
    assert fig.facts["lenses"]["L"]["image"]["height"] == pytest.approx(img.h, abs=1e-5)


def test_two_lens_system_magnification():
    fig = lenses([lens("converging", 2, id="a"), lens("converging", 3, at=10, id="b")], obj=(-3, 1))
    f = fig.facts
    m1, m2 = f["lenses"]["a"]["magnification"], f["lenses"]["b"]["magnification"]
    assert f["system"]["magnification"] == pytest.approx(m1 * m2, abs=1e-5)
    q1 = thin_lens_image(-3, 2)
    assert f["lenses"]["b"]["object"]["position"] == pytest.approx(q1, abs=1e-5)


def test_object_in_focal_plane_gives_image_at_infinity():
    f = lenses([lens("converging", 3)], obj=(-3, 1)).facts["lenses"]["L"]
    assert f["image"]["at_infinity"] is True
    assert f["image"]["angle_deg"] == pytest.approx(math.degrees(math.atan(1 / 3)), abs=1e-4)


def test_afocal_telescope():
    fig = lenses([lens("converging", 8, id="o"), lens("converging", 2, at=10, id="e")], source=8)
    system = fig.facts["system"]
    assert system["afocal"] is True
    assert system["angular_magnification"] == pytest.approx(-4.0)
    assert fig.facts["lenses"]["o"]["object"]["angle_deg"] == pytest.approx(8.0)
    assert fig.facts["lenses"]["o"]["image"]["position"] == pytest.approx(8.0)


def test_source_at_infinity_image_in_focal_plane():
    f = lenses([lens("converging", 5)], source=10).facts["lenses"]["L"]
    assert f["image"]["position"] == pytest.approx(5.0)
    assert f["image"]["height"] == pytest.approx(-5 * math.tan(math.radians(10)), abs=1e-5)


def test_coinciding_foci_are_merged():
    fig = lenses([lens("converging", 8, id="o", focus_labels=["F_1", "F_1'"]),
                  lens("converging", 2, at=10, id="e", focus_labels=["F_2", "F_2'"])], source=5)
    assert "F_1' = F_2" in fig.tikz


def test_exercise_mode_draws_no_ray_and_no_image():
    fig = lenses([lens()], obj=(-7, 2), exercise_mode=True)
    assert "decorate" not in fig.tikz and "A'" not in fig.tikz
    assert fig.facts["lenses"]["L"]["image"]["OA'"] == pytest.approx(5.25)


# ------------------------------------------------------------------ mirrors
def mirror(kind, f=None, obj=(-7, 1.5), **extra):
    sc = {"type": "mirror", "kind": kind, "object": {"at": obj[0], "height": obj[1]}, **extra}
    if f is not None:
        sc["focal_length"] = f
    return rc.draw("optics", {"scene": sc})


@pytest.mark.parametrize("kind,f,p", [("concave", 2.5, -7), ("concave", 3, -2), ("convex", 3, -5)])
def test_mirror_formula(kind, f, p):
    facts = mirror(kind, f, obj=(p, 1)).facts
    sa = p
    sc = -2 * f if kind == "concave" else 2 * f
    sa_img = facts["image"]["SA'"]
    assert 1 / sa_img + 1 / sa == pytest.approx(2 / sc)
    assert facts["image"]["magnification"] == pytest.approx(-sa_img / sa, abs=1e-5)


def test_concave_real_and_convex_virtual():
    assert mirror("concave", 2.5).facts["image"]["real"] is True
    assert mirror("convex", 3).facts["image"]["real"] is False


def test_plane_mirror_symmetry():
    facts = mirror("plane", obj=(-4, 2)).facts
    assert facts["image"]["position"] == pytest.approx(4)
    assert facts["image"]["magnification"] == 1


# ------------------------------------------------------------------ refraction
def refraction(n1, n2, i, **extra):
    return rc.draw("optics", {"scene": {"type": "refraction", "first": {"index": n1}, "second": {"index": n2},
                                        "incidence": i, **extra}})


def test_snell_law():
    f = refraction(1.0, 1.33, 45).facts
    assert math.sin(math.radians(45)) == pytest.approx(1.33 * math.sin(math.radians(f["refraction_deg"])), abs=1e-6)
    assert f["total_internal_reflection"] is False


def test_total_internal_reflection():
    f = refraction(1.5, 1.0, 55).facts
    assert f["critical_angle_deg"] == pytest.approx(math.degrees(math.asin(1 / 1.5)), abs=1e-5)
    assert f["total_internal_reflection"] is True
    assert "refraction_deg" not in f
    assert refraction(1.5, 1.0, 30).facts["total_internal_reflection"] is False


# ------------------------------------------------------------------ prism
def prism(**extra):
    return rc.draw("optics", {"scene": {"type": "prism", "apex_angle": 60, "index": 1.5, "incidence": 50, **extra}})


def test_prism_relations():
    f = prism().facts
    assert f["refraction_first_face_deg"] + f["incidence_second_face_deg"] == pytest.approx(60)
    assert f["deviation_deg"] == pytest.approx(50 + f["emergence_deg"] - 60, abs=1e-5)
    assert math.sin(math.radians(50)) == pytest.approx(1.5 * math.sin(math.radians(f["refraction_first_face_deg"])))
    assert f["minimum_deviation_deg"] == pytest.approx(2 * math.degrees(math.asin(1.5 * math.sin(math.radians(30)))) - 60,
                                                       abs=1e-5)
    assert f["deviation_deg"] >= f["minimum_deviation_deg"]


def test_minimum_deviation_is_symmetric():
    f0 = prism().facts
    f = prism(incidence=f0["incidence_for_minimum_deviation_deg"]).facts
    assert f["emergence_deg"] == pytest.approx(f["incidence_deg"], abs=1e-4)
    assert f["deviation_deg"] == pytest.approx(f0["minimum_deviation_deg"], abs=1e-4)


def test_dispersion_violet_deviates_more():
    f = prism(rays=[{"index": 1.47, "color": "red"}, {"index": 1.58, "color": "violet"}]).facts
    red, violet = f["rays"]
    assert violet["deviation_deg"] > red["deviation_deg"]
    assert f["angular_dispersion_deg"] == pytest.approx(violet["deviation_deg"] - red["deviation_deg"], abs=1e-5)


def test_prism_total_internal_reflection():
    f = prism(incidence=-20).facts
    assert f.get("total_internal_reflections", 0) >= 1


# ------------------------------------------------------------------ validation
@pytest.mark.parametrize("scene,message", [
    ({"type": "lenses", "lenses": [lens()]}, "either an 'object' or a 'source_at_infinity'"),
    ({"type": "lenses", "lenses": [lens()], "object": {"at": 1, "height": 1}}, "left of the first lens"),
    ({"type": "lenses", "lenses": [lens(at=5), lens(at=0, id="M")], "object": {"at": -3, "height": 1}},
     "from left to right"),
    ({"type": "lenses", "lenses": [lens(), lens(at=5)], "object": {"at": -3, "height": 1}}, "same id"),
    ({"type": "lenses", "lenses": [lens()], "object": {"at": -3, "height": 0}}, "needs a height"),
    ({"type": "mirror", "kind": "concave", "object": {"at": -3, "height": 1}}, "needs a 'focal_length'"),
    ({"type": "mirror", "kind": "plane", "focal_length": 2, "object": {"at": -3, "height": 1}}, "no focal length"),
    ({"type": "refraction", "first": {"index": 1}, "second": {"index": 1.3}, "incidence": 95}, "incidence"),
    ({"type": "prism", "apex_angle": 130, "incidence": 40}, "apex_angle"),
])
def test_validation(scene, message):
    with pytest.raises(rc.SpecError) as err:
        rc.draw("optics", {"scene": scene})
    assert message in str(err.value)


@pytest.mark.parametrize("path", sorted(EXAMPLES.glob("*.json")), ids=lambda p: p.stem)
def test_examples_draw(path):
    fig = rc.draw("optics", json.loads(path.read_text()))
    assert fig.tikz.startswith("\\begin{tikzpicture}")
    assert fig.facts["scene"]
