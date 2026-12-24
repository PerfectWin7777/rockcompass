# plot

Graphs of functions: curves, asymptotes, tangents, areas, points, with PGFPlots.

[All the tools](../README.md) · [Guide of `plot`](../../../src/rockcompass/tools/plot/guide.md)

[Area between curves](#area-between-curves) · [Complete](#complete) · [Exponential logarithm](#exponential-logarithm) · [Polynomial study](#polynomial-study) · [Rational asymptotes](#rational-asymptotes) · [Tangent and area](#tangent-and-area) · [Trigonometric](#trigonometric)

## Area between curves

![plot / area_between_curves](area_between_curves.png)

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

## Complete

![plot / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "$f(x) = x^3 - 3x + 1$",
    "x_label": "$x$",
    "y_label": "$y$",
    "x_range": [
      -2.5,
      2.5
    ],
    "y_range": [
      -3,
      5
    ],
    "axes": "middle",
    "grid": "major",
    "x_step": 1,
    "y_step": 1,
    "width": 10,
    "equal_axes": false,
    "legend": false,
    "legend_position": "north east"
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
      "label_anchor": "above left",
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
  ],
  "style": {
    "C_f": {
      "color": "blue!80!black",
      "width": 1.8,
      "label": "y = f(x)"
    },
    "T_0": {
      "color": "orange!90!black",
      "line": "dashed"
    },
    "points": {
      "color": "red!80!black",
      "size": 1.3
    },
    "projections": {
      "color": "gray",
      "line": "dotted"
    },
    "grid": {
      "color": "gray!25"
    },
    "axis": {
      "width": 1
    },
    "title": {
      "size": 13
    }
  }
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

## Exponential logarithm

![plot / exponential_logarithm](exponential_logarithm.png)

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

## Polynomial study

![plot / polynomial_study](polynomial_study.png)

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
      "label_anchor": "above left",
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

## Rational asymptotes

![plot / rational_asymptotes](rational_asymptotes.png)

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

## Tangent and area

![plot / tangent_and_area](tangent_and_area.png)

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

## Trigonometric

![plot / trigonometric](trigonometric.png)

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
