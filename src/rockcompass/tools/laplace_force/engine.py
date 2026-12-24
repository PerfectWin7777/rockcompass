"""Computations of the ``laplace_force`` tool: F = I L x B.

Axes of the figures: x to the right, y up the page, z towards the reader. SI units.
"""

import math
from typing import Any, Dict, Optional

from ...errors import SpecError
from .._physics import LENGTH, MU_0, require, sig
from . import schema as s


def _force(*factors: Optional[float]) -> Optional[float]:
    return math.prod(factors) if None not in factors else None


def rails(spec: s.LaplaceForceSpec) -> Dict[str, Any]:
    sc: s.RailsScene = spec.scene
    f = LENGTH[sc.length_unit]
    current = sc.current
    if current is None and sc.emf is not None and sc.resistance is not None:
        current = sc.emf / sc.resistance
    L = sc.length * f if sc.length is not None else None
    F = _force(current, sc.field, L)
    require(spec.qualitative, field=sc.field, length=sc.length, **{"current (or emf and resistance)": current})
    # with B towards the reader, the force is the current turned a quarter clockwise
    flow = sc.current_direction or "down"
    push = {"up": "right", "right": "down", "down": "left", "left": "up"}[flow]
    if sc.direction == "in":
        push = {"right": "left", "left": "right", "up": "down", "down": "up"}[push]
    facts: Dict[str, Any] = {"scene": "rails", "force_direction": push,
                             "formulas": {"force": "F = I L B", "motion": "m a = F - f", "speed": "v = sqrt(2 a x)",
                                          "work": "W = F x"}}
    out: Dict[str, Any] = {"current_direction": flow, "F": F, "I": current, "a": None, "v": None, "facts": facts}
    if F is not None and not spec.qualitative:
        facts.update({"current_A": sig(current), "force_N": sig(F)})
        if sc.distance is not None:
            facts["work_J"] = sig(F * sc.distance * f)
        if sc.mass is not None:
            net = F - sc.friction
            facts["moves"] = net > 0
            if net > 0:
                a = out["a"] = net / sc.mass
                facts["acceleration_m_per_s2"] = sig(a)
                if sc.distance is not None:
                    x = sc.distance * f
                    out["v"] = math.sqrt(2 * a * x)
                    facts.update({"final_speed_m_per_s": sig(out["v"]), "time_s": sig(math.sqrt(2 * x / a))})
    return out


def inclined_rails(spec: s.LaplaceForceSpec) -> Dict[str, Any]:
    """Equilibrium without friction; the one missing among I, B, L and m is computed."""
    sc: s.InclinedRailsScene = spec.scene
    f = LENGTH[sc.length_unit]
    a = math.radians(sc.angle)
    k = math.tan(a) if sc.field_orientation == "vertical" else math.sin(a)      # F = k m g
    values = {"current": sc.current, "field": sc.field, "length": sc.length * f if sc.length else None, "mass": sc.mass}
    missing = [n for n, v in values.items() if v is None]
    computed, balanced = None, True
    if len(missing) == 1:
        name = computed = missing[0]
        if name == "mass":
            values["mass"] = values["current"] * values["field"] * values["length"] / (k * sc.g)
        else:
            others = math.prod(v for n, v in values.items() if n not in ("mass", name))
            values[name] = k * values["mass"] * sc.g / others
    elif missing and not spec.qualitative:
        require(False, **{n: None for n in missing[1:]})
    facts: Dict[str, Any] = {"scene": "inclined_rails", "angle_deg": sc.angle,
                             "formulas": {"equilibrium": "P + R + F = 0",
                                          "force": "I L B = m g tan(alpha)" if sc.field_orientation == "vertical"
                                          else "I L B = m g sin(alpha)"}}
    out: Dict[str, Any] = {"values": values, "computed": computed, "k": k, "facts": facts, "F": None}
    if None not in values.values():
        P = values["mass"] * sc.g
        F = values["current"] * values["field"] * values["length"]
        need = k * P
        balanced = abs(F / need - 1) < 0.02
        R = P * math.cos(a) + (F * math.sin(a) if sc.field_orientation == "vertical" else 0.0)
        out.update(P=P, F=F, R=R)
        if not spec.qualitative:
            facts.update({"weight_N": sig(P), "force_N": sig(F), "force_for_equilibrium_N": sig(need),
                          "reaction_N": sig(R), "in_equilibrium": balanced})
            if not balanced:
                up = F * (math.cos(a) if sc.field_orientation == "vertical" else 1.0) - P * math.sin(a)
                facts["slides"] = "up" if up > 0 else "down"
            if computed:
                facts["computed"] = {computed: sig(values[computed] / (f if computed == "length" else 1))}
    out["balanced"] = balanced
    return out


def hanging_rod(spec: s.LaplaceForceSpec) -> Dict[str, Any]:
    """tan(angle) = I L B / (m g)."""
    sc: s.HangingRodScene = spec.scene
    f = LENGTH[sc.length_unit]
    values = {"current": sc.current, "field": sc.field, "length": sc.length * f if sc.length else None, "mass": sc.mass}
    missing = [n for n, v in values.items() if v is None]
    angle, computed = sc.angle, None
    if not missing:
        found = math.degrees(math.atan(values["current"] * values["field"] * values["length"] / (values["mass"] * sc.g)))
        if angle is not None and abs(found - angle) > 0.5 and not spec.qualitative:
            raise SpecError(f"The data disagree: current, field, length and mass give {found:.1f} degrees, not "
                            f"{angle:g}. Leave out one of them and it will be computed.")
        if angle is None:
            angle, computed = found, "angle"
    elif len(missing) == 1 and angle is not None:
        computed = missing[0]
        t = math.tan(math.radians(angle))
        if computed == "mass":
            values["mass"] = values["current"] * values["field"] * values["length"] / (t * sc.g)
        else:
            values[computed] = t * values["mass"] * sc.g / math.prod(v for n, v in values.items()
                                                                     if n not in ("mass", computed))
    elif not spec.qualitative:
        require(False, **({n: None for n in missing} if angle is None else {n: None for n in missing[1:]}))
    # current along z, B along y: z x y = -x
    way = -(1 if sc.current_direction == "out" else -1) * (1 if sc.field_direction == "up" else -1)
    facts: Dict[str, Any] = {"scene": "hanging_rod", "leans_to": "right" if way > 0 else "left",
                             "formulas": {"equilibrium": "P + T + F = 0", "angle": "tan(alpha) = I L B / (m g)"}}
    out: Dict[str, Any] = {"way": way, "angle": angle if angle is not None else 25.0, "values": values,
                           "computed": computed, "facts": facts, "F": None, "P": None}
    if None not in values.values() and not spec.qualitative:
        P, F = values["mass"] * sc.g, values["current"] * values["field"] * values["length"]
        out.update(P=P, F=F)
        facts.update({"angle_deg": sig(angle), "weight_N": sig(P), "force_N": sig(F),
                      "total_tension_N": sig(math.hypot(P, F))})
        if computed and computed != "angle":
            facts["computed"] = {computed: sig(values[computed] / (f if computed == "length" else 1))}
    return out


def pivoted_rod(spec: s.LaplaceForceSpec) -> Dict[str, Any]:
    """Moments about O: F OM = m g (L/2) sin(angle), F at right angles to the rod.

    In a horizontal band, a rod that leans by ``a`` has a longer part in the
    field: both that part and its distance to O are divided by cos(a).
    """
    sc: s.PivotedRodScene = spec.scene
    f = LENGTH[sc.length_unit]
    L = (sc.length if sc.length is not None else 25.0) * f
    top = (sc.band_top if sc.band_top is not None else 0.44 * L / f) * f
    height = (sc.band_height if sc.band_height is not None else 0.26 * L / f) * f
    if top + height > L * 1.0001:
        raise SpecError("the field band goes below the foot of the rod: band_top + band_height is larger than length")
    # current along -y (down), B along z: -y x z = -x
    way = (-1 if sc.current_direction == "down" else 1) * (1 if sc.direction == "out" else -1)
    angle = None
    facts: Dict[str, Any] = {"scene": "pivoted_rod", "leans_to": "right" if way > 0 else "left",
                             "formulas": {"force": "F = I l B, l the part of the rod in the field",
                                          "moments": "F OM = m g (L/2) sin(alpha)"}}
    out: Dict[str, Any] = {"L": L / f, "top": top / f, "height": height / f, "way": way, "facts": facts, "F": None}
    require(spec.qualitative, length=sc.length, band_height=sc.band_height, current=sc.current, field=sc.field,
            mass=sc.mass)
    if None not in (sc.current, sc.field, sc.mass, sc.length, sc.band_height):
        P = sc.mass * sc.g

        def excess(a: float) -> float:
            c = math.cos(a)
            return sc.current * sc.field * height / c * (top + height / 2) / c - P * L / 2 * math.sin(a)

        lo, hi = 0.0, math.radians(80)
        if excess(hi) > 0 and excess(math.radians(45)) > 0:
            raise SpecError("the Laplace force is too large for an equilibrium: the rod leaves the field band")
        steps = [math.radians(t / 10) for t in range(0, 801)]
        for a, b in zip(steps, steps[1:]):
            if excess(a) >= 0 > excess(b):
                lo, hi = a, b
                break
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if excess(m) > 0 else (lo, m)
        angle = math.degrees((lo + hi) / 2)
        c = math.cos(math.radians(angle))
        F = sc.current * sc.field * height / c
        out.update(F=F, P=P)
        if not spec.qualitative:
            small = sc.current * sc.field * height * (top + height / 2) / (P * L / 2)
            facts.update({"force_N": sig(F), "weight_N": sig(P), "angle_deg": sig(angle),
                          "small_angle_estimate_deg": sig(math.degrees(math.asin(min(1.0, small)))),
                          "length_in_field": sig(height / c / f), "OM": sig((top + height / 2) / c / f)})
    out["angle"] = angle if angle is not None else 15.0
    return out


def barlow_wheel(spec: s.LaplaceForceSpec) -> Dict[str, Any]:
    sc: s.BarlowScene = spec.scene
    f = LENGTH[sc.length_unit]
    require(spec.qualitative, current=sc.current, field=sc.field, radius=sc.radius)
    # current along -y: -y x z = -x; a force to the left at the bottom turns the wheel clockwise
    way = (-1 if sc.current_direction == "down" else 1) * (1 if sc.direction == "out" else -1)
    facts: Dict[str, Any] = {"scene": "barlow_wheel", "force_direction": "right" if way > 0 else "left",
                             "turns": "counterclockwise" if way > 0 else "clockwise",
                             "formulas": {"force": "F = I R B, at the middle of the radius", "moment": "M = I B R^2 / 2",
                                          "power": "P = M omega", "emf": "e = B omega R^2 / 2"}}
    out: Dict[str, Any] = {"way": way, "F": None, "M": None, "P": None, "facts": facts}
    if None not in (sc.current, sc.field, sc.radius) and not spec.qualitative:
        R = sc.radius * f
        F, M = sc.current * R * sc.field, sc.current * sc.field * R * R / 2
        out.update(F=F, M=M)
        facts.update({"force_N": sig(F), "moment_N_m": sig(M)})
        if sc.speed_rpm is not None:
            w = 2 * math.pi * sc.speed_rpm / 60
            out["P"] = M * w
            facts.update({"power_W": sig(M * w), "back_emf_V": sig(sc.field * w * R * R / 2)})
    return out


def coil(spec: s.LaplaceForceSpec) -> Dict[str, Any]:
    sc: s.CoilScene = spec.scene
    f = LENGTH[sc.length_unit]
    require(spec.qualitative, current=sc.current, field=sc.field, height=sc.height, coil_width=sc.coil_width)
    facts: Dict[str, Any] = {
        "scene": "coil", "turns": sc.turns,
        "formulas": {"force": "F = N I a B on each side", "moment": "M = N I S B sin(theta)" if not sc.radial_field
                     else "M = N I S B, whatever the angle",
                     **({"equilibrium": "N I S B = C alpha"} if sc.radial_field else
                        {"stable_equilibrium": "theta = 0: the flux through the coil is largest"})}}
    out: Dict[str, Any] = {"F": None, "M": None, "alpha": None, "facts": facts}
    if None not in (sc.current, sc.field, sc.height, sc.coil_width) and not spec.qualitative:
        S = sc.height * sc.coil_width * f * f
        F = sc.turns * sc.current * sc.height * f * sc.field
        M = sc.turns * sc.current * S * sc.field * (1.0 if sc.radial_field else math.sin(math.radians(sc.angle)))
        out.update(F=F, M=M, S=S)
        facts.update({"area_m2": sig(S), "force_N": sig(F), "moment_N_m": sig(M),
                      "magnetic_moment_A_m2": sig(sc.turns * sc.current * S),
                      "largest_moment_N_m": sig(sc.turns * sc.current * S * sc.field)})
        if not sc.radial_field:
            facts["flux_Wb"] = sig(sc.turns * sc.field * S * math.cos(math.radians(sc.angle)))
        if sc.torsion_constant is not None and sc.radial_field:
            alpha = M / sc.torsion_constant
            out["alpha"] = math.degrees(alpha)
            facts.update({"deviation_deg": sig(math.degrees(alpha)),
                          "sensitivity_rad_per_A": sig(alpha / sc.current)})
    return out


def balance(spec: s.LaplaceForceSpec) -> Dict[str, Any]:
    """Moments: I L B d = m g d'."""
    sc: s.BalanceScene = spec.scene
    f = LENGTH[sc.length_unit]
    values = {"current": sc.current, "field": sc.field, "length": sc.length * f if sc.length else None, "mass": sc.mass}
    missing = [n for n, v in values.items() if v is None]
    computed = None
    k = sc.arm_mass / sc.arm_field
    if len(missing) == 1:
        computed = missing[0]
        if computed == "mass":
            values["mass"] = values["current"] * values["field"] * values["length"] / (k * sc.g)
        else:
            values[computed] = k * values["mass"] * sc.g / math.prod(v for n, v in values.items()
                                                                     if n not in ("mass", computed))
    elif missing and not spec.qualitative:
        require(False, **{n: None for n in missing[1:]})
    # the force on the conductor points down: the current that gives it, with B along z
    current_way = "left" if sc.direction == "in" else "right"        # x x z = -y: to the right when B points out
    facts: Dict[str, Any] = {"scene": "balance", "current_in_the_conductor": current_way, "force_direction": "down",
                             "formulas": {"equilibrium": "I L B d1 = m g d2"}}
    out: Dict[str, Any] = {"values": values, "computed": computed, "current_way": current_way, "facts": facts,
                           "F": None, "P": None}
    if None not in values.values() and not spec.qualitative:
        F, P = values["current"] * values["field"] * values["length"], values["mass"] * sc.g
        out.update(F=F, P=P)
        facts.update({"force_N": sig(F), "weight_N": sig(P),
                      "in_equilibrium": abs(F * sc.arm_field - P * sc.arm_mass) < 0.02 * P * sc.arm_mass})
        if computed:
            facts["computed"] = {computed: sig(values[computed] / (f if computed == "length" else 1))}
    return out


def parallel_conductors(spec: s.LaplaceForceSpec) -> Dict[str, Any]:
    sc: s.ConductorsScene = spec.scene
    f = LENGTH[sc.length_unit]
    require(spec.qualitative, current_1=sc.current_1, current_2=sc.current_2, distance=sc.distance)
    facts: Dict[str, Any] = {"scene": "parallel_conductors",
                             "kind": "attraction" if sc.same_direction else "repulsion",
                             "formulas": {"field": "B1 = mu0 I1 / (2 pi d)", "force": "F = mu0 I1 I2 L / (2 pi d)"}}
    out: Dict[str, Any] = {"F": None, "B1": None, "facts": facts}
    if None not in (sc.current_1, sc.current_2, sc.distance) and not spec.qualitative:
        d = sc.distance * f
        L = sc.length * f if sc.length is not None else 1.0
        B1 = MU_0 * sc.current_1 / (2 * math.pi * d)
        F = B1 * sc.current_2 * L
        out.update(F=F, B1=B1)
        facts.update({"field_of_1_on_2_T": sig(B1), "field_of_2_on_1_T": sig(MU_0 * sc.current_2 / (2 * math.pi * d)),
                      "force_N": sig(F), "force_per_metre_N": sig(F / L)})
    return out
