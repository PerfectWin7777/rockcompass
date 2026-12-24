# grain_size

Particle-size distribution curves from a sieve analysis (masses or percentages) and hydrometer points: D10, D30, D60, Cu, Cc, fractions, Folk and Ward parameters, the Casagrande plasticity chart, and the USCS, AASHTO and GTR classes; statement or solution.

[All the tools](../README.md) · [Guide of `grain_size`](../../../src/rockcompass/tools/grain_size/guide.md)

[Beach sand folk ward](#beach-sand-folk-ward) · [Clay hydrometer and gravel](#clay-hydrometer-and-gravel) · [Complete](#complete) · [Fine soils french chart](#fine-soils-french-chart) · [Lateritic gravel gtr](#lateritic-gravel-gtr) · [Road materials astm](#road-materials-astm) · [Sandy soil sieve masses](#sandy-soil-sieve-masses) · [Statement sieve analysis](#statement-sieve-analysis)

## Beach sand folk ward

![grain_size / beach_sand_folk_ward](beach_sand_folk_ward.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Beach sand",
  "standard": "wentworth",
  "folk_ward": true,
  "classification": [],
  "samples": [
    {
      "name": "Beach",
      "total_mass": 250,
      "sieves": [
        [
          2,
          0
        ],
        [
          1.4,
          1.2
        ],
        [
          1,
          4.8
        ],
        [
          0.71,
          18.5
        ],
        [
          0.5,
          52.3
        ],
        [
          0.355,
          71.0
        ],
        [
          0.25,
          55.4
        ],
        [
          0.18,
          30.1
        ],
        [
          0.125,
          12.2
        ],
        [
          0.09,
          3.1
        ],
        [
          0.063,
          0.9
        ]
      ],
      "pan": 0.3
    }
  ],
  "show": {
    "histogram": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "wentworth",
  "classification": [],
  "samples": [
    {
      "name": "Beach",
      "total_mass": 250.0,
      "sieved_mass": 249.8,
      "table": [
        {
          "size": 2.0,
          "retained": 0.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 1.4,
          "retained": 1.2,
          "retained_percent": 0.48,
          "cumulative_retained_percent": 0.48,
          "passing": 99.52
        },
        {
          "size": 1.0,
          "retained": 4.8,
          "retained_percent": 1.92,
          "cumulative_retained_percent": 2.4,
          "passing": 97.6
        },
        {
          "size": 0.71,
          "retained": 18.5,
          "retained_percent": 7.4,
          "cumulative_retained_percent": 9.8,
          "passing": 90.2
        },
        {
          "size": 0.5,
          "retained": 52.3,
          "retained_percent": 20.92,
          "cumulative_retained_percent": 30.72,
          "passing": 69.28
        },
        {
          "size": 0.355,
          "retained": 71.0,
          "retained_percent": 28.4,
          "cumulative_retained_percent": 59.12,
          "passing": 40.88
        },
        {
          "size": 0.25,
          "retained": 55.4,
          "retained_percent": 22.16,
          "cumulative_retained_percent": 81.28,
          "passing": 18.72
        },
        {
          "size": 0.18,
          "retained": 30.1,
          "retained_percent": 12.04,
          "cumulative_retained_percent": 93.32,
          "passing": 6.68
        },
        {
          "size": 0.125,
          "retained": 12.2,
          "retained_percent": 4.88,
          "cumulative_retained_percent": 98.2,
          "passing": 1.8
        },
        {
          "size": 0.09,
          "retained": 3.1,
          "retained_percent": 1.24,
          "cumulative_retained_percent": 99.44,
          "passing": 0.56
        },
        {
          "size": 0.063,
          "retained": 0.9,
          "retained_percent": 0.36,
          "cumulative_retained_percent": 99.8,
          "passing": 0.2
        },
        {
          "size": 0.0,
          "retained": 0.3,
          "retained_percent": 0.12,
          "cumulative_retained_percent": 99.92,
          "passing": 0.0
        }
      ],
      "dmax_mm": 2.0,
      "percentiles_mm": {
        "D5": 0.166,
        "D10": 0.202,
        "D15": 0.231,
        "D16": 0.236,
        "D25": 0.28,
        "D30": 0.304,
        "D50": 0.397,
        "D60": 0.445,
        "D75": 0.543,
        "D84": 0.626,
        "D85": 0.637,
        "D90": 0.707,
        "D95": 0.84
      },
      "cu": 2.2,
      "cc": 1.02,
      "grading": "poorly graded",
      "trask_sorting": 1.39,
      "hazen_permeability_m_per_s": 0.000408,
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 0.0,
        "sand": 99.8,
        "silt": null,
        "clay": null
      },
      "fractions_other_standards": {
        "afnor": {
          "cobbles and boulders": 0.0,
          "gravel": 0.0,
          "sand": 99.8,
          "silt": null,
          "clay": null,
          "silt and clay": 0.2
        },
        "astm": {
          "cobbles and boulders": 0.0,
          "gravel": 0.0,
          "sand": 99.68,
          "fines": 0.316
        }
      },
      "passing_percent": {
        "80um": 0.368,
        "75um": 0.316,
        "2mm": 100.0,
        "4.75mm": 100.0,
        "0.425mm": 55.93
      },
      "folk_ward": {
        "phi": {
          "phi5": 0.251,
          "phi16": 0.676,
          "phi25": 0.882,
          "phi50": 1.332,
          "phi75": 1.835,
          "phi84": 2.083,
          "phi95": 2.587
        },
        "mean_phi": 1.364,
        "mean_mm": 0.3886,
        "mean_class": "medium sand",
        "median_phi": 1.332,
        "sorting": 0.706,
        "sorting_class": "moderately well sorted",
        "skewness": 0.071,
        "skewness_class": "symmetrical",
        "kurtosis": 1.004,
        "kurtosis_class": "mesokurtic"
      },
      "moments": {
        "mean_phi": 1.371,
        "sorting": 0.734,
        "skewness": 0.245,
        "kurtosis": 3.426,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    }
  ]
}
```

</details>

## Clay hydrometer and gravel

![grain_size / clay_hydrometer_and_gravel](clay_hydrometer_and_gravel.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Clayey soil and a well-graded gravel",
  "samples": [
    {
      "name": "Clay A",
      "passing": [
        [
          2,
          100
        ],
        [
          1,
          98
        ],
        [
          0.4,
          95
        ],
        [
          0.2,
          91
        ],
        [
          0.08,
          84
        ]
      ],
      "hydrometer": [
        [
          0.05,
          78
        ],
        [
          0.02,
          63
        ],
        [
          0.01,
          52
        ],
        [
          0.005,
          41
        ],
        [
          0.002,
          30
        ],
        [
          0.001,
          22
        ]
      ],
      "liquid_limit": 48,
      "plastic_limit": 22
    },
    {
      "name": "Gravel B",
      "passing": [
        [
          63,
          100
        ],
        [
          40,
          92
        ],
        [
          20,
          70
        ],
        [
          10,
          50
        ],
        [
          5,
          36
        ],
        [
          2,
          24
        ],
        [
          1,
          16
        ],
        [
          0.4,
          9
        ],
        [
          0.2,
          6
        ],
        [
          0.08,
          3
        ]
      ],
      "non_plastic": true
    }
  ],
  "classification": [
    "uscs",
    "aashto",
    "gtr"
  ],
  "show": {
    "histogram": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "afnor",
  "classification": [
    "uscs",
    "aashto",
    "gtr"
  ],
  "samples": [
    {
      "name": "Clay A",
      "table": [
        {
          "size": 2.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 1.0,
          "retained_percent": 2.0,
          "cumulative_retained_percent": 2.0,
          "passing": 98.0
        },
        {
          "size": 0.4,
          "retained_percent": 3.0,
          "cumulative_retained_percent": 5.0,
          "passing": 95.0
        },
        {
          "size": 0.2,
          "retained_percent": 4.0,
          "cumulative_retained_percent": 9.0,
          "passing": 91.0
        },
        {
          "size": 0.08,
          "retained_percent": 7.0,
          "cumulative_retained_percent": 16.0,
          "passing": 84.0
        }
      ],
      "dmax_mm": 2.0,
      "percentiles_mm": {
        "D25": 0.0013,
        "D30": 0.002,
        "D50": 0.00884,
        "D60": 0.0166,
        "D75": 0.0411,
        "D84": 0.08,
        "D85": 0.0886,
        "D90": 0.172,
        "D95": 0.4
      },
      "cu": null,
      "cc": null,
      "cu_note": "the curve stops at 22.0 % passing, above 10 %: D10, Cu and Cc need a finer sieve or a hydrometer test",
      "trask_sorting": 5.63,
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 0.0,
        "sand": 18.79,
        "silt": 51.21,
        "clay": 30.0
      },
      "fractions_other_standards": {
        "astm": {
          "cobbles and boulders": 0.0,
          "gravel": 0.0,
          "sand": 16.69,
          "fines": 83.31
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 0.0,
          "sand": 18.9,
          "silt": 43.35,
          "clay": 37.75
        }
      },
      "passing_percent": {
        "80um": 84.0,
        "75um": 83.31,
        "2mm": 100.0,
        "4.75mm": 100.0,
        "0.425mm": 95.27,
        "2um": 30.0
      },
      "plasticity": {
        "liquid_limit": 48.0,
        "plastic_limit": 22.0,
        "plasticity_index": 26.0,
        "a_line_pi": 20.4,
        "position": "above the A-line",
        "chart_zone": "CL",
        "plasticity": "highly plastic",
        "activity": 0.867,
        "activity_class": "normal"
      },
      "uscs": {
        "fines": 83.3,
        "sand": 16.7,
        "gravel": 0.0,
        "symbol": "CL",
        "name": "lean clay with sand"
      },
      "aashto": {
        "group": "A-7-6",
        "group_index": 23,
        "description": "clayey soil"
      },
      "gtr": {
        "dmax": 2.0,
        "passing_80um": 84.0,
        "passing_2mm": 100.0,
        "class": "A3",
        "basis": "Ip",
        "name": "clays and marly clays, very plastic silts"
      },
      "folk_ward": {
        "phi": {
          "phi5": 1.322,
          "phi16": 3.644,
          "phi25": 4.605,
          "phi50": 6.822,
          "phi75": 9.589
        },
        "percentiles_off_the_curve": [
          "phi84",
          "phi95"
        ]
      },
      "moments": {
        "mean_phi": 1.822,
        "sorting": 1.231,
        "skewness": -0.629,
        "kurtosis": 2.074,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    },
    {
      "name": "Gravel B",
      "table": [
        {
          "size": 63.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 40.0,
          "retained_percent": 8.0,
          "cumulative_retained_percent": 8.0,
          "passing": 92.0
        },
        {
          "size": 20.0,
          "retained_percent": 22.0,
          "cumulative_retained_percent": 30.0,
          "passing": 70.0
        },
        {
          "size": 10.0,
          "retained_percent": 20.0,
          "cumulative_retained_percent": 50.0,
          "passing": 50.0
        },
        {
          "size": 5.0,
          "retained_percent": 14.0,
          "cumulative_retained_percent": 64.0,
          "passing": 36.0
        },
        {
          "size": 2.0,
          "retained_percent": 12.0,
          "cumulative_retained_percent": 76.0,
          "passing": 24.0
        },
        {
          "size": 1.0,
          "retained_percent": 8.0,
          "cumulative_retained_percent": 84.0,
          "passing": 16.0
        },
        {
          "size": 0.4,
          "retained_percent": 7.0,
          "cumulative_retained_percent": 91.0,
          "passing": 9.0
        },
        {
          "size": 0.2,
          "retained_percent": 3.0,
          "cumulative_retained_percent": 94.0,
          "passing": 6.0
        },
        {
          "size": 0.08,
          "retained_percent": 3.0,
          "cumulative_retained_percent": 97.0,
          "passing": 3.0
        }
      ],
      "dmax_mm": 63.0,
      "percentiles_mm": {
        "D5": 0.151,
        "D10": 0.47,
        "D15": 0.898,
        "D16": 1.0,
        "D25": 2.17,
        "D30": 3.29,
        "D50": 10.0,
        "D60": 14.38,
        "D75": 23.37,
        "D84": 30.49,
        "D85": 31.44,
        "D90": 37.07,
        "D95": 46.17
      },
      "cu": 30.63,
      "cc": 1.6,
      "grading": "well graded",
      "trask_sorting": 3.28,
      "hazen_note": "Hazen's k = 0.01 D10^2 (m/s) holds for clean uniform sands only (0.1 <= D10 <= 3 mm, Cu < 5)",
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 76.0,
        "sand": null,
        "sand down to 0.08 mm": 21.0,
        "finer than 0.08 mm": 3.0,
        "silt": null,
        "clay": null
      },
      "fractions_other_standards": {
        "astm": {
          "cobbles and boulders": 0.0,
          "gravel": 64.84,
          "sand": null,
          "sand down to 0.08 mm": 32.16,
          "finer than 0.08 mm": 3.0,
          "fines": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 76.0,
          "sand": null,
          "sand down to 0.08 mm": 21.0,
          "finer than 0.08 mm": 3.0,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 3.0,
        "2mm": 24.0,
        "4.75mm": 35.16,
        "0.425mm": 9.37
      },
      "plasticity": {
        "liquid_limit": null,
        "plastic_limit": null,
        "plasticity_index": 0.0,
        "non_plastic": true
      },
      "uscs": {
        "fines": 3.0,
        "sand": 32.2,
        "gravel": 64.8,
        "note": "the 80 um sieve stands in for 0.075 mm",
        "symbol": "GW",
        "name": "well-graded gravel with sand"
      },
      "aashto": {
        "group": "A-1-a",
        "group_index": 0,
        "description": "stone fragments, gravel and sand",
        "note": "the 80 um sieve stands in for 0.075 mm"
      },
      "gtr": {
        "dmax": 63.0,
        "passing_80um": 3.0,
        "passing_2mm": 24.0,
        "fraction_0_50": 96.3,
        "c_note": "C1 when the 0/50 mm fraction is above 60 to 80 %, C2 below",
        "fraction_0_50_class": [
          "D2",
          "B3",
          "B4"
        ],
        "class": "C1",
        "name": "coarse soil with fines",
        "missing": "the class of the 0/50 mm fraction (VBS (methylene blue value))"
      },
      "folk_ward": {
        "phi": {
          "phi5": -5.529,
          "phi16": -4.93,
          "phi25": -4.547,
          "phi50": -3.322,
          "phi75": -1.119,
          "phi84": 0.0,
          "phi95": 2.731
        },
        "mean_phi": -2.751,
        "mean_mm": 6.7306,
        "mean_class": "pebbles",
        "median_phi": -3.322,
        "sorting": 2.484,
        "sorting_class": "very poorly sorted",
        "skewness": 0.407,
        "skewness_class": "very fine skewed",
        "kurtosis": 0.988,
        "kurtosis_class": "mesokurtic"
      },
      "moments": {
        "mean_phi": -2.805,
        "sorting": 2.229,
        "skewness": 0.839,
        "kurtosis": 2.885,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    }
  ]
}
```

</details>

## Complete

![grain_size / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Sandy soil: sieve analysis by masses",
  "samples": [
    {
      "liquid_limit": 32,
      "plastic_limit": 21,
      "plasticity_index": 11,
      "name": "S1",
      "sieves": [
        {
          "size": 20,
          "retained": 0
        },
        {
          "size": 10,
          "retained": 85
        },
        {
          "size": 5,
          "retained": 210
        },
        {
          "size": 2,
          "retained": 330
        },
        {
          "size": 1,
          "retained": 280
        },
        {
          "size": 0.5,
          "retained": 300
        },
        {
          "size": 0.25,
          "retained": 260
        },
        {
          "size": 0.125,
          "retained": 180
        },
        {
          "size": 0.08,
          "retained": 95
        }
      ],
      "pan": 255,
      "total_mass": 2000
    }
  ],
  "standard": "afnor",
  "classification": [
    "uscs",
    "gtr"
  ],
  "direction": "increasing",
  "width": 15,
  "height": 8,
  "language": "en",
  "statement": false,
  "show": {
    "points": true,
    "d_values": true,
    "fractions": true,
    "results": true,
    "table": true,
    "histogram": true,
    "sieve_numbers": false,
    "grid": true
  },
  "style": {
    "S_1": {
      "color": "blue!80!black",
      "width": 1.8
    },
    "S1_points": {
      "fill": "white",
      "color": "blue!80!black"
    },
    "d_values": {
      "color": "red!80!black"
    },
    "fractions": {
      "fill": "yellow!20"
    },
    "S1_bars": {
      "fill": "teal!40"
    },
    "minor_grid": false,
    "grid": {
      "color": "gray!40"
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
  "standard": "afnor",
  "classification": [
    "uscs",
    "gtr"
  ],
  "samples": [
    {
      "name": "S1",
      "total_mass": 2000.0,
      "sieved_mass": 1995.0,
      "table": [
        {
          "size": 20.0,
          "retained": 0.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 10.0,
          "retained": 85.0,
          "retained_percent": 4.25,
          "cumulative_retained_percent": 4.25,
          "passing": 95.75
        },
        {
          "size": 5.0,
          "retained": 210.0,
          "retained_percent": 10.5,
          "cumulative_retained_percent": 14.75,
          "passing": 85.25
        },
        {
          "size": 2.0,
          "retained": 330.0,
          "retained_percent": 16.5,
          "cumulative_retained_percent": 31.25,
          "passing": 68.75
        },
        {
          "size": 1.0,
          "retained": 280.0,
          "retained_percent": 14.0,
          "cumulative_retained_percent": 45.25,
          "passing": 54.75
        },
        {
          "size": 0.5,
          "retained": 300.0,
          "retained_percent": 15.0,
          "cumulative_retained_percent": 60.25,
          "passing": 39.75
        },
        {
          "size": 0.25,
          "retained": 260.0,
          "retained_percent": 13.0,
          "cumulative_retained_percent": 73.25,
          "passing": 26.75
        },
        {
          "size": 0.125,
          "retained": 180.0,
          "retained_percent": 9.0,
          "cumulative_retained_percent": 82.25,
          "passing": 17.75
        },
        {
          "size": 0.08,
          "retained": 95.0,
          "retained_percent": 4.75,
          "cumulative_retained_percent": 87.0,
          "passing": 13.0
        },
        {
          "size": 0.0,
          "retained": 255.0,
          "retained_percent": 12.75,
          "cumulative_retained_percent": 99.75,
          "passing": 0.0
        }
      ],
      "dmax_mm": 20.0,
      "percentiles_mm": {
        "D15": 0.097,
        "D16": 0.107,
        "D25": 0.223,
        "D30": 0.303,
        "D50": 0.803,
        "D60": 1.29,
        "D75": 2.79,
        "D84": 4.64,
        "D85": 4.93,
        "D90": 6.64,
        "D95": 9.36
      },
      "cu": null,
      "cc": null,
      "cu_note": "the curve stops at 13.0 % passing, above 10 %: D10, Cu and Cc need a finer sieve or a hydrometer test",
      "trask_sorting": 3.54,
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 31.25,
        "sand": null,
        "sand down to 0.08 mm": 55.75,
        "finer than 0.08 mm": 13.0,
        "silt": null,
        "clay": null
      },
      "fractions_other_standards": {
        "astm": {
          "cobbles and boulders": 0.0,
          "gravel": 15.61,
          "sand": null,
          "sand down to 0.08 mm": 71.39,
          "finer than 0.08 mm": 13.0,
          "fines": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 31.25,
          "sand": null,
          "sand down to 0.08 mm": 55.75,
          "finer than 0.08 mm": 13.0,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 13.0,
        "2mm": 68.75,
        "4.75mm": 84.39,
        "0.425mm": 36.48
      },
      "plasticity": {
        "liquid_limit": 32.0,
        "plastic_limit": 21.0,
        "plasticity_index": 11.0,
        "a_line_pi": 8.8,
        "position": "above the A-line",
        "chart_zone": "CL",
        "plasticity": "plastic"
      },
      "uscs": {
        "fines": 13.0,
        "sand": 71.4,
        "gravel": 15.6,
        "note": "the 80 um sieve stands in for 0.075 mm",
        "symbol": "SC",
        "name": "clayey sand with gravel"
      },
      "gtr": {
        "dmax": 20.0,
        "passing_80um": 13.0,
        "passing_2mm": 68.7,
        "class": "B5",
        "name": "very silty sands and gravels"
      },
      "folk_ward": {
        "phi": {
          "phi5": -3.226,
          "phi16": -2.214,
          "phi25": -1.48,
          "phi50": 0.317,
          "phi75": 2.167,
          "phi84": 3.227
        },
        "mean_phi": 0.443,
        "mean_mm": 0.7355,
        "mean_class": "coarse sand",
        "median_phi": 0.317,
        "graphic_sorting": 2.72,
        "percentiles_off_the_curve": [
          "phi95"
        ]
      },
      "moments": {
        "mean_phi": 0.379,
        "sorting": 2.329,
        "skewness": 0.076,
        "kurtosis": 1.991,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    }
  ]
}
```

</details>

## Fine soils french chart

![grain_size / fine_soils_french_chart](fine_soils_french_chart.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Fine soils on the Casagrande chart",
  "language": "fr",
  "samples": [
    {
      "name": "Clay A",
      "liquid_limit": 62,
      "plastic_limit": 27
    },
    {
      "name": "Silt B",
      "liquid_limit": 35,
      "plastic_limit": 27
    },
    {
      "name": "Clay C",
      "liquid_limit": 30,
      "plastic_limit": 14
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "afnor",
  "classification": [
    "uscs",
    "gtr"
  ],
  "samples": [
    {
      "name": "Clay A",
      "plasticity": {
        "liquid_limit": 62.0,
        "plastic_limit": 27.0,
        "plasticity_index": 35.0,
        "a_line_pi": 30.7,
        "position": "above the A-line",
        "chart_zone": "CH",
        "plasticity": "highly plastic"
      },
      "uscs": {
        "symbol": "CH",
        "name": "fat clay",
        "basis": "limits only (no grading)"
      },
      "gtr": {
        "class": null,
        "missing": "the grading (Dmax and the passing at 80 um)",
        "if_fine": "A3"
      }
    },
    {
      "name": "Silt B",
      "plasticity": {
        "liquid_limit": 35.0,
        "plastic_limit": 27.0,
        "plasticity_index": 8.0,
        "a_line_pi": 10.9,
        "position": "below the A-line",
        "chart_zone": "ML",
        "plasticity": "plastic"
      },
      "uscs": {
        "symbol": "ML",
        "name": "silt",
        "basis": "limits only (no grading)"
      },
      "gtr": {
        "class": null,
        "missing": "the grading (Dmax and the passing at 80 um)",
        "if_fine": "A1"
      }
    },
    {
      "name": "Clay C",
      "plasticity": {
        "liquid_limit": 30.0,
        "plastic_limit": 14.0,
        "plasticity_index": 16.0,
        "a_line_pi": 7.3,
        "position": "above the A-line",
        "chart_zone": "CL",
        "plasticity": "plastic"
      },
      "uscs": {
        "symbol": "CL",
        "name": "lean clay",
        "basis": "limits only (no grading)"
      },
      "gtr": {
        "class": null,
        "missing": "the grading (Dmax and the passing at 80 um)",
        "if_fine": "A2"
      }
    }
  ]
}
```

</details>

## Lateritic gravel gtr

![grain_size / lateritic_gravel_gtr](lateritic_gravel_gtr.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Lateritic gravel, Douala (GTR)",
  "language": "fr",
  "classification": [
    "gtr",
    "uscs"
  ],
  "samples": [
    {
      "name": "Laterite",
      "total_mass": 5000,
      "sieves": [
        [
          31.5,
          0
        ],
        [
          20,
          410
        ],
        [
          10,
          980
        ],
        [
          5,
          720
        ],
        [
          2,
          610
        ],
        [
          1,
          330
        ],
        [
          0.4,
          410
        ],
        [
          0.2,
          250
        ],
        [
          0.08,
          290
        ]
      ],
      "pan": 995,
      "liquid_limit": 41,
      "plastic_limit": 24,
      "vbs": 1.8
    }
  ],
  "show": {
    "table": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "afnor",
  "classification": [
    "gtr",
    "uscs"
  ],
  "samples": [
    {
      "name": "Laterite",
      "total_mass": 5000.0,
      "sieved_mass": 4995.0,
      "table": [
        {
          "size": 31.5,
          "retained": 0.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 20.0,
          "retained": 410.0,
          "retained_percent": 8.2,
          "cumulative_retained_percent": 8.2,
          "passing": 91.8
        },
        {
          "size": 10.0,
          "retained": 980.0,
          "retained_percent": 19.6,
          "cumulative_retained_percent": 27.8,
          "passing": 72.2
        },
        {
          "size": 5.0,
          "retained": 720.0,
          "retained_percent": 14.4,
          "cumulative_retained_percent": 42.2,
          "passing": 57.8
        },
        {
          "size": 2.0,
          "retained": 610.0,
          "retained_percent": 12.2,
          "cumulative_retained_percent": 54.4,
          "passing": 45.6
        },
        {
          "size": 1.0,
          "retained": 330.0,
          "retained_percent": 6.6,
          "cumulative_retained_percent": 61.0,
          "passing": 39.0
        },
        {
          "size": 0.4,
          "retained": 410.0,
          "retained_percent": 8.2,
          "cumulative_retained_percent": 69.2,
          "passing": 30.8
        },
        {
          "size": 0.2,
          "retained": 250.0,
          "retained_percent": 5.0,
          "cumulative_retained_percent": 74.2,
          "passing": 25.8
        },
        {
          "size": 0.08,
          "retained": 290.0,
          "retained_percent": 5.8,
          "cumulative_retained_percent": 80.0,
          "passing": 20.0
        },
        {
          "size": 0.0,
          "retained": 995.0,
          "retained_percent": 19.9,
          "cumulative_retained_percent": 99.9,
          "passing": 0.0
        }
      ],
      "dmax_mm": 31.5,
      "percentiles_mm": {
        "D25": 0.177,
        "D30": 0.361,
        "D50": 2.91,
        "D60": 5.66,
        "D75": 11.13,
        "D84": 15.05,
        "D85": 15.56,
        "D90": 18.59,
        "D95": 23.43
      },
      "cu": null,
      "cc": null,
      "cu_note": "the curve stops at 20.0 % passing, above 10 %: D10, Cu and Cc need a finer sieve or a hydrometer test",
      "trask_sorting": 7.92,
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 54.4,
        "sand": null,
        "sand down to 0.08 mm": 25.6,
        "finer than 0.08 mm": 20.0,
        "silt": null,
        "clay": null
      },
      "fractions_other_standards": {
        "astm": {
          "cobbles and boulders": 0.0,
          "gravel": 43.06,
          "sand": null,
          "sand down to 0.08 mm": 36.94,
          "finer than 0.08 mm": 20.0,
          "fines": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 54.4,
          "sand": null,
          "sand down to 0.08 mm": 25.6,
          "finer than 0.08 mm": 20.0,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 20.0,
        "2mm": 45.6,
        "4.75mm": 56.94,
        "0.425mm": 31.3
      },
      "plasticity": {
        "liquid_limit": 41.0,
        "plastic_limit": 24.0,
        "plasticity_index": 17.0,
        "a_line_pi": 15.3,
        "position": "above the A-line",
        "chart_zone": "CL",
        "plasticity": "highly plastic"
      },
      "vbs": 1.8,
      "uscs": {
        "fines": 20.0,
        "sand": 36.9,
        "gravel": 43.1,
        "note": "the 80 um sieve stands in for 0.075 mm",
        "symbol": "GC",
        "name": "clayey gravel with sand"
      },
      "gtr": {
        "dmax": 31.5,
        "passing_80um": 20.0,
        "passing_2mm": 45.6,
        "class": "B6",
        "name": "clayey to very clayey sands and gravels"
      },
      "folk_ward": {
        "phi": {
          "phi5": -4.55,
          "phi16": -3.911,
          "phi25": -3.476,
          "phi50": -1.54,
          "phi75": 2.495
        },
        "percentiles_off_the_curve": [
          "phi84",
          "phi95"
        ]
      },
      "moments": {
        "mean_phi": -0.63,
        "sorting": 3.144,
        "skewness": 0.385,
        "kurtosis": 1.644,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    }
  ]
}
```

</details>

## Road materials astm

![grain_size / road_materials_astm](road_materials_astm.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Road materials (ASTM sieves)",
  "standard": "astm",
  "direction": "decreasing",
  "classification": [
    "uscs",
    "aashto"
  ],
  "samples": [
    {
      "name": "Crushed stone",
      "passing": [
        [
          "1.5in",
          100
        ],
        [
          "1in",
          88
        ],
        [
          "3/4in",
          76
        ],
        [
          "3/8in",
          55
        ],
        [
          "no4",
          41
        ],
        [
          "no10",
          28
        ],
        [
          "no40",
          14
        ],
        [
          "no200",
          6
        ]
      ],
      "liquid_limit": 22,
      "plastic_limit": 19
    },
    {
      "name": "River sand",
      "passing": [
        [
          "3/8in",
          100
        ],
        [
          "no4",
          97
        ],
        [
          "no10",
          88
        ],
        [
          "no40",
          62
        ],
        [
          "no100",
          14
        ],
        [
          "no200",
          4
        ]
      ],
      "non_plastic": true
    },
    {
      "name": "Silty clay",
      "passing": [
        [
          "no10",
          100
        ],
        [
          "no40",
          96
        ],
        [
          "no200",
          72
        ]
      ],
      "liquid_limit": 36,
      "plastic_limit": 21
    }
  ],
  "show": {
    "sieve_numbers": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "astm",
  "classification": [
    "uscs",
    "aashto"
  ],
  "samples": [
    {
      "name": "Crushed stone",
      "table": [
        {
          "size": 37.5,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 25.0,
          "retained_percent": 12.0,
          "cumulative_retained_percent": 12.0,
          "passing": 88.0
        },
        {
          "size": 19.0,
          "retained_percent": 12.0,
          "cumulative_retained_percent": 24.0,
          "passing": 76.0
        },
        {
          "size": 9.5,
          "retained_percent": 21.0,
          "cumulative_retained_percent": 45.0,
          "passing": 55.0
        },
        {
          "size": 4.75,
          "retained_percent": 14.0,
          "cumulative_retained_percent": 59.0,
          "passing": 41.0
        },
        {
          "size": 2.0,
          "retained_percent": 13.0,
          "cumulative_retained_percent": 72.0,
          "passing": 28.0
        },
        {
          "size": 0.425,
          "retained_percent": 14.0,
          "cumulative_retained_percent": 86.0,
          "passing": 14.0
        },
        {
          "size": 0.075,
          "retained_percent": 8.0,
          "cumulative_retained_percent": 94.0,
          "passing": 6.0
        }
      ],
      "dmax_mm": 37.5,
      "percentiles_mm": {
        "D10": 0.2,
        "D15": 0.491,
        "D16": 0.563,
        "D25": 1.54,
        "D30": 2.34,
        "D50": 7.65,
        "D60": 11.49,
        "D75": 18.49,
        "D84": 22.74,
        "D85": 23.25,
        "D90": 26.48,
        "D95": 31.34
      },
      "cu": 57.31,
      "cc": 2.38,
      "grading": "well graded",
      "trask_sorting": 3.47,
      "hazen_note": "Hazen's k = 0.01 D10^2 (m/s) holds for clean uniform sands only (0.1 <= D10 <= 3 mm, Cu < 5)",
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 59.0,
        "sand": 35.0,
        "fines": 6.0
      },
      "fractions_other_standards": {
        "afnor": {
          "cobbles and boulders": 0.0,
          "gravel": 72.0,
          "sand": null,
          "sand down to 0.075 mm": 22.0,
          "finer than 0.075 mm": 6.0,
          "silt": null,
          "clay": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 72.0,
          "sand": null,
          "sand down to 0.075 mm": 22.0,
          "finer than 0.075 mm": 6.0,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 6.29,
        "75um": 6.0,
        "2mm": 28.0,
        "4.75mm": 41.0,
        "0.425mm": 14.0
      },
      "plasticity": {
        "liquid_limit": 22.0,
        "plastic_limit": 19.0,
        "plasticity_index": 3.0,
        "a_line_pi": 1.5,
        "position": "above the A-line",
        "chart_zone": "ML",
        "plasticity": "slightly plastic"
      },
      "uscs": {
        "fines": 6.0,
        "sand": 35.0,
        "gravel": 59.0,
        "symbol": "GW-GM",
        "name": "well-graded gravel with silt and sand",
        "dual": true
      },
      "aashto": {
        "group": "A-1-a",
        "group_index": 0,
        "description": "stone fragments, gravel and sand"
      },
      "folk_ward": {
        "phi": {
          "phi5": -4.97,
          "phi16": -4.507,
          "phi25": -4.209,
          "phi50": -2.936,
          "phi75": -0.621,
          "phi84": 0.829
        },
        "mean_phi": -2.205,
        "mean_mm": 4.6104,
        "mean_class": "pebbles",
        "median_phi": -2.936,
        "graphic_sorting": 2.668,
        "percentiles_off_the_curve": [
          "phi95"
        ]
      },
      "moments": {
        "mean_phi": -2.44,
        "sorting": 2.199,
        "skewness": 0.866,
        "kurtosis": 2.745,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    },
    {
      "name": "River sand",
      "table": [
        {
          "size": 9.5,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 4.75,
          "retained_percent": 3.0,
          "cumulative_retained_percent": 3.0,
          "passing": 97.0
        },
        {
          "size": 2.0,
          "retained_percent": 9.0,
          "cumulative_retained_percent": 12.0,
          "passing": 88.0
        },
        {
          "size": 0.425,
          "retained_percent": 26.0,
          "cumulative_retained_percent": 38.0,
          "passing": 62.0
        },
        {
          "size": 0.15,
          "retained_percent": 48.0,
          "cumulative_retained_percent": 86.0,
          "passing": 14.0
        },
        {
          "size": 0.075,
          "retained_percent": 10.0,
          "cumulative_retained_percent": 96.0,
          "passing": 4.0
        }
      ],
      "dmax_mm": 9.5,
      "percentiles_mm": {
        "D5": 0.0811,
        "D10": 0.126,
        "D15": 0.155,
        "D16": 0.159,
        "D25": 0.197,
        "D30": 0.218,
        "D50": 0.319,
        "D60": 0.401,
        "D75": 0.737,
        "D84": 1.45,
        "D85": 1.58,
        "D90": 2.33,
        "D95": 3.72
      },
      "cu": 3.17,
      "cc": 0.936,
      "grading": "poorly graded",
      "trask_sorting": 1.93,
      "hazen_permeability_m_per_s": 0.00016,
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 3.0,
        "sand": 93.0,
        "fines": 4.0
      },
      "fractions_other_standards": {
        "afnor": {
          "cobbles and boulders": 0.0,
          "gravel": 12.0,
          "sand": null,
          "sand down to 0.075 mm": 84.0,
          "finer than 0.075 mm": 4.0,
          "silt": null,
          "clay": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 12.0,
          "sand": null,
          "sand down to 0.075 mm": 84.0,
          "finer than 0.075 mm": 4.0,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 4.84,
        "75um": 4.0,
        "2mm": 88.0,
        "4.75mm": 97.0,
        "0.425mm": 62.0
      },
      "plasticity": {
        "liquid_limit": null,
        "plastic_limit": null,
        "plasticity_index": 0.0,
        "non_plastic": true
      },
      "uscs": {
        "fines": 4.0,
        "sand": 93.0,
        "gravel": 3.0,
        "symbol": "SP",
        "name": "poorly graded sand"
      },
      "aashto": {
        "group": "A-3",
        "group_index": 0,
        "description": "fine sand"
      },
      "folk_ward": {
        "phi": {
          "phi5": -1.896,
          "phi16": -0.533,
          "phi25": 0.44,
          "phi50": 1.651,
          "phi75": 2.343,
          "phi84": 2.649,
          "phi95": 3.625
        },
        "mean_phi": 1.255,
        "mean_mm": 0.4189,
        "mean_class": "medium sand",
        "median_phi": 1.651,
        "sorting": 1.632,
        "sorting_class": "poorly sorted",
        "skewness": -0.329,
        "skewness_class": "very coarse skewed",
        "kurtosis": 1.189,
        "kurtosis_class": "leptokurtic"
      },
      "moments": {
        "mean_phi": 1.124,
        "sorting": 1.512,
        "skewness": -0.789,
        "kurtosis": 2.866,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    },
    {
      "name": "Silty clay",
      "table": [
        {
          "size": 2.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 0.425,
          "retained_percent": 4.0,
          "cumulative_retained_percent": 4.0,
          "passing": 96.0
        },
        {
          "size": 0.075,
          "retained_percent": 24.0,
          "cumulative_retained_percent": 28.0,
          "passing": 72.0
        }
      ],
      "dmax_mm": 2.0,
      "percentiles_mm": {
        "D75": 0.0922,
        "D84": 0.163,
        "D85": 0.174,
        "D90": 0.244,
        "D95": 0.377
      },
      "cu": null,
      "cc": null,
      "cu_note": "the curve stops at 72.0 % passing, above 10 %: D10, Cu and Cc need a finer sieve or a hydrometer test",
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 0.0,
        "sand": 28.0,
        "fines": 72.0
      },
      "fractions_other_standards": {
        "afnor": {
          "cobbles and boulders": 0.0,
          "gravel": 0.0,
          "sand": null,
          "sand down to 0.075 mm": 28.0,
          "finer than 0.075 mm": 72.0,
          "silt": null,
          "clay": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 0.0,
          "sand": null,
          "sand down to 0.075 mm": 28.0,
          "finer than 0.075 mm": 72.0,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 72.91,
        "75um": 72.0,
        "2mm": 100.0,
        "4.75mm": 100.0,
        "0.425mm": 96.0
      },
      "plasticity": {
        "liquid_limit": 36.0,
        "plastic_limit": 21.0,
        "plasticity_index": 15.0,
        "a_line_pi": 11.7,
        "position": "above the A-line",
        "chart_zone": "CL",
        "plasticity": "plastic"
      },
      "uscs": {
        "fines": 72.0,
        "sand": 28.0,
        "gravel": 0.0,
        "symbol": "CL",
        "name": "lean clay with sand"
      },
      "aashto": {
        "group": "A-6",
        "group_index": 10,
        "description": "clayey soil"
      },
      "folk_ward": {
        "phi": {
          "phi5": 1.409,
          "phi16": 2.615,
          "phi25": 3.439
        },
        "percentiles_off_the_curve": [
          "phi50",
          "phi75",
          "phi84",
          "phi95"
        ]
      },
      "moments": {
        "mean_phi": 2.147,
        "sorting": 0.829,
        "skewness": -2.041,
        "kurtosis": 5.167,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    }
  ]
}
```

</details>

## Sandy soil sieve masses

![grain_size / sandy_soil_sieve_masses](sandy_soil_sieve_masses.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Sandy soil: sieve analysis by masses",
  "samples": [
    {
      "name": "S1",
      "total_mass": 2000,
      "sieves": [
        [
          20,
          0
        ],
        [
          10,
          85
        ],
        [
          5,
          210
        ],
        [
          2,
          330
        ],
        [
          1,
          280
        ],
        [
          0.5,
          300
        ],
        [
          0.25,
          260
        ],
        [
          0.125,
          180
        ],
        [
          0.08,
          95
        ]
      ],
      "pan": 255,
      "liquid_limit": 32,
      "plastic_limit": 21
    }
  ],
  "show": {
    "table": true,
    "histogram": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "afnor",
  "classification": [
    "uscs",
    "gtr"
  ],
  "samples": [
    {
      "name": "S1",
      "total_mass": 2000.0,
      "sieved_mass": 1995.0,
      "table": [
        {
          "size": 20.0,
          "retained": 0.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 10.0,
          "retained": 85.0,
          "retained_percent": 4.25,
          "cumulative_retained_percent": 4.25,
          "passing": 95.75
        },
        {
          "size": 5.0,
          "retained": 210.0,
          "retained_percent": 10.5,
          "cumulative_retained_percent": 14.75,
          "passing": 85.25
        },
        {
          "size": 2.0,
          "retained": 330.0,
          "retained_percent": 16.5,
          "cumulative_retained_percent": 31.25,
          "passing": 68.75
        },
        {
          "size": 1.0,
          "retained": 280.0,
          "retained_percent": 14.0,
          "cumulative_retained_percent": 45.25,
          "passing": 54.75
        },
        {
          "size": 0.5,
          "retained": 300.0,
          "retained_percent": 15.0,
          "cumulative_retained_percent": 60.25,
          "passing": 39.75
        },
        {
          "size": 0.25,
          "retained": 260.0,
          "retained_percent": 13.0,
          "cumulative_retained_percent": 73.25,
          "passing": 26.75
        },
        {
          "size": 0.125,
          "retained": 180.0,
          "retained_percent": 9.0,
          "cumulative_retained_percent": 82.25,
          "passing": 17.75
        },
        {
          "size": 0.08,
          "retained": 95.0,
          "retained_percent": 4.75,
          "cumulative_retained_percent": 87.0,
          "passing": 13.0
        },
        {
          "size": 0.0,
          "retained": 255.0,
          "retained_percent": 12.75,
          "cumulative_retained_percent": 99.75,
          "passing": 0.0
        }
      ],
      "dmax_mm": 20.0,
      "percentiles_mm": {
        "D15": 0.097,
        "D16": 0.107,
        "D25": 0.223,
        "D30": 0.303,
        "D50": 0.803,
        "D60": 1.29,
        "D75": 2.79,
        "D84": 4.64,
        "D85": 4.93,
        "D90": 6.64,
        "D95": 9.36
      },
      "cu": null,
      "cc": null,
      "cu_note": "the curve stops at 13.0 % passing, above 10 %: D10, Cu and Cc need a finer sieve or a hydrometer test",
      "trask_sorting": 3.54,
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 31.25,
        "sand": null,
        "sand down to 0.08 mm": 55.75,
        "finer than 0.08 mm": 13.0,
        "silt": null,
        "clay": null
      },
      "fractions_other_standards": {
        "astm": {
          "cobbles and boulders": 0.0,
          "gravel": 15.61,
          "sand": null,
          "sand down to 0.08 mm": 71.39,
          "finer than 0.08 mm": 13.0,
          "fines": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 31.25,
          "sand": null,
          "sand down to 0.08 mm": 55.75,
          "finer than 0.08 mm": 13.0,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 13.0,
        "2mm": 68.75,
        "4.75mm": 84.39,
        "0.425mm": 36.48
      },
      "plasticity": {
        "liquid_limit": 32.0,
        "plastic_limit": 21.0,
        "plasticity_index": 11.0,
        "a_line_pi": 8.8,
        "position": "above the A-line",
        "chart_zone": "CL",
        "plasticity": "plastic"
      },
      "uscs": {
        "fines": 13.0,
        "sand": 71.4,
        "gravel": 15.6,
        "note": "the 80 um sieve stands in for 0.075 mm",
        "symbol": "SC",
        "name": "clayey sand with gravel"
      },
      "gtr": {
        "dmax": 20.0,
        "passing_80um": 13.0,
        "passing_2mm": 68.7,
        "class": "B5",
        "name": "very silty sands and gravels"
      },
      "folk_ward": {
        "phi": {
          "phi5": -3.226,
          "phi16": -2.214,
          "phi25": -1.48,
          "phi50": 0.317,
          "phi75": 2.167,
          "phi84": 3.227
        },
        "mean_phi": 0.443,
        "mean_mm": 0.7355,
        "mean_class": "coarse sand",
        "median_phi": 0.317,
        "graphic_sorting": 2.72,
        "percentiles_off_the_curve": [
          "phi95"
        ]
      },
      "moments": {
        "mean_phi": 0.379,
        "sorting": 2.329,
        "skewness": 0.076,
        "kurtosis": 1.991,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    }
  ]
}
```

</details>

## Statement sieve analysis

![grain_size / statement_sieve_analysis](statement_sieve_analysis.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: sieve analysis",
  "statement": true,
  "samples": [
    {
      "name": "Sample 1",
      "total_mass": 1500,
      "sieves": [
        [
          10,
          0
        ],
        [
          5,
          45
        ],
        [
          2,
          160
        ],
        [
          1,
          270
        ],
        [
          0.5,
          330
        ],
        [
          0.25,
          290
        ],
        [
          0.125,
          200
        ],
        [
          0.08,
          90
        ]
      ],
      "pan": 110,
      "liquid_limit": 28,
      "plastic_limit": 19
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "afnor",
  "classification": [
    "uscs",
    "gtr"
  ],
  "samples": [
    {
      "name": "Sample 1",
      "total_mass": 1500.0,
      "sieved_mass": 1495.0,
      "table": [
        {
          "size": 10.0,
          "retained": 0.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 5.0,
          "retained": 45.0,
          "retained_percent": 3.0,
          "cumulative_retained_percent": 3.0,
          "passing": 97.0
        },
        {
          "size": 2.0,
          "retained": 160.0,
          "retained_percent": 10.667,
          "cumulative_retained_percent": 13.667,
          "passing": 86.333
        },
        {
          "size": 1.0,
          "retained": 270.0,
          "retained_percent": 18.0,
          "cumulative_retained_percent": 31.667,
          "passing": 68.333
        },
        {
          "size": 0.5,
          "retained": 330.0,
          "retained_percent": 22.0,
          "cumulative_retained_percent": 53.667,
          "passing": 46.333
        },
        {
          "size": 0.25,
          "retained": 290.0,
          "retained_percent": 19.333,
          "cumulative_retained_percent": 73.0,
          "passing": 27.0
        },
        {
          "size": 0.125,
          "retained": 200.0,
          "retained_percent": 13.333,
          "cumulative_retained_percent": 86.333,
          "passing": 13.667
        },
        {
          "size": 0.08,
          "retained": 90.0,
          "retained_percent": 6.0,
          "cumulative_retained_percent": 92.333,
          "passing": 7.667
        },
        {
          "size": 0.0,
          "retained": 110.0,
          "retained_percent": 7.333,
          "cumulative_retained_percent": 99.667,
          "passing": 0.0
        }
      ],
      "dmax_mm": 10.0,
      "percentiles_mm": {
        "D10": 0.0961,
        "D15": 0.136,
        "D16": 0.144,
        "D25": 0.229,
        "D30": 0.282,
        "D50": 0.563,
        "D60": 0.765,
        "D75": 1.26,
        "D84": 1.79,
        "D85": 1.87,
        "D90": 2.5,
        "D95": 3.93
      },
      "cu": 7.96,
      "cc": 1.08,
      "grading": "well graded",
      "trask_sorting": 2.35,
      "hazen_note": "Hazen's k = 0.01 D10^2 (m/s) holds for clean uniform sands only (0.1 <= D10 <= 3 mm, Cu < 5)",
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 13.67,
        "sand": null,
        "sand down to 0.08 mm": 78.67,
        "finer than 0.08 mm": 7.67,
        "silt": null,
        "clay": null
      },
      "fractions_other_standards": {
        "astm": {
          "cobbles and boulders": 0.0,
          "gravel": 3.41,
          "sand": null,
          "sand down to 0.08 mm": 88.92,
          "finer than 0.08 mm": 7.67,
          "fines": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 13.67,
          "sand": null,
          "sand down to 0.08 mm": 78.67,
          "finer than 0.08 mm": 7.67,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 7.67,
        "2mm": 86.33,
        "4.75mm": 96.59,
        "0.425mm": 41.49
      },
      "plasticity": {
        "liquid_limit": 28.0,
        "plastic_limit": 19.0,
        "plasticity_index": 9.0,
        "a_line_pi": 5.8,
        "position": "above the A-line",
        "chart_zone": "CL",
        "plasticity": "plastic"
      },
      "uscs": {
        "fines": 7.7,
        "sand": 88.9,
        "gravel": 3.4,
        "note": "the 80 um sieve stands in for 0.075 mm",
        "symbol": "SW-SC",
        "name": "well-graded sand with clay",
        "dual": true
      },
      "gtr": {
        "dmax": 10.0,
        "passing_80um": 7.7,
        "passing_2mm": 86.3,
        "class": null,
        "candidates": [
          "D1",
          "B1",
          "B2"
        ],
        "missing": "VBS (methylene blue value)"
      },
      "folk_ward": {
        "phi": {
          "phi5": -1.973,
          "phi16": -0.836,
          "phi25": -0.333,
          "phi50": 0.828,
          "phi75": 2.126,
          "phi84": 2.798
        },
        "mean_phi": 0.93,
        "mean_mm": 0.5248,
        "mean_class": "coarse sand",
        "median_phi": 0.828,
        "graphic_sorting": 1.817,
        "percentiles_off_the_curve": [
          "phi95"
        ]
      },
      "moments": {
        "mean_phi": 0.888,
        "sorting": 1.746,
        "skewness": 0.04,
        "kurtosis": 2.391,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    }
  ]
}
```

</details>
