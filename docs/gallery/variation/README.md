# variation

Variation tables: derivative sign, arrows, extrema, asymptotes, forbidden values.

[All the tools](../README.md) · [Guide of `variation`](../../../src/rockcompass/tools/variation/guide.md)

[Complete](#complete) · [Cubic inflection](#cubic-inflection) · [Intermediate value theorem](#intermediate-value-theorem) · [Logarithm](#logarithm) · [Rational asymptote](#rational-asymptote) · [Square without derivative](#square-without-derivative)

## Complete

![variation / complete](complete.png)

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
  ],
  "style": {
    "rising": {
      "color": "green!50!black",
      "width": 1.6
    },
    "falling": {
      "color": "red!80!black",
      "width": 1.6
    },
    "plus": {
      "color": "green!50!black",
      "bold": true
    },
    "minus": {
      "color": "red!80!black",
      "bold": true
    },
    "function_values": {
      "color": "blue!80!black"
    },
    "double_bars": {
      "width": 1.2
    },
    "row_titles": {
      "size": 11
    },
    "frame": {
      "width": 0.8
    }
  }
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

## Cubic inflection

![variation / cubic_inflection](cubic_inflection.png)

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

## Intermediate value theorem

![variation / intermediate_value_theorem](intermediate_value_theorem.png)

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
        "0",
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

## Logarithm

![variation / logarithm](logarithm.png)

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
        "0",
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

## Rational asymptote

![variation / rational_asymptote](rational_asymptote.png)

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
        "0",
        "d",
        "0",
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

## Square without derivative

![variation / square_without_derivative](square_without_derivative.png)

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
