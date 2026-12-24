# mechanical_drawing

Machined parts described by their features (block, disc or stepped shaft; holes, counterbores, bores, pockets, slots, bosses, grooves, keyways), drawn in first-angle views with hidden edges, a section and dimensions, with the mass computed.

[All the tools](../README.md) · [Guide of `mechanical_drawing`](../../../src/rockcompass/tools/mechanical_drawing/guide.md)

[Bracket statement](#bracket-statement) · [Complete](#complete) · [Cover counterbored circle](#cover-counterbored-circle) · [Flange section](#flange-section) · [Guide plate iso comma](#guide-plate-iso-comma) · [Shaft with keyway](#shaft-with-keyway) · [Spindle grooves](#spindle-grooves) · [Support with boss](#support-with-boss)

## Bracket statement

![mechanical_drawing / bracket_statement](bracket_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Bracket",
  "base": {
    "type": "block",
    "length": 100,
    "width": 60,
    "height": 12
  },
  "features": [
    {
      "type": "hole",
      "x": 20,
      "y": 30,
      "diameter": 10,
      "depth": 8
    },
    {
      "type": "counterbore",
      "x": 80,
      "y": 30,
      "diameter": 20,
      "depth": 4
    },
    {
      "type": "boss",
      "x": 50,
      "y": 30,
      "length": 20,
      "width": 20,
      "height": 25
    }
  ],
  "views": [
    "front",
    "top",
    "left"
  ],
  "blank_views": [
    "left"
  ],
  "show": {
    "mass": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Bracket",
  "material": "steel",
  "density_kg_m3": 7850,
  "overall_dimensions_mm": [
    100.0,
    60.0,
    37.0
  ],
  "volume_cm3": 80.11,
  "mass_kg": 0.629,
  "views": [
    "front",
    "top",
    "left"
  ],
  "blank_views": [
    "left"
  ],
  "holes": [
    "diameter 10 at x = 20, y = 30, depth 8",
    "counterbore diameter 20 depth 4 at x = 80, y = 30"
  ]
}
```

</details>

## Complete

![mechanical_drawing / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Flange",
  "material": "cast_iron",
  "base": {
    "type": "disc",
    "diameter": 160,
    "thickness": 15,
    "chamfer": 0
  },
  "features": [
    {
      "type": "bore",
      "diameter": 80,
      "start_angle": 0
    },
    {
      "type": "hole_circle",
      "diameter": 12,
      "count": 8,
      "pitch_diameter": 120,
      "start_angle": 22.5
    }
  ],
  "views": [
    "front",
    "top"
  ],
  "section": true,
  "show": {
    "hidden_edges": true,
    "dimensions": true,
    "axes": true,
    "title_block": true,
    "mass": true
  },
  "decimal_sign": ".",
  "style": {
    "outlines": {
      "width": 1.6
    },
    "hatching": {
      "color": "blue!70!black",
      "width": 0.4
    },
    "center_lines": {
      "color": "red!80!black"
    },
    "dimensions": {
      "color": "gray!60!black"
    },
    "view_names": {
      "bold": true
    },
    "section_marks": {
      "color": "red!80!black"
    },
    "title_block": {
      "fill": "yellow!15"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Flange",
  "material": "cast_iron",
  "density_kg_m3": 7200,
  "overall_dimensions_mm": [
    160.0,
    160.0,
    15.0
  ],
  "volume_cm3": 212.62,
  "mass_kg": 1.531,
  "views": [
    "front",
    "top",
    "section A-A (front view)"
  ],
  "holes": [
    "central bore diameter 80",
    "8 holes diameter 12 on a pitch circle of 120"
  ]
}
```

</details>

## Cover counterbored circle

![mechanical_drawing / cover_counterbored_circle](cover_counterbored_circle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Cover",
  "material": "brass",
  "base": {
    "type": "disc",
    "diameter": 120,
    "thickness": 18
  },
  "features": [
    {
      "type": "bore",
      "diameter": 40
    },
    {
      "type": "hole_circle",
      "count": 6,
      "diameter": 9,
      "pitch_diameter": 90,
      "counterbore_diameter": 15,
      "counterbore_depth": 9
    }
  ],
  "views": [
    "front",
    "top",
    "bottom"
  ],
  "section": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Cover",
  "material": "brass",
  "density_kg_m3": 8500,
  "overall_dimensions_mm": [
    120.0,
    120.0,
    18.0
  ],
  "volume_cm3": 167.98,
  "mass_kg": 1.428,
  "views": [
    "front",
    "top",
    "bottom",
    "section A-A (front view)"
  ],
  "holes": [
    "central bore diameter 40",
    "6 holes diameter 9 on a pitch circle of 90, counterbored diameter 15 depth 9"
  ]
}
```

</details>

## Flange section

![mechanical_drawing / flange_section](flange_section.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Flange",
  "material": "cast_iron",
  "base": {
    "type": "disc",
    "diameter": 160,
    "thickness": 15
  },
  "features": [
    {
      "type": "bore",
      "diameter": 80
    },
    {
      "type": "hole_circle",
      "count": 8,
      "diameter": 12,
      "pitch_diameter": 120,
      "start_angle": 22.5
    }
  ],
  "views": [
    "front",
    "top"
  ],
  "section": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Flange",
  "material": "cast_iron",
  "density_kg_m3": 7200,
  "overall_dimensions_mm": [
    160.0,
    160.0,
    15.0
  ],
  "volume_cm3": 212.62,
  "mass_kg": 1.531,
  "views": [
    "front",
    "top",
    "section A-A (front view)"
  ],
  "holes": [
    "central bore diameter 80",
    "8 holes diameter 12 on a pitch circle of 120"
  ]
}
```

</details>

## Guide plate iso comma

![mechanical_drawing / guide_plate_iso_comma](guide_plate_iso_comma.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Guide plate",
  "material": "aluminium",
  "base": {
    "type": "block",
    "length": 140,
    "width": 90,
    "height": 20
  },
  "features": [
    {
      "type": "hole",
      "x": 20,
      "y": 20,
      "diameter": 9,
      "counterbore_diameter": 15,
      "counterbore_depth": 8
    },
    {
      "type": "hole",
      "x": 120,
      "y": 20,
      "diameter": 9,
      "counterbore_diameter": 15,
      "counterbore_depth": 8
    },
    {
      "type": "hole",
      "x": 20,
      "y": 70,
      "diameter": 9,
      "counterbore_diameter": 15,
      "counterbore_depth": 8
    },
    {
      "type": "hole",
      "x": 120,
      "y": 70,
      "diameter": 9,
      "counterbore_diameter": 15,
      "counterbore_depth": 8
    },
    {
      "type": "pocket",
      "x": 70,
      "y": 45,
      "length": 50,
      "width": 30,
      "depth": 8
    },
    {
      "type": "slot",
      "x": 70,
      "width": 16,
      "depth": 6
    }
  ],
  "views": [
    "front",
    "top",
    "left",
    "iso"
  ],
  "section": true,
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Guide plate",
  "material": "aluminium",
  "density_kg_m3": 2700,
  "overall_dimensions_mm": [
    140.0,
    90.0,
    20.0
  ],
  "volume_cm3": 225.53,
  "mass_kg": 0.609,
  "views": [
    "front",
    "top",
    "left",
    "iso",
    "section A-A (front view)"
  ],
  "holes": [
    "diameter 9 at x = 20, y = 20, through, counterbored diameter 15 depth 8",
    "diameter 9 at x = 120, y = 20, through, counterbored diameter 15 depth 8",
    "diameter 9 at x = 20, y = 70, through, counterbored diameter 15 depth 8",
    "diameter 9 at x = 120, y = 70, through, counterbored diameter 15 depth 8"
  ]
}
```

</details>

## Shaft with keyway

![mechanical_drawing / shaft_with_keyway](shaft_with_keyway.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Shaft",
  "material": "C35",
  "base": {
    "type": "shaft",
    "chamfer": 1,
    "segments": [
      {
        "length": 40,
        "diameter": 30
      },
      {
        "length": 70,
        "diameter": 40
      },
      {
        "length": 35,
        "diameter": 25
      }
    ]
  },
  "features": [
    {
      "type": "keyway",
      "x": 75,
      "length": 40,
      "width": 12,
      "depth": 5
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Shaft",
  "material": "C35",
  "density_kg_m3": 7850,
  "overall_dimensions_mm": [
    145.0,
    40.0,
    40.0
  ],
  "volume_cm3": 131.08,
  "mass_kg": 1.029,
  "views": [
    "front",
    "top",
    "left"
  ]
}
```

</details>

## Spindle grooves

![mechanical_drawing / spindle_grooves](spindle_grooves.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Spindle",
  "material": "C35",
  "base": {
    "type": "shaft",
    "chamfer": 1.5,
    "segments": [
      {
        "length": 30,
        "diameter": 20
      },
      {
        "length": 50,
        "diameter": 32
      },
      {
        "length": 25,
        "diameter": 26
      },
      {
        "length": 30,
        "diameter": 20
      }
    ]
  },
  "features": [
    {
      "type": "groove",
      "x": 79,
      "width": 2,
      "depth": 1.5
    },
    {
      "type": "groove",
      "x": 102,
      "width": 2,
      "depth": 1
    },
    {
      "type": "keyway",
      "x": 45,
      "length": 25,
      "width": 10,
      "depth": 4
    }
  ],
  "views": [
    "front",
    "right",
    "iso"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Spindle",
  "material": "C35",
  "density_kg_m3": 7850,
  "overall_dimensions_mm": [
    135.0,
    32.0,
    32.0
  ],
  "volume_cm3": 70.82,
  "mass_kg": 0.556,
  "views": [
    "front",
    "right",
    "iso"
  ]
}
```

</details>

## Support with boss

![mechanical_drawing / support_with_boss](support_with_boss.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Support",
  "base": {
    "type": "block",
    "length": 120,
    "width": 80,
    "height": 15
  },
  "features": [
    {
      "type": "hole",
      "x": 18,
      "y": 22,
      "diameter": 12
    },
    {
      "type": "hole",
      "x": 102,
      "y": 22,
      "diameter": 12
    },
    {
      "type": "boss",
      "x": 60,
      "y": 60,
      "length": 70,
      "width": 15,
      "height": 40
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Support",
  "material": "steel",
  "density_kg_m3": 7850,
  "overall_dimensions_mm": [
    120.0,
    80.0,
    55.0
  ],
  "volume_cm3": 182.61,
  "mass_kg": 1.433,
  "views": [
    "front",
    "top",
    "left"
  ],
  "holes": [
    "diameter 12 at x = 18, y = 22, through",
    "diameter 12 at x = 102, y = 22, through"
  ]
}
```

</details>
