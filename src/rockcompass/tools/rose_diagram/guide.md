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

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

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

## Complete example and appearance

**Required:** `values`, the azimuths in degrees (or the counts of each class).
Everything else has a default.

```json
{
  "title": "Palaeocurrents from cross-bedding",
  "values": [
    252, 281, 227, 275, 244, 243, 297, 254, 249, 268, 278, 249, 265, 226, 241, 239, 217, 212, 209, 244,
    246, 242, 252, 217, 248, 256, 269, 229, 240, 200, 237, 195, 215, 278, 195, 270, 258, 242, 261, 263,
    276, 244, 235, 235, 225, 249, 230, 277
  ],
  "label": "Current directions", "axial": false, "bin_width": 30, "scale": "area",
  "unit": "count", "color": "orange", "statement": false, "radius": 4,
  "show": {"circles": true, "spokes": true, "azimuths": true, "mean": true, "table": true, "values": true},
  "style": {
    "petals": {"fill": "teal!35", "color": "teal!60!black"},
    "modal_class": {"fill": "orange!70"},
    "mean": {"color": "red!80!black", "width": 2},
    "circles": {"color": "gray!50", "line": "dotted"},
    "spokes": {"color": "gray!30"}, "values": {"size": 8},
    "north": {"bold": true, "size": 11},
    "title": {"size": 12, "bold": true}
  }
}
```

- **Direction and place:** north is up and azimuths turn clockwise; `axial` draws each
  direction on both sides.
- **Show or hide:** `show` turns off the circles, the spokes, the azimuths, the mean or
  the table; `"petal_240": false` hides one class.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("rose_diagram", spec)` lists the
  names of a figure.
- **Names:** `spokes`, `circles`, `petals`, `petal_180`, `value_180`, `petal_210`,
  `value_210`, `modal_class`, `table`, `mean`, `outer_circle`, `ticks`, `azimuths`,
  `azimuth_30`, `azimuth_60`, `north`, `circle_labels`, `measurements`, `class_width`,
  `scale`, `resultant`, `title`...
