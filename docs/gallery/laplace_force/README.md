# laplace_force

The force of a magnetic field on a current: rod on horizontal or inclined rails, hanging and pivoted rods in equilibrium, Barlow's wheel, couple on a coil, moving coil meter, Cotton's balance, parallel conductors, with forces, angles and moments computed.

[All the tools](../README.md) · [Guide of `laplace_force`](../../../src/rockcompass/tools/laplace_force/guide.md)

[Barlow wheel](#barlow-wheel) · [Complete](#complete) · [Cotton balance](#cotton-balance) · [Cotton balance statement](#cotton-balance-statement) · [Couple on a coil](#couple-on-a-coil) · [Hanging rod](#hanging-rod) · [Inclined rails french](#inclined-rails-french) · [Moving coil meter](#moving-coil-meter) · [Parallel conductors](#parallel-conductors) · [Pivoted rod mercury](#pivoted-rod-mercury) · [Rod on rails](#rod-on-rails)

## Barlow wheel

![laplace_force / barlow_wheel](barlow_wheel.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "barlow_wheel",
    "current": 12,
    "field": 0.05,
    "radius": 10,
    "speed_rpm": 90
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "barlow_wheel",
  "force_direction": "left",
  "turns": "clockwise",
  "formulas": {
    "force": "F = I R B, at the middle of the radius",
    "moment": "M = I B R^2 / 2",
    "power": "P = M omega",
    "emf": "e = B omega R^2 / 2"
  },
  "force_N": 0.06,
  "moment_N_m": 0.003,
  "power_W": 0.02827,
  "back_emf_V": 0.002356
}
```

</details>

## Complete

![laplace_force / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "A rod pushed along two rails",
  "scene": {
    "type": "rails",
    "current": "5 A",
    "field": "0.2 T",
    "length": 20,
    "distance": 10,
    "length_unit": "cm",
    "mass": "20 g",
    "friction": "0.05 N",
    "direction": "out",
    "force_direction": "right",
    "orientation": "horizontal",
    "generator_side": "left",
    "rod_position": "middle"
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 13,
  "language": "en",
  "style": {
    "force": {
      "color": "blue",
      "width": 2,
      "length": 2,
      "head": 1.2,
      "position": "above"
    },
    "F": {
      "label": "F_L"
    },
    "friction": {
      "color": "brown",
      "length": 0.9
    },
    "current": {
      "color": "red!80!black"
    },
    "magnetic_field": {
      "color": "teal"
    },
    "field_symbols": {
      "show": true,
      "spacing": 0.85,
      "size": 1
    },
    "background": {
      "fill": "teal!6"
    },
    "rod": {
      "fill": "orange!45",
      "width": 0.8
    },
    "rails": {
      "color": "black",
      "width": 1.6
    },
    "generator": true,
    "final_position": {
      "color": "gray",
      "line": "dashed"
    },
    "dimensions": {
      "color": "gray!60!black",
      "write": "both"
    },
    "text": {
      "size": 9,
      "font": "serif"
    },
    "results": [
      "F",
      "a",
      "v"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rails",
  "force_direction": "right",
  "formulas": {
    "force": "F = I L B",
    "motion": "m a = F - f",
    "speed": "v = sqrt(2 a x)",
    "work": "W = F x"
  },
  "current_A": 5.0,
  "force_N": 0.2,
  "work_J": 0.02,
  "moves": true,
  "acceleration_m_per_s2": 7.5,
  "final_speed_m_per_s": 1.225,
  "time_s": 0.1633
}
```

</details>

## Cotton balance

![laplace_force / cotton_balance](cotton_balance.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "balance",
    "current": 10,
    "length": 2,
    "mass": 0.0016,
    "arm_field": 1,
    "arm_mass": 1
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "balance",
  "current_in_the_conductor": "right",
  "force_direction": "down",
  "formulas": {
    "equilibrium": "I L B d1 = m g d2"
  },
  "force_N": 0.01568,
  "weight_N": 0.01568,
  "in_equilibrium": true,
  "computed": {
    "field": 0.0784
  }
}
```

</details>

## Cotton balance statement

![laplace_force / cotton_balance_statement](cotton_balance_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": true,
  "scene": {
    "type": "balance",
    "current": 10,
    "length": 2,
    "mass": 0.0008,
    "arm_field": 1,
    "arm_mass": 1
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "balance",
  "current_in_the_conductor": "right",
  "force_direction": "down",
  "formulas": {
    "equilibrium": "I L B d1 = m g d2"
  },
  "force_N": 0.00784,
  "weight_N": 0.00784,
  "in_equilibrium": true,
  "computed": {
    "field": 0.0392
  }
}
```

</details>

## Couple on a coil

![laplace_force / couple_on_a_coil](couple_on_a_coil.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "coil",
    "turns": 50,
    "current": 0.4,
    "field": 0.3,
    "height": 6,
    "coil_width": 4,
    "angle": 55
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "coil",
  "turns": 50,
  "formulas": {
    "force": "F = N I a B on each side",
    "moment": "M = N I S B sin(theta)",
    "stable_equilibrium": "theta = 0: the flux through the coil is largest"
  },
  "area_m2": 0.0024,
  "force_N": 0.36,
  "moment_N_m": 0.0118,
  "magnetic_moment_A_m2": 0.048,
  "largest_moment_N_m": 0.0144,
  "flux_Wb": 0.02065
}
```

</details>

## Hanging rod

![laplace_force / hanging_rod](hanging_rod.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "hanging_rod",
    "current": 6,
    "field": 0.12,
    "length": 10,
    "mass": 0.012
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "hanging_rod",
  "leans_to": "right",
  "formulas": {
    "equilibrium": "P + T + F = 0",
    "angle": "tan(alpha) = I L B / (m g)"
  },
  "angle_deg": 31.48,
  "weight_N": 0.1176,
  "force_N": 0.072,
  "total_tension_N": 0.1379
}
```

</details>

## Inclined rails french

![laplace_force / inclined_rails_french](inclined_rails_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "inclined_rails",
    "field": 0.5,
    "length": 12,
    "mass": 0.015,
    "angle": 20
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "inclined_rails",
  "angle_deg": 20.0,
  "formulas": {
    "equilibrium": "P + R + F = 0",
    "force": "I L B = m g tan(alpha)"
  },
  "weight_N": 0.147,
  "force_N": 0.0535,
  "force_for_equilibrium_N": 0.0535,
  "reaction_N": 0.1564,
  "in_equilibrium": true,
  "computed": {
    "current": 0.8917
  }
}
```

</details>

## Moving coil meter

![laplace_force / moving_coil_meter](moving_coil_meter.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "coil",
    "radial_field": true,
    "turns": 100,
    "current": 0.002,
    "field": 0.2,
    "height": 3,
    "coil_width": 2,
    "torsion_constant": 4.8e-05
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "coil",
  "turns": 100,
  "formulas": {
    "force": "F = N I a B on each side",
    "moment": "M = N I S B, whatever the angle",
    "equilibrium": "N I S B = C alpha"
  },
  "area_m2": 0.0006,
  "force_N": 0.0012,
  "moment_N_m": 2.4e-05,
  "magnetic_moment_A_m2": 0.00012,
  "largest_moment_N_m": 2.4e-05,
  "deviation_deg": 28.65,
  "sensitivity_rad_per_A": 250.0
}
```

</details>

## Parallel conductors

![laplace_force / parallel_conductors](parallel_conductors.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "parallel_conductors",
    "current_1": 15,
    "current_2": 10,
    "distance": 5,
    "length": 50,
    "same_direction": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "parallel_conductors",
  "kind": "repulsion",
  "formulas": {
    "field": "B1 = mu0 I1 / (2 pi d)",
    "force": "F = mu0 I1 I2 L / (2 pi d)"
  },
  "field_of_1_on_2_T": 6e-05,
  "field_of_2_on_1_T": 4e-05,
  "force_N": 0.0003,
  "force_per_metre_N": 0.0006
}
```

</details>

## Pivoted rod mercury

![laplace_force / pivoted_rod_mercury](pivoted_rod_mercury.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "pivoted_rod",
    "length": 30,
    "band_top": 14,
    "band_height": 5,
    "current": 8,
    "field": 0.05,
    "mass": 0.01,
    "current_direction": "up"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "pivoted_rod",
  "leans_to": "right",
  "formulas": {
    "force": "F = I l B, l the part of the rod in the field",
    "moments": "F OM = m g (L/2) sin(alpha)"
  },
  "force_N": 0.02059,
  "weight_N": 0.098,
  "angle_deg": 13.77,
  "small_angle_estimate_deg": 12.97,
  "length_in_field": 5.148,
  "OM": 16.99
}
```

</details>

## Rod on rails

![laplace_force / rod_on_rails](rod_on_rails.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "rails",
    "current": 5,
    "field": 0.2,
    "length": 20,
    "mass": 0.02,
    "direction": "out",
    "current_direction": "up",
    "distance": 10,
    "friction": 0.05
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rails",
  "force_direction": "right",
  "formulas": {
    "force": "F = I L B",
    "motion": "m a = F - f",
    "speed": "v = sqrt(2 a x)",
    "work": "W = F x"
  },
  "current_A": 5.0,
  "force_N": 0.2,
  "work_J": 0.02,
  "moves": true,
  "acceleration_m_per_s2": 7.5,
  "final_speed_m_per_s": 1.225,
  "time_s": 0.1633
}
```

</details>
