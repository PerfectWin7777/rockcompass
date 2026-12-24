# `induction`: electromagnetic induction

Draws a rod pulled along rails, a magnet and a coil (Lenz's law), a frame that
crosses a field, the alternator, a coil in a changing field, self-induction
and the transformer. Fluxes, emfs, currents and forces are computed, their
directions follow from e = -dPhi/dt, and the signals are drawn against time.

## Specification

```json
{
  "scene": {
    "type": "moving_rod", "field": 0.5, "length": 20, "speed": 4,
    "resistance": 0.8, "direction": "in"
  }
}
```

A specification has one `scene`, chosen by its `type`, and the shared fields
below. The fields of the scene can also be written at the top level, with
`type`. Values are in SI units (coulombs, volts, teslas, amperes, kilograms),
except lengths, which are in the scene's `length_unit`. The usual symbols are
accepted as field names (`B`, `L`, `v`, `R`, `N`, `S`, `N1`, `U1`).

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

## Scene `moving_rod`

A rod pulled along two rails joined by a resistor, seen from above.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `field` | number (> 0) |  | B, in T. |
| `length` | number (> 0) |  | Distance between the rails. |
| `length_unit` | `m`, `cm`, `mm` | `cm` |  |
| `speed` | number (> 0) |  | Constant speed of the rod, in m/s. |
| `resistance` | number (> 0) |  | Resistance of the circuit, in ohms. |
| `direction` | `out`, `in` | `out` | B towards the reader or away. |
| `motion` | `right`, `left` | `right` |  |
| `mass` | number (> 0) |  | Mass of the rod in kg: time constant of the braking. |
| `emf` | number (> 0) |  | Size of the induced emf in V, given instead of the speed, the field or the length, which is then computed. |
| `pulling_force` | number (> 0) |  | Constant pulling force in N, instead of the speed: the limit speed is computed. |
| `open_circuit` | true/false | `false` | A voltmeter instead of the resistor: an emf, no current. |

With `pulling_force` instead of `speed`, the rod reaches the limit speed
F R / (B L)^2. With `mass` the facts give the time constant m R / (B L)^2.

## Scene `magnet_coil`

A magnet moved towards or away from a coil joined to a galvanometer.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `pole` | `N`, `S` | `N` | Pole that faces the coil. |
| `motion` | `towards`, `away`, `still` | `towards` |  |
| `turns` | integer (≥ 1, ≤ 100000) |  |  |
| `flux_change` | number |  | Change of the flux through one turn, in Wb. |
| `duration` | number (> 0) |  | Duration of that change, in s: the mean emf is computed. |
| `resistance` | number (> 0) |  |  |

## Scene `moving_loop`

A rectangular frame that crosses a region of uniform field at constant speed.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `field` | number (> 0) |  | B, in T. |
| `loop_width` | number (> 0) | `4.0` | Side along the motion. |
| `loop_height` | number (> 0) | `3.0` | Side that cuts the field. |
| `region` | number (> 0) | `10.0` | Width of the field region along the motion. |
| `length_unit` | `m`, `cm`, `mm` | `cm` |  |
| `speed` | number (> 0) |  | Speed, in m/s. |
| `turns` | integer (≥ 1) | `1` |  |
| `resistance` | number (> 0) |  | In ohms: the current is drawn too. |
| `direction` | `out`, `in` | `in` |  |
| `graphs` | true/false | `true` | Flux, emf (and current) against time below the setup. |

The front edge enters the region at t = 0. The normal points to the reader, so
the positive way round is counterclockwise.

## Scene `rotating_coil`

A coil that turns in a uniform field: the alternator, seen along its axis, with its flux and emf.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `field` | number (> 0) |  | B, in T. |
| `turns` | integer (≥ 1) | `1` |  |
| `area` | number (> 0) |  | Area of one turn. |
| `area_unit` | `m2`, `cm2`, `mm2` | `cm2` |  |
| `speed_rpm` | number (> 0) |  | Speed in turns per minute. |
| `frequency` | number (> 0) |  | Or the frequency, in Hz. |
| `angle` | number (≥ 0, < 360) | `35.0` | Angle between B and the normal in the drawing, in degrees. |
| `initial_angle` | number (≥ 0, < 360) | `0.0` | That angle at t = 0, for the graphs. |
| `resistance` | number (> 0) |  | Resistance of the circuit: current and power. |
| `graphs` | true/false | `true` |  |
| `view` | `both`, `drawing`, `graph` | `both` | The machine and the curves, or one of them. |

## Scene `changing_field`

A coil in a field that varies by straight pieces: B(t), then e(t).

| Field | Values | Default | Meaning |
|---|---|---|---|
| `points` | list of [number, number] | **required** | [t, B] points, joined by straight lines. |
| `quantity` | `field`, `flux` | `field` | 'flux': the points are [t, flux through one turn], in Wb; no area is needed. |
| `time_unit` | `s`, `ms`, `us` | `s` |  |
| `field_unit` | `T`, `mT` | `T` |  |
| `turns` | integer (≥ 1) | `1` |  |
| `area` | number (> 0) |  | Area of one turn. |
| `area_unit` | `m2`, `cm2`, `mm2` | `cm2` |  |
| `angle` | number (≥ 0, ≤ 180) | `0.0` | Angle between B and the normal, in degrees. |
| `resistance` | number (> 0) |  |  |
| `show_flux` | true/false | `false` |  |

Points are joined by straight lines, so e is constant on each piece. Two points
cannot have the same time.

## Scene `self_induction`

An inductor whose current varies by straight pieces: i(t), then e(t) = -L di/dt or u(t) = r i + L di/dt.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `points` | list of [number, number] | **required** | [t, i] points. |
| `time_unit` | `s`, `ms`, `us` | `ms` |  |
| `current_unit` | `A`, `mA` | `A` |  |
| `inductance` | number (> 0) | **required** | In H. |
| `resistance` | number (≥ 0) | `0.0` | Resistance of the coil, in ohms. |
| `quantity` | `emf`, `voltage` | `emf` | Curve drawn: e = -L di/dt, or the voltage u = r i + L di/dt. |

## Scene `transformer`

A transformer: iron core, two windings, source and load.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `primary_turns` | integer (≥ 1) |  |  |
| `secondary_turns` | integer (≥ 1) |  |  |
| `primary_voltage` | number (> 0) |  | RMS value, in V. |
| `secondary_voltage` | number (> 0) |  | RMS value, in V. |
| `load` | number (> 0) |  | Resistance of the load, in ohms. |
| `secondary_current` | number (> 0) |  | RMS value, in A. |
| `efficiency` | number (> 0, ≤ 1) | `1.0` | P2 / P1. |
| `power_factor` | number (> 0, ≤ 1) | `1.0` | cos(phi), taken equal on both sides. |

Give three of the two numbers of turns and the two voltages: the fourth is
computed. The currents need a `load` or the `secondary_current`.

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
- In a statement the axes of the signals to find are drawn empty, without
  a scale that would give the answer away.

## Facts

Emf, current and its direction, braking force, power, limit speed, faces of the
coil, largest flux, times of entry and exit, peak and RMS values, frequency,
values on each piece of a signal, ratio, currents and powers of a transformer,
and the formulas used.

## Examples

- `alternator`: a coil that turns at 3000 rev/min
- `changing_field`: e(t) and i(t) from B(t)
- `lenz_magnet_away`: the same magnet moved away, with values
- `lenz_magnet_towards`: a north pole that comes to a coil
- `limit_speed_french`: the limit speed of a rod pulled by a constant force, in French
- `loop_statement_french`: the same exercise as a statement, in French
- `loop_through_a_field`: a frame that crosses a field: flux, emf, current
- `moving_rod`: a rod pulled at constant speed
- `self_induction_french`: the voltage of an inductor from its current, in French
- `transformer`: a step-down transformer with its load
- `triangular_flux`: a flux given by its graph, and the emf

## Complete example and appearance

**Required:** the `scene` with its `type` and its data (here `field`, `length` and
`speed`). Everything else has a default.

```json
{
  "statement": false, "results": true, "width": 13, "digits": 3, "language": "en",
  "scene": {
    "type": "moving_rod", "field": 0.5, "length": 20, "length_unit": "cm", "speed": 4,
    "resistance": 0.8, "direction": "in", "motion": "right", "open_circuit": false
  },
  "style": {
    "rod": {"fill": "orange!50", "width": 0.8},
    "rails": {"width": 1.6},
    "v": {"color": "green!50!black", "width": 2, "length": 1.8},
    "F_L": {"color": "blue", "width": 2, "label": "F"},
    "I": {"color": "red!80!black"},
    "field_symbols": {"color": "teal", "spacing": 1},
    "background": {"fill": "teal!5"},
    "resistor": {"fill": "yellow!40"},
    "results": ["e", "I", "F_L"]
  }
}
```

- **Direction and place:** `direction` sends the field `out` or `in`, `motion` moves the
  rod `left` or `right`; the current and the force follow from Lenz's law.
- **Show or hide:** `"F_L": false` hides the force, `"field_symbols": false` the
  crosses, `"resistor": false` one part, `"results": ["e", "I"]` keeps two results.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("induction", spec)` lists the
  names of a figure.
- **Names:** `background`, `rails`, `wires`, `components`, `resistor`, `R`, `rod`,
  `vectors`, `velocity`, `motion`, `v`, `arrows`, `current`, `current_arrows`, `I`,
  `force`, `F_L`, `magnetic_field`, `B`, `dimensions`, `L`, `field_symbols`, `results`,
  `e`, `P`.
