"""Plane geometry used by the ``mechanics`` tool: directions, rectangles and tangents to pulleys."""

import math
from typing import List, Optional, Sequence, Tuple

import numpy as np

Vec = np.ndarray


class MechanicsError(ValueError):
    """A step that cannot be built; the message says why."""


def v(x: float, y: float) -> Vec:
    return np.array([float(x), float(y)])


def direction(degrees: float) -> Vec:
    a = math.radians(degrees)
    return v(math.cos(a), math.sin(a))


def angle_of(d: Vec) -> float:
    """Direction of a vector in degrees, in (-180, 180]."""
    return math.degrees(math.atan2(d[1], d[0]))


def unit(d: Vec) -> Vec:
    n = float(np.hypot(*d))
    if n < 1e-12:
        raise MechanicsError("two objects are at the same place, so no direction joins them")
    return d / n


def left_normal(d: Vec) -> Vec:
    return v(-d[1], d[0])


def cross(a: Vec, b: Vec) -> float:
    return float(a[0] * b[1] - a[1] * b[0])


def box_exit(center: Vec, u: Vec, n: Vec, half_w: float, half_h: float, toward: Vec) -> Vec:
    """Where the ray from the centre of a rectangle toward a point leaves the rectangle."""
    d = toward - center
    if np.hypot(*d) < 1e-12:
        return center.copy()
    du, dn = float(d @ u), float(d @ n)
    t = min(half_w / abs(du) if abs(du) > 1e-12 else math.inf, half_h / abs(dn) if abs(dn) > 1e-12 else math.inf)
    return center + t * d


def tangent(c1: Vec, rho1: float, c2: Vec, rho2: float) -> Tuple[Vec, Vec]:
    """The common tangent of two circles, met in the order circle 1 then circle 2.

    A signed radius is positive when the circle lies to the left of the direction of travel (the rope goes round
    it counter-clockwise) and negative when it lies to the right; a point is a circle of radius zero.
    Returns the two points of tangency."""
    d = c2 - c1
    dist = float(np.hypot(*d))
    delta = rho2 - rho1
    if dist < 1e-12 or abs(delta) > dist:
        raise MechanicsError("a rope cannot pass between two objects that overlap")
    theta = math.atan2(d[1], d[0]) - math.asin(delta / dist)
    n = v(-math.sin(theta), math.cos(theta))
    return c1 - rho1 * n, c2 - rho2 * n


def arc_angles(center: Vec, start: Vec, end: Vec, counterclockwise: bool) -> Tuple[float, float]:
    """Start and end angles (degrees) of an arc from one point of a circle to another in the given sense."""
    a0 = angle_of(start - center)
    a1 = angle_of(end - center)
    if counterclockwise:
        while a1 < a0 - 1e-9:
            a1 += 360
    else:
        while a1 > a0 + 1e-9:
            a1 -= 360
    return a0, a1


def hatch(a: Vec, b: Vec, side: Vec, step: float = 0.18, depth: float = 0.16) -> List[Tuple[Vec, Vec]]:
    """Short slanted strokes along the segment ab, on the side given by the vector ``side``."""
    length = float(np.hypot(*(b - a)))
    if length < 1e-9:
        return []
    t = (b - a) / length
    s = unit(side)
    slant = unit(s + t) * depth * math.sqrt(2)
    count = max(1, int(length / step))
    out = []
    for i in range(count + 1):
        p = a + t * (i * length / count)
        out.append((p, p + slant))
    return out


def polyline_length(points: Sequence[Vec]) -> float:
    return float(sum(np.hypot(*(q - p)) for p, q in zip(points, points[1:])))


def project_on_segment(p: Vec, a: Vec, b: Vec) -> Tuple[float, float]:
    """Fraction along ab of the projection of p, and the distance from p to the line ab."""
    ab = b - a
    t = float((p - a) @ ab / (ab @ ab))
    foot = a + t * ab
    return t, float(np.hypot(*(p - foot)))


def fmt(x: float, decimals: int = 2) -> str:
    text = f"{x:.{decimals}f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


def nearest(points: Sequence[Vec], target: Vec) -> Optional[Vec]:
    return min(points, key=lambda p: float(np.hypot(*(p - target)))) if points else None
