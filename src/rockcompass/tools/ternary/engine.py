"""Computation for the ``ternary`` tool: normalisation, positions, field polygons and classification.

Components are ordered (top, left, right). A composition is a triple of
fractions that sum to 1. The triangle has its top apex at (0, h), its left
apex at (-s/2, 0) and its right apex at (s/2, 0), with h = s * sqrt(3) / 2.
In the QAPF double triangle the lower triangle (F at the bottom apex) is the
mirror image of the upper one across the A-P edge.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Sequence, Tuple

from ...words import decimal
from .templates import TEMPLATES, FieldDef, Piece, Template, Vec, satisfied

SQ3 = math.sqrt(3.0) / 2.0


def side_of(spec) -> float:
    if spec.side is not None:
        return spec.side
    return 7.5 if template_of(spec).double else 9.0


def template_of(spec) -> Template:
    if spec.template == "custom":
        return custom_template(spec)
    return TEMPLATES[spec.template]


def custom_template(spec) -> Template:
    from .templates import FieldDef as FD

    fields = []
    for i, f in enumerate(spec.fields or []):
        fields.append(FD(str(i + 1), f.name, [Piece("upper", polygon=[tuple(v) for v in f.vertices])],
                         label=f.name))
    apices = tuple(spec.apices or ("A", "B", "C"))
    keys = tuple(a for a in apices)
    return Template("custom", spec.title or "", keys, apices, {}, fields, grid=True, ticks=True,
                    axis_titles=tuple(f"{a} (%)" for a in apices))


# ---------------------------------------------------------------------------
# geometry

def xy(half: str, x: Sequence[float], s: float) -> Tuple[float, float]:
    """Position of fractions (top, left, right) in cm."""
    t, l, r = x
    h = s * SQ3
    X = (r - l) * s / 2.0
    Y = t * h
    return (X, -Y) if half == "lower" else (X, Y)


def clip(poly: List[Vec], coeffs: Vec, bound: float) -> List[Vec]:
    """Keep the part of a convex polygon where coeffs . x >= bound (Sutherland-Hodgman)."""
    def val(p: Vec) -> float:
        return coeffs[0] * p[0] + coeffs[1] * p[1] + coeffs[2] * p[2] - bound

    out: List[Vec] = []
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        va, vb = val(a), val(b)
        if va >= -1e-12:
            out.append(a)
        if (va >= -1e-12) != (vb >= -1e-12):
            t = va / (va - vb)
            out.append(tuple(a[k] + t * (b[k] - a[k]) for k in range(3)))  # type: ignore[misc]
    clean: List[Vec] = []
    for p in out:
        if not clean or max(abs(p[k] - clean[-1][k]) for k in range(3)) > 1e-9:
            clean.append(p)
    if len(clean) > 1 and max(abs(clean[0][k] - clean[-1][k]) for k in range(3)) < 1e-9:
        clean.pop()
    return clean


TRIANGLE: List[Vec] = [(1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)]


def piece_polygon(piece: Piece) -> List[Vec]:
    if piece.polygon is not None:
        return list(piece.polygon)
    poly = list(TRIANGLE)
    for coeffs, bound, _strict in piece.constraints:
        poly = clip(poly, coeffs, bound)
        if not poly:
            break
    return poly


def polygon_area_centroid(pts: List[Tuple[float, float]]) -> Tuple[float, float, float]:
    a = cx = cy = 0.0
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        c = x0 * y1 - x1 * y0
        a += c
        cx += (x0 + x1) * c
        cy += (y0 + y1) * c
    if abs(a) < 1e-12:
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        return 0.0, sum(xs) / max(n, 1), sum(ys) / max(n, 1)
    return a / 2.0, cx / (3.0 * a), cy / (3.0 * a)


def point_in_polygon(p: Tuple[float, float], poly: List[Tuple[float, float]]) -> bool:
    x, y = p
    inside = False
    n = len(poly)
    for i in range(n):
        x0, y0 = poly[i]
        x1, y1 = poly[(i + 1) % n]
        if (y0 > y) != (y1 > y):
            xc = x0 + (y - y0) * (x1 - x0) / (y1 - y0)
            if x < xc:
                inside = not inside
    return inside


# ---------------------------------------------------------------------------
# points

@dataclass
class Placed:
    label: str
    values: Dict[str, float]  # normalised percentages by component key
    raw_total: float
    half: str
    fractions: Vec  # (top, left, right) of its half
    x: float
    y: float
    field: Optional[FieldDef]


def normalise(tpl: Template, values: Sequence[float]) -> Tuple[str, Vec, Dict[str, float], float]:
    total = float(sum(values))
    pct = {k: 100.0 * v / total for k, v in zip(tpl.keys, values)}
    if tpl.double:
        q, a, p, f = (v / total for v in values)
        if f > 0:
            return "lower", (f, a, p), pct, total
        return "upper", (q, a, p), pct, total
    t, l, r = (v / total for v in values)
    return "upper", (t, l, r), pct, total


def classify(tpl: Template, half: str, x: Vec, s: float) -> Optional[FieldDef]:
    for fd in tpl.fields:
        if fd.test is not None:
            if fd.test(tuple(100.0 * v for v in x)):  # type: ignore[arg-type]
                return fd
            continue
        for piece in fd.pieces:
            if piece.half != half:
                continue
            if piece.polygon is not None:
                poly = [xy(half, v, s) for v in piece.polygon]
                if point_in_polygon(xy(half, x, s), poly) or _on_boundary(xy(half, x, s), poly):
                    return fd
            elif satisfied(piece.constraints, x):
                return fd
    return None


def _on_boundary(p, poly, tol=1e-7) -> bool:
    n = len(poly)
    for i in range(n):
        (x0, y0), (x1, y1) = poly[i], poly[(i + 1) % n]
        dx, dy = x1 - x0, y1 - y0
        L2 = dx * dx + dy * dy
        if L2 == 0:
            continue
        t = max(0.0, min(1.0, ((p[0] - x0) * dx + (p[1] - y0) * dy) / L2))
        if math.hypot(p[0] - x0 - t * dx, p[1] - y0 - t * dy) < tol:
            return True
    return False


def place(spec) -> List[Placed]:
    tpl = template_of(spec)
    s = side_of(spec)
    out = []
    for i, pt in enumerate(spec.points):
        half, fr, pct, total = normalise(tpl, pt.values)
        X, Y = xy(half, fr, s)
        out.append(Placed(pt.label or str(i + 1), pct, total, half, fr, X, Y, classify(tpl, half, fr, s)))
    return out


# ---------------------------------------------------------------------------
# drawing geometry of the fields

@dataclass
class FieldShape:
    field: FieldDef
    polygons: List[List[Tuple[float, float]]]  # in cm
    label_xy: Tuple[float, float]


def field_shapes(spec) -> List[FieldShape]:
    tpl = template_of(spec)
    s = side_of(spec)
    shapes = []
    for fd in tpl.fields:
        polys = []
        area = cx = cy = 0.0
        for piece in fd.pieces:
            poly = [xy(piece.half, v, s) for v in piece_polygon(piece)]
            if len(poly) < 3:
                continue
            polys.append(poly)
            a, x, y = polygon_area_centroid(poly)
            a = abs(a)
            area += a
            cx += a * x
            cy += a * y
        if not polys:
            continue
        if fd.label_at is not None:
            lab = xy(fd.label_at[0], fd.label_at[1], s)
        elif area > 0:
            lab = (cx / area, cy / area)
        else:
            lab = polys[0][0]
        shapes.append(FieldShape(fd, polys, lab))
    return shapes


# ---------------------------------------------------------------------------
# formatting and facts

def fmt_pct(v: float) -> str:
    r = round(v, 1)
    if abs(r - round(r)) < 1e-9:
        return str(int(round(r)))
    return decimal(f"{r:.1f}")


def composition_text(tpl: Template, p: Placed, mixed: bool = False) -> str:
    keys = tpl.keys
    if tpl.double:
        keys = ("Q", "A", "P") if p.half == "upper" else ("A", "P", "F")
        if mixed:
            return " / ".join(f"{k} {fmt_pct(p.values[k])}" for k in keys)
    if tpl.table_order:
        keys = tpl.table_order
    return " / ".join(fmt_pct(p.values[k]) for k in keys)


def composition_header(tpl: Template, points: List[Placed]) -> str:
    if tpl.double:
        halves = {p.half for p in points}
        if halves == {"lower"}:
            return "A / P / F"
        if halves == {"upper"} or not halves:
            return "Q / A / P"
        return "Composition"
    if tpl.table_order:
        return " / ".join(k.capitalize() for k in tpl.table_order)
    return " / ".join(tpl.apices)


def facts(spec) -> Dict[str, Any]:
    tpl = template_of(spec)
    placed = place(spec)
    pts = []
    for p in placed:
        entry: Dict[str, Any] = {
            "label": p.label,
            "composition": {k: round(v, 3) for k, v in p.values.items()},
            "raw_total": round(p.raw_total, 6),
            "field_id": p.field.id if p.field else None,
            "field": p.field.name if p.field else None,
            "position_cm": [round(p.x, 3), round(p.y, 3)],
        }
        if tpl.double:
            a, pl = p.values["A"], p.values["P"]
            entry["P_over_A_plus_P"] = round(100.0 * pl / (a + pl), 3) if a + pl > 0 else None
            entry["triangle"] = "QAP" if p.half == "upper" else "FAP"
        elif tpl.ratio:
            l, r = p.values[tpl.keys[1]], p.values[tpl.keys[2]]
            entry["ratio"] = round(100.0 * r / (l + r), 3) if l + r > 0 else None
        pts.append(entry)
    return {
        "template": spec.template,
        "title": tpl.title or None,
        "components": list(tpl.keys),
        "apices": list(spec.apices) if spec.apices else list(tpl.apices),
        "ratio": tpl.ratio or None,
        "fields": [{"id": f.id, "name": f.name} for f in tpl.fields],
        "points": pts,
        "unclassified": [p.label for p in placed if p.field is None] if tpl.fields else [],
    }
