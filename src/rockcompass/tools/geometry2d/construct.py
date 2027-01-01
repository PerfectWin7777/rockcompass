"""Run the steps of a ``geometry2d`` specification: compute every object, check every reference."""

import math
from typing import List

import numpy as np

from .._order import ordered
from . import engine as g
from . import schema as s

# Steps that only draw: they reference objects and define none.
DRAW_STEPS = (
    s.DrawPointsStep, s.DrawSegmentsStep, s.DrawPolygonStep, s.DrawLinesStep, s.DrawRaysStep, s.DrawCirclesStep,
    s.DrawArcStep, s.DrawSectorStep, s.DrawVectorsStep, s.MarkAngleStep, s.MarkRightAngleStep, s.MarkEqualStep,
    s.LabelSegmentStep, s.TextStep,
)


class _Skip(Exception):
    """A step that refers to an object whose own step failed: already reported."""


class Builder:
    def __init__(self) -> None:
        self.scene = g.Scene()
        self.failed: set = set()
        self.errors: List[str] = []

    # -- lookups -------------------------------------------------------------
    def _get(self, name: str, kind: str):
        if name in self.failed:
            raise _Skip()
        found = self.scene.kind(name)
        if found is None:
            raise g.GeometryError(f"'{name}' is not defined by an earlier step")
        if found != kind:
            raise g.GeometryError(f"'{name}' is a {found}, but a {kind} is needed here")
        return getattr(self.scene, kind + "s")[name]

    def pt(self, name: str) -> np.ndarray:
        return self._get(name, "point")

    def ln(self, name: str) -> g.Line:
        return self._get(name, "line")

    def cr(self, name: str) -> g.Circle:
        return self._get(name, "circle")

    def curve(self, name: str):
        if name in self.failed:
            raise _Skip()
        kind = self.scene.kind(name)
        if kind not in ("line", "circle"):
            raise g.GeometryError(f"'{name}' must be a line or a circle" + ("" if kind else ", and it is not defined"))
        return self.ln(name) if kind == "line" else self.cr(name)

    def define(self, name: str, kind: str, value) -> None:
        if self.scene.kind(name) is not None:
            raise g.GeometryError(f"'{name}' is already defined")
        getattr(self.scene, kind + "s")[name] = value

    # -- steps ---------------------------------------------------------------
    def run(self, step) -> None:
        method = getattr(self, "_" + step.type)
        method(step)

    def _point(self, st):
        self.define(st.id, "point", g.point(st.at))

    def _polar_point(self, st):
        o = self.pt(st.origin)
        a = math.radians(st.angle)
        self.define(st.id, "point", o + st.distance * np.array([math.cos(a), math.sin(a)]))

    def _midpoint(self, st):
        a, b = self.pt(st.of[0]), self.pt(st.of[1])
        self.define(st.id, "point", (a + b) / 2)

    def _point_on_line(self, st):
        a, b = self.pt(st.through[0]), self.pt(st.through[1])
        self.define(st.id, "point", a + st.ratio * (b - a))

    def _point_on_circle(self, st):
        c = self.cr(st.circle)
        a = math.radians(st.angle)
        self.define(st.id, "point", c.c + c.r * np.array([math.cos(a), math.sin(a)]))

    def _projection(self, st):
        self.define(st.id, "point", g.project(self.pt(st.point), self.ln(st.line)))

    def _reflection(self, st):
        p = self.pt(st.point)
        if st.over_line is not None:
            self.define(st.id, "point", g.reflect_over_line(p, self.ln(st.over_line)))
        else:
            self.define(st.id, "point", 2 * self.pt(st.center) - p)

    def _rotation(self, st):
        p, c = self.pt(st.point), self.pt(st.center)
        self.define(st.id, "point", c + g.rotate(p - c, st.angle))

    def _translation(self, st):
        p, a, b = self.pt(st.point), self.pt(st.vector[0]), self.pt(st.vector[1])
        self.define(st.id, "point", p + (b - a))

    def _homothety(self, st):
        p, c = self.pt(st.point), self.pt(st.center)
        self.define(st.id, "point", c + st.ratio * (p - c))

    def _intersection(self, st):
        first, second = self.curve(st.of[0]), self.curve(st.of[1])
        if isinstance(first, g.Line) and isinstance(second, g.Line):
            found = g.intersect_lines(first, second)
        elif isinstance(first, g.Line):
            found = g.intersect_line_circle(first, second)
        elif isinstance(second, g.Line):
            found = g.intersect_line_circle(second, first)
        else:
            found = g.intersect_circles(first, second)
        if st.exclude is not None:
            known = self.pt(st.exclude)
            found = [p for p in found if g.distance(p, known) > 1e-6]
        if len(found) < len(st.ids):
            raise g.GeometryError(
                f"{st.of[0]} and {st.of[1]} meet in {len(found)} point(s)"
                + (f" besides {st.exclude}" if st.exclude else "")
                + f", but {len(st.ids)} id(s) were given"
            )
        for name, p in zip(st.ids, found):
            self.define(name, "point", p)

    def _triangle_center(self, st):
        a, b, c = (self.pt(n) for n in st.triangle)
        self.define(st.id, "point", g.triangle_center(st.kind, a, b, c))

    def _third_vertex(self, st):
        a, b = self.pt(st.base[0]), self.pt(st.base[1])
        base = g.distance(a, b)
        if base < g.EPS:
            raise g.GeometryError("the two base points are the same")
        u = (b - a) / base
        sign = 1 if st.side == "left" else -1
        if st.kind == "equilateral":
            alpha, length = 60.0, base
        elif st.kind == "isosceles_right":
            alpha, length = 45.0, base / math.sqrt(2)
        elif st.kind == "angles":
            alpha = st.angles[0]
            length = base * math.sin(math.radians(st.angles[1])) / math.sin(math.radians(180 - sum(st.angles)))
        else:
            ac, bc = st.sides
            if ac + bc <= base + 1e-9 or abs(ac - bc) >= base - 1e-9:
                raise g.GeometryError(
                    f"no triangle has sides {g.fmt(base, 3)}, {g.fmt(ac, 3)} and {g.fmt(bc, 3)} (triangle inequality)"
                )
            alpha = math.degrees(math.acos((ac ** 2 + base ** 2 - bc ** 2) / (2 * ac * base)))
            length = ac
        self.define(st.id, "point", a + length * g.rotate(u, sign * alpha))

    def _square(self, st):
        a, b = self.pt(st.base[0]), self.pt(st.base[1])
        if g.distance(a, b) < g.EPS:
            raise g.GeometryError("the two base points are the same")
        turn = 90 if st.side == "left" else -90
        side = g.rotate(b - a, turn)
        self.define(st.ids[0], "point", b + side)
        self.define(st.ids[1], "point", a + side)

    def _rectangle(self, st):
        a, b = self.pt(st.base[0]), self.pt(st.base[1])
        length = g.distance(a, b)
        if length < g.EPS:
            raise g.GeometryError("the two base points are the same")
        turn = 90 if st.side == "left" else -90
        side = g.rotate((b - a) / length, turn) * st.width
        self.define(st.ids[0], "point", b + side)
        self.define(st.ids[1], "point", a + side)

    def _parallelogram(self, st):
        a, b, c = (self.pt(n) for n in st.vertices)
        self.define(st.id, "point", a + c - b)

    def _regular_polygon(self, st):
        c = self.pt(st.center)
        n = len(st.ids)
        for k, name in enumerate(st.ids):
            angle = math.radians(st.start_angle + 360 * k / n)
            self.define(name, "point", c + st.radius * np.array([math.cos(angle), math.sin(angle)]))

    def _line(self, st):
        self.define(st.id, "line", g.Line.through(self.pt(st.through[0]), self.pt(st.through[1])))

    def _parallel(self, st):
        self.define(st.id, "line", g.Line(self.pt(st.through).copy(), self.ln(st.to).d.copy()))

    def _perpendicular(self, st):
        self.define(st.id, "line", g.Line(self.pt(st.through).copy(), self.ln(st.to).normal()))

    def _perpendicular_bisector(self, st):
        a, b = self.pt(st.of[0]), self.pt(st.of[1])
        base = g.Line.through(a, b)
        self.define(st.id, "line", g.Line((a + b) / 2, base.normal()))

    def _angle_bisector(self, st):
        a, o, b = (self.pt(n) for n in st.angle)
        g.angle_at(a, o, b)
        u = (a - o) / g.distance(a, o)
        v = (b - o) / g.distance(b, o)
        d = u + v
        if np.hypot(*d) < 1e-9:
            d = np.array([-u[1], u[0]])
        self.define(st.id, "line", g.Line(o.copy(), d / np.hypot(*d)))

    def _tangent(self, st):
        c, p = self.cr(st.circle), self.pt(st.at)
        if abs(g.distance(c.c, p) - c.r) > 1e-6 * max(1.0, c.r):
            raise g.GeometryError(f"'{st.at}' is not on the circle '{st.circle}'")
        radius = g.Line.through(c.c, p)
        self.define(st.id, "line", g.Line(p.copy(), radius.normal()))

    def _tangents_from(self, st):
        c, p = self.cr(st.circle), self.pt(st.point)
        d = g.distance(c.c, p)
        if d <= c.r + 1e-9:
            raise g.GeometryError(f"'{st.point}' is not outside the circle '{st.circle}', so there are no two tangents")
        found = g.intersect_circles(c, g.Circle((c.c + p) / 2, d / 2))
        for name, q in zip(st.ids, found):
            self.define(name, "point", q)

    def _circle(self, st):
        c = self.pt(st.center)
        r = st.radius if st.radius is not None else g.distance(c, self.pt(st.through))
        if r < g.EPS:
            raise g.GeometryError("the circle has radius 0")
        self.define(st.id, "circle", g.Circle(c.copy(), float(r)))

    def _circle_diameter(self, st):
        a, b = self.pt(st.diameter[0]), self.pt(st.diameter[1])
        if g.distance(a, b) < g.EPS:
            raise g.GeometryError("the two ends of the diameter are the same point")
        self.define(st.id, "circle", g.Circle((a + b) / 2, g.distance(a, b) / 2))

    def _circumcircle(self, st):
        self.define(st.id, "circle", g.circumcircle(*(self.pt(n) for n in st.triangle)))

    def _incircle(self, st):
        self.define(st.id, "circle", g.incircle(*(self.pt(n) for n in st.triangle)))

    # -- drawing steps: check references only ------------------------------
    def check_draw(self, st) -> None:
        if isinstance(st, (s.DrawPointsStep,)):
            for n in st.points:
                self.pt(n)
            for n in list(st.names) + list(st.positions):
                if n not in st.points:
                    raise g.GeometryError(f"'{n}' has a name or position but is not in 'points'")
        elif isinstance(st, (s.DrawSegmentsStep, s.MarkEqualStep)):
            for a, b in st.segments:
                if g.distance(self.pt(a), self.pt(b)) < g.EPS:
                    raise g.GeometryError(f"the segment {a}{b} has length 0")
        elif isinstance(st, s.DrawVectorsStep):
            for a, b in st.vectors:
                self.pt(a), self.pt(b)
            if st.labels is not None and len(st.labels) != len(st.vectors):
                raise g.GeometryError(f"'labels' has {len(st.labels)} items for {len(st.vectors)} vectors")
        elif isinstance(st, s.DrawPolygonStep):
            for n in st.vertices:
                self.pt(n)
        elif isinstance(st, s.DrawLinesStep):
            for n in list(st.lines) + [k for k in st.labels if k not in st.lines]:
                self.ln(n)
        elif isinstance(st, s.DrawRaysStep):
            for a, b in st.rays:
                g.Line.through(self.pt(a), self.pt(b))
        elif isinstance(st, s.DrawCirclesStep):
            for n in st.circles:
                self.cr(n)
            for n in st.labels:
                if n not in st.circles:
                    raise g.GeometryError(f"'{n}' has a label but is not in 'circles'")
        elif isinstance(st, (s.DrawArcStep, s.DrawSectorStep)):
            o, a, b = self.pt(st.center), self.pt(st.start), self.pt(st.end)
            if g.distance(o, a) < g.EPS or g.distance(o, b) < g.EPS:
                raise g.GeometryError("the start and end points must differ from the centre")
        elif isinstance(st, s.MarkAngleStep):
            g.angle_at(*(self.pt(n) for n in st.angle))
        elif isinstance(st, s.MarkRightAngleStep):
            measure = g.angle_at(*(self.pt(n) for n in st.angle))
            if abs(measure - 90) > 0.05:
                name = "".join(st.angle)
                raise g.GeometryError(f"the angle {name} measures {g.fmt(measure, 2)} degrees, not 90: no right-angle mark")
        elif isinstance(st, s.LabelSegmentStep):
            a, b = self.pt(st.segment[0]), self.pt(st.segment[1])
            if g.distance(a, b) < g.EPS:
                raise g.GeometryError(f"the segment {st.segment[0]}{st.segment[1]} has length 0")
        elif isinstance(st, s.TextStep):
            if isinstance(st.at, str):
                self.pt(st.at)


def _defined_ids(st) -> List[str]:
    if hasattr(st, "ids"):
        return list(st.ids)
    return [st.id] if hasattr(st, "id") else []


def build(spec) -> g.Scene:
    builder = Builder()
    for rank, st in ordered(spec.steps):
        index = rank - 1
        try:
            if isinstance(st, DRAW_STEPS):
                builder.check_draw(st)
            else:
                builder.run(st)
        except _Skip:
            builder.failed.update(_defined_ids(st))
        except g.GeometryError as error:
            # an id that already exists keeps its first definition, so later steps can use it
            builder.failed.update(n for n in _defined_ids(st) if not builder.scene.kind(n))
            builder.errors.append(f"steps.{index} ({st.type}): {error}")
    if builder.errors:
        raise ValueError("; ".join(builder.errors) if len(builder.errors) == 1 else
                         f"{len(builder.errors)} construction problems: " + "; ".join(builder.errors))
    if not any(isinstance(st, DRAW_STEPS) for st in spec.steps):
        raise ValueError("nothing is drawn: add at least one drawing step (draw_points, draw_segments, ...)")
    return builder.scene
