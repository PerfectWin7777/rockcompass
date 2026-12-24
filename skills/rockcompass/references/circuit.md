# `circuit`: electrical circuits, drawn and solved

Draws an electrical circuit with **circuitikz**, in European symbols (rectangular
resistors) or American ones (zigzag). Give the components a loop meets in
`series` and the layout is found; or place the nodes yourself and join them with
`branches`. When the components have numerical values the circuit is solved:
currents, voltages and powers come back in the facts.

## Without coordinates: `series`

```json
{
  "results": true,
  "series": [
    {"component": "battery", "label": "E", "quantity": "12 V"},
    {"component": "resistor", "label": "R_1", "quantity": "100 Ω", "current": "I_1"},
    {"parallel": [
      {"component": "resistor", "label": "R_2", "quantity": "300 Ω"},
      {"series": [
        {"component": "resistor", "label": "R_3", "quantity": "100 Ω"},
        {"component": "lamp", "label": "L", "quantity": "50 Ω"}
      ]}
    ]}
  ]
}
```

List the components a loop meets, the source first (its + pole on top). Each one
has the fields of a branch except its nodes. `{"parallel": [...]}` puts branches
side by side, `{"series": [...]}` several components in one of them, and groups
can be nested. Any circuit made of components in series and in parallel fits; a
bridge or two batteries in two branches need `nodes` and `branches`.

## With coordinates: `nodes` and `branches`

```json
{
  "config": {"results": true},
  "nodes": [
    {"id": "A", "coords": [0, 3]},
    {"id": "B", "coords": [4, 3]},
    {"id": "C", "coords": [4, 0]},
    {"id": "D", "coords": [0, 0]}
  ],
  "branches": [
    {"from_node": "D", "to_node": "A", "component": "battery", "label": "E", "quantity": 6},
    {"from_node": "A", "to_node": "B", "component": "switch_closed", "label": "K"},
    {"from_node": "B", "to_node": "C", "component": "resistor", "label": "R", "quantity": 100, "current": {"label": "I"}},
    {"from_node": "C", "to_node": "D", "component": "lamp", "label": "L", "quantity": 50}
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
| `branches[].quantity` | no | Value as a number in SI units, or as a text with its unit (`"4.7 kΩ"`, `"10 µF"`); `"?"` writes `R = ?`. The unit: ohms, farads, henries, volts (the emf of a battery, the RMS voltage of an AC source, the back emf of a motor, the threshold of a diode, the voltage of a Zener diode) or amperes (a current source). Printed as `label = value`, and used to solve the circuit. |
| `branches[].value` | no | Or the value as LaTeX text (`"100\\,\\Omega"`, `"R_0"`), printed as it stands. |
| `branches[].internal_resistance` | no | r of a source, a motor, a coil or a conducting diode, in ohms. Written on the figure beside E or L. |
| `branches[].phase` | no (`0`) | Phase of an AC source, in degrees. |
| `branches[].wiper`, `position` | no | `potentiometer`: the node of the sliding contact, and its place from `from_node` (0) to `to_node` (1). |
| `branches[].current` | no | A name alone, `"I_1"`, or `{"label": "i", "direction": "forward"}`: a current arrow; `forward` goes from `from_node` to `to_node`. |
| `branches[].voltage` | no | A name alone, or `{"label": "u_R", "direction": "forward"}`: a voltage arrow. Receivers use the receiver convention (the arrow points against the current), sources the generator convention. |
| `junction_dots` | no | Node ids where a junction dot is drawn (where three or more wires meet). |
| `special_markers` | no | `{"at_node": "M", "marker_type": "ground"}`, or `oscilloscope_ch1` / `oscilloscope_ch2` (channel Y1 in red, Y2 in blue). |
| `node_labels` | no | A letter next to a node: `{"node_id": "A", "label": "A", "position": "above left"}`. Positions: `above`, `below`, `left`, `right` and the four diagonals. |
| `config.scale` | no (`1.0`) | Overall scale. |
| `config.results` | no (`false`) | Write under the diagram the values of the named currents and voltages, and the readings beside the meters. |
| `config.frequency` | no | Frequency in Hz: the circuit is solved in the sinusoidal regime, in RMS values. |
| `config.thevenin` | no | The equivalent source (emf and internal resistance). The `name` or `label` of a component, `"R"`: the generator that feeds it, the circuit being taken without it (the usual question). Two nodes `["A", "B"]`: the source seen from these nodes with everything drawn included, a load too. The facts say which one. |
| `config.digits`, `config.decimal_comma` | no (`3`, `false`) | How the computed values are written. |
| `config.symbols` | no (`"european"`) | `"american"`: zigzag resistors, round coils. |
| `config.unknown` | no | Names whose value the reader has to find: `["R_2"]` writes `R_2 = ?` though the value is given. |
| `config.title`, `config.language` | no | A title above the diagram; `"fr"` writes decimal commas. |
| `config.monochrome` | no (`false`) | No colour (the oscilloscope channels). |

The settings of `config` can also stand at the top level.

### Components

| `component` | Symbol |
| --- | --- |
| `wire` | plain wire |
| `resistor` | resistor |
| `variable_resistor` | variable resistor (rheostat) |
| `capacitor` | capacitor |
| `inductor` | inductor (coil) |
| `potentiometer` | resistor with a sliding contact (`wiper`) |
| `photoresistor`, `thermistor` | resistors that depend on light, on temperature |
| `polarized_capacitor` | electrolytic capacitor |
| `battery`, `cell` | DC source with several cells, with one; the + pole is at `to_node` |
| `current_source` | current source, towards `to_node` |
| `ac_generator`, `square_generator` | AC source, square wave generator |
| `switch_open`, `switch_closed`, `push_button` | switches |
| `lamp` | lamp |
| `motor` | motor (circle with M) |
| `diode`, `led`, `zener` | diodes; they conduct from `from_node` to `to_node` |
| `ammeter`, `voltmeter`, `galvanometer`, `ohmmeter` | meters (circle with A, V, G or Ω) |
| `fuse` | fuse |
| `box` | an unknown dipole |

## Rules checked before drawing

Node ids are unique; every branch, dot, marker and label refers to an existing
node; no branch starts and ends at the same node. A value whose unit is not the one of
its component (`"100 V"` for a resistor) is refused.

## Computed facts

`components` (count of each component type), `sources`,
`independent_loops` (the number of independent meshes, branches - nodes +
connected parts), `connected_parts`, and `open_switch`.

With values on every component, `solution` gives for each branch its current
(from `from_node` to `to_node`), its voltage and its power received or supplied,
the potential of each node, and the equivalent source asked for. Otherwise
`not_solved` says why: a missing value, a short circuit, an AC source without a
frequency.

- Direct current: steady state, so a capacitor lets nothing through and a coil
  is its resistance. Meters are ideal. A diode is a threshold and a resistance.
- With `config.frequency`: complex impedances, RMS values and phases.
- A computed current or voltage is negative when it goes against its arrow.

## Method

A circuit in series and in parallel: write `series`. For the others:

1. Place the nodes on a grid (for example 4 cm apart): one node at each corner
   and at each junction.
2. Walk around the circuit and add one branch per segment, components first,
   then the closing wires.
3. Add junction dots where wires split, then the current and voltage arrows.

More examples: `examples/` next to this guide (series circuit, parallel circuit
with a motor, RLC circuit with an oscilloscope, RC charging, two meshes,
Wheatstone bridge, potentiometer, meters and lamps, LED, solved RLC circuit, a
mixed circuit without coordinates, American symbols with an unknown).

## Complete example and appearance

**Required:** `series`, the components a loop meets, with a `parallel` where it splits.
Any other circuit is given by its `nodes` and `branches`. Everything else has a default.

```json
{
  "results": true, "digits": 3, "language": "en", "symbols": "european",
  "decimal_comma": false,
  "series": [
    {"component": "battery", "label": "E", "quantity": "12 V"},
    {"component": "resistor", "label": "R_1", "quantity": "100 Ω", "current": "I_1"},
    {
      "parallel": [
        {"component": "resistor", "label": "R_2", "quantity": "300 Ω", "current": "I_2"},
        {
          "series": [
            {"component": "resistor", "label": "R_3", "quantity": "100 Ω", "current": "I_3"},
            {"component": "lamp", "label": "L", "quantity": "50 Ω"}
          ]
        }
      ]
    }
  ],
  "style": {
    "wires": {"width": 0.9},
    "E": {"color": "blue!80!black"},
    "R_1": {"fill": "orange!35"},
    "R_2": {"color": "green!45!black"},
    "L": {"fill": "yellow!60"},
    "currents": {"color": "red!80!black"},
    "I_1": {"label": "I"}, "values": {"size": 9}
  }
}
```

- **Direction and place:** components are placed in the order of the list. A branch is
  drawn from `from_node` to `to_node`: swap them to turn a battery, a diode or the arrow
  of a current.
- **Show or hide:** `"values": false` leaves the names only, `"I_2": false` hides one
  arrow, `"L": false` one component, `"results": ["I_1"]` keeps one result.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("circuit", spec)` lists the names
  of a figure.
- **Names:** `wires`, `generator`, `battery`, `E`, `resistor`, `R_1`, `currents`, `I_1`,
  `R_2`, `I_2`, `R_3`, `results`, `I_3`, `lamp`, `L`, `junctions`, `node_c`, `node_d`.
