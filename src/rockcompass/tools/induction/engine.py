"""Computations of the ``induction`` tool: e = -d(flux)/dt. SI units inside."""

import math
from typing import Any, Dict, List, Tuple

from ...errors import SpecError
from .._physics import LENGTH, require, sig
from . import schema as s

AREA = {"m2": 1.0, "cm2": 1e-4, "mm2": 1e-6}
TIME = {"s": 1.0, "ms": 1e-3, "us": 1e-6}


def moving_rod(spec: s.InductionSpec) -> Dict[str, Any]:
    sc: s.MovingRodScene = spec.scene
    f = LENGTH[sc.length_unit]
    L = sc.length * f if sc.length is not None else None
    B, v, R = sc.field, sc.speed, sc.resistance
    require(spec.qualitative, field=B, length=L, **{"speed (or pulling_force)": v or sc.pulling_force})
    if v is None and sc.pulling_force is not None and B and L:
        require(spec.qualitative, resistance=R)
        if sc.open_circuit:
            raise SpecError("without a current nothing holds the rod back: give the speed instead of pulling_force")
        if R:
            v = sc.pulling_force * R / (B * L) ** 2
    # the current flows along v x B in the rod: x cross z = -y
    way = 1 if sc.motion == "right" else -1
    rod = -way * (1 if sc.direction == "out" else -1)        # +1: up
    facts: Dict[str, Any] = {
        "scene": "moving_rod", "current_in_the_rod": "up" if rod > 0 else "down",
        "loop_current": "clockwise" if rod * 1 < 0 else "counterclockwise",
        "force_direction": "left" if way > 0 else "right",
        "formulas": {"emf": "|e| = B L v", "current": "I = |e| / R", "force": "F = I L B = B^2 L^2 v / R",
                     "power": "P = |e| I = F v"}}
    out: Dict[str, Any] = {"way": way, "rod": rod, "v": v, "e": None, "I": None, "F": None, "P": None, "facts": facts}
    if None not in (B, L, v) and not spec.qualitative:
        out["e"] = e = B * L * v
        facts.update({"speed_m_per_s": sig(v), "emf_V": sig(e)})
        if R is not None and not sc.open_circuit:
            i = e / R
            out.update(I=i, F=i * L * B, P=e * i)
            facts.update({"current_A": sig(i), "force_N": sig(i * L * B), "power_W": sig(e * i)})
            if sc.mass is not None:
                facts["time_constant_s"] = sig(sc.mass * R / (B * L) ** 2)
    if sc.open_circuit:
        facts["positive_end"] = "top" if rod > 0 else "bottom"
        facts.pop("force_direction")
    return out


def magnet_coil(spec: s.InductionSpec) -> Dict[str, Any]:
    """The magnet comes from the left. Lenz: the near face repels it when it comes, holds it back when it goes."""
    sc: s.MagnetCoilScene = spec.scene
    face = None
    if sc.motion == "towards":
        face = sc.pole
    elif sc.motion == "away":
        face = "S" if sc.pole == "N" else "N"
    # inside the coil the induced field goes to its north face; about +x the front of the coil carries the current down
    front = None if face is None else ("up" if face == "N" else "down")
    facts: Dict[str, Any] = {
        "scene": "magnet_coil", "face_near_the_magnet": face,
        "effect": {"towards": "the coil repels the magnet", "away": "the coil attracts the magnet",
                   "still": "no current"}[sc.motion],
        "current_on_the_front_of_the_coil": front, "formulas": {"emf": "e = -N dPhi/dt"}}
    out: Dict[str, Any] = {"face": face, "front": front, "e": None, "I": None, "facts": facts}
    if sc.flux_change is not None and sc.duration is not None and not spec.qualitative and sc.motion != "still":
        out["e"] = e = (sc.turns or 1) * abs(sc.flux_change) / sc.duration
        facts["mean_emf_V"] = sig(e)
        if sc.resistance is not None:
            out["I"] = e / sc.resistance
            facts["mean_current_A"] = sig(e / sc.resistance)
    return out


Points = List[Tuple[float, float]]


def moving_loop(spec: s.InductionSpec) -> Dict[str, Any]:
    """Counterclockwise is the positive way round (the normal towards the reader). The front edge enters at t = 0."""
    sc: s.MovingLoopScene = spec.scene
    f = LENGTH[sc.length_unit]
    a, b, D = sc.loop_width * f, sc.loop_height * f, sc.region * f
    require(spec.qualitative, field=sc.field, speed=sc.speed)
    B = (sc.field or 1.0) * (1 if sc.direction == "out" else -1)
    v = sc.speed or 1.0
    peak = sc.turns * B * b * min(a, D)
    e = sc.turns * B * b * v
    t1, t2, t3 = min(a, D) / v, max(a, D) / v, (a + D) / v
    margin = 0.18 * t3
    flux: Points = [(-margin, 0.0), (0.0, 0.0), (t1, peak), (t2, peak), (t3, 0.0), (t3 + margin, 0.0)]
    emf: Points = [(-margin, 0.0), (0.0, 0.0), (0.0, -e), (t1, -e), (t1, 0.0), (t2, 0.0), (t2, e), (t3, e), (t3, 0.0),
                   (t3 + margin, 0.0)]
    entering = "clockwise" if B > 0 else "counterclockwise"
    facts: Dict[str, Any] = {
        "scene": "moving_loop", "positive_way": "counterclockwise", "current_while_entering": entering,
        "current_while_leaving": "counterclockwise" if entering == "clockwise" else "clockwise",
        "formulas": {"flux": "Phi = N B b x", "emf": "|e| = N B b v", "force": "F = N I b B, against the motion"}}
    out: Dict[str, Any] = {"flux": flux, "emf": emf, "entering": entering, "I": None, "F": None, "e": abs(e),
                           "peak": abs(peak), "facts": facts, "times": (t1, t2, t3)}
    if not spec.qualitative:
        facts.update({"largest_flux_Wb": sig(abs(peak)), "emf_V": sig(abs(e)),
                      "times_s": {"fully_in": sig(t1), "starts_to_leave": sig(t2), "out": sig(t3)}})
        if a > D:
            facts["note"] = "the frame is wider than the region: its flux is constant while it covers it"
        if sc.resistance is not None:
            i = abs(e) / sc.resistance
            F = sc.turns * i * b * abs(B)
            out.update(I=i, F=F)
            facts.update({"current_A": sig(i), "force_N": sig(F), "energy_J": sig(abs(e) * i * 2 * t1)})
    return out


def rotating_coil(spec: s.InductionSpec) -> Dict[str, Any]:
    sc: s.RotatingCoilScene = spec.scene
    freq = sc.frequency if sc.frequency is not None else sc.speed_rpm / 60 if sc.speed_rpm is not None else None
    if sc.frequency is not None and sc.speed_rpm is not None and abs(sc.speed_rpm / 60 - sc.frequency) > 0.01 * sc.frequency:
        raise SpecError("speed_rpm / 60 and frequency disagree: give only one of them")
    require(spec.qualitative, field=sc.field, area=sc.area, **{"speed_rpm (or frequency)": freq})
    S = (sc.area or 100.0) * AREA[sc.area_unit]
    B, fr = sc.field or 1.0, freq or 1.0
    w = 2 * math.pi * fr
    flux, peak = sc.turns * B * S, sc.turns * B * S * w
    facts: Dict[str, Any] = {"scene": "rotating_coil",
                             "formulas": {"flux": "Phi = N B S cos(omega t + phi0)",
                                          "emf": "e = N B S omega sin(omega t + phi0)", "peak": "Em = N B S omega",
                                          "rms": "E = Em / sqrt(2)"}}
    out: Dict[str, Any] = {"w": w, "f": fr, "flux": flux, "peak": peak, "phase": math.radians(sc.initial_angle),
                           "I": None, "facts": facts}
    if not spec.qualitative:
        facts.update({"omega_rad_per_s": sig(w), "frequency_Hz": sig(fr), "period_s": sig(1 / fr),
                      "largest_flux_Wb": sig(flux), "peak_emf_V": sig(peak), "rms_emf_V": sig(peak / math.sqrt(2))})
        if sc.resistance is not None:
            i = peak / math.sqrt(2) / sc.resistance
            out["I"] = i
            facts.update({"rms_current_A": sig(i), "mean_power_W": sig(sc.resistance * i * i)})
    return out


def _checked(points: List[Tuple[float, float]]) -> None:
    times = [t for t, _ in points]
    if any(b <= a for a, b in zip(times, times[1:])):
        raise SpecError("the times of the points must increase: a jump has an infinite emf. Give a short ramp instead.")


def _slopes(points: Points) -> List[Tuple[float, float, float]]:
    return [(a[0], b[0], (b[1] - a[1]) / (b[0] - a[0])) for a, b in zip(points, points[1:])]


def steps(pieces: List[Tuple[float, float, float]]) -> Points:
    out: Points = []
    for a, b, y in pieces:
        out += [(a, y), (b, y)]
    return out


def changing_field(spec: s.InductionSpec) -> Dict[str, Any]:
    sc: s.ChangingFieldScene = spec.scene
    _checked(sc.points)
    ft, fb = TIME[sc.time_unit], 1.0 if sc.field_unit == "T" or sc.quantity == "flux" else 1e-3
    points = [(t * ft, y * fb) for t, y in sc.points]
    if sc.quantity == "flux":
        NS = float(sc.turns)
    else:
        NS = sc.turns * sc.area * AREA[sc.area_unit] * math.cos(math.radians(sc.angle))
    pieces = [(a, b, -NS * k) for a, b, k in _slopes(points)]
    facts: Dict[str, Any] = {"scene": "changing_field", "formulas": {"flux": "Phi = N B S cos(theta)",
                                                                     "emf": "e = -N S cos(theta) dB/dt"}}
    out: Dict[str, Any] = {"given": points, "flux": [(t, NS * y) for t, y in points], "emf": steps(pieces),
                           "facts": facts}
    if not spec.qualitative:
        facts["pieces"] = [{"from_s": sig(a), "to_s": sig(b), "emf_V": sig(y),
                            **({"current_A": sig(y / sc.resistance)} if sc.resistance else {})} for a, b, y in pieces]
        facts["largest_flux_Wb"] = sig(max(abs(NS * y) for _, y in points))
    return out


def self_induction(spec: s.InductionSpec) -> Dict[str, Any]:
    sc: s.SelfInductionScene = spec.scene
    _checked(sc.points)
    ft, fi = TIME[sc.time_unit], 1.0 if sc.current_unit == "A" else 1e-3
    points = [(t * ft, y * fi) for t, y in sc.points]
    pieces = [(a, b, -sc.inductance * k) for a, b, k in _slopes(points)]
    if sc.quantity == "emf":
        curve = steps(pieces)
    else:
        curve = []
        for (a, b, y), p, q in zip(pieces, points, points[1:]):
            curve += [(a, sc.resistance * p[1] - y), (b, sc.resistance * q[1] - y)]
    facts: Dict[str, Any] = {"scene": "self_induction", "formulas": {"emf": "e = -L di/dt", "voltage": "u = r i + L di/dt",
                                                                     "energy": "E = L i^2 / 2"}}
    if not spec.qualitative:
        facts["pieces"] = [{"from_s": sig(a), "to_s": sig(b), "emf_V": sig(y)} for a, b, y in pieces]
        facts["largest_energy_J"] = sig(max(0.5 * sc.inductance * y * y for _, y in points))
    return {"given": points, "curve": curve, "facts": facts}


def transformer(spec: s.InductionSpec) -> Dict[str, Any]:
    """U2 / U1 = N2 / N1; the one missing is computed, then the currents."""
    sc: s.TransformerScene = spec.scene
    N1, N2, U1, U2 = sc.primary_turns, sc.secondary_turns, sc.primary_voltage, sc.secondary_voltage
    known = [x is not None for x in (N1, N2, U1, U2)]
    computed = None
    if sum(known) == 3:
        if U2 is None:
            U2, computed = U1 * N2 / N1, "U_2"
        elif U1 is None:
            U1, computed = U2 * N1 / N2, "U_1"
        elif N2 is None:
            N2, computed = round(N1 * U2 / U1), "N_2"
        else:
            N1, computed = round(N2 * U1 / U2), "N_1"
    elif all(known):
        if abs(U2 / U1 / (N2 / N1) - 1) > 0.05 and not spec.qualitative:
            raise SpecError(f"The data disagree: N2/N1 = {N2 / N1:.3g} but U2/U1 = {U2 / U1:.3g}. Leave out one of the "
                            "four and it will be computed.")
    ratio = N2 / N1 if N1 and N2 else U2 / U1 if U1 and U2 else None
    require(spec.qualitative, **{"three of primary_turns, secondary_turns, primary_voltage, secondary_voltage, or two "
                                 "of them that give the ratio": ratio})
    I2 = sc.secondary_current
    if I2 is None and sc.load is not None and U2 is not None:
        I2 = U2 / sc.load
    P2 = U2 * I2 * sc.power_factor if None not in (U2, I2) else None
    P1 = P2 / sc.efficiency if P2 is not None else None
    I1 = P1 / (U1 * sc.power_factor) if None not in (P1, U1) else None
    facts: Dict[str, Any] = {"scene": "transformer",
                             "formulas": {"ratio": "m = N2 / N1 = U2 / U1", "ideal": "I1 / I2 = N2 / N1",
                                          "efficiency": "eta = P2 / P1"}}
    if ratio is not None and not spec.qualitative:
        facts.update({"ratio": sig(ratio), "kind": "step-up" if ratio > 1 else "step-down" if ratio < 1 else "isolating"})
        for name, x in (("N1", N1), ("N2", N2), ("U1_V", U1), ("U2_V", U2), ("I1_A", I1), ("I2_A", I2), ("P1_W", P1),
                        ("P2_W", P2)):
            if x is not None:
                facts[name] = x if name in ("N1", "N2") else sig(x)
    return {"N1": N1, "N2": N2, "U1": U1, "U2": U2, "I1": I1, "I2": I2, "P1": P1, "P2": P2, "ratio": ratio,
            "computed": computed, "facts": facts}
