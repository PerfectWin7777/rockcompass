# reinforced_concrete

Reinforcement drawings of beams, columns and pad footings, with bars placed and checked.

[All the tools](../README.md) · [Guide of `reinforced_concrete`](../../../src/rockcompass/tools/reinforced_concrete/guide.md)

[Beam section elevation](#beam-section-elevation) · [Beam two layers ha](#beam-two-layers-ha) · [Circular column](#circular-column) · [Column eight bars uk](#column-eight-bars-uk) · [Column section elevation](#column-section-elevation) · [Complete](#complete) · [Footing plan statement](#footing-plan-statement) · [Footing section plan](#footing-section-plan)

## Beam section elevation

![reinforced_concrete / beam_section_elevation](beam_section_elevation.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "element": "beam",
  "view": "section_and_elevation",
  "width": 20,
  "height": 40,
  "length": 400,
  "bottom": [
    {
      "count": 3,
      "diameter": 14
    }
  ],
  "top": {
    "count": 2,
    "diameter": 10
  },
  "stirrups": {
    "diameter": 6,
    "first": 7,
    "spacings": [
      {
        "count": 3,
        "spacing": 12
      },
      {
        "spacing": 20
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "beam",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 3.0,
  "bottom_bars": [
    {
      "layer": 1,
      "bars": "3 Ø14",
      "area_cm2": 4.62
    }
  ],
  "As_bottom_cm2": 4.62,
  "top_bars": {
    "bars": "2 Ø10",
    "area_cm2": 1.57
  },
  "effective_depth_d_cm": 35.7,
  "steel_ratio_As_over_bd_percent": 0.65,
  "clear_spacing_cm": {
    "layer 1": 4.3,
    "top": 10.8
  },
  "stirrups": "Ø6",
  "clear_span_cm": 400.0,
  "number_of_stirrups": 22
}
```

</details>

## Beam two layers ha

![reinforced_concrete / beam_two_layers_ha](beam_two_layers_ha.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Beam 30 x 60, solution",
  "element": "beam",
  "view": "section_and_elevation",
  "width": 30,
  "height": 60,
  "length": 500,
  "support_width": 30,
  "bottom": [
    {
      "count": 4,
      "diameter": 20
    },
    {
      "count": 2,
      "diameter": 16
    }
  ],
  "top": {
    "count": 2,
    "diameter": 12
  },
  "stirrups": {
    "diameter": 8,
    "first": 5,
    "spacings": [
      {
        "count": 5,
        "spacing": 10
      },
      {
        "count": 4,
        "spacing": 15
      },
      {
        "spacing": 25
      }
    ]
  },
  "show": {
    "steel_area": true
  },
  "bar_notation": "HA",
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "beam",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 3.0,
  "bottom_bars": [
    {
      "layer": 1,
      "bars": "4 HA 20",
      "area_cm2": 12.57
    },
    {
      "layer": 2,
      "bars": "2 HA 16",
      "area_cm2": 4.02
    }
  ],
  "As_bottom_cm2": 16.59,
  "top_bars": {
    "bars": "2 HA 12",
    "area_cm2": 2.26
  },
  "effective_depth_d_cm": 54.28,
  "steel_ratio_As_over_bd_percent": 1.02,
  "clear_spacing_cm": {
    "layer 1": 4.8,
    "layer 2": 19.2,
    "top": 20.0
  },
  "stirrups": "HA 8",
  "clear_span_cm": 500.0,
  "number_of_stirrups": 30
}
```

</details>

## Circular column

![reinforced_concrete / circular_column](circular_column.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "element": "column",
  "view": "section",
  "width": 40,
  "height": 40,
  "circular": true,
  "longitudinal": {
    "count": 8,
    "diameter": 16
  },
  "stirrups": {
    "diameter": 8
  },
  "show": {
    "steel_area": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "column",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 3.0,
  "longitudinal_bars": {
    "bars": "8 Ø16",
    "area_cm2": 16.08
  },
  "concrete_area_cm2": 1256.64,
  "steel_ratio_percent": 1.28,
  "clear_spacing_cm": {
    "between bars": 10.2
  },
  "ties": "Ø8"
}
```

</details>

## Column eight bars uk

![reinforced_concrete / column_eight_bars_uk](column_eight_bars_uk.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "element": "column",
  "view": "section_and_elevation",
  "width": 30,
  "height": 40,
  "length": 280,
  "longitudinal": {
    "count": 8,
    "diameter": 16
  },
  "stirrups": {
    "diameter": 8,
    "first": 5,
    "spacings": [
      {
        "count": 4,
        "spacing": 10
      },
      {
        "spacing": 20
      }
    ]
  },
  "bar_notation": "H"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "column",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 3.0,
  "longitudinal_bars": {
    "bars": "8H16",
    "area_cm2": 16.08
  },
  "concrete_area_cm2": 1200.0,
  "steel_ratio_percent": 1.34,
  "clear_spacing_cm": {
    "between bars": 8.8
  },
  "ties": "H8",
  "number_of_ties": 16
}
```

</details>

## Column section elevation

![reinforced_concrete / column_section_elevation](column_section_elevation.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "element": "column",
  "view": "section_and_elevation",
  "width": 25,
  "height": 25,
  "length": 300,
  "longitudinal": {
    "count": 4,
    "diameter": 12
  },
  "stirrups": {
    "diameter": 6,
    "spacings": [
      {
        "spacing": 15
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "column",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 3.0,
  "longitudinal_bars": {
    "bars": "4 Ø12",
    "area_cm2": 4.52
  },
  "concrete_area_cm2": 625.0,
  "steel_ratio_percent": 0.72,
  "clear_spacing_cm": {
    "between bars": 15.4
  },
  "ties": "Ø6",
  "number_of_ties": 20
}
```

</details>

## Complete

![reinforced_concrete / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "element": "beam",
  "view": "section_and_elevation",
  "section_name": "A",
  "width": 20,
  "height": 40,
  "length": 400,
  "support_width": 20,
  "blinding": true,
  "bottom": [
    {
      "count": 3,
      "diameter": 14
    }
  ],
  "top": {
    "count": 2,
    "diameter": 10
  },
  "stirrups": {
    "diameter": 6,
    "first": 7,
    "spacings": [
      {
        "count": 3,
        "spacing": 12
      },
      {
        "spacing": 20
      }
    ]
  },
  "show": {
    "dimensions": true,
    "bar_labels": true,
    "stirrup_spacing": true,
    "steel_area": false
  },
  "bar_notation": "phi",
  "decimal_sign": ".",
  "style": {
    "concrete": {
      "fill": "gray!15"
    },
    "stirrups": {
      "color": "blue!80!black",
      "width": 1.4
    },
    "bottom_1_bars": {
      "color": "red!80!black",
      "fill": "red!80!black"
    },
    "top_bars": {
      "color": "orange!90!black",
      "fill": "orange!90!black"
    },
    "bar_labels": {
      "bold": true
    },
    "dimensions": {
      "color": "gray!60!black"
    },
    "supports": {
      "fill": "brown!25"
    },
    "view_names": {
      "size": 11
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "beam",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 3.0,
  "bottom_bars": [
    {
      "layer": 1,
      "bars": "3 Ø14",
      "area_cm2": 4.62
    }
  ],
  "As_bottom_cm2": 4.62,
  "top_bars": {
    "bars": "2 Ø10",
    "area_cm2": 1.57
  },
  "effective_depth_d_cm": 35.7,
  "steel_ratio_As_over_bd_percent": 0.65,
  "clear_spacing_cm": {
    "layer 1": 4.3,
    "top": 10.8
  },
  "stirrups": "Ø6",
  "clear_span_cm": 400.0,
  "number_of_stirrups": 22
}
```

</details>

## Footing plan statement

![reinforced_concrete / footing_plan_statement](footing_plan_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Pad footing under a 30 x 30 column",
  "element": "footing",
  "view": "plan",
  "length": 160,
  "width": 140,
  "height": 35,
  "column_width": 30,
  "column_depth": 30,
  "mesh_a": {
    "diameter": 14,
    "spacing": 15
  },
  "mesh_b": {
    "diameter": 12,
    "spacing": 15
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "footing",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 5.0,
  "bars_parallel_to_A": {
    "bars": "10 Ø14",
    "count": 10,
    "area_cm2": 15.39,
    "spacing_cm": 14.29
  },
  "bars_parallel_to_B": {
    "bars": "11 Ø12",
    "count": 11,
    "area_cm2": 12.44,
    "spacing_cm": 14.88
  },
  "dimensions_cm": {
    "A": 160.0,
    "B": 140.0,
    "thickness": 35.0,
    "column": [
      30.0,
      30.0
    ]
  }
}
```

</details>

## Footing section plan

![reinforced_concrete / footing_section_plan](footing_section_plan.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "element": "footing",
  "view": "section_and_plan",
  "length": 120,
  "width": 100,
  "height": 30,
  "column_width": 25,
  "column_depth": 25,
  "mesh_a": {
    "diameter": 12,
    "spacing": 15
  },
  "mesh_b": {
    "count": 8,
    "diameter": 12
  },
  "starters": {
    "count": 4,
    "diameter": 12
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "footing",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 5.0,
  "bars_parallel_to_A": {
    "bars": "7 Ø12",
    "count": 7,
    "area_cm2": 7.92,
    "spacing_cm": 14.8
  },
  "bars_parallel_to_B": {
    "bars": "8 Ø12",
    "count": 8,
    "area_cm2": 9.05,
    "spacing_cm": 15.54
  },
  "dimensions_cm": {
    "A": 120.0,
    "B": 100.0,
    "thickness": 30.0,
    "column": [
      25.0,
      25.0
    ]
  },
  "starter_bars": "4 Ø12"
}
```

</details>
