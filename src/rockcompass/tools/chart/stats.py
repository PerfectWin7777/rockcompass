"""The statistics behind the charts, in plain Python (no LaTeX here)."""

import math
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple

from .schema import BoxSeries, Histogram, Signal


# ------------------------------------------------------------------ quartiles
def median(values: Sequence[float]) -> float:
    data = sorted(values)
    n = len(data)
    middle = n // 2
    return data[middle] if n % 2 else (data[middle - 1] + data[middle]) / 2


def quartiles(values: Sequence[float], method: str) -> Tuple[float, float, float]:
    """Q1, median and Q3 of a data set.

    ``tukey``: Q1 and Q3 are the medians of the lower and upper halves (the
    median itself is left out of both halves when the count is odd).
    ``rank``: Q1 is the smallest value with at least 25% of the data at or
    below it, Q3 the smallest with at least 75%.
    ``linear``: linear interpolation between ranks (spreadsheets, numpy).
    """
    data = sorted(values)
    n = len(data)
    med = median(data)
    if n == 1:
        return data[0], data[0], data[0]
    if method == "tukey":
        half = n // 2
        return median(data[:half]), med, median(data[half + (n % 2):])
    if method == "rank":
        return data[math.ceil(n / 4) - 1], med, data[math.ceil(3 * n / 4) - 1]

    def at(fraction: float) -> float:
        position = fraction * (n - 1)
        low = math.floor(position)
        high = min(low + 1, n - 1)
        return data[low] + (position - low) * (data[high] - data[low])

    return at(0.25), med, at(0.75)


@dataclass
class Box:
    name: Optional[str]
    minimum: float
    q1: float
    median: float
    q3: float
    maximum: float
    whisker_low: float
    whisker_high: float
    outliers: List[float]
    mean: Optional[float]
    count: Optional[int]


def box(series: BoxSeries, method: str, with_outliers: bool) -> Box:
    if series.summary is not None:
        s = series.summary
        return Box(series.name, s.minimum, s.q1, s.median, s.q3, s.maximum, s.minimum, s.maximum, [], None, None)
    data = sorted(series.values)
    q1, med, q3 = quartiles(data, method)
    low, high, outliers = data[0], data[-1], []
    if with_outliers:
        iqr = q3 - q1
        fence_low, fence_high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        inside = [v for v in data if fence_low <= v <= fence_high]
        outliers = [v for v in data if v < fence_low or v > fence_high]
        low, high = min(inside), max(inside)
    return Box(series.name, data[0], q1, med, q3, data[-1], low, high, outliers,
               sum(data) / len(data), len(data))


# ------------------------------------------------------------------ histogram
@dataclass
class Bar:
    lower: float
    upper: float
    count: float
    height: float


def histogram(spec: Histogram) -> Tuple[List[Bar], bool]:
    """The bars, and whether their heights are densities."""
    classes = sorted(spec.classes, key=lambda c: c.lower)
    widths = [c.upper - c.lower for c in classes]
    density = spec.heights == "density" or (spec.heights == "auto" and max(widths) - min(widths) > 1e-9)
    bars = [Bar(c.lower, c.upper, c.count, c.count / w if density else c.count) for c, w in zip(classes, widths)]
    return bars, density


def weighted_median(xs: Sequence[float], weights: Sequence[float]) -> float:
    """Median of a discrete variable given with its counts.

    The data sorted in order; with an even total the median is the mean of the two middle values."""
    pairs = sorted((x, w) for x, w in zip(xs, weights) if w > 0)
    total = sum(w for _, w in pairs)

    def value_at(rank: float) -> float:
        seen = 0.0
        for x, w in pairs:
            seen += w
            if seen >= rank - 1e-9:
                return x
        return pairs[-1][0]

    if abs(total - round(total)) < 1e-9 and round(total) % 2 == 0:
        n = round(total)
        return (value_at(n / 2) + value_at(n / 2 + 1)) / 2
    return value_at(total / 2)


def grouped_summary(bars: List[Bar]) -> Dict[str, float]:
    """Mean and standard deviation estimated with the midpoints of the classes."""
    total = sum(b.count for b in bars)
    if total <= 0:
        return {"total": total}
    mids = [(b.lower + b.upper) / 2 for b in bars]
    mean = sum(m * b.count for m, b in zip(mids, bars)) / total
    variance = sum(b.count * (m - mean) ** 2 for m, b in zip(mids, bars)) / total
    return {"total": total, "mean": mean, "standard_deviation": math.sqrt(variance)}


# ----------------------------------------------------------------- regression
@dataclass
class Fit:
    slope: float
    intercept: float
    r: Optional[float]
    mean_x: float
    mean_y: float
    count: int


def regression(points: Sequence[Tuple[float, float]]) -> Fit:
    n = len(points)
    mx = sum(p[0] for p in points) / n
    my = sum(p[1] for p in points) / n
    sxx = sum((p[0] - mx) ** 2 for p in points)
    syy = sum((p[1] - my) ** 2 for p in points)
    sxy = sum((p[0] - mx) * (p[1] - my) for p in points)
    slope = sxy / sxx
    r = sxy / math.sqrt(sxx * syy) if syy > 0 else None
    return Fit(slope, my - slope * mx, r, mx, my, n)


def describe(values: Sequence[float]) -> Dict[str, float]:
    n = len(values)
    mean = sum(values) / n
    return {
        "count": n,
        "total": sum(values),
        "mean": mean,
        "standard_deviation": math.sqrt(sum((v - mean) ** 2 for v in values) / n),
        "minimum": min(values),
        "maximum": max(values),
    }


# ------------------------------------------------------------------- signals
def signal_value(s: Signal, t: float) -> float:
    """The value of a signal at time t (seconds)."""
    angle = 2 * math.pi * t / s.T + s.phase
    if s.waveform == "sine":
        base = math.sin(angle)
    elif s.waveform == "cosine":
        base = math.cos(angle)
    else:
        cycle = (angle / (2 * math.pi)) % 1.0
        if s.waveform == "square":
            base = 1.0 if cycle < 0.5 else -1.0
        elif s.waveform == "triangle":
            base = 4 * cycle - 1 if cycle < 0.5 else 3 - 4 * cycle
        else:  # sawtooth
            base = 2 * cycle - 1
    decay = math.exp(-t / s.damping) if s.damping else 1.0
    return s.offset + s.amplitude * decay * base


def corner_times(s: Signal, t0: float, t1: float) -> List[float]:
    """The times where a square, triangle or sawtooth signal changes slope, in [t0, t1]."""
    # cycle fraction 0 at t = (k - phase/2pi) T
    shift = -s.phase / (2 * math.pi) * s.T
    fractions = {"square": (0.0, 0.5), "triangle": (0.0, 0.5), "sawtooth": (0.0,)}[s.waveform]
    times = []
    k = math.floor((t0 - shift) / s.T) - 1
    while True:
        base = shift + k * s.T
        if base > t1:
            break
        for f in fractions:
            t = base + f * s.T
            if t0 <= t <= t1:
                times.append(t)
        k += 1
    return sorted(times)


def polyline(s: Signal, t0: float, t1: float) -> List[Tuple[float, float]]:
    """Exact vertices of a square, triangle or sawtooth signal between t0 and t1."""
    eps = 1e-9 * s.T
    # the ends take the value inside the window, so no jump is drawn on the edges
    points: List[Tuple[float, float]] = [(t0, signal_value(s, t0 + eps))]
    for t in corner_times(s, t0, t1):
        if t <= t0 + eps or t >= t1 - eps:
            continue
        if s.waveform in ("square", "sawtooth"):
            # a vertical jump: the value just before and just after the corner
            points.append((t, signal_value(s, t - eps)))
            points.append((t, signal_value(s, t + eps)))
        else:
            points.append((t, signal_value(s, t)))
    points.append((t1, signal_value(s, t1 - eps)))
    return points


def time_shift(reference: Signal, other: Signal) -> Tuple[float, float]:
    """Phase difference (radians, in (-pi, pi]) and time shift (seconds) of ``other`` behind ``reference``.

    A positive time shift means that ``other`` lags behind ``reference``.
    """
    def start_phase(s: Signal) -> float:
        return s.phase + (math.pi / 2 if s.waveform == "cosine" else 0.0)

    delta = start_phase(reference) - start_phase(other)
    delta = (delta + math.pi) % (2 * math.pi) - math.pi
    if delta <= -math.pi + 1e-12:
        delta = math.pi
    return delta, delta / (2 * math.pi) * reference.T
