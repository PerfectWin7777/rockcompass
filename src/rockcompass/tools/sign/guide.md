# `sign`: sign tables

Draws a sign table with **tkz-tab**: one row per factor, and usually a last row
with the sign of the whole expression.

## Specification

```json
{
  "studied_function": "f(x) = \\frac{x-1}{x+2}",
  "x_values": ["-\\infty", "-2", "1", "+\\infty"],
  "lines": [
    {"label": "x-1", "contents": ["-", "-", "+"], "separators": ["", "t", "z", ""]},
    {"label": "x+2", "contents": ["-", "+", "+"], "separators": ["", "z", "t", ""]},
    {"label": "\\frac{x-1}{x+2}", "height": 1.5, "contents": ["+", "-", "+"],
     "separators": ["", "d", "z", ""], "is_conclusion": true}
  ]
}
```

| Field | Required | Meaning |
| --- | --- | --- |
| `x_values` | yes | Column values from left to right, in LaTeX. Infinities are `"-\\infty"` and `"+\\infty"` (two backslashes in JSON). |
| `lines` | yes | The rows, top to bottom. |
| `lines[].label` | yes | Row title in LaTeX, without `$` (`"x-1"`, `"\\frac{x-1}{x+2}"`). |
| `lines[].contents` | yes | Sign on each interval: `"+"`, `"-"`, or `"h"` to hatch an interval where the expression is undefined. **N-1 items** for N x values. |
| `lines[].separators` | yes | Mark under each x value. **N items.** |
| `lines[].height` | no (`1.0`) | Row height in cm. Use about 1.5 for fractions. |
| `lines[].is_conclusion` | no | Marks the row that gives the sign of the studied expression (used for the facts; by default the last row). |
| `studied_function` | no | The expression, reported in the facts. Not drawn. |
| `options` | no | Raw tkz-tab options, e.g. `["lgt=3", "espcl=2"]`. The first column width `lgt` is set automatically from the longest title when you omit it. |

### Separators

| Value | Drawn | Use it for |
| --- | --- | --- |
| `"z"` or `"0"` | a 0 on a dashed line | a zero of this row |
| `"d"` | a double bar | a forbidden value (the expression is not defined there) |
| `"t"` | a dashed line only | a value where another row is zero or forbidden |
| `""` | nothing | the two ends (infinities or interval bounds) |

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Rules checked before drawing

Every row has exactly one sign per interval (N-1) and one separator per x value (N).

## Computed facts

For the conclusion row: `expression`, `zeros`, `forbidden_values`, and the
open intervals where the expression is positive (`positive_on`) or negative
(`negative_on`).

## Method

1. Find every value where a factor is zero or undefined; sort them and add the
   bounds of the domain. This is `x_values`.
2. For each factor, write its sign on each interval and its marks: `"z"` at its
   own zero, `"t"` at the other values, `""` at the ends.
3. The conclusion row multiplies the signs; it gets `"z"` where the numerator is
   zero and `"d"` where a denominator is zero.

More examples: `examples/` next to this guide.

## Complete example and appearance

**Required:** `x_values` and `lines`, each with its `contents` and its `separators`.
Everything else has a default.

```json
{
  "studied_function": "f(x) = \\frac{x-1}{x+2}",
  "x_values": ["-\\infty", "-2", "1", "+\\infty"],
  "lines": [
    {"label": "x-1", "height": 1, "contents": ["-", "-", "+"], "separators": ["", "t", "z", ""]},
    {"label": "x+2", "contents": ["-", "+", "+"], "separators": ["", "z", "t", ""]},
    {
      "label": "\\frac{x-1}{x+2}", "height": 1.5, "contents": ["+", "-", "+"],
      "separators": ["", "d", "z", ""], "is_conclusion": true
    }
  ],
  "style": {
    "plus": {"color": "green!50!black", "size": 13},
    "minus": {"color": "red!80!black", "size": 13},
    "zeros": {"color": "blue!80!black"},
    "double_bars": {"color": "red!80!black"},
    "row_titles": {"color": "black", "size": 11},
    "frame": {"width": 0.8}
  }
}
```

- **Direction and place:** signs are the ones you give: they are checked against the
  expressions.
- **Show or hide:** `"signs": false` leaves the table to fill in, `"zeros": false`,
  `"title_1": false` or `"x_value_2": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("sign", spec)` lists the names of
  a figure.
- **Names:** `row_titles`, `title_0`, `x`, `title_1`, `x_1`, `x+2`, `frame`, `x_values`,
  `x_value_1`, `x_value_2`, `signs`, `minus`, `plus`, `sign_1`, `marks`, `separators`,
  `sign_2`, `zeros`, `sign_3`, `double_bars`...

