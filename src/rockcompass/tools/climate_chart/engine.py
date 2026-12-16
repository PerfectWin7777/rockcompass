"""Totals, dry months and the Koppen-Geiger type of a station (no drawing here).

The Koppen-Geiger rules follow Peel, Finlayson and McMahon (2007): the
summer half-year is April to September in the northern hemisphere and
October to March in the southern one, and the C/D limit is a coldest month
at 0 degrees C.
"""

from __future__ import annotations

import math
from typing import Any, Dict, List

from .schema import MONTH_NAMES

KOPPEN = {
    "Af": "tropical rainforest", "Am": "tropical monsoon", "Aw": "tropical savanna", "As": "tropical savanna, dry summer",
    "BWh": "hot desert", "BWk": "cold desert", "BSh": "hot steppe", "BSk": "cold steppe",
    "Csa": "Mediterranean, hot summer", "Csb": "Mediterranean, warm summer", "Csc": "Mediterranean, cold summer",
    "Cwa": "humid subtropical, dry winter", "Cwb": "subtropical highland, dry winter",
    "Cwc": "subpolar oceanic, dry winter", "Cfa": "humid subtropical", "Cfb": "temperate oceanic",
    "Cfc": "subpolar oceanic",
    "Dsa": "continental, dry hot summer", "Dsb": "continental, dry warm summer", "Dsc": "subarctic, dry summer",
    "Dsd": "subarctic, dry summer, very cold winter", "Dwa": "continental, dry winter, hot summer",
    "Dwb": "continental, dry winter, warm summer", "Dwc": "subarctic, dry winter",
    "Dwd": "subarctic, dry winter, very cold winter", "Dfa": "humid continental, hot summer",
    "Dfb": "humid continental, warm summer", "Dfc": "subarctic", "Dfd": "subarctic, very cold winter",
    "ET": "tundra", "EF": "ice cap",
}


def hemisphere(spec) -> str:
    if spec.hemisphere != "auto":
        return spec.hemisphere
    if spec.latitude is not None:
        return "north" if spec.latitude >= 0 else "south"
    t = spec.temperature
    return "north" if sum(t[3:9]) >= sum(t[:3] + t[9:]) else "south"


def koppen(T: List[float], P: List[float], hemi: str) -> str:
    mat = sum(T) / 12
    map_ = sum(P)
    tcold, thot = min(T), max(T)
    summer = list(range(3, 9)) if hemi == "north" else [9, 10, 11, 0, 1, 2]
    winter = [m for m in range(12) if m not in summer]
    ps = [P[m] for m in summer]
    pw = [P[m] for m in winter]
    psum = sum(ps)
    if map_ > 0 and psum >= 0.7 * map_:
        pth = 2 * mat + 28
    elif map_ > 0 and sum(pw) >= 0.7 * map_:
        pth = 2 * mat
    else:
        pth = 2 * mat + 14
    if thot < 10:
        return "ET" if thot > 0 else "EF"
    if map_ < 10 * pth:
        return ("BW" if map_ < 5 * pth else "BS") + ("h" if mat >= 18 else "k")
    if tcold >= 18:
        pdry = min(P)
        if pdry >= 60:
            return "Af"
        if pdry >= 100 - map_ / 25:
            return "Am"
        return "As" if min(ps) < min(pw) else "Aw"
    group = "C" if tcold > 0 else "D"
    psdry, pswet, pwdry, pwwet = min(ps), max(ps), min(pw), max(pw)
    if psdry < 40 and psdry < pwwet / 3:
        second = "s"
    elif pwdry < pswet / 10:
        second = "w"
    else:
        second = "f"
    warm = sum(1 for t in T if t >= 10)
    if thot >= 22:
        third = "a"
    elif warm >= 4:
        third = "b"
    elif group == "D" and tcold < -38:
        third = "d"
    else:
        third = "c"
    return group + second + third


def dry_months(spec) -> List[int]:
    return [m for m in range(12) if spec.precipitation[m] < spec.ratio * spec.temperature[m]]


def runs(months: List[int]) -> List[List[int]]:
    """Consecutive runs of months, wrapping round December to January."""
    s = set(months)
    if not s:
        return []
    if len(s) == 12:
        return [list(range(12))]
    start = next(m for m in range(12) if m in s and (m - 1) % 12 not in s)
    out: List[List[int]] = []
    cur: List[int] = []
    for k in range(12):
        m = (start + k) % 12
        if m in s:
            cur.append(m)
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def fmt(v: float, nd: int = 1) -> float:
    return round(v + 0.0, nd)


def facts(spec) -> Dict[str, Any]:
    T, P = spec.temperature, spec.precipitation
    hemi = hemisphere(spec)
    k = koppen(T, P, hemi)
    dry = dry_months(spec)
    return {
        "station": spec.station,
        "mean_temperature": fmt(sum(T) / 12),
        "annual_range": fmt(max(T) - min(T)),
        "warmest_month": MONTH_NAMES[T.index(max(T))],
        "coldest_month": MONTH_NAMES[T.index(min(T))],
        "annual_precipitation": fmt(sum(P), 0),
        "wettest_month": MONTH_NAMES[P.index(max(P))],
        "driest_month": MONTH_NAMES[P.index(min(P))],
        "ratio": spec.ratio,
        "dry_months": [MONTH_NAMES[m] for m in dry],
        "dry_month_count": len(dry),
        "dry_seasons": [[MONTH_NAMES[r[0]], MONTH_NAMES[r[-1]]] for r in runs(dry)],
        "hemisphere": hemi,
        "koppen": k,
        "koppen_name": KOPPEN.get(k, ""),
    }


def nice_step(span: float, target: int = 6) -> float:
    raw = max(span, 1e-9) / target
    mag = 10 ** math.floor(math.log10(raw))
    for m in (1, 2, 2.5, 5, 10):
        if raw <= m * mag:
            return m * mag
    return 10 * mag
