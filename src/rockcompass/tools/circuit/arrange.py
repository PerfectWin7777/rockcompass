"""Places the components of a circuit given without coordinates.

``series`` lists what a loop meets, source first::

    [{"component": "battery"}, {"component": "resistor"},
     {"parallel": [{"component": "lamp"}, {"series": [..., ...]}]}]

The source stands on the left, its + pole on top; the others follow along the
top, down the right side and back along the bottom. Branches in parallel stand
side by side on the right; a group met earlier is drawn as a ladder on the way.
"""

from typing import Any, Dict, List, Mapping, Tuple

from .._physics import label_size

SOURCES = ("battery", "cell", "ac_generator", "square_generator", "current_source")
Point = Tuple[float, float]


def _kind(item: Any) -> str:
    if isinstance(item, Mapping):
        for kind in ("parallel", "series"):
            if kind in item:
                extra = set(item) - {kind}
                if extra:
                    raise ValueError(f"series: a '{kind}' group holds nothing else (found '{sorted(extra)[0]}')")
                if not isinstance(item[kind], (list, tuple)) or not item[kind]:
                    raise ValueError(f"series: '{kind}' is a list of components")
                return kind
        for name in ("from_node", "to_node"):
            if name in item:
                raise ValueError(f"series: '{name}' is not needed, the place in the list says what is joined to what")
        return "component"
    if isinstance(item, (list, tuple)):
        raise ValueError('series: write a group as {"parallel": [...]} or {"series": [...]}')
    raise ValueError(f"series: {item!r} is not a component; write {{\"component\": \"resistor\", \"label\": \"R\"}}")


def _simple(item: Any) -> Any:
    """The same group without groups of its own kind inside, and without groups of one."""
    kind = _kind(item)
    if kind == "component":
        return item
    parts: List[Any] = []
    for x in map(_simple, item[kind]):
        parts += x[kind] if _kind(x) == kind else [x]
    return {kind: parts} if len(parts) > 1 else parts[0]


def _text(item: Mapping) -> float:
    """Room (cm) for the name and the value beside a component."""
    from .solve import UNITS

    name, value = str(item.get("label") or ""), str(item.get("value") or "")
    if item.get("quantity") is not None:
        value = str(item["quantity"]) + "xk" + ("\\Omega" if UNITS.get(str(item.get("component"))) == "ohm" else "V")
    if item.get("internal_resistance"):
        value += f", r = {item['internal_resistance']} \\Omega"
    text = f"{name} = {value}" if name and value else name or value
    return label_size(f"${text}$", "\\normalsize")[0] if text else 0.0


def _name(item: Any) -> float:
    return label_size(f"${item if isinstance(item, str) else dict(item).get('label', 'u')}$", "\\normalsize")[0] if item else 0.0


class _Board:
    def __init__(self) -> None:
        self.nodes: Dict[Point, str] = {}
        self.branches: List[Dict[str, Any]] = []
        self.dots: List[str] = []

    def node(self, p: Point) -> str:
        key = (round(p[0], 3), round(p[1], 3))
        if key not in self.nodes:
            n = len(self.nodes)
            self.nodes[key] = chr(65 + n) if n < 26 else f"N{n + 1}"
        return self.nodes[key]

    def join(self, a: Point, b: Point, item: Any = None) -> None:
        if abs(a[0] - b[0]) < 1e-6 and abs(a[1] - b[1]) < 1e-6:
            return
        self.branches.append(dict(item or {}, from_node=self.node(a), to_node=self.node(b)))

    # -- sizes: (along the way, across it) ----------------------------------------------
    def size(self, item: Any, upright: bool) -> Tuple[float, float]:
        kind = _kind(item)
        if kind == "component":
            if upright:
                return 2.6, 1.0 + _text(item) + (0.75 + _name(item["voltage"]) if item.get("voltage") else 0.35)
            return max(2.6, _text(item) + 0.9, 3.2 if item.get("current") else 0.0), 1.9
        parts = [self.size(x, upright) for x in item[kind]]
        if kind == "series":
            return sum(p[0] for p in parts), max(p[1] for p in parts)
        long = max(p[0] for p in parts)
        return long + 0.9, sum(p[1] for p in parts)

    # -- drawing from p to q ------------------------------------------------------------
    def draw(self, item: Any, p: Point, q: Point) -> None:
        """Between two points of a vertical (branches to the right) or of a horizontal (branches outside the loop)."""
        kind = _kind(item)
        upright = abs(p[0] - q[0]) < 1e-6
        if kind == "component":
            self.join(p, q, item)
        elif kind == "series":
            sizes = [self.size(x, upright)[0] for x in item["series"]]
            total, run, at = sum(sizes), 0.0, p
            for x, s in zip(item["series"], sizes):
                run += s
                f = run / total
                to = (p[0] + f * (q[0] - p[0]), p[1] + f * (q[1] - p[1]))
                self.draw(x, at, to)
                at = to
        elif upright:
            a, b = (p[0], p[1] - 0.45), (q[0], q[1] + 0.45)             # leads that keep two groups apart
            self.join(p, a)
            self.join(b, q)
            self.rungs(item["parallel"], a, b)
        else:
            way = 1.0 if q[0] > p[0] else -1.0
            a, b = (p[0] + 0.45 * way, p[1]), (q[0] - 0.45 * way, q[1])
            self.join(p, a)
            self.join(b, q)
            y = 0.0
            rows = item["parallel"]
            for k, x in enumerate(rows):
                self.draw(x, (a[0], a[1] + y), (b[0], b[1] + y))
                if k + 1 < len(rows):
                    step = way * self.size(x, False)[1]                # above on the way out, below on the way back
                    for c in (a, b):
                        self.join((c[0], c[1] + y), (c[0], c[1] + y + step))
                        self.dots.append(self.node((c[0], c[1] + y)))
                    y += step

    def rungs(self, items: List[Any], p: Point, q: Point) -> None:
        x = p[0]
        for k, item in enumerate(items):
            self.draw(item, (x, p[1]), (x, q[1]))
            if k + 1 < len(items):
                step = max(self.size(item, True)[1], 1.8)
                for y in (p[1], q[1]):
                    self.join((x, y), (x + step, y))
                    self.dots.append(self.node((x, y)))
                x += step


def arrange(series: Any) -> Dict[str, Any]:
    """The nodes, branches and junction dots of a circuit given as a list of what a loop meets."""
    if isinstance(series, Mapping):
        series = [series]
    if not isinstance(series, (list, tuple)) or len(series) < 2:
        raise ValueError("series: a loop needs at least two components, the source first")
    items = []
    for x in map(_simple, series):
        items += x["series"] if _kind(x) == "series" else [x]
    kinds = [_kind(x) for x in items]
    start = next((k for k, x in enumerate(items) if kinds[k] == "component" and x.get("component") in SOURCES), 0)
    items = items[start:] + items[:start]
    kinds = kinds[start:] + kinds[:start]
    source, rest = items[0], items[1:]
    groups = [k for k, kind in enumerate(kinds[1:]) if kind == "parallel"]
    if groups:
        turn = groups[-1]
        top, right, bottom = rest[:turn], rest[turn], rest[turn + 1:]
    else:
        up = len(rest) // 2
        top, right, bottom = rest[:up], rest[up], rest[up + 1:]
    board = _Board()
    high = max(3.0, board.size(source, True)[0], board.size(right, True)[0] - (0.9 if _kind(right) == "parallel" else 0.0))
    wide = max(3.2, *(sum(board.size(x, False)[0] for x in row) for row in (top, bottom)))
    corner = {"a": (0.0, 0.0), "b": (0.0, high), "c": (wide, high), "d": (wide, 0.0)}
    board.draw(source, corner["a"], corner["b"])
    for row, p, q in ((top, "b", "c"), ([right], "c", "d"), (bottom, "d", "a")):
        if row == [right] and _kind(right) == "parallel":                # its rails are those of the loop
            board.rungs(right["parallel"], corner[p], corner[q])
        elif row:
            board.draw({"series": row}, corner[p], corner[q])
        else:
            board.join(corner[p], corner[q])
    return {"nodes": [{"id": name, "coords": list(p)} for p, name in board.nodes.items()], "branches": board.branches,
            "junction_dots": list(dict.fromkeys(board.dots))}
