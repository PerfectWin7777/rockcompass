"""Physics, directions, validation and drawing of the electromagnetism tools.

The expected values are computed here by another route than the tools': step by
step integration of the motion, sums of small current elements, numerical
derivatives, or textbook figures.
"""

import copy
import json
import math
import re

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.registry import get_tool
from rockcompass.tools import _physics as p
from rockcompass.tools.magnetic_field import engine as magnetic

TOOLS = ("electric_field", "charged_particle", "magnetic_field", "laplace_force", "induction")
CASES = [(t, n) for t in TOOLS for n in rc.examples(t)]
E, ME, MP, K, MU0 = 1.602176634e-19, 9.1093837e-31, 1.67262192e-27, 8.9875518e9, 4e-7 * math.pi


def facts(tool, **scene):
    t = get_tool(tool)
    return t.facts(rc.validate(tool, {"scene": scene}))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def near(x, rel=2e-3):
    return pytest.approx(x, rel=rel)


# ------------------------------------------------------------------ the shared kernel

def test_numbers_and_units():
    assert p.quantity(0.0025, "A") == "2.5\\,\\mathrm{mA}"
    assert p.quantity(4.41e-6, "V") == "4.41\\,\\mu\\mathrm{V}"
    assert p.quantity(47000, "\\Omega") == "47\\,\\mathrm{k}\\Omega"
    assert p.quantity(1.5e7, "m/s") == "1.5 \\times 10^{7}\\,\\mathrm{m/s}"
    assert p.number(0.25, 3, True) == "0{,}25"
    assert p.number(1e6) == "10^{6}"


def test_contours_are_level_curves():
    import numpy as np

    xs = ys = np.linspace(-2, 2, 81)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    try:
        curves = p.contour(X ** 2 + Y ** 2, xs, ys, 1.0)
    except IndexError:
        curves = p.contour((X ** 2 + Y ** 2).T, xs, ys, 1.0)
    assert len(curves) == 1
    assert all(abs(math.hypot(x, y) - 1) < 2e-3 for x, y in curves[0])


# ------------------------------------------------------------------ electric_field

def test_field_and_potential_of_two_charges():
    out = facts("electric_field", type="charges", charges=[{"q": 3e-9, "at": [0, 0]}, {"q": -2e-9, "at": [6, 0]}],
                probes=[{"at": [2.5, 3.5], "label": "M"}])["probes"][0]
    ex = ey = v = 0.0
    for q, (x, y) in ((3e-9, (0, 0)), (-2e-9, (0.06, 0))):
        dx, dy = 0.025 - x, 0.035 - y
        r = math.hypot(dx, dy)
        ex += K * q * dx / r ** 3
        ey += K * q * dy / r ** 3
        v += K * q / r
    assert out["Ex_V_per_m"] == near(ex)
    assert out["Ey_V_per_m"] == near(ey)
    assert out["V_volt"] == near(v)


def test_coulomb_forces_and_null_point():
    out = facts("electric_field", type="charges", charges=[{"q": 4e-9, "at": [-3, 0]}, {"q": 1e-9, "at": [3, 0]}])
    assert out["pairs"][0]["F_N"] == near(K * 4e-18 / 0.06 ** 2)
    assert out["pairs"][0]["kind"] == "repulsion"
    assert out["field_is_zero_at"] == [[1.0, 0.0]]          # twice as far from the charge four times larger


def test_capacitor_and_millikan():
    out = facts("electric_field", type="capacitor", voltage=400, gap=4, area=250, points=[{"distance": 1}])
    assert out["field_V_per_m"] == 1e4
    assert out["points"][0]["potential_V"] == 100
    assert out["capacitance_F"] == near(8.854e-12 * 0.025 / 0.04)
    assert out["energy_J"] == near(0.5 * out["capacitance_F"] * 400 ** 2)
    drop = facts("electric_field", type="capacitor", voltage=100, gap=1.5, body={"q": -3 * E, "mass": 2e-15})
    assert drop["voltage_for_equilibrium_V"] == near(2e-15 * 9.8 * 0.015 / (3 * E))
    assert drop["electric_force_towards"] == "top" and not drop["in_equilibrium"]


def test_charged_pendulum():
    out = facts("electric_field", type="pendulum", charge=2e-8, mass=1e-3, voltage=30000, gap=10)
    assert math.tan(math.radians(out["angle_deg"])) == near(2e-8 * 3e5 / 9.8e-3)
    assert out["tension_N"] == near(math.hypot(9.8e-3, 6e-3))
    back = facts("electric_field", type="pendulum", mass=1e-3, voltage=30000, gap=10, angle=out["angle_deg"])
    assert back["charge_C"] == near(2e-8)
    assert facts("electric_field", type="pendulum", charge=-2e-8, mass=1e-3, electric_field=3e5)["leans_to"] == "left"


def test_dipole_turns_towards_the_field():
    out = facts("electric_field", type="dipole", charge=1.6e-19, separation=0.2, length_unit="nm", electric_field=1e6,
                angle=30)
    assert out["couple_N_m"] == near(3.2e-29 * 1e6 * 0.5)
    assert out["turns"] == "clockwise"


# ------------------------------------------------------------------ charged_particle

def fly(q, m, v, field, until, dt):
    """Runge-Kutta integration of m dv/dt = q (E + v x B) in the plane; ``field(x, y)`` gives (Ex, Ey, Bz)."""
    def rate(s):
        ex, ey, bz = field(s[0], s[1])
        return (s[2], s[3], q / m * (ex + s[3] * bz), q / m * (ey - s[2] * bz))

    s, t = (0.0, 0.0, v[0], v[1]), 0.0
    while not until(s) and t < 1e6 * dt:
        a = rate(s)
        b = rate(tuple(x + dt / 2 * y for x, y in zip(s, a)))
        c = rate(tuple(x + dt / 2 * y for x, y in zip(s, b)))
        d = rate(tuple(x + dt * y for x, y in zip(s, c)))
        s = tuple(x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4) for x, k1, k2, k3, k4 in zip(s, a, b, c, d))
        t += dt
    return s


def test_deflection_against_an_integration():
    out = facts("charged_particle", type="deflection", particle="electron", accelerating_voltage=1000, voltage=80,
                gap=2, length=6, screen_distance=15)
    v0 = math.sqrt(2 * E * 1000 / ME)
    assert out["speed_m_per_s"] == near(v0)
    end = fly(-E, ME, (v0, 0), lambda x, y: (0, -4000.0 if x < 0.06 else 0, 0), lambda s: s[0] >= 0.21, 1e-12)
    assert out["screen_deflection"] / 100 == near(end[1], 5e-3)
    assert out["force_towards"] == "top plate"


def test_magnetic_half_turn_against_an_integration():
    out = facts("charged_particle", type="magnetic", particle="proton", speed=2e6, field=0.5, direction="out")
    assert out["radius"] == near(100 * MP * 2e6 / (E * 0.5))
    end = fly(E, MP, (2e6, 0), lambda x, y: (0, 0, 0.5), lambda s: s[0] < 0, 1e-11)
    assert abs(end[1]) * 100 == near(out["exit_distance"], 5e-3)
    assert end[1] < 0 and out["rotation"] == "clockwise"


def test_magnetic_strip_deviation():
    out = facts("charged_particle", type="magnetic", particle="electron", accelerating_voltage=2000, field=2e-3,
                region="strip", strip_width=3, screen_distance=12)
    v = math.sqrt(2 * E * 2000 / ME)
    end = fly(-E, ME, (v, 0), lambda x, y: (0, 0, 2e-3 if x < 0.03 else 0), lambda s: s[0] >= 0.12, 1e-12)
    assert math.degrees(math.atan2(abs(end[3]), end[2])) == near(out["deviation_deg"], 5e-3)
    assert abs(end[1]) * 100 == near(out["screen_deflection"], 5e-3)


def test_isotopes_selector_cyclotron_hall():
    ions = [{"charge_number": 1, "mass_u": 38.9637, "label": "a"}, {"charge_number": 1, "mass_u": 40.9618, "label": "b"}]
    out = facts("charged_particle", type="spectrograph", ions=ions, accelerating_voltage=1000, field=0.1)
    r = [i["radius"] for i in out["ions"]]
    assert r[0] / r[1] == near(math.sqrt(38.9637 / 40.9618))
    wien = facts("charged_particle", type="velocity_selector", voltage=2000, gap=4, field=0.1, length=20)
    assert wien["selected_speed_m_per_s"] == near(5e5) and wien["forces_opposed"]
    slow, right, fast = wien["particles"]
    assert (slow["bends_towards"], right["bends_towards"], fast["bends_towards"]) == ("bottom", "straight", "top")
    cyclotron = facts("charged_particle", type="cyclotron", field=1.5, voltage=40000, radius=50)
    assert cyclotron["frequency_Hz"] == near(E * 1.5 / (2 * math.pi * MP))
    assert cyclotron["final_energy_MeV"] == near((E * 1.5 * 0.5) ** 2 / (2 * MP) / E / 1e6)
    hall = facts("charged_particle", type="hall", current=5, field=1.2, thickness=0.1, density=8.5e28)
    assert hall["hall_voltage_V"] == near(5 * 1.2 / (8.5e28 * E * 1e-4))
    # B away from the reader, current to the right: carriers of both signs go to the top edge
    for carriers, positive in (("electrons", "bottom"), ("holes", "top")):
        out = facts("charged_particle", type="hall", current=5, field=1, thickness=0.1, density=1e28, carriers=carriers)
        assert out["carriers_pushed_to"] == "top edge" and out["positive_edge"] == positive


# ------------------------------------------------------------------ magnetic_field

def biot_savart(points, current, at):
    b = [0.0, 0.0, 0.0]
    for a, c in zip(points, points[1:]):
        dl = [y - x for x, y in zip(a, c)]
        r = [q - (x + y) / 2 for q, x, y in zip(at, a, c)]
        n = math.sqrt(sum(x * x for x in r))
        for i, x in enumerate(cross(dl, r)):
            b[i] += MU0 * current / (4 * math.pi) * x / n ** 3
    return b


def test_field_of_a_loop_off_its_axis():
    """The elliptic integrals against a sum over 2000 elements of the loop."""
    spec = rc.validate("magnetic_field", {"scene": {"type": "coils", "coils": [{"radius": 5, "current": 3}]}})
    field = magnetic.coils(spec)["field"]
    n = 2000
    loop = [(0.0, 0.05 * math.cos(2 * math.pi * i / n), 0.05 * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]
    for x, y in ((0.0, 0.0), (3.0, 2.0), (1.0, 7.0), (-4.0, 4.5)):
        got = field.B(x, y)
        want = biot_savart(loop, 3, (x / 100, y / 100, 0.0))
        size = math.hypot(*want[:2])
        assert math.hypot(*got) == near(size, 1e-3)
        assert (got[0] * want[0] + got[1] * want[1]) / size ** 2 == near(1, 1e-3) or \
            (got[0] * want[0] + got[1] * want[1]) / size ** 2 == near(-1, 1e-3)


def test_wires_solenoid_and_compass():
    m = facts("magnetic_field", type="wires", wires=[{"at": [0, 0], "current": 10, "direction": "out"}],
              points=[{"at": [2, 0]}])["points"][0]
    assert m["B_T"] == near(2e-7 * 10 / 0.02) and m["angle_deg"] == 90          # counterclockwise around it
    force = facts("magnetic_field", type="wires", wires=[
        {"at": [0, 0], "current": 5, "direction": "out"}, {"at": [4, 0], "current": 5, "direction": "out"}])["forces"][0]
    assert force["kind"] == "attraction" and force["force_per_metre_N"] == near(2e-7 * 25 / 0.04)
    coil = facts("magnetic_field", type="coils", coils=[{"radius": 2.5, "length": 20, "turns": 400, "current": 2}])["coils"][0]
    assert coil["B_long_solenoid_T"] == near(MU0 * 2000 * 2)
    assert coil["B_centre_T"] == near(MU0 * 2000 * 2 * 20 / math.hypot(20, 5))
    needle = facts("magnetic_field", type="compass", earth_field=2e-5, coil_field=2e-5)
    assert needle["deviation_deg"] == near(45)


# ------------------------------------------------------------------ laplace_force

VEC = {"up": (0, 1, 0), "down": (0, -1, 0), "right": (1, 0, 0), "left": (-1, 0, 0), "out": (0, 0, 1), "in": (0, 0, -1)}


@pytest.mark.parametrize("b", ["out", "in"])
@pytest.mark.parametrize("i", ["up", "down"])
def test_directions_follow_the_cross_product(b, i):
    x = cross(VEC[i], VEC[b])[0]
    side = "right" if x > 0 else "left"
    rails = facts("laplace_force", type="rails", current=1, field=1, length=10, direction=b, current_direction=i)
    assert rails["force_direction"] == side
    rod = facts("laplace_force", type="pivoted_rod", length=30, band_height=5, current=2, field=0.05, mass=0.01,
                direction=b, current_direction=i)
    assert rod["leans_to"] == side
    wheel = facts("laplace_force", type="barlow_wheel", current=1, field=1, radius=10, direction=b, current_direction=i)
    # at the bottom of the wheel, a force to the right turns it counterclockwise
    assert wheel["turns"] == ("counterclockwise" if x > 0 else "clockwise")


@pytest.mark.parametrize("b", ["up", "down"])
@pytest.mark.parametrize("i", ["out", "in"])
def test_the_hanging_rod_leans_along_the_force(b, i):
    out = facts("laplace_force", type="hanging_rod", current=6, field=0.12, length=10, mass=0.012, field_direction=b,
                current_direction=i)
    assert out["leans_to"] == ("right" if cross(VEC[i], VEC[b])[0] > 0 else "left")
    assert math.tan(math.radians(out["angle_deg"])) == near(0.072 / 0.1176)


def test_equilibria_and_motion():
    rails = facts("laplace_force", type="rails", current=5, field=0.2, length=20, mass=0.02, distance=10, friction=0.05)
    assert rails["acceleration_m_per_s2"] == near(7.5)
    assert rails["final_speed_m_per_s"] == near(rails["acceleration_m_per_s2"] * rails["time_s"])
    slope = facts("laplace_force", type="inclined_rails", field=0.5, length=12, mass=0.015, angle=20)
    current = slope["computed"]["current"]
    assert current * 0.5 * 0.12 * math.cos(math.radians(20)) == near(0.015 * 9.8 * math.sin(math.radians(20)))
    pushed = facts("laplace_force", type="inclined_rails", field=0.5, length=12, mass=0.015, angle=20, current=3)
    assert not pushed["in_equilibrium"] and pushed["slides"] == "up"
    balance = facts("laplace_force", type="balance", current=10, length=2, mass=0.0016)
    assert balance["computed"]["field"] == near(0.0016 * 9.8 / 0.2)


def test_the_pivoted_rod_is_in_equilibrium():
    """The moment of the force, summed over the part of the rod in the band, equals that of the weight."""
    out = facts("laplace_force", type="pivoted_rod", length=30, band_top=14, band_height=5, current=8, field=0.05,
                mass=0.01)
    a = math.radians(out["angle_deg"])
    n, moment = 3000, 0.0
    for k in range(n):
        r = 0.30 * (k + 0.5) / n
        if 0.14 <= r * math.cos(a) <= 0.19:
            moment += 8 * 0.05 * r * 0.30 / n
    assert moment == near(0.01 * 9.8 * 0.15 * math.sin(a), 5e-3)
    assert out["angle_deg"] == near(out["small_angle_estimate_deg"], 0.1)


def test_couples_and_conductors():
    coil = facts("laplace_force", type="coil", turns=50, current=0.4, field=0.3, height=6, coil_width=4, angle=55)
    # two forces N I a B, a lever b sin(theta)
    assert coil["moment_N_m"] == near(50 * 0.4 * 0.06 * 0.3 * 0.04 * math.sin(math.radians(55)))
    meter = facts("laplace_force", type="coil", radial_field=True, turns=100, current=0.002, field=0.2, height=3,
                  coil_width=2, torsion_constant=4.8e-5)
    assert math.radians(meter["deviation_deg"]) * 4.8e-5 == near(meter["moment_N_m"])
    pair = facts("laplace_force", type="parallel_conductors", current_1=1, current_2=1, distance=1, length_unit="m")
    assert pair["force_N"] == near(2e-7) and pair["kind"] == "attraction"       # the old definition of the ampere
    wheel = facts("laplace_force", type="barlow_wheel", current=12, field=0.05, radius=10, speed_rpm=90)
    assert wheel["power_W"] == near(12 * wheel["back_emf_V"])


# ------------------------------------------------------------------ induction

@pytest.mark.parametrize("b", ["out", "in"])
@pytest.mark.parametrize("motion", ["right", "left"])
def test_the_moving_rod_obeys_lenz(b, motion):
    out = facts("induction", type="moving_rod", field=0.5, length=20, speed=4, resistance=0.8, direction=b, motion=motion)
    drive = cross(VEC[motion], VEC[b])
    assert out["current_in_the_rod"] == ("up" if drive[1] > 0 else "down")
    brake = cross(VEC[out["current_in_the_rod"]], VEC[b])
    assert VEC[out["force_direction"]][0] == brake[0] == -VEC[motion][0]
    assert out["emf_V"] == near(0.4)
    assert out["power_W"] == near(out["force_N"] * 4)


def test_limit_speed_balances_the_pull():
    out = facts("induction", type="moving_rod", field=1, length=50, pulling_force=0.2, resistance=2)
    assert out["force_N"] == near(0.2) and out["speed_m_per_s"] == near(1.6)


def test_lenz_faces():
    for pole, motion, face in (("N", "towards", "N"), ("N", "away", "S"), ("S", "towards", "S"), ("S", "away", "N")):
        out = facts("induction", type="magnet_coil", pole=pole, motion=motion)
        assert out["face_near_the_magnet"] == face
        # inside, the field goes to the north face; the front of the coil (z > 0) carries i along b x z
        b = (-1, 0, 0) if face == "N" else (1, 0, 0)
        front = cross(b, (0, 0, 1))[1]
        assert out["current_on_the_front_of_the_coil"] == ("up" if front > 0 else "down")


def slope(points, t, h):
    def at(x):
        for (a, u), (b, w) in zip(points, points[1:]):
            if a <= x <= b and b > a:
                return u + (w - u) * (x - a) / (b - a)
        raise AssertionError(x)
    return (at(t + h) - at(t - h)) / (2 * h)


@pytest.mark.parametrize("width,region", [(4, 12), (12, 4), (5, 5)])
def test_the_emf_of_a_frame_is_minus_the_slope_of_its_flux(width, region):
    from rockcompass.tools.induction import engine

    spec = rc.validate("induction", {"scene": {"type": "moving_loop", "field": 0.4, "loop_width": width, "loop_height": 5,
                                               "region": region, "speed": 0.2, "resistance": 0.05, "turns": 3}})
    out = engine.moving_loop(spec)
    end = (width + region) / 100 / 0.2
    for f in (0.02, 0.1, 0.45, 0.8, 0.98):
        t = f * end
        steps = [y for (a, y), (b, z) in zip(out["emf"], out["emf"][1:]) if a < t < b]
        assert steps[0] == pytest.approx(-slope(out["flux"], t, 1e-6), rel=1e-6, abs=1e-12)
    assert out["facts"]["largest_flux_Wb"] == near(3 * 0.4 * 0.05 * min(width, region) / 100)


def test_alternator_and_signals():
    out = facts("induction", type="rotating_coil", field=0.2, turns=100, area=50, speed_rpm=3000, resistance=50)
    assert out["frequency_Hz"] == 50
    assert out["peak_emf_V"] == near(0.1 * 100 * math.pi)
    assert out["mean_power_W"] == near(out["peak_emf_V"] ** 2 / 2 / 50)
    pieces = facts("induction", type="changing_field", points=[[0, 0], [2, 0.4], [5, 0.4]], turns=200, area=25)["pieces"]
    assert [q["emf_V"] for q in pieces] == [near(-0.1), 0]
    coil = facts("induction", type="self_induction", points=[[0, 0], [10, 0.2]], inductance=0.05)
    assert coil["pieces"][0]["emf_V"] == near(-1.0)
    assert coil["largest_energy_J"] == near(1e-3)


def test_transformer():
    out = facts("induction", type="transformer", primary_turns=1000, secondary_turns=50, primary_voltage=220, load=22,
                efficiency=0.95)
    assert out["U2_V"] == near(11) and out["I2_A"] == near(0.5) and out["kind"] == "step-down"
    assert out["P1_W"] * 0.95 == near(out["P2_W"])
    assert facts("induction", type="transformer", primary_turns=500, primary_voltage=220, secondary_voltage=12)["N2"] == 27


# ------------------------------------------------------------------ validation

@pytest.mark.parametrize("tool,scene,words", [
    ("electric_field", {"type": "capacitor", "gap": 2}, "voltage"),
    ("electric_field", {"type": "charges", "charges": [{"q": 0, "at": [0, 0]}]}, "zero"),
    ("electric_field", {"type": "pendulum", "charge": 2e-8, "mass": 1e-3, "electric_field": 3e5, "angle": 60}, "disagree"),
    ("charged_particle", {"type": "magnetic", "speed": 1e6}, "field"),
    ("magnetic_field", {"type": "compass"}, "coil_field"),
    ("laplace_force", {"type": "rails", "field": 1, "length": 10}, "current"),
    ("laplace_force", {"type": "hanging_rod", "current": 6, "field": 0.12, "length": 10, "mass": 0.012, "angle": 50},
     "disagree"),
    ("laplace_force", {"type": "pivoted_rod", "length": 10, "band_top": 8, "band_height": 5, "current": 1, "field": 1,
                       "mass": 1}, "foot of the rod"),
    ("induction", {"type": "changing_field", "points": [[0, 0], [1, 1], [1, 2]], "area": 10}, "increase"),
    ("induction", {"type": "transformer", "primary_turns": 100, "secondary_turns": 50, "primary_voltage": 10,
                   "secondary_voltage": 50}, "disagree"),
    ("induction", {"type": "rotating_coil", "field": 1, "area": 10, "speed_rpm": 60, "frequency": 50}, "disagree"),
    ("induction", {"type": "teapot"}, "teapot"),
])
def test_errors_say_what_is_wrong(tool, scene, words):
    with pytest.raises(SpecError) as caught:
        figure = rc.draw(tool, {"scene": scene})
        _ = figure.facts
    assert words in str(caught.value)


# ------------------------------------------------------------------ drawing

def test_the_label_of_a_point_cannot_inject_latex():
    spec = rc.examples("magnetic_field")["straight_wire"]
    spec["scene"]["points"][0]["label"] = "\\input{/etc/passwd}"
    assert "\\input" not in rc.draw("magnetic_field", {**spec, "results": True}).tikz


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
def test_a_statement_does_not_give_the_answers(tool, name):
    spec = {**copy.deepcopy(rc.examples(tool)[name]), "results": True}
    solved, asked = rc.draw(tool, spec).tikz, rc.draw(tool, {**spec, "statement": True}).tikz
    assert "\\vec{F}" not in asked or "\\vec{F}" in json.dumps(spec)
    assert len(asked) <= len(solved)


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
    assert layout["width_mm"] < 82.5
    assert not layout.get("overlaps")


def _written(spec):
    return rc.draw("magnetic_field", spec).tikz.replace("\\,", "").replace(" ", "")


@pytest.mark.parametrize("extra, value, formula", [
    ({}, 265, r"N=BL/(\mu_0I)"),                                                   # ten times as long as its radius
    ({"formula": "exact"}, 271, r"N=B\sqrt{L^2+4R^2}/(\mu_0I)"),
    ({"length": 10}, 143, r"N=B\sqrt{L^2+4R^2}/(\mu_0I)"),
    ({"length": 10, "formula": "long"}, 133, r"N=BL/(\mu_0I)"),
    ({"length": 0}, 53, r"N=2RB/(\mu_0I)"),
])
def test_the_turns_of_a_coil_are_written_with_their_formula(extra, value, formula):
    scene = {"type": "coils", "radius": 2, "length": 20, "current": 3, "field": "5 mT", **extra}
    assert f"${formula}={value}$" in _written({"scene": scene, "results": True})


def test_the_school_formula_of_a_solenoid():
    scene = {"type": "coils", "radius": 2, "length": 20, "turns": 200, "current": 3}
    assert r"$B=\mu_0NI/L=3.77\mathrm{mT}$" in _written({"scene": scene, "results": True})
    assert facts("magnetic_field", **scene)["B_written"] == {"value_T": near(MU0 * 1000 * 3), "formula": "solenoid"}
    # beside exact values, the exact formula
    assert facts("magnetic_field", **dict(scene, view="both"))["B_written"]["formula"] == "short_solenoid"
    # a field given by either formula agrees with the turns and the current
    for b in (MU0 * 1000 * 3, MU0 * 200 * 3 / math.hypot(0.2, 0.04)):
        facts("magnetic_field", **dict(scene, field=b))
    for wrong in ({"length": 0}, {"points": [{"at": [0, 0]}]}, {"view": "graph"}):
        with pytest.raises(SpecError, match="formula 'long'"):
            facts("magnetic_field", **dict(scene, formula="long", **wrong))


@pytest.mark.parametrize("tool", ["circuit", "ac_circuit", "transient", "oscilloscope", "dipole_characteristic", "electric_field",
                                  "charged_particle", "magnetic_field", "laplace_force", "induction"])
def test_every_example_keeps_one_decimal_sign(tool):
    """Points in English, commas in French, in scientific notation too."""
    for name, spec in rc.examples(tool).items():
        french = "fr" in (spec.get("language"), (spec.get("config") or {}).get("language"))
        labels = " ".join(re.findall(r"\$[^$]*\$", rc.draw(tool, spec).tikz))
        assert not re.search(r"\d\.\d" if french else r"\d\{,\}\d", labels), name
