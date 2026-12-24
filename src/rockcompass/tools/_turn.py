"""A finished figure drawn the other way round: mirrored, upside down, or turned a quarter.

The points move and the texts stay upright: an anchor follows its point, and
the lines of one text keep their order. Works on the simple TikZ that the
apparatus and installation tools write (points, circles, ellipses,
rectangles, nodes).
"""

import re
from contextlib import contextmanager
from typing import Any, Dict, Iterator, List, Sequence, Tuple

from ..drafting.scales import physical
from ..style import _STYLING, Parts, Style, current

#: Where a point (x, y) goes, as the matrix ((a, b), (c, d)).
WAYS: Dict[str, Tuple[Tuple[int, int], Tuple[int, int]]] = {
    "mirror": ((-1, 0), (0, 1)),
    "up": ((1, 0), (0, -1)),
    "quarter": ((0, -1), (-1, 0)),                  # what was on the left is at the top, what was at the top on the left
}
_NUMBER = r"-?\d+(?:\.\d+)?"
_POINT = re.compile(rf"\(({_NUMBER}),({_NUMBER})\)")
_ELLIPSE = re.compile(rf"ellipse \(({_NUMBER}) and ({_NUMBER})\)")
_NODE = re.compile(rf"^(\\node\[)(.*?)(\] at )\(({_NUMBER}),({_NUMBER})\)( \{{.*)$", re.S)
_ANCHOR = re.compile(r"anchor=([a-z ]+)")
_NAMES = {(0, 0): "center", (0, 1): "north", (0, -1): "south", (1, 0): "east", (-1, 0): "west",
          (1, 1): "north east", (-1, 1): "north west", (1, -1): "south east", (-1, -1): "south west"}
_VECTORS = {name: v for v, name in _NAMES.items()}
#: Lines of a text further apart than this are separate labels.
_STACK = 0.8


def _write(x: float) -> str:
    text = f"{x:.3f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


def turned(tikz: str, way: str, moved: Sequence[Any] = ()) -> str:
    """The figure drawn the other way; ``way`` is a key of :data:`WAYS`.

    ``moved``: the box and the shift of each text that the style moved. It is turned from the place it had, then moved.
    """
    (a, b), (c, d) = WAYS[way]

    def move(x: float, y: float) -> Tuple[float, float]:
        return a * x + b * y, c * x + d * y

    def anchor(name: str, rotated: bool) -> str:
        if name not in _VECTORS:
            return name
        u, v = _VECTORS[name]
        if rotated:                                  # the anchor of a text written upwards turns with it
            u, v = -v, u
        p, q = a * u + b * v, c * u + d * v
        if rotated:
            p, q = q, -p
        return _NAMES[(p, q)]

    waiting = list(moved)

    def shift(m: re.Match) -> Tuple[float, float]:
        """How far the style moved this text."""
        x, y, found = float(m.group(4)), float(m.group(5)), _ANCHOR.search(m.group(2))
        u, v = _VECTORS.get(found.group(1).strip() if found else "center", (0, 0))
        for k, (q, by) in enumerate(waiting):
            q = q.grow(physical(0.02))                       # recorded a little smaller than the text
            if "rotate" in m.group(2):
                here = q.x0 - 0.06 <= x <= q.x1 + 0.06 and q.y0 - 0.06 <= y <= q.y1 + 0.06
            else:
                here = abs(x - (q.x0 + q.x1 + u * (q.x1 - q.x0)) / 2) < 0.006 and abs(y - (q.y0 + q.y1 + v * (q.y1 - q.y0)) / 2) < 0.006
            if here:
                del waiting[k]
                return physical(by[0] / 10), physical(by[1] / 10)
        return 0.0, 0.0

    out: List[str] = []
    stack: List[Tuple[re.Match, float, float, Tuple[float, float]]] = []        # a node, the place it had, how far it was moved

    def flush() -> None:
        if not stack:
            return
        xs, ys = [q[1] for q in stack], [q[2] for q in stack]
        found = _ANCHOR.search(stack[0][0].group(2))
        rotated = "rotate=90" in stack[0][0].group(2)
        name = anchor(found.group(1).strip(), rotated) if found else "center"
        x0, y0 = move(xs[0], (ys[0] + ys[-1]) / 2)
        for (m, _, y, by) in stack:
            dx, dy = move(*by)
            if way == "mirror":
                place = (-xs[0], y)
            elif way == "up":
                place = (xs[0], y - (ys[0] + ys[-1]))
            else:
                drop = y - ys[0] if "north" in name else y - ys[-1] if "south" in name else y - (ys[0] + ys[-1]) / 2
                place = (x0, y0 + drop)
            options = _ANCHOR.sub(f"anchor={name}", m.group(2), count=1)
            out.append(f"{m.group(1)}{options}{m.group(3)}({_write(place[0] + dx)},{_write(place[1] + dy)}){m.group(6)}")
        stack.clear()

    for line in tikz.split("\n"):
        node = _NODE.match(line)
        if node:
            by = shift(node)
            x, y = float(node.group(4)) - by[0], float(node.group(5)) - by[1]
            last = stack[-1] if stack else None
            if last and not (abs(last[1] - x) < 1e-6 and 0 < last[2] - y < _STACK and "rotate" not in node.group(2)
                             and _ANCHOR.findall(last[0].group(2)) == _ANCHOR.findall(node.group(2))):
                flush()
            stack.append((node, x, y, by))
            continue
        flush()
        line = _POINT.sub(lambda m: "({},{})".format(*map(_write, move(float(m.group(1)), float(m.group(2))))), line)
        if way == "quarter":
            line = _ELLIPSE.sub(r"ellipse (\2 and \1)", line)
        out.append(line)
    flush()
    return "\n".join(out)


#: Where a side of the page is found before the figure is turned.
_SIDES = {
    "mirror": {"left": "right", "right": "left"},
    "up": {"above": "below", "below": "above"},
    "quarter": {"left": "above", "above": "left", "right": "below", "below": "right"},
}


class _Moved(List[Any]):
    """The boxes of the texts that the style moves, and how far each one is moved."""

    def __init__(self, boxes: Sequence[Any]) -> None:
        super().__init__(boxes)
        self.shifts: List[Tuple[Any, Tuple[float, float]]] = []

    def append(self, box: Any) -> None:
        super().append(box)
        by = current(kind="text").get("label_shift")
        if by:
            self.shifts.append((box, by))


@contextmanager
def facing(way: str = "") -> Iterator[None]:
    """Draw a figure that is going to be turned: the sides and the shifts of the style stay those of the page."""
    active = _STYLING.get()
    if active is None or not way or not active.style.looks:
        yield
        return
    (a, b), (c, d) = WAYS[way]                          # each way undoes itself
    kept, cache = active.style, active._cache
    looks = {}
    for name, look in kept.looks.items():
        look = dict(look)
        if "label_position" in look:
            words = [_SIDES[way].get(w, w) for w in look["label_position"].split()]
            look["label_position"] = " ".join(sorted(words, key=lambda w: w in ("left", "right")))
        if "label_shift" in look:
            x, y = look["label_shift"]
            look["label_shift"] = (a * x + b * y, c * x + d * y)
        looks[name] = look
    active.style, active._cache = Style(looks), {}
    if not isinstance(active.moved, _Moved):
        active.moved = _Moved(active.moved)
    active.style.asked, active.style.lists = kept.asked, kept.lists
    try:
        yield
    finally:
        active.style, active._cache = kept, cache


def turn(sk: Any, way: str) -> None:
    """Turn what a sketch has drawn so far; what it draws next (data, results, title) keeps its place."""
    for action in sk._later:
        action()
    sk._later = []
    active = _STYLING.get()
    lines, font = turned("\n".join(sk.commands), way, getattr(active.moved, "shifts", ()) if active else ()).split("\n"), getattr(sk.commands, "font", "")
    sk.commands = Parts()
    sk.commands.font = font
    for line in lines:
        sk.commands.plain(line)                         # styled already
    (a, b), (c, d) = WAYS[way]

    def move(p: Tuple[float, float]) -> Tuple[float, float]:
        return a * p[0] + b * p[1], c * p[0] + d * p[1]

    def box(q: Any) -> Any:
        (x0, y0), (x1, y1) = move((q.x0, q.y0)), move((q.x1, q.y1))
        return type(q)(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))

    sk.segments = [(move(p), move(q)) for p, q in sk.segments]
    sk.extent = [box(q) for q in sk.extent]
    sk.soft = [box(q) for q in sk.soft]
    sk.tints = [(box(q), tint) for q, tint in sk.tints]
    sk.texts, sk.labels = type(sk.texts)(), []
    for line in sk.commands:
        node = _NODE.match(line)
        if not node:
            continue
        options, body = node.group(2), node.group(6).strip()[1:].rsplit("}", 1)[0]
        anchor, font = _ANCHOR.search(options), re.search(r"font=\{?((?:\\[A-Za-z]+|\{[\d.]+\})+)", options)
        place = sk._box((float(node.group(4)), float(node.group(5))), body, anchor.group(1).strip() if anchor else "center",
                        font.group(1) if font else "\\small", 90.0 if "rotate=90" in options else 0.0)
        sk.texts.append(place)
        if "fill=none" not in options:
            sk.labels.append((body, place.grow(-0.02)))
