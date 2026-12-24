# induction

Electromagnetic induction: rod on rails, magnet and coil (Lenz's law), frame that crosses a field, alternator, coil in a changing field, self-induction, transformer, with fluxes, emfs, currents and forces computed and drawn against time.

[All the tools](../README.md) · [Guide of `induction`](../../../src/rockcompass/tools/induction/guide.md)

[Alternator](#alternator) · [Changing field](#changing-field) · [Complete](#complete) · [Lenz magnet away](#lenz-magnet-away) · [Lenz magnet towards](#lenz-magnet-towards) · [Limit speed french](#limit-speed-french) · [Loop statement french](#loop-statement-french) · [Loop through a field](#loop-through-a-field) · [Moving rod](#moving-rod) · [Self induction french](#self-induction-french) · [Transformer](#transformer) · [Triangular flux](#triangular-flux)

## Alternator

![induction / alternator](alternator.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "rotating_coil",
    "field": 0.2,
    "turns": 100,
    "area": 50,
    "speed_rpm": 3000,
    "resistance": 50
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rotating_coil",
  "formulas": {
    "flux": "Phi = N B S cos(omega t + phi0)",
    "emf": "e = N B S omega sin(omega t + phi0)",
    "peak": "Em = N B S omega",
    "rms": "E = Em / sqrt(2)"
  },
  "omega_rad_per_s": 314.2,
  "frequency_Hz": 50.0,
  "period_s": 0.02,
  "largest_flux_Wb": 0.1,
  "peak_emf_V": 31.42,
  "rms_emf_V": 22.21,
  "rms_current_A": 0.4443,
  "mean_power_W": 9.87
}
```

</details>

## Changing field

![induction / changing_field](changing_field.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "changing_field",
    "points": [
      [
        0,
        0
      ],
      [
        2,
        0.4
      ],
      [
        5,
        0.4
      ],
      [
        6,
        0
      ]
    ],
    "turns": 200,
    "area": 25,
    "resistance": 10
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "changing_field",
  "formulas": {
    "flux": "Phi = N B S cos(theta)",
    "emf": "e = -N S cos(theta) dB/dt"
  },
  "pieces": [
    {
      "from_s": 0.0,
      "to_s": 2.0,
      "emf_V": -0.1,
      "current_A": -0.01
    },
    {
      "from_s": 2.0,
      "to_s": 5.0,
      "emf_V": -0.0,
      "current_A": -0.0
    },
    {
      "from_s": 5.0,
      "to_s": 6.0,
      "emf_V": 0.2,
      "current_A": 0.02
    }
  ],
  "largest_flux_Wb": 0.2
}
```

</details>

## Complete

![induction / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": false,
  "results": true,
  "width": 13,
  "digits": 3,
  "language": "en",
  "scene": {
    "type": "moving_rod",
    "field": 0.5,
    "length": 20,
    "length_unit": "cm",
    "speed": 4,
    "resistance": 0.8,
    "direction": "in",
    "motion": "right",
    "open_circuit": false
  },
  "style": {
    "rod": {
      "fill": "orange!50",
      "width": 0.8
    },
    "rails": {
      "width": 1.6
    },
    "v": {
      "color": "green!50!black",
      "width": 2,
      "length": 1.8
    },
    "F_L": {
      "color": "blue",
      "width": 2,
      "label": "F"
    },
    "I": {
      "color": "red!80!black"
    },
    "field_symbols": {
      "color": "teal",
      "spacing": 1
    },
    "background": {
      "fill": "teal!5"
    },
    "resistor": {
      "fill": "yellow!40"
    },
    "results": [
      "e",
      "I",
      "F_L"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "moving_rod",
  "current_in_the_rod": "up",
  "loop_current": "counterclockwise",
  "force_direction": "left",
  "formulas": {
    "emf": "|e| = B L v",
    "current": "I = |e| / R",
    "force": "F = I L B = B^2 L^2 v / R",
    "power": "P = |e| I = F v"
  },
  "speed_m_per_s": 4.0,
  "emf_V": 0.4,
  "current_A": 0.5,
  "force_N": 0.05,
  "power_W": 0.2
}
```

</details>

## Lenz magnet away

![induction / lenz_magnet_away](lenz_magnet_away.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "magnet_coil",
    "pole": "N",
    "motion": "away",
    "turns": 500,
    "flux_change": 2e-05,
    "duration": 0.1,
    "resistance": 20
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnet_coil",
  "face_near_the_magnet": "S",
  "effect": "the coil attracts the magnet",
  "current_on_the_front_of_the_coil": "down",
  "formulas": {
    "emf": "e = -N dPhi/dt"
  },
  "mean_emf_V": 0.1,
  "mean_current_A": 0.005
}
```

</details>

## Lenz magnet towards

![induction / lenz_magnet_towards](lenz_magnet_towards.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "magnet_coil",
    "pole": "N",
    "motion": "towards"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnet_coil",
  "face_near_the_magnet": "N",
  "effect": "the coil repels the magnet",
  "current_on_the_front_of_the_coil": "up",
  "formulas": {
    "emf": "e = -N dPhi/dt"
  }
}
```

</details>

## Limit speed french

![induction / limit_speed_french](limit_speed_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "moving_rod",
    "field": 1,
    "length": 50,
    "pulling_force": 0.2,
    "mass": 0.05,
    "resistance": 2,
    "direction": "out"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "moving_rod",
  "current_in_the_rod": "down",
  "loop_current": "clockwise",
  "force_direction": "left",
  "formulas": {
    "emf": "|e| = B L v",
    "current": "I = |e| / R",
    "force": "F = I L B = B^2 L^2 v / R",
    "power": "P = |e| I = F v"
  },
  "speed_m_per_s": 1.6,
  "emf_V": 0.8,
  "current_A": 0.4,
  "force_N": 0.2,
  "power_W": 0.32,
  "time_constant_s": 0.4
}
```

</details>

## Loop statement french

![induction / loop_statement_french](loop_statement_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "statement": true,
  "scene": {
    "type": "moving_loop",
    "field": 0.4,
    "loop_width": 10,
    "loop_height": 10,
    "region": 30,
    "speed": 0.5,
    "direction": "out"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "moving_loop",
  "positive_way": "counterclockwise",
  "current_while_entering": "clockwise",
  "current_while_leaving": "counterclockwise",
  "formulas": {
    "flux": "Phi = N B b x",
    "emf": "|e| = N B b v",
    "force": "F = N I b B, against the motion"
  },
  "largest_flux_Wb": 0.004,
  "emf_V": 0.02,
  "times_s": {
    "fully_in": 0.2,
    "starts_to_leave": 0.6,
    "out": 0.8
  }
}
```

</details>

## Loop through a field

![induction / loop_through_a_field](loop_through_a_field.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "moving_loop",
    "field": 0.4,
    "loop_width": 4,
    "loop_height": 5,
    "region": 12,
    "speed": 0.2,
    "resistance": 0.05,
    "direction": "in"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "moving_loop",
  "positive_way": "counterclockwise",
  "current_while_entering": "counterclockwise",
  "current_while_leaving": "clockwise",
  "formulas": {
    "flux": "Phi = N B b x",
    "emf": "|e| = N B b v",
    "force": "F = N I b B, against the motion"
  },
  "largest_flux_Wb": 0.0008,
  "emf_V": 0.004,
  "times_s": {
    "fully_in": 0.2,
    "starts_to_leave": 0.6,
    "out": 0.8
  },
  "current_A": 0.08,
  "force_N": 0.0016,
  "energy_J": 0.000128
}
```

</details>

## Moving rod

![induction / moving_rod](moving_rod.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "moving_rod",
    "field": 0.5,
    "length": 20,
    "speed": 4,
    "resistance": 0.8,
    "direction": "in"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "moving_rod",
  "current_in_the_rod": "up",
  "loop_current": "counterclockwise",
  "force_direction": "left",
  "formulas": {
    "emf": "|e| = B L v",
    "current": "I = |e| / R",
    "force": "F = I L B = B^2 L^2 v / R",
    "power": "P = |e| I = F v"
  },
  "speed_m_per_s": 4.0,
  "emf_V": 0.4,
  "current_A": 0.5,
  "force_N": 0.05,
  "power_W": 0.2
}
```

</details>

## Self induction french

![induction / self_induction_french](self_induction_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "self_induction",
    "points": [
      [
        0,
        0
      ],
      [
        10,
        0.2
      ],
      [
        15,
        0.2
      ],
      [
        20,
        -0.2
      ],
      [
        30,
        0
      ]
    ],
    "inductance": 0.05,
    "resistance": 5,
    "quantity": "voltage"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "self_induction",
  "formulas": {
    "emf": "e = -L di/dt",
    "voltage": "u = r i + L di/dt",
    "energy": "E = L i^2 / 2"
  },
  "pieces": [
    {
      "from_s": 0.0,
      "to_s": 0.01,
      "emf_V": -1.0
    },
    {
      "from_s": 0.01,
      "to_s": 0.015,
      "emf_V": -0.0
    },
    {
      "from_s": 0.015,
      "to_s": 0.02,
      "emf_V": 4.0
    },
    {
      "from_s": 0.02,
      "to_s": 0.03,
      "emf_V": -1.0
    }
  ],
  "largest_energy_J": 0.001
}
```

</details>

## Transformer

![induction / transformer](transformer.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "transformer",
    "primary_turns": 1000,
    "secondary_turns": 50,
    "primary_voltage": 220,
    "load": 22,
    "efficiency": 0.95
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "transformer",
  "formulas": {
    "ratio": "m = N2 / N1 = U2 / U1",
    "ideal": "I1 / I2 = N2 / N1",
    "efficiency": "eta = P2 / P1"
  },
  "ratio": 0.05,
  "kind": "step-down",
  "N1": 1000,
  "N2": 50,
  "U1_V": 220.0,
  "U2_V": 11.0,
  "I1_A": 0.02632,
  "I2_A": 0.5,
  "P1_W": 5.789,
  "P2_W": 5.5
}
```

</details>

## Triangular flux

![induction / triangular_flux](triangular_flux.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "changing_field",
    "quantity": "flux",
    "turns": 200,
    "points": [
      [
        "0 s",
        "0 Wb"
      ],
      [
        "20 ms",
        "1 mWb"
      ],
      [
        "40 ms",
        0
      ]
    ]
  },
  "grid": true,
  "labels": {
    "e": "e(t)"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "changing_field",
  "formulas": {
    "flux": "Phi = N B S cos(theta)",
    "emf": "e = -N S cos(theta) dB/dt"
  },
  "pieces": [
    {
      "from_s": 0.0,
      "to_s": 0.02,
      "emf_V": -10.0
    },
    {
      "from_s": 0.02,
      "to_s": 0.04,
      "emf_V": 10.0
    }
  ],
  "largest_flux_Wb": 0.2
}
```

</details>
