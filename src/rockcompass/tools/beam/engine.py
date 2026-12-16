"""Beam analysis: reactions, shear force, bending moment and deflection of a straight beam.

Conventions (as in most strength of materials courses):

- loads are positive downward, reactions positive upward;
- V(x) is the sum of the vertical forces left of the section, upward
  positive, so that dM/dx = V;
- M(x) is positive when the bottom fibre is in tension (sagging);
- the deflection v(x) is positive upward and EI v'' = M.

Every load is written as a singularity function c <x - a>^n / n!, so the
moment, the shear, the slope and the deflection are exact piecewise
polynomials. The unknown reactions (one force per support, one moment per
fixed end) and the two integration constants come from one linear system:
equilibrium beyond the right end, zero deflection at every support and zero
slope at every fixed end. A statically determinate beam and a continuous or
propped beam are solved the same way.
"""

import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np

from .schema import BeamSpec

EPS = 1e-9


class BeamError(ValueError):
    """The beam cannot be solved (an unstable arrangement of supports)."""


@dataclass
class Term:
    """``c <x - a>^n / n!`` in the bending moment."""

    a: float
    n: int
    c: float

    def value(self, x: float, order: int, side: str) -> float:
        """The term integrated ``order`` times (``order`` = -1 is its derivative, the shear)."""
        k = self.n + order
        if k < 0:
            return 0.0
        active = x >= self.a - EPS if side == "+" else x > self.a + EPS
        if not active:
            return 0.0
        return self.c * (x - self.a) ** k / math.factorial(k)


def load_terms(spec: BeamSpec) -> List[Term]:
    """The applied loads as moment terms."""
    terms: List[Term] = []
    for p in spec.point_loads:
        terms.append(Term(p.x, 1, -p.value))
    for c in spec.couples:
        terms.append(Term(c.x, 0, -c.value))
    for d in spec.distributed_loads:
        q1, q2, x1, x2 = d.q_start, d.q_end, d.x_start, d.x_end
        k = (q2 - q1) / (x2 - x1)
        terms += [Term(x1, 2, -q1), Term(x2, 2, q1)]
        if abs(k) > EPS:
            terms += [Term(x1, 3, -k), Term(x2, 3, k), Term(x2, 2, k * (x2 - x1))]
    return terms


@dataclass
class BeamResult:
    length: float
    terms: List[Term]
    reactions: Dict[str, Dict[str, float]]
    key_x: List[float]
    c1: float
    c2: float
    shear_sign: int = 1
    redundants: int = 0
    shear_zeros: List[float] = field(default_factory=list)
    max_moment: Tuple[float, float] = (0.0, 0.0)
    max_sagging: Optional[Tuple[float, float]] = None
    max_hogging: Optional[Tuple[float, float]] = None
    max_deflection: Tuple[float, float] = (0.0, 0.0)   # (x, EI v)

    def _sum(self, x: float, order: int, side: str) -> float:
        return sum(t.value(x, order, side) for t in self.terms)

    def shear(self, x: float, side: str = "+") -> float:
        """V(x) just right (``+``) or just left (``-``) of x, in the chosen convention."""
        return self.shear_sign * self._sum(x, -1, side)

    def moment(self, x: float, side: str = "+") -> float:
        """M(x), sagging positive, just right or just left of x (a couple makes it jump)."""
        return self._sum(x, 0, side)

    def ei_slope(self, x: float) -> float:
        return self._sum(x, 1, "+") + self.c1

    def ei_deflection(self, x: float) -> float:
        """EI v(x), upward positive."""
        return self._sum(x, 2, "+") + self.c1 * x + self.c2

    def segments(self) -> List[Tuple[float, float]]:
        return list(zip(self.key_x, self.key_x[1:]))


def _polynomial(fn, x1: float, x2: float, degree: int) -> np.ndarray:
    """Coefficients of the polynomial that ``fn`` is on [x1, x2] (exact for that degree)."""
    xs = np.linspace(x1, x2, degree + 1)
    ys = np.array([fn(x) for x in xs])
    return np.polyfit(xs - x1, ys, degree)


def _roots_inside(coeffs: np.ndarray, x1: float, x2: float) -> List[float]:
    """Real roots of a polynomial (in x - x1) strictly inside (x1, x2)."""
    coeffs = np.trim_zeros(np.where(np.abs(coeffs) < 1e-12 * max(1.0, np.abs(coeffs).max()), 0.0, coeffs), "f")
    if len(coeffs) < 2:
        return []
    out = []
    for r in np.roots(coeffs):
        if abs(r.imag) < 1e-9:
            x = x1 + r.real
            if x1 + 1e-7 < x < x2 - 1e-7:
                out.append(float(x))
    return sorted(out)


def solve(spec: BeamSpec) -> BeamResult:
    """Reactions, then everything else, for any stable beam."""
    length = spec.length
    loads = load_terms(spec)
    supports = sorted(spec.supports, key=lambda s: s.x)
    fixed = [s for s in supports if s.type == "fixed"]

    # unknowns: one force per support, one moment per fixed end, then C1 and C2
    unknown_terms = [Term(s.x, 1, 1.0) for s in supports] + [Term(s.x, 0, -1.0) for s in fixed]
    size = len(unknown_terms) + 2
    rows, rhs = [], []
    beyond = length + 1e-6

    def row(order: int, x: float, side: str, c1: float, c2: float):
        coeffs = [t.value(x, order, side) for t in unknown_terms] + [c1, c2]
        rows.append(coeffs)
        rhs.append(-sum(t.value(x, order, side) for t in loads))

    row(-1, beyond, "+", 0.0, 0.0)          # no shear beyond the right end
    row(0, beyond, "+", 0.0, 0.0)           # no moment beyond the right end
    for s in supports:
        row(2, s.x, "+", s.x, 1.0)          # no deflection at a support
    for s in fixed:
        row(1, s.x, "+", 1.0, 0.0)          # no rotation at a fixed end

    matrix = np.array(rows, dtype=float)
    if np.linalg.matrix_rank(matrix, tol=1e-9 * max(1.0, length) ** 3) < size:
        raise BeamError("unstable beam: these supports do not hold it (add a support or a fixed end)")
    solution = np.linalg.solve(matrix, np.array(rhs, dtype=float))

    reactions: Dict[str, Dict[str, float]] = {}
    for i, s in enumerate(supports):
        reactions[s.name] = {"x": s.x, "V": float(solution[i]), "M": 0.0, "type": s.type}
    for j, s in enumerate(fixed):
        reactions[s.name]["M"] = float(solution[len(supports) + j])
    terms = loads + [Term(t.a, t.n, t.c * float(solution[i])) for i, t in enumerate(unknown_terms)]

    key = {0.0, length, *[s.x for s in supports], *[p.x for p in spec.point_loads],
           *[c.x for c in spec.couples]}
    for d in spec.distributed_loads:
        key |= {d.x_start, d.x_end}
    key_x = sorted({round(k, 9) for k in key})
    res = BeamResult(length, terms, reactions, key_x, float(solution[-2]), float(solution[-1]),
                     shear_sign=1 if spec.shear_convention == "left" else -1,
                     redundants=len(supports) + len(fixed) - 2)

    # zeros of the shear and extreme moments
    candidates: List[Tuple[float, float]] = []
    for x in key_x:
        for side in ("-", "+"):
            if (side == "-" and x <= 0) or (side == "+" and x >= length):
                continue
            candidates.append((x, res.moment(x, side)))
    zeros: List[float] = []
    extremes_v: List[Tuple[float, float]] = [(x, res.ei_deflection(x)) for x in key_x]
    for x1, x2 in res.segments():
        # inside a segment the shear is a polynomial of degree 2 at most
        shear_poly = _polynomial(lambda x: res._sum(min(max(x, x1 + EPS * 10), x2 - EPS * 10), -1, "+"),
                                 x1, x2, 2)
        for z in _roots_inside(shear_poly, x1, x2):
            zeros.append(z)
            candidates.append((z, res.moment(z)))
        slope_poly = _polynomial(lambda x: res.ei_slope(min(max(x, x1), x2)), x1, x2, 4)
        for z in _roots_inside(slope_poly, x1, x2):
            extremes_v.append((z, res.ei_deflection(z)))
    res.shear_zeros = zeros
    if candidates:
        res.max_moment = max(candidates, key=lambda c: abs(c[1]))
        sag = [c for c in candidates if c[1] > EPS]
        hog = [c for c in candidates if c[1] < -EPS]
        res.max_sagging = max(sag, key=lambda c: c[1]) if sag else None
        res.max_hogging = min(hog, key=lambda c: c[1]) if hog else None
    res.max_deflection = max(extremes_v, key=lambda c: abs(c[1]))
    return res


def _round(value: float, decimals: int = 4) -> float:
    return round(value, decimals) + 0.0


def facts(spec: BeamSpec, res: Optional[BeamResult] = None) -> Dict[str, object]:
    """Values computed from the beam: the statement and the solution must say the same thing."""
    res = res or solve(spec)
    fu, lu = spec.force_unit, spec.length_unit
    r = _round
    total = sum(p.value for p in spec.point_loads) + sum(
        (d.q_start + d.q_end) / 2 * (d.x_end - d.x_start) for d in spec.distributed_loads)
    out: Dict[str, object] = {
        "units": {"force": fu, "length": lu, "moment": f"{fu}*{lu}"},
        "statically_indeterminate": res.redundants > 0,
        "degree_of_indeterminacy": max(0, res.redundants),
        "total_load": r(total),
        "reactions": {},
    }
    for name, react in res.reactions.items():
        entry: Dict[str, object] = {"x": r(react["x"]), "type": react["type"], "vertical": r(react["V"])}
        if react["type"] == "fixed":
            entry["moment"] = r(react["M"])
        out["reactions"][name] = entry
    out["shear_at_key_points"] = [
        {"x": r(x), **({"left": r(res.shear(x, "-"))} if x > 0 else {}),
         **({"right": r(res.shear(x, "+"))} if x < res.length else {})} for x in res.key_x]
    out["moment_at_key_points"] = [
        {"x": r(x), **({"left": r(res.moment(x, "-"))} if x > 0 else {}),
         **({"right": r(res.moment(x, "+"))} if x < res.length else {})} for x in res.key_x]
    xm, mm = res.max_moment
    out["max_moment"] = {"value": r(mm), "x": r(xm)}
    if res.max_sagging:
        out["max_sagging_moment"] = {"value": r(res.max_sagging[1]), "x": r(res.max_sagging[0])}
    if res.max_hogging:
        out["max_hogging_moment"] = {"value": r(res.max_hogging[1]), "x": r(res.max_hogging[0])}
    out["max_shear"] = r(max(abs(res.shear(x, s)) for x in res.key_x for s in ("-", "+")))
    if res.shear_zeros:
        out["zero_shear_at"] = [r(z) for z in res.shear_zeros]
    xd, ei_v = res.max_deflection
    deflection: Dict[str, object] = {"x": r(xd), "EI_times_deflection": r(ei_v)}
    if spec.EI:
        deflection["value"] = r(ei_v / spec.EI, 8)
        deflection["unit"] = lu
        if lu in ("m", "cm"):
            deflection["value_mm"] = r(ei_v / spec.EI * (1000 if lu == "m" else 10), 4)
    out["max_deflection"] = deflection
    out["conventions"] = (
        ("V(x) is the sum of the forces left of the section, upward positive"
         if spec.shear_convention == "left" else "V(x) is minus the sum of the forces left of the section")
        + "; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
    )
    return out


def check_equilibrium(res: BeamResult, tolerance: float = 1e-6) -> bool:
    """Shear and moment vanish beyond the right end."""
    beyond = res.length + 1e-6
    scale = max(1.0, max((abs(t.c) for t in res.terms), default=1.0)) * max(1.0, res.length) ** 2
    return abs(res._sum(beyond, -1, "+")) < tolerance * scale and abs(res._sum(beyond, 0, "+")) < tolerance * scale


__all__: Sequence[str] = ("BeamError", "BeamResult", "Term", "check_equilibrium", "facts", "load_terms", "solve")
