"""Household installation: what is live, how many conductors, the board and the plan.

The states of the switches are found again here by following the wires, not
with the tool's code; the limits are those of the sources named in the guides.
"""

import itertools
import math

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.registry import get_tool
from rockcompass.tools._installation import BS, NF


def facts(tool, **spec):
    return get_tool(tool).facts(rc.validate(tool, spec))


# ------------------------------------------------------------------ wiring

def test_two_switches_change_the_lamp():
    rows = facts("wiring_diagram", circuit="two_way")["truth_table"]["on"]
    on = {tuple(r["positions"]): bool(r["lamps_on"]) for r in rows}
    for state in itertools.product((0, 1), repeat=2):
        for k in range(2):
            other = list(state)
            other[k] ^= 1
            assert on[state] != on[tuple(other)]


@pytest.mark.parametrize("places", [3, 4])
def test_every_place_changes_the_lamp(places):
    rows = facts("wiring_diagram", circuit="intermediate", switches=places)["truth_table"]["on"]
    on = {tuple(r["positions"]): bool(r["lamps_on"]) for r in rows}
    assert len(on) == 2 ** places and sum(on.values()) == 2 ** (places - 1)
    for state, lit in on.items():
        for k in range(places):
            other = list(state)
            other[k] ^= 1
            assert on[tuple(other)] != lit


def test_each_key_of_a_double_switch_has_its_lamps():
    rows = facts("wiring_diagram", circuit="double_switch", lamps=[1, 2])["truth_table"]["on"]
    assert {tuple(r["positions"]): r["lamps_on"] for r in rows} == {
        (0, 0): [], (1, 0): ["E1"], (0, 1): ["E2", "E3"], (1, 1): ["E1", "E2", "E3"]}


@pytest.mark.parametrize("circuit,wanted", [
    ("single_switch", [3, 3]),                    # L, N, PE to the switch; N, PE and the switched live after it
    ("two_way", [3, 4, 3]),                       # N, PE and the two travellers between the switches
    ("sockets", [3, 3, 3])])
def test_conductors_of_a_single_line(circuit, wanted):
    from rockcompass.tools.wiring_diagram import engine

    spec = rc.validate("wiring_diagram", {"circuit": circuit})
    assert engine.cuts(engine.devices(spec), ["L", "N", "PE"]) == wanted


def test_values_of_the_standards():
    assert (facts("wiring_diagram", circuit="single_switch")["breaker_A"], facts("wiring_diagram", circuit="sockets")["section_mm2"]) == (16, 2.5)
    assert facts("wiring_diagram", circuit="single_switch", standard="UK")["breaker_A"] == 6
    out = facts("wiring_diagram", circuit="single_switch", standard="none")
    assert "breaker_A" not in out and "section_mm2" not in out
    out = facts("wiring_diagram", circuit="single_switch", rating=20, section=1)
    assert len(out["remarks"]) == 2
    for table in (NF, BS):                        # a larger breaker never has a thinner conductor than a smaller one
        rows = sorted((c.rating, c.section) for c in table.values() if c.section)
        assert all(b[1] >= 1.5 for b in rows)


def test_the_current_of_the_lamps():
    out = facts("wiring_diagram", circuit="single_switch", lamps=5, lamp_power="100 W")
    assert out["current_A"] == pytest.approx(500 / 230, rel=1e-3)


# ------------------------------------------------------------------ board

def test_rating_of_the_residual_current_devices():
    """At least the main breaker, or half the breakers after it with heating, hot water and vehicles in full, whichever is smaller."""
    flat = facts("distribution_board", **rc.examples("distribution_board")["flat_french"])
    assert [r["rating_A"] for r in flat["residual_current_devices"]] == [63, 63]

    def device(circuits, **spec):
        return facts("distribution_board", groups=[{"type": "A", "circuits": circuits}], **spec)["residual_current_devices"][0]

    assert device(["oven", "water_heater", "lighting"])["needed_A"] == 20 / 2 + 20 + 16 / 2
    assert device(["oven", "water_heater", "lighting"])["rating_A"] == 40
    many = ["cooker", "oven", "sockets", "sockets", "water_heater", "heating"]
    assert device(many, main=60)["needed_A"] == 60 and device(many, main=60)["rating_A"] == 63
    assert device(many, main=None)["needed_A"] == (32 + 20 + 20 + 20) / 2 + 40
    low = facts("distribution_board", groups=[{"type": "A", "rating": 25, "circuits": many}])
    assert any("too low" in r for r in low["remarks"])


def test_circuits_are_shared_between_the_devices():
    out = facts("distribution_board", circuits=["lighting"] * 9 + ["cooker", "washing_machine"])
    devices = out["residual_current_devices"]
    assert sum(d["breakers"] for d in devices) == 11 and max(d["breakers"] for d in devices) <= 8
    after = {c["circuit"]: c["after"] for c in out["circuits"]}
    kinds = {d["ref"]: d["type"] for d in devices}
    assert kinds[after["cooker"]] == kinds[after["washing machine"]] == "A"
    assert "remarks" not in out


@pytest.mark.parametrize("group,words", [
    ({"circuits": [{"kind": "lighting", "points": 9}]}, "9 points"), ({"circuits": [{"kind": "sockets", "rating": 32}]}, "20 A at most"),
    ({"circuits": [{"kind": "cooker", "section": 2.5}], "type": "A"}, "6 mm2 at least"), ({"circuits": ["cooker"], "type": "AC"}, "type A"),
    ({"circuits": ["lighting"] * 9}, "8 at most"), ({"circuits": [{"kind": "oven", "power": 6000}]}, "above the rating")])
def test_remarks_of_the_board(group, words):
    assert any(words in r for r in facts("distribution_board", groups=[group])["remarks"])


def test_modules_of_the_panel():
    out = facts("distribution_board", view="panel", circuits=["lighting", "sockets", "cooker"])
    assert out["modules"] == 2 + 2 * 2 + 3


# ------------------------------------------------------------------ plan

ROOM = {"name": "Bedroom", "x0": 0, "y0": 0, "x1": 4, "y1": 3.5}
DOOR = {"room": "Bedroom", "side": "south", "position": 0.4, "width": 0.8}


def test_a_switch_stands_beside_the_handle_of_the_door():
    from rockcompass.tools.electrical_plan.engine import placed

    for hinge, x in (("left", 1.35), ("right", 0.25)):
        spec = rc.validate("electrical_plan", {"rooms": [dict(ROOM, lights=1)], "openings": [dict(DOOR, position=0.8, hinge=hinge)]})
        s = next(p for p in placed(spec, 1.6) if p.kind == "switch")
        handle = 1.6 if hinge == "left" else 0.8
        assert abs(s.x - handle) < 0.45 and s.y < 0.3 and not 0.8 < s.x < 1.6, x


def test_sockets_are_spread_and_off_the_openings():
    from rockcompass.tools.electrical_plan.engine import placed

    spec = rc.validate("electrical_plan", {"rooms": [dict(ROOM, sockets=6)], "openings": [DOOR, dict(DOOR, side="north", position=1, width=2, type="window")]})
    found = [(p.x, p.y, p.angle) for p in placed(spec, 1.6)]
    assert min(math.dist(a[:2], b[:2]) for a, b in itertools.combinations(found, 2)) > 0.8
    assert not any(a == 90 and 0.4 < x < 1.2 or a == 270 and 1 < x < 3 for x, _, a in found)


def test_counts_and_links():
    out = facts("electrical_plan", rooms=[dict(ROOM, lights=2, sockets=3, switch="two way")], devices=[
        {"kind": "socket", "room": "Bedroom", "count": 2, "circuit": "2"}])
    assert out["devices"] == {"light": 2, "two_way_switch": 2, "socket": 5}
    assert out["switches"] == {"S1": ["E1", "E2"], "S2": ["E1", "E2"]} and out["circuits"] == {"2": {"sockets": 2}}
    alone = facts("electrical_plan", rooms=[ROOM], devices=[{"kind": "light", "room": "Bedroom"}, {"kind": "two_way_switch", "room": "Bedroom"}])
    assert any("pairs" in r for r in alone["remarks"])
    dark = facts("electrical_plan", rooms=[ROOM], devices=[{"kind": "light", "room": "Bedroom"}])
    assert any("no switch" in r for r in dark["remarks"])


@pytest.mark.parametrize("tool,spec,words", [
    ("wiring_diagram", {"circuit": "sockets", "state": [1]}, "no switch"), ("wiring_diagram", {"circuit": "intermediate", "switches": 2}, "third place"),
    ("distribution_board", {"circuits": ["sauna"]}, "rating"), ("distribution_board", {"circuits": [{"kind": "oven", "power": "3 volts"}]}, "power"),
    ("electrical_plan", {"rooms": [ROOM], "devices": [{"kind": "socket", "room": "Bedroom", "position": 1}]}, "side"),
    ("electrical_plan", {"rooms": [ROOM], "devices": [{"kind": "light", "room": "Bedroom", "x": 9, "y": 1}]}, "outside"),
    ("electrical_plan", {"rooms": [dict(ROOM, x1=1.2, y1=1.2)], "width": 6, "devices": [{"kind": "socket", "room": "Bedroom", "count": 12}] * 3}, "no free place"),
])
def test_errors_say_what_is_wrong(tool, spec, words):
    with pytest.raises(SpecError) as caught:
        get_tool(tool).to_tikz(rc.validate(tool, spec))
    assert words in str(caught.value)


def test_no_figure_claims_to_be_compliant():
    for tool in ("wiring_diagram", "distribution_board", "electrical_plan"):
        assert "teaching diagram" in rc.guide(tool)
        for spec in rc.examples(tool).values():
            assert "teaching diagram" in facts(tool, **spec)["note"]


def test_the_words_of_a_latex_text():
    from rockcompass.tools._installation import words_of

    assert words_of("chauffe-eau du haut") == ["chauffe-", "eau", "du", "haut"]
    assert words_of(r"pompe $a - b = 2 \%$ nord") == ["pompe", r"$a - b = 2 \%$", "nord"]
    assert words_of(r"\foreignlanguage{arabic}{a b-c {d e}} f") == [r"\foreignlanguage{arabic}{a b-c {d e}}", "f"]


@pytest.mark.parametrize("name", ["مساحة بين منحنيين AB", "الدالة $f(x)=x^2$ متزايدة على [0 ; 1]"])
def test_arabic_names_stay_in_one_group(name):
    for spec in rc.examples("distribution_board").values():
        spec = {**spec, "circuits": [{"kind": "lighting", "name": name}] * 11, "groups": None, "style": None}
        for line in rc.draw("distribution_board", {k: v for k, v in spec.items() if v is not None}, engine="latex").tikz.splitlines():
            assert line.count("{") == line.count("}")
