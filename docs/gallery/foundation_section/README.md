# foundation_section

Cross-section of a wall on a strip footing (blinding, footing, wall, ring beam, trench, backfill, slab), with the quantities of a bill of quantities.

[All the tools](../README.md) · [Guide of `foundation_section`](../../../src/rockcompass/tools/foundation_section/guide.md)

[Block wall quantities](#block-wall-quantities) · [Complete](#complete) · [Concrete wall slab comma](#concrete-wall-slab-comma) · [Numbered statement](#numbered-statement) · [Rubble wall flat footing](#rubble-wall-flat-footing)

## Block wall quantities

![foundation_section / block_wall_quantities](block_wall_quantities.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Section through a facade wall",
  "footing_width": 60,
  "footing_height": 20,
  "sloped_top_height": 15,
  "wall_thickness": 20,
  "wall_height": 320,
  "ring_beam_height": 20,
  "ground_above_footing": 10,
  "wall_length": 24
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "sizes": "cm",
    "lengths": "m",
    "areas": "m2",
    "volumes": "m3",
    "cement": "kg"
  },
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
  "cement_bags": 40,
  "note": "Volumes for the whole wall length. Reinforced concrete = footing + sloped top + ring beam, at 350 kg of cement per m3; blinding at 150 kg/m3. Backfill = trench under the natural ground minus what the concrete and the wall fill. No bulking or wastage factor is applied."
}
```

</details>

## Complete

![foundation_section / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Section through a facade wall",
  "lean_thickness": 5,
  "lean_overhang": 5,
  "footing_width": 60,
  "footing_height": 20,
  "wall_thickness": 20,
  "wall_height": 320,
  "wall_material": "blocks",
  "ring_beam_height": 20,
  "ground_above_footing": 10,
  "trench_overwidth": 0,
  "labels": "names",
  "dimensions": true,
  "wall_length": 24,
  "cement_reinforced": 350,
  "cement_lean": 150,
  "cement_bag": 50,
  "decimal_sign": ".",
  "style": {
    "footing": {
      "fill": "gray!35"
    },
    "lean": {
      "fill": "gray!15"
    },
    "wall": {
      "fill": "orange!25"
    },
    "ring_beam": {
      "fill": "red!25"
    },
    "backfill": {
      "fill": "brown!20"
    },
    "ground": {
      "color": "brown!70!black"
    },
    "label_wall": {
      "label": "block wall"
    },
    "label_footing": {
      "bold": true
    },
    "dimensions": {
      "color": "blue!70!black"
    },
    "title": {
      "size": 12,
      "bold": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "sizes": "cm",
    "lengths": "m",
    "areas": "m2",
    "volumes": "m3",
    "cement": "kg"
  },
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
  "cement_bags": 40,
  "note": "Volumes for the whole wall length. Reinforced concrete = footing + sloped top + ring beam, at 350 kg of cement per m3; blinding at 150 kg/m3. Backfill = trench under the natural ground minus what the concrete and the wall fill. No bulking or wastage factor is applied."
}
```

</details>

## Concrete wall slab comma

![foundation_section / concrete_wall_slab_comma](concrete_wall_slab_comma.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Basement wall with ground-floor slab",
  "footing_width": 100,
  "footing_height": 30,
  "sloped_top_height": 12.5,
  "wall_thickness": 20,
  "wall_material": "concrete",
  "wall_height": 280,
  "ring_beam_height": 25,
  "ground_above_footing": 60,
  "trench_overwidth": 20,
  "slab": {
    "side": "right",
    "hardcore": 20,
    "thickness": 12,
    "width": 110
  },
  "wall_length": 9.6,
  "cement_bag": 25,
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "sizes": "cm",
    "lengths": "m",
    "areas": "m2",
    "volumes": "m3",
    "cement": "kg"
  },
  "wall_length_m": 9.6,
  "trench_width_m": 1.5,
  "trench_depth_m": 1.075,
  "volumes_m3": {
    "excavation": 15.48,
    "lean_concrete": 0.528,
    "footing": 2.88,
    "sloped_top": 0.72,
    "ring_beam": 0.48,
    "concrete_wall": 5.376,
    "reinforced_concrete_total": 9.456,
    "backfill": 10.2,
    "surplus_spoil": 5.28
  },
  "slab_m3_per_m": 0.132,
  "hardcore_m3_per_m": 0.22,
  "cement_kg": 3388.8,
  "cement_bags": 136,
  "note": "Volumes for the whole wall length. Reinforced concrete = footing + sloped top + ring beam + concrete wall, at 350 kg of cement per m3; blinding at 150 kg/m3. Backfill = trench under the natural ground minus what the concrete and the wall fill. No bulking or wastage factor is applied."
}
```

</details>

## Numbered statement

![foundation_section / numbered_statement](numbered_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Section A-A",
  "footing_width": 80,
  "footing_height": 25,
  "sloped_top_height": 10,
  "wall_thickness": 15,
  "wall_material": "bricks",
  "units_per_m2": 60,
  "wall_height": 45,
  "ground_above_footing": 20,
  "trench_overwidth": 15,
  "slab": {
    "side": "left",
    "hardcore": 15,
    "thickness": 10,
    "width": 90
  },
  "labels": "numbers",
  "wall_length": 18.5
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "sizes": "cm",
    "lengths": "m",
    "areas": "m2",
    "volumes": "m3",
    "cement": "kg"
  },
  "wall_length_m": 18.5,
  "trench_width_m": 1.2,
  "trench_depth_m": 0.6,
  "volumes_m3": {
    "excavation": 13.32,
    "lean_concrete": 0.8325,
    "footing": 3.7,
    "sloped_top": 0.8788,
    "ring_beam": 0.555,
    "reinforced_concrete_total": 5.1338,
    "backfill": 7.3538,
    "surplus_spoil": 5.9663
  },
  "masonry_area_m2": 8.325,
  "units_per_m2": 60.0,
  "masonry_units": 500,
  "slab_m3_per_m": 0.09,
  "hardcore_m3_per_m": 0.135,
  "cement_kg": 1921.69,
  "cement_bags": 39,
  "part_numbers": {
    "1": "lean concrete",
    "2": "footing",
    "3": "sloped top",
    "4": "brick wall",
    "5": "ring beam",
    "6": "backfill",
    "7": "hardcore",
    "8": "slab on grade"
  },
  "note": "Volumes for the whole wall length. Reinforced concrete = footing + sloped top + ring beam, at 350 kg of cement per m3; blinding at 150 kg/m3. Backfill = trench under the natural ground minus what the concrete and the wall fill. No bulking or wastage factor is applied."
}
```

</details>

## Rubble wall flat footing

![foundation_section / rubble_wall_flat_footing](rubble_wall_flat_footing.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Rubble stone wall on a flat footing",
  "lean_thickness": 10,
  "lean_overhang": 10,
  "footing_width": 90,
  "footing_height": 30,
  "sloped_top_height": 0,
  "wall_thickness": 40,
  "wall_material": "rubble",
  "wall_height": 150,
  "ring_beam_height": 0,
  "ground_above_footing": 40,
  "wall_length": 12
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "sizes": "cm",
    "lengths": "m",
    "areas": "m2",
    "volumes": "m3",
    "cement": "kg"
  },
  "wall_length_m": 12.0,
  "trench_width_m": 1.1,
  "trench_depth_m": 0.8,
  "volumes_m3": {
    "excavation": 10.56,
    "lean_concrete": 1.32,
    "footing": 3.24,
    "sloped_top": 0.0,
    "ring_beam": 0.0,
    "reinforced_concrete_total": 3.24,
    "backfill": 4.08,
    "surplus_spoil": 6.48
  },
  "masonry_area_m2": 18.0,
  "cement_kg": 1332.0,
  "cement_bags": 27,
  "note": "Volumes for the whole wall length. Reinforced concrete = footing + sloped top + ring beam, at 350 kg of cement per m3; blinding at 150 kg/m3. Backfill = trench under the natural ground minus what the concrete and the wall fill. No bulking or wastage factor is applied."
}
```

</details>
