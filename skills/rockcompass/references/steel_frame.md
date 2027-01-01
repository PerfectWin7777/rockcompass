# `steel_frame`: roof trusses and portal frames, with member forces

Draws a steel roof truss on two supports, a lattice girder, or the
cross-section of a portal frame (two columns carrying a truss or solid-web
rafters). You give the geometry in metres; the tool places the joints and the
members, numbers them, computes their lengths, the slope and, for sections of
the catalogue, the masses. Under joint loads it solves the truss by the
method of joints and returns the reactions and the force in every member, so
that an exercise, its figure and its solution agree.

## Specification

```json
{
  "span": 12,
  "panels": 6,
  "slope": 25,
  "panel_point_load": 10,
  "profiles": {"top_chord": "L 70x70x7", "bottom_chord": "L 60x60x6",
               "verticals": "L 40x40x4", "diagonals": "L 50x50x5"},
  "show": {"node_numbers": true, "forces": true}
}
```

| Field | Meaning |
|---|---|
| `structure` | `truss` (on a pin and a roller, default) or `portal_frame` (also `roof_truss`, `portal`, `frame`) |
| `title` | optional title; by default "Roof truss", "Lattice girder" or "Portal frame, cross-section" |
| `span` | span in m, between the supports or the column axes |
| `shape` | `pitched` (two slopes, default) or `parallel` (parallel chords); also `triangular`, `flat` |
| `truss` | `pratt` (default), `howe`, `warren` (parallel chords only) or `none` (portal frame with solid-web rafters) |
| `panels` | number of panels, 2 to 16, even for a pitched truss |
| `slope` | roof slope in degrees (default 15) |
| `rise` | height of the ridge above the eaves in m, instead of `slope` |
| `depth` | depth of a parallel-chord truss in m (default 1.2) |
| `column_height` | portal frame: height of the columns to the eaves in m (default 5) |
| `base` | portal frame: `pinned` (default) or `fixed` column bases |
| `profiles` | sections of `columns`, `rafters`, `top_chord`, `bottom_chord`, `verticals`, `diagonals` |
| `loads` | truss only: loads at joints, `{"node": 4, "fx": 0, "fy": -20}` in kN, y upwards |
| `panel_point_load` | truss only: a downward load in kN at every top-chord joint, half of it over the supports |
| `show` | what the figure shows (table below) |
| `decimal_sign` | `"."` (default) or `","` |

Sections from the `steel_profile` catalogue (`HEA 200`, `IPE 240`, `UPN 120`,
`L 50x50x5`) give masses in the facts; any other short name is only written on
the drawing.

### Web patterns

| `truss` | Pattern | Under gravity |
|---|---|---|
| `pratt` | parallel chords: diagonals fall towards mid-span; pitched: they rise towards the ridge | diagonals in tension, verticals in compression |
| `howe` | the other way round | diagonals in compression, verticals in tension |
| `warren` | alternate diagonals, top joints at mid-panel, no verticals | diagonals alternately in tension and compression |
| `none` | two solid-web rafters, portal frame only | |

### `show`

| Field | Default | Meaning |
|---|---|---|
| `dimensions` | `true` | panels, span, column height, rise or depth, and slope |
| `profiles` | `true` | section names on the drawing |
| `node_numbers` | `false` | joint numbers 1, 2, ... |
| `member_labels` | `false` | member marks b1, b2, ... |
| `loads` | `true` | joint loads, with their values |
| `reactions` | `values` | support reactions: `values` (the solution), `unknown` (arrows named $V_A$, $H_A$, $V_B$, to be computed) or `none` |
| `forces` | `false` | member forces written along the members, + tension, - compression |

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Numbering

Joints are numbered from left to right, the bottom joint before the top one at
the same abscissa. Members are numbered bottom chord, top chord, verticals,
then diagonals, each family from left to right. The facts name a member with
its joints, as `b7 (1-3)`, so a statement can quote either.

To place a load on a given joint, draw the truss once with
`"node_numbers": true` and read the numbers.

## Checks

- an even number of panels for a pitched truss, so that the ridge is a joint;
- Warren only with parallel chords, `none` only for a pitched portal frame;
- `slope` or `rise`, not both, and neither for parallel chords;
- loads only on a truss, on joints that exist; `forces` needs loads;
- section families that the structure has (no columns on a truss alone);
- the method of joints runs only on a statically determinate truss
  (m + r = 2j), which every generated pattern is.

## Facts

```json
{
  "units": "m, kN, kg",
  "structure": "truss",
  "span_m": 12.0, "rise_m": 2.798, "slope_deg": 25.0,
  "number_of_joints": 12, "number_of_members": 21,
  "members": {"top chord": {"count": 6, "lengths_m": [2.207], "total_length_m": 13.241,
                            "section": "L 70×70×7", "mass_kg": 97.7}},
  "total_mass_kg": 229.6,
  "determinacy": {"members_m": 21, "joints_j": 12, "reactions_r": 3,
                  "m_plus_r_equals_2j": true, "verdict": "statically determinate"},
  "supports": {"joint 1": "pin", "joint 12": "roller"},
  "sign_convention": "member forces in kN, positive in tension, negative in compression",
  "joint_loads_kN": {"joint 1": {"Fx": 0.0, "Fy": -5.0}},
  "total_load_kN": {"Fx": 0.0, "Fy": -60.0},
  "reactions_kN": {"joint 1 (pin)": {"Rx": 0.0, "Ry": 30.0}, "joint 12 (roller)": {"Ry": 30.0}},
  "member_forces_kN": {"b1 (1-2)": 53.613, "b7 (1-3)": -59.155},
  "max_tension_kN": {"member": "b1 (1-2)", "force": 53.613},
  "max_compression_kN": {"member": "b7 (1-3)", "force": -59.155},
  "zero_force_members": ["b15 (6-7)"]
}
```

A portal frame gives `column_height_m`, `ridge_height_m` and `column_bases`,
with the lengths and masses; its internal forces are not computed.

## Rules

- Never write a force, a reaction or a mass by hand: quote the facts.
- For a statement, show the loads, `node_numbers` and `member_labels`, set
  `"reactions": "unknown"` and keep `forces` off; draw the solution with
  `"forces": true` and the reactions' values. For the frame alone, set
  `"loads": false` and `"reactions": "none"`.
- These drawings check equilibrium, not resistance: the design checks
  (buckling, connections, Eurocode 3) stay in your text.

## Examples

`roof_truss_forces` (pitched Pratt with its forces), `howe_statement` (a
statement), `warren_method_of_joints` (point loads, one inclined),
`pratt_girder_comma` (parallel chords, decimal comma), `portal_frame_truss`
and `portal_frame_rafters`.

## Complete example and appearance

**Required:** `span`; `shape`, `truss`, `panels` and `slope` have a default. The loads
go in `panel_point_load` or `loads`. Everything else has a default.

```json
{
  "structure": "truss", "span": 12, "shape": "pitched", "truss": "pratt", "panels": 6,
  "slope": 25,
  "profiles": {
    "top_chord": "L 70×70×7", "bottom_chord": "L 60×60×6", "verticals": "L 40×40×4",
    "diagonals": "L 50×50×5"
  },
  "panel_point_load": 10,
  "show": {
    "dimensions": true, "profiles": true, "node_numbers": true, "member_labels": false,
    "loads": true, "reactions": "values", "forces": true
  },
  "decimal_sign": ".",
  "style": {
    "top_chord": {"color": "blue!80!black", "width": 2.4},
    "bottom_chord": {"color": "red!80!black", "width": 2.4},
    "verticals": {"color": "gray!60!black"},
    "diagonals": {"color": "orange!80!black", "width": 1.4},
    "loads": {"color": "green!45!black"},
    "nodes": {"fill": "white"}, "member_forces": {"size": 7}, "node_numbers": {"bold": true},
    "V_A": {"color": "violet"}, "V_B": {"color": "violet"},
    "dimensions": {"color": "gray"}
  }
}
```

- **Direction and place:** loads go down; a negative value lifts the roof. `truss` sends
  the diagonals one way (`pratt`) or the other (`howe`).
- **Show or hide:** `show` turns off the loads, the node numbers, the forces or the
  profiles; `"b_18": false`, `"V_B": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("steel_frame", spec)` lists the
  names of a figure.
- **Names:** `members`, `bottom_chord`, `b_1`, `b_2`, `top_chord`, `verticals`,
  `diagonals`, `nodes`, `ground`, `supports`, `dimensions`, `loads`, `load_1`, `load_3`,
  `V_A`, `V_B`, `node_numbers`, `node_1`, `forces`, `member_forces`, `force_b1`,
  `force_b2`, `member_labels`, `dimension_1`, `dimension_2`, `extension_lines`, `slope`,
  `profiles`, `forces_note`, `title`, `scale`...
