# `chart`: statistical charts and periodic signals

Draws the charts of descriptive statistics and of signals with **pgfplots**:
bar charts, stem (bar) diagrams, histograms, line charts, scatter plots with a
regression line, box plots, pie and donut charts, and periodic or damped
signals. Every statistic is computed in Python before drawing, so the figure
and its facts always agree: totals, means, standard deviations, quartiles,
regression coefficients, percentages, periods, phase differences.

## Specification

```json
{
  "config": {"title": "Average grade by subject", "y_label": "Grade (out of 20)", "y_range": [0, 20]},
  "chart": {
    "type": "bar",
    "categories": ["Maths", "Physics", "Biology"],
    "series": [
      {"name": "Class A", "values": [12.5, 11, 14.2]},
      {"name": "Class B", "values": [14, 12.8, 11.5]}
    ]
  }
}
```

A specification has a `config` (optional) and one `chart`, chosen by its
`type`: `bar`, `stem`, `histogram`, `line`, `scatter`, `boxplot`, `pie` or
`periodic`.

Text fields (title, labels, names) may hold math between dollars, such as
`"$u(t)$"` or `"Mass $m$ (kg)"`. Everything outside the dollars is written as
plain text, so `%`, `&` or `#` need no escaping. Colours are xcolor names or
mixes: `"teal"`, `"red!70!black"`, `"blue!40"`.

### `config`

| Field | Default | Meaning |
| --- | --- | --- |
| `title` | none | Title above the chart. |
| `x_label`, `y_label` | none | Axis labels. Histograms and periodic charts add a sensible one when omitted. |
| `x_range`, `y_range` | computed | Visible intervals, `[min, max]`. Computed from the data, with a little room, when omitted. |
| `x_step`, `y_step` | automatic | Distance between ticks. |
| `width`, `height` | `11`, `7` | Size in centimetres. |
| `grid` | `true` | Light grid behind the data. |
| `legend` | `true` | Show a legend when the series or signals have names. |
| `legend_position` | automatic | Without it, the first corner where the legend hides no data, or else the right of the chart. `"north east"`, `"north west"`, `"south east"`, `"south west"`, `"outer north east"` (right of the chart) or `"below"` (under the chart, in one row). |
| `palette` | built in | Colours used in turn by the series that have no `color`. |
| `decimals` | `2` | Decimals of the numbers written on the chart. Facts keep full precision. |

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Chart types

### `bar`: bar charts

| Field | Default | Meaning |
| --- | --- | --- |
| `categories` | required | One name per bar or group of bars. |
| `series` | required | Each with `values` (one per category), an optional `name` (legend) and `color`. |
| `stacked` | `false` | Stack the series instead of putting them side by side. Values must then be zero or more. |
| `horizontal` | `false` | Horizontal bars, useful for long category names. |
| `bar_width` | `0.7` | Width of a bar, or of a group, as a fraction of the space of a category. |
| `value_labels` | `true` | Write each value at the end of its bar (and the total on top of a stack). |

A series with the wrong number of values is refused with the count it has.

### `stem`: diagrams of a discrete variable

`x` lists the values taken by the variable, and each series gives one count
(or frequency) per value: `{"values": [12, 25, 31], "mark": "*"}`. Each value
is drawn as a vertical segment topped by a mark. `value_labels` (default
`true`) writes the counts. The `x` values must be distinct.

### `histogram`: grouped data

`classes` lists contiguous classes `[lower, upper)` with their `count`:
`{"lower": 10, "upper": 15, "count": 35}`. A gap or an overlap between two
classes is refused.

| Field | Default | Meaning |
| --- | --- | --- |
| `heights` | `"auto"` | `"count"`: the height is the count, which is only right for classes of equal width (refused otherwise). `"density"`: the height is count / width, so that each **area** is proportional to its count. `"auto"`: density as soon as the widths differ. |
| `color` | `"blue!45"` | Fill colour of the bars. |
| `value_labels` | `true` | Write each count above its bar. |
| `polygon` | `false` | Also draw the frequency polygon, closed on the midpoints of the empty classes on either side. |

### `line`: line charts

Each series has `points` (`[x, y]` pairs), and optionally `name`, `color`,
`mark` (`"*"`, `"o"`, `"x"`, `"+"`, `"square*"`, `"diamond*"`, `"triangle*"`,
`"none"`), `line` (`"solid"`, `"dashed"`, `"dotted"`, `"dashdotted"`) and
`smooth`.

### `scatter`: scatter plots and linear regression

Each series has `points`, and optionally `name`, `color` and `mark`. Add
`"regression": {}` to fit the least-squares line of `y` on `x` over all the
points:

| Field | Default | Meaning |
| --- | --- | --- |
| `show` | `true` | Draw the line across the plot. |
| `color` | `"red!80!black"` | Colour of the line and of the mean point. |
| `mean_point` | `true` | Mark the mean point G(x̄, ȳ), which always lies on the line. |
| `mean_point_label` | `"G"` | Its label. |
| `equation_in_legend` | `true` | Put `y = ax + b` in the legend. |

A regression needs at least two points with different `x` values.

### `boxplot`: box plots

Each series gives either its raw `values` or a five-number `summary`
(`minimum`, `q1`, `median`, `q3`, `maximum`), not both.

| Field | Default | Meaning |
| --- | --- | --- |
| `horizontal` | `true` | Horizontal boxes, one row per series. |
| `quartiles` | `"tukey"` | How Q1 and Q3 are computed from raw data. `"tukey"`: medians of the lower and upper halves. `"rank"`: Q1 is the first value with at least 25 % of the data at or below it, and Q3 the first with at least 75 %; this is the rule taught in French schools. `"linear"`: linear interpolation, as in spreadsheets and numpy. |
| `outliers` | `false` | Stop the whiskers at the last values within 1.5 IQR of the box and draw the values beyond as separate points. |
| `show_mean` | `false` | Mark the mean with a cross. |
| `value_labels` | `false` | Write the five numbers along the axis. |

### `pie`: pie and donut charts

`slices` lists `{"label": "Food", "value": 300}`; the values need not add up
to 100. Labels go in two columns beside the chart, joined to their slice by a
thin line and spread out so that they never overlap, even for small slices.

| Field | Default | Meaning |
| --- | --- | --- |
| `percentages` | `true` | Write the percentage of each slice. |
| `values` | `false` | Write the value of each slice. |
| `angles` | `false` | Write the angle of each slice in degrees, as when building the chart with a protractor. |
| `donut` | `false` | Leave a hole in the middle. |
| `start_angle` | `90` | Direction where the first slice starts; slices go clockwise. |
| `radius` | `3` | Radius in centimetres. |

Numbers are written inside slices that are wide enough, and beside the label
of the others.

### `periodic`: signals

Each signal has an `amplitude`, a `period` (seconds) **or** a `frequency`
(hertz), and optionally:

| Field | Default | Meaning |
| --- | --- | --- |
| `name` | none | Legend entry, and the name used by `phase_shift`, such as `"$u(t)$"`. |
| `waveform` | `"sine"` | `"sine"`, `"cosine"`, `"square"`, `"triangle"` or `"sawtooth"`. |
| `phase` | `0` | Phase at the origin, in radians. |
| `offset` | `0` | Constant added to the signal (DC component). |
| `damping` | none | Time constant τ of a decay `exp(-t/τ)`, for sine and cosine only. |
| `envelope` | `false` | Draw the envelopes `±A exp(-t/τ)` of a damped signal. |
| `color`, `line` | palette, `"solid"` | Style of the curve. |

Options of the chart:

| Field | Default | Meaning |
| --- | --- | --- |
| `periods` | `2` | Number of periods of the slowest signal shown, when there is no `x_range`. |
| `time_unit` | `"auto"` | Unit of the time axis: `"s"`, `"ms"`, `"us"`, or chosen from the period. `x_range` is given in seconds. |
| `amplitude_lines` | `false` | Dotted lines at the maximum and minimum of each signal. |
| `period_mark` | `false` | Show one period T of the first signal with a double arrow. |
| `phase_shift` | none | `{"between": ["$u(t)$", "$i(t)$"]}`: show the time shift Δt between the two signals and the phase difference φ = 2π Δt / T. Both signals must have the same period. |

Square and sawtooth signals are drawn with exact vertical jumps, not with
sampled curves.

## Facts

Every chart returns `type` and the numbers it was built from:

- `bar`: per series the count, total, mean, standard deviation, minimum,
  maximum and largest category; per category the total when there are several
  series.
- `stem`: per series the total count, mean, variance, standard deviation,
  median and mode.
- `histogram`: per class its width, height and relative frequency; the total,
  the mean and standard deviation computed from the class midpoints, and the
  modal class (the tallest bar).
- `line`: per series the number of points, the mean of y, and the highest and
  lowest points.
- `scatter`: the number of points, the means, and with a regression its slope,
  intercept, equation, correlation coefficient r, r² and mean point.
- `boxplot`: per series the five numbers, the interquartile range, the range,
  the mean, the count, the whiskers and the outliers.
- `pie`: the total, and per slice its percentage and angle.
- `periodic`: per signal its amplitude, peak-to-peak value, period, frequency,
  angular frequency, phase in radians and degrees, offset, and its RMS value
  (undamped signals) or time constant; with `phase_shift`, the phase
  difference, the time shift and which signal lags.

## Method

1. Pick the chart from the data: categories → `bar`; values of a discrete
   variable with counts → `stem`; classes `[a, b)` → `histogram`; a quantity
   over time → `line`; two quantitative variables → `scatter`; spreads to
   compare → `boxplot`; shares of a whole → `pie`; a voltage, current or
   oscillation → `periodic`.
2. Copy the data exactly. Do not round, sort or complete it: the facts are
   computed from what you give.
3. Name every series that should appear in the legend, and only those.
4. Choose `quartiles` to match the course or the exercise when it says how
   quartiles are computed.
5. Read the facts back to check the figure against the statement, for example
   the total of a histogram or the period of a signal.

## Example: a histogram with unequal classes

```json
{
  "config": {"title": "Ages of the members of a sports club", "x_label": "Age (years)"},
  "chart": {
    "type": "histogram",
    "classes": [
      {"lower": 10, "upper": 15, "count": 20},
      {"lower": 15, "upper": 20, "count": 35},
      {"lower": 20, "upper": 30, "count": 40},
      {"lower": 30, "upper": 50, "count": 30},
      {"lower": 50, "upper": 70, "count": 12}
    ]
  }
}
```

The widths differ, so the heights are densities and the y axis is labelled
"Frequency density".

## Example: voltage and current out of phase

```json
{
  "config": {"title": "Voltage and current in an RLC circuit", "y_label": "$u$ (V), $i$ (A)"},
  "chart": {
    "type": "periodic",
    "signals": [
      {"name": "$u(t)$", "amplitude": 10, "frequency": 50},
      {"name": "$i(t)$", "amplitude": 6, "frequency": 50, "phase": -0.7854}
    ],
    "amplitude_lines": true,
    "phase_shift": {"between": ["$u(t)$", "$i(t)$"]}
  }
}
```

The facts give a period of 20 ms, a time shift of 2.5 ms and a phase
difference of 45°, with `i(t)` lagging.

## Complete example and appearance

**Required:** the `chart` with its `type` and its data: `categories` and `series` for
bars, `values` for a histogram, `labels` and `values` for a pie. Everything else has a
default.

```json
{
  "config": {
    "title": "Average grade by subject", "y_label": "Grade (out of 20)", "y_range": [0, 20],
    "y_step": 4, "width": 11, "height": 7, "grid": true, "legend": true,
    "legend_position": "below", "decimals": 2
  },
  "chart": {
    "type": "bar",
    "categories": ["Maths", "Physics", "Biology", "History", "English"],
    "series": [
      {"name": "Class A", "values": [12.5, 11, 14.2, 13, 15.1]},
      {"name": "Class B", "values": [14, 12.8, 11.5, 12.2, 13.4]}
    ],
    "stacked": false, "horizontal": false, "bar_width": 0.7, "value_labels": true
  },
  "style": {
    "class_a": {"fill": "teal!55", "color": "teal!60!black"},
    "class_b": {"fill": "orange!55", "color": "orange!60!black"},
    "value_labels": {"size": 7},
    "grid": {"color": "gray!40", "line": "dotted"},
    "axis": {"width": 0.8},
    "y_label": {"label": "Average (out of 20)", "color": "gray!50!black"},
    "title": {"size": 13, "bold": true},
    "legend": {"size": 9}
  }
}
```

- **Direction and place:** `"horizontal": true` lays the bars down, `stacked` piles them
  up, `legend_position` moves the legend.
- **Show or hide:** `"value_labels": false`, `"grid": false`, `"legend": false`,
  `"history": false` (one category) or `"class_b": false` (one series).
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("chart", spec)` lists the names
  of a figure.
- **Names:** `grid`, `axis`, `ticks`, `x_axis`, `y_axis`, `tick_labels`, `bars`,
  `maths`, `series_1`, `physics`, `biology`, `history`, `english`, `series`, `class_a`,
  `value_labels`, `series_2`, `class_b`, `axis_labels`, `y_label`, `title`, `legend`,
  `legend_1`, `legend_2`.
