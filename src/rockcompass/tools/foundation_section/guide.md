# `foundation_section`: wall foundation sections for quantity surveying

Draws the cross-section of a wall on a strip footing as it appears in a bill of
quantities exercise: lean concrete blinding, footing with its sloped top, wall
(concrete blocks, bricks, rubble stone or concrete), ring beam, trench,
backfill, natural ground level and, if wanted, a ground-floor slab on hardcore.
Every size is in centimetres. A tall wall is drawn broken, with its true
height dimensioned.

The tool also computes the quantities for the length of the wall: excavation,
blinding, footing, sloped top, ring beam, reinforced concrete, backfill, spoil
to cart away, masonry area and number of units, cement in kilograms and in
bags. A statement, its figure and its solution come from the same numbers.

## Specification

```json
{
  "title": "Section through a facade wall",
  "footing_width": 60, "footing_height": 20, "sloped_top_height": 15,
  "wall_thickness": 20, "wall_height": 320, "ring_beam_height": 20,
  "ground_above_footing": 10, "wall_length": 24
}
```

| Field | Meaning | Default |
|---|---|---|
| `lean_thickness` | lean concrete blinding under the footing (0 = none) | 5 |
| `lean_overhang` | blinding overhang on each side of the footing | 5 |
| `footing_width`, `footing_height` | strip footing, its rectangular part | 60, 20 |
| `sloped_top_height` | sloped top of the footing, from its edges up to the wall faces (0 = flat) | 15 |
| `wall_thickness` | wall thickness; must be less than the footing width | 20 |
| `wall_height` | wall from the top of the footing to the ring beam | 320 |
| `wall_material` | `blocks`, `bricks`, `rubble` or `concrete` | `blocks` |
| `ring_beam_height` | reinforced concrete ring beam on top of the wall (0 = none) | 20 |
| `ground_above_footing` | natural ground level above the top of the footing: the buried height of the wall (may be negative, down to `-sloped_top_height`) | 10 |
| `trench_overwidth` | working space dug on each side of the blinding | 0 |
| `slab` | ground-floor slab, `{"side": "right", "hardcore": 15, "thickness": 8, "width": 80}` | none |
| `labels` | `names` (leader lines), `numbers` (circled numbers to quote in a statement) or `none` | `names` |
| `dimensions` | dimensions in cm | `true` |
| `wall_length` | length of the wall in metres, for the quantities | 10 |
| `cement_reinforced`, `cement_lean` | cement content in kg/m³ of the reinforced concrete and of the blinding | 350, 150 |
| `cement_bag` | mass of a bag of cement in kg | 50 |
| `units_per_m2` | masonry units per m² of wall; 12.5 for 20 × 40 cm blocks when not given; give it for bricks | none |
| `title` | title under the figure; default "Section through the wall foundation" | none |
| `decimal_sign` | `"."` or `","` | `","` in French, `"."` in English |

Accepted aliases: `agglos`, `parpaings`, `hollow_blocks` for `blocks`;
`briques` for `bricks`; `stone`, `moellons` for `rubble`; `beton` for
`concrete`; `numbered` for `numbers`.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## The figure

- The trench, its backfill (cross-hatched) and the natural ground line marked
  NGL on both sides.
- Blinding in light grey, footing and ring beam with the concrete pattern,
  masonry with oblique hatching, a concrete wall with the concrete pattern.
- The slab and its hardcore lie on the natural ground against the wall. With
  `"side": "left"` the whole figure is mirrored.
- The part names (or numbers) stand on the slab side; the vertical chain of
  dimensions (blinding, footing, sloped top, wall, ring beam) and the buried
  height stand on the other side; the widths (overhangs, footing, trench) are
  under the figure and the wall thickness above it.
- The scale is the largest standard one at which the figure fits, and is
  written under the title.

## Facts

For `{"wall_length": 24}`:

```json
{
  "wall_length_m": 24.0,
  "trench_width_m": 0.7,
  "trench_depth_m": 0.5,
  "volumes_m3": {
    "excavation": 8.4,
    "lean_concrete": 0.84,
    "footing": 2.88,
    "sloped_top": 1.44,
    "ring_beam": 0.96,
    "reinforced_concrete_total": 5.28,
    "backfill": 2.76,
    "surplus_spoil": 5.64
  },
  "masonry_area_m2": 76.8,
  "units_per_m2": 12.5,
  "masonry_units": 960,
  "cement_kg": 1974.0,
  "cement_bags": 40
}
```

- `excavation` is the trench, from its bottom to the natural ground, times the
  wall length.
- `backfill` is the trench under the natural ground minus what the blinding,
  the footing, the sloped top and the buried part of the wall fill.
- `surplus_spoil` is the excavated earth that is not put back.
- `reinforced_concrete_total` adds the footing, the sloped top, the ring beam
  and, for a concrete wall, the wall itself.
- `cement_kg` is the reinforced concrete at `cement_reinforced` plus the
  blinding at `cement_lean`; `cement_bags` is rounded up.
- With a slab: `slab_m3_per_m` and `hardcore_m3_per_m`, per metre of wall.
- With `"labels": "numbers"`: `part_numbers`, such as `{"1": "lean concrete",
  "2": "footing", ...}`, to write a statement that says "compute the volume of
  part 2".

No bulking factor and no wastage are applied: add them in the statement if
the exercise asks for them.

## Checks

- The wall must be thinner than the footing.
- The natural ground cannot be below the top of the rectangular part of the
  footing, nor above the top of the wall.
- A concrete wall has no masonry units, so `units_per_m2` is refused for it.

## Examples

- `block_wall_quantities`: the classic exercise, a 24 m block wall.
- `numbered_statement`: numbered parts, bricks, a wider trench, a slab on the
  left.
- `rubble_wall_flat_footing`: a rubble stone wall on a footing without sloped
  top or ring beam.
- `concrete_wall_slab_comma`: a basement concrete wall with its slab, 25 kg
  bags and a decimal comma.

## Complete example and appearance

**Required:** nothing: every size has a default. Give `wall_length` to get the
quantities. Everything else has a default.

```json
{
  "title": "Section through a facade wall", "lean_thickness": 5, "lean_overhang": 5,
  "footing_width": 60, "footing_height": 20, "wall_thickness": 20, "wall_height": 320,
  "wall_material": "blocks", "ring_beam_height": 20, "ground_above_footing": 10,
  "trench_overwidth": 0, "labels": "names", "dimensions": true, "wall_length": 24,
  "cement_reinforced": 350, "cement_lean": 150, "cement_bag": 50, "decimal_sign": ".",
  "style": {
    "footing": {"fill": "gray!35"}, "lean": {"fill": "gray!15"}, "wall": {"fill": "orange!25"},
    "ring_beam": {"fill": "red!25"},
    "backfill": {"fill": "brown!20"},
    "ground": {"color": "brown!70!black"},
    "label_wall": {"label": "block wall"},
    "label_footing": {"bold": true},
    "dimensions": {"color": "blue!70!black"},
    "title": {"size": 12, "bold": true}
  }
}
```

- **Direction and place:** the ground is on the left of the wall; `floor` adds a slab on
  the other side.
- **Show or hide:** `labels` writes names, numbers or nothing; `"trench": false`,
  `"backfill": false` or `"dimensions": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("foundation_section", spec)`
  lists the names of a figure.
- **Names:** `ground`, `trench`, `hatching`, `backfill`, `lean`, `footing`, `wall`,
  `ring_beam`, `break_mark`, `leaders`, `labels`, `label_lean`, `label_footing`,
  `label_sloped_top`, `label_ring_beam`, `dimensions`, `dimension_1`, `dimension_2`,
  `extension_lines`, `ground_name`, `title`, `scale`...

