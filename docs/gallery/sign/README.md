# sign

Sign tables: the sign of each factor and of the whole expression.

[All the tools](../README.md) · [Guide of `sign`](../../../src/rockcompass/tools/sign/guide.md)

[Complete](#complete) · [Hatched domain](#hatched-domain) · [Quadratic product](#quadratic-product) · [Rational function](#rational-function)

## Complete

![sign / complete](complete.png)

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
      "height": 1,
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
  ],
  "style": {
    "plus": {
      "color": "green!50!black",
      "size": 13
    },
    "minus": {
      "color": "red!80!black",
      "size": 13
    },
    "zeros": {
      "color": "blue!80!black"
    },
    "double_bars": {
      "color": "red!80!black"
    },
    "row_titles": {
      "color": "black",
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

## Hatched domain

![sign / hatched_domain](hatched_domain.png)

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

## Quadratic product

![sign / quadratic_product](quadratic_product.png)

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

## Rational function

![sign / rational_function](rational_function.png)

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
