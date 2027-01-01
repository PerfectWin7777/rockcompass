# `plot`: graphs of functions

Draws the graph of one or more functions of `x` with **pgfplots**: curves,
asymptotes, tangents, shaded or hatched areas, marked points and free text.
Expressions are read by **SymPy**, so RockCompass knows the function and not
just the drawing: it finds the singularities, cuts the curve there, and
computes zeros, extrema, tangent equations and areas.

## Specification

```json
{
  "config": {"x_range": [-4, 6], "y_range": [-8, 12], "x_step": 1, "y_step": 2},
  "elements": [
    {"type": "function", "expression": "(x^2 + 1)/(x - 1)", "label": {"text": "\\mathcal{C}_f"}},
    {"type": "asymptote", "orientation": "vertical", "position": 1},
    {"type": "asymptote", "orientation": "oblique", "expression": "x + 1"}
  ]
}
```

Elements are drawn in the order given: put areas first so the curves are
drawn over them.

### Writing expressions

Write ordinary math in `x`: `x^2 - 3x + 1`, `2x e^(-x)`, `ln(x)/x`,
`sqrt(x + 1)`, `abs(x)`, `sin(2x)`, `arctan(x)`, `cosh(x)`. `^` is a power,
implicit products such as `3x` or `2(x + 1)` are allowed, `e` and `pi` are the
constants, `ln` and `log` are the natural logarithm. Trigonometric functions
take radians. Any other letter than `x` is refused.

### `config`

| Field | Required | Meaning |
| --- | --- | --- |
| `x_range` | yes | Visible x interval, `[min, max]`. |
| `y_range` | no | Visible y interval. When omitted it is computed from the curves, ignoring the values near singularities. |
| `title` | no | Title above the plot (math between dollars). |
| `x_label`, `y_label` | no (`"$x$"`, `"$y$"`) | Axis labels. |
| `axes` | no (`"middle"`) | `"middle"` (axes cross at the origin), `"box"` (a frame), `"left"` (axes on the left and bottom), `"none"`. |
| `grid` | no (`"major"`) | `"major"`, `"minor"`, `"both"` or `"none"`. |
| `x_step`, `y_step` | no | Distance between ticks. |
| `x_ticks`, `y_ticks` | no | Explicit ticks as `[value, label]` pairs, for example multiples of `\pi`. They replace the step. |
| `width` | no (`10`) | Width in centimetres. |
| `height` | no | Height in centimetres, `0.75 x width` by default. |
| `equal_axes` | no (`false`) | Same scale on both axes. |
| `legend` | no (`false`) | Show a legend built from the `legend` fields of the elements. |
| `legend_position` | no (`"north east"`) | `"north east"`, `"north west"`, `"south east"`, `"south west"` or `"outer north east"` (outside the plot). |

### Elements

| `type` | Fields | Draws |
| --- | --- | --- |
| `function` | `expression`, `domain`, `style`, `legend`, `label`, `samples` | The curve. It is split automatically at every singularity, so no vertical line joins the two branches of `1/x`. |
| `asymptote` | `orientation` (`vertical`, `horizontal`, `oblique`), `position` (vertical and horizontal) or `expression` (oblique), `style`, `legend`, `label` | A dashed red line by default. |
| `tangent` | `expression`, `at_x`, `domain`, `style`, `legend`, `label`, `mark_point` | The tangent at `x = at_x`, with the point of tangency. Its equation is computed exactly. |
| `area` | `expression`, `domain`, `lower_expression`, `style`, `legend`, `label`, `samples` | The region between the curve and the x axis, or between two curves, over `domain`. Filled, hatched or both. |
| `points` | `coordinates`, `labels`, `label_anchor`, `projections`, `style` | Marked points (a coordinate may be an expression such as `"e^(-2)"`) with optional labels and dotted projections onto the axes. |
| `text` | `text`, `at`, `anchor`, `color`, `rotate` | Free text at a position (math between dollars). |

A `label` on a function, an asymptote or a tangent is written along the line:
`{"text": "\\mathcal{C}_f", "pos": 0.85, "anchor": "above"}`. `pos` is a
fraction of the **visible** part of the line (0 is its start, 1 its end), so a
label never falls outside the plot. `anchor` is the side of the line:
`"above"`, `"below"`, `"left"`, `"right"`, `"above left"`...

`style` takes `color` (any xcolor name or mix such as `"blue!60!black"`),
`thickness` (`thin`, `semithick`, `thick`, `very thick`), `line` (`solid`,
`dashed`, `dotted`, `dashdotted`), and for areas `fill`, `opacity` and `hatch`
(`north east lines`, `north west lines`, `crosshatch`, `grid`, `dots`), and for
points `mark` (`*`, `o`, `x`, `+`, `square*`, `diamond*`, `triangle*`).

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Rules checked before drawing

- every expression can be read and uses no other variable than `x`;
- every interval goes from a smaller to a larger number;
- a vertical or horizontal asymptote has a `position`, an oblique one an `expression`;
- the function of a tangent is defined and differentiable at `at_x`;
- `points` has one label per point when labels are given.

## Computed facts

- `x_range` and `y_range` (the computed range when you gave none);
- `functions`: for each curve its `expression` and `derivative` (LaTeX),
  `domain`, `zeros` (with the exact value when it is short), `local_minima` and
  `local_maxima` (with exact abscissas when possible), `singularities` and
  `y_intercept`;
- `tangents`: point, slope and `equation` (`y = 3 x - \frac{13}{4}`);
- `areas`: the curves, the interval, the signed `integral`, the geometric
  `area` and, for polynomial and rational functions, `integral_exact`;
- `asymptotes`: their equations.

The facts let a caller write the solution of an exercise from the same
specification that drew its figure.

## Method

1. Choose `x_range` around what matters: zeros, extrema, asymptotes.
2. Give `y_range` when a function grows fast (`e^x`) or has a vertical
   asymptote; otherwise let RockCompass compute it.
3. Put areas first, then curves, asymptotes and tangents, then points and text.
4. Restrict `domain` when a curve leaves the plot early, so its label stays
   near the visible part.
5. Use `x_ticks` with multiples of `\pi` for trigonometric functions.

## Example: a rational function and its asymptotes

```json
{
  "config": {"x_range": [-4, 6], "y_range": [-8, 12], "x_step": 1, "y_step": 2},
  "elements": [
    {"type": "function", "expression": "(x^2 + 1)/(x - 1)", "label": {"text": "\\mathcal{C}_f", "pos": 0.9, "anchor": "above left"}},
    {"type": "asymptote", "orientation": "vertical", "position": 1, "label": {"text": "x = 1", "pos": 0.04, "anchor": "right"}},
    {"type": "asymptote", "orientation": "oblique", "expression": "x + 1", "label": {"text": "y = x + 1", "pos": 0.97, "anchor": "below right"}}
  ]
}
```

The facts give the local maximum at `x = 1 - \sqrt{2}`, the local minimum at
`x = 1 + \sqrt{2}`, the singularity at `x = 1` and both asymptotes.

## Example: tangent and area

```json
{
  "config": {"x_range": [-1, 4], "y_range": [-1, 7], "x_step": 1, "y_step": 1},
  "elements": [
    {"type": "area", "expression": "x^2 - 2x + 3", "domain": [0, 2], "label": "\\mathcal{A}", "style": {"color": "blue", "fill": "blue", "opacity": 0.15, "hatch": "north east lines", "thickness": "thin"}},
    {"type": "function", "expression": "x^2 - 2x + 3"},
    {"type": "tangent", "expression": "x^2 - 2x + 3", "at_x": 2.5, "domain": [1.2, 3.6]}
  ]
}
```

The facts give the tangent `y = 3 x - \frac{13}{4}` and the area
`\frac{14}{3}`.

## Complete example and appearance

**Required:** `elements`, with a `type` and an `expression` for a function. Everything
else has a default.

```json
{
  "config": {
    "title": "$f(x) = x^3 - 3x + 1$", "x_label": "$x$", "y_label": "$y$",
    "x_range": [-2.5, 2.5], "y_range": [-3, 5], "axes": "middle", "grid": "major", "x_step": 1,
    "y_step": 1, "width": 10, "equal_axes": false, "legend": false,
    "legend_position": "north east"
  },
  "elements": [
    {
      "type": "function", "expression": "x^3 - 3x + 1",
      "label": {"text": "\\mathcal{C}_f", "pos": 0.92, "anchor": "right"}
    },
    {
      "type": "points",
      "coordinates": [[-1, 3]],
      "labels": ["M(-1, 3)"], "label_anchor": "above left", "projections": true,
      "style": {"color": "red"}
    },
    {
      "type": "points",
      "coordinates": [[1, -1]],
      "labels": ["m(1, -1)"], "label_anchor": "below right", "projections": true,
      "style": {"color": "red"}
    },
    {
      "type": "tangent", "expression": "x^3 - 3x + 1", "at_x": 0, "domain": [-1.2, 1.4],
      "style": {"color": "teal", "line": "dashed"},
      "label": {"text": "T_0", "pos": 1.0, "anchor": "right"}
    }
  ],
  "style": {
    "C_f": {"color": "blue!80!black", "width": 1.8, "label": "y = f(x)"},
    "T_0": {"color": "orange!90!black", "line": "dashed"},
    "points": {"color": "red!80!black", "size": 1.3},
    "projections": {"color": "gray", "line": "dotted"},
    "grid": {"color": "gray!25"}, "axis": {"width": 1}, "title": {"size": 13}
  }
}
```

- **Direction and place:** `x_range` and `y_range` frame the figure, `axes` puts them in
  the middle, on the left or in a box; `anchor` moves a name.
- **Show or hide:** `"projections": false`, `"grid": false`, `"tick_labels": false` or
  `"T_0": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("plot", spec)` lists the names of
  a figure.
- **Names:** `grid`, `axis`, `ticks`, `x_axis`, `y_axis`, `tick_labels`, `curves`,
  `curve_1`, `C_f`, `points`, `points_1`, `points_2`, `projections`, `tangents`,
  `tangent_1`, `T_0`, `tangent_point`, `axis_labels`, `x_label`, `x`, `y_label`, `y`,
  `title`.
