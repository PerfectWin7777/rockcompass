# reaction_kinetics

Chemical kinetics: a concentration against time for orders 0, 1 and 2 or through measured points, half-lives, the rate from a tangent, other temperatures or concentrations, the straight line that tells the order, Arrhenius plots and the Maxwell-Boltzmann distribution of energies.

[All the tools](../README.md) · [Guide of `reaction_kinetics`](../../../src/rockcompass/tools/reaction_kinetics/guide.md)

[Arrhenius line](#arrhenius-line) · [Complete](#complete) · [Energy distribution](#energy-distribution) · [First order half lives](#first-order-half-lives) · [First order line french](#first-order-line-french) · [Hydrogen peroxide french](#hydrogen-peroxide-french) · [Iodine statement french](#iodine-statement-french) · [Reactant and product](#reactant-and-product) · [Three temperatures french](#three-temperatures-french) · [Which order](#which-order)

## Arrhenius line

![reaction_kinetics / arrhenius_line](arrhenius_line.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "arrhenius",
    "rate_unit": "s-1",
    "measurements": [
      [
        20,
        2e-05
      ],
      [
        30,
        7.3e-05
      ],
      [
        40,
        0.00027
      ],
      [
        50,
        0.00091
      ],
      [
        60,
        0.0029
      ]
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "slope_K": -12190.0,
  "intercept": 30.71,
  "R2": 0.99976,
  "activation_energy_kJ_per_mol": 101.3,
  "pre_exponential_factor": 21800000000000.0,
  "gas_constant_J_per_K_mol": 8.314
}
```

</details>

## Complete

![reaction_kinetics / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Hydrogen peroxide left in a solution",
  "scene": {
    "type": "progress",
    "species": "H2O2",
    "unit": "mmol/L",
    "time_unit": "min",
    "measurements": [
      [
        0,
        80
      ],
      [
        5,
        61
      ],
      [
        10,
        47
      ],
      [
        15,
        37
      ],
      [
        20,
        29
      ],
      [
        30,
        18
      ],
      [
        40,
        11.5
      ],
      [
        60,
        4.8
      ]
    ],
    "final": 0,
    "duration": 60,
    "tangents": [
      0,
      20
    ],
    "x_step": 10,
    "y_step": 20,
    "show": {
      "curve": true,
      "points": true,
      "half_life": true,
      "limit": false,
      "grid": true
    }
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "curve": {
      "color": "blue!70!black",
      "width": 1.8
    },
    "measurements": {
      "color": "black",
      "marker": "cross",
      "size": 1.2
    },
    "tangent_1": {
      "color": "red!80!black",
      "width": 0.9
    },
    "tangent_2": {
      "color": "teal",
      "width": 0.9
    },
    "half_life_guides": {
      "color": "orange!90!black",
      "line": "dashed"
    },
    "grid": {
      "color": "gray!30",
      "width": 0.3
    },
    "axis_names": {
      "size": 11
    },
    "tick_labels": {
      "size": 8
    },
    "text": {
      "size": 9,
      "font": "serif"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "half_reaction_time": 13.36,
  "time_unit": "min",
  "final_value": 0.0,
  "rates": [
    {
      "t": 0.0,
      "value": 80.0,
      "slope": -4.3,
      "rate": 4.3
    },
    {
      "t": 20.0,
      "value": 29.0,
      "slope": -1.331,
      "rate": 1.331
    }
  ]
}
```

</details>

## Energy distribution

![reaction_kinetics / energy_distribution](energy_distribution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "boltzmann",
    "temperatures": [
      25,
      325
    ],
    "activation_energy": 15,
    "catalysed_energy": 10
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "temperatures": [
    {
      "temperature_C": 25.0,
      "most_probable_energy_kJ_per_mol": 1.239,
      "mean_energy_kJ_per_mol": 3.718,
      "share_above_Ea": 0.00704,
      "share_above_catalysed_Ea": 0.0446
    },
    {
      "temperature_C": 325.0,
      "most_probable_energy_kJ_per_mol": 2.487,
      "mean_energy_kJ_per_mol": 7.46,
      "share_above_Ea": 0.11,
      "share_above_catalysed_Ea": 0.259
    }
  ],
  "gas_constant_J_per_K_mol": 8.314
}
```

</details>

## First order half lives

![reaction_kinetics / first_order_half_lives](first_order_half_lives.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "progress",
    "species": "N2O5",
    "order": 1,
    "rate_constant": 0.03,
    "initial": 0.02,
    "time_unit": "min",
    "show": {
      "half_lives": 3
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "order": 1,
  "rate_constant": 0.03,
  "half_life": 23.1,
  "time_unit": "min"
}
```

</details>

## First order line french

![reaction_kinetics / first_order_line_french](first_order_line_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "linear",
    "orders": [
      1
    ],
    "species": "H2O2",
    "time_unit": "min",
    "measurements": [
      [
        0,
        0.08
      ],
      [
        5,
        0.061
      ],
      [
        10,
        0.047
      ],
      [
        15,
        0.037
      ],
      [
        20,
        0.029
      ],
      [
        30,
        0.018
      ],
      [
        40,
        0.0115
      ]
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "fits": [
    {
      "order": 1,
      "slope": -0.04835,
      "intercept": -2.557,
      "R2": 0.9991,
      "rate_constant": 0.04835,
      "initial": 0.07754,
      "half_life": 14.34
    }
  ],
  "time_unit": "min"
}
```

</details>

## Hydrogen peroxide french

![reaction_kinetics / hydrogen_peroxide_french](hydrogen_peroxide_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "progress",
    "species": "H2O2",
    "unit": "mmol/L",
    "time_unit": "min",
    "measurements": [
      [
        0,
        80
      ],
      [
        5,
        61
      ],
      [
        10,
        47
      ],
      [
        15,
        37
      ],
      [
        20,
        29
      ],
      [
        30,
        18
      ],
      [
        40,
        11.5
      ],
      [
        60,
        4.8
      ]
    ],
    "final": 0,
    "tangents": [
      0,
      20
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "half_reaction_time": 13.36,
  "time_unit": "min",
  "final_value": 0.0,
  "rates": [
    {
      "t": 0.0,
      "value": 80.0,
      "slope": -4.3,
      "rate": 4.3
    },
    {
      "t": 20.0,
      "value": 29.0,
      "slope": -1.331,
      "rate": 1.331
    }
  ]
}
```

</details>

## Iodine statement french

![reaction_kinetics / iodine_statement_french](iodine_statement_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "statement": true,
  "scene": {
    "type": "progress",
    "symbol": "n(I_2)",
    "unit": "mmol",
    "time_unit": "min",
    "measurements": [
      [
        0,
        0
      ],
      [
        2,
        1.0
      ],
      [
        5,
        2.1
      ],
      [
        10,
        3.3
      ],
      [
        15,
        4.0
      ],
      [
        20,
        4.4
      ],
      [
        30,
        4.8
      ],
      [
        40,
        4.95
      ],
      [
        50,
        5.0
      ]
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "half_reaction_time": 6.426,
  "time_unit": "min",
  "final_value": 5.0,
  "note": "the last measurements do not change: their value is taken as the final one"
}
```

</details>

## Reactant and product

![reaction_kinetics / reactant_and_product](reactant_and_product.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "progress",
    "species": "A",
    "product": "B",
    "order": 1,
    "rate_constant": 0.1,
    "initial": 0.5,
    "show": {
      "half_life": false
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "order": 1,
  "rate_constant": 0.1,
  "half_life": 6.931,
  "time_unit": "s",
  "product_final_value": 0.5
}
```

</details>

## Three temperatures french

![reaction_kinetics / three_temperatures_french](three_temperatures_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "progress",
    "species": "S2O8^2-",
    "order": 1,
    "rate_constant": 0.004,
    "initial": 0.1,
    "temperature": 25,
    "activation_energy": 60,
    "others": [
      {
        "temperature": 35
      },
      {
        "temperature": 45
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "order": 1,
  "rate_constant": 0.004,
  "half_life": 173.3,
  "time_unit": "s",
  "others": [
    {
      "rate_constant": 0.008774,
      "initial": 0.1,
      "half_life": 79.0,
      "temperature_C": 35.0
    },
    {
      "rate_constant": 0.01832,
      "initial": 0.1,
      "half_life": 37.84,
      "temperature_C": 45.0
    }
  ]
}
```

</details>

## Which order

![reaction_kinetics / which_order](which_order.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "width": 17,
  "scene": {
    "type": "linear",
    "orders": [
      0,
      1,
      2
    ],
    "species": "NO2",
    "measurements": [
      [
        0,
        0.01
      ],
      [
        50,
        0.00787
      ],
      [
        100,
        0.00649
      ],
      [
        200,
        0.00481
      ],
      [
        300,
        0.0038
      ]
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "fits": [
    {
      "order": 0,
      "slope": -1.968e-05,
      "intercept": 0.009153,
      "R2": 0.9274,
      "rate_constant": 1.968e-05,
      "initial": 0.009153,
      "half_life": 232.5
    },
    {
      "order": 1,
      "slope": -0.003165,
      "intercept": -4.668,
      "R2": 0.98242,
      "rate_constant": 0.003165,
      "initial": 0.009392,
      "half_life": 219.0
    },
    {
      "order": 2,
      "slope": 0.5431,
      "intercept": 99.83,
      "R2": 0.99997,
      "rate_constant": 0.5431,
      "initial": 0.01002,
      "half_life": 183.8
    }
  ],
  "time_unit": "s",
  "order_that_fits_best": 2
}
```

</details>
