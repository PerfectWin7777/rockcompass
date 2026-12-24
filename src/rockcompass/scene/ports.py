"""Logic gates drawn as circuitikz draws its ``<style> <kind> port`` nodes.

The reader meets these nodes in a tool's TikZ.  For Typst it needs their outline
(thin leads, a thick body, a bubble for a negated output) and their anchors
(``in 1``, ``out``, ``north``…).  The geometry below is RockCompass's own, written
from the outlines circuitikz produces, measured in big points about the node's
centre; nothing here comes from circuitikz's code.
"""

import math
from typing import Callable, Dict, List, Optional, Tuple

from .model import Node, P, Path

Point = Tuple[float, float]

STYLES = ("american", "european", "ieeestd")
KINDS = ("and", "nand", "or", "nor", "xor", "xnor", "not")

_R = 1.4 * 72 / 2.54            # circuitikz's base length (1.4 cm) in big points
_BP = 72.27 / 72                # points per big point
_KAPPA = 0.5523                 # Bézier handle of a quarter ellipse
_THIN, _THICK = "line width=0.4pt", "line width=0.8pt"

# default body sizes, in units of _R: (width, height)
_SIZES = {"american": (1.1, 0.8), "european": (1.4, 0.65)}

# European box labels (in math, normal size, not scaled with the gate)
_LABELS = {"and": r"$\&$", "nand": r"$\&$", "or": r"$\geq 1$", "nor": r"$\geq 1$",
           "xor": r"$=1$", "xnor": r"$=1$", "not": r"$1$"}

_NEGATED = ("nand", "nor", "xnor", "not")


def port_of(options: List[Tuple[str, Optional[str]]]) -> Optional["Port"]:
    """The gate a node's options make, or None when they make no gate."""
    style = kind = None
    n, scale, size = 2, 1.0, {}
    for key, value in options:
        words = key.split()
        if value is None and len(words) == 3 and words[0] in STYLES and words[1] in KINDS and words[2] == "port":
            style, kind = words[0], words[1]
        elif key == "number inputs" and value:
            n = int(float(value))
        elif key == "scale" and value:
            scale = float(value)
        elif key.startswith("circuitikz/tripoles/") and key.endswith(("/height", "/width")) and value:
            size[key.rsplit("/", 1)[1]] = float(value)
    if style is None:
        return None
    return Port(style, kind, 1 if kind == "not" else max(n, 2), scale, size.get("width"), size.get("height"))


def _ellipse_arc(path: P, cx: float, cy: float, rx: float, ry: float, start: float, end: float) -> None:
    """Append an elliptic arc from angle ``start`` to ``end`` (degrees) as Béziers."""
    sign = 1 if end >= start else -1
    a, stop = math.radians(start), math.radians(end)
    while sign * (stop - a) > 1e-9:      # quarter turns from the start, the rest last
        b = a + sign * min(math.pi / 2, sign * (stop - a))
        k = 4 / 3 * math.tan((b - a) / 4)
        p0 = (cx + rx * math.cos(a), cy + ry * math.sin(a))
        p3 = (cx + rx * math.cos(b), cy + ry * math.sin(b))
        c1 = (p0[0] - k * rx * math.sin(a), p0[1] + k * ry * math.cos(a))
        c2 = (p3[0] + k * rx * math.sin(b), p3[1] - k * ry * math.cos(b))
        path.curve(c1, c2, p3)
        a = b


def _circle(cx: float, r: float) -> P:
    path = P().move((cx + r, 0.0))
    _ellipse_arc(path, cx, 0.0, r, r, 0, 360)
    return path.close()


def _bezier_x_at(p0: Point, c1: Point, c2: Point, p3: Point, y: float) -> float:
    """x of a cubic whose y rises with t, where it meets the height ``y``."""
    def at(t: float, i: int) -> float:
        u = 1 - t
        return u ** 3 * p0[i] + 3 * u * u * t * c1[i] + 3 * u * t * t * c2[i] + t ** 3 * p3[i]
    lo, hi = 0.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if at(mid, 1) < y:
            lo = mid
        else:
            hi = mid
    return at((lo + hi) / 2, 0)


class Port:
    """One gate: its anchors and its strokes, in big points about the node's centre."""

    def __init__(self, style: str, kind: str, n: int, scale: float = 1.0,
                 width: Optional[float] = None, height: Optional[float] = None) -> None:
        self.style, self.kind, self.n, self.s = style, kind, n, scale
        self.anchors: Dict[str, Point] = {"center": (0.0, 0.0)}
        self.strokes: List[Tuple[str, P]] = []      # ("thin" | "thick" | "bubble", path)
        self.label: Optional[Tuple[Point, str]] = None
        if style == "ieeestd":
            self._ieee()
        elif kind == "not" and style == "american":
            self._american_not()
        else:
            w, h = _SIZES[style]
            self.w = (width if width is not None else w) * _R * scale
            self.h = (height if height is not None else h) * _R * scale
            (self._european if style == "european" else self._american)()

    # -- shared ----------------------------------------------------------------------------
    def _pins(self, half: float) -> List[float]:
        if self.kind == "not":
            return [0.0]
        step = 2 * half / self.n
        return [((self.n + 1) / 2 - i) * step for i in range(1, self.n + 1)]

    def _ends(self, west: float, east: float, half: float, top_x: float) -> None:
        a = self.anchors
        a["west"], a["east"], a["out"] = (west, 0.0), (east, 0.0), (east, 0.0)
        a["north"], a["south"] = (top_x, half), (top_x, -half)
        pins = self._pins(half)
        if self.kind == "not":
            a["in"] = (west, 0.0)
        for i, y in enumerate(pins, start=1):
            a[f"in {i}"] = (west, y)

    def _leads(self, west: float, ends: List[float]) -> None:
        path = P()
        for y, x in zip(self._pins(self.anchors["north"][1]), ends):
            path.move((west, y)).line((x, y))
        self.strokes.append(("thin", path))

    # -- European boxes --------------------------------------------------------------------
    def _european(self) -> None:
        w, half = self.w, self.h / 2
        left, right = -0.7 * w, -0.1 * w
        self._ends(-0.9 * w, 0.1 * w, half, -0.4 * w)
        self.strokes.append(("thick", P.poly([(left, half), (right, half), (right, -half), (left, -half)], closed=True)))
        self._leads(-0.9 * w, [left] * len(self._pins(half)))
        self.strokes.append(("thin", P().move((0.1 * w, 0.0)).line((right, 0.0))))
        if self.kind in _NEGATED:
            self.strokes.append(("thin", P().move((0.05 * w, 0.0)).line((right, 0.3 * half))))
        self.label = ((-0.4 * w, 0.0), _LABELS[self.kind])

    # -- American shapes -------------------------------------------------------------------
    def _american(self) -> None:
        w, half = self.w, self.h / 2
        back, tip = -0.75 * w, -0.05 * w
        bubble = 0.0375 * w
        front = tip - 2 * bubble if self.kind in _NEGATED else tip
        self._ends(-0.9 * w, 0.1 * w, half, -0.4 * w)
        pins = self._pins(half)
        body = P()
        if self.kind in ("and", "nand"):
            rx = front - back
            body.move((back, half)).line((back, -half))
            body.curve((back + _KAPPA * rx, -half), (front, -_KAPPA * half), (front, 0.0))
            body.curve((front, _KAPPA * half), (back + _KAPPA * rx, half), (back, half))
            ends = [back] * len(pins)
        else:
            c70, s70 = math.cos(math.radians(70)), math.sin(math.radians(70))
            rx, ry = 0.15 * w / (1 - c70), half / s70
            cx = back - rx * c70
            body.move((back, half))
            _ellipse_arc(body, cx, 0.0, rx, ry, 70, -70)
            body.curve((-0.25 * w, -half), (-0.25 * w, -half / 2), (front, 0.0))
            body.curve((-0.25 * w, half / 2), (-0.25 * w, half), (back, half))
            ends = [cx + rx * math.sqrt(max(0.0, 1 - (y / ry) ** 2)) for y in pins]
            if self.kind in ("xor", "xnor"):
                shift, shrink = 0.05 * w - 0.27 * self.s, 0.8 * self.s
                extra = P().move((cx - shift + (rx - shrink) * c70, (ry - shrink) * s70))
                _ellipse_arc(extra, cx - shift, 0.0, rx - shrink, ry - shrink, 70, -70)
                self.strokes.append(("thick", extra))
                ends = [x - shift - 1.08 * self.s for x in ends]
        body.close()
        self._leads(-0.9 * w, ends)
        self.strokes.append(("thin", P().move((0.1 * w, 0.0)).line((tip, 0.0))))
        self.strokes.append(("thick", body))
        if self.kind in _NEGATED:
            self.strokes.append(("thick", _circle(tip - bubble, bubble)))

    def _american_not(self) -> None:
        s = self.s
        half, edge = 0.5 * _R * s, 0.35 * _R * s
        tip, bubble = 0.275 * _R * s, 0.0375 * _R * s
        self._ends(-half, half, half, 0.0)
        self.strokes.append(("thick", P.poly([(tip, 0.0), (-edge, half), (-edge, -half)], closed=True)))
        self.strokes.append(("thick", _circle(tip + bubble, bubble)))
        self.strokes.append(("thin", P().move((-half, 0.0)).line((-edge, 0.0))
                             .move((half, 0.0)).line((tip + 2 * bubble, 0.0))))

    # -- IEEE shapes (a fixed size, whatever the number of inputs) ------------------------
    def _ieee(self) -> None:
        s = self.s
        sc = lambda *xy: tuple(v * s for v in xy)    # noqa: E731
        half = 15.874 * s
        bubble_r, bubble_c = 2.445 * s, 0.0
        if self.kind == "not":
            back, tip = -13.747 * s, 13.747 * s
            self._ends(-24.858 * s, 24.858 * s, half, 0.0)
            self.anchors["west"] = (back, 0.0)
            self.strokes.append(("thin", P().move((-24.858 * s, 0.0)).line((back, 0.0))))
            self.strokes.append(("thick", P.poly([(back, half), (tip, 0.0), (back, -half)], closed=True)))
            bubble_c = tip + bubble_r
        else:
            self._ends(-30.648 * s, 30.648 * s, half, 0.0)
            back, tip = -19.537 * s, 19.537 * s
            pins = self._pins(half)
            body = P().move((back, half))
            if self.kind in ("and", "nand"):
                body.line(sc(3.663, 15.874)).curve(sc(12.430, 15.874), sc(19.537, 8.767), (tip, 0.0))
                body.curve(sc(19.537, -8.767), sc(12.430, -15.874), sc(3.663, -15.874)).line((back, -half))
                ends = [back] * len(pins)
            else:
                rear = (sc(-22.891, -15.874), sc(-18.266, -5.905), sc(-18.266, 5.905), sc(-22.891, 15.874))
                body.line(sc(-8.857, 15.874)).curve(sc(2.803, 16.201), sc(13.708, 10.106), (tip, 0.0))
                body.curve(sc(13.708, -10.103), sc(2.803, -16.199), sc(-8.856, -15.872)).line(rear[0])
                body.curve(rear[1], rear[2], rear[3])
                ends = [min(_bezier_x_at(*rear, y), back) for y in pins]
                if self.kind in ("xor", "xnor"):
                    d = 3.048 * s
                    self.strokes.append(("thick", P().move((rear[0][0] - d, rear[0][1]))
                                         .curve((rear[1][0] - d, rear[1][1]), (rear[2][0] - d, rear[2][1]),
                                                (rear[3][0] - d, rear[3][1]))))
            body.close()
            self.strokes.append(("thick", body))
            self._leads(-30.648 * s, ends)
            bubble_c = tip + bubble_r
        out_from = bubble_c + bubble_r if self.kind in _NEGATED else tip
        self.strokes.append(("thin", P().move((out_from, 0.0)).line((self.anchors["out"][0], 0.0))))
        if self.kind in _NEGATED:
            self.strokes.append(("bubble", _circle(bubble_c, bubble_r)))

    # -- placing ---------------------------------------------------------------------------
    def anchor(self, name: str, center_pt: Point) -> Point:
        """The anchor ``name``, in points, for a gate centred at ``center_pt`` (points)."""
        x, y = self.anchors[name.strip()]
        return (center_pt[0] + x * _BP, center_pt[1] + y * _BP)

    def items(self, center_pt: Point, from_pt: Callable[[Point], Point],
              options: List[Tuple[str, Optional[str]]] = ()) -> List[object]:
        """The gate's scene items, in picture coordinates (``from_pt`` maps points to them).

        Of the node's ``options``, its colours, line width and opacity go to the lines of the gate.
        """
        fill = next((v for k, v in reversed(options) if k == "fill" and v and v != "none"), None)
        own = "".join(f", {k}={v}" for k, v in options if k in ("draw", "opacity") and v)
        width = next((v for k, v in reversed(options) if k == "line width" and v), None)
        if width:                                                       # circuitikz draws a gate twice as thick
            own += f", line width={2 * float(width.replace('pt', '')):g}pt"
        color = next((v for k, v in reversed(options) if k in ("color", "draw") and v and v != "none"), None)
        def place(p: Point) -> Point:
            return from_pt((center_pt[0] + p[0] * _BP, center_pt[1] + p[1] * _BP))

        out: List[object] = []
        for weight, path in self.strokes:
            moved = P()
            for op in path.ops:
                if op[0] in ("move", "line"):
                    moved.ops.append((op[0], place(op[1])))
                elif op[0] == "curve":
                    moved.ops.append(("curve", place(op[1]), place(op[2]), place(op[3])))
                else:
                    moved.ops.append(op)
            if weight == "bubble":
                out.append(Path(moved, f"{_THICK}{own}, fill=white", "filldraw"))
            elif fill and weight != "thin" and ("close",) in path.ops:
                out.append(Path(moved, f"{_THICK}{own}, fill={fill}", "filldraw"))
            else:
                out.append(Path(moved, (_THIN if weight == "thin" else _THICK) + own, "draw"))
        if self.label is not None:
            at, text = self.label
            out.append(Node(place(at), text, "inner sep=0pt, font=\\normalsize" + (f", text={color}" if color else "")
                            + "".join(f", {k}={v}" for k, v in options if k == "opacity")))
        return out
