# ac_circuit

The sinusoidal regime: Fresnel's phasors of RLC circuits, voltage and current against time, resonance and bandwidth, triangle of powers and power factor correction, balanced three-phase systems, with impedances, phases, currents and powers computed.

[All the tools](../README.md) · [Guide of `ac_circuit`](../../../src/rockcompass/tools/ac_circuit/guide.md)

[Complete](#complete) · [Impedance triangle french](#impedance-triangle-french) · [Instantaneous power](#instantaneous-power) · [Parallel rlc phasors](#parallel-rlc-phasors) · [Phase shift signals](#phase-shift-signals) · [Power factor correction](#power-factor-correction) · [Resonance curve](#resonance-curve) · [Resonance two resistances](#resonance-two-resistances) · [Series rlc phasors](#series-rlc-phasors) · [Three phase star](#three-phase-star) · [Workshop powers french](#workshop-powers-french)

## Complete

![ac_circuit / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": false,
  "results": true,
  "width": 13,
  "digits": 3,
  "language": "en",
  "scene": {
    "resistance": 60,
    "inductance": 0.4,
    "coil_resistance": 0,
    "capacitance": 4e-05,
    "voltage": 120,
    "type": "phasors",
    "frequency": 50,
    "association": "series",
    "scale": "voltages"
  },
  "style": {
    "U_R": {
      "color": "orange!85!black",
      "width": 2
    },
    "U_L": {
      "color": "blue",
      "width": 2
    },
    "U_C": {
      "color": "green!50!black",
      "width": 2
    },
    "U": {
      "color": "red!80!black",
      "width": 2.4,
      "head": 1.2
    },
    "I": {
      "color": "gray",
      "length": 3
    },
    "varphi": {
      "fill": "yellow!40",
      "label_size": 12
    },
    "reference_axis": {
      "line": "dashed"
    },
    "results": [
      "Z",
      "varphi",
      "I"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "phasors",
  "association": "series",
  "formulas": {
    "impedance": "Z = sqrt((R + r)^2 + (L w - 1/(C w))^2)",
    "phase": "tan(phi) = (L w - 1/(C w)) / (R + r)"
  },
  "omega_rad_per_s": 314.2,
  "impedance_ohm": 75.66,
  "current_A": 1.586,
  "voltage_V": 120.0,
  "phase_of_voltage_over_current_deg": 37.53,
  "character": "inductive, i lags behind u",
  "power_factor": 0.7931,
  "active_power_W": 150.9,
  "reactive_power_var": 115.9,
  "apparent_power_VA": 190.3,
  "inductive_reactance_ohm": 125.7,
  "capacitive_reactance_ohm": 79.58,
  "resonance_frequency_Hz": 39.79,
  "vectors": [
    {
      "name": "U_R",
      "value": 95.17,
      "unit": "V",
      "angle_deg": 0.0
    },
    {
      "name": "U_L",
      "value": 199.3,
      "unit": "V",
      "angle_deg": 90.0
    },
    {
      "name": "U_C",
      "value": 126.2,
      "unit": "V",
      "angle_deg": -90.0
    }
  ]
}
```

</details>

## Impedance triangle french

![ac_circuit / impedance_triangle_french](impedance_triangle_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "phasors",
    "scale": "impedances",
    "R": 40,
    "L": 0.2,
    "r": 12,
    "U": 24,
    "f": 50
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "phasors",
  "association": "series",
  "formulas": {
    "impedance": "Z = sqrt((R + r)^2 + (L w - 1/(C w))^2)",
    "phase": "tan(phi) = (L w - 1/(C w)) / (R + r)"
  },
  "omega_rad_per_s": 314.2,
  "impedance_ohm": 81.56,
  "current_A": 0.2943,
  "voltage_V": 24.0,
  "phase_of_voltage_over_current_deg": 50.39,
  "character": "inductive, i lags behind u",
  "power_factor": 0.6376,
  "active_power_W": 4.503,
  "reactive_power_var": 5.441,
  "apparent_power_VA": 7.062,
  "inductive_reactance_ohm": 62.83,
  "vectors": [
    {
      "name": "R",
      "value": 40.0,
      "unit": "ohm",
      "angle_deg": 0.0
    },
    {
      "name": "r",
      "value": 12.0,
      "unit": "ohm",
      "angle_deg": 0.0
    },
    {
      "name": "L w",
      "value": 62.83,
      "unit": "ohm",
      "angle_deg": 90.0
    }
  ],
  "voltage_across_the_coil_V": 18.82
}
```

</details>

## Instantaneous power

![ac_circuit / instantaneous_power](instantaneous_power.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "signals",
    "voltage": 230,
    "current": 2,
    "phase": 40,
    "frequency": 50,
    "show_power": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "signals",
  "formulas": {
    "voltage": "u = U sqrt(2) cos(w t + phi)",
    "current": "i = I sqrt(2) cos(w t)",
    "shift": "dt = phi T / 360"
  },
  "omega_rad_per_s": 314.2,
  "impedance_ohm": 115.0,
  "current_A": 2.0,
  "voltage_V": 230.0,
  "phase_of_voltage_over_current_deg": 40.0,
  "character": "inductive, i lags behind u",
  "power_factor": 0.766,
  "active_power_W": 352.4,
  "reactive_power_var": 295.7,
  "apparent_power_VA": 460.0,
  "period_s": 0.02,
  "peak_voltage_V": 325.3,
  "peak_current_A": 2.828,
  "time_shift_s": 0.002222
}
```

</details>

## Parallel rlc phasors

![ac_circuit / parallel_rlc_phasors](parallel_rlc_phasors.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "phasors",
    "association": "parallel",
    "R": 100,
    "L": 0.2,
    "C": 2e-05,
    "U": 230,
    "f": 50
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "phasors",
  "association": "parallel",
  "formulas": {
    "admittance": "1/Z = 1/R + 1/(r + j L w) + j C w"
  },
  "omega_rad_per_s": 314.2,
  "impedance_ohm": 72.02,
  "current_A": 3.193,
  "voltage_V": 230.0,
  "phase_of_voltage_over_current_deg": 43.93,
  "character": "inductive, i lags behind u",
  "power_factor": 0.7202,
  "active_power_W": 529.0,
  "reactive_power_var": 509.5,
  "apparent_power_VA": 734.5,
  "inductive_reactance_ohm": 62.83,
  "capacitive_reactance_ohm": 159.2,
  "resonance_frequency_Hz": 79.58,
  "vectors": [
    {
      "name": "I_R",
      "value": 2.3,
      "unit": "A",
      "angle_deg": 0.0
    },
    {
      "name": "I_L",
      "value": 3.661,
      "unit": "A",
      "angle_deg": -90.0
    },
    {
      "name": "I_C",
      "value": 1.445,
      "unit": "A",
      "angle_deg": 90.0
    }
  ]
}
```

</details>

## Phase shift signals

![ac_circuit / phase_shift_signals](phase_shift_signals.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "signals",
    "R": 100,
    "L": 0.25,
    "U": 12,
    "f": 50
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "signals",
  "formulas": {
    "voltage": "u = U sqrt(2) cos(w t + phi)",
    "current": "i = I sqrt(2) cos(w t)",
    "shift": "dt = phi T / 360"
  },
  "omega_rad_per_s": 314.2,
  "impedance_ohm": 127.2,
  "current_A": 0.09437,
  "voltage_V": 12.0,
  "phase_of_voltage_over_current_deg": 38.15,
  "character": "inductive, i lags behind u",
  "power_factor": 0.7864,
  "active_power_W": 0.8906,
  "reactive_power_var": 0.6995,
  "apparent_power_VA": 1.132,
  "inductive_reactance_ohm": 78.54,
  "period_s": 0.02,
  "peak_voltage_V": 16.97,
  "peak_current_A": 0.1335,
  "time_shift_s": 0.002119
}
```

</details>

## Power factor correction

![ac_circuit / power_factor_correction](power_factor_correction.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "power",
    "loads": [
      {
        "power": 4000,
        "power_factor": 0.7
      }
    ],
    "voltage": 230,
    "target_power_factor": 0.93
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "power",
  "formulas": {
    "active": "P = U I cos(phi)",
    "reactive": "Q = U I sin(phi) = P tan(phi)",
    "apparent": "S = U I = sqrt(P^2 + Q^2)",
    "capacitor": "C = (Q - Q') / (w U^2)"
  },
  "active_power_W": 4000.0,
  "reactive_power_var": 4081.0,
  "apparent_power_VA": 5714.0,
  "power_factor": 0.7,
  "phase_deg": 45.57,
  "line_current_A": 24.84,
  "after_correction": {
    "power_factor": 0.93,
    "reactive_power_var": 1581.0,
    "capacitor_power_var": 2500.0,
    "capacitance_F": 0.0001504,
    "line_current_A": 18.7
  }
}
```

</details>

## Resonance curve

![ac_circuit / resonance_curve](resonance_curve.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "resonance",
    "R": 40,
    "L": 0.1,
    "C": 1e-06,
    "U": 6
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "resonance",
  "formulas": {
    "resonance": "L C w0^2 = 1, f0 = 1 / (2 pi sqrt(L C))",
    "bandwidth": "df = R / (2 pi L)",
    "quality": "Q = f0 / df"
  },
  "resonance_frequency_Hz": 503.3,
  "curves": [
    {
      "resistance_ohm": 40.0,
      "current_at_resonance_A": 0.15,
      "quality_factor": 7.906,
      "bandwidth_Hz": 63.66,
      "limits_Hz": [
        472.5,
        536.1
      ],
      "resonance": "sharp",
      "voltage_across_C_at_resonance_V": 47.43
    }
  ]
}
```

</details>

## Resonance two resistances

![ac_circuit / resonance_two_resistances](resonance_two_resistances.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "resonance",
    "R": 50,
    "L": 0.1,
    "C": 1e-06,
    "U": 6,
    "other_resistances": [
      120,
      250
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "resonance",
  "formulas": {
    "resonance": "L C w0^2 = 1, f0 = 1 / (2 pi sqrt(L C))",
    "bandwidth": "df = R / (2 pi L)",
    "quality": "Q = f0 / df"
  },
  "resonance_frequency_Hz": 503.3,
  "curves": [
    {
      "resistance_ohm": 50.0,
      "current_at_resonance_A": 0.12,
      "quality_factor": 6.325,
      "bandwidth_Hz": 79.58,
      "limits_Hz": [
        465.1,
        544.7
      ],
      "resonance": "sharp",
      "voltage_across_C_at_resonance_V": 37.95
    },
    {
      "resistance_ohm": 120.0,
      "current_at_resonance_A": 0.05,
      "quality_factor": 2.635,
      "bandwidth_Hz": 191.0,
      "limits_Hz": [
        416.8,
        607.8
      ],
      "resonance": "flat",
      "voltage_across_C_at_resonance_V": 15.81
    },
    {
      "resistance_ohm": 250.0,
      "current_at_resonance_A": 0.024,
      "quality_factor": 1.265,
      "bandwidth_Hz": 397.9,
      "limits_Hz": [
        342.2,
        740.1
      ],
      "resonance": "flat",
      "voltage_across_C_at_resonance_V": 7.589
    }
  ]
}
```

</details>

## Series rlc phasors

![ac_circuit / series_rlc_phasors](series_rlc_phasors.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "phasors",
    "R": 60,
    "L": 0.4,
    "C": 4e-05,
    "U": 120,
    "f": 50
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "phasors",
  "association": "series",
  "formulas": {
    "impedance": "Z = sqrt((R + r)^2 + (L w - 1/(C w))^2)",
    "phase": "tan(phi) = (L w - 1/(C w)) / (R + r)"
  },
  "omega_rad_per_s": 314.2,
  "impedance_ohm": 75.66,
  "current_A": 1.586,
  "voltage_V": 120.0,
  "phase_of_voltage_over_current_deg": 37.53,
  "character": "inductive, i lags behind u",
  "power_factor": 0.7931,
  "active_power_W": 150.9,
  "reactive_power_var": 115.9,
  "apparent_power_VA": 190.3,
  "inductive_reactance_ohm": 125.7,
  "capacitive_reactance_ohm": 79.58,
  "resonance_frequency_Hz": 39.79,
  "vectors": [
    {
      "name": "U_R",
      "value": 95.17,
      "unit": "V",
      "angle_deg": 0.0
    },
    {
      "name": "U_L",
      "value": 199.3,
      "unit": "V",
      "angle_deg": 90.0
    },
    {
      "name": "U_C",
      "value": 126.2,
      "unit": "V",
      "angle_deg": -90.0
    }
  ]
}
```

</details>

## Three phase star

![ac_circuit / three_phase_star](three_phase_star.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "three_phase",
    "phase_voltage": 230,
    "impedance": 46,
    "power_factor": 0.8
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "three_phase",
  "connection": "star",
  "formulas": {
    "voltages": "U = sqrt(3) V",
    "power": "P = sqrt(3) U I cos(phi)",
    "currents": "star: I = J = V / Z"
  },
  "phase_voltage_V": 230.0,
  "line_voltage_V": 398.4,
  "branch_current_A": 5.0,
  "line_current_A": 5.0,
  "active_power_W": 2760.0,
  "apparent_power_VA": 3450.0,
  "reactive_power_var": 2070.0
}
```

</details>

## Workshop powers french

![ac_circuit / workshop_powers_french](workshop_powers_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "power",
    "voltage": 230,
    "loads": [
      {
        "P": 2000,
        "cos_phi": 0.75
      },
      {
        "P": 1500,
        "cos_phi": 1
      },
      {
        "P": 1000,
        "cos_phi": 0.6
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "power",
  "formulas": {
    "active": "P = U I cos(phi)",
    "reactive": "Q = U I sin(phi) = P tan(phi)",
    "apparent": "S = U I = sqrt(P^2 + Q^2)",
    "capacitor": "C = (Q - Q') / (w U^2)"
  },
  "active_power_W": 4500.0,
  "reactive_power_var": 3097.0,
  "apparent_power_VA": 5463.0,
  "power_factor": 0.8237,
  "phase_deg": 34.54,
  "loads": [
    {
      "name": "1",
      "P_W": 2000.0,
      "Q_var": 1764.0
    },
    {
      "name": "2",
      "P_W": 1500.0,
      "Q_var": 0.0
    },
    {
      "name": "3",
      "P_W": 1000.0,
      "Q_var": 1333.0
    }
  ],
  "line_current_A": 23.75
}
```

</details>
