# `reinforced_concrete`: reinforcement drawings of beams, columns and footings

Draws the formwork and the reinforcement of a reinforced-concrete element as a
detailing office would: cross-sections with every bar in place, elevations with
the stirrups at their real spacing, and the plan of a footing mesh. You give
the dimensions and the bars; the tool places the bars inside the cover and the
stirrups, checks the clear spacing between bars, computes the steel areas, the
effective depth and the stirrup count, and returns them as facts, so that a
statement, a drawing and its solution never disagree.

Lengths are in centimetres, bar diameters in millimetres, as on a site drawing.

## Specification

```json
{
  "element": "beam",
  "view": "section_and_elevation",
  "width": 20, "height": 40, "length": 400,
  "bottom": [{"count": 3, "diameter": 14}],
  "top": {"count": 2, "diameter": 10},
  "stirrups": {"diameter": 6, "first": 7,
               "spacings": [{"count": 3, "spacing": 12}, {"spacing": 20}]}
}
```

| Field | Meaning |
|---|---|
| `element` | `beam`, `column` or `footing` (also `girder`, `pillar`, `post`, `pad_footing`, `spread_footing`) |
| `view` | what to draw (table below); default `section` |
| `title` | optional title of the sheet |
| `section_name` | letter of the cutting plane, `"A"` gives "Section A-A" |
| `width` | beam or column: width b; footing: width B |
| `height` | beam: depth h; column: the other side; footing: thickness |
| `length` | beam: clear span between supports; column: storey height; footing: length A |
| `circular` | column only: circular column of diameter `width` |
| `support_width` | beam only: width of the supports drawn at each end (default 20) |
| `column_width`, `column_depth` | footing only: the column sides along A and along B |
| `cover` | concrete cover to the stirrups; default 3, or 5 for a footing |
| `blinding` | footing only: draw 5 cm of blinding concrete under it (default `true`) |
| `bottom` | beam: 1 to 3 layers of bottom bars, the first one lowest |
| `top` | beam: top bars (hanger bars) |
| `longitudinal` | column: the longitudinal bars |
| `mesh_a`, `mesh_b` | footing: bottom bars parallel to A and parallel to B |
| `starters` | footing: the starter bars of the column |
| `stirrups` | stirrups of a beam, ties of a column (below) |
| `show` | what the figure writes (table below) |
| `bar_notation` | `phi` (Ø14, default), `HA` (HA 14), `H` (H14) or `T` (T14) |
| `decimal_sign` | `"."` (default) or `","` |

A field that does not belong to the element, such as `longitudinal` on a beam,
is refused rather than ignored.

### Views

| Element | Views |
|---|---|
| beam | `section`, `elevation`, `section_and_elevation` |
| column | `section`, `elevation`, `section_and_elevation` |
| footing | `section`, `plan`, `section_and_plan` |

An elevation needs `length`. A beam elevation is drawn whole when it fits, and
as a half elevation up to the axis of symmetry when the span is long.

### Bars

A bar group is `{"count": 3, "diameter": 14}`. Diameters come from the standard
series 6, 8, 10, 12, 14, 16, 20, 25, 32 and 40 mm and may be written `14`,
`"HA14"`, `"Ø14"` or `"T16"`. US bar numbers such as `#4` are read as
millimetres and refused: give the diameter in mm.

A footing mesh can be given by its spacing instead of its count:
`{"diameter": 12, "spacing": 15}` puts as many bars as needed so that no gap
exceeds 15 cm, and the facts give the true spacing. Spacing is only accepted
for footing meshes.

### Stirrups and ties

| Field | Meaning |
|---|---|
| `diameter` | stirrup diameter in mm (default 6) |
| `first` | beam: distance from the face of the support to the first stirrup; default half the first spacing |
| `spacings` | 1 to 6 runs `{"count": 3, "spacing": 12}`; a run without `count` goes on to mid-span |

The stirrups of a beam are placed from each support towards mid-span, so the
layout is symmetric. A column gets ties at the first spacing over its height.

### `show`

| Field | Default | Meaning |
|---|---|---|
| `dimensions` | `true` | formwork dimensions and the cover |
| `bar_labels` | `true` | bar marks such as "3 Ø14" on leader lines |
| `stirrup_spacing` | `true` | the chain of stirrup spacings under an elevation (3×12, 20…) |
| `steel_area` | `false` | computed steel area and stirrup count written on the figure |

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Detailing checks

The tool refuses a layout that could not be built, with a message that says
what to change:

- clear spacing between bars of at least the bar diameter and 2 cm, in each
  layer of a beam and around a column;
- a second beam layer sits one clear spacing above the first;
- at least 2 bottom bars in a beam; an even number of at least 4 bars in a
  rectangular column, at least 6 in a circular one;
- footing meshes of at least 3 bars, spaced no more than 25 cm;
- a cover that leaves room for the bars, and a column smaller than its footing.

The extra bars of a rectangular column go two by two on the longer sides first.

## Facts

```json
{
  "element": "beam",
  "bottom_bars": [{"layer": 1, "bars": "3 Ø14", "area_cm2": 4.62}],
  "As_bottom_cm2": 4.62,
  "top_bars": {"bars": "2 Ø10", "area_cm2": 1.57},
  "effective_depth_d_cm": 35.7,
  "steel_ratio_As_over_bd_percent": 0.65,
  "clear_spacing_cm": {"layer 1": 4.3, "top": 10.8},
  "stirrups": "Ø6",
  "clear_span_cm": 400.0,
  "number_of_stirrups": 22
}
```

A column gives `longitudinal_bars`, `concrete_area_cm2`, `steel_ratio_percent`,
`clear_spacing_cm`, `ties` and `number_of_ties`. A footing gives
`bars_parallel_to_A` and `bars_parallel_to_B` (bars, count, area and true
spacing), `dimensions_cm` and `starter_bars`.

The effective depth d is measured from the top of the beam to the centroid of
the bottom bars, all layers together.

## Rules

- Never write a steel area, a d or a stirrup count by hand: quote the facts.
- For a statement, set `"show": {"bar_labels": false}` and give the bars in the
  text, or hide the dimensions the student must find.
- These drawings show a layout; they do not size the element. The design
  calculation (loads, Eurocode 2 or ACI checks) stays in your text.

## Examples

`beam_section_elevation`, `beam_two_layers_ha` (two layers, HA notation,
decimal comma, steel area), `column_section_elevation`, `column_eight_bars_uk`
(H notation), `circular_column`, `footing_section_plan` (mesh by spacing and by
count, starter bars) and `footing_plan_statement` (plan only).

## Complete example and appearance

**Required:** nothing: `element` is a `beam`, a `column` or a `footing` and every size
has a default; `bottom`, `top` and `stirrups` give the steel. Everything else has a
default.

```json
{
  "element": "beam", "view": "section_and_elevation", "section_name": "A", "width": 20,
  "height": 40, "length": 400, "support_width": 20, "blinding": true,
  "bottom": [{"count": 3, "diameter": 14}],
  "top": {"count": 2, "diameter": 10},
  "stirrups": {"diameter": 6, "first": 7, "spacings": [{"count": 3, "spacing": 12}, {"spacing": 20}]},
  "show": {"dimensions": true, "bar_labels": true, "stirrup_spacing": true, "steel_area": false},
  "bar_notation": "phi", "decimal_sign": ".",
  "style": {
    "concrete": {"fill": "gray!15"},
    "stirrups": {"color": "blue!80!black", "width": 1.4},
    "bottom_1_bars": {"color": "red!80!black", "fill": "red!80!black"},
    "top_bars": {"color": "orange!90!black", "fill": "orange!90!black"},
    "bar_labels": {"bold": true},
    "dimensions": {"color": "gray!60!black"},
    "supports": {"fill": "brown!25"},
    "view_names": {"size": 11}
  }
}
```

- **Direction and place:** `view` draws the section, the elevation or both; `top` and
  `bottom` say where the bars go.
- **Show or hide:** `show` turns off the dimensions, the names of the bars or the
  spacings; `"stirrups": false`, `"concrete": {"fill": "none"}`.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("reinforced_concrete", spec)`
  lists the names of a figure.
- **Names:** `concrete`, `stirrups`, `bottom_1_bars`, `top_bars`, `bars`, `labels`,
  `leaders`, `bar_labels`, `dimensions`, `dimension_1`, `dimension_2`, `view_names`,
  `scale`, `steel_area`, `hatching`, `supports`, `break_line`, `center_lines`,
  `axis_name`, `section_marks`, `stirrup_spacing`...

