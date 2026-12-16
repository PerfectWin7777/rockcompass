# <img src="../assets/rockcompass_icon.png" width="36" align="center" alt=""> RockCompass gallery

Every figure on this page was drawn by RockCompass from the JSON shown under it,
with `rockcompass draw <tool> <spec.json> -o figure.png`. The same JSON files ship
with the package: `rockcompass example <tool> <name>` prints any of them.

Regenerate this page with `python scripts/build_gallery.py`.

| Tool | Examples |
| --- | --- |
| [`chart`](#chart) | [Boxplots](#chart-boxplots), [Damped oscillation](#chart-damped-oscillation), [Donut energy](#chart-donut-energy), [Grouped bars](#chart-grouped-bars), [Histogram unequal classes](#chart-histogram-unequal-classes), [Histogram with polygon](#chart-histogram-with-polygon), [Horizontal bars](#chart-horizontal-bars), [Pie budget](#chart-pie-budget), [Rlc phase shift](#chart-rlc-phase-shift), [Scatter regression](#chart-scatter-regression), [Square and triangle](#chart-square-and-triangle), [Stacked bars](#chart-stacked-bars), [Stem children](#chart-stem-children), [Temperature lines](#chart-temperature-lines) |
| [`circuit`](#circuit) | [Parallel motor](#circuit-parallel-motor), [Rc charging](#circuit-rc-charging), [Rlc oscilloscope](#circuit-rlc-oscilloscope), [Series lamp](#circuit-series-lamp) |
| [`geometry2d`](#geometry2d) | [Circumcircle](#geometry2d-circumcircle), [Hexagon and sector](#geometry2d-hexagon-and-sector), [Incircle and bisectors](#geometry2d-incircle-and-bisectors), [Pythagoras](#geometry2d-pythagoras), [Rotation](#geometry2d-rotation), [Tangents from a point](#geometry2d-tangents-from-a-point), [Vectors parallelogram](#geometry2d-vectors-parallelogram) |
| [`graph`](#graph) | [Directed cycle](#graph-directed-cycle), [Undirected k4](#graph-undirected-k4), [Weighted digraph](#graph-weighted-digraph) |
| [`mechanics`](#mechanics) | [Atwood machine](#mechanics-atwood-machine), [Cantilever](#mechanics-cantilever), [Floating block](#mechanics-floating-block), [Free body incline](#mechanics-free-body-incline), [Incline pulley](#mechanics-incline-pulley), [Pendulum](#mechanics-pendulum), [Projectile](#mechanics-projectile), [Satellite](#mechanics-satellite), [Simply supported beam](#mechanics-simply-supported-beam), [Spring oscillator](#mechanics-spring-oscillator) |
| [`plot`](#plot) | [Area between curves](#plot-area-between-curves), [Exponential logarithm](#plot-exponential-logarithm), [Polynomial study](#plot-polynomial-study), [Rational asymptotes](#plot-rational-asymptotes), [Tangent and area](#plot-tangent-and-area), [Trigonometric](#plot-trigonometric) |
| [`sign`](#sign) | [Hatched domain](#sign-hatched-domain), [Quadratic product](#sign-quadratic-product), [Rational function](#sign-rational-function) |
| [`table`](#table) | [Grade distribution](#table-grade-distribution), [Material properties](#table-material-properties), [Values of a function](#table-values-of-a-function) |
| [`variation`](#variation) | [Cubic inflection](#variation-cubic-inflection), [Intermediate value theorem](#variation-intermediate-value-theorem), [Logarithm](#variation-logarithm), [Rational asymptote](#variation-rational-asymptote), [Square without derivative](#variation-square-without-derivative) |

## chart

Statistical charts (bars, stems, histograms, lines, scatter with regression, box plots, pies) and periodic signals.

<a id="chart-boxplots"></a>
### Boxplots

![chart / boxplots](chart/boxplots.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Grades of two classes",
    "x_label": "Grade (out of 20)"
  },
  "chart": {
    "type": "boxplot",
    "outliers": true,
    "show_mean": true,
    "series": [
      {
        "name": "Class A",
        "values": [
          3,
          8,
          9,
          10,
          10,
          11,
          12,
          12,
          13,
          13,
          14,
          15,
          16
        ]
      },
      {
        "name": "Class B",
        "values": [
          6,
          7,
          8,
          9,
          11,
          12,
          12,
          14,
          15,
          17,
          18,
          19
        ]
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "boxplot",
  "quartile_method": "tukey",
  "series": [
    {
      "name": "Class A",
      "minimum": 3.0,
      "q1": 9.5,
      "median": 12.0,
      "q3": 13.5,
      "maximum": 16.0,
      "interquartile_range": 4.0,
      "range": 13.0,
      "mean": 11.230769,
      "count": 13,
      "whiskers": [
        8.0,
        16.0
      ],
      "outliers": [
        3.0
      ]
    },
    {
      "name": "Class B",
      "minimum": 6.0,
      "q1": 8.5,
      "median": 12.0,
      "q3": 16.0,
      "maximum": 19.0,
      "interquartile_range": 7.5,
      "range": 13.0,
      "mean": 12.333333,
      "count": 12,
      "whiskers": [
        6.0,
        19.0
      ],
      "outliers": []
    }
  ]
}
```

</details>

<a id="chart-damped-oscillation"></a>
### Damped oscillation

![chart / damped_oscillation](chart/damped_oscillation.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Damped oscillations of an RLC circuit",
    "y_label": "$u_C$ (V)",
    "legend": false
  },
  "chart": {
    "type": "periodic",
    "periods": 6,
    "signals": [
      {
        "amplitude": 5,
        "period": 0.002,
        "waveform": "cosine",
        "damping": 0.004,
        "envelope": true
      }
    ],
    "period_mark": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "periodic",
  "time_unit": "ms",
  "signals": [
    {
      "name": null,
      "waveform": "cosine",
      "amplitude": 5.0,
      "peak_to_peak": 10.0,
      "period": 0.002,
      "frequency": 500.0,
      "angular_frequency": 3141.592654,
      "phase_rad": 0.0,
      "phase_deg": 0.0,
      "offset": 0.0,
      "damping_time_constant": 0.004
    }
  ]
}
```

</details>

<a id="chart-donut-energy"></a>
### Donut energy

![chart / donut_energy](chart/donut_energy.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Energy mix",
    "palette": [
      "blue!60",
      "orange!80",
      "green!50!black",
      "gray!60"
    ]
  },
  "chart": {
    "type": "pie",
    "donut": true,
    "angles": true,
    "slices": [
      {
        "label": "Hydro",
        "value": 55
      },
      {
        "label": "Solar",
        "value": 20
      },
      {
        "label": "Wind",
        "value": 10
      },
      {
        "label": "Gas",
        "value": 15
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "pie",
  "total": 100.0,
  "slices": [
    {
      "label": "Hydro",
      "value": 55.0,
      "percentage": 55.0,
      "angle": 198.0
    },
    {
      "label": "Solar",
      "value": 20.0,
      "percentage": 20.0,
      "angle": 72.0
    },
    {
      "label": "Wind",
      "value": 10.0,
      "percentage": 10.0,
      "angle": 36.0
    },
    {
      "label": "Gas",
      "value": 15.0,
      "percentage": 15.0,
      "angle": 54.0
    }
  ]
}
```

</details>

<a id="chart-grouped-bars"></a>
### Grouped bars

![chart / grouped_bars](chart/grouped_bars.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Average grade by subject",
    "y_label": "Grade (out of 20)",
    "y_range": [
      0,
      20
    ],
    "y_step": 4,
    "legend_position": "below"
  },
  "chart": {
    "type": "bar",
    "categories": [
      "Maths",
      "Physics",
      "Biology",
      "History",
      "English"
    ],
    "series": [
      {
        "name": "Class A",
        "values": [
          12.5,
          11,
          14.2,
          13,
          15.1
        ]
      },
      {
        "name": "Class B",
        "values": [
          14,
          12.8,
          11.5,
          12.2,
          13.4
        ]
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "bar",
  "series": [
    {
      "name": "Class A",
      "count": 5.0,
      "total": 65.8,
      "mean": 13.16,
      "standard_deviation": 1.412232,
      "minimum": 11.0,
      "maximum": 15.1,
      "largest_category": "English"
    },
    {
      "name": "Class B",
      "count": 5.0,
      "total": 63.9,
      "mean": 12.78,
      "standard_deviation": 0.877268,
      "minimum": 11.5,
      "maximum": 14.0,
      "largest_category": "Maths"
    }
  ],
  "category_totals": {
    "Maths": 26.5,
    "Physics": 23.8,
    "Biology": 25.7,
    "History": 25.2,
    "English": 28.5
  }
}
```

</details>

<a id="chart-histogram-unequal-classes"></a>
### Histogram unequal classes

![chart / histogram_unequal_classes](chart/histogram_unequal_classes.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Ages of the members of a sports club",
    "x_label": "Age (years)"
  },
  "chart": {
    "type": "histogram",
    "classes": [
      {
        "lower": 10,
        "upper": 15,
        "count": 20
      },
      {
        "lower": 15,
        "upper": 20,
        "count": 35
      },
      {
        "lower": 20,
        "upper": 30,
        "count": 40
      },
      {
        "lower": 30,
        "upper": 50,
        "count": 30
      },
      {
        "lower": 50,
        "upper": 70,
        "count": 12
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "histogram",
  "heights": "density",
  "classes": [
    {
      "class": [
        10.0,
        15.0
      ],
      "count": 20.0,
      "width": 5.0,
      "height": 4.0,
      "relative_frequency": 0.145985
    },
    {
      "class": [
        15.0,
        20.0
      ],
      "count": 35.0,
      "width": 5.0,
      "height": 7.0,
      "relative_frequency": 0.255474
    },
    {
      "class": [
        20.0,
        30.0
      ],
      "count": 40.0,
      "width": 10.0,
      "height": 4.0,
      "relative_frequency": 0.291971
    },
    {
      "class": [
        30.0,
        50.0
      ],
      "count": 30.0,
      "width": 20.0,
      "height": 1.5,
      "relative_frequency": 0.218978
    },
    {
      "class": [
        50.0,
        70.0
      ],
      "count": 12.0,
      "width": 20.0,
      "height": 0.6,
      "relative_frequency": 0.087591
    }
  ],
  "total": 137.0,
  "mean": 27.609489,
  "standard_deviation": 13.672621,
  "modal_class": [
    15.0,
    20.0
  ]
}
```

</details>

<a id="chart-histogram-with-polygon"></a>
### Histogram with polygon

![chart / histogram_with_polygon](chart/histogram_with_polygon.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Heights of 100 students",
    "x_label": "Height (cm)",
    "y_step": 5
  },
  "chart": {
    "type": "histogram",
    "color": "orange!40",
    "polygon": true,
    "classes": [
      {
        "lower": 150,
        "upper": 155,
        "count": 6
      },
      {
        "lower": 155,
        "upper": 160,
        "count": 14
      },
      {
        "lower": 160,
        "upper": 165,
        "count": 24
      },
      {
        "lower": 165,
        "upper": 170,
        "count": 28
      },
      {
        "lower": 170,
        "upper": 175,
        "count": 18
      },
      {
        "lower": 175,
        "upper": 180,
        "count": 10
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "histogram",
  "heights": "count",
  "classes": [
    {
      "class": [
        150.0,
        155.0
      ],
      "count": 6.0,
      "width": 5.0,
      "height": 6.0,
      "relative_frequency": 0.06
    },
    {
      "class": [
        155.0,
        160.0
      ],
      "count": 14.0,
      "width": 5.0,
      "height": 14.0,
      "relative_frequency": 0.14
    },
    {
      "class": [
        160.0,
        165.0
      ],
      "count": 24.0,
      "width": 5.0,
      "height": 24.0,
      "relative_frequency": 0.24
    },
    {
      "class": [
        165.0,
        170.0
      ],
      "count": 28.0,
      "width": 5.0,
      "height": 28.0,
      "relative_frequency": 0.28
    },
    {
      "class": [
        170.0,
        175.0
      ],
      "count": 18.0,
      "width": 5.0,
      "height": 18.0,
      "relative_frequency": 0.18
    },
    {
      "class": [
        175.0,
        180.0
      ],
      "count": 10.0,
      "width": 5.0,
      "height": 10.0,
      "relative_frequency": 0.1
    }
  ],
  "total": 100.0,
  "mean": 165.9,
  "standard_deviation": 6.74092,
  "modal_class": [
    165.0,
    170.0
  ]
}
```

</details>

<a id="chart-horizontal-bars"></a>
### Horizontal bars

![chart / horizontal_bars](chart/horizontal_bars.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Most spoken languages (millions of speakers)",
    "grid": true,
    "decimals": 0
  },
  "chart": {
    "type": "bar",
    "horizontal": true,
    "categories": [
      "English",
      "Mandarin Chinese",
      "Hindi",
      "Spanish",
      "French",
      "Arabic"
    ],
    "series": [
      {
        "values": [
          1515,
          1140,
          609,
          560,
          312,
          335
        ],
        "color": "teal!70"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "bar",
  "series": [
    {
      "name": null,
      "count": 6.0,
      "total": 4471.0,
      "mean": 745.166667,
      "standard_deviation": 439.172486,
      "minimum": 312.0,
      "maximum": 1515.0,
      "largest_category": "English"
    }
  ]
}
```

</details>

<a id="chart-pie-budget"></a>
### Pie budget

![chart / pie_budget](chart/pie_budget.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Monthly budget of a household"
  },
  "chart": {
    "type": "pie",
    "slices": [
      {
        "label": "Housing",
        "value": 450
      },
      {
        "label": "Food",
        "value": 300
      },
      {
        "label": "Transport",
        "value": 150
      },
      {
        "label": "Education",
        "value": 120
      },
      {
        "label": "Leisure",
        "value": 60
      },
      {
        "label": "Savings",
        "value": 20
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "pie",
  "total": 1100.0,
  "slices": [
    {
      "label": "Housing",
      "value": 450.0,
      "percentage": 40.909091,
      "angle": 147.272727
    },
    {
      "label": "Food",
      "value": 300.0,
      "percentage": 27.272727,
      "angle": 98.181818
    },
    {
      "label": "Transport",
      "value": 150.0,
      "percentage": 13.636364,
      "angle": 49.090909
    },
    {
      "label": "Education",
      "value": 120.0,
      "percentage": 10.909091,
      "angle": 39.272727
    },
    {
      "label": "Leisure",
      "value": 60.0,
      "percentage": 5.454545,
      "angle": 19.636364
    },
    {
      "label": "Savings",
      "value": 20.0,
      "percentage": 1.818182,
      "angle": 6.545455
    }
  ]
}
```

</details>

<a id="chart-rlc-phase-shift"></a>
### Rlc phase shift

![chart / rlc_phase_shift](chart/rlc_phase_shift.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Voltage and current in an RLC circuit",
    "y_label": "$u$ (V), $i$ (A)",
    "legend_position": "outer north east"
  },
  "chart": {
    "type": "periodic",
    "signals": [
      {
        "name": "$u(t)$",
        "amplitude": 10,
        "frequency": 50
      },
      {
        "name": "$i(t)$",
        "amplitude": 6,
        "frequency": 50,
        "phase": -0.7854
      }
    ],
    "amplitude_lines": true,
    "phase_shift": {
      "between": [
        "$u(t)$",
        "$i(t)$"
      ]
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "periodic",
  "time_unit": "ms",
  "signals": [
    {
      "name": "$u(t)$",
      "waveform": "sine",
      "amplitude": 10.0,
      "peak_to_peak": 20.0,
      "period": 0.02,
      "frequency": 50.0,
      "angular_frequency": 314.159265,
      "phase_rad": 0.0,
      "phase_deg": 0.0,
      "offset": 0.0,
      "rms": 7.071068
    },
    {
      "name": "$i(t)$",
      "waveform": "sine",
      "amplitude": 6.0,
      "peak_to_peak": 12.0,
      "period": 0.02,
      "frequency": 50.0,
      "angular_frequency": 314.159265,
      "phase_rad": -0.7854,
      "phase_deg": -45.000105,
      "offset": 0.0,
      "rms": 4.242641
    }
  ],
  "phase_shift": {
    "between": [
      "$u(t)$",
      "$i(t)$"
    ],
    "phase_difference_rad": 0.7854,
    "phase_difference_deg": 45.000105,
    "time_shift": 0.0025,
    "lagging": "$i(t)$"
  }
}
```

</details>

<a id="chart-scatter-regression"></a>
### Scatter regression

![chart / scatter_regression](chart/scatter_regression.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Study time and exam grade",
    "x_label": "Hours of study per week",
    "y_label": "Grade (out of 20)",
    "legend_position": "south east"
  },
  "chart": {
    "type": "scatter",
    "series": [
      {
        "name": "Students",
        "points": [
          [
            2,
            7.5
          ],
          [
            3,
            9
          ],
          [
            4,
            8.5
          ],
          [
            5,
            11
          ],
          [
            6,
            10.5
          ],
          [
            7,
            13
          ],
          [
            8,
            12
          ],
          [
            9,
            14.5
          ],
          [
            10,
            15
          ],
          [
            12,
            16.5
          ]
        ]
      }
    ],
    "regression": {
      "show": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "scatter",
  "count": 10,
  "mean_x": 6.6,
  "mean_y": 11.75,
  "regression": {
    "slope": 0.909091,
    "intercept": 5.75,
    "equation": "y = 0.91x + 5.75",
    "correlation": 0.973214,
    "r_squared": 0.947146,
    "mean_point": [
      6.6,
      11.75
    ]
  }
}
```

</details>

<a id="chart-square-and-triangle"></a>
### Square and triangle

![chart / square_and_triangle](chart/square_and_triangle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Signals from a function generator",
    "y_label": "$u$ (V)",
    "legend_position": "outer north east"
  },
  "chart": {
    "type": "periodic",
    "periods": 3,
    "signals": [
      {
        "name": "square",
        "waveform": "square",
        "amplitude": 4,
        "frequency": 1000
      },
      {
        "name": "triangle",
        "waveform": "triangle",
        "amplitude": 2.5,
        "frequency": 1000,
        "offset": 0
      }
    ],
    "period_mark": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "periodic",
  "time_unit": "ms",
  "signals": [
    {
      "name": "square",
      "waveform": "square",
      "amplitude": 4.0,
      "peak_to_peak": 8.0,
      "period": 0.001,
      "frequency": 1000.0,
      "angular_frequency": 6283.185307,
      "phase_rad": 0.0,
      "phase_deg": 0.0,
      "offset": 0.0,
      "rms": 4.0
    },
    {
      "name": "triangle",
      "waveform": "triangle",
      "amplitude": 2.5,
      "peak_to_peak": 5.0,
      "period": 0.001,
      "frequency": 1000.0,
      "angular_frequency": 6283.185307,
      "phase_rad": 0.0,
      "phase_deg": 0.0,
      "offset": 0.0,
      "rms": 1.443376
    }
  ]
}
```

</details>

<a id="chart-stacked-bars"></a>
### Stacked bars

![chart / stacked_bars](chart/stacked_bars.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Electricity production (TWh)",
    "y_label": "TWh",
    "legend_position": "outer north east",
    "decimals": 0
  },
  "chart": {
    "type": "bar",
    "stacked": true,
    "bar_width": 0.6,
    "categories": [
      "2010",
      "2015",
      "2020",
      "2025"
    ],
    "series": [
      {
        "name": "Hydro",
        "values": [
          52,
          58,
          63,
          71
        ],
        "color": "blue!60"
      },
      {
        "name": "Solar",
        "values": [
          2,
          9,
          21,
          38
        ],
        "color": "orange!80"
      },
      {
        "name": "Gas",
        "values": [
          40,
          37,
          30,
          22
        ],
        "color": "gray!60"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "bar",
  "series": [
    {
      "name": "Hydro",
      "count": 4.0,
      "total": 244.0,
      "mean": 61.0,
      "standard_deviation": 6.964194,
      "minimum": 52.0,
      "maximum": 71.0,
      "largest_category": "2025"
    },
    {
      "name": "Solar",
      "count": 4.0,
      "total": 70.0,
      "mean": 17.5,
      "standard_deviation": 13.647344,
      "minimum": 2.0,
      "maximum": 38.0,
      "largest_category": "2025"
    },
    {
      "name": "Gas",
      "count": 4.0,
      "total": 129.0,
      "mean": 32.25,
      "standard_deviation": 6.941722,
      "minimum": 22.0,
      "maximum": 40.0,
      "largest_category": "2010"
    }
  ],
  "category_totals": {
    "2010": 94.0,
    "2015": 104.0,
    "2020": 114.0,
    "2025": 131.0
  }
}
```

</details>

<a id="chart-stem-children"></a>
### Stem children

![chart / stem_children](chart/stem_children.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Number of children per family",
    "x_label": "Number of children",
    "y_label": "Number of families"
  },
  "chart": {
    "type": "stem",
    "x": [
      0,
      1,
      2,
      3,
      4,
      5
    ],
    "series": [
      {
        "values": [
          12,
          25,
          31,
          18,
          9,
          5
        ]
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "stem",
  "series": [
    {
      "name": null,
      "total": 100.0,
      "mean": 2.02,
      "variance": 1.7196,
      "standard_deviation": 1.311335,
      "median": 2.0,
      "mode": 2.0
    }
  ]
}
```

</details>

<a id="chart-temperature-lines"></a>
### Temperature lines

![chart / temperature_lines](chart/temperature_lines.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Average monthly temperature",
    "x_label": "Month",
    "y_label": "Temperature ($^\\circ$C)",
    "x_step": 1,
    "legend_position": "south east"
  },
  "chart": {
    "type": "line",
    "series": [
      {
        "name": "Douala",
        "points": [
          [
            1,
            27.2
          ],
          [
            2,
            27.6
          ],
          [
            3,
            27.3
          ],
          [
            4,
            27.0
          ],
          [
            5,
            26.6
          ],
          [
            6,
            25.6
          ],
          [
            7,
            24.6
          ],
          [
            8,
            24.5
          ],
          [
            9,
            25.2
          ],
          [
            10,
            25.8
          ],
          [
            11,
            26.6
          ],
          [
            12,
            27.0
          ]
        ]
      },
      {
        "name": "Paris",
        "points": [
          [
            1,
            5.0
          ],
          [
            2,
            5.8
          ],
          [
            3,
            8.9
          ],
          [
            4,
            11.8
          ],
          [
            5,
            15.4
          ],
          [
            6,
            18.6
          ],
          [
            7,
            20.8
          ],
          [
            8,
            20.6
          ],
          [
            9,
            17.3
          ],
          [
            10,
            13.2
          ],
          [
            11,
            8.4
          ],
          [
            12,
            5.6
          ]
        ],
        "mark": "square*",
        "line": "dashed"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "line",
  "series": [
    {
      "name": "Douala",
      "count": 12,
      "mean": 26.25,
      "maximum": [
        2.0,
        27.6
      ],
      "minimum": [
        8.0,
        24.5
      ]
    },
    {
      "name": "Paris",
      "count": 12,
      "mean": 12.616667,
      "maximum": [
        7.0,
        20.8
      ],
      "minimum": [
        1.0,
        5.0
      ]
    }
  ]
}
```

</details>

## circuit

Electrical circuits: resistors, capacitors, coils, sources, meters, switches, oscilloscope.

<a id="circuit-parallel-motor"></a>
### Parallel motor

![circuit / parallel_motor](circuit/parallel_motor.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 1.1
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "N1",
      "coords": [
        3,
        3
      ]
    },
    {
      "id": "C",
      "coords": [
        6,
        3
      ]
    },
    {
      "id": "D",
      "coords": [
        6,
        0
      ]
    },
    {
      "id": "N2",
      "coords": [
        3,
        0
      ]
    },
    {
      "id": "F",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "F",
      "to_node": "A",
      "component": "battery",
      "label": "E",
      "value": "12\\,\\mathrm{V}"
    },
    {
      "from_node": "A",
      "to_node": "N1",
      "component": "switch_closed",
      "label": "K",
      "current": {
        "label": "I",
        "direction": "forward"
      }
    },
    {
      "from_node": "N1",
      "to_node": "C",
      "component": "wire"
    },
    {
      "from_node": "N1",
      "to_node": "N2",
      "component": "motor",
      "label": "M"
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "resistor",
      "label": "R",
      "value": "100\\,\\Omega",
      "voltage": {
        "label": "U_R",
        "direction": "backward"
      }
    },
    {
      "from_node": "D",
      "to_node": "N2",
      "component": "wire"
    },
    {
      "from_node": "N2",
      "to_node": "F",
      "component": "wire"
    }
  ],
  "junction_dots": [
    "N1",
    "N2"
  ],
  "node_labels": [
    {
      "node_id": "N1",
      "label": "N_1",
      "position": "above"
    },
    {
      "node_id": "N2",
      "label": "N_2",
      "position": "below"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "motor": 1,
    "resistor": 1,
    "switch_closed": 1
  },
  "sources": 1,
  "independent_loops": 2,
  "connected_parts": 1,
  "open_switch": false
}
```

</details>

<a id="circuit-rc-charging"></a>
### Rc charging

![circuit / rc_charging](circuit/rc_charging.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "nodes": [
    {
      "id": "P",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "Q",
      "coords": [
        4,
        3
      ]
    },
    {
      "id": "S",
      "coords": [
        4,
        0
      ]
    },
    {
      "id": "N",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "N",
      "to_node": "P",
      "component": "battery",
      "label": "E",
      "value": "12\\,\\mathrm{V}"
    },
    {
      "from_node": "P",
      "to_node": "Q",
      "component": "switch_open",
      "label": "K"
    },
    {
      "from_node": "Q",
      "to_node": "S",
      "component": "resistor",
      "label": "R",
      "current": {
        "label": "i",
        "direction": "forward"
      },
      "voltage": {
        "label": "u_R",
        "direction": "forward"
      }
    },
    {
      "from_node": "S",
      "to_node": "N",
      "component": "capacitor",
      "label": "C",
      "voltage": {
        "label": "u_C",
        "direction": "forward"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "capacitor": 1,
    "resistor": 1,
    "switch_open": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": true
}
```

</details>

<a id="circuit-rlc-oscilloscope"></a>
### Rlc oscilloscope

![circuit / rlc_oscilloscope](circuit/rlc_oscilloscope.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 1.0
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "B",
      "coords": [
        4,
        3
      ]
    },
    {
      "id": "C",
      "coords": [
        8,
        3
      ]
    },
    {
      "id": "D",
      "coords": [
        8,
        0
      ]
    },
    {
      "id": "M",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "A",
      "to_node": "B",
      "component": "resistor",
      "label": "R",
      "value": "50\\,\\Omega",
      "current": {
        "label": "i(t)",
        "direction": "forward"
      },
      "voltage": {
        "label": "u_R(t)",
        "direction": "forward"
      }
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "inductor",
      "label": "L",
      "value": "0.1\\,\\mathrm{H}"
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "capacitor",
      "label": "C",
      "value": "10\\,\\mu\\mathrm{F}"
    },
    {
      "from_node": "D",
      "to_node": "M",
      "component": "wire"
    },
    {
      "from_node": "M",
      "to_node": "A",
      "component": "ac_generator",
      "label": "\\text{Signal generator}"
    }
  ],
  "special_markers": [
    {
      "at_node": "M",
      "marker_type": "ground"
    },
    {
      "at_node": "A",
      "marker_type": "oscilloscope_ch1"
    },
    {
      "at_node": "B",
      "marker_type": "oscilloscope_ch2"
    }
  ],
  "node_labels": [
    {
      "node_id": "A",
      "label": "A",
      "position": "left"
    },
    {
      "node_id": "B",
      "label": "B",
      "position": "below"
    },
    {
      "node_id": "M",
      "label": "M",
      "position": "left"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "ac_generator": 1,
    "capacitor": 1,
    "inductor": 1,
    "resistor": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false
}
```

</details>

<a id="circuit-series-lamp"></a>
### Series lamp

![circuit / series_lamp](circuit/series_lamp.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 1.0
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "B",
      "coords": [
        4,
        3
      ]
    },
    {
      "id": "C",
      "coords": [
        4,
        0
      ]
    },
    {
      "id": "D",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "D",
      "to_node": "A",
      "component": "battery",
      "label": "E",
      "value": "6\\,\\mathrm{V}"
    },
    {
      "from_node": "A",
      "to_node": "B",
      "component": "switch_closed",
      "label": "K"
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "resistor",
      "label": "R",
      "value": "100\\,\\Omega"
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "lamp",
      "label": "L"
    }
  ],
  "node_labels": [
    {
      "node_id": "A",
      "label": "A",
      "position": "above left"
    },
    {
      "node_id": "B",
      "label": "B",
      "position": "above right"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "lamp": 1,
    "resistor": 1,
    "switch_closed": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false
}
```

</details>

## geometry2d

Plane geometry constructions (points, lines, circles, triangles, transformations) with measures.

<a id="geometry2d-circumcircle"></a>
### Circumcircle

![geometry2d / circumcircle](geometry2d/circumcircle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        6,
        0
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        1.6,
        4
      ]
    },
    {
      "type": "perpendicular_bisector",
      "id": "m1",
      "of": [
        "A",
        "B"
      ]
    },
    {
      "type": "perpendicular_bisector",
      "id": "m2",
      "of": [
        "B",
        "C"
      ]
    },
    {
      "type": "intersection",
      "ids": [
        "O"
      ],
      "of": [
        "m1",
        "m2"
      ]
    },
    {
      "type": "circumcircle",
      "id": "c",
      "triangle": [
        "A",
        "B",
        "C"
      ]
    },
    {
      "type": "midpoint",
      "id": "I",
      "of": [
        "A",
        "B"
      ]
    },
    {
      "type": "midpoint",
      "id": "J",
      "of": [
        "B",
        "C"
      ]
    },
    {
      "type": "draw_circles",
      "circles": [
        "c"
      ],
      "labels": {
        "c": "\\mathcal{C}"
      },
      "style": {
        "color": "blue"
      }
    },
    {
      "type": "draw_lines",
      "lines": [
        "m1",
        "m2"
      ],
      "style": {
        "color": "gray",
        "line": "dashed",
        "thickness": "thin"
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C"
      ],
      "style": {
        "thickness": "thick",
        "fill": "blue!10",
        "opacity": 0.6
      }
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "B",
        "I",
        "O"
      ]
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "C",
        "J",
        "O"
      ]
    },
    {
      "type": "mark_equal",
      "segments": [
        [
          "A",
          "I"
        ],
        [
          "I",
          "B"
        ]
      ],
      "ticks": 1
    },
    {
      "type": "mark_equal",
      "segments": [
        [
          "B",
          "J"
        ],
        [
          "J",
          "C"
        ]
      ],
      "ticks": 2
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "O",
          "A"
        ]
      ],
      "style": {
        "color": "red",
        "line": "dashed"
      }
    },
    {
      "type": "label_segment",
      "segment": [
        "O",
        "A"
      ],
      "text": "R",
      "side": "right",
      "color": "red"
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C",
        "O",
        "I",
        "J"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "A": [
      0.0,
      0.0
    ],
    "B": [
      6.0,
      0.0
    ],
    "C": [
      1.6,
      4.0
    ],
    "O": [
      3.0,
      1.12
    ],
    "I": [
      3.0,
      0.0
    ],
    "J": [
      3.8,
      2.0
    ]
  },
  "lines": {
    "m1": "x = 3",
    "m2": "y = 1.1 x - 2.18"
  },
  "circles": {
    "c": {
      "center": [
        3.0,
        1.12
      ],
      "radius": 3.2022,
      "circumference": 20.1203,
      "area": 32.2151
    }
  },
  "segments": {
    "AI": 3.0,
    "IB": 3.0,
    "BJ": 2.9732,
    "JC": 2.9732,
    "OA": 3.2022
  },
  "polygons": [
    {
      "vertices": "ABC",
      "perimeter": 16.2546,
      "area": 12.0
    }
  ],
  "angles": {
    "BIO": 90.0,
    "CJO": 90.0
  }
}
```

</details>

<a id="geometry2d-hexagon-and-sector"></a>
### Hexagon and sector

![geometry2d / hexagon_and_sector](geometry2d/hexagon_and_sector.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "unit": "cm"
  },
  "steps": [
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "regular_polygon",
      "ids": [
        "A",
        "B",
        "C",
        "D",
        "E",
        "F"
      ],
      "center": "O",
      "radius": 3,
      "start_angle": 0
    },
    {
      "type": "circle",
      "id": "c",
      "center": "O",
      "through": "A"
    },
    {
      "type": "draw_sector",
      "center": "O",
      "start": "A",
      "end": "B",
      "style": {
        "color": "orange",
        "fill": "orange",
        "opacity": 0.3
      }
    },
    {
      "type": "draw_circles",
      "circles": [
        "c"
      ],
      "style": {
        "color": "gray"
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C",
        "D",
        "E",
        "F"
      ],
      "style": {
        "color": "blue",
        "thickness": "thick"
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "O",
          "A"
        ],
        [
          "O",
          "B"
        ]
      ],
      "style": {
        "color": "orange!70!black"
      }
    },
    {
      "type": "mark_angle",
      "angle": [
        "A",
        "O",
        "B"
      ],
      "label": "measure",
      "radius": 0.7
    },
    {
      "type": "mark_equal",
      "segments": [
        [
          "A",
          "B"
        ],
        [
          "B",
          "C"
        ],
        [
          "C",
          "D"
        ],
        [
          "D",
          "E"
        ],
        [
          "E",
          "F"
        ],
        [
          "F",
          "A"
        ]
      ]
    },
    {
      "type": "label_segment",
      "segment": [
        "O",
        "A"
      ],
      "text": "length",
      "side": "right"
    },
    {
      "type": "draw_points",
      "points": [
        "O",
        "A",
        "B",
        "C",
        "D",
        "E",
        "F"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "O": [
      0.0,
      0.0
    ],
    "A": [
      3.0,
      0.0
    ],
    "B": [
      1.5,
      2.5981
    ],
    "C": [
      -1.5,
      2.5981
    ],
    "D": [
      -3.0,
      0.0
    ],
    "E": [
      -1.5,
      -2.5981
    ],
    "F": [
      1.5,
      -2.5981
    ]
  },
  "circles": {
    "c": {
      "center": [
        0.0,
        0.0
      ],
      "radius": 3.0,
      "circumference": 18.8496,
      "area": 28.2743
    }
  },
  "segments": {
    "OA": 3.0,
    "OB": 3.0,
    "AB": 3.0,
    "BC": 3.0,
    "CD": 3.0,
    "DE": 3.0,
    "EF": 3.0,
    "FA": 3.0
  },
  "polygons": [
    {
      "vertices": "ABCDEF",
      "perimeter": 18.0,
      "area": 23.3827
    }
  ],
  "angles": {
    "AOB": 60.0
  }
}
```

</details>

<a id="geometry2d-incircle-and-bisectors"></a>
### Incircle and bisectors

![geometry2d / incircle_and_bisectors](geometry2d/incircle_and_bisectors.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        7,
        0
      ]
    },
    {
      "type": "third_vertex",
      "id": "C",
      "base": [
        "A",
        "B"
      ],
      "kind": "angles",
      "angles": [
        64,
        48
      ]
    },
    {
      "type": "angle_bisector",
      "id": "dA",
      "angle": [
        "B",
        "A",
        "C"
      ]
    },
    {
      "type": "angle_bisector",
      "id": "dB",
      "angle": [
        "A",
        "B",
        "C"
      ]
    },
    {
      "type": "intersection",
      "ids": [
        "I"
      ],
      "of": [
        "dA",
        "dB"
      ]
    },
    {
      "type": "incircle",
      "id": "w",
      "triangle": [
        "A",
        "B",
        "C"
      ]
    },
    {
      "type": "line",
      "id": "AB",
      "through": [
        "A",
        "B"
      ]
    },
    {
      "type": "projection",
      "id": "H",
      "point": "I",
      "line": "AB"
    },
    {
      "type": "draw_circles",
      "circles": [
        "w"
      ],
      "style": {
        "color": "teal",
        "thickness": "thick",
        "fill": "teal",
        "opacity": 0.08
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C"
      ],
      "style": {
        "thickness": "thick"
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "A",
          "I"
        ],
        [
          "B",
          "I"
        ]
      ],
      "style": {
        "color": "gray",
        "line": "dashed"
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "I",
          "H"
        ]
      ],
      "style": {
        "color": "teal"
      }
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "I",
        "H",
        "B"
      ],
      "color": "teal"
    },
    {
      "type": "mark_angle",
      "angle": [
        "B",
        "A",
        "I"
      ],
      "radius": 1.1,
      "color": "blue"
    },
    {
      "type": "mark_angle",
      "angle": [
        "I",
        "A",
        "C"
      ],
      "radius": 1.1,
      "color": "blue"
    },
    {
      "type": "mark_angle",
      "angle": [
        "A",
        "B",
        "I"
      ],
      "radius": 0.9,
      "arcs": 2,
      "color": "red"
    },
    {
      "type": "mark_angle",
      "angle": [
        "I",
        "B",
        "C"
      ],
      "radius": 0.9,
      "arcs": 2,
      "color": "red"
    },
    {
      "type": "label_segment",
      "segment": [
        "I",
        "H"
      ],
      "text": "r",
      "side": "left",
      "color": "teal"
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C",
        "I",
        "H"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "A": [
      0.0,
      0.0
    ],
    "B": [
      7.0,
      0.0
    ],
    "C": [
      2.4595,
      5.0427
    ],
    "I": [
      2.9124,
      1.8199
    ],
    "H": [
      2.9124,
      0.0
    ]
  },
  "lines": {
    "dA": "y = 0.6249 x",
    "dB": "y = -0.4452 x + 3.1166",
    "AB": "y = 0"
  },
  "circles": {
    "w": {
      "center": [
        2.9124,
        1.8199
      ],
      "radius": 1.8199,
      "circumference": 11.4348,
      "area": 10.405
    }
  },
  "segments": {
    "AI": 3.4343,
    "BI": 4.4744,
    "IH": 1.8199
  },
  "polygons": [
    {
      "vertices": "ABC",
      "perimeter": 19.3962,
      "area": 17.6496
    }
  ],
  "angles": {
    "IHB": 90.0,
    "BAI": 32.0,
    "IAC": 32.0,
    "ABI": 24.0,
    "IBC": 24.0
  }
}
```

</details>

<a id="geometry2d-pythagoras"></a>
### Pythagoras

![geometry2d / pythagoras](geometry2d/pythagoras.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 0.7
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        4,
        0
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        0,
        3
      ]
    },
    {
      "type": "square",
      "ids": [
        "B1",
        "A1"
      ],
      "base": [
        "A",
        "B"
      ],
      "side": "right"
    },
    {
      "type": "square",
      "ids": [
        "A2",
        "C2"
      ],
      "base": [
        "C",
        "A"
      ],
      "side": "right"
    },
    {
      "type": "square",
      "ids": [
        "C3",
        "B3"
      ],
      "base": [
        "B",
        "C"
      ],
      "side": "right"
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "B1",
        "A1"
      ],
      "style": {
        "color": "blue",
        "fill": "blue",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "C",
        "A",
        "A2",
        "C2"
      ],
      "style": {
        "color": "red",
        "fill": "red",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "B",
        "C",
        "C3",
        "B3"
      ],
      "style": {
        "color": "teal",
        "fill": "teal",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C"
      ],
      "style": {
        "thickness": "very thick"
      }
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "B",
        "A",
        "C"
      ],
      "size": 0.3
    },
    {
      "type": "text",
      "text": "$a^2 = 16$",
      "at": [
        2,
        -2
      ],
      "color": "blue"
    },
    {
      "type": "text",
      "text": "$b^2 = 9$",
      "at": [
        -1.5,
        1.5
      ],
      "color": "red"
    },
    {
      "type": "text",
      "text": "$c^2 = 25$",
      "at": [
        3.5,
        3.5
      ],
      "color": "teal"
    },
    {
      "type": "label_segment",
      "segment": [
        "A",
        "B"
      ],
      "text": "a",
      "side": "left"
    },
    {
      "type": "label_segment",
      "segment": [
        "C",
        "A"
      ],
      "text": "b",
      "side": "left"
    },
    {
      "type": "label_segment",
      "segment": [
        "B",
        "C"
      ],
      "text": "c",
      "side": "left"
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C"
      ],
      "positions": {
        "A": "below left"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "A": [
      0.0,
      0.0
    ],
    "B": [
      4.0,
      0.0
    ],
    "C": [
      0.0,
      3.0
    ],
    "B1": [
      4.0,
      -4.0
    ],
    "A1": [
      0.0,
      -4.0
    ],
    "A2": [
      -3.0,
      0.0
    ],
    "C2": [
      -3.0,
      3.0
    ],
    "C3": [
      3.0,
      7.0
    ],
    "B3": [
      7.0,
      4.0
    ]
  },
  "segments": {
    "AB": 4.0,
    "CA": 3.0,
    "BC": 5.0
  },
  "polygons": [
    {
      "vertices": "ABB1A1",
      "perimeter": 16.0,
      "area": 16.0
    },
    {
      "vertices": "CAA2C2",
      "perimeter": 12.0,
      "area": 9.0
    },
    {
      "vertices": "BCC3B3",
      "perimeter": 20.0,
      "area": 25.0
    },
    {
      "vertices": "ABC",
      "perimeter": 12.0,
      "area": 6.0
    }
  ],
  "angles": {
    "BAC": 90.0
  }
}
```

</details>

<a id="geometry2d-rotation"></a>
### Rotation

![geometry2d / rotation](geometry2d/rotation.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "grid": true,
    "axes": true,
    "window": [
      [
        -5,
        -1
      ],
      [
        5,
        5
      ]
    ],
    "scale": 0.8
  },
  "steps": [
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "A",
      "at": [
        2,
        1
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        4,
        1
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        2,
        3
      ]
    },
    {
      "type": "rotation",
      "id": "A'",
      "point": "A",
      "center": "O",
      "angle": 90
    },
    {
      "type": "rotation",
      "id": "B'",
      "point": "B",
      "center": "O",
      "angle": 90
    },
    {
      "type": "rotation",
      "id": "C'",
      "point": "C",
      "center": "O",
      "angle": 90
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C"
      ],
      "style": {
        "color": "blue",
        "thickness": "thick",
        "fill": "blue",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A'",
        "B'",
        "C'"
      ],
      "style": {
        "color": "red",
        "thickness": "thick",
        "fill": "red",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "O",
          "B"
        ],
        [
          "O",
          "B'"
        ]
      ],
      "style": {
        "color": "gray",
        "line": "dashed",
        "thickness": "thin"
      }
    },
    {
      "type": "draw_arc",
      "center": "O",
      "start": "B",
      "end": "B'",
      "style": {
        "color": "gray",
        "line": "dotted"
      }
    },
    {
      "type": "mark_angle",
      "angle": [
        "B",
        "O",
        "B'"
      ],
      "label": "90^\\circ",
      "radius": 0.7
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C",
        "A'",
        "B'",
        "C'"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "O": [
      0.0,
      0.0
    ],
    "A": [
      2.0,
      1.0
    ],
    "B": [
      4.0,
      1.0
    ],
    "C": [
      2.0,
      3.0
    ],
    "A'": [
      -1.0,
      2.0
    ],
    "B'": [
      -1.0,
      4.0
    ],
    "C'": [
      -3.0,
      2.0
    ]
  },
  "segments": {
    "OB": 4.1231,
    "OB'": 4.1231
  },
  "polygons": [
    {
      "vertices": "ABC",
      "perimeter": 6.8284,
      "area": 2.0
    },
    {
      "vertices": "A'B'C'",
      "perimeter": 6.8284,
      "area": 2.0
    }
  ],
  "angles": {
    "BOB'": 90.0
  }
}
```

</details>

<a id="geometry2d-tangents-from-a-point"></a>
### Tangents from a point

![geometry2d / tangents_from_a_point](geometry2d/tangents_from_a_point.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "unit": "cm",
    "decimals": 2
  },
  "steps": [
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "circle",
      "id": "c",
      "center": "O",
      "radius": 2
    },
    {
      "type": "point",
      "id": "P",
      "at": [
        5,
        1
      ]
    },
    {
      "type": "tangents_from",
      "ids": [
        "T1",
        "T2"
      ],
      "circle": "c",
      "point": "P"
    },
    {
      "type": "draw_circles",
      "circles": [
        "c"
      ],
      "labels": {
        "c": "\\mathcal{C}"
      },
      "style": {
        "color": "blue",
        "thickness": "thick"
      }
    },
    {
      "type": "draw_rays",
      "rays": [
        [
          "P",
          "T1"
        ],
        [
          "P",
          "T2"
        ]
      ],
      "style": {
        "color": "red"
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "O",
          "T1"
        ],
        [
          "O",
          "T2"
        ],
        [
          "O",
          "P"
        ]
      ],
      "style": {
        "line": "dashed",
        "color": "gray"
      }
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "O",
        "T1",
        "P"
      ]
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "O",
        "T2",
        "P"
      ]
    },
    {
      "type": "label_segment",
      "segment": [
        "P",
        "T1"
      ],
      "text": "length",
      "side": "right"
    },
    {
      "type": "mark_angle",
      "angle": [
        "T1",
        "P",
        "T2"
      ],
      "label": "measure",
      "radius": 0.9,
      "fill": "orange"
    },
    {
      "type": "draw_points",
      "points": [
        "O",
        "P",
        "T1",
        "T2"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "O": [
      0.0,
      0.0
    ],
    "P": [
      5.0,
      1.0
    ],
    "T1": [
      0.4084,
      1.9579
    ],
    "T2": [
      1.13,
      -1.6502
    ]
  },
  "circles": {
    "c": {
      "center": [
        0.0,
        0.0
      ],
      "radius": 2.0,
      "circumference": 12.5664,
      "area": 12.5664
    }
  },
  "segments": {
    "OT1": 2.0,
    "OT2": 2.0,
    "OP": 5.099,
    "PT1": 4.6904
  },
  "angles": {
    "OT1P": 90.0,
    "OT2P": 90.0,
    "T1PT2": 46.1869
  }
}
```

</details>

<a id="geometry2d-vectors-parallelogram"></a>
### Vectors parallelogram

![geometry2d / vectors_parallelogram](geometry2d/vectors_parallelogram.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "grid": true
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        4,
        1
      ]
    },
    {
      "type": "point",
      "id": "D",
      "at": [
        1,
        3
      ]
    },
    {
      "type": "parallelogram",
      "id": "C",
      "vertices": [
        "B",
        "A",
        "D"
      ]
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C",
        "D"
      ],
      "style": {
        "color": "gray",
        "line": "dashed",
        "fill": "orange",
        "opacity": 0.12
      }
    },
    {
      "type": "draw_vectors",
      "vectors": [
        [
          "A",
          "B"
        ],
        [
          "A",
          "D"
        ]
      ],
      "labels": [
        "\\vec{u}",
        "\\vec{v}"
      ],
      "style": {
        "color": "blue",
        "thickness": "thick"
      }
    },
    {
      "type": "draw_vectors",
      "vectors": [
        [
          "A",
          "C"
        ]
      ],
      "labels": [
        "\\vec{u} + \\vec{v}"
      ],
      "style": {
        "color": "red",
        "thickness": "thick"
      }
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C",
        "D"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "A": [
      0.0,
      0.0
    ],
    "B": [
      4.0,
      1.0
    ],
    "D": [
      1.0,
      3.0
    ],
    "C": [
      5.0,
      4.0
    ]
  },
  "polygons": [
    {
      "vertices": "ABCD",
      "perimeter": 14.5708,
      "area": 11.0
    }
  ],
  "vectors": {
    "AB": [
      4.0,
      1.0
    ],
    "AD": [
      1.0,
      3.0
    ],
    "AC": [
      5.0,
      4.0
    ]
  }
}
```

</details>

## graph

Graphs (vertices and edges), directed or not, weighted or not.

<a id="graph-directed-cycle"></a>
### Directed cycle

![graph / directed_cycle](graph/directed_cycle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "Normal",
  "nodes": [
    {
      "id": "A",
      "label": "A",
      "x": 0,
      "y": 0
    },
    {
      "id": "B",
      "label": "B",
      "x": 4,
      "y": 0
    },
    {
      "id": "C",
      "label": "C",
      "x": 2,
      "y": 3
    }
  ],
  "edges": [
    {
      "source": "A",
      "target": "B"
    },
    {
      "source": "B",
      "target": "C"
    },
    {
      "source": "C",
      "target": "A",
      "style_options": "bend right=20"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vertices": 3,
  "edges": 3,
  "directed": true,
  "degree": {
    "A": 2,
    "B": 2,
    "C": 2
  },
  "out_degree": {
    "A": 1,
    "B": 1,
    "C": 1
  },
  "in_degree": {
    "A": 1,
    "B": 1,
    "C": 1
  }
}
```

</details>

<a id="graph-undirected-k4"></a>
### Undirected k4

![graph / undirected_k4](graph/undirected_k4.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "Shade",
  "nodes": [
    {
      "id": "v1",
      "label": "v_1",
      "x": 0,
      "y": 0
    },
    {
      "id": "v2",
      "label": "v_2",
      "x": 3,
      "y": 0
    },
    {
      "id": "v3",
      "label": "v_3",
      "x": 3,
      "y": 3
    },
    {
      "id": "v4",
      "label": "v_4",
      "x": 0,
      "y": 3
    }
  ],
  "edges": [
    {
      "source": "v1",
      "target": "v2",
      "directed": false
    },
    {
      "source": "v2",
      "target": "v3",
      "directed": false
    },
    {
      "source": "v3",
      "target": "v4",
      "directed": false
    },
    {
      "source": "v4",
      "target": "v1",
      "directed": false
    },
    {
      "source": "v1",
      "target": "v3",
      "directed": false
    },
    {
      "source": "v2",
      "target": "v4",
      "directed": false
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vertices": 4,
  "edges": 6,
  "directed": false,
  "degree": {
    "v1": 3,
    "v2": 3,
    "v3": 3,
    "v4": 3
  }
}
```

</details>

<a id="graph-weighted-digraph"></a>
### Weighted digraph

![graph / weighted_digraph](graph/weighted_digraph.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "Normal",
  "nodes": [
    {
      "id": "a",
      "label": "a",
      "x": 0,
      "y": 2
    },
    {
      "id": "b",
      "label": "b",
      "x": 2,
      "y": 3.5
    },
    {
      "id": "c",
      "label": "c",
      "x": 5,
      "y": 3.5
    },
    {
      "id": "d",
      "label": "d",
      "x": 2.5,
      "y": 2
    },
    {
      "id": "e",
      "label": "e",
      "x": 1.5,
      "y": 0
    },
    {
      "id": "f",
      "label": "f",
      "x": 4,
      "y": 0
    },
    {
      "id": "g",
      "label": "g",
      "x": 6,
      "y": 0.5
    },
    {
      "id": "h",
      "label": "h",
      "x": 6,
      "y": 2.5
    }
  ],
  "edges": [
    {
      "source": "a",
      "target": "b",
      "weight": "8"
    },
    {
      "source": "a",
      "target": "d",
      "weight": "3"
    },
    {
      "source": "a",
      "target": "e",
      "weight": "2"
    },
    {
      "source": "b",
      "target": "d",
      "weight": "1"
    },
    {
      "source": "c",
      "target": "b",
      "weight": "1",
      "style_options": "bend right=15"
    },
    {
      "source": "d",
      "target": "c",
      "weight": "3"
    },
    {
      "source": "d",
      "target": "f",
      "weight": "2"
    },
    {
      "source": "f",
      "target": "e",
      "weight": "7",
      "style_options": "bend left=15"
    },
    {
      "source": "f",
      "target": "g",
      "weight": "1"
    },
    {
      "source": "f",
      "target": "h",
      "weight": "3"
    },
    {
      "source": "h",
      "target": "c",
      "weight": "5"
    },
    {
      "source": "g",
      "target": "h",
      "weight": "1"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vertices": 8,
  "edges": 12,
  "directed": true,
  "degree": {
    "a": 3,
    "b": 3,
    "c": 3,
    "d": 4,
    "e": 2,
    "f": 4,
    "g": 2,
    "h": 3
  },
  "out_degree": {
    "a": 3,
    "b": 1,
    "c": 1,
    "d": 2,
    "e": 0,
    "f": 3,
    "g": 1,
    "h": 1
  },
  "in_degree": {
    "a": 0,
    "b": 2,
    "c": 2,
    "d": 2,
    "e": 2,
    "f": 1,
    "g": 1,
    "h": 2
  },
  "total_weight": 37.0
}
```

</details>

## mechanics

Mechanics diagrams: inclines, blocks, pulleys and ropes, springs, beams and supports, forces, projectiles and orbits, with components, resultants and support reactions computed.

<a id="mechanics-atwood-machine"></a>
### Atwood machine

![mechanics / atwood_machine](mechanics/atwood_machine.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "ceiling",
      "id": "top",
      "at": [
        0,
        1.2
      ],
      "width": 2
    },
    {
      "type": "pulley",
      "id": "P",
      "at": [
        0,
        0
      ],
      "radius": 0.55,
      "mount": "top"
    },
    {
      "type": "ball",
      "id": "A",
      "hang_from": "P",
      "side": "left",
      "drop": 2.4,
      "radius": 0.32,
      "label": "m_A",
      "label_position": "left",
      "mass": 2
    },
    {
      "type": "ball",
      "id": "B",
      "hang_from": "P",
      "side": "right",
      "drop": 3.4,
      "radius": 0.28,
      "label": "m_B",
      "mass": 1.5
    },
    {
      "type": "rope",
      "id": "r",
      "path": [
        "A",
        "P",
        "B"
      ]
    },
    {
      "type": "vector",
      "id": "PA",
      "on": "A",
      "direction": "down",
      "value": 19.62,
      "label": "\\vec{P}_A",
      "label_position": "left"
    },
    {
      "type": "vector",
      "id": "TA",
      "on": "A",
      "at": "rope",
      "direction": "toward",
      "toward": "r",
      "value": 16.8,
      "label": "\\vec{T}",
      "label_position": "left"
    },
    {
      "type": "vector",
      "id": "PB",
      "on": "B",
      "direction": "down",
      "value": 14.72,
      "label": "\\vec{P}_B",
      "label_position": "right"
    },
    {
      "type": "vector",
      "id": "TB",
      "on": "B",
      "at": "rope",
      "direction": "toward",
      "toward": "r",
      "value": 16.8,
      "label": "\\vec{T}",
      "label_position": "right"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ropes": {
    "r": {
      "path": [
        "A",
        "P",
        "B"
      ],
      "drawn_length": 6.927876,
      "pulleys": {
        "P": {
          "wrap_deg": 180.0,
          "sense": "clockwise"
        }
      }
    }
  },
  "vectors": {
    "PA": {
      "on": "A",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 19.62,
      "x": 0.0,
      "y": -19.62
    },
    "TA": {
      "on": "A",
      "kind": "force",
      "direction_deg": 90.0,
      "value": 16.8,
      "x": 0.0,
      "y": 16.8
    },
    "PB": {
      "on": "B",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 14.72,
      "x": 0.0,
      "y": -14.72
    },
    "TB": {
      "on": "B",
      "kind": "force",
      "direction_deg": 90.0,
      "value": 16.8,
      "x": 0.0,
      "y": 16.8
    }
  },
  "bodies": {
    "A": {
      "mass": 2.0,
      "weight": 19.62,
      "forces": [
        "PA",
        "TA"
      ],
      "resultant_x": 0.0,
      "resultant_y": -2.82,
      "resultant": 2.82,
      "resultant_direction_deg": -90.0,
      "balanced": false,
      "acceleration": 1.41
    },
    "B": {
      "mass": 1.5,
      "weight": 14.715,
      "forces": [
        "PB",
        "TB"
      ],
      "resultant_x": 0.0,
      "resultant_y": 2.08,
      "resultant": 2.08,
      "resultant_direction_deg": 90.0,
      "balanced": false,
      "acceleration": 1.386667
    }
  }
}
```

</details>

<a id="mechanics-cantilever"></a>
### Cantilever

![mechanics / cantilever](mechanics/cantilever.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "force_unit": "kN"
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ],
      "label": "A",
      "label_position": "below right"
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        5,
        0
      ],
      "label": "B",
      "label_position": "above right"
    },
    {
      "type": "beam",
      "id": "AB",
      "between": [
        "A",
        "B"
      ],
      "length_value": 3,
      "show_reactions": true
    },
    {
      "type": "support",
      "id": "fix",
      "at": "A",
      "kind": "fixed",
      "size": 0.9
    },
    {
      "type": "vector",
      "id": "F",
      "on": "AB",
      "at": "B",
      "direction": "down",
      "value": 6,
      "label": "\\vec{F}",
      "label_position": "right"
    },
    {
      "type": "dimension",
      "between": [
        "A",
        "B"
      ],
      "text": "3 m",
      "offset": -1.0
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vectors": {
    "F": {
      "on": "AB",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 6.0,
      "x": 0.0,
      "y": -6.0
    }
  },
  "beams": {
    "AB": {
      "length": 3.0,
      "loads": [
        "F"
      ],
      "supports": [
        "fix"
      ],
      "status": "solved",
      "reactions": {
        "fix": {
          "x": 0.0,
          "y": 6.0,
          "moment": 18.0,
          "magnitude": 6.0
        }
      },
      "total_load_x": 0.0,
      "total_load_y": -6.0
    }
  }
}
```

</details>

<a id="mechanics-floating-block"></a>
### Floating block

![mechanics / floating_block](mechanics/floating_block.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "fluid",
      "id": "tank",
      "corner": [
        0,
        0
      ],
      "size": [
        5,
        3.4
      ],
      "level": 2.4,
      "label": "water"
    },
    {
      "type": "block",
      "id": "C",
      "at": [
        2.5,
        2.2
      ],
      "width": 1.6,
      "height": 1.0,
      "label": "C"
    },
    {
      "type": "vector",
      "id": "W",
      "on": "C",
      "direction": "down",
      "value": 6,
      "label": "\\vec{P}",
      "label_position": "right"
    },
    {
      "type": "vector",
      "id": "A",
      "on": "C",
      "direction": "up",
      "value": 6,
      "label": "\\vec{\\Pi}_A",
      "label_position": "right"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vectors": {
    "W": {
      "on": "C",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 6.0,
      "x": 0.0,
      "y": -6.0
    },
    "A": {
      "on": "C",
      "kind": "force",
      "direction_deg": 90.0,
      "value": 6.0,
      "x": 0.0,
      "y": 6.0
    }
  },
  "bodies": {
    "C": {
      "forces": [
        "W",
        "A"
      ],
      "resultant_x": 0.0,
      "resultant_y": 0.0,
      "resultant": 0.0,
      "resultant_direction_deg": null,
      "balanced": true,
      "submerged_fraction": 0.7
    }
  }
}
```

</details>

<a id="mechanics-free-body-incline"></a>
### Free body incline

![mechanics / free_body_incline](mechanics/free_body_incline.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "incline",
      "id": "plane",
      "foot": [
        0,
        0
      ],
      "angle": 25,
      "length": 7,
      "angle_label": "\\alpha"
    },
    {
      "type": "block",
      "id": "S",
      "on": "plane",
      "position": 3.6,
      "width": 1.6,
      "height": 1,
      "label": "S",
      "mass": 3
    },
    {
      "type": "axes",
      "id": "frame",
      "origin": "S",
      "labels": [
        "x",
        "y"
      ],
      "length": 2.2,
      "both_ways": true
    },
    {
      "type": "vector",
      "id": "W",
      "on": "S",
      "direction": "down",
      "value": 29.43,
      "label": "\\vec{P}"
    },
    {
      "type": "components",
      "vector": "W",
      "axes": "frame",
      "labels": [
        "\\vec{P}_x",
        "\\vec{P}_y"
      ]
    },
    {
      "type": "vector",
      "id": "N",
      "on": "S",
      "at": "contact",
      "direction": "normal",
      "value": 26.67,
      "label": "\\vec{R}_n"
    },
    {
      "type": "vector",
      "id": "f",
      "on": "S",
      "at": "contact",
      "direction": "up_slope",
      "value": 8,
      "label": "\\vec{f}"
    },
    {
      "type": "center_of_mass",
      "on": "S"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "inclines": {
    "plane": {
      "angle_deg": 25.0,
      "slope_length": 7.0,
      "height": 2.958328,
      "base": 6.344155
    }
  },
  "vectors": {
    "W": {
      "on": "S",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 29.43,
      "x": 0.0,
      "y": -29.43,
      "along_slope": -12.437655,
      "normal": -26.672638
    },
    "N": {
      "on": "S",
      "kind": "force",
      "direction_deg": 115.0,
      "value": 26.67,
      "x": -11.271229,
      "y": 24.171229,
      "along_slope": 0.0,
      "normal": 26.67
    },
    "f": {
      "on": "S",
      "kind": "force",
      "direction_deg": 25.0,
      "value": 8.0,
      "x": 7.250462,
      "y": 3.380946,
      "along_slope": 8.0,
      "normal": 0.0
    }
  },
  "components": {
    "W": {
      "axes": "frame",
      "first": -12.437655,
      "second": -26.672638
    }
  },
  "bodies": {
    "S": {
      "mass": 3.0,
      "weight": 29.43,
      "forces": [
        "W",
        "N",
        "f"
      ],
      "resultant_x": -4.020767,
      "resultant_y": -1.877825,
      "resultant": 4.437656,
      "resultant_direction_deg": -154.965938,
      "balanced": false,
      "resultant_along_slope": -4.437655,
      "resultant_normal": -0.002638,
      "acceleration": 1.479219
    }
  }
}
```

</details>

<a id="mechanics-incline-pulley"></a>
### Incline pulley

![mechanics / incline_pulley](mechanics/incline_pulley.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "force_unit": "N"
  },
  "steps": [
    {
      "type": "incline",
      "id": "plane",
      "foot": [
        0,
        0
      ],
      "angle": 30,
      "length": 6
    },
    {
      "type": "block",
      "id": "A",
      "on": "plane",
      "position": 2.8,
      "label": "m_1",
      "mass": 2
    },
    {
      "type": "pulley",
      "id": "P",
      "top_of": "plane",
      "label": "(P)"
    },
    {
      "type": "ball",
      "id": "B",
      "hang_from": "P",
      "side": "right",
      "drop": 2.2,
      "radius": 0.3,
      "label": "m_2",
      "mass": 1.5
    },
    {
      "type": "rope",
      "id": "r",
      "path": [
        "A",
        "P",
        "B"
      ]
    },
    {
      "type": "vector",
      "id": "P1",
      "on": "A",
      "direction": "down",
      "value": 19.62,
      "label": "\\vec{P}_1"
    },
    {
      "type": "vector",
      "id": "R1",
      "on": "A",
      "at": "contact",
      "direction": "normal",
      "value": 16.99,
      "label": "\\vec{R}"
    },
    {
      "type": "vector",
      "id": "T1",
      "on": "A",
      "at": "rope",
      "direction": "toward",
      "toward": "r",
      "value": 12.5,
      "label": "\\vec{T}_1"
    },
    {
      "type": "vector",
      "id": "P2",
      "on": "B",
      "direction": "down",
      "value": 14.72,
      "label": "\\vec{P}_2"
    },
    {
      "type": "vector",
      "id": "T2",
      "on": "B",
      "at": "rope",
      "direction": "toward",
      "toward": "r",
      "value": 12.5,
      "label": "\\vec{T}_2",
      "label_position": "left"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "inclines": {
    "plane": {
      "angle_deg": 30.0,
      "slope_length": 6.0,
      "height": 3.0,
      "base": 5.196152
    }
  },
  "ropes": {
    "r": {
      "path": [
        "A",
        "P",
        "B"
      ],
      "drawn_length": 6.017181,
      "pulleys": {
        "P": {
          "wrap_deg": 120.0,
          "sense": "clockwise"
        }
      }
    }
  },
  "vectors": {
    "P1": {
      "on": "A",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 19.62,
      "x": 0.0,
      "y": -19.62,
      "along_slope": -9.81,
      "normal": -16.991418
    },
    "R1": {
      "on": "A",
      "kind": "force",
      "direction_deg": 120.0,
      "value": 16.99,
      "x": -8.495,
      "y": 14.713772,
      "along_slope": 0.0,
      "normal": 16.99
    },
    "T1": {
      "on": "A",
      "kind": "force",
      "direction_deg": 30.0,
      "value": 12.5,
      "x": 10.825318,
      "y": 6.25,
      "along_slope": 12.5,
      "normal": 0.0
    },
    "P2": {
      "on": "B",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 14.72,
      "x": 0.0,
      "y": -14.72
    },
    "T2": {
      "on": "B",
      "kind": "force",
      "direction_deg": 90.0,
      "value": 12.5,
      "x": 0.0,
      "y": 12.5
    }
  },
  "bodies": {
    "A": {
      "mass": 2.0,
      "weight": 19.62,
      "forces": [
        "P1",
        "R1",
        "T1"
      ],
      "resultant_x": 2.330318,
      "resultant_y": 1.343772,
      "resultant": 2.69,
      "resultant_direction_deg": 29.969788,
      "balanced": false,
      "resultant_along_slope": 2.69,
      "resultant_normal": -0.001418,
      "acceleration": 1.345
    },
    "B": {
      "mass": 1.5,
      "weight": 14.715,
      "forces": [
        "P2",
        "T2"
      ],
      "resultant_x": 0.0,
      "resultant_y": -2.22,
      "resultant": 2.22,
      "resultant_direction_deg": -90.0,
      "balanced": false,
      "acceleration": 1.48
    }
  }
}
```

</details>

<a id="mechanics-pendulum"></a>
### Pendulum

![mechanics / pendulum](mechanics/pendulum.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "ceiling",
      "id": "c",
      "at": [
        0,
        0
      ],
      "width": 2.4
    },
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0
      ],
      "label": "O",
      "label_position": "below left"
    },
    {
      "type": "point",
      "id": "M",
      "at": [
        1.71,
        -3.76
      ]
    },
    {
      "type": "ball",
      "id": "bob",
      "at": [
        1.71,
        -3.76
      ],
      "radius": 0.28,
      "label": "M",
      "label_position": "right"
    },
    {
      "type": "rod",
      "id": "arm",
      "between": [
        "O",
        "bob"
      ],
      "label": "\\ell"
    },
    {
      "type": "angle",
      "at": "O",
      "between": [
        -90,
        -65.5
      ],
      "label": "\\theta",
      "radius": 1.3,
      "reference_line": true
    },
    {
      "type": "vector",
      "id": "W",
      "on": "bob",
      "direction": "down",
      "length": 1.5,
      "label": "\\vec{P}"
    },
    {
      "type": "vector",
      "id": "T",
      "on": "bob",
      "direction": "toward",
      "toward": "O",
      "length": 1.3,
      "label": "\\vec{T}",
      "label_position": "left"
    },
    {
      "type": "trajectory",
      "points": [
        [
          -1.746,
          -3.744
        ],
        [
          -1.413,
          -3.881
        ],
        [
          -1.069,
          -3.99
        ],
        [
          -0.717,
          -4.068
        ],
        [
          -0.36,
          -4.115
        ],
        [
          0.0,
          -4.131
        ],
        [
          0.36,
          -4.115
        ],
        [
          0.717,
          -4.068
        ],
        [
          1.069,
          -3.99
        ],
        [
          1.413,
          -3.881
        ],
        [
          1.746,
          -3.744
        ]
      ],
      "arrow": false
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vectors": {
    "W": {
      "on": "bob",
      "kind": "force",
      "direction_deg": -90.0
    },
    "T": {
      "on": "bob",
      "kind": "force",
      "direction_deg": 114.455435
    }
  }
}
```

</details>

<a id="mechanics-projectile"></a>
### Projectile

![mechanics / projectile](mechanics/projectile.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "projectile",
      "id": "shot",
      "speed": 15,
      "angle": 50,
      "height": 2,
      "width": 9
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "projectiles": {
    "shot": {
      "speed": 15.0,
      "angle_deg": 50.0,
      "launch_height": 2.0,
      "g": 9.81,
      "time_of_flight": 2.505391,
      "range": 24.156519,
      "max_height": 8.729634,
      "time_to_apex": 1.171322,
      "impact_speed": 16.255461,
      "impact_angle_below_horizontal_deg": 53.61963,
      "equation": "y = 2.0 + 1.191754 x - 0.052762 x^2",
      "drawing_scale_cm_per_m": 0.37257
    }
  }
}
```

</details>

<a id="mechanics-satellite"></a>
### Satellite

![mechanics / satellite](mechanics/satellite.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "orbit",
      "id": "orb",
      "body_radius": 1.3,
      "orbit_radius": 2.6,
      "satellite_angle": 35,
      "velocity_label": "\\vec{v}",
      "force_label": "\\vec{F}",
      "show_altitude": true,
      "show_radius": false,
      "central_mass": 5.97e+24,
      "orbit_radius_value": 6771000.0
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "orbits": {
    "orb": {
      "orbit_radius": 6771000.0,
      "central_mass": 5.97e+24,
      "speed": 7671.033155,
      "period": 5545.986682,
      "gravitational_field": 8.690703
    }
  }
}
```

</details>

<a id="mechanics-simply-supported-beam"></a>
### Simply supported beam

![mechanics / simply_supported_beam](mechanics/simply_supported_beam.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "force_unit": "kN"
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ],
      "label": "A",
      "label_position": "above left"
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        8,
        0
      ],
      "label": "B",
      "label_position": "above right"
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        2,
        0
      ]
    },
    {
      "type": "beam",
      "id": "AB",
      "between": [
        "A",
        "B"
      ],
      "length_value": 8,
      "show_reactions": true
    },
    {
      "type": "support",
      "id": "sA",
      "at": "A",
      "kind": "pin"
    },
    {
      "type": "support",
      "id": "sB",
      "at": "B",
      "kind": "roller"
    },
    {
      "type": "vector",
      "id": "F",
      "on": "AB",
      "at": "C",
      "direction": "down",
      "value": 10,
      "label": "\\vec{F}",
      "label_position": "left"
    },
    {
      "type": "load",
      "id": "q",
      "beam": "AB",
      "span": [
        0.5,
        1
      ],
      "value": 2,
      "label": "$q = 2$ kN/m"
    },
    {
      "type": "dimension",
      "between": [
        "A",
        "C"
      ],
      "text": "2 m",
      "offset": -1.2
    },
    {
      "type": "dimension",
      "between": [
        "A",
        "B"
      ],
      "text": "8 m",
      "offset": -1.9
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vectors": {
    "F": {
      "on": "AB",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 10.0,
      "x": 0.0,
      "y": -10.0
    }
  },
  "beams": {
    "AB": {
      "length": 8.0,
      "loads": [
        "F",
        "q"
      ],
      "supports": [
        "sA",
        "sB"
      ],
      "status": "solved",
      "reactions": {
        "sA": {
          "x": 0.0,
          "y": 9.5,
          "magnitude": 9.5
        },
        "sB": {
          "x": 0.0,
          "y": 8.5,
          "magnitude": 8.5
        }
      },
      "total_load_x": 0.0,
      "total_load_y": -18.0
    }
  }
}
```

</details>

<a id="mechanics-spring-oscillator"></a>
### Spring oscillator

![mechanics / spring_oscillator](mechanics/spring_oscillator.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "ground",
      "id": "floor",
      "y": 0
    },
    {
      "type": "wall",
      "id": "w",
      "x": 0,
      "y_range": [
        0,
        1.8
      ],
      "side": "left"
    },
    {
      "type": "block",
      "id": "M",
      "on": "floor",
      "position": 4,
      "label": "m",
      "width": 1.2,
      "height": 1
    },
    {
      "type": "spring",
      "id": "k",
      "between": [
        "w",
        "M"
      ],
      "coils": 9,
      "label": "k",
      "stiffness": 40,
      "rest_length": 0.25,
      "length_value": 0.32
    },
    {
      "type": "vector",
      "id": "W",
      "on": "M",
      "direction": "down",
      "length": 1.2,
      "label": "\\vec{P}"
    },
    {
      "type": "vector",
      "id": "R",
      "on": "M",
      "at": "contact",
      "direction": "up",
      "length": 1.2,
      "label": "\\vec{R}",
      "label_position": "right"
    },
    {
      "type": "vector",
      "id": "T",
      "on": "M",
      "at": "back",
      "direction": "left",
      "length": 0.8,
      "label": "\\vec{T}",
      "label_position": "above"
    },
    {
      "type": "axes",
      "id": "ax",
      "origin": [
        0,
        -0.7
      ],
      "labels": [
        "x",
        "y"
      ],
      "length": 5.5,
      "draw": "x"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "springs": {
    "k": {
      "between": [
        "w",
        "M"
      ],
      "drawn_length": 3.4,
      "length": 0.32,
      "rest_length": 0.25,
      "extension": 0.07,
      "force": 2.8,
      "state": "stretched"
    }
  },
  "vectors": {
    "W": {
      "on": "M",
      "kind": "force",
      "direction_deg": -90.0
    },
    "R": {
      "on": "M",
      "kind": "force",
      "direction_deg": 90.0
    },
    "T": {
      "on": "M",
      "kind": "force",
      "direction_deg": 180.0
    }
  }
}
```

</details>

## plot

Graphs of functions: curves, asymptotes, tangents, areas, points, with PGFPlots.

<a id="plot-area-between-curves"></a>
### Area between curves

![plot / area_between_curves](plot/area_between_curves.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "x_range": [
      -0.2,
      1.4
    ],
    "y_range": [
      -0.2,
      1.4
    ],
    "x_step": 0.5,
    "y_step": 0.5,
    "equal_axes": true,
    "width": 8
  },
  "elements": [
    {
      "type": "area",
      "expression": "sqrt(x)",
      "lower_expression": "x^2",
      "domain": [
        0,
        1
      ],
      "label": "\\mathcal{A}",
      "style": {
        "color": "teal",
        "fill": "teal",
        "opacity": 0.2,
        "thickness": "thin"
      }
    },
    {
      "type": "function",
      "expression": "sqrt(x)",
      "domain": [
        0,
        1.4
      ],
      "label": {
        "text": "y = \\sqrt{x}",
        "pos": 0.55,
        "anchor": "above left"
      }
    },
    {
      "type": "function",
      "expression": "x^2",
      "domain": [
        -0.2,
        1.18
      ],
      "label": {
        "text": "y = x^2",
        "pos": 0.97,
        "anchor": "right"
      },
      "style": {
        "color": "red"
      }
    },
    {
      "type": "points",
      "coordinates": [
        [
          0,
          0
        ],
        [
          1,
          1
        ]
      ],
      "labels": [
        "O",
        "A(1, 1)"
      ],
      "label_anchor": "below right"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "x_range": [
    -0.2,
    1.4
  ],
  "y_range": [
    -0.2,
    1.4
  ],
  "functions": [
    {
      "expression": "\\sqrt{x}",
      "domain": [
        0.0,
        1.4
      ],
      "derivative": "\\frac{1}{2 \\sqrt{x}}",
      "zeros": [
        {
          "x": 0.0,
          "exact": "0"
        }
      ],
      "local_minima": [],
      "local_maxima": [],
      "singularities": [],
      "y_intercept": 0.0
    },
    {
      "expression": "x^{2}",
      "domain": [
        -0.2,
        1.18
      ],
      "derivative": "2 x",
      "zeros": [
        {
          "x": 0.0,
          "exact": "0"
        }
      ],
      "local_minima": [
        {
          "x": 0.0,
          "y": 0.0,
          "x_exact": "0"
        }
      ],
      "local_maxima": [],
      "singularities": [],
      "y_intercept": 0.0
    }
  ],
  "areas": [
    {
      "between": [
        "\\sqrt{x}",
        "x^{2}"
      ],
      "interval": [
        0.0,
        1.0
      ],
      "integral": 0.3333,
      "area": 0.3333
    }
  ]
}
```

</details>

<a id="plot-exponential-logarithm"></a>
### Exponential logarithm

![plot / exponential_logarithm](plot/exponential_logarithm.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "x_range": [
      -3,
      5
    ],
    "y_range": [
      -3,
      5
    ],
    "x_step": 1,
    "y_step": 1,
    "equal_axes": true,
    "width": 9
  },
  "elements": [
    {
      "type": "function",
      "expression": "e^x",
      "domain": [
        -3,
        1.6
      ],
      "label": {
        "text": "y = e^x",
        "pos": 0.85,
        "anchor": "left"
      },
      "style": {
        "color": "blue"
      }
    },
    {
      "type": "function",
      "expression": "ln(x)",
      "domain": [
        0.04,
        5
      ],
      "label": {
        "text": "y = \\ln x",
        "pos": 0.85,
        "anchor": "below"
      },
      "style": {
        "color": "red"
      }
    },
    {
      "type": "function",
      "expression": "x",
      "label": {
        "text": "y = x",
        "pos": 0.95,
        "anchor": "above left"
      },
      "style": {
        "color": "gray",
        "line": "dotted",
        "thickness": "semithick"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "x_range": [
    -3.0,
    5.0
  ],
  "y_range": [
    -3.0,
    5.0
  ],
  "functions": [
    {
      "expression": "e^{x}",
      "domain": [
        -3.0,
        1.6
      ],
      "derivative": "e^{x}",
      "zeros": [],
      "local_minima": [],
      "local_maxima": [],
      "singularities": [],
      "y_intercept": 1.0
    },
    {
      "expression": "\\ln{\\left(x \\right)}",
      "domain": [
        0.04,
        5.0
      ],
      "derivative": "\\frac{1}{x}",
      "zeros": [
        {
          "x": 1.0,
          "exact": "1"
        }
      ],
      "local_minima": [],
      "local_maxima": [],
      "singularities": []
    },
    {
      "expression": "x",
      "domain": [
        -3.0,
        5.0
      ],
      "derivative": "1",
      "zeros": [
        {
          "x": 0.0,
          "exact": "0"
        }
      ],
      "local_minima": [],
      "local_maxima": [],
      "singularities": [],
      "y_intercept": 0.0
    }
  ]
}
```

</details>

<a id="plot-polynomial-study"></a>
### Polynomial study

![plot / polynomial_study](plot/polynomial_study.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "$f(x) = x^3 - 3x + 1$",
    "x_range": [
      -2.5,
      2.5
    ],
    "y_range": [
      -3,
      5
    ],
    "x_step": 1,
    "y_step": 1
  },
  "elements": [
    {
      "type": "function",
      "expression": "x^3 - 3x + 1",
      "label": {
        "text": "\\mathcal{C}_f",
        "pos": 0.92,
        "anchor": "right"
      }
    },
    {
      "type": "points",
      "coordinates": [
        [
          -1,
          3
        ]
      ],
      "labels": [
        "M(-1, 3)"
      ],
      "label_anchor": "above",
      "projections": true,
      "style": {
        "color": "red"
      }
    },
    {
      "type": "points",
      "coordinates": [
        [
          1,
          -1
        ]
      ],
      "labels": [
        "m(1, -1)"
      ],
      "label_anchor": "below right",
      "projections": true,
      "style": {
        "color": "red"
      }
    },
    {
      "type": "tangent",
      "expression": "x^3 - 3x + 1",
      "at_x": 0,
      "domain": [
        -1.2,
        1.4
      ],
      "style": {
        "color": "teal",
        "line": "dashed"
      },
      "label": {
        "text": "T_0",
        "pos": 1.0,
        "anchor": "right"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "x_range": [
    -2.5,
    2.5
  ],
  "y_range": [
    -3.0,
    5.0
  ],
  "functions": [
    {
      "expression": "x^{3} - 3 x + 1",
      "domain": [
        -2.5,
        2.5
      ],
      "derivative": "3 x^{2} - 3",
      "zeros": [
        {
          "x": -1.8794
        },
        {
          "x": 0.3473
        },
        {
          "x": 1.5321
        }
      ],
      "local_minima": [
        {
          "x": 1.0,
          "y": -1.0,
          "x_exact": "1"
        }
      ],
      "local_maxima": [
        {
          "x": -1.0,
          "y": 3.0,
          "x_exact": "-1"
        }
      ],
      "singularities": [],
      "y_intercept": 1.0
    }
  ],
  "tangents": [
    {
      "function": "x^{3} - 3 x + 1",
      "at_x": 0.0,
      "point": [
        0.0,
        1.0
      ],
      "slope": -3.0,
      "equation": "y = - 3 x + 1"
    }
  ]
}
```

</details>

<a id="plot-rational-asymptotes"></a>
### Rational asymptotes

![plot / rational_asymptotes](plot/rational_asymptotes.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "x_range": [
      -4,
      6
    ],
    "y_range": [
      -8,
      12
    ],
    "x_step": 1,
    "y_step": 2
  },
  "elements": [
    {
      "type": "function",
      "expression": "(x^2 + 1)/(x - 1)",
      "label": {
        "text": "\\mathcal{C}_f",
        "pos": 0.9,
        "anchor": "above left"
      }
    },
    {
      "type": "asymptote",
      "orientation": "vertical",
      "position": 1,
      "label": {
        "text": "x = 1",
        "pos": 0.97,
        "anchor": "right"
      }
    },
    {
      "type": "asymptote",
      "orientation": "oblique",
      "expression": "x + 1",
      "label": {
        "text": "y = x + 1",
        "pos": 0.97,
        "anchor": "below right"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "x_range": [
    -4.0,
    6.0
  ],
  "y_range": [
    -8.0,
    12.0
  ],
  "functions": [
    {
      "expression": "\\frac{x^{2} + 1}{x - 1}",
      "domain": [
        -4.0,
        6.0
      ],
      "derivative": "\\frac{- x^{2} + 2 x \\left(x - 1\\right) - 1}{\\left(x - 1\\right)^{2}}",
      "zeros": [],
      "local_minima": [
        {
          "x": 2.4142,
          "y": 4.8284,
          "x_exact": "1 + \\sqrt{2}"
        }
      ],
      "local_maxima": [
        {
          "x": -0.4142,
          "y": -0.8284,
          "x_exact": "1 - \\sqrt{2}"
        }
      ],
      "singularities": [
        1.0
      ],
      "y_intercept": -1.0
    }
  ],
  "asymptotes": [
    "x = 1",
    "y = x + 1"
  ]
}
```

</details>

<a id="plot-tangent-and-area"></a>
### Tangent and area

![plot / tangent_and_area](plot/tangent_and_area.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "x_range": [
      -1,
      4
    ],
    "y_range": [
      -1,
      7
    ],
    "x_step": 1,
    "y_step": 1
  },
  "elements": [
    {
      "type": "area",
      "expression": "x^2 - 2x + 3",
      "domain": [
        0,
        2
      ],
      "label": "\\mathcal{A}",
      "style": {
        "color": "blue",
        "fill": "blue",
        "opacity": 0.15,
        "hatch": "north east lines",
        "thickness": "thin"
      }
    },
    {
      "type": "function",
      "expression": "x^2 - 2x + 3",
      "label": {
        "text": "\\mathcal{C}_f",
        "pos": 0.95,
        "anchor": "left"
      }
    },
    {
      "type": "tangent",
      "expression": "x^2 - 2x + 3",
      "at_x": 2.5,
      "domain": [
        1.2,
        3.6
      ],
      "label": {
        "text": "T",
        "pos": 0.95,
        "anchor": "right"
      }
    },
    {
      "type": "points",
      "coordinates": [
        [
          1,
          2
        ]
      ],
      "labels": [
        "S(1, 2)"
      ],
      "label_anchor": "below",
      "projections": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "x_range": [
    -1.0,
    4.0
  ],
  "y_range": [
    -1.0,
    7.0
  ],
  "functions": [
    {
      "expression": "x^{2} - 2 x + 3",
      "domain": [
        -1.0,
        4.0
      ],
      "derivative": "2 x - 2",
      "zeros": [],
      "local_minima": [
        {
          "x": 1.0,
          "y": 2.0,
          "x_exact": "1"
        }
      ],
      "local_maxima": [],
      "singularities": [],
      "y_intercept": 3.0
    }
  ],
  "tangents": [
    {
      "function": "x^{2} - 2 x + 3",
      "at_x": 2.5,
      "point": [
        2.5,
        4.25
      ],
      "slope": 3.0,
      "equation": "y = 3 x - \\frac{13}{4}"
    }
  ],
  "areas": [
    {
      "between": [
        "x^{2} - 2 x + 3",
        "0"
      ],
      "interval": [
        0.0,
        2.0
      ],
      "integral": 4.6667,
      "area": 4.6667,
      "integral_exact": "\\frac{14}{3}"
    }
  ]
}
```

</details>

<a id="plot-trigonometric"></a>
### Trigonometric

![plot / trigonometric](plot/trigonometric.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "x_range": [
      -6.8,
      6.8
    ],
    "y_range": [
      -1.6,
      1.6
    ],
    "y_step": 0.5,
    "x_ticks": [
      [
        -6.28319,
        "-2\\pi"
      ],
      [
        -4.71239,
        "-\\frac{3\\pi}{2}"
      ],
      [
        -3.14159,
        "-\\pi"
      ],
      [
        -1.5708,
        "-\\frac{\\pi}{2}"
      ],
      [
        1.5708,
        "\\frac{\\pi}{2}"
      ],
      [
        3.14159,
        "\\pi"
      ],
      [
        4.71239,
        "\\frac{3\\pi}{2}"
      ],
      [
        6.28319,
        "2\\pi"
      ]
    ],
    "legend": true,
    "legend_position": "outer north east",
    "width": 12,
    "height": 5
  },
  "elements": [
    {
      "type": "function",
      "expression": "sin(x)",
      "legend": "$\\sin x$",
      "style": {
        "color": "blue"
      }
    },
    {
      "type": "function",
      "expression": "cos(x)",
      "legend": "$\\cos x$",
      "style": {
        "color": "red",
        "line": "dashed"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "x_range": [
    -6.8,
    6.8
  ],
  "y_range": [
    -1.6,
    1.6
  ],
  "functions": [
    {
      "expression": "\\sin{\\left(x \\right)}",
      "domain": [
        -6.8,
        6.8
      ],
      "derivative": "\\cos{\\left(x \\right)}",
      "zeros": [
        {
          "x": -6.2832,
          "exact": "- 2 \\pi"
        },
        {
          "x": -3.1416,
          "exact": "- \\pi"
        },
        {
          "x": 0.0,
          "exact": "0"
        },
        {
          "x": 3.1416,
          "exact": "\\pi"
        },
        {
          "x": 6.2832,
          "exact": "2 \\pi"
        }
      ],
      "local_minima": [
        {
          "x": -1.5708,
          "y": -1.0,
          "x_exact": "- \\frac{\\pi}{2}"
        },
        {
          "x": 4.7124,
          "y": -1.0,
          "x_exact": "\\frac{3 \\pi}{2}"
        }
      ],
      "local_maxima": [
        {
          "x": -4.7124,
          "y": 1.0,
          "x_exact": "- \\frac{3 \\pi}{2}"
        },
        {
          "x": 1.5708,
          "y": 1.0,
          "x_exact": "\\frac{\\pi}{2}"
        }
      ],
      "singularities": [],
      "y_intercept": 0.0
    },
    {
      "expression": "\\cos{\\left(x \\right)}",
      "domain": [
        -6.8,
        6.8
      ],
      "derivative": "- \\sin{\\left(x \\right)}",
      "zeros": [
        {
          "x": -4.7124,
          "exact": "- \\frac{3 \\pi}{2}"
        },
        {
          "x": -1.5708,
          "exact": "- \\frac{\\pi}{2}"
        },
        {
          "x": 1.5708,
          "exact": "\\frac{\\pi}{2}"
        },
        {
          "x": 4.7124,
          "exact": "\\frac{3 \\pi}{2}"
        }
      ],
      "local_minima": [
        {
          "x": -3.1416,
          "y": -1.0,
          "x_exact": "- \\pi"
        },
        {
          "x": 3.1416,
          "y": -1.0,
          "x_exact": "\\pi"
        }
      ],
      "local_maxima": [
        {
          "x": -6.2832,
          "y": 1.0,
          "x_exact": "- 2 \\pi"
        },
        {
          "x": 0.0,
          "y": 1.0,
          "x_exact": "0"
        },
        {
          "x": 6.2832,
          "y": 1.0,
          "x_exact": "2 \\pi"
        }
      ],
      "singularities": [],
      "y_intercept": 1.0
    }
  ]
}
```

</details>

## sign

Sign tables: the sign of each factor and of the whole expression.

<a id="sign-hatched-domain"></a>
### Hatched domain

![sign / hatched_domain](sign/hatched_domain.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "options": [
    "lgt=2.5",
    "espcl=2"
  ],
  "studied_function": "h(x) = \\sqrt{x^2-1}",
  "x_values": [
    "-\\infty",
    "-1",
    "1",
    "+\\infty"
  ],
  "lines": [
    {
      "label": "x^2-1",
      "contents": [
        "+",
        "-",
        "+"
      ],
      "separators": [
        "",
        "z",
        "z",
        ""
      ]
    },
    {
      "label": "\\sqrt{x^2-1}",
      "height": 1.2,
      "contents": [
        "+",
        "h",
        "+"
      ],
      "separators": [
        "",
        "z",
        "z",
        ""
      ],
      "is_conclusion": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "expression": "h(x) = \\sqrt{x^2-1}",
  "zeros": [
    "-1",
    "1"
  ],
  "forbidden_values": [],
  "positive_on": [
    "(-\\infty, -1)",
    "(1, +\\infty)"
  ],
  "negative_on": []
}
```

</details>

<a id="sign-quadratic-product"></a>
### Quadratic product

![sign / quadratic_product](sign/quadratic_product.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "studied_function": "g(x) = (x+3)(2-x)",
  "x_values": [
    "-\\infty",
    "-3",
    "2",
    "+\\infty"
  ],
  "lines": [
    {
      "label": "x+3",
      "contents": [
        "-",
        "+",
        "+"
      ],
      "separators": [
        "",
        "z",
        "t",
        ""
      ]
    },
    {
      "label": "2-x",
      "contents": [
        "+",
        "+",
        "-"
      ],
      "separators": [
        "",
        "t",
        "z",
        ""
      ]
    },
    {
      "label": "(x+3)(2-x)",
      "contents": [
        "-",
        "+",
        "-"
      ],
      "separators": [
        "",
        "z",
        "z",
        ""
      ],
      "is_conclusion": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "expression": "g(x) = (x+3)(2-x)",
  "zeros": [
    "-3",
    "2"
  ],
  "forbidden_values": [],
  "positive_on": [
    "(-3, 2)"
  ],
  "negative_on": [
    "(-\\infty, -3)",
    "(2, +\\infty)"
  ]
}
```

</details>

<a id="sign-rational-function"></a>
### Rational function

![sign / rational_function](sign/rational_function.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "studied_function": "f(x) = \\frac{x-1}{x+2}",
  "x_values": [
    "-\\infty",
    "-2",
    "1",
    "+\\infty"
  ],
  "lines": [
    {
      "label": "x-1",
      "contents": [
        "-",
        "-",
        "+"
      ],
      "separators": [
        "",
        "t",
        "z",
        ""
      ]
    },
    {
      "label": "x+2",
      "contents": [
        "-",
        "+",
        "+"
      ],
      "separators": [
        "",
        "z",
        "t",
        ""
      ]
    },
    {
      "label": "\\frac{x-1}{x+2}",
      "height": 1.5,
      "contents": [
        "+",
        "-",
        "+"
      ],
      "separators": [
        "",
        "d",
        "z",
        ""
      ],
      "is_conclusion": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "expression": "f(x) = \\frac{x-1}{x+2}",
  "zeros": [
    "1"
  ],
  "forbidden_values": [
    "-2"
  ],
  "positive_on": [
    "(-\\infty, -2)",
    "(1, +\\infty)"
  ],
  "negative_on": [
    "(-2, 1)"
  ]
}
```

</details>

## table

Tables of values and data tables, with rules or a full grid.

<a id="table-grade-distribution"></a>
### Grade distribution

![table / grade_distribution](table/grade_distribution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "modern",
  "table_config": {
    "title": "Test scores of a class of 40 students",
    "column_alignments": "lccc"
  },
  "rows": [
    {
      "type": "header",
      "cells": [
        "Score range",
        "Count",
        "Frequency (%)",
        "Cumulative count"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[0, 25)",
        "4",
        "10",
        "4"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[25, 50)",
        "12",
        "30",
        "16"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[50, 75)",
        "18",
        "45",
        "34"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[75, 100]",
        "6",
        "15",
        "40"
      ]
    },
    {
      "type": "footer",
      "cells": [
        "Total",
        "40",
        "100",
        ""
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "columns": 4,
  "header_rows": 1,
  "data_rows": 4,
  "footer_rows": 1,
  "numeric_columns": {
    "Count": {
      "sum": 40.0,
      "mean": 10.0,
      "min": 4.0,
      "max": 18.0
    },
    "Frequency (%)": {
      "sum": 100.0,
      "mean": 25.0,
      "min": 10.0,
      "max": 45.0
    },
    "Cumulative count": {
      "sum": 94.0,
      "mean": 23.5,
      "min": 4.0,
      "max": 40.0
    }
  }
}
```

</details>

<a id="table-material-properties"></a>
### Material properties

![table / material_properties](table/material_properties.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "modern",
  "table_config": {
    "title": "Mechanical properties of common materials",
    "column_alignments": "lrrr"
  },
  "rows": [
    {
      "type": "header",
      "cells": [
        "Material",
        "$E$ (GPa)",
        "$\\rho$ (kg/m$^3$)",
        "$\\sigma_y$ (MPa)"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "Structural steel S235",
        "210",
        "7850",
        "235"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "Aluminium 6061-T6",
        "69",
        "2700",
        "276"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "Titanium Ti-6Al-4V",
        "114",
        "4430",
        "880"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "Copper C11000 (annealed)",
        "117",
        "8940",
        "69"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "columns": 4,
  "header_rows": 1,
  "data_rows": 4,
  "footer_rows": 0,
  "numeric_columns": {
    "$E$ (GPa)": {
      "sum": 510.0,
      "mean": 127.5,
      "min": 69.0,
      "max": 210.0
    },
    "$\\rho$ (kg/m$^3$)": {
      "sum": 23920.0,
      "mean": 5980.0,
      "min": 2700.0,
      "max": 8940.0
    },
    "$\\sigma_y$ (MPa)": {
      "sum": 1460.0,
      "mean": 365.0,
      "min": 69.0,
      "max": 880.0
    }
  }
}
```

</details>

<a id="table-values-of-a-function"></a>
### Values of a function

![table / values_of_a_function](table/values_of_a_function.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "classic_grid",
  "rows": [
    {
      "type": "header",
      "cells": [
        "$x$",
        "$-2$",
        "$-1$",
        "$0$",
        "$1$",
        "$2$",
        "$3$"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "$f(x) = x^2 - 2x$",
        "$8$",
        "$3$",
        "$0$",
        "$-1$",
        "$0$",
        "$3$"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "columns": 7,
  "header_rows": 1,
  "data_rows": 1,
  "footer_rows": 0,
  "numeric_columns": {
    "$-2$": {
      "sum": 8.0,
      "mean": 8.0,
      "min": 8.0,
      "max": 8.0
    },
    "$-1$": {
      "sum": 3.0,
      "mean": 3.0,
      "min": 3.0,
      "max": 3.0
    },
    "$0$": {
      "sum": 0.0,
      "mean": 0.0,
      "min": 0.0,
      "max": 0.0
    },
    "$1$": {
      "sum": -1.0,
      "mean": -1.0,
      "min": -1.0,
      "max": -1.0
    },
    "$2$": {
      "sum": 0.0,
      "mean": 0.0,
      "min": 0.0,
      "max": 0.0
    },
    "$3$": {
      "sum": 3.0,
      "mean": 3.0,
      "min": 3.0,
      "max": 3.0
    }
  }
}
```

</details>

## variation

Variation tables: derivative sign, arrows, extrema, asymptotes, forbidden values.

<a id="variation-cubic-inflection"></a>
### Cubic inflection

![variation / cubic_inflection](variation/cubic_inflection.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f'(x)": 1,
    "f(x)": 2.5
  },
  "x_values": [
    "-\\infty",
    "+\\infty"
  ],
  "lines": [
    {
      "type": "sign",
      "contents": [
        "+"
      ],
      "separators": [
        "",
        ""
      ]
    },
    {
      "type": "variation",
      "points": [
        {
          "type": "start",
          "y": "-\\infty"
        },
        {
          "type": "end",
          "y": "+\\infty"
        }
      ]
    }
  ],
  "intermediate_values": [
    {
      "on_interval": [
        "-\\infty",
        "+\\infty"
      ],
      "position": 0.5,
      "point_x": "0",
      "point_y": "0"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(-\\infty, +\\infty)"
  ],
  "decreasing_on": [],
  "extrema": [],
  "vertical_asymptotes": [],
  "limits": {
    "x -> -\\infty": "-\\infty",
    "x -> +\\infty": "+\\infty"
  }
}
```

</details>

<a id="variation-intermediate-value-theorem"></a>
### Intermediate value theorem

![variation / intermediate_value_theorem](variation/intermediate_value_theorem.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f'(x)": 1,
    "f(x) = 3x^2-2x-1": 2.5
  },
  "x_values": [
    "-1",
    "\\frac{1}{3}",
    "2"
  ],
  "lines": [
    {
      "type": "sign",
      "contents": [
        "-",
        "+"
      ],
      "separators": [
        "",
        "z",
        ""
      ]
    },
    {
      "type": "variation",
      "points": [
        {
          "type": "start",
          "y": "4"
        },
        {
          "type": "min",
          "y": "-\\frac{4}{3}"
        },
        {
          "type": "end",
          "y": "7"
        }
      ]
    }
  ],
  "intermediate_values": [
    {
      "on_interval": [
        "\\frac{1}{3}",
        "2"
      ],
      "position": 0.45,
      "point_x": "\\alpha",
      "point_y": "0"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(\\frac{1}{3}, 2)"
  ],
  "decreasing_on": [
    "(-1, \\frac{1}{3})"
  ],
  "extrema": [
    {
      "type": "local minimum",
      "x": "\\frac{1}{3}",
      "value": "-\\frac{4}{3}"
    }
  ],
  "vertical_asymptotes": [],
  "limits": {}
}
```

</details>

<a id="variation-logarithm"></a>
### Logarithm

![variation / logarithm](variation/logarithm.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f'(x)": 1,
    "f(x) = \\ln x - x": 2.5
  },
  "x_values": [
    "0",
    "1",
    "+\\infty"
  ],
  "lines": [
    {
      "type": "sign",
      "contents": [
        "+",
        "-"
      ],
      "separators": [
        "d",
        "z",
        ""
      ]
    },
    {
      "type": "variation",
      "points": [
        {
          "type": "forbidden_start",
          "y": "-\\infty"
        },
        {
          "type": "max",
          "y": "-1"
        },
        {
          "type": "end",
          "y": "-\\infty"
        }
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(0, 1)"
  ],
  "decreasing_on": [
    "(1, +\\infty)"
  ],
  "extrema": [
    {
      "type": "local maximum",
      "x": "1",
      "value": "-1"
    }
  ],
  "vertical_asymptotes": [],
  "limits": {
    "x -> +\\infty": "-\\infty",
    "x -> 0^+": "-\\infty"
  }
}
```

</details>

<a id="variation-rational-asymptote"></a>
### Rational asymptote

![variation / rational_asymptote](variation/rational_asymptote.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f'(x)": 1,
    "f(x)": 2.5
  },
  "x_values": [
    "-\\infty",
    "1",
    "2",
    "3",
    "+\\infty"
  ],
  "lines": [
    {
      "type": "sign",
      "contents": [
        "+",
        "-",
        "-",
        "+"
      ],
      "separators": [
        "",
        "z",
        "d",
        "z",
        ""
      ]
    },
    {
      "type": "variation",
      "points": [
        {
          "type": "start",
          "y": "-\\infty"
        },
        {
          "type": "max",
          "y": "1"
        },
        {
          "type": "discontinuity",
          "y_left": "-\\infty",
          "y_right": "+\\infty"
        },
        {
          "type": "min",
          "y": "5"
        },
        {
          "type": "end",
          "y": "+\\infty"
        }
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(-\\infty, 1)",
    "(3, +\\infty)"
  ],
  "decreasing_on": [
    "(1, 2)",
    "(2, 3)"
  ],
  "extrema": [
    {
      "type": "local maximum",
      "x": "1",
      "value": "1"
    },
    {
      "type": "local minimum",
      "x": "3",
      "value": "5"
    }
  ],
  "vertical_asymptotes": [
    "2"
  ],
  "limits": {
    "x -> -\\infty": "-\\infty",
    "x -> +\\infty": "+\\infty",
    "x -> 2^-": "-\\infty",
    "x -> 2^+": "+\\infty"
  }
}
```

</details>

<a id="variation-square-without-derivative"></a>
### Square without derivative

![variation / square_without_derivative](variation/square_without_derivative.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f(x) = x^2": 2
  },
  "x_values": [
    "-3",
    "0",
    "3"
  ],
  "lines": [
    {
      "type": "variation",
      "points": [
        {
          "type": "start",
          "y": "9"
        },
        {
          "type": "min",
          "y": "0"
        },
        {
          "type": "end",
          "y": "9"
        }
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(0, 3)"
  ],
  "decreasing_on": [
    "(-3, 0)"
  ],
  "extrema": [
    {
      "type": "local minimum",
      "x": "0",
      "value": "0"
    }
  ],
  "vertical_asymptotes": [],
  "limits": {}
}
```

</details>
