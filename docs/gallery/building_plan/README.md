# building_plan

Floor plan or foundation plan of a building from its rooms and openings: walls, doors with their swing, windows, chained dimensions, floor areas and quantities.

[All the tools](../README.md) · [Guide of `building_plan`](../../../src/rockcompass/tools/building_plan/guide.md)

[Complete](#complete) · [Foundation plan](#foundation-plan) · [L shaped statement comma](#l-shaped-statement-comma) · [Two bedroom house](#two-bedroom-house)

## Complete

![building_plan / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "figure": "plan",
  "title": "Two-bedroom house",
  "rooms": [
    {
      "name": "Living room",
      "x0": 0,
      "y0": 0,
      "x1": 5,
      "y1": 4
    },
    {
      "name": "Kitchen",
      "x0": 5,
      "y0": 0,
      "x1": 8,
      "y1": 2.5
    },
    {
      "name": "Shower",
      "x0": 5,
      "y0": 2.5,
      "x1": 8,
      "y1": 4
    },
    {
      "name": "Bedroom 1",
      "x0": 0,
      "y0": 4,
      "x1": 4,
      "y1": 7.5
    },
    {
      "name": "Bedroom 2",
      "x0": 4,
      "y0": 4,
      "x1": 8,
      "y1": 7.5
    }
  ],
  "openings": [
    {
      "room": "Living room",
      "side": "south",
      "position": 1.8,
      "width": 0.9,
      "type": "door",
      "hinge": "left",
      "opens_inside": true,
      "sill": 1
    },
    {
      "room": "Living room",
      "side": "west",
      "position": 1.2,
      "width": 1.2,
      "type": "window",
      "hinge": "left",
      "opens_inside": true,
      "sill": 1
    },
    {
      "room": "Living room",
      "side": "east",
      "position": 1,
      "width": 0.8,
      "type": "door",
      "opens_inside": false
    },
    {
      "room": "Kitchen",
      "side": "south",
      "position": 1,
      "width": 1,
      "type": "window"
    },
    {
      "room": "Shower",
      "side": "east",
      "position": 0.4,
      "width": 0.6,
      "type": "window"
    },
    {
      "room": "Shower",
      "side": "south",
      "position": 0.3,
      "width": 0.7,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom 1",
      "side": "south",
      "position": 2.6,
      "width": 0.8,
      "type": "door"
    },
    {
      "room": "Bedroom 1",
      "side": "north",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Bedroom 2",
      "side": "south",
      "position": 0.3,
      "width": 0.8,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom 2",
      "side": "north",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    }
  ],
  "exterior_wall": 0.2,
  "interior_wall": 0.15,
  "wall_height": 3,
  "footing_width": 0.6,
  "footing_depth": 0.3,
  "show": {
    "dimensions": true,
    "room_names": true,
    "areas": true,
    "opening_widths": false,
    "north": true
  },
  "decimal_sign": ".",
  "style": {
    "exterior_walls": {
      "fill": "gray!70"
    },
    "interior_walls": {
      "fill": "gray!35"
    },
    "living_room": {
      "fill": "yellow!18"
    },
    "kitchen": {
      "fill": "orange!18"
    },
    "shower": {
      "fill": "cyan!18"
    },
    "bedroom_1": {
      "fill": "green!12"
    },
    "bedroom_2": {
      "fill": "green!12",
      "label": "Children"
    },
    "doors": {
      "color": "brown"
    },
    "windows": {
      "color": "blue"
    },
    "room_names": {
      "bold": true
    },
    "areas": {
      "color": "gray!60!black"
    },
    "dimensions": {
      "color": "gray!70!black"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "m",
  "rooms": {
    "Living room": {
      "inner_dimensions_m": [
        4.83,
        3.82
      ],
      "area_m2": 18.46
    },
    "Kitchen": {
      "inner_dimensions_m": [
        2.83,
        2.32
      ],
      "area_m2": 6.57
    },
    "Shower": {
      "inner_dimensions_m": [
        2.83,
        1.35
      ],
      "area_m2": 3.81
    },
    "Bedroom 1": {
      "inner_dimensions_m": [
        3.82,
        3.33
      ],
      "area_m2": 12.72
    },
    "Bedroom 2": {
      "inner_dimensions_m": [
        3.83,
        3.33
      ],
      "area_m2": 12.72
    }
  },
  "total_floor_area_m2": 54.28,
  "gross_floor_area_m2": 63.14,
  "overall_dimensions_m": [
    8.2,
    7.7
  ],
  "exterior_walls_length_m": 31.0,
  "partitions_length_m": 18.5,
  "openings": {
    "door": 5,
    "window": 5
  },
  "walls": {
    "height_m": 3.0,
    "gross_area_m2": 148.5,
    "openings_area_m2": 14.64,
    "net_area_m2": 133.86
  }
}
```

</details>

## Foundation plan

![building_plan / foundation_plan](foundation_plan.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "figure": "foundations",
  "title": "Two-bedroom house: foundation plan",
  "rooms": [
    {
      "name": "Living room",
      "x0": 0,
      "y0": 0,
      "x1": 5,
      "y1": 4
    },
    {
      "name": "Kitchen",
      "x0": 5,
      "y0": 0,
      "x1": 8,
      "y1": 2.5
    },
    {
      "name": "Shower",
      "x0": 5,
      "y0": 2.5,
      "x1": 8,
      "y1": 4
    },
    {
      "name": "Bedroom 1",
      "x0": 0,
      "y0": 4,
      "x1": 4,
      "y1": 7.5
    },
    {
      "name": "Bedroom 2",
      "x0": 4,
      "y0": 4,
      "x1": 8,
      "y1": 7.5
    }
  ],
  "footing_width": 0.6,
  "footing_depth": 0.3,
  "show": {
    "areas": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "m",
  "rooms": {
    "Living room": {
      "inner_dimensions_m": [
        4.83,
        3.82
      ],
      "area_m2": 18.46
    },
    "Kitchen": {
      "inner_dimensions_m": [
        2.83,
        2.32
      ],
      "area_m2": 6.57
    },
    "Shower": {
      "inner_dimensions_m": [
        2.83,
        1.35
      ],
      "area_m2": 3.81
    },
    "Bedroom 1": {
      "inner_dimensions_m": [
        3.82,
        3.33
      ],
      "area_m2": 12.72
    },
    "Bedroom 2": {
      "inner_dimensions_m": [
        3.83,
        3.33
      ],
      "area_m2": 12.72
    }
  },
  "total_floor_area_m2": 54.28,
  "gross_floor_area_m2": 63.14,
  "overall_dimensions_m": [
    8.2,
    7.7
  ],
  "exterior_walls_length_m": 31.0,
  "partitions_length_m": 18.5,
  "openings": {},
  "walls": {
    "height_m": 3.0,
    "gross_area_m2": 148.5,
    "openings_area_m2": 0.0,
    "net_area_m2": 148.5
  },
  "foundations": {
    "footings_length_m": 49.5,
    "width_m": 0.6,
    "depth_m": 0.3,
    "concrete_m3": 8.91,
    "note": "volumes on the length measured at the wall axes"
  }
}
```

</details>

## L shaped statement comma

![building_plan / l_shaped_statement_comma](l_shaped_statement_comma.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Compute the floor areas of this flat",
  "rooms": [
    {
      "name": "Lounge",
      "x0": 0,
      "y0": 0,
      "x1": 6,
      "y1": 4.5
    },
    {
      "name": "Bedroom",
      "x0": 0,
      "y0": 4.5,
      "x1": 3.5,
      "y1": 8
    },
    {
      "name": "Bathroom",
      "x0": 3.5,
      "y0": 4.5,
      "x1": 6,
      "y1": 6.5
    },
    {
      "name": "Kitchen",
      "x0": 6,
      "y0": 0,
      "x1": 9,
      "y1": 3
    }
  ],
  "openings": [
    {
      "room": "Lounge",
      "side": "south",
      "position": 2.0,
      "width": 2.4,
      "type": "french_window"
    },
    {
      "room": "Lounge",
      "side": "west",
      "position": 1.5,
      "width": 1.0,
      "type": "window"
    },
    {
      "room": "Lounge",
      "side": "east",
      "position": 1.0,
      "width": 0.9,
      "type": "door",
      "opens_inside": false
    },
    {
      "room": "Lounge",
      "side": "east",
      "position": 3.4,
      "width": 0.9,
      "type": "door"
    },
    {
      "room": "Bedroom",
      "side": "south",
      "position": 2.3,
      "width": 0.8,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom",
      "side": "west",
      "position": 1.2,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Bathroom",
      "side": "south",
      "position": 1.2,
      "width": 0.7,
      "type": "door"
    },
    {
      "room": "Bathroom",
      "side": "north",
      "position": 0.8,
      "width": 0.6,
      "type": "window",
      "sill": 1.6,
      "height": 0.6
    },
    {
      "room": "Kitchen",
      "side": "east",
      "position": 0.9,
      "width": 1.2,
      "type": "window"
    }
  ],
  "exterior_wall": 0.25,
  "interior_wall": 0.1,
  "decimal_sign": ",",
  "show": {
    "areas": false,
    "opening_widths": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "m",
  "rooms": {
    "Lounge": {
      "inner_dimensions_m": [
        5.75,
        4.33
      ],
      "area_m2": 24.87
    },
    "Bedroom": {
      "inner_dimensions_m": [
        3.25,
        3.33
      ],
      "area_m2": 10.81
    },
    "Bathroom": {
      "inner_dimensions_m": [
        2.33,
        1.83
      ],
      "area_m2": 4.24
    },
    "Kitchen": {
      "inner_dimensions_m": [
        2.83,
        2.75
      ],
      "area_m2": 7.77
    }
  },
  "total_floor_area_m2": 47.69,
  "gross_floor_area_m2": 57.56,
  "overall_dimensions_m": [
    9.25,
    8.25
  ],
  "exterior_walls_length_m": 34.0,
  "partitions_length_m": 11.0,
  "openings": {
    "french_window": 1,
    "window": 4,
    "door": 4
  },
  "walls": {
    "height_m": 3.0,
    "gross_area_m2": 135.0,
    "openings_area_m2": 16.65,
    "net_area_m2": 118.35
  }
}
```

</details>

## Two bedroom house

![building_plan / two_bedroom_house](two_bedroom_house.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Two-bedroom house",
  "rooms": [
    {
      "name": "Living room",
      "x0": 0,
      "y0": 0,
      "x1": 5,
      "y1": 4
    },
    {
      "name": "Kitchen",
      "x0": 5,
      "y0": 0,
      "x1": 8,
      "y1": 2.5
    },
    {
      "name": "Shower",
      "x0": 5,
      "y0": 2.5,
      "x1": 8,
      "y1": 4
    },
    {
      "name": "Bedroom 1",
      "x0": 0,
      "y0": 4,
      "x1": 4,
      "y1": 7.5
    },
    {
      "name": "Bedroom 2",
      "x0": 4,
      "y0": 4,
      "x1": 8,
      "y1": 7.5
    }
  ],
  "openings": [
    {
      "room": "Living room",
      "side": "south",
      "position": 1.8,
      "width": 0.9,
      "type": "door"
    },
    {
      "room": "Living room",
      "side": "west",
      "position": 1.2,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Living room",
      "side": "east",
      "position": 1.0,
      "width": 0.8,
      "type": "door",
      "opens_inside": false
    },
    {
      "room": "Kitchen",
      "side": "south",
      "position": 1.0,
      "width": 1.0,
      "type": "window"
    },
    {
      "room": "Shower",
      "side": "east",
      "position": 0.4,
      "width": 0.6,
      "type": "window"
    },
    {
      "room": "Shower",
      "side": "south",
      "position": 0.3,
      "width": 0.7,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom 1",
      "side": "south",
      "position": 2.6,
      "width": 0.8,
      "type": "door"
    },
    {
      "room": "Bedroom 1",
      "side": "north",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Bedroom 2",
      "side": "south",
      "position": 0.3,
      "width": 0.8,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom 2",
      "side": "north",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "m",
  "rooms": {
    "Living room": {
      "inner_dimensions_m": [
        4.83,
        3.82
      ],
      "area_m2": 18.46
    },
    "Kitchen": {
      "inner_dimensions_m": [
        2.83,
        2.32
      ],
      "area_m2": 6.57
    },
    "Shower": {
      "inner_dimensions_m": [
        2.83,
        1.35
      ],
      "area_m2": 3.81
    },
    "Bedroom 1": {
      "inner_dimensions_m": [
        3.82,
        3.33
      ],
      "area_m2": 12.72
    },
    "Bedroom 2": {
      "inner_dimensions_m": [
        3.83,
        3.33
      ],
      "area_m2": 12.72
    }
  },
  "total_floor_area_m2": 54.28,
  "gross_floor_area_m2": 63.14,
  "overall_dimensions_m": [
    8.2,
    7.7
  ],
  "exterior_walls_length_m": 31.0,
  "partitions_length_m": 18.5,
  "openings": {
    "door": 5,
    "window": 5
  },
  "walls": {
    "height_m": 3.0,
    "gross_area_m2": 148.5,
    "openings_area_m2": 14.64,
    "net_area_m2": 133.86
  }
}
```

</details>
