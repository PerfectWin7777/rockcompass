# cross_section

Topographic profiles and geological cross-sections, built from what is given: points or a DEM for the profile; contacts with dips, faults, unconformities, dykes and wells for the section; or a vector geological map that the tool reads along the line

[All the tools](../README.md) · [Guide of `cross_section`](../../../src/rockcompass/tools/cross_section/guide.md)

[Complete](#complete) · [Folded section](#folded-section) · [Folded section french](#folded-section-french) · [Graben normal faults](#graben-normal-faults) · [Section from map](#section-from-map) · [Statement draw section](#statement-draw-section) · [Topographic profile map](#topographic-profile-map) · [Topographic profile statement](#topographic-profile-statement) · [Unconformity pluton dyke](#unconformity-pluton-dyke)

## Complete

![cross_section / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "A graben between two normal faults",
  "start_label": "A",
  "end_label": "A'",
  "distance_unit": "m",
  "elevation_unit": "m",
  "profile": [
    {
      "x": 0,
      "z": 520
    },
    {
      "x": 400,
      "z": 530
    },
    {
      "x": 800,
      "z": 545
    },
    {
      "x": 1200,
      "z": 520
    },
    {
      "x": 1600,
      "z": 470
    },
    {
      "x": 2000,
      "z": 450
    },
    {
      "x": 2400,
      "z": 455
    },
    {
      "x": 2800,
      "z": 490
    },
    {
      "x": 3200,
      "z": 540
    },
    {
      "x": 3600,
      "z": 560
    },
    {
      "x": 4000,
      "z": 555
    }
  ],
  "azimuth": 90,
  "units": [
    {
      "name": "B",
      "lithology": "granite",
      "label": "Granite basement"
    },
    {
      "name": "S",
      "lithology": "sandstone",
      "label": "Sandstones",
      "thickness": 120
    },
    {
      "name": "C",
      "lithology": "claystone",
      "label": "Claystones",
      "thickness": 90
    },
    {
      "name": "L",
      "lithology": "limestone",
      "label": "Limestones",
      "thickness": 100
    },
    {
      "name": "Q",
      "lithology": "sand",
      "label": "Alluvium"
    }
  ],
  "units_order": "oldest_first",
  "contacts": [
    {
      "dip": 6,
      "dip_direction": 90,
      "x": 300,
      "base_of": "L"
    },
    {
      "dip": 6,
      "dip_direction": 90,
      "x": 3500,
      "base_of": "L"
    }
  ],
  "faults": [
    {
      "dip": 65,
      "dip_direction": 90,
      "x": 1150,
      "kind": "normal",
      "throw": 150,
      "label": "F1"
    },
    {
      "dip": 65,
      "dip_direction": 270,
      "x": 2900,
      "kind": "normal",
      "throw": 150,
      "label": "F2"
    }
  ],
  "wells": [
    {
      "x": 2000,
      "label": "Borehole S1"
    }
  ],
  "width": 16,
  "symbols": "usgs",
  "language": "en",
  "colors": true,
  "statement": false,
  "show": {
    "grid": true,
    "slopes": false,
    "points": false,
    "legend": true,
    "scale_bar": true,
    "exaggeration": true,
    "surface_dips": true,
    "labels": true,
    "right_axis": true,
    "surface_geology": true
  },
  "style": {
    "preset": "smooth",
    "granite": {
      "fill": "red!25"
    },
    "sandstone": {
      "fill": "yellow!45"
    },
    "claystone": {
      "fill": "green!25"
    },
    "limestone": {
      "fill": "cyan!30"
    },
    "sand": {
      "fill": "orange!30"
    },
    "faults": {
      "color": "red!80!black",
      "width": 1.8
    },
    "F_1": {
      "label": "West fault"
    },
    "topography": {
      "width": 1.6
    },
    "wells": {
      "color": "blue"
    },
    "title": {
      "size": 13,
      "bold": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 2,
  "level_name": "geological cross-section",
  "inputs": [
    "profile",
    "contacts",
    "faults"
  ],
  "missing": [
    "the line on a vector geological map ('line' and 'map'), to find the contacts automatically"
  ],
  "length": 4000.0,
  "distance_unit": "m",
  "length_m": 4000.0,
  "azimuth": 90.0,
  "direction": "W to E",
  "topography": {
    "points": 11,
    "min_elevation": 450.0,
    "min_at": 2000.0,
    "max_elevation": 560.0,
    "max_at": 3600.0,
    "relief": 110.0,
    "elevation_unit": "m",
    "start_elevation": 520.0,
    "end_elevation": 555.0,
    "true_length": 4010.003,
    "mean_slope_percent": 5.9,
    "overall_gradient_percent": 0.88,
    "steepest_slope_percent": 12.5,
    "steepest_slope_degrees": 7.1,
    "steepest_between": [
      1200.0,
      1600.0
    ],
    "total_climb": 135.0,
    "total_descent": 100.0,
    "segments": [
      {
        "from": 0.0,
        "to": 400.0,
        "slope_percent": 2.5
      },
      {
        "from": 400.0,
        "to": 800.0,
        "slope_percent": 3.8
      },
      {
        "from": 800.0,
        "to": 1200.0,
        "slope_percent": -6.2
      },
      {
        "from": 1200.0,
        "to": 1600.0,
        "slope_percent": -12.5
      },
      {
        "from": 1600.0,
        "to": 2000.0,
        "slope_percent": -5.0
      },
      {
        "from": 2000.0,
        "to": 2400.0,
        "slope_percent": 1.2
      },
      {
        "from": 2400.0,
        "to": 2800.0,
        "slope_percent": 8.8
      },
      {
        "from": 2800.0,
        "to": 3200.0,
        "slope_percent": 12.5
      },
      {
        "from": 3200.0,
        "to": 3600.0,
        "slope_percent": 5.0
      },
      {
        "from": 3600.0,
        "to": 4000.0,
        "slope_percent": -1.2
      }
    ]
  },
  "vertical_exaggeration": 1.0,
  "horizontal_scale": "1:25 000",
  "vertical_scale": "1:25 000",
  "bottom": -400.0,
  "outcrops": [
    {
      "unit": "C",
      "from": 0.0,
      "to": 297.568,
      "width": 297.568
    },
    {
      "unit": "L",
      "from": 297.568,
      "to": 1144.492,
      "width": 846.924
    },
    {
      "unit": "Q",
      "from": 1144.492,
      "to": 2895.565,
      "width": 1751.073
    },
    {
      "unit": "S",
      "from": 2895.565,
      "to": 3004.292,
      "width": 108.727
    },
    {
      "unit": "C",
      "from": 3004.292,
      "to": 3496.423,
      "width": 492.132
    },
    {
      "unit": "L",
      "from": 3496.423,
      "to": 4000.0,
      "width": 503.577
    }
  ],
  "contacts": [
    {
      "at": 300.0,
      "base_of": "L",
      "elevation": 527.5,
      "dip": 6.0,
      "apparent_dip": 6.0,
      "dips_toward": "A'",
      "source": "spec"
    },
    {
      "at": 3500.0,
      "base_of": "L",
      "elevation": 555.0,
      "dip": 6.0,
      "apparent_dip": 6.0,
      "dips_toward": "A'",
      "source": "spec"
    }
  ],
  "faults": [
    {
      "at": 1150.0,
      "kind": "normal",
      "dip": 65.0,
      "apparent_dip": 65.0,
      "dips_toward": "A'",
      "hanging_wall": "end side",
      "throw": 150.0,
      "downthrown_side": "end side"
    },
    {
      "at": 2900.0,
      "kind": "normal",
      "dip": 65.0,
      "apparent_dip": 65.0,
      "dips_toward": "A",
      "hanging_wall": "start side",
      "throw": 150.0,
      "downthrown_side": "start side"
    }
  ],
  "wells": [
    {
      "label": "Borehole S1",
      "at": 2000.0,
      "collar_elevation": 450.0,
      "tops": [
        {
          "depth": 150.6,
          "elevation": 299.4,
          "top_of": "L",
          "base_of": "Q"
        },
        {
          "depth": 251.2,
          "elevation": 198.8,
          "top_of": "C",
          "base_of": "L"
        },
        {
          "depth": 341.7,
          "elevation": 108.3,
          "top_of": "S",
          "base_of": "C"
        },
        {
          "depth": 462.3,
          "elevation": -12.3,
          "top_of": "B",
          "base_of": "S"
        }
      ]
    }
  ],
  "units_in_section": [
    "B",
    "S",
    "C",
    "L",
    "Q"
  ]
}
```

</details>

## Folded section

![cross_section / folded_section](folded_section.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Folded sedimentary cover",
  "location": "Exercise area, 1:25 000",
  "distance_unit": "km",
  "azimuth": 135,
  "start_label": "A",
  "end_label": "B",
  "profile": [
    [
      0,
      310
    ],
    [
      0.5,
      340
    ],
    [
      1.0,
      395
    ],
    [
      1.5,
      430
    ],
    [
      2.0,
      415
    ],
    [
      2.5,
      370
    ],
    [
      3.0,
      330
    ],
    [
      3.5,
      345
    ],
    [
      4.0,
      390
    ],
    [
      4.5,
      440
    ],
    [
      5.0,
      470
    ],
    [
      5.5,
      450
    ],
    [
      6.0,
      400
    ]
  ],
  "units": [
    {
      "name": "t1",
      "lithology": "shale",
      "label": "Black shales",
      "age": "Silurian",
      "thickness": 180
    },
    {
      "name": "t2",
      "lithology": "sandstone",
      "label": "Quartz sandstones",
      "age": "Devonian"
    },
    {
      "name": "t3",
      "lithology": "limestone",
      "label": "Reef limestones",
      "age": "Carboniferous"
    },
    {
      "name": "t4",
      "lithology": "marl",
      "label": "Marls",
      "age": "Carboniferous"
    }
  ],
  "contacts": [
    {
      "x": 0.35,
      "base_of": "t2",
      "dip": 35,
      "dip_direction": 135
    },
    {
      "x": 1.1,
      "base_of": "t3",
      "dip": 30,
      "dip_direction": 135
    },
    {
      "x": 1.9,
      "base_of": "t4",
      "dip": 25,
      "dip_direction": 135
    },
    {
      "x": 3.9,
      "base_of": "t4",
      "dip": 30,
      "dip_direction": 315
    },
    {
      "x": 4.6,
      "base_of": "t3",
      "dip": 40,
      "dip_direction": 315
    },
    {
      "x": 5.6,
      "base_of": "t2",
      "dip": 30,
      "dip_direction": 315
    }
  ],
  "places": [
    {
      "x": 3.0,
      "label": "Stream",
      "kind": "river"
    },
    {
      "x": 5.0,
      "label": "Ridge",
      "kind": "summit"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 2,
  "level_name": "geological cross-section",
  "inputs": [
    "profile",
    "contacts"
  ],
  "missing": [
    "the line on a vector geological map ('line' and 'map'), to find the contacts automatically"
  ],
  "length": 6.0,
  "distance_unit": "km",
  "length_m": 6000.0,
  "azimuth": 135.0,
  "direction": "NW to SE",
  "topography": {
    "points": 13,
    "min_elevation": 310.0,
    "min_at": 0.0,
    "max_elevation": 470.0,
    "max_at": 5.0,
    "relief": 160.0,
    "elevation_unit": "m",
    "start_elevation": 310.0,
    "end_elevation": 400.0,
    "true_length": 6.018,
    "mean_slope_percent": 7.2,
    "overall_gradient_percent": 1.5,
    "steepest_slope_percent": 11.0,
    "steepest_slope_degrees": 6.3,
    "steepest_between": [
      0.5,
      1.0
    ],
    "total_climb": 260.0,
    "total_descent": 170.0,
    "segments": [
      {
        "from": 0.0,
        "to": 0.5,
        "slope_percent": 6.0
      },
      {
        "from": 0.5,
        "to": 1.0,
        "slope_percent": 11.0
      },
      {
        "from": 1.0,
        "to": 1.5,
        "slope_percent": 7.0
      },
      {
        "from": 1.5,
        "to": 2.0,
        "slope_percent": -3.0
      },
      {
        "from": 2.0,
        "to": 2.5,
        "slope_percent": -9.0
      },
      {
        "from": 2.5,
        "to": 3.0,
        "slope_percent": -8.0
      },
      {
        "from": 3.0,
        "to": 3.5,
        "slope_percent": 3.0
      },
      {
        "from": 3.5,
        "to": 4.0,
        "slope_percent": 9.0
      },
      {
        "from": 4.0,
        "to": 4.5,
        "slope_percent": 10.0
      },
      {
        "from": 4.5,
        "to": 5.0,
        "slope_percent": 6.0
      },
      {
        "from": 5.0,
        "to": 5.5,
        "slope_percent": -4.0
      },
      {
        "from": 5.5,
        "to": 6.0,
        "slope_percent": -10.0
      }
    ]
  },
  "vertical_exaggeration": 1.0,
  "horizontal_scale": "1:40 000",
  "vertical_scale": "1:40 000",
  "bottom": -800.0,
  "outcrops": [
    {
      "unit": "t1",
      "from": 0.0,
      "to": 0.343,
      "width": 0.343
    },
    {
      "unit": "t2",
      "from": 0.343,
      "to": 1.099,
      "width": 0.755
    },
    {
      "unit": "t3",
      "from": 1.099,
      "to": 1.897,
      "width": 0.798
    },
    {
      "unit": "t4",
      "from": 1.897,
      "to": 3.897,
      "width": 2.0
    },
    {
      "unit": "t3",
      "from": 3.897,
      "to": 4.592,
      "width": 0.695
    },
    {
      "unit": "t2",
      "from": 4.592,
      "to": 5.597,
      "width": 1.004
    },
    {
      "unit": "t1",
      "from": 5.597,
      "to": 6.0,
      "width": 0.403
    }
  ],
  "contacts": [
    {
      "at": 0.35,
      "base_of": "t2",
      "elevation": 331.0,
      "dip": 35.0,
      "apparent_dip": 35.0,
      "dips_toward": "B",
      "source": "spec"
    },
    {
      "at": 1.1,
      "base_of": "t3",
      "elevation": 402.0,
      "dip": 30.0,
      "apparent_dip": 30.0,
      "dips_toward": "B",
      "source": "spec"
    },
    {
      "at": 1.9,
      "base_of": "t4",
      "elevation": 418.0,
      "dip": 25.0,
      "apparent_dip": 25.0,
      "dips_toward": "B",
      "source": "spec"
    },
    {
      "at": 3.9,
      "base_of": "t4",
      "elevation": 381.0,
      "dip": 30.0,
      "apparent_dip": 30.0,
      "dips_toward": "A",
      "source": "spec"
    },
    {
      "at": 4.6,
      "base_of": "t3",
      "elevation": 446.0,
      "dip": 40.0,
      "apparent_dip": 40.0,
      "dips_toward": "A",
      "source": "spec"
    },
    {
      "at": 5.6,
      "base_of": "t2",
      "elevation": 440.0,
      "dip": 30.0,
      "apparent_dip": 30.0,
      "dips_toward": "A",
      "source": "spec"
    }
  ],
  "thicknesses": [
    {
      "unit": "t2",
      "measured": 461.6,
      "given": null,
      "from_contacts": 2
    },
    {
      "unit": "t3",
      "measured": 362.5,
      "given": null,
      "from_contacts": 2
    }
  ],
  "units_in_section": [
    "t1",
    "t2",
    "t3",
    "t4"
  ]
}
```

</details>

## Folded section french

![cross_section / folded_section_french](folded_section_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Syncline (French symbols and legend)",
  "location": "Exercise area, 1:25 000",
  "distance_unit": "km",
  "azimuth": 135,
  "start_label": "A",
  "end_label": "B",
  "profile": [
    [
      0,
      310
    ],
    [
      0.5,
      340
    ],
    [
      1.0,
      395
    ],
    [
      1.5,
      430
    ],
    [
      2.0,
      415
    ],
    [
      2.5,
      370
    ],
    [
      3.0,
      330
    ],
    [
      3.5,
      345
    ],
    [
      4.0,
      390
    ],
    [
      4.5,
      440
    ],
    [
      5.0,
      470
    ],
    [
      5.5,
      450
    ],
    [
      6.0,
      400
    ]
  ],
  "units": [
    {
      "name": "t1",
      "lithology": "shale",
      "label": "Black shales",
      "age": "Silurian",
      "thickness": 180
    },
    {
      "name": "t2",
      "lithology": "sandstone",
      "label": "Quartz sandstones",
      "age": "Devonian"
    },
    {
      "name": "t3",
      "lithology": "limestone",
      "label": "Reef limestones",
      "age": "Carboniferous"
    },
    {
      "name": "t4",
      "lithology": "marl",
      "label": "Marls",
      "age": "Carboniferous"
    }
  ],
  "contacts": [
    {
      "x": 0.35,
      "base_of": "t2",
      "dip": 35,
      "dip_direction": 135
    },
    {
      "x": 1.1,
      "base_of": "t3",
      "dip": 30,
      "dip_direction": 135
    },
    {
      "x": 1.9,
      "base_of": "t4",
      "dip": 25,
      "dip_direction": 135
    },
    {
      "x": 3.9,
      "base_of": "t4",
      "dip": 30,
      "dip_direction": 315
    },
    {
      "x": 4.6,
      "base_of": "t3",
      "dip": 40,
      "dip_direction": 315
    },
    {
      "x": 5.6,
      "base_of": "t2",
      "dip": 30,
      "dip_direction": 315
    }
  ],
  "places": [
    {
      "x": 3.0,
      "label": "Stream",
      "kind": "river"
    },
    {
      "x": 5.0,
      "label": "Ridge",
      "kind": "summit"
    }
  ],
  "language": "fr",
  "symbols": "french",
  "style": "kink"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 2,
  "level_name": "geological cross-section",
  "inputs": [
    "profile",
    "contacts"
  ],
  "missing": [
    "the line on a vector geological map ('line' and 'map'), to find the contacts automatically"
  ],
  "length": 6.0,
  "distance_unit": "km",
  "length_m": 6000.0,
  "azimuth": 135.0,
  "direction": "NW to SE",
  "topography": {
    "points": 13,
    "min_elevation": 310.0,
    "min_at": 0.0,
    "max_elevation": 470.0,
    "max_at": 5.0,
    "relief": 160.0,
    "elevation_unit": "m",
    "start_elevation": 310.0,
    "end_elevation": 400.0,
    "true_length": 6.018,
    "mean_slope_percent": 7.2,
    "overall_gradient_percent": 1.5,
    "steepest_slope_percent": 11.0,
    "steepest_slope_degrees": 6.3,
    "steepest_between": [
      0.5,
      1.0
    ],
    "total_climb": 260.0,
    "total_descent": 170.0,
    "segments": [
      {
        "from": 0.0,
        "to": 0.5,
        "slope_percent": 6.0
      },
      {
        "from": 0.5,
        "to": 1.0,
        "slope_percent": 11.0
      },
      {
        "from": 1.0,
        "to": 1.5,
        "slope_percent": 7.0
      },
      {
        "from": 1.5,
        "to": 2.0,
        "slope_percent": -3.0
      },
      {
        "from": 2.0,
        "to": 2.5,
        "slope_percent": -9.0
      },
      {
        "from": 2.5,
        "to": 3.0,
        "slope_percent": -8.0
      },
      {
        "from": 3.0,
        "to": 3.5,
        "slope_percent": 3.0
      },
      {
        "from": 3.5,
        "to": 4.0,
        "slope_percent": 9.0
      },
      {
        "from": 4.0,
        "to": 4.5,
        "slope_percent": 10.0
      },
      {
        "from": 4.5,
        "to": 5.0,
        "slope_percent": 6.0
      },
      {
        "from": 5.0,
        "to": 5.5,
        "slope_percent": -4.0
      },
      {
        "from": 5.5,
        "to": 6.0,
        "slope_percent": -10.0
      }
    ]
  },
  "vertical_exaggeration": 1.0,
  "horizontal_scale": "1:40 000",
  "vertical_scale": "1:40 000",
  "bottom": -1000.0,
  "outcrops": [
    {
      "unit": "t1",
      "from": 0.0,
      "to": 0.343,
      "width": 0.343
    },
    {
      "unit": "t2",
      "from": 0.343,
      "to": 1.099,
      "width": 0.755
    },
    {
      "unit": "t3",
      "from": 1.099,
      "to": 1.897,
      "width": 0.798
    },
    {
      "unit": "t4",
      "from": 1.897,
      "to": 3.897,
      "width": 2.0
    },
    {
      "unit": "t3",
      "from": 3.897,
      "to": 4.592,
      "width": 0.695
    },
    {
      "unit": "t2",
      "from": 4.592,
      "to": 5.597,
      "width": 1.004
    },
    {
      "unit": "t1",
      "from": 5.597,
      "to": 6.0,
      "width": 0.403
    }
  ],
  "contacts": [
    {
      "at": 0.35,
      "base_of": "t2",
      "elevation": 331.0,
      "dip": 35.0,
      "apparent_dip": 35.0,
      "dips_toward": "B",
      "source": "spec"
    },
    {
      "at": 1.1,
      "base_of": "t3",
      "elevation": 402.0,
      "dip": 30.0,
      "apparent_dip": 30.0,
      "dips_toward": "B",
      "source": "spec"
    },
    {
      "at": 1.9,
      "base_of": "t4",
      "elevation": 418.0,
      "dip": 25.0,
      "apparent_dip": 25.0,
      "dips_toward": "B",
      "source": "spec"
    },
    {
      "at": 3.9,
      "base_of": "t4",
      "elevation": 381.0,
      "dip": 30.0,
      "apparent_dip": 30.0,
      "dips_toward": "A",
      "source": "spec"
    },
    {
      "at": 4.6,
      "base_of": "t3",
      "elevation": 446.0,
      "dip": 40.0,
      "apparent_dip": 40.0,
      "dips_toward": "A",
      "source": "spec"
    },
    {
      "at": 5.6,
      "base_of": "t2",
      "elevation": 440.0,
      "dip": 30.0,
      "apparent_dip": 30.0,
      "dips_toward": "A",
      "source": "spec"
    }
  ],
  "thicknesses": [
    {
      "unit": "t2",
      "measured": 496.8,
      "given": null,
      "from_contacts": 2
    },
    {
      "unit": "t3",
      "measured": 407.0,
      "given": null,
      "from_contacts": 2
    }
  ],
  "units_in_section": [
    "t1",
    "t2",
    "t3",
    "t4"
  ]
}
```

</details>

## Graben normal faults

![cross_section / graben_normal_faults](graben_normal_faults.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "A graben between two normal faults",
  "distance_unit": "m",
  "azimuth": 90,
  "profile": [
    [
      0,
      520
    ],
    [
      400,
      530
    ],
    [
      800,
      545
    ],
    [
      1200,
      520
    ],
    [
      1600,
      470
    ],
    [
      2000,
      450
    ],
    [
      2400,
      455
    ],
    [
      2800,
      490
    ],
    [
      3200,
      540
    ],
    [
      3600,
      560
    ],
    [
      4000,
      555
    ]
  ],
  "units": [
    {
      "name": "B",
      "lithology": "granite",
      "label": "Granite basement"
    },
    {
      "name": "S",
      "lithology": "sandstone",
      "label": "Sandstones",
      "thickness": 120
    },
    {
      "name": "C",
      "lithology": "claystone",
      "label": "Claystones",
      "thickness": 90
    },
    {
      "name": "L",
      "lithology": "limestone",
      "label": "Limestones",
      "thickness": 100
    },
    {
      "name": "Q",
      "lithology": "sand",
      "label": "Alluvium"
    }
  ],
  "contacts": [
    {
      "x": 300,
      "base_of": "L",
      "dip": 6,
      "dip_direction": 90
    },
    {
      "x": 3500,
      "base_of": "L",
      "dip": 6,
      "dip_direction": 90
    }
  ],
  "faults": [
    {
      "x": 1150,
      "dip": 65,
      "dip_direction": 90,
      "kind": "normal",
      "throw": 150,
      "label": "F1"
    },
    {
      "x": 2900,
      "dip": 65,
      "dip_direction": 270,
      "kind": "normal",
      "throw": 150,
      "label": "F2"
    }
  ],
  "wells": [
    {
      "x": 2000,
      "label": "Borehole S1"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 2,
  "level_name": "geological cross-section",
  "inputs": [
    "profile",
    "contacts",
    "faults"
  ],
  "missing": [
    "the line on a vector geological map ('line' and 'map'), to find the contacts automatically"
  ],
  "length": 4000.0,
  "distance_unit": "m",
  "length_m": 4000.0,
  "azimuth": 90.0,
  "direction": "W to E",
  "topography": {
    "points": 11,
    "min_elevation": 450.0,
    "min_at": 2000.0,
    "max_elevation": 560.0,
    "max_at": 3600.0,
    "relief": 110.0,
    "elevation_unit": "m",
    "start_elevation": 520.0,
    "end_elevation": 555.0,
    "true_length": 4010.003,
    "mean_slope_percent": 5.9,
    "overall_gradient_percent": 0.88,
    "steepest_slope_percent": 12.5,
    "steepest_slope_degrees": 7.1,
    "steepest_between": [
      1200.0,
      1600.0
    ],
    "total_climb": 135.0,
    "total_descent": 100.0,
    "segments": [
      {
        "from": 0.0,
        "to": 400.0,
        "slope_percent": 2.5
      },
      {
        "from": 400.0,
        "to": 800.0,
        "slope_percent": 3.8
      },
      {
        "from": 800.0,
        "to": 1200.0,
        "slope_percent": -6.2
      },
      {
        "from": 1200.0,
        "to": 1600.0,
        "slope_percent": -12.5
      },
      {
        "from": 1600.0,
        "to": 2000.0,
        "slope_percent": -5.0
      },
      {
        "from": 2000.0,
        "to": 2400.0,
        "slope_percent": 1.2
      },
      {
        "from": 2400.0,
        "to": 2800.0,
        "slope_percent": 8.8
      },
      {
        "from": 2800.0,
        "to": 3200.0,
        "slope_percent": 12.5
      },
      {
        "from": 3200.0,
        "to": 3600.0,
        "slope_percent": 5.0
      },
      {
        "from": 3600.0,
        "to": 4000.0,
        "slope_percent": -1.2
      }
    ]
  },
  "vertical_exaggeration": 1.0,
  "horizontal_scale": "1:25 000",
  "vertical_scale": "1:25 000",
  "bottom": -400.0,
  "outcrops": [
    {
      "unit": "C",
      "from": 0.0,
      "to": 297.568,
      "width": 297.568
    },
    {
      "unit": "L",
      "from": 297.568,
      "to": 1144.492,
      "width": 846.924
    },
    {
      "unit": "Q",
      "from": 1144.492,
      "to": 2895.565,
      "width": 1751.073
    },
    {
      "unit": "S",
      "from": 2895.565,
      "to": 3004.292,
      "width": 108.727
    },
    {
      "unit": "C",
      "from": 3004.292,
      "to": 3496.423,
      "width": 492.132
    },
    {
      "unit": "L",
      "from": 3496.423,
      "to": 4000.0,
      "width": 503.577
    }
  ],
  "contacts": [
    {
      "at": 300.0,
      "base_of": "L",
      "elevation": 527.5,
      "dip": 6.0,
      "apparent_dip": 6.0,
      "dips_toward": "A'",
      "source": "spec"
    },
    {
      "at": 3500.0,
      "base_of": "L",
      "elevation": 555.0,
      "dip": 6.0,
      "apparent_dip": 6.0,
      "dips_toward": "A'",
      "source": "spec"
    }
  ],
  "faults": [
    {
      "at": 1150.0,
      "kind": "normal",
      "dip": 65.0,
      "apparent_dip": 65.0,
      "dips_toward": "A'",
      "hanging_wall": "end side",
      "throw": 150.0,
      "downthrown_side": "end side"
    },
    {
      "at": 2900.0,
      "kind": "normal",
      "dip": 65.0,
      "apparent_dip": 65.0,
      "dips_toward": "A",
      "hanging_wall": "start side",
      "throw": 150.0,
      "downthrown_side": "start side"
    }
  ],
  "wells": [
    {
      "label": "Borehole S1",
      "at": 2000.0,
      "collar_elevation": 450.0,
      "tops": [
        {
          "depth": 150.6,
          "elevation": 299.4,
          "top_of": "L",
          "base_of": "Q"
        },
        {
          "depth": 251.2,
          "elevation": 198.8,
          "top_of": "C",
          "base_of": "L"
        },
        {
          "depth": 341.7,
          "elevation": 108.3,
          "top_of": "S",
          "base_of": "C"
        },
        {
          "depth": 462.3,
          "elevation": -12.3,
          "top_of": "B",
          "base_of": "S"
        }
      ]
    }
  ],
  "units_in_section": [
    "B",
    "S",
    "C",
    "L",
    "Q"
  ]
}
```

</details>

## Section from map

![cross_section / section_from_map](section_from_map.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Section A-A' from the DEM and the geological map",
  "location": "Synthetic map, UTM metres",
  "dem": {
    "grid": {
      "origin": [
        500025.0,
        449975.0
      ],
      "cell": 250.0,
      "values": [
        [
          604,
          641,
          673,
          699,
          715,
          721,
          715,
          698,
          672,
          639,
          602,
          565,
          531,
          504,
          487,
          481,
          486,
          503,
          530,
          563,
          600,
          637,
          670,
          697
        ],
        [
          607,
          643,
          676,
          702,
          718,
          724,
          719,
          703,
          678,
          646,
          609,
          572,
          537,
          509,
          491,
          484,
          489,
          506,
          532,
          566,
          603,
          639,
          673,
          699
        ],
        [
          609,
          646,
          679,
          705,
          721,
          728,
          724,
          710,
          687,
          656,
          620,
          582,
          545,
          515,
          495,
          487,
          492,
          509,
          535,
          568,
          605,
          642,
          675,
          702
        ],
        [
          612,
          648,
          681,
          707,
          725,
          733,
          731,
          720,
          700,
          673,
          638,
          598,
          559,
          525,
          502,
          492,
          496,
          512,
          538,
          571,
          608,
          644,
          678,
          704
        ],
        [
          614,
          651,
          684,
          711,
          729,
          739,
          741,
          735,
          721,
          697,
          664,
          622,
          578,
          539,
          511,
          498,
          499,
          515,
          540,
          573,
          610,
          647,
          680,
          707
        ],
        [
          617,
          653,
          687,
          714,
          734,
          747,
          753,
          755,
          748,
          731,
          699,
          655,
          604,
          557,
          522,
          505,
          504,
          518,
          543,
          576,
          613,
          649,
          683,
          709
        ],
        [
          619,
          656,
          690,
          717,
          739,
          755,
          769,
          778,
          782,
          772,
          743,
          694,
          636,
          579,
          536,
          513,
          509,
          521,
          546,
          578,
          615,
          652,
          685,
          712
        ],
        [
          622,
          659,
          692,
          721,
          745,
          765,
          785,
          804,
          818,
          816,
          789,
          737,
          670,
          603,
          551,
          521,
          514,
          524,
          548,
          581,
          618,
          654,
          688,
          714
        ],
        [
          624,
          661,
          695,
          725,
          750,
          774,
          800,
          828,
          851,
          856,
          832,
          776,
          701,
          624,
          564,
          529,
          518,
          528,
          551,
          583,
          620,
          657,
          690,
          717
        ],
        [
          627,
          664,
          698,
          728,
          754,
          781,
          811,
          845,
          874,
          885,
          862,
          804,
          723,
          640,
          574,
          535,
          522,
          531,
          554,
          586,
          623,
          659,
          693,
          719
        ],
        [
          629,
          666,
          700,
          730,
          757,
          784,
          816,
          852,
          883,
          895,
          873,
          814,
          731,
          647,
          579,
          539,
          525,
          533,
          556,
          589,
          625,
          662,
          695,
          722
        ],
        [
          632,
          669,
          703,
          733,
          759,
          785,
          814,
          847,
          876,
          886,
          863,
          805,
          725,
          643,
          578,
          540,
          527,
          536,
          559,
          591,
          628,
          664,
          698,
          724
        ],
        [
          634,
          671,
          705,
          734,
          759,
          783,
          807,
          834,
          855,
          859,
          835,
          780,
          706,
          631,
          572,
          538,
          528,
          538,
          561,
          593,
          630,
          667,
          700,
          727
        ],
        [
          637,
          674,
          707,
          736,
          759,
          779,
          797,
          815,
          826,
          823,
          796,
          744,
          678,
          613,
          563,
          535,
          528,
          539,
          563,
          596,
          633,
          669,
          703,
          729
        ],
        [
          639,
          676,
          709,
          737,
          758,
          774,
          786,
          794,
          795,
          784,
          754,
          706,
          649,
          595,
          554,
          531,
          528,
          541,
          566,
          598,
          635,
          672,
          705,
          732
        ],
        [
          642,
          678,
          712,
          739,
          758,
          770,
          776,
          776,
          768,
          749,
          717,
          673,
          624,
          579,
          545,
          529,
          528,
          543,
          568,
          601,
          638,
          674,
          708,
          734
        ],
        [
          644,
          681,
          714,
          740,
          759,
          768,
          769,
          762,
          747,
          722,
          688,
          647,
          604,
          566,
          539,
          527,
          529,
          544,
          570,
          603,
          640,
          677,
          710,
          737
        ],
        [
          647,
          683,
          716,
          742,
          760,
          767,
          765,
          753,
          733,
          704,
          669,
          630,
          591,
          558,
          536,
          527,
          530,
          546,
          573,
          606,
          643,
          679,
          713,
          739
        ],
        [
          649,
          686,
          719,
          745,
          761,
          767,
          763,
          749,
          725,
          694,
          658,
          620,
          584,
          554,
          535,
          527,
          532,
          549,
          575,
          608,
          645,
          682,
          715,
          742
        ],
        [
          652,
          688,
          721,
          747,
          763,
          769,
          763,
          747,
          722,
          689,
          653,
          615,
          581,
          553,
          535,
          529,
          534,
          551,
          577,
          611,
          648,
          684,
          718,
          744
        ]
      ]
    }
  },
  "line": {
    "start": [
      500200,
      447500
    ],
    "end": [
      505800,
      447500
    ]
  },
  "map": {
    "features": {
      "type": "FeatureCollection",
      "features": [
        {
          "type": "Feature",
          "properties": {
            "CODE": "Gn"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  500000,
                  445000
                ],
                [
                  501300,
                  445000
                ],
                [
                  501300,
                  450000
                ],
                [
                  500000,
                  450000
                ],
                [
                  500000,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Sst"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  501300,
                  445000
                ],
                [
                  502100,
                  445000
                ],
                [
                  502100,
                  450000
                ],
                [
                  501300,
                  450000
                ],
                [
                  501300,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Mrl"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  502100,
                  445000
                ],
                [
                  502900,
                  445000
                ],
                [
                  502900,
                  450000
                ],
                [
                  502100,
                  450000
                ],
                [
                  502100,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Lst"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  502900,
                  445000
                ],
                [
                  503600,
                  445000
                ],
                [
                  503600,
                  450000
                ],
                [
                  502900,
                  450000
                ],
                [
                  502900,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Mrl"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  503600,
                  445000
                ],
                [
                  504300,
                  445000
                ],
                [
                  504300,
                  450000
                ],
                [
                  503600,
                  450000
                ],
                [
                  503600,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Sst"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  504300,
                  445000
                ],
                [
                  505200,
                  445000
                ],
                [
                  505200,
                  450000
                ],
                [
                  504300,
                  450000
                ],
                [
                  504300,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Gn"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  505200,
                  445000
                ],
                [
                  506000,
                  445000
                ],
                [
                  506000,
                  450000
                ],
                [
                  505200,
                  450000
                ],
                [
                  505200,
                  445000
                ]
              ]
            ]
          }
        }
      ]
    },
    "measurements": [
      {
        "x": 501250,
        "y": 447600,
        "dip": 35,
        "dip_direction": 90
      },
      {
        "x": 502150,
        "y": 447400,
        "dip": 30,
        "dip_direction": 95
      },
      {
        "x": 502950,
        "y": 447500,
        "dip": 25,
        "dip_direction": 90
      },
      {
        "x": 503650,
        "y": 447500,
        "dip": 25,
        "dip_direction": 270
      },
      {
        "x": 504250,
        "y": 447600,
        "dip": 30,
        "dip_direction": 265
      },
      {
        "x": 505150,
        "y": 447500,
        "dip": 40,
        "dip_direction": 270
      }
    ],
    "faults": {
      "type": "FeatureCollection",
      "features": [
        {
          "type": "Feature",
          "properties": {
            "dip": 70,
            "dip_direction": 90,
            "kind": "reverse"
          },
          "geometry": {
            "type": "LineString",
            "coordinates": [
              [
                504800,
                445000
              ],
              [
                504800,
                450000
              ]
            ]
          }
        }
      ]
    }
  },
  "units": [
    {
      "name": "Gn",
      "lithology": "gneiss",
      "label": "Basement gneiss",
      "age": "Precambrian"
    },
    {
      "name": "Sst",
      "lithology": "sandstone",
      "age": "Cretaceous"
    },
    {
      "name": "Mrl",
      "lithology": "marl",
      "thickness": 200,
      "age": "Cretaceous"
    },
    {
      "name": "Lst",
      "lithology": "limestone",
      "age": "Paleocene"
    }
  ],
  "distance_unit": "km",
  "wells": [
    {
      "x": 2.8,
      "label": "BH1"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 3,
  "level_name": "geological cross-section from a map",
  "inputs": [
    "dem",
    "map"
  ],
  "missing": [],
  "length": 5.6,
  "distance_unit": "km",
  "length_m": 5600.0,
  "azimuth": 90.0,
  "direction": "W to E",
  "topography": {
    "points": 300,
    "min_elevation": 524.9,
    "min_at": 3.821,
    "max_elevation": 893.7,
    "max_at": 2.079,
    "relief": 368.7,
    "elevation_unit": "m",
    "start_elevation": 654.7,
    "end_elevation": 721.7,
    "true_length": 5.674,
    "mean_slope_percent": 14.4,
    "overall_gradient_percent": 1.2,
    "steepest_slope_percent": 33.6,
    "steepest_slope_degrees": 18.6,
    "steepest_between": [
      2.922,
      2.94
    ],
    "total_climb": 435.7,
    "total_descent": 368.7
  },
  "vertical_exaggeration": 1.0,
  "horizontal_scale": "1:40 000",
  "vertical_scale": "1:40 000",
  "bottom": -750.0,
  "outcrops": [
    {
      "unit": "Gn",
      "from": 0.0,
      "to": 1.1,
      "width": 1.1
    },
    {
      "unit": "Sst",
      "from": 1.1,
      "to": 1.9,
      "width": 0.8
    },
    {
      "unit": "Mrl",
      "from": 1.9,
      "to": 2.7,
      "width": 0.8
    },
    {
      "unit": "Lst",
      "from": 2.7,
      "to": 3.4,
      "width": 0.7
    },
    {
      "unit": "Mrl",
      "from": 3.4,
      "to": 4.1,
      "width": 0.7
    },
    {
      "unit": "Sst",
      "from": 4.1,
      "to": 5.0,
      "width": 0.9
    },
    {
      "unit": "Gn",
      "from": 5.0,
      "to": 5.6,
      "width": 0.6
    }
  ],
  "contacts": [
    {
      "at": 1.1,
      "base_of": "Sst",
      "elevation": 786.9,
      "dip": 35.0,
      "apparent_dip": 35.0,
      "dips_toward": "A'",
      "source": "map"
    },
    {
      "at": 1.9,
      "base_of": "Mrl",
      "elevation": 885.7,
      "dip": 30.0,
      "apparent_dip": 29.9,
      "dips_toward": "A'",
      "source": "map"
    },
    {
      "at": 2.7,
      "base_of": "Lst",
      "elevation": 771.6,
      "dip": 25.0,
      "apparent_dip": 25.0,
      "dips_toward": "A'",
      "source": "map"
    },
    {
      "at": 3.4,
      "base_of": "Lst",
      "elevation": 566.5,
      "dip": 25.0,
      "apparent_dip": 25.0,
      "dips_toward": "A",
      "source": "map"
    },
    {
      "at": 4.1,
      "base_of": "Mrl",
      "elevation": 535.1,
      "dip": 30.0,
      "apparent_dip": 29.9,
      "dips_toward": "A",
      "source": "map"
    },
    {
      "at": 5.0,
      "base_of": "Sst",
      "elevation": 650.6,
      "dip": 40.0,
      "apparent_dip": 40.0,
      "dips_toward": "A",
      "source": "map"
    }
  ],
  "faults": [
    {
      "at": 4.6,
      "kind": "reverse",
      "dip": 70.0,
      "apparent_dip": 70.0,
      "dips_toward": "A'",
      "hanging_wall": "end side",
      "throw": 51.2,
      "downthrown_side": "start side"
    }
  ],
  "wells": [
    {
      "label": "BH1",
      "at": 2.8,
      "collar_elevation": 738.5,
      "tops": [
        {
          "depth": 18.2,
          "elevation": 720.3,
          "top_of": "Mrl",
          "base_of": "Lst"
        },
        {
          "depth": 286.7,
          "elevation": 451.8,
          "top_of": "Sst",
          "base_of": "Mrl"
        },
        {
          "depth": 845.6,
          "elevation": -107.1,
          "top_of": "Gn",
          "base_of": "Sst"
        }
      ]
    }
  ],
  "thicknesses": [
    {
      "unit": "Sst",
      "measured": 484.7,
      "given": null,
      "from_contacts": 2
    },
    {
      "unit": "Mrl",
      "measured": 243.9,
      "given": 200.0,
      "from_contacts": 2
    }
  ],
  "units_in_section": [
    "Gn",
    "Sst",
    "Mrl",
    "Lst"
  ]
}
```

</details>

## Statement draw section

![cross_section / statement_draw_section](statement_draw_section.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Draw the cross-section along A-A'",
  "location": "Synthetic map, UTM metres",
  "dem": {
    "grid": {
      "origin": [
        500025.0,
        449975.0
      ],
      "cell": 250.0,
      "values": [
        [
          604,
          641,
          673,
          699,
          715,
          721,
          715,
          698,
          672,
          639,
          602,
          565,
          531,
          504,
          487,
          481,
          486,
          503,
          530,
          563,
          600,
          637,
          670,
          697
        ],
        [
          607,
          643,
          676,
          702,
          718,
          724,
          719,
          703,
          678,
          646,
          609,
          572,
          537,
          509,
          491,
          484,
          489,
          506,
          532,
          566,
          603,
          639,
          673,
          699
        ],
        [
          609,
          646,
          679,
          705,
          721,
          728,
          724,
          710,
          687,
          656,
          620,
          582,
          545,
          515,
          495,
          487,
          492,
          509,
          535,
          568,
          605,
          642,
          675,
          702
        ],
        [
          612,
          648,
          681,
          707,
          725,
          733,
          731,
          720,
          700,
          673,
          638,
          598,
          559,
          525,
          502,
          492,
          496,
          512,
          538,
          571,
          608,
          644,
          678,
          704
        ],
        [
          614,
          651,
          684,
          711,
          729,
          739,
          741,
          735,
          721,
          697,
          664,
          622,
          578,
          539,
          511,
          498,
          499,
          515,
          540,
          573,
          610,
          647,
          680,
          707
        ],
        [
          617,
          653,
          687,
          714,
          734,
          747,
          753,
          755,
          748,
          731,
          699,
          655,
          604,
          557,
          522,
          505,
          504,
          518,
          543,
          576,
          613,
          649,
          683,
          709
        ],
        [
          619,
          656,
          690,
          717,
          739,
          755,
          769,
          778,
          782,
          772,
          743,
          694,
          636,
          579,
          536,
          513,
          509,
          521,
          546,
          578,
          615,
          652,
          685,
          712
        ],
        [
          622,
          659,
          692,
          721,
          745,
          765,
          785,
          804,
          818,
          816,
          789,
          737,
          670,
          603,
          551,
          521,
          514,
          524,
          548,
          581,
          618,
          654,
          688,
          714
        ],
        [
          624,
          661,
          695,
          725,
          750,
          774,
          800,
          828,
          851,
          856,
          832,
          776,
          701,
          624,
          564,
          529,
          518,
          528,
          551,
          583,
          620,
          657,
          690,
          717
        ],
        [
          627,
          664,
          698,
          728,
          754,
          781,
          811,
          845,
          874,
          885,
          862,
          804,
          723,
          640,
          574,
          535,
          522,
          531,
          554,
          586,
          623,
          659,
          693,
          719
        ],
        [
          629,
          666,
          700,
          730,
          757,
          784,
          816,
          852,
          883,
          895,
          873,
          814,
          731,
          647,
          579,
          539,
          525,
          533,
          556,
          589,
          625,
          662,
          695,
          722
        ],
        [
          632,
          669,
          703,
          733,
          759,
          785,
          814,
          847,
          876,
          886,
          863,
          805,
          725,
          643,
          578,
          540,
          527,
          536,
          559,
          591,
          628,
          664,
          698,
          724
        ],
        [
          634,
          671,
          705,
          734,
          759,
          783,
          807,
          834,
          855,
          859,
          835,
          780,
          706,
          631,
          572,
          538,
          528,
          538,
          561,
          593,
          630,
          667,
          700,
          727
        ],
        [
          637,
          674,
          707,
          736,
          759,
          779,
          797,
          815,
          826,
          823,
          796,
          744,
          678,
          613,
          563,
          535,
          528,
          539,
          563,
          596,
          633,
          669,
          703,
          729
        ],
        [
          639,
          676,
          709,
          737,
          758,
          774,
          786,
          794,
          795,
          784,
          754,
          706,
          649,
          595,
          554,
          531,
          528,
          541,
          566,
          598,
          635,
          672,
          705,
          732
        ],
        [
          642,
          678,
          712,
          739,
          758,
          770,
          776,
          776,
          768,
          749,
          717,
          673,
          624,
          579,
          545,
          529,
          528,
          543,
          568,
          601,
          638,
          674,
          708,
          734
        ],
        [
          644,
          681,
          714,
          740,
          759,
          768,
          769,
          762,
          747,
          722,
          688,
          647,
          604,
          566,
          539,
          527,
          529,
          544,
          570,
          603,
          640,
          677,
          710,
          737
        ],
        [
          647,
          683,
          716,
          742,
          760,
          767,
          765,
          753,
          733,
          704,
          669,
          630,
          591,
          558,
          536,
          527,
          530,
          546,
          573,
          606,
          643,
          679,
          713,
          739
        ],
        [
          649,
          686,
          719,
          745,
          761,
          767,
          763,
          749,
          725,
          694,
          658,
          620,
          584,
          554,
          535,
          527,
          532,
          549,
          575,
          608,
          645,
          682,
          715,
          742
        ],
        [
          652,
          688,
          721,
          747,
          763,
          769,
          763,
          747,
          722,
          689,
          653,
          615,
          581,
          553,
          535,
          529,
          534,
          551,
          577,
          611,
          648,
          684,
          718,
          744
        ]
      ]
    }
  },
  "line": {
    "start": [
      500200,
      447500
    ],
    "end": [
      505800,
      447500
    ]
  },
  "map": {
    "features": {
      "type": "FeatureCollection",
      "features": [
        {
          "type": "Feature",
          "properties": {
            "CODE": "Gn"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  500000,
                  445000
                ],
                [
                  501300,
                  445000
                ],
                [
                  501300,
                  450000
                ],
                [
                  500000,
                  450000
                ],
                [
                  500000,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Sst"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  501300,
                  445000
                ],
                [
                  502100,
                  445000
                ],
                [
                  502100,
                  450000
                ],
                [
                  501300,
                  450000
                ],
                [
                  501300,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Mrl"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  502100,
                  445000
                ],
                [
                  502900,
                  445000
                ],
                [
                  502900,
                  450000
                ],
                [
                  502100,
                  450000
                ],
                [
                  502100,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Lst"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  502900,
                  445000
                ],
                [
                  503600,
                  445000
                ],
                [
                  503600,
                  450000
                ],
                [
                  502900,
                  450000
                ],
                [
                  502900,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Mrl"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  503600,
                  445000
                ],
                [
                  504300,
                  445000
                ],
                [
                  504300,
                  450000
                ],
                [
                  503600,
                  450000
                ],
                [
                  503600,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Sst"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  504300,
                  445000
                ],
                [
                  505200,
                  445000
                ],
                [
                  505200,
                  450000
                ],
                [
                  504300,
                  450000
                ],
                [
                  504300,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Gn"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  505200,
                  445000
                ],
                [
                  506000,
                  445000
                ],
                [
                  506000,
                  450000
                ],
                [
                  505200,
                  450000
                ],
                [
                  505200,
                  445000
                ]
              ]
            ]
          }
        }
      ]
    },
    "measurements": [
      {
        "x": 501250,
        "y": 447600,
        "dip": 35,
        "dip_direction": 90
      },
      {
        "x": 502150,
        "y": 447400,
        "dip": 30,
        "dip_direction": 95
      },
      {
        "x": 502950,
        "y": 447500,
        "dip": 25,
        "dip_direction": 90
      },
      {
        "x": 503650,
        "y": 447500,
        "dip": 25,
        "dip_direction": 270
      },
      {
        "x": 504250,
        "y": 447600,
        "dip": 30,
        "dip_direction": 265
      },
      {
        "x": 505150,
        "y": 447500,
        "dip": 40,
        "dip_direction": 270
      }
    ],
    "faults": {
      "type": "FeatureCollection",
      "features": [
        {
          "type": "Feature",
          "properties": {
            "dip": 70,
            "dip_direction": 90,
            "kind": "reverse"
          },
          "geometry": {
            "type": "LineString",
            "coordinates": [
              [
                504800,
                445000
              ],
              [
                504800,
                450000
              ]
            ]
          }
        }
      ]
    }
  },
  "units": [
    {
      "name": "Gn",
      "lithology": "gneiss",
      "label": "Basement gneiss",
      "age": "Precambrian"
    },
    {
      "name": "Sst",
      "lithology": "sandstone",
      "age": "Cretaceous"
    },
    {
      "name": "Mrl",
      "lithology": "marl",
      "thickness": 200,
      "age": "Cretaceous"
    },
    {
      "name": "Lst",
      "lithology": "limestone",
      "age": "Paleocene"
    }
  ],
  "distance_unit": "km",
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 3,
  "level_name": "geological cross-section from a map",
  "inputs": [
    "dem",
    "map"
  ],
  "missing": [],
  "length": 5.6,
  "distance_unit": "km",
  "length_m": 5600.0,
  "azimuth": 90.0,
  "direction": "W to E",
  "topography": {
    "points": 300,
    "min_elevation": 524.9,
    "min_at": 3.821,
    "max_elevation": 893.7,
    "max_at": 2.079,
    "relief": 368.7,
    "elevation_unit": "m",
    "start_elevation": 654.7,
    "end_elevation": 721.7,
    "true_length": 5.674,
    "mean_slope_percent": 14.4,
    "overall_gradient_percent": 1.2,
    "steepest_slope_percent": 33.6,
    "steepest_slope_degrees": 18.6,
    "steepest_between": [
      2.922,
      2.94
    ],
    "total_climb": 435.7,
    "total_descent": 368.7
  },
  "vertical_exaggeration": 1.0,
  "horizontal_scale": "1:40 000",
  "vertical_scale": "1:40 000",
  "bottom": -750.0,
  "outcrops": [
    {
      "unit": "Gn",
      "from": 0.0,
      "to": 1.1,
      "width": 1.1
    },
    {
      "unit": "Sst",
      "from": 1.1,
      "to": 1.9,
      "width": 0.8
    },
    {
      "unit": "Mrl",
      "from": 1.9,
      "to": 2.7,
      "width": 0.8
    },
    {
      "unit": "Lst",
      "from": 2.7,
      "to": 3.4,
      "width": 0.7
    },
    {
      "unit": "Mrl",
      "from": 3.4,
      "to": 4.1,
      "width": 0.7
    },
    {
      "unit": "Sst",
      "from": 4.1,
      "to": 5.0,
      "width": 0.9
    },
    {
      "unit": "Gn",
      "from": 5.0,
      "to": 5.6,
      "width": 0.6
    }
  ],
  "contacts": [
    {
      "at": 1.1,
      "base_of": "Sst",
      "elevation": 786.9,
      "dip": 35.0,
      "apparent_dip": 35.0,
      "dips_toward": "A'",
      "source": "map"
    },
    {
      "at": 1.9,
      "base_of": "Mrl",
      "elevation": 885.7,
      "dip": 30.0,
      "apparent_dip": 29.9,
      "dips_toward": "A'",
      "source": "map"
    },
    {
      "at": 2.7,
      "base_of": "Lst",
      "elevation": 771.6,
      "dip": 25.0,
      "apparent_dip": 25.0,
      "dips_toward": "A'",
      "source": "map"
    },
    {
      "at": 3.4,
      "base_of": "Lst",
      "elevation": 566.5,
      "dip": 25.0,
      "apparent_dip": 25.0,
      "dips_toward": "A",
      "source": "map"
    },
    {
      "at": 4.1,
      "base_of": "Mrl",
      "elevation": 535.1,
      "dip": 30.0,
      "apparent_dip": 29.9,
      "dips_toward": "A",
      "source": "map"
    },
    {
      "at": 5.0,
      "base_of": "Sst",
      "elevation": 650.6,
      "dip": 40.0,
      "apparent_dip": 40.0,
      "dips_toward": "A",
      "source": "map"
    }
  ],
  "faults": [
    {
      "at": 4.6,
      "kind": "reverse",
      "dip": 70.0,
      "apparent_dip": 70.0,
      "dips_toward": "A'",
      "hanging_wall": "end side",
      "throw": 51.2,
      "downthrown_side": "start side"
    }
  ],
  "thicknesses": [
    {
      "unit": "Sst",
      "measured": 484.7,
      "given": null,
      "from_contacts": 2
    },
    {
      "unit": "Mrl",
      "measured": 243.9,
      "given": 200.0,
      "from_contacts": 2
    }
  ],
  "units_in_section": [
    "Gn",
    "Sst",
    "Mrl",
    "Lst"
  ]
}
```

</details>

## Topographic profile map

![cross_section / topographic_profile_map](topographic_profile_map.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Topographic profile A-A'",
  "distance_unit": "map_cm",
  "map_scale": 50000,
  "azimuth": 120,
  "profile": [
    [
      0,
      620
    ],
    [
      0.6,
      640
    ],
    [
      1.2,
      680
    ],
    [
      1.7,
      720,
      "Signal"
    ],
    [
      2.3,
      700
    ],
    [
      2.9,
      660
    ],
    [
      3.4,
      640
    ],
    [
      3.9,
      600
    ],
    [
      4.6,
      580
    ],
    [
      5.2,
      600
    ],
    [
      5.9,
      640
    ],
    [
      6.5,
      700
    ],
    [
      7.0,
      760
    ],
    [
      7.4,
      800
    ],
    [
      8.0,
      760
    ],
    [
      8.7,
      700
    ],
    [
      9.3,
      660
    ],
    [
      10.0,
      640
    ]
  ],
  "places": [
    {
      "x": 4.6,
      "label": "River Nkam",
      "kind": "river"
    },
    {
      "x": 7.4,
      "label": "Hill 800",
      "kind": "summit"
    },
    {
      "x": 2.9,
      "label": "Village",
      "kind": "village"
    }
  ],
  "show": {
    "slopes": true,
    "points": true
  },
  "location": "Map at 1:50 000"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 1,
  "level_name": "topographic profile",
  "inputs": [
    "profile"
  ],
  "missing": [
    "the contacts crossed by the line with their dips ('units' and 'contacts'), or a geological map ('map') with dip measurements, to draw the geological section"
  ],
  "length": 10.0,
  "distance_unit": "cm on the map",
  "length_m": 5000.0,
  "azimuth": 120.0,
  "direction": "WNW to ESE",
  "topography": {
    "points": 18,
    "min_elevation": 580.0,
    "min_at": 4.6,
    "max_elevation": 800.0,
    "max_at": 7.4,
    "relief": 220.0,
    "elevation_unit": "m",
    "start_elevation": 620.0,
    "end_elevation": 640.0,
    "true_length": 10.091,
    "mean_slope_percent": 12.4,
    "overall_gradient_percent": 0.4,
    "steepest_slope_percent": 24.0,
    "steepest_slope_degrees": 13.5,
    "steepest_between": [
      6.5,
      7.0
    ],
    "total_climb": 320.0,
    "total_descent": 300.0,
    "segments": [
      {
        "from": 0.0,
        "to": 0.6,
        "slope_percent": 6.7
      },
      {
        "from": 0.6,
        "to": 1.2,
        "slope_percent": 13.3
      },
      {
        "from": 1.2,
        "to": 1.7,
        "slope_percent": 16.0
      },
      {
        "from": 1.7,
        "to": 2.3,
        "slope_percent": -6.7
      },
      {
        "from": 2.3,
        "to": 2.9,
        "slope_percent": -13.3
      },
      {
        "from": 2.9,
        "to": 3.4,
        "slope_percent": -8.0
      },
      {
        "from": 3.4,
        "to": 3.9,
        "slope_percent": -16.0
      },
      {
        "from": 3.9,
        "to": 4.6,
        "slope_percent": -5.7
      },
      {
        "from": 4.6,
        "to": 5.2,
        "slope_percent": 6.7
      },
      {
        "from": 5.2,
        "to": 5.9,
        "slope_percent": 11.4
      },
      {
        "from": 5.9,
        "to": 6.5,
        "slope_percent": 20.0
      },
      {
        "from": 6.5,
        "to": 7.0,
        "slope_percent": 24.0
      },
      {
        "from": 7.0,
        "to": 7.4,
        "slope_percent": 20.0
      },
      {
        "from": 7.4,
        "to": 8.0,
        "slope_percent": -13.3
      },
      {
        "from": 8.0,
        "to": 8.7,
        "slope_percent": -17.1
      },
      {
        "from": 8.7,
        "to": 9.3,
        "slope_percent": -13.3
      },
      {
        "from": 9.3,
        "to": 10.0,
        "slope_percent": -5.7
      }
    ]
  },
  "vertical_exaggeration": 5.0,
  "horizontal_scale": "1:50 000",
  "vertical_scale": "1:10 000",
  "bottom": 500.0
}
```

</details>

## Topographic profile statement

![cross_section / topographic_profile_statement](topographic_profile_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Draw the topographic profile A-A'",
  "distance_unit": "map_cm",
  "map_scale": 50000,
  "azimuth": 120,
  "profile": [
    [
      0,
      620
    ],
    [
      0.6,
      640
    ],
    [
      1.2,
      680
    ],
    [
      1.7,
      720,
      "Signal"
    ],
    [
      2.3,
      700
    ],
    [
      2.9,
      660
    ],
    [
      3.4,
      640
    ],
    [
      3.9,
      600
    ],
    [
      4.6,
      580
    ],
    [
      5.2,
      600
    ],
    [
      5.9,
      640
    ],
    [
      6.5,
      700
    ],
    [
      7.0,
      760
    ],
    [
      7.4,
      800
    ],
    [
      8.0,
      760
    ],
    [
      8.7,
      700
    ],
    [
      9.3,
      660
    ],
    [
      10.0,
      640
    ]
  ],
  "places": [
    {
      "x": 4.6,
      "label": "River Nkam",
      "kind": "river"
    },
    {
      "x": 7.4,
      "label": "Hill 800",
      "kind": "summit"
    },
    {
      "x": 2.9,
      "label": "Village",
      "kind": "village"
    }
  ],
  "show": {
    "slopes": true,
    "points": true
  },
  "location": "Map at 1:50 000",
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 1,
  "level_name": "topographic profile",
  "inputs": [
    "profile"
  ],
  "missing": [
    "the contacts crossed by the line with their dips ('units' and 'contacts'), or a geological map ('map') with dip measurements, to draw the geological section"
  ],
  "length": 10.0,
  "distance_unit": "cm on the map",
  "length_m": 5000.0,
  "azimuth": 120.0,
  "direction": "WNW to ESE",
  "topography": {
    "points": 18,
    "min_elevation": 580.0,
    "min_at": 4.6,
    "max_elevation": 800.0,
    "max_at": 7.4,
    "relief": 220.0,
    "elevation_unit": "m",
    "start_elevation": 620.0,
    "end_elevation": 640.0,
    "true_length": 10.091,
    "mean_slope_percent": 12.4,
    "overall_gradient_percent": 0.4,
    "steepest_slope_percent": 24.0,
    "steepest_slope_degrees": 13.5,
    "steepest_between": [
      6.5,
      7.0
    ],
    "total_climb": 320.0,
    "total_descent": 300.0,
    "segments": [
      {
        "from": 0.0,
        "to": 0.6,
        "slope_percent": 6.7
      },
      {
        "from": 0.6,
        "to": 1.2,
        "slope_percent": 13.3
      },
      {
        "from": 1.2,
        "to": 1.7,
        "slope_percent": 16.0
      },
      {
        "from": 1.7,
        "to": 2.3,
        "slope_percent": -6.7
      },
      {
        "from": 2.3,
        "to": 2.9,
        "slope_percent": -13.3
      },
      {
        "from": 2.9,
        "to": 3.4,
        "slope_percent": -8.0
      },
      {
        "from": 3.4,
        "to": 3.9,
        "slope_percent": -16.0
      },
      {
        "from": 3.9,
        "to": 4.6,
        "slope_percent": -5.7
      },
      {
        "from": 4.6,
        "to": 5.2,
        "slope_percent": 6.7
      },
      {
        "from": 5.2,
        "to": 5.9,
        "slope_percent": 11.4
      },
      {
        "from": 5.9,
        "to": 6.5,
        "slope_percent": 20.0
      },
      {
        "from": 6.5,
        "to": 7.0,
        "slope_percent": 24.0
      },
      {
        "from": 7.0,
        "to": 7.4,
        "slope_percent": 20.0
      },
      {
        "from": 7.4,
        "to": 8.0,
        "slope_percent": -13.3
      },
      {
        "from": 8.0,
        "to": 8.7,
        "slope_percent": -17.1
      },
      {
        "from": 8.7,
        "to": 9.3,
        "slope_percent": -13.3
      },
      {
        "from": 9.3,
        "to": 10.0,
        "slope_percent": -5.7
      }
    ]
  },
  "vertical_exaggeration": 5.0,
  "horizontal_scale": "1:50 000",
  "vertical_scale": "1:10 000",
  "bottom": 500.0
}
```

</details>

## Unconformity pluton dyke

![cross_section / unconformity_pluton_dyke](unconformity_pluton_dyke.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Angular unconformity, pluton and dyke",
  "distance_unit": "km",
  "azimuth": "N60E",
  "profile": [
    [
      0,
      820
    ],
    [
      0.5,
      860
    ],
    [
      1.0,
      930
    ],
    [
      1.5,
      1010
    ],
    [
      2.0,
      1060
    ],
    [
      2.5,
      1040
    ],
    [
      3.0,
      980
    ],
    [
      3.5,
      960
    ],
    [
      4.0,
      990
    ],
    [
      4.5,
      1050
    ],
    [
      5.0,
      1080
    ]
  ],
  "units": [
    {
      "name": "P1",
      "lithology": "schist",
      "label": "Micaschists",
      "age": "Precambrian"
    },
    {
      "name": "P2",
      "lithology": "quartzite",
      "label": "Quartzites",
      "age": "Cambrian"
    },
    {
      "name": "P3",
      "lithology": "slate",
      "label": "Slates",
      "age": "Ordovician"
    },
    {
      "name": "K1",
      "lithology": "conglomerate",
      "label": "Basal conglomerate",
      "age": "Cretaceous",
      "unconformity": true,
      "thickness": 40
    },
    {
      "name": "K2",
      "lithology": "sandstone",
      "label": "Sandstones",
      "age": "Cretaceous"
    },
    {
      "name": "G",
      "lithology": "granite",
      "label": "Granite pluton"
    },
    {
      "name": "D",
      "lithology": "basalt",
      "label": "Dolerite dyke"
    }
  ],
  "contacts": [
    {
      "x": 0.6,
      "base_of": "P3",
      "dip": 50,
      "dip_direction": 240
    },
    {
      "x": 1.2,
      "base_of": "P2",
      "dip": 50,
      "dip_direction": 240
    },
    {
      "x": 1.85,
      "base_of": "K2",
      "dip": 3,
      "dip_direction": 60
    },
    {
      "x": 4.3,
      "base_of": "K2",
      "dip": 3,
      "dip_direction": 60
    }
  ],
  "bodies": [
    {
      "unit": "G",
      "points": [
        [
          2.8,
          500
        ],
        [
          3.1,
          650
        ],
        [
          3.5,
          760
        ],
        [
          3.9,
          800
        ],
        [
          4.3,
          700
        ],
        [
          4.6,
          560
        ],
        [
          4.8,
          450
        ],
        [
          2.7,
          450
        ]
      ]
    }
  ],
  "dykes": [
    {
      "x": 1.0,
      "width": 0.04,
      "unit": "D",
      "dip": 80,
      "dip_direction": 60
    }
  ],
  "wells": [
    {
      "x": 3.2,
      "label": "W1",
      "depth": 600
    }
  ],
  "bottom": 400
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 2,
  "level_name": "geological cross-section",
  "inputs": [
    "profile",
    "contacts"
  ],
  "missing": [
    "the line on a vector geological map ('line' and 'map'), to find the contacts automatically"
  ],
  "length": 5.0,
  "distance_unit": "km",
  "length_m": 5000.0,
  "azimuth": 60.0,
  "direction": "WSW to ENE",
  "topography": {
    "points": 11,
    "min_elevation": 820.0,
    "min_at": 0.0,
    "max_elevation": 1080.0,
    "max_at": 5.0,
    "relief": 260.0,
    "elevation_unit": "m",
    "start_elevation": 820.0,
    "end_elevation": 1080.0,
    "true_length": 5.025,
    "mean_slope_percent": 9.2,
    "overall_gradient_percent": 5.2,
    "steepest_slope_percent": 16.0,
    "steepest_slope_degrees": 9.1,
    "steepest_between": [
      1.0,
      1.5
    ],
    "total_climb": 360.0,
    "total_descent": 100.0,
    "segments": [
      {
        "from": 0.0,
        "to": 0.5,
        "slope_percent": 8.0
      },
      {
        "from": 0.5,
        "to": 1.0,
        "slope_percent": 14.0
      },
      {
        "from": 1.0,
        "to": 1.5,
        "slope_percent": 16.0
      },
      {
        "from": 1.5,
        "to": 2.0,
        "slope_percent": 10.0
      },
      {
        "from": 2.0,
        "to": 2.5,
        "slope_percent": -4.0
      },
      {
        "from": 2.5,
        "to": 3.0,
        "slope_percent": -12.0
      },
      {
        "from": 3.0,
        "to": 3.5,
        "slope_percent": -4.0
      },
      {
        "from": 3.5,
        "to": 4.0,
        "slope_percent": 6.0
      },
      {
        "from": 4.0,
        "to": 4.5,
        "slope_percent": 12.0
      },
      {
        "from": 4.5,
        "to": 5.0,
        "slope_percent": 6.0
      }
    ]
  },
  "vertical_exaggeration": 2.0,
  "horizontal_scale": "1:40 000",
  "vertical_scale": "1:20 000",
  "bottom": 400.0,
  "outcrops": [
    {
      "unit": "P3",
      "from": 0.0,
      "to": 0.594,
      "width": 0.594
    },
    {
      "unit": "P2",
      "from": 0.594,
      "to": 1.195,
      "width": 0.601
    },
    {
      "unit": "P1",
      "from": 1.195,
      "to": 1.581,
      "width": 0.386
    },
    {
      "unit": "K1",
      "from": 1.581,
      "to": 1.845,
      "width": 0.265
    },
    {
      "unit": "K2",
      "from": 1.845,
      "to": 2.582,
      "width": 0.737
    },
    {
      "unit": "K1",
      "from": 2.582,
      "to": 2.89,
      "width": 0.308
    },
    {
      "unit": "P1",
      "from": 2.89,
      "to": 4.049,
      "width": 1.159
    },
    {
      "unit": "K1",
      "from": 4.049,
      "to": 4.299,
      "width": 0.25
    },
    {
      "unit": "K2",
      "from": 4.299,
      "to": 5.0,
      "width": 0.701
    }
  ],
  "contacts": [
    {
      "at": 0.6,
      "base_of": "P3",
      "elevation": 874.0,
      "dip": 50.0,
      "apparent_dip": 50.0,
      "dips_toward": "A",
      "source": "spec"
    },
    {
      "at": 1.2,
      "base_of": "P2",
      "elevation": 962.0,
      "dip": 50.0,
      "apparent_dip": 50.0,
      "dips_toward": "A",
      "source": "spec"
    },
    {
      "at": 1.85,
      "base_of": "K2",
      "elevation": 1045.0,
      "dip": 3.0,
      "apparent_dip": 3.0,
      "dips_toward": "A'",
      "source": "spec"
    },
    {
      "at": 4.3,
      "base_of": "K2",
      "elevation": 1026.0,
      "dip": 3.0,
      "apparent_dip": 3.0,
      "dips_toward": "A'",
      "source": "spec"
    }
  ],
  "wells": [
    {
      "label": "W1",
      "at": 3.2,
      "collar_elevation": 972.0,
      "tops": [
        {
          "depth": 294.5,
          "elevation": 677.5,
          "top_of": "G"
        },
        {
          "depth": 522.0,
          "elevation": 450.0,
          "base_of": "G"
        }
      ]
    }
  ],
  "thicknesses": [
    {
      "unit": "P2",
      "measured": 403.1,
      "given": null,
      "from_contacts": 1
    }
  ],
  "units_in_section": [
    "P1",
    "P2",
    "P3",
    "K1",
    "K2"
  ],
  "units_not_in_section": [
    "G",
    "D"
  ],
  "unconformities": [
    "base of K1"
  ],
  "warnings": [
    "the vertical scale is exaggerated 2 times: dips look steeper than they are"
  ]
}
```

</details>
