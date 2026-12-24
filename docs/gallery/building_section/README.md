# building_section

Schematic sections of floors (rib and block, solid slab, timber), flat roofs and timber trusses, with numbered parts to name.

[All the tools](../README.md) · [Guide of `building_section`](../../../src/rockcompass/tools/building_section/guide.md)

[Accessible flat roof](#accessible-flat-roof) · [Complete](#complete) · [Flat roof statement](#flat-roof-statement) · [Rib and block numbers](#rib-and-block-numbers) · [Solid slab names](#solid-slab-names) · [Timber floor insulated](#timber-floor-insulated) · [Timber truss names](#timber-truss-names)

## Accessible flat roof

![building_section / accessible_flat_roof](accessible_flat_roof.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "kind": "flat_roof",
  "labels": "names",
  "protection": "paving",
  "roof_layers": [
    "screed_to_falls",
    "vapour_barrier",
    "insulation",
    "waterproofing",
    "protection"
  ],
  "slope_percent": 1.5,
  "roof_length": 10,
  "title": "Accessible flat roof"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "section": "flat_roof",
  "part_numbers": {
    "1": "roof slab",
    "2": "screed to falls",
    "3": "vapour barrier",
    "4": "thermal insulation",
    "5": "waterproofing membrane",
    "6": "protection (paving slabs)",
    "7": "waterproofing upstand",
    "8": "parapet",
    "9": "wall"
  },
  "layers_bottom_to_top": [
    "roof slab",
    "screed to falls",
    "vapour barrier",
    "thermal insulation",
    "waterproofing membrane",
    "protection (paving slabs)"
  ],
  "roof": "accessible",
  "slope_percent": 1.5,
  "screed_to_falls": {
    "fall_cm": 15.0,
    "thickness_low_cm": 4,
    "thickness_high_cm": 19.0,
    "mean_thickness_cm": 11.5,
    "length_along_fall_m": 10.0
  },
  "upstand": "at least 15 cm above the protection (usual rule)"
}
```

</details>

## Complete

![building_section / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "kind": "solid_slab_floor",
  "labels": "names",
  "dimensions": true,
  "title": "Solid slab floor on a load-bearing wall",
  "decimal_sign": ".",
  "slab_thickness": 15,
  "floor_finish": "tiles",
  "show_wall": true,
  "style": {
    "slab": {
      "fill": "gray!30"
    },
    "bars": {
      "color": "red!80!black",
      "fill": "red!80!black"
    },
    "screed": {
      "fill": "yellow!35"
    },
    "tiles": {
      "fill": "orange!60"
    },
    "wall": {
      "fill": "brown!30"
    },
    "label_bars": {
      "label": "steel mesh",
      "color": "red!80!black"
    },
    "leaders": {
      "color": "gray",
      "width": 0.4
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
  "section": "solid_slab_floor",
  "part_numbers": {
    "1": "floor tiles",
    "2": "mortar bed",
    "3": "reinforced concrete slab",
    "4": "bottom reinforcement",
    "5": "load-bearing wall"
  },
  "slab_thickness_cm": 15.0,
  "concrete_m3_per_m2": 0.15
}
```

</details>

## Flat roof statement

![building_section / flat_roof_statement](flat_roof_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "kind": "flat_roof",
  "slope_percent": 2,
  "roof_length": 7.5,
  "min_thickness": 4
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "section": "flat_roof",
  "part_numbers": {
    "1": "roof slab",
    "2": "screed to falls",
    "3": "thermal insulation",
    "4": "waterproofing membrane",
    "5": "protection (gravel)",
    "6": "waterproofing upstand",
    "7": "parapet",
    "8": "wall"
  },
  "layers_bottom_to_top": [
    "roof slab",
    "screed to falls",
    "thermal insulation",
    "waterproofing membrane",
    "protection (gravel)"
  ],
  "roof": "non-accessible",
  "slope_percent": 2.0,
  "screed_to_falls": {
    "fall_cm": 15.0,
    "thickness_low_cm": 4.0,
    "thickness_high_cm": 19.0,
    "mean_thickness_cm": 11.5,
    "length_along_fall_m": 7.5
  },
  "upstand": "at least 15 cm above the protection (usual rule)"
}
```

</details>

## Rib and block numbers

![building_section / rib_and_block_numbers](rib_and_block_numbers.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "kind": "rib_and_block_floor",
  "block_height": 16,
  "topping": 4,
  "joist_spacing": 60
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "section": "rib_and_block_floor",
  "part_numbers": {
    "1": "concrete topping",
    "2": "welded mesh",
    "3": "hollow block",
    "4": "precast joist",
    "5": "ring beam",
    "6": "load-bearing wall"
  },
  "designation": "16+4",
  "total_depth_cm": 20.0,
  "joist_spacing_cm": 60.0,
  "joists_per_metre": 1.67,
  "topping_concrete_m3_per_m2": 0.04
}
```

</details>

## Solid slab names

![building_section / solid_slab_names](solid_slab_names.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "kind": "solid_slab_floor",
  "labels": "names",
  "slab_thickness": 15,
  "floor_finish": "tiles",
  "title": "Solid slab floor on a load-bearing wall"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "section": "solid_slab_floor",
  "part_numbers": {
    "1": "floor tiles",
    "2": "mortar bed",
    "3": "reinforced concrete slab",
    "4": "bottom reinforcement",
    "5": "load-bearing wall"
  },
  "slab_thickness_cm": 15.0,
  "concrete_m3_per_m2": 0.15
}
```

</details>

## Timber floor insulated

![building_section / timber_floor_insulated](timber_floor_insulated.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "kind": "timber_floor",
  "labels": "names",
  "batten_insulation": true,
  "batten_spacing": 45,
  "board_thickness": 2.2
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "section": "timber_floor",
  "part_numbers": {
    "1": "floorboards",
    "2": "batten",
    "3": "insulation",
    "4": "base (slab or screed)"
  },
  "total_depth_cm": 7.2,
  "batten_spacing_cm": 45.0,
  "battens_per_metre": 2.22
}
```

</details>

## Timber truss names

![building_section / timber_truss_names](timber_truss_names.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "kind": "timber_truss",
  "labels": "names",
  "span": 9,
  "rise": 3.2,
  "purlins_per_side": 3,
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "section": "timber_truss",
  "part_numbers": {
    "1": "tie beam",
    "2": "principal rafter",
    "3": "king post",
    "4": "strut",
    "5": "purlin",
    "6": "ridge purlin",
    "7": "supporting wall"
  },
  "span_m": 9.0,
  "rise_m": 3.2,
  "rafter_length_m": 5.522,
  "pitch_deg": 35.4,
  "slope_percent": 71.1,
  "purlins": 7
}
```

</details>
