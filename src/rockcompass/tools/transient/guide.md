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
| `show` | object (`rc_show`) |  |  |

`rc_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `tangent` | true/false | `true` | The tangent at the origin, which meets the asymptote at t = tau. |
| `marks` | true/false | `true` | The value at t = tau (63 % or 37 %). |
| `circuit` | true/false | `true` | The circuit beside the curves. |

Give two of `resistance`, `capacitance` and `time_constant`: the third is
computed. `charge_discharge` draws the response to a square signal.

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
  computed. When a value is missing the error names it.
- `statement: true` draws the setup and the data without any answer; the same
  specification without it gives the figure of the solution.
- `qualitative: true` writes symbols and needs no numbers.
- `results: true` writes the main computed values under the figure.
- `language: "fr"` translates the words of the figure and writes decimal
  commas; `monochrome: true` replaces colours by greys and dashes.
- In a statement the axes are drawn empty, without a scale that would give the
  answer away.

## Facts

Time constant, half-life, values at t = tau, largest current, charge and energy
stored, steady current, natural and pseudo-period, critical resistance, regime,
logarithmic decrement, successive maxima, and the formulas used.

## Examples

- `lc_energies_french`: voltage, current and energies of an ideal LC circuit, in French
- `rc_charge`: charge of a capacitor, with the tangent and the 63 % mark
- `rc_discharge_french`: discharge, the capacitance found from tau, in French
- `rc_square_wave`: charge then discharge
- `rc_statement`: the exercise, with empty axes
- `rl_current_settles`: current and voltage of a real coil
- `rl_on_and_off_french`: the current settles then dies out, in French
- `rlc_damped`: damped oscillations with their envelope
- `rlc_three_regimes`: the same circuit with three resistances
