# electric_field

Electric fields: field lines, equipotentials and Coulomb forces of point charges, the field at any point, a plane capacitor with a charged drop, a charged pendulum in equilibrium, a dipole and its couple.

[All the tools](../README.md) · [Guide of `electric_field`](../../../src/rockcompass/tools/electric_field/guide.md)

[Capacitor gap to find french](#capacitor-gap-to-find-french) · [Capacitor potentials](#capacitor-potentials) · [Charged pendulum](#charged-pendulum) · [Complete](#complete) · [Dipole couple](#dipole-couple) · [Dipole field](#dipole-field) · [Field at a point](#field-at-a-point) · [Millikan drop](#millikan-drop) · [Quadrupole](#quadrupole) · [Rod statement french](#rod-statement-french) · [Triangle statement](#triangle-statement) · [Two like charges](#two-like-charges)

## Capacitor gap to find french

![electric_field / capacitor_gap_to_find_french](capacitor_gap_to_find_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "capacitor",
    "U": "400 V",
    "E": "10 000 V/m",
    "plate_labels": [
      "A",
      "B"
    ],
    "show": {
      "circuit": true
    }
  },
  "statement": true,
  "unknown": [
    "d"
  ],
  "language": "fr"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "capacitor",
  "length_unit": "cm",
  "field_direction": "from the top plate to the other",
  "formulas": {
    "field": "E = U / d",
    "potential": "V = E x (from the negative plate)",
    "capacitance": "C = eps0 epsr S / d",
    "charge": "Q = C U",
    "energy": "W = C U^2 / 2"
  },
  "field_V_per_m": 10000.0,
  "computed_from_the_others": {
    "d": {
      "value": 4.0,
      "unit": "cm"
    }
  }
}
```

</details>

## Capacitor potentials

![electric_field / capacitor_potentials](capacitor_potentials.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "capacitor",
    "voltage": 400,
    "gap": 4,
    "area": 250,
    "points": [
      {
        "distance": 1,
        "label": "A",
        "along": 0.35
      },
      {
        "distance": 3,
        "label": "B",
        "along": 0.55
      }
    ],
    "show": {
      "equipotentials": true,
      "circuit": true
    }
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "capacitor",
  "length_unit": "cm",
  "field_direction": "from the top plate to the other",
  "formulas": {
    "field": "E = U / d",
    "potential": "V = E x (from the negative plate)",
    "capacitance": "C = eps0 epsr S / d",
    "charge": "Q = C U",
    "energy": "W = C U^2 / 2"
  },
  "field_V_per_m": 10000.0,
  "capacitance_F": 5.534e-12,
  "charge_C": 2.214e-09,
  "energy_J": 4.427e-07,
  "points": [
    {
      "name": "A",
      "potential_V": 100.0
    },
    {
      "name": "B",
      "potential_V": 300.0
    }
  ]
}
```

</details>

## Charged pendulum

![electric_field / charged_pendulum](charged_pendulum.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "pendulum",
    "charge": 2e-08,
    "mass": 0.001,
    "voltage": 30000,
    "gap": 10,
    "show": {
      "force_triangle": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "pendulum",
  "support": "thread",
  "charge_sign": "+",
  "leans_to": "right",
  "formulas": {
    "equilibrium": "P + T + F = 0",
    "angle": "tan(alpha) = |q| E / (m g)"
  },
  "charge_C": 2e-08,
  "mass_kg": 0.001,
  "field_V_per_m": 300000.0,
  "angle_deg": 31.48,
  "weight_N": 0.0098,
  "electric_force_N": 0.006,
  "tension_N": 0.01149,
  "computed": [
    "electric_field",
    "angle"
  ]
}
```

</details>

## Complete

![electric_field / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Field of a positive and a negative charge",
  "statement": false,
  "results": false,
  "width": 13,
  "digits": 3,
  "language": "en",
  "scene": {
    "type": "charges",
    "charges": [
      {
        "q": 2e-09,
        "at": [
          -3,
          0
        ]
      },
      {
        "q": -2e-09,
        "at": [
          3,
          0
        ]
      }
    ],
    "lines_per_charge": 12,
    "length_unit": "cm",
    "show": {
      "field_lines": true,
      "equipotentials": true,
      "potentials": true,
      "field_vectors": true,
      "contributions": true,
      "forces": false,
      "null_point": true,
      "values": true,
      "distances": false,
      "grid": false
    }
  },
  "style": {
    "field_lines": {
      "color": "orange!90!black",
      "width": 0.9,
      "count": 16
    },
    "equipotentials": {
      "color": "blue!60",
      "line": "dashed"
    },
    "potentials": {
      "size": 7,
      "color": "blue!80!black"
    },
    "positive": {
      "fill": "red!30"
    },
    "negative": {
      "fill": "blue!25"
    },
    "charges": {
      "size": 1.3
    },
    "q_1": {
      "label": "q_A"
    },
    "q_2": {
      "label": "q_B"
    },
    "frame": {
      "show": false
    },
    "title": {
      "size": 10
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "charges",
  "length_unit": "cm",
  "charges": [
    {
      "name": "q_1",
      "q_C": 2e-09,
      "at": [
        -3.0,
        0.0
      ]
    },
    {
      "name": "q_2",
      "q_C": -2e-09,
      "at": [
        3.0,
        0.0
      ]
    }
  ],
  "total_charge_C": 0.0,
  "formulas": {
    "field": "E = k |q| / r^2",
    "potential": "V = k q / r",
    "force": "F = k |q1 q2| / r^2",
    "k": "8.99e9 N m^2 / C^2"
  },
  "pairs": [
    {
      "between": [
        "q_1",
        "q_2"
      ],
      "distance": 6.0,
      "F_N": 9.986e-06,
      "potential_energy_J": -5.992e-07,
      "kind": "attraction"
    }
  ],
  "forces": [
    {
      "on": "q_1",
      "Fx_N": 9.986e-06,
      "Fy_N": 0.0,
      "F_N": 9.986e-06,
      "angle_deg": 0.0
    },
    {
      "on": "q_2",
      "Fx_N": -9.986e-06,
      "Fy_N": -0.0,
      "F_N": 9.986e-06,
      "angle_deg": -180.0
    }
  ]
}
```

</details>

## Dipole couple

![electric_field / dipole_couple](dipole_couple.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "dipole",
    "charge": 1.6e-19,
    "separation": 0.2,
    "length_unit": "nm",
    "electric_field": 1000000.0,
    "angle": 50
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "dipole",
  "angle_deg": 50.0,
  "turns": "clockwise",
  "equilibrium": {
    "stable": "p along E (0 degrees)",
    "unstable": "p opposite to E (180 degrees)"
  },
  "formulas": {
    "moment": "p = q d",
    "couple": "C = p E sin(theta)",
    "energy": "W = -p E cos(theta)"
  },
  "dipole_moment_C_m": 3.2e-29,
  "couple_N_m": 2.451e-23,
  "energy_J": -2.057e-23,
  "force_on_each_charge_N": 1.6e-13
}
```

</details>

## Dipole field

![electric_field / dipole_field](dipole_field.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Field of a positive and a negative charge",
  "scene": {
    "type": "charges",
    "charges": [
      {
        "q": 2e-09,
        "at": [
          -3,
          0
        ]
      },
      {
        "q": -2e-09,
        "at": [
          3,
          0
        ]
      }
    ],
    "show": {
      "equipotentials": true,
      "forces": false
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "charges",
  "length_unit": "cm",
  "charges": [
    {
      "name": "q_1",
      "q_C": 2e-09,
      "at": [
        -3.0,
        0.0
      ]
    },
    {
      "name": "q_2",
      "q_C": -2e-09,
      "at": [
        3.0,
        0.0
      ]
    }
  ],
  "total_charge_C": 0.0,
  "formulas": {
    "field": "E = k |q| / r^2",
    "potential": "V = k q / r",
    "force": "F = k |q1 q2| / r^2",
    "k": "8.99e9 N m^2 / C^2"
  },
  "pairs": [
    {
      "between": [
        "q_1",
        "q_2"
      ],
      "distance": 6.0,
      "F_N": 9.986e-06,
      "potential_energy_J": -5.992e-07,
      "kind": "attraction"
    }
  ],
  "forces": [
    {
      "on": "q_1",
      "Fx_N": 9.986e-06,
      "Fy_N": 0.0,
      "F_N": 9.986e-06,
      "angle_deg": 0.0
    },
    {
      "on": "q_2",
      "Fx_N": -9.986e-06,
      "Fy_N": -0.0,
      "F_N": 9.986e-06,
      "angle_deg": -180.0
    }
  ]
}
```

</details>

## Field at a point

![electric_field / field_at_a_point](field_at_a_point.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "charges",
    "charges": [
      {
        "q": 3e-09,
        "at": [
          0,
          0
        ],
        "label": "q_A"
      },
      {
        "q": -2e-09,
        "at": [
          6,
          0
        ],
        "label": "q_B"
      }
    ],
    "probes": [
      {
        "at": [
          2.5,
          3.5
        ],
        "label": "M"
      }
    ],
    "show": {
      "field_lines": false,
      "forces": false,
      "distances": true,
      "grid": true
    }
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "charges",
  "length_unit": "cm",
  "charges": [
    {
      "name": "q_A",
      "q_C": 3e-09,
      "at": [
        0.0,
        0.0
      ]
    },
    {
      "name": "q_B",
      "q_C": -2e-09,
      "at": [
        6.0,
        0.0
      ]
    }
  ],
  "total_charge_C": 1e-09,
  "formulas": {
    "field": "E = k |q| / r^2",
    "potential": "V = k q / r",
    "force": "F = k |q1 q2| / r^2",
    "k": "8.99e9 N m^2 / C^2"
  },
  "pairs": [
    {
      "between": [
        "q_A",
        "q_B"
      ],
      "distance": 6.0,
      "F_N": 1.498e-05,
      "potential_energy_J": -8.988e-07,
      "kind": "attraction"
    }
  ],
  "forces": [
    {
      "on": "q_A",
      "Fx_N": 1.498e-05,
      "Fy_N": 0.0,
      "F_N": 1.498e-05,
      "angle_deg": 0.0
    },
    {
      "on": "q_B",
      "Fx_N": -1.498e-05,
      "Fy_N": -0.0,
      "F_N": 1.498e-05,
      "angle_deg": -180.0
    }
  ],
  "probes": [
    {
      "name": "M",
      "at": [
        2.5,
        3.5
      ],
      "angle_deg": 26.03,
      "Ex_V_per_m": 13660.0,
      "Ey_V_per_m": 6672.0,
      "E_V_per_m": 15200.0,
      "V_volt": 263.7,
      "contributions": [
        {
          "from": "q_A",
          "E_V_per_m": 14570.0
        },
        {
          "from": "q_B",
          "E_V_per_m": 7337.0
        }
      ]
    }
  ],
  "field_is_zero_at": [
    [
      32.7,
      0.0
    ]
  ]
}
```

</details>

## Millikan drop

![electric_field / millikan_drop](millikan_drop.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "capacitor",
    "voltage": 612.5,
    "gap": 1.5,
    "body": {
      "q": -4.8e-19,
      "mass": 2e-15,
      "label": "q"
    }
  },
  "digits": 4
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "capacitor",
  "length_unit": "cm",
  "field_direction": "from the top plate to the other",
  "formulas": {
    "field": "E = U / d",
    "potential": "V = E x (from the negative plate)",
    "capacitance": "C = eps0 epsr S / d",
    "charge": "Q = C U",
    "energy": "W = C U^2 / 2"
  },
  "field_V_per_m": 40830.0,
  "electric_force_towards": "top",
  "electric_force_N": 1.96e-14,
  "weight_N": 1.96e-14,
  "net_force_up_N": 0.0,
  "in_equilibrium": true,
  "voltage_for_equilibrium_V": 612.5
}
```

</details>

## Quadrupole

![electric_field / quadrupole](quadrupole.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "qualitative": true,
  "scene": {
    "type": "charges",
    "lines_per_charge": 12,
    "charges": [
      {
        "q": 1,
        "at": [
          -2,
          -2
        ]
      },
      {
        "q": -1,
        "at": [
          2,
          -2
        ]
      },
      {
        "q": 1,
        "at": [
          2,
          2
        ]
      },
      {
        "q": -1,
        "at": [
          -2,
          2
        ]
      }
    ],
    "show": {
      "forces": false
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "charges",
  "length_unit": "cm",
  "charges": [
    {
      "name": "q_1",
      "q_C": 1.0,
      "at": [
        -2.0,
        -2.0
      ]
    },
    {
      "name": "q_2",
      "q_C": -1.0,
      "at": [
        2.0,
        -2.0
      ]
    },
    {
      "name": "q_3",
      "q_C": 1.0,
      "at": [
        2.0,
        2.0
      ]
    },
    {
      "name": "q_4",
      "q_C": -1.0,
      "at": [
        -2.0,
        2.0
      ]
    }
  ],
  "total_charge_C": 0.0,
  "formulas": {
    "field": "E = k |q| / r^2",
    "potential": "V = k q / r",
    "force": "F = k |q1 q2| / r^2",
    "k": "8.99e9 N m^2 / C^2"
  },
  "pairs": [
    {
      "between": [
        "q_1",
        "q_2"
      ],
      "kind": "attraction"
    },
    {
      "between": [
        "q_1",
        "q_3"
      ],
      "kind": "repulsion"
    },
    {
      "between": [
        "q_1",
        "q_4"
      ],
      "kind": "attraction"
    },
    {
      "between": [
        "q_2",
        "q_3"
      ],
      "kind": "attraction"
    },
    {
      "between": [
        "q_2",
        "q_4"
      ],
      "kind": "repulsion"
    },
    {
      "between": [
        "q_3",
        "q_4"
      ],
      "kind": "attraction"
    }
  ],
  "forces": [
    {
      "on": "q_1",
      "angle_deg": 45.0
    },
    {
      "on": "q_2",
      "angle_deg": 135.0
    },
    {
      "on": "q_3",
      "angle_deg": -135.0
    },
    {
      "on": "q_4",
      "angle_deg": -45.0
    }
  ],
  "field_is_zero_at": [
    [
      -8.864e-18,
      2.224e-17
    ]
  ]
}
```

</details>

## Rod statement french

![electric_field / rod_statement_french](rod_statement_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "statement": true,
  "scene": {
    "type": "pendulum",
    "support": "rod",
    "charge": -0.0002,
    "electric_field": 500,
    "field_direction": "left",
    "angle": 25,
    "g": 10
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "pendulum",
  "support": "rod",
  "charge_sign": "-",
  "leans_to": "right",
  "formulas": {
    "equilibrium": "moments about O: F L cos(a) = P (L/2) sin(a)",
    "angle": "tan(alpha) = 2 |q| E / (m g)"
  },
  "charge_C": -0.0002,
  "mass_kg": 0.04289,
  "field_V_per_m": 500.0,
  "angle_deg": 25.0,
  "weight_N": 0.4289,
  "electric_force_N": 0.1,
  "reaction_at_O_N": 0.4404,
  "computed": [
    "mass"
  ]
}
```

</details>

## Triangle statement

![electric_field / triangle_statement](triangle_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": true,
  "scene": {
    "type": "charges",
    "charges": [
      {
        "q": 1e-06,
        "at": [
          0,
          0
        ],
        "label": "q_A"
      },
      {
        "q": 1e-06,
        "at": [
          6,
          0
        ],
        "label": "q_B"
      },
      {
        "q": -2e-06,
        "at": [
          3,
          5.196
        ],
        "label": "q_C"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "charges",
  "length_unit": "cm",
  "charges": [
    {
      "name": "q_A",
      "q_C": 1e-06,
      "at": [
        0.0,
        0.0
      ]
    },
    {
      "name": "q_B",
      "q_C": 1e-06,
      "at": [
        6.0,
        0.0
      ]
    },
    {
      "name": "q_C",
      "q_C": -2e-06,
      "at": [
        3.0,
        5.196
      ]
    }
  ],
  "total_charge_C": 0.0,
  "formulas": {
    "field": "E = k |q| / r^2",
    "potential": "V = k q / r",
    "force": "F = k |q1 q2| / r^2",
    "k": "8.99e9 N m^2 / C^2"
  },
  "pairs": [
    {
      "between": [
        "q_A",
        "q_B"
      ],
      "distance": 6.0,
      "F_N": 2.497,
      "potential_energy_J": 0.1498,
      "kind": "repulsion"
    },
    {
      "between": [
        "q_A",
        "q_C"
      ],
      "distance": 6.0,
      "F_N": 4.993,
      "potential_energy_J": -0.2996,
      "kind": "attraction"
    },
    {
      "between": [
        "q_B",
        "q_C"
      ],
      "distance": 6.0,
      "F_N": 4.993,
      "potential_energy_J": -0.2996,
      "kind": "attraction"
    }
  ],
  "forces": [
    {
      "on": "q_A",
      "Fx_N": 0.0001648,
      "Fy_N": 4.324,
      "F_N": 4.324,
      "angle_deg": 90.0
    },
    {
      "on": "q_B",
      "Fx_N": -0.0001648,
      "Fy_N": 4.324,
      "F_N": 4.324,
      "angle_deg": 90.0
    },
    {
      "on": "q_C",
      "Fx_N": -0.0,
      "Fy_N": -8.649,
      "F_N": 8.649,
      "angle_deg": -90.0
    }
  ],
  "field_is_zero_at": [
    [
      3.0,
      -0.8305
    ]
  ]
}
```

</details>

## Two like charges

![electric_field / two_like_charges](two_like_charges.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "charges",
    "charges": [
      {
        "q": 4e-09,
        "at": [
          -3,
          0
        ],
        "label": "q_A"
      },
      {
        "q": 1e-09,
        "at": [
          3,
          0
        ],
        "label": "q_B"
      }
    ],
    "show": {
      "forces": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "charges",
  "length_unit": "cm",
  "charges": [
    {
      "name": "q_A",
      "q_C": 4e-09,
      "at": [
        -3.0,
        0.0
      ]
    },
    {
      "name": "q_B",
      "q_C": 1e-09,
      "at": [
        3.0,
        0.0
      ]
    }
  ],
  "total_charge_C": 5e-09,
  "formulas": {
    "field": "E = k |q| / r^2",
    "potential": "V = k q / r",
    "force": "F = k |q1 q2| / r^2",
    "k": "8.99e9 N m^2 / C^2"
  },
  "pairs": [
    {
      "between": [
        "q_A",
        "q_B"
      ],
      "distance": 6.0,
      "F_N": 9.986e-06,
      "potential_energy_J": 5.992e-07,
      "kind": "repulsion"
    }
  ],
  "forces": [
    {
      "on": "q_A",
      "Fx_N": -9.986e-06,
      "Fy_N": 0.0,
      "F_N": 9.986e-06,
      "angle_deg": 180.0
    },
    {
      "on": "q_B",
      "Fx_N": 9.986e-06,
      "Fy_N": 0.0,
      "F_N": 9.986e-06,
      "angle_deg": 0.0
    }
  ],
  "field_is_zero_at": [
    [
      1.0,
      0.0
    ]
  ]
}
```

</details>
