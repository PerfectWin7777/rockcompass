# `magnetic_field`: magnetic fields of currents and magnets

Draws the field lines of long wires, loops, flat coils, Helmholtz coils and
solenoids, of bar and horseshoe magnets, compass needles, and the compass that
measures the field of a coil against the Earth's. The field of the currents
is computed exactly (Biot and Savart, with elliptic integrals for the loops).

## Specification

```json
{
  "scene": {
    "type": "coils", "length_unit": "cm",
    "coils": [{"radius": 2.5, "length": 20, "turns": 400, "current": 2}]
  }
}
```

A specification has one `scene`, chosen by its `type`, and the shared fields
below. The fields of the scene can also be written at the top level, with
`type`. Values are in SI units (coulombs, volts, teslas, amperes, kilograms),
except lengths, which are in the scene's `length_unit`. The usual symbols are
accepted as field names (`I`, `N`, `R`, `L`, `B_H`).

A number can also be a text with its unit: `"400 V"`, `"1,5 mT"`, `"5 mm"`,
`"2e7 m/s"`, `"1.6 × 10^-19 C"`. It is converted, and a unit of another kind is
refused.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `title` | text |  | Title above the figure. |
| `statement` | true/false | `false` | Draw only the setup and the data, for an exercise. |
| `qualitative` | true/false | `false` | Symbols instead of numbers. |
| `results` | true/false | `false` | Write the main computed values under the figure. |
| `width` | number (≥ 5, ≤ 30) | `13.0` | Width of the figure, in cm. |
| `digits` | integer (≥ 2, ≤ 6) | `3` | Significant digits of the values written. |
| `language` | `en`, `fr` | `en` | Language of the words written by the tool. |
| `decimal_sign` | `.`, `,` |  | Decimal sign; a comma in French and a point in English when omitted. |
| `monochrome` | true/false | `false` | Black and grey only, for photocopies. |
| `grid` | true/false |  | Grid lines on the graphs, to read or to plot values. |
| `unknown` | list of text |  | Symbols whose value the reader has to find: ['d'] writes 'd = ?' instead of the value. Giving '?' as a value does it too. |
| `labels` | object `{symbol: name}` |  | Other names for the symbols written by the tool: {'B': 'B_0', 'E_1': 'E_A'}. null hides a label. |

## Scene `wires`

Long parallel wires seen end on: circular field lines, the field at points, the forces.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `wires` | list of object (`wire`) | **required** |  |
| `points` | list of object (`field_point`) |  |  |
| `x_range` | [number, number] |  |  |
| `y_range` | [number, number] |  |  |
| `lines` | integer (≥ 2, ≤ 14) | `6` | Number of field lines around the strongest wire. |
| `length_unit` | `m`, `cm`, `mm` | `cm` |  |
| `show` | object (`wires_show`) |  |  |

`wire`: A long straight wire across the page.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `at` | [number, number] | `[0.0, 0.0]` |  |
| `current` | number (> 0) |  | Current, in A. |
| `direction` | `out`, `in` | `out` | Current towards the reader ('out') or away ('in'). |
| `label` | text |  |  |

`field_point`: A point where the field is computed and drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `at` | [number, number] | **required** |  |
| `label` | text |  |  |

`wires_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `field_lines` | true/false | `true` |  |
| `contributions` | true/false | `true` | The field of each wire at the points, dashed. |
| `forces` | true/false | `false` | The force between the wires, per metre. |
| `currents` | true/false | `true` | The value of each current. |

## Scene `coils`

Coaxial coils cut by a plane through their axis: exact field lines and field values.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `coils` | list of object (`coil`) | **required** |  |
| `points` | list of object (`field_point`) |  |  |
| `field` | number (> 0) |  | Field wanted at the centre, in T: what is missing of one coil, its turns or its current, is computed. |
| `view` | `field`, `graph`, `both` | `field` | The coils and their field, the curve of B along the axis, or both. |
| `lines` | integer (≥ 2, ≤ 14) | `7` | Field lines through the first coil. |
| `formula` | `auto`, `long`, `exact` | `auto` | Field at the centre of a solenoid: 'long' for the school formula mu0 N I / L, 'exact' for the one with its radius, mu0 N I / sqrt(L^2 + 4 R^2). By default the first when L is at least 10 R (they differ by less than 2 %). The one used is written with the results. |
| `core_permeability` | number (> 1) |  | Relative permeability of an iron core that fills a long solenoid; its field is multiplied by it. |
| `length_unit` | `m`, `cm`, `mm` | `cm` |  |
| `show` | object (`coils_show`) |  |  |

`coil`: A loop, a flat coil (no length) or a solenoid, its axis along x.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `radius` | number (> 0) | **required** | Radius of the turns. |
| `length` | number (≥ 0) | `0.0` | Length along the axis: 0 for a loop or a flat coil. |
| `turns` | integer (≥ 1, ≤ 1e+06) | `1` |  |
| `current` | number (> 0) |  | Current, in A. |
| `position` | number | `0.0` | Abscissa of its centre on the axis. |
| `top_current` | `out`, `in` | `out` | Current in the upper half of the turns: towards the reader ('out', the field points right) or away ('in', left). |

`coils_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `field_lines` | true/false | `true` |  |
| `faces` | true/false | `true` | The names of the north and south faces. |
| `axis_field` | true/false | `true` | The field vector at the centre. |
| `dimensions` | true/false | `true` |  |
| `graph` | true/false | `false` | The curve of B along the axis, under the figure. |

## Scene `magnets`

Bar and horseshoe magnets, their field lines and compass needles.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `magnets` | list of object (`magnet`) | **required** |  |
| `needles` | list of [number, number] |  | Places of compass needles, in cm. |
| `points` | list of object (`field_point`) |  |  |
| `lines` | integer (≥ 4, ≤ 40) | `14` | Field lines of the strongest north pole. |
| `x_range` | [number, number] |  |  |
| `y_range` | [number, number] |  |  |
| `show` | object (`magnets_show`) |  |  |

`magnet`: A bar magnet, or a horseshoe magnet.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `kind` | `bar`, `horseshoe` | `bar` |  |
| `at` | [number, number] | `[0.0, 0.0]` | Its centre, in cm on the figure (between the arms for a horseshoe). |
| `angle` | number | `0.0` | Direction of its north pole, in degrees from the x axis; for a horseshoe, the direction it opens to (north arm on the left of that direction). |
| `length` | number (> 0, ≤ 20) | `4.0` | Length, in cm. |
| `width` | number (> 0, ≤ 10) | `1.1` | Width of a bar or of an arm, in cm. |
| `gap` | number (> 0, ≤ 10) | `2.2` | Horseshoe: distance between the arms, in cm. |
| `strength` | number (> 0) | `1.0` | Relative strength. |

`magnets_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `field_lines` | true/false | `true` |  |
| `pole_names` | true/false | `true` |  |

Magnets are drawn with poles modelled as spread magnetic charges: the shape of
the lines is right, no value in teslas is given.

## Scene `compass`

A compass at the centre of a coil: the coil's field added to the Earth's horizontal component.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `earth_field` | number (> 0) | `2e-05` | Horizontal component of the Earth's field, in T. |
| `coil_field` | number (> 0) |  | Field of the coil at the compass, in T. |
| `turns` | integer (≥ 1) |  | Or the coil: its turns, |
| `current` | number (> 0) |  | its current in A, |
| `radius` | number (> 0) |  | and its radius (flat coil), |
| `length` | number (> 0) |  | or its length (long solenoid). |
| `deviation` | number (> 0, < 90) |  | Or the angle turned by the needle, in degrees; the coil's field is then computed. |
| `coil_direction` | `east`, `west` | `east` |  |
| `length_unit` | `m`, `cm`, `mm` | `cm` |  |

## Rules

- Give the data of the exercise and nothing else: what follows from them is
  computed. When a value is missing the error names it, and when the data
  disagree it says by how much.
- `"?"` in place of a value, or its symbol in `unknown`, writes `d = ?` on the
  figure: `{"gap": "?"}` when the value is not known, `"unknown": ["d"]` to hide
  one that is given and still draw to scale.
- `labels` renames what the tool writes, `{"B": "B_0", "F_1": "F_{A}"}`, and
  `null` hides a label.
- `grid: true` draws grid lines on the graphs, empty ones too.
- `statement: true` draws the setup and the data without any answer; the same
  specification without it gives the figure of the solution. An exercise may
  lack data: what is given is written, the rest stays a symbol.
- `qualitative: true` writes symbols and needs no numbers.
- `results: true` writes the main computed values under the figure.
- `language: "fr"` translates the words of the figure and writes decimal
  commas; `monochrome: true` replaces colours by greys and dashes, and keeps the colours that the `style` gives.
- A current is `out` (towards the reader, a dot) or `in` (away, a cross).

## Facts

Direction and value of the field at each point, contribution of each wire,
forces between wires, field at the centre of each coil, long-solenoid formula
beside the exact value, inductance, north face, deviation of the compass and
total field, and the formulas used.

## Examples

- `bar_magnet_needles`: a bar magnet with four compass needles
- `compass_in_a_solenoid`: a compass in a solenoid at right angles to the Earth's field, in French
- `current_loop`: a circular loop
- `helmholtz_coils`: two Helmholtz coils and the field along their axis
- `horseshoe_magnet`: a horseshoe magnet
- `opposite_wires_field`: two opposite currents and the field at a point
- `parallel_wires_same_current`: two equal currents that attract each other
- `solenoid`: a solenoid
- `solenoid_statement`: a solenoid, statement: find the faces and the field
- `straight_wire`: a long straight wire and the field at M
- `two_magnets_repel`: two magnets, like poles face to face

## Complete example and appearance

**Required:** the `scene` with its `type` and its data (here the `wires`, each with its
place `at` and its `current`). Everything else has a default.

```json
{
  "statement": false, "results": true, "width": 13, "digits": 3, "language": "en",
  "scene": {
    "type": "wires",
    "wires": [{"at": [-2, 0], "current": 5, "direction": "out"}, {"at": [2, 0], "current": 5}],
    "lines": 6, "length_unit": "cm",
    "show": {"field_lines": true, "contributions": true, "forces": true, "currents": true}
  },
  "style": {
    "field_lines": {"color": "teal", "width": 0.9},
    "wires": {"fill": "orange!40", "size": 1.3},
    "F_1": {"color": "blue", "width": 2},
    "F_2": {"color": "blue", "width": 2},
    "wire_names": {"color": "red!80!black"},
    "I_2": {"label": "I'"},
    "frame": {"color": "gray!50", "line": "dashed"},
    "results": {"color": "blue"}
  }
}
```

- **Direction and place:** each wire has its `direction` (`out` or `in`); the lines turn
  and the forces attract or repel accordingly. `coil_direction` turns a coil.
- **Show or hide:** `show` turns off the lines, the forces or the currents;
  `"F_2": false`, `"data": false` or `"wire_names": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("magnetic_field", spec)` lists
  the names of a figure.
- **Names:** `magnetic_field`, `arrows`, `field_lines`, `frame`, `symbols`, `current`,
  `wires`, `wire_1`, `wire_2`, `vectors`, `force`, `F_1`, `F_2`, `wire_names`, `I_1`,
  `I_2`, `data`, `d`, `results`, `F_1/L`, `F_2/L`.
