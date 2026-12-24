"""Specification of the ``circuit`` tool (electrical circuit diagrams)."""

from collections import Counter
from typing import Any, Dict, List, Literal, Optional, Tuple, Union

from pydantic import Field, model_validator

from .._base import Spec
from .._units import convert, read_number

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
    "potentiometer",
    "photoresistor",
    "thermistor",
    "polarized_capacitor",
    "cell",
    "current_source",
    "square_generator",
    "zener",
    "galvanometer",
    "ohmmeter",
    "push_button",
    "box",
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


#: Other names of the components.
_COMPONENTS = {
    "ac_source": "ac_generator", "sine_source": "ac_generator", "function_generator": "ac_generator", "coil": "inductor",
    "source": "battery", "voltage_source": "battery", "dc_source": "battery", "generator": "battery", "bulb": "lamp",
    "light_bulb": "lamp", "ldr": "photoresistor", "rheostat": "variable_resistor", "switch": "switch_open",
    "open_switch": "switch_open", "closed_switch": "switch_closed", "ntc": "thermistor", "ptc": "thermistor",
    "electrolytic_capacitor": "polarized_capacitor", "zener_diode": "zener", "square_source": "square_generator",
}
_UNKNOWN = ("?", "??", "unknown", "inconnu", "inconnue")


class Branch(Spec):
    """A connection between two nodes, holding a component or a plain wire."""

    from_node: str
    to_node: str
    component: ComponentType = "wire"
    label: Optional[str] = Field(None, description="Component name, e.g. 'R_1', 'C', 'K', 'E'.")
    value: Optional[str] = Field(None, description="Value, e.g. '100\\\\,\\\\Omega', '10\\\\,\\\\mu F', '6\\\\,V'.")
    quantity: Optional[float] = Field(None, description=(
        "The value as a number, in SI units: ohms, farads, henries, volts (the emf of a battery, the RMS voltage of "
        "an AC source, the back emf of a motor, the threshold of a diode, the voltage of a Zener diode) or amperes. "
        "The value is then written by itself, and the circuit solved. A 'value' text with its unit works too."))
    internal_resistance: Optional[float] = Field(None, ge=0, description=(
        "Internal resistance r of a source, a motor, a coil or a conducting diode, in ohms."))
    phase: float = Field(0.0, description="Phase of an AC source, in degrees.")
    wiper: Optional[str] = Field(None, description="Potentiometer: the node of its sliding contact.")
    position: float = Field(0.5, ge=0, le=1, description="Potentiometer: place of the contact, from from_node (0) "
                                                         "to to_node (1).")
    current: Optional[Current] = None
    voltage: Optional[Voltage] = None

    @model_validator(mode="before")
    @classmethod
    def _texts(cls, data: Any) -> Any:
        """Values with their unit (``"4.7 kΩ"``), "?" for an unknown, names alone for the arrows."""
        if not isinstance(data, dict):
            return data
        from .solve import UNITS

        data = dict(data)
        component = data.get("component")
        if isinstance(component, str):
            key = component.strip().lower().replace(" ", "_").replace("-", "_")
            data["component"] = component = _COMPONENTS.get(key, key)
        unit = UNITS.get(component or "", "")
        for name, own in (("quantity", unit), ("internal_resistance", "ohm"), ("phase", "deg")):
            text = data.get(name)
            if isinstance(text, str):
                if text.strip() in _UNKNOWN:
                    data[name] = None
                    if name == "quantity":
                        data.setdefault("value", "\\,?")
                else:
                    data[name] = convert(text, own, str(data.get("label") or component or name))
        value = data.get("value")
        if isinstance(value, (int, float)) and not isinstance(value, bool) and data.get("quantity") is None:
            data["quantity"] = data.pop("value")
        elif isinstance(value, str) and unit and data.get("quantity") is None and not set(value) & set("\\\\${}"):
            try:                                     # "100 Ω" typed as a text: a number, written as one
                found = read_number(value)
                if found and found[1]:
                    data["quantity"] = convert(value, unit, "value")
                    del data["value"]
            except ValueError:
                pass
        for name in ("current", "voltage"):
            if isinstance(data.get(name), str):
                data[name] = {"label": data[name]}
        return data

    @model_validator(mode="after")
    def _quantities(self) -> "Branch":
        if self.quantity is not None and self.quantity < 0:
            raise ValueError("'quantity' is positive: swap from_node and to_node to turn a source round")
        if self.wiper is not None and self.component != "potentiometer":
            raise ValueError("only a 'potentiometer' has a 'wiper'")
        return self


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
    frequency: Optional[float] = Field(None, gt=0, description="Frequency of the AC sources, in Hz: the circuit is "
                                                               "solved in the sinusoidal regime (RMS values).")
    results: bool = Field(False, description="Write the values of the named currents and voltages under the diagram, and "
                                             "the readings beside the meters.")
    thevenin: Union[Tuple[str, str], str, None] = Field(None, description=(
        "The equivalent source, its emf and its internal resistance. The name of a component, 'R': the source seen by "
        "it, computed with this component taken out. Two nodes [A, B]: the whole circuit seen from them, with whatever "
        "is between them."))
    digits: int = Field(3, ge=2, le=6, description="Significant digits of the values written.")
    decimal_comma: bool = Field(False, description="Write decimal commas in the computed values.")
    language: Literal["en", "fr"] = Field("en", description="'fr' writes decimal commas.")
    title: Optional[str] = Field(None, max_length=120, description="Title above the diagram.")
    symbols: Literal["european", "american"] = Field("european", description="'american': zigzag resistors, round coils.")
    monochrome: bool = Field(False, description="No colour, for photocopies.")
    unknown: List[str] = Field(default_factory=list, max_length=12, description="Names whose value the reader has to "
                               "find: ['R_2'] writes 'R_2 = ?'. A quantity '?' does it too.")

    @model_validator(mode="before")
    @classmethod
    def _forms(cls, data: Any) -> Any:
        if isinstance(data, dict):
            data = dict(data)
            if isinstance(data.get("frequency"), str):
                data["frequency"] = convert(data["frequency"], "Hz", "frequency")
            if isinstance(data.get("unknown"), str):
                data["unknown"] = [data["unknown"]]
            if data.get("language") == "fr":
                data.setdefault("decimal_comma", True)
        return data


class CircuitSpec(Spec):
    """An electrical circuit drawn with circuitikz (European symbols)."""

    config: CircuitConfig = Field(default_factory=CircuitConfig)
    series: Optional[List[Dict[str, Any]]] = Field(None, max_length=24, description=(
        "A circuit without coordinates, instead of 'nodes' and 'branches': the components a loop meets, source first, each "
        "with the fields of a branch but its nodes; branches in parallel are {'parallel': [...]}, several components in "
        "one of them {'series': [...]}."))
    nodes: List[CircuitNode] = Field(default_factory=list)
    branches: List[Branch] = Field(default_factory=list)
    special_markers: List[Marker] = Field(default_factory=list)
    junction_dots: List[str] = Field(default_factory=list, description="Nodes where a junction dot is drawn.")
    node_labels: List[NodeLabel] = Field(default_factory=list)

    @model_validator(mode="before")
    @classmethod
    def _arranged(cls, data: Any) -> Any:
        """A circuit given in series gets its nodes; the settings of ``config`` may stand beside it."""
        if not isinstance(data, dict):
            return data
        data = dict(data)
        config = data.get("config")
        beside = {k: data.pop(k) for k in list(data) if k in CircuitConfig.model_fields}
        if "caption" in data:
            beside.setdefault("title", data.pop("caption"))
        if "statement" in data:
            beside.setdefault("results", not data.pop("statement"))
        if beside and (config is None or isinstance(config, dict)):
            data["config"] = {**beside, **(config or {})}
        if data.get("series") is not None:
            if data.get("nodes") or data.get("branches"):
                raise ValueError("give 'series', or 'nodes' and 'branches', not both")
            from .arrange import arrange

            data.update(arrange(data.pop("series")))
            xs, ys = zip(*[n["coords"] for n in data["nodes"]])
            size = max(max(xs) - min(xs), max(ys) - min(ys))
            if size > 24 and isinstance(data.get("config") or {}, dict):                   # a page is not wider
                data["config"] = {"scale": round(24 / size, 3), **(data.get("config") or {})}
        return data

    @model_validator(mode="after")
    def _check_references(self) -> "CircuitSpec":
        if len(self.nodes) < 2 or not self.branches:
            raise ValueError("a circuit needs at least two 'nodes' and one of the 'branches'; or give its components in "
                             "'series', without coordinates")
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
            if branch.wiper is not None and branch.wiper not in counts:
                problems.append(f"branch {index}: wiper '{branch.wiper}' is not a node")
            if branch.from_node == branch.to_node:
                problems.append(f"branch {index} starts and ends at the same node '{branch.from_node}'")
        target = self.config.thevenin
        if isinstance(target, str) and sum(b.label == target for b in self.branches) != 1:
            problems.append(f"thevenin: '{target}' must be the label of one component")
        for node_id in target if isinstance(target, tuple) else ():
            if node_id not in counts:
                problems.append(f"thevenin: '{node_id}' is not a node")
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
