# mechanics

Mechanics diagrams: inclines, blocks, pulleys and ropes, springs, beams and supports, forces, projectiles and orbits, with components, resultants and support reactions computed.

[All the tools](../README.md) · [Guide of `mechanics`](../../../src/rockcompass/tools/mechanics/guide.md)

[Atwood machine](#atwood-machine) · [Cantilever](#cantilever) · [Complete](#complete) · [Floating block](#floating-block) · [Free body incline](#free-body-incline) · [Incline pulley](#incline-pulley) · [Pendulum](#pendulum) · [Projectile](#projectile) · [Satellite](#satellite) · [Simply supported beam](#simply-supported-beam) · [Spring oscillator](#spring-oscillator)

## Atwood machine

![mechanics / atwood_machine](atwood_machine.png)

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

## Cantilever

![mechanics / cantilever](cantilever.png)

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

## Complete

![mechanics / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 1,
    "g": 9.81,
    "force_unit": "N",
    "length_unit": "m",
    "decimals": 2
  },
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
  ],
  "style": {
    "P": {
      "color": "blue!80!black",
      "width": 2,
      "label": "\\vec{W}"
    },
    "R_n": {
      "color": "green!50!black",
      "width": 2,
      "position": "left"
    },
    "P_x": {
      "position": "above left"
    },
    "P_y": {
      "position": "left"
    },
    "f": {
      "color": "red!80!black",
      "width": 2,
      "position": "below right"
    },
    "components": {
      "color": "blue!50",
      "line": "dashed"
    },
    "construction_lines": {
      "line": "dotted"
    },
    "plane": {
      "fill": "brown!15"
    },
    "S": {
      "fill": "orange!30",
      "label": false
    },
    "axes": {
      "color": "gray"
    },
    "G": {
      "position": "left"
    },
    "alpha": {
      "label_size": 12
    }
  }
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

## Floating block

![mechanics / floating_block](floating_block.png)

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

## Free body incline

![mechanics / free_body_incline](free_body_incline.png)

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

## Incline pulley

![mechanics / incline_pulley](incline_pulley.png)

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

## Pendulum

![mechanics / pendulum](pendulum.png)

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

## Projectile

![mechanics / projectile](projectile.png)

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

## Satellite

![mechanics / satellite](satellite.png)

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

## Simply supported beam

![mechanics / simply_supported_beam](simply_supported_beam.png)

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

## Spring oscillator

![mechanics / spring_oscillator](spring_oscillator.png)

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
