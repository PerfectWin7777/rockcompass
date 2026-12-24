# `reaction_kinetics`: rates, orders and activation energies

Draws the kinetics of a reaction: a concentration against time with its half-life
and tangents, computed from a rate law of order 0, 1 or 2 or drawn through
measured points; the straight lines that tell the order; the Arrhenius line and
its activation energy; the energies of the molecules at several temperatures.

## Specification

```json
{
  "title": "Hydrogen peroxide left in a solution",
  "scene": {
    "type": "progress",
    "species": "H2O2",
    "unit": "mmol/L",
    "time_unit": "min",
    "measurements": [[0, 80], [5, 61], [10, 47], [15, 37], [20, 29], [30, 18], [40, 11.5], [60, 4.8]],
    "final": 0,
    "duration": 60,
    "tangents": [0, 20],
    "x_step": 10,
    "y_step": 20,
    "show": {
      "curve": true,
      "points": true,
      "half_life": true,
      "limit": false,
      "grid": true
    }
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "curve": {"color": "blue!70!black", "width": 1.8},
    "measurements": {"color": "black", "marker": "cross", "size": 1.2},
    "tangent_1": {"color": "red!80!black", "width": 0.9},
    "tangent_2": {"color": "teal", "width": 0.9},
    "half_life_guides": {"color": "orange!90!black", "line": "dashed"},
    "grid": {"color": "gray!30", "width": 0.3},
    "axis_names": {"size": 11},
    "tick_labels": {"size": 8},
    "text": {"size": 9, "font": "serif"}
  }
}
```

Only the data of the exercise are required; every other field has a default.

A specification has one `scene`, chosen by its `type`, and the shared fields
below. The fields of the scene can also be written at the top level, with
`type`.

A number can also be a text with its unit: `"0,1 mol/L"`, `"25 mL"`, `"10 min"`,
`"50 kJ/mol"`. It is converted, and a unit of another kind is refused. Formulas
are written as people type them: `CH3COOH`, `Fe2+`, `SO4^2-`.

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
| `labels` | object |  | Other names for the symbols written by the tool: {'B': 'B_0', 'E_1': 'E_A'}. null hides a label. |
| `concentration_unit` | `mol/L`, `mol.L-1`, `mol/dm3`, `mol.dm-3`, `M` |  | How concentrations are written; mol/L in English and mol.L-1 in French when omitted. |
| `volume_unit` | `mL`, `cm3` | `mL` | How volumes are written. |

## Scene `progress`

A concentration (or an amount, a volume, a pressure) against time.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `species` | text |  | Formula of the species followed: 'H2O2' gives the axis [H2O2]. |
| `symbol` | text |  | Or another name of the vertical axis: 'n(I_2)', 'V', 'x'. |
| `unit` | text |  | Unit of the vertical axis: 'mol/L' (default), 'mmol/L', 'mol', 'mL', 'kPa'. |
| `order` | `0`, `1`, `2` | `1` | Order of the reaction. |
| `rate_constant` | number (> 0) |  | k, in the units of the axes: per time unit for order 1. |
| `half_life` | number (> 0) |  | Or the half-life: k is computed. |
| `initial` | number (> 0) |  | Value at t = 0. |
| `coefficient` | number (> 0, ≤ 12) | `1.0` | Coefficient of the species in the equation: rate = -1/a d[A]/dt. |
| `product` | text |  | A product drawn too, from its formula. |
| `product_coefficient` | number (> 0, ≤ 12) | `1.0` |  |
| `measurements` | list of [number, number] |  | Measured points [t, value]. Without a rate constant the curve goes through them. |
| `final` | number (≥ 0) |  | Measured points: the value reached at the end, when it is known. |
| `tangents` | list of number |  | Times where the tangent is drawn and the rate computed; 0 for the initial rate. |
| `others` | list of object (`run`) |  | More curves: another k, concentration or temperature. |
| `temperature` | number (> -273.15) |  | Temperature of the main curve, in degrees C. |
| `activation_energy` | number (> 0) |  | In kJ/mol, for the curves at other temperatures. |
| `label` | text |  | Name of the main curve, when there are several. |
| `time_unit` | `s`, `ms`, `min`, `h`, `day`, `year` | `s` |  |
| `duration` | number (> 0) |  | End of the time axis. |
| `x_step` | number (> 0) |  | Graduations of the horizontal axis every so many units of time; chosen when omitted. |
| `y_step` | number (> 0) |  | Graduations of the vertical axis every so many units. |
| `show` | object (`progress_show`) |  |  |

`run`: another curve of the same reaction.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `rate_constant` | number (> 0) |  |  |
| `initial` | number (> 0) |  |  |
| `temperature` | number (> -273.15) |  | In degrees C: k is computed from the main curve's with 'activation_energy'. |
| `label` | text |  |  |

`progress_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `half_life` | true/false | `true` | The half-life, or the time when half of the change is done. |
| `half_lives` | integer (≥ 1, ≤ 5) | `1` | How many successive half-lives. |
| `limit` | true/false | `true` | The final value, as a dashed line. |
| `points` | true/false | `true` |  |
| `curve` | true/false | `true` | The curve; false for the points alone. |
| `grid` | true/false | `true` |  |

Give `rate_constant` or `half_life` with `initial`, or `measurements`. With points,
a reactant that has not reached a plateau is taken as used up at the end; for a
product, give `final`, or the half-reaction time is left out.

## Scene `linear`

C, ln C or 1/C against time: the straight one tells the order.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `measurements` | list of [number, number] | **required** | Measured points [t, concentration]. |
| `orders` | list of `0`, `1`, `2` |  | Orders tried, one graph for each. |
| `species` | text |  |  |
| `unit` | text |  |  |
| `coefficient` | number (> 0, ≤ 12) | `1.0` |  |
| `time_unit` | `s`, `ms`, `min`, `h`, `day`, `year` | `s` |  |
| `grid` | true/false | `true` |  |

`orders: [0, 1, 2]` puts the three graphs side by side; the best line tells the
order.

## Scene `arrhenius`

ln k against 1/T: the slope gives the activation energy.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `measurements` | list of [number, number] | **required** | Points [temperature, k]. |
| `temperature_unit` | `C`, `K` | `C` | Unit of the temperatures given. |
| `rate_unit` | text |  | Unit of k, written with the results: 's-1', 'L/mol/s'. |
| `grid` | true/false | `true` |  |

ln k against 1/T, with the line of least squares.

## Scene `boltzmann`

How many molecules have each energy, and the share above the activation energy.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `temperatures` | list of number | **required** | In degrees C. |
| `activation_energy` | number (> 0, ≤ 1000) |  | In kJ/mol. |
| `catalysed_energy` | number (> 0, ≤ 1000) |  | Activation energy with a catalyst, in kJ/mol. |
| `shade` | true/false | `true` | Fill the area of the molecules that can react. |

## Look

Every element of the figure has a name. In the `style`, a name takes a colour (`"curve": "red"`), `false` to hide it, or an
object: `color`, `fill`, `width` (pt), `line` (`solid`, `dashed`, `dotted`), `size`, `head`, `opacity`, `label` (another
name), `position` and `shift` (where its name goes), `label_color`, `label_size`, `bold`, `italic`. `size` is a factor for a
point or a symbol (`1` is its usual size, `1.5` already stands out) and a size in pt for a text. The most precise name
wins, and `rockcompass elements reaction_kinetics SPEC.json` lists the names of a figure.

| Part of the figure | Names |
|---|---|
| Scene `progress` | `curve` (`curve_1`...), `product_curve`, `measurements`, `tangents`, `contact_points`, `rate_labels`, `half_life_guides`, `half_life_points`, `half_life_labels`, `level_labels`, `legend` |
| Scenes `linear` and `arrhenius` | `measurements`, `fit_line` (`line_1`, `line_2`, `line_3`), `fit_labels`, `graph_names`, `slope` |
| Scene `boltzmann` | `curves` (`curve_1`...), `areas`, `catalysed_area`, `energy_lines` (`activation_line`, `catalysed_line`), `energy_labels`, `legend` |
| The graph | `axes`, `x_axis_name`, `y_axis_name`, `ticks`, `tick_labels`, `grid` |
| In every figure | `title`, `data`, `results`, `text`, `labels`, `values`, `lines`, `fills`, `all`, and each symbol written |

## Rules

- Give the data of the exercise and nothing else: what follows from them is
  computed. When a value is missing the error names it, and when the data
  disagree it says by how much.
- `"?"` in place of a value, or its symbol in `unknown`, writes `C_A = ?` on the
  figure. `labels` renames what the tool writes, and `null` hides a label.
- `statement: true` keeps the data and leaves the answers out; the same
  specification without it gives the figure of the solution.
- `qualitative: true` draws the shapes with symbols and needs no numbers.
- `results: true` writes the main computed values under the figure.
- `language: "fr"` translates the words of the figure and writes decimal
  commas; `monochrome: true` replaces colours by greys and dashes, and keeps the colours that the `style` gives.

## Facts

Rate constant, half-lives, rates at the times asked, the coefficient of
determination of each order and the best one, activation energy and
pre-exponential factor, share of the molecules above the activation energy.

## Examples

- `arrhenius_line`: the Arrhenius line and its activation energy
- `complete`: every main field and the look of each element, as shown at the top of this guide.
- `energy_distribution`: energies of the molecules at two temperatures, with a catalyst
- `first_order_half_lives`: successive half-lives of a first order reaction
- `first_order_line_french`: ln C against time, in French
- `hydrogen_peroxide_french`: measured points with two tangents, in French
- `iodine_statement_french`: iodine formed, for an exercise, in French
- `reactant_and_product`: a reactant and its product
- `three_temperatures_french`: the same reaction at three temperatures, in French
- `which_order`: the graphs of orders 0, 1 and 2 of the same points
