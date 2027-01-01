# `charged_particle`: motion of a charged particle in electric and magnetic fields

Draws the path of a charged particle between two plates and up to a screen,
its circle in a magnetic field, the mass spectrograph, the velocity selector
(Wien filter), the cyclotron and the Hall effect. The paths are the computed
ones, and forces and velocities point where F = qE + qv x B sends them.

## Specification

```json
{
  "scene": {
    "type": "deflection", "particle": "electron", "accelerating_voltage": 1000,
    "voltage": 80, "gap": 2, "length": 6, "screen_distance": 15
  }
}
```

A specification has one `scene`, chosen by its `type`, and the shared fields
below. The fields of the scene can also be written at the top level, with
`type`. Values are in SI units (coulombs, volts, teslas, amperes, kilograms),
except lengths, which are in the scene's `length_unit`. The usual symbols are
accepted as field names (`v0`, `U`, `U0`, `d`, `L`, `D`, `B`, `R`).

A number can also be a text with its unit: `"400 V"`, `"1,5 mT"`, `"5 mm"`,
`"2e7 m/s"`, `"1.6 × 10^-19 C"`. It is converted, and a unit of another kind is
refused.

A `particle` is a name (`electron`, `positron`, `proton`, `antiproton`,
`deuteron`, `alpha`) or an object with a charge (`charge` in coulombs or
`charge_number` in units of e) and a mass (`mass` in kilograms or `mass_u` in
atomic mass units).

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

## Scene `deflection`

A charged particle between two parallel plates, then in a straight line to a screen.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `particle` | object (`particle`) |  |  |
| `speed` | number (> 0) |  | Speed v0 at the entrance, in m/s. |
| `accelerating_voltage` | number (> 0) |  | Or the voltage that accelerated the particle from rest, in V. |
| `voltage` | number (> 0) |  | Voltage U between the plates, in V. |
| `gap` | number (> 0) |  | Distance d between the plates. |
| `length` | number (> 0) |  | Length L of the plates. |
| `screen_distance` | number (≥ 0) |  | Distance D from the end of the plates to the screen; no screen when omitted. |
| `screen` | true/false |  | Draw a screen (a qualitative figure without distances). Drawn by itself when `show.deflections` is asked for in a qualitative figure. |
| `positive_plate` | `top`, `bottom` | `top` |  |
| `gun` | true/false | `false` | Draw the plates that accelerate the particle. |
| `length_unit` | `m`, `cm`, `mm`, `um` | `cm` |  |
| `show` | object (`deflection_show`) |  |  |

`particle`: A charged particle: a named one, or a charge and a mass.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `name` | `electron`, `positron`, `proton`, `antiproton`, `deuteron`, `alpha` |  | A named particle; its charge and mass are known. Give 'label' to name another one. |
| `charge` | number |  | Signed charge in coulombs, for another particle. |
| `charge_number` | integer (≥ -100, ≤ 100) |  | Or the charge in units of e: 1 for Na+, -2 for SO4 2-. |
| `mass` | number (> 0) |  | Mass in kg. |
| `mass_u` | number (> 0) |  | Or the mass in atomic mass units (u). |
| `label` | text |  | Name on the figure, e.g. '^{39}K^+'. |

`deflection_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `trajectory` | true/false | `true` |  |
| `field` | true/false | `true` |  |
| `force` | true/false | `true` |  |
| `exit_angle` | true/false | `true` |  |
| `deflections` | true/false | `true` | The deflection at the exit and on the screen. |
| `exit_velocity` | true/false | `false` | The velocity at the exit and its components. |
| `axes` | true/false | `false` | The axes Ox and Oy. |

When the vertical deflection is small compared with the lengths, heights are
drawn larger than lengths; the fact `drawing` gives the factor. If the particle
meets a plate, the impact point is computed instead of the exit.

## Scene `magnetic`

A charged particle entering a uniform magnetic field at right angles to it.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `particle` | object (`particle`) |  |  |
| `speed` | number (> 0) |  | Speed in m/s. |
| `accelerating_voltage` | number (> 0) |  | Or the accelerating voltage, in V. |
| `radius` | number (> 0) |  | Or the radius of the circle; then the speed (or the field, when the speed is given) is computed. |
| `field` | number (> 0) |  | Magnetic field B, in T. |
| `direction` | `out`, `in` | `out` | B towards the reader (dots) or away (crosses). |
| `region` | `plane`, `half_plane`, `strip` | `half_plane` | Where the field is: everywhere (a full circle), beyond a boundary (a half turn) or in a strip of given width (a deviation). |
| `strip_width` | number (> 0) |  | Width of the strip, in the length unit. |
| `screen_distance` | number (> 0) |  | Strip: distance from its entrance to a screen; the magnetic deflection on it is computed. |
| `length_unit` | `m`, `cm`, `mm`, `um` | `cm` |  |
| `show` | object (`magnetic_show`) |  |  |

`magnetic_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `trajectory` | true/false | `true` |  |
| `vectors` | true/false | `true` | The velocity and the force at a few points. |
| `radius` | true/false | `true` |  |
| `center` | true/false | `true` |  |

## Scene `spectrograph`

Ions accelerated by a voltage, then sorted on half circles by a magnetic field (Dempster).

| Field | Values | Default | Meaning |
|---|---|---|---|
| `ions` | list of object (`particle`) | **required** |  |
| `accelerating_voltage` | number (> 0) |  | Voltage between the source and the slit, V. |
| `speed` | number (> 0) |  | Or one speed for every ion (after a velocity filter), m/s. |
| `field` | number (> 0) |  | Magnetic field B, in T. |
| `direction` | `out`, `in` |  | Direction of B; chosen so that the ions turn to the right when omitted. |
| `length_unit` | `m`, `cm`, `mm`, `um` | `cm` |  |
| `show` | object (`spectrograph_show`) |  |  |

`spectrograph_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `trajectories` | true/false | `true` |  |
| `impacts` | true/false | `true` | The impacts and their distances to the slit. |
| `source` | true/false | `true` | The ion source and the accelerating voltage. |

## Scene `velocity_selector`

Crossed electric and magnetic fields: only the particles at v = E/B go straight (Wien filter).

| Field | Values | Default | Meaning |
|---|---|---|---|
| `particle` | object (`particle`) |  |  |
| `voltage` | number (> 0) |  | Voltage between the plates, in V. |
| `electric_field` | number (> 0) |  | Or the electric field, in V/m. |
| `field` | number (> 0) |  | Magnetic field B, in T. |
| `gap` | number (> 0) |  | Distance between the plates. |
| `length` | number (> 0) |  | Length of the plates. |
| `direction` | `out`, `in` |  | Direction of B; the one that opposes the two forces when omitted. |
| `speeds` | list of number |  | Speeds of the particles drawn, in m/s. Default: E/B, and one slower and one faster. |
| `positive_plate` | `top`, `bottom` | `top` |  |
| `length_unit` | `m`, `cm`, `mm`, `um` | `cm` |  |
| `show` | object (`selector_show`) |  |  |

`selector_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `trajectories` | true/false | `true` |  |
| `forces` | true/false | `true` |  |
| `fields` | true/false | `true` |  |

Without `direction`, B is chosen so that the two forces are opposite.

## Scene `cyclotron`

A cyclotron: half circles that grow at each crossing of the gap between the dees.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `particle` | object (`particle`) |  |  |
| `field` | number (> 0) |  | Magnetic field B, in T. |
| `voltage` | number (> 0) |  | Peak voltage between the dees, in V. |
| `radius` | number (> 0) |  | Radius of the dees, in the length unit. |
| `energy` | number (> 0) |  | Final kinetic energy, in J ('20 MeV' is read too): the radius, or the field, is computed. |
| `turns` | number (≥ 1, ≤ 8) | `4` | Turns drawn (a real particle makes many more). |
| `direction` | `out`, `in` | `in` |  |
| `length_unit` | `m`, `cm`, `mm`, `um` | `cm` |  |
| `show_trajectory` | true/false | `true` |  |

`turns` is only what is drawn; `real_turns` in the facts is what the voltage
gives.

## Scene `hall`

The Hall effect in a thin plate carrying a current, with the field across it.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `carriers` | `electrons`, `holes` | `electrons` | Charge carriers of the plate. |
| `current` | number (> 0) |  | Current I, in A. |
| `field` | number (> 0) |  | Magnetic field B, in T. |
| `thickness` | number (> 0) |  | Thickness of the plate along B, in the length unit. |
| `width_of_plate` | number (> 0) |  | Width between the two edges, for the Hall field. |
| `density` | number (> 0) |  | Carriers per cubic metre. |
| `hall_voltage` | number (> 0) |  | Or the Hall voltage, in V; then the density is computed. |
| `direction` | `out`, `in` | `in` |  |
| `current_direction` | `right`, `left` | `right` |  |
| `length_unit` | `m`, `cm`, `mm`, `um` | `mm` |  |
| `material` | text |  |  |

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
- Weight is neglected, as in every exercise of this kind.
- Relativity is not taken into account: above a tenth of the speed of light a
  fact says so.

## Facts

Speed, energy, field, force, acceleration, exit point, angle and speed,
deflection on the screen, radius, period, time in the field, deviation,
distances between the impacts of isotopes, selected speed, frequency and final
energy of a cyclotron, Hall voltage, carrier density and drift speed, and the
formulas used.

## Examples

- `cyclotron_proton`: a cyclotron for protons
- `electron_full_circle`: an electron in a uniform field, qualitative
- `electron_screen`: an electron gun, two plates and a screen
- `electron_strip_screen`: magnetic deflection by a strip of field, in French
- `hall_effect_copper`: the Hall effect in a copper strip
- `particle_hits_the_plate`: an electron that meets the plate
- `potassium_isotopes`: two isotopes of potassium in a mass spectrograph
- `proton_half_circle`: a half turn of a proton
- `proton_statement_french`: a proton between two plates, statement in French
- `wien_filter`: three speeds in crossed fields
- `wien_filter_principle`: the velocity selector, qualitative

## Complete example and appearance

**Required:** the `scene` with its `type` and the data of the exercise (here a voltage,
a gap, a length and the speed or the accelerating voltage). Everything else has a
default: write only what you want to change.

```json
{
  "title": "An electron between two plates",
  "scene": {
    "type": "deflection",
    "particle": "electron",
    "accelerating_voltage": "1 kV",
    "voltage": "80 V",
    "gap": 2,
    "length": 6,
    "screen_distance": 12,
    "length_unit": "cm",
    "deviation": "up",
    "enters_from": "left",
    "gun": true,
    "show": {"trajectory": true, "field": true, "force": true, "exit_angle": true,
             "deflections": true, "axes": false}
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "particle": {"color": "blue!80!black", "size": 1.2, "label": "e^-"},
    "trajectory": {"color": "red!80!black", "width": 1.4, "line": "solid"},
    "velocity": {"color": "blue", "length": 0.95, "position": "above"},
    "force": {"color": "violet", "width": 1.4, "length": 0.8},
    "field_lines": {"color": "orange", "count": 4},
    "plates": {"fill": "gray!40"},
    "signs": {"size": 1.2},
    "tangent": {"color": "gray", "line": "dashed"},
    "screen": {"color": "black", "width": 1.6},
    "screen_name": {"label": "fluorescent screen", "italic": true},
    "S": {"position": "above", "shift": [0, 1]},
    "dimensions": {"color": "gray!60!black", "write": "both"},
    "text": {"size": 9},
    "results": ["E", "v_0", "v_S"]
  }
}
```

- **Direction:** `deviation` sends the particle `up` or `down` and the signs of the
  plates follow, `enters_from` draws the figure from the right. The physics is computed
  again, never mirrored.
- **Show or hide:** `false` on any name hides it (`"gun": false`, `"dimensions": false`,
  `"text": false`), `true` draws what is off by default (`"axes": true`).
- **Look:** each name takes a colour, or `color`, `fill`, `width`, `line`, `size`,
  `length`, `label`, `write`, `position`, `shift`...
  `rc.elements("charged_particle", spec)` lists the names of a figure.
- **Names in this scene:** `particle`, `gun`, `trajectory`, `velocity`, `force`,
  `electric_field`, `field_lines`, `plates`, `signs`, `axis`, `tangent`, `exit_angle`,
  `exit_deflection`, `screen`, `screen_name`, `impact`, `dimensions`, `extension_lines`,
  `axes`, and every symbol written: `F`, `E`, `S`, `O`, `d`, `L`, `D`, `Y`, `y_S`,
  `alpha`, `U`, `U_0`.
