# `building_section`: schematic sections of floors, flat roofs and timber trusses

Draws the schematic sections (not to scale) used in construction technology
statements: a **rib-and-block floor**, a **solid slab floor**, a **timber floor
on battens**, a **flat roof** with its layers and a **timber roof truss**. The
parts carry circled numbers for the student to name ("Name the parts numbered
1 to 6"), or their names for a lesson or a solution, and the usual
dimensions.

The facts give `part_numbers` (number to name: the answer to "name the
parts") and the values a solution needs: the designation and depth of a
floor, joists or battens per metre, the fall and the thicknesses of a screed
to falls, the length and pitch of a rafter. Quote the numbers given by
`part_numbers`; never renumber by hand.

## Common fields

| Field | Meaning | Default |
|---|---|---|
| `kind` | `rib_and_block_floor`, `solid_slab_floor`, `timber_floor`, `flat_roof`, `timber_truss` | required |
| `labels` | `numbers` (the student names the parts), `names` (lesson, solution) or `none` | `numbers` |
| `dimensions` | usual dimensions (cm for floors, m for the truss) | `true` |
| `title` | title under the figure; leave it out when the statement has its own caption | none |
| `decimal_sign` | `"."` or `","` | `","` in French, `"."` in English |

Accepted aliases of `kind`: `hollow_block_floor`, `beam_and_block_floor`,
`solid_slab`, `wood_floor`, `roof_terrace`, `king_post_truss`, `roof_truss`.
A field that belongs to another kind, such as `span` on a floor, is refused.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Rib-and-block floor (`rib_and_block_floor`)

Parts: concrete topping, welded mesh, hollow block, precast joist, ring beam,
load-bearing wall.

| Field | Meaning | Default |
|---|---|---|
| `block_height` | height of the hollow blocks (12, 16, 20, 25 cm) | 16 |
| `topping` | concrete topping (cm) | 4 |
| `joist_spacing` | centre-to-centre spacing of the joists (cm) | 60 |
| `show_mesh` | welded mesh in the topping | `true` |
| `show_wall` | load-bearing wall and ring beam on the left (else a break line) | `true` |

Facts: `designation` ("16+4"), `total_depth_cm`, `joist_spacing_cm`,
`joists_per_metre`, `topping_concrete_m3_per_m2`.

## Solid slab floor (`solid_slab_floor`)

Parts: floor tiles, mortar bed (or screed), reinforced concrete slab, bottom
reinforcement, load-bearing wall. Fields: `slab_thickness` (15),
`floor_finish` (`tiles`, `screed` or `none`), `show_wall`. Facts:
`slab_thickness_cm`, `concrete_m3_per_m2`.

## Timber floor on battens (`timber_floor`)

Parts: floorboards, batten, insulation (with `batten_insulation`), base.
Fields: `batten_width` (7), `batten_height` (5), `batten_spacing` (40),
`board_thickness` (2.7), `batten_insulation` (`false`). Facts:
`total_depth_cm`, `batten_spacing_cm`, `battens_per_metre`.

## Flat roof (`flat_roof`)

Parts: roof slab, then the layers from the bottom up, waterproofing upstand,
parapet, wall.

| Field | Meaning | Default |
|---|---|---|
| `roof_layers` | among `screed_to_falls`, `vapour_barrier`, `insulation`, `waterproofing`, `protection`, put back in physical order | screed, insulation, waterproofing, protection |
| `protection` | `gravel` (non-accessible roof) or `paving` (accessible roof) | `gravel` |
| `slope_percent` | fall of the screed (%) | 2 |
| `roof_length` | length along the fall (m): the screed rises by slope times length | 7.5 |
| `min_thickness` | thickness of the screed at its low point (cm) | 4 |
| `parapet`, `upstand` | parapet, waterproofing turned up against it | `true`, `true` |

Facts: `layers_bottom_to_top`, `roof` (accessible or not), `slope_percent`,
`screed_to_falls` (`fall_cm`, `thickness_low_cm`, `thickness_high_cm`,
`mean_thickness_cm`, `length_along_fall_m`) and the usual rule for the upstand.

## Timber truss (`timber_truss`)

Parts: tie beam, principal rafter, king post, strut (with
`"truss": "king_post_and_struts"`), purlin, ridge purlin, supporting wall.

| Field | Meaning | Default |
|---|---|---|
| `truss` | `king_post` or `king_post_and_struts` | `king_post_and_struts` |
| `span`, `rise` | span and height (m), dimensioned | 8, 2.5 |
| `purlins_per_side` | purlins on each slope (0 to 6) | 3 |
| `ridge_purlin`, `walls` | ridge purlin, supporting walls | `true`, `true` |

Facts: `span_m`, `rise_m`, `rafter_length_m`, `pitch_deg`, `slope_percent`,
`purlins`.

## Example: a statement on a flat roof

```json
{"kind": "flat_roof", "slope_percent": 2, "roof_length": 7.5, "min_thickness": 4}
```

Statement: "Document 2 shows the section of a non-accessible flat roof.
1. Name the parts numbered 1 to 8. 2. What is the waterproofing upstand for?
3. The roof is 7.50 m long along its 2 % fall: compute the rise of the screed
and its thickness at the high point (4 cm at the low point)." The solution
reads `part_numbers`, `fall_cm` (15 cm) and `thickness_high_cm` (19 cm).

## Complete example and appearance

**Required:** nothing: `kind` chooses the detail (`solid_slab_floor`,
`beam_block_floor`, `batten_floor`, `flat_roof`, `roof_truss`) and every size has a
default. Everything else has a default.

```json
{
  "kind": "solid_slab_floor", "labels": "names", "dimensions": true,
  "title": "Solid slab floor on a load-bearing wall",
  "decimal_sign": ".", "slab_thickness": 15, "floor_finish": "tiles", "show_wall": true,
  "style": {
    "slab": {"fill": "gray!30"},
    "bars": {"color": "red!80!black", "fill": "red!80!black"},
    "screed": {"fill": "yellow!35"},
    "tiles": {"fill": "orange!60"}, "wall": {"fill": "brown!30"},
    "label_bars": {"label": "steel mesh", "color": "red!80!black"},
    "leaders": {"color": "gray", "width": 0.4},
    "dimensions": {"color": "blue!70!black"},
    "title": {"size": 12, "bold": true}
  }
}
```

- **Direction and place:** the slab spans to the right of its wall; `show_wall` takes
  the wall off.
- **Show or hide:** `labels` writes names, numbers or nothing; `"screed": false`,
  `"label_bars": false` or `"dimensions": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("building_section", spec)` lists
  the names of a figure.
- **Names:** `wall`, `slab`, `bars`, `screed`, `tiles`, `break_line`, `dimensions`,
  `units`, `labels`, `label_tiles`, `label_screed`, `leaders`, `title`...
