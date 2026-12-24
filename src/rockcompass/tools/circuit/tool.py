"""The ``circuit`` tool: electrical circuit diagrams with circuitikz."""

import math
from collections import Counter
from typing import Any, Dict, List, Tuple

from ...registry import register
from ...render.escape import math_label, safe_math
from .._base import BaseTool
from .schema import Branch, CircuitSpec
from .solve import facts as solved_facts
from .solve import presented

#: circuitikz bipole for each component type.
COMPONENTS = {
    "wire": "short",
    "resistor": "R",
    "variable_resistor": "vR",
    "capacitor": "C",
    "inductor": "L",
    "battery": "battery2, invert",       # the long plate, its + pole, at to_node
    "ac_generator": "sV",
    "switch_open": "nos",
    "switch_closed": "ncs",
    "motor": "rmeter, t=M",
    "lamp": "lamp",
    "diode": "D",
    "led": "led",
    "ammeter": "rmeter, t=A",
    "voltmeter": "rmeter, t=V",
    "fuse": "fuse",
    "potentiometer": "R",                 # the sliding contact is drawn from its node
    "photoresistor": "phR",
    "thermistor": "thR",
    "polarized_capacitor": "eC",
    "cell": "battery1, invert",
    "current_source": "I",
    "square_generator": "sqV",
    "zener": "zD",
    "galvanometer": "rmeter, t=G",
    "ohmmeter": "rmeter, t=$\\Omega$",
    "push_button": "push button",
    "box": "generic",
}

#: Components drawn with the receiver convention (voltage arrow against the current).
RECEIVERS = {
    "resistor", "variable_resistor", "capacitor", "inductor",
    "lamp", "motor", "diode", "led", "fuse", "potentiometer", "photoresistor", "thermistor", "polarized_capacitor",
    "zener", "galvanometer", "push_button", "box",
}

GENERATORS = {"battery", "ac_generator", "cell", "current_source", "square_generator"}
#: Sources whose current arrow circuitikz draws against the branch.
TURNED = GENERATORS - {"current_source"}


STYLES = {"european": "european resistors, cute inductors", "american": "american resistors, american inductors"}


def channel_style(spec: CircuitSpec, marker: Any) -> Tuple[str, str]:
    """The colour and the number of an oscilloscope channel."""
    first = marker.marker_type == "oscilloscope_ch1"
    return ("black" if spec.config.monochrome else "red" if first else "blue"), "1" if first else "2"


def _math(text: str) -> str:
    return math_label(text)


def name_below(spec: CircuitSpec, branch: Branch) -> bool:
    """Whether a name leaves its usual side: to the voltage arrow of a source, to the contact of a potentiometer."""
    if branch.wiper:
        at = {node.id: node.coords for node in spec.nodes}
        a, b, w = at[branch.from_node], at[branch.to_node], at[branch.wiper]
        return (b[0] - a[0]) * (w[1] - a[1]) - (b[1] - a[1]) * (w[0] - a[0]) > 0 and not branch.voltage
    return branch.component in TURNED and bool(branch.voltage and safe_math(branch.voltage.label))


def wiper_path(spec: CircuitSpec, branch: Branch) -> List[Tuple[float, float]]:
    """From the wiper's node to the edge of the potentiometer's body, at right angles to it."""
    at = {node.id: node.coords for node in spec.nodes}
    (ax, ay), (bx, by), (wx, wy) = at[branch.from_node], at[branch.to_node], at[branch.wiper]
    length = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / length, (by - ay) / length
    along = (branch.position - 0.5) * 2 * 0.44                 # cm from the middle; the body is 1.12 cm long
    px, py = (ax + bx) / 2 + along * ux, (ay + by) / 2 + along * uy
    across = -(wx - px) * uy + (wy - py) * ux
    side = 1.0 if across >= 0 else -1.0
    edge = (px - side * 0.21 * uy, py + side * 0.21 * ux)
    corner = (px - across * uy, py + across * ux)
    path = [(wx, wy), edge] if math.hypot(corner[0] - wx, corner[1] - wy) < 1e-6 else [(wx, wy), corner, edge]
    return path


@register
class CircuitTool(BaseTool):
    name = "circuit"
    aliases = ("electrical_circuit",)
    domain = "physics"
    layout_min_scale = 0.7
    summary = "Electrical circuits: resistors, capacitors, coils, sources, meters, switches, oscilloscope."
    spec_model = CircuitSpec

    def to_scene(self, spec: CircuitSpec):
        """The diagram for Typst, drawn from measured circuitikz outlines."""
        from .scene import CircuitScene

        return CircuitScene(presented(spec)).build()

    def to_tikz(self, spec: CircuitSpec) -> str:
        spec = presented(spec)
        lines: List[str] = [
            f"\\begin{{circuitikz}}[{STYLES[spec.config.symbols]}, straight voltages, "
            f"scale={spec.config.scale:g}, transform shape]"
        ]
        # Nodes get internal names: an id may hold characters TikZ reads as syntax.
        n = {node.id: f"n{index}" for index, node in enumerate(spec.nodes)}
        for node in spec.nodes:
            lines.append(f"  \\coordinate ({n[node.id]}) at ({node.coords[0]:g}, {node.coords[1]:g});")
        for branch in spec.branches:
            lines.append(f"  \\draw ({n[branch.from_node]}) to[{self._options(spec, branch)}] ({n[branch.to_node]});")
            if branch.component == "current_source" and branch.voltage and safe_math(branch.voltage.label):
                lines.append(self._source_voltage(spec, branch))
            if branch.wiper:
                path = " -- ".join(f"({x:.4f}, {y:.4f})" for x, y in wiper_path(spec, branch))
                lines.append(f"  \\draw[-{{Stealth[length=2mm, width=1.5mm]}}] {path};")
        for node_id in spec.junction_dots:
            lines.append(f"  \\node[circ] at ({n[node_id]}) {{}};")
        for marker in spec.special_markers:
            if marker.marker_type == "ground":
                lines.append(f"  \\node[ground] at ({n[marker.at_node]}) {{}};")
            else:
                colour, channel = channel_style(spec, marker)
                lines.append(
                    f"  \\node[above=6pt, color={colour}] at ({n[marker.at_node]}) {{\\textbf{{Y$_{channel}$}}}};"
                )
                lines.append(f"  \\draw[{colour}, ->, thick] ({n[marker.at_node]}) -- ++(0, 0.4);")
        for label in spec.node_labels:
            text = safe_math(label.label)
            if text:
                lines.append(f"  \\node[{label.position}] at ({n[label.node_id]}) {{${text}$}};")
        for x, y, text in getattr(spec, "results_texts", []):
            lines.append(f"  \\node[anchor=north] at ({x:g}, {y:g}) {{{text}}};")
        if getattr(spec, "title_text", None):
            x, y, text = spec.title_text
            lines.append(f"  \\node[anchor=south] at ({x:g}, {y:g}) {{{text}}};")
        lines.append("\\end{circuitikz}")
        return "\n".join(lines)

    @staticmethod
    def _source_voltage(spec: CircuitSpec, branch: Branch) -> str:
        """The voltage arrow of a current source: circuitikz ties its direction to the current's."""
        at = {node.id: node.coords for node in spec.nodes}
        a, b = at[branch.from_node], at[branch.to_node]
        length = math.hypot(b[0] - a[0], b[1] - a[1])
        ux, uy = (b[0] - a[0]) / length, (b[1] - a[1]) / length
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        way = 1 if branch.voltage.direction == "forward" else -1
        half, off = 0.25 * length + 0.21, 0.574

        def point(s: float, w: float) -> str:
            return f"({mx + s * ux + w * uy:.4f}, {my + s * uy - w * ux:.4f})"

        anchor = {(0, -1): "north", (0, 1): "south", (1, 0): "west", (-1, 0): "east"}.get(
            (round(uy), -round(ux)), "center")
        return (f"  \\draw[-{{Triangle[length=4.2pt, width=4pt]}}] {point(-way * half, off)} -- {point(way * half, off)}; "
                f"\\node[anchor={anchor}] at {point(0, off - 0.03)} {{{_math(branch.voltage.label)}}};")

    @staticmethod
    def _options(spec: CircuitSpec, branch: Branch) -> str:
        options = [COMPONENTS[branch.component]]
        name = safe_math(branch.label)
        value = safe_math(branch.value)
        # on a source the voltage arrow runs where the name goes: the name takes the other side
        side = "l_=" if name_below(spec, branch) else "l="
        if name and value:
            options.append(f"{side}{{${name} = {value}$}}")
        elif name or value:
            options.append(f"{side}{{${name or value}$}}")
        if branch.current and safe_math(branch.current.label):
            turned = branch.component in TURNED
            arrow = ("i^>=" if turned else "i=") if branch.current.direction == "forward" else "i=" if turned else "i<="
            options.append(f"{arrow}{{{_math(branch.current.label)}}}")
        if branch.voltage and safe_math(branch.voltage.label) and branch.component != "current_source":
            forward = branch.voltage.direction == "forward"
            if branch.component in RECEIVERS:
                arrow = "v<=" if forward else "v="
            else:
                arrow = "v=" if forward else "v<="
            options.append(f"{arrow}{{{_math(branch.voltage.label)}}}")
        return ", ".join(options)

    def facts(self, spec: CircuitSpec) -> Dict[str, Any]:
        parent = {node.id: node.id for node in spec.nodes}

        def find(item: str) -> str:
            while parent[item] != item:
                parent[item] = parent[parent[item]]
                item = parent[item]
            return item

        for branch in spec.branches:
            parent[find(branch.from_node)] = find(branch.to_node)
        connected_parts = len({find(node.id) for node in spec.nodes})
        components = Counter(b.component for b in spec.branches if b.component != "wire")
        loops = len(spec.branches) - len(spec.nodes) + connected_parts
        open_switch = any(b.component == "switch_open" for b in spec.branches)
        return {
            "components": dict(sorted(components.items())),
            "sources": sum(components[c] for c in GENERATORS),
            "independent_loops": loops,
            "connected_parts": connected_parts,
            "open_switch": open_switch,
            **solved_facts(spec),
        }
