# dipole_characteristic

Current-voltage characteristics: resistors, generators, motors and electrolysers, diodes, LEDs, Zener diodes, lamps, measured points with their fitted line, receivers in series, and the operating point computed where a generator meets a receiver.

[All the tools](../README.md) · [Guide of `dipole_characteristic`](../../../src/rockcompass/tools/dipole_characteristic/guide.md)

[Battery and resistor](#battery-and-resistor) · [Complete](#complete) · [Diode threshold](#diode-threshold) · [Lamp operating point french](#lamp-operating-point-french) · [Led with its resistor](#led-with-its-resistor) · [Measured generator fit](#measured-generator-fit) · [Motor and generator statement](#motor-and-generator-statement) · [Resistor measured french](#resistor-measured-french) · [Zener diode](#zener-diode)

## Battery and resistor

![dipole_characteristic / battery_and_resistor](battery_and_resistor.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "dipoles": [
    {
      "kind": "generator",
      "emf": 4.5,
      "resistance": 1.5,
      "label": "\\text{battery}"
    },
    {
      "kind": "resistor",
      "resistance": 3,
      "label": "R"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "I(U)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "\\text{battery}",
      "kind": "generator",
      "short_circuit_current_A": 3.0
    },
    {
      "dipole": "R",
      "kind": "resistor"
    }
  ],
  "operating_points": [
    {
      "generator": "\\text{battery}",
      "receiver": "R",
      "voltage_V": 3.0,
      "current_A": 1.0,
      "power_W": 3.0
    }
  ]
}
```

</details>

## Complete

![dipole_characteristic / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": false,
  "results": true,
  "width": 11,
  "digits": 3,
  "language": "en",
  "dipoles": [
    {
      "kind": "generator",
      "resistance": 5,
      "emf": 5,
      "label": "G"
    },
    {
      "kind": "led",
      "resistance": 10,
      "threshold": 1.8,
      "label": "\\text{LED}"
    },
    {
      "kind": "resistor",
      "resistance": 100,
      "label": "R"
    }
  ],
  "axes": "I(U)",
  "series": "R + \\text{LED}",
  "voltage_range": [
    0,
    6
  ],
  "current_range": [
    0,
    0.05
  ],
  "show": {
    "curves": true,
    "operating_point": true,
    "intercepts": true,
    "grid": true
  },
  "style": {
    "G": {
      "color": "blue!80!black",
      "width": 1.8
    },
    "LED": {
      "color": "red!80!black",
      "width": 1.8,
      "label": "LED"
    },
    "R": {
      "color": "gray",
      "line": "dashed"
    },
    "R+LED": {
      "color": "orange!90!black",
      "width": 1.8
    },
    "P": {
      "color": "black",
      "fill": "yellow",
      "size": 1.6
    },
    "guides": {
      "line": "dotted"
    },
    "grid": {
      "color": "gray!30"
    },
    "results": [
      "U_P",
      "I_P"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "I(U)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "G",
      "kind": "generator",
      "short_circuit_current_A": 1.0
    },
    {
      "dipole": "\\text{LED}",
      "kind": "led"
    },
    {
      "dipole": "R",
      "kind": "resistor"
    }
  ],
  "operating_points": [
    {
      "generator": "G",
      "receiver": "R + \\text{LED}",
      "voltage_V": 4.861,
      "current_A": 0.02783,
      "power_W": 0.1353
    }
  ]
}
```

</details>

## Diode threshold

![dipole_characteristic / diode_threshold](diode_threshold.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "voltage_range": [
    -1,
    1.5
  ],
  "current_range": [
    -0.02,
    0.1
  ],
  "dipoles": [
    {
      "kind": "diode",
      "threshold": 0.6,
      "resistance": 5,
      "label": "\\text{diode}"
    },
    {
      "kind": "resistor",
      "resistance": 15,
      "label": "R"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "I(U)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "\\text{diode}",
      "kind": "diode"
    },
    {
      "dipole": "R",
      "kind": "resistor"
    }
  ]
}
```

</details>

## Lamp operating point french

![dipole_characteristic / lamp_operating_point_french](lamp_operating_point_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "dipoles": [
    {
      "kind": "generator",
      "emf": 6,
      "resistance": 5,
      "label": "\\text{pile}"
    },
    {
      "kind": "lamp",
      "points": [
        [
          0.5,
          0.12
        ],
        [
          1,
          0.2
        ],
        [
          2,
          0.32
        ],
        [
          3,
          0.41
        ],
        [
          4,
          0.48
        ],
        [
          5,
          0.54
        ],
        [
          6,
          0.59
        ]
      ],
      "label": "\\text{lampe}"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "I(U)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "\\text{pile}",
      "kind": "generator",
      "short_circuit_current_A": 1.2
    },
    {
      "dipole": "\\text{lampe}",
      "kind": "lamp",
      "resistances_ohm": [
        {
          "at_V": 0.5,
          "R": 4.167
        },
        {
          "at_V": 1.0,
          "R": 5.0
        },
        {
          "at_V": 2.0,
          "R": 6.25
        },
        {
          "at_V": 3.0,
          "R": 7.317
        },
        {
          "at_V": 4.0,
          "R": 8.333
        },
        {
          "at_V": 5.0,
          "R": 9.259
        },
        {
          "at_V": 6.0,
          "R": 10.17
        }
      ]
    }
  ],
  "operating_points": [
    {
      "generator": "\\text{pile}",
      "receiver": "\\text{lampe}",
      "voltage_V": 3.699,
      "current_A": 0.4603,
      "power_W": 1.702
    }
  ]
}
```

</details>

## Led with its resistor

![dipole_characteristic / led_with_its_resistor](led_with_its_resistor.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "voltage_range": [
    0,
    6
  ],
  "current_range": [
    0,
    0.05
  ],
  "series": "R + \\text{LED}",
  "dipoles": [
    {
      "kind": "generator",
      "emf": 5,
      "resistance": 5,
      "label": "G"
    },
    {
      "kind": "led",
      "threshold": 1.8,
      "resistance": 10,
      "label": "\\text{LED}"
    },
    {
      "kind": "resistor",
      "resistance": 100,
      "label": "R"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "I(U)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "G",
      "kind": "generator",
      "short_circuit_current_A": 1.0
    },
    {
      "dipole": "\\text{LED}",
      "kind": "led"
    },
    {
      "dipole": "R",
      "kind": "resistor"
    }
  ],
  "operating_points": [
    {
      "generator": "G",
      "receiver": "R + \\text{LED}",
      "voltage_V": 4.861,
      "current_A": 0.02783,
      "power_W": 0.1353
    }
  ]
}
```

</details>

## Measured generator fit

![dipole_characteristic / measured_generator_fit](measured_generator_fit.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "axes": "U(I)",
  "dipoles": [
    {
      "kind": "measured",
      "fit": true,
      "points": [
        [
          4.5,
          0
        ],
        [
          4.38,
          0.1
        ],
        [
          4.27,
          0.2
        ],
        [
          4.14,
          0.3
        ],
        [
          4.03,
          0.4
        ],
        [
          3.9,
          0.5
        ]
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "U(I)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "measured_1",
      "kind": "measured",
      "fit": "generator: U = E - r I",
      "emf_V": 4.502,
      "internal_resistance_ohm": 1.194,
      "R2": 0.9995
    }
  ]
}
```

</details>

## Motor and generator statement

![dipole_characteristic / motor_and_generator_statement](motor_and_generator_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": true,
  "dipoles": [
    {
      "kind": "generator",
      "emf": 12,
      "resistance": 2
    },
    {
      "kind": "receiver",
      "emf": 6,
      "resistance": 3,
      "label": "\\text{motor}"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "I(U)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "generator_1",
      "kind": "generator",
      "short_circuit_current_A": 6.0
    },
    {
      "dipole": "\\text{motor}",
      "kind": "receiver"
    }
  ],
  "operating_points": [
    {
      "generator": "generator_1",
      "receiver": "\\text{motor}",
      "voltage_V": 9.6,
      "current_A": 1.2,
      "power_W": 11.52
    }
  ]
}
```

</details>

## Resistor measured french

![dipole_characteristic / resistor_measured_french](resistor_measured_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "axes": "U(I)",
  "dipoles": [
    {
      "kind": "measured",
      "fit": true,
      "points": [
        [
          0,
          0
        ],
        [
          1.02,
          0.0045
        ],
        [
          2.05,
          0.0091
        ],
        [
          2.9,
          0.0133
        ],
        [
          4.1,
          0.0182
        ],
        [
          5.0,
          0.0225
        ]
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "U(I)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "measured_1",
      "kind": "measured",
      "fit": "U = E' + R I",
      "resistance_ohm": 222.4,
      "voltage_at_zero_current_V": 0.005534,
      "R2": 0.9996
    }
  ]
}
```

</details>

## Zener diode

![dipole_characteristic / zener_diode](zener_diode.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "voltage_range": [
    -7,
    2
  ],
  "current_range": [
    -0.05,
    0.05
  ],
  "dipoles": [
    {
      "kind": "zener",
      "threshold": 5.1,
      "resistance": 5,
      "label": "\\text{Zener}"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "I(U)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "\\text{Zener}",
      "kind": "zener"
    }
  ]
}
```

</details>
