# `electric_field`: electric fields, with their lines computed

Draws the figures of electrostatics: point charges with their field lines and
equipotentials, the field at a point, Coulomb forces, the plane capacitor, the
charged pendulum and the dipole. Field lines are integrated from Coulomb's law
and equipotentials are level curves of the computed potential: nothing is
sketched by hand.

## Specification

```json
{
  "scene": {
    "type": "charges",
    "charges": [{"q": 3e-9, "at": [0, 0], "label": "q_A"}, {"q": -2e-9, "at": [6, 0], "label": "q_B"}],
    "probes": [{"at": [2.5, 3.5], "label": "M"}]
  }
}
```

A specification has one `scene`, chosen by its `type`, and the shared fields
below. The fields of the scene can also be written at the top level, with
`type`. Values are in SI units (coulombs, volts, teslas, amperes, kilograms),
except lengths, which are in the scene's `length_unit`. The usual symbols are
accepted as field names (`U`, `d`, `E`, `m`, `alpha`).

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

## Scene `charges`

Point charges, their field lines and equipotentials, the field at probes, the forces.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `charges` | list of object (`charge`) | **required** |  |
| `probes` | list of object (`probe`) |  |  |
| `lines_per_charge` | integer (≥ 4, ≤ 32) | `12` | Field lines of the largest charge; the others in proportion to their charge. |
| `potential_levels` | list of number |  | Potentials of the equipotentials, in V. Chosen when omitted. |
| `x_range` | [number, number] |  |  |
| `y_range` | [number, number] |  |  |
| `length_unit` | `m`, `cm`, `mm`, `nm` | `cm` |  |
| `show` | object (`charges_show`) |  |  |

`charge`: A point charge.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `q` | number | **required** | Charge in coulombs (2e-9), or a relative value in a qualitative figure. |
| `at` | [number, number] | **required** | Position, in the scene's length unit. |
| `label` | text |  | Name beside it, e.g. 'q_A'. Default: q_1, q_2... |

`probe`: A point where the field and the potential are computed.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `at` | [number, number] | **required** |  |
| `label` | text |  | Name of the point, e.g. 'M'. |
| `charge` | number |  | A charge q0 placed there, in C: the force on it is drawn. |

`charges_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `field_lines` | true/false | `true` |  |
| `equipotentials` | true/false | `false` |  |
| `potentials` | true/false | `true` | The potential written on each equipotential. |
| `field_vectors` | true/false | `true` | The field vector at each probe. |
| `contributions` | true/false | `true` | The field of each charge at the probes, dashed. |
| `forces` | true/false | `true` | The Coulomb force on each charge. |
| `null_point` | true/false | `true` | The point where the field vanishes. |
| `values` | true/false | `true` | The value of each charge beside its name. |
| `distances` | true/false | `false` | The distances between the charges (always drawn in a statement). |
| `grid` | true/false | `false` |  |

The number of lines of a charge is proportional to its size
(`lines_per_charge` for the largest). A field line starts on a positive charge
and ends on a negative one or leaves the frame.

## Scene `capacitor`

Two parallel charged plates: uniform field, equipotentials, capacitance, a charged body between them.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `voltage` | number (> 0) |  | Voltage between the plates, in V. |
| `gap` | number (> 0) |  | Distance between the plates, in the length unit. |
| `electric_field` | number (> 0) |  | Field between the plates, in V/m, given instead of the voltage or of the distance, which is then computed. |
| `area` | number (> 0) |  | Area of a plate in cm2: capacitance, charge and energy. |
| `capacitance` | number (> 0) |  | In F, given instead of the distance or of the area, which is then computed. |
| `relative_permittivity` | number (≥ 1) | `1.0` | Relative permittivity of the insulator. |
| `dielectric` | text |  | Name of the insulator between the plates. |
| `orientation` | `horizontal`, `vertical` | `horizontal` | The plates lie flat or stand. |
| `positive_plate` | `top`, `bottom`, `left`, `right` | `top` |  |
| `points` | list of object (`capacitor_point`) |  |  |
| `body` | object (`capacitor_charge`) |  |  |
| `plate_labels` | [text, text] |  | Names of the positive and negative plates, e.g. ['A', 'B']. |
| `length_unit` | `m`, `cm`, `mm`, `nm` | `cm` |  |
| `g` | number (> 0) | `9.8` |  |
| `show` | object (`capacitor_show`) |  |  |

`capacitor_point`: A point between the plates.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `distance` | number (≥ 0) | **required** | Distance from the negative plate, in the length unit. |
| `along` | number (≥ 0, ≤ 1) | `0.5` | Place along the plates, from 0 to 1. |
| `label` | text |  |  |

`capacitor_charge`: A charged body between the plates (an oil drop, an electron, a dust grain).

| Field | Values | Default | Meaning |
|---|---|---|---|
| `q` | number | **required** | Its charge, in C. |
| `mass` | number (> 0) |  | Its mass in kg: its weight is drawn, and the voltage that holds it still is computed. |
| `distance` | number (≥ 0) |  | Distance from the negative plate; the middle when omitted. |
| `along` | number (≥ 0, ≤ 1) | `0.72` |  |
| `label` | text |  |  |

`capacitor_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `field_lines` | true/false | `true` |  |
| `fringe` | true/false | `false` | The curved field lines at the ends of the plates. |
| `equipotentials` | true/false | `false` |  |
| `circuit` | true/false | `false` | The battery and the wires that charge the plates. |
| `forces` | true/false | `true` | The forces on the charged body. |

## Scene `pendulum`

A charged ball on a thread, or a rod with a charged end, in equilibrium in an electric field.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `support` | `thread`, `rod` | `thread` | A light thread, or a uniform rod that turns around O with the charge at its end. |
| `charge` | number |  | Charge of the ball, in C. |
| `mass` | number (> 0) |  | Mass of the ball (of the rod), in kg. |
| `electric_field` | number (> 0) |  | Uniform field, in V/m. |
| `field_direction` | `right`, `left` | `right` |  |
| `voltage` | number (> 0) |  | Or the voltage between two vertical plates, in V. |
| `gap` | number (> 0) |  | And their distance, in the length unit. |
| `angle` | number (> 0, < 90) |  | Angle at equilibrium, in degrees; then the one missing among charge, mass and field is computed. |
| `length` | number (> 0) |  | Length of the thread or rod, in the length unit. |
| `length_unit` | `m`, `cm`, `mm`, `nm` | `cm` |  |
| `g` | number (> 0) | `9.8` |  |
| `sign` | `+`, `-` | `+` | Sign of the charge when its value is not given. |
| `show` | object (`pendulum_show`) |  |  |

`pendulum_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `forces` | true/false | `true` |  |
| `force_triangle` | true/false | `false` | The three forces put end to end beside the figure. |
| `angle` | true/false | `true` |  |

Give all but one of charge, mass, field (or voltage and gap) and angle: the
missing one is computed from the equilibrium. If all are given and disagree,
an error says so. A `rod` is uniform, turns around O and carries the charge at
its end: tan(alpha) = 2 |q| E / (m g).

## Scene `dipole`

An electric dipole in a uniform field: forces, couple, energy.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `charge` | number (> 0) |  | Size q of each charge, in C. |
| `separation` | number (> 0) |  | Distance between the charges, in the length unit. |
| `moment` | number (> 0) |  | Or the dipole moment p = q d, in C m. |
| `electric_field` | number (> 0) |  | Uniform field, in V/m. |
| `angle` | number (≥ -180, ≤ 180) | `50.0` | Angle from the field to the dipole moment, in degrees. |
| `length_unit` | `m`, `cm`, `mm`, `nm` | `cm` |  |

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
- Only ratios matter in a qualitative figure: charges may be 1, -1, 2.
- Turn `field_lines` off when only the vectors at a point are asked.

## Facts

Forces between the charges, field and potential at each probe, points where
the field vanishes, field, capacitance, charge and energy of a capacitor,
potentials of its points, voltage that holds a drop still, angle, tension and
the computed datum of a pendulum, couple and energy of a dipole, and the
formulas used.

## Examples

- `capacitor_gap_to_find_french`: the voltage and the field are given, the distance is the unknown, in French
- `capacitor_potentials`: a capacitor with its battery, equipotentials and the potential of two points
- `charged_pendulum`: a charged ball between two vertical plates, with the triangle of forces
- `dipole_couple`: a dipole in a uniform field
- `dipole_field`: field lines and equipotentials of two opposite charges
- `field_at_a_point`: the field of two charges at a point M, contributions and sum
- `millikan_drop`: an oil drop held still between two plates
- `quadrupole`: four alternate charges, qualitative
- `rod_statement_french`: a charged rod in equilibrium, statement in French
- `triangle_statement`: three charges on a triangle, statement
- `two_like_charges`: two positive charges, their forces and the point where E = 0

## Complete example and appearance

**Required:** the `scene` with its `type`, and what makes the field (here the `charges`,
with their value `q` and their place `at`). Everything else has a default.

```json
{
  "title": "Field of a positive and a negative charge",
  "statement": false, "results": false, "width": 13, "digits": 3, "language": "en",
  "scene": {
    "type": "charges",
    "charges": [{"q": 2e-09, "at": [-3, 0]}, {"q": -2e-09, "at": [3, 0]}],
    "lines_per_charge": 12, "length_unit": "cm",
    "show": {
      "field_lines": true, "equipotentials": true, "potentials": true, "field_vectors": true,
      "contributions": true, "forces": false, "null_point": true, "values": true,
      "distances": false, "grid": false
    }
  },
  "style": {
    "field_lines": {"color": "orange!90!black", "width": 0.9, "count": 16},
    "equipotentials": {"color": "blue!60", "line": "dashed"},
    "potentials": {"size": 7, "color": "blue!80!black"},
    "positive": {"fill": "red!30"},
    "negative": {"fill": "blue!25"},
    "charges": {"size": 1.3}, "q_1": {"label": "q_A"}, "q_2": {"label": "q_B"},
    "frame": {"show": false}, "title": {"size": 10}
  }
}
```

- **Direction and place:** field lines leave the positive charges and reach the negative
  ones: change the sign of `q` to turn them round. In a plane capacitor,
  `field_direction` and `orientation` turn everything.
- **Show or hide:** `show` turns off the lines, the equipotentials, the vectors or the
  values; `"potentials": false`, `"q_2": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("electric_field", spec)` lists
  the names of a figure.
- **Names:** `grid`, `equipotentials`, `potentials`, `field_lines`, `arrows`, `frame`,
  `charges`, `positive`, `charge_1`, `negative`, `charge_2`, `vectors`, `force`,
  `null_point`, `charge_names`, `q_1`, `q_2`, `data`, `d`, `title`.
