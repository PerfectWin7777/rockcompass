# `transient`: RC, RL and RLC circuits

Draws what a circuit does after a switch turns: the charge and the discharge of
a capacitor, the current that settles in a coil, the oscillations of an RLC
circuit, damped or not. The circuit is drawn beside its curves; time constants,
periods, currents and energies are computed.

## Specification

```json
{
  "scene": {
    "type": "rc", "emf": 12, "resistance": 10000, "capacitance": 1e-4
  },
  "results": true
}
```

A specification has one `scene`, chosen by its `type`, and the shared fields
below. The fields of the scene can also be written at the top level, with
`type`. Values are in SI units. The usual symbols are
accepted as field names (`E`, `U0`, `R`, `r`, `L`, `C`, `tau`).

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

## Scene `rc`

A capacitor charged or discharged through a resistor.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `process` | `charge`, `discharge`, `charge_discharge` | `charge` |  |
| `emf` | number (> 0) |  | E in V: the source, or the voltage at the start of a discharge. |
| `resistance` | number (> 0) |  | R, in ohms. |
| `discharge_resistance` | number (> 0) |  | Another R for the discharge that follows the charge. |
| `capacitance` | number (> 0) |  | C, in F. |
| `time_constant` | number (> 0) |  | tau in s: the missing R or C is computed. |
| `curves` | list of `u_C`, `u_R`, `i`, `q` |  |  |
| `duration` | number (> 0) |  | Time shown, in s; five time constants when omitted. |
| `other_resistances` | list of number |  | More curves, for other values of R, in ohms. |
| `points` | list of [number, number] |  | Measured [t, value] points of the first curve, in s and in V or A. |
| `view` | `both`, `circuit`, `graph` | `both` | The circuit and the curves, or one of them. |
| `show` | object (`rc_show`) |  |  |

`rc_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `tangent` | true/false | `true` | The tangent at the origin, which meets the asymptote at t = tau. |
| `marks` | true/false | `true` | The value at t = tau (63 % or 37 %). |
| `circuit` | true/false | `true` | The circuit beside the curves. |
| `curve` | true/false |  | With `statement`: `true` gives the curve and its graduations, for the pupils to read. Without it the axes are left blank. |

Give two of `resistance`, `capacitance` and `time_constant`: the third is
computed. `time_constant` alone is enough for the voltages. `charge_discharge` draws the response to a square signal.

## Scene `rl`

The current that settles in a coil, or dies out.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `process` | `on`, `off`, `on_off` | `on` |  |
| `emf` | number (> 0) |  | E, in V. |
| `resistance` | number (> 0) |  | R in ohms, without the coil's. |
| `coil_resistance` | number (≥ 0) | `0.0` | Resistance r of the coil, in ohms. |
| `inductance` | number (> 0) |  | L, in H. |
| `time_constant` | number (> 0) |  | tau in s: the missing L is computed. |
| `curves` | list of `i`, `u_L`, `u_R` |  |  |
| `duration` | number (> 0) |  |  |
| `other_resistances` | list of number |  | More curves, for other values of R, in ohms. |
| `points` | list of [number, number] |  | Measured [t, value] points of the first curve, in s and in V or A. |
| `view` | `both`, `circuit`, `graph` | `both` | The circuit and the curves, or one of them. |
| `show` | object (`rc_show`) |  |  |

## Scene `rlc`

A charged capacitor joined to a coil: oscillations, damped by the resistance.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `initial_voltage` | number (> 0) |  | Voltage of the capacitor at t = 0, in V. |
| `resistance` | number (≥ 0) | `0.0` | Total resistance R, in ohms; 0 for an ideal LC circuit. |
| `other_resistances` | list of number |  | More curves of u_C, for other resistances. |
| `inductance` | number (> 0) |  | L, in H. |
| `capacitance` | number (> 0) |  | C, in F. |
| `curves` | list of `u_C`, `i`, `energies` |  |  |
| `duration` | number (> 0) |  |  |
| `view` | `both`, `circuit`, `graph` | `both` | The circuit and the curves, or one of them. |
| `period` | number (> 0) |  | Natural period T0 = 2 pi sqrt(L C) in s, given instead of L or C, which is then computed. |
| `show` | object (`rlc_show`) |  |  |

`rlc_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `envelope` | true/false | `true` | The two exponentials that hold the damped oscillations. |
| `period` | true/false | `true` | The pseudo-period between two maxima. |
| `circuit` | true/false | `true` |  |

`curves: ["u_C", "energies"]` adds the energies of the capacitor and of the coil;
`other_resistances` compares regimes on one graph.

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
- In a statement the axes are drawn empty, without a scale that would give the
  answer away.

## Facts

Time constant, half-life, values at t = tau, largest current, charge and energy
stored, steady current, natural and pseudo-period, critical resistance, regime,
logarithmic decrement, successive maxima, and the formulas used.

## Examples

- `lc_energies_french`: voltage, current and energies of an ideal LC circuit, in French
- `rc_capacitance_to_find`: a measured discharge, the capacitance to find
- `rc_charge`: charge of a capacitor, with the tangent and the 63 % mark
- `rc_discharge_french`: discharge, the capacitance found from tau, in French
- `rc_square_wave`: charge then discharge
- `rc_statement`: the exercise, with empty axes
- `rc_three_resistances_french`: the charge for three resistances, on a grid, in French
- `rl_current_settles`: current and voltage of a real coil
- `rl_on_and_off_french`: the current settles then dies out, in French
- `rlc_damped`: damped oscillations with their envelope
- `rlc_three_regimes`: the same circuit with three resistances

## Complete example and appearance

**Required:** the `scene` with its `type` and its data (here `emf`, `resistance` and
`capacitance`). Everything else has a default.

```json
{
  "statement": false, "results": true, "width": 13, "digits": 3, "language": "en",
  "scene": {
    "type": "rc", "process": "charge", "emf": 12, "resistance": 10000, "capacitance": 0.0001,
    "curves": ["u_C", "i"], "view": "both",
    "show": {"tangent": true, "marks": true, "circuit": true}
  },
  "style": {
    "curve_u_c": {"color": "blue!80!black", "width": 1.8},
    "curve_i": {"color": "red!80!black", "width": 1.8},
    "tangent": {"color": "orange!90!black", "line": "dashed"},
    "guides": {"color": "gray", "line": "dotted"},
    "tau": {"color": "black", "label_size": 12},
    "grid": true,
    "C": {"color": "blue!80!black"},
    "R": {"fill": "yellow!40"},
    "generator": {"color": "green!45!black"},
    "results": ["tau", "I_0"]
  }
}
```

- **Direction and place:** `process` is the `charge` or the `discharge`; `view` draws
  the circuit, the graph or both.
- **Show or hide:** `show` turns off the tangent, the marks or the circuit;
  `"tau": false`, `"curve_i": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("transient", spec)` lists the
  names of a figure.
- **Names:** `circuit`, `wires`, `components`, `generator`, `limit`, `E`, `resistor`,
  `R`, `capacitor`, `C`, `arrows`, `current`, `axis_names`, `y_axis_name`, `i`, `grid`,
  `axes`, `ticks`, `x_axis_name`, `t`, `u_C`, `curves`, `curve_u_c`, `guides`,
  `tangent`, `points`, `marks`, `tau`, `curve_i`, `tick_labels`, `results`, `I_0`, `W`.
