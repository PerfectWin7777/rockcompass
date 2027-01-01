"""Computations of the ``transient`` tool. SI units."""

import math
from typing import Any, Callable, Dict, List, Tuple

from ...errors import SpecError
from .._physics import require, sig
from . import schema as s

Curve = Callable[[float], float]


def _voltages_only(sc: Any) -> bool:
    """tau alone is enough for the voltages of an RC circuit: neither R nor C is needed."""
    return (sc.type == "rc" and sc.time_constant is not None and sc.resistance is None and sc.capacitance is None
            and not sc.other_resistances and sc.discharge_resistance is None and set(sc.curves) <= {"u_C", "u_R"})


def _tau(spec: Any, sc: Any, r: Any, other: str, r_name: str) -> Tuple[float, float, float, Any]:
    """(tau, R, C or L, the name computed) from any two of the three."""
    x = getattr(sc, other)
    tau, computed = sc.time_constant, None
    rc = other == "capacitance"
    if tau is None:
        require(spec.qualitative, **{r_name: r, other: x})
        r, x = r or 1000.0, x or (1e-6 if rc else 0.1)
        tau = r * x if rc else x / r
    elif _voltages_only(sc):
        r, x = r or 1000.0, tau / 1000.0                            # any pair: the voltages do not depend on it
    elif x is None:
        require(spec.qualitative, **{r_name: r})
        r = r or 1000.0
        x, computed = (tau / r if rc else tau * r), other
    elif r is None:
        r, computed = (tau / x if rc else x / tau), "resistance"
    elif abs((r * x if rc else x / r) / tau - 1) > 0.02:
        raise SpecError(f"The data disagree: the components give a time constant of {(r * x if rc else x / r):.4g} s, "
                        f"not {tau:g} s. Leave one of them out.")
    return tau, r, x, computed


def _others(spec: Any, solve: Any) -> List[Dict[str, Any]]:
    """The same circuit with each of the other resistances."""
    sc = spec.scene
    out = []
    for r in sc.other_resistances:
        scene = sc.model_copy(update={"resistance": r, "other_resistances": [], "time_constant": None})
        out.append(dict(solve(spec.model_copy(update={"scene": scene})), R=r))
    return out


def _with_others(spec: Any, solve: Any, out: Dict[str, Any], names: Tuple[str, str]) -> Dict[str, Any]:
    sc = spec.scene
    out["others"] = []
    if sc.other_resistances:
        if sc.time_constant is not None and out["computed"]:
            sc = sc.model_copy(update={names[0]: out[names[1]], "resistance": out["R"]})
            spec = spec.model_copy(update={"scene": sc})
        out["others"] = _others(spec, solve)
        if not sc.duration:
            out["end"] = min(max([out["end"]] + [o["end"] for o in out["others"]]), 12 * out["tau"])
        if not spec.qualitative:
            out["facts"]["other_resistances"] = [{"resistance_ohm": o["R"], "time_constant_s": sig(o["tau"])}
                                                 for o in out["others"]]
    return out


def rc(spec: Any) -> Dict[str, Any]:
    sc: s.RcScene = spec.scene
    require(spec.qualitative, emf=sc.emf)
    E = sc.emf or 1.0
    tau, R, C, computed = _tau(spec, sc, sc.resistance, "capacitance", "resistance")
    both = sc.process == "charge_discharge"
    R2 = sc.discharge_resistance or R
    tau2 = R2 * C
    turn = 5 * tau if both else 0.0
    end = sc.duration or (turn + 5 * tau2 if both else 5 * tau)
    charge = sc.process != "discharge"

    def u(t: float) -> float:
        if both and t > turn:
            return E * (1 - math.exp(-turn / tau)) * math.exp(-(t - turn) / tau2)
        return E * (1 - math.exp(-t / tau)) if charge else E * math.exp(-t / tau)

    def i(t: float) -> float:
        if both and t > turn:
            return -u(t) / R2
        return (E - u(t)) / R if charge else -u(t) / R

    functions: Dict[str, Curve] = {"u_C": u, "i": i, "q": lambda t: C * u(t),
                                   "u_R": lambda t: (R2 if both and t > turn else R) * i(t)}
    facts: Dict[str, Any] = {"scene": "rc", "process": sc.process, "formulas": {
        "time_constant": "tau = R C", "charge": "u_C = E (1 - exp(-t/tau)), i = (E/R) exp(-t/tau)",
        "discharge": "u_C = E exp(-t/tau), i = -(E/R) exp(-t/tau)", "energy": "W = C E^2 / 2"}}
    if not spec.qualitative:
        facts.update({"time_constant_s": sig(tau), "largest_current_A": sig(E / R),
                      "u_C_at_tau_V": sig(u(tau)), "charge_at_99_percent_after_s": sig(tau * math.log(100)),
                      "largest_charge_C": sig(C * E), "energy_stored_J": sig(0.5 * C * E * E),
                      "half_life_s": sig(tau * math.log(2))})
        if _voltages_only(sc):
            for name in ("largest_current_A", "largest_charge_C", "energy_stored_J"):
                del facts[name]
        if both and R2 != R:
            facts["discharge_time_constant_s"] = sig(tau2)
        if computed:
            facts["computed"] = {computed: sig(C if computed == "capacitance" else R)}
    out = {"E": E, "R": R, "C": C, "tau": tau, "tau2": tau2, "turn": turn, "end": end, "functions": functions,
           "computed": computed, "facts": facts}
    return _with_others(spec, rc, out, ("capacitance", "C"))


def rl(spec: Any) -> Dict[str, Any]:
    sc: s.RlScene = spec.scene
    require(spec.qualitative, emf=sc.emf)
    E = sc.emf or 1.0
    total = sc.resistance + sc.coil_resistance if sc.resistance is not None else None
    tau, R, L, computed = _tau(spec, sc, total, "inductance", "resistance")
    both, on = sc.process == "on_off", sc.process != "off"
    turn = 5 * tau if both else 0.0
    end = sc.duration or (10 * tau if both else 5 * tau)
    top = E / R

    def i(t: float) -> float:
        if both and t > turn:
            return top * (1 - math.exp(-turn / tau)) * math.exp(-(t - turn) / tau)
        return top * (1 - math.exp(-t / tau)) if on else top * math.exp(-t / tau)

    def coil(t: float) -> float:
        source = E if (on and not (both and t > turn)) else 0.0
        return source - (R - sc.coil_resistance) * i(t)

    functions: Dict[str, Curve] = {"i": i, "u_L": coil, "u_R": lambda t: (R - sc.coil_resistance) * i(t)}
    facts: Dict[str, Any] = {"scene": "rl", "process": sc.process, "formulas": {
        "time_constant": "tau = L / (R + r)", "on": "i = (E/(R + r)) (1 - exp(-t/tau))",
        "off": "i = (E/(R + r)) exp(-t/tau)", "energy": "W = L I^2 / 2"}}
    if not spec.qualitative:
        facts.update({"time_constant_s": sig(tau), "steady_current_A": sig(top), "current_at_tau_A": sig(i(tau)),
                      "energy_stored_J": sig(0.5 * L * top * top), "settled_99_percent_after_s": sig(tau * math.log(100))})
        if sc.coil_resistance:
            facts["steady_voltage_of_the_coil_V"] = sig(sc.coil_resistance * top)
        if computed:
            facts["computed"] = {computed: sig(L if computed == "inductance" else R - sc.coil_resistance)}
    out = {"E": E, "R": R, "L": L, "tau": tau, "tau2": tau, "turn": turn, "end": end, "I": top,
           "functions": functions, "computed": computed, "facts": facts}
    return _with_others(spec, rl, out, ("inductance", "L"))


def free(U: float, R: float, L: float, C: float) -> Dict[str, Any]:
    """u_C(t) and i(t) = -C du_C/dt of a capacitor charged under U, let into R and L in series."""
    w0, a = 1 / math.sqrt(L * C), R / (2 * L)
    critical = 2 * math.sqrt(L / C)
    if abs(a / w0 - 1) < 1e-4:
        return {"regime": "critical", "a": a, "w": 0.0, "critical": critical,
                "u": lambda t: U * (1 + a * t) * math.exp(-a * t), "i": lambda t: C * U * a * a * t * math.exp(-a * t)}
    if a < w0:
        w = math.sqrt(w0 * w0 - a * a)
        return {"regime": "undamped oscillations" if a == 0 else "damped oscillations", "a": a, "w": w,
                "critical": critical,
                "u": lambda t: U * math.exp(-a * t) * (math.cos(w * t) + a / w * math.sin(w * t)),
                "i": lambda t: C * U * w0 * w0 / w * math.exp(-a * t) * math.sin(w * t)}
    d = math.sqrt(a * a - w0 * w0)
    p, q = a - d, a + d                      # u'' + 2 a u' + w0^2 u = 0: exp(-p t), exp(-q t)
    return {"regime": "aperiodic", "a": a, "w": 0.0, "critical": critical, "slow": 1 / p,
            "u": lambda t: U * (q * math.exp(-p * t) - p * math.exp(-q * t)) / (q - p),
            "i": lambda t: C * U * p * q * (math.exp(-p * t) - math.exp(-q * t)) / (q - p)}


def rlc(spec: Any) -> Dict[str, Any]:
    sc: s.RlcScene = spec.scene
    require(spec.qualitative, initial_voltage=sc.initial_voltage, inductance=sc.inductance, capacitance=sc.capacitance)
    U, L, C = sc.initial_voltage or 1.0, sc.inductance or 0.1, sc.capacitance or 1e-6
    main = free(U, sc.resistance, L, C)
    T0 = 2 * math.pi * math.sqrt(L * C)
    others = [dict(free(U, r, L, C), R=r) for r in sc.other_resistances]
    if sc.duration:
        end = sc.duration
    elif main["w"]:
        T = 2 * math.pi / main["w"]
        end = min(max(3 * T, 4.2 / main["a"] if main["a"] else 0.0), 6 * T)
    else:
        end = 1.6 * T0 if main["regime"] == "critical" else 5 * main["slow"]
    if others:
        end = sc.duration or 3 * T0
    facts: Dict[str, Any] = {"scene": "rlc", "regime": main["regime"], "formulas": {
        "period": "T0 = 2 pi sqrt(L C)", "critical_resistance": "Rc = 2 sqrt(L / C)",
        "equation": "L C u'' + R C u' + u = 0", "energy": "W = C u^2 / 2 + L i^2 / 2"}}
    if not spec.qualitative:
        facts.update({"natural_period_s": sig(T0), "natural_frequency_Hz": sig(1 / T0),
                      "critical_resistance_ohm": sig(main["critical"]), "initial_energy_J": sig(0.5 * C * U * U)})
        if main["w"]:
            T = 2 * math.pi / main["w"]
            facts["pseudo_period_s" if main["a"] else "period_s"] = sig(T)
            if main["a"]:
                decrement = main["a"] * T
                facts.update({"logarithmic_decrement": sig(decrement), "maxima_V": [sig(U * math.exp(-decrement * n))
                                                                                   for n in range(1, 4)]})
        span = 2 * math.pi / main["w"] if main["w"] else end
        facts["largest_current_A"] = sig(max(abs(main["i"](span * k / 2000)) for k in range(2001)))
        if others:
            facts["other_resistances"] = [{"resistance_ohm": o["R"], "regime": o["regime"]} for o in others]
    return {"U": U, "L": L, "C": C, "main": main, "others": others, "T0": T0, "end": end, "facts": facts}


def energies(o: Dict[str, Any]) -> List[Tuple[str, Curve]]:
    u, i, L, C = o["main"]["u"], o["main"]["i"], o["L"], o["C"]
    return [("W_C", lambda t: 0.5 * C * u(t) ** 2), ("W_L", lambda t: 0.5 * L * i(t) ** 2),
            ("W", lambda t: 0.5 * C * u(t) ** 2 + 0.5 * L * i(t) ** 2)]
