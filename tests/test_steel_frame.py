"""Geometry, statics, facts and validation of the ``steel_frame`` tool."""

import math

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.steel_frame.engine import build_frame, solve
from rockcompass.tools.steel_frame.schema import SteelFrameSpec

ROOF = {"span": 12, "panels": 6, "slope": 30, "panel_point_load": 10}


def facts(spec):
    return rc.draw("steel_frame", spec).facts


def forces(spec):
    return facts(spec)["member_forces_kN"]


@pytest.mark.parametrize("spec", [
    {"span": 12, "panels": 6},
    {"span": 12, "panels": 8, "truss": "howe"},
    {"span": 10, "shape": "parallel", "panels": 5},
    {"span": 10, "shape": "parallel", "truss": "howe", "panels": 6},
    {"span": 10, "shape": "parallel", "truss": "warren", "panels": 5},
])
def test_generated_trusses_are_statically_determinate(spec):
    d = facts(spec)["determinacy"]
    assert d["m_plus_r_equals_2j"] and d["verdict"] == "statically determinate"
    assert d["members_m"] + 3 == 2 * d["joints_j"]


def test_numbering_left_to_right_bottom_first():
    frame = build_frame(SteelFrameSpec(**ROOF))
    xs = [p[0] for p in frame.nodes]
    assert xs == sorted(xs)
    assert frame.nodes[1] == (2.0, 0.0) and frame.nodes[2][0] == 2.0 and frame.nodes[2][1] > 0
    assert [m.family for m in frame.members][:6] == ["bottom_chord"] * 6


def test_pitched_truss_hand_solution():
    """Joint 1: Ry - P/2 = 30 - 5 = 25 kN carried by the top chord at 30 degrees."""
    f = facts(ROOF)
    assert f["reactions_kN"]["joint 1 (pin)"] == {"Rx": 0.0, "Ry": 30.0}
    assert f["reactions_kN"]["joint 12 (roller)"] == {"Ry": 30.0}
    assert f["member_forces_kN"]["b7 (1-3)"] == pytest.approx(-50.0)        # 25 / sin 30
    assert f["member_forces_kN"]["b1 (1-2)"] == pytest.approx(50 * math.cos(math.radians(30)), abs=1e-3)
    assert f["slope_deg"] == 30.0 and f["rise_m"] == pytest.approx(6 * math.tan(math.radians(30)), abs=1e-3)


def test_symmetric_loads_give_symmetric_forces():
    frame = build_frame(SteelFrameSpec(**ROOF))
    st = solve(SteelFrameSpec(**ROOF), frame)
    L = 12.0
    by_mirror = {}
    for k, m in enumerate(frame.members):
        (xa, ya), (xb, yb) = frame.nodes[m.a], frame.nodes[m.b]
        key = tuple(sorted([(round(L - xa, 6), round(ya, 6)), (round(L - xb, 6), round(yb, 6))]))
        by_mirror[key] = st.forces[k]
    for k, m in enumerate(frame.members):
        key = tuple(sorted([tuple(round(v, 6) for v in frame.nodes[m.a]), tuple(round(v, 6) for v in frame.nodes[m.b])]))
        assert st.forces[k] == pytest.approx(by_mirror[key], abs=1e-6)


def test_pratt_and_howe_web_signs():
    pratt = SteelFrameSpec(**ROOF)
    howe = SteelFrameSpec(**{**ROOF, "truss": "howe"})
    for spec, diag_sign in ((pratt, 1), (howe, -1)):
        frame = build_frame(spec)
        st = solve(spec, frame)
        diag = [v for m, v in zip(frame.members, st.forces) if m.family == "diagonals"]
        vert = [v for m, v in zip(frame.members, st.forces) if m.family == "verticals" and abs(v) > 1e-9]
        assert all(v * diag_sign > 0 for v in diag)
        assert all(v * diag_sign < 0 for v in vert)
    girder = SteelFrameSpec(span=12, shape="parallel", panels=6, panel_point_load=10)
    frame = build_frame(girder)
    st = solve(girder, frame)
    assert all(v > 0 for m, v in zip(frame.members, st.forces) if m.family == "diagonals")
    top = [v for m, v in zip(frame.members, st.forces) if m.family == "top_chord"]
    assert all(v < 0 for v in top) and min(top) == pytest.approx(-90 / 1.2)   # mid-span moment 90 kN m


def test_parallel_girder_midspan_chord_force_equals_moment_over_depth():
    spec = {"span": 12, "shape": "parallel", "panels": 6, "depth": 1.5, "panel_point_load": 10}
    f = facts(spec)
    # total 60 kN, R = 30. Top chord next to mid-span: M(6 m) / d = (30*6 - 5*6 - 10*4 - 10*2) / d.
    # Bottom chord of the central panels (Pratt): M(4 m) / d = (30*4 - 5*4 - 10*2) / d.
    assert f["max_compression_kN"]["force"] == pytest.approx(-90 / 1.5)
    assert f["max_tension_kN"]["force"] == pytest.approx(80 / 1.5, abs=1e-3)
    assert set(f["zero_force_members"]) >= {"b1 (1-3)", "b6 (11-13)"}


def test_inclined_load_gives_a_horizontal_reaction():
    f = facts({"span": 10, "shape": "parallel", "truss": "warren", "panels": 5,
               "loads": [{"node": 4, "fy": -20}, {"node": 6, "fx": 5, "fy": -10}]})
    r = f["reactions_kN"]
    assert r["joint 1 (pin)"]["Rx"] == pytest.approx(-5.0)
    assert r["joint 1 (pin)"]["Ry"] + r["joint 11 (roller)"]["Ry"] == pytest.approx(30.0)
    assert f["total_load_kN"] == {"Fx": 5.0, "Fy": -30.0}


def test_masses_from_the_catalogue():
    f = facts({"structure": "portal_frame", "span": 20, "truss": "none", "slope": 8, "column_height": 7,
               "profiles": {"columns": "HEA 300", "rafters": "IPE 360"}})
    cols, raf = f["members"]["columns"], f["members"]["rafters"]
    assert cols["count"] == 2 and cols["total_length_m"] == 14.0
    assert raf["total_length_m"] == pytest.approx(20 / math.cos(math.radians(8)), abs=1e-3)
    assert cols["mass_kg"] == pytest.approx(14 * 88.3, rel=0.03)
    assert f["total_mass_kg"] == pytest.approx(cols["mass_kg"] + raf["mass_kg"], abs=0.2)
    assert f["ridge_height_m"] == pytest.approx(7 + 10 * math.tan(math.radians(8)), abs=1e-3)
    assert "determinacy" not in f and "member_forces_kN" not in f
    free = facts({"span": 8, "profiles": {"top_chord": "2 L 50x5 back to back"}})
    assert free["members"]["top chord"]["section"] == "2 L 50x5 back to back"
    assert "mass_kg" not in free["members"]["top chord"]


@pytest.mark.parametrize("change,message", [
    ({"panels": 5}, "even number"),
    ({"truss": "warren"}, "Warren"),
    ({"truss": "none"}, "portal frame"),
    ({"slope": 20, "rise": 2}, "not both"),
    ({"shape": "parallel", "slope": 20}, "depth"),
    ({"structure": "portal_frame"}, "only for a truss"),
    ({"panel_point_load": None, "show": {"forces": True}}, "needs loads"),
    ({"loads": [{"node": 40, "fy": -5}]}, "joints 1 to 12"),
    ({"profiles": {"columns": "HEA 200"}}, "no columns"),
    ({"profiles": {"top_chord": "IPE {200}"}}, "24 characters"),
    ({"title": "a & b"}, "title"),
])
def test_errors(change, message):
    with pytest.raises(SpecError, match=message):
        rc.draw("steel_frame", {**ROOF, **change})


def test_portal_frame_errors():
    with pytest.raises(SpecError, match="rafters"):
        rc.draw("steel_frame", {"structure": "portal_frame", "span": 10, "profiles": {"rafters": "IPE 300"}})
    with pytest.raises(SpecError, match="columns' and 'rafters"):
        rc.draw("steel_frame", {"structure": "portal_frame", "span": 10, "truss": "none",
                                "profiles": {"top_chord": "IPE 300"}})


def test_drawing_contents_and_options():
    t = rc.draw("steel_frame", {**ROOF, "show": {"node_numbers": True, "forces": True}}).tikz
    assert "Roof truss" in t and "Scale 1/100" in t and "slope 30" in t and "$-$50" in t
    assert "Member forces in kN" in t and r"30\,kN" in t
    plain = rc.draw("steel_frame", {**ROOF, "show": {"dimensions": False, "loads": False, "reactions": "none"}}).tikz
    assert "12.00" not in plain and r"\,kN" not in plain
    comma = rc.draw("steel_frame", {**ROOF, "decimal_sign": ",", "show": {"forces": True}}).tikz
    assert "12,00" in comma and "43,3" in comma
    labels = rc.draw("steel_frame", {"span": 10, "shape": "parallel", "truss": "warren", "panels": 5,
                                     "show": {"member_labels": True}}).tikz
    assert "Lattice girder" in labels and "{b19}" in labels
    portal = rc.draw("steel_frame", {"structure": "portal_frame", "span": 15, "column_height": 6,
                                     "base": "fixed", "profiles": {"columns": "HEA 240"}}).tikz
    assert "Portal frame, cross-section" in portal and "HEA 240" in portal and "6.00" in portal


def test_aliases():
    f = rc.draw("roof_truss", {"structure": "roof truss", "span": 9, "shape": "triangular", "panels": 4}).facts
    assert f["structure"] == "truss"
    g = rc.draw("portal_frame", {"structure": "portal", "span": 9, "truss": "solid web"}).facts
    assert g["structure"] == "portal_frame" and "rafters" in g["members"]


def test_reactions_values_unknown_or_hidden():
    solved = rc.draw("steel_frame", ROOF).tikz
    assert r"\,kN" in solved and "$V_A$" not in solved
    statement = rc.draw("steel_frame", {**ROOF, "show": {"reactions": "unknown"}}).tikz
    assert "$V_A$" in statement and "$H_A$" in statement and "$V_B$" in statement and "$H_B$" not in statement
    hidden = rc.draw("steel_frame", {**ROOF, "show": {"reactions": "none"}})
    assert "$V_A$" not in hidden.tikz and hidden.facts["reactions_kN"]
    only_frame = rc.draw("steel_frame", {**ROOF, "show": {"loads": False, "reactions": "none"}}).tikz
    assert r"\,kN" not in only_frame
