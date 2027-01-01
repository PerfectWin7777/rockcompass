# `beam`: beams, reactions, shear force and bending moment diagrams

Draws a straight beam on its supports with its loads, and under it the shear
force diagram V(x), the bending moment diagram M(x) and, on request, the
deflected shape v(x), aligned with the beam. You give only the beam and its
loads: the tool computes the reactions, the diagrams, their extreme values
and where they occur.

Statically determinate beams (two supports, a cantilever) and statically
indeterminate ones (a propped cantilever, a beam fixed at both ends, a
continuous beam over three supports or more) are solved the same way, with a
constant flexural rigidity EI. The computed values come back as facts, so a
statement and its solution say the same thing.

## Specification

```json
{
  "length": 6,
  "supports": [
    {"name": "A", "x": 0, "type": "pin"},
    {"name": "B", "x": 6, "type": "roller"}
  ],
  "point_loads": [{"name": "F", "x": 2, "value": 20}],
  "distributed_loads": [{"name": "q", "x_start": 0, "x_end": 6, "q_start": 10}],
  "show": {"reactions": "values"}
}
```

| Field | Meaning |
| --- | --- |
| `length` | Length of the beam. |
| `length_unit`, `force_unit` | `m` (default), `cm`, `mm`, `ft`, `in`; `kN` (default), `daN`, `N`, `MN`, `kip`, `lbf`. |
| `supports` | 1 to 6 supports: `name` (A, B...), `x`, `type` = `pin`, `roller` or `fixed`. A `fixed` support is at an end (x = 0 or x = length). One fixed end alone makes a cantilever. |
| `point_loads` | `name` (F, P...), `x`, `value` (positive acts downward). |
| `distributed_loads` | `x_start`, `x_end`, `q_start`, `q_end` (omitted: uniform; different: triangular or trapezoidal), `name`. Positive acts downward. |
| `couples` | `name`, `x`, `value` (positive is counterclockwise). |
| `EI` | Flexural rigidity in force_unit x length_unit^2 (kN m^2 by default). Needed only for deflection values. |
| `title` | Optional title above the beam. |
| `shear_symbol` | Letter of the shear force: `V` (default) or `T` as in French courses. |
| `decimal_sign` | `.` or `,`; a comma in French and a point in English when omitted. `decimals`: 2 by default. |
| `moment_positive_down` | `true` (default): sagging moments are drawn below the axis, on the tension side, as in civil engineering. |
| `shear_convention` | `left` (default): V(x) is the sum of the forces left of the section, upward positive. `right`: the opposite sign. |

### `show`

| Field | Values |
| --- | --- |
| `reactions` | `none` (default), `unknown` (named arrows, to be computed), `values` (the solution). |
| `shear`, `moment` | `drawn` (default), `blank` (axes and reference lines only, for the student to draw), `none`. |
| `deflection` | `none` (default) or `drawn`: the deflected shape, with its largest value when `EI` is given (otherwise EI times the value). |
| `values` | Write the values at the ends of each segment of the diagrams (default `true`). |
| `max_moment` | Mark the largest moment and every other local extreme, with its position, and the zeros of the shear force (default `true`). |
| `load_values` | `false` writes only the names of the loads, when the statement asks to compute them. |
| `dimensions` | Dimension lines for the supports and the loads (default `true`). |

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Typical figures

- **The beam alone** (supports and loads, no answer): `"show": {"shear": "none", "moment": "none"}`.
- **A statement**: `"show": {"reactions": "unknown", "shear": "none", "moment": "none"}`.
- **Its solution**: the same beam with `"show": {"reactions": "values"}`.
- **Diagrams for the student to draw**: `"show": {"shear": "blank", "moment": "blank"}`.
- **A continuous beam**: three supports or more, `"show": {"deflection": "drawn"}` with `EI`.

## Rules

- At least two supports, or one fixed end. Two supports cannot share a position, and names are unique.
- Supports and loads lie on the beam (0 <= x <= length).
- At least one load, at most 16.
- A distributed load cannot change direction: split it into two loads.
- The title cannot contain `\ { } % # & ~ $`.

## Facts

```json
{
  "units": {"force": "kN", "length": "m", "moment": "kN*m"},
  "statically_indeterminate": false,
  "degree_of_indeterminacy": 0,
  "total_load": 80.0,
  "reactions": {"A": {"x": 0.0, "type": "pin", "vertical": 43.3333},
                "B": {"x": 6.0, "type": "roller", "vertical": 36.6667}},
  "shear_at_key_points": [{"x": 0.0, "right": 43.3333}, {"x": 2.0, "left": 23.3333, "right": 3.3333}],
  "moment_at_key_points": [{"x": 2.0, "left": 66.6667, "right": 66.6667}],
  "max_moment": {"value": 67.2222, "x": 2.3333},
  "max_sagging_moment": {"value": 67.2222, "x": 2.3333},
  "max_shear": 43.3333,
  "zero_shear_at": [2.3333],
  "max_deflection": {"x": 2.9149, "EI_times_deflection": -245.6534},
  "conventions": "..."
}
```

A fixed end also reports its `moment` (counterclockwise positive). With `EI`,
`max_deflection` gives `value` in the length unit, and `value_mm` for metres
and centimetres. `max_hogging_moment` appears when part of the beam is in
hogging (over an intermediate support, at a fixed end).

## Examples

`simply_supported`, `exercise_statement`, `cantilever_triangular`,
`overhang_couple` (diagram left blank), `propped_cantilever`,
`continuous_beam` and `fixed_both_ends_comma` (decimal comma, `T(x)`).

## Complete example and appearance

**Required:** `length` and `supports`. The loads go in `point_loads`,
`distributed_loads` and `couples`. Everything else has a default.

```json
{
  "title": "Simply supported beam", "length": 6, "length_unit": "m", "force_unit": "kN",
  "supports": [{"name": "A", "x": 0, "type": "pin"}, {"name": "B", "x": 6, "type": "roller"}],
  "point_loads": [{"name": "F", "x": 2, "value": 20}],
  "distributed_loads": [{"name": "q", "x_start": 0, "x_end": 6, "q_start": 10, "q_end": 10}],
  "show": {
    "load_values": true, "dimensions": true, "reactions": "values", "shear": "drawn",
    "moment": "drawn", "deflection": "none", "values": true, "max_moment": true
  },
  "moment_positive_down": true, "shear_convention": "left", "shear_symbol": "V",
  "decimal_sign": ".", "decimals": 2,
  "style": {
    "beam": {"fill": "gray!25"},
    "F": {"color": "red!80!black", "width": 2, "length": 1.6},
    "q": {"color": "blue!80!black", "fill": "blue!10", "label": "g"},
    "reactions": {"color": "green!50!black"},
    "shear": {"color": "orange!90!black", "fill": "orange!25"},
    "moment": {"color": "violet", "fill": "violet!15"},
    "M_max": {"bold": true},
    "dimensions": {"color": "gray"},
    "title": {"size": 13}
  }
}
```

- **Direction and place:** a negative `value` turns a force upwards;
  `moment_positive_down` draws the moments on either side of the axis and
  `shear_convention` changes the sign of V.
- **Show or hide:** `show` chooses the diagrams and the reactions (`values`, `names`,
  `none`); `"dimensions": false` or `"F": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("beam", spec)` lists the names of
  a figure.
- **Names:** `beam`, `supports`, `ground`, `support_a`, `support_b`, `loads`,
  `point_loads`, `F`, `distributed_loads`, `q`, `support_names`, `A`, `B`, `reactions`,
  `R_A`, `R_B`, `dimensions`, `extension_lines`, `dimension_1`, `dimension_2`,
  `dimension_3`, `title`, `diagrams`, `shear`, `moment`, `axis`, `x`, `diagram_names`,
  `reference_lines`, `diagram_hatching`, `curve`, `diagram_values`, `shear_zeros`,
  `x_0`, `maximum`, `M_max`.
