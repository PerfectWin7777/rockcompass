# `oscilloscope`: the screen of an oscilloscope

Draws a screen of 10 by 8 divisions with one or two signals, their sensitivities
and the time base, the period, the peak value and the time shift read on it, or
a Lissajous figure. Signals are given by their values, or by what is read on
the screen, in divisions.

## Specification

```json
{
  "frequency": 250,
  "time_per_div": 0.0005,
  "channels": [
    {"amplitude": 6, "volts_per_div": 2, "label": "u"},
    {"amplitude": 4, "volts_per_div": 2, "phase": -45, "label": "u_C"}
  ],
  "results": true
}
```

The shared fields are below. Values are in SI units (volts, amperes, ohms,
hertz, seconds). The usual symbols are accepted as field names (`f`, `Um`, `time_base`, `sensitivity`).

| Field | Values | Default | Meaning |
|---|---|---|---|
| `title` | text |  | Title above the figure. |
| `statement` | true/false | `false` | Draw only the setup and the data, for an exercise. |
| `qualitative` | true/false | `false` | Symbols instead of numbers. |
| `results` | true/false | `false` | Write the main computed values under the figure. |
| `width` | number (≥ 5, ≤ 20) | `9.0` | Width of the figure, in cm. |
| `digits` | integer (≥ 2, ≤ 6) | `3` | Significant digits of the values written. |
| `language` | `en`, `fr` | `en` | Language of the words written by the tool. |
| `decimal_sign` | `.`, `,` |  | Decimal sign; a comma in French and a point in English when omitted. |
| `monochrome` | true/false | `false` | Black and grey only, for photocopies. |
| `channels` | list of object (`channel`) | **required** |  |
| `frequency` | number (> 0) |  | Frequency of the signals, in Hz. |
| `period_div` | number (> 0) |  | Or the period read on the screen, in divisions. |
| `time_per_div` | number (> 0) |  | Time base in s per division; a usual one is chosen when omitted. |
| `mode` | `time`, `xy` | `time` | 'xy': channel 2 against channel 1 (Lissajous figure). |
| `show` | object (`scope_show`) |  |  |

`channel`: A signal on one channel.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `shape` | `sine`, `square`, `triangle`, `sawtooth`, `dc`, `rectified`, `half_rectified` | `sine` |  |
| `amplitude` | number (≥ 0) |  | Peak value Um, in V (the value itself for 'dc'). |
| `amplitude_div` | number (≥ 0) |  | Or the peak value read on the screen, in divisions. |
| `volts_per_div` | number (> 0) |  | Vertical sensitivity, in V per division; a usual one is chosen when omitted. |
| `offset` | number | `0.0` | Mean value added to the signal, in V. |
| `phase` | number | `0.0` | Phase in degrees; positive: the signal is ahead. |
| `frequency` | number (> 0) |  | Another frequency than the first channel's (Lissajous figures), in Hz. |
| `position` | number (≥ -4, ≤ 4) | `0.0` | Vertical position of its zero line, in divisions. |
| `label` | text |  | Name of the signal, e.g. 'u_R'. |

`scope_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `settings` | true/false | `true` | The sensitivities and the time base under the screen. |
| `measures` | true/false | `true` | The period, the peak and the time shift measured on the screen. |
| `names` | true/false | `true` |  |

A sensitivity or a time base left out is chosen in the usual 1, 2, 5 series, so
that the signal fills the screen.

## Rules

- Give the data of the exercise and nothing else: what follows from them is
  computed. When a value is missing the error names it.
- `statement: true` draws the setup and the data without any answer; the same
  specification without it gives the figure of the solution.
- `qualitative: true` writes symbols and needs no numbers.
- `results: true` writes the main computed values under the figure.
- `language: "fr"` translates the words of the figure and writes decimal
  commas; `monochrome: true` replaces colours by greys and dashes.
- `amplitude_div` needs `volts_per_div`, `period_div` needs `time_per_div`: a
  reading in divisions is worth nothing without its setting.

## Facts

For each channel the peak, peak-to-peak, mean and RMS values, the period and the
frequency, in units and in divisions, with a note when the signal leaves the
screen; the time shift and the phase between the channels; the ratio of the
frequencies of a Lissajous figure.

## Examples

- `half_rectified_french`: a sine and the same after one diode, in French
- `lissajous_ellipse`: X-Y mode: the ellipse of two signals out of phase
- `lissajous_three_two`: X-Y mode: frequencies in the ratio 3 to 2
- `phase_shift_rc`: two channels and their time shift
- `rectified_and_dc`: a rectified sine and its mean value
- `sine_readings`: period and peak value from the divisions
- `square_and_triangle`: two signals, one above the other
- `statement_french`: a screen to read, in French
