# magnetic_field

Magnetic fields: field lines of straight wires, loops, solenoids, Helmholtz coils, bar and horseshoe magnets, the field at any point, the curve along an axis, compass needles and the Earth's field.

[All the tools](../README.md) · [Guide of `magnetic_field`](../../../src/rockcompass/tools/magnetic_field/guide.md)

[Bar magnet needles](#bar-magnet-needles) · [Compass in a solenoid](#compass-in-a-solenoid) · [Complete](#complete) · [Current loop](#current-loop) · [Helmholtz coils](#helmholtz-coils) · [Horseshoe magnet](#horseshoe-magnet) · [Opposite wires field](#opposite-wires-field) · [Parallel wires same current](#parallel-wires-same-current) · [Solenoid](#solenoid) · [Solenoid statement](#solenoid-statement) · [Straight wire](#straight-wire) · [Two magnets repel](#two-magnets-repel)

## Bar magnet needles

![magnetic_field / bar_magnet_needles](bar_magnet_needles.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "magnets",
    "magnets": [
      {}
    ],
    "needles": [
      [
        0,
        2.1
      ],
      [
        3.6,
        0
      ],
      [
        2.9,
        1.7
      ],
      [
        -2.9,
        -1.7
      ]
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnets",
  "rule": "outside a magnet the field lines go from the north pole to the south pole; a needle points along the field",
  "model": "poles as spread magnetic charges: the shape of the lines, not a measured field",
  "needles": [
    {
      "at": [
        0.0,
        2.1
      ],
      "angle_deg": -180.0
    },
    {
      "at": [
        3.6,
        0.0
      ],
      "angle_deg": 3.44e-17
    },
    {
      "at": [
        2.9,
        1.7
      ],
      "angle_deg": 60.12
    },
    {
      "at": [
        -2.9,
        -1.7
      ],
      "angle_deg": 60.12
    }
  ]
}
```

</details>

## Compass in a solenoid

![magnetic_field / compass_in_a_solenoid](compass_in_a_solenoid.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "compass",
    "turns": 100,
    "current": 0.05,
    "length": 40,
    "earth_field": 2e-05
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "compass",
  "turns_towards": "east",
  "formulas": {
    "deviation": "tan(theta) = B / B_H",
    "total": "B_t = sqrt(B^2 + B_H^2)"
  },
  "coil_field_T": 1.571e-05,
  "coil_field_from": "B = mu0 N I / L (long solenoid)",
  "earth_field_T": 2e-05,
  "deviation_deg": 38.15,
  "total_field_T": 2.543e-05
}
```

</details>

## Complete

![magnetic_field / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": false,
  "results": true,
  "width": 13,
  "digits": 3,
  "language": "en",
  "scene": {
    "type": "wires",
    "wires": [
      {
        "at": [
          -2,
          0
        ],
        "current": 5,
        "direction": "out"
      },
      {
        "at": [
          2,
          0
        ],
        "current": 5
      }
    ],
    "lines": 6,
    "length_unit": "cm",
    "show": {
      "field_lines": true,
      "contributions": true,
      "forces": true,
      "currents": true
    }
  },
  "style": {
    "field_lines": {
      "color": "teal",
      "width": 0.9
    },
    "wires": {
      "fill": "orange!40",
      "size": 1.3
    },
    "F_1": {
      "color": "blue",
      "width": 2
    },
    "F_2": {
      "color": "blue",
      "width": 2
    },
    "wire_names": {
      "color": "red!80!black"
    },
    "I_2": {
      "label": "I'"
    },
    "frame": {
      "color": "gray!50",
      "line": "dashed"
    },
    "results": {
      "color": "blue"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "wires",
  "length_unit": "cm",
  "wires": [
    {
      "name": "I_1",
      "current_A": 5.0,
      "direction": "out",
      "field_turns": "counterclockwise"
    },
    {
      "name": "I_2",
      "current_A": 5.0,
      "direction": "out",
      "field_turns": "counterclockwise"
    }
  ],
  "formulas": {
    "field": "B = mu0 I / (2 pi r)",
    "force_per_metre": "F/L = mu0 I1 I2 / (2 pi d)"
  },
  "forces": [
    {
      "between": [
        "I_1",
        "I_2"
      ],
      "kind": "attraction",
      "force_per_metre_N": 0.000125
    }
  ]
}
```

</details>

## Current loop

![magnetic_field / current_loop](current_loop.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "coils",
    "radius": 5,
    "current": 3,
    "lines": 6
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "coils",
  "length_unit": "cm",
  "coils": [
    {
      "kind": "loop",
      "north_face": "right",
      "B_centre_T": 3.77e-05
    }
  ],
  "formulas": {
    "loop": "B = mu0 N I / (2 R) at the centre",
    "solenoid": "B = mu0 n I, n = N / L, inside a long solenoid",
    "short_solenoid": "B = mu0 N I / sqrt(L^2 + 4 R^2) at the centre",
    "right_hand": "the field leaves by the north face"
  },
  "B_written": {
    "value_T": 3.77e-05,
    "formula": "loop"
  }
}
```

</details>

## Helmholtz coils

![magnetic_field / helmholtz_coils](helmholtz_coils.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Helmholtz coils",
  "scene": {
    "type": "coils",
    "coils": [
      {
        "radius": 6.5,
        "turns": 130,
        "current": 1,
        "position": -3.25
      },
      {
        "radius": 6.5,
        "turns": 130,
        "current": 1,
        "position": 3.25
      }
    ],
    "lines": 6,
    "show": {
      "graph": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "coils",
  "length_unit": "cm",
  "coils": [
    {
      "kind": "flat coil",
      "north_face": "right",
      "B_centre_T": 0.001257
    },
    {
      "kind": "flat coil",
      "north_face": "right",
      "B_centre_T": 0.001257
    }
  ],
  "formulas": {
    "loop": "B = mu0 N I / (2 R) at the centre",
    "solenoid": "B = mu0 n I, n = N / L, inside a long solenoid",
    "short_solenoid": "B = mu0 N I / sqrt(L^2 + 4 R^2) at the centre",
    "right_hand": "the field leaves by the north face"
  },
  "B_in_the_middle_T": 0.001798
}
```

</details>

## Horseshoe magnet

![magnetic_field / horseshoe_magnet](horseshoe_magnet.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "magnets",
    "magnets": [
      {
        "kind": "horseshoe"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnets",
  "rule": "outside a magnet the field lines go from the north pole to the south pole; a needle points along the field",
  "model": "poles as spread magnetic charges: the shape of the lines, not a measured field"
}
```

</details>

## Opposite wires field

![magnetic_field / opposite_wires_field](opposite_wires_field.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "wires",
    "wires": [
      {
        "at": [
          -3,
          0
        ],
        "current": 20
      },
      {
        "at": [
          3,
          0
        ],
        "current": 20,
        "direction": "in"
      }
    ],
    "points": [
      {
        "at": [
          0,
          3
        ],
        "label": "M"
      }
    ],
    "show": {
      "field_lines": false
    }
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "wires",
  "length_unit": "cm",
  "wires": [
    {
      "name": "I_1",
      "current_A": 20.0,
      "direction": "out",
      "field_turns": "counterclockwise"
    },
    {
      "name": "I_2",
      "current_A": 20.0,
      "direction": "in",
      "field_turns": "clockwise"
    }
  ],
  "formulas": {
    "field": "B = mu0 I / (2 pi r)",
    "force_per_metre": "F/L = mu0 I1 I2 / (2 pi d)"
  },
  "points": [
    {
      "name": "M",
      "at": [
        0.0,
        3.0
      ],
      "angle_deg": 90.0,
      "Bx_T": 0.0,
      "By_T": 0.0001333,
      "B_T": 0.0001333,
      "contributions": [
        {
          "from": "I_1",
          "B_T": 9.428e-05
        },
        {
          "from": "I_2",
          "B_T": 9.428e-05
        }
      ]
    }
  ],
  "forces": [
    {
      "between": [
        "I_1",
        "I_2"
      ],
      "kind": "repulsion",
      "force_per_metre_N": 0.001333
    }
  ]
}
```

</details>

## Parallel wires same current

![magnetic_field / parallel_wires_same_current](parallel_wires_same_current.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "wires",
    "wires": [
      {
        "at": [
          -2,
          0
        ],
        "current": 5
      },
      {
        "at": [
          2,
          0
        ],
        "current": 5
      }
    ],
    "show": {
      "forces": true
    }
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "wires",
  "length_unit": "cm",
  "wires": [
    {
      "name": "I_1",
      "current_A": 5.0,
      "direction": "out",
      "field_turns": "counterclockwise"
    },
    {
      "name": "I_2",
      "current_A": 5.0,
      "direction": "out",
      "field_turns": "counterclockwise"
    }
  ],
  "formulas": {
    "field": "B = mu0 I / (2 pi r)",
    "force_per_metre": "F/L = mu0 I1 I2 / (2 pi d)"
  },
  "forces": [
    {
      "between": [
        "I_1",
        "I_2"
      ],
      "kind": "attraction",
      "force_per_metre_N": 0.000125
    }
  ]
}
```

</details>

## Solenoid

![magnetic_field / solenoid](solenoid.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "coils",
    "radius": 2.5,
    "length": 20,
    "turns": 400,
    "current": 2
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "coils",
  "length_unit": "cm",
  "coils": [
    {
      "kind": "solenoid",
      "north_face": "right",
      "length_to_diameter": 4.0,
      "B_centre_T": 0.004876,
      "turns_per_metre": 2000.0,
      "B_long_solenoid_T": 0.005027,
      "self_inductance_H": 0.001974
    }
  ],
  "formulas": {
    "loop": "B = mu0 N I / (2 R) at the centre",
    "solenoid": "B = mu0 n I, n = N / L, inside a long solenoid",
    "short_solenoid": "B = mu0 N I / sqrt(L^2 + 4 R^2) at the centre",
    "right_hand": "the field leaves by the north face"
  },
  "B_written": {
    "value_T": 0.004876,
    "formula": "short_solenoid"
  }
}
```

</details>

## Solenoid statement

![magnetic_field / solenoid_statement](solenoid_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": true,
  "scene": {
    "type": "coils",
    "radius": 3,
    "length": 25,
    "turns": 500,
    "current": 1.5,
    "top_current": "in"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "coils",
  "length_unit": "cm",
  "coils": [
    {
      "kind": "solenoid",
      "north_face": "left",
      "length_to_diameter": 4.167,
      "B_centre_T": 0.003666,
      "turns_per_metre": 2000.0,
      "B_long_solenoid_T": 0.00377,
      "self_inductance_H": 0.003553
    }
  ],
  "formulas": {
    "loop": "B = mu0 N I / (2 R) at the centre",
    "solenoid": "B = mu0 n I, n = N / L, inside a long solenoid",
    "short_solenoid": "B = mu0 N I / sqrt(L^2 + 4 R^2) at the centre",
    "right_hand": "the field leaves by the north face"
  },
  "B_written": {
    "value_T": 0.003666,
    "formula": "short_solenoid"
  }
}
```

</details>

## Straight wire

![magnetic_field / straight_wire](straight_wire.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "wires",
    "wires": [
      {
        "current": 10
      }
    ],
    "points": [
      {
        "at": [
          1.6,
          1.2
        ],
        "label": "M"
      }
    ],
    "x_range": [
      -3,
      3
    ],
    "y_range": [
      -2.4,
      2.4
    ]
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "wires",
  "length_unit": "cm",
  "wires": [
    {
      "name": "I",
      "current_A": 10.0,
      "direction": "out",
      "field_turns": "counterclockwise"
    }
  ],
  "formulas": {
    "field": "B = mu0 I / (2 pi r)",
    "force_per_metre": "F/L = mu0 I1 I2 / (2 pi d)"
  },
  "points": [
    {
      "name": "M",
      "at": [
        1.6,
        1.2
      ],
      "angle_deg": 126.9,
      "Bx_T": -6e-05,
      "By_T": 8e-05,
      "B_T": 0.0001,
      "contributions": [
        {
          "from": "I",
          "B_T": 0.0001
        }
      ]
    }
  ]
}
```

</details>

## Two magnets repel

![magnetic_field / two_magnets_repel](two_magnets_repel.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "magnets",
    "magnets": [
      {
        "at": [
          -3.2,
          0
        ],
        "length": 3.6
      },
      {
        "at": [
          3.2,
          0
        ],
        "length": 3.6,
        "angle": 180
      }
    ],
    "lines": 12
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnets",
  "rule": "outside a magnet the field lines go from the north pole to the south pole; a needle points along the field",
  "model": "poles as spread magnetic charges: the shape of the lines, not a measured field",
  "interaction": "repulsion"
}
```

</details>
