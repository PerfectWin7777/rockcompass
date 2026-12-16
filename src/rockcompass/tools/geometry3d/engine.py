"""Geometry of the ``geometry3d`` tool: projection, solids and hidden lines.

Every solid is a convex body described by a convex function ``f`` that is
negative inside it, zero on its surface and positive outside. A point of the
figure is hidden when the ray from it towards the viewer enters some solid,
that is when ``f`` becomes negative somewhere along the ray. Polyhedra are
tested exactly with their face planes; round solids by a minimisation of the
convex function along the ray. Lines and curves are sampled, classified and
cut where their visibility changes.
"""

import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np

from . import schema as s

EPS = 1e-9


class Geometry3DError(ValueError):
    """A construction that cannot be carried out (degenerate data)."""


def vec(p) -> np.ndarray:
    return np.asarray(p, dtype=float)


def unit(v: np.ndarray) -> np.ndarray:
    n = float(np.linalg.norm(v))
    if n < EPS:
        raise Geometry3DError("a direction of length zero")
    return v / n


def perpendicular(a: np.ndarray) -> np.ndarray:
    """A unit vector perpendicular to a, close to the x axis (or the y axis when a is along x)."""
    for guess in ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0)):
        g = vec(guess)
        w = g - np.dot(g, a) * a
        if np.linalg.norm(w) > 1e-6:
            return unit(w)
    raise Geometry3DError("no perpendicular direction")


# ======================================================================= projection
class Projector:
    """A parallel projection of space onto the page, with the direction towards the viewer."""

    def __init__(self, view: s.View):
        if view.projection == "cavalier":
            a = math.radians(view.angle)
            k = view.ratio
            self.m = np.array([[1.0, k * math.cos(a), 0.0], [0.0, k * math.sin(a), 1.0]])
            self.d = unit(vec((k * math.cos(a), -1.0, k * math.sin(a))))
        else:
            if view.projection == "isometric":
                phi, theta = math.radians(45.0), math.atan(1 / math.sqrt(2))
            else:
                phi, theta = math.radians(view.azimuth), math.radians(view.elevation)
            v = vec((math.cos(theta) * math.cos(phi), math.cos(theta) * math.sin(phi), math.sin(theta)))
            e1 = vec((-math.sin(phi), math.cos(phi), 0.0))
            e2 = np.cross(v, e1)
            self.m = np.vstack([e1, e2])
            self.d = v

    def __call__(self, p) -> Tuple[float, float]:
        q = self.m @ vec(p)
        return float(q[0]), float(q[1])


# ======================================================================= solids
@dataclass
class Curve:
    points: List[np.ndarray]
    closed: bool = False
    kind: str = "edge"          # edge, rim, silhouette, outline


class Solid:
    name: str
    kind: str
    style: s.SolidStyle

    def occludes(self, x: np.ndarray, d: np.ndarray, eps: float, tol: float, reach: float) -> bool:
        raise NotImplementedError

    def curves(self, proj: Projector) -> List[Curve]:
        raise NotImplementedError

    def outline_points(self, proj: Projector) -> List[np.ndarray]:
        raise NotImplementedError

    def facts(self) -> Dict:
        raise NotImplementedError


def polygon_area(points: Sequence[np.ndarray]) -> float:
    total = np.zeros(3)
    for a, b in zip(points, list(points[1:]) + [points[0]]):
        total += np.cross(a, b)
    return float(np.linalg.norm(total)) / 2


def polygon_normal(points: Sequence[np.ndarray]) -> np.ndarray:
    total = np.zeros(3)
    for a, b in zip(points, list(points[1:]) + [points[0]]):
        total += np.cross(a, b)
    return unit(total)


class Polyhedron(Solid):
    def __init__(self, name: str, kind: str, vertices: Dict[str, np.ndarray], faces: List[List[str]],
                 style: s.SolidStyle, extra: Optional[Dict] = None):
        self.name, self.kind, self.style = name, kind, style
        self.vertices = vertices
        center = sum(vertices.values()) / len(vertices)
        self.center = center
        self.faces: List[List[str]] = []
        self.planes: List[Tuple[np.ndarray, float]] = []
        for face in faces:
            pts = [vertices[v] for v in face]
            n = polygon_normal(pts)
            if np.dot(n, center - pts[0]) > 0:
                face = list(reversed(face))
                n = -n
            for p in pts:
                if abs(np.dot(n, p - pts[0])) > 1e-6 * (1 + np.linalg.norm(p)):
                    raise Geometry3DError(f"the face {''.join(face)} of '{name}' is not flat")
            self.faces.append(face)
            self.planes.append((n, float(np.dot(n, pts[0]))))
        for v, p in vertices.items():
            if any(np.dot(n, p) - c > 1e-6 * (1 + np.linalg.norm(p)) for n, c in self.planes):
                raise Geometry3DError(f"'{name}' is not convex at {v}: the engine draws convex solids")
        self.extra = extra or {}

    def edges(self) -> List[Tuple[str, str]]:
        seen, out = set(), []
        for face in self.faces:
            for a, b in zip(face, face[1:] + face[:1]):
                key = frozenset((a, b))
                if key not in seen:
                    seen.add(key)
                    out.append((a, b))
        return out

    def occludes(self, x, d, eps, tol, reach) -> bool:
        lo, hi = eps, reach
        for n, c in self.planes:
            nd = float(np.dot(n, d))
            gap = c - tol - float(np.dot(n, x))
            if abs(nd) < 1e-12:
                if gap < 0:
                    return False
                continue
            t = gap / nd
            if nd > 0:
                hi = min(hi, t)
            else:
                lo = max(lo, t)
            if lo >= hi:
                return False
        return lo < hi

    def curves(self, proj):
        return [Curve([self.vertices[a], self.vertices[b]]) for a, b in self.edges()]

    def outline_points(self, proj):
        return list(self.vertices.values())

    def volume(self) -> float:
        v = 0.0
        c = self.center
        for face in self.faces:
            pts = [self.vertices[k] for k in face]
            for i in range(1, len(pts) - 1):
                v += abs(np.dot(pts[0] - c, np.cross(pts[i] - c, pts[i + 1] - c))) / 6
        return v

    def area(self) -> float:
        return sum(polygon_area([self.vertices[k] for k in face]) for face in self.faces)

    def facts(self):
        edges = {f"{a}{b}": float(np.linalg.norm(self.vertices[a] - self.vertices[b])) for a, b in self.edges()}
        out = {"kind": self.kind, "vertices": len(self.vertices), "edges": len(edges), "faces": len(self.faces),
               "volume": self.volume(), "surface_area": self.area(), "edge_lengths": edges}
        out.update(self.extra)
        return out

    def section(self, point: np.ndarray, normal: np.ndarray) -> List[np.ndarray]:
        """Polygon cut by the plane, its vertices in order (empty when the plane misses)."""
        pts: List[np.ndarray] = []
        scale = max(float(np.linalg.norm(p - self.center)) for p in self.vertices.values())
        tol = 1e-9 * (1 + scale)

        def add(p):
            if all(np.linalg.norm(p - q) > 1e-7 * (1 + scale) for q in pts):
                pts.append(p)

        for a, b in self.edges():
            pa, pb = self.vertices[a], self.vertices[b]
            da, db = float(np.dot(normal, pa - point)), float(np.dot(normal, pb - point))
            if abs(da) <= tol:
                add(pa)
            if abs(db) <= tol:
                add(pb)
            if (da < -tol and db > tol) or (da > tol and db < -tol):
                add(pa + (pb - pa) * (da / (da - db)))
        if len(pts) < 3:
            return []
        return order_in_plane(pts, normal)


def order_in_plane(pts: List[np.ndarray], normal: np.ndarray) -> List[np.ndarray]:
    c = sum(pts) / len(pts)
    e1 = unit(pts[0] - c) if np.linalg.norm(pts[0] - c) > EPS else perpendicular(normal)
    e2 = np.cross(normal, e1)
    return sorted(pts, key=lambda p: math.atan2(float(np.dot(p - c, e2)), float(np.dot(p - c, e1))))


def _golden_min(fun, lo: float, hi: float, iterations: int = 48) -> float:
    g = (math.sqrt(5) - 1) / 2
    a, b = lo, hi
    c, d = b - g * (b - a), a + g * (b - a)
    fc, fd = fun(c), fun(d)
    best = min(fun(lo), fc, fd)
    for _ in range(iterations):
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - g * (b - a)
            fc = fun(c)
        else:
            a, c, fc = c, d, fd
            d = a + g * (b - a)
            fd = fun(d)
        best = min(best, fc, fd)
    return best


class RoundSolid(Solid):
    samples = 144

    def occludes(self, x, d, eps, tol, reach) -> bool:
        if self.f(x + eps * d) < -tol:
            return True
        return _golden_min(lambda t: self.f(x + t * d), eps, reach) < -tol

    def f(self, x: np.ndarray) -> float:
        raise NotImplementedError


class Revolution(RoundSolid):
    """Cylinder, cone or frustum of a cone, around the axis from c (radius r) to c + h a (radius rt)."""

    def __init__(self, name: str, kind: str, c, a, h: float, r: float, rt: float, style: s.SolidStyle):
        self.name, self.kind, self.style = name, kind, style
        self.c, self.a, self.h, self.r, self.rt = vec(c), unit(vec(a)), h, r, rt
        self.e1 = perpendicular(self.a)
        self.e2 = np.cross(self.a, self.e1)

    def radius_at(self, z: float) -> float:
        return self.r + (self.rt - self.r) * z / self.h

    def f(self, x):
        w = x - self.c
        z = float(np.dot(w, self.a))
        radial = float(np.linalg.norm(w - z * self.a))
        k = (self.r - self.rt) / self.h
        side = (radial - self.radius_at(z)) / math.sqrt(1 + k * k)
        return max(side, -z, z - self.h)

    def circle(self, z: float, radius: float, n: Optional[int] = None) -> List[np.ndarray]:
        n = n or self.samples
        center = self.c + z * self.a
        return [center + radius * (math.cos(2 * math.pi * i / n) * self.e1 + math.sin(2 * math.pi * i / n) * self.e2)
                for i in range(n)]

    def silhouette_dirs(self, d: np.ndarray) -> List[np.ndarray]:
        """Unit radial directions u of the generators on the outline: (u + k a) . d = 0."""
        k = (self.r - self.rt) / self.h
        d1, d2 = float(np.dot(self.e1, d)), float(np.dot(self.e2, d))
        rhs = -k * float(np.dot(self.a, d))
        rho = math.hypot(d1, d2)
        if rho < 1e-9 or abs(rhs) > rho:
            return []
        base = math.atan2(d2, d1)
        delta = math.acos(max(-1.0, min(1.0, rhs / rho)))
        return [math.cos(base + sgn * delta) * self.e1 + math.sin(base + sgn * delta) * self.e2 for sgn in (1, -1)]

    def curves(self, proj):
        out = [Curve(self.circle(0.0, self.r), True, "rim")]
        if self.rt > 0:
            out.append(Curve(self.circle(self.h, self.rt), True, "rim"))
        top = self.c + self.h * self.a
        for u in self.silhouette_dirs(proj.d):
            out.append(Curve([self.c + self.r * u, top + self.rt * u], False, "silhouette"))
        return out

    def outline_points(self, proj):
        pts = self.circle(0.0, self.r, 72)
        pts += self.circle(self.h, self.rt, 72) if self.rt > 0 else [self.c + self.h * self.a]
        return pts

    def volume(self) -> float:
        return math.pi * self.h * (self.r ** 2 + self.r * self.rt + self.rt ** 2) / 3

    def facts(self):
        slant = math.hypot(self.h, self.r - self.rt)
        out = {"kind": self.kind, "radius": self.r, "height": self.h}
        if self.kind == "cylinder":
            lateral = 2 * math.pi * self.r * self.h
            out.update(volume=math.pi * self.r ** 2 * self.h, lateral_area=lateral,
                       surface_area=lateral + 2 * math.pi * self.r ** 2)
        else:
            lateral = math.pi * (self.r + self.rt) * slant
            bases = math.pi * (self.r ** 2 + self.rt ** 2)
            out.update(volume=self.volume(), slant_height=slant, lateral_area=lateral, surface_area=lateral + bases)
            if self.rt > 0:
                out["top_radius"] = self.rt
            else:
                out["half_apex_angle_deg"] = math.degrees(math.atan2(self.r, self.h))
        return out


class Sphere(RoundSolid):
    def __init__(self, name: str, c, r: float, equator: bool, style: s.SolidStyle):
        self.name, self.kind, self.style = name, "sphere", style
        self.c, self.r, self.equator = vec(c), r, equator

    def f(self, x):
        return float(np.linalg.norm(x - self.c)) - self.r

    def great_circle(self, normal: np.ndarray, n: Optional[int] = None) -> List[np.ndarray]:
        n = n or self.samples
        e1 = perpendicular(normal)
        e2 = np.cross(normal, e1)
        return [self.c + self.r * (math.cos(2 * math.pi * i / n) * e1 + math.sin(2 * math.pi * i / n) * e2)
                for i in range(n)]

    def curves(self, proj):
        out = [Curve(self.great_circle(proj.d), True, "outline")]
        if self.equator:
            out.append(Curve(self.great_circle(vec((0.0, 0.0, 1.0))), True, "rim"))
        return out

    def outline_points(self, proj):
        return self.great_circle(proj.d, 96)

    def facts(self):
        return {"kind": "sphere", "radius": self.r, "volume": 4 / 3 * math.pi * self.r ** 3,
                "surface_area": 4 * math.pi * self.r ** 2}

    def section(self, point: np.ndarray, normal: np.ndarray):
        dist = float(np.dot(normal, point - self.c))
        if abs(dist) >= self.r:
            return None
        rho = math.sqrt(self.r ** 2 - dist ** 2)
        center = self.c + dist * normal
        e1 = perpendicular(normal)
        e2 = np.cross(normal, e1)
        pts = [center + rho * (math.cos(2 * math.pi * i / 144) * e1 + math.sin(2 * math.pi * i / 144) * e2)
               for i in range(144)]
        return center, rho, pts


# ======================================================================= visibility
class Visibility:
    def __init__(self, solids: List[Solid], proj: Projector, size: float):
        self.solids = solids
        self.proj = proj
        self.size = max(size, 1e-6)
        self.eps = 1e-6 * self.size
        self.tol = 1e-7 * self.size
        self.reach = 4 * self.size
        self.boxes = []
        for sol in solids:
            pts = np.array([proj(p) for p in sol.outline_points(proj)])
            self.boxes.append((pts.min(axis=0) - 1e-6 * self.size, pts.max(axis=0) + 1e-6 * self.size))

    def hidden(self, x: np.ndarray) -> bool:
        q = np.array(self.proj(x))
        for sol, (lo, hi) in zip(self.solids, self.boxes):
            if np.any(q < lo) or np.any(q > hi):
                continue
            if sol.occludes(x, self.proj.d, self.eps, self.tol, self.reach):
                return True
        return False

    def split(self, points: List[np.ndarray], closed: bool = False, samples: int = 48) -> List[Tuple[bool, List]]:
        """Cut a polyline (a segment when it has two points) into runs (visible, points)."""
        pts = list(points) + ([points[0]] if closed else [])
        dense: List[np.ndarray] = []
        if len(pts) == 2:
            dense = [pts[0] + (pts[1] - pts[0]) * i / samples for i in range(samples + 1)]
        else:
            dense = pts
        flags = [not self.hidden(p) for p in dense]
        runs: List[Tuple[bool, List]] = []
        current = [dense[0]]
        for i in range(1, len(dense)):
            if flags[i] == flags[i - 1]:
                current.append(dense[i])
                continue
            a, b, fa = dense[i - 1], dense[i], flags[i - 1]
            for _ in range(30):
                m = (a + b) / 2
                if (not self.hidden(m)) == fa:
                    a = m
                else:
                    b = m
            cut = (a + b) / 2
            current.append(cut)
            runs.append((flags[i - 1], current))
            current = [cut, dense[i]]
        runs.append((flags[-1], current))
        merged: List[Tuple[bool, List]] = []
        for vis, run in runs:
            if merged and merged[-1][0] == vis:
                merged[-1] = (vis, merged[-1][1] + run[1:])
            else:
                merged.append((vis, run))
        # tiny runs (numerical noise at the ends) join their neighbours
        cleaned: List[Tuple[bool, List]] = []
        for vis, run in merged:
            length = sum(float(np.linalg.norm(b - a)) for a, b in zip(run, run[1:]))
            if cleaned and length < 1e-4 * self.size:
                prev_vis, prev = cleaned[-1]
                cleaned[-1] = (prev_vis, prev + run[1:])
            else:
                cleaned.append((vis, run))
        if len(cleaned) > 1:
            first_len = sum(float(np.linalg.norm(b - a)) for a, b in zip(cleaned[0][1], cleaned[0][1][1:]))
            if first_len < 1e-4 * self.size:
                vis, run = cleaned.pop(0)
                cleaned[0] = (cleaned[0][0], run + cleaned[0][1][1:])
        if closed and len(cleaned) > 1 and cleaned[0][0] == cleaned[-1][0]:
            vis, last = cleaned.pop()
            cleaned[0] = (vis, last + cleaned[0][1][1:])
        if len(pts) == 2:
            cleaned = [(vis, [run[0], run[-1]]) for vis, run in cleaned]
        return cleaned


# ======================================================================= measures
def distance_point_line(p, a, b) -> float:
    u = unit(b - a)
    return float(np.linalg.norm(np.cross(p - a, u)))


def plane_normal(a, b, c) -> np.ndarray:
    n = np.cross(b - a, c - a)
    if np.linalg.norm(n) < EPS:
        raise Geometry3DError("three aligned points do not define a plane")
    return unit(n)


def angle_between(u, v) -> float:
    cos = float(np.dot(unit(u), unit(v)))
    return math.degrees(math.acos(max(-1.0, min(1.0, cos))))


def line_angle(u, v) -> float:
    a = angle_between(u, v)
    return min(a, 180 - a)


def convex_hull_2d(points: List[Tuple[float, float]]) -> List[Tuple[float, float]]:
    pts = sorted(set((round(x, 9), round(y, 9)) for x, y in points))
    if len(pts) < 3:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]
