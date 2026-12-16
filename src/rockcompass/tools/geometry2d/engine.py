"""Plane geometry computed with NumPy: points, lines, circles and measures.

Every construction step of a ``geometry2d`` specification is computed here,
so the drawing is exact and the measures (lengths, angles, areas) are known.
"""

import math
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np

EPS = 1e-9


class GeometryError(ValueError):
    """A construction that cannot be made, e.g. two parallel lines intersected."""


@dataclass
class Line:
    """The line through ``p`` with direction ``d`` (a unit vector)."""

    p: np.ndarray
    d: np.ndarray

    @classmethod
    def through(cls, a: np.ndarray, b: np.ndarray) -> "Line":
        direction = b - a
        length = float(np.hypot(*direction))
        if length < EPS:
            raise GeometryError("the two points are the same, so they do not define a line")
        return cls(a.astype(float), direction / length)

    def normal(self) -> np.ndarray:
        return np.array([-self.d[1], self.d[0]])

    def equation(self, decimals: int) -> str:
        """``y = m x + p``, or ``x = c`` for a vertical line."""
        if abs(self.d[0]) < EPS:
            return f"x = {fmt(self.p[0], decimals)}"
        slope = self.d[1] / self.d[0]
        intercept = self.p[1] - slope * self.p[0]
        text = "y = "
        if abs(slope) > EPS:
            m = fmt(slope, decimals)
            text += {"1": "x", "-1": "-x"}.get(m, f"{m} x")
            if abs(intercept) > EPS:
                text += f" {'+' if intercept > 0 else '-'} {fmt(abs(intercept), decimals)}"
        else:
            text += fmt(intercept, decimals)
        return text


@dataclass
class Circle:
    c: np.ndarray
    r: float


def fmt(value: float, decimals: int) -> str:
    rounded = round(float(value), decimals)
    if rounded == 0:
        rounded = 0.0
    text = f"{rounded:.{decimals}f}".rstrip("0").rstrip(".")
    return text if text not in ("", "-0") else "0"


def point(xy: Sequence[float]) -> np.ndarray:
    return np.array([float(xy[0]), float(xy[1])])


def rotate(v: np.ndarray, degrees: float) -> np.ndarray:
    a = math.radians(degrees)
    c, s = math.cos(a), math.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def distance(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.hypot(*(b - a)))


def direction_deg(v: np.ndarray) -> float:
    return math.degrees(math.atan2(v[1], v[0])) % 360


def angle_at(a: np.ndarray, o: np.ndarray, b: np.ndarray) -> float:
    """The angle AOB in degrees, between 0 and 180."""
    u, v = a - o, b - o
    if np.hypot(*u) < EPS or np.hypot(*v) < EPS:
        raise GeometryError("an angle needs three distinct points")
    cosine = float(np.dot(u, v) / (np.hypot(*u) * np.hypot(*v)))
    return math.degrees(math.acos(max(-1.0, min(1.0, cosine))))


def cross(u: np.ndarray, v: np.ndarray) -> float:
    return float(u[0] * v[1] - u[1] * v[0])


def project(p: np.ndarray, line: Line) -> np.ndarray:
    return line.p + float(np.dot(p - line.p, line.d)) * line.d


def reflect_over_line(p: np.ndarray, line: Line) -> np.ndarray:
    return 2 * project(p, line) - p


def intersect_lines(l1: Line, l2: Line) -> List[np.ndarray]:
    denominator = cross(l1.d, l2.d)
    if abs(denominator) < EPS:
        raise GeometryError("the two lines are parallel, so they do not meet")
    t = cross(l2.p - l1.p, l2.d) / denominator
    return [l1.p + t * l1.d]


def intersect_line_circle(line: Line, circle: Circle) -> List[np.ndarray]:
    """Points ordered along the direction of the line."""
    foot = project(circle.c, line)
    h = distance(foot, circle.c)
    if h > circle.r + 1e-7:
        raise GeometryError("the line does not meet the circle")
    half = math.sqrt(max(0.0, circle.r ** 2 - h ** 2))
    if half < 1e-7:
        return [foot]
    return [foot - half * line.d, foot + half * line.d]


def intersect_circles(c1: Circle, c2: Circle) -> List[np.ndarray]:
    """Points ordered left of the line from the first centre to the second first."""
    d = distance(c1.c, c2.c)
    if d < EPS:
        raise GeometryError("the two circles have the same centre")
    if d > c1.r + c2.r + 1e-7 or d < abs(c1.r - c2.r) - 1e-7:
        raise GeometryError("the two circles do not meet")
    a = (c1.r ** 2 - c2.r ** 2 + d ** 2) / (2 * d)
    h = math.sqrt(max(0.0, c1.r ** 2 - a ** 2))
    u = (c2.c - c1.c) / d
    base = c1.c + a * u
    normal = np.array([-u[1], u[0]])
    if h < 1e-7:
        return [base]
    return [base + h * normal, base - h * normal]


def circumcircle(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> Circle:
    d = 2 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1]))
    if abs(d) < EPS:
        raise GeometryError("the three points are on one line, so they have no circumcircle")
    sa, sb, sc = (float(np.dot(p, p)) for p in (a, b, c))
    x = (sa * (b[1] - c[1]) + sb * (c[1] - a[1]) + sc * (a[1] - b[1])) / d
    y = (sa * (c[0] - b[0]) + sb * (a[0] - c[0]) + sc * (b[0] - a[0])) / d
    centre = np.array([x, y])
    return Circle(centre, distance(centre, a))


def incircle(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> Circle:
    la, lb, lc = distance(b, c), distance(c, a), distance(a, b)
    area2 = abs(cross(b - a, c - a))
    if area2 < EPS:
        raise GeometryError("the three points are on one line, so they have no incircle")
    centre = (la * a + lb * b + lc * c) / (la + lb + lc)
    return Circle(centre, area2 / (la + lb + lc))


def triangle_center(kind: str, a: np.ndarray, b: np.ndarray, c: np.ndarray) -> np.ndarray:
    if abs(cross(b - a, c - a)) < EPS:
        raise GeometryError("the three points are on one line, so they do not form a triangle")
    if kind == "centroid":
        return (a + b + c) / 3
    if kind == "circumcenter":
        return circumcircle(a, b, c).c
    if kind == "incenter":
        return incircle(a, b, c).c
    # orthocenter: H = A + B + C - 2 O
    return a + b + c - 2 * circumcircle(a, b, c).c


def polygon_area(points: Sequence[np.ndarray]) -> float:
    total = 0.0
    for i, p in enumerate(points):
        q = points[(i + 1) % len(points)]
        total += p[0] * q[1] - q[0] * p[1]
    return abs(total) / 2


def clip_line(line: Line, window: Tuple[float, float, float, float]) -> Optional[Tuple[np.ndarray, np.ndarray]]:
    """The part of an infinite line inside the window (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = window
    t_low, t_high = -math.inf, math.inf
    for k, (low, high) in enumerate(((x0, x1), (y0, y1))):
        if abs(line.d[k]) < EPS:
            if not low <= line.p[k] <= high:
                return None
            continue
        t1 = (low - line.p[k]) / line.d[k]
        t2 = (high - line.p[k]) / line.d[k]
        t_low = max(t_low, min(t1, t2))
        t_high = min(t_high, max(t1, t2))
    if t_high - t_low < EPS:
        return None
    return line.p + t_low * line.d, line.p + t_high * line.d


def clip_ray(origin: np.ndarray, through: np.ndarray, window) -> Optional[Tuple[np.ndarray, np.ndarray]]:
    line = Line.through(origin, through)
    piece = clip_line(line, window)
    if piece is None:
        return None
    end = max(piece, key=lambda p: float(np.dot(p - origin, line.d)))
    return origin, end


class Scene:
    """The objects built so far, by id."""

    def __init__(self) -> None:
        self.points: Dict[str, np.ndarray] = {}
        self.lines: Dict[str, Line] = {}
        self.circles: Dict[str, Circle] = {}

    def kind(self, name: str) -> Optional[str]:
        for kind, table in (("point", self.points), ("line", self.lines), ("circle", self.circles)):
            if name in table:
                return kind
        return None
