# `ac_circuit`: alternating current

Draws the sinusoidal regime: Fresnel's phasors of RLC circuits in series or in
parallel, voltage and current against time with their shift, resonance and its
bandwidth, the triangle of powers with the capacitor that corrects the power
factor, balanced three-phase systems. Impedances, phases, currents and powers
are computed. For the diagram of a circuit, use `circuit`.

## Specification

```json
{
  "scene": {
    "type": "phasors", "resistance": 60, "inductance": 0.4,
    "capacitance": 4e-5, "voltage": 120, "frequency": 50
  },
  "results": true
}
```

A specification has one `scene`, chosen by its `type`, and the shared fields
below. The fields of the scene can also be written at the top level, with
`type`. Values are in SI units; `voltage` and
`current` are RMS values. The usual symbols are
accepted as field names (`R`, `L`, `C`, `U`, `I`, `f`, `P`, `cos_phi`).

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

## Scene `phasors`

Fresnel's construction of a series or parallel circuit.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `resistance` | number (≥ 0) |  | R, in ohms. |
| `inductance` | number (> 0) |  | L, in H. |
| `coil_resistance` | number (≥ 0) | `0.0` | Resistance r of the coil, in ohms. |
| `capacitance` | number (> 0) |  | C, in F. |
| `voltage` | number (> 0) |  | RMS voltage U of the source, in V. |
| `peak_voltage` | number (> 0) |  | Or its peak value. |
| `current` | number (> 0) |  | Or the RMS current I, in A. |
| `frequency` | number (> 0) |  | In Hz. |
| `association` | `series`, `parallel` | `series` |  |
| `scale` | `voltages`, `impedances` | `voltages` | Series: vectors of the voltages, or of the impedances R, L omega, 1/(C omega). |

In series the current is the reference and the voltages are put end to end; in
parallel the voltage is the reference and the currents are added. `scale:
"impedance"` draws the triangle of impedances instead.

## Scene `signals`

u(t) and i(t), with their phase difference.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `resistance` | number (≥ 0) |  | R, in ohms. |
| `inductance` | number (> 0) |  | L, in H. |
| `coil_resistance` | number (≥ 0) | `0.0` | Resistance r of the coil, in ohms. |
| `capacitance` | number (> 0) |  | C, in F. |
| `voltage` | number (> 0) |  | RMS voltage U of the source, in V. |
| `peak_voltage` | number (> 0) |  | Or its peak value. |
| `current` | number (> 0) |  | Or the RMS current I, in A. |
| `frequency` | number (> 0) |  | In Hz. |
| `phase` | number (≥ -180, ≤ 180) |  | Phase of u over i in degrees, instead of a circuit. |
| `periods` | number (≥ 1, ≤ 5) | `2.0` |  |
| `show_power` | true/false | `false` | The instantaneous power p = u i below. |

## Scene `resonance`

I against the frequency in a series RLC circuit: resonance, bandwidth, quality factor.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `resistance` | number (≥ 0) |  | R, in ohms. |
| `inductance` | number (> 0) |  | L, in H. |
| `coil_resistance` | number (≥ 0) | `0.0` | Resistance r of the coil, in ohms. |
| `capacitance` | number (> 0) |  | C, in F. |
| `voltage` | number (> 0) |  | RMS voltage U of the source, in V. |
| `peak_voltage` | number (> 0) |  | Or its peak value. |
| `current` | number (> 0) |  | Or the RMS current I, in A. |
| `other_resistances` | list of number |  | More curves, for other values of R, in ohms. |
| `f_range` | list of number |  | Frequencies shown, in Hz. |
| `resonance_frequency` | number (> 0) |  | f0 in Hz, given instead of L or C, which is then computed. |
| `show` | object (`resonance_show`) |  |  |

`resonance_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `maximum` | true/false | `true` | The resonance frequency, marked under the maximum. |
| `bandwidth` | true/false | `true` | The construction of the bandwidth. |

## Scene `power`

The triangle of powers of one or more loads, and the capacitor that raises the power factor.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `loads` | list of object (`load`) |  |  |
| `voltage` | number (> 0) |  | RMS voltage, in V. |
| `frequency` | number (> 0) | `50.0` |  |
| `target_power_factor` | number (> 0, ≤ 1) |  | Power factor wanted: the capacitor is computed. |

`load`: A load on the line.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `power` | number (> 0) |  | Active power P, in W. |
| `power_factor` | number (> 0, ≤ 1) |  | cos(phi); 1 when nothing else is given. |
| `apparent_power` | number (> 0) |  | S in VA, instead of P or of cos(phi). |
| `reactive_power` | number (≥ 0) |  | Q in var, instead of cos(phi). |
| `leading` | true/false | `false` | A capacitive load. |
| `label` | text |  |  |

Loads add as Boucherot's theorem says: P with P, Q with Q. One load can be given
in the scene itself, with `power` and `power_factor`.

## Scene `three_phase`

A balanced three-phase system: phasors, voltages against time, load in star or delta.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `phase_voltage` | number (> 0) |  | RMS voltage V between a phase and the neutral. |
| `line_voltage` | number (> 0) |  | Or the RMS voltage U between two phases. |
| `frequency` | number (> 0) | `50.0` |  |
| `connection` | `star`, `delta` | `star` |  |
| `impedance` | number (> 0) |  | Impedance of each branch of the load, in ohms. |
| `power_factor` | number (> 0, ≤ 1) | `1.0` |  |
| `view` | `both`, `phasors`, `signals` | `both` |  |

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
- The phase is that of the voltage over the current: positive for an inductive
  circuit, where the current lags behind.

## Facts

Impedance, reactances, current, phase and character of the circuit, active,
reactive and apparent powers, time shift, resonance frequency, bandwidth,
quality factor, voltage across the capacitor at resonance, capacitor that
corrects the power factor, line and phase values of a three-phase system, and
the formulas used.

## Examples

- `impedance_triangle_french`: the triangle of impedances of a real coil and a resistor, in French
- `instantaneous_power`: u, i and the power p(t) with its mean
- `parallel_rlc_phasors`: the currents of a parallel RLC circuit
- `phase_shift_signals`: u(t) and i(t) with their time shift
- `power_factor_correction`: the capacitor that raises a power factor
- `resonance_curve`: I(f) with its bandwidth
- `resonance_two_resistances`: sharp and flat resonance for three resistances
- `series_rlc_phasors`: Fresnel's construction for a series RLC circuit
- `three_phase_star`: a balanced star with its line voltages
- `workshop_powers_french`: the powers of three machines added, in French

## Complete example and appearance

**Required:** the `scene` with its `type`, and the data of the circuit (here
`resistance`, `inductance`, `capacitance`, `voltage` and `frequency`). Everything else
has a default.

```json
{
  "statement": false, "results": true, "width": 13, "digits": 3, "language": "en",
  "scene": {
    "resistance": 60, "inductance": 0.4, "coil_resistance": 0, "capacitance": 4e-05,
    "voltage": 120, "type": "phasors", "frequency": 50, "association": "series",
    "scale": "voltages"
  },
  "style": {
    "U_R": {"color": "orange!85!black", "width": 2},
    "U_L": {"color": "blue", "width": 2},
    "U_C": {"color": "green!50!black", "width": 2},
    "U": {"color": "red!80!black", "width": 2.4, "head": 1.2},
    "I": {"color": "gray", "length": 3},
    "varphi": {"fill": "yellow!40", "label_size": 12},
    "reference_axis": {"line": "dashed"},
    "results": ["Z", "varphi", "I"]
  }
}
```

- **Direction and place:** `scale` sets what the arrows stand for (`voltages` or
  `impedances`), `association` puts the parts in series or in parallel, and the phasors
  turn as they should.
- **Show or hide:** `"data": false` takes the data off, `"results": ["varphi"]` keeps
  one result, `"values": false` leaves the symbols only.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("ac_circuit", spec)` lists the
  names of a figure.
- **Names:** `reference_axis`, `I`, `vectors`, `second`, `U_R`, `magnetic_field`, `U_L`,
  `electric_field`, `U_C`, `path`, `U`, `angles`, `varphi`, `points`, `O`, `data`, `R`,
  `L`, `C`, `f`, `results`, `Z`.
