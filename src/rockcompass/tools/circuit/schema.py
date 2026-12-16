"""Specification of the ``circuit`` tool (electrical circuit diagrams)."""

from collections import Counter
from typing import List, Literal, Optional, Tuple

from pydantic import Field, model_validator

from .._base import Spec

ComponentType = Literal[
    "wire",
    "resistor",
    "variable_resistor",
    "capacitor",
    "inductor",
    "battery",
    "ac_generator",
    "switch_open",
    "switch_closed",
    "lamp",
    "motor",
    "diode",
    "led",
    "ammeter",
    "voltmeter",
    "fuse",
]

Position = Literal[
    "above", "below", "left", "right", "above left", "above right", "below left", "below right"
]


class CircuitNode(Spec):
    """A point of the diagram."""

    id: str = Field(..., min_length=1, description="Unique id, e.g. 'A', 'B', 'N1'.")
    coords: Tuple[float, float] = Field(..., description="(x, y) position in centimetres.")


class Current(Spec):
    """A current arrow on a branch."""

    label: str = Field("i", description="Name of the current, e.g. 'i', 'I_1', 'i(t)'.")
    direction: Literal["forward", "backward"] = Field(
        "forward", description="'forward': from from_node to to_node; 'backward': the other way."
    )


class Voltage(Spec):
    """A voltage arrow across a component."""

    label: str = Field("u", description="Name of the voltage, e.g. 'u_R', 'U_{AB}', 'e(t)'.")
    direction: Literal["forward", "backward"] = Field(
        "forward",
        description=(
            "'forward': the voltage is counted from from_node to to_node. Receivers are drawn with "
            "the receiver convention (arrow opposite to the current), generators with the generator "
            "convention."
        ),
    )


class Branch(Spec):
    """A connection between two nodes, holding a component or a plain wire."""

    from_node: str
    to_node: str
    component: ComponentType = "wire"
    label: Optional[str] = Field(None, description="Component name, e.g. 'R_1', 'C', 'K', 'E'.")
    value: Optional[str] = Field(None, description="Value, e.g. '100\\\\,\\\\Omega', '10\\\\,\\\\mu F', '6\\\\,V'.")
    current: Optional[Current] = None
    voltage: Optional[Voltage] = None


class Marker(Spec):
    """A ground symbol or an oscilloscope channel at a node."""

    at_node: str
    marker_type: Literal["ground", "oscilloscope_ch1", "oscilloscope_ch2"]


class NodeLabel(Spec):
    """A letter or name written next to a node."""

    node_id: str
    label: str
    position: Position = "above"


class CircuitConfig(Spec):
    scale: float = Field(1.0, gt=0, description="Overall scale of the diagram.")


class CircuitSpec(Spec):
    """An electrical circuit drawn with circuitikz (European symbols)."""

    config: CircuitConfig = Field(default_factory=CircuitConfig)
    nodes: List[CircuitNode] = Field(..., min_length=2)
    branches: List[Branch] = Field(..., min_length=1)
    special_markers: List[Marker] = Field(default_factory=list)
    junction_dots: List[str] = Field(default_factory=list, description="Nodes where a junction dot is drawn.")
    node_labels: List[NodeLabel] = Field(default_factory=list)

    @model_validator(mode="after")
    def _check_references(self) -> "CircuitSpec":
        counts = Counter(node.id for node in self.nodes)
        duplicates = sorted(node_id for node_id, count in counts.items() if count > 1)
        problems = []
        if duplicates:
            problems.append(f"duplicate node id(s): {', '.join(duplicates)}")
        for index, branch in enumerate(self.branches, start=1):
            for end in ("from_node", "to_node"):
                value = getattr(branch, end)
                if value not in counts:
                    problems.append(f"branch {index}: {end} '{value}' is not a node")
            if branch.from_node == branch.to_node:
                problems.append(f"branch {index} starts and ends at the same node '{branch.from_node}'")
        for node_id in self.junction_dots:
            if node_id not in counts:
                problems.append(f"junction dot on unknown node '{node_id}'")
        for marker in self.special_markers:
            if marker.at_node not in counts:
                problems.append(f"{marker.marker_type} on unknown node '{marker.at_node}'")
        for label in self.node_labels:
            if label.node_id not in counts:
                problems.append(f"label on unknown node '{label.node_id}'")
        if problems:
            raise ValueError("; ".join(problems))
        return self
