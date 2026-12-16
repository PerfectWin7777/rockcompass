"""Computations of the ``rose_diagram`` tool: classes, frequencies and circular statistics.

For axes (``axial``) the directions are folded into 0 to 180 degrees and
their mean is found by doubling the angles, the usual method for axial data;
the mean resultant length R is that of the doubled angles. For oriented
directions the angles are used as they are. In both cases R goes from 0 (no
preferred direction) to 1 (all directions equal).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence

from .schema import RoseSpec


@dataclass
class RoseClass:
    start: float
    end: float
    count: float
    percent: float


@dataclass
class RoseResult:
    n: int
    total: float
    classes: List[RoseClass]
    modal: List[RoseClass]
    mean: Optional[float]
    resultant: float
    span: float


def fold(value: float, axial: bool) -> float:
    v = value % 360.0
    return v % 180.0 if axial else v


def classes(spec: RoseSpec) -> RoseResult:
    span = 180.0 if spec.axial else 360.0
    w = spec.bin_width
    n_bins = int(round(span / w))
    weights = spec.weights or [1.0] * len(spec.values)
    counts = [0.0] * n_bins
    for value, weight in zip(spec.values, weights):
        v = fold(value, spec.axial)
        k = int(math.floor(v / w + 1e-9)) % n_bins
        counts[k] += weight
    total = sum(counts)
    cls = [RoseClass(k * w, (k + 1) * w, counts[k], 100.0 * counts[k] / total) for k in range(n_bins)]
    top = max(counts)
    modal = [c for c in cls if abs(c.count - top) < 1e-9]
    # circular mean
    factor = 2.0 if spec.axial else 1.0
    C = sum(wt * math.cos(math.radians(factor * v)) for v, wt in zip(spec.values, weights))
    S = sum(wt * math.sin(math.radians(factor * v)) for v, wt in zip(spec.values, weights))
    R = math.hypot(C, S) / total
    mean = None
    if R > 1e-9:
        mean = (math.degrees(math.atan2(S, C)) / factor) % span
    return RoseResult(n=len(spec.values), total=total, classes=cls, modal=modal, mean=mean, resultant=R,
                      span=span)


def nice_step(top: float) -> float:
    """A round step that cuts the scale into 2 to 5 circles."""
    if top <= 0:
        return 1.0
    raw = top / 4.0
    mag = 10 ** math.floor(math.log10(raw))
    for m in (1, 2, 2.5, 5, 10):
        if m * mag >= raw:
            return m * mag
    return 10 * mag


def scale_max(spec: RoseSpec, res: RoseResult) -> tuple:
    """The outer value of the scale and the values of its circles."""
    values = [c.percent if spec.unit == "percent" else c.count for c in res.classes]
    top = max(values)
    step = nice_step(top)
    if spec.unit == "count" and step < 1:
        step = 1.0
    k = max(1, int(math.ceil(top / step - 1e-9)))
    outer = k * step
    return outer, [step * i for i in range(1, k + 1)]


def radius_of(value: float, outer: float, R: float, scale: str) -> float:
    if outer <= 0:
        return 0.0
    f = max(0.0, value) / outer
    return R * (math.sqrt(f) if scale == "area" else f)


def fmt_dir(a: float) -> str:
    return f"{int(round(a)) % 360:03d}"


def _g(x: float) -> str:
    return f"{x:.1f}".rstrip("0").rstrip(".")


def facts(spec: RoseSpec) -> Dict[str, object]:
    res = classes(spec)
    out: Dict[str, object] = {
        "n": res.n,
        "axial": spec.axial,
        "bin_width": spec.bin_width,
        "classes": [{"from": c.start, "to": c.end, "count": round(c.count, 3), "percent": round(c.percent, 2)}
                    for c in res.classes],
        "modal_class": [f"{fmt_dir(c.start)}-{fmt_dir(c.end) if c.end < 360 else '360'}" for c in res.modal],
        "mean_direction": round(res.mean, 1) if res.mean is not None else None,
        "mean_resultant_length": round(res.resultant, 3),
        "circular_variance": round(1 - res.resultant, 3),
    }
    if spec.axial and res.mean is not None:
        out["mean_axis"] = f"{fmt_dir(res.mean)}-{fmt_dir((res.mean + 180) % 360)}"
    if spec.weights is not None:
        out["total_weight"] = round(res.total, 3)
    return out
