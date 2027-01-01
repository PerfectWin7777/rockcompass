"""Computations of the ``charged_particle`` tool: Newton's law with the Lorentz force, not relativistic.

x is along the entrance velocity, y up the page, z towards the reader. SI
units inside; lengths returned for the drawing are in the scene's unit.
"""

import math
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from ...errors import SpecError
from .._physics import C_LIGHT, E_CHARGE, LENGTH, Particle, require, sig
from . import schema as s

Point = Tuple[float, float]


def speed_of(p: Particle, speed: Optional[float], voltage: Optional[float]) -> Optional[float]:
    if speed is not None:
        return speed
    if voltage is not None:
        return math.sqrt(2 * abs(p.q) * voltage / p.m)
    return None


def particle_facts(p: Particle, v: Optional[float]) -> Dict[str, Any]:
    out: Dict[str, Any] = {"particle": p.symbol, "charge_C": sig(p.q), "mass_kg": sig(p.m)}
    if v is not None:
        ek = 0.5 * p.m * v * v
        out.update({"speed_m_per_s": sig(v), "kinetic_energy_J": sig(ek), "kinetic_energy_eV": sig(ek / E_CHARGE)})
        if v > 0.1 * C_LIGHT:
            out["relativity_note"] = (f"v is {100 * v / C_LIGHT:.0f} % of the speed of light: the classical formulas "
                                      "used here are only approximate.")
    return out


def rk4(acceleration: Any, pos: np.ndarray, vel: np.ndarray, dt: float) -> Tuple[np.ndarray, np.ndarray]:
    k1v, k1x = acceleration(vel), vel
    k2v, k2x = acceleration(vel + 0.5 * dt * k1v), vel + 0.5 * dt * k1v
    k3v, k3x = acceleration(vel + 0.5 * dt * k2v), vel + 0.5 * dt * k2v
    k4v, k4x = acceleration(vel + dt * k3v), vel + dt * k3v
    return pos + dt * (k1x + 2 * k2x + 2 * k3x + k4x) / 6, vel + dt * (k1v + 2 * k2v + 2 * k3v + k4v) / 6


# -- electric deflection ----------------------------------------------------------------------

def deflection(spec: s.ChargedParticleSpec) -> Dict[str, Any]:
    sc: s.DeflectionScene = spec.scene
    p, f, ql = sc.particle, LENGTH[sc.length_unit], spec.qualitative
    v0 = speed_of(p, sc.speed, sc.accelerating_voltage)
    require(ql, voltage=sc.voltage, gap=sc.gap, length=sc.length, **{"speed (or accelerating_voltage)": v0})
    gap = sc.gap if sc.gap is not None else 3.0
    length = sc.length if sc.length is not None else 7.0
    asked = spec.qualitative and "deflections" in sc.show.model_fields_set and sc.show.deflections
    has_screen = sc.screen if sc.screen is not None else sc.screen_distance is not None or asked
    D = sc.screen_distance if sc.screen_distance is not None else (0.9 * length if has_screen else None)
    up = 1.0 if (p.q > 0) == (sc.positive_plate == "bottom") else -1.0   # towards the plate of the other sign
    complete = None not in (sc.voltage, sc.gap, sc.length, v0)
    if complete and not ql:
        E = sc.voltage / (gap * f)
        a = up * abs(p.q) * E / p.m
        k = a * f / (2 * v0 ** 2)            # y = k x^2, in the length unit
    else:
        E, a = None, None
        k = up * 0.3 * gap / length ** 2     # leaves the plates at 60 % of the half gap
    hit = math.sqrt(gap / 2 / abs(k))
    hits = hit < length * (1 - 1e-9)
    end = hit if hits else length
    y1, slope = k * end ** 2, 2 * k * end
    facts: Dict[str, Any] = {"scene": "deflection", "length_unit": sc.length_unit,
                             "force_towards": "top plate" if up > 0 else "bottom plate",
                             "path": "parabola between the plates, straight line after",
                             "formulas": {"field": "E = U / d", "acceleration": "a = |q| U / (m d)",
                                          "trajectory": "y = |q| U x^2 / (2 m d v0^2)",
                                          "exit_deflection": "y_S = |q| U L^2 / (2 m d v0^2)",
                                          "exit_angle": "tan(alpha) = |q| U L / (m d v0^2)",
                                          "screen_deflection": "Y = |q| U L (L/2 + D) / (m d v0^2)",
                                          "speed": "v0 = sqrt(2 |q| U0 / m)"}}
    out = {"gap": gap, "length": length, "D": D, "up": up, "k": k, "hits": hits, "end": end, "y1": y1, "slope": slope,
           "alpha": math.degrees(math.atan(slope)), "Y": None, "v0": v0, "E": E, "a": a, "facts": facts}
    if D is not None and not hits:
        out["Y"] = y1 + D * slope
    if E is not None:
        t = end * f / v0
        vy = a * t
        facts.update(particle_facts(p, v0))
        facts.update({"field_V_per_m": sig(E), "force_N": sig(abs(p.q) * E), "acceleration_m_per_s2": sig(abs(a)),
                      "force_to_weight": sig(abs(p.q) * E / (p.m * 9.81)), "hits_plate": hits,
                      "time_between_plates_s": sig(t)})
        if hits:
            facts.update({"impact_x": sig(end), "smallest_speed_to_get_out_m_per_s": sig(
                math.sqrt(abs(a) * (length * f) ** 2 / (gap * f)))})
        else:
            facts.update({"exit_deflection": sig(abs(y1)), "exit_angle_deg": sig(abs(out["alpha"])),
                          "exit_vy_m_per_s": sig(abs(vy)), "exit_speed_m_per_s": sig(math.hypot(v0, vy)),
                          "energy_gained_J": sig(abs(p.q) * E * abs(y1) * f),
                          "largest_voltage_to_get_out_V": sig(sc.voltage * gap / 2 / abs(y1))})
            out["v1"] = math.hypot(v0, vy)
            if out["Y"] is not None:
                facts.update({"screen_deflection": sig(abs(out["Y"])),
                              "deflection_per_volt": sig(abs(out["Y"]) / sc.voltage)})
    return out


# -- circle in a magnetic field ----------------------------------------------------------------

def magnetic(spec: s.ChargedParticleSpec) -> Dict[str, Any]:
    sc: s.MagneticScene = spec.scene
    p, f, ql = sc.particle, LENGTH[sc.length_unit], spec.qualitative
    v, B = speed_of(p, sc.speed, sc.accelerating_voltage), sc.field
    computed = []
    if sc.radius is not None:
        if v is None and B is not None:
            v = abs(p.q) * B * sc.radius * f / p.m
            computed.append("speed")
        elif B is None and v is not None:
            B = p.m * v / (abs(p.q) * sc.radius * f)
            computed.append("field")
    if not ql:
        require(False, field=B, **{"speed (or accelerating_voltage, or radius)": v})
    if v is not None and B is not None and not (ql and sc.region != "strip"):
        R = p.m * v / (abs(p.q) * B) / f
        if sc.radius is not None and not computed and abs(R / sc.radius - 1) > 0.02:
            raise SpecError(f"The data disagree: the speed and the field give a radius of {R:.3g} {sc.length_unit}, not "
                            f"{sc.radius:g}. Leave out one of the three.")
    else:
        R = 3.0 if sc.strip_width is None else 2.2 * sc.strip_width
    # F = q v x B: with v along +x and B along +z (out), v x B points to -y
    turn = -1.0 if (p.q > 0) == (sc.direction == "out") else 1.0     # +1: counterclockwise, the centre is above
    half = sc.region == "half_plane" or (sc.region == "strip" and sc.strip_width >= R)
    if sc.region == "plane":
        total = 2 * math.pi
    elif half:
        total = math.pi
    else:
        total = math.asin(sc.strip_width / R)
    facts: Dict[str, Any] = {
        "scene": "magnetic", "length_unit": sc.length_unit, "region": sc.region,
        "rotation": "counterclockwise" if turn > 0 else "clockwise",
        "path": {"plane": "full circle"}.get(sc.region, "half circle" if half else "arc of circle"),
        "formulas": {"force": "F = |q| v B, towards the centre", "radius": "R = m v / (|q| B)",
                     "period": "T = 2 pi m / (|q| B)", "work": "the magnetic force does no work: v stays constant",
                     "deviation": "sin(theta) = l / R"}}
    out = {"R": R, "turn": turn, "total": total, "half": half, "v": v, "B": B, "computed": computed, "Dm": None,
           "facts": facts}
    if sc.region == "strip" and not half and sc.screen_distance is not None:
        x, y = R * math.sin(total), R * (1 - math.cos(total))
        if sc.screen_distance <= x:
            raise SpecError("'screen_distance' is measured from the entrance of the strip: it is larger than its width")
        out["Dm"] = y + (sc.screen_distance - x) * math.tan(total)
    if v is not None and B is not None and not ql:
        T = 2 * math.pi * p.m / (abs(p.q) * B)
        facts.update(particle_facts(p, v))
        facts.update({"field_T": sig(B), "force_N": sig(abs(p.q) * v * B), "radius": sig(R), "period_s": sig(T),
                      "frequency_Hz": sig(1 / T), "time_in_field_s": sig(T * total / (2 * math.pi))})
        if computed:
            facts["computed"] = computed
        if sc.region != "plane":
            facts["deviation_deg"] = sig(math.degrees(total))
        if half:
            facts["exit_distance"] = sig(2 * R)
        if sc.region == "strip":
            facts["largest_speed_for_a_half_turn_m_per_s"] = sig(abs(p.q) * B * sc.strip_width * f / p.m)
        if out["Dm"] is not None:
            facts["screen_deflection"] = sig(out["Dm"])
    return out


# -- mass spectrograph --------------------------------------------------------------------------

def spectrograph(spec: s.ChargedParticleSpec) -> Dict[str, Any]:
    sc: s.SpectrographScene = spec.scene
    f, ql = LENGTH[sc.length_unit], spec.qualitative
    require(ql, field=sc.field, **{"accelerating_voltage (or speed)": sc.accelerating_voltage or sc.speed})
    positive = sc.ions[0].q > 0
    # the ions go down the page: v x B with v = -y and B = +z is along -x, to the left for a positive ion
    out_of_page = sc.direction == "out" if sc.direction else not positive
    side = -1.0 if positive == out_of_page else 1.0
    complete = sc.field is not None and (sc.accelerating_voltage or sc.speed) is not None
    rows: List[Dict[str, Any]] = []
    first = None
    for i, ion in enumerate(sc.ions):
        v = R = None
        if complete:
            v = sc.speed if sc.speed is not None and sc.accelerating_voltage is None else \
                math.sqrt(2 * abs(ion.q) * sc.accelerating_voltage / ion.m)
            R = ion.m * v / (abs(ion.q) * sc.field) / f
        key = math.sqrt(ion.m / abs(ion.q)) if sc.speed is None else ion.m / abs(ion.q)
        first = first or key
        name = ion.symbol if ion.symbol != "q" else f"X_{{{i + 1}}}"
        rows.append({"ion": ion, "name": name, "v": v, "R": R if R is not None else 3.0 * key / first})
    facts: Dict[str, Any] = {
        "scene": "spectrograph", "length_unit": sc.length_unit, "field_direction": "out" if out_of_page else "in",
        "impacts_side": "right" if side > 0 else "left",
        "formulas": {"speed": "v = sqrt(2 |q| U / m)", "radius": "R = (1/B) sqrt(2 m U / |q|)", "impact": "OI = 2 R",
                     "ratio": "R1 / R2 = sqrt(m1 / m2) for the same charge"}}
    if complete and not ql:
        facts["ions"] = [{"ion": r["name"], "mass_kg": sig(r["ion"].m), "charge_C": sig(r["ion"].q),
                          "speed_m_per_s": sig(r["v"]), "radius": sig(r["R"]), "impact_distance": sig(2 * r["R"])}
                         for r in rows]
        order = sorted(rows, key=lambda r: r["R"])
        if len(order) > 1:
            facts["separations"] = [{"between": [a["name"], b["name"]], "distance": sig(2 * (b["R"] - a["R"]))}
                                    for a, b in zip(order, order[1:])]
    return {"rows": rows, "side": side, "out": out_of_page, "facts": facts}


# -- velocity selector ---------------------------------------------------------------------------

def velocity_selector(spec: s.ChargedParticleSpec) -> Dict[str, Any]:
    sc: s.SelectorScene = spec.scene
    p, f, ql = sc.particle, LENGTH[sc.length_unit], spec.qualitative
    E = sc.electric_field
    if E is None and sc.voltage is not None and sc.gap is not None:
        E = sc.voltage / (sc.gap * f)
    require(ql, field=sc.field, **{"electric_field (or voltage and gap)": E})
    gap = sc.gap if sc.gap is not None else 3.0
    length = sc.length if sc.length is not None else 8.0
    ey = -1.0 if sc.positive_plate == "top" else 1.0
    # forces along y: q Ey and -q v Bz; they oppose when Ey and Bz have the same sign
    bz = {"out": 1.0, "in": -1.0}[sc.direction] if sc.direction else ey
    opposed = bz == ey
    exact = E is not None and sc.field is not None
    v_sel = E / sc.field if exact else 1.0
    sign = 1.0 if p.q > 0 else -1.0
    speeds = sc.speeds if sc.speeds and exact else [v_sel * k for k in ((0.6, 1.0, 1.4) if opposed else (1.0,))]
    real = exact and sc.gap is not None and sc.length is not None and sc.speeds is not None and not ql
    rows = []
    for v in speeds:
        if real:                     # the true path, in SI units
            c = p.q / p.m

            def acceleration(w: np.ndarray, c: float = c) -> np.ndarray:
                return c * np.array([w[1] * bz * sc.field, ey * E - w[0] * bz * sc.field])

            pos, vel = np.zeros(2), np.array([v, 0.0])
            omega = abs(c) * sc.field
            dt = min(length * f / v / 400, 0.05 / omega)
            points, hit = [(0.0, 0.0)], None
            for n in range(200000):
                pos, vel = rk4(acceleration, pos, vel, dt)
                if n % 4 == 0:
                    points.append((pos[0] / f, pos[1] / f))
                if abs(pos[1]) >= gap * f / 2:
                    hit = pos[0] / f
                    points.append((hit, math.copysign(gap / 2, pos[1])))
                    break
                if pos[0] >= length * f or pos[0] < 0:
                    points.append((pos[0] / f, pos[1] / f))
                    break
            slope = vel[1] / vel[0] if vel[0] > 0 else 0.0
        else:                        # the right side and a clear size
            net = sign * (ey - v / v_sel * bz)
            bend = 0.0 if abs(net) < 1e-9 else math.copysign(0.36 * gap, net)
            points = [(length * t / 40, bend * (t / 40) ** 2) for t in range(41)]
            slope, hit = 2 * bend / length, None
        rows.append({"v": v, "points": points, "slope": slope, "hit": hit})
    facts: Dict[str, Any] = {
        "scene": "velocity_selector", "length_unit": sc.length_unit, "field_direction": "out" if bz > 0 else "in",
        "forces_opposed": opposed,
        "formulas": {"electric_force": "F_E = |q| E", "magnetic_force": "F_B = |q| v B", "selected_speed": "v = E / B"}}
    if not opposed:
        facts["note"] = "With this direction of B the two forces add up: no speed goes straight. Reverse B."
    if exact and not ql:
        facts.update(particle_facts(p, None))
        facts.update({"electric_field_V_per_m": sig(E), "field_T": sc.field})
        if opposed:
            facts["selected_speed_m_per_s"] = sig(v_sel)
        side = {1: "top", -1: "bottom", 0: "straight"}
        facts["particles"] = [{
            "speed_m_per_s": sig(r["v"]), "electric_force_N": sig(abs(p.q) * E),
            "magnetic_force_N": sig(abs(p.q) * r["v"] * sc.field),
            "bends_towards": side[int(np.sign(round(r["points"][-1][1] / gap, 4)))],
            **({"hits_plate_at": sig(r["hit"])} if r["hit"] is not None else {}),
            **({"exit_deflection": sig(abs(r["points"][-1][1]))} if real and r["hit"] is None else {})} for r in rows]
    return {"gap": gap, "length": length, "E": E, "ey": ey, "bz": bz, "opposed": opposed, "v_sel": v_sel if exact else None,
            "rows": rows, "sign": sign, "facts": facts}


# -- cyclotron ------------------------------------------------------------------------------------

def cyclotron(spec: s.ChargedParticleSpec) -> Dict[str, Any]:
    sc: s.CyclotronScene = spec.scene
    p, f = sc.particle, LENGTH[sc.length_unit]
    require(spec.qualitative, field=sc.field, voltage=sc.voltage, radius=sc.radius)
    halves = int(round(2 * sc.turns))
    # each crossing of the gap adds |q| U, so the radius grows as the square root of their number
    radii = [math.sqrt((n + 1) / halves) for n in range(halves)]
    facts: Dict[str, Any] = {"scene": "cyclotron", "length_unit": sc.length_unit,
                             "formulas": {"frequency": "f = |q| B / (2 pi m), whatever the radius",
                                          "energy_per_crossing": "|q| U", "final_speed": "v = |q| B R / m",
                                          "radius": "R_n is proportional to sqrt(n)"}}
    out: Dict[str, Any] = {"radii": radii, "facts": facts}
    if not spec.qualitative:
        v = abs(p.q) * sc.field * sc.radius * f / p.m
        energy = 0.5 * p.m * v * v
        crossings = energy / (abs(p.q) * sc.voltage)
        freq = abs(p.q) * sc.field / (2 * math.pi * p.m)
        facts.update(particle_facts(p, v))
        facts.update({"frequency_Hz": sig(freq), "final_energy_MeV": sig(energy / E_CHARGE / 1e6),
                      "gap_crossings": math.ceil(crossings - 1e-9), "real_turns": sig(crossings / 2),
                      "drawn_turns": sc.turns})
        out.update({"f": freq, "v": v, "energy": energy, "crossings": crossings})
    return out


# -- Hall effect -----------------------------------------------------------------------------------

def hall(spec: s.ChargedParticleSpec) -> Dict[str, Any]:
    """The magnetic force on the carriers is that on the current: I x B, whatever their sign."""
    sc: s.HallScene = spec.scene
    f = LENGTH[sc.length_unit]
    U, n = sc.hall_voltage, sc.density
    full = None not in (sc.current, sc.field, sc.thickness)
    if full:
        base = sc.current * sc.field / (E_CHARGE * sc.thickness * f)
        if U is None and n is not None:
            U = base / n
        elif n is None and U is not None:
            n = base / U
    require(spec.qualitative, current=sc.current, field=sc.field, thickness=sc.thickness,
            **{"density (or hall_voltage)": n})
    ix = 1.0 if sc.current_direction == "right" else -1.0
    bz = 1.0 if sc.direction == "out" else -1.0
    push = -ix * bz                      # (ix,0,0) x (0,0,bz) = (0, -ix bz, 0)
    electrons = sc.carriers == "electrons"
    top_positive = (push < 0) if electrons else (push > 0)
    facts: Dict[str, Any] = {
        "scene": "hall", "carriers": sc.carriers, "carriers_pushed_to": "top edge" if push > 0 else "bottom edge",
        "positive_edge": "top" if top_positive else "bottom",
        "formulas": {"hall_voltage": "U_H = I B / (n e b), b the thickness along B", "force": "F = e v B",
                     "hall_field": "E_H = v B"}}
    out: Dict[str, Any] = {"push": push, "top_positive": top_positive, "ix": ix, "bz": bz, "U": U, "n": n, "facts": facts}
    if U is not None and n is not None and not spec.qualitative:
        facts.update({"hall_voltage_V": sig(U), "carrier_density_per_m3": sig(n),
                      "hall_coefficient_m3_per_C": sig((-1 if electrons else 1) / (n * E_CHARGE))})
        if sc.width_of_plate is not None:
            section = sc.width_of_plate * f * sc.thickness * f
            v = sc.current / (n * E_CHARGE * section)
            out["v"] = v
            facts.update({"drift_speed_m_per_s": sig(v), "hall_field_V_per_m": sig(U / (sc.width_of_plate * f)),
                          "magnetic_force_N": sig(E_CHARGE * v * sc.field)})
    return out
