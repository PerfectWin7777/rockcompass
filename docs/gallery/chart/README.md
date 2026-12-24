# chart

Statistical charts (bars, stems, histograms, lines, scatter with regression, box plots, pies) and periodic signals.

[All the tools](../README.md) · [Guide of `chart`](../../../src/rockcompass/tools/chart/guide.md)

[Boxplots](#boxplots) · [Complete](#complete) · [Damped oscillation](#damped-oscillation) · [Donut energy](#donut-energy) · [Grouped bars](#grouped-bars) · [Histogram unequal classes](#histogram-unequal-classes) · [Histogram with polygon](#histogram-with-polygon) · [Horizontal bars](#horizontal-bars) · [Pie budget](#pie-budget) · [Rlc phase shift](#rlc-phase-shift) · [Scatter regression](#scatter-regression) · [Square and triangle](#square-and-triangle) · [Stacked bars](#stacked-bars) · [Stem children](#stem-children) · [Temperature lines](#temperature-lines)

## Boxplots

![chart / boxplots](boxplots.png)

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

## Complete

![chart / complete](complete.png)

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
    "width": 11,
    "height": 7,
    "grid": true,
    "legend": true,
    "legend_position": "below",
    "decimals": 2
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
    ],
    "stacked": false,
    "horizontal": false,
    "bar_width": 0.7,
    "value_labels": true
  },
  "style": {
    "class_a": {
      "fill": "teal!55",
      "color": "teal!60!black"
    },
    "class_b": {
      "fill": "orange!55",
      "color": "orange!60!black"
    },
    "value_labels": {
      "size": 7
    },
    "grid": {
      "color": "gray!40",
      "line": "dotted"
    },
    "axis": {
      "width": 0.8
    },
    "y_label": {
      "label": "Average (out of 20)",
      "color": "gray!50!black"
    },
    "title": {
      "size": 13,
      "bold": true
    },
    "legend": {
      "size": 9
    }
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

## Damped oscillation

![chart / damped_oscillation](damped_oscillation.png)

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

## Donut energy

![chart / donut_energy](donut_energy.png)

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

## Grouped bars

![chart / grouped_bars](grouped_bars.png)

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

## Histogram unequal classes

![chart / histogram_unequal_classes](histogram_unequal_classes.png)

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

## Histogram with polygon

![chart / histogram_with_polygon](histogram_with_polygon.png)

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

## Horizontal bars

![chart / horizontal_bars](horizontal_bars.png)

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

## Pie budget

![chart / pie_budget](pie_budget.png)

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

## Rlc phase shift

![chart / rlc_phase_shift](rlc_phase_shift.png)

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

## Scatter regression

![chart / scatter_regression](scatter_regression.png)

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

## Square and triangle

![chart / square_and_triangle](square_and_triangle.png)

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

## Stacked bars

![chart / stacked_bars](stacked_bars.png)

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

## Stem children

![chart / stem_children](stem_children.png)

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

## Temperature lines

![chart / temperature_lines](temperature_lines.png)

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
