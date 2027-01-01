# `variation`: variation tables

Draws a variation table with **tkz-tab**: the x row, the sign of the derivative
(optional) and the arrows of the function, with extrema, limits, vertical
asymptotes, forbidden values and points placed on an arrow.

## Specification

```json
{
  "labels": {"x": 1, "f'(x)": 1, "f(x)": 2.5},
  "x_values": ["-\\infty", "1", "2", "3", "+\\infty"],
  "lines": [
    {"type": "sign", "contents": ["+", "-", "-", "+"], "separators": ["", "0", "d", "0", ""]},
    {"type": "variation", "points": [
      {"type": "start", "y": "-\\infty"},
      {"type": "max", "y": "1"},
      {"type": "discontinuity", "y_left": "-\\infty", "y_right": "+\\infty"},
      {"type": "min", "y": "5"},
      {"type": "end", "y": "+\\infty"}
    ]}
  ]
}
```

| Field | Required | Meaning |
| --- | --- | --- |
| `labels` | yes | Row titles (LaTeX) mapped to their height in cm, top to bottom. One for the x row plus one per row of `lines`. `{"x": 1, "f'(x)": 1, "f(x)": 2.5}` is a good start; leave out `f'(x)` for a table without the derivative. |
| `x_values` | yes | Column values from left to right. Infinities are `"-\\infty"` and `"+\\infty"`. |
| `lines` | yes | At most one `"sign"` row (the derivative) and exactly one `"variation"` row. |
| `lines[sign].contents` | | Sign of the derivative on each interval (N-1 items); `"h"` hatches an interval outside the domain. |
| `lines[sign].separators` | | Mark under each x value (N items): `"0"` (the derivative is zero), `"d"` (forbidden value, double bar), `""` (nothing, e.g. under an infinity). |
| `lines[variation].points` | | One point per x value (N items), see below. |
| `intermediate_values` | no | Points written on an arrow, see below. |
| `options` | no | Raw tkz-tab options (`lgt`, `espcl`, `deltacl`, `lw`). `lgt`, the first column width, is set from the longest title when omitted. |

### Point types

| `type` | Fields | Use it for |
| --- | --- | --- |
| `start` | `y` | the first column, whether the bound is finite (`0`, `-\\pi`) or infinite |
| `end` | `y` | the last column |
| `max` | `y` | a local maximum: the derivative goes from `+` to `-` |
| `min` | `y` | a local minimum: the derivative goes from `-` to `+` |
| `discontinuity` | `y_left`, `y_right` | a vertical asymptote **inside** the table (the function is defined on both sides); the separator must be `"d"` |
| `forbidden_start` | `y` | the table starts on a forbidden value, as `\\ln x` at 0 (the value is then the limit) |
| `forbidden_end` | `y` | the domain stops just before a hatched gap, as `\\sqrt{x^2-1}` at -1 |

### Points on an arrow

```json
{"on_interval": ["-\\infty", "+\\infty"], "position": 0.5, "point_x": "0", "point_y": "0"}
```

`on_interval` names the two x values the arrow joins (both must be in
`x_values`), `position` is strictly between 0 and 1, and `point_x`, `point_y`
are the coordinates written on the table. Use it for an inflection point, or
for the solution of `f(x) = k` given by the intermediate value theorem.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Corrections made automatically

- separators given only for the inner x values are padded with `""` at both ends;
- separators of the wrong length are rebuilt from the point types;
- `"0"` is written as tkz-tab's zero, and every `discontinuity` gets a double bar.

## Rules checked before drawing

- one point per x value, one sign per interval, one separator per x value;
- one label per row;
- a `max` sits between `+` and `-`, a `min` between `-` and `+`;
- a `discontinuity` has `y_left` and `y_right` and no `y`; other points have `y` only.

## Tables without the derivative

Leave out the sign row and its label. The arrows then follow the extrema and the
values: towards a `max` they rise, towards a `min` they fall.

## Computed facts

`increasing_on` and `decreasing_on` (open intervals), `extrema` (type, x and
value), `vertical_asymptotes`, and `limits` at the infinite bounds, at forbidden
bounds and on both sides of each asymptote.

## Method

1. Study the derivative: its zeros and forbidden values, sorted, plus the bounds
   of the domain, give `x_values`.
2. Write the sign row.
3. Give one point per x value, choosing its type from the table above, with the
   value of the function or its limit.

More examples: `examples/` next to this guide (cubic with an inflection point,
rational function with an asymptote, logarithm, intermediate value theorem,
table without the derivative).

## Complete example and appearance

**Required:** `labels`, `x_values` and `lines` (the sign of the derivative, then the
variations). Everything else has a default.

```json
{
  "labels": {"x": 1, "f'(x)": 1, "f(x)": 2.5},
  "x_values": ["-\\infty", "1", "2", "3", "+\\infty"],
  "lines": [
    {"type": "sign", "contents": ["+", "-", "-", "+"], "separators": ["", "z", "d", "z", ""]},
    {
      "type": "variation",
      "points": [
        {"type": "start", "y": "-\\infty"},
        {"type": "max", "y": "1"},
        {"type": "discontinuity", "y_left": "-\\infty", "y_right": "+\\infty"},
        {"type": "min", "y": "5"},
        {"type": "end", "y": "+\\infty"}
      ]
    }
  ],
  "style": {
    "rising": {"color": "green!50!black", "width": 1.6},
    "falling": {"color": "red!80!black", "width": 1.6},
    "plus": {"color": "green!50!black", "bold": true},
    "minus": {"color": "red!80!black", "bold": true},
    "function_values": {"color": "blue!80!black"},
    "double_bars": {"width": 1.2}, "row_titles": {"size": 11}, "frame": {"width": 0.8}
  }
}
```

- **Direction and place:** an arrow goes up or down as the values say; a contradiction
  is refused.
- **Show or hide:** `"arrows": false` or `"function_values": false` leaves the table to
  fill in, `"value_2": false` hides one value.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("variation", spec)` lists the
  names of a figure.
- **Names:** `row_titles`, `title_0`, `title_1`, `title_2`, `frame`, `x_values`,
  `x_value_1`, `x_value_2`, `signs`, `plus`, `sign_1`, `marks`, `zeros`, `minus`,
  `sign_2`, `double_bars`, `function_values`, `value_1`, `value_2`, `arrows`, `rising`,
  `arrow_1`, `falling`, `arrow_2`...
