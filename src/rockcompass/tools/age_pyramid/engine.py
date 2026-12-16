"""Totals, broad age groups, dependency ratios, median and mean ages of a population pyramid (no drawing)."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

from .schema import PyramidSpec, parse_group


def bounds(spec: PyramidSpec) -> List[Tuple[float, float]]:
    """Lower and upper ages of each group, the open last group given ``open_width`` years."""
    out = []
    for lo, hi in (parse_group(g) for g in spec.group_labels()):
        out.append((lo, hi if hi is not None else lo + spec.open_width))
    return out


def share_between(bnds, totals, a: float, b: Optional[float]) -> float:
    """People aged a to b (excluded), spreading each group evenly over its years."""
    s = 0.0
    for (lo, hi), v in zip(bnds, totals):
        top = hi if b is None else min(hi, b)
        low = max(lo, a)
        if top > low:
            s += v * (top - low) / (hi - lo)
    return s


def median_age(bnds, totals) -> float:
    half = sum(totals) / 2
    acc = 0.0
    for (lo, hi), v in zip(bnds, totals):
        if v > 0 and acc + v >= half:
            return lo + (half - acc) / v * (hi - lo)
        acc += v
    return bnds[-1][1]


def shape(totals: List[float]) -> str:
    """A rough reading of the outline: expansive, constrictive or stationary."""
    if len(totals) < 4:
        return "stationary"
    base = totals[0]
    peak = max(totals)
    if totals[0] > totals[1] > totals[2] and base >= 0.97 * peak:
        return "expansive"
    if base < 0.85 * peak:
        return "constrictive"
    return "stationary"


def facts(spec: PyramidSpec) -> Dict[str, Any]:
    bnds = bounds(spec)
    m, f = spec.male, spec.female
    tot = [a + b for a, b in zip(m, f)]
    T = sum(tot)
    young = share_between(bnds, tot, 0, 15)
    adult = share_between(bnds, tot, 15, 65)
    old = T - young - adult
    labels = spec.group_labels()
    biggest = max(range(len(tot)), key=lambda i: tot[i])
    mean = sum(v * (lo + hi) / 2 for (lo, hi), v in zip(bnds, tot)) / T
    out: Dict[str, Any] = {
        "groups": len(tot),
        "unit": spec.unit,
        "total": round(T, 3),
        "male_total": round(sum(m), 3),
        "female_total": round(sum(f), 3),
        "sex_ratio": round(100 * sum(m) / sum(f), 1) if sum(f) > 0 else None,
        "percent_under_15": round(100 * young / T, 1),
        "percent_15_64": round(100 * adult / T, 1),
        "percent_65_and_over": round(100 * old / T, 1),
        "dependency_ratio": round(100 * (young + old) / adult, 1) if adult > 0 else None,
        "young_dependency_ratio": round(100 * young / adult, 1) if adult > 0 else None,
        "old_dependency_ratio": round(100 * old / adult, 1) if adult > 0 else None,
        "median_age": round(median_age(bnds, tot), 1),
        "median_age_male": round(median_age(bnds, m), 1) if sum(m) > 0 else None,
        "median_age_female": round(median_age(bnds, f), 1) if sum(f) > 0 else None,
        "mean_age": round(mean, 1),
        "largest_group": labels[biggest],
        "shape": shape(tot),
    }
    if parse_group(labels[-1])[1] is None:
        out["open_group_width_assumed"] = spec.open_width
    if spec.compare is not None:
        ct = [a + b for a, b in zip(spec.compare.male, spec.compare.female)]
        CT = sum(ct)
        if CT > 0:
            cy = share_between(bnds, ct, 0, 15)
            ca = share_between(bnds, ct, 15, 65)
            out["compare"] = {
                "label": spec.compare.label,
                "total": round(CT, 3),
                "percent_under_15": round(100 * cy / CT, 1),
                "percent_65_and_over": round(100 * (CT - cy - ca) / CT, 1),
                "median_age": round(median_age(bnds, ct), 1),
                "change_percent": round(100 * (T - CT) / CT, 1),
            }
    return out
