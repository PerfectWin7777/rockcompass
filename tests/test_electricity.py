"""Physics, validation and drawing of the electricity tools.

The expected values come from another route than the tools': Kirchhoff's laws
written out by hand, step by step integration of the differential equations,
numerical averages over a period, or a search of the crossing point.
"""

import cmath
import copy
import math
import re

import numpy as np
import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.registry import get_tool
from rockcompass.tools import _physics
from rockcompass.tools.oscilloscope.engine import MEAN, RMS, wave
from rockcompass.tools.transient import engine as transient

NEW = ("ac_circuit", "transient", "oscilloscope", "dipole_characteristic")
CASES = [(t, n) for t in NEW for n in rc.examples(t)]
SOLVED = ("two_meshes_solved", "wheatstone_bridge", "potentiometer_divider", "meters_and_lamps", "led_and_resistor",
          "ac_rlc_solved")


def facts(tool, **spec):
    return get_tool(tool).facts(rc.validate(tool, spec))


def near(x, rel=2e-3):
    return pytest.approx(x, rel=rel)


# ------------------------------------------------------------------ circuit: Kirchhoff

def circuit(branches, nodes=None, **config):
    """A circuit from (from, to, component, value, more) tuples; the nodes lie on a square."""
    names = nodes or sorted({n for b in branches for n in b[:2]})
    spots = [(0, 0), (0, 4), (4, 4), (8, 4), (8, 0), (4, 0), (12, 0), (12, 4)]
    rows = []
    for a, b, component, value, *more in branches:
        row = {"from_node": a, "to_node": b, "component": component, **(more[0] if more else {})}
        if value is not None:
            row["quantity"] = value
        rows.append(row)
    return {"nodes": [{"id": n, "coords": list(s)} for n, s in zip(names, spots)], "branches": rows, "config": config}


def solution(spec):
    out = get_tool("circuit").facts(rc.validate("circuit", spec))
    return {b["branch"]: b for b in out["solution"]["branches"]}, out["solution"]


def test_two_meshes_by_hand():
    rows, _ = solution(rc.examples("circuit")["two_meshes_solved"])
    # the voltage of the upper node from Millman's theorem
    u = (12 / 101 + 6 / 220) / (1 / 101 + 1 / 220 + 1 / 150)
    assert rows["R_3"]["voltage_V"] == near(u)
    assert rows["R_1"]["current_A"] == near((12 - u) / 101)
    assert rows["R_2"]["current_A"] == near((u - 6) / 220)
    received = sum(b.get("power_received_W", 0) for b in rows.values())
    supplied = sum(b.get("power_supplied_W", 0) for b in rows.values())
    assert supplied == near(received, 1e-2)


def test_wheatstone_bridge_by_thevenin():
    rows, _ = solution(rc.examples("circuit")["wheatstone_bridge"])
    emf = 6 * (200 / 300 - 320 / 470)                   # V_C - V_D without the galvanometer
    r = 100 * 200 / 300 + 150 * 320 / 470
    current = next(b["current_A"] for b in rows.values() if b["component"] == "galvanometer")
    assert current == near(emf / r)
    spec = copy.deepcopy(rc.examples("circuit")["wheatstone_bridge"])
    for b in spec["branches"]:
        if b.get("label") == "R_4":
            b["quantity"] = 300                          # 100 x 300 = 200 x 150: the bridge is balanced
    rows, _ = solution(spec)
    assert abs(next(b["current_A"] for b in rows.values() if b["component"] == "galvanometer")) < 1e-12


def test_potentiometer_and_the_generator_seen_by_its_load():
    """Named by a component, the equivalent generator is that of the circuit without it: the usual question."""
    spec = rc.examples("circuit")["potentiometer_divider"]
    rows, out = solution(spec)
    parallel = 500 * 1000 / 1500
    assert rows["R"]["voltage_V"] == near(12 * parallel / (500 + parallel)) == near(4.8)
    seen = out["thevenin"]
    assert seen["emf_V"] == near(6) and seen["resistance_ohm"] == near(250) and seen["seen_by"] == "R"
    assert seen["emf_V"] * 1000 / (1000 + seen["resistance_ohm"]) == near(rows["R"]["voltage_V"])


def test_thevenin_between_two_nodes_keeps_everything_and_says_so():
    spec = rc.examples("circuit")["potentiometer_divider"]
    load = next(b for b in spec["branches"] if b.get("label") == "R" or b.get("name") == "R")
    spec["config"]["thevenin"] = [load["from_node"], load["to_node"]]
    seen = solution(spec)[1]["thevenin"]
    assert abs(seen["emf_V"]) == near(4.8) and seen["resistance_ohm"] == near(200)
    assert "R" in str(seen["includes"]) and "seen_by" not in seen and seen["note"]


def test_the_position_of_a_cursor_is_written():
    for solved in (False, True):
        spec = rc.examples("circuit")["potentiometer_divider"]
        spec["config"]["results"] = solved
        spec["branches"] = [dict(b, position=0.3) if b["component"] == "potentiometer" else b for b in spec["branches"]]
        source = get_tool("circuit").to_tikz(rc.validate("circuit", spec))
        assert re.search(r"(300|700).*\+.*(700|300)", source), source


def test_series_rlc_with_complex_numbers():
    rows, _ = solution(rc.examples("circuit")["ac_rlc_solved"])
    w = 100 * math.pi
    z = 110 + 1j * (0.5 * w - 1 / (2e-5 * w))
    assert rows["R"]["current_A"] == near(230 / abs(z))
    assert rows["R"]["current_phase_deg"] == near(-math.degrees(cmath.phase(z)), 5e-3)
    assert rows["C"]["voltage_V"] == near(230 / abs(z) / (2e-5 * w))


@pytest.mark.parametrize("way,lit", [(("B", "C"), True), (("C", "B"), False)])
def test_a_diode_lets_the_current_through_one_way(way, lit):
    spec = circuit([("D", "A", "battery", 9, {"label": "E"}), ("A", "B", "resistor", 470, {"label": "R"}),
                    (*way, "diode", 0.6, {"label": "D"}), ("C", "D", "wire", None)])
    rows, _ = solution(spec)
    assert rows["R"]["current_A"] == (near(8.4 / 470) if lit else pytest.approx(0, abs=1e-9))


def test_a_zener_diode_holds_its_voltage():
    spec = circuit([("D", "A", "battery", 12, {"label": "E"}), ("A", "B", "resistor", 220, {"label": "R"}),
                    ("C", "B", "zener", 5.1, {"label": "Z"}), ("B", "C", "resistor", 1000, {"label": "Ru"}),
                    ("C", "D", "wire", None)])
    rows, _ = solution(spec)
    assert abs(rows["Ru"]["voltage_V"]) == near(5.1)
    assert abs(rows["Z"]["current_A"]) == near((12 - 5.1) / 220 - 5.1e-3)


def test_current_source_and_open_switch():
    spec = circuit([("D", "A", "current_source", 0.02, {"label": "J"}), ("A", "D", "resistor", 100, {"label": "R1"}),
                    ("A", "D", "resistor", 300, {"label": "R2"})])
    rows, _ = solution(spec)
    assert rows["R1"]["current_A"] == near(0.015)
    spec = circuit([("D", "A", "battery", 9, {"label": "E"}), ("A", "B", "switch_open", None, {"label": "K"}),
                    ("B", "D", "resistor", 100, {"label": "R"})])
    rows, _ = solution(spec)
    assert rows["R"]["current_A"] == 0 and abs(rows["K"]["voltage_V"]) == near(9)


@pytest.mark.parametrize("branches,words", [
    ([("A", "B", "battery", 9), ("A", "B", "wire", None)], "short circuit"),
    ([("A", "B", "battery", 9), ("A", "B", "resistor", None, {"label": "R"})], "R has no value"),
    ([("A", "B", "ac_generator", 9), ("A", "B", "resistor", 10)], "frequency"),
])
def test_a_circuit_without_solution_says_why(branches, words):
    assert words in get_tool("circuit").facts(rc.validate("circuit", circuit(branches)))["not_solved"]


def test_the_long_plate_of_a_battery_is_its_plus():
    """The + of a battery is at its ``to_node``, where the solver puts the higher potential."""
    spec = circuit([("A", "B", "battery", 9, {"label": "E"}), ("B", "A", "resistor", 90, {"label": "R"})])
    assert "battery2, invert" in rc.draw("circuit", spec).tikz
    rows, _ = solution(spec)
    assert rows["R"]["current_A"] == near(0.1)            # from B, the + pole, through R, to A


@pytest.mark.parametrize("name", SOLVED)
@pytest.mark.parametrize("engine", ["latex", "typst"])
def test_solved_circuits_write_their_results(name, engine):
    figure = rc.draw("circuit", rc.examples("circuit")[name], engine=engine)
    source = figure.tikz if engine == "latex" else figure.typ()
    assert re.search(r"= ?[\d.]+", source)


# ------------------------------------------------------------------ transient

def integrate(rate, state, end, steps=20000):
    h = end / steps
    out = [(0.0, *state)]
    s = np.array(state, float)
    for k in range(steps):
        a = np.array(rate(s))
        b = np.array(rate(s + h / 2 * a))
        c = np.array(rate(s + h / 2 * b))
        d = np.array(rate(s + h * c))
        s = s + h / 6 * (a + 2 * b + 2 * c + d)
        out.append(((k + 1) * h, *s))
    return out


def scene(**fields):
    return rc.validate("transient", {"scene": fields})


def test_rc_against_an_integration():
    out = facts("transient", scene={"type": "rc", "emf": 12, "resistance": 1e4, "capacitance": 1e-4})
    path = integrate(lambda s: [(12 - s[0]) / 1.0], [0.0], 1.0, 2000)
    assert out["time_constant_s"] == 1.0
    assert out["u_C_at_tau_V"] == near(path[-1][1])
    assert out["energy_stored_J"] == near(0.5 * 1e-4 * 144)
    back = facts("transient", scene={"type": "rc", "process": "discharge", "emf": 6, "resistance": 2200,
                                     "time_constant": 0.0484})
    assert back["computed"]["capacitance"] == near(2.2e-5)


def test_rl_against_an_integration():
    out = facts("transient", scene={"type": "rl", "emf": 6, "resistance": 50, "coil_resistance": 10, "inductance": 0.3})
    path = integrate(lambda s: [(6 - 60 * s[0]) / 0.3], [0.0], 0.005, 2000)
    assert out["current_at_tau_A"] == near(path[-1][1])
    assert out["steady_voltage_of_the_coil_V"] == near(1.0)


@pytest.mark.parametrize("r,regime", [(0.0, "undamped"), (40.0, "damped"), (632.4555, "critical"), (2000.0, "aperiodic")])
def test_rlc_against_an_integration(r, regime):
    L, C = 0.1, 1e-6
    out = facts("transient", scene={"type": "rlc", "initial_voltage": 10, "resistance": r, "inductance": L, "capacitance": C})
    assert out["regime"].startswith(regime)
    # u' = -i / C, L i' = u - R i
    path = integrate(lambda s: [-s[1] / C, (s[0] - r * s[1]) / L], [10.0, 0.0], 0.006, 12000)
    drawn = transient.rlc(scene(type="rlc", initial_voltage=10, resistance=r, inductance=L, capacitance=C))
    u = drawn["main"]["u"]
    for t, expected, _ in path[::1500]:
        assert u(t) == pytest.approx(expected, abs=1e-3)
    assert out["largest_current_A"] == near(max(abs(s[2]) for s in path))
    if regime == "damped":
        tops = [b[1] for a, b, c in zip(path, path[1:], path[2:]) if a[1] < b[1] > c[1]]
        assert out["maxima_V"][:2] == [near(tops[0]), near(tops[1])]


# ------------------------------------------------------------------ ac_circuit

def test_impedance_and_average_power():
    out = facts("ac_circuit", scene={"type": "signals", "resistance": 100, "inductance": 0.25, "voltage": 12, "frequency": 50})
    z = 100 + 1j * 100 * math.pi * 0.25
    assert out["impedance_ohm"] == near(abs(z))
    assert out["phase_of_voltage_over_current_deg"] == near(math.degrees(cmath.phase(z)))
    t = np.linspace(0, 0.02, 20001)[:-1]
    w, phi = 100 * math.pi, cmath.phase(z)
    p = 12 * math.sqrt(2) * np.sin(w * t + phi) * 12 / abs(z) * math.sqrt(2) * np.sin(w * t)
    assert out["active_power_W"] == near(p.mean())


def test_parallel_currents_add_as_vectors():
    out = facts("ac_circuit", scene={"type": "phasors", "association": "parallel", "resistance": 100, "inductance": 0.2,
                                     "capacitance": 2e-5, "voltage": 230, "frequency": 50})
    w = 100 * math.pi
    total = 230 * (1 / 100 + 1 / (1j * w * 0.2) + 1j * w * 2e-5)
    assert out["current_A"] == near(abs(total))
    assert out["phase_of_voltage_over_current_deg"] == near(-math.degrees(cmath.phase(total)))


def test_resonance_limits_are_at_half_power():
    out = facts("ac_circuit", scene={"type": "resonance", "resistance": 40, "inductance": 0.1, "capacitance": 1e-6, "voltage": 6})
    row = out["curves"][0]
    for f in row["limits_Hz"]:
        w = 2 * math.pi * f
        i = 6 / abs(40 + 1j * (w * 0.1 - 1 / (w * 1e-6)))
        assert i == near(row["current_at_resonance_A"] / math.sqrt(2), 5e-3)
    assert row["quality_factor"] == near(out["resonance_frequency_Hz"] / row["bandwidth_Hz"], 5e-3)


def test_powers_and_their_correction():
    out = facts("ac_circuit", scene={"type": "power", "active_power": 4000, "power_factor": 0.7, "voltage": 230,
                                     "frequency": 50, "target_power_factor": 0.93})
    before, after = math.tan(math.acos(0.7)), math.tan(math.acos(0.93))
    fixed = out["after_correction"]
    assert fixed["capacitance_F"] == near(4000 * (before - after) / (100 * math.pi * 230 ** 2))
    assert fixed["line_current_A"] == near(4000 / 230 / 0.93)
    shop = facts("ac_circuit", **rc.examples("ac_circuit")["workshop_powers_french"])       # Boucherot
    q = 2000 * math.tan(math.acos(0.75)) + 1000 * math.tan(math.acos(0.6))
    assert shop["apparent_power_VA"] == near(math.hypot(4500, q))


def test_three_phases():
    star = facts("ac_circuit", scene={"type": "three_phase", "phase_voltage": 230, "impedance": 46, "power_factor": 0.8})
    t = np.linspace(0, 1, 1000)
    v = [np.sin(2 * math.pi * (t - k / 3)) for k in range(3)]
    ratio = np.max(np.abs(v[0] - v[1])) / np.max(np.abs(v[0]))
    assert star["line_voltage_V"] == near(230 * ratio)
    delta = facts("ac_circuit", scene={"type": "three_phase", "connection": "delta", "line_voltage": 400, "impedance": 46,
                                       "power_factor": 0.8})
    assert delta["line_current_A"] == near(400 / 46 * math.sqrt(3))
    assert delta["active_power_W"] == near(3 * 400 * 400 / 46 * 0.8)


# ------------------------------------------------------------------ oscilloscope

@pytest.mark.parametrize("shape", sorted(MEAN))
def test_mean_and_rms_of_every_shape(shape):
    x = np.array([wave(shape, (k + 0.5) / 20000) for k in range(20000)])
    assert MEAN[shape] == pytest.approx(x.mean(), abs=1e-4)
    assert RMS[shape] == pytest.approx(math.sqrt((x ** 2).mean()), abs=1e-4)


def test_readings_of_the_screen():
    out = facts("oscilloscope", channels=[{"amplitude_div": 3, "volts_per_div": 2}], period_div=4, time_per_div=0.005)
    row = out["channels"][0]
    assert (row["period_s"], row["frequency_Hz"], row["peak_V"]) == (0.02, 50, 6)
    assert row["rms_V"] == near(6 / math.sqrt(2))
    both = facts("oscilloscope", frequency=250, time_per_div=0.0005,
                 channels=[{"amplitude": 6}, {"amplitude": 4, "phase": -45}])
    assert both["phase_of_1_over_2_deg"] == 45 and both["time_shift_div"] == near(1.0)


def test_the_screen_is_wide_enough_for_the_settings_it_chooses():
    for f in (0.3, 7, 50, 1234, 2e6):
        row = facts("oscilloscope", frequency=f, channels=[{"amplitude": 0.07 * f}])["channels"][0]
        assert 1.5 < row["period_div"] <= 5 and 1.2 < row["peak_div"] <= 4 and "note" not in row


# ------------------------------------------------------------------ dipole_characteristic

def test_operating_points():
    out = facts("dipole_characteristic", dipoles=[{"kind": "generator", "E": 12, "r": 2}, {"kind": "motor", "E": 6, "r": 3}])
    assert out["operating_points"][0]["current_A"] == near(6 / 5)
    assert out["operating_points"][0]["voltage_V"] == near(6 + 3 * 6 / 5)
    led = facts("dipole_characteristic", series="s", dipoles=[
        {"kind": "generator", "E": 5, "r": 5}, {"kind": "led", "threshold": 1.8, "resistance": 10}, {"kind": "resistor", "R": 100}])
    assert led["operating_points"][0]["current_A"] == near((5 - 1.8) / 115)
    lamp = facts("dipole_characteristic", **{k: v for k, v in rc.examples("dipole_characteristic")[
        "lamp_operating_point_french"].items() if k != "results"})["operating_points"][0]
    assert lamp["voltage_V"] == near(6 - 5 * lamp["current_A"])
    assert 0.41 < lamp["current_A"] < 0.48 and 3 < lamp["voltage_V"] < 4


def test_the_fitted_line_gives_back_the_generator():
    points = [[4.5 - 1.2 * i, i] for i in (0, 0.1, 0.25, 0.4)]
    row = facts("dipole_characteristic", dipoles=[{"kind": "measured", "points": points, "fit": True}])["dipoles"][0]
    assert (row["emf_V"], row["internal_resistance_ohm"], row["R2"]) == (near(4.5), near(1.2), 1.0)
    row = facts("dipole_characteristic", dipoles=[
        {"kind": "measured", "points": [[0, 0], [4.7, 0.01], [9.4, 0.02]], "fit": True}])["dipoles"][0]
    assert row["resistance_ohm"] == near(470)


# ------------------------------------------------------------------ validation

@pytest.mark.parametrize("tool,spec,words", [
    ("transient", {"scene": {"type": "rc", "resistance": 10, "capacitance": 1e-6}}, "emf"),
    ("transient", {"scene": {"type": "rc", "emf": 5, "resistance": 10, "capacitance": 1e-6, "time_constant": 1}}, "disagree"),
    ("transient", {"scene": {"type": "rlc", "initial_voltage": 5, "capacitance": 1e-6}}, "inductance"),
    ("ac_circuit", {"scene": {"type": "resonance", "resistance": 10, "inductance": 1, "voltage": 3}}, "capacitance"),
    ("oscilloscope", {"channels": [{"amplitude": 3}]}, "frequency"),
    ("oscilloscope", {"channels": [{"amplitude_div": 3}], "frequency": 50}, "volts_per_div"),
    ("oscilloscope", {"channels": [{"amplitude": 3}], "frequency": 50, "period_div": 4, "time_per_div": 0.01}, "disagree"),
    ("oscilloscope", {"mode": "xy", "channels": [{"amplitude": 3}], "frequency": 50}, "two channels"),
    ("dipole_characteristic", {"dipoles": [{"kind": "generator", "E": 5}]}, "ideal"),
    ("dipole_characteristic", {"dipoles": [{"kind": "lamp"}]}, "points"),
])
def test_errors_say_what_is_wrong(tool, spec, words):
    with pytest.raises(SpecError) as caught:
        figure = rc.draw(tool, spec)
        _ = figure.facts
    assert words in str(caught.value)


# ------------------------------------------------------------------ drawing

@pytest.mark.parametrize("hostile", ["%", "$\\input{x}$", "\\input{x}", "}{", "é # &"])
def test_the_label_of_a_load_cannot_break_latex(hostile):
    spec = {"scene": {"type": "power", "loads": [{"P": 2000, "cos_phi": 0.7, "label": hostile}, {"P": 1000}]}}
    figure = rc.draw("ac_circuit", spec, engine="latex")
    assert "\\input" not in figure.tikz
    pytest.importorskip("typst")
    assert rc.draw("ac_circuit", spec, engine="typst").pdf().startswith(b"%PDF")


@pytest.mark.parametrize("tool,name", CASES)
def test_variants_draw_in_typst(tool, name):
    """Every example as a statement, without numbers, in black and white, in the other language."""
    pytest.importorskip("typst")
    spec = rc.examples(tool)[name]
    for change in ({"statement": True}, {"qualitative": True}, {"monochrome": True, "results": True},
                   {"language": "en" if spec.get("language") == "fr" else "fr", "title": "Été n° 1"}):
        figure = rc.draw(tool, {**copy.deepcopy(spec), **change}, engine="typst")
        assert figure.pdf().startswith(b"%PDF")


@pytest.mark.parametrize("tool,name", CASES)
def test_black_and_white_has_no_colour(tool, name):
    spec = {**copy.deepcopy(rc.examples(tool)[name]), "monochrome": True}
    spec.pop("style", None)                 # a colour asked for is kept
    tikz = rc.draw(tool, spec).tikz
    drawn = [line for line in tikz.splitlines() if not line.lstrip().startswith("rc ") and "tikzset" not in line]
    assert not re.findall(r"\b(?:red|blue|green|teal|orange|violet|brown)\b", "\n".join(drawn))


@pytest.mark.parametrize("tool,name", CASES)
def test_eighty_millimetres(tool, name):
    pytest.importorskip("typst")
    figure = rc.draw(tool, rc.examples(tool)[name], engine="typst", print_width=80, font_size=9)
    figure.pdf()
    layout = figure.facts["layout"]
    assert layout["width_mm"] < 80.6
    assert not layout.get("overlaps")


#: Labels that may break a line: values written on a contour, ticks between curves, a name on its own thin line.
ON_A_LINE = {
    "electric_field": r"mathrm\{k?V\}\$$|10\^\{-19\}", "charged_particle": r"^\$(R|C|S|d|y_S|v_0|D_\d|\+|\\vec\{[BF]\})",
    "magnetic_field": r"vec|textbf|^\$R\$$", "laplace_force": r"^\$(R|\\alpha)", "induction": r"^\$\d+\$$",
    "ac_circuit": r"^\$(\d+\$|S_|\\varphi)", "transient": r"^\$\d+\$$",
}


@pytest.mark.parametrize("tool,name", [(t, n) for t in (*NEW, "electric_field", "charged_particle", "magnetic_field",
                                                        "laplace_force", "induction") for n in rc.examples(t)])
def test_no_line_runs_through_a_label(tool, name, monkeypatch):
    crossed = []
    done = _physics.Sketch.done

    def record(self):
        source = done(self)
        crossed[:] = self.crossed
        return source

    monkeypatch.setattr(_physics.Sketch, "done", record)
    for width in (None, 8.6):
        spec = copy.deepcopy(rc.examples(tool)[name])
        if width and name == "complete":          # its style is written for the width it gives
            continue
        if width:
            spec["width"] = width
        get_tool(tool).to_tikz(rc.validate(tool, spec))
        allowed = ON_A_LINE.get(tool)
        assert [c for c in crossed if not (allowed and re.search(allowed, c))] == []


# ------------------------------------------------------------------ nothing hidden

def numbers(value, path=()):
    """Every number of a specification, with its place."""
    if isinstance(value, bool):
        return
    if isinstance(value, (int, float)):
        yield path, value
    elif isinstance(value, dict):
        for key, item in value.items():
            yield from numbers(item, path + (key,))
    elif isinstance(value, (list, tuple)):
        for k, item in enumerate(value):
            yield from numbers(item, path + (k,))


def changed(spec, path, value):
    spec = copy.deepcopy(spec)
    at = spec
    for key in path[:-1]:
        at = at[key]
    at[path[-1]] = value
    return spec


def without_drawing(facts_):
    """The computed values: what does not depend on the size or the place of the drawing."""
    return {k: v for k, v in facts_.items() if k not in ("layout", "drawing")}


EXERCISES = [(t, n) for t in ("circuit", *NEW, "electric_field", "charged_particle", "magnetic_field", "laplace_force",
                              "induction") for n in rc.examples(t)]


@pytest.mark.parametrize("solved", [False, True], ids=["exercise", "solution"])
@pytest.mark.parametrize("tool,name", EXERCISES)
def test_no_value_of_the_computation_is_missing_from_the_figure(tool, name, solved):
    """A datum that changes the results changes what the figure says: a reader can find the results again.

    Each number of the specification is changed in turn. When a computed value
    follows, the texts of the figure must follow too, even in the exercise,
    where no result is written.
    """
    spec = copy.deepcopy(rc.examples(tool)[name])
    if tool == "circuit":
        spec.setdefault("config", {})["results"] = solved
    else:
        spec.update(statement=not solved, results=solved)
    t = get_tool(tool)

    def look(s):
        valid = rc.validate(tool, s)
        source = t.to_tikz(valid)
        return without_drawing(t.facts(valid)), sorted(re.findall(r"\$[^$]*\$", source)), source

    facts_, texts, source = look(spec)
    # the values the tool supplies by itself count too, but for the neutral ones (a phase of 0, one turn)
    given = {path for path, _ in numbers(spec)}
    full = rc.validate(tool, spec).model_dump(mode="json", exclude_none=True)
    spec = full if look(full)[0] == facts_ else spec
    hidden = []
    for path, value in numbers(spec):
        if path[-1] in ("width", "digits", "scale", "lines", "turns_drawn") or "coords" in path \
                or value in (0, 1) and path not in given:
            continue
        if tool == "charged_particle" and path == ("scene", "turns"):
            continue                                   # the turns drawn in a cyclotron, not a datum
        if tool == "electric_field" and "charges" in path and (
                spec.get("qualitative") or (spec["scene"].get("show") or {}).get("values") is False):
            continue                                   # signs only, or an exercise that asks not to write them
        for factor in (1.13, 0.87):
            other = value * factor if isinstance(value, float) else value + (1 if factor > 1 else -1)
            try:
                new_facts, new_texts, new_source = look(changed(spec, path, other))
            except (SpecError, ValueError):
                continue
            # a number read on a scale (a curve, a graph, a screen) is in the drawing; a hidden one is nowhere
            if new_facts != facts_ and new_texts == texts and (tool == "circuit" or new_source == source):
                hidden.append(".".join(map(str, path)))
            break
    assert hidden == []


@pytest.mark.parametrize("scene", [
    {"type": "rc", "E": 6, "R": 1000, "C": 1e-6, "other_resistances": [2000, 5000]},
    {"type": "rl", "E": 6, "R": 10, "L": 0.1, "other_resistances": [20, 50]},
    {"type": "rlc", "U0": 10, "R": 80, "L": 0.1, "C": 1e-6, "other_resistances": [632, 2000]}])
@pytest.mark.parametrize("view", ["both", "graph", "circuit"])
@pytest.mark.parametrize("statement", [False, True])
def test_compared_curves_only_share_what_is_common(scene, view, statement):
    """With several resistances no line gives R, tau or I of the first curve as if it held for all of them."""
    spec = {"scene": dict(scene, view=view), "statement": statement, "results": True}
    text = rc.draw("transient", spec).tikz
    assert not re.search(r"\$(R|\\tau|I|I_0|T) = ", text)
    for j in (1, 2, 3):
        assert f"$R_{{{j}}} = " in text


def test_compared_resonances_keep_their_own_values():
    scene = {"type": "resonance", "R": 40, "L": 0.1, "C": 1e-6, "U": 6, "other_resistances": [80, 160]}
    text = rc.draw("ac_circuit", {"scene": scene, "results": True}).tikz
    assert not re.search(r"\$(R|I_0|Q|\\Delta f) = ", text)
    assert "$Q_{1} = 7.91$" in text and "$Q_{2} = 3.95$" in text and "$R_{3} = 160" in text
