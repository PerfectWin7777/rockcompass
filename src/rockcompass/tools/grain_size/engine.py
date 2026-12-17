"""Computations of the ``grain_size`` tool: curves, percentiles, fractions, Folk and Ward, classifications."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .schema import GrainSizeSpec, Sample

#: Size classes of each standard, from the coarsest: (name, short name, lower bound in mm).
CLASSES = {
    "afnor": [("boulders", "Bo", 200.0), ("cobbles", "Co", 63.0), ("coarse gravel", "CGr", 20.0),
              ("medium gravel", "MGr", 6.3), ("fine gravel", "FGr", 2.0), ("coarse sand", "CSa", 0.63),
              ("medium sand", "MSa", 0.2), ("fine sand", "FSa", 0.063), ("silt", "Si", 0.002),
              ("clay", "Cl", 0.0)],
    "astm": [("boulders", "Bo", 300.0), ("cobbles", "Co", 75.0), ("coarse gravel", "CG", 19.0),
             ("fine gravel", "FG", 4.75), ("coarse sand", "CS", 2.0), ("medium sand", "MS", 0.425),
             ("fine sand", "FS", 0.075), ("fines", "F", 0.0)],
    "wentworth": [("boulders", "Bo", 256.0), ("cobbles", "Co", 64.0), ("pebbles", "Pb", 4.0),
                  ("granules", "Gr", 2.0), ("very coarse sand", "VCS", 1.0), ("coarse sand", "CS", 0.5),
                  ("medium sand", "MS", 0.25), ("fine sand", "FS", 0.125), ("very fine sand", "VFS", 0.0625),
                  ("silt", "Si", 0.0039), ("clay", "Cl", 0.0)],
}

#: Main fractions of each standard: (name, lower bound, upper bound) in mm.
MAIN = {
    "afnor": [("cobbles and boulders", 63.0, math.inf), ("gravel", 2.0, 63.0), ("sand", 0.063, 2.0),
              ("silt", 0.002, 0.063), ("clay", 0.0, 0.002)],
    "astm": [("cobbles and boulders", 75.0, math.inf), ("gravel", 4.75, 75.0), ("sand", 0.075, 4.75),
             ("fines", 0.0, 0.075)],
    "wentworth": [("cobbles and boulders", 64.0, math.inf), ("gravel", 2.0, 64.0), ("sand", 0.0625, 2.0),
                  ("silt", 0.0039, 0.0625), ("clay", 0.0, 0.0039)],
}

PERCENTILES = (5, 10, 15, 16, 25, 30, 50, 60, 75, 84, 85, 90, 95)


# ----------------------------------------------------------------------------
# monotone curve in log(size)
# ----------------------------------------------------------------------------
class Curve:
    """Percent passing as a monotone cubic (Fritsch-Carlson) of log10(size)."""

    def __init__(self, points: Sequence[Tuple[float, float]]) -> None:
        pts = sorted({round(math.log10(d), 12): p for d, p in points if d > 0}.items())
        self.x = [a for a, _ in pts]
        self.y = [b for _, b in pts]
        n = len(self.x)
        self.m = [0.0] * n
        if n < 2:
            return
        delta = [(self.y[i + 1] - self.y[i]) / (self.x[i + 1] - self.x[i]) for i in range(n - 1)]
        m = [0.0] * n
        m[0], m[-1] = delta[0], delta[-1]
        for i in range(1, n - 1):
            m[i] = 0.0 if delta[i - 1] * delta[i] <= 0 else (delta[i - 1] + delta[i]) / 2
        for i in range(n - 1):
            if delta[i] == 0:
                m[i] = m[i + 1] = 0.0
                continue
            a, b = m[i] / delta[i], m[i + 1] / delta[i]
            s = a * a + b * b
            if s > 9:
                t = 3 / math.sqrt(s)
                m[i], m[i + 1] = t * a * delta[i], t * b * delta[i]
        self.m = m

    @property
    def dmin(self) -> float:
        return 10 ** self.x[0]

    @property
    def dmax(self) -> float:
        return 10 ** self.x[-1]

    def _seg(self, i: int, x: float) -> float:
        x0, x1 = self.x[i], self.x[i + 1]
        h = x1 - x0
        t = (x - x0) / h
        h00, h10 = 2 * t ** 3 - 3 * t ** 2 + 1, t ** 3 - 2 * t ** 2 + t
        h01, h11 = -2 * t ** 3 + 3 * t ** 2, t ** 3 - t ** 2
        return h00 * self.y[i] + h10 * h * self.m[i] + h01 * self.y[i + 1] + h11 * h * self.m[i + 1]

    def passing(self, d: float) -> Optional[float]:
        """Percent passing size d (mm), or None outside the measured sizes."""
        if len(self.x) < 2:
            return None
        x = math.log10(d)
        if x < self.x[0] - 1e-9 or x > self.x[-1] + 1e-9:
            return None
        for i in range(len(self.x) - 1):
            if x <= self.x[i + 1] + 1e-12:
                return min(100.0, max(0.0, self._seg(i, max(x, self.x[i]))))
        return self.y[-1]

    def size(self, p: float) -> Optional[float]:
        """Size (mm) with p percent passing, or None when the curve does not reach p."""
        if len(self.x) < 2 or p < self.y[0] - 1e-9 or p > self.y[-1] + 1e-9:
            return None
        for i in range(len(self.x) - 1):
            if self.y[i] - 1e-9 <= p <= self.y[i + 1] + 1e-9:
                if abs(self.y[i + 1] - self.y[i]) < 1e-12:
                    return 10 ** self.x[i]
                lo, hi = self.x[i], self.x[i + 1]
                for _ in range(60):
                    mid = (lo + hi) / 2
                    if self._seg(i, mid) < p:
                        lo = mid
                    else:
                        hi = mid
                return 10 ** ((lo + hi) / 2)
        return None

    def sampled(self, n: int = 24) -> List[Tuple[float, float]]:
        out = []
        for i in range(len(self.x) - 1):
            for k in range(n):
                x = self.x[i] + (self.x[i + 1] - self.x[i]) * k / n
                out.append((10 ** x, self._seg(i, x)))
        if self.x:
            out.append((10 ** self.x[-1], self.y[-1]))
        return out


def phi(d: float) -> float:
    return -math.log2(d)


# ----------------------------------------------------------------------------
# one sample
# ----------------------------------------------------------------------------
@dataclass
class Analysis:
    sample: Sample
    standard: str
    rows: List[Dict[str, Any]] = field(default_factory=list)
    points: List[Tuple[float, float]] = field(default_factory=list)
    total: Optional[float] = None
    warnings: List[str] = field(default_factory=list)
    curve: Optional[Curve] = None

    def __post_init__(self) -> None:
        s = self.sample
        sieves = sorted(s.sieves, key=lambda v: -v.size)
        if s.by_mass:
            measured = sum(v.retained for v in sieves) + (s.pan or 0.0)
            total = s.total_mass if s.total_mass is not None else measured
            self.total = total
            if s.total_mass is not None:
                if s.washed_mass is not None:
                    washed = total - s.washed_mass
                    loss = s.washed_mass - (measured - (s.pan or 0.0)) - (s.pan or 0.0)
                    self.washed = washed
                    if abs(loss) > 0.01 * total:
                        self.warnings.append(f"'{s.name}': the sieved masses differ from the washed mass by "
                                             f"{abs(loss):.4g} ({100 * abs(loss) / total:.1f} %)")
                else:
                    loss = total - measured
                    if loss > 0.01 * total:
                        self.warnings.append(f"'{s.name}': {loss:.4g} of the {total:g} is missing after sieving "
                                             f"({100 * loss / total:.1f} %); it is counted as passing the "
                                             "finest sieve")
            cum = 0.0
            for v in sieves:
                cum += v.retained
                self.rows.append({"size": v.size, "retained": v.retained,
                                  "retained_percent": 100 * v.retained / total,
                                  "cumulative_retained_percent": 100 * cum / total,
                                  "passing": max(0.0, 100 * (total - cum) / total)})
            if s.pan is not None:
                self.rows.append({"size": 0.0, "retained": s.pan, "retained_percent": 100 * s.pan / total,
                                  "cumulative_retained_percent": 100 * (cum + s.pan) / total, "passing": 0.0})
        else:
            prev = 100.0
            for v in sieves:
                self.rows.append({"size": v.size, "retained_percent": prev - v.passing,
                                  "cumulative_retained_percent": 100 - v.passing, "passing": v.passing})
                prev = v.passing
        pts = [(r["size"], r["passing"]) for r in self.rows if r["size"] > 0]
        for d, p in s.hydrometer:
            if d <= 0:
                continue
            pts.append((d, p))
        pts.sort(key=lambda t: -t[0])
        # the curve must not rise toward the fines: hydrometer points above the finest sieve are capped
        fixed = []
        last = 101.0
        for d, p in pts:
            if p > last + 1e-6:
                self.warnings.append(f"'{s.name}': {p:g} % passing {d:g} mm is more than at a larger size; "
                                     f"{last:g} % is used")
                p = last
            fixed.append((d, p))
            last = p
        # the first sieve that retains nothing, or a point at 100 %, closes the curve above
        top = [t for t in fixed if t[1] >= 100 - 1e-9]
        if top:
            keep = top[-1]
            fixed = [t for t in fixed if t[0] <= keep[0]]
        self.points = fixed
        if len(fixed) >= 2:
            self.curve = Curve(fixed)

    # -- reading the curve ------------------------------------------------------------
    def P(self, d: float) -> Optional[float]:
        """Percent passing d (mm); 100 above a closed top, 0 below a curve that reaches 0, else None."""
        c = self.curve
        if d <= 0:
            return 0.0
        if c is None:
            return None
        if d >= c.dmax * (1 - 1e-9):
            if d <= c.dmax * (1 + 1e-9):
                return c.y[-1]
            return 100.0 if c.y[-1] >= 100 - 1e-9 else None
        if d <= c.dmin * (1 + 1e-9):
            if d >= c.dmin * (1 - 1e-9):
                return c.y[0]
            return 0.0 if c.y[0] <= 1e-9 else None
        return c.passing(d)

    def P_near(self, d: float, tol: float = 1.1) -> Tuple[Optional[float], Optional[float]]:
        """Percent passing d, or at the nearest end sieve when it lies within a factor ``tol`` of d.

        Returns (percent, size actually read); the second item is None when d itself was read.
        The 80 um and 75 um sieves stand in for each other this way, as is usual practice.
        """
        v = self.P(d)
        if v is not None or self.curve is None:
            return v, None
        c = self.curve
        for end, val in ((c.dmin, c.y[0]), (c.dmax, c.y[-1])):
            if max(end, d) / min(end, d) <= tol:
                return val, end
        return None, None

    def D(self, p: float) -> Optional[float]:
        return self.curve.size(p) if self.curve is not None else None

    @property
    def dmax(self) -> Optional[float]:
        """Smallest size through which everything passes (from the sieves)."""
        if not self.points:
            return None
        full = [d for d, p in self.points if p >= 100 - 1e-9]
        return min(full) if full else None

    def percentiles(self) -> Dict[str, float]:
        out = {}
        for p in PERCENTILES:
            d = self.D(p)
            if d is not None:
                out[f"D{p}"] = d
        return out

    def fractions(self, standard: Optional[str] = None) -> Dict[str, Optional[float]]:
        out: Dict[str, Optional[float]] = {}
        for name, lo, hi in MAIN[standard or self.standard]:
            p_hi = 100.0 if hi == math.inf else self.P_near(hi, 1.05)[0]
            p_lo = self.P_near(lo, 1.05)[0]
            out[name] = None if p_hi is None or p_lo is None else max(0.0, p_hi - p_lo)
            c = self.curve
            if out[name] is None and p_hi is not None and c is not None and lo < c.dmin < hi:
                out[f"{name} down to {c.dmin:g} mm"] = max(0.0, p_hi - c.y[0])
                out[f"finer than {c.dmin:g} mm"] = c.y[0]
        names = [m[0] for m in MAIN[standard or self.standard]]
        if "silt" in names and (out.get("silt") is None or out.get("clay") is None):
            upper = [m for m in MAIN[standard or self.standard] if m[0] == "silt"][0][2]
            fines = self.P(upper)
            if fines is not None:
                out["silt and clay"] = fines
        return out


# ----------------------------------------------------------------------------
# classifications
# ----------------------------------------------------------------------------
def a_line(ll: float) -> float:
    return 0.73 * (ll - 20)


def u_line(ll: float) -> float:
    return 0.9 * (ll - 8)


def fines_class(ll: Optional[float], pi: Optional[float], organic: bool = False) -> Optional[str]:
    """USCS symbol of fine soil from its limits: CL, CL-ML, ML, CH, MH, OL, OH."""
    if ll is None or pi is None:
        return None
    if organic:
        return "OL" if ll < 50 else "OH"
    above = pi >= a_line(ll) - 1e-9
    if ll < 50:
        if pi > 7 and above:
            return "CL"
        if 4 <= pi <= 7 and above:
            return "CL-ML"
        return "ML"
    return "CH" if above else "MH"


FINE_NAMES = {"CL": "lean clay", "CL-ML": "silty clay", "ML": "silt", "CH": "fat clay", "MH": "elastic silt",
              "OL": "organic clay or silt", "OH": "organic clay or silt"}


def uscs(a: Analysis) -> Dict[str, Any]:
    """Unified Soil Classification System (ASTM D2487), on the fraction finer than 75 mm."""
    s = a.sample
    p75 = a.P(75.0) if a.curve is not None else None
    if p75 is None and a.curve is not None and a.curve.dmax < 75 and a.curve.y[-1] >= 100 - 1e-9:
        p75 = 100.0
    p4 = a.P(4.75)
    p200, near200 = a.P_near(0.075)
    ll, pi = s.liquid_limit, s.plasticity_index
    if a.curve is None or p75 is None or p75 <= 0:
        fc = fines_class(ll, pi, s.organic)
        if fc:
            return {"symbol": fc, "name": FINE_NAMES[fc], "basis": "limits only (no grading)"}
        return {"symbol": None, "missing": "the curve from 75 mm down to 0.075 mm"}
    if p4 is None and a.curve.dmax < 4.75 and a.curve.y[-1] >= 100 - 1e-9:
        p4 = 100.0
    if p200 is None or p4 is None:
        lack = [t for t, v in (("0.075 mm (No. 200)", p200), ("4.75 mm (No. 4)", p4)) if v is None]
        return {"symbol": None, "missing": "the percentage passing " + " and ".join(lack)}
    F = 100 * p200 / p75
    gravel = 100 * (p75 - p4) / p75
    sand = 100 * (p4 - p200) / p75
    out: Dict[str, Any] = {"fines": round(F, 1), "sand": round(sand, 1), "gravel": round(gravel, 1)}
    if near200:
        out["note"] = f"the {near200 * 1000:g} um sieve stands in for 0.075 mm"
    fc = fines_class(ll, pi, s.organic)
    if F >= 50:
        if fc is None:
            out.update(symbol=None, candidates=["CL", "ML", "CL-ML", "CH", "MH"],
                       missing="the liquid limit and the plasticity index")
            return out
        name = FINE_NAMES[fc]
        coarse = 100 - F
        major = "sand" if sand >= gravel else "gravel"
        minor = "gravel" if major == "sand" else "sand"
        minor_pct = gravel if major == "sand" else sand
        if coarse >= 30:
            name = ("sandy " if major == "sand" else "gravelly ") + name
            if minor_pct >= 15:
                name += f" with {minor}"
        elif coarse >= 15:
            name += f" with {major}"
        out.update(symbol=fc, name=name)
        return out
    letter = "G" if gravel > sand else "S"
    d10, d30, d60 = a.D(10), a.D(30), a.D(60)
    cu = cc = None
    if d10 and d30 and d60:
        cu, cc = d60 / d10, d30 ** 2 / (d10 * d60)
    if cu is not None:
        well = (cu >= 4 if letter == "G" else cu >= 6) and 1 <= cc <= 3
    else:
        well = None
    grade = None if well is None else ("W" if well else "P")
    base = "gravel" if letter == "G" else "sand"
    other = "sand" if letter == "G" else "gravel"
    other_pct = sand if letter == "G" else gravel
    with_other = f" with {other}" if other_pct >= 15 else ""
    gname = {"W": "well-graded ", "P": "poorly graded "}
    if F < 5:
        if grade is None:
            out.update(symbol=None, candidates=[letter + "W", letter + "P"],
                       missing="D10 (the curve does not reach 10 % passing)")
            return out
        out.update(symbol=letter + grade, name=gname[grade] + base + with_other)
        return out
    fine_kind = None if fc is None else ("M" if fc in ("ML", "MH", "OL", "OH") else
                                         ("CM" if fc == "CL-ML" else "C"))
    if F <= 12:
        if grade is None or fine_kind is None:
            cands = [f"{letter}{g}-{letter}{k}" for g in ("W", "P") for k in ("M", "C")
                     if (grade is None or g == grade) and (fine_kind is None or k == fine_kind[-1:])]
            out.update(symbol=None, candidates=cands,
                       missing=" and ".join(m for m in ("D10" if grade is None else None,
                                                        "the limits of the fines" if fine_kind is None else None)
                                            if m))
            return out
        k = "M" if fine_kind == "M" else "C"
        word = "silt" if k == "M" else "clay"
        sym = f"{letter}{grade}-{letter}{k}"
        name = gname[grade] + base + f" with {word}" + (f" and {other}" if other_pct >= 15 else "")
        out.update(symbol=sym, name=name, dual=True)
        return out
    if fine_kind is None:
        out.update(symbol=None, candidates=[letter + "M", letter + "C", f"{letter}C-{letter}M"],
                   missing="the limits of the fines")
        return out
    if fine_kind == "M":
        sym, name = letter + "M", "silty " + base
    elif fine_kind == "C":
        sym, name = letter + "C", "clayey " + base
    else:
        sym, name = f"{letter}C-{letter}M", "silty, clayey " + base
    out.update(symbol=sym, name=name + with_other)
    return out


def aashto(a: Analysis) -> Dict[str, Any]:
    """AASHTO M 145 group and group index."""
    out = _aashto(a)
    near = a.P_near(0.075)[1]
    if near and a.P(0.075) is None:
        out["note"] = f"the {near * 1000:g} um sieve stands in for 0.075 mm"
    return out


def _aashto(a: Analysis) -> Dict[str, Any]:
    s = a.sample
    p10, p40 = a.P(2.0), a.P(0.425)
    p200, near200 = a.P_near(0.075)
    ll, pi = s.liquid_limit, s.plasticity_index
    if s.non_plastic:
        ll = ll if ll is not None else 0.0
    if p200 is None:
        return {"group": None, "missing": "the percentage passing 0.075 mm"}
    if p200 <= 35:
        if p10 is not None and p40 is not None and p10 <= 50 and p40 <= 30 and p200 <= 15 and \
                (pi is not None and pi <= 6):
            return {"group": "A-1-a", "group_index": 0, "description": "stone fragments, gravel and sand"}
        if p40 is not None and p40 <= 50 and p200 <= 25 and (pi is not None and pi <= 6):
            return {"group": "A-1-b", "group_index": 0, "description": "stone fragments, gravel and sand"}
        if p40 is not None and p40 >= 51 and p200 <= 10 and s.non_plastic:
            return {"group": "A-3", "group_index": 0, "description": "fine sand"}
        if ll is None or pi is None:
            return {"group": None, "candidates": ["A-1", "A-3", "A-2"], "missing": "the limits"}
        if pi <= 10:
            g = "A-2-4" if ll <= 40 else "A-2-5"
            return {"group": g, "group_index": 0, "description": "silty or clayey gravel and sand"}
        g = "A-2-6" if ll <= 40 else "A-2-7"
        gi = 0.01 * (p200 - 15) * (pi - 10)
        return {"group": g, "group_index": max(0, round(gi)), "description": "silty or clayey gravel and sand"}
    if ll is None or pi is None:
        return {"group": None, "candidates": ["A-4", "A-5", "A-6", "A-7"], "missing": "the limits"}
    if pi <= 10:
        g = "A-4" if ll <= 40 else "A-5"
        desc = "silty soil"
    elif ll <= 40:
        g, desc = "A-6", "clayey soil"
    else:
        g = "A-7-5" if pi <= ll - 30 else "A-7-6"
        desc = "clayey soil"
    gi = (p200 - 35) * (0.2 + 0.005 * (ll - 40)) + 0.01 * (p200 - 15) * (pi - 10)
    return {"group": g, "group_index": max(0, round(gi)), "description": desc}


GTR_NAMES = {
    "A1": "silts with little plasticity, loess, alluvial silts, fine sands with little plasticity",
    "A2": "clayey fine sands, silts, clays and marls with little plasticity",
    "A3": "clays and marly clays, very plastic silts",
    "A4": "very plastic clays and marly clays",
    "B1": "silty sands with very little silt", "B2": "clayey sands with very little clay",
    "B3": "silty gravels with very little silt", "B4": "clayey gravels with very little clay",
    "B5": "very silty sands and gravels", "B6": "clayey to very clayey sands and gravels",
    "D1": "clean alluvial sands, insensitive to water", "D2": "clean alluvial gravels, insensitive to water",
    "D3": "clean coarse materials (Dmax > 50 mm), insensitive to water",
}


def _gtr_fine(vbs: Optional[float], ip: Optional[float]) -> Optional[str]:
    if ip is not None:
        return "A1" if ip <= 12 else "A2" if ip <= 25 else "A3" if ip <= 40 else "A4"
    if vbs is not None:
        return "A1" if vbs <= 2.5 else "A2" if vbs <= 6 else "A3" if vbs <= 8 else "A4"
    return None


def gtr(a: Analysis) -> Dict[str, Any]:
    """French road earthworks classification (GTR, NF P 11-300), classes A, B, C and D."""
    s = a.sample
    dmax = a.dmax
    (t80, near80), t2 = a.P_near(0.080), a.P(2.0)
    vbs, ip = s.vbs, s.plasticity_index
    if a.curve is None:
        cls = _gtr_fine(vbs, ip)
        return {"class": None, "missing": "the grading (Dmax and the passing at 80 um)",
                **({"if_fine": cls} if cls else {})}
    if t80 is None:
        return {"class": None, "missing": "the percentage passing 80 um"}
    out: Dict[str, Any] = {"dmax": dmax, "passing_80um": round(t80, 1)}
    if near80:
        out["note"] = f"the {near80 * 1000:g} um sieve stands in for 80 um"
    if t2 is not None:
        out["passing_2mm"] = round(t2, 1)
    if dmax is None:
        out.update({"class": None, "missing": "Dmax (no sieve lets everything through)"})
        return out
    if dmax > 50:
        d0 = a.P(50.0)
        out["fraction_0_50"] = None if d0 is None else round(d0, 1)
        if t80 <= 12 and vbs is not None and vbs <= 0.1:
            out.update({"class": "D3", "name": GTR_NAMES["D3"]})
            return out
        sub = "C1" if d0 is not None and d0 > 80 else "C2" if d0 is not None and d0 < 60 else None
        out["c_note"] = "C1 when the 0/50 mm fraction is above 60 to 80 %, C2 below"
        fine = None
        if d0 and t2 is not None:
            fine = _gtr_small(100 * t80 / d0, min(100.0, 100 * t2 / d0), vbs, ip)
            out["fraction_0_50_class"] = fine.get("class") or fine.get("candidates")
        if sub is None:
            out.update({"class": None, "candidates": ["C1", "C2"],
                        "missing": "a clear 0/50 mm fraction (between 60 and 80 %)"})
        elif fine is not None and fine.get("class") and fine["class"][0] in "AB":
            out.update({"class": sub + fine["class"],
                        "name": f"coarse soil whose 0/50 mm fraction is {fine['class']} ({GTR_NAMES[fine['class']]})"})
        else:
            out.update({"class": sub, "name": "coarse soil with fines",
                        "missing": "the class of the 0/50 mm fraction" + (f" ({fine['missing']})"
                                                                          if fine and fine.get("missing") else "")})
        return out
    if t2 is None and t80 <= 12:
        out.update({"class": None, "missing": "the percentage passing 2 mm"})
        return out
    res = _gtr_small(t80, t2 if t2 is not None else 100.0, vbs, ip)
    if res.get("class"):
        res["name"] = GTR_NAMES[res["class"]]
    out.update(res)
    return out


def _gtr_small(t80: float, t2: float, vbs: Optional[float], ip: Optional[float]) -> Dict[str, Any]:
    """GTR class of a soil with Dmax <= 50 mm, from its passing at 80 um and 2 mm, VBS and Ip."""
    if t80 > 35:
        cls = _gtr_fine(vbs, ip)
        if cls is None:
            return {"class": None, "candidates": ["A1", "A2", "A3", "A4"], "missing": "Ip or VBS"}
        return {"class": cls, "basis": "Ip" if ip is not None else "VBS"}
    if t80 > 12:
        if ip is not None:
            return {"class": "B5" if ip <= 12 else "B6"}
        if vbs is not None:
            return {"class": "B5" if vbs <= 1.5 else "B6"}
        return {"class": None, "candidates": ["B5", "B6"], "missing": "VBS or Ip"}
    sandy = t2 > 70
    if vbs is None:
        return {"class": None, "candidates": ["D1", "B1", "B2"] if sandy else ["D2", "B3", "B4"],
                "missing": "VBS (methylene blue value)"}
    if vbs <= 0.1:
        return {"class": "D1" if sandy else "D2"}
    if vbs <= 0.2:
        return {"class": "B1" if sandy else "B3"}
    return {"class": "B2" if sandy else "B4"}


# ----------------------------------------------------------------------------
# sedimentology
# ----------------------------------------------------------------------------
def _band(value: float, bounds: Sequence[Tuple[float, str]], last: str) -> str:
    for b, name in bounds:
        if value < b:
            return name
    return last


def wentworth_name(d: float) -> str:
    for name, _, lo in CLASSES["wentworth"]:
        if d >= lo:
            return name
    return "clay"


def folk_ward(a: Analysis) -> Dict[str, Any]:
    """Folk and Ward (1957) graphic parameters in phi units."""
    ph = {}
    for n in (5, 16, 25, 50, 75, 84, 95):
        d = a.D(100 - n)  # phi_n: n % of the sample is coarser
        if d is not None:
            ph[n] = phi(d)
    out: Dict[str, Any] = {"phi": {f"phi{n}": round(v, 3) for n, v in sorted(ph.items())}}
    missing = [n for n in (5, 16, 25, 50, 75, 84, 95) if n not in ph]
    if all(n in ph for n in (16, 50, 84)):
        mz = (ph[16] + ph[50] + ph[84]) / 3
        out["mean_phi"] = round(mz, 3)
        out["mean_mm"] = round(2 ** -mz, 4)
        out["mean_class"] = wentworth_name(2 ** -mz)
        out["median_phi"] = round(ph[50], 3)
    if all(n in ph for n in (5, 16, 84, 95)):
        sig = (ph[84] - ph[16]) / 4 + (ph[95] - ph[5]) / 6.6
        out["sorting"] = round(sig, 3)
        out["sorting_class"] = _band(sig, [(0.35, "very well sorted"), (0.5, "well sorted"),
                                           (0.71, "moderately well sorted"), (1.0, "moderately sorted"),
                                           (2.0, "poorly sorted"), (4.0, "very poorly sorted")],
                                     "extremely poorly sorted")
    elif 16 in ph and 84 in ph:
        sig = (ph[84] - ph[16]) / 2
        out["graphic_sorting"] = round(sig, 3)
    if all(n in ph for n in (5, 16, 50, 84, 95)) and ph[84] > ph[16] and ph[95] > ph[5]:
        sk = (ph[16] + ph[84] - 2 * ph[50]) / (2 * (ph[84] - ph[16])) + \
             (ph[5] + ph[95] - 2 * ph[50]) / (2 * (ph[95] - ph[5]))
        out["skewness"] = round(sk, 3)
        out["skewness_class"] = _band(sk, [(-0.3, "very coarse skewed"), (-0.1, "coarse skewed"),
                                           (0.1, "symmetrical"), (0.3, "fine skewed")], "very fine skewed")
    if all(n in ph for n in (5, 25, 75, 95)) and ph[75] > ph[25]:
        kg = (ph[95] - ph[5]) / (2.44 * (ph[75] - ph[25]))
        out["kurtosis"] = round(kg, 3)
        out["kurtosis_class"] = _band(kg, [(0.67, "very platykurtic"), (0.9, "platykurtic"),
                                           (1.11, "mesokurtic"), (1.5, "leptokurtic"), (3.0, "very leptokurtic")],
                                      "extremely leptokurtic")
    if missing:
        out["percentiles_off_the_curve"] = [f"phi{n}" for n in missing]
    return out


def moments(a: Analysis) -> Optional[Dict[str, Any]]:
    """Logarithmic method of moments in phi, from the weight in each sieve interval."""
    rows = [r for r in a.rows if r.get("retained_percent") is not None]
    if len(rows) < 3:
        return None
    sizes = [r["size"] for r in rows]
    items = []
    for i, r in enumerate(rows):
        w = r["retained_percent"]
        if w <= 0:
            continue
        lo = sizes[i]
        hi = sizes[i - 1] if i > 0 else None
        if lo <= 0:  # pan: one phi class finer than the finest sieve
            lo_phi = phi(sizes[i - 1]) + 1
            mid = lo_phi - 0.5
        elif hi is None:  # on the top sieve: one phi class coarser
            mid = phi(lo) - 0.5
        else:
            mid = (phi(lo) + phi(hi)) / 2
        items.append((mid, w))
    tot = sum(w for _, w in items)
    if tot <= 0:
        return None
    mean = sum(m * w for m, w in items) / tot
    var = sum(w * (m - mean) ** 2 for m, w in items) / tot
    sd = math.sqrt(var)
    if sd == 0:
        return {"mean_phi": round(mean, 3), "sorting": 0.0}
    sk = sum(w * (m - mean) ** 3 for m, w in items) / (tot * sd ** 3)
    ku = sum(w * (m - mean) ** 4 for m, w in items) / (tot * sd ** 4)
    return {"mean_phi": round(mean, 3), "sorting": round(sd, 3), "skewness": round(sk, 3),
            "kurtosis": round(ku, 3), "note": "class midpoints; the top and pan classes are taken one phi wide"}


# ----------------------------------------------------------------------------
# facts
# ----------------------------------------------------------------------------
def _r(v: Optional[float], n: int = 3) -> Optional[float]:
    if v is None:
        return None
    if abs(v) >= 100:
        return round(v, 1)
    if abs(v) >= 1:
        return round(v, max(1, n - 1))
    digits = n - 1 - int(math.floor(math.log10(abs(v)))) if v else n
    return round(v, digits)


def grading(a: Analysis, cu: Optional[float], cc: Optional[float]) -> Optional[str]:
    if cu is None or cc is None:
        return None
    gravelly = (a.P(4.75) or 0) < 50 if a.P(4.75) is not None else False
    need = 4 if gravelly else 6
    if cu < 2:
        return "uniform (poorly graded)"
    if cu >= need and 1 <= cc <= 3:
        return "well graded"
    if cu >= need:
        return "gap graded (Cc out of 1 to 3)"
    return "poorly graded"


def analyse(spec: GrainSizeSpec) -> List[Analysis]:
    return [Analysis(s, spec.standard) for s in spec.samples]


def sample_facts(a: Analysis, spec: GrainSizeSpec) -> Dict[str, Any]:
    s = a.sample
    out: Dict[str, Any] = {"name": s.name}
    if s.by_mass:
        out["total_mass"] = _r(a.total, 4)
        out["sieved_mass"] = _r(sum(v.retained for v in s.sieves) + (s.pan or 0.0), 4)
    if a.rows:
        out["table"] = [{k: (_r(v, 4) if isinstance(v, float) else v) for k, v in r.items()} for r in a.rows]
    if a.curve is not None:
        dmax = a.dmax
        out["dmax_mm"] = dmax
        if dmax is None:
            out["dmax_note"] = f"coarser than {a.curve.dmax:g} mm, the largest sieve"
        pct = a.percentiles()
        out["percentiles_mm"] = {k: _r(v) for k, v in pct.items()}
        d10, d30, d60 = pct.get("D10"), pct.get("D30"), pct.get("D60")
        cu = d60 / d10 if d10 and d60 else None
        cc = d30 ** 2 / (d10 * d60) if d10 and d30 and d60 else None
        out["cu"] = _r(cu)
        out["cc"] = _r(cc)
        if cu is None:
            out["cu_note"] = (f"the curve stops at {a.curve.y[0]:.1f} % passing, above 10 %: D10, Cu and Cc "
                              "need a finer sieve or a hydrometer test")
        g = grading(a, cu, cc)
        if g:
            out["grading"] = g
        if pct.get("D25") and pct.get("D75"):
            out["trask_sorting"] = _r(math.sqrt(pct["D75"] / pct["D25"]))
        if d10 and 0.1 <= d10 <= 3 and cu is not None and cu < 5:
            out["hazen_permeability_m_per_s"] = _r(0.01 * d10 ** 2)
        elif d10:
            out["hazen_note"] = "Hazen's k = 0.01 D10^2 (m/s) holds for clean uniform sands only " \
                                "(0.1 <= D10 <= 3 mm, Cu < 5)"
        out["fractions_percent"] = {k: _r(v) for k, v in a.fractions().items()}
        for other in ("afnor", "astm", "wentworth"):
            if other != spec.standard:
                out.setdefault("fractions_other_standards", {})[other] = {
                    k: _r(v) for k, v in a.fractions(other).items()}
        out["passing_percent"] = {key: _r(a.P(d)) for key, d in (("80um", 0.080), ("75um", 0.075),
                                                                   ("2mm", 2.0), ("4.75mm", 4.75),
                                                                   ("0.425mm", 0.425), ("2um", 0.002))
                                  if a.P(d) is not None}
    if s.has_plasticity or s.non_plastic:
        pl: Dict[str, Any] = {"liquid_limit": s.liquid_limit, "plastic_limit": s.plastic_limit,
                              "plasticity_index": s.plasticity_index}
        if s.non_plastic:
            pl["non_plastic"] = True
        if s.has_plasticity:
            ll, pi = s.liquid_limit, s.plasticity_index
            pl["a_line_pi"] = round(a_line(ll), 1)
            pl["position"] = "above the A-line" if pi >= a_line(ll) else "below the A-line"
            if pi > u_line(ll) + 1e-9:
                pl["warning"] = "above the U-line: check the limits"
            pl["chart_zone"] = fines_class(ll, pi, s.organic)
            pl["plasticity"] = _band(pi, [(1e-9, "non-plastic"), (7, "slightly plastic"), (17, "plastic")],
                                     "highly plastic")
            clay = a.P(0.002) if a.curve is not None else None
            if clay and clay > 0:
                act = pi / clay
                pl["activity"] = _r(act)
                pl["activity_class"] = _band(act, [(0.75, "inactive"), (1.25, "normal")], "active")
            if s.water_content is not None and pi > 0:
                ic = (ll - s.water_content) / pi
                pl["consistency_index"] = _r(ic)
                pl["liquidity_index"] = _r(1 - ic)
                pl["consistency"] = _band(ic, [(0, "liquid"), (0.25, "very soft"), (0.5, "soft"), (0.75, "firm"),
                                               (1.0, "stiff")], "very stiff to hard")
        out["plasticity"] = pl
    if s.vbs is not None:
        out["vbs"] = s.vbs
    if "uscs" in spec.classification:
        out["uscs"] = uscs(a)
    if "aashto" in spec.classification:
        out["aashto"] = aashto(a)
    if "gtr" in spec.classification:
        out["gtr"] = gtr(a)
    fw = spec.folk_ward if spec.folk_ward is not None else (a.curve is not None)
    if fw and a.curve is not None:
        out["folk_ward"] = folk_ward(a)
        m = moments(a)
        if m:
            out["moments"] = m
    if a.warnings:
        out["warnings"] = a.warnings
    return out


def facts(spec: GrainSizeSpec) -> Dict[str, Any]:
    analyses = analyse(spec)
    return {"standard": spec.standard, "classification": list(spec.classification),
            "samples": [sample_facts(a, spec) for a in analyses]}
