# `circuit`: electrical circuit diagrams

Draws an electrical circuit with **circuitikz**, European symbols (rectangular
resistors, looped inductors). You place the nodes; branches join them with a
component or a plain wire.

## Specification

```json
{
  "config": {"scale": 1.0},
  "nodes": [
    {"id": "A", "coords": [0, 3]},
    {"id": "B", "coords": [4, 3]},
    {"id": "C", "coords": [4, 0]},
    {"id": "D", "coords": [0, 0]}
  ],
  "branches": [
    {"from_node": "D", "to_node": "A", "component": "battery", "label": "E", "value": "6\\,\\mathrm{V}"},
    {"from_node": "A", "to_node": "B", "component": "switch_closed", "label": "K"},
    {"from_node": "B", "to_node": "C", "component": "resistor", "label": "R", "value": "100\\,\\Omega"},
    {"from_node": "C", "to_node": "D", "component": "lamp", "label": "L"}
  ],
  "node_labels": [{"node_id": "A", "label": "A", "position": "above left"}]
}
```

| Field | Required | Meaning |
| --- | --- | --- |
| `nodes[].id`, `nodes[].coords` | yes | Unique node id and its `[x, y]` position in cm. Use a rectangular grid: circuits read best with horizontal and vertical branches. |
| `branches[].from_node`, `to_node` | yes | The two ends of the branch. |
| `branches[].component` | no (`"wire"`) | See the table below. |
| `branches[].label` | no | Component name in LaTeX (`"R_1"`, `"C"`, `"K"`). Use `\\text{...}` for words. |
| `branches[].value` | no | Value in LaTeX (`"100\\,\\Omega"`, `"10\\,\\mu\\mathrm{F}"`). Printed as `label = value`. |
| `branches[].current` | no | `{"label": "i", "direction": "forward"}`: a current arrow; `forward` goes from `from_node` to `to_node`. |
| `branches[].voltage` | no | `{"label": "u_R", "direction": "forward"}`: a voltage arrow. Receivers use the receiver convention (the arrow points against the current), sources the generator convention. |
| `junction_dots` | no | Node ids where a junction dot is drawn (where three or more wires meet). |
| `special_markers` | no | `{"at_node": "M", "marker_type": "ground"}`, or `oscilloscope_ch1` / `oscilloscope_ch2` (channel Y1 in red, Y2 in blue). |
| `node_labels` | no | A letter next to a node: `{"node_id": "A", "label": "A", "position": "above left"}`. Positions: `above`, `below`, `left`, `right` and the four diagonals. |
| `config.scale` | no (`1.0`) | Overall scale. |

### Components

| `component` | Symbol |
| --- | --- |
| `wire` | plain wire |
| `resistor` | resistor |
| `variable_resistor` | variable resistor (rheostat) |
| `capacitor` | capacitor |
| `inductor` | inductor (coil) |
| `battery` | DC source (cell); its + pole, the long plate, is at `to_node` |
| `ac_generator` | AC source or signal generator |
| `switch_open`, `switch_closed` | switch |
| `lamp` | lamp |
| `motor` | motor (circle with M) |
| `diode`, `led` | diode, light-emitting diode |
| `ammeter`, `voltmeter` | meters (circle with A or V) |
| `fuse` | fuse |

## Rules checked before drawing

Node ids are unique; every branch, dot, marker and label refers to an existing
node; no branch starts and ends at the same node.

## Computed facts

`components` (count of each component type), `sources`,
`independent_loops` (the number of independent meshes, branches - nodes +
connected parts), `connected_parts`, and `open_switch`.

## Method

1. Place the nodes on a grid (for example 4 cm apart): one node at each corner
   and at each junction.
2. Walk around the circuit and add one branch per segment, components first,
   then the closing wires.
3. Add junction dots where wires split, then the current and voltage arrows.

More examples: `examples/` next to this guide (series circuit, parallel circuit
with a motor, RLC circuit with an oscilloscope, RC charging).
