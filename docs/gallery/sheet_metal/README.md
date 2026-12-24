# sheet_metal

Sheet metal parts and their developments: cylinders, oblique cuts, frustums, branch pipes, segmented elbows and bent parts, with radii, sector angle and generatrix lengths computed.

[All the tools](../README.md) · [Guide of `sheet_metal`](../../../src/rockcompass/tools/sheet_metal/guide.md)

[Bent part comma](#bent-part-comma) · [Branch pipe](#branch-pipe) · [Complete](#complete) · [Cylinder inside diameter](#cylinder-inside-diameter) · [Elbow three elements](#elbow-three-elements) · [Frustum outside diameters](#frustum-outside-diameters) · [Frustum statement](#frustum-statement) · [Oblique cylinder table](#oblique-cylinder-table)

## Bent part comma

![sheet_metal / bent_part_comma](bent_part_comma.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Channel bent in a press brake",
  "part": "bent_part",
  "straight_lengths": [
    40,
    60,
    30
  ],
  "bend_angles": [
    90,
    -90
  ],
  "thickness": 3,
  "inner_radius": 4,
  "width": 50,
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "bent_part",
  "unit": "mm",
  "thickness_mm": 3.0,
  "developed_length_mm": 147.3,
  "neutral_radius_mm": 5.5,
  "bend_allowances_mm": [
    8.6,
    8.6
  ],
  "flat_lengths_mm": [
    40.0,
    60.0,
    30.0
  ],
  "blank_mm": [
    147.3,
    50.0
  ]
}
```

</details>

## Branch pipe

![sheet_metal / branch_pipe](branch_pipe.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "part": "branch",
  "diameter": 100,
  "main_diameter": 200,
  "height": 220,
  "thickness": 2,
  "show": {
    "table": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "branch",
  "unit": "mm",
  "thickness_mm": 2.0,
  "mean_diameter_mm": 100.0,
  "developed_length_mm": 314.2,
  "generatrix_lengths_mm": {
    "0": 133.4,
    "1": 129.9,
    "2": 123.2,
    "3": 120.0,
    "4": 123.2,
    "5": 129.9,
    "6": 133.4
  },
  "main_mean_diameter_mm": 200.0
}
```

</details>

## Complete

![sheet_metal / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "part": "frustum",
  "figure": "part_and_development",
  "thickness": 3,
  "diameter_type": "outside",
  "generatrices": 16,
  "height": 300,
  "large_diameter": 500,
  "small_diameter": 150,
  "show": {
    "dimensions": true,
    "generatrices": true,
    "values": true,
    "table": false
  },
  "decimal_sign": ".",
  "style": {
    "development": {
      "fill": "cyan!15",
      "color": "blue!80!black",
      "width": 1.6
    },
    "elevation": {
      "fill": "gray!12"
    },
    "generatrices": {
      "color": "orange!80!black",
      "width": 0.5
    },
    "generatrix_numbers": {
      "size": 7,
      "color": "orange!60!black"
    },
    "center_lines": {
      "color": "red!70!black"
    },
    "dimensions": {
      "color": "gray!60!black"
    },
    "construction_lines": {
      "color": "gray",
      "line": "dashed"
    },
    "view_names": {
      "bold": true
    },
    "theta": {
      "color": "red!80!black"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "frustum",
  "unit": "mm",
  "thickness_mm": 3.0,
  "mean_diameters_mm": [
    497.0,
    147.0
  ],
  "slant_height_g_mm": 347.3,
  "development_outer_radius_R_mm": 493.2,
  "development_inner_radius_r_mm": 145.9,
  "sector_angle_theta_deg": 181.39
}
```

</details>

## Cylinder inside diameter

![sheet_metal / cylinder_inside_diameter](cylinder_inside_diameter.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "part": "cylinder",
  "diameter": 300,
  "height": 400,
  "thickness": 4,
  "diameter_type": "inside",
  "figure": "development"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "cylinder",
  "unit": "mm",
  "thickness_mm": 4.0,
  "mean_diameter_mm": 304.0,
  "developed_length_mm": 955.0,
  "generatrix_lengths_mm": {
    "0": 400.0,
    "1": 400.0,
    "2": 400.0,
    "3": 400.0,
    "4": 400.0,
    "5": 400.0,
    "6": 400.0
  },
  "blank_mm": [
    955.0,
    400.0
  ]
}
```

</details>

## Elbow three elements

![sheet_metal / elbow_three_elements](elbow_three_elements.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "part": "elbow",
  "diameter": 150,
  "bend_radius": 250,
  "bend_angle": 90,
  "elements": 3
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "elbow",
  "unit": "mm",
  "thickness_mm": 2.0,
  "mean_diameter_mm": 150.0,
  "developed_length_mm": 471.2,
  "generatrix_lengths_mm": {
    "0": 72.5,
    "1": 76.6,
    "2": 88.0,
    "3": 103.6,
    "4": 119.1,
    "5": 130.5,
    "6": 134.6
  },
  "cut_angle_beta_deg": 22.5,
  "elements": 3,
  "half_elements": 2,
  "full_elements": 1,
  "note": "generatrix lengths of a half-element; a full element is twice these lengths"
}
```

</details>

## Frustum outside diameters

![sheet_metal / frustum_outside_diameters](frustum_outside_diameters.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "part": "frustum",
  "large_diameter": 500,
  "small_diameter": 150,
  "height": 300,
  "thickness": 3,
  "diameter_type": "outside",
  "generatrices": 16
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "frustum",
  "unit": "mm",
  "thickness_mm": 3.0,
  "mean_diameters_mm": [
    497.0,
    147.0
  ],
  "slant_height_g_mm": 347.3,
  "development_outer_radius_R_mm": 493.2,
  "development_inner_radius_r_mm": 145.9,
  "sector_angle_theta_deg": 181.39
}
```

</details>

## Frustum statement

![sheet_metal / frustum_statement](frustum_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Hopper: develop the frustum",
  "part": "frustum",
  "large_diameter": 400,
  "small_diameter": 200,
  "height": 250,
  "show": {
    "values": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "frustum",
  "unit": "mm",
  "thickness_mm": 2.0,
  "mean_diameters_mm": [
    400.0,
    200.0
  ],
  "slant_height_g_mm": 269.3,
  "development_outer_radius_R_mm": 538.5,
  "development_inner_radius_r_mm": 269.3,
  "sector_angle_theta_deg": 133.7
}
```

</details>

## Oblique cylinder table

![sheet_metal / oblique_cylinder_table](oblique_cylinder_table.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "part": "oblique_cylinder",
  "diameter": 160,
  "min_height": 60,
  "cut_angle": 30,
  "show": {
    "table": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "oblique_cylinder",
  "unit": "mm",
  "thickness_mm": 2.0,
  "mean_diameter_mm": 160.0,
  "developed_length_mm": 502.7,
  "generatrix_lengths_mm": {
    "0": 60.0,
    "1": 66.2,
    "2": 83.1,
    "3": 106.2,
    "4": 129.3,
    "5": 146.2,
    "6": 152.4
  }
}
```

</details>
