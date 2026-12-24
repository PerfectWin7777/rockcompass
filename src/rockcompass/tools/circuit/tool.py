"""The ``circuit`` tool: electrical circuit diagrams with circuitikz."""

from collections import Counter
from typing import Any, Dict, List

from ...registry import register
from ...render.escape import math_label, safe_math
from .._base import BaseTool
from .schema import Branch, CircuitSpec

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
}

#: Components drawn with the receiver convention (voltage arrow against the current).
RECEIVERS = {
    "resistor", "variable_resistor", "capacitor", "inductor",
    "lamp", "motor", "diode", "led", "fuse",
}

GENERATORS = {"battery", "ac_generator"}


def _math(text: str) -> str:
    return math_label(text)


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

        return CircuitScene(spec).build()

    def to_tikz(self, spec: CircuitSpec) -> str:
        lines: List[str] = [
            "\\begin{circuitikz}[european resistors, cute inductors, straight voltages, "
            f"scale={spec.config.scale:g}, transform shape]"
        ]
        # Nodes get internal names: an id may hold characters TikZ reads as syntax.
        n = {node.id: f"n{index}" for index, node in enumerate(spec.nodes)}
        for node in spec.nodes:
            lines.append(f"  \\coordinate ({n[node.id]}) at ({node.coords[0]:g}, {node.coords[1]:g});")
        for branch in spec.branches:
            lines.append(f"  \\draw ({n[branch.from_node]}) to[{self._options(branch)}] ({n[branch.to_node]});")
        for node_id in spec.junction_dots:
            lines.append(f"  \\node[circ] at ({n[node_id]}) {{}};")
        for marker in spec.special_markers:
            if marker.marker_type == "ground":
                lines.append(f"  \\node[ground] at ({n[marker.at_node]}) {{}};")
            else:
                colour, channel = ("red", "1") if marker.marker_type == "oscilloscope_ch1" else ("blue", "2")
                lines.append(
                    f"  \\node[above=6pt, color={colour}] at ({n[marker.at_node]}) {{\\textbf{{Y$_{channel}$}}}};"
                )
                lines.append(f"  \\draw[{colour}, ->, thick] ({n[marker.at_node]}) -- ++(0, 0.4);")
        for label in spec.node_labels:
            text = safe_math(label.label)
            if text:
                lines.append(f"  \\node[{label.position}] at ({n[label.node_id]}) {{${text}$}};")
        lines.append("\\end{circuitikz}")
        return "\n".join(lines)

    @staticmethod
    def _options(branch: Branch) -> str:
        options = [COMPONENTS[branch.component]]
        name = safe_math(branch.label)
        value = safe_math(branch.value)
        if name and value:
            options.append(f"l={{${name} = {value}$}}")
        elif name or value:
            options.append(f"l={{${name or value}$}}")
        if branch.current and safe_math(branch.current.label):
            # circuitikz draws the current of a source against the branch: turn it back
            turned = branch.component in GENERATORS
            arrow = ("i^>=" if turned else "i=") if branch.current.direction == "forward" else "i=" if turned else "i<="
            options.append(f"{arrow}{{{_math(branch.current.label)}}}")
        if branch.voltage and safe_math(branch.voltage.label):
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
        }
