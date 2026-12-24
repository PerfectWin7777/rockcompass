"""The ``circuit`` tool's diagrams as scenes, for the Typst engine.

The LaTeX engine keeps circuitikz. Typst gets the same diagram from the
component outlines in :mod:`.shapes`, turned and placed along each branch, with
circuitikz's rules for where a component's name, its current arrow and its
voltage arrow go (measured from circuitikz's output, written here anew).
"""

import math
from typing import List, Sequence, Tuple

from ...render.escape import math_label, safe_math
from ...scene import P, Scene
from ...style import ordered, part, symbol_name, wanted
from .schema import Branch, CircuitSpec
from .shapes import AMERICAN, COMPONENTS

PT = 2.54 / 72.27            # centimetres per TeX point
LABEL_SPACE = 0.75 * 4.30554  # circuitikz's label space, .75ex, in points
ROOT = 2.489                  # where a voltage arrow starts measuring from the wire's end, in points
#: The current arrow: back corners and point, along the wire (points).
ARROW_BACK, ARROW_TIP, ARROW_HALF = -1.743, 2.489, 1.992

Point = Tuple[float, float]


def _anchor_for_current(direction: int) -> str:
    """Where a current's name hangs from its arrow, by the branch's direction (degrees)."""
    if 4 < direction < 86:
        return "south east"
    if 85 < direction < 95:
        return "east"
    if 94 < direction < 176:
        return "north east"
    if 175 < direction < 185:
        return "north"
    if 184 < direction < 266:
        return "north west"
    if 265 < direction < 275:
        return "west"
    if 274 < direction < 356:
        return "south west"
    return "south"


#: How far a voltage label's measured middle (a 2pt rule) lies beyond its anchor point:
#: half the rule, the node's inner sep (.3333em) and its outer sep (0.2pt).
_VOLTAGE_LABEL_INSET = 1.0 + 3.33333 + 0.2


def _anchor_for_voltage(direction: int, below: bool) -> str:
    """Where a voltage's name hangs from its point, by the branch's direction (degrees)."""
    sectors = ((4, 86, "north west", "south east"), (85, 95, "west", "east"), (94, 176, "south west", "north east"),
               (175, 185, "south", "north"), (184, 266, "south east", "north west"), (265, 275, "east", "west"),
               (274, 356, "north east", "south west"))
    for low, high, under, over in sectors:
        if low < direction < high:
            return under if below else over
    return "north" if below else "south"


def element_names(branch: Branch) -> Tuple[str, ...]:
    """The kind of a component, and its own name: ``("resistor", "R_1")``."""
    if branch.component == "wire":
        return ("wires",)
    own = symbol_name(f"${safe_math(branch.label)}$") if branch.label else ""
    kind = branch.component
    group = ("switch",) if kind.startswith("switch") else ("generator",) if kind in ("battery", "cell") else ()
    return (*group, kind, own) if own and own != kind else (*group, kind)


class _Branch:
    """One branch: its ends (cm), direction and the frame along it."""

    def __init__(self, a: Point, b: Point) -> None:
        self.a, self.b = a, b
        dx, dy = b[0] - a[0], b[1] - a[1]
        self.length = math.hypot(dx, dy) / PT                 # points
        self.angle = math.degrees(math.atan2(dy, dx)) % 360
        self.u = (dx / (self.length * PT), dy / (self.length * PT))
        self.n = (-self.u[1], self.u[0])
        self.mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)

    def at(self, along: float, across: float = 0.0) -> Point:
        """The point ``along`` the branch from its middle and ``across`` to its left (points)."""
        return (self.mid[0] + (along * self.u[0] + across * self.n[0]) * PT,
                self.mid[1] + (along * self.u[1] + across * self.n[1]) * PT)


def _path(branch: _Branch, ops: Sequence[tuple]) -> P:
    path = P()
    for op in ops:
        kind = op[0]
        if kind == "z":
            path.close()
        elif kind == "m":
            path.move(branch.at(*op[1]))
        elif kind == "l":
            path.line(branch.at(*op[1]))
        else:
            path.curve(branch.at(*op[1]), branch.at(*op[2]), branch.at(*op[3]))
    return path


class CircuitScene:
    def __init__(self, spec: CircuitSpec) -> None:
        self.spec = spec
        self.scene = Scene()
        self.points = {node.id: (float(node.coords[0]), float(node.coords[1])) for node in spec.nodes}

    def build(self) -> Scene:
        from .tool import GENERATORS, RECEIVERS, channel_style, wiper_path

        spec, scene = self.spec, self.scene
        with scene.scope(f"scale={spec.config.scale:g}, transform shape"):
            for branch in spec.branches:
                self._branch(branch, branch.component in RECEIVERS, branch.component in GENERATORS)
                if branch.wiper:
                    with part(*element_names(branch)), part("wiper"):
                        scene.line(wiper_path(spec, branch), "-{Stealth[length=2mm, width=1.5mm]}")
            for node_id in spec.junction_dots:
                with part("junctions", f"node_{node_id}"):
                    scene.circle(self.points[node_id], 1.593 * PT, "draw=black, fill=black", "filldraw")
            for marker in spec.special_markers:
                at = self.points[marker.at_node]
                if marker.marker_type == "ground":
                    with part("ground"):
                        self._ground(at)
                else:
                    colour, channel = channel_style(spec, marker)
                    with part("oscilloscope", f"channel_{channel}"):
                        scene.node(at, f"\\textbf{{Y$_{channel}$}}", f"above=6pt, color={colour}")
                        scene.draw(P().move(at).line((at[0], at[1] + 0.4)), f"{colour}, ->, thick")
            for label in spec.node_labels:
                text = safe_math(label.label)
                if text:
                    with part("node_labels"):
                        scene.node(self.points[label.node_id], f"${text}$", label.position)
            with part("results"):
                for x, y, text in self._results(getattr(spec, "results_texts", [])):
                    scene.node((x, y), text, "anchor=north")
            if getattr(spec, "title_text", None):
                x, y, text = spec.title_text
                with part("title"):
                    scene.node((x, y), text, "anchor=south")
        return scene

    # -- pieces ----------------------------------------------------------------------------
    @staticmethod
    def _results(rows: Sequence[Tuple[float, float, str]]) -> List[Tuple[float, float, str]]:
        """The lines under the diagram: the values that the style chooses, each with its own name and colour."""
        from .._physics import Sketch

        if not rows or not wanted("results"):
            return []
        written = [text.split("\\quad ") for _, _, text in rows]
        chosen = iter([t for t in (Sketch.item(t) for t in ordered("results", [t for row in written for t in row])) if t])
        lines = [[t for _, t in zip(row, chosen)] for row in written]
        return [(x, y, "\\quad ".join(line)) for (x, y, _), line in zip(rows, lines) if line]

    def _ground(self, at: Point) -> None:
        x, y = at
        self.scene.line([at, (x, y - 11.95 * PT)])
        path = P()
        for depth, half in ((11.95, 5.975), (13.941, 3.983), (15.933, 2.489)):
            path.move((x - half * PT, y - depth * PT)).line((x + half * PT, y - depth * PT))
        self.scene.draw(path, "line width=0.8pt")

    def _branch(self, branch: Branch, receiver: bool, generator: bool) -> None:
        scene = self.scene
        shape = COMPONENTS[branch.component]
        if self.spec.config.symbols == "american":
            shape = AMERICAN.get(branch.component, shape)
        line = _Branch(self.points[branch.from_node], self.points[branch.to_node])
        half = shape["half"]
        # The wire up to the component and on from it, then the component itself.
        if half > 0:
            with part("wires"):
                scene.draw(P().move(line.a).line(line.at(-half)).move(line.at(half)).line(line.b))
        else:
            with part("wires"):
                scene.line([line.a, line.b])
        with part(*element_names(branch)):
            for kind, width, ops in shape["shapes"]:
                path = _path(line, ops)
                if kind == "fill":
                    scene.fill(path, "black")
                else:
                    scene.draw(path, f"line width={width:g}pt")
            if shape["text"]:
                with part("letter"):
                    scene.node(line.mid, shape["text"], "anchor=center")
        if branch.voltage and safe_math(branch.voltage.label) and shape["voltage"]:
            forward = branch.voltage.direction == "forward"
            if receiver:
                forward = not forward
            with part("voltages", symbol_name(f"${safe_math(branch.voltage.label)}$")):
                self._voltage(line, shape, forward, math_label(branch.voltage.label))
        if branch.current and safe_math(branch.current.label):
            with part("currents", symbol_name(f"${safe_math(branch.current.label)}$")):
                self._current(line, half, branch.current.direction == "forward", math_label(branch.current.label))
        name, value = safe_math(branch.label), safe_math(branch.value)
        if name or value:
            text = f"${name} = {value}$" if name and value else f"${name or value}$"
            from .tool import name_below

            if name_below(self.spec, branch):
                line = _Branch(line.b, line.a)
            with part(*element_names(branch)):
                self._label(line, shape["label"], text)

    def _voltage(self, line: _Branch, part: dict, forward: bool, text: str) -> None:
        """circuitikz's straight voltage arrow beside the component, and its name."""
        v = part["voltage"]
        if "span" in v:
            far = v["span"]
        else:
            # From near the wire's end, a share of the way to the component.
            far = line.length / 2 - ROOT - v["from_node"] * (line.length / 2 - part["half"] - ROOT)
        start, end = (-far, far) if forward else (far, -far)
        scene = self.scene
        scene.line([line.at(start, v["y"]), line.at(end, v["y"])])
        sign = 1 if end > start else -1
        self._arrow(line, end, v["y"], sign)
        # The name hangs from a point beside the arrow, by the side that faces it.
        below = v["y"] < 0
        reach = abs(v["label"]) - _VOLTAGE_LABEL_INSET
        scene.node(line.at(0, -reach if below else reach), text,
                   f"anchor={_anchor_for_voltage(round(line.angle), below)}")

    def _current(self, line: _Branch, half: float, forward: bool, text: str) -> None:
        """The current arrow on the wire after the component (before it, going back), and its name."""
        if half <= 0:
            at = 0.0
        elif forward:
            at = (half + line.length / 2) / 2
        else:
            at = -(half + line.length / 2) / 2
        sign = 1 if forward else -1
        self._arrow(line, at + sign * ARROW_TIP, 0.0, sign)
        anchor = _anchor_for_current(round(line.angle))
        self.scene.node(line.at(at), text, f"anchor={anchor}")

    def _arrow(self, line: _Branch, tip: float, across: float, sign: int) -> None:
        """circuitikz's small current arrow, its point ``tip`` along the line, pointing ``sign``."""
        back = tip - sign * (ARROW_TIP - ARROW_BACK)
        path = P.poly([line.at(back, across - ARROW_HALF), line.at(tip, across),
                       line.at(back, across + ARROW_HALF)], closed=True)
        self.scene.filldraw(path, "draw=black, fill=black")

    def _label(self, line: _Branch, distance: float, text: str) -> None:
        """The component's name, placed as circuitikz's straight labels are."""
        theta = round(line.angle)
        if theta % 90:                      # a slanted branch: its name is written along it
            turn = (theta + 90) % 180 - 90
            side = "south" if (theta - turn) % 360 == 0 else "north"
            self.scene.node(line.at(0, distance), text, f"anchor={side}, rotate={turn}, inner sep=1pt")
            return
        labanc = (theta - 90) % 360
        m = theta % 180
        if m > 135:
            m -= 180
        at = line.at(0, distance)
        if 84 < m < 96:
            anchor = "mid west" if theta > 180 else "mid east"
        elif -6 < m < 6:
            if labanc < 90 or labanc > 180:
                rad = math.radians(-labanc)
                at = (at[0] + LABEL_SPACE * PT * math.cos(rad), at[1] + LABEL_SPACE * PT * math.sin(rad))
                anchor = "base"
            else:
                anchor = "north"
        else:
            anchor = f"{labanc}"
        self.scene.node(at, text, f"anchor={anchor}, inner sep={LABEL_SPACE / 2:.4f}pt, outer sep=0pt, "
                                  "text height=8.4pt, text depth=3.6pt")
