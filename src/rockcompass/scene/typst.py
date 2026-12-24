"""Write a :class:`~rockcompass.scene.model.Scene` as a Typst document.

The geometry is computed here, in Python, the way TikZ computes it: units and
transformations, arcs and circles as Bézier curves, arrow tips, the bounding
box (control points included, line widths excluded, clipped to the clip
paths). Typst only measures the text and places the nodes, through the
``rc.typ`` drawing layer.

Lengths are computed in TeX points and written in Typst points.
"""

import math
import re
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

from .latex import TEX_PT, baseline_skip, family_name, font_args, line_skips, pt, rgb, split_lines, string, to_markup
from .model import Between, Cell, Link, Matrix, Node, P, Path, Ref, Scene, Scope, Table
from ..render.escape import has_arabic
from .options import CM, CMYKColor, Font, State, Tip, base_size, body_size, length, mix, split

Point = Tuple[float, float]
Rect = Tuple[float, float, float, float]

KAPPA = 0.5522847498  # Bézier quarter circle


def _plain(value: float) -> str:
    """A number that is not a length (an angle, a ratio), as it is."""
    return f"{value:.6g}"


def num(value: float) -> str:
    """A coordinate in TeX points written as a number of Typst points."""
    v = value * TEX_PT
    text = f"{v:.3f}".rstrip("0").rstrip(".")
    return text if text not in ("", "-0") else "0"


# -- geometry ----------------------------------------------------------------------

class SubPath:
    __slots__ = ("start", "segs", "closed")

    def __init__(self, start: Point):
        self.start = start
        self.segs: List[tuple] = []   # ("l", p) | ("c", c1, c2, p)
        self.closed = False

    def end(self) -> Point:
        return self.segs[-1][-1] if self.segs else self.start

    def points(self) -> List[Point]:
        out = [self.start]
        for seg in self.segs:
            out.extend(seg[1:])
        return out


def _arc_curves(cx: float, cy: float, rx: float, ry: float, a0: float, a1: float) -> List[tuple]:
    """Bézier segments of an elliptic arc from angle a0 to a1 (degrees), in picture units."""
    sweep = a1 - a0
    if abs(sweep) < 1e-12:
        return []
    n = max(1, int(math.ceil(abs(sweep) / 90.0 - 1e-9)))
    step = math.radians(sweep / n)
    k = 4 / 3 * math.tan(step / 4)
    out = []
    t = math.radians(a0)
    for _ in range(n):
        t2 = t + step
        p1 = (cx + rx * math.cos(t), cy + ry * math.sin(t))
        p2 = (cx + rx * math.cos(t2), cy + ry * math.sin(t2))
        c1 = (p1[0] - k * rx * math.sin(t), p1[1] + k * ry * math.cos(t))
        c2 = (p2[0] + k * rx * math.sin(t2), p2[1] - k * ry * math.cos(t2))
        out.append(("c", c1, c2, p2))
        t = t2
    return out


def _ellipse(cx: float, cy: float, rx: float, ry: float) -> SubPath:
    # TikZ starts a circle at angle 0 and goes counter-clockwise.
    sub = SubPath((cx + rx, cy))
    sub.segs = _arc_curves(cx, cy, rx, ry, 0, 360)
    sub.closed = True
    return sub


def _radius(value: float) -> float:
    return value


def flatten(path: P, state: State) -> List[SubPath]:
    """The sub-paths of ``path`` in TeX points, y up, after units and transformations."""
    subs: List[SubPath] = []
    cur: Optional[SubPath] = None
    last: Optional[Point] = None  # in picture units

    def T(p: Point) -> Point:
        return state.point(p[0], p[1])

    for op in path.ops:
        kind = op[0]
        if kind == "move":
            cur = SubPath(T(op[1]))
            subs.append(cur)
            last = op[1]
        elif kind == "line":
            if cur is None:
                cur = SubPath(T(op[1]))
                subs.append(cur)
            else:
                cur.segs.append(("l", T(op[1])))
            last = op[1]
        elif kind == "curve":
            if cur is None:
                cur = SubPath(T(last or (0, 0)))
                subs.append(cur)
            cur.segs.append(("c", T(op[1]), T(op[2]), T(op[3])))
            last = op[3]
        elif kind == "arc":
            _, a0, a1, r, ry = op
            ry = r if ry is None else ry
            lx, ly = last or (0.0, 0.0)
            cx, cy = lx - r * math.cos(math.radians(a0)), ly - ry * math.sin(math.radians(a0))
            if cur is None:
                cur = SubPath(T((lx, ly)))
                subs.append(cur)
            for seg in _arc_curves(cx, cy, r, ry, a0, a1):
                cur.segs.append(("c", T(seg[1]), T(seg[2]), T(seg[3])))
            last = (cx + r * math.cos(math.radians(a1)), cy + ry * math.sin(math.radians(a1)))
        elif kind == "close":
            if cur is not None:
                cur.closed = True
                start = cur.start
                cur = SubPath(start)  # TikZ goes on from the start of the closed sub-path
                cur_pending = cur
                subs.append(cur_pending)
        elif kind in ("circle", "ellipse"):
            c = op[1]
            rx = op[2]
            ry = op[3] if kind == "ellipse" else op[2]
            sub = _ellipse(c[0], c[1], rx, ry)
            sub.start = T(sub.start)
            sub.segs = [("c", T(s[1]), T(s[2]), T(s[3])) for s in sub.segs]
            subs.append(sub)
            cur = SubPath(T(c))
            subs.append(cur)
            last = c
        elif kind == "rect":
            (ax, ay), (bx, by) = op[1], op[2]
            sub = SubPath(T((ax, ay)))
            sub.segs = [("l", T((ax, by))), ("l", T((bx, by))), ("l", T((bx, ay)))]
            sub.closed = True
            subs.append(sub)
            cur = SubPath(T((bx, by)))
            subs.append(cur)
            last = (bx, by)
        else:
            raise ValueError(f"unknown path operation {kind!r}")
    return [s for s in subs if s.segs or s.closed]


def round_corners(subs: List[SubPath], radius: float) -> List[SubPath]:
    """TikZ ``rounded corners``: each corner between two straight segments becomes a curve."""
    out = []
    for sub in subs:
        pts = [sub.start]
        if not all(s[0] == "l" for s in sub.segs) or len(sub.segs) < 2:
            out.append(sub)
            continue
        pts += [s[1] for s in sub.segs]
        if sub.closed and _dist(pts[0], pts[-1]) > 1e-9:
            pts.append(pts[0])
        closed = sub.closed
        n = len(pts)
        corners = range(1, n - 1) if not closed else range(0, n - 1)

        def cut(a: Point, b: Point, d: float) -> Point:
            L = _dist(a, b)
            t = min(d, L / 2) / L if L > 0 else 0
            return (b[0] + (a[0] - b[0]) * t, b[1] + (a[1] - b[1]) * t)

        new = None
        for i in corners:
            prev = pts[i - 1] if i > 0 else pts[-2]
            v = pts[i]
            nxt = pts[i + 1]
            p_in, p_out = cut(prev, v, radius), cut(nxt, v, radius)
            c1 = (p_in[0] + (v[0] - p_in[0]) * KAPPA, p_in[1] + (v[1] - p_in[1]) * KAPPA)
            c2 = (p_out[0] + (v[0] - p_out[0]) * KAPPA, p_out[1] + (v[1] - p_out[1]) * KAPPA)
            if new is None:
                new = SubPath(p_in if closed else pts[0])
                if not closed:
                    new.segs.append(("l", p_in))
            else:
                new.segs.append(("l", p_in))
            new.segs.append(("c", c1, c2, p_out))
        if new is None:
            out.append(sub)
            continue
        if closed:
            new.closed = True
        else:
            new.segs.append(("l", pts[-1]))
        out.append(new)
    return out


def _dist(a: Point, b: Point) -> float:
    return math.hypot(b[0] - a[0], b[1] - a[1])


def bounds(points: Sequence[Point]) -> Optional[Rect]:
    if not points:
        return None
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    return (min(xs), min(ys), max(xs), max(ys))


def _is_rectangle(subs: List["SubPath"], rect: Rect, eps: float = 1e-6) -> bool:
    """Whether the path is one axis-aligned rectangle (straight sides) filling ``rect``."""
    if len(subs) != 1 or any(seg[0] != "l" for seg in subs[0].segs):
        return False
    points = subs[0].points()
    on_x = all(min(abs(x - rect[0]), abs(x - rect[2])) < eps for x, _ in points)
    on_y = all(min(abs(y - rect[1]), abs(y - rect[3])) < eps for _, y in points)
    if not (on_x and on_y):
        return False
    # Consecutive corners differ in one coordinate only (no diagonal).
    ring = points + [points[0]]
    return all(abs(a[0] - b[0]) < eps or abs(a[1] - b[1]) < eps for a, b in zip(ring, ring[1:]))


def _contains(outer: Rect, inner: Rect, eps: float = 1e-6) -> bool:
    return (outer[0] <= inner[0] + eps and outer[1] <= inner[1] + eps
            and outer[2] >= inner[2] - eps and outer[3] >= inner[3] - eps)


def intersect(a: Optional[Rect], b: Optional[Rect]) -> Optional[Rect]:
    if a is None:
        return b
    if b is None:
        return a
    r = (max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3]))
    return r


def union(a: Optional[Rect], b: Optional[Rect]) -> Optional[Rect]:
    if a is None:
        return b
    if b is None or b[0] > b[2] or b[1] > b[3]:
        return a
    return (min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]))


# -- arrow tips -----------------------------------------------------------------------

def _tip_size(tip: Tip, lw: float, total: Optional[float] = None) -> Tuple[float, float, float]:
    """(length, width, inset) of a tip in TeX points, as arrows.meta sets them.

    ``total`` is the whole width of a double line (both strokes and the gap), which
    sizes the tip as arrows.meta sizes it; ``lw`` is one stroke's width.
    """
    kind = tip.kind
    if kind == "stealth-legacy":
        # pgf's built-in ``stealth``: a = 0.28pt + 0.3 lw, tip at 5a, wings at (-3a, +-4a)
        a = 0.28 + 0.3 * lw
        L = tip.length if tip.length is not None else 8 * a
        W = tip.width if tip.width is not None else 8 * a
        inset = tip.inset if tip.inset is not None else 3 * a
    elif kind == "latex-legacy":
        # pgf's arrows library ``latex'``: a = 0.28pt + 0.3 lw, point at 6a, back at -4a
        a = 0.28 + 0.3 * lw
        L, W, inset = 10 * a, 7.5 * a, 0.0
    elif kind == "stealth":
        L = tip.length if tip.length is not None else 3.0 + 4.5 * lw
        W = tip.width if tip.width is not None else 0.75 * L
        inset = tip.inset if tip.inset is not None else 0.325 * L
    elif kind in ("latex",):
        L = tip.length if tip.length is not None else 3.0 + 4.5 * lw
        W = tip.width if tip.width is not None else 0.75 * L
        inset = 0.0
    elif kind == "triangle":
        L = tip.length if tip.length is not None else 3.0 + 4.5 * lw
        W = tip.width if tip.width is not None else L
        inset = 0.0
    elif kind == "barb":
        L = tip.length if tip.length is not None else 1.5 + 2.0 * lw
        W = tip.width if tip.width is not None else 2.0 * L
        inset = 0.0
    elif kind == "kite":
        L = tip.length if tip.length is not None else 3.0 + 4.5 * lw
        W = tip.width if tip.width is not None else 0.6 * L
        inset = tip.inset if tip.inset is not None else 0.25 * L
    elif kind == "circle":
        L = tip.length if tip.length is not None else 2.39365 + 3.191538 * lw
        W = tip.width if tip.width is not None else L
        inset = 0.0
    elif kind == "bar":
        L = lw
        W = tip.width if tip.width is not None else 2.0 + 2.0 * lw * 2
        inset = 0.0
    else:  # to: arrows.meta's Computer Modern Rightarrow, length 1.6pt + 2.2 lw, width 2.096774 length
        T = lw if total is None else total
        L = tip.length if tip.length is not None else 1.6 + 2.2 * T
        W = tip.width if tip.width is not None else 2.096774 * L
        inset = 0.0
    return L, W, inset


def tip_shapes(tip: Tip, at: Point, direction: Point, lw: float,
               total: Optional[float] = None) -> Tuple[List[SubPath], str, float]:
    """The outline of one tip pointing along ``direction`` with its point at ``at``.

    Returns the sub-paths, how to paint them ("fill" or "stroke") and how far
    the line must stop before ``at``.
    """
    L, W, inset = _tip_size(tip, lw, total)
    dx, dy = direction
    if tip.reversed:
        at = (at[0] - dx * L, at[1] - dy * L)
        dx, dy = -dx, -dy
    nx, ny = -dy, dx

    def P_(along: float, across: float) -> Point:
        return (at[0] + dx * along + nx * across, at[1] + dy * along + ny * across)

    kind = tip.kind
    if kind in ("stealth", "stealth-legacy", "kite", "triangle"):
        sub = SubPath(P_(0, 0))
        sub.segs = [("l", P_(-L, W / 2)), ("l", P_(-L + inset, 0)), ("l", P_(-L, -W / 2))]
        sub.closed = True
        return [sub], "stroke" if tip.open else "fill", max(L - inset, 0.0) if not tip.reversed else 0.0
    if kind == "latex":
        sub = SubPath(P_(0, 0))
        sub.segs = [("c", P_(-L * 0.25, W * 0.1), P_(-L * 0.75, W * 0.35), P_(-L, W / 2)),
                    ("l", P_(-L, -W / 2)),
                    ("c", P_(-L * 0.75, -W * 0.35), P_(-L * 0.25, -W * 0.1), P_(0, 0))]
        sub.closed = True
        return [sub], "stroke" if tip.open else "fill", L * 0.9 if not tip.reversed else 0.0
    if kind == "latex-legacy":
        a = L / 10
        sub = SubPath(P_(0, 0))
        sub.segs = [("c", P_(-2.5 * a, 0.5 * a), P_(-7 * a, 1.5 * a), P_(-10 * a, 3.75 * a)),
                    ("c", P_(-7.5 * a, a), P_(-7.5 * a, -a), P_(-10 * a, -3.75 * a)),
                    ("c", P_(-7 * a, -1.5 * a), P_(-2.5 * a, -0.5 * a), P_(0, 0))]
        sub.closed = True
        return [sub], "stroke" if tip.open else "fill", 6 * a if not tip.reversed else 0.0
    if kind == "circle":
        r = L / 2
        c = P_(-r, 0)
        sub = _ellipse(c[0], c[1], r, r)
        return [sub], "stroke" if tip.open else "fill", L if not tip.reversed else 0.0
    if kind == "bar":
        sub = SubPath(P_(0, W / 2))
        sub.segs = [("l", P_(0, -W / 2))]
        return [sub], "stroke", 0.0
    if kind == "barb":
        # arrows.meta's Straight Barb: two straight barbs (or one, for a harpoon), mitred, the
        # mitre's point on the end; a half tip runs back along the line by a line width.
        alpha = math.atan2(W / 2, L)
        m = lw / (2 * math.tan(alpha / 2)) if tip.side else lw / (2 * math.sin(alpha))
        v = -m if not tip.reversed else 0.0
        if tip.side:
            s_ = 1.0 if tip.side == "left" else -1.0
            sub = SubPath(P_(v - L, s_ * W / 2))
            sub.segs = [("l", P_(v, 0)), ("l", P_(v - lw, 0))]
        else:
            sub = SubPath(P_(v - L, W / 2))
            sub.segs = [("l", P_(v, 0)), ("l", P_(v - L, -W / 2))]
        return [sub], "stroke-miter", (m + lw / 2) if not tip.reversed else 0.0
    if kind == "implies":
        # arrows.meta's Implies, measured on a double line 3.19pt wide (0.5pt strokes, 2.2pt apart).
        k = (total if total is not None else 3 * lw) / 3.18808 * 72.27 / 72.0
        sub = SubPath(P_(-4.821 * k, 3.564 * k))
        sub.segs = [("c", P_(-3.947 * k, 1.681 * k), P_(-1.593 * k, 0.067 * k), P_(-0.248 * k, 0)),
                    ("c", P_(-1.593 * k, -0.067 * k), P_(-3.947 * k, -1.681 * k), P_(-4.821 * k, -3.564 * k))]
        return [sub], "stroke-round", 3.019 * k if not tip.reversed else 0.0
    # "to": two curved barbs, stroked with round joins; the point sits half a line width
    # back from the end, and the line stops a line width back (measured from pgf's output).
    if not tip.reversed:
        at = (at[0] - dx * lw / 2, at[1] - dy * lw / 2)
    bx, by = -(L - lw), (W - lw) / 2
    sub = SubPath(P_(bx, by))
    sub.segs = [("c", P_(0.8173 * bx, 0.4 * by), P_(0.4102 * bx, 0.1167 * by), P_(0, 0)),
                ("c", P_(0.4102 * bx, -0.1167 * by), P_(0.8173 * bx, -0.4 * by), P_(bx, -by))]
    return [sub], "stroke-round", lw if not tip.reversed else 0.0


def _direction(a: Point, b: Point) -> Point:
    L = _dist(a, b)
    if L < 1e-12:
        return (1.0, 0.0)
    return ((b[0] - a[0]) / L, (b[1] - a[1]) / L)


def _end_direction(sub: SubPath) -> Point:
    seg = sub.segs[-1]
    end = seg[-1]
    if seg[0] == "c":
        for ref in (seg[2], seg[1]):
            if _dist(ref, end) > 1e-9:
                return _direction(ref, end)
    prev = sub.segs[-2][-1] if len(sub.segs) > 1 else sub.start
    return _direction(prev, end)


def _start_direction(sub: SubPath) -> Point:
    seg = sub.segs[0]
    if seg[0] == "c":
        for ref in (seg[1], seg[2], seg[3]):
            if _dist(ref, sub.start) > 1e-9:
                return _direction(ref, sub.start)
    return _direction(seg[-1], sub.start)


def _shorten_end(sub: SubPath, d: float) -> None:
    if d <= 0 or not sub.segs:
        return
    seg = sub.segs[-1]
    dx, dy = _end_direction(sub)
    end = seg[-1]
    new_end = (end[0] - dx * d, end[1] - dy * d)
    if seg[0] == "l":
        sub.segs[-1] = ("l", new_end)
    else:
        c2 = (seg[2][0] - dx * d, seg[2][1] - dy * d)
        sub.segs[-1] = ("c", seg[1], c2, new_end)


def _shorten_start(sub: SubPath, d: float) -> None:
    if d <= 0 or not sub.segs:
        return
    dx, dy = _start_direction(sub)
    sub.start = (sub.start[0] - dx * d, sub.start[1] - dy * d)
    seg = sub.segs[0]
    if seg[0] == "c":
        c1 = (seg[1][0] - dx * d, seg[1][1] - dy * d)
        sub.segs[0] = ("c", c1, seg[2], seg[3])


# -- tables -----------------------------------------------------------------------------

def parse_columns(spec: str, tabcolsep: float) -> Tuple[List[Tuple[str, Optional[float], float, float]], List[int], Set[str]]:
    """Columns ``(align, width, left space, right space)`` and the number of vertical rules at the n+1 boundaries."""
    unknown: Set[str] = set()
    tokens: List[Tuple[str, Optional[str]]] = []
    i, s = 0, spec
    while i < len(s):
        ch = s[i]
        if ch in " \t\n":
            i += 1
            continue
        if ch in "lcr|":
            tokens.append((ch, None))
            i += 1
            continue
        if ch in "pmb@!><*" and i + 1 < len(s):
            j = i + 1
            while j < len(s) and s[j] == " ":
                j += 1
            if j < len(s) and s[j] == "{":
                k = _close_brace(s, j)
                arg = s[j + 1:k]
                if ch == "*":
                    m = _close_brace(s, k + 1)
                    s = s[:i] + s[k + 2:m] * int(arg) + s[m + 1:]
                    continue
                if ch not in "><":
                    tokens.append((ch, arg))
                i = k + 1
                continue
        unknown.add(f"column {ch}")
        i += 1
    cols: List[List] = []
    rules: List[int] = [0]
    pending: Optional[float] = None   # space from an @{} before the next column
    placed = False                     # the pending @{} already replaced the last column's right space
    for index, (kind, arg) in enumerate(tokens):
        if kind in "lcrpmb":
            width = length(arg or "0", base_size(), "pt") if kind in "pmb" else None
            cols.append(["l" if kind in "pmb" else kind, width, tabcolsep if pending is None else pending, tabcolsep])
            pending, placed = None, False
            rules.append(0)
        elif kind in "@!":
            space = _space_of(arg or "", unknown)
            if cols and pending is None and index > 0 and tokens[index - 1][0] in "lcrpmb|":
                cols[-1][3] = space
                pending, placed = 0.0, True
            else:
                pending, placed = space, False
        elif kind == "|":
            rules[-1] += 1
    if pending is not None and cols and not placed:
        cols[-1][3] = pending
    return [tuple(c) for c in cols], rules, unknown


def _close_brace(s: str, j: int) -> int:
    depth, k = 0, j
    while k < len(s):
        depth += {"{": 1, "}": -1}.get(s[k], 0)
        if depth == 0:
            return k
        k += 1
    return len(s) - 1


def _space_of(expr: str, unknown: Set[str]) -> float:
    expr = expr.strip()
    if not expr:
        return 0.0
    total = 0.0
    for name, arg in re.findall(r"\\(hspace\*?|kern|quad|qquad|,|enspace)\s*(\{[^}]*\}|[-+.\d]+\s*[a-z]{2})?", expr):
        if name.startswith("hspace") or name == "kern":
            total += length((arg or "0pt").strip("{}"))
        elif name == "quad":
            total += base_size()
        elif name == "qquad":
            total += 2 * base_size()
        elif name == ",":
            total += base_size() / 6
        elif name == "enspace":
            total += base_size() / 2
    if not re.fullmatch(r"(\\(hspace\*?|kern|quad|qquad|,|enspace)\s*(\{[^}]*\}|[-+.\d]+\s*[a-z]{2})?\s*)*", expr):
        unknown.add(f"@{{{expr}}}")
    return total


_RULES = {"hline": (0.4, 0.0, 0.0), "toprule": (0.8, 0.0, 2.8), "midrule": (0.5, 1.72, 2.8),
          "bottomrule": (0.8, 1.72, 0.0), "cline": (0.4, 0.0, 0.0)}


# -- pattern fills inside clips ---------------------------------------------------------

try:  # the typst extra: polygon clipping
    import pyclipper as _pyclipper
except ImportError:  # pragma: no cover - drawn with a nested tiling instead
    _pyclipper = None

_HOIST = "\x00hoist:"
_SCALE = 1000.0   # pyclipper works on integers: 1/1000 pt
_FLAT = 0.05      # Bézier flattening tolerance (pt)


def _is_hoisted(entry: str) -> bool:
    return entry.startswith(_HOIST)


def _unhoist(entry: str) -> str:
    return entry[len(_HOIST):] if entry.startswith(_HOIST) else entry


def _subpaths(rings) -> List[SubPath]:
    """pyclipper's polygons as closed sub-paths in TeX points."""
    subs = []
    for ring in rings:
        sub = SubPath((ring[0][0] / _SCALE, ring[0][1] / _SCALE))
        sub.segs = [("l", (x / _SCALE, y / _SCALE)) for x, y in ring[1:]]
        sub.closed = True
        subs.append(sub)
    return subs


def _polygons(subs: List[SubPath]) -> List[List[Tuple[int, int]]]:
    """Each sub-path as a closed polygon (curves flattened), in pyclipper's integer units."""
    rings = []
    for sub in subs:
        pts = [sub.start]
        cur = sub.start
        for seg in sub.segs:
            if seg[0] == "l":
                pts.append(seg[1])
            else:
                _, a, b, p = seg
                length = (math.dist(cur, a) + math.dist(a, b) + math.dist(b, p))
                n = max(2, min(64, int(math.ceil(math.sqrt(length / _FLAT) / 2))))
                for k in range(1, n + 1):
                    t = k / n
                    u = 1 - t
                    pts.append((u * u * u * cur[0] + 3 * u * u * t * a[0] + 3 * u * t * t * b[0] + t * t * t * p[0],
                                u * u * u * cur[1] + 3 * u * u * t * a[1] + 3 * u * t * t * b[1] + t * t * t * p[1]))
            cur = seg[-1]
        ring = [(int(round(x * _SCALE)), int(round(y * _SCALE))) for x, y in pts]
        if len(ring) >= 3:
            rings.append(ring)
    return rings


# -- the writer -------------------------------------------------------------------------

class Writer:
    def __init__(self) -> None:
        self.unknown: Set[str] = set()

    # pictures ---------------------------------------------------------------------------
    def canvas(self, scene: Scene, base: State, inline: bool = False) -> str:
        state = base.copy()
        for name, expression in scene.colors:
            state.colors[name] = mix(expression, state.colors)
        for name, options in scene.styles:
            state.styles[name] = options
        state = state.apply(scene.options)
        self.bbox: Optional[Rect] = None
        self._clips: List[Tuple[List[SubPath], bool, bool]] = []   # (outline, even-odd, rectangle)
        items = [_unhoist(item) for item in self._items(scene.items, state, None)]
        bbox = self.bbox
        args = [f"({', '.join(items)}{',' if len(items) == 1 else ''})"]
        if bbox is not None:
            args.append("bbox: (" + ", ".join(num(v) for v in bbox) + ")")
        if scene.baseline is not None:
            value = self._baseline(scene.baseline, state)
            args.append('baseline: "center"' if value is None else f"baseline: {num(value)}")
        return f"rc-canvas({', '.join(args)})"

    def _baseline(self, value: str, state: State):
        text = str(value).strip()
        if text.replace(" ", "") == "(currentboundingbox.center)":
            return None
        if re.search(r"[a-z]", text):
            return length(text, state.font.size)
        return state.point(0.0, float(text))[1]

    def _items(self, items, state: State, clip: Optional[Rect]) -> List[str]:
        out: List[str] = []
        geometry: List[str] = []

        def flush() -> None:
            if geometry:
                out.append("{\n" + "\n".join(geometry) + "\n}")
                geometry.clear()

        i = 0
        items = list(items)
        while i < len(items):
            item = items[i]
            if isinstance(item, Path) and item.command == "clip":
                # The clip applies to the rest of this scope.
                flush()
                st = state.apply(item.options)
                subs = flatten(item.path, st)
                rect = bounds([p for s in subs for p in s.points()])
                self._grow(rect, clip)
                inner_clip = intersect(clip, rect)
                rest = items[i + 1:]
                square = rect is not None and _is_rectangle(subs, rect)
                if square and clip is not None and _contains(rect, clip):
                    # A rectangle around the clip already in force changes nothing.
                    out.extend(self._items(rest, state, clip))
                    return out
                # Inside a clip that is a tiling, a clip would be a tiling inside a tiling
                # (see _hoisted_fill): it is cut to the clips in force, drawn outside them.
                hoist = any(not sq for _, _, sq in self._clips) and _pyclipper is not None
                cut = self._cut(_polygons(subs), st.even_odd) if hoist else None
                if hoist and cut is None:
                    hoist = False
                self._clips.append((subs, st.even_odd, square))
                try:
                    inner = self._items(rest, state, inner_clip)
                finally:
                    self._clips.pop()
                if hoist:
                    if cut:
                        shape = self._curve(_subpaths(cut), None, "f", False)
                        for entry in self._split_clip(inner, None, shape):
                            out.append(entry if _is_hoisted(entry) else _HOIST + entry)
                    elif inner:
                        # Nothing shows, but the nodes are still laid out (their names).
                        out.append(_HOIST + self._clip_item([_unhoist(e) for e in inner], (0.0, 0.0, 0.0, 0.0), None))
                    return out
                shape = None if square else self._curve(subs, None, "f", st.even_odd)
                for entry in self._split_clip(inner, rect if square else None, shape):
                    out.append(entry if self._clips else _unhoist(entry))
                return out
            if isinstance(item, Scope):
                flush()
                sub_state = state.apply(item.options)
                group = dict(split(item.options)).get("local bounding box")
                inner = self._items(item.items, sub_state, clip)
                if group:
                    nodes = sum(s.count('(k: "n"') for s in inner)
                    out.append(f'(k: "group", name: {string(group)}, nodes: {nodes}, '
                               f'items: ({", ".join(inner)}{"," if len(inner) == 1 else ""}))')
                else:
                    out.extend(inner)
            elif isinstance(item, Path):
                for entry in self._path(item, state, clip):
                    if _is_hoisted(entry):
                        flush()
                        out.append(entry)
                    else:
                        geometry.append(entry)
            elif isinstance(item, Node):
                flush()
                out.append(self._node(item, state, clip))
            elif isinstance(item, Link):
                flush()
                out.append(self._link(item, state, clip))
            elif isinstance(item, Matrix):
                flush()
                out.append(self._matrix(item, state, clip))
            else:
                raise TypeError(f"unknown scene item {type(item).__name__}")
            i += 1
        flush()
        return out

    def _split_clip(self, inner: List[str], rect: Optional[Rect], shape: Optional[str]) -> List[str]:
        """The items in clip groups, split around the hoisted ones (already cut), in painting order."""
        out: List[str] = []
        run: List[str] = []
        for entry in inner + [None]:
            if entry is not None and not _is_hoisted(entry):
                run.append(entry)
                continue
            if run:
                out.append(self._clip_item(run, rect, shape))
                run = []
            if entry is not None:
                out.append(entry)
        return out

    def _cut(self, region, even_odd: bool):
        """Polygons ``region`` cut to every clip in force; None when the cut cannot be made."""
        rule = _pyclipper.PFT_EVENODD if even_odd else _pyclipper.PFT_NONZERO
        for clip_subs, clip_even_odd, _ in self._clips:
            if not region:
                break
            clipper = _pyclipper.Pyclipper()
            try:
                clipper.AddPaths(region, _pyclipper.PT_SUBJECT, True)
                clipper.AddPaths(_polygons(clip_subs), _pyclipper.PT_CLIP, True)
                region = clipper.Execute(_pyclipper.CT_INTERSECTION, rule,
                                         _pyclipper.PFT_EVENODD if clip_even_odd else _pyclipper.PFT_NONZERO)
            except _pyclipper.ClipperException:
                return None
            rule = _pyclipper.PFT_NONZERO
        return region

    @staticmethod
    def _clip_item(inner: List[str], rect: Optional[Rect], shape: Optional[str]) -> str:
        nodes = sum(s.count('(k: "n"') for s in inner)
        body = f'items: ({", ".join(inner)}{"," if len(inner) == 1 else ""})'
        if rect is not None:
            # A rectangle clips as a clipping box: no tiling (PDF viewers built on
            # pdfium misplace a tiling used inside another one).
            box_text = ", ".join(num(v) for v in rect)
            return f'(k: "clip", nodes: {nodes}, rect: ({box_text}), {body})'
        return f'(k: "clip", nodes: {nodes}, shape: f => {shape}, {body})'

    def _hoisted_fill(self, subs: List[SubPath], even_odd: bool, paint: str) -> Optional[str]:
        """A pattern fill inside clips, as its outline cut to the clips, drawn outside them.

        A clip that is not a rectangle is a tiling, and a pattern is one too: PDF
        viewers built on pdfium (Chrome's, Edge's) misplace a tiling inside another
        one. Cut here, the pattern is a tiling of its own again. None when the cut
        cannot be made (it is then drawn inside the clip).
        """
        if _pyclipper is None or all(square for _, _, square in self._clips):
            return None
        cut = self._cut(_polygons(subs), even_odd)
        if cut is None:
            return None
        if not cut:
            return _HOIST
        return _HOIST + self._place(self._curve(_subpaths(cut), None, paint, False))

    def _grow(self, rect: Optional[Rect], clip: Optional[Rect]) -> None:
        if rect is None:
            return
        if clip is not None:
            rect = intersect(rect, clip)
            if rect[0] > rect[2] or rect[1] > rect[3]:
                return
        self.bbox = union(self.bbox, rect)

    # paths -------------------------------------------------------------------------------
    def _path(self, item: Path, state: State, clip: Optional[Rect]) -> List[str]:
        st = state.apply(item.options)
        self.unknown.update(st.unknown)
        st.unknown.clear()
        subs = flatten(item.path, st)
        if st.rounded > 0:
            subs = round_corners(subs, st.rounded)
        if not subs:
            return []
        stroke = item.command in ("draw", "filldraw") or st.node_draw
        if st.draw_none:
            stroke = False
        fill = (item.command in ("fill", "filldraw") or st.fill_set) and not st.fill_none
        if item.command in ("fill",) and not st.node_draw:
            stroke = False
        out: List[str] = []
        tips: List[Tuple[List[SubPath], str]] = []
        lw = st.line_width
        total = 2 * lw + st.double_distance if st.double is not None else None
        open_subs = [s for s in subs if not s.closed and s.segs]
        if stroke and (st.start_tips or st.end_tips) and open_subs:
            first, last = open_subs[0], open_subs[-1]
            if st.shorten_start:
                _shorten_start(first, st.shorten_start)
            if st.shorten_end:
                _shorten_end(last, st.shorten_end)
            at, d = last.end(), _end_direction(last)
            cut = 0.0
            for k, tip in enumerate(reversed(st.end_tips)):
                shapes, paint, back = tip_shapes(tip, (at[0] - d[0] * cut, at[1] - d[1] * cut), d, lw, total)
                tips.append((shapes, paint))
                cut += _tip_size(tip, lw, total)[0] if k < len(st.end_tips) - 1 else back
            _shorten_end(last, cut)
            at, d = first.start, _start_direction(first)
            cut = 0.0
            for k, tip in enumerate(reversed(st.start_tips)):
                shapes, paint, back = tip_shapes(tip, (at[0] - d[0] * cut, at[1] - d[1] * cut), d, lw, total)
                tips.append((shapes, paint))
                cut += _tip_size(tip, lw, total)[0] if k < len(st.start_tips) - 1 else back
            _shorten_start(first, cut)
        elif st.shorten_start or st.shorten_end:
            if open_subs:
                _shorten_start(open_subs[0], st.shorten_start)
                _shorten_end(open_subs[-1], st.shorten_end)
        points = [p for s in subs for p in s.points()]
        for shapes, _ in tips:
            points += [p for s in shapes for p in s.points()]
        self._grow(bounds(points), clip)
        if not stroke and not fill:
            return []
        fill_paint = None
        if fill:
            if st.pattern:
                fill_paint = self._pattern(st)
            else:
                fill_paint = self._fill(st)
        stroke_text = self._stroke(st) if stroke else None
        if fill and st.pattern and self._clips:
            hoisted = self._hoisted_fill(subs, st.even_odd, fill_paint)
            if hoisted is not None:
                if hoisted != _HOIST:
                    out.append(hoisted)
                fill_paint = None
                if not stroke:
                    return out
        if stroke and st.double is not None:
            # TikZ's double line: a wide stroke, then the gap painted in the double colour
            outer = self._stroke(st, thickness=2 * st.line_width + st.double_distance)
            inner = self._stroke(st, thickness=st.double_distance, color=self._color(st.double))
            out.append(self._place(self._curve(subs, outer, fill_paint, st.even_odd)))
            out.append(self._place(self._curve(subs, inner, None, st.even_odd)))
        else:
            out.append(self._place(self._curve(subs, stroke_text, fill_paint, st.even_odd)))
        color = self._color(st.stroke_rgb(), st.draw_opacity if st.draw_opacity is not None else st.opacity)
        for shapes, paint in tips:
            if paint == "fill":
                out.append(self._place(self._curve(shapes, None, color, False)))
            else:
                cap = "round" if paint == "stroke-round" else "butt"
                join = "miter" if paint == "stroke-miter" else "round"
                s = f"(paint: {color}, thickness: {num(lw)}pt, cap: \"{cap}\", join: \"{join}\")"
                out.append(self._place(self._curve(shapes, s, None, False)))
        return out

    def _link(self, item: Link, state: State, clip: Optional[Rect]) -> str:
        """A line through nodes, laid out by rc.typ once the nodes are placed."""
        st = state.apply(item.options)
        self.unknown.update(st.unknown)
        st.unknown.clear()
        em = st.font.size
        points = []
        fixed = []
        for k, p in enumerate(item.points):
            if isinstance(p, Ref):
                if not p.anchor and 0 < k < len(item.points) - 1:
                    raise ValueError("a link stops at a node's border only at its ends")
                if p.x is not None or p.y is not None:
                    raise ValueError("a link point on a node takes no x or y")
                dx = length(p.xshift, em) if p.xshift else 0.0
                dy = length(p.yshift, em) if p.yshift else 0.0
                anchor = _anchor_value(p.anchor) if p.anchor else "none"
                points.append(f"(ref: {string(p.node)}, anchor: {anchor}, dx: {num(dx)}, dy: {num(dy)})")
            else:
                q = state.point(p[0], p[1])
                fixed.append(q)
                points.append(f"({num(q[0])}, {num(q[1])})")
        self._grow(bounds(fixed) if fixed else None, clip)
        lw = st.line_width
        total = 2 * lw + st.double_distance if st.double is not None else None
        if st.double is not None:
            strokes = [self._stroke(st, thickness=2 * lw + st.double_distance),
                       self._stroke(st, thickness=st.double_distance, color=self._color(st.double))]
        else:
            strokes = [self._stroke(st)]
        color = self._color(st.stroke_rgb(), st.draw_opacity if st.draw_opacity is not None else st.opacity)

        def tips(chain) -> str:
            # Each tip in the frame of the line's end: x along the line (outward), y across.
            out, cut = [], 0.0
            for k, tip in enumerate(reversed(chain)):
                shapes, paint, back = tip_shapes(tip, (-cut, 0.0), (1.0, 0.0), lw, total)
                if paint == "fill":
                    style = f"fill: {color}, stroke: none"
                else:
                    cap = "round" if paint == "stroke-round" else "butt"
                    join = "miter" if paint == "stroke-miter" else "round"
                    style = (f"fill: none, stroke: (paint: {color}, thickness: {num(lw)}pt, "
                             f"cap: \"{cap}\", join: \"{join}\")")
                out.append(f"(style: ({style}), segs: {_local_segs(shapes)})")
                cut += _tip_size(tip, lw, total)[0] if k < len(chain) - 1 else back
            return f"(cut: {num(cut)}, shapes: ({', '.join(out)}{',' if len(out) == 1 else ''}))"

        self._links = getattr(self, "_links", 0) + 1
        if (item.curved or item.labels) and len(item.points) != 2:
            raise ValueError("a curved or labelled link has two ends")
        labels = []
        origin = state.point(0.0, 0.0)
        for pos, text, options in item.labels:
            node = self._node(Node((0.0, 0.0), text, options), state, None)
            node = node.replace('(k: "n"', '(k: "ln"', 1)
            labels.append(f"(pos: {_plain(pos)}, origin: ({num(origin[0])}, {num(origin[1])}), node: {node})")
        curve = "none"
        if item.curved:
            def angle(value):
                return "none" if value is None else _plain(value)
            curve = (f"(bend: {angle(item.bend)}, out: {angle(item.out)}, into: {angle(item.into)}, "
                     f"loose: {_plain(item.looseness)}, min: {num(item.min_distance)})")
        fields = ['k: "e"', f'id: "l{self._links}"', f"curve: {curve}",
                  f"labels: ({', '.join(labels)}{',' if len(labels) == 1 else ''})", f"pts: ({', '.join(points)})",
                  f"strokes: ({', '.join(strokes)},)",
                  f"shorten: ({num(st.shorten_start)}, {num(st.shorten_end)})",
                  f"start: {tips(st.start_tips) if st.start_tips else 'none'}",
                  f"end: {tips(st.end_tips) if st.end_tips else 'none'}"]
        return "(" + ", ".join(fields) + ")"

    @staticmethod
    def _place(curve: str) -> str:
        return f"place(top + left, {curve})"

    def _color(self, color, alpha: float = 1.0) -> str:
        if isinstance(color, CMYKColor):
            ink = "cmyk(" + ", ".join(f"{round(c * 100, 3):g}%" for c in color.cmyk) + ")"
            # Typst's CMYK colours have no opacity: the same colour on screen, as an RGB one
            return ink if alpha >= 1.0 else f"rgb({ink}).transparentize({round((1 - alpha) * 100, 3):g}%)"
        r, g, b = color
        parts = [f"{round(c * 100, 3):g}%" for c in (r, g, b)]
        if alpha < 1.0:
            parts.append(f"{round(alpha * 100, 3):g}%")
        return f"rgb({', '.join(parts)})"

    def _fill(self, st: State) -> str:
        """The fill paint: a colour, or PGF's ``ball`` shading for ``ball color``."""
        alpha = st.fill_opacity if st.fill_opacity is not None else st.opacity
        if st.ball is None:
            return self._color(st.fill_rgb(), alpha)
        # PGF's ball: circles from a highlight up and left of the centre out to a circle twice
        # the item's size; the item's own outline falls halfway, at the colour mixed with black.
        ball = st.ball
        stops = [(mix_rgb(ball, (1.0, 1.0, 1.0), 0.15), 0), (mix_rgb(ball, (1.0, 1.0, 1.0), 0.75), 18),
                 (mix_rgb(ball, (0.0, 0.0, 0.0), 0.70), 36), (mix_rgb(ball, (0.0, 0.0, 0.0), 0.50), 50),
                 ((0.0, 0.0, 0.0), 100)]
        parts = ", ".join(f"({self._color(c, alpha)}, {k}%)" for c, k in stops)
        return (f"gradient.radial({parts}, center: (50%, 50%), radius: 100%, "
                f"focal-center: (30%, 30%), focal-radius: 0%, relative: \"self\")")

    def _stroke(self, st: State, thickness: Optional[float] = None, color: Optional[str] = None) -> str:
        if color is None:
            color = self._color(st.stroke_rgb(), st.draw_opacity if st.draw_opacity is not None else st.opacity)
        width = st.line_width if thickness is None else thickness
        parts = [f"paint: {color}", f"thickness: {num(width)}pt", f'cap: "{st.cap}"',
                 f'join: "{st.join}"', "miter-limit: 10"]
        dash = st.dash_lengths()
        if dash:
            on_off, phase = dash
            parts.append(f"dash: (array: ({', '.join(num(max(v, 0.0)) + 'pt' for v in on_off)},), "
                         f"phase: {num(phase)}pt)")
        return "(" + ", ".join(parts) + ")"

    def _pattern(self, st: State) -> str:
        name = st.pattern or ""
        alpha = st.fill_opacity if st.fill_opacity is not None else st.opacity
        color = self._color(st.pattern_color or (0, 0, 0), alpha)
        line = f"stroke: (paint: {color}, thickness: {num(0.4)}pt)"
        size = 3.0
        s = num(size)
        if name == "north east lines":
            body = f"curve({line}, curve.move((0pt, {s}pt)), curve.line(({s}pt, 0pt)))"
        elif name == "north west lines":
            body = f"curve({line}, curve.move((0pt, 0pt)), curve.line(({s}pt, {s}pt)))"
        elif name == "horizontal lines":
            body = f"curve({line}, curve.move((0pt, {num(size / 2)}pt)), curve.line(({s}pt, {num(size / 2)}pt)))"
        elif name == "vertical lines":
            body = f"curve({line}, curve.move(({num(size / 2)}pt, 0pt)), curve.line(({num(size / 2)}pt, {s}pt)))"
        elif name in ("crosshatch", "grid"):
            body = (f"curve({line}, curve.move((0pt, {s}pt)), curve.line(({s}pt, 0pt)), "
                    f"curve.move((0pt, 0pt)), curve.line(({s}pt, {s}pt)))")
        elif name in ("dots", "crosshatch dots"):
            body = f"place(dx: {num(size / 2 - 0.5)}pt, dy: {num(size / 2 - 0.5)}pt, circle(radius: {num(0.5)}pt, fill: {color}))"
        else:
            self.unknown.add(f"pattern={name}")
            return self._color(st.pattern_color or (0, 0, 0), 0.2)
        return f"tiling(size: ({s}pt, {s}pt), {{ {body} }})"

    def _curve(self, subs: List[SubPath], stroke: Optional[str], fill: Optional[str], even_odd: bool) -> str:
        parts = []
        for sub in subs:
            parts.append(f"curve.move(({num(sub.start[0])}pt, {num(-sub.start[1])}pt))")
            for seg in sub.segs:
                if seg[0] == "l":
                    p = seg[1]
                    parts.append(f"curve.line(({num(p[0])}pt, {num(-p[1])}pt))")
                else:
                    _, a, b, p = seg
                    parts.append(f"curve.cubic(({num(a[0])}pt, {num(-a[1])}pt), ({num(b[0])}pt, {num(-b[1])}pt), "
                                 f"({num(p[0])}pt, {num(-p[1])}pt))")
            if sub.closed:
                parts.append("curve.close(mode: \"straight\")")
        args = [f"stroke: {stroke if stroke else 'none'}"]
        args.append(f"fill: {fill if fill else 'none'}")
        if even_odd:
            args.append('fill-rule: "even-odd"')
        return f"curve({', '.join(args)}, {', '.join(parts)})"

    # nodes --------------------------------------------------------------------------------
    def _matrix(self, matrix: Matrix, state: State, clip: Optional[Rect]) -> str:
        """A ``\\matrix``: rc.typ sizes its columns and rows once the cells are laid out."""
        st = state.apply(matrix.options, node=True)
        em = st.font.size
        cells_state = state.apply(matrix.options)
        rows = []
        count = 0
        for row in matrix.rows:
            cells = []
            for cell in row:
                if cell is None:
                    cells.append("none")
                    continue
                options = ", ".join(o for o in (matrix.cell_options, cell.options) if o)
                placed = Node(at=(0.0, 0.0), content=cell.content, options=options, name=cell.name)
                cells.append(self._node(placed, cells_state, clip))
                count += 1
            rows.append("(" + ", ".join(cells) + ("," if len(cells) == 1 else "") + ")")
        x, y = state.point(matrix.at[0], matrix.at[1])
        xsep = st.inner_xsep if st.inner_xsep is not None else 0.3333 * em
        ysep = st.inner_ysep if st.inner_ysep is not None else 0.3333 * em
        outer = st.outer_sep if st.outer_sep is not None else 0.5 * st.line_width
        fields = [f"at: ({num(x)}, {num(y)})", f"csep: {num(length(matrix.column_sep, em))}",
                  f"rsep: {num(length(matrix.row_sep, em))}", f"pad: ({num(xsep + outer)}, {num(ysep + outer)})",
                  f"nodes: {count}", "rows: (" + ", ".join(rows) + ("," if len(rows) == 1 else "") + ")"]
        if matrix.name:
            fields.append(f"name: {string(matrix.name)}")
        return '(k: "mx", ' + ", ".join(fields) + ")"

    def _node(self, node: Node, state: State, clip: Optional[Rect]) -> str:
        st = state.apply(node.options, node=True)
        self.unknown.update(st.unknown)
        st.unknown.clear()
        # The node's own transformations move and turn the node, not its coordinate.
        local = state.copy()
        local.matrix = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
        local = local.apply(node.options, node=True)
        A, B, C, D, E, F = local.matrix
        rot = math.degrees(math.atan2(B, A))
        size = math.sqrt(abs(A * D - B * C))
        if st.transform_shape:
            oa, ob, oc, od = state.matrix[:4]
            rot += math.degrees(math.atan2(ob, oa))
            size *= math.sqrt(abs(oa * od - ob * oc))
        em = st.font.size
        if isinstance(node.at, Between):
            between = node.at
            ends = []
            for ref in (between.a, between.b):
                ox = length(ref.xshift, em) if ref.xshift else 0.0
                oy = length(ref.yshift, em) if ref.yshift else 0.0
                ends.append(f"(ref: {string(ref.node)}, anchor: {_anchor_value(ref.anchor)}, "
                            f"dx: {num(ox)}, dy: {num(oy)})")
            at = (f"between: ({', '.join(ends)}), dx: {num(E + st.node_shift[0])}, "
                  f"dy: {num(F + st.node_shift[1])}")
            if between.t is not None:
                at += f", t: {_plain(between.t)}"
            else:
                at += f", x: {num(state.point(between.x, 0.0)[0])}"
            fields = [f"at: ({at})"]
        elif isinstance(node.at, Ref):
            ref = node.at
            dx = (length(ref.xshift, em) if ref.xshift else 0.0) + E + st.node_shift[0]
            dy = (length(ref.yshift, em) if ref.yshift else 0.0) + F + st.node_shift[1]
            target = _anchor_value(ref.anchor)
            at = f"ref: {string(ref.node)}, anchor: {target}, dx: {num(dx)}, dy: {num(dy)}"
            if ref.x is not None:
                at += f", x: {num(state.point(ref.x, 0.0)[0] + E + st.node_shift[0])}"
            if ref.y is not None:
                at += f", y: {num(state.point(0.0, ref.y)[1] + F + st.node_shift[1])}"
            elif ref.y_of is not None:
                other = ref.y_of
                ody = (length(other.yshift, em) if other.yshift else 0.0) + F + st.node_shift[1]
                at += (f", yref: (ref: {string(other.node)}, anchor: {_anchor_value(other.anchor)}, "
                       f"dy: {num(ody)})")
            fields = [f"at: ({at})"]
        else:
            x, y = state.point(node.at[0], node.at[1])
            x += E + st.node_shift[0]
            y += F + st.node_shift[1]
            fields = [f"at: ({num(x)}, {num(y)})"]
        if node.name:
            fields.append(f"name: {string(node.name)}")
        if abs(size - 1.0) > 1e-9:
            fields.append(f"scale: {_plain(size)}")
        lines, par = self._node_text(node.content, st)
        if par is not None:
            fields.append(f"par: {par}")
            fields.append("lines: ()")
        else:
            fields.append("lines: (" + ", ".join(lines) + ("," if len(lines) == 1 else "") + ")")
            if isinstance(node.content, str):
                skips = line_skips(node.content)
            elif isinstance(node.content, (list, tuple)):
                skips = _content_lines(node.content)[1]
            else:
                skips = []
            if any(skips):
                gaps = [pt(length(v, em, "pt")) if v else "0pt" for v in skips]
                fields.append("gaps: (" + ", ".join(gaps) + ("," if len(gaps) == 1 else "") + ")")
        fields.append(f"skip: {pt(baseline_skip(em))}")
        if st.align in ("center", "right", "flush center", "flush right"):
            fields.append(f'align: "{st.align.replace("flush ", "")}"')
        if st.text_width is not None and par is None:
            fields.append(f"width: {pt(st.text_width)}")
        xsep = st.inner_xsep if st.inner_xsep is not None else 0.3333 * em
        ysep = st.inner_ysep if st.inner_ysep is not None else 0.3333 * em
        fields.append(f"xsep: {pt(xsep)}, ysep: {pt(ysep)}")
        outer = st.outer_sep if st.outer_sep is not None else 0.5 * st.line_width
        fields.append(f"outer: {pt(outer)}")
        if st.minimum_width:
            fields.append(f"minw: {pt(st.minimum_width)}")
        if st.minimum_height:
            fields.append(f"minh: {pt(st.minimum_height)}")
        if st.text_height is not None:
            fields.append(f"theight: {pt(st.text_height)}")
        if st.text_depth is not None:
            fields.append(f"tdepth: {pt(st.text_depth)}")
        if st.shape != "rectangle":
            fields.append(f'shape: "{st.shape}"')
            if st.shape == "star":
                fields.append(f"points: {st.star_points}, ratio: {st.star_ratio:g}")
            if st.shape == "regular polygon":
                fields.append(f"points: {st.regular_sides}")
            if st.shape_border_rotate:
                fields.append(f"border-rotate: {st.shape_border_rotate:g}")
        if st.node_draw and not st.draw_none:
            fields.append(f"stroke: {self._stroke(st)}")
        if st.node_fill:
            fields.append(f"fill: {self._fill(st)}")
        if st.rounded:
            fields.append(f"rounded: {pt(st.rounded)}")
        anchor = st.anchor
        if isinstance(anchor, (int, float)):
            fields.append(f"anchor: {float(anchor):g}")
        elif anchor != "center":
            fields.append(f'anchor: "{anchor}"')
        if abs(rot) > 1e-9:
            fields.append(f"rot: {rot:.4f}")
        if clip is not None:
            fields.append("clamp: (" + ", ".join(num(v) for v in clip) + ")")
        return '(k: "n", ' + ", ".join(fields) + ")"

    def _wrap_font(self, markup: str, st: State, color: bool = True) -> str:
        args = font_args(st.font)
        if color:
            text_rgb = st.text_rgb()
            alpha = st.text_opacity if st.text_opacity is not None else st.opacity
            if text_rgb != (0.0, 0.0, 0.0) or alpha < 1:
                args.append(f"fill: {self._color(text_rgb, alpha)}")
        body = f"text({', '.join(args)})[{markup}]" if args else f"[{markup}]"
        if st.font.smallcaps:
            body = f"smallcaps({body})"
        return body

    def _node_text(self, content, st: State) -> Tuple[List[str], Optional[str]]:
        if st.text_width is not None and isinstance(content, str) and content.strip():
            # Every line carries a strut, as TeX spaces baselines by \baselineskip even for a
            # line that holds only a \rule (Typst would give it the rule's height alone).
            markup = "#rc-strut()" + self.markup(content, st.font).replace("#linebreak()", "#linebreak()#rc-strut()")
            skip = baseline_skip(st.font.size)
            align = {"center": "center", "right": "right", "flush right": "right", "flush center": "center",
                     "left": "left", "flush left": "left"}.get(st.align or "", "left")
            justify = "true" if st.align in (None, "justify") else "false"
            inner = self._wrap_font(markup, st)
            par = (f"block(width: {pt(st.text_width)}, {{ set text(top-edge: {pt(0.7 * skip)}, "
                   f"bottom-edge: {pt(-0.3 * skip)}); set par(leading: 0pt, justify: {justify}, first-line-indent: 0pt); "
                   f"align({align}, {inner}) }})")
            # TeX sets the first and last lines at their natural height and depth
            # (no strut): rc.typ trims the paragraph's strut edges to those of the
            # first and last lines, each set on one line.
            parts = split_lines(content)
            first = self._wrap_font(self.markup(parts[0], st.font), st)
            last = self._wrap_font(self.markup(parts[-1], st.font), st)
            par += f", par-first: {first}, par-last: {last}, par-edges: ({pt(0.7 * skip)}, {pt(0.3 * skip)})"
            return [], par
        if isinstance(content, str):
            parts = split_lines(content)
            return [self._wrap_font(self.markup(p, st.font), st) for p in parts], None
        if isinstance(content, (list, tuple)):
            return [self._wrap_font(self.content(line, st), st) for line in _content_lines(content)[0]], None
        return [self._wrap_font(self.content(content, st), st)], None

    def markup(self, text: str, font: Font) -> str:
        markup, unknown = to_markup(text, font)
        self.unknown.update(unknown)
        return markup

    def content(self, content, st: State) -> str:
        """Markup for any node or cell content."""
        if content is None:
            return ""
        if isinstance(content, str):
            return self.markup(content, st.font)
        if isinstance(content, Table):
            return "#" + self.table(content, st)
        if isinstance(content, Scene):
            sub = Writer()
            text = sub.canvas(content, _inline_base(st), inline=True)
            self.unknown.update(sub.unknown)
            return "#" + text
        if isinstance(content, (list, tuple)):
            return "".join(self.content(part, st) for part in content)
        raise TypeError(f"cannot write {type(content).__name__} as node content")

    # tables ---------------------------------------------------------------------------------
    def table(self, table: Table, st: State) -> str:
        sep = length(table.tabcolsep, st.font.size) if table.tabcolsep else 6.0
        cols, rules, unknown = parse_columns(table.columns, sep)
        self.unknown.update(unknown)
        skip = baseline_skip(st.font.size)
        strut = (0.7 * skip * table.arraystretch, 0.3 * skip * table.arraystretch)
        rows = []
        for index, row in enumerate(table.rows):
            if isinstance(row, str):
                name = row.split("{")[0].strip()
                if name == "vspace":
                    rows.append(f"(rule: 0pt, above: {pt(length(row[7:-1], st.font.size))}, below: 0pt)")
                    continue
                t, above, below = _RULES.get(name, (0.4, 0.0, 0.0))
                if table.rule_width:
                    t = table.rule_width * (1.6 if name in ("toprule", "bottomrule") else 1.0)
                if name == "hline" and index > 0 and table.rows[index - 1] == "hline":
                    above = 2.0   # \hline\hline: \doublerulesep between the rules
                if name not in _RULES:
                    self.unknown.add("\\" + name)
                rows.append(f"(rule: {pt(t)}, above: {pt(above)}, below: {pt(below)})")
                continue
            cells = []
            col = 0
            row, fill = _row_color(row, st)
            for cell in row:
                span, body = 1, cell
                spec = None
                if isinstance(cell, Cell):
                    span, body, spec = cell.span, cell.content, cell.spec
                last = min(col + span, len(cols)) - 1
                if spec:
                    own, _, more = parse_columns(spec, sep)
                    self.unknown.update(more)
                    align, _, lpad, rpad = own[0] if own else ("l", None, sep, sep)
                elif col < len(cols):
                    align, lpad, rpad = cols[col][0], cols[col][2], cols[last][3]
                else:
                    align, lpad, rpad = "l", sep, sep
                body, own_fill = _cell_color(body, st)
                markup = self.content(body, st)
                own_text = f", {self._color(own_fill)}" if own_fill is not None else ""
                cells.append(f'([{markup}], {span}, "{align}", {pt(lpad)}, {pt(rpad)}{own_text})')
                col += span
            fill_text = f", fill: {self._color(fill)}" if fill is not None else ""
            rows.append("(cells: (" + ", ".join(cells) + ("," if len(cells) == 1 else "") + ")" + fill_text + ")")
        col_text = ", ".join(f'(align: "{a}", width: {pt(w) if w is not None else "none"}, lpad: {pt(lp)}, rpad: {pt(rp)})'
                             for a, w, lp, rp in cols)
        if len(cols) == 1:
            col_text += ","
        rules_text = ", ".join(str(r) for r in rules)
        valign = table.valign or "c"
        axis = 0.25 * st.font.size
        return (f"rc-tabular(({col_text}), ({rules_text},), ({', '.join(rows)}{',' if len(rows) == 1 else ''}), "
                f"strut: ({pt(strut[0])}, {pt(strut[1])}), valign: \"{valign}\", axis: {pt(axis)}, skip: {pt(skip)}"
                + (f", rule: {pt(table.rule_width)}" if table.rule_width else "")
                + (f", paint: {self._color(mix(table.rule_color, st.colors))}" if table.rule_color else "") + ")")


_CELLCOLOR = re.compile(r"^\s*\\cellcolor\s*\{([^}]*)\}")


def _cell_color(content: Any, st: State):
    """A cell that opens with colortbl's ``\\cellcolor{c}``: the cell without it, and c."""
    head = content[0] if isinstance(content, list) and content else content
    m = _CELLCOLOR.match(head) if isinstance(head, str) else None
    if not m:
        return content, None
    rest = head[m.end():]
    return [rest] + list(content[1:]) if isinstance(content, list) else rest, mix(m.group(1), st.colors)


_ROWCOLOR = re.compile(r"^\s*\\rowcolor\s*\{([^}]*)\}")


def _row_color(row: list, st: State):
    """A row whose first cell opens with colortbl's ``\\rowcolor{c}``: the row without it, and c."""
    if not row:
        return row, None
    first = row[0]
    content = first.content if isinstance(first, Cell) else first
    head = content[0] if isinstance(content, list) and content and isinstance(content[0], str) else content
    if not isinstance(head, str):
        return row, None
    m = _ROWCOLOR.match(head)
    if not m:
        return row, None
    rest = head[m.end():]
    if isinstance(content, list):
        content = [rest] + list(content[1:])
    else:
        content = rest
    first = Cell(content, first.span, first.spec) if isinstance(first, Cell) else content
    return [first] + list(row[1:]), mix(m.group(1), st.colors)


def _inline_base(st: State) -> State:
    """The state an inline picture starts from: the surrounding font, default geometry."""
    base = State()
    base.font = st.font
    base.colors = dict(st.colors)
    base.styles = dict(st.styles)
    base.arrow_default = st.arrow_default   # \tikz inside a node keeps the picture's ">" tip
    base.unknown = st.unknown
    return base


PREAMBLE = """#import "@rockcompass/rc:1.0.0": *
#import "@preview/mitex:0.2.8": mi, mitex-convert, mitex-scope
#let rc-mi(body, texts) = {{
  // mitex with the \\text{{RCPHn}} groups replaced by text RockCompass set itself
  let res = mitex-convert(mode: "math", body)
  for i in range(texts.len()) {{ res = res.replace("#textmath[RCPH" + str(i) + "];", "#rctexts.at(" + str(i) + ");") }}
  math.equation(block: false, eval("$" + res + "$", scope: mitex-scope + (rctexts: texts)))
}}
#set page(width: auto, height: auto, margin: {margin}, fill: none)
#set text(font: {font}, size: {size}, top-edge: "bounds", bottom-edge: "bounds", lang: "en")
#set par(leading: 0pt, spacing: 0pt)
#set sub(typographic: false, size: 0.7em, baseline: 0.15em)
#set super(typographic: false, size: 0.7em, baseline: -0.413em)
"""


ARABIC_RULE = ('#show regex("[\\u{0600}-\\u{06FF}\\u{0750}-\\u{077F}\\u{0870}-\\u{08FF}'
               '\\u{FB50}-\\u{FDFF}\\u{FE70}-\\u{FEFF}]+"): set text(size: 1.15em)\n')


def mix_rgb(a, b, t: float):
    """``t`` of colour ``a`` and the rest of ``b`` (xcolor's a!t!b, t from 0 to 1)."""
    return tuple(t * x + (1 - t) * y for x, y in zip(a, b))


def _local_segs(shapes: List[SubPath]) -> str:
    """Sub-paths as rc.typ's link tips take them: ("m", x, y), ("l", x, y),
    ("c", x1, y1, x2, y2, x, y) and ("z",), in points."""
    parts = []
    for sub in shapes:
        parts.append(f'("m", {num(sub.start[0])}, {num(sub.start[1])})')
        for seg in sub.segs:
            if seg[0] == "l":
                parts.append(f'("l", {num(seg[1][0])}, {num(seg[1][1])})')
            else:
                parts.append('("c", ' + ", ".join(f"{num(c)}" for q in seg[1:] for c in q) + ")")
        if sub.closed:
            parts.append('("z",)')
    return "(" + ", ".join(parts) + ("," if len(parts) == 1 else "") + ")"


def _anchor_value(anchor: str) -> str:
    try:
        return f"{float(anchor):g}"
    except ValueError:
        return string(anchor.strip())


def write_typst_document(scene: Scene, margin: str = "1mm", unknown: Optional[Set[str]] = None,
                         scale: float = 1.0, font_size: Optional[float] = None) -> str:
    """A complete Typst document holding the scene, framed like LaTeX's ``standalone``.

    ``scale`` multiplies the picture's coordinates (not its text or lines) and
    ``font_size`` sets its normal text size, as a print layout asks
    (see :mod:`rockcompass.layout`).
    """
    with body_size(font_size):
        writer = Writer()
        base = State()
        if scale != 1.0:
            base.matrix = (scale, 0.0, 0.0, scale, 0.0, 0.0)
        body = ["#" + writer.canvas(scene, base)]
        text_base = State()
        before = [writer.content(part, text_base) for part in scene.before]
        after = [writer.content(part, text_base) for part in scene.after]
        if unknown is not None:
            unknown.update(writer.unknown)
        head = PREAMBLE.format(margin=margin, font=string(family_name(Font())), size=pt(base_size()))
    parts_text = "".join(before + body + after)
    if has_arabic(parts_text):
        # Arabic letters come from Amiri (the fallback font); its letters look smaller than
        # Latin Modern's at one size, so they are enlarged as the LaTeX version does.
        head += ARABIC_RULE
    parts = before + body + after
    return head + "\n" + "\n".join(p for p in parts if p) + "\n"


def _content_lines(content) -> Tuple[List[list], List[str]]:
    """A list content split at the ``\\\\`` of its text parts: the lines, and each break's extra space."""
    lines: List[list] = [[]]
    skips: List[str] = []
    for part in content:
        if isinstance(part, str):
            pieces = split_lines(part)
            extra = line_skips(part)
            lines[-1].append(pieces[0])
            for piece, skip in zip(pieces[1:], extra):
                lines.append([piece])
                skips.append(skip)
        else:
            lines[-1].append(part)
    return lines, skips
