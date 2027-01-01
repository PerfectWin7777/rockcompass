# `mechanical_drawing`: views of a machined part

Draws the orthographic views of a machined part, as in a technical drawing
course: a rectangular block, a flat disc or a stepped shaft, with its holes,
counterbores, bores, circles of holes, pockets, slots, bosses, grooves and
keyways. The part is described by its features, never by lines: the tool
builds the solid, computes each view in first-angle projection with its
hidden edges (dashed), the section A-A, the axes, the dimensions and a title
block with the scale and the mass.

The views are exact: every edge, every outline of a cylinder and every hidden
line comes from the geometry of the solid, so the same spec always gives the
same drawing. The volume and the mass are computed from the solid and
returned as facts.

For an exercise, `blank_views` lays out a view as an empty frame for the
student to draw, and `"show": {"mass": false}` leaves the mass cell of the
title block empty.

## Specification

```json
{"name": "Support", "material": "steel",
 "base": {"type": "block", "length": 120, "width": 80, "height": 15},
 "features": [{"type": "hole", "x": 18, "y": 22, "diameter": 12},
              {"type": "hole", "x": 102, "y": 22, "diameter": 12},
              {"type": "boss", "x": 60, "y": 60, "length": 70, "width": 15, "height": 40}]}
```

| Field | Meaning | Default |
|---|---|---|
| `name` | name of the part, in the title block | `Part` |
| `material` | `steel`, `S235`, `C35`, `cast_iron`, `aluminium`, `brass`, `bronze` or `plastic` (sets the density) | `steel` |
| `base` | the raw part, see below | required |
| `features` | up to 20 machined features, see below | none |
| `views` | among `front`, `top`, `left`, `right`, `bottom`, `iso` (the front view is always drawn) | `front`, `top`, `left` |
| `blank_views` | views drawn as empty frames, for the student to complete | none |
| `section` | the front view becomes the section A-A by the middle plane, marked on the top view (block or disc) | `false` |
| `show` | `hidden_edges`, `dimensions`, `axes`, `title_block`, `mass` | all `true` |
| `decimal_sign` | `"."` or `","` | `","` in French, `"."` in English |

Units are millimetres. Axes: x to the right, y to the back, z up; the origin
is the front left corner of the underside. A disc lies flat with its centre
at x = y = its radius. A shaft lies along x with its axis at y = z = its
largest radius.

### Base

| `type` | Fields |
|---|---|
| `block` | `length` (x), `width` (y), `height` (z) |
| `disc` | `diameter`, `thickness` |
| `shaft` | `segments`: steps from left to right, each `{"length", "diameter"}` (1 to 12); `chamfer`: 45 degree chamfer at both ends |

### Features

| `type` | On | Fields |
|---|---|---|
| `hole` | block, disc | `x`, `y`, `diameter`; `depth` (blind hole, else through); `counterbore_diameter` and `counterbore_depth` |
| `counterbore` | block, disc | `x`, `y`, `diameter`, `depth`: a flat-bottomed recess from the top |
| `bore` | block, disc | `diameter`: a through hole at the centre |
| `hole_circle` | block, disc | `count`, `diameter`, `pitch_diameter`, `start_angle` (degrees); counterbore fields as for `hole` |
| `pocket` | block, disc | `x`, `y` (centre), `length`, `width`, `depth` |
| `slot` | block | `x` (axis), `width`, `depth`: across the whole width, from the top |
| `boss` | block | `x`, `y` (centre), `length`, `width`, `height`: a pad on top |
| `groove` | shaft | `x` (axis), `width`, `depth`: round the shaft |
| `keyway` | shaft | `x` (centre), `length`, `width`, `depth`: on top of the shaft |

The tool checks that every feature fits in the part: holes inside, depths
smaller than the part, a counterbore wider and shallower than its hole, the
holes of a circle apart from each other, grooves and keyways on one step and
clear of the chamfers.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Layout

First-angle projection (ISO 128-30, European method): the top view is drawn
under the front view, the left view on its right, the right view on its left
and the bottom view above it. The isometric view stands above the left view,
or on the right of the front view when there is no left view. The scale is
chosen among the standard scales (ISO 5455) so that the sheet stays within
about 15.5 cm by 15 cm.

## Dimensions

The dimensions come from the parameters, not from the lines:

- block: length and height on the front view, width on the top view;
- disc: thickness on the front view, diameter under the top view;
- holes and counterbores: position chains from the left and front edges on
  the top view, and a leader note per group of equal holes
  (`4 holes Ø9, counterbored Ø15 depth 8`);
- shaft: the diameter of each step, the chain of step lengths, the overall
  length, the chamfers, and a note for each groove and keyway.

## Facts

`part`, `material`, `density_kg_m3`, `overall_dimensions_mm` (length, width,
height, bosses included), `volume_cm3`, `mass_kg`, `views`, `blank_views`
and the list of `holes`.

## Examples

A flange in section, with its circle of holes:

```json
{"name": "Flange", "material": "cast_iron", "base": {"type": "disc", "diameter": 160, "thickness": 15},
 "features": [{"type": "bore", "diameter": 80},
              {"type": "hole_circle", "count": 8, "diameter": 12, "pitch_diameter": 120, "start_angle": 22.5}],
 "views": ["front", "top"], "section": true}
```

A stepped shaft with a keyway:

```json
{"name": "Shaft", "material": "C35", "base": {"type": "shaft", "chamfer": 1,
 "segments": [{"length": 40, "diameter": 30}, {"length": 70, "diameter": 40}, {"length": 35, "diameter": 25}]},
 "features": [{"type": "keyway", "x": 75, "length": 40, "width": 12, "depth": 5}]}
```

A statement: the left view is left blank and the mass is to be found.

```json
{"name": "Bracket", "base": {"type": "block", "length": 100, "width": 60, "height": 12},
 "features": [{"type": "hole", "x": 20, "y": 30, "diameter": 10, "depth": 8},
              {"type": "counterbore", "x": 80, "y": 30, "diameter": 20, "depth": 4},
              {"type": "boss", "x": 50, "y": 30, "length": 20, "width": 20, "height": 25}],
 "blank_views": ["left"], "show": {"mass": false}}
```

## Complete example and appearance

**Required:** `base`, the starting solid. The machining goes in `features`. Everything
else has a default.

```json
{
  "name": "Flange", "material": "cast_iron",
  "base": {"type": "disc", "diameter": 160, "thickness": 15, "chamfer": 0},
  "features": [
    {"type": "bore", "diameter": 80, "start_angle": 0},
    {"type": "hole_circle", "diameter": 12, "count": 8, "pitch_diameter": 120, "start_angle": 22.5}
  ],
  "views": ["front", "top"], "section": true,
  "show": {"hidden_edges": true, "dimensions": true, "axes": true, "title_block": true, "mass": true},
  "decimal_sign": ".",
  "style": {
    "outlines": {"width": 1.6},
    "hatching": {"color": "blue!70!black", "width": 0.4},
    "center_lines": {"color": "red!80!black"},
    "dimensions": {"color": "gray!60!black"},
    "view_names": {"bold": true},
    "section_marks": {"color": "red!80!black"},
    "title_block": {"fill": "yellow!15"}
  }
}
```

- **Direction and place:** `views` lists the faces to draw (`front`, `top`, `left`,
  `right`, `iso`...), in first-angle projection.
- **Show or hide:** `show` turns off the hidden edges, the dimensions, the axes, the
  title block or the mass; `"section_marks": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("mechanical_drawing", spec)`
  lists the names of a figure.
- **Names:** `front_view`, `hatching`, `top_view`, `outlines`, `hidden_edges`,
  `view_names`, `center_lines`, `section_marks`, `dimensions`, `dimension_1`,
  `varnothing`, `labels`, `leaders`, `title_block`.
