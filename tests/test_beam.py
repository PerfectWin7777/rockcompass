"""Reactions, diagrams, deflections and validation of the ``beam`` tool."""

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.beam.engine import check_equilibrium, solve
from rockcompass.tools.beam.schema import BeamSpec


def beam(length, supports, **loads):
    sup = [{"name": n, "x": x, "type": t} for n, x, t in supports]
    return {"length": length, "supports": sup, **loads}


def facts(spec):
    return rc.draw("beam", spec).facts


def udl(x1, x2, q1, q2=None):
    d = {"x_start": x1, "x_end": x2, "q_start": q1}
    if q2 is not None:
        d["q_end"] = q2
    return d


SIMPLE = [("A", 0, "pin"), ("B", 6, "roller")]


def test_simply_supported_uniform_load():
    f = facts({**beam(6, SIMPLE, distributed_loads=[udl(0, 6, 10)]), "EI": 1000})
    assert f["reactions"]["A"]["vertical"] == pytest.approx(30)
    assert f["reactions"]["B"]["vertical"] == pytest.approx(30)
    assert f["max_moment"] == {"value": pytest.approx(45), "x": pytest.approx(3)}
    assert f["zero_shear_at"] == [pytest.approx(3)]
    assert f["max_deflection"]["EI_times_deflection"] == pytest.approx(-5 * 10 * 6 ** 4 / 384, rel=1e-6)
    assert f["max_deflection"]["value"] == pytest.approx(-5 * 10 * 6 ** 4 / 384 / 1000, rel=1e-6)
    assert f["max_deflection"]["value_mm"] == pytest.approx(-5 * 10 * 6 ** 4 / 384, rel=1e-6)
    assert f["degree_of_indeterminacy"] == 0 and f["statically_indeterminate"] is False


def test_point_load_and_uniform_load():
    f = facts(beam(6, SIMPLE, point_loads=[{"x": 2, "value": 20}], distributed_loads=[udl(0, 6, 10)]))
    assert f["reactions"]["A"]["vertical"] == pytest.approx(130 / 3, abs=1e-4)
    assert f["reactions"]["B"]["vertical"] == pytest.approx(110 / 3, abs=1e-4)
    assert f["total_load"] == pytest.approx(80)
    key = {p["x"]: p for p in f["shear_at_key_points"]}
    assert key[2.0]["left"] - key[2.0]["right"] == pytest.approx(20)
    assert f["max_moment"]["x"] == pytest.approx(7 / 3, abs=1e-4)
    assert f["max_moment"]["value"] == pytest.approx(130 / 3 * 7 / 3 - 20 * 1 / 3 - 10 * (7 / 3) ** 2 / 2, abs=1e-3)


def test_cantilever_triangular_and_point_load():
    f = facts(beam(3, [("A", 0, "fixed")], point_loads=[{"x": 3, "value": 10}],
                   distributed_loads=[udl(0, 3, 0, 6)]))
    a = f["reactions"]["A"]
    assert a["vertical"] == pytest.approx(19)
    assert a["moment"] == pytest.approx(10 * 3 + 9 * 2)       # counterclockwise
    assert f["max_moment"]["value"] == pytest.approx(-48)
    assert f["max_hogging_moment"]["x"] == pytest.approx(0)


def test_cantilever_fixed_on_the_right():
    f = facts(beam(4, [("B", 4, "fixed")], point_loads=[{"x": 0, "value": 5}]))
    assert f["reactions"]["B"]["vertical"] == pytest.approx(5)
    assert f["reactions"]["B"]["moment"] == pytest.approx(-20)
    assert f["max_moment"]["value"] == pytest.approx(-20)


def test_propped_cantilever():
    q, L = 10, 6
    f = facts(beam(L, [("A", 0, "fixed"), ("B", L, "roller")], distributed_loads=[udl(0, L, q)]))
    assert f["reactions"]["B"]["vertical"] == pytest.approx(3 * q * L / 8)
    assert f["reactions"]["A"]["vertical"] == pytest.approx(5 * q * L / 8)
    assert f["reactions"]["A"]["moment"] == pytest.approx(q * L * L / 8)
    assert f["max_sagging_moment"]["value"] == pytest.approx(9 * q * L * L / 128, abs=1e-4)
    assert f["max_sagging_moment"]["x"] == pytest.approx(5 * L / 8, abs=1e-4)
    assert f["degree_of_indeterminacy"] == 1


def test_fixed_both_ends_point_load():
    P, a, b = 25, 2, 3
    L = a + b
    f = facts(beam(L, [("A", 0, "fixed"), ("B", L, "fixed")], point_loads=[{"x": a, "value": P}]))
    assert f["reactions"]["A"]["moment"] == pytest.approx(P * a * b * b / L ** 2)
    assert f["reactions"]["B"]["moment"] == pytest.approx(-P * a * a * b / L ** 2)
    assert f["reactions"]["A"]["vertical"] == pytest.approx(P * b * b * (3 * a + b) / L ** 3)
    assert f["max_sagging_moment"]["value"] == pytest.approx(2 * P * a * a * b * b / L ** 3)
    assert f["degree_of_indeterminacy"] == 2


def test_two_equal_spans():
    q, L = 10, 4
    f = facts(beam(2 * L, [("A", 0, "pin"), ("B", L, "roller"), ("C", 2 * L, "roller")],
                   distributed_loads=[udl(0, 2 * L, q)]))
    assert f["reactions"]["B"]["vertical"] == pytest.approx(5 * q * L / 4)
    assert f["reactions"]["A"]["vertical"] == pytest.approx(3 * q * L / 8)
    assert f["max_hogging_moment"] == {"value": pytest.approx(-q * L * L / 8), "x": pytest.approx(L)}


def test_couple_jump_and_equilibrium():
    spec = BeamSpec.model_validate(beam(8, [("A", 1, "pin"), ("B", 6, "roller")],
                                        couples=[{"x": 3.5, "value": 15}], point_loads=[{"x": 8, "value": 12}]))
    res = solve(spec)
    assert check_equilibrium(res)
    assert res.moment(3.5, "-") - res.moment(3.5, "+") == pytest.approx(15)
    assert res.shear(0.5) == pytest.approx(0)
    assert res.moment(8, "-") == pytest.approx(0, abs=1e-9)


def test_trapezoidal_load_resultant():
    f = facts(beam(5, [("A", 0, "pin"), ("B", 5, "roller")], distributed_loads=[udl(1, 4, 2, 8)]))
    total = (2 + 8) / 2 * 3
    centroid = 1 + 3 * (2 + 2 * 8) / (3 * (2 + 8))
    assert f["total_load"] == pytest.approx(total)
    assert f["reactions"]["B"]["vertical"] == pytest.approx(total * centroid / 5, abs=1e-4)


def test_right_shear_convention_flips_sign():
    left = facts(beam(6, SIMPLE, point_loads=[{"x": 2, "value": 20}]))
    right = facts({**beam(6, SIMPLE, point_loads=[{"x": 2, "value": 20}]), "shear_convention": "right"})
    assert right["shear_at_key_points"][0]["right"] == pytest.approx(-left["shear_at_key_points"][0]["right"])


def test_drawing_modes_and_options():
    base = beam(6, SIMPLE, point_loads=[{"name": "F", "x": 2, "value": 20}])
    statement = rc.draw("beam", {**base, "show": {"reactions": "unknown", "shear": "none", "moment": "none"}})
    assert r"\vec{R}_{A}" in statement.tikz and "M(x)" not in statement.tikz
    blank = rc.draw("beam", {**base, "show": {"moment": "blank"}})
    assert "M(x)" in blank.tikz and "M_{\\max}" not in blank.tikz
    comma = rc.draw("beam", {**base, "decimal_sign": ",", "shear_symbol": "T",
                             "point_loads": [{"x": 2.5, "value": 20}]})
    assert "T(x)" in comma.tikz and "{,}" in comma.tikz
    hidden = rc.draw("beam", {**base, "show": {"load_values": False}})
    assert "$F = 20$" not in hidden.tikz and "$F$" in hidden.tikz
    deflection = rc.draw("beam", {**base, "EI": 5000, "show": {"deflection": "drawn"}})
    assert "v_{\\max}" in deflection.tikz


@pytest.mark.parametrize("bad, message", [
    (beam(6, [("A", 0, "pin")], point_loads=[{"x": 1, "value": 1}]), "unstable beam"),
    (beam(6, SIMPLE), "no load"),
    (beam(6, [("A", 0, "pin"), ("B", 7, "roller")], point_loads=[{"x": 1, "value": 1}]), "outside the beam"),
    (beam(6, [("A", 3, "fixed")], point_loads=[{"x": 1, "value": 1}]), "must be at an end"),
    (beam(6, [("A", 0, "pin"), ("A", 6, "roller")], point_loads=[{"x": 1, "value": 1}]), "same name"),
    (beam(6, [("A", 2, "pin"), ("B", 2, "roller")], point_loads=[{"x": 1, "value": 1}]), "same place"),
    (beam(6, SIMPLE, distributed_loads=[udl(0, 6, 2, -2)]), "changes direction"),
    (beam(6, SIMPLE, distributed_loads=[udl(4, 2, 2)]), "x_end must be greater"),
    (beam(6, SIMPLE, point_loads=[{"x": 1, "value": 0}]), "zero"),
    ({**beam(6, SIMPLE, point_loads=[{"x": 1, "value": 1}]), "title": "a $b$"}, "cannot contain"),
])
def test_invalid_specifications(bad, message):
    with pytest.raises(SpecError, match=message):
        rc.draw("beam", bad)


def test_support_aliases():
    spec = rc.get_tool("beam").validate(beam(6, [("A", 0, "hinge"), ("B", 6, "simple")],
                                             point_loads=[{"x": 1, "value": 1}]))
    assert [s.type for s in spec.supports] == ["pin", "roller"]
