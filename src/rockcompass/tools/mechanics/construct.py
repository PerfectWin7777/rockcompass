"""Run the steps of a ``mechanics`` specification: place every object, check every reference, compute the physics."""

import math
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from .._order import ordered
from . import schema as s
from .geometry import (MechanicsError, Vec, angle_of, arc_angles, box_exit, cross, direction, project_on_segment,
                       tangent, unit, v)

G_CONSTANT = 6.674e-11


# ------------------------------------------------------------------ objects
@dataclass
class Obj:
    id: str
    kind: str
    step: Any

    def anchor(self) -> Vec:
        raise MechanicsError(f"'{self.id}' ({self.kind}) has no single point to attach to")

    def attach(self, toward: Vec) -> Vec:
        """Where a rope, spring or rod coming from ``toward`` meets the object."""
        return self.anchor()

    def extent(self) -> List[Vec]:
        return []


@dataclass
class PointObj(Obj):
    p: Vec = None

    def anchor(self) -> Vec:
        return self.p

    def extent(self) -> List[Vec]:
        return [self.p]


@dataclass
class Ground(Obj):
    y: float = 0.0
    x_range: Optional[Tuple[float, float]] = None
    u: Vec = field(default_factory=lambda: v(1, 0))
    n: Vec = field(default_factory=lambda: v(0, 1))

    def attach(self, toward: Vec) -> Vec:
        return v(toward[0], self.y)


@dataclass
class Ceiling(Obj):
    p: Vec = None
    width: float = 2.0

    def anchor(self) -> Vec:
        return self.p

    def attach(self, toward: Vec) -> Vec:
        half = self.width / 2
        return v(min(max(toward[0], self.p[0] - half), self.p[0] + half), self.p[1])

    def extent(self) -> List[Vec]:
        return [self.p + v(-self.width / 2, 0.3), self.p + v(self.width / 2, 0)]


@dataclass
class Wall(Obj):
    x: float = 0.0
    y0: float = 0.0
    y1: float = 3.0
    side: str = "left"

    def attach(self, toward: Vec) -> Vec:
        return v(self.x, min(max(toward[1], self.y0), self.y1))

    def extent(self) -> List[Vec]:
        dx = -0.3 if self.side == "left" else 0.3
        return [v(self.x, self.y0), v(self.x + dx, self.y1)]


@dataclass
class Incline(Obj):
    foot: Vec = None
    top: Vec = None
    corner: Vec = None
    u: Vec = None   # up the slope
    n: Vec = None   # out of the slope, upwards
    angle: float = 0.0

    def anchor(self) -> Vec:
        return self.top

    def extent(self) -> List[Vec]:
        return [self.foot, self.top, self.corner]


@dataclass
class Profile(Obj):
    points: List[Vec] = field(default_factory=list)

    def attach(self, toward: Vec) -> Vec:
        return min((_nearest_on(a, b, toward)
                    for a, b in zip(self.points, self.points[1:])), key=lambda p: float(np.hypot(*(p - toward))))

    def at(self, x: float) -> Tuple[Vec, Vec]:
        """The highest point of the relief at an abscissa, and the direction of the line there."""
        found = []
        for a, b in zip(self.points, self.points[1:]):
            low, high = sorted((float(a[0]), float(b[0])))
            if high - low > 1e-9 and low - 1e-9 <= x <= high + 1e-9:
                found.append((a + (x - a[0]) / (b[0] - a[0]) * (b - a), unit(b - a) * (1 if b[0] > a[0] else -1)))
        if not found:
            raise MechanicsError(f"position {x:g} is not on the relief '{self.id}'")
        return max(found, key=lambda f: float(f[0][1]))

    def extent(self) -> List[Vec]:
        return self.points


@dataclass
class Track(Obj):
    c: Vec = None
    r: float = 1.0
    start: float = 0.0
    end: float = 90.0
    inside: bool = False                            # the material is on the side of the centre

    def anchor(self) -> Vec:
        return self.c

    def at(self, angle: float) -> Tuple[Vec, Vec, Vec]:
        """A point of the track, and the directions along it and out of its material."""
        low, high = sorted((self.start, self.end))
        turns = [angle + 360 * k for k in range(-3, 4) if low - 1e-6 <= angle + 360 * k <= high + 1e-6]
        if not turns:
            raise MechanicsError(f"position {angle:g} is not on the track '{self.id}', which goes from {self.start:g} "
                                 f"to {self.end:g} degrees")
        d = direction(angle)
        n = d if self.inside else -d
        return self.c + self.r * d, v(n[1], -n[0]), n

    def extent(self) -> List[Vec]:
        steps = max(8, int(abs(self.end - self.start) / 10))
        return [self.c + self.r * direction(self.start + (self.end - self.start) * i / steps) for i in range(steps + 1)]


def _nearest_on(a: Vec, b: Vec, p: Vec) -> Vec:
    t = float(np.clip((p - a) @ (b - a) / max(float((b - a) @ (b - a)), 1e-12), 0, 1))
    return a + t * (b - a)


@dataclass
class Block(Obj):
    center: Vec = None
    u: Vec = None
    n: Vec = None
    w: float = 1.0
    h: float = 1.0
    surface: Optional[str] = None
    incline: Optional[str] = None

    def anchor(self) -> Vec:
        return self.center

    def attach(self, toward: Vec) -> Vec:
        return box_exit(self.center, self.u, self.n, self.w / 2, self.h / 2, toward)

    def corners(self) -> List[Vec]:
        a, b = self.u * self.w / 2, self.n * self.h / 2
        c = self.center
        return [c - a - b, c + a - b, c + a + b, c - a + b]

    def extent(self) -> List[Vec]:
        return self.corners()


@dataclass
class Round(Obj):
    """A ball or a pulley."""

    c: Vec = None
    r: float = 0.25
    string: Optional[Tuple[Vec, Vec]] = None   # a ball hanging from a ceiling or a point
    mount: Optional[Tuple[Vec, Vec]] = None    # the strap of a pulley

    def anchor(self) -> Vec:
        return self.c

    def attach(self, toward: Vec) -> Vec:
        return self.c + self.r * unit(toward - self.c)

    def extent(self) -> List[Vec]:
        out = [self.c - v(self.r, self.r), self.c + v(self.r, self.r)]
        for pair in (self.string, self.mount):
            if pair:
                out += list(pair)
        return out


@dataclass
class Segment(Obj):
    """A rod, a spring or a beam."""

    a: Vec = None
    b: Vec = None

    def anchor(self) -> Vec:
        return (self.a + self.b) / 2

    def attach(self, toward: Vec) -> Vec:
        t, _ = project_on_segment(toward, self.a, self.b)
        return self.a + min(max(t, 0.0), 1.0) * (self.b - self.a)

    def extent(self) -> List[Vec]:
        return [self.a, self.b]


@dataclass
class Rope(Obj):
    pieces: List[Tuple] = field(default_factory=list)   # ("line", a, b) or ("arc", center, r, start, end)
    ends: Dict[str, Tuple[Vec, Vec]] = field(default_factory=dict)  # object id -> (attachment, direction along rope)
    length: float = 0.0

    def extent(self) -> List[Vec]:
        out = []
        for piece in self.pieces:
            if piece[0] == "line":
                out += [piece[1], piece[2]]
        return out


@dataclass
class VectorObj(Obj):
    tail: Vec = None
    d: Vec = None
    length: float = 1.0
    value: Optional[float] = None
    on: str = ""
    pushes: bool = False      # drawn with its tip on the application point (a load on a beam)

    point: Vec = None         # the point of application

    @property
    def tip(self) -> Vec:
        return self.tail + self.length * self.d

    def anchor(self) -> Vec:
        return self.tail

    def extent(self) -> List[Vec]:
        return [self.tail, self.tip]


@dataclass
class AxesObj(Obj):
    origin: Vec = None
    angle: float = 0.0
    turn: int = 1                                   #: -1 when y, still leaving the ground, is clockwise from x

    def anchor(self) -> Vec:
        return self.origin

    def directions(self) -> Tuple[Vec, Vec]:
        return direction(self.angle), direction(self.angle + 90 * self.turn)

    def extent(self) -> List[Vec]:
        L = self.step.length
        return [self.origin + L * d for d in self.directions()]


@dataclass
class Scene:
    objects: Dict[str, Obj] = field(default_factory=dict)
    items: List[Tuple[Any, Any]] = field(default_factory=list)   # (step, computed data) in drawing order
    facts: Dict[str, Any] = field(default_factory=dict)
    force_scale: float = 1.0


# ------------------------------------------------------------------ builder
class Builder:
    def __init__(self, spec: s.MechanicsSpec) -> None:
        self.spec = spec
        self.config = spec.config
        self.scene = Scene()
        self.failed: set = set()
        self.errors: List[str] = []
        self.scene.force_scale = self._force_scale()

    def _force_scale(self) -> float:
        if self.config.force_scale:
            return self.config.force_scale
        values = [st.value for st in self.spec.steps if isinstance(st, s.VectorStep) and st.value and not st.length]
        return 2.0 / max(values) if values else 1.0

    # -- lookups -------------------------------------------------------------
    def get(self, name: str, *kinds: str) -> Obj:
        if name in self.failed:
            raise _Skip()
        obj = self.scene.objects.get(name)
        if obj is None:
            raise MechanicsError(f"'{name}' is not defined by an earlier step")
        if kinds and obj.kind not in kinds:
            raise MechanicsError(f"'{name}' is {_either([obj.kind])}, but {_either(kinds)} is needed here")
        return obj

    def where(self, ref) -> Vec:
        if isinstance(ref, str):
            return self.get(ref).anchor()
        return v(*ref)

    def define(self, obj: Obj) -> None:
        if obj.id in self.scene.objects or obj.id in self.failed:
            raise MechanicsError(f"'{obj.id}' is already defined")
        self.scene.objects[obj.id] = obj

    # -- run -----------------------------------------------------------------
    def run(self) -> Scene:
        done: Dict[int, Any] = {}
        for index, st in ordered(self.spec.steps):
            handler = getattr(self, "_" + st.type)
            try:
                data = handler(st)
            except _Skip:
                self._fail(st)
                continue
            except MechanicsError as error:
                self.errors.append(f"step {index} ({st.type}): {error}")
                self._fail(st)
                continue
            done[index] = (st, data)
        self.scene.items = [done[i] for i in sorted(done)]                 # drawn in the order given
        if self.errors:
            raise ValueError("; ".join(self.errors))
        self._ground_spans()
        self._statics()
        self._body_facts()
        return self.scene

    def _fail(self, st) -> None:
        name = getattr(st, "id", None)
        if name and name not in self.scene.objects:
            self.failed.add(name)

    # -- supports ------------------------------------------------------------
    def _ground(self, st: s.GroundStep):
        self.define(Ground(st.id, "ground", st, y=st.y, x_range=st.x_range))

    def _ceiling(self, st: s.CeilingStep):
        self.define(Ceiling(st.id, "ceiling", st, p=v(*st.at), width=st.width))

    def _wall(self, st: s.WallStep):
        y0, y1 = sorted(st.y_range)
        self.define(Wall(st.id, "wall", st, x=st.x, y0=y0, y1=y1, side=st.side))

    def _incline(self, st: s.InclineStep):
        a = math.radians(st.angle)
        sign = 1 if st.rises == "right" else -1
        u = v(sign * math.cos(a), math.sin(a))
        n = v(-sign * math.sin(a), math.cos(a))
        foot = v(*st.foot)
        top = foot + st.length * u
        corner = v(top[0], foot[1])
        self.define(Incline(st.id, "incline", st, foot=foot, top=top, corner=corner, u=u, n=n, angle=st.angle))
        self.scene.facts.setdefault("inclines", {})[st.id] = {
            "angle_deg": st.angle, "slope_length": st.length,
            "height": _r(st.length * math.sin(a)), "base": _r(st.length * math.cos(a)),
        }

    def _profile(self, st: s.ProfileStep):
        points = [self.where(p) for p in st.points]
        self.define(Profile(st.id, "profile", st, points=points))

    def _track(self, st: s.TrackStep):
        self.define(Track(st.id, "track", st, c=self.where(st.center), r=st.radius, start=st.start, end=st.end,
                          inside=st.side == "inside"))

    def _resting(self, base: Obj, position: Optional[float], height: float):
        """Centre, direction along the surface and normal of a body ``height`` above what it rests on."""
        if isinstance(base, Ground):
            x = position if position is not None else 0.0
            return v(x, base.y + height), v(1, 0), v(0, 1)
        if isinstance(base, Profile):
            xs = [float(p[0]) for p in base.points]
            p, u = base.at(position if position is not None else (min(xs) + max(xs)) / 2)
            n = v(-u[1], u[0])
            return p + height * n, u, n
        if isinstance(base, Track):
            p, u, n = base.at(position if position is not None else (base.start + base.end) / 2)
            return p + height * n, u, n
        d = position if position is not None else base.step.length / 2
        if not 0 <= d <= base.step.length:
            raise MechanicsError(f"position {d:g} is off the slope of '{base.id}' (length {base.step.length:g})")
        return base.foot + d * base.u + height * base.n, base.u, base.n

    def _point(self, st: s.PointStep):
        self.define(PointObj(st.id, "point", st, p=self.where(st.at)))

    def _pivot(self, st: s.PivotStep):
        self.define(PointObj(st.id, "pivot", st, p=self.where(st.at)))

    # -- bodies --------------------------------------------------------------
    def _block(self, st: s.BlockStep):
        block = Block(st.id, "block", st, w=st.width, h=st.height)
        if st.at is not None:
            block.center, block.u, block.n = self.where(st.at), direction(st.angle), direction(st.angle + 90)
        else:
            base = self.get(st.on, "ground", "incline", "profile", "track", "block")
            block.surface = base.id
            if not isinstance(base, Block):
                block.center, block.u, block.n = self._resting(base, st.position, st.height / 2)
                block.incline = base.id if isinstance(base, Incline) else None
            else:
                block.u, block.n = base.u, base.n
                offset = st.position if st.position is not None else 0.0
                block.center = base.center + (base.h / 2 + st.height / 2) * base.n + offset * base.u
                block.incline = base.incline
        self.define(block)

    def _ball(self, st: s.BallStep):
        ball = Round(st.id, "ball", st, r=st.radius)
        if st.at is not None:
            ball.c = self.where(st.at)
        elif st.on is not None:
            base = self.get(st.on, "ground", "incline", "profile", "track")
            ball.c = self._resting(base, st.position, st.radius)[0]
        else:
            host = self.get(st.hang_from, "pulley", "ceiling", "point", "pivot")
            if isinstance(host, Round):
                dx = {"left": -host.r, "right": host.r, "center": 0.0}[st.side]
                ball.c = host.c + v(dx, -st.drop)
            else:
                top = host.anchor()
                ball.c = top + v(0, -st.drop)
                ball.string = (top, ball.c + v(0, st.radius))
        self.define(ball)

    def _pulley(self, st: s.PulleyStep):
        pulley = Round(st.id, "pulley", st, r=st.radius)
        if st.at is not None:
            pulley.c = self.where(st.at)
            if st.mount:
                host = self.get(st.mount)
                pulley.mount = (host.attach(pulley.c), pulley.c)
        else:
            plane = self.get(st.top_of, "incline")
            # a rope parallel to the slope at mid-height of the block on it touches the top of the pulley
            blocks = [o for o in self.scene.objects.values() if isinstance(o, Block) and o.incline == plane.id]
            h = blocks[-1].h if blocks else 0.9
            lift = h / 2 - st.radius
            along = (st.radius + 0.25 + lift * abs(plane.n[0])) / max(abs(plane.u[0]), 0.2)
            pulley.c = plane.top + along * plane.u + lift * plane.n
            pulley.mount = (plane.top, pulley.c)
        self.define(pulley)

    # -- connectors ----------------------------------------------------------
    def _rope(self, st: s.RopeStep):
        objs = [self.get(name) for name in st.path]
        for a, b in zip(st.path, st.path[1:]):
            if a == b:
                raise MechanicsError(f"the path goes from '{a}' to itself")
        centres = [o.anchor() if not isinstance(o, (Ground, Wall, Ceiling)) else None for o in objs]
        # fixed surfaces take the point facing their neighbour
        for i, o in enumerate(objs):
            if centres[i] is None:
                neighbour = centres[i - 1] if i > 0 and centres[i - 1] is not None else centres[i + 1] if i + 1 < len(objs) else None
                if neighbour is None:
                    raise MechanicsError("a rope cannot join two surfaces directly")
                centres[i] = o.attach(neighbour)
        # signed radius of every pulley the rope passes round
        rho = [0.0] * len(objs)
        for i in range(1, len(objs) - 1):
            if objs[i].kind == "pulley":
                turn = cross(centres[i] - centres[i - 1], centres[i + 1] - centres[i])
                rho[i] = objs[i].r if turn > 0 else -objs[i].r
        pieces = []
        contacts: List[List[Vec]] = [[] for _ in objs]
        for i in range(len(objs) - 1):
            t1, t2 = tangent(centres[i], rho[i], centres[i + 1], rho[i + 1])
            contacts[i].append(t1)
            contacts[i + 1].append(t2)
        rope = Rope(st.id, "rope", st)
        # the ends meet the bodies on the line through their centres
        start, end = objs[0].attach(contacts[1][0]), objs[-1].attach(contacts[-2][-1])
        if objs[0].kind not in ("block", "ball", "pulley"):
            start = contacts[0][0]
        if objs[-1].kind not in ("block", "ball", "pulley"):
            end = contacts[-1][0]
        contacts[0][0], contacts[-1][0] = start, end
        length = 0.0
        for i in range(len(objs) - 1):
            a, b = contacts[i][-1], contacts[i + 1][0]
            pieces.append(("line", a, b))
            length += float(np.hypot(*(b - a)))
            if i + 1 < len(objs) - 1 and objs[i + 1].kind == "pulley":
                p = objs[i + 1]
                a0, a1 = arc_angles(p.c, contacts[i + 1][0], contacts[i + 1][1], rho[i + 1] > 0)
                pieces.append(("arc", p.c, p.r, a0, a1))
                length += abs(math.radians(a1 - a0)) * p.r
        rope.pieces, rope.length = pieces, length
        rope.ends = {objs[0].id: (start, unit(contacts[1][0] - start)),
                     objs[-1].id: (end, unit(contacts[-2][-1] - end))}
        self.define(rope)
        self.scene.facts.setdefault("ropes", {})[st.id] = {
            "path": list(st.path), "drawn_length": _r(rope.length),
            "pulleys": {objs[i].id: {"wrap_deg": _r(abs(pc[4] - pc[3])), "sense": "counterclockwise" if rho[i] > 0 else "clockwise"}
                        for i, pc in zip([k for k in range(1, len(objs) - 1) if objs[k].kind == "pulley"],
                                         [p for p in pieces if p[0] == "arc"])},
        }

    def _ends(self, pair) -> Tuple[Vec, Vec]:
        a, b = self.get(pair[0]), self.get(pair[1])
        pa = a.attach(b.anchor()) if not isinstance(b, (Ground, Wall, Ceiling)) else None
        pb = b.attach(a.anchor()) if not isinstance(a, (Ground, Wall, Ceiling)) else None
        if pa is None and pb is None:
            raise MechanicsError("two surfaces cannot be joined directly")
        if pa is None:
            pa = a.attach(pb)
        if pb is None:
            pb = b.attach(pa)
        return pa, pb

    def _spring(self, st: s.SpringStep):
        a, b = self._ends(st.between)
        self.define(Segment(st.id, "spring", st, a=a, b=b))
        drawn = float(np.hypot(*(b - a)))
        entry: Dict[str, Any] = {"between": list(st.between), "drawn_length": _r(drawn)}
        if st.rest_length is not None:
            length = st.length_value if st.length_value is not None else drawn
            entry.update(length=_r(length), rest_length=st.rest_length, extension=_r(length - st.rest_length))
            if st.stiffness is not None:
                entry["force"] = _r(st.stiffness * abs(length - st.rest_length))
                entry["state"] = "stretched" if length > st.rest_length else "compressed" if length < st.rest_length else "at rest"
        self.scene.facts.setdefault("springs", {})[st.id] = entry

    def _rod(self, st: s.RodStep):
        a, b = self._ends(st.between)
        self.define(Segment(st.id, "rod", st, a=a, b=b))

    # -- statics -------------------------------------------------------------
    def _beam(self, st: s.BeamStep):
        a = self.get(st.between[0], "point", "pivot").anchor()
        b = self.get(st.between[1], "point", "pivot").anchor()
        if np.hypot(*(b - a)) < 1e-9:
            raise MechanicsError("the two ends of the beam are the same point")
        self.define(Segment(st.id, "beam", st, a=a, b=b))

    def _support(self, st: s.SupportStep):
        p = self.get(st.at, "point", "pivot").anchor() if isinstance(st.at, str) else v(*st.at)
        self.define(PointObj(st.id, "support", st, p=p))

    def _load(self, st: s.LoadStep):
        beam = self.get(st.beam, "beam")
        f0, f1 = sorted(st.span)
        if f1 - f0 < 1e-9:
            raise MechanicsError("the loaded span is empty")
        return beam

    def _moment(self, st: s.MomentStep):
        return self.get(st.at, "point", "pivot", "support").anchor() if isinstance(st.at, str) else v(*st.at)

    def _dimension(self, st: s.DimensionStep):
        a, b = self.where(st.between[0]), self.where(st.between[1])
        if np.hypot(*(b - a)) < 1e-9:
            raise MechanicsError("a dimension needs two distinct points")
        return a, b

    # -- vectors -------------------------------------------------------------
    def _application(self, st: s.VectorStep, target: Obj) -> Vec:
        if st.fraction is not None:
            if not isinstance(target, Segment):
                raise MechanicsError("'fraction' places a vector on a beam, rod or spring only")
            return target.a + st.fraction * (target.b - target.a)
        where = st.at
        if where not in ("center", "contact", "top", "bottom", "front", "back", "rope"):
            return self.get(where).anchor()
        if where == "rope":
            rope = self._rope_toward(st, target)
            return rope.ends[self._tied(rope, target)][0]
        if isinstance(target, Block):
            offsets = {"center": v(0, 0), "contact": -target.n * target.h / 2, "bottom": -target.n * target.h / 2,
                       "top": target.n * target.h / 2, "front": target.u * target.w / 2, "back": -target.u * target.w / 2}
            return target.center + offsets[where]
        if isinstance(target, Round):
            offsets = {"center": v(0, 0), "top": v(0, target.r), "bottom": v(0, -target.r), "contact": v(0, -target.r),
                       "front": v(target.r, 0), "back": v(-target.r, 0)}
            return target.c + offsets[where]
        if target.kind == "orbit":
            return target.p
        if where != "center":
            raise MechanicsError(f"'{target.id}' ({target.kind}) has no '{where}' point")
        return target.anchor()

    def _rope_toward(self, st: s.VectorStep, target: Obj) -> Rope:
        rope = self.get(st.toward or "", "rope") if st.toward else None
        if rope is None:
            raise MechanicsError(f"'at': 'rope' needs 'toward' a rope that ends at '{target.id}'")
        return rope

    def _tied(self, rope: Rope, target: Obj, at: Optional[Vec] = None) -> str:
        """The end of a rope that holds a body: the body itself, or a point of it."""
        if target.id in rope.ends:
            return target.id
        for name, (place, _) in rope.ends.items():
            if at is not None and float(np.hypot(*(place - at))) < 1e-3:
                return name
            if isinstance(target, Segment):
                along = target.b - target.a
                t = min(1.0, max(0.0, float((place - target.a) @ along) / float(along @ along)))
                if float(np.hypot(*(place - target.a - t * along))) < 1e-3:
                    return name
        raise MechanicsError(f"rope '{rope.id}' does not end at '{target.id}'")

    def _direction(self, st: s.VectorStep, target: Obj, tail: Vec) -> Vec:
        d = st.direction
        if isinstance(d, (int, float)):
            return direction(float(d))
        fixed = {"up": v(0, 1), "down": v(0, -1), "left": v(-1, 0), "right": v(1, 0)}
        if d in fixed:
            return fixed[d]
        if d == "normal":
            if isinstance(target, Block):
                return target.n
            raise MechanicsError("direction 'normal' needs a block (the normal to its base)")
        if d in ("up_slope", "down_slope"):
            if not isinstance(target, Block) or target.incline is None:
                raise MechanicsError(f"direction '{d}' needs a block on an incline")
            return target.u if d == "up_slope" else -target.u
        other = self.get(st.toward)
        if isinstance(other, Rope):
            return other.ends[self._tied(other, target, tail)][1]
        return unit(other.anchor() - tail)

    def _vector(self, st: s.VectorStep):
        target = self.get(st.on)
        tail = self._application(st, target)
        d = self._direction(st, target, tail)
        if st.length is not None:
            length = st.length
        elif st.value is not None:
            length = st.value * self.scene.force_scale
        else:
            length = 1.5
        pushes = target.kind == "beam" and st.kind == "force" and st.direction != "toward"       # a rope pulls
        point = tail
        if pushes:
            # a load on a beam is drawn pressing on it: the tip touches the beam's face
            gap = target.step.thickness / 2 if float(d @ (target.b - target.a)) ** 2 < 0.99 * float((target.b - target.a) @ (target.b - target.a)) else 0.0
            tail = point - d * (length + gap)
        vec = VectorObj(st.id, "vector", st, tail=tail, d=d, length=length, value=st.value, on=target.id, pushes=pushes)
        vec.point = point
        self.define(vec)
        entry: Dict[str, Any] = {"on": target.id, "kind": st.kind, "direction_deg": _r(angle_of(d))}
        if st.value is not None:
            entry.update(value=st.value, x=_r(st.value * d[0]), y=_r(st.value * d[1]))
            if isinstance(target, Block) and target.incline:
                entry.update(along_slope=_r(st.value * float(d @ target.u)), normal=_r(st.value * float(d @ target.n)))
        self.scene.facts.setdefault("vectors", {})[st.id] = entry

    def _components(self, st: s.ComponentsStep):
        vec = self.get(st.vector, "vector")
        e1, e2 = self.get(st.axes, "axes").directions() if st.axes else (v(1, 0), v(0, 1))
        full = vec.length * vec.d
        parts = (float(full @ e1) * e1, float(full @ e2) * e2)
        entry = self.scene.facts.setdefault("components", {}).setdefault(vec.id, {})
        if vec.value is not None:
            entry.update(axes=st.axes or "x, y", first=_r(vec.value * float(vec.d @ e1)), second=_r(vec.value * float(vec.d @ e2)))
        return vec, parts

    def _axes(self, st: s.AxesStep):
        origin = self.where(st.origin)
        angle, turn = st.angle, 1
        if angle is None:
            angle = 0.0
            if isinstance(st.origin, str):
                host = self.get(st.origin)
                if isinstance(host, (Block, Incline)):
                    angle = angle_of(host.u)
                    turn = 1 if host.u[0] * host.n[1] - host.u[1] * host.n[0] > 0 else -1
        self.define(AxesObj(st.id, "axes", st, origin=origin, angle=angle, turn=turn))

    def _angle(self, st: s.AngleStep):
        center = self.where(st.at)
        angles = []
        for ref in st.between:
            if isinstance(ref, str):
                angles.append(angle_of(self.get(ref, "vector").d))
            else:
                angles.append(float(ref))
        a0, a1 = angles
        while a1 < a0:
            a1 += 360
        while a1 - a0 > 360:
            a1 -= 360
        return center, a0, a1

    def _center_of_mass(self, st: s.CenterOfMassStep):
        return self.get(st.on).anchor()

    def _trajectory(self, st: s.TrajectoryStep):
        return [self.where(p) for p in st.points]

    def _text(self, st: s.TextStep):
        return self.where(st.at)

    # -- scenes --------------------------------------------------------------
    def _projectile(self, st: s.ProjectileStep):
        g = self.config.g
        a = math.radians(st.angle)
        vx, vy = st.speed * math.cos(a), st.speed * math.sin(a)
        t_flight = (vy + math.sqrt(vy * vy + 2 * g * st.height)) / g
        if t_flight <= 0:
            raise MechanicsError("the projectile never leaves the ground: give an upward angle or a launch height")
        reach = vx * t_flight
        apex_t = max(vy / g, 0.0)
        top = st.height + vy * apex_t - g * apex_t ** 2 / 2
        k = st.width / max(reach, top, 1e-9)            # centimetres per metre, the same on both axes
        o = v(*st.origin)
        launch = o + v(0, k * st.height)
        samples = 60
        points = []
        for i in range(samples + 1):
            t = t_flight * i / samples
            points.append(o + k * v(vx * t, st.height + vy * t - g * t * t / 2))
        impact_v = math.hypot(vx, vy - g * t_flight)
        impact_angle = math.degrees(math.atan2(-(vy - g * t_flight), vx))
        self.define(PointObj(st.id, "projectile", st, p=launch))
        self.scene.facts.setdefault("projectiles", {})[st.id] = {
            "speed": st.speed, "angle_deg": st.angle, "launch_height": st.height, "g": g,
            "time_of_flight": _r(t_flight), "range": _r(reach), "max_height": _r(top), "time_to_apex": _r(apex_t),
            "impact_speed": _r(impact_v), "impact_angle_below_horizontal_deg": _r(impact_angle),
            "equation": f"y = {_r(st.height)} + {_r(math.tan(a))} x - {_r(g / (2 * vx * vx))} x^2" if vx > 0 else None,
            "drawing_scale_cm_per_m": _r(k),
        }
        return {"o": o, "launch": launch, "points": points, "k": k, "apex": o + k * v(vx * apex_t, top),
                "impact": points[-1], "apex_inside": vy > 0}

    def _orbit(self, st: s.OrbitStep):
        c = v(*st.center)
        p = c + st.orbit_radius * direction(st.satellite_angle)
        self.define(PointObj(st.id, "orbit", st, p=p))
        if st.central_mass and st.orbit_radius_value:
            mu = G_CONSTANT * st.central_mass
            speed = math.sqrt(mu / st.orbit_radius_value)
            self.scene.facts.setdefault("orbits", {})[st.id] = {
                "orbit_radius": st.orbit_radius_value, "central_mass": st.central_mass,
                "speed": _r(speed), "period": _r(2 * math.pi * st.orbit_radius_value / speed),
                "gravitational_field": _r(mu / st.orbit_radius_value ** 2, 6),
            }
        return c, p

    def _fluid(self, st: s.FluidStep):
        self.define(PointObj(st.id, "fluid", st, p=v(*st.corner)))

    # -- after the steps -----------------------------------------------------
    def _ground_spans(self) -> None:
        xs = [float(p[0]) for o in self.scene.objects.values() if not isinstance(o, Ground) for p in o.extent()]
        for st, data in self.scene.items:
            if isinstance(st, s.ProjectileStep):
                xs += [float(p[0]) for p in data["points"]]
        for o in self.scene.objects.values():
            if isinstance(o, Ground) and o.x_range is None:
                o.x_range = (min(xs) - 0.6, max(xs) + 0.6) if xs else (-3.0, 3.0)

    def _statics(self) -> None:
        from .statics import solve_beams

        results = solve_beams(self.scene, self.config)
        if results:
            self.scene.facts["beams"] = results

    def _body_facts(self) -> None:
        bodies: Dict[str, Any] = {}
        g = self.config.g
        for o in self.scene.objects.values():
            if o.kind in ("block", "ball") and o.step.mass:
                bodies.setdefault(o.id, {}).update(mass=o.step.mass, weight=_r(o.step.mass * g))
        forces: Dict[str, List[VectorObj]] = {}
        for o in self.scene.objects.values():
            if isinstance(o, VectorObj) and o.step.kind == "force" and o.value is not None:
                forces.setdefault(o.on, []).append(o)
        for body, items in forces.items():
            target = self.scene.objects[body]
            if target.kind == "beam":
                continue
            total = sum((f.value * f.d for f in items), v(0, 0))
            entry = bodies.setdefault(body, {})
            size = float(np.hypot(*total))
            entry.update(forces=[f.id for f in items], resultant_x=_r(total[0]), resultant_y=_r(total[1]),
                         resultant=_r(size), resultant_direction_deg=_r(angle_of(total)) if size > 1e-9 else None,
                         balanced=size <= 1e-6 * max(f.value for f in items))
            if isinstance(target, Block) and target.incline:
                entry.update(resultant_along_slope=_r(float(total @ target.u)),
                             resultant_normal=_r(float(total @ target.n)))
            if target.step.mass and size > 1e-9:
                entry["acceleration"] = _r(size / target.step.mass)
        for o in self.scene.objects.values():
            if isinstance(o.step, s.FluidStep):
                fl = o.step
                x0, y0 = fl.corner
                level = y0 + fl.level
                for b in self.scene.objects.values():
                    if isinstance(b, Block) and abs(b.u[1]) < 1e-9 and x0 <= b.center[0] <= x0 + fl.size[0]:
                        bottom = b.center[1] - b.h / 2
                        fraction = min(max((level - bottom) / b.h, 0.0), 1.0)
                        if bottom < y0 + fl.size[1]:
                            bodies.setdefault(b.id, {})["submerged_fraction"] = _r(fraction)
        if bodies:
            self.scene.facts["bodies"] = bodies


class _Skip(Exception):
    """A step that refers to an object whose own step failed: already reported."""


def _either(kinds) -> str:
    words = [("an " if k[0] in "aeiou" else "a ") + k for k in kinds]
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " or " + words[-1]


def _r(x: float, digits: int = 6) -> float:
    return round(float(x), digits) + 0.0


def build(spec: s.MechanicsSpec) -> Scene:
    return Builder(spec).run()
