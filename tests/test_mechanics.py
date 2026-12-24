"""Geometry, statics, physics and validation of the ``mechanics`` tool."""

import copy
import json
import math
from pathlib import Path

import numpy as np
import pytest

import rockcompass as rc
from rockcompass.tools.mechanics.geometry import tangent, v
from rockcompass.tools.mechanics.schema import MechanicsSpec

EXAMPLES = Path(rc.__file__).parent / "tools" / "mechanics" / "examples"


def scene(steps, **config):
    return MechanicsSpec.model_validate({"config": config, "steps": steps})._scene


def facts(steps, **config):
    return rc.draw("mechanics", {"config": config, "steps": steps}).facts


def example(name):
    return json.loads((EXAMPLES / f"{name}.json").read_text())


def angle_between(d1, d2):
    c = float(np.dot(d1, d2) / (np.linalg.norm(d1) * np.linalg.norm(d2)))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


INCLINE_PULLEY = [
    {"type": "incline", "id": "plane", "foot": [0, 0], "angle": 30, "length": 6},
    {"type": "block", "id": "A", "on": "plane", "position": 2.8, "mass": 2},
    {"type": "pulley", "id": "P", "top_of": "plane"},
    {"type": "ball", "id": "B", "hang_from": "P", "side": "right", "drop": 2.2, "mass": 1.5},
    {"type": "rope", "id": "r", "path": ["A", "P", "B"]},
]


# ----------------------------------------------------------------- geometry
def test_tangent_between_two_equal_circles():
    # two circles of radius 1 side by side, the rope passing above both (they are on its right)
    a, b = tangent(v(0, 0), -1, v(4, 0), -1)
    assert a == pytest.approx([0, 1])
    assert b == pytest.approx([4, 1])


def test_tangent_from_a_point_is_perpendicular_to_the_radius():
    c = v(5, 0)
    a, b = tangent(v(0, 0), 0, c, 2)
    assert a == pytest.approx([0, 0])
    assert np.linalg.norm(b - c) == pytest.approx(2)
    assert float(np.dot(b - a, b - c)) == pytest.approx(0, abs=1e-9)


def test_block_sits_on_its_incline():
    sc = scene(INCLINE_PULLEY)
    block = sc.objects["A"]
    assert angle_between(block.u, v(math.cos(math.radians(30)), math.sin(math.radians(30)))) == pytest.approx(0, abs=1e-9)
    # the middle of its base is 2.8 up the slope from the foot
    base = block.center - block.n * block.h / 2
    assert base == pytest.approx(2.8 * block.u)


def test_rope_runs_parallel_to_the_slope_and_hangs_vertically():
    sc = scene(INCLINE_PULLEY)
    lines = [p for p in sc.objects["r"].pieces if p[0] == "line"]
    first, last = lines[0], lines[-1]
    slope = v(math.cos(math.radians(30)), math.sin(math.radians(30)))
    assert angle_between(first[2] - first[1], slope) == pytest.approx(0, abs=0.5)
    assert angle_between(last[2] - last[1], v(0, -1)) == pytest.approx(0, abs=0.5)
    f = facts(INCLINE_PULLEY)
    assert f["ropes"]["r"]["pulleys"]["P"]["wrap_deg"] == pytest.approx(120, abs=0.5)


def test_atwood_rope_wraps_half_the_pulley():
    f = rc.draw("mechanics", example("atwood_machine")).facts
    assert f["ropes"]["r"]["pulleys"]["P"]["wrap_deg"] == pytest.approx(180)


# ----------------------------------------------------------------- vectors
def test_vector_directions():
    steps = INCLINE_PULLEY + [
        {"type": "vector", "id": "N", "on": "A", "at": "contact", "direction": "normal"},
        {"type": "vector", "id": "U", "on": "A", "direction": "up_slope"},
        {"type": "vector", "id": "D", "on": "A", "direction": "down_slope"},
        {"type": "vector", "id": "T", "on": "A", "at": "rope", "direction": "toward", "toward": "r"},
        {"type": "vector", "id": "T2", "on": "B", "at": "rope", "direction": "toward", "toward": "r"},
    ]
    vec = facts(steps)["vectors"]
    assert vec["N"]["direction_deg"] == pytest.approx(120)
    assert vec["U"]["direction_deg"] == pytest.approx(30)
    assert vec["D"]["direction_deg"] == pytest.approx(-150)
    assert vec["T"]["direction_deg"] == pytest.approx(30, abs=0.5)
    assert vec["T2"]["direction_deg"] == pytest.approx(90, abs=0.5)


def test_force_components_along_the_slope():
    steps = INCLINE_PULLEY + [{"type": "vector", "id": "W", "on": "A", "direction": "down", "value": 20}]
    w = facts(steps)["vectors"]["W"]
    assert (w["x"], w["y"]) == pytest.approx((0, -20))
    assert w["along_slope"] == pytest.approx(-10)
    assert w["normal"] == pytest.approx(-20 * math.cos(math.radians(30)))


def test_resultant_and_acceleration():
    steps = INCLINE_PULLEY + [
        {"type": "vector", "id": "W", "on": "A", "direction": "down", "value": 19.62},
        {"type": "vector", "id": "N", "on": "A", "direction": "normal", "value": 19.62 * math.cos(math.radians(30))},
    ]
    body = facts(steps, g=9.81)["bodies"]["A"]
    assert body["weight"] == pytest.approx(19.62)
    assert body["resultant_along_slope"] == pytest.approx(-9.81)
    assert body["resultant_normal"] == pytest.approx(0, abs=1e-6)
    assert body["acceleration"] == pytest.approx(9.81 / 2)
    assert body["balanced"] is False


def test_balanced_forces():
    steps = [
        {"type": "block", "id": "C", "at": [0, 0]},
        {"type": "vector", "id": "W", "on": "C", "direction": "down", "value": 6},
        {"type": "vector", "id": "A", "on": "C", "direction": "up", "value": 6},
    ]
    assert facts(steps)["bodies"]["C"]["balanced"] is True


def test_components_on_tilted_axes():
    f = rc.draw("mechanics", example("free_body_incline")).facts
    w = f["vectors"]["W"]
    assert f["components"]["W"]["first"] == pytest.approx(w["along_slope"])
    assert f["components"]["W"]["second"] == pytest.approx(w["normal"])


# ----------------------------------------------------------------- statics
def test_simply_supported_beam_reactions():
    f = rc.draw("mechanics", example("simply_supported_beam")).facts["beams"]["AB"]
    assert f["status"] == "solved"
    ra, rb = f["reactions"]["sA"], f["reactions"]["sB"]
    # 10 kN at 2 m and 2 kN/m over 4 m to 8 m (8 kN at 6 m)
    assert ra["y"] == pytest.approx(9.5)
    assert rb["y"] == pytest.approx(8.5)
    assert ra["y"] + rb["y"] + f["total_load_y"] == pytest.approx(0)
    assert 8 * rb["y"] - 10 * 2 - 8 * 6 == pytest.approx(0)


def test_cantilever_reaction_and_moment():
    f = rc.draw("mechanics", example("cantilever")).facts["beams"]["AB"]
    r = f["reactions"]["fix"]
    assert (r["x"], r["y"]) == pytest.approx((0, 6))
    assert r["moment"] == pytest.approx(18)


def test_point_load_presses_on_the_beam():
    sc = MechanicsSpec.model_validate(example("cantilever"))._scene
    force = sc.objects["F"]
    assert force.pushes
    assert force.point == pytest.approx([5, 0])
    assert force.tip[1] == pytest.approx(0.15)   # the top face of a 0.3 thick beam


def test_indeterminate_beam():
    steps = [
        {"type": "point", "id": "A", "at": [0, 0]},
        {"type": "point", "id": "B", "at": [4, 0]},
        {"type": "beam", "id": "AB", "between": ["A", "B"]},
        {"type": "support", "id": "s1", "at": "A", "kind": "fixed"},
        {"type": "support", "id": "s2", "at": "B", "kind": "pin"},
        {"type": "vector", "id": "F", "on": "AB", "fraction": 0.5, "direction": "down", "value": 10},
    ]
    assert facts(steps)["beams"]["AB"]["status"] == "statically indeterminate"


def test_beam_on_two_rollers_under_a_slanted_load_is_not_in_equilibrium():
    steps = [
        {"type": "point", "id": "A", "at": [0, 0]},
        {"type": "point", "id": "B", "at": [4, 0]},
        {"type": "beam", "id": "AB", "between": ["A", "B"]},
        {"type": "support", "id": "s1", "at": "A", "kind": "roller"},
        {"type": "support", "id": "s2", "at": "B", "kind": "roller"},
        {"type": "vector", "id": "F", "on": "AB", "fraction": 0.5, "direction": -45, "value": 10},
    ]
    assert facts(steps)["beams"]["AB"]["status"] == "not in equilibrium"


# ----------------------------------------------------------------- scenes
def test_projectile_formulas():
    v0, a, h, g = 15.0, 50.0, 2.0, 9.81
    p = facts([{"type": "projectile", "id": "s", "speed": v0, "angle": a, "height": h}], g=g)["projectiles"]["s"]
    vx, vy = v0 * math.cos(math.radians(a)), v0 * math.sin(math.radians(a))
    t = (vy + math.sqrt(vy ** 2 + 2 * g * h)) / g
    assert p["time_of_flight"] == pytest.approx(t)
    assert p["range"] == pytest.approx(vx * t)
    assert p["max_height"] == pytest.approx(h + vy ** 2 / (2 * g))
    assert p["time_to_apex"] == pytest.approx(vy / g)
    assert p["impact_speed"] == pytest.approx(math.sqrt(v0 ** 2 + 2 * g * h))


def test_projectile_on_flat_ground_lands_at_the_classic_range():
    p = facts([{"type": "projectile", "id": "s", "speed": 20, "angle": 45}], g=10)["projectiles"]["s"]
    assert p["range"] == pytest.approx(40)


def test_orbit_speed_and_period():
    o = facts([{"type": "orbit", "id": "o", "central_mass": 5.97e24, "orbit_radius_value": 6.771e6}])["orbits"]["o"]
    speed = math.sqrt(6.674e-11 * 5.97e24 / 6.771e6)
    assert o["speed"] == pytest.approx(speed, rel=1e-6)
    assert o["period"] == pytest.approx(2 * math.pi * 6.771e6 / speed, rel=1e-6)


def test_spring_facts():
    f = rc.draw("mechanics", example("spring_oscillator")).facts["springs"]["k"]
    assert f["extension"] == pytest.approx(0.07)
    assert f["force"] == pytest.approx(2.8)
    assert f["state"] == "stretched"


def test_floating_block_submerged_fraction():
    body = rc.draw("mechanics", example("floating_block")).facts["bodies"]["C"]
    assert 0 < body["submerged_fraction"] < 1


def test_incline_facts():
    f = facts([{"type": "incline", "id": "p", "angle": 30, "length": 6}])["inclines"]["p"]
    assert f["height"] == pytest.approx(3)
    assert f["base"] == pytest.approx(6 * math.cos(math.radians(30)))


def test_axes_can_draw_one_axis_only():
    steps = [{"type": "axes", "id": "ax", "origin": [0, 0], "labels": ["x", "y"], "draw": "x"}]
    tikz = rc.draw("mechanics", {"steps": steps}).tikz
    assert "{$x$}" in tikz and "{$y$}" not in tikz


def test_labels_are_math_and_free_text_is_mixed():
    steps = [
        {"type": "block", "id": "A", "at": [0, 0], "label": "m_1"},
        {"type": "text", "text": "mass $m$ = 2 kg, 50%", "at": [0, 2]},
    ]
    tikz = rc.draw("mechanics", {"steps": steps}).tikz
    assert "$m_1$" in tikz
    assert "mass $m$ = 2 kg, 50\\%" in tikz


# ----------------------------------------------------------------- validation
@pytest.mark.parametrize("steps, message", [
    ([{"type": "rope", "id": "r", "path": ["A", "B"]}], "not defined by an earlier step"),
    ([{"type": "point", "id": "A", "at": [0, 0]}, {"type": "point", "id": "A", "at": [1, 0]}], "already defined"),
    ([{"type": "incline", "id": "p", "angle": 30, "length": 5}, {"type": "ball", "id": "b", "hang_from": "p"}],
     "'p' is an incline"),
    ([{"type": "block", "id": "A", "at": [0, 0], "on": "g"}], "not both"),
    ([{"type": "block", "id": "A"}], "one of them is needed"),
    ([{"type": "block", "id": "A", "at": [0, 0]}, {"type": "vector", "id": "U", "on": "A", "direction": "up_slope"}],
     "needs a block on an incline"),
    ([{"type": "incline", "id": "p", "angle": 30, "length": 5}, {"type": "block", "id": "A", "on": "p", "position": 9}],
     "off the slope"),
    ([{"type": "projectile", "id": "s", "speed": 10, "angle": -20}], "never leaves the ground"),
])
def test_validation_errors(steps, message):
    with pytest.raises(rc.SpecError, match=message):
        rc.draw("mechanics", {"steps": steps})


def test_all_errors_are_reported_together():
    steps = [
        {"type": "rope", "id": "r", "path": ["A", "B"]},
        {"type": "vector", "id": "F", "on": "X", "direction": "up"},
    ]
    with pytest.raises(rc.SpecError) as info:
        rc.draw("mechanics", {"steps": steps})
    assert "step 1" in str(info.value) and "step 2" in str(info.value)


def test_the_axes_leave_the_plane_on_both_slopes():
    """y goes away from the plane whichever way it rises, and the weight keeps a negative normal component."""
    for rises in ("right", "left"):
        spec = copy.deepcopy(rc.examples("mechanics")["free_body_incline"])
        spec["steps"][0]["rises"] = rises
        parts = rc.draw("mechanics", spec).facts["components"]["W"]
        assert parts["first"] < 0 and parts["second"] < 0
