# transient

Transient regimes: charge and discharge of a capacitor, current in a coil, free oscillations of an RLC circuit (damped, critical, aperiodic), with time constants, periods and energies computed and the curves of voltages and currents.

[All the tools](../README.md) · [Guide of `transient`](../../../src/rockcompass/tools/transient/guide.md)

[Complete](#complete) · [Lc energies french](#lc-energies-french) · [Rc capacitance to find](#rc-capacitance-to-find) · [Rc charge](#rc-charge) · [Rc discharge french](#rc-discharge-french) · [Rc square wave](#rc-square-wave) · [Rc statement](#rc-statement) · [Rc three resistances french](#rc-three-resistances-french) · [Rl current settles](#rl-current-settles) · [Rl on and off french](#rl-on-and-off-french) · [Rlc damped](#rlc-damped) · [Rlc three regimes](#rlc-three-regimes)

## Complete

![transient / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": false,
  "results": true,
  "width": 13,
  "digits": 3,
  "language": "en",
  "scene": {
    "type": "rc",
    "process": "charge",
    "emf": 12,
    "resistance": 10000,
    "capacitance": 0.0001,
    "curves": [
      "u_C",
      "i"
    ],
    "view": "both",
    "show": {
      "tangent": true,
      "marks": true,
      "circuit": true
    }
  },
  "style": {
    "curve_u_c": {
      "color": "blue!80!black",
      "width": 1.8
    },
    "curve_i": {
      "color": "red!80!black",
      "width": 1.8
    },
    "tangent": {
      "color": "orange!90!black",
      "line": "dashed"
    },
    "guides": {
      "color": "gray",
      "line": "dotted"
    },
    "tau": {
      "color": "black",
      "label_size": 12
    },
    "grid": true,
    "C": {
      "color": "blue!80!black"
    },
    "R": {
      "fill": "yellow!40"
    },
    "generator": {
      "color": "green!45!black"
    },
    "results": [
      "tau",
      "I_0"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rc",
  "process": "charge",
  "formulas": {
    "time_constant": "tau = R C",
    "charge": "u_C = E (1 - exp(-t/tau)), i = (E/R) exp(-t/tau)",
    "discharge": "u_C = E exp(-t/tau), i = -(E/R) exp(-t/tau)",
    "energy": "W = C E^2 / 2"
  },
  "time_constant_s": 1.0,
  "largest_current_A": 0.0012,
  "u_C_at_tau_V": 7.585,
  "charge_at_99_percent_after_s": 4.605,
  "largest_charge_C": 0.0012,
  "energy_stored_J": 0.0072,
  "half_life_s": 0.6931
}
```

</details>

## Lc energies french

![transient / lc_energies_french](lc_energies_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "rlc",
    "U0": 6,
    "L": 0.2,
    "C": 5e-06,
    "curves": [
      "u_C",
      "i",
      "energies"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rlc",
  "regime": "undamped oscillations",
  "formulas": {
    "period": "T0 = 2 pi sqrt(L C)",
    "critical_resistance": "Rc = 2 sqrt(L / C)",
    "equation": "L C u'' + R C u' + u = 0",
    "energy": "W = C u^2 / 2 + L i^2 / 2"
  },
  "natural_period_s": 0.006283,
  "natural_frequency_Hz": 159.2,
  "critical_resistance_ohm": 400.0,
  "initial_energy_J": 9e-05,
  "period_s": 0.006283,
  "largest_current_A": 0.03
}
```

</details>

## Rc capacitance to find

![transient / rc_capacitance_to_find](rc_capacitance_to_find.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "rc",
    "process": "discharge",
    "E": "10 V",
    "R": "20 kΩ",
    "C": "100 µF",
    "curves": [
      "u_C"
    ],
    "points": [
      [
        0,
        10
      ],
      [
        1,
        6.1
      ],
      [
        2,
        3.7
      ],
      [
        3,
        2.2
      ],
      [
        4,
        1.4
      ],
      [
        6,
        0.5
      ]
    ],
    "view": "graph",
    "show": {
      "tangent": false,
      "marks": false
    }
  },
  "grid": true,
  "unknown": [
    "C"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rc",
  "process": "discharge",
  "formulas": {
    "time_constant": "tau = R C",
    "charge": "u_C = E (1 - exp(-t/tau)), i = (E/R) exp(-t/tau)",
    "discharge": "u_C = E exp(-t/tau), i = -(E/R) exp(-t/tau)",
    "energy": "W = C E^2 / 2"
  },
  "time_constant_s": 2.0,
  "largest_current_A": 0.0005,
  "u_C_at_tau_V": 3.679,
  "charge_at_99_percent_after_s": 9.21,
  "largest_charge_C": 0.001,
  "energy_stored_J": 0.005,
  "half_life_s": 1.386
}
```

</details>

## Rc charge

![transient / rc_charge](rc_charge.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "rc",
    "E": 12,
    "R": 10000,
    "C": 0.0001
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rc",
  "process": "charge",
  "formulas": {
    "time_constant": "tau = R C",
    "charge": "u_C = E (1 - exp(-t/tau)), i = (E/R) exp(-t/tau)",
    "discharge": "u_C = E exp(-t/tau), i = -(E/R) exp(-t/tau)",
    "energy": "W = C E^2 / 2"
  },
  "time_constant_s": 1.0,
  "largest_current_A": 0.0012,
  "u_C_at_tau_V": 7.585,
  "charge_at_99_percent_after_s": 4.605,
  "largest_charge_C": 0.0012,
  "energy_stored_J": 0.0072,
  "half_life_s": 0.6931
}
```

</details>

## Rc discharge french

![transient / rc_discharge_french](rc_discharge_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "rc",
    "process": "discharge",
    "E": 6,
    "R": 2200,
    "tau": 0.0484,
    "curves": [
      "u_C"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rc",
  "process": "discharge",
  "formulas": {
    "time_constant": "tau = R C",
    "charge": "u_C = E (1 - exp(-t/tau)), i = (E/R) exp(-t/tau)",
    "discharge": "u_C = E exp(-t/tau), i = -(E/R) exp(-t/tau)",
    "energy": "W = C E^2 / 2"
  },
  "time_constant_s": 0.0484,
  "largest_current_A": 0.002727,
  "u_C_at_tau_V": 2.207,
  "charge_at_99_percent_after_s": 0.2229,
  "largest_charge_C": 0.000132,
  "energy_stored_J": 0.000396,
  "half_life_s": 0.03355,
  "computed": {
    "capacitance": 2.2e-05
  }
}
```

</details>

## Rc square wave

![transient / rc_square_wave](rc_square_wave.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "rc",
    "process": "charge_discharge",
    "E": 5,
    "R": 1000,
    "C": 1e-06,
    "curves": [
      "u_C",
      "i"
    ],
    "show": {
      "tangent": false
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rc",
  "process": "charge_discharge",
  "formulas": {
    "time_constant": "tau = R C",
    "charge": "u_C = E (1 - exp(-t/tau)), i = (E/R) exp(-t/tau)",
    "discharge": "u_C = E exp(-t/tau), i = -(E/R) exp(-t/tau)",
    "energy": "W = C E^2 / 2"
  },
  "time_constant_s": 0.001,
  "largest_current_A": 0.005,
  "u_C_at_tau_V": 3.161,
  "charge_at_99_percent_after_s": 0.004605,
  "largest_charge_C": 5e-06,
  "energy_stored_J": 1.25e-05,
  "half_life_s": 0.0006931
}
```

</details>

## Rc statement

![transient / rc_statement](rc_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": true,
  "scene": {
    "type": "rc",
    "E": 9,
    "R": 4700,
    "C": 2.2e-05,
    "curves": [
      "u_C",
      "i"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rc",
  "process": "charge",
  "formulas": {
    "time_constant": "tau = R C",
    "charge": "u_C = E (1 - exp(-t/tau)), i = (E/R) exp(-t/tau)",
    "discharge": "u_C = E exp(-t/tau), i = -(E/R) exp(-t/tau)",
    "energy": "W = C E^2 / 2"
  },
  "time_constant_s": 0.1034,
  "largest_current_A": 0.001915,
  "u_C_at_tau_V": 5.689,
  "charge_at_99_percent_after_s": 0.4762,
  "largest_charge_C": 0.000198,
  "energy_stored_J": 0.000891,
  "half_life_s": 0.07167
}
```

</details>

## Rc three resistances french

![transient / rc_three_resistances_french](rc_three_resistances_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "rc",
    "E": "6 V",
    "R": "1 kΩ",
    "other_resistances": [
      "2 kΩ",
      "5 kΩ"
    ],
    "C": "1 µF",
    "curves": [
      "u_C"
    ]
  },
  "grid": true,
  "language": "fr"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rc",
  "process": "charge",
  "formulas": {
    "time_constant": "tau = R C",
    "charge": "u_C = E (1 - exp(-t/tau)), i = (E/R) exp(-t/tau)",
    "discharge": "u_C = E exp(-t/tau), i = -(E/R) exp(-t/tau)",
    "energy": "W = C E^2 / 2"
  },
  "time_constant_s": 0.001,
  "largest_current_A": 0.006,
  "u_C_at_tau_V": 3.793,
  "charge_at_99_percent_after_s": 0.004605,
  "largest_charge_C": 6e-06,
  "energy_stored_J": 1.8e-05,
  "half_life_s": 0.0006931,
  "other_resistances": [
    {
      "resistance_ohm": 2000.0,
      "time_constant_s": 0.002
    },
    {
      "resistance_ohm": 5000.0,
      "time_constant_s": 0.005
    }
  ]
}
```

</details>

## Rl current settles

![transient / rl_current_settles](rl_current_settles.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "rl",
    "E": 6,
    "R": 50,
    "r": 10,
    "L": 0.3
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rl",
  "process": "on",
  "formulas": {
    "time_constant": "tau = L / (R + r)",
    "on": "i = (E/(R + r)) (1 - exp(-t/tau))",
    "off": "i = (E/(R + r)) exp(-t/tau)",
    "energy": "W = L I^2 / 2"
  },
  "time_constant_s": 0.005,
  "steady_current_A": 0.1,
  "current_at_tau_A": 0.06321,
  "energy_stored_J": 0.0015,
  "settled_99_percent_after_s": 0.02303,
  "steady_voltage_of_the_coil_V": 1.0
}
```

</details>

## Rl on and off french

![transient / rl_on_and_off_french](rl_on_and_off_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "type": "rl",
  "process": "on_off",
  "emf": 12,
  "resistance": 100,
  "inductance": 0.5,
  "curves": [
    "i"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rl",
  "process": "on_off",
  "formulas": {
    "time_constant": "tau = L / (R + r)",
    "on": "i = (E/(R + r)) (1 - exp(-t/tau))",
    "off": "i = (E/(R + r)) exp(-t/tau)",
    "energy": "W = L I^2 / 2"
  },
  "time_constant_s": 0.005,
  "steady_current_A": 0.12,
  "current_at_tau_A": 0.07585,
  "energy_stored_J": 0.0036,
  "settled_99_percent_after_s": 0.02303
}
```

</details>

## Rlc damped

![transient / rlc_damped](rlc_damped.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "rlc",
    "U0": 10,
    "R": 40,
    "L": 0.1,
    "C": 1e-06
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rlc",
  "regime": "damped oscillations",
  "formulas": {
    "period": "T0 = 2 pi sqrt(L C)",
    "critical_resistance": "Rc = 2 sqrt(L / C)",
    "equation": "L C u'' + R C u' + u = 0",
    "energy": "W = C u^2 / 2 + L i^2 / 2"
  },
  "natural_period_s": 0.001987,
  "natural_frequency_Hz": 503.3,
  "critical_resistance_ohm": 632.5,
  "initial_energy_J": 5e-05,
  "pseudo_period_s": 0.001991,
  "logarithmic_decrement": 0.3982,
  "maxima_V": [
    6.715,
    4.51,
    3.028
  ],
  "largest_current_A": 0.02874
}
```

</details>

## Rlc three regimes

![transient / rlc_three_regimes](rlc_three_regimes.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "rlc",
    "U0": 10,
    "R": 80,
    "L": 0.1,
    "C": 1e-06,
    "other_resistances": [
      632.46,
      2000
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rlc",
  "regime": "damped oscillations",
  "formulas": {
    "period": "T0 = 2 pi sqrt(L C)",
    "critical_resistance": "Rc = 2 sqrt(L / C)",
    "equation": "L C u'' + R C u' + u = 0",
    "energy": "W = C u^2 / 2 + L i^2 / 2"
  },
  "natural_period_s": 0.001987,
  "natural_frequency_Hz": 503.3,
  "critical_resistance_ohm": 632.5,
  "initial_energy_J": 5e-05,
  "pseudo_period_s": 0.002003,
  "logarithmic_decrement": 0.8012,
  "maxima_V": [
    4.488,
    2.014,
    0.9039
  ],
  "largest_current_A": 0.0263,
  "other_resistances": [
    {
      "resistance_ohm": 632.46,
      "regime": "critical"
    },
    {
      "resistance_ohm": 2000.0,
      "regime": "aperiodic"
    }
  ]
}
```

</details>
