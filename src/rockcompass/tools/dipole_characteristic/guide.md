# `dipole_characteristic`: characteristics and operating points

Draws the current-voltage curves of dipoles on one graph: resistors, generators,
motors and electrolysers, diodes, LEDs, Zener diodes, lamps, measured points
with the line that fits them. The operating point of a generator with a
receiver, or with receivers in series, is computed.

## Specification

```json
{
  "dipoles": [
    {"kind": "generator", "emf": 6, "resistance": 5, "label": "\\text{battery}"},
    {"kind": "lamp", "label": "\\text{lamp}",
     "points": [[0.5, 0.12], [1, 0.2], [2, 0.32], [3, 0.41], [4, 0.48], [5, 0.54], [6, 0.59]]}
  ],
  "results": true
}
```

The shared fields are below. Values are in SI units (volts, amperes, ohms,
hertz, seconds). The usual symbols are accepted as field names (`E`, `r`, `R`, `U0`).

| Field | Values | Default | Meaning |
|---|---|---|---|
| `title` | text |  | Title above the figure. |
| `statement` | true/false | `false` | Draw only the setup and the data, for an exercise. |
| `qualitative` | true/false | `false` | Symbols instead of numbers. |
| `results` | true/false | `false` | Write the main computed values under the figure. |
| `width` | number (≥ 5, ≤ 30) | `11.0` | Width of the figure, in cm. |
| `digits` | integer (≥ 2, ≤ 6) | `3` | Significant digits of the values written. |
| `language` | `en`, `fr` | `en` | Language of the words written by the tool. |
| `decimal_sign` | `.`, `,` |  | Decimal sign; a comma in French and a point in English when omitted. |
| `monochrome` | true/false | `false` | Black and grey only, for photocopies. |
| `grid` | true/false |  | Grid lines on the graphs, to read or to plot values. |
| `unknown` | list of text |  | Symbols whose value the reader has to find: ['d'] writes 'd = ?' instead of the value. Giving '?' as a value does it too. |
| `labels` | object `{symbol: name}` |  | Other names for the symbols written by the tool: {'B': 'B_0', 'E_1': 'E_A'}. null hides a label. |
| `dipoles` | list of object (`dipole`) | **required** |  |
| `axes` | `I(U)`, `U(I)` | `I(U)` | What is on the vertical axis. |
| `series` | text |  | Name of the curve of the receivers in series: their voltages are added and the sum is drawn. |
| `voltage_range` | [number, number] |  |  |
| `current_range` | [number, number] |  |  |
| `show` | object (`characteristic_show`) |  |  |

`dipole`: A two-terminal component and its characteristic.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `kind` | `resistor`, `generator`, `current_generator`, `receiver`, `diode`, `led`, `zener`, `lamp`, `measured` | **required** | 'generator': U = E - r I; 'receiver' (motor, electrolyser): U = E' + r' I; 'lamp' and 'measured' go through their 'points'. |
| `resistance` | number (≥ 0) |  | R, or the internal resistance r, in ohms. |
| `emf` | number (> 0) |  | E of a generator, E' of a receiver, in V. |
| `current` | number (> 0) |  | Current of a current generator, in A; for a resistor, the current under 'voltage'. |
| `voltage` | number (> 0) |  | Resistor: a voltage and its 'current' give R. |
| `short_circuit_current` | number (> 0) |  | Generator: E / r in A, instead of r. |
| `threshold` | number (≥ 0) |  | Threshold voltage of a diode, in V (0.6; 1.8 for an LED); voltage of a Zener diode. |
| `points` | list of [number, number] |  | Measured [U, I] points, in V and A. |
| `fit` | true/false | `false` | 'measured': the straight line through the points (least squares), with the R, or the E and r, that it gives. |
| `label` | text |  |  |

`characteristic_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `curves` | true/false | `true` | The curves; false leaves the axes to draw on. |
| `operating_point` | true/false | `true` | Where a generator and a receiver meet. |
| `intercepts` | true/false | `true` | E and the short-circuit current on the axes. |
| `grid` | true/false | `true` |  |

Points are `[U, I]` pairs whatever the axes. A lamp is a smooth curve through its
points that never overshoots them; `measured` with `fit: true` draws the least
squares line, which gives R, or E and r when the voltage falls.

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
- An ideal generator says so: `resistance: 0`.
- In a statement the line of the generator is left for the student to draw.

## Facts

Short-circuit current, emf and resistances found by the fitted line with its R2,
resistance of a lamp at each point, and for each operating point its voltage,
its current and the power exchanged.

## Examples

- `battery_and_resistor`: a real battery and a resistor
- `diode_threshold`: a diode and a resistor
- `lamp_operating_point_french`: the operating point of a lamp, in French
- `led_with_its_resistor`: the LED, its resistor and their sum against the generator
- `measured_generator_fit`: E and r from measured points
- `motor_and_generator_statement`: a motor and its generator, as an exercise
- `resistor_measured_french`: R from measured points, in French
- `zener_diode`: a Zener diode in both directions

## Complete example and appearance

**Required:** `dipoles`, each with its `kind` and its data, or its measured points.
Everything else has a default.

```json
{
  "statement": false, "results": true, "width": 11, "digits": 3, "language": "en",
  "dipoles": [
    {"kind": "generator", "resistance": 5, "emf": 5, "label": "G"},
    {"kind": "led", "resistance": 10, "threshold": 1.8, "label": "\\text{LED}"},
    {"kind": "resistor", "resistance": 100, "label": "R"}
  ],
  "axes": "I(U)", "series": "R + \\text{LED}", "voltage_range": [0, 6],
  "current_range": [0, 0.05],
  "show": {"curves": true, "operating_point": true, "intercepts": true, "grid": true},
  "style": {
    "G": {"color": "blue!80!black", "width": 1.8},
    "LED": {"color": "red!80!black", "width": 1.8, "label": "LED"},
    "R": {"color": "gray", "line": "dashed"},
    "R+LED": {"color": "orange!90!black", "width": 1.8},
    "P": {"color": "black", "fill": "yellow", "size": 1.6},
    "guides": {"line": "dotted"}, "grid": {"color": "gray!30"}, "results": ["U_P", "I_P"]
  }
}
```

- **Direction and place:** `axes` puts the voltage or the current across (`I(U)` or
  `U(I)`), `series` adds two dipoles.
- **Show or hide:** `show` turns off the curves, the operating point, the intercepts or
  the grid; `"R": false` hides a curve, `"guides": false` the dashed lines.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("dipole_characteristic", spec)`
  lists the names of a figure.
- **Names:** `grid`, `axes`, `ticks`, `axis_names`, `x_axis_name`, `U`, `y_axis_name`,
  `I`, `dipole_1`, `curves`, `curve_names`, `G`, `dipole_2`, `LED`, `dipole_3`, `R`,
  `series`, `R+LED`, `points`, `intercepts`, `E`, `guides`, `operating_point`, `P`,
  `tick_labels`, `results`, `U_P`, `I_P`.
