"""Rate laws, half-lives, tangents, linear fits, the Arrhenius law and the distribution of energies."""

import math
from typing import Any, Callable, Dict, List, Optional, Tuple

import numpy as np

from .._chem import R_GAS, line_fit, smooth
from .._physics import sig
from . import schema as s

Curve = Callable[[Any], Tuple[Any, Any]]          # t -> (value, slope)


def law(order: int, k: float, c0: float) -> Curve:
    """Value and slope of C(t) for ``dC/dt = -k C^order``."""
    def f(t: Any) -> Tuple[Any, Any]:
        t = np.asarray(t, float)
        if order == 0:
            c = np.maximum(c0 - k * t, 0.0)
            return c, np.where(c0 - k * t > 0, -k, 0.0)
        if order == 1:
            c = c0 * np.exp(-k * t)
            return c, -k * c
        c = c0 / (1 + k * c0 * t)
        return c, -k * c * c
    return f


def half_life(order: int, k: float, c0: float) -> float:
    return {0: c0 / (2 * k), 1: math.log(2) / k, 2: 1 / (k * c0)}[order]


def progress(spec: s.ReactionKineticsSpec) -> Dict[str, Any]:
    sc: s.ProgressScene = spec.scene
    facts: Dict[str, Any] = {}
    a = sc.coefficient
    curves: List[Dict[str, Any]] = []
    if sc.rate_constant is not None or sc.half_life is not None:
        c0 = float(sc.initial or 0)
        k = sc.rate_constant
        if k is None:
            k = {0: c0 / (2 * sc.half_life), 1: math.log(2) / sc.half_life, 2: 1 / (sc.half_life * c0)}[sc.order] / a
        f = law(sc.order, a * k, c0)
        th = half_life(sc.order, a * k, c0)
        final = 0.0
        curves.append({"f": f, "k": k, "initial": c0, "half": th, "label": sc.label, "temperature": sc.temperature})
        for run in sc.others:
            ki = run.rate_constant or k
            if run.temperature is not None and run.rate_constant is None:
                ki = k * math.exp(-sc.activation_energy * 1e3 / R_GAS
                                  * (1 / (run.temperature + 273.15) - 1 / (sc.temperature + 273.15)))
            ci = run.initial or c0
            curves.append({"f": law(sc.order, a * ki, ci), "k": ki, "initial": ci, "half": half_life(sc.order, a * ki, ci),
                           "label": run.label, "temperature": run.temperature})
        if sc.duration:
            end = sc.duration
        else:
            factor = {0: 2.4, 1: 6.0, 2: 9.0}[sc.order]
            wide = max(c["half"] for c in curves) if len(curves) < 3 else sorted(c["half"] for c in curves)[-2] * 1.5
            end = nice_end(max(factor * wide * (0.6 if len(curves) > 1 else 1.0), (sc.show.half_lives + 0.6) * th
                               if sc.order == 1 else 0, *[t for t, _ in sc.measurements] or [0]))
        facts.update(order=sc.order, rate_constant=sig(k), half_life=sig(th), time_unit=sc.time_unit)
        if sc.half_life is not None:
            facts["computed"] = {"rate_constant": sig(k)}
        if len(curves) > 1:
            facts["others"] = [{"rate_constant": sig(c["k"]), "initial": sig(c["initial"]), "half_life": sig(c["half"]),
                                **({"temperature_C": c["temperature"]} if c["temperature"] is not None else {})}
                               for c in curves[1:]]
        half_value = c0 / 2
        first = 0.0
    else:
        ts, ys = zip(*sc.measurements)
        f = smooth(ts, ys)
        end = sc.duration or nice_end(ts[-1])
        first = ts[0]
        start = ys[0]
        # the end of the reaction: the value given, a plateau that is reached, or nothing left of a reactant
        settled = len(ys) > 3 and abs(ys[-1] - ys[-2]) <= 0.03 * abs(ys[-1] - start)
        final = sc.final if sc.final is not None else ys[-1] if settled else 0.0 if ys[-1] < start else None
        half_value = start if final is None else (start + final) / 2
        th = None
        grid = np.linspace(ts[0], ts[-1], 6000)
        gap = (f(grid)[0] - half_value) * (1 if final is None or final > start else -1)
        hit = np.flatnonzero(gap >= 0)
        if len(hit) and final is not None and final != start:
            th = float(grid[hit[0]])
        curves.append({"f": f, "k": None, "initial": start, "half": th, "label": sc.label, "temperature": None, "last": ts[-1]})
        if th is not None:
            facts["half_reaction_time"] = sig(th)
        facts["time_unit"] = sc.time_unit
        if final is not None:
            facts["final_value"] = sig(final)
        if sc.final is None:
            facts["note"] = ("the last measurements do not change: their value is taken as the final one" if settled else
                             "the reactant is taken as used up at the end" if final is not None else
                             "the end of the reaction is not reached: give 'final' for the half-reaction time")
    tangents = []
    for t in sc.tangents:
        t = min(max(t, first), curves[0].get("last", end))
        y, m = (float(v) for v in f(t))
        tangents.append({"t": t, "y": y, "slope": m, "rate": abs(m) / a})
    if tangents:
        facts["rates"] = [{"t": sig(q["t"]), "value": sig(q["y"]), "slope": sig(q["slope"]), "rate": sig(q["rate"])} for q in tangents]
    product = None
    if sc.product and curves[0]["k"] is not None:
        ratio = sc.product_coefficient / a

        def product(t: Any) -> Tuple[Any, Any]:                      # noqa: F811
            y, m = f(t)
            return ratio * (curves[0]["initial"] - y), -ratio * m

        facts["product_final_value"] = sig(ratio * curves[0]["initial"])
    return {"curves": curves, "end": end, "first": first, "final": final, "half_value": half_value, "tangents": tangents,
            "product": product, "facts": facts}


def nice_end(x: float) -> float:
    power = 10.0 ** math.floor(math.log10(x))
    return next(m * power for m in (1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10) if x <= m * power * 1.0001)


TRANSFORM = {0: lambda c: c, 1: lambda c: np.log(c), 2: lambda c: 1 / c}


def linear(spec: s.ReactionKineticsSpec) -> Dict[str, Any]:
    sc: s.LinearScene = spec.scene
    ts, cs = (np.array(v, float) for v in zip(*sc.measurements))
    rows = []
    for order in sc.orders:
        ys = TRANSFORM[order](cs)
        a, b, r2 = line_fit(ts, ys)
        k = (a if order == 2 else -a) / sc.coefficient
        c0 = {0: b, 1: math.exp(b), 2: 1 / b if b else math.inf}[order]
        rows.append({"order": order, "ys": ys, "slope": a, "intercept": b, "R2": r2, "k": k, "c0": c0,
                     "half": half_life(order, k * sc.coefficient, c0) if k > 0 and 0 < c0 < math.inf else None})
    best = max(rows, key=lambda r: r["R2"])
    facts: Dict[str, Any] = {"fits": [{"order": r["order"], "slope": sig(r["slope"]), "intercept": sig(r["intercept"]),
                                       "R2": round(r["R2"], 5), "rate_constant": sig(r["k"]), "initial": sig(r["c0"]),
                                       "half_life": sig(r["half"])} for r in rows], "time_unit": sc.time_unit}
    if len(rows) > 1:
        facts["order_that_fits_best"] = best["order"]
    return {"ts": ts, "rows": rows, "best": best, "facts": facts}


def arrhenius(spec: s.ReactionKineticsSpec) -> Dict[str, Any]:
    sc: s.ArrheniusScene = spec.scene
    shift = 273.15 if sc.temperature_unit == "C" else 0.0
    points = sorted((1 / (t + shift), math.log(k)) for t, k in sc.measurements)
    xs, ys = zip(*points)
    a, b, r2 = line_fit(xs, ys)
    return {"points": points, "slope": a, "intercept": b,
            "facts": {"slope_K": sig(a), "intercept": sig(b), "R2": round(r2, 5), "activation_energy_kJ_per_mol": sig(-a * R_GAS / 1e3),
                      "pre_exponential_factor": sig(math.exp(min(b, 700))), "gas_constant_J_per_K_mol": 8.314}}


def energies(t: float) -> Callable[[Any], Any]:
    """Density of the kinetic energy (per kJ/mol) of the molecules at a temperature in degrees C."""
    rt = R_GAS * (t + 273.15) / 1e3

    def f(x: Any) -> Any:
        x = np.maximum(np.asarray(x, float), 0.0)
        return 2 / math.sqrt(math.pi) * rt ** -1.5 * np.sqrt(x) * np.exp(-x / rt)

    return f


def share_above(t: float, ea: float) -> float:
    """Share of the molecules whose energy exceeds ``ea`` (kJ/mol)."""
    x = ea / (R_GAS * (t + 273.15) / 1e3)
    return math.erfc(math.sqrt(x)) + 2 / math.sqrt(math.pi) * math.sqrt(x) * math.exp(-x)


def boltzmann(spec: s.ReactionKineticsSpec) -> Dict[str, Any]:
    sc: s.BoltzmannScene = spec.scene
    rows = []
    for t in sc.temperatures:
        rt = R_GAS * (t + 273.15) / 1e3
        row: Dict[str, Any] = {"temperature_C": t, "most_probable_energy_kJ_per_mol": sig(rt / 2),
                               "mean_energy_kJ_per_mol": sig(1.5 * rt)}
        if sc.activation_energy:
            row["share_above_Ea"] = sig(share_above(t, sc.activation_energy), 3)
        if sc.catalysed_energy:
            row["share_above_catalysed_Ea"] = sig(share_above(t, sc.catalysed_energy), 3)
        rows.append(row)
    return {"facts": {"temperatures": rows, "gas_constant_J_per_K_mol": 8.314}}


SOLVE = {"progress": progress, "linear": linear, "arrhenius": arrhenius, "boltzmann": boltzmann}


def solve(spec: s.ReactionKineticsSpec) -> Dict[str, Any]:
    return SOLVE[spec.scene.type](spec)


def first_above(xs: Any, ys: Any, level: float) -> Optional[float]:
    hit = np.flatnonzero(np.asarray(ys) >= level)
    return float(np.asarray(xs)[hit[0]]) if len(hit) else None
