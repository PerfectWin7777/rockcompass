# `rose_diagram`: roses of directions

Draws a rose diagram as in structural geology, sedimentology or
hydrogeology: the directions (strikes of joints and faults, trends of
lineations, palaeocurrents...) are counted in classes of equal width and
each class is drawn as a petal. The tool computes the counts and
percentages, the modal class, the mean direction and the mean resultant
length, and chooses a round frequency scale.

By default the directions are axes: a joint striking 030 also strikes 210,
so the rose is symmetric over 360 degrees and its classes cover 0 to 180.
Set `"axial": false` for oriented directions such as current or wind
directions, counted over 0 to 360.

With `"statement": true` the frame is left empty for the student, with the
measurements listed under it and blanks for the results. The facts give
the answers.

## Specification

```json
{"title": "Joints of the quarry", "label": "Joint strikes",
 "values": [32, 38, 41, 35, "N40E", 118, 125, 131, 36, 29]}
```

| Field | Meaning | Default |
|---|---|---|
| `values` | up to 2000 directions, in degrees or as `"N30E"` | required |
| `weights` | a weight per direction, e.g. the length of each fracture | every direction counts 1 |
| `axial` | `true`: axes over 0 to 180, symmetric rose; `false`: directions over 0 to 360 | `true` |
| `bin_width` | width of a class: 5, 10, 15, 20, 30 or 45 degrees | 10 |
| `scale` | `linear` (petal length proportional to the count) or `area` (petal area proportional) | `linear` |
| `unit` | values of the scale: `percent` or `count` | `percent` |
| `color` | `blue`, `red`, `green`, `orange`, `purple`, `teal`, `brown`, `magenta`, `gray`, `black` | `blue` |
| `label` | what the directions are, shown over the table | none |
| `statement` | the empty frame, the measurements and blanks for the results | `false` |
| `radius` | radius of the rose, cm (2 to 8) | 4 |
| `show` | `circles`, `spokes`, `azimuths`, `mean`, `table`, `values` (counts at the petal tips) | all `true` but `values` |
| `title` | title over the rose | none |

A direction that falls on the limit of two classes goes to the upper one:
with 10 degree classes, 30 is counted in 030-040.

The mean direction of axes is found by doubling the angles, the usual
method for axial data. The mean resultant length goes from 0 (no preferred
direction) to 1 (all directions equal); with two sets of joints at a large
angle it is small, and the mean direction then says little.

## Facts

| Fact | Meaning |
|---|---|
| `n` | number of directions |
| `classes` | each class: from, to, count (or summed weight) and percentage |
| `modal_class` | the class or classes with the largest count |
| `mean_direction` | circular mean, degrees (0 to 180 for axes) |
| `mean_axis` | the mean as an axis, e.g. `041-221` |
| `mean_resultant_length` | R, from 0 to 1 |
| `circular_variance` | 1 - R |

## Examples

Palaeocurrents measured on cross-bedding, oriented, with equal-area petals:

```json
{"label": "Current directions", "axial": false, "bin_width": 30, "unit": "count", "scale": "area",
 "values": [245, 260, 251, 230, 275, 248, 262, 239, 255, 270]}
```

The statement of the same exercise for joints:

```json
{"label": "Joint strikes", "bin_width": 20, "unit": "count", "statement": true,
 "values": [32, 38, 41, 35, 118, 125, 131, 36, 29]}
```
