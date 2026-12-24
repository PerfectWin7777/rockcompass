"""Computations of the ``ac_circuit`` tool. RMS values, SI units, phases of u over i."""

import cmath
import math
from typing import Any, Dict, List, Optional

from ...errors import SpecError
from .._physics import MissingData, require, sig
from . import schema as s


def _rms(sc: Any) -> Optional[float]:
    return sc.voltage if sc.voltage is not None else sc.peak_voltage / math.sqrt(2) if sc.peak_voltage else None


def _elements(spec: Any, sc: Any) -> Any:
    """The scene, with typical elements in a qualitative figure that names none."""
    if sc.resistance is None and sc.inductance is None and sc.capacitance is None:
        if spec.qualitative and not spec._partial:
            return sc.model_copy(update={"resistance": 70.0, "inductance": 0.5, "capacitance": 4e-5, "frequency": 50.0})
        raise MissingData("Missing data: resistance, inductance or capacitance. The circuit has no element.")
    return sc


def _solve(spec: Any, sc: Any, parallel: bool = False) -> Dict[str, Any]:
    """The circuit at its frequency, or typical proportions for a qualitative figure."""
    sc = _elements(spec, sc)
    require(spec.qualitative, frequency=sc.frequency, **{"voltage (or peak_voltage, or current)": _rms(sc) or sc.current})
    f = sc.frequency or 50.0
    w = 2 * math.pi * f
    R = sc.resistance or 0.0
    xl = sc.inductance * w if sc.inductance else 0.0
    xc = 1 / (sc.capacitance * w) if sc.capacitance else 0.0
    if parallel:
        parts = [1 / R if R else 0.0, 1 / complex(sc.coil_resistance, xl) if xl else 0.0, 1j / xc if xc else 0.0]
        y = sum(parts)
        if abs(y) < 1e-15:
            raise SpecError("the branches cancel out: no current is taken from the source")
        z = 1 / y
    else:
        z = complex(R + sc.coil_resistance, xl - xc)
    if abs(z) < 1e-12:
        raise SpecError("the impedance is zero: at the resonance of a circuit without resistance the current has no "
                        "limit. Give a resistance.")
    U, current = _rms(sc), sc.current
    if U is None and current is None:
        U = 1.0
    if current is not None and U is not None and abs(U / current / abs(z) - 1) > 0.02 and not spec.qualitative:
        raise SpecError(f"The data disagree: U / I = {U / current:.4g} ohms but the impedance is {abs(z):.4g} ohms. "
                        "Leave out the voltage or the current.")
    current = current if current is not None else U / abs(z)
    U = U if U is not None else current * abs(z)
    return {"f": f, "w": w, "R": R, "r": sc.coil_resistance, "xl": xl, "xc": xc, "z": z, "Z": abs(z),
            "phi": cmath.phase(z), "U": U, "I": current}


def _facts(o: Dict[str, Any], sc: Any) -> Dict[str, Any]:
    phi = math.degrees(o["phi"])
    out = {"omega_rad_per_s": sig(o["w"]), "impedance_ohm": sig(o["Z"]), "current_A": sig(o["I"]),
           "voltage_V": sig(o["U"]), "phase_of_voltage_over_current_deg": sig(phi) if abs(phi) > 1e-9 else 0.0,
           "character": "inductive, i lags behind u" if phi > 1e-6 else "capacitive, i leads u" if phi < -1e-6
           else "resistive, u and i in phase",
           "power_factor": sig(math.cos(o["phi"])), "active_power_W": sig(o["U"] * o["I"] * math.cos(o["phi"])),
           "reactive_power_var": sig(o["U"] * o["I"] * math.sin(o["phi"])) if abs(phi) > 1e-9 else 0.0,
           "apparent_power_VA": sig(o["U"] * o["I"])}
    if o["xl"]:
        out["inductive_reactance_ohm"] = sig(o["xl"])
    if o["xc"]:
        out["capacitive_reactance_ohm"] = sig(o["xc"])
    if o["xl"] and o["xc"]:
        out["resonance_frequency_Hz"] = sig(1 / (2 * math.pi * math.sqrt(sc.inductance * sc.capacitance)))
    return out


def phasors(spec: Any) -> Dict[str, Any]:
    sc: s.PhasorsScene = spec.scene
    parallel = sc.association == "parallel"
    o = _solve(spec, sc, parallel)
    facts: Dict[str, Any] = {"scene": "phasors", "association": sc.association, "formulas": (
        {"impedance": "Z = sqrt((R + r)^2 + (L w - 1/(C w))^2)", "phase": "tan(phi) = (L w - 1/(C w)) / (R + r)"}
        if not parallel else {"admittance": "1/Z = 1/R + 1/(r + j L w) + j C w"})}
    if parallel:
        u = o["U"]
        vectors = []
        if o["R"]:
            vectors.append(("I_R", complex(u / o["R"], 0)))
        if o["xl"]:
            vectors.append(("I_L", u / complex(o["r"], o["xl"])))
        if o["xc"]:
            vectors.append(("I_C", 1j * u / o["xc"]))
        o["total"] = ("I", sum(v for _, v in vectors))
    else:
        k = o["I"] if sc.scale == "voltages" else 1.0
        names = ("U_R", "U_L", "U_C", "U") if sc.scale == "voltages" else ("R", "L\\omega", "\\dfrac{1}{C\\omega}", "Z")
        vectors = []
        if o["R"]:
            vectors.append((names[0], complex(k * o["R"], 0)))
        if o["r"]:
            vectors.append(("U_r" if sc.scale == "voltages" else "r", complex(k * o["r"], 0)))
        if o["xl"]:
            vectors.append((names[1], complex(0, k * o["xl"])))
        if o["xc"]:
            vectors.append((names[2], complex(0, -k * o["xc"])))
        o["total"] = (names[3], sum(v for _, v in vectors))
    o["vectors"] = vectors
    if not spec.qualitative:
        facts.update(_facts(o, sc))
        unit = "A" if parallel else "V" if sc.scale == "voltages" else "ohm"
        facts["vectors"] = [{"name": n.replace("\\dfrac{1}{C\\omega}", "1/(C w)").replace("L\\omega", "L w"),
                             "value": sig(abs(v)), "unit": unit, "angle_deg": sig(math.degrees(cmath.phase(v)))}
                            for n, v in vectors]
        if not parallel and o["r"] and o["xl"]:
            facts["voltage_across_the_coil_V"] = sig(o["I"] * math.hypot(o["r"], o["xl"]))
    o["facts"] = facts
    return o


def signals(spec: Any) -> Dict[str, Any]:
    sc: s.SignalsScene = spec.scene
    if sc.phase is not None:
        require(spec.qualitative, frequency=sc.frequency, voltage=_rms(sc), current=sc.current)
        U, current, f = _rms(sc) or 1.0, sc.current or 0.7, sc.frequency or 50.0
        o: Dict[str, Any] = {"f": f, "w": 2 * math.pi * f, "phi": math.radians(sc.phase), "U": U, "I": current,
                             "Z": U / current, "xl": 0, "xc": 0}
    else:
        o = _solve(spec, sc)
    facts: Dict[str, Any] = {"scene": "signals", "formulas": {"voltage": "u = U sqrt(2) cos(w t + phi)",
                                                              "current": "i = I sqrt(2) cos(w t)", "shift": "dt = phi T / 360"}}
    if not spec.qualitative:
        facts.update(_facts(o, sc))
        facts.update({"period_s": sig(1 / o["f"]), "peak_voltage_V": sig(o["U"] * math.sqrt(2)),
                      "peak_current_A": sig(o["I"] * math.sqrt(2)),
                      "time_shift_s": sig(abs(o["phi"]) / o["w"]) if o["phi"] else 0.0})
    o["facts"] = facts
    return o


def resonance(spec: Any) -> Dict[str, Any]:
    sc: s.ResonanceScene = spec.scene
    if None in (sc.inductance, sc.capacitance) and not spec.qualitative:
        require(False, inductance=sc.inductance, capacitance=sc.capacitance)
    require(spec.qualitative, resistance=sc.resistance, **{"voltage (or peak_voltage)": _rms(sc)})
    L, C, R, U = sc.inductance or 0.1, sc.capacitance or 1e-6, sc.resistance or 60.0, _rms(sc) or 1.0
    f0 = 1 / (2 * math.pi * math.sqrt(L * C))
    curves: List[Dict[str, float]] = []
    for value in [R] + list(sc.other_resistances):
        total = value + sc.coil_resistance
        if total <= 0:
            raise SpecError("a circuit without resistance has an infinite current at the resonance: give a resistance")
        q = 2 * math.pi * f0 * L / total
        band = total / (2 * math.pi * L)
        low = -band / 2 + math.hypot(band / 2, f0)
        curves.append({"R": value, "total": total, "Q": q, "band": band, "f1": low, "f2": low + band, "I0": U / total})
    main = curves[0]
    if sc.f_range:
        lo, hi = sc.f_range
        if hi <= lo or lo < 0:
            raise SpecError("f_range goes from its smaller to its larger frequency")
    else:
        spread = max(c["band"] for c in curves)
        lo, hi = max(0.0, f0 - 3.2 * spread), f0 + 3.2 * spread
        if lo < 0.25 * f0:
            lo, hi = 0.0, max(2.2 * f0, main["f2"] * 1.3)
    facts: Dict[str, Any] = {"scene": "resonance", "formulas": {
        "resonance": "L C w0^2 = 1, f0 = 1 / (2 pi sqrt(L C))", "bandwidth": "df = R / (2 pi L)", "quality": "Q = f0 / df"}}
    if not spec.qualitative:
        facts["resonance_frequency_Hz"] = sig(f0)
        facts["curves"] = [{"resistance_ohm": c["R"], "current_at_resonance_A": sig(c["I0"]), "quality_factor": sig(c["Q"]),
                            "bandwidth_Hz": sig(c["band"]), "limits_Hz": [sig(c["f1"]), sig(c["f2"])],
                            "resonance": "sharp" if c["Q"] > 5 else "flat",
                            "voltage_across_C_at_resonance_V": sig(c["Q"] * U)} for c in curves]
    return {"f0": f0, "L": L, "C": C, "U": U, "curves": curves, "range": (lo, hi), "facts": facts}


def current_at(o: Dict[str, Any], total: float, f: float) -> float:
    if f <= 0:
        return 0.0
    w = 2 * math.pi * f
    return o["U"] / math.hypot(total, o["L"] * w - 1 / (o["C"] * w))


def power(spec: Any) -> Dict[str, Any]:
    sc: s.PowerScene = spec.scene
    loads = sc.loads
    if not loads:
        require(spec.qualitative, loads=None)
        loads = [s.Load(power=3.0, power_factor=0.75)]
    rows = []
    for k, load in enumerate(loads, 1):
        q = load.P * math.tan(math.acos(load.cos_phi)) * (-1 if load.leading else 1)
        rows.append({"name": load.label or f"{k}", "P": load.P, "Q": q})
    P, Q = sum(r["P"] for r in rows), sum(r["Q"] for r in rows)
    S = math.hypot(P, Q)
    facts: Dict[str, Any] = {"scene": "power", "formulas": {
        "active": "P = U I cos(phi)", "reactive": "Q = U I sin(phi) = P tan(phi)", "apparent": "S = U I = sqrt(P^2 + Q^2)",
        "capacitor": "C = (Q - Q') / (w U^2)"}}
    out: Dict[str, Any] = {"rows": rows, "P": P, "Q": Q, "S": S, "phi": math.atan2(Q, P), "Q2": None, "C": None,
                           "I": S / sc.voltage if sc.voltage else None, "I2": None, "facts": facts}
    if sc.target_power_factor is not None:
        new = P * math.tan(math.acos(sc.target_power_factor))
        if Q <= new:
            raise SpecError(f"the power factor is already {P / S:.3g}: no capacitor is needed to reach "
                            f"{sc.target_power_factor:g}")
        out["Q2"] = new
        if sc.voltage:
            out["C"] = (Q - new) / (2 * math.pi * sc.frequency * sc.voltage ** 2)
            out["I2"] = math.hypot(P, new) / sc.voltage
    if not spec.qualitative:
        facts.update({"active_power_W": sig(P), "reactive_power_var": sig(Q) if abs(Q) > 1e-9 * P else 0.0,
                      "apparent_power_VA": sig(S), "power_factor": sig(P / S),
                      "phase_deg": sig(math.degrees(out["phi"]))})
        if len(rows) > 1:
            facts["loads"] = [{"name": r["name"], "P_W": sig(r["P"]), "Q_var": sig(r["Q"])} for r in rows]
        if out["I"]:
            facts["line_current_A"] = sig(out["I"])
        if out["Q2"] is not None:
            facts["after_correction"] = {"power_factor": sc.target_power_factor, "reactive_power_var": sig(out["Q2"]),
                                         "capacitor_power_var": sig(Q - out["Q2"]),
                                         **({"capacitance_F": sig(out["C"]), "line_current_A": sig(out["I2"])}
                                            if out["C"] else {})}
    return out


def three_phase(spec: Any) -> Dict[str, Any]:
    sc: s.ThreePhaseScene = spec.scene
    V, U = sc.phase_voltage, sc.line_voltage
    require(spec.qualitative, **{"phase_voltage (or line_voltage)": V or U})
    if V and U and abs(U / V / math.sqrt(3) - 1) > 0.02:
        raise SpecError("line_voltage must be sqrt(3) times phase_voltage: give only one of them")
    V = V or (U / math.sqrt(3) if U else 1.0)
    U = U or V * math.sqrt(3)
    star = sc.connection == "star"
    facts: Dict[str, Any] = {"scene": "three_phase", "connection": sc.connection, "formulas": {
        "voltages": "U = sqrt(3) V", "power": "P = sqrt(3) U I cos(phi)",
        "currents": "star: I = J = V / Z" if star else "delta: J = U / Z, I = sqrt(3) J"}}
    out: Dict[str, Any] = {"V": V, "U": U, "I": None, "J": None, "P": None, "facts": facts}
    if not spec.qualitative:
        facts.update({"phase_voltage_V": sig(V), "line_voltage_V": sig(U)})
        if sc.impedance:
            j = (V if star else U) / sc.impedance
            i = j if star else j * math.sqrt(3)
            p = math.sqrt(3) * U * i * sc.power_factor
            out.update(I=i, J=j, P=p)
            facts.update({"branch_current_A": sig(j), "line_current_A": sig(i), "active_power_W": sig(p),
                          "apparent_power_VA": sig(math.sqrt(3) * U * i),
                          "reactive_power_var": sig(math.sqrt(3) * U * i * math.sqrt(1 - sc.power_factor ** 2))})
    return out
