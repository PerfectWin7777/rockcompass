# `laplace_force`: the force of a magnetic field on a current

Draws the classic experiments on F = I L x B: a rod on horizontal or inclined
rails, hanging and pivoted rods in equilibrium, Barlow's wheel, the couple on a
coil, the moving coil meter, Cotton's balance and two parallel conductors.
Directions follow the right-hand rule and every force, angle and moment is
computed.

## Specification

```json
{
  "scene": {
    "type": "rails", "current": 5, "field": 0.2, "length": 20, "mass": 0.02,
    "direction": "out", "current_direction": "up", "distance": 10
  }
}
```

A specification has one `scene`, chosen by its `type`, and the shared fields
below. The fields of the scene can also be written at the top level, with
`type`. Values are in SI units (coulombs, volts, teslas, amperes, kilograms),
except lengths, which are in the scene's `length_unit`. The usual symbols are
accepted as field names (`I`, `B`, `L`, `m`, `alpha`, `N`).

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

## Scene `rails`

A rod free to move on two horizontal rails joined to a generator, seen from above.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `current` | number (> 0) |  | Current I, in A. |
| `field` | number (> 0) |  | Magnetic field B, in T. |
| `length_unit` | `m`, `cm`, `mm` | `cm` |  |
| `length` | number (> 0) |  | Distance between the rails. |
| `direction` | `out`, `in` | `out` | B towards the reader or away. |
| `current_direction` | `up`, `down` | `down` | Direction of the current in the rod. |
| `mass` | number (> 0) |  | Mass of the rod in kg: its acceleration is computed. |
| `friction` | number (≥ 0) | `0.0` | Friction force on the rod, in N. |
| `distance` | number (> 0) |  | Distance travelled from rest: work, time, final speed. |
| `force` | number (> 0) |  | The Laplace force in N, given instead of the current, the field or the length, which is then computed. |
| `emf` | number (> 0) |  | Emf of the generator, in V. |
| `resistance` | number (> 0) |  | Resistance of the circuit, in ohms: I = E / R. |

## Scene `inclined_rails`

A rod held on inclined rails by the Laplace force, seen from the side.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `current` | number (> 0) |  | Current I, in A. |
| `field` | number (> 0) |  | Magnetic field B, in T. |
| `length_unit` | `m`, `cm`, `mm` | `cm` |  |
| `length` | number (> 0) |  | Length of the rod in the field. |
| `mass` | number (> 0) |  | Mass of the rod, in kg. |
| `angle` | number (> 0, < 80) | `20.0` | Slope of the rails, in degrees. |
| `field_orientation` | `vertical`, `perpendicular` | `vertical` | B vertical, or at right angles to the rails. |
| `g` | number (> 0) | `9.8` |  |

Without friction, the equilibrium needs I L B = m g tan(alpha) in a vertical
field, m g sin(alpha) in a field at right angles to the rails. Give all but one
of current, field, length and mass: the missing one is computed. With all four,
the facts say if the rod stays, climbs or slides down.

## Scene `hanging_rod`

A horizontal rod hung from two threads or leads, seen end on, in a vertical field.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `current` | number (> 0) |  | Current I, in A. |
| `field` | number (> 0) |  | Magnetic field B, in T. |
| `length_unit` | `m`, `cm`, `mm` | `cm` |  |
| `length` | number (> 0) |  | Length of the rod in the field. |
| `mass` | number (> 0) |  | Mass of the rod, in kg. |
| `field_direction` | `up`, `down` | `up` |  |
| `current_direction` | `out`, `in` | `in` | Current in the rod, towards the reader or away. |
| `angle` | number (> 0, < 85) |  | Measured angle, in degrees: the missing one of current, field and mass is computed. |
| `g` | number (> 0) | `9.8` |  |

Give all but one of current, field, length, mass and angle.

## Scene `pivoted_rod`

A vertical rod that turns around its top O, its foot in mercury, in a horizontal band of field.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `current` | number (> 0) |  | Current I, in A. |
| `field` | number (> 0) |  | Magnetic field B, in T. |
| `length_unit` | `m`, `cm`, `mm` | `cm` |  |
| `length` | number (> 0) |  | Length of the rod. |
| `band_top` | number (≥ 0) |  | Depth of the top of the field band below O. |
| `band_height` | number (> 0) |  | Height of the field band. |
| `mass` | number (> 0) |  | Mass of the rod, in kg. |
| `direction` | `out`, `in` | `out` |  |
| `current_direction` | `up`, `down` | `down` |  |
| `g` | number (> 0) | `9.8` |  |

The rod leans, so a longer part of it is in the band: the angle is the exact
solution of the moment equation, and `small_angle_estimate_deg` the usual
approximation.

## Scene `barlow_wheel`

Barlow's wheel: a conducting disc in a field, the current from its axle to its rim.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `current` | number (> 0) |  | Current I, in A. |
| `field` | number (> 0) |  | Magnetic field B, in T. |
| `length_unit` | `m`, `cm`, `mm` | `cm` |  |
| `radius` | number (> 0) |  | Radius of the wheel. |
| `direction` | `out`, `in` | `out` |  |
| `current_direction` | `down`, `up` | `down` | From the axle to the mercury, or back. |
| `speed_rpm` | number (> 0) |  | Speed in turns per minute: power, induced emf. |

## Scene `coil`

The couple of the Laplace forces on a rectangular coil, seen along its axis of rotation.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `current` | number (> 0) |  | Current I, in A. |
| `field` | number (> 0) |  | Magnetic field B, in T. |
| `length_unit` | `m`, `cm`, `mm` | `cm` |  |
| `turns` | integer (≥ 1) | `1` |  |
| `height` | number (> 0) |  | Length of the sides that cut the field. |
| `coil_width` | number (> 0) |  | Distance between those sides. |
| `angle` | number (≥ 0, ≤ 180) | `50.0` | Angle between B and the normal of the coil, in degrees. |
| `radial_field` | true/false | `false` | A moving coil meter: curved poles and an iron core, the field always in the plane of the coil. |
| `torsion_constant` | number (> 0) |  | Torsion constant of the spring, in N m/rad: the angle turned by the coil is computed. |

## Scene `balance`

Cotton's balance: a mass balances the force on a short conductor.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `current` | number (> 0) |  | Current I, in A. |
| `field` | number (> 0) |  | Magnetic field B, in T. |
| `length_unit` | `m`, `cm`, `mm` | `cm` |  |
| `length` | number (> 0) |  | Length of the conductor in the field. |
| `mass` | number (> 0) |  | Mass on the pan, in kg. |
| `arm_field` | number (> 0) | `1.0` | Arm on the side of the conductor. |
| `arm_mass` | number (> 0) | `1.0` | Arm on the side of the pan. |
| `direction` | `out`, `in` | `out` |  |
| `g` | number (> 0) | `9.8` |  |

Give all but one of current, field, length and mass.

## Scene `parallel_conductors`

Two long parallel conductors that attract or repel each other.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `current_1` | number (> 0) |  | Current in the first conductor, in A. |
| `current_2` | number (> 0) |  | Current in the second conductor, in A. |
| `distance` | number (> 0) |  | Distance between them. |
| `length` | number (> 0) |  | Length considered; one metre when omitted. |
| `same_direction` | true/false | `true` |  |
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
  commas; `monochrome: true` replaces colours by greys and dashes.

## Facts

Force and its direction, acceleration, final speed, work, reaction, tension,
angle, moments, power and induced emf of Barlow's wheel, moment and flux of a
coil, deviation of the meter, the computed datum of an equilibrium, field of
each conductor on the other, and the formulas used.

## Examples

- `barlow_wheel`: Barlow's wheel
- `cotton_balance`: Cotton's balance, the field it measures
- `cotton_balance_statement`: Cotton's balance, statement in French
- `couple_on_a_coil`: the couple on a rectangular coil
- `hanging_rod`: a hanging rod in a vertical field
- `inclined_rails_french`: the current that holds a rod on a slope, in French
- `moving_coil_meter`: a moving coil meter
- `parallel_conductors`: two opposite currents that repel each other
- `pivoted_rod_mercury`: a pivoted rod dipping in mercury, in French
- `rod_on_rails`: a rod pushed along two rails, with friction
