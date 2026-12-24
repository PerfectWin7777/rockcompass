"""Read the TikZ that RockCompass tools write back into a :class:`Scene`.

Several tools build their figures as TikZ text, through the drafting kernel
(:class:`rockcompass.drafting.Drawing`) or by hand. Rather than writing every
figure twice, the Typst engine reads that TikZ back: the LaTeX output is the
tool's own text, unchanged, and Typst draws the scene read from it.

Only the TikZ that RockCompass itself writes is read: ``\\draw``, ``\\fill``,
``\\filldraw``, ``\\path``, ``\\clip``, ``\\node``, ``\\coordinate`` and
scopes, with paths made of points, ``--``, ``-|``, ``|-``, ``rectangle``,
``circle``, ``ellipse``, ``arc``, ``.. controls ..``, ``cycle``,
``plot[smooth] coordinates`` and nodes along a path, perpendicular and
``$(a)!f!(b)$`` coordinates, and circuitikz's logic gates. Anything else raises
:class:`TikzReadError`, and the tool is drawn with LaTeX.
"""

import math
import re
from typing import Any, Callable, Dict, List, Optional, Sequence, Set, Tuple, Union

from .model import Cell, Node, P, Path, Ref, Scene, Scope, Table
from .options import State, length, looks_like_arrows, mix, parse_arrows, split
from .ports import Port, port_of

Point = Tuple[float, float]

_PT_PER_CM = 72.27 / 2.54


class TikzReadError(ValueError):
    """The TikZ uses something the reader does not know."""


# -- small scanner ---------------------------------------------------------------------

class _Scanner:
    def __init__(self, text: str) -> None:
        self.text = text
        self.i = 0

    def skip(self) -> None:
        text, n = self.text, len(self.text)
        while self.i < n:
            ch = text[self.i]
            if ch.isspace():
                self.i += 1
            elif ch == "%":
                while self.i < n and text[self.i] != "\n":
                    self.i += 1
            else:
                break

    def peek(self, word: str) -> bool:
        self.skip()
        return self.text.startswith(word, self.i)

    def eat(self, word: str) -> bool:
        if self.peek(word):
            self.i += len(word)
            return True
        return False

    def done(self) -> bool:
        self.skip()
        return self.i >= len(self.text)

    def group(self, open_: str, close: str) -> str:
        """The text between a balanced ``open_`` and ``close`` (braces inside are respected)."""
        self.skip()
        if not self.text.startswith(open_, self.i):
            raise TikzReadError(f"expected {open_!r} at {self._where()}")
        depth, start = 0, self.i + 1
        j = self.i
        brace = 0
        while j < len(self.text):
            ch = self.text[j]
            if ch == "\\":
                j += 2
                continue
            if ch == "{" and open_ != "{":
                brace += 1
            elif ch == "}" and open_ != "{":
                brace -= 1
            elif brace == 0 and ch == open_ and (open_ != close or depth == 0):
                depth += 1
            elif brace == 0 and ch == close:
                depth -= 1
                if depth == 0:
                    self.i = j + 1
                    return self.text[start:j]
            j += 1
        raise TikzReadError(f"unbalanced {open_!r} at {self._where()}")

    def options(self) -> str:
        return self.group("[", "]") if self.peek("[") else ""

    def word(self) -> str:
        self.skip()
        m = re.compile(r"\\?[A-Za-z@]+\*?|.").match(self.text, self.i)
        if not m:
            raise TikzReadError(f"unexpected end at {self._where()}")
        self.i = m.end()
        return m.group(0)

    def _where(self) -> str:
        return repr(self.text[self.i:self.i + 40])


# -- numbers and points ------------------------------------------------------------------

def _number(text: str, unit: float = _PT_PER_CM) -> float:
    """A number, or a length in picture units of ``unit`` points (TikZ does not scale a
    length that carries its own unit by ``x=`` or ``y=``)."""
    text = text.strip()
    try:
        return float(text)
    except ValueError:
        pass
    try:
        return length(text) / unit
    except (ValueError, KeyError) as exc:
        raise TikzReadError(f"length {text!r}") from exc


def _point(text: str, unit: float = _PT_PER_CM) -> Point:
    parts = [p for p in re.split(r",(?![^{]*})", text)]
    if len(parts) != 2:
        if ":" in text:   # polar (angle:radius)
            angle, radius = text.split(":", 1)
            a, r = math.radians(_number(angle)), _number(radius, unit)
            return (r * math.cos(a), r * math.sin(a))
        raise TikzReadError(f"point ({text})")
    return (_number(parts[0], unit), _number(parts[1], unit))


# -- paths -------------------------------------------------------------------------------

class _PathReader:
    """Reads one path, up to its ``;``, into a :class:`P` and the nodes along it."""

    def __init__(self, s: _Scanner, names: Dict[str, Point], shapes: Optional[Dict[str, Optional["_Shape"]]] = None,
                 state: Optional[State] = None) -> None:
        self.s = s
        self.names = names
        self.shapes = shapes if shapes is not None else {}
        self.state = state
        self.op_nodes: Dict[int, str] = {}        # path op index -> the node it stops at the border of
        self._pending: Optional[str] = None
        self._along: List[Tuple[int, int, float]] = []   # (node index, op index, pos) for nodes on a segment
        self.unit = math.hypot(*state.x_unit) if state is not None else _PT_PER_CM
        self.path = P()
        self.nodes: List[Tuple[Point, str, str, Optional[str]]] = []
        self.current: Optional[Point] = None
        self.start: Optional[Point] = None
        self.previous: Optional[Point] = None     # start of the last segment (for ``midway``)
        self.extra_options: List[str] = []
        self.steps: Dict[str, str] = {}           # step, xstep, ystep of a grid

    def _coordinate(self) -> Point:
        """A point: ``(x,y)``, ``(a:r)``, a named coordinate, ``++(dx,dy)`` or ``+(dx,dy)``."""
        if self.s.eat("++"):
            d = self._absolute()
            p = (self.current[0] + d[0], self.current[1] + d[1])
            return p
        if self.s.eat("+"):
            d = self._absolute()
            base = self.current
            p = (base[0] + d[0], base[1] + d[1])
            self._keep_current = base
            return p
        return self._absolute()

    def _absolute(self) -> Point:
        body = self.s.group("(", ")")
        if body in self.shapes and not isinstance(self.shapes[body], _PortShape):
            # TikZ stops a line at the node's border: see _borders
            self._pending = body
            return self.names[body]
        return self._resolve(body)

    def _resolve(self, body: str) -> Point:
        """The point a coordinate's text names: ``x,y``, ``name``, ``name.anchor``,
        ``[xshift=..]a``, ``a |- b``, ``a -| b`` or ``$(a)!f!(b)$``."""
        body = body.strip()
        if body.startswith("$") and body.endswith("$") and len(body) > 1:
            return self._calc(body[1:-1])
        cross = _split_perpendicular(body)
        if cross is not None:
            a, kind, b = cross
            p, q = self._resolve(a), self._resolve(b)
            return (p[0], q[1]) if kind == "|-" else (q[0], p[1])
        if body.startswith("["):
            close = _balanced(body, 0, "[", "]")
            p = self._resolve(body[close:])
            dx = dy = 0.0
            for key, value in split(body[1:close - 1]):
                if key not in ("xshift", "yshift") or value is None:
                    raise TikzReadError(f"coordinate option [{key}]")
                try:
                    shift = length(value)
                except (ValueError, KeyError) as exc:
                    raise TikzReadError(f"length {value!r}") from exc
                if key == "xshift":
                    dx += shift
                else:
                    dy += shift
            if self.state is None:
                return (p[0] + dx / self.unit, p[1] + dy / self.unit)
            q = self._to_pt(p)
            return self._from_pt((q[0] + dx, q[1] + dy))
        if body in self.names:
            return self.names[body]
        if "." in body and body.rsplit(".", 1)[0] in self.shapes:
            name, anchor = body.rsplit(".", 1)
            return self._anchor(name, anchor)
        try:
            return _point(body, self.unit)
        except TikzReadError:
            if re.fullmatch(r"[A-Za-z][\w ]*", body):
                raise TikzReadError(f"unknown coordinate ({body})")
            raise

    def _calc(self, text: str) -> Point:
        """``(a)!f!(b)``: the point a fraction ``f`` of the way from a to b (TikZ's calc)."""
        s = _Scanner(text)
        a = self._resolve(s.group("(", ")"))
        if not s.eat("!"):
            raise TikzReadError(f"calc coordinate ${text}$")
        end = s.text.find("!", s.i)
        if end < 0:
            raise TikzReadError(f"calc coordinate ${text}$")
        try:
            f = float(s.text[s.i:end])
        except ValueError:
            raise TikzReadError(f"calc coordinate ${text}$") from None
        s.i = end + 1
        b = self._resolve(s.group("(", ")"))
        if not s.done():
            raise TikzReadError(f"calc coordinate ${text}$")
        return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)

    def _num(self, text: str) -> float:
        return _number(text, self.unit)

    def _move(self, p: Point) -> None:
        self.path.move(p)
        self._attach()
        self.current = self.start = p
        self.previous = None

    def _line(self, p: Point) -> None:
        self.path.line(p)
        self._attach()
        self.previous, self.current = self.current, p

    def _attach(self) -> None:
        if self._pending is not None:
            self.op_nodes[len(self.path.ops) - 1] = self._pending
            self._pending = None

    # -- node borders ------------------------------------------------------------------------
    def _shape(self, name: str) -> "_Shape":
        shape = self.shapes.get(name)
        if shape is None or self.state is None:
            raise TikzReadError(f"border of node ({name}), whose size depends on its text")
        return shape

    def _anchor(self, name: str, anchor: str) -> Point:
        shape = self._shape(name)
        return self._from_pt(shape.anchor(anchor.strip()))

    def _to_pt(self, p: Point) -> Point:
        return self.state.point(p[0], p[1])

    def _from_pt(self, q: Point) -> Point:
        """The picture point that the path's transformation takes to ``q`` (points)."""
        origin = self.state.point(0.0, 0.0)
        ex, ey = self.state.point(1.0, 0.0), self.state.point(0.0, 1.0)
        a, b = ex[0] - origin[0], ex[1] - origin[1]
        c, d = ey[0] - origin[0], ey[1] - origin[1]
        det = a * d - b * c
        x, y = q[0] - origin[0], q[1] - origin[1]
        return ((d * x - c * y) / det, (a * y - b * x) / det)

    def _borders(self) -> None:
        """Move each point named by a node to that node's border, toward the next (for the
        start of a line) or the previous point, as TikZ does for ``(a) -- (b)``."""
        if not self.op_nodes:
            return
        ops = self.path.ops
        raw = [op[1] if op[0] in ("move", "line") else None for op in ops]
        for i, name in self.op_nodes.items():
            shape = self._shape(name)
            if ops[i][0] == "move":
                other = raw[i + 1] if i + 1 < len(ops) and ops[i + 1][0] == "line" else None
            else:
                other = raw[i - 1] if i > 0 else None
            if other is None:
                continue
            ops[i] = (ops[i][0], self._from_pt(shape.border(self._to_pt(other))))
        for k, index, t in self._along:
            if index < 1 or not ({index, index - 1} & set(self.op_nodes)):
                continue
            a, b = ops[index - 1], ops[index]
            if a[0] not in ("move", "line") or b[0] != "line":
                raise TikzReadError("node along a curved path to a node")
            at = (a[1][0] + (b[1][0] - a[1][0]) * t, a[1][1] + (b[1][1] - a[1][1]) * t)
            _, text, options, name = self.nodes[k]
            self.nodes[k] = (at, text, options, name)

    def read(self) -> None:
        self._read()
        self._borders()

    def _read(self) -> None:
        s = self.s
        while True:
            if self._pending is not None:
                raise TikzReadError(f"border of node ({self._pending}) on this kind of path")
            if s.eat(";"):
                return
            if s.done():
                raise TikzReadError("path without ';'")
            if s.peek("(") or s.peek("+"):
                self._move(self._coordinate())
                self._restore()
            elif s.eat("--"):
                if s.eat("plot"):
                    self._plot(connect=True)
                elif s.eat("cycle"):
                    self.path.close()
                    self.previous, self.current = self.current, self.start
                else:
                    # `-- node {..} (b)`: nodes between the operation and its target sit
                    # midway on the segment unless they say where.
                    between = []
                    while s.eat("node"):
                        between.append(self._node_parts())
                    self._line(self._coordinate())
                    self._restore()
                    for options, name, at, text in between:
                        if at is None and not any(k in _POSITIONS or k == "pos" for k, _ in split(options)):
                            options = f"midway, {options}" if options else "midway"
                        self._place_node(options, name, at, text)
            elif s.eat("-|") or s.eat("|-"):
                kind = s.text[s.i - 2:s.i]
                q = self._coordinate()
                corner = (q[0], self.current[1]) if kind == "-|" else (self.current[0], q[1])
                self._line(corner)
                self._line(q)
            elif s.eat(".."):
                if not s.eat("controls"):
                    raise TikzReadError(".. without controls")
                c1 = self._coordinate()
                c2 = self._coordinate() if s.eat("and") else c1
                if not s.eat(".."):
                    raise TikzReadError("controls without closing ..")
                q = self._coordinate()
                self.path.curve(c1, c2, q)
                self.previous, self.current = self.current, q
            elif s.eat("rectangle"):
                q = self._coordinate()
                self._keep_current = None
                self._replace_move_with(("rect", self.current, q))
            elif s.eat("grid"):
                steps = dict(self.steps)
                if s.peek("["):
                    steps.update({k: v for k, v in split(s.options()) if k in ("step", "xstep", "ystep") and v})
                both = steps.get("step", "1")
                q = self._coordinate()
                self._keep_current = None
                self._grid(self.current, q, self._num(steps.get("xstep", both)), self._num(steps.get("ystep", both)))
            elif s.eat("circle"):
                r = self._radius()
                self._replace_move_with(("circle", self.current, r))
            elif s.eat("ellipse"):
                rx, ry = self._radii()
                self._replace_move_with(("ellipse", self.current, rx, ry))
            elif s.eat("arc"):
                self._arc()
            elif s.eat("cycle"):
                self.path.close()
            elif s.eat("plot"):
                self._plot()
            elif s.eat("node"):
                self._node()
            elif s.eat("coordinate"):
                s.options()
                name = s.group("(", ")")
                self.names[name] = self.current
            else:
                raise TikzReadError(f"path element at {s._where()}")

    _keep_current: Optional[Point] = None

    def _restore(self) -> None:
        """After ``+(d)`` the current point stays where it was (TikZ's rule for a single +)."""
        if self._keep_current is not None:
            self.current = self._keep_current
            self._keep_current = None

    def _grid(self, a: Point, b: Point, xstep: float, ystep: float) -> None:
        """``(a) grid (b)``: lines at multiples of the steps inside the rectangle."""
        ops = self.path.ops
        if ops and ops[-1][0] == "move" and ops[-1][1] == a:
            ops.pop()
        x0, x1 = sorted((a[0], b[0]))
        y0, y1 = sorted((a[1], b[1]))
        eps = 1e-6 * min(xstep, ystep)
        k = math.ceil((x0 - eps) / xstep)
        while k * xstep <= x1 + eps:
            self.path.move((k * xstep, y0)).line((k * xstep, y1))
            k += 1
        k = math.ceil((y0 - eps) / ystep)
        while k * ystep <= y1 + eps:
            self.path.move((x0, k * ystep)).line((x1, k * ystep))
            k += 1
        self.current = b

    def _replace_move_with(self, op: tuple) -> None:
        """``(a) rectangle (b)``, ``(c) circle (r)``: the point before is the shape's start, not a move."""
        ops = self.path.ops
        if ops and ops[-1][0] == "move" and ops[-1][1] == self.current:
            ops.pop()
        ops.append(op)
        if op[0] == "rect":
            self.current = op[2]

    def _radius(self) -> float:
        if self.s.peek("["):
            values = dict(split(self.s.options()))
            return self._num(values.get("radius") or values.get("x radius"))
        return self._num(self.s.group("(", ")"))

    def _radii(self) -> Tuple[float, float]:
        if self.s.peek("["):
            values = dict(split(self.s.options()))
            r = values.get("radius")
            return self._num(values.get("x radius") or r), self._num(values.get("y radius") or r)
        body = self.s.group("(", ")")
        a, _, b = body.partition(" and ")
        return self._num(a), self._num(b or a)

    def _arc(self) -> None:
        if self.s.peek("["):
            values = dict(split(self.s.options()))
            start = float(values["start angle"])
            if "end angle" in values:
                end = float(values["end angle"])
            else:
                end = start + float(values["delta angle"])
            rx = self._num(values.get("x radius") or values["radius"])
            ry = self._num(values.get("y radius") or values.get("radius") or values["x radius"])
        else:
            parts = self.s.group("(", ")").split(":")
            start, end = float(parts[0]), float(parts[1])
            radius = parts[2]
            a, _, b = radius.partition(" and ")
            rx, ry = self._num(a), self._num(b or a)
        self.path.arc(start, end, rx, None if abs(ry - rx) < 1e-12 else ry)
        c = (self.current[0] - rx * math.cos(math.radians(start)),
             self.current[1] - ry * math.sin(math.radians(start)))
        self.previous = self.current
        self.current = (c[0] + rx * math.cos(math.radians(end)), c[1] + ry * math.sin(math.radians(end)))

    def _plot(self, connect: bool = False) -> None:
        opts = [k for k, _ in split(self.s.options())]
        if not self.s.eat("coordinates"):
            raise TikzReadError("plot without coordinates")
        body = self.s.group("{", "}")
        points = [_point(m, self.unit) for m in re.findall(r"\(([^()]*)\)", body)]
        if not points:
            return
        smooth = "smooth" in opts
        tension = 0.55
        for key, value in split(", ".join(opts)):
            if key == "tension" and value:
                tension = float(value)
        if smooth and len(points) > 2:
            from ..tools._axis import smooth_path

            ops = smooth_path(points, tension).ops
            if connect and self.current is not None:
                ops = [("line", ops[0][1])] + ops[1:]
            self.path.ops.extend(ops)
        else:
            (self.path.line if connect and self.current is not None else self.path.move)(points[0])
            for p in points[1:]:
                self.path.line(p)
        if not connect or self.current is None:
            self.start = points[0]
        self.previous, self.current = (points[-2] if len(points) > 1 else None), points[-1]

    def _node_parts(self) -> Tuple[str, Optional[str], Optional[Point], str]:
        options = self.s.options()
        name = None
        if self.s.peek("("):
            name = self.s.group("(", ")")
        at = self._coordinate() if self.s.eat("at") else None
        text = self.s.group("{", "}")
        return options, name, at, text

    def _node(self) -> None:
        self._place_node(*self._node_parts())

    def _place_node(self, options: str, name: Optional[str], at: Optional[Point], text: str) -> None:
        if at is None:
            at = self.current
        kept = []
        for key, value in split(options):
            if key in _POSITIONS or key == "pos":
                t = _POSITIONS.get(key)
                if key == "pos":
                    t = float(value)
                if self.previous is None or self.current is None:
                    raise TikzReadError("node position without a segment")
                a, b = self.previous, self.current
                at = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
                self._along.append((len(self.nodes), len(self.path.ops) - 1, t))
            elif key == "sloped":
                if self.previous is not None:
                    a, b = self.previous, self.current
                    angle = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
                    if angle > 90 or angle < -90:
                        angle += 180 if angle < 0 else -180
                    kept.append(f"rotate={angle:.4f}")
            else:
                kept.append(key if value is None else f"{key}={value}")
        if at is None:
            raise TikzReadError("node without a position")
        self.nodes.append((at, text, ", ".join(kept), name))


_POSITIONS = {"midway": 0.5, "near start": 0.25, "near end": 0.75, "very near start": 0.125,
              "very near end": 0.875, "at start": 0.0, "at end": 1.0}


def _node_inherited(options: str) -> str:
    """The path options a node along it takes: its colour, font and the like, not the path's
    own drawing (``draw``, ``fill``, arrows), which TikZ gives the path alone."""
    kept = []
    for key, value in split(options or ""):
        if key in _PATH_ONLY or looks_like_arrows(key) or key.endswith("action"):
            continue
        kept.append(key if value is None else f"{key}={value}")
    return ", ".join(kept)


_PATH_ONLY = {"draw", "fill", "filldraw", "pattern", "pattern color", "double", "double distance", "shade",
              "clip", "use as bounding box", "arrows", "rounded corners", "sharp corners"}


def _split_perpendicular(body: str) -> Optional[Tuple[str, str, str]]:
    """``a |- b`` or ``a -| b`` split at its operator (outside brackets and braces)."""
    depth = 0
    for i, ch in enumerate(body):
        if ch in "[{(":
            depth += 1
        elif ch in "]})":
            depth -= 1
        elif depth == 0 and body.startswith(("|-", "-|"), i):
            return body[:i], body[i:i + 2], body[i + 2:]
    return None


class _PortShape:
    """A logic gate placed in the picture: its anchors, in points."""

    def __init__(self, port: Port, center: Point) -> None:
        self.port, self.center = port, center

    def anchor(self, name: str) -> Point:
        try:
            return self.port.anchor(name, self.center)
        except KeyError:
            raise TikzReadError(f"anchor {name!r} of a {self.port.style} {self.port.kind} port") from None

    def border(self, toward: Point) -> Point:
        return self.center


def _picture_point(state: State) -> "Callable[[Point], Point]":
    """The map from points back to the picture coordinates of ``state``."""
    origin = state.point(0.0, 0.0)
    ex, ey = state.point(1.0, 0.0), state.point(0.0, 1.0)
    a, b = ex[0] - origin[0], ex[1] - origin[1]
    c, d = ey[0] - origin[0], ey[1] - origin[1]
    det = a * d - b * c

    def back(q: Point) -> Point:
        x, y = q[0] - origin[0], q[1] - origin[1]
        return ((d * x - c * y) / det, (a * y - b * x) / det)
    return back


class _Shape:
    """The outline of a node whose size TikZ knows without its text: an empty circle or
    rectangle, in points, outer sep included."""

    _DIRECTIONS = {"east": (1, 0), "north east": (1, 1), "north": (0, 1), "north west": (-1, 1),
                   "west": (-1, 0), "south west": (-1, -1), "south": (0, -1), "south east": (1, -1)}

    def __init__(self, center: Point, kind: str, hw: float, hh: float) -> None:
        self.center, self.kind, self.hw, self.hh = center, kind, hw, hh

    def border(self, toward: Point) -> Point:
        cx, cy = self.center
        dx, dy = toward[0] - cx, toward[1] - cy
        n = math.hypot(dx, dy)
        if n < 1e-9:
            return self.center
        if self.kind == "circle":
            return (cx + self.hw * dx / n, cy + self.hw * dy / n)
        k = min(self.hw / abs(dx) if dx else math.inf, self.hh / abs(dy) if dy else math.inf)
        return (cx + dx * k, cy + dy * k)

    def anchor(self, name: str) -> Point:
        cx, cy = self.center
        if name == "center":
            return self.center
        if name in self._DIRECTIONS:
            ux, uy = self._DIRECTIONS[name]
            if self.kind == "rectangle":
                return (cx + ux * self.hw, cy + uy * self.hh)
            n = math.hypot(ux, uy)
            return (cx + self.hw * ux / n, cy + self.hw * uy / n)
        try:
            angle = math.radians(float(name))
        except ValueError:
            raise TikzReadError(f"anchor {name!r}") from None
        return self.border((cx + math.cos(angle), cy + math.sin(angle)))


def _node_shape(state: State, at: Point, content: str) -> Optional[_Shape]:
    """The outline of a node TikZ sizes without its text, or None."""
    if content.strip() or state.shape not in ("circle", "rectangle") or state.transform_shape:
        return None
    A, B, C, D, _, _ = state.matrix
    if abs(B) > 1e-9 or abs(C) > 1e-9:   # a rotated node
        return None
    em = state.em()
    xsep = state.inner_xsep if state.inner_xsep is not None else 0.3333 * em
    ysep = state.inner_ysep if state.inner_ysep is not None else 0.3333 * em
    outer = state.outer_sep if state.outer_sep is not None else 0.5 * state.line_width
    center = state.point(at[0], at[1])
    if state.shape == "circle":
        r = max(math.hypot(xsep, ysep), state.minimum_width / 2, state.minimum_height / 2) + outer
        return _Shape(center, "circle", r, r)
    hw = max(xsep, state.minimum_width / 2) + outer
    hh = max(ysep, state.minimum_height / 2) + outer
    return _Shape(center, "rectangle", hw, hh)


# -- decorations ----------------------------------------------------------------------------

def _zigzag(path: P, amplitude: float, segment: float) -> P:
    """TikZ's ``zigzag`` decoration on straight segments (lengths in cm)."""
    out = P()
    current = None
    for op in path.ops:
        if op[0] == "move":
            out.move(op[1])
            current = op[1]
        elif op[0] == "line" and current is not None:
            a, b = current, op[1]
            dx, dy = b[0] - a[0], b[1] - a[1]
            total = math.hypot(dx, dy)
            if total < 1e-12:
                continue
            u, n = (dx / total, dy / total), (-dy / total, dx / total)
            k = 0
            while (k + 1) * segment <= total + 1e-9:
                base = k * segment
                for frac, side in ((0.25, 1), (0.75, -1)):
                    d = base + frac * segment
                    out.line((a[0] + u[0] * d + n[0] * amplitude * side, a[1] + u[1] * d + n[1] * amplitude * side))
                k += 1
            out.line(b)
            current = b
        else:
            raise TikzReadError("zigzag on a curved path")
    return out


def _polyline(path: P, what: str) -> List[Tuple[Point, Point]]:
    """The straight segments of a path made of moves and lines only."""
    segments, current = [], None
    for op in path.ops:
        if op[0] == "move":
            current = op[1]
        elif op[0] == "line" and current is not None:
            if math.dist(current, op[1]) > 1e-12:
                segments.append((current, op[1]))
            current = op[1]
        else:
            raise TikzReadError(f"{what} on a curved path")
    return segments


def _snake(path: P, amplitude: float, segment: float) -> P:
    """TikZ's ``snake`` decoration (pgf's automaton: sine and cosine quarters along the path)."""
    segments = _polyline(path, "snake")
    if not segments:
        return path
    starts, total = [], 0.0
    for a, b in segments:
        starts.append(total)
        total += math.dist(a, b)

    def frame(s: float) -> Tuple[Point, Point]:
        for (a, b), s0 in zip(reversed(segments), reversed(starts)):
            if s >= s0 - 1e-12:
                d = math.dist(a, b)
                k = min(1.0, (s - s0) / d)
                return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k), ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
        a, b = segments[0]
        d = math.dist(a, b)
        return a, ((b[0] - a[0]) / d, (b[1] - a[1]) / d)

    out = P().move(segments[0][0])
    cur = segments[0][0]
    L, A = segment, amplitude

    def quarter(kind: str, s: float, dx: float, dy: float) -> None:
        nonlocal cur
        _, (ux, uy) = frame(s)
        def rel(x: float, y: float) -> Point:
            return (cur[0] + ux * x - uy * y, cur[1] + uy * x + ux * y)
        if kind == "sine":
            c1, c2 = rel(0.31831 * dx, 0.5 * dy), rel(0.63503 * dx, dy)
        else:
            c1, c2 = rel(0.36497 * dx, 0.0), rel(0.68169 * dx, 0.5 * dy)
        end = rel(dx, dy)
        out.curve(c1, c2, end)
        cur = end

    s, state = 0.0, "initial"
    while True:
        left = total - s
        if state == "initial":
            if left < 0.625 * L:
                break
            quarter("sine", s, 0.25 * L, A)
            s, state = s + 0.3125 * L, "down"
        else:
            sign = -1.0 if state == "down" else 1.0
            if left < 0.8125 * L:
                quarter("cosine", s, 0.25 * L, sign * A)
                break
            quarter("cosine", s, 0.25 * L, sign * A)
            quarter("sine", s, 0.25 * L, sign * A)
            s, state = s + 0.5 * L, ("up" if state == "down" else "down")
    out.line(segments[-1][1])
    return out


_MARK = re.compile(r"mark\s*=\s*at position\s*([-+\d.]+)\s*with\s*\{\s*\\(arrow|arrowreversed)\s*\{(.*)\}\s*\}$")


def _point_along(path: P, fraction: float) -> Tuple[Point, Point]:
    """The point at ``fraction`` of a straight-segment path's length, and the direction there."""
    segments = []
    current = None
    for op in path.ops:
        if op[0] == "move":
            current = op[1]
        elif op[0] == "line" and current is not None:
            segments.append((current, op[1]))
            current = op[1]
        else:
            raise TikzReadError("markings on a curved path")
    total = sum(math.dist(a, b) for a, b in segments)
    if total <= 0:
        raise TikzReadError("markings on an empty path")
    goal = fraction * total
    for a, b in segments:
        d = math.dist(a, b)
        if goal <= d or (a, b) == segments[-1]:
            t = goal / d if d else 0.0
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
        goal -= d
    raise TikzReadError("markings")


def _markings(path: P, decoration: str, style: str) -> List[Path]:
    """``markings`` that put arrow tips along the path, each as a tiny path ending in that tip."""
    parts = split(decoration)
    if not parts or parts[0][0] != "markings":
        raise TikzReadError(f"decoration {decoration!r}")
    extras = []
    for key, value in parts[1:]:
        m = _MARK.match(f"{key}={value}" if value is not None else key)
        if not m:
            raise TikzReadError(f"marking {key}")
        (x, y), (ux, uy) = _point_along(path, float(m.group(1)))
        if m.group(2) == "arrowreversed":
            ux, uy = -ux, -uy
        tip = m.group(3).strip()
        back = 0.2   # cm: the stub the tip sits on, hidden under it once TikZ-style shortening is done
        try:
            start, end = parse_arrows("-{" + tip + "}")
        except ValueError as exc:
            raise TikzReadError(f"arrow tip {tip!r}") from exc
        if end and end[0].length is not None:
            back = end[0].length / _PT_PER_CM
        stub = P().move((x - ux * back, y - uy * back)).line((x, y))
        extras.append(Path(stub, ", ".join(part for part in (style, "-{" + tip + "}") if part), "draw"))
    return extras


def _decorate(path: P, options: str) -> Tuple[P, str, List[Path]]:
    pairs = split(options)
    keys = [k for k, _ in pairs]
    if "decorate" not in keys and "decoration" not in keys and "postaction" not in keys:
        return path, options, []
    deco = dict(pairs).get("decoration") or ""
    values = dict(split(deco))
    kept = ", ".join(k if v is None else f"{k}={v}" for k, v in pairs
                     if k not in ("decorate", "decoration", "postaction"))
    post = dict(pairs).get("postaction")
    if post is not None:
        if post.strip().strip("{}").strip() != "decorate" or "decorate" in keys:
            raise TikzReadError(f"postaction {post!r}")
        style = ", ".join(k if v is None else f"{k}={v}" for k, v in split(kept)
                          if not looks_like_arrows(k) and k not in ("arrows", "fill", "pattern", "dashed",
                                                                     "dotted", "densely dashed", "loosely dashed"))
        return path, kept, _markings(path, deco, style)
    if "decorate" not in keys:
        return path, kept, []
    if "zigzag" in values:
        amplitude = _number(values.get("amplitude") or "2.5pt")
        segment = _number(values.get("segment length") or "10pt")
        return _zigzag(path, amplitude, segment), kept, []
    if "snake" in values:
        amplitude = _number(values.get("amplitude") or "2.5pt")
        segment = _number(values.get("segment length") or "10pt")
        return _snake(path, amplitude, segment), kept, []
    raise TikzReadError(f"decoration {deco!r}")


# -- statements -------------------------------------------------------------------------------

_PATH_COMMANDS = {r"\draw": "draw", r"\fill": "fill", r"\filldraw": "filldraw", r"\path": "path",
                  r"\clip": "clip", r"\shade": "fill", r"\shadedraw": "filldraw"}


# The caption package's skip (10pt) below the caption's last line, whose depth is
# the strut's (0.3 \baselineskip at 10pt): caption baseline to table top (pt).
_CAPTION_SKIP = 10.0 + 3.6


def _bare_table(text: str) -> Scene:
    """A tool's figure that is a ``tabular`` alone: a scene holding it in one bare node.

    It may sit in a ``table`` float, ``\\centering`` and with a ``\\caption*`` above it:
    the caption is then a centred node, the caption package's skip above the table.
    """
    text = text.strip()
    caption = None
    m = re.match(r"\\begin\{table\}(\[[^\]]*\])?(.*)\\end\{table\}\s*$", text, re.S)
    if m:
        text = m.group(2).strip()
        if text.startswith("\\centering"):
            text = text[len("\\centering"):].strip()
        if text.startswith("\\caption*"):
            end = _balanced(text, len("\\caption*"), "{", "}")
            caption = text[len("\\caption*") + 1:end - 1]
            text = text[end:].strip()
    content = read_content(text)
    parts = content if isinstance(content, list) else [content]
    tables = [part for part in parts if isinstance(part, Table)]
    if len(tables) != 1 or any(isinstance(part, str) and part.strip() for part in parts):
        raise TikzReadError("not a tikzpicture")
    scene = Scene()
    if caption is None:
        scene.items.append(Node((0.0, 0.0), tables[0], "inner sep=0pt, outer sep=0pt"))
        return scene
    scene.items.append(Node((0.0, 0.0), tables[0], "inner sep=0pt, outer sep=0pt, anchor=north", "rctable"))
    scene.items.append(Node(Ref("rctable", "north", yshift=f"{_CAPTION_SKIP}pt"), caption,
                            "inner sep=0pt, outer sep=0pt, anchor=base"))
    return scene


def _apply(state: State, options: str, node: bool = False) -> State:
    try:
        return state.apply(options or "", node=node)
    except ValueError as exc:
        raise TikzReadError(f"options [{options}] ({exc})") from exc


_BOUNDING_BOX = "current bounding box"


def _node_ref(s: "_Scanner", text_nodes: Set[str]) -> Optional[Ref]:
    """``at (name.anchor)`` on a node whose size only Typst knows (text, or the picture so far).

    The node is then placed by the drawing layer, once the named node (or every
    item before it, for ``current bounding box``) has been laid out.
    """
    save = s.i
    s.skip()
    if not s.peek("("):
        return None
    text = s.group("(", ")").strip()
    shifts = {"xshift": "", "yshift": ""}
    if text.startswith("["):
        close = text.find("]")
        pairs = split(text[1:close]) if close > 0 else [("", None)]
        if any(key not in shifts or value is None for key, value in pairs):
            s.i = save
            return None
        shifts.update({key: value for key, value in pairs})
        text = text[close + 1:].strip()
    name, _, anchor = text.partition(".") if not text.startswith(_BOUNDING_BOX) else (
        _BOUNDING_BOX, "", text[len(_BOUNDING_BOX):].lstrip("."))
    if (name == _BOUNDING_BOX or name in text_nodes) and re.fullmatch(r"[a-z ]*|-?\d+(\.\d+)?", anchor):
        return Ref(name, anchor or "center", shifts["xshift"], shifts["yshift"])
    s.i = save
    return None


def from_tikz(text: str) -> Scene:
    """Read a ``tikzpicture`` written by a tool, whose style is applied already."""
    from ..style import no_styling

    with no_styling():
        return _from_tikz(text)


def _from_tikz(text: str) -> Scene:
    """The scene drawn by one ``tikzpicture`` (written by a RockCompass tool)."""
    s = _Scanner(text.strip())
    if not s.eat(r"\begin{tikzpicture}"):
        return _bare_table(text)
    scene = Scene(s.options())
    names: Dict[str, Point] = {}
    shapes: Dict[str, Optional[_Shape]] = {}
    text_nodes: Set[str] = set()
    stack: List[List[object]] = [scene.items]
    try:
        states: List[State] = [State().apply(scene.options)]
    except ValueError as exc:
        raise TikzReadError(f"picture options ({exc})") from exc
    while True:
        if s.done():
            raise TikzReadError("tikzpicture not closed")
        if s.eat(r"\end{tikzpicture}"):
            break
        if s.eat(r"\begin{scope}"):
            scope = Scope(s.options())
            stack[-1].append(scope)
            stack.append(scope.items)
            states.append(_apply(states[-1], scope.options))
            continue
        if s.eat(r"\end{scope}"):
            if len(stack) == 1:
                raise TikzReadError("\\end{scope} without \\begin{scope}")
            stack.pop()
            states.pop()
            continue
        word = s.word()
        if word in _PATH_COMMANDS:
            command = _PATH_COMMANDS[word]
            options = s.options()
            reader = _PathReader(s, names, shapes, _apply(states[-1], options))
            reader.steps = {k: v for k, v in split(options) if k in ("step", "xstep", "ystep") and v}
            reader.read()
            path, options, extras = _decorate(reader.path, options)
            if word == r"\shade" or word == r"\shadedraw":
                raise TikzReadError("shading")
            if path.ops:
                if command == "clip":
                    stack[-1].append(Path(path, options, "clip"))
                else:
                    stack[-1].append(Path(path, options, command))
            stack[-1].extend(extras)
            inherited = _node_inherited(options)
            for at, content, node_options, name in reader.nodes:
                merged = ", ".join(part for part in (inherited, node_options) if part)
                stack[-1].append(Node(at, read_content(content), merged, name))
        elif word == r"\node":
            options = s.options()
            name = s.group("(", ")") if s.peek("(") else None
            at: Union[Point, Ref] = (0.0, 0.0)
            if s.eat("at"):
                at = _node_ref(s, text_nodes) or _PathReader(s, names, shapes, states[-1])._coordinate()
            content = s.group("{", "}")
            if not s.eat(";"):
                raise TikzReadError("\\node without ';'")
            port = port_of(split(options))
            if port is not None:
                if isinstance(at, Ref) or content.strip():
                    raise TikzReadError("logic gate placed on a text node, or with text")
                center = states[-1].point(at[0], at[1])
                if name:
                    names[name] = at
                    shapes[name] = _PortShape(port, center)
                for item in port.items(center, _picture_point(states[-1]), split(options)):
                    if isinstance(item, Node):
                        item.content = read_content(item.content)
                    stack[-1].append(item)
                continue
            if name and isinstance(at, Ref):
                text_nodes.add(name)
            elif name:
                names[name] = at
                shapes[name] = _node_shape(_apply(states[-1], options, node=True), at, content)
                if shapes[name] is None and content.strip():
                    text_nodes.add(name)
            stack[-1].append(Node(at, read_content(content), options, name))
        elif word == r"\coordinate":
            s.options()
            name = s.group("(", ")")
            if not s.eat("at"):
                raise TikzReadError("\\coordinate without 'at'")
            names[name] = _PathReader(s, names, shapes, states[-1])._coordinate()
            shapes.pop(name, None)
            s.eat(";")
        elif word == r"\colorlet":
            color_name, expression = s.group("{", "}"), s.group("{", "}")
            scene.colors.append((color_name, expression))
            try:
                for state in states:
                    state.colors[color_name] = mix(expression, state.colors)
            except ValueError as error:
                raise TikzReadError(f"colour {expression!r} ({error})") from None
        elif word == r"\tikzset":
            body = s.group("{", "}")
            scene.options = f"{scene.options}, {body}" if scene.options else body
            states = [_apply(state, body) for state in states]
        else:
            raise TikzReadError(f"command {word!r}")
    if len(stack) != 1:
        raise TikzReadError("scope not closed")
    return scene


# -- node text: inline pictures and tables ------------------------------------------------

def _balanced(text: str, i: int, open_: str, close: str) -> int:
    """Index just past the group that opens at ``text[i]``."""
    s = _Scanner(text)
    s.i = i
    s.group(open_, close)
    return s.i


def _statement_end(text: str, i: int) -> int:
    """Index just past the ``;`` that ends a TikZ statement starting at ``i`` (groups respected)."""
    depth = 0
    while i < len(text):
        ch = text[i]
        if ch == "\\":
            i += 2
            continue
        if ch in "{[(":
            depth += 1
        elif ch in "}])":
            depth -= 1
        elif ch == ";" and depth == 0:
            return i + 1
        i += 1
    raise TikzReadError("\\tikz without ';'")


def _inline_picture(options: str, body: str) -> Scene:
    pairs = split(options)
    baseline = None
    kept = []
    for key, value in pairs:
        if key == "baseline":
            baseline = value if value is not None else "0pt"
        else:
            kept.append(key if value is None else f"{key}={value}")
    scene = from_tikz("\\begin{tikzpicture}[" + ", ".join(kept) + "]" + body + "\\end{tikzpicture}")
    scene.baseline = baseline
    return scene


def _split_top(text: str, sep: str) -> List[str]:
    """Split at ``sep`` (``&`` or ``\\\\``) outside groups."""
    parts, depth, start, i = [], 0, 0, 0
    while i < len(text):
        ch = text[i]
        if text.startswith("\\begin{", i):
            depth += 1
            i += 6
            continue
        if text.startswith("\\end{", i):
            depth -= 1
            i += 4
            continue
        if ch == "\\":
            if sep == "\\\\" and depth == 0 and text.startswith("\\\\", i):
                parts.append(text[start:i])
                i += 2
                if i < len(text) and text[i] == "[":
                    i = text.index("]", i) + 1
                start = i
                continue
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        elif ch == sep and depth == 0:
            parts.append(text[start:i])
            start = i + 1
        i += 1
    parts.append(text[start:])
    return parts


_RULE = re.compile(r"^\s*\\(hline|toprule|midrule|bottomrule|cline\s*\{[^}]*\}|noalign\s*\{\s*\\vspace\s*\{([^}]*)\}\s*\}"
                   r"|noalign\s*\{\s*\\vskip\s*([^}]*)\})\s*")


_LINES = re.compile(r"\\arrayrulecolor\{([^{}]+)\}|\\setlength\{\\(arrayrulewidth|lightrulewidth|heavyrulewidth)\}\{([\d.]+)pt\}")


def _tabular(spec: str, body: str, stretch: float, valign: str) -> Table:
    table = Table(spec, arraystretch=stretch, valign=valign)
    for raw in _split_top(body, "\\\\"):
        row = raw
        while True:
            m = _RULE.match(row)
            if not m:
                break
            name = m.group(1)
            if name.startswith("noalign"):
                table.rows.append("vspace{" + (m.group(2) or m.group(3) or "0pt").strip() + "}")
            else:
                table.rows.append(name.split("{")[0].strip())
            row = row[m.end():]
        if not row.strip():
            continue
        cells: List[object] = []
        for cell in _split_top(row, "&"):
            text = cell.strip()
            m = re.match(r"^\\multicolumn\s*\{(\d+)\}", text)
            if m:
                i = m.end()
                spec_end = _balanced(text, i, "{", "}")
                col_spec = text[i + 1:spec_end - 1]
                body_end = _balanced(text, spec_end, "{", "}")
                content = read_content(text[spec_end + 1:body_end - 1], stretch)
                cells.append(Cell(content, int(m.group(1)), col_spec))
            else:
                cells.append(Cell(read_content(text, stretch)))
        table.rows.append(cells)
    return table


def read_content(text: str, stretch: float = 1.0):
    """Node text with ``\\tikz`` pictures and ``tabular`` environments read into scenes and tables.

    Plain text comes back unchanged (a string); otherwise a list of strings,
    :class:`Scene` and :class:`Table` items, in order. ``stretch`` is the
    ``\\arraystretch`` in force (a tabular in a tabular cell keeps its own).
    """
    if "\\tikz" not in text and "\\begin{tabular}" not in text:
        return text
    parts: List[object] = []
    rules: Dict[str, Any] = {}
    i = start = 0
    while i < len(text):
        if text.startswith("\\renewcommand{\\arraystretch}", i):
            j = i + len("\\renewcommand{\\arraystretch}")
            end = _balanced(text, j, "{", "}")
            stretch = float(text[j + 1:end - 1])
            if text[start:i]:
                parts.append(text[start:i])
            i = start = end
            continue
        lines = _LINES.match(text, i)
        if lines:                                                          # the colour and the width of the rules
            if text[start:i]:
                parts.append(text[start:i])
            if lines[1]:
                rules["rule_color"] = lines[1]
            elif lines[2] == "arrayrulewidth":
                rules["rule_width"] = float(lines[3])
            i = start = lines.end()
            continue
        if text.startswith("\\tikz", i) and not text[i + 5:i + 6].isalpha():
            if text[start:i]:
                parts.append(text[start:i])
            j = i + 5
            s = _Scanner(text)
            s.i = j
            options = s.options()
            s.skip()
            if s.peek("{"):
                body = s.group("{", "}")
                end = s.i
            else:
                end = _statement_end(text, s.i)
                body = text[s.i:end]
            parts.append(_inline_picture(options, body))
            i = start = end
            continue
        if text.startswith("\\begin{tabular}", i):
            if text[start:i]:
                parts.append(text[start:i])
            j = i + len("\\begin{tabular}")
            valign = ""
            if text[j:j + 1] == "[":
                k = text.index("]", j)
                valign, j = text[j + 1:k], k + 1
            end_spec = _balanced(text, j, "{", "}")
            spec = text[j + 1:end_spec - 1]
            close = _find_end(text, end_spec)
            table = _tabular(spec, text[end_spec:close], stretch, valign)
            for name, value in rules.items():
                setattr(table, name, value)
            parts.append(table)
            i = start = close + len("\\end{tabular}")
            continue
        if text[i] == "\\":
            i += 2
            continue
        i += 1
    if text[start:]:
        parts.append(text[start:])
    return parts


def _find_end(text: str, i: int) -> int:
    depth = 1
    pattern = re.compile(r"\\(begin|end)\{tabular\}")
    for m in pattern.finditer(text, i):
        depth += 1 if m.group(1) == "begin" else -1
        if depth == 0:
            return m.start()
    raise TikzReadError("tabular not closed")
