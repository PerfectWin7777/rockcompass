# `stereonet`: stereographic projection of planes and lines

Draws a Schmidt net (equal-area) or a Wulff net (equal-angle), lower
hemisphere by default, as in structural geology: planes as great circles or
poles, lines as points, and sets of measurements as points with density
contours. Every position is computed from the measurements, and so are the
results listed beside the net: poles, lines of intersection of pairs of
planes and the angles between them, the mean orientation of a set with its
Fisher statistics, the best-fit girdle and its axis (the fold axis of a pi
diagram), and the density maximum.

With `"statement": true` the net is left empty for the student, with the
measurements to plot and blanks for the results. The facts give the
answers.

## Orientations

Azimuths run clockwise from north, 0 to 360; dips and plunges downwards from
the horizontal, 0 to 90.

- A plane is `"120/30"`: dip direction 120, dip 30. With
  `"notation": "strike/dip"`, `"030/30"` is read as strike 030 and dip 30 to
  the right of the strike (right-hand rule). A plane can always be written
  with its strike and the side it dips to, `"N30E/40SE"`, or as an object:
  `{"dip_direction": 120, "dip": 30}`, `{"strike": 30, "dip": 30}` (right-hand
  rule) or `{"strike": "N30E", "dip": 40, "dip_side": "SE"}`.
- A line is `"120/30"`: trend 120, plunge 30, or `{"trend": 120, "plunge": 30}`.
- Quadrant azimuths such as `"N30E"` or `"S45W"` are accepted everywhere.

## Specification

```json
{"title": "Bedding and two faults",
 "planes": [{"orientation": "120/30", "label": "S0"}, {"orientation": "240/60", "label": "F1"}],
 "lines": [{"orientation": "300/20", "label": "L1"}],
 "intersections": true}
```

| Field | Meaning | Default |
|---|---|---|
| `net` | `schmidt` (equal-area) or `wulff` (equal-angle) | `schmidt` |
| `hemisphere` | `lower` or `upper` | `lower` |
| `notation` | how plane strings are read: `dip_direction/dip` or `strike/dip` | `dip_direction/dip` |
| `planes` | up to 24 planes: orientation, `label`, `color`, `draw` (`great_circle`, `pole` or `both`) | none |
| `plane_style` | default `draw` of the planes | `great_circle` |
| `lines` | up to 24 lines: orientation, `label`, `color` | none |
| `intersections` | `true` for every pair of planes (6 planes at most), or a list of label pairs such as `[["S0", "F1"]]` | `false` |
| `datasets` | up to 4 sets of measurements (see below) | none |
| `statement` | the empty net with the measurements and blanks for the results | `false` |
| `grid_step` | degrees between the lines of the net: 2, 5 or 10 | 10 |
| `radius` | radius of the net, cm (2.5 to 8) | 4.5 |
| `show` | `grid`, `labels`, `ticks`, `azimuths`, `table`, `legend`, `center` | all `true` but `azimuths` |
| `title` | title over the net | none |

A dataset: `values` (up to 600 measurements, as `"120/30"` or `[120, 30]`),
`kind` (`planes`, whose poles are plotted, or `lines`), `label`, `color`,
`marker` (`dot`, `square`, `triangle`, `diamond`, `circle`, `cross`), and
the options:

- `contours`: density contours by the exponential Kamb method (Vollmer,
  1995), in multiples of a uniform distribution, which is also the
  percentage of the data per 1 % of the area of the net. `levels` sets them;
  by default 3 to 6 round levels under the maximum are chosen.
- `mean`: the mean orientation (and for poles the mean plane, dashed).
- `cone`: the 95 % cone of confidence around the mean (Fisher).
- `girdle`: the best-fit great circle of the data (dash-dot) and its axis
  β, the eigenvector of least eigenvalue: the fold axis of a pi diagram.
- `points`: `false` to draw the contours alone.

Colours: `black`, `blue`, `red`, `green`, `orange`, `purple`, `teal`,
`brown`, `magenta`, `gray`.

The specification is rejected when an orientation cannot be read or is out
of range, two planes share a label, an intersection names an unknown plane,
or a set is too small for what it asks (3 measurements for contours and a
girdle, 2 for a mean).

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Facts

| Fact | Meaning |
|---|---|
| `planes` | label, dip direction, dip, strike (right-hand rule), trend and plunge of the pole |
| `lines` | label, trend, plunge |
| `intersections` | the two planes, trend and plunge of their line of intersection, acute angle between the planes |
| `datasets` | count, mean pole and mean plane (or mean line), resultant length, Fisher `k` and `alpha95`, eigenvalues of the orientation tensor, shape `K` of Woodcock, girdle plane and axis, and for contours the levels, the maximum density and where it lies |

A shape `K` above 1 means a cluster, below 1 a girdle.

## Examples

Planes and their intersections:

```json
{"planes": [{"orientation": "120/30", "label": "S0"}, {"orientation": "240/60", "label": "F1"},
            {"orientation": "010/75", "label": "F2", "draw": "both"}],
 "lines": [{"orientation": "300/20", "label": "L1"}], "intersections": true}
```

A pi diagram: poles of bedding with contours, the girdle and the fold axis:

```json
{"title": "Bedding around a fold",
 "datasets": [{"label": "Bedding S0", "values": ["122/35", "305/48", "118/22", "296/61", "125/44"],
               "contours": true, "girdle": true}]}
```

Lineations on a Wulff net with their mean and cone of confidence:

```json
{"net": "wulff",
 "datasets": [{"kind": "lines", "values": ["040/30", "035/25", "048/35", "030/28"],
               "mean": true, "cone": true, "marker": "triangle"}]}
```

## Complete example and appearance

**Required:** nothing but what you plot: `planes`, `lines`, `poles` or measurements.
Everything else has a default.

```json
{
  "title": "Bedding and two faults", "net": "schmidt", "hemisphere": "lower",
  "notation": "dip_direction/dip",
  "planes": [
    {"dip_direction": 120, "dip": 30, "label": "S0"},
    {"dip_direction": 240, "dip": 60, "label": "F1"},
    {"dip_direction": 10, "dip": 75, "label": "F2", "draw": "both"}
  ],
  "lines": [{"trend": 300, "plunge": 20, "label": "L1"}],
  "plane_style": "great_circle", "intersections": true, "statement": false, "grid_step": 10,
  "radius": 4.5,
  "show": {
    "grid": true, "labels": true, "ticks": true, "azimuths": false, "table": true,
    "legend": true, "center": true
  },
  "style": {
    "S_0": {"color": "green!50!black", "width": 2},
    "F_1": {"color": "red!80!black", "width": 1.6},
    "F_2": {"color": "orange!90!black", "width": 1.6, "line": "dashed"},
    "intersections": {"color": "black", "size": 1.3},
    "L_1": {"color": "blue", "size": 1.4},
    "grid": {"color": "gray!30"}, "outer_circle": {"width": 1.6}, "north": {"bold": true},
    "title": {"size": 12, "bold": true}
  }
}
```

- **Direction and place:** each plane has its `dip_direction` and `dip`, or its
  `strike`, as `notation` says; `hemisphere` is the lower or the upper one.
- **Show or hide:** `show` turns off the grid, the ticks, the names, the table or the
  legend; `"F_2": false`, `"intersections": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("stereonet", spec)` lists the
  names of a figure.
- **Names:** `grid`, `ticks`, `azimuths`, `north`, `center`, `planes`, `S_0`, `F_1`,
  `F_2`, `great_circles`, `labels`, `poles`, `measured_lines`, `L_1`, `intersections`,
  `I_1`, `I_2`, `I_3`, `outer_circle`, `label_s0`, `label_f1`, `net_name`, `table`,
  `title`...
