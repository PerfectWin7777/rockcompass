"""Reinforced concrete engine: the place of every bar and stirrup, the detailing checks, the facts.

Detailing rules checked (Eurocode 2 and BAEL 91, as taught):

- clear horizontal spacing between the bars of a layer >= max(bar diameter, 2 cm);
- clear vertical spacing between two layers >= max(bar diameter, 2 cm);
- the bars and the stirrup fit in the section with their cover;
- the bars of a footing mesh are at most 25 cm apart.

A reinforcement that cannot be built raises :class:`ConcreteError`, whose
message says what to change.
"""

import math
from dataclasses import dataclass, field
from typing import Any, Dict, List, Tuple

from .schema import BarGroup, ReinforcedConcreteSpec


class ConcreteError(ValueError):
    """A reinforcement that does not fit or breaks a detailing rule."""


@dataclass
class Bar:
    x: float
    y: float
    diameter: int       # mm


@dataclass
class Layout:
    bars: List[Bar] = field(default_factory=list)
    groups: List[Tuple[BarGroup, List[Bar], str]] = field(default_factory=list)   # (group, bars, role)
    clear_spacing: Dict[str, float] = field(default_factory=dict)                 # cm
    stirrup_rect: Tuple[float, float, float, float] = (0, 0, 0, 0)                # centre line of the stirrup
    effective_depth: float = 0.0


def bar_label(spec: ReinforcedConcreteSpec, g: BarGroup, count: int = None) -> str:
    n = g.count if count is None else count
    return {"phi": f"{n} Ø{g.diameter}", "HA": f"{n} HA {g.diameter}",
            "H": f"{n}H{g.diameter}", "T": f"{n}T{g.diameter}"}[spec.bar_notation]


def stirrup_label(spec: ReinforcedConcreteSpec) -> str:
    d = spec.stirrups.diameter
    return {"phi": f"Ø{d}", "HA": f"HA {d}", "H": f"H{d}", "T": f"T{d}"}[spec.bar_notation]


def _min_gap(diameter_mm: int) -> float:
    return max(diameter_mm / 10, 2.0)


def _row(n: int, x0: float, x1: float) -> List[float]:
    return [x0] if n == 1 else [x0 + (x1 - x0) * i / (n - 1) for i in range(n)]


def beam_section(spec: ReinforcedConcreteSpec) -> Layout:
    b, h, c = spec.width, spec.height, spec.c
    st = spec.stirrups.diameter / 10
    lay = Layout(stirrup_rect=(c + st / 2, c + st / 2, b - c - st / 2, h - c - st / 2))
    y = c + st
    for i, g in enumerate(spec.bottom):
        r = g.diameter / 20
        x0, x1 = c + st + r, b - c - st - r
        if x1 < x0:
            raise ConcreteError(f"layer {i + 1}: a {g.diameter} mm bar does not fit in the width b = {b} cm")
        free = ((x1 - x0) - (g.count - 1) * 2 * r) / (g.count - 1)
        if free < _min_gap(g.diameter) - 1e-6:
            raise ConcreteError(
                f"layer {i + 1} ({bar_label(spec, g)}): clear spacing {free:.1f} cm is below the minimum "
                f"{_min_gap(g.diameter):.1f} cm; put fewer bars in this layer (add a second layer), use larger "
                f"bars, or widen the beam")
        lay.clear_spacing[f"layer {i + 1}"] = round(free, 1)
        if i:
            y += max(_min_gap(g.diameter), _min_gap(spec.bottom[i - 1].diameter))
        bars = [Bar(x, y + r, g.diameter) for x in _row(g.count, x0, x1)]
        y += 2 * r
        lay.groups.append((g, bars, f"bottom_{i + 1}"))
        lay.bars += bars
    if spec.top:
        g, r = spec.top, spec.top.diameter / 20
        x0, x1 = c + st + r, b - c - st - r
        bars = [Bar(x, h - c - st - r, g.diameter) for x in _row(g.count, x0, x1)]
        if g.count > 1:
            free = ((x1 - x0) - (g.count - 1) * 2 * r) / (g.count - 1)
            if free < _min_gap(g.diameter) - 1e-6:
                raise ConcreteError(f"top bars ({bar_label(spec, g)}): clear spacing {free:.1f} cm is too small")
            lay.clear_spacing["top"] = round(free, 1)
        if bars[0].y - r < y + _min_gap(g.diameter):
            raise ConcreteError("the beam is not deep enough for its layers of bars")
        lay.groups.append((g, bars, "top"))
        lay.bars += bars
    bottom_bars = [bar for _, bars, role in lay.groups if role.startswith("bottom") for bar in bars]
    weights = [bar.diameter ** 2 for bar in bottom_bars]
    centroid = sum(w * bar.y for w, bar in zip(weights, bottom_bars)) / sum(weights)
    lay.effective_depth = h - centroid
    return lay


def column_section(spec: ReinforcedConcreteSpec) -> Layout:
    g = spec.longitudinal
    c, st, r = spec.c, spec.stirrups.diameter / 10, g.diameter / 20
    if spec.circular:
        D = spec.width
        R = D / 2 - c - st - r
        if R <= 0:
            raise ConcreteError("the circular column is too small for its bars and cover")
        bars = [Bar(D / 2 + R * math.cos(2 * math.pi * i / g.count + math.pi / 2),
                    D / 2 + R * math.sin(2 * math.pi * i / g.count + math.pi / 2), g.diameter) for i in range(g.count)]
        chord = 2 * R * math.sin(math.pi / g.count) - 2 * r
        if chord < _min_gap(g.diameter) - 1e-6:
            raise ConcreteError(f"{bar_label(spec, g)}: clear spacing {chord:.1f} cm is too small for this "
                                f"column diameter; use fewer bars or a larger column")
        return Layout(bars=bars, groups=[(g, bars, "longitudinal")], clear_spacing={"between bars": round(chord, 1)},
                      stirrup_rect=(D / 2, D / 2, D / 2 - c - st / 2, 0))
    b, h = spec.width, spec.height
    x0, x1 = c + st + r, b - c - st - r
    y0, y1 = c + st + r, h - c - st - r
    if x1 <= x0 or y1 <= y0:
        raise ConcreteError("the column is too small for its bars and cover")
    extra = (g.count - 4) // 2          # extra bars, one pair of opposite sides at a time
    nx = ny = 0                          # intermediate bars on each horizontal / vertical side
    for _ in range(extra):
        if (x1 - x0) / (nx + 1) >= (y1 - y0) / (ny + 1):
            nx += 1
        else:
            ny += 1
    xs, ys = _row(nx + 2, x0, x1), _row(ny + 2, y0, y1)
    xs, ys = [round(x, 9) for x in xs], [round(y, 9) for y in ys]
    pts = {(x, ys[0]) for x in xs} | {(x, ys[-1]) for x in xs} | {(xs[0], y) for y in ys} | {(xs[-1], y) for y in ys}
    bars = [Bar(x, y, g.diameter) for x, y in sorted(pts)]
    free = min((x1 - x0) / (nx + 1), (y1 - y0) / (ny + 1)) - 2 * r
    if free < _min_gap(g.diameter) - 1e-6:
        raise ConcreteError(f"{bar_label(spec, g)}: clear spacing {free:.1f} cm is too small; "
                            f"use fewer bars or a larger column")
    return Layout(bars=bars, groups=[(g, bars, "longitudinal")], clear_spacing={"between bars": round(free, 1)},
                  stirrup_rect=(c + st / 2, c + st / 2, b - c - st / 2, h - c - st / 2))


def footing_mesh(spec: ReinforcedConcreteSpec) -> Dict[str, Dict[str, Any]]:
    """Bars parallel to A (spread over B) and bars parallel to B (spread over A), with their spacing."""
    A, B, c = spec.length, spec.width, spec.c
    out: Dict[str, Dict[str, Any]] = {}
    for key, g, span in (("A", spec.mesh_a, B), ("B", spec.mesh_b, A)):
        r = g.diameter / 20
        inner = span - 2 * c - 2 * r
        count = g.count if g.count else math.ceil(inner / g.spacing - 1e-9) + 1
        if count < 3:
            raise ConcreteError(f"bars parallel to {key}: at least 3 bars")
        spacing = inner / (count - 1)
        if spacing - 2 * r < _min_gap(g.diameter) - 1e-6:
            raise ConcreteError(f"bars parallel to {key} ({bar_label(spec, g, count)}): the bars are too close; "
                                f"use fewer bars")
        if spacing > 25 + 1e-6:
            raise ConcreteError(f"bars parallel to {key} ({bar_label(spec, g, count)}): spacing {spacing:.0f} cm "
                                f"is over 25 cm; add bars")
        out[key] = {"group": g, "count": count, "positions": _row(count, c + r, span - c - r), "spacing": spacing,
                    "label": bar_label(spec, g, count), "area": count * math.pi * (g.diameter / 10) ** 2 / 4}
    return out


def _runs(spec: ReinforcedConcreteSpec):
    st = spec.stirrups
    first = st.first if st.first is not None else st.spacings[0].spacing / 2
    return first, st.spacings


def beam_stirrups(spec: ReinforcedConcreteSpec) -> List[float]:
    """Stirrup positions (cm from the face of the left support), symmetric about mid-span."""
    span = spec.length or 0.0
    half = span / 2
    first, runs = _runs(spec)
    pos = [first]
    for run in runs:
        n = run.count if run.count else 10 ** 6
        for _ in range(n):
            if pos[-1] + run.spacing > half + 1e-6:
                break
            pos.append(pos[-1] + run.spacing)
        if pos[-1] + run.spacing > half + 1e-6:
            break
    left = [p for p in pos if p <= half + 1e-6]
    right = [span - p for p in left]
    every = sorted(set(round(p, 2) for p in left + right))
    min_s = min(r.spacing for r in runs)
    merged: List[float] = []
    for p in every:
        if merged and p - merged[-1] < min_s * 0.5:
            merged[-1] = (merged[-1] + p) / 2       # two stirrups almost together at mid-span: one
        else:
            merged.append(p)
    return merged


def column_stirrups(spec: ReinforcedConcreteSpec) -> List[float]:
    """Tie positions from the top of the footing up the column."""
    height = spec.length or 0.0
    first, runs = _runs(spec)
    pos, p, i, used = [], first, 0, 0
    while p <= height - 2:
        pos.append(p)
        run = runs[min(i, len(runs) - 1)]
        p += run.spacing
        used += 1
        if run.count and used >= run.count and i < len(runs) - 1:
            i, used = i + 1, 0
    return pos


def facts(spec: ReinforcedConcreteSpec) -> Dict[str, Any]:
    r2 = lambda v: round(v, 2) + 0.0   # noqa: E731
    out: Dict[str, Any] = {"element": spec.element, "units": "cm (bar diameters in mm)", "cover_cm": spec.c}
    if spec.element == "beam":
        lay = beam_section(spec)
        As = sum(g.area for g in spec.bottom)
        out["bottom_bars"] = [{"layer": i + 1, "bars": bar_label(spec, g), "area_cm2": r2(g.area)}
                              for i, g in enumerate(spec.bottom)]
        out["As_bottom_cm2"] = r2(As)
        if spec.top:
            out["top_bars"] = {"bars": bar_label(spec, spec.top), "area_cm2": r2(spec.top.area)}
        out["effective_depth_d_cm"] = r2(lay.effective_depth)
        out["steel_ratio_As_over_bd_percent"] = r2(100 * As / (spec.width * lay.effective_depth))
        out["clear_spacing_cm"] = lay.clear_spacing
        out["stirrups"] = stirrup_label(spec)
        if spec.length:
            out["clear_span_cm"] = spec.length
            out["number_of_stirrups"] = len(beam_stirrups(spec))
    elif spec.element == "column":
        lay = column_section(spec)
        g = spec.longitudinal
        section = math.pi * spec.width ** 2 / 4 if spec.circular else spec.width * spec.height
        out["longitudinal_bars"] = {"bars": bar_label(spec, g), "area_cm2": r2(g.area)}
        out["concrete_area_cm2"] = r2(section)
        out["steel_ratio_percent"] = r2(100 * g.area / section)
        out["clear_spacing_cm"] = lay.clear_spacing
        out["ties"] = stirrup_label(spec)
        if spec.length:
            out["number_of_ties"] = len(column_stirrups(spec))
    else:
        mesh = footing_mesh(spec)
        for key in ("A", "B"):
            m = mesh[key]
            out[f"bars_parallel_to_{key}"] = {"bars": m["label"], "count": m["count"], "area_cm2": r2(m["area"]),
                                              "spacing_cm": r2(m["spacing"])}
        out["dimensions_cm"] = {"A": spec.length, "B": spec.width, "thickness": spec.height,
                                "column": [spec.column_width, spec.column_depth]}
        if spec.starters:
            out["starter_bars"] = bar_label(spec, spec.starters)
    return out
