# stratigraphic_log

Sedimentary logs and stratigraphic columns: layers from the base with lithology patterns (USGS or francophone), grain-size widths, contacts, structures, fossils, the time scale and units in the margin, curves, trends and an automatic legend

[All the tools](../README.md) · [Guide of `stratigraphic_log`](../../../src/rockcompass/tools/stratigraphic_log/guide.md)

[Carbonate well french](#carbonate-well-french) · [Complete](#complete) · [Deltaic coarsening upward](#deltaic-coarsening-upward) · [Field log unconformities](#field-log-unconformities) · [Fluvial fining upward](#fluvial-fining-upward) · [Lithology catalogue french](#lithology-catalogue-french) · [Lithology catalogue usgs](#lithology-catalogue-usgs) · [Statement draw the log](#statement-draw-the-log) · [Statement interpret](#statement-interpret) · [Stratigraphic column](#stratigraphic-column) · [Volcanic sequence paleosols](#volcanic-sequence-paleosols)

## Carbonate well french

![stratigraphic_log / carbonate_well_french](carbonate_well_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Well DB-2, composite log",
  "location": "Offshore carbonate platform (synthetic data)",
  "order": "top_down",
  "axis": "depth",
  "origin": 1200,
  "symbols": "french",
  "language": "fr",
  "layers": [
    {
      "thickness": 12,
      "lithology": "marl",
      "grain": "lime_mudstone",
      "series": "Miocene",
      "stage": "Burdigalian",
      "facies": "F1",
      "environment": "Basin",
      "description": "Grey marl with planktonic foraminifera",
      "fossils": [
        "foraminifera"
      ]
    },
    {
      "thickness": 8,
      "lithology": "limestone",
      "secondary": "chert",
      "mix": "nodules",
      "grain": "wackestone",
      "series": "Miocene",
      "stage": "Aquitanian",
      "facies": "F2",
      "environment": "Slope",
      "description": "Limestone with chert nodules",
      "base_contact": "gradational"
    },
    {
      "thickness": 10,
      "lithology": "bioclastic_limestone",
      "grain": "packstone",
      "grain_top": "wackestone",
      "series": "Oligocene",
      "stage": "Chattian",
      "facies": "F3",
      "environment": "Outer platform",
      "description": "Bioclastic packstone, fining up",
      "fossils": [
        "nummulite",
        "echinoid"
      ],
      "structures": [
        "bioturbation"
      ],
      "base_contact": "unconformity",
      "age_base": 28.1,
      "age_top": 23.0
    },
    {
      "thickness": 9,
      "lithology": "oolitic_limestone",
      "grain": "grainstone",
      "series": "Oligocene",
      "stage": "Rupelian",
      "facies": "F4",
      "environment": "Oolitic shoal",
      "structures": [
        "cross_bedding",
        "herringbone"
      ],
      "description": "Oolitic grainstone with cross-bedding",
      "age_base": 33.9
    },
    {
      "thickness": 6,
      "lithology": "reef_limestone",
      "grain": "boundstone",
      "series": "Eocene",
      "stage": "Priabonian",
      "facies": "F5",
      "environment": "Reef",
      "fossils": [
        "colonial_coral",
        "algae"
      ],
      "description": "Coral boundstone",
      "base_contact": "fault"
    },
    {
      "thickness": 5,
      "lithology": "dolomite",
      "secondary": "anhydrite",
      "mix": "lenses",
      "ratio": 0.4,
      "grain": "crystalline",
      "series": "Eocene",
      "stage": "Bartonian",
      "facies": "F6",
      "environment": "Sabkha",
      "structures": [
        "fenestrae",
        "stylolites"
      ],
      "description": "Dolomite with anhydrite lenses",
      "base_contact": "uncertain"
    },
    {
      "thickness": 4,
      "lithology": "covered",
      "description": "No core"
    }
  ],
  "curves": [
    {
      "name": "GR",
      "unit": "API",
      "fill": true,
      "points": [
        [
          0,
          20
        ],
        [
          4,
          25
        ],
        [
          8,
          40
        ],
        [
          9,
          30
        ],
        [
          13,
          22
        ],
        [
          18,
          18
        ],
        [
          22,
          30
        ],
        [
          26,
          25
        ],
        [
          30,
          45
        ],
        [
          34,
          60
        ],
        [
          38,
          70
        ],
        [
          42,
          75
        ],
        [
          46,
          80
        ],
        [
          50,
          85
        ],
        [
          54,
          95
        ]
      ]
    },
    {
      "name": "d13C",
      "unit": "permil",
      "style": "line_points",
      "points": [
        [
          5,
          1.2
        ],
        [
          12,
          1.8
        ],
        [
          20,
          2.1
        ],
        [
          28,
          2.6
        ],
        [
          36,
          1.9
        ],
        [
          44,
          1.1
        ],
        [
          50,
          0.8
        ]
      ]
    }
  ],
  "marks": [
    {
      "height": 30,
      "label": "C-12",
      "kind": "sample"
    },
    {
      "height": 15,
      "kind": "photo",
      "label": "P3"
    }
  ],
  "trends": [
    {
      "base": 0,
      "top": 15,
      "kind": "shallowing"
    },
    {
      "base": 15,
      "top": 54,
      "kind": "deepening",
      "label": "T-R cycle"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 54.0,
  "unit": "m",
  "beds": 7,
  "scale": "0.296 cm per m on average",
  "scale_label": "depth",
  "base_value": 1254.0,
  "top_value": 1200.0,
  "lithologies": {
    "marl": {
      "thickness": 12.0,
      "percent_of_section": 22.2
    },
    "bioclastic_limestone": {
      "thickness": 10.0,
      "percent_of_section": 18.5
    },
    "oolitic_limestone": {
      "thickness": 9.0,
      "percent_of_section": 16.7
    },
    "limestone": {
      "thickness": 8.0,
      "percent_of_section": 14.8
    },
    "reef_limestone": {
      "thickness": 6.0,
      "percent_of_section": 11.1
    },
    "dolomite": {
      "thickness": 5.0,
      "percent_of_section": 9.3
    },
    "covered": {
      "thickness": 4.0,
      "percent_of_section": 7.4
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 1254.0,
      "top": 1250.0,
      "thickness": 4.0,
      "lithology": "covered"
    },
    {
      "bed": 2,
      "base": 1250.0,
      "top": 1245.0,
      "thickness": 5.0,
      "lithology": "dolomite",
      "secondary": "anhydrite (lenses)",
      "grain": "crystalline",
      "base_contact": "uncertain"
    },
    {
      "bed": 3,
      "base": 1245.0,
      "top": 1239.0,
      "thickness": 6.0,
      "lithology": "reef_limestone",
      "grain": "boundstone",
      "base_contact": "fault"
    },
    {
      "bed": 4,
      "base": 1239.0,
      "top": 1230.0,
      "thickness": 9.0,
      "lithology": "oolitic_limestone",
      "grain": "grainstone"
    },
    {
      "bed": 5,
      "base": 1230.0,
      "top": 1220.0,
      "thickness": 10.0,
      "lithology": "bioclastic_limestone",
      "grain": "packstone to wackestone",
      "grading": "fining upward",
      "base_contact": "unconformity"
    },
    {
      "bed": 6,
      "base": 1220.0,
      "top": 1212.0,
      "thickness": 8.0,
      "lithology": "limestone",
      "secondary": "chert (nodules)",
      "grain": "wackestone",
      "base_contact": "gradational"
    },
    {
      "bed": 7,
      "base": 1212.0,
      "top": 1200.0,
      "thickness": 12.0,
      "lithology": "marl",
      "grain": "lime_mudstone"
    }
  ],
  "covered_thickness": 4.0,
  "exposed_percent": 92.6,
  "carbonate_percent": 92.6,
  "surfaces": [
    {
      "height": 1245.0,
      "contact": "fault",
      "above_bed": 2
    },
    {
      "height": 1230.0,
      "contact": "unconformity",
      "above_bed": 4
    }
  ],
  "graded_beds": [
    {
      "bed": 5,
      "trend": "fining upward"
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        3,
        7
      ],
      "base": 1245.0,
      "top": 1200.0,
      "trend": "fining upward"
    }
  ],
  "series": [
    {
      "name": "Eocene",
      "base": 1250.0,
      "top": 1239.0,
      "thickness": 11.0
    },
    {
      "name": "Oligocene",
      "base": 1239.0,
      "top": 1220.0,
      "thickness": 19.0
    },
    {
      "name": "Miocene",
      "base": 1220.0,
      "top": 1200.0,
      "thickness": 20.0
    }
  ],
  "stages": [
    {
      "name": "Bartonian",
      "base": 1250.0,
      "top": 1245.0,
      "thickness": 5.0
    },
    {
      "name": "Priabonian",
      "base": 1245.0,
      "top": 1239.0,
      "thickness": 6.0
    },
    {
      "name": "Rupelian",
      "base": 1239.0,
      "top": 1230.0,
      "thickness": 9.0
    },
    {
      "name": "Chattian",
      "base": 1230.0,
      "top": 1220.0,
      "thickness": 10.0
    },
    {
      "name": "Aquitanian",
      "base": 1220.0,
      "top": 1212.0,
      "thickness": 8.0
    },
    {
      "name": "Burdigalian",
      "base": 1212.0,
      "top": 1200.0,
      "thickness": 12.0
    }
  ],
  "facies": [
    {
      "name": "F6",
      "base": 1250.0,
      "top": 1245.0,
      "thickness": 5.0
    },
    {
      "name": "F5",
      "base": 1245.0,
      "top": 1239.0,
      "thickness": 6.0
    },
    {
      "name": "F4",
      "base": 1239.0,
      "top": 1230.0,
      "thickness": 9.0
    },
    {
      "name": "F3",
      "base": 1230.0,
      "top": 1220.0,
      "thickness": 10.0
    },
    {
      "name": "F2",
      "base": 1220.0,
      "top": 1212.0,
      "thickness": 8.0
    },
    {
      "name": "F1",
      "base": 1212.0,
      "top": 1200.0,
      "thickness": 12.0
    }
  ],
  "environments": [
    {
      "name": "Sabkha",
      "base": 1250.0,
      "top": 1245.0,
      "thickness": 5.0
    },
    {
      "name": "Reef",
      "base": 1245.0,
      "top": 1239.0,
      "thickness": 6.0
    },
    {
      "name": "Oolitic shoal",
      "base": 1239.0,
      "top": 1230.0,
      "thickness": 9.0
    },
    {
      "name": "Outer platform",
      "base": 1230.0,
      "top": 1220.0,
      "thickness": 10.0
    },
    {
      "name": "Slope",
      "base": 1220.0,
      "top": 1212.0,
      "thickness": 8.0
    },
    {
      "name": "Basin",
      "base": 1212.0,
      "top": 1200.0,
      "thickness": 12.0
    }
  ],
  "sedimentation_rates": [
    {
      "from": 1239.0,
      "to": 1230.0,
      "thickness": 9.0,
      "duration_myr": 5.8,
      "rate_per_myr": 1.552,
      "rate_unit": "m/Myr"
    },
    {
      "from": 1230.0,
      "to": 1220.0,
      "thickness": 10.0,
      "duration_myr": 5.1,
      "rate_per_myr": 1.961,
      "rate_unit": "m/Myr"
    }
  ],
  "marks": [
    {
      "height": 1224.0,
      "kind": "sample",
      "label": "C-12"
    },
    {
      "height": 1239.0,
      "kind": "photo",
      "label": "P3"
    }
  ]
}
```

</details>

## Complete

![stratigraphic_log / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Synthetic stratigraphic column of a rift basin",
  "location": "Formation thicknesses in metres (teaching example)",
  "layers": [
    {
      "thickness": 300,
      "lithology": "basement",
      "mix": "mixed",
      "name": "Basement",
      "system": "Precambrian"
    },
    {
      "thickness": 450,
      "lithology": "conglomerate",
      "secondary": "sandstone",
      "mix": "interbedded",
      "beds": 6,
      "base_contact": "unconformity",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "formation": "Lower Clastics",
      "age_base": 130
    },
    {
      "thickness": 250,
      "lithology": "halite",
      "secondary": "anhydrite",
      "mix": "interbedded",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "formation": "Salt",
      "age_top": 112
    },
    {
      "thickness": 600,
      "lithology": "limestone",
      "secondary": "marl",
      "mix": "interbedded",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "formation": "Platform"
    },
    {
      "thickness": 0,
      "lithology": "covered",
      "mix": "mixed",
      "age_base": 66,
      "age_top": 56,
      "hiatus": true,
      "label": "Paleocene missing"
    },
    {
      "thickness": 500,
      "lithology": "shale",
      "base_contact": "unconformity",
      "system": "Paleogene",
      "series": "Eocene",
      "formation": "Marine Shales",
      "age_base": 56
    },
    {
      "thickness": 350,
      "lithology": "sandstone",
      "system": "Neogene",
      "series": "Miocene",
      "formation": "Deltaic Sands"
    },
    {
      "thickness": 150,
      "lithology": "sand",
      "system": "Quaternary",
      "formation": "Recent"
    }
  ],
  "order": "bottom_up",
  "unit": "m",
  "axis": "height",
  "origin": 0,
  "symbols": "usgs",
  "colors": true,
  "language": "en",
  "grain_scale": "none",
  "statement": false,
  "height": 16,
  "column_width": 3,
  "description_width": 5.5,
  "curve_width": 2.6,
  "min_thickness": 0.12,
  "show": {
    "chronostratigraphy": true,
    "lithostratigraphy": true,
    "axis": true,
    "grain_axis": true,
    "structures": false,
    "description": false,
    "facies": true,
    "environment": true,
    "legend": true,
    "names": true,
    "headers": true,
    "thickness": false,
    "color": true,
    "ages": true
  },
  "style": {
    "limestone": {
      "fill": "cyan!35"
    },
    "sandstone": {
      "fill": "yellow!50"
    },
    "shale": {
      "fill": "green!25"
    },
    "basement": {
      "fill": "red!25"
    },
    "unconformity": {
      "color": "red!80!black",
      "width": 1.8
    },
    "outline": {
      "width": 1.4
    },
    "ages": {
      "color": "blue!80!black"
    },
    "formation": {
      "fill": "gray!8"
    },
    "headers": {
      "bold": true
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
  "total_thickness": 2600.0,
  "unit": "m",
  "beds": 7,
  "scale": "0.00615 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 2600.0,
  "lithologies": {
    "sandstone": {
      "thickness": 575.0,
      "percent_of_section": 22.1
    },
    "shale": {
      "thickness": 500.0,
      "percent_of_section": 19.2
    },
    "basement": {
      "thickness": 300.0,
      "percent_of_section": 11.5
    },
    "limestone": {
      "thickness": 300.0,
      "percent_of_section": 11.5
    },
    "marl": {
      "thickness": 300.0,
      "percent_of_section": 11.5
    },
    "conglomerate": {
      "thickness": 225.0,
      "percent_of_section": 8.7
    },
    "sand": {
      "thickness": 150.0,
      "percent_of_section": 5.8
    },
    "halite": {
      "thickness": 125.0,
      "percent_of_section": 4.8
    },
    "anhydrite": {
      "thickness": 125.0,
      "percent_of_section": 4.8
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 300.0,
      "thickness": 300.0,
      "lithology": "basement",
      "name": "Basement"
    },
    {
      "bed": 2,
      "base": 300.0,
      "top": 750.0,
      "thickness": 450.0,
      "lithology": "conglomerate",
      "secondary": "sandstone (interbedded)",
      "base_contact": "unconformity"
    },
    {
      "bed": 3,
      "base": 750.0,
      "top": 1000.0,
      "thickness": 250.0,
      "lithology": "halite",
      "secondary": "anhydrite (interbedded)"
    },
    {
      "bed": 4,
      "base": 1000.0,
      "top": 1600.0,
      "thickness": 600.0,
      "lithology": "limestone",
      "secondary": "marl (interbedded)"
    },
    {
      "bed": 5,
      "base": 1600.0,
      "top": 2100.0,
      "thickness": 500.0,
      "lithology": "shale",
      "base_contact": "unconformity"
    },
    {
      "bed": 6,
      "base": 2100.0,
      "top": 2450.0,
      "thickness": 350.0,
      "lithology": "sandstone"
    },
    {
      "bed": 7,
      "base": 2450.0,
      "top": 2600.0,
      "thickness": 150.0,
      "lithology": "sand"
    }
  ],
  "sand_percent_of_clastics": 65.5,
  "sand_to_shale_ratio": 1.9,
  "carbonate_percent": 23.1,
  "surfaces": [
    {
      "height": 300.0,
      "contact": "unconformity",
      "above_bed": 1
    },
    {
      "height": 1600.0,
      "contact": "unconformity",
      "above_bed": 4
    }
  ],
  "hiatuses": [
    {
      "height": 1600.0,
      "between_beds": [
        4,
        5
      ],
      "label": "Paleocene missing",
      "missing_time_myr": 10.0
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        1,
        3
      ],
      "base": 0.0,
      "top": 1000.0,
      "trend": "fining upward"
    }
  ],
  "systems": [
    {
      "name": "Precambrian",
      "base": 0.0,
      "top": 300.0,
      "thickness": 300.0
    },
    {
      "name": "Cretaceous",
      "base": 300.0,
      "top": 1600.0,
      "thickness": 1300.0
    },
    {
      "name": "Paleogene",
      "base": 1600.0,
      "top": 2100.0,
      "thickness": 500.0
    },
    {
      "name": "Neogene",
      "base": 2100.0,
      "top": 2450.0,
      "thickness": 350.0
    },
    {
      "name": "Quaternary",
      "base": 2450.0,
      "top": 2600.0,
      "thickness": 150.0
    }
  ],
  "series": [
    {
      "name": "Lower Cretaceous",
      "base": 300.0,
      "top": 1000.0,
      "thickness": 700.0
    },
    {
      "name": "Upper Cretaceous",
      "base": 1000.0,
      "top": 1600.0,
      "thickness": 600.0
    },
    {
      "name": "Eocene",
      "base": 1600.0,
      "top": 2100.0,
      "thickness": 500.0
    },
    {
      "name": "Miocene",
      "base": 2100.0,
      "top": 2450.0,
      "thickness": 350.0
    }
  ],
  "formations": [
    {
      "name": "Lower Clastics",
      "base": 300.0,
      "top": 750.0,
      "thickness": 450.0
    },
    {
      "name": "Salt",
      "base": 750.0,
      "top": 1000.0,
      "thickness": 250.0
    },
    {
      "name": "Platform",
      "base": 1000.0,
      "top": 1600.0,
      "thickness": 600.0
    },
    {
      "name": "Marine Shales",
      "base": 1600.0,
      "top": 2100.0,
      "thickness": 500.0
    },
    {
      "name": "Deltaic Sands",
      "base": 2100.0,
      "top": 2450.0,
      "thickness": 350.0
    },
    {
      "name": "Recent",
      "base": 2450.0,
      "top": 2600.0,
      "thickness": 150.0
    }
  ],
  "sedimentation_rates": [
    {
      "from": 300.0,
      "to": 1000.0,
      "thickness": 700.0,
      "duration_myr": 18.0,
      "rate_per_myr": 38.889,
      "rate_unit": "m/Myr"
    },
    {
      "from": 1000.0,
      "to": 1600.0,
      "thickness": 600.0,
      "duration_myr": 56.0,
      "rate_per_myr": 10.714,
      "rate_unit": "m/Myr"
    }
  ]
}
```

</details>

## Deltaic coarsening upward

![stratigraphic_log / deltaic_coarsening_upward](deltaic_coarsening_upward.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Prograding delta, two parasequences",
  "location": "Deltaic wedge (synthetic data)",
  "layers": [
    {
      "thickness": 6,
      "lithology": "shale",
      "grain": "clay",
      "fossils": [
        "foraminifera",
        "bivalve"
      ],
      "structures": [
        "planar_lamination"
      ],
      "facies": "Prodelta",
      "environment": "Offshore",
      "description": "Grey prodelta shale"
    },
    {
      "thickness": 4,
      "lithology": "shale/siltstone",
      "beds": 8,
      "grain": "silt",
      "structures": [
        "bioturbation",
        "lenticular"
      ],
      "facies": "Distal front",
      "environment": "Delta front",
      "description": "Heterolithic shale and siltstone"
    },
    {
      "thickness": 5,
      "lithology": "sandstone",
      "grain": "very_fine",
      "grain_top": "medium",
      "structures": [
        "hummocky",
        "wave_ripples"
      ],
      "facies": "Proximal front",
      "environment": "Delta front",
      "description": "Coarsening-up sandstone with hummocks"
    },
    {
      "thickness": 3,
      "lithology": "sandstone",
      "grain": "medium",
      "grain_top": "coarse",
      "structures": [
        "trough_cross_bedding"
      ],
      "base_contact": "erosional",
      "facies": "Distributary channel",
      "environment": "Delta plain",
      "description": "Channel sandstone"
    },
    {
      "thickness": 1,
      "lithology": "coal",
      "facies": "Swamp",
      "environment": "Delta plain",
      "description": "Coal, flooding surface on top"
    },
    {
      "thickness": 5,
      "lithology": "shale",
      "grain": "clay",
      "fossils": [
        "ammonite"
      ],
      "facies": "Prodelta",
      "environment": "Offshore",
      "base_contact": "sharp",
      "description": "Marine shale above the flooding surface"
    },
    {
      "thickness": 6,
      "lithology": "siltstone",
      "grain": "silt",
      "grain_top": "fine",
      "structures": [
        "bioturbation",
        "flaser"
      ],
      "facies": "Distal front",
      "environment": "Delta front",
      "description": "Silty to sandy heterolithics"
    }
  ],
  "curves": [
    {
      "name": "GR",
      "unit": "API",
      "fill": true,
      "reverse": false,
      "points": [
        [
          0,
          110
        ],
        [
          3,
          115
        ],
        [
          6,
          105
        ],
        [
          8,
          95
        ],
        [
          10,
          85
        ],
        [
          12,
          65
        ],
        [
          14,
          50
        ],
        [
          16,
          40
        ],
        [
          18,
          35
        ],
        [
          19,
          30
        ],
        [
          20,
          120
        ],
        [
          22,
          118
        ],
        [
          24,
          110
        ],
        [
          26,
          90
        ],
        [
          28,
          75
        ],
        [
          30,
          68
        ]
      ]
    }
  ],
  "trends": [
    {
      "base": 0,
      "top": 19,
      "kind": "coarsening",
      "label": "Parasequence 1"
    },
    {
      "base": 20,
      "top": 30,
      "kind": "coarsening",
      "label": "Parasequence 2"
    },
    {
      "base": 0,
      "top": 20,
      "kind": "shallowing"
    }
  ],
  "marks": [
    {
      "height": 20,
      "label": "Flooding surface",
      "kind": "key_bed"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 30.0,
  "unit": "m",
  "beds": 7,
  "scale": "0.533 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 30.0,
  "lithologies": {
    "shale": {
      "thickness": 13.0,
      "percent_of_section": 43.3
    },
    "siltstone": {
      "thickness": 8.0,
      "percent_of_section": 26.7
    },
    "sandstone": {
      "thickness": 8.0,
      "percent_of_section": 26.7
    },
    "coal": {
      "thickness": 1.0,
      "percent_of_section": 3.3
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 6.0,
      "thickness": 6.0,
      "lithology": "shale",
      "grain": "clay"
    },
    {
      "bed": 2,
      "base": 6.0,
      "top": 10.0,
      "thickness": 4.0,
      "lithology": "shale",
      "secondary": "siltstone (interbedded)",
      "grain": "silt"
    },
    {
      "bed": 3,
      "base": 10.0,
      "top": 15.0,
      "thickness": 5.0,
      "lithology": "sandstone",
      "grain": "very_fine to medium",
      "grading": "coarsening upward"
    },
    {
      "bed": 4,
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0,
      "lithology": "sandstone",
      "grain": "medium to coarse",
      "grading": "coarsening upward",
      "base_contact": "erosional"
    },
    {
      "bed": 5,
      "base": 18.0,
      "top": 19.0,
      "thickness": 1.0,
      "lithology": "coal"
    },
    {
      "bed": 6,
      "base": 19.0,
      "top": 24.0,
      "thickness": 5.0,
      "lithology": "shale",
      "grain": "clay",
      "base_contact": "sharp"
    },
    {
      "bed": 7,
      "base": 24.0,
      "top": 30.0,
      "thickness": 6.0,
      "lithology": "siltstone",
      "grain": "silt to fine",
      "grading": "coarsening upward"
    }
  ],
  "sand_percent_of_clastics": 27.6,
  "sand_to_shale_ratio": 0.381,
  "surfaces": [
    {
      "height": 15.0,
      "contact": "erosional",
      "above_bed": 3
    }
  ],
  "graded_beds": [
    {
      "bed": 3,
      "trend": "coarsening upward"
    },
    {
      "bed": 4,
      "trend": "coarsening upward"
    },
    {
      "bed": 7,
      "trend": "coarsening upward"
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        1,
        4
      ],
      "base": 0.0,
      "top": 18.0,
      "trend": "coarsening upward"
    }
  ],
  "facies": [
    {
      "name": "Prodelta",
      "base": 0.0,
      "top": 6.0,
      "thickness": 6.0
    },
    {
      "name": "Distal front",
      "base": 6.0,
      "top": 10.0,
      "thickness": 4.0
    },
    {
      "name": "Proximal front",
      "base": 10.0,
      "top": 15.0,
      "thickness": 5.0
    },
    {
      "name": "Distributary channel",
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0
    },
    {
      "name": "Swamp",
      "base": 18.0,
      "top": 19.0,
      "thickness": 1.0
    },
    {
      "name": "Prodelta",
      "base": 19.0,
      "top": 24.0,
      "thickness": 5.0
    },
    {
      "name": "Distal front",
      "base": 24.0,
      "top": 30.0,
      "thickness": 6.0
    }
  ],
  "environments": [
    {
      "name": "Offshore",
      "base": 0.0,
      "top": 6.0,
      "thickness": 6.0
    },
    {
      "name": "Delta front",
      "base": 6.0,
      "top": 15.0,
      "thickness": 9.0
    },
    {
      "name": "Delta plain",
      "base": 15.0,
      "top": 19.0,
      "thickness": 4.0
    },
    {
      "name": "Offshore",
      "base": 19.0,
      "top": 24.0,
      "thickness": 5.0
    },
    {
      "name": "Delta front",
      "base": 24.0,
      "top": 30.0,
      "thickness": 6.0
    }
  ],
  "marks": [
    {
      "height": 20.0,
      "kind": "key_bed",
      "label": "Flooding surface"
    }
  ]
}
```

</details>

## Field log unconformities

![stratigraphic_log / field_log_unconformities](field_log_unconformities.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Field log, Mungo River section",
  "location": "Douala Basin, Cameroon (teaching example)",
  "layers": [
    {
      "thickness": 4,
      "lithology": "granite",
      "description": "Weathered granite basement",
      "system": "Precambrian"
    },
    {
      "hiatus": "Paleozoic to Lower Cretaceous missing"
    },
    {
      "thickness": 6,
      "lithology": "conglomerate",
      "grain": "pebble",
      "grain_top": "coarse",
      "base_contact": "unconformity",
      "structures": [
        "imbrication",
        "trough_cross_bedding"
      ],
      "description": "Polygenic conglomerate, rounded quartz pebbles, fining up into coarse sandstone",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "stage": "Albian",
      "formation": "Mundeck",
      "color": "reddish"
    },
    {
      "thickness": 5,
      "lithology": "sandstone",
      "grain": "medium",
      "structures": [
        "cross_bedding",
        "current_ripples"
      ],
      "fossils": [
        "wood"
      ],
      "description": "Cross-bedded medium sandstone with plant debris",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "stage": "Albian",
      "formation": "Mundeck"
    },
    {
      "thickness": 3,
      "lithology": "sandstone/shale",
      "grain": "fine",
      "beds": 6,
      "description": "Fine sandstone and shale alternations",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Cenomanian",
      "formation": "Logbaba",
      "base_contact": "erosional"
    },
    {
      "thickness": 4,
      "lithology": "shale",
      "grain": "clay",
      "fossils": [
        "ammonite",
        "bivalve"
      ],
      "structures": [
        "planar_lamination"
      ],
      "description": "Dark laminated shale with ammonites",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba"
    },
    {
      "thickness": 2.5,
      "lithology": "limestone+shale",
      "grain": "wackestone",
      "fossils": [
        "foraminifera"
      ],
      "description": "Argillaceous limestone",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba",
      "base_contact": "gradational"
    },
    {
      "thickness": 1,
      "lithology": "coal",
      "description": "Coal seam",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba"
    },
    {
      "thickness": 5,
      "lithology": "marl",
      "grain": "clay",
      "structures": [
        "bioturbation"
      ],
      "description": "Grey marl, bioturbated",
      "system": "Paleogene",
      "series": "Paleocene",
      "formation": "N'Kapa",
      "base_contact": "unconformity"
    }
  ],
  "marks": [
    {
      "height": 12,
      "label": "MG-1"
    },
    {
      "height": 20.5,
      "label": "MG-2",
      "kind": "fossil_bed"
    }
  ],
  "trends": [
    {
      "base": 4,
      "top": 15,
      "kind": "fining"
    },
    {
      "base": 15,
      "top": 24.5,
      "kind": "transgressive"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 30.5,
  "unit": "m",
  "beds": 8,
  "scale": "0.525 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 30.5,
  "lithologies": {
    "sandstone": {
      "thickness": 6.5,
      "percent_of_section": 21.3
    },
    "shale": {
      "thickness": 6.25,
      "percent_of_section": 20.5
    },
    "conglomerate": {
      "thickness": 6.0,
      "percent_of_section": 19.7
    },
    "marl": {
      "thickness": 5.0,
      "percent_of_section": 16.4
    },
    "granite": {
      "thickness": 4.0,
      "percent_of_section": 13.1
    },
    "limestone": {
      "thickness": 1.75,
      "percent_of_section": 5.7
    },
    "coal": {
      "thickness": 1.0,
      "percent_of_section": 3.3
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 4.0,
      "thickness": 4.0,
      "lithology": "granite"
    },
    {
      "bed": 2,
      "base": 4.0,
      "top": 10.0,
      "thickness": 6.0,
      "lithology": "conglomerate",
      "grain": "pebble to coarse",
      "grading": "fining upward",
      "base_contact": "unconformity"
    },
    {
      "bed": 3,
      "base": 10.0,
      "top": 15.0,
      "thickness": 5.0,
      "lithology": "sandstone",
      "grain": "medium"
    },
    {
      "bed": 4,
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0,
      "lithology": "sandstone",
      "secondary": "shale (interbedded)",
      "grain": "fine",
      "base_contact": "erosional"
    },
    {
      "bed": 5,
      "base": 18.0,
      "top": 22.0,
      "thickness": 4.0,
      "lithology": "shale",
      "grain": "clay"
    },
    {
      "bed": 6,
      "base": 22.0,
      "top": 24.5,
      "thickness": 2.5,
      "lithology": "limestone",
      "secondary": "shale (mixed)",
      "grain": "wackestone",
      "base_contact": "gradational"
    },
    {
      "bed": 7,
      "base": 24.5,
      "top": 25.5,
      "thickness": 1.0,
      "lithology": "coal"
    },
    {
      "bed": 8,
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0,
      "lithology": "marl",
      "grain": "clay",
      "base_contact": "unconformity"
    }
  ],
  "sand_percent_of_clastics": 66.7,
  "sand_to_shale_ratio": 2.0,
  "carbonate_percent": 22.1,
  "surfaces": [
    {
      "height": 4.0,
      "contact": "unconformity",
      "above_bed": 1
    },
    {
      "height": 15.0,
      "contact": "erosional",
      "above_bed": 3
    },
    {
      "height": 25.5,
      "contact": "unconformity",
      "above_bed": 7
    }
  ],
  "hiatuses": [
    {
      "height": 4.0,
      "between_beds": [
        1,
        2
      ],
      "label": "Paleozoic to Lower Cretaceous missing"
    }
  ],
  "graded_beds": [
    {
      "bed": 2,
      "trend": "fining upward"
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        1,
        5
      ],
      "base": 0.0,
      "top": 22.0,
      "trend": "fining upward"
    }
  ],
  "systems": [
    {
      "name": "Precambrian",
      "base": 0.0,
      "top": 4.0,
      "thickness": 4.0
    },
    {
      "name": "Cretaceous",
      "base": 4.0,
      "top": 25.5,
      "thickness": 21.5
    },
    {
      "name": "Paleogene",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "series": [
    {
      "name": "Lower Cretaceous",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Upper Cretaceous",
      "base": 15.0,
      "top": 25.5,
      "thickness": 10.5
    },
    {
      "name": "Paleocene",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "stages": [
    {
      "name": "Albian",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Cenomanian",
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0
    },
    {
      "name": "Turonian",
      "base": 18.0,
      "top": 25.5,
      "thickness": 7.5
    }
  ],
  "formations": [
    {
      "name": "Mundeck",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Logbaba",
      "base": 15.0,
      "top": 25.5,
      "thickness": 10.5
    },
    {
      "name": "N'Kapa",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "marks": [
    {
      "height": 12.0,
      "kind": "sample",
      "label": "MG-1"
    },
    {
      "height": 20.5,
      "kind": "fossil_bed",
      "label": "MG-2"
    }
  ]
}
```

</details>

## Fluvial fining upward

![stratigraphic_log / fluvial_fining_upward](fluvial_fining_upward.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Fluvial channel cycles",
  "location": "Braided to meandering river (synthetic data)",
  "unit": "m",
  "layers": [
    {
      "thickness": 1.2,
      "lithology": "conglomerate",
      "grain": "pebble",
      "grain_top": "granule",
      "base_contact": "erosional",
      "structures": [
        "imbrication",
        "mud_clasts"
      ],
      "description": "Channel lag, quartz pebbles and mud clasts",
      "name": "1"
    },
    {
      "thickness": 2.0,
      "lithology": "sandstone",
      "grain": "coarse",
      "grain_top": "medium",
      "structures": [
        "trough_cross_bedding"
      ],
      "description": "Trough cross-bedded sandstone",
      "name": "2"
    },
    {
      "thickness": 1.3,
      "lithology": "sandstone",
      "grain": "fine",
      "grain_top": "very_fine",
      "structures": [
        "current_ripples",
        "climbing_ripples"
      ],
      "description": "Rippled fine sandstone, point-bar top",
      "name": "3"
    },
    {
      "thickness": 2.5,
      "lithology": "mudstone",
      "grain": "clay",
      "structures": [
        "rootlets",
        "mud_cracks"
      ],
      "fossils": [
        "leaf"
      ],
      "description": "Red floodplain mudstone with roots",
      "name": "4"
    },
    {
      "thickness": 0.8,
      "lithology": "conglomerate",
      "grain": "granule",
      "base_contact": "erosional",
      "structures": [
        "mud_clasts"
      ],
      "description": "Second channel lag",
      "name": "5"
    },
    {
      "thickness": 1.8,
      "lithology": "sandstone",
      "grain": "medium",
      "grain_top": "fine",
      "structures": [
        "cross_bedding",
        "planar_lamination"
      ],
      "description": "Cross-bedded sandstone",
      "name": "6"
    },
    {
      "thickness": 1.0,
      "lithology": "siltstone/mudstone",
      "beds": 5,
      "grain": "silt",
      "structures": [
        "wavy_bedding"
      ],
      "description": "Levee silts and muds",
      "name": "7"
    },
    {
      "thickness": 2.2,
      "lithology": "mudstone",
      "secondary": "coal",
      "mix": "lenses",
      "ratio": 0.2,
      "grain": "clay",
      "fossils": [
        "plant"
      ],
      "structures": [
        "rootlets"
      ],
      "description": "Swamp mudstone with coaly lenses",
      "name": "8"
    }
  ],
  "trends": [
    {
      "base": 0,
      "top": 7,
      "kind": "fining",
      "label": "Cycle 1"
    },
    {
      "base": 7,
      "top": 12.8,
      "kind": "fining",
      "label": "Cycle 2"
    }
  ],
  "marks": [
    {
      "height": 2.1,
      "label": "palaeocurrent 045",
      "kind": "note"
    },
    {
      "height": 9.5,
      "label": "S-4",
      "kind": "sample"
    }
  ],
  "show": {
    "thickness": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 12.8,
  "unit": "m",
  "beds": 8,
  "scale": "1.25 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 12.8,
  "lithologies": {
    "mudstone": {
      "thickness": 5.2,
      "percent_of_section": 40.6
    },
    "sandstone": {
      "thickness": 5.1,
      "percent_of_section": 39.8
    },
    "conglomerate": {
      "thickness": 2.0,
      "percent_of_section": 15.6
    },
    "siltstone": {
      "thickness": 0.5,
      "percent_of_section": 3.9
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 1.2,
      "thickness": 1.2,
      "lithology": "conglomerate",
      "grain": "pebble to granule",
      "grading": "fining upward",
      "base_contact": "erosional",
      "name": "1"
    },
    {
      "bed": 2,
      "base": 1.2,
      "top": 3.2,
      "thickness": 2.0,
      "lithology": "sandstone",
      "grain": "coarse to medium",
      "grading": "fining upward",
      "name": "2"
    },
    {
      "bed": 3,
      "base": 3.2,
      "top": 4.5,
      "thickness": 1.3,
      "lithology": "sandstone",
      "grain": "fine to very_fine",
      "grading": "fining upward",
      "name": "3"
    },
    {
      "bed": 4,
      "base": 4.5,
      "top": 7.0,
      "thickness": 2.5,
      "lithology": "mudstone",
      "grain": "clay",
      "name": "4"
    },
    {
      "bed": 5,
      "base": 7.0,
      "top": 7.8,
      "thickness": 0.8,
      "lithology": "conglomerate",
      "grain": "granule",
      "base_contact": "erosional",
      "name": "5"
    },
    {
      "bed": 6,
      "base": 7.8,
      "top": 9.6,
      "thickness": 1.8,
      "lithology": "sandstone",
      "grain": "medium to fine",
      "grading": "fining upward",
      "name": "6"
    },
    {
      "bed": 7,
      "base": 9.6,
      "top": 10.6,
      "thickness": 1.0,
      "lithology": "siltstone",
      "secondary": "mudstone (interbedded)",
      "grain": "silt",
      "name": "7"
    },
    {
      "bed": 8,
      "base": 10.6,
      "top": 12.8,
      "thickness": 2.2,
      "lithology": "mudstone",
      "secondary": "coal (lenses)",
      "grain": "clay",
      "name": "8"
    }
  ],
  "sand_percent_of_clastics": 55.5,
  "sand_to_shale_ratio": 1.246,
  "surfaces": [
    {
      "height": 0.0,
      "contact": "erosional",
      "above_bed": 0
    },
    {
      "height": 7.0,
      "contact": "erosional",
      "above_bed": 4
    }
  ],
  "graded_beds": [
    {
      "bed": 1,
      "trend": "fining upward"
    },
    {
      "bed": 2,
      "trend": "fining upward"
    },
    {
      "bed": 3,
      "trend": "fining upward"
    },
    {
      "bed": 6,
      "trend": "fining upward"
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        1,
        4
      ],
      "base": 0.0,
      "top": 7.0,
      "trend": "fining upward"
    },
    {
      "beds": [
        5,
        8
      ],
      "base": 7.0,
      "top": 12.8,
      "trend": "fining upward"
    }
  ],
  "marks": [
    {
      "height": 2.1,
      "kind": "note",
      "label": "palaeocurrent 045"
    },
    {
      "height": 9.5,
      "kind": "sample",
      "label": "S-4"
    }
  ]
}
```

</details>

## Lithology catalogue french

![stratigraphic_log / lithology_catalogue_french](lithology_catalogue_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Lithology patterns",
  "layers": [
    {
      "thickness": 1,
      "lithology": "claystone",
      "description": "claystone"
    },
    {
      "thickness": 1,
      "lithology": "shale",
      "description": "shale"
    },
    {
      "thickness": 1,
      "lithology": "mudstone",
      "description": "mudstone"
    },
    {
      "thickness": 1,
      "lithology": "siltstone",
      "description": "siltstone"
    },
    {
      "thickness": 1,
      "lithology": "sandstone",
      "description": "sandstone"
    },
    {
      "thickness": 1,
      "lithology": "conglomerate",
      "description": "conglomerate"
    },
    {
      "thickness": 1,
      "lithology": "breccia",
      "description": "breccia"
    },
    {
      "thickness": 1,
      "lithology": "arkose",
      "description": "arkose"
    },
    {
      "thickness": 1,
      "lithology": "greywacke",
      "description": "greywacke"
    },
    {
      "thickness": 1,
      "lithology": "clay",
      "description": "clay"
    },
    {
      "thickness": 1,
      "lithology": "silt",
      "description": "silt"
    },
    {
      "thickness": 1,
      "lithology": "sand",
      "description": "sand"
    },
    {
      "thickness": 1,
      "lithology": "gravel",
      "description": "gravel"
    },
    {
      "thickness": 1,
      "lithology": "soil",
      "description": "soil"
    },
    {
      "thickness": 1,
      "lithology": "laterite",
      "description": "laterite"
    },
    {
      "thickness": 1,
      "lithology": "till",
      "description": "till"
    },
    {
      "thickness": 1,
      "lithology": "limestone",
      "description": "limestone"
    },
    {
      "thickness": 1,
      "lithology": "chalk",
      "description": "chalk"
    },
    {
      "thickness": 1,
      "lithology": "dolomite",
      "description": "dolomite"
    },
    {
      "thickness": 1,
      "lithology": "marl",
      "description": "marl"
    },
    {
      "thickness": 1,
      "lithology": "oolitic_limestone",
      "description": "oolitic limestone"
    },
    {
      "thickness": 1,
      "lithology": "bioclastic_limestone",
      "description": "bioclastic limestone"
    },
    {
      "thickness": 1,
      "lithology": "reef_limestone",
      "description": "reef limestone"
    },
    {
      "thickness": 1,
      "lithology": "travertine",
      "description": "travertine"
    },
    {
      "thickness": 1,
      "lithology": "gypsum",
      "description": "gypsum"
    },
    {
      "thickness": 1,
      "lithology": "anhydrite",
      "description": "anhydrite"
    },
    {
      "thickness": 1,
      "lithology": "halite",
      "description": "halite"
    },
    {
      "thickness": 1,
      "lithology": "chert",
      "description": "chert"
    },
    {
      "thickness": 1,
      "lithology": "ironstone",
      "description": "ironstone"
    },
    {
      "thickness": 1,
      "lithology": "phosphorite",
      "description": "phosphorite"
    },
    {
      "thickness": 1,
      "lithology": "coal",
      "description": "coal"
    },
    {
      "thickness": 1,
      "lithology": "lignite",
      "description": "lignite"
    },
    {
      "thickness": 1,
      "lithology": "black_shale",
      "description": "black shale"
    },
    {
      "thickness": 1,
      "lithology": "tuff",
      "description": "tuff"
    },
    {
      "thickness": 1,
      "lithology": "basalt",
      "description": "basalt"
    },
    {
      "thickness": 1,
      "lithology": "andesite",
      "description": "andesite"
    },
    {
      "thickness": 1,
      "lithology": "rhyolite",
      "description": "rhyolite"
    },
    {
      "thickness": 1,
      "lithology": "volcanic_breccia",
      "description": "volcanic breccia"
    },
    {
      "thickness": 1,
      "lithology": "granite",
      "description": "granite"
    },
    {
      "thickness": 1,
      "lithology": "gabbro",
      "description": "gabbro"
    },
    {
      "thickness": 1,
      "lithology": "diorite",
      "description": "diorite"
    },
    {
      "thickness": 1,
      "lithology": "schist",
      "description": "schist"
    },
    {
      "thickness": 1,
      "lithology": "gneiss",
      "description": "gneiss"
    },
    {
      "thickness": 1,
      "lithology": "quartzite",
      "description": "quartzite"
    },
    {
      "thickness": 1,
      "lithology": "marble",
      "description": "marble"
    },
    {
      "thickness": 1,
      "lithology": "slate",
      "description": "slate"
    },
    {
      "thickness": 1,
      "lithology": "basement",
      "description": "basement"
    },
    {
      "thickness": 1,
      "lithology": "covered",
      "description": "covered"
    }
  ],
  "grain_scale": "none",
  "column_width": 2.5,
  "height": 34,
  "show": {
    "legend": false
  },
  "symbols": "french",
  "language": "fr"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 48.0,
  "unit": "m",
  "beds": 48,
  "scale": "0.708 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 48.0,
  "lithologies": {
    "claystone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "shale": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "mudstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "siltstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "sandstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "conglomerate": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "breccia": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "arkose": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "greywacke": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "clay": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "silt": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "sand": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gravel": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "soil": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "laterite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "till": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "chalk": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "dolomite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "marl": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "oolitic_limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "bioclastic_limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "reef_limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "travertine": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gypsum": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "anhydrite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "halite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "chert": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "ironstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "phosphorite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "coal": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "lignite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "black_shale": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "tuff": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "basalt": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "andesite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "rhyolite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "volcanic_breccia": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "granite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gabbro": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "diorite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "schist": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gneiss": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "quartzite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "marble": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "slate": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "basement": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "covered": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 1.0,
      "thickness": 1.0,
      "lithology": "claystone"
    },
    {
      "bed": 2,
      "base": 1.0,
      "top": 2.0,
      "thickness": 1.0,
      "lithology": "shale"
    },
    {
      "bed": 3,
      "base": 2.0,
      "top": 3.0,
      "thickness": 1.0,
      "lithology": "mudstone"
    },
    {
      "bed": 4,
      "base": 3.0,
      "top": 4.0,
      "thickness": 1.0,
      "lithology": "siltstone"
    },
    {
      "bed": 5,
      "base": 4.0,
      "top": 5.0,
      "thickness": 1.0,
      "lithology": "sandstone"
    },
    {
      "bed": 6,
      "base": 5.0,
      "top": 6.0,
      "thickness": 1.0,
      "lithology": "conglomerate"
    },
    {
      "bed": 7,
      "base": 6.0,
      "top": 7.0,
      "thickness": 1.0,
      "lithology": "breccia"
    },
    {
      "bed": 8,
      "base": 7.0,
      "top": 8.0,
      "thickness": 1.0,
      "lithology": "arkose"
    },
    {
      "bed": 9,
      "base": 8.0,
      "top": 9.0,
      "thickness": 1.0,
      "lithology": "greywacke"
    },
    {
      "bed": 10,
      "base": 9.0,
      "top": 10.0,
      "thickness": 1.0,
      "lithology": "clay"
    },
    {
      "bed": 11,
      "base": 10.0,
      "top": 11.0,
      "thickness": 1.0,
      "lithology": "silt"
    },
    {
      "bed": 12,
      "base": 11.0,
      "top": 12.0,
      "thickness": 1.0,
      "lithology": "sand"
    },
    {
      "bed": 13,
      "base": 12.0,
      "top": 13.0,
      "thickness": 1.0,
      "lithology": "gravel"
    },
    {
      "bed": 14,
      "base": 13.0,
      "top": 14.0,
      "thickness": 1.0,
      "lithology": "soil"
    },
    {
      "bed": 15,
      "base": 14.0,
      "top": 15.0,
      "thickness": 1.0,
      "lithology": "laterite"
    },
    {
      "bed": 16,
      "base": 15.0,
      "top": 16.0,
      "thickness": 1.0,
      "lithology": "till"
    },
    {
      "bed": 17,
      "base": 16.0,
      "top": 17.0,
      "thickness": 1.0,
      "lithology": "limestone"
    },
    {
      "bed": 18,
      "base": 17.0,
      "top": 18.0,
      "thickness": 1.0,
      "lithology": "chalk"
    },
    {
      "bed": 19,
      "base": 18.0,
      "top": 19.0,
      "thickness": 1.0,
      "lithology": "dolomite"
    },
    {
      "bed": 20,
      "base": 19.0,
      "top": 20.0,
      "thickness": 1.0,
      "lithology": "marl"
    },
    {
      "bed": 21,
      "base": 20.0,
      "top": 21.0,
      "thickness": 1.0,
      "lithology": "oolitic_limestone"
    },
    {
      "bed": 22,
      "base": 21.0,
      "top": 22.0,
      "thickness": 1.0,
      "lithology": "bioclastic_limestone"
    },
    {
      "bed": 23,
      "base": 22.0,
      "top": 23.0,
      "thickness": 1.0,
      "lithology": "reef_limestone"
    },
    {
      "bed": 24,
      "base": 23.0,
      "top": 24.0,
      "thickness": 1.0,
      "lithology": "travertine"
    },
    {
      "bed": 25,
      "base": 24.0,
      "top": 25.0,
      "thickness": 1.0,
      "lithology": "gypsum"
    },
    {
      "bed": 26,
      "base": 25.0,
      "top": 26.0,
      "thickness": 1.0,
      "lithology": "anhydrite"
    },
    {
      "bed": 27,
      "base": 26.0,
      "top": 27.0,
      "thickness": 1.0,
      "lithology": "halite"
    },
    {
      "bed": 28,
      "base": 27.0,
      "top": 28.0,
      "thickness": 1.0,
      "lithology": "chert"
    },
    {
      "bed": 29,
      "base": 28.0,
      "top": 29.0,
      "thickness": 1.0,
      "lithology": "ironstone"
    },
    {
      "bed": 30,
      "base": 29.0,
      "top": 30.0,
      "thickness": 1.0,
      "lithology": "phosphorite"
    },
    {
      "bed": 31,
      "base": 30.0,
      "top": 31.0,
      "thickness": 1.0,
      "lithology": "coal"
    },
    {
      "bed": 32,
      "base": 31.0,
      "top": 32.0,
      "thickness": 1.0,
      "lithology": "lignite"
    },
    {
      "bed": 33,
      "base": 32.0,
      "top": 33.0,
      "thickness": 1.0,
      "lithology": "black_shale"
    },
    {
      "bed": 34,
      "base": 33.0,
      "top": 34.0,
      "thickness": 1.0,
      "lithology": "tuff"
    },
    {
      "bed": 35,
      "base": 34.0,
      "top": 35.0,
      "thickness": 1.0,
      "lithology": "basalt"
    },
    {
      "bed": 36,
      "base": 35.0,
      "top": 36.0,
      "thickness": 1.0,
      "lithology": "andesite"
    },
    {
      "bed": 37,
      "base": 36.0,
      "top": 37.0,
      "thickness": 1.0,
      "lithology": "rhyolite"
    },
    {
      "bed": 38,
      "base": 37.0,
      "top": 38.0,
      "thickness": 1.0,
      "lithology": "volcanic_breccia"
    },
    {
      "bed": 39,
      "base": 38.0,
      "top": 39.0,
      "thickness": 1.0,
      "lithology": "granite"
    },
    {
      "bed": 40,
      "base": 39.0,
      "top": 40.0,
      "thickness": 1.0,
      "lithology": "gabbro"
    },
    {
      "bed": 41,
      "base": 40.0,
      "top": 41.0,
      "thickness": 1.0,
      "lithology": "diorite"
    },
    {
      "bed": 42,
      "base": 41.0,
      "top": 42.0,
      "thickness": 1.0,
      "lithology": "schist"
    },
    {
      "bed": 43,
      "base": 42.0,
      "top": 43.0,
      "thickness": 1.0,
      "lithology": "gneiss"
    },
    {
      "bed": 44,
      "base": 43.0,
      "top": 44.0,
      "thickness": 1.0,
      "lithology": "quartzite"
    },
    {
      "bed": 45,
      "base": 44.0,
      "top": 45.0,
      "thickness": 1.0,
      "lithology": "marble"
    },
    {
      "bed": 46,
      "base": 45.0,
      "top": 46.0,
      "thickness": 1.0,
      "lithology": "slate"
    },
    {
      "bed": 47,
      "base": 46.0,
      "top": 47.0,
      "thickness": 1.0,
      "lithology": "basement"
    },
    {
      "bed": 48,
      "base": 47.0,
      "top": 48.0,
      "thickness": 1.0,
      "lithology": "covered"
    }
  ],
  "covered_thickness": 1.0,
  "exposed_percent": 97.9,
  "sand_percent_of_clastics": 50.0,
  "sand_to_shale_ratio": 1.0,
  "carbonate_percent": 16.7,
  "grain_size_sequences": [
    {
      "beds": [
        2,
        6
      ],
      "base": 1.0,
      "top": 6.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        7,
        10
      ],
      "base": 6.0,
      "top": 10.0,
      "trend": "fining upward"
    },
    {
      "beds": [
        10,
        13
      ],
      "base": 9.0,
      "top": 13.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        14,
        16
      ],
      "base": 13.0,
      "top": 16.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        16,
        18
      ],
      "base": 15.0,
      "top": 18.0,
      "trend": "fining upward"
    },
    {
      "beds": [
        23,
        25
      ],
      "base": 22.0,
      "top": 25.0,
      "trend": "fining upward"
    },
    {
      "beds": [
        33,
        35
      ],
      "base": 32.0,
      "top": 35.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        37,
        39
      ],
      "base": 36.0,
      "top": 39.0,
      "trend": "coarsening upward"
    }
  ]
}
```

</details>

## Lithology catalogue usgs

![stratigraphic_log / lithology_catalogue_usgs](lithology_catalogue_usgs.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Lithology patterns (USGS)",
  "layers": [
    {
      "thickness": 1,
      "lithology": "claystone",
      "description": "claystone"
    },
    {
      "thickness": 1,
      "lithology": "shale",
      "description": "shale"
    },
    {
      "thickness": 1,
      "lithology": "mudstone",
      "description": "mudstone"
    },
    {
      "thickness": 1,
      "lithology": "siltstone",
      "description": "siltstone"
    },
    {
      "thickness": 1,
      "lithology": "sandstone",
      "description": "sandstone"
    },
    {
      "thickness": 1,
      "lithology": "conglomerate",
      "description": "conglomerate"
    },
    {
      "thickness": 1,
      "lithology": "breccia",
      "description": "breccia"
    },
    {
      "thickness": 1,
      "lithology": "arkose",
      "description": "arkose"
    },
    {
      "thickness": 1,
      "lithology": "greywacke",
      "description": "greywacke"
    },
    {
      "thickness": 1,
      "lithology": "clay",
      "description": "clay"
    },
    {
      "thickness": 1,
      "lithology": "silt",
      "description": "silt"
    },
    {
      "thickness": 1,
      "lithology": "sand",
      "description": "sand"
    },
    {
      "thickness": 1,
      "lithology": "gravel",
      "description": "gravel"
    },
    {
      "thickness": 1,
      "lithology": "soil",
      "description": "soil"
    },
    {
      "thickness": 1,
      "lithology": "laterite",
      "description": "laterite"
    },
    {
      "thickness": 1,
      "lithology": "till",
      "description": "till"
    },
    {
      "thickness": 1,
      "lithology": "limestone",
      "description": "limestone"
    },
    {
      "thickness": 1,
      "lithology": "chalk",
      "description": "chalk"
    },
    {
      "thickness": 1,
      "lithology": "dolomite",
      "description": "dolomite"
    },
    {
      "thickness": 1,
      "lithology": "marl",
      "description": "marl"
    },
    {
      "thickness": 1,
      "lithology": "oolitic_limestone",
      "description": "oolitic limestone"
    },
    {
      "thickness": 1,
      "lithology": "bioclastic_limestone",
      "description": "bioclastic limestone"
    },
    {
      "thickness": 1,
      "lithology": "reef_limestone",
      "description": "reef limestone"
    },
    {
      "thickness": 1,
      "lithology": "travertine",
      "description": "travertine"
    },
    {
      "thickness": 1,
      "lithology": "gypsum",
      "description": "gypsum"
    },
    {
      "thickness": 1,
      "lithology": "anhydrite",
      "description": "anhydrite"
    },
    {
      "thickness": 1,
      "lithology": "halite",
      "description": "halite"
    },
    {
      "thickness": 1,
      "lithology": "chert",
      "description": "chert"
    },
    {
      "thickness": 1,
      "lithology": "ironstone",
      "description": "ironstone"
    },
    {
      "thickness": 1,
      "lithology": "phosphorite",
      "description": "phosphorite"
    },
    {
      "thickness": 1,
      "lithology": "coal",
      "description": "coal"
    },
    {
      "thickness": 1,
      "lithology": "lignite",
      "description": "lignite"
    },
    {
      "thickness": 1,
      "lithology": "black_shale",
      "description": "black shale"
    },
    {
      "thickness": 1,
      "lithology": "tuff",
      "description": "tuff"
    },
    {
      "thickness": 1,
      "lithology": "basalt",
      "description": "basalt"
    },
    {
      "thickness": 1,
      "lithology": "andesite",
      "description": "andesite"
    },
    {
      "thickness": 1,
      "lithology": "rhyolite",
      "description": "rhyolite"
    },
    {
      "thickness": 1,
      "lithology": "volcanic_breccia",
      "description": "volcanic breccia"
    },
    {
      "thickness": 1,
      "lithology": "granite",
      "description": "granite"
    },
    {
      "thickness": 1,
      "lithology": "gabbro",
      "description": "gabbro"
    },
    {
      "thickness": 1,
      "lithology": "diorite",
      "description": "diorite"
    },
    {
      "thickness": 1,
      "lithology": "schist",
      "description": "schist"
    },
    {
      "thickness": 1,
      "lithology": "gneiss",
      "description": "gneiss"
    },
    {
      "thickness": 1,
      "lithology": "quartzite",
      "description": "quartzite"
    },
    {
      "thickness": 1,
      "lithology": "marble",
      "description": "marble"
    },
    {
      "thickness": 1,
      "lithology": "slate",
      "description": "slate"
    },
    {
      "thickness": 1,
      "lithology": "basement",
      "description": "basement"
    },
    {
      "thickness": 1,
      "lithology": "covered",
      "description": "covered"
    }
  ],
  "grain_scale": "none",
  "column_width": 2.5,
  "height": 34,
  "show": {
    "legend": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 48.0,
  "unit": "m",
  "beds": 48,
  "scale": "0.708 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 48.0,
  "lithologies": {
    "claystone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "shale": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "mudstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "siltstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "sandstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "conglomerate": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "breccia": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "arkose": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "greywacke": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "clay": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "silt": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "sand": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gravel": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "soil": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "laterite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "till": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "chalk": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "dolomite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "marl": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "oolitic_limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "bioclastic_limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "reef_limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "travertine": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gypsum": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "anhydrite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "halite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "chert": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "ironstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "phosphorite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "coal": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "lignite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "black_shale": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "tuff": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "basalt": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "andesite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "rhyolite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "volcanic_breccia": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "granite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gabbro": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "diorite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "schist": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gneiss": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "quartzite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "marble": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "slate": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "basement": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "covered": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 1.0,
      "thickness": 1.0,
      "lithology": "claystone"
    },
    {
      "bed": 2,
      "base": 1.0,
      "top": 2.0,
      "thickness": 1.0,
      "lithology": "shale"
    },
    {
      "bed": 3,
      "base": 2.0,
      "top": 3.0,
      "thickness": 1.0,
      "lithology": "mudstone"
    },
    {
      "bed": 4,
      "base": 3.0,
      "top": 4.0,
      "thickness": 1.0,
      "lithology": "siltstone"
    },
    {
      "bed": 5,
      "base": 4.0,
      "top": 5.0,
      "thickness": 1.0,
      "lithology": "sandstone"
    },
    {
      "bed": 6,
      "base": 5.0,
      "top": 6.0,
      "thickness": 1.0,
      "lithology": "conglomerate"
    },
    {
      "bed": 7,
      "base": 6.0,
      "top": 7.0,
      "thickness": 1.0,
      "lithology": "breccia"
    },
    {
      "bed": 8,
      "base": 7.0,
      "top": 8.0,
      "thickness": 1.0,
      "lithology": "arkose"
    },
    {
      "bed": 9,
      "base": 8.0,
      "top": 9.0,
      "thickness": 1.0,
      "lithology": "greywacke"
    },
    {
      "bed": 10,
      "base": 9.0,
      "top": 10.0,
      "thickness": 1.0,
      "lithology": "clay"
    },
    {
      "bed": 11,
      "base": 10.0,
      "top": 11.0,
      "thickness": 1.0,
      "lithology": "silt"
    },
    {
      "bed": 12,
      "base": 11.0,
      "top": 12.0,
      "thickness": 1.0,
      "lithology": "sand"
    },
    {
      "bed": 13,
      "base": 12.0,
      "top": 13.0,
      "thickness": 1.0,
      "lithology": "gravel"
    },
    {
      "bed": 14,
      "base": 13.0,
      "top": 14.0,
      "thickness": 1.0,
      "lithology": "soil"
    },
    {
      "bed": 15,
      "base": 14.0,
      "top": 15.0,
      "thickness": 1.0,
      "lithology": "laterite"
    },
    {
      "bed": 16,
      "base": 15.0,
      "top": 16.0,
      "thickness": 1.0,
      "lithology": "till"
    },
    {
      "bed": 17,
      "base": 16.0,
      "top": 17.0,
      "thickness": 1.0,
      "lithology": "limestone"
    },
    {
      "bed": 18,
      "base": 17.0,
      "top": 18.0,
      "thickness": 1.0,
      "lithology": "chalk"
    },
    {
      "bed": 19,
      "base": 18.0,
      "top": 19.0,
      "thickness": 1.0,
      "lithology": "dolomite"
    },
    {
      "bed": 20,
      "base": 19.0,
      "top": 20.0,
      "thickness": 1.0,
      "lithology": "marl"
    },
    {
      "bed": 21,
      "base": 20.0,
      "top": 21.0,
      "thickness": 1.0,
      "lithology": "oolitic_limestone"
    },
    {
      "bed": 22,
      "base": 21.0,
      "top": 22.0,
      "thickness": 1.0,
      "lithology": "bioclastic_limestone"
    },
    {
      "bed": 23,
      "base": 22.0,
      "top": 23.0,
      "thickness": 1.0,
      "lithology": "reef_limestone"
    },
    {
      "bed": 24,
      "base": 23.0,
      "top": 24.0,
      "thickness": 1.0,
      "lithology": "travertine"
    },
    {
      "bed": 25,
      "base": 24.0,
      "top": 25.0,
      "thickness": 1.0,
      "lithology": "gypsum"
    },
    {
      "bed": 26,
      "base": 25.0,
      "top": 26.0,
      "thickness": 1.0,
      "lithology": "anhydrite"
    },
    {
      "bed": 27,
      "base": 26.0,
      "top": 27.0,
      "thickness": 1.0,
      "lithology": "halite"
    },
    {
      "bed": 28,
      "base": 27.0,
      "top": 28.0,
      "thickness": 1.0,
      "lithology": "chert"
    },
    {
      "bed": 29,
      "base": 28.0,
      "top": 29.0,
      "thickness": 1.0,
      "lithology": "ironstone"
    },
    {
      "bed": 30,
      "base": 29.0,
      "top": 30.0,
      "thickness": 1.0,
      "lithology": "phosphorite"
    },
    {
      "bed": 31,
      "base": 30.0,
      "top": 31.0,
      "thickness": 1.0,
      "lithology": "coal"
    },
    {
      "bed": 32,
      "base": 31.0,
      "top": 32.0,
      "thickness": 1.0,
      "lithology": "lignite"
    },
    {
      "bed": 33,
      "base": 32.0,
      "top": 33.0,
      "thickness": 1.0,
      "lithology": "black_shale"
    },
    {
      "bed": 34,
      "base": 33.0,
      "top": 34.0,
      "thickness": 1.0,
      "lithology": "tuff"
    },
    {
      "bed": 35,
      "base": 34.0,
      "top": 35.0,
      "thickness": 1.0,
      "lithology": "basalt"
    },
    {
      "bed": 36,
      "base": 35.0,
      "top": 36.0,
      "thickness": 1.0,
      "lithology": "andesite"
    },
    {
      "bed": 37,
      "base": 36.0,
      "top": 37.0,
      "thickness": 1.0,
      "lithology": "rhyolite"
    },
    {
      "bed": 38,
      "base": 37.0,
      "top": 38.0,
      "thickness": 1.0,
      "lithology": "volcanic_breccia"
    },
    {
      "bed": 39,
      "base": 38.0,
      "top": 39.0,
      "thickness": 1.0,
      "lithology": "granite"
    },
    {
      "bed": 40,
      "base": 39.0,
      "top": 40.0,
      "thickness": 1.0,
      "lithology": "gabbro"
    },
    {
      "bed": 41,
      "base": 40.0,
      "top": 41.0,
      "thickness": 1.0,
      "lithology": "diorite"
    },
    {
      "bed": 42,
      "base": 41.0,
      "top": 42.0,
      "thickness": 1.0,
      "lithology": "schist"
    },
    {
      "bed": 43,
      "base": 42.0,
      "top": 43.0,
      "thickness": 1.0,
      "lithology": "gneiss"
    },
    {
      "bed": 44,
      "base": 43.0,
      "top": 44.0,
      "thickness": 1.0,
      "lithology": "quartzite"
    },
    {
      "bed": 45,
      "base": 44.0,
      "top": 45.0,
      "thickness": 1.0,
      "lithology": "marble"
    },
    {
      "bed": 46,
      "base": 45.0,
      "top": 46.0,
      "thickness": 1.0,
      "lithology": "slate"
    },
    {
      "bed": 47,
      "base": 46.0,
      "top": 47.0,
      "thickness": 1.0,
      "lithology": "basement"
    },
    {
      "bed": 48,
      "base": 47.0,
      "top": 48.0,
      "thickness": 1.0,
      "lithology": "covered"
    }
  ],
  "covered_thickness": 1.0,
  "exposed_percent": 97.9,
  "sand_percent_of_clastics": 50.0,
  "sand_to_shale_ratio": 1.0,
  "carbonate_percent": 16.7,
  "grain_size_sequences": [
    {
      "beds": [
        2,
        6
      ],
      "base": 1.0,
      "top": 6.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        7,
        10
      ],
      "base": 6.0,
      "top": 10.0,
      "trend": "fining upward"
    },
    {
      "beds": [
        10,
        13
      ],
      "base": 9.0,
      "top": 13.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        14,
        16
      ],
      "base": 13.0,
      "top": 16.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        16,
        18
      ],
      "base": 15.0,
      "top": 18.0,
      "trend": "fining upward"
    },
    {
      "beds": [
        23,
        25
      ],
      "base": 22.0,
      "top": 25.0,
      "trend": "fining upward"
    },
    {
      "beds": [
        33,
        35
      ],
      "base": 32.0,
      "top": 35.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        37,
        39
      ],
      "base": 36.0,
      "top": 39.0,
      "trend": "coarsening upward"
    }
  ]
}
```

</details>

## Statement draw the log

![stratigraphic_log / statement_draw_the_log](statement_draw_the_log.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Draw the log of the Mungo River section",
  "location": "Douala Basin, Cameroon (teaching example)",
  "layers": [
    {
      "thickness": 4,
      "lithology": "granite",
      "description": "Weathered granite basement",
      "system": "Precambrian"
    },
    {
      "hiatus": "Paleozoic to Lower Cretaceous missing"
    },
    {
      "thickness": 6,
      "lithology": "conglomerate",
      "grain": "pebble",
      "grain_top": "coarse",
      "base_contact": "unconformity",
      "structures": [
        "imbrication",
        "trough_cross_bedding"
      ],
      "description": "Polygenic conglomerate, rounded quartz pebbles, fining up into coarse sandstone",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "stage": "Albian",
      "formation": "Mundeck",
      "color": "reddish"
    },
    {
      "thickness": 5,
      "lithology": "sandstone",
      "grain": "medium",
      "structures": [
        "cross_bedding",
        "current_ripples"
      ],
      "fossils": [
        "wood"
      ],
      "description": "Cross-bedded medium sandstone with plant debris",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "stage": "Albian",
      "formation": "Mundeck"
    },
    {
      "thickness": 3,
      "lithology": "sandstone/shale",
      "grain": "fine",
      "beds": 6,
      "description": "Fine sandstone and shale alternations",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Cenomanian",
      "formation": "Logbaba",
      "base_contact": "erosional"
    },
    {
      "thickness": 4,
      "lithology": "shale",
      "grain": "clay",
      "fossils": [
        "ammonite",
        "bivalve"
      ],
      "structures": [
        "planar_lamination"
      ],
      "description": "Dark laminated shale with ammonites",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba"
    },
    {
      "thickness": 2.5,
      "lithology": "limestone+shale",
      "grain": "wackestone",
      "fossils": [
        "foraminifera"
      ],
      "description": "Argillaceous limestone",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba",
      "base_contact": "gradational"
    },
    {
      "thickness": 1,
      "lithology": "coal",
      "description": "Coal seam",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba"
    },
    {
      "thickness": 5,
      "lithology": "marl",
      "grain": "clay",
      "structures": [
        "bioturbation"
      ],
      "description": "Grey marl, bioturbated",
      "system": "Paleogene",
      "series": "Paleocene",
      "formation": "N'Kapa",
      "base_contact": "unconformity"
    }
  ],
  "marks": [
    {
      "height": 12,
      "label": "MG-1"
    },
    {
      "height": 20.5,
      "label": "MG-2",
      "kind": "fossil_bed"
    }
  ],
  "trends": [
    {
      "base": 4,
      "top": 15,
      "kind": "fining"
    },
    {
      "base": 15,
      "top": 24.5,
      "kind": "transgressive"
    }
  ],
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 30.5,
  "unit": "m",
  "beds": 8,
  "scale": "0.525 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 30.5,
  "lithologies": {
    "sandstone": {
      "thickness": 6.5,
      "percent_of_section": 21.3
    },
    "shale": {
      "thickness": 6.25,
      "percent_of_section": 20.5
    },
    "conglomerate": {
      "thickness": 6.0,
      "percent_of_section": 19.7
    },
    "marl": {
      "thickness": 5.0,
      "percent_of_section": 16.4
    },
    "granite": {
      "thickness": 4.0,
      "percent_of_section": 13.1
    },
    "limestone": {
      "thickness": 1.75,
      "percent_of_section": 5.7
    },
    "coal": {
      "thickness": 1.0,
      "percent_of_section": 3.3
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 4.0,
      "thickness": 4.0,
      "lithology": "granite"
    },
    {
      "bed": 2,
      "base": 4.0,
      "top": 10.0,
      "thickness": 6.0,
      "lithology": "conglomerate",
      "grain": "pebble to coarse",
      "grading": "fining upward",
      "base_contact": "unconformity"
    },
    {
      "bed": 3,
      "base": 10.0,
      "top": 15.0,
      "thickness": 5.0,
      "lithology": "sandstone",
      "grain": "medium"
    },
    {
      "bed": 4,
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0,
      "lithology": "sandstone",
      "secondary": "shale (interbedded)",
      "grain": "fine",
      "base_contact": "erosional"
    },
    {
      "bed": 5,
      "base": 18.0,
      "top": 22.0,
      "thickness": 4.0,
      "lithology": "shale",
      "grain": "clay"
    },
    {
      "bed": 6,
      "base": 22.0,
      "top": 24.5,
      "thickness": 2.5,
      "lithology": "limestone",
      "secondary": "shale (mixed)",
      "grain": "wackestone",
      "base_contact": "gradational"
    },
    {
      "bed": 7,
      "base": 24.5,
      "top": 25.5,
      "thickness": 1.0,
      "lithology": "coal"
    },
    {
      "bed": 8,
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0,
      "lithology": "marl",
      "grain": "clay",
      "base_contact": "unconformity"
    }
  ],
  "sand_percent_of_clastics": 66.7,
  "sand_to_shale_ratio": 2.0,
  "carbonate_percent": 22.1,
  "surfaces": [
    {
      "height": 4.0,
      "contact": "unconformity",
      "above_bed": 1
    },
    {
      "height": 15.0,
      "contact": "erosional",
      "above_bed": 3
    },
    {
      "height": 25.5,
      "contact": "unconformity",
      "above_bed": 7
    }
  ],
  "hiatuses": [
    {
      "height": 4.0,
      "between_beds": [
        1,
        2
      ],
      "label": "Paleozoic to Lower Cretaceous missing"
    }
  ],
  "graded_beds": [
    {
      "bed": 2,
      "trend": "fining upward"
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        1,
        5
      ],
      "base": 0.0,
      "top": 22.0,
      "trend": "fining upward"
    }
  ],
  "systems": [
    {
      "name": "Precambrian",
      "base": 0.0,
      "top": 4.0,
      "thickness": 4.0
    },
    {
      "name": "Cretaceous",
      "base": 4.0,
      "top": 25.5,
      "thickness": 21.5
    },
    {
      "name": "Paleogene",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "series": [
    {
      "name": "Lower Cretaceous",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Upper Cretaceous",
      "base": 15.0,
      "top": 25.5,
      "thickness": 10.5
    },
    {
      "name": "Paleocene",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "stages": [
    {
      "name": "Albian",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Cenomanian",
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0
    },
    {
      "name": "Turonian",
      "base": 18.0,
      "top": 25.5,
      "thickness": 7.5
    }
  ],
  "formations": [
    {
      "name": "Mundeck",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Logbaba",
      "base": 15.0,
      "top": 25.5,
      "thickness": 10.5
    },
    {
      "name": "N'Kapa",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "marks": [
    {
      "height": 12.0,
      "kind": "sample",
      "label": "MG-1"
    },
    {
      "height": 20.5,
      "kind": "fossil_bed",
      "label": "MG-2"
    }
  ]
}
```

</details>

## Statement interpret

![stratigraphic_log / statement_interpret](statement_interpret.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Interpret this log",
  "location": "Douala Basin, Cameroon (teaching example)",
  "layers": [
    {
      "thickness": 4,
      "lithology": "granite",
      "description": "Weathered granite basement",
      "system": "Precambrian"
    },
    {
      "hiatus": "Paleozoic to Lower Cretaceous missing"
    },
    {
      "thickness": 6,
      "lithology": "conglomerate",
      "grain": "pebble",
      "grain_top": "coarse",
      "base_contact": "unconformity",
      "structures": [
        "imbrication",
        "trough_cross_bedding"
      ],
      "description": "Polygenic conglomerate, rounded quartz pebbles, fining up into coarse sandstone",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "stage": "Albian",
      "formation": "Mundeck",
      "color": "reddish"
    },
    {
      "thickness": 5,
      "lithology": "sandstone",
      "grain": "medium",
      "structures": [
        "cross_bedding",
        "current_ripples"
      ],
      "fossils": [
        "wood"
      ],
      "description": "Cross-bedded medium sandstone with plant debris",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "stage": "Albian",
      "formation": "Mundeck"
    },
    {
      "thickness": 3,
      "lithology": "sandstone/shale",
      "grain": "fine",
      "beds": 6,
      "description": "Fine sandstone and shale alternations",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Cenomanian",
      "formation": "Logbaba",
      "base_contact": "erosional"
    },
    {
      "thickness": 4,
      "lithology": "shale",
      "grain": "clay",
      "fossils": [
        "ammonite",
        "bivalve"
      ],
      "structures": [
        "planar_lamination"
      ],
      "description": "Dark laminated shale with ammonites",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba"
    },
    {
      "thickness": 2.5,
      "lithology": "limestone+shale",
      "grain": "wackestone",
      "fossils": [
        "foraminifera"
      ],
      "description": "Argillaceous limestone",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba",
      "base_contact": "gradational"
    },
    {
      "thickness": 1,
      "lithology": "coal",
      "description": "Coal seam",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba"
    },
    {
      "thickness": 5,
      "lithology": "marl",
      "grain": "clay",
      "structures": [
        "bioturbation"
      ],
      "description": "Grey marl, bioturbated",
      "system": "Paleogene",
      "series": "Paleocene",
      "formation": "N'Kapa",
      "base_contact": "unconformity"
    }
  ],
  "marks": [
    {
      "height": 12,
      "label": "MG-1"
    },
    {
      "height": 20.5,
      "label": "MG-2",
      "kind": "fossil_bed"
    }
  ],
  "trends": [
    {
      "base": 4,
      "top": 15,
      "kind": "fining"
    },
    {
      "base": 15,
      "top": 24.5,
      "kind": "transgressive"
    }
  ],
  "statement": true,
  "blank": [
    "description",
    "facies",
    "structures"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 30.5,
  "unit": "m",
  "beds": 8,
  "scale": "0.525 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 30.5,
  "lithologies": {
    "sandstone": {
      "thickness": 6.5,
      "percent_of_section": 21.3
    },
    "shale": {
      "thickness": 6.25,
      "percent_of_section": 20.5
    },
    "conglomerate": {
      "thickness": 6.0,
      "percent_of_section": 19.7
    },
    "marl": {
      "thickness": 5.0,
      "percent_of_section": 16.4
    },
    "granite": {
      "thickness": 4.0,
      "percent_of_section": 13.1
    },
    "limestone": {
      "thickness": 1.75,
      "percent_of_section": 5.7
    },
    "coal": {
      "thickness": 1.0,
      "percent_of_section": 3.3
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 4.0,
      "thickness": 4.0,
      "lithology": "granite"
    },
    {
      "bed": 2,
      "base": 4.0,
      "top": 10.0,
      "thickness": 6.0,
      "lithology": "conglomerate",
      "grain": "pebble to coarse",
      "grading": "fining upward",
      "base_contact": "unconformity"
    },
    {
      "bed": 3,
      "base": 10.0,
      "top": 15.0,
      "thickness": 5.0,
      "lithology": "sandstone",
      "grain": "medium"
    },
    {
      "bed": 4,
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0,
      "lithology": "sandstone",
      "secondary": "shale (interbedded)",
      "grain": "fine",
      "base_contact": "erosional"
    },
    {
      "bed": 5,
      "base": 18.0,
      "top": 22.0,
      "thickness": 4.0,
      "lithology": "shale",
      "grain": "clay"
    },
    {
      "bed": 6,
      "base": 22.0,
      "top": 24.5,
      "thickness": 2.5,
      "lithology": "limestone",
      "secondary": "shale (mixed)",
      "grain": "wackestone",
      "base_contact": "gradational"
    },
    {
      "bed": 7,
      "base": 24.5,
      "top": 25.5,
      "thickness": 1.0,
      "lithology": "coal"
    },
    {
      "bed": 8,
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0,
      "lithology": "marl",
      "grain": "clay",
      "base_contact": "unconformity"
    }
  ],
  "sand_percent_of_clastics": 66.7,
  "sand_to_shale_ratio": 2.0,
  "carbonate_percent": 22.1,
  "surfaces": [
    {
      "height": 4.0,
      "contact": "unconformity",
      "above_bed": 1
    },
    {
      "height": 15.0,
      "contact": "erosional",
      "above_bed": 3
    },
    {
      "height": 25.5,
      "contact": "unconformity",
      "above_bed": 7
    }
  ],
  "hiatuses": [
    {
      "height": 4.0,
      "between_beds": [
        1,
        2
      ],
      "label": "Paleozoic to Lower Cretaceous missing"
    }
  ],
  "graded_beds": [
    {
      "bed": 2,
      "trend": "fining upward"
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        1,
        5
      ],
      "base": 0.0,
      "top": 22.0,
      "trend": "fining upward"
    }
  ],
  "systems": [
    {
      "name": "Precambrian",
      "base": 0.0,
      "top": 4.0,
      "thickness": 4.0
    },
    {
      "name": "Cretaceous",
      "base": 4.0,
      "top": 25.5,
      "thickness": 21.5
    },
    {
      "name": "Paleogene",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "series": [
    {
      "name": "Lower Cretaceous",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Upper Cretaceous",
      "base": 15.0,
      "top": 25.5,
      "thickness": 10.5
    },
    {
      "name": "Paleocene",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "stages": [
    {
      "name": "Albian",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Cenomanian",
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0
    },
    {
      "name": "Turonian",
      "base": 18.0,
      "top": 25.5,
      "thickness": 7.5
    }
  ],
  "formations": [
    {
      "name": "Mundeck",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Logbaba",
      "base": 15.0,
      "top": 25.5,
      "thickness": 10.5
    },
    {
      "name": "N'Kapa",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "marks": [
    {
      "height": 12.0,
      "kind": "sample",
      "label": "MG-1"
    },
    {
      "height": 20.5,
      "kind": "fossil_bed",
      "label": "MG-2"
    }
  ]
}
```

</details>

## Stratigraphic column

![stratigraphic_log / stratigraphic_column](stratigraphic_column.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Synthetic stratigraphic column of a rift basin",
  "location": "Formation thicknesses in metres (teaching example)",
  "grain_scale": "none",
  "column_width": 3,
  "layers": [
    {
      "thickness": 300,
      "lithology": "basement",
      "name": "Basement",
      "system": "Precambrian"
    },
    {
      "thickness": 450,
      "lithology": "conglomerate/sandstone",
      "beds": 6,
      "base_contact": "unconformity",
      "formation": "Lower Clastics",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "age_base": 130
    },
    {
      "thickness": 250,
      "lithology": "halite",
      "secondary": "anhydrite",
      "mix": "interbedded",
      "formation": "Salt",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "age_top": 112
    },
    {
      "thickness": 600,
      "lithology": "limestone",
      "secondary": "marl",
      "mix": "interbedded",
      "formation": "Platform",
      "system": "Cretaceous",
      "series": "Upper Cretaceous"
    },
    {
      "hiatus": "Paleocene missing",
      "age_base": 66,
      "age_top": 56
    },
    {
      "thickness": 500,
      "lithology": "shale",
      "formation": "Marine Shales",
      "system": "Paleogene",
      "series": "Eocene",
      "base_contact": "unconformity",
      "age_base": 56
    },
    {
      "thickness": 350,
      "lithology": "sandstone",
      "formation": "Deltaic Sands",
      "system": "Neogene",
      "series": "Miocene"
    },
    {
      "thickness": 150,
      "lithology": "sand",
      "formation": "Recent",
      "system": "Quaternary"
    }
  ],
  "show": {
    "description": false,
    "structures": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 2600.0,
  "unit": "m",
  "beds": 7,
  "scale": "0.00615 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 2600.0,
  "lithologies": {
    "sandstone": {
      "thickness": 575.0,
      "percent_of_section": 22.1
    },
    "shale": {
      "thickness": 500.0,
      "percent_of_section": 19.2
    },
    "basement": {
      "thickness": 300.0,
      "percent_of_section": 11.5
    },
    "limestone": {
      "thickness": 300.0,
      "percent_of_section": 11.5
    },
    "marl": {
      "thickness": 300.0,
      "percent_of_section": 11.5
    },
    "conglomerate": {
      "thickness": 225.0,
      "percent_of_section": 8.7
    },
    "sand": {
      "thickness": 150.0,
      "percent_of_section": 5.8
    },
    "halite": {
      "thickness": 125.0,
      "percent_of_section": 4.8
    },
    "anhydrite": {
      "thickness": 125.0,
      "percent_of_section": 4.8
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 300.0,
      "thickness": 300.0,
      "lithology": "basement",
      "name": "Basement"
    },
    {
      "bed": 2,
      "base": 300.0,
      "top": 750.0,
      "thickness": 450.0,
      "lithology": "conglomerate",
      "secondary": "sandstone (interbedded)",
      "base_contact": "unconformity"
    },
    {
      "bed": 3,
      "base": 750.0,
      "top": 1000.0,
      "thickness": 250.0,
      "lithology": "halite",
      "secondary": "anhydrite (interbedded)"
    },
    {
      "bed": 4,
      "base": 1000.0,
      "top": 1600.0,
      "thickness": 600.0,
      "lithology": "limestone",
      "secondary": "marl (interbedded)"
    },
    {
      "bed": 5,
      "base": 1600.0,
      "top": 2100.0,
      "thickness": 500.0,
      "lithology": "shale",
      "base_contact": "unconformity"
    },
    {
      "bed": 6,
      "base": 2100.0,
      "top": 2450.0,
      "thickness": 350.0,
      "lithology": "sandstone"
    },
    {
      "bed": 7,
      "base": 2450.0,
      "top": 2600.0,
      "thickness": 150.0,
      "lithology": "sand"
    }
  ],
  "sand_percent_of_clastics": 65.5,
  "sand_to_shale_ratio": 1.9,
  "carbonate_percent": 23.1,
  "surfaces": [
    {
      "height": 300.0,
      "contact": "unconformity",
      "above_bed": 1
    },
    {
      "height": 1600.0,
      "contact": "unconformity",
      "above_bed": 4
    }
  ],
  "hiatuses": [
    {
      "height": 1600.0,
      "between_beds": [
        4,
        5
      ],
      "label": "Paleocene missing",
      "missing_time_myr": 10.0
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        1,
        3
      ],
      "base": 0.0,
      "top": 1000.0,
      "trend": "fining upward"
    }
  ],
  "systems": [
    {
      "name": "Precambrian",
      "base": 0.0,
      "top": 300.0,
      "thickness": 300.0
    },
    {
      "name": "Cretaceous",
      "base": 300.0,
      "top": 1600.0,
      "thickness": 1300.0
    },
    {
      "name": "Paleogene",
      "base": 1600.0,
      "top": 2100.0,
      "thickness": 500.0
    },
    {
      "name": "Neogene",
      "base": 2100.0,
      "top": 2450.0,
      "thickness": 350.0
    },
    {
      "name": "Quaternary",
      "base": 2450.0,
      "top": 2600.0,
      "thickness": 150.0
    }
  ],
  "series": [
    {
      "name": "Lower Cretaceous",
      "base": 300.0,
      "top": 1000.0,
      "thickness": 700.0
    },
    {
      "name": "Upper Cretaceous",
      "base": 1000.0,
      "top": 1600.0,
      "thickness": 600.0
    },
    {
      "name": "Eocene",
      "base": 1600.0,
      "top": 2100.0,
      "thickness": 500.0
    },
    {
      "name": "Miocene",
      "base": 2100.0,
      "top": 2450.0,
      "thickness": 350.0
    }
  ],
  "formations": [
    {
      "name": "Lower Clastics",
      "base": 300.0,
      "top": 750.0,
      "thickness": 450.0
    },
    {
      "name": "Salt",
      "base": 750.0,
      "top": 1000.0,
      "thickness": 250.0
    },
    {
      "name": "Platform",
      "base": 1000.0,
      "top": 1600.0,
      "thickness": 600.0
    },
    {
      "name": "Marine Shales",
      "base": 1600.0,
      "top": 2100.0,
      "thickness": 500.0
    },
    {
      "name": "Deltaic Sands",
      "base": 2100.0,
      "top": 2450.0,
      "thickness": 350.0
    },
    {
      "name": "Recent",
      "base": 2450.0,
      "top": 2600.0,
      "thickness": 150.0
    }
  ],
  "sedimentation_rates": [
    {
      "from": 300.0,
      "to": 1000.0,
      "thickness": 700.0,
      "duration_myr": 18.0,
      "rate_per_myr": 38.889,
      "rate_unit": "m/Myr"
    },
    {
      "from": 1000.0,
      "to": 1600.0,
      "thickness": 600.0,
      "duration_myr": 56.0,
      "rate_per_myr": 10.714,
      "rate_unit": "m/Myr"
    }
  ]
}
```

</details>

## Volcanic sequence paleosols

![stratigraphic_log / volcanic_sequence_paleosols](volcanic_sequence_paleosols.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Lava pile with soils, Mount Cameroon flank",
  "location": "Teaching example (thicknesses invented)",
  "layers": [
    {
      "thickness": 3,
      "lithology": "gneiss",
      "description": "Pan-African gneiss basement",
      "name": "G"
    },
    {
      "thickness": 2,
      "lithology": "tuff",
      "grain": "fine",
      "structures": [
        "planar_lamination"
      ],
      "base_contact": "unconformity",
      "description": "Ash-fall tuff"
    },
    {
      "thickness": 6,
      "lithology": "basalt",
      "description": "Flow 1, vesicular top",
      "name": "F1"
    },
    {
      "thickness": 1,
      "lithology": "soil",
      "structures": [
        "rootlets"
      ],
      "description": "Red paleosol on flow 1"
    },
    {
      "thickness": 4,
      "lithology": "volcanic_breccia",
      "grain": "cobble",
      "description": "Scoria and block breccia"
    },
    {
      "thickness": 5,
      "lithology": "basalt",
      "description": "Flow 2, columnar jointing",
      "name": "F2"
    },
    {
      "thickness": 1.5,
      "lithology": "soil",
      "structures": [
        "rootlets"
      ],
      "fossils": [
        "plant"
      ],
      "description": "Brown paleosol on flow 2"
    },
    {
      "thickness": 4,
      "lithology": "andesite",
      "description": "Flow 3",
      "name": "F3",
      "base_contact": "sharp"
    },
    {
      "thickness": 3,
      "lithology": "laterite",
      "structures": [
        "concretions"
      ],
      "description": "Ferruginous laterite with pisoliths",
      "color": "red brown"
    }
  ],
  "grain_scale": "clastic",
  "marks": [
    {
      "height": 12,
      "label": "K-Ar 1",
      "kind": "sample"
    },
    {
      "height": 18,
      "label": "K-Ar 2",
      "kind": "sample"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 29.5,
  "unit": "m",
  "beds": 9,
  "scale": "0.542 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 29.5,
  "lithologies": {
    "basalt": {
      "thickness": 11.0,
      "percent_of_section": 37.3
    },
    "volcanic_breccia": {
      "thickness": 4.0,
      "percent_of_section": 13.6
    },
    "andesite": {
      "thickness": 4.0,
      "percent_of_section": 13.6
    },
    "gneiss": {
      "thickness": 3.0,
      "percent_of_section": 10.2
    },
    "laterite": {
      "thickness": 3.0,
      "percent_of_section": 10.2
    },
    "soil": {
      "thickness": 2.5,
      "percent_of_section": 8.5
    },
    "tuff": {
      "thickness": 2.0,
      "percent_of_section": 6.8
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 3.0,
      "thickness": 3.0,
      "lithology": "gneiss",
      "name": "G"
    },
    {
      "bed": 2,
      "base": 3.0,
      "top": 5.0,
      "thickness": 2.0,
      "lithology": "tuff",
      "grain": "fine",
      "base_contact": "unconformity"
    },
    {
      "bed": 3,
      "base": 5.0,
      "top": 11.0,
      "thickness": 6.0,
      "lithology": "basalt",
      "name": "F1"
    },
    {
      "bed": 4,
      "base": 11.0,
      "top": 12.0,
      "thickness": 1.0,
      "lithology": "soil"
    },
    {
      "bed": 5,
      "base": 12.0,
      "top": 16.0,
      "thickness": 4.0,
      "lithology": "volcanic_breccia",
      "grain": "cobble"
    },
    {
      "bed": 6,
      "base": 16.0,
      "top": 21.0,
      "thickness": 5.0,
      "lithology": "basalt",
      "name": "F2"
    },
    {
      "bed": 7,
      "base": 21.0,
      "top": 22.5,
      "thickness": 1.5,
      "lithology": "soil"
    },
    {
      "bed": 8,
      "base": 22.5,
      "top": 26.5,
      "thickness": 4.0,
      "lithology": "andesite",
      "base_contact": "sharp",
      "name": "F3"
    },
    {
      "bed": 9,
      "base": 26.5,
      "top": 29.5,
      "thickness": 3.0,
      "lithology": "laterite"
    }
  ],
  "surfaces": [
    {
      "height": 3.0,
      "contact": "unconformity",
      "above_bed": 1
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        5,
        7
      ],
      "base": 12.0,
      "top": 22.5,
      "trend": "fining upward"
    }
  ],
  "marks": [
    {
      "height": 12.0,
      "kind": "sample",
      "label": "K-Ar 1"
    },
    {
      "height": 18.0,
      "kind": "sample",
      "label": "K-Ar 2"
    }
  ]
}
```

</details>
