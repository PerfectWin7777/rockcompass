"""Computations of the ``dipole_characteristic`` tool: U as a function of I, or I of U, and their meeting."""

import math
from typing import Any, Callable, Dict, List, Optional, Tuple

import numpy as np

from .._physics import require, sig

GENERATORS = ("generator", "current_generator")
Point = Tuple[float, float]


def _monotone(points: List[Point]) -> Callable[[float], float]:
    """A smooth curve through points that never overshoots them (Fritsch and Carlson's cubic), x increasing."""
    x, y = np.array([p[0] for p in points], float), np.array([p[1] for p in points], float)
    h = np.diff(x)
    d = np.diff(y) / h
    m = np.concatenate([[d[0]], (d[:-1] + d[1:]) / 2, [d[-1]]])
    for k in range(len(d)):
        if d[k] == 0:
            m[k] = m[k + 1] = 0.0
        else:
            a, b = m[k] / d[k], m[k + 1] / d[k]
            if a < 0:
                m[k] = 0.0
            if b < 0:
                m[k + 1] = 0.0
            size = math.hypot(a, b)
            if size > 3:
                m[k], m[k + 1] = 3 * a / size * d[k], 3 * b / size * d[k]

    def f(v: float) -> float:
        k = int(min(max(np.searchsorted(x, v) - 1, 0), len(h) - 1))
        t = (v - x[k]) / h[k]
        if t < 0 or t > 1:                             # beyond the points: along the last tangent
            end = 0 if t < 0 else -1
            return float(y[end] + m[end] * (v - x[end]))
        return float(y[k] * (1 + 2 * t) * (1 - t) ** 2 + m[k] * h[k] * t * (1 - t) ** 2 + y[k + 1] * t * t * (3 - 2 * t)
                     + m[k + 1] * h[k] * t * t * (t - 1))

    return f


def curve(spec: Any, d: Any, imax: float, umax: float, imin: float = 0.0, umin: float = 0.0) -> List[Point]:
    """The characteristic as (U, I) points, wide enough to leave the frame."""
    k = d.kind
    r = d.resistance or 0.0
    big_i, big_u = 1.3 * imax, 1.3 * umax
    if k == "resistor":
        s = max(big_u, r * big_i)
        return [(-s, -s / r) if umin < 0 else (0.0, 0.0), (s, s / r)] if r else [(0.0, 0.0), (0.0, big_i)]
    if k == "generator":
        return [(d.emf, 0.0), (0.0, d.emf / r)] if r else [(d.emf, 0.0), (d.emf, big_i)]
    if k == "current_generator":
        return [(0.0, d.current), (big_u, d.current - (big_u / r if r else 0.0))]
    if k == "receiver":
        return [(0.0, 0.0), (d.emf, 0.0), (d.emf + r * big_i, big_i)]
    if k in ("diode", "led", "zener"):
        forward = 0.6 if k == "zener" else threshold(d)
        out = [(min(-big_u, 1.3 * umin), 0.0)]
        if k == "zener":
            z = threshold(d)
            low = 1.3 * abs(imin)
            out = [(-z - r * low, -low), (-z, 0.0)]
        return out + [(forward, 0.0), (forward + r * big_i, big_i)]
    points = sorted(d.points)
    if k == "lamp":
        if points[0][0] > 0:
            points = [(0.0, 0.0)] + points
        f = _monotone(points)
        return [(points[0][0] + (points[-1][0] - points[0][0]) * j / 160,
                 f(points[0][0] + (points[-1][0] - points[0][0]) * j / 160)) for j in range(161)]
    return points


def threshold(d: Any) -> float:
    return d.threshold if d.threshold is not None else {"led": 1.8, "zener": 5.1}.get(d.kind, 0.6)


def _voltage(points: List[Point], i: float) -> Optional[float]:
    """The voltage of a receiver at a current, along its curve (which rises with U)."""
    best = None
    for (u0, i0), (u1, i1) in zip(points, points[1:]):
        if i1 > i0 and i0 <= i <= i1:
            u = u0 + (u1 - u0) * (i - i0) / (i1 - i0)
            best = u if best is None else max(best, u)
    return best


def series_curve(curves: List[List[Point]], imax: float) -> List[Point]:
    out = []
    for k in range(401):
        i = imax * 1.2 * k / 400
        values = [_voltage(c, i) for c in curves]
        if all(v is not None for v in values):
            out.append((sum(values), i))
    return out


def meeting(a: List[Point], b: List[Point]) -> Optional[Point]:
    """The first crossing of two polylines with a positive current."""
    for (x1, y1), (x2, y2) in zip(a, a[1:]):
        for (x3, y3), (x4, y4) in zip(b, b[1:]):
            den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
            if abs(den) < 1e-300:
                continue
            t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
            s = ((x1 - x3) * (y1 - y2) - (y1 - y3) * (x1 - x2)) / den
            if -1e-12 <= t <= 1 + 1e-12 and -1e-12 <= s <= 1 + 1e-12:
                u, i = x1 + t * (x2 - x1), y1 + t * (y2 - y1)
                if i > 1e-12:
                    return u, i
    return None


def solve(spec: Any) -> Dict[str, Any]:
    names = [d.label or f"{d.kind}_{k}" for k, d in enumerate(spec.dipoles, 1)]
    for d, name in zip(spec.dipoles, names):
        if d.kind in ("generator", "receiver"):
            require(spec.qualitative, **{f"{name}: emf": d.emf, f"{name}: resistance (0 for an ideal one)": d.resistance})
        if d.kind == "resistor":
            require(spec.qualitative, **{f"{name}: resistance": d.resistance})
        if d.kind == "current_generator":
            require(spec.qualitative, **{f"{name}: current": d.current})
    dipoles = spec.dipoles
    if spec.qualitative:
        defaults = {"generator": {"emf": 6.0, "resistance": 2.0}, "receiver": {"emf": 2.0, "resistance": 1.5},
                    "resistor": {"resistance": 3.0}, "current_generator": {"current": 2.0}}
        dipoles = [d.model_copy(update={k: v for k, v in defaults.get(d.kind, {}).items() if getattr(d, k) is None})
                   for d in dipoles]
    # the frame: the generators' own intercepts, the measured points, or the resistors' under a usual voltage
    us = [d.emf for d in dipoles if d.kind == "generator"] + [u for d in dipoles for u, _ in d.points]
    cs = [d.emf / d.resistance for d in dipoles if d.kind == "generator" and d.resistance] + \
         [i for d in dipoles for _, i in d.points] + [1.4 * d.current for d in dipoles if d.kind == "current_generator"]
    if not us:
        us = [max([1.8 * d.emf for d in dipoles if d.kind == "receiver"] +
                  [2.2 * threshold(d) for d in dipoles if d.kind in ("diode", "led", "zener")] + [0]) or 10.0]
    if not cs:
        rs = [max(us) / d.resistance for d in dipoles if d.kind == "resistor" and d.resistance] + \
             [(max(us) - d.emf) / d.resistance for d in dipoles if d.kind == "receiver" and d.resistance and max(us) > d.emf]
        cs = [min(rs)] if rs else [0.05]
    umax, imax = 1.1 * max(us), 1.16 * max(cs)
    umin = min([0.0] + us + [-1.25 * threshold(d) for d in dipoles if d.kind == "zener"] +
               [-0.35 * umax for d in dipoles if d.kind in ("diode", "led")])
    imin = min([0.0] + cs + [-0.7 * imax for d in dipoles if d.kind == "zener"])
    if spec.voltage_range:
        umin, umax = spec.voltage_range
    if spec.current_range:
        imin, imax = spec.current_range
    curves = [curve(spec, d, imax, umax, imin, umin) for d in dipoles]
    receivers = [k for k, d in enumerate(dipoles) if d.kind not in GENERATORS]
    total = series_curve([curves[k] for k in receivers], imax) if spec.series and len(receivers) > 1 else None
    fits, points = {}, []
    facts: Dict[str, Any] = {"axes": spec.axes, "formulas": {
        "generator": "U = E - r I", "receiver": "U = E' + r' I", "resistor": "U = R I",
        "operating_point": "same U and same I on both curves"}}
    rows = []
    for k, (d, name) in enumerate(zip(dipoles, names)):
        row: Dict[str, Any] = {"dipole": name, "kind": d.kind}
        if d.kind == "generator" and d.resistance and not spec.qualitative:
            row["short_circuit_current_A"] = sig(d.emf / d.resistance)
        if d.kind == "measured" and d.fit:
            u, i = np.array([q[0] for q in d.points]), np.array([q[1] for q in d.points])
            slope, start = np.polyfit(i, u, 1)
            fits[k] = (float(slope), float(start))
            rest = u - (slope * i + start)
            r2 = 1 - float((rest ** 2).sum() / max(((u - u.mean()) ** 2).sum(), 1e-300))
            if slope < 0:
                row.update(fit="generator: U = E - r I", emf_V=sig(start), internal_resistance_ohm=sig(-slope))
            else:
                row.update(fit="U = E' + R I", resistance_ohm=sig(slope), voltage_at_zero_current_V=sig(start))
            row["R2"] = round(r2, 4)
        if d.kind == "lamp" and not spec.qualitative:
            row["resistances_ohm"] = [{"at_V": sig(u), "R": sig(u / i)} for u, i in sorted(d.points) if i > 0]
        rows.append(row)
    if spec.show.operating_point:
        for g in (k for k, d in enumerate(dipoles) if d.kind in GENERATORS):
            targets = [(spec.series, total)] if total else [(names[k], curves[k]) for k in receivers]
            for name, c in targets:
                p = meeting(curves[g], c) if c else None
                if p:
                    points.append((names[g], name, p))
    facts["dipoles"] = rows
    if points and not spec.qualitative:
        facts["operating_points"] = [{"generator": g, "receiver": n, "voltage_V": sig(u), "current_A": sig(i),
                                      "power_W": sig(u * i)} for g, n, (u, i) in points]
    return {"dipoles": dipoles, "names": names, "curves": curves, "total": total, "fits": fits, "points": points,
            "box": (umin, umax, imin, imax), "facts": facts}
