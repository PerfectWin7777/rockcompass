"""Run the steps of a ``geometry3d`` specification: compute every point, solid, section and measure."""

import math
import string
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from ...style import symbol_name
from .._order import ordered
from . import engine as g
from . import schema as s


class _Skip(Exception):
    """A step that refers to a point whose own step failed: already reported."""


@dataclass
class Draw:
    """Something to draw, in the order of the steps."""

    kind: str                     # curve, fill, vector, plane, dot, text, axes
    points: List[np.ndarray] = field(default_factory=list)
    closed: bool = False
    color: str = "black"
    thickness: str = "semithick"
    line: str = "solid"
    visibility: str = "auto"
    fill: Optional[str] = None
    opacity: float = 0.2
    hatch: Optional[str] = None
    label: Optional[str] = None
    position: str = "auto"
    extra: Dict[str, Any] = field(default_factory=dict)
    names: List[str] = field(default_factory=list)      # what a style calls it


def _names(st: Any) -> List[str]:
    """What a style calls the drawings of a step: its kind, its ``id`` or its points, the symbol of its label."""
    names = ["notes" if st.type == "text" else st.type + "s" if st.type in ("segment", "line", "vector", "plane", "face")
             else st.type]
    points = getattr(st, "points", None) or getattr(st, "plane", None)
    own = getattr(st, "id", None) or ("".join(map(str, points)) if points and st.type != "text" else "")
    if own:
        names.append(str(own))
    label = getattr(st, "label", None)
    if label and len(label) < 25:
        names.append(symbol_name(label if "$" in label else f"${label}$"))
    return list(dict.fromkeys(names))


@dataclass
class Scene:
    points: Dict[str, np.ndarray] = field(default_factory=dict)
    labels: Dict[str, Tuple[str, str]] = field(default_factory=dict)       # id -> (text, position)
    dots: List[str] = field(default_factory=list)
    solids: Dict[str, g.Solid] = field(default_factory=dict)
    draws: List[Draw] = field(default_factory=list)
    facts: Dict[str, Any] = field(default_factory=dict)


def default_names(n: int, taken: Dict[str, Any]) -> List[str]:
    out = []
    for letter in string.ascii_uppercase:
        if letter not in taken and letter not in out:
            out.append(letter)
        if len(out) == n:
            return out
    k = 1
    while len(out) < n:
        name = f"P_{k}"
        if name not in taken:
            out.append(name)
        k += 1
    return out


class Builder:
    def __init__(self, config: s.Config):
        self.config = config
        self.scene = Scene()
        self.failed: set = set()
        self.errors: List[str] = []
        self.measures: Dict[str, Any] = {}
        self.sections: Dict[str, Any] = {}

    # -- points --------------------------------------------------------------
    def pt(self, name: str) -> np.ndarray:
        if name in self.failed:
            raise _Skip()
        if name not in self.scene.points:
            if name in self.scene.solids:
                raise g.Geometry3DError(f"'{name}' is a solid, but a point is needed here")
            raise g.Geometry3DError(f"'{name}' is not defined: give it a 'point' step, or name it in a solid or a "
                                    "'regular_polygon'")
        return self.scene.points[name]

    def add_point(self, name: str, p, label: Optional[str] = None, position: str = "auto", dot: bool = False,
                  show_label: bool = True) -> None:
        if name in self.scene.points or name in self.scene.solids:
            raise g.Geometry3DError(f"'{name}' is already defined")
        self.scene.points[name] = g.vec(p)
        if show_label:
            self.scene.labels[name] = (label if label is not None else name, position)
        if dot:
            self.scene.dots.append(name)

    def solid_name(self, name: str) -> None:
        if name in self.scene.points or name in self.scene.solids:
            raise g.Geometry3DError(f"'{name}' is already defined")

    # -- steps ---------------------------------------------------------------
    def run(self, steps: List[Any]) -> None:
        for rank, st in ordered(steps):
            index = rank - 1
            before = len(self.scene.draws)
            try:
                getattr(self, "_" + st.type)(st)
                for draw in self.scene.draws[before:]:
                    draw.names = _names(st) + draw.names
            except _Skip:
                self._mark_failed(st)
            except (g.Geometry3DError, ZeroDivisionError, np.linalg.LinAlgError) as error:
                self._mark_failed(st)
                self.errors.append(f"steps.{index} ({st.type}): {error}")
        if self.errors:
            raise ValueError("; ".join(self.errors) if len(self.errors) == 1 else
                             f"{len(self.errors)} construction problems: " + "; ".join(self.errors))
        self.scene.facts = self._facts()

    def _mark_failed(self, st) -> None:
        for attr in ("id", "apex"):
            value = getattr(st, attr, None)
            if isinstance(value, str):
                self.failed.add(value)
        for attr in ("names", "top_names"):
            for name in getattr(st, attr, None) or []:
                self.failed.add(name)

    def _point(self, st: s.PointStep):
        self.add_point(st.id, st.at, st.label, st.label_position, st.dot)

    def _midpoint(self, st: s.MidpointStep):
        a, b = self.pt(st.of[0]), self.pt(st.of[1])
        self.add_point(st.id, (a + b) / 2, st.label, st.label_position, st.dot)

    def _point_on_segment(self, st: s.PointOnSegmentStep):
        a, b = self.pt(st.segment[0]), self.pt(st.segment[1])
        self.add_point(st.id, a + st.t * (b - a), st.label, st.label_position, st.dot)

    def _centroid(self, st: s.CentroidStep):
        pts = [self.pt(n) for n in st.of]
        self.add_point(st.id, sum(pts) / len(pts), st.label, st.label_position, st.dot)

    def _translate(self, st: s.TranslateStep):
        p = self.pt(st.point)
        v = g.vec(st.vector) if st.vector is not None else self.pt(st.by[1]) - self.pt(st.by[0])
        self.add_point(st.id, p + v, st.label, st.label_position, st.dot)

    def _projection(self, st: s.ProjectionStep):
        p = self.pt(st.point)
        pts = [self.pt(n) for n in st.onto]
        if len(pts) == 2:
            if np.linalg.norm(pts[1] - pts[0]) < g.EPS:
                raise g.Geometry3DError("the two points of the line are the same")
            u = g.unit(pts[1] - pts[0])
            h = pts[0] + np.dot(p - pts[0], u) * u
        else:
            n = g.plane_normal(*pts)
            h = p - np.dot(p - pts[0], n) * n
        self.add_point(st.id, h, st.label, st.label_position, st.dot)

    def _intersection(self, st: s.IntersectionStep):
        a, b = self.pt(st.line[0]), self.pt(st.line[1])
        others = [self.pt(n) for n in st.with_]
        u = b - a
        if len(others) == 3:
            n = g.plane_normal(*others)
            den = float(np.dot(n, u))
            if abs(den) < 1e-12 * (1 + np.linalg.norm(u)):
                raise g.Geometry3DError(f"the line ({st.line[0]}{st.line[1]}) is parallel to the plane "
                                        f"({''.join(st.with_)})")
            t = float(np.dot(n, others[0] - a)) / den
            p = a + t * u
        else:
            c, d = others
            v = d - c
            w = np.cross(u, v)
            if np.linalg.norm(w) < 1e-12:
                raise g.Geometry3DError(f"the lines ({st.line[0]}{st.line[1]}) and ({''.join(st.with_)}) are "
                                        "parallel")
            if abs(np.dot(c - a, w)) > 1e-7 * (1 + np.linalg.norm(c - a)) * np.linalg.norm(w):
                raise g.Geometry3DError(f"the lines ({st.line[0]}{st.line[1]}) and ({''.join(st.with_)}) do not "
                                        "meet: they are not in the same plane")
            t = float(np.dot(np.cross(c - a, v), w) / np.dot(w, w))
            p = a + t * u
        self.add_point(st.id, p, st.label, st.label_position, st.dot)

    # -- solids --------------------------------------------------------------
    def _box(self, sid: str, origin, size, names: Optional[List[str]], style, kind: str):
        self.solid_name(sid)
        names = names or default_names(8, self.scene.points)
        ox, oy, oz = origin
        dx, dy, dz = size
        if min(dx, dy, dz) <= 0:
            raise g.Geometry3DError("the three sizes must be positive")
        base = [(ox, oy, oz), (ox + dx, oy, oz), (ox + dx, oy + dy, oz), (ox, oy + dy, oz)]
        coords = base + [(x, y, z + dz) for x, y, z in base]
        for n, c in zip(names, coords):
            self.add_point(n, c)
        a, b, c, d, e, f, gg, h = names
        faces = [[a, b, c, d], [e, f, gg, h], [a, b, f, e], [b, c, gg, f], [c, d, h, gg], [d, a, e, h]]
        verts = {n: self.scene.points[n] for n in names}
        diag = math.sqrt(dx * dx + dy * dy + dz * dz)
        self.scene.solids[sid] = g.Polyhedron(sid, kind, verts, faces, style, {"space_diagonal": diag})

    def _cuboid(self, st: s.CuboidStep):
        self._box(st.id, st.origin, st.size, st.names, st.style, "cuboid")

    def _cube(self, st: s.CubeStep):
        self._box(st.id, st.origin, (st.side,) * 3, st.names, st.style, "cube")

    def _regular_polygon(self, st: s.RegularPolygonStep):
        self.solid_name(st.id)
        names = st.names or default_names(st.sides, self.scene.points)
        if len(names) != st.sides:
            raise g.Geometry3DError(f"'names' needs {st.sides} names, one per vertex")
        cx, cy, cz = st.center
        for k, n in enumerate(names):
            a = math.radians(st.rotation) + 2 * math.pi * k / st.sides
            self.add_point(n, (cx + st.radius * math.cos(a), cy + st.radius * math.sin(a), cz))
        if st.draw:
            self.scene.draws.append(Draw("curve", [self.scene.points[n] for n in names], closed=True,
                                         extra={"polyline": True}))

    def _check_base(self, base: List[str]) -> List[np.ndarray]:
        if len(set(base)) != len(base):
            raise g.Geometry3DError("the base repeats a point")
        pts = [self.pt(n) for n in base]
        n = g.polygon_normal(pts)
        for p in pts:
            if abs(np.dot(n, p - pts[0])) > 1e-6 * (1 + np.linalg.norm(p - pts[0])):
                raise g.Geometry3DError(f"the base {''.join(base)} is not flat")
        return pts

    def _prism(self, st: s.PrismStep):
        self.solid_name(st.id)
        pts = self._check_base(st.base)
        v = g.vec(st.vector)
        normal = g.polygon_normal(pts)
        if abs(np.dot(normal, v)) < 1e-9 * (1 + np.linalg.norm(v)):
            raise g.Geometry3DError("the vector is parallel to the base: the prism would be flat")
        top = st.top_names or [n + "'" for n in st.base]
        if len(top) != len(st.base):
            raise g.Geometry3DError(f"'top_names' needs {len(st.base)} names, one per base vertex")
        for n, p in zip(top, pts):
            self.add_point(n, p + v)
        k = len(st.base)
        faces = [list(st.base), list(top)] + [[st.base[i], st.base[(i + 1) % k], top[(i + 1) % k], top[i]]
                                              for i in range(k)]
        verts = {n: self.scene.points[n] for n in list(st.base) + list(top)}
        height = abs(float(np.dot(normal, v)))
        self.scene.solids[st.id] = g.Polyhedron(st.id, "prism", verts, faces, st.style,
                                                {"base_area": g.polygon_area(pts), "height": height})

    def _pyramid(self, st: s.PyramidStep):
        self.solid_name(st.id)
        pts = self._check_base(st.base)
        normal = g.polygon_normal(pts)
        if st.apex_at is not None or st.height is not None:
            if st.apex_at is not None:
                apex = g.vec(st.apex_at)
            else:
                center = sum(pts) / len(pts)
                apex = center + st.height * (normal if normal[2] >= 0 else -normal)
            self.add_point(st.apex, apex)
        apex = self.pt(st.apex)
        height = abs(float(np.dot(normal, apex - pts[0])))
        if height < 1e-9:
            raise g.Geometry3DError("the apex is in the plane of the base")
        k = len(st.base)
        faces = [list(st.base)] + [[st.base[i], st.base[(i + 1) % k], st.apex] for i in range(k)]
        verts = {n: self.scene.points[n] for n in list(st.base) + [st.apex]}
        kind = "tetrahedron" if k == 3 else "pyramid"
        self.scene.solids[st.id] = g.Polyhedron(st.id, kind, verts, faces, st.style,
                                                {"base_area": g.polygon_area(pts), "height": height})

    def _pyramid_frustum(self, st: s.FrustumStep):
        self.solid_name(st.id)
        pts = self._check_base(st.base)
        apex = g.vec(st.apex)
        normal = g.polygon_normal(pts)
        if abs(float(np.dot(normal, apex - pts[0]))) < 1e-9:
            raise g.Geometry3DError("the apex is in the plane of the base")
        top = st.top_names or [n + "'" for n in st.base]
        if len(top) != len(st.base):
            raise g.Geometry3DError(f"'top_names' needs {len(st.base)} names, one per base vertex")
        for n, p in zip(top, pts):
            self.add_point(n, p + st.cut * (apex - p))
        k = len(st.base)
        faces = [list(st.base), list(top)] + [[st.base[i], st.base[(i + 1) % k], top[(i + 1) % k], top[i]]
                                              for i in range(k)]
        verts = {n: self.scene.points[n] for n in list(st.base) + list(top)}
        height = abs(float(np.dot(normal, apex - pts[0]))) * st.cut
        self.scene.solids[st.id] = g.Polyhedron(st.id, "pyramid_frustum", verts, faces, st.style,
                                                {"height": height, "base_area": g.polygon_area(pts),
                                                 "top_area": g.polygon_area(pts) * (1 - st.cut) ** 2})

    def _revolution(self, st, kind: str, rt: float):
        self.solid_name(st.id)
        sol = g.Revolution(st.id, kind, st.base_center, st.axis, st.height, st.radius, rt, st.style)
        c_name, top_name, a_name = st.names
        top = sol.c + sol.h * sol.a
        self.add_point(c_name, sol.c, dot=st.show_axis, show_label=st.show_axis)
        self.add_point(top_name, top, dot=st.show_axis or kind == "cone", show_label=st.show_axis or kind == "cone")
        self.add_point(a_name, sol.c + sol.r * sol.e1, dot=st.show_radius, show_label=st.show_radius)
        self.scene.solids[st.id] = sol
        if st.show_axis:
            self.scene.draws.append(Draw("curve", [sol.c, top], color=st.style.color, thickness="thin", names=["axis"]))
        if st.show_radius:
            self.scene.draws.append(Draw("curve", [sol.c, sol.c + sol.r * sol.e1], color=st.style.color,
                                         thickness="thin", names=["radius"]))
            if kind == "cone" and rt == 0:
                self.scene.draws.append(Draw("right_angle", [sol.c, top, sol.c + sol.r * sol.e1],
                                             color=st.style.color, extra={"size": 0.12 * min(sol.r, sol.h)}))

    def _cylinder(self, st: s.CylinderStep):
        self._revolution(st, "cylinder", st.radius)

    def _cone(self, st: s.ConeStep):
        self._revolution(st, "cone" if st.top_radius == 0 else "cone_frustum", st.top_radius)

    def _sphere(self, st: s.SphereStep):
        self.solid_name(st.id)
        sol = g.Sphere(st.id, st.center, st.radius, st.equator, st.style)
        self.scene.solids[st.id] = sol
        c_name, a_name = st.names
        self.add_point(c_name, sol.c, dot=True)
        if st.show_radius:
            self.add_point(a_name, sol.c + sol.r * g.vec((1.0, 0.0, 0.0)), dot=True)
            self.scene.draws.append(Draw("curve", [sol.c, self.scene.points[a_name]], color=st.style.color,
                                         thickness="thin", names=["radius"]))

    # -- drawing ---------------------------------------------------------------
    def _segment(self, st: s.SegmentStep):
        pts = [self.pt(n) for n in st.points]
        ps = st.style
        self.scene.draws.append(Draw("curve", pts, closed=st.closed, color=ps.color, thickness=ps.thickness,
                                     line=ps.line, visibility=ps.visibility, label=st.label,
                                     extra={"polyline": True}))
        lengths = self.scene.facts.setdefault("segments", {})
        seq = list(st.points) + ([st.points[0]] if st.closed else [])
        for a, b in zip(seq, seq[1:]):
            lengths[a + b] = float(np.linalg.norm(self.pt(b) - self.pt(a)))

    def _line(self, st: s.LineStep):
        a, b = self.pt(st.through[0]), self.pt(st.through[1])
        if np.linalg.norm(b - a) < g.EPS:
            raise g.Geometry3DError("the two points of the line are the same")
        u = b - a
        ps = st.style
        self.scene.draws.append(Draw("curve", [a - st.extend * u, b + st.extend * u], color=ps.color,
                                     thickness=ps.thickness, line=ps.line, visibility=ps.visibility,
                                     label=st.label))

    def _vector(self, st: s.VectorStep):
        a = self.pt(st.start)
        b = self.pt(st.end) if st.end is not None else a + g.vec(st.components)
        if np.linalg.norm(b - a) < g.EPS:
            raise g.Geometry3DError("the vector is zero")
        self.scene.draws.append(Draw("vector", [a, b], color=st.color, label=st.label))
        if st.id:
            self.scene.facts.setdefault("vectors", {})[st.id] = {"components": (b - a).tolist(),
                                                                "norm": float(np.linalg.norm(b - a))}

    def _plane(self, st: s.PlaneStep):
        self.solid_name(st.id)
        a, b, c = (self.pt(n) for n in st.through)
        n = g.plane_normal(a, b, c)
        e1 = g.unit(b - a)
        e2 = np.cross(n, e1)
        coords = [(float(np.dot(p - a, e1)), float(np.dot(p - a, e2))) for p in (a, b, c)]
        us, vs = [x for x, _ in coords], [y for _, y in coords]
        size = max(max(us) - min(us), max(vs) - min(vs))
        m = st.margin * size
        u0, u1, v0, v1 = min(us) - m, max(us) + m, min(vs) - m, max(vs) + m
        corners = [a + u * e1 + v * e2 for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
        center = sum(corners) / 4
        self.scene.draws.append(Draw("plane", corners, fill=st.fill, opacity=st.opacity, label=st.label,
                                     extra={"normal": center + 0.35 * size * n if st.normal else None,
                                            "center": center, "normal_label": st.normal_label}))
        d = float(np.dot(n, a))
        self.scene.facts.setdefault("planes", {})[st.id] = {"normal": n.tolist(), "equation": _plane_equation(n, d)}

    def _section(self, st: s.SectionStep):
        if st.solid in self.failed:
            raise _Skip()
        sol = self.scene.solids.get(st.solid)
        if sol is None:
            raise g.Geometry3DError(f"'{st.solid}' is not a solid defined by an earlier step")
        a, b, c = (self.pt(n) for n in st.plane)
        n = g.plane_normal(a, b, c)
        self.solid_name(st.id)
        if isinstance(sol, g.Polyhedron):
            poly = sol.section(a, n)
            if not poly:
                raise g.Geometry3DError(f"the plane ({''.join(st.plane)}) does not cut '{st.solid}'")
            known = [next((k for k, q in self.scene.points.items() if np.linalg.norm(q - p) < 1e-7), None)
                     for p in poly]
            fresh = [i for i, k in enumerate(known) if k is None]
            if st.names is not None and len(st.names) != len(fresh):
                raise g.Geometry3DError(f"the section has {len(fresh)} new vertices, and 'names' gives "
                                        f"{len(st.names)}")
            for i, name in zip(fresh, st.names or []):
                self.add_point(name, poly[i], dot=True)
                known[i] = name
            fact_names = known
            self.scene.draws.append(Draw("fill", poly, fill=st.fill, opacity=st.opacity, hatch=st.hatch))
            self.scene.draws.append(Draw("curve", poly, closed=True, color=st.color, thickness="thick",
                                         extra={"polyline": True}))
            self.sections[st.id] = _polygon_facts(poly, fact_names)
        elif isinstance(sol, g.Sphere):
            cut = sol.section(a, n)
            if cut is None:
                raise g.Geometry3DError(f"the plane ({''.join(st.plane)}) does not cut the sphere '{st.solid}'")
            center, rho, pts = cut
            self.scene.draws.append(Draw("fill", pts, fill=st.fill, opacity=st.opacity, hatch=st.hatch))
            self.scene.draws.append(Draw("curve", pts, closed=True, color=st.color, thickness="thick"))
            self.sections[st.id] = {"shape": "circle", "center": center.tolist(), "radius": rho,
                                    "area": math.pi * rho ** 2,
                                    "distance_to_center": float(np.linalg.norm(center - sol.c))}
        else:
            if abs(abs(float(np.dot(n, sol.a))) - 1) > 1e-9:
                raise g.Geometry3DError("a cylinder or a cone is cut here only by a plane perpendicular to its axis")
            z = float(np.dot(a - sol.c, sol.a))
            if not 0 < z < sol.h:
                raise g.Geometry3DError(f"the plane ({''.join(st.plane)}) does not cut '{st.solid}'")
            rho = sol.radius_at(z)
            pts = sol.circle(z, rho)
            self.scene.draws.append(Draw("fill", pts, fill=st.fill, opacity=st.opacity, hatch=st.hatch))
            self.scene.draws.append(Draw("curve", pts, closed=True, color=st.color, thickness="thick"))
            self.sections[st.id] = {"shape": "circle", "center": (sol.c + z * sol.a).tolist(), "radius": rho,
                                    "area": math.pi * rho ** 2, "height_from_base": z}
            if sol.kind == "cone":
                self.sections[st.id]["reduction_ratio"] = rho / sol.r

    def _face(self, st: s.FaceStep):
        pts = [self.pt(n) for n in st.points]
        self.scene.draws.append(Draw("fill", pts, fill=st.fill, opacity=st.opacity, hatch=st.hatch))
        if st.outline:
            self.scene.draws.append(Draw("curve", pts, closed=True, extra={"polyline": True}))

    def _right_angle(self, st: s.RightAngleStep):
        o, a, b = self.pt(st.at), self.pt(st.between[0]), self.pt(st.between[1])
        self.scene.draws.append(Draw("right_angle", [o, a, b], extra={"size": st.size}))

    def _label(self, st: s.LabelStep):
        self.pt(st.point)
        text, pos = self.scene.labels.get(st.point, (st.point, "auto"))
        self.scene.labels[st.point] = (st.text if st.text is not None else text, st.position)

    def _text(self, st: s.TextStep):
        at = g.vec(st.at) if st.at is not None else self.pt(st.near)
        self.scene.draws.append(Draw("text", [at], label=st.text, position=st.position, color=st.color))

    def _measure(self, st: s.MeasureStep):
        if st.distance is not None:
            pts = [self.pt(n) for n in st.distance]
            if len(pts) == 2:
                value = float(np.linalg.norm(pts[1] - pts[0]))
            elif len(pts) == 3:
                value = g.distance_point_line(*pts)
            else:
                n = g.plane_normal(*pts[1:])
                value = abs(float(np.dot(pts[0] - pts[1], n)))
            self.measures[st.name] = value
        else:
            pts = [self.pt(n) for n in st.angle]
            if len(pts) == 3:
                value = g.angle_between(pts[0] - pts[1], pts[2] - pts[1])
            elif len(pts) == 4:
                value = g.line_angle(pts[1] - pts[0], pts[3] - pts[2])
            elif len(pts) == 5:
                n = g.plane_normal(*pts[2:])
                value = 90 - g.line_angle(pts[1] - pts[0], n)
            else:
                value = g.line_angle(g.plane_normal(*pts[:3]), g.plane_normal(*pts[3:]))
            self.measures[st.name] = value

    # -- facts -------------------------------------------------------------------
    def _facts(self) -> Dict[str, Any]:
        f: Dict[str, Any] = {"unit": self.config.unit}
        f["points"] = {k: [_r(x) for x in p] for k, p in self.scene.points.items()}
        solids = {k: sol.facts() for k, sol in self.scene.solids.items()}
        if solids:
            f["solids"] = _round_tree(solids)
        if self.sections:
            f["sections"] = _round_tree(self.sections)
        for key in ("segments", "vectors", "planes"):
            if key in self.scene.facts:
                f[key] = _round_tree(self.scene.facts[key])
        if self.measures:
            f["measures"] = {k: _with_exact(v) for k, v in self.measures.items()}
        return f


# ---------------------------------------------------------------------------- helpers
def _r(x: float, digits: int = 6) -> float:
    v = round(float(x), digits)
    return 0.0 if v == 0 else v


def _round_tree(obj):
    if isinstance(obj, dict):
        return {k: _round_tree(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_round_tree(v) for v in obj]
    if isinstance(obj, (float, np.floating)):
        return _r(obj)
    return obj


def exact_form(x: float) -> Optional[str]:
    """A closed form such as '3*sqrt(3)' or 'pi/3' when x is one, else None."""
    import sympy

    if abs(x) < 1e-12:
        return "0"
    for factor, suffix in ((1.0, ""), (math.pi, "pi")):
        y = x / factor
        sq = sympy.nsimplify(y * y, rational=True, tolerance=1e-10)
        if sq.is_Rational and sq.q <= 400 and sq.p <= 10 ** 6:
            expr = sympy.sqrt(sq) * (sympy.pi if suffix else 1)
            if abs(float(expr) - abs(x)) < 1e-8 * (1 + abs(x)):
                out = sympy.sstr(expr if x > 0 else -expr)
                return out.replace("**", "^")
    return None


def _with_exact(v: float) -> Dict[str, Any]:
    out = {"value": _r(v)}
    exact = exact_form(v)
    if exact is not None and exact != str(_r(v)).rstrip("0").rstrip("."):
        out["exact"] = exact
    return out


def _plane_equation(n: np.ndarray, d: float) -> str:
    scale = max(abs(x) for x in n)
    coeffs = [float(x) / scale for x in n]
    d = d / scale
    # integers when possible
    for m in range(1, 13):
        if all(abs(c * m - round(c * m)) < 1e-9 for c in coeffs + [d]):
            coeffs = [round(c * m) for c in coeffs]
            d = round(d * m)
            break
    terms = []
    for c, var in zip(coeffs, "xyz"):
        if abs(c) < 1e-12:
            continue
        c_text = "" if abs(c) == 1 else (f"{abs(c):g}")
        sign = "-" if c < 0 else "+"
        terms.append((sign, f"{c_text}{var}"))
    text = ("-" if terms[0][0] == "-" else "") + terms[0][1]
    for sign, t in terms[1:]:
        text += f" {sign} {t}"
    rhs = -d
    text += f" {'-' if rhs < 0 else '+'} {abs(rhs):g} = 0" if abs(rhs) > 1e-12 else " = 0"
    return text


_SHAPES = {3: "triangle", 4: "quadrilateral", 5: "pentagon", 6: "hexagon", 7: "heptagon", 8: "octagon"}


def _polygon_facts(poly: List[np.ndarray], names: List[Optional[str]]) -> Dict[str, Any]:
    k = len(poly)
    sides = [float(np.linalg.norm(poly[(i + 1) % k] - poly[i])) for i in range(k)]
    out: Dict[str, Any] = {"vertices": [n if n else [_r(x) for x in p] for n, p in zip(names, poly)],
                           "coordinates": [[_r(x) for x in p] for p in poly],
                           "sides": k, "shape": _SHAPES.get(k, f"{k}-gon"), "side_lengths": sides,
                           "perimeter": sum(sides), "area": g.polygon_area(poly)}
    tol = 1e-7 * (1 + max(sides))
    if k == 3:
        a, b, c = sorted(sides)
        if abs(a - c) < tol:
            out["shape"] = "equilateral triangle"
        elif abs(a * a + b * b - c * c) < 1e-7 * c * c:
            out["shape"] = "right triangle" if abs(a - b) > tol else "right isosceles triangle"
        elif abs(a - b) < tol or abs(b - c) < tol:
            out["shape"] = "isosceles triangle"
    if k == 4:
        p0, p1, p2, p3 = poly
        parallel = lambda u, v: np.linalg.norm(np.cross(u, v)) < 1e-7 * np.linalg.norm(u) * np.linalg.norm(v)
        pairs = int(parallel(p1 - p0, p2 - p3)) + int(parallel(p2 - p1, p3 - p0))
        right = abs(float(np.dot(p1 - p0, p3 - p0))) < 1e-7 * sides[0] * sides[3]
        equal = max(sides) - min(sides) < tol
        if pairs == 2:
            out["shape"] = ("square" if equal else "rectangle") if right else ("rhombus" if equal else "parallelogram")
        elif pairs == 1:
            out["shape"] = "trapezoid"
    if k >= 5 and max(sides) - min(sides) < tol:
        diag = [float(np.linalg.norm(poly[(i + 2) % k] - poly[i])) for i in range(k)]
        if max(diag) - min(diag) < tol * 2:
            out["shape"] = "regular " + out["shape"]
    return out
