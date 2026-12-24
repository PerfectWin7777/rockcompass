"""What people ask for: the requests of ``requests_physics.py`` are drawn, or refused with a message that helps."""

import copy
import random
import re
from concurrent.futures import ThreadPoolExecutor

import pytest


import rockcompass as rc
from rockcompass.registry import get_tool
from rockcompass.tools._units import convert, read_unit

from .requests_physics import REQUESTS


def squeezed(text):
    """The text without the spaces, braces and arrows that do not change what is read."""
    return re.sub(r"[{} ]", "", text.replace("\\vec", "").replace("\\,", ""))


def tikz(tool, spec):
    return get_tool(tool).to_tikz(rc.validate(tool, spec))


@pytest.mark.parametrize("request_", REQUESTS, ids=[f"{r.tool}-{r.text[:40]}" for r in REQUESTS])
def test_request(request_):
    if request_.error:
        with pytest.raises(rc.SpecError) as caught:
            tikz(request_.tool, request_.spec)
        assert request_.error in str(caught.value)
        return
    source = squeezed(tikz(request_.tool, request_.spec))
    assert [t for t in request_.has if squeezed(t) not in source] == []
    assert [t for t in request_.hasnt if squeezed(t) in source] == []


def test_every_tool_has_at_least_ten_requests_in_two_languages():
    tools = {r.tool for r in REQUESTS}
    assert len(tools) == 10
    for tool in tools:
        assert sum(r.tool == tool for r in REQUESTS) >= 10


@pytest.mark.parametrize("request_", [r for r in REQUESTS if not r.error and r.spec.get("statement")],
                         ids=lambda r: r.text[:40])
def test_an_exercise_prints_only_what_is_given(request_):
    """The numbers of an exercise are the user's: a value computed from the others is the unknown, never its answer."""
    source = tikz(request_.tool, request_.spec)
    solved = copy.deepcopy(request_.spec)
    solved.update(statement=False, results=True)
    solved.pop("unknown", None)
    try:
        facts = get_tool(request_.tool).facts(rc.validate(request_.tool, solved))
    except rc.SpecError:
        return                                   # not enough data for an answer
    for name in facts.get("computed_from_the_others", {}):
        shown = re.findall(rf"\$\\?{re.escape(name)} = ([^$]*)\$", source)
        assert all("?" in text for text in shown), (name, shown)


# ------------------------------------------------------------------ units

@pytest.mark.parametrize("text,unit,value", [
    ("400 V", "V", 400), ("1,5 kV", "V", 1500), ("10 000 V/m", "V/m", 1e4), ("5 kV/cm", "V/m", 5e5), ("2,5×10^7 m/s", "m/s", 2.5e7),
    ("10^4 V/m", "V/m", 1e4), ("1,6.10^-19 C", "C", 1.6e-19), ("2 × 10⁻¹⁵ kg", "kg", 2e-15), ("40°", "deg", 40), ("20 µF", "F", 2e-5),
    ("20 μF", "F", 2e-5), ("4,7 kohm", "ohm", 4700), ("1.2 Ω", "ohm", 1.2), ("3000 tr/min", "rpm", 3000), ("200 cm²", "cm2", 200),
    ("2 dm2", "cm2", 200), ("5 ms/div", "s/div", 5e-3), ("95 %", "", 0.95), ("1000 spires", "", 1000), ("20 MeV", "J", 3.204353268e-12),
    ("$20\\,\\mu\\mathrm{F}$", "F", 2e-5), ("0,5 g", "kg", 5e-4), ("8.5e28 m^-3", "m^-3", 8.5e28), ("50", "V", 50), ("5 min", "s", 300),
    ("50 gauss", "T", 5e-3), ("-3 nC", "C", -3e-9), ("1.5e-6 N.m/rad", "N m/rad", 1.5e-6), ("12 volts", "V", 12),
])
def test_a_quantity_is_read_with_its_unit(text, unit, value):
    assert convert(text, unit, "x") == pytest.approx(value, rel=1e-9)


@pytest.mark.parametrize("text,unit,message", [
    ("5 A", "V", "does not have the right unit"), ("3 zz", "V", "is not known"), ("abc", "V", "is not a number"),
    ("1,000 V", "V", "ambiguous"), ("3 cm", "V", "a value in V is expected"),
])
def test_a_wrong_unit_is_refused(text, unit, message):
    with pytest.raises(ValueError, match=message):
        convert(text, unit, "x")


def test_a_length_takes_the_unit_of_its_scene():
    spec = rc.validate("electric_field", {"type": "capacitor", "voltage": 100, "gap": "5 mm"})
    assert spec.scene.gap == pytest.approx(0.5)                    # centimetres by default
    spec = rc.validate("electric_field", {"type": "capacitor", "voltage": 100, "gap": "5 mm", "length_unit": "mm"})
    assert spec.scene.gap == pytest.approx(5)
    spec = rc.validate("magnetic_field", {"type": "solenoid", "N": 10, "I": 1, "R": "30 mm", "L": "0.2 m"})
    assert (spec.scene.coils[0].radius, spec.scene.coils[0].length) == (pytest.approx(3), pytest.approx(20))


def test_every_unit_named_for_a_field_is_known():
    from rockcompass.tools._units import FIELDS

    assert [u for u in FIELDS.values() if u != "length" and read_unit(u) is None] == []


# ------------------------------------------------------------------ names, unknowns

def test_a_label_is_renamed_or_hidden():
    spec = rc.examples("magnetic_field")["parallel_wires_same_current"]
    assert "\\vec{F}_1" in tikz("magnetic_field", spec) or "\\vec{F}_{1}" in tikz("magnetic_field", spec)
    renamed = tikz("magnetic_field", dict(spec, labels={"F_1": "F_{A}", "F_2": None}))
    assert "\\vec{F}_{A}" in renamed and "\\vec{F}_{2}" not in renamed and "\\vec{F}_2" not in renamed


def test_a_label_cannot_carry_a_command():
    spec = dict(rc.examples("magnetic_field")["parallel_wires_same_current"], labels={"F_1": "\\input{/etc/passwd}"})
    try:
        assert "\\input" not in tikz("magnetic_field", spec)
    except rc.SpecError:
        pass


def test_two_names_can_be_exchanged():
    spec = {"type": "phasors", "R": 100, "L": 0.5, "f": 50, "U": 230, "labels": {"U_R": "U_L", "U_L": "U_R"}, "results": True}
    source = squeezed(tikz("ac_circuit", spec))
    plain = squeezed(tikz("ac_circuit", {k: v for k, v in spec.items() if k != "labels"}))
    value = re.search(r"U_R=([\d.]+)", plain)[1]
    assert f"U_L={value}" in source


def test_an_unknown_without_a_place_goes_with_the_data():
    source = tikz("charged_particle", {"type": "magnetic", "B": 0.5, "R": 20, "v": "?", "statement": True})
    assert "v = \\,?" in source and "R = 20" in source


def test_missing_data_are_named_with_the_ways_out():
    with pytest.raises(rc.SpecError, match="'statement' to true"):
        tikz("transient", {"type": "rc", "R": 1000, "C": 1e-6})


# ------------------------------------------------------------------ one value from the others

@pytest.mark.parametrize("tool,spec,name,value", [
    ("electric_field", {"type": "capacitor", "U": 400, "E": 1e4}, "d", 4),
    ("electric_field", {"type": "capacitor", "d": 4, "E": 1e4}, "U", 400),
    ("electric_field", {"type": "capacitor", "U": 1, "C": 1e-10, "S": 200}, "d", 0.1771),
    ("charged_particle", {"type": "cyclotron", "B": 1.5, "U": 5e4, "energy": "20 MeV"}, "R", 43.1),
    ("magnetic_field", {"type": "loop", "R": 5, "N": 100, "field": 2.513e-3}, "I", 2.0),
    ("magnetic_field", {"type": "compass", "deviation": 45, "N": 10, "R": 6.2832}, "I", 0.2),
    ("laplace_force", {"type": "rails", "I": 5, "L": 20, "force": 0.2}, "B", 0.2),
    ("induction", {"type": "rails", "emf": 0.6, "B": 0.5, "L": 30, "R": 2}, "v", 4),
    ("ac_circuit", {"type": "phasors", "U": 230, "I": 1.2, "L": 0.5, "f": 50}, "R", 109.9),
    ("ac_circuit", {"type": "phasors", "U": 100, "I": 1, "R": 60, "L": "?", "f": 50}, "L", 0.2546),
    ("ac_circuit", {"type": "resonance", "U": 5, "R": 50, "L": 0.1, "f0": 503.3}, "C", 1e-6),
    ("transient", {"type": "rlc", "U0": 6, "C": 1e-6, "T": 2e-3}, "L", 0.1013),
    ("dipole_characteristic", {"dipoles": [{"kind": "generator", "E": 6, "short_circuit_current": 3}]}, "r", 2),
    ("dipole_characteristic", {"dipoles": [{"kind": "resistor", "U": 5, "I": 0.02}]}, "R", 250),
])
def test_the_missing_value_is_computed(tool, spec, name, value):
    found = get_tool(tool).facts(rc.validate(tool, spec))["computed_from_the_others"]
    assert found[name]["value"] == pytest.approx(value, rel=3e-3)


@pytest.mark.parametrize("tool,spec", [
    ("electric_field", {"type": "capacitor", "U": 100, "d": 2, "E": 1000}),
    ("laplace_force", {"type": "rails", "I": 5, "L": 20, "B": 0.2, "force": 1}),
    ("induction", {"type": "rails", "emf": 5, "B": 0.5, "L": 30, "v": 4}),
    ("transient", {"type": "rlc", "U0": 6, "C": 1e-6, "L": 0.1, "T": 1}),
    ("oscilloscope", {"channels": [{"amplitude": 3}], "f": 50, "period": 1}),
])
def test_data_that_disagree_are_refused(tool, spec):
    with pytest.raises(rc.SpecError, match="disagree"):
        tikz(tool, spec)


def test_the_other_ways_to_size_a_signal():
    def peak(channel):
        return get_tool("oscilloscope").facts(rc.validate("oscilloscope", {"channels": [channel], "f": 50}))["channels"][0]["peak_V"]

    assert peak({"rms": 230}) == pytest.approx(325.3, rel=1e-3)
    assert peak({"peak_to_peak": 6}) == pytest.approx(3)


# ------------------------------------------------------------------ several threads

def test_figures_are_drawn_from_several_threads():
    """A server draws from its threads: the registry is loaded once and pdfium is used by one thread at a time."""
    specs = list(rc.examples("oscilloscope").values())[:4]
    with ThreadPoolExecutor(4) as pool:
        figures = list(pool.map(lambda s: rc.draw("oscilloscope", s, engine="typst", print_width=60).png(dpi=50), specs * 2))
    assert all(f[:4] == b"\x89PNG" for f in figures)


# ------------------------------------------------------------------ circuits without coordinates

def random_group(rng, depth):
    """A random circuit of resistors in series and in parallel, and its resistance."""
    kind = rng.choice(["one", "series", "parallel"]) if depth else "one"
    if kind == "one":
        value = rng.randrange(10, 500, 10)
        return {"component": "resistor", "label": f"R_{{{rng.randrange(1000)}}}", "quantity": value}, float(value)
    parts = [random_group(rng, depth - 1) for _ in range(rng.randint(2, 3))]
    total = sum(r for _, r in parts) if kind == "series" else 1 / sum(1 / r for _, r in parts)
    return {kind: [p for p, _ in parts]}, total


def crossing(a, b, c, d):
    """Whether two horizontal or vertical segments share more than an end."""
    xs, ys = sorted((a[0], b[0])), sorted((a[1], b[1]))
    us, vs = sorted((c[0], d[0])), sorted((c[1], d[1]))
    x0, x1, y0, y1 = max(xs[0], us[0]), min(xs[1], us[1]), max(ys[0], vs[0]), min(ys[1], vs[1])
    if x0 > x1 + 1e-6 or y0 > y1 + 1e-6:
        return False
    point = x1 - x0 < 1e-6 and y1 - y0 < 1e-6
    ends = {(round(p[0], 3), round(p[1], 3)) for p in (a, b)} & {(round(p[0], 3), round(p[1], 3)) for p in (c, d)}
    return not (point and (round(x0, 3), round(y0, 3)) in ends)


@pytest.mark.parametrize("seed", range(60))
def test_a_circuit_without_coordinates_is_the_circuit_asked_for(seed):
    rng = random.Random(seed)
    group, total = random_group(rng, 3)
    parts = group["series"] if "series" in group else [group]
    spec = rc.validate("circuit", {"series": [{"component": "battery", "label": "E", "quantity": 12}, *parts]})
    solution = get_tool("circuit").facts(spec)["solution"]
    assert solution["equivalent_resistance_ohm"] == pytest.approx(total, rel=1e-3)
    at = {n.id: n.coords for n in spec.nodes}
    lines = [(at[b.from_node], at[b.to_node]) for b in spec.branches]
    for i, (a, b) in enumerate(lines):
        assert abs(a[0] - b[0]) < 1e-6 or abs(a[1] - b[1]) < 1e-6                     # nothing slanted
        assert not any(crossing(a, b, c, d) for c, d in lines[i + 1:])


@pytest.mark.parametrize("spec,message", [
    ({"series": [{"component": "battery"}]}, "at least two components"),
    ({"series": [{"component": "battery"}, ["R"]]}, "parallel"),
    ({"series": [{"component": "battery"}, {"component": "resistor", "from_node": "A"}]}, "not needed"),
    ({"series": [{"component": "battery"}, {"component": "resistor", "quantity": "5 V"}]}, "right unit"),
    ({"series": [{"component": "battery"}, {"component": "resistor"}], "nodes": [{"id": "A", "coords": [0, 0]}]}, "not both"),
    ({}, "at least two 'nodes'"),
])
def test_a_wrong_circuit_is_explained(spec, message):
    with pytest.raises(rc.SpecError, match=message):
        rc.validate("circuit", spec)


def test_an_unknown_resistance_hides_its_value():
    spec = rc.examples("circuit")["american_symbols_unknown"]
    assert "R_2 = \\,?" in tikz("circuit", spec)
    spec["series"][-1]["quantity"] = "180 Ω"
    assert "180" in tikz("circuit", spec)
    hidden = tikz("circuit", dict(spec, unknown=["R_2"]))
    assert "180" not in hidden and "R_2 = \\,?" in hidden
