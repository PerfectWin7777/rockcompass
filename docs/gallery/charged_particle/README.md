# charged_particle

Charged particles in electric and magnetic fields: deflection between plates and on a screen, circles in a magnetic field, mass spectrograph, velocity selector, cyclotron and Hall effect, with speeds, radii and deflections computed.

[All the tools](../README.md) · [Guide of `charged_particle`](../../../src/rockcompass/tools/charged_particle/guide.md)

[Complete](#complete) · [Cyclotron proton](#cyclotron-proton) · [Electron full circle](#electron-full-circle) · [Electron screen](#electron-screen) · [Electron strip screen](#electron-strip-screen) · [Hall effect copper](#hall-effect-copper) · [Particle hits the plate](#particle-hits-the-plate) · [Potassium isotopes](#potassium-isotopes) · [Proton half circle](#proton-half-circle) · [Proton statement french](#proton-statement-french) · [Wien filter](#wien-filter) · [Wien filter principle](#wien-filter-principle)

## Complete

![charged_particle / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "An electron between two plates",
  "scene": {
    "type": "deflection",
    "particle": "electron",
    "accelerating_voltage": "1 kV",
    "voltage": "80 V",
    "gap": 2,
    "length": 6,
    "screen_distance": 12,
    "length_unit": "cm",
    "deviation": "up",
    "enters_from": "left",
    "gun": true,
    "show": {
      "trajectory": true,
      "field": true,
      "force": true,
      "exit_angle": true,
      "deflections": true,
      "axes": false
    }
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "particle": {
      "color": "blue!80!black",
      "size": 1.2,
      "label": "e^-"
    },
    "trajectory": {
      "color": "red!80!black",
      "width": 1.4,
      "line": "solid"
    },
    "velocity": {
      "color": "blue",
      "length": 0.95,
      "position": "above"
    },
    "force": {
      "color": "violet",
      "width": 1.4,
      "length": 0.8
    },
    "field_lines": {
      "color": "orange",
      "count": 4
    },
    "plates": {
      "fill": "gray!40"
    },
    "signs": {
      "size": 1.2
    },
    "tangent": {
      "color": "gray",
      "line": "dashed"
    },
    "screen": {
      "color": "black",
      "width": 1.6
    },
    "screen_name": {
      "label": "fluorescent screen",
      "italic": true
    },
    "S": {
      "position": "above",
      "shift": [
        0,
        1
      ]
    },
    "dimensions": {
      "color": "gray!60!black",
      "write": "both"
    },
    "text": {
      "size": 9
    },
    "results": [
      "E",
      "v_0",
      "v_S"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "deflection",
  "length_unit": "cm",
  "force_towards": "top plate",
  "path": "parabola between the plates, straight line after",
  "formulas": {
    "field": "E = U / d",
    "acceleration": "a = |q| U / (m d)",
    "trajectory": "y = |q| U x^2 / (2 m d v0^2)",
    "exit_deflection": "y_S = |q| U L^2 / (2 m d v0^2)",
    "exit_angle": "tan(alpha) = |q| U L / (m d v0^2)",
    "screen_deflection": "Y = |q| U L (L/2 + D) / (m d v0^2)",
    "speed": "v0 = sqrt(2 |q| U0 / m)"
  },
  "particle": "e^-",
  "charge_C": -1.602e-19,
  "mass_kg": 9.109e-31,
  "speed_m_per_s": 18760000.0,
  "kinetic_energy_J": 1.602e-16,
  "kinetic_energy_eV": 1000.0,
  "field_V_per_m": 4000.0,
  "force_N": 6.409e-16,
  "acceleration_m_per_s2": 703500000000000.0,
  "force_to_weight": 71720000000000.0,
  "hits_plate": false,
  "time_between_plates_s": 3.199e-09,
  "exit_deflection": 0.36,
  "exit_angle_deg": 6.843,
  "exit_vy_m_per_s": 2251000.0,
  "exit_speed_m_per_s": 18890000.0,
  "energy_gained_J": 2.307e-18,
  "largest_voltage_to_get_out_V": 222.2,
  "screen_deflection": 1.8,
  "deflection_per_volt": 0.0225
}
```

</details>

## Cyclotron proton

![charged_particle / cyclotron_proton](cyclotron_proton.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "cyclotron",
    "particle": "proton",
    "field": 1.5,
    "voltage": 40000,
    "radius": 50,
    "turns": 3
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "cyclotron",
  "length_unit": "cm",
  "formulas": {
    "frequency": "f = |q| B / (2 pi m), whatever the radius",
    "energy_per_crossing": "|q| U",
    "final_speed": "v = |q| B R / m",
    "radius": "R_n is proportional to sqrt(n)"
  },
  "particle": "p",
  "charge_C": 1.602e-19,
  "mass_kg": 1.673e-27,
  "speed_m_per_s": 71840000.0,
  "kinetic_energy_J": 4.316e-12,
  "kinetic_energy_eV": 26940000.0,
  "relativity_note": "v is 24 % of the speed of light: the classical formulas used here are only approximate.",
  "frequency_Hz": 22870000.0,
  "final_energy_MeV": 26.94,
  "gap_crossings": 674,
  "real_turns": 336.8,
  "drawn_turns": 3.0
}
```

</details>

## Electron full circle

![charged_particle / electron_full_circle](electron_full_circle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "qualitative": true,
  "scene": {
    "type": "magnetic",
    "particle": "electron",
    "region": "plane",
    "direction": "in"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnetic",
  "length_unit": "cm",
  "region": "plane",
  "rotation": "clockwise",
  "path": "full circle",
  "formulas": {
    "force": "F = |q| v B, towards the centre",
    "radius": "R = m v / (|q| B)",
    "period": "T = 2 pi m / (|q| B)",
    "work": "the magnetic force does no work: v stays constant",
    "deviation": "sin(theta) = l / R"
  }
}
```

</details>

## Electron screen

![charged_particle / electron_screen](electron_screen.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "deflection",
    "particle": "electron",
    "accelerating_voltage": 1000,
    "voltage": 80,
    "gap": 2,
    "length": 6,
    "screen_distance": 15,
    "gun": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "deflection",
  "length_unit": "cm",
  "force_towards": "top plate",
  "path": "parabola between the plates, straight line after",
  "formulas": {
    "field": "E = U / d",
    "acceleration": "a = |q| U / (m d)",
    "trajectory": "y = |q| U x^2 / (2 m d v0^2)",
    "exit_deflection": "y_S = |q| U L^2 / (2 m d v0^2)",
    "exit_angle": "tan(alpha) = |q| U L / (m d v0^2)",
    "screen_deflection": "Y = |q| U L (L/2 + D) / (m d v0^2)",
    "speed": "v0 = sqrt(2 |q| U0 / m)"
  },
  "particle": "e^-",
  "charge_C": -1.602e-19,
  "mass_kg": 9.109e-31,
  "speed_m_per_s": 18760000.0,
  "kinetic_energy_J": 1.602e-16,
  "kinetic_energy_eV": 1000.0,
  "field_V_per_m": 4000.0,
  "force_N": 6.409e-16,
  "acceleration_m_per_s2": 703500000000000.0,
  "force_to_weight": 71720000000000.0,
  "hits_plate": false,
  "time_between_plates_s": 3.199e-09,
  "exit_deflection": 0.36,
  "exit_angle_deg": 6.843,
  "exit_vy_m_per_s": 2251000.0,
  "exit_speed_m_per_s": 18890000.0,
  "energy_gained_J": 2.307e-18,
  "largest_voltage_to_get_out_V": 222.2,
  "screen_deflection": 2.16,
  "deflection_per_volt": 0.027
}
```

</details>

## Electron strip screen

![charged_particle / electron_strip_screen](electron_strip_screen.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "magnetic",
    "particle": "electron",
    "accelerating_voltage": 2000,
    "field": 0.002,
    "direction": "in",
    "region": "strip",
    "strip_width": 3,
    "screen_distance": 12
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnetic",
  "length_unit": "cm",
  "region": "strip",
  "rotation": "clockwise",
  "path": "arc of circle",
  "formulas": {
    "force": "F = |q| v B, towards the centre",
    "radius": "R = m v / (|q| B)",
    "period": "T = 2 pi m / (|q| B)",
    "work": "the magnetic force does no work: v stays constant",
    "deviation": "sin(theta) = l / R"
  },
  "particle": "e^-",
  "charge_C": -1.602e-19,
  "mass_kg": 9.109e-31,
  "speed_m_per_s": 26520000.0,
  "kinetic_energy_J": 3.204e-16,
  "kinetic_energy_eV": 2000.0,
  "field_T": 0.002,
  "force_N": 8.499e-15,
  "radius": 7.54,
  "period_s": 1.786e-08,
  "frequency_Hz": 55980000.0,
  "time_in_field_s": 1.163e-09,
  "deviation_deg": 23.44,
  "largest_speed_for_a_half_turn_m_per_s": 10550000.0,
  "screen_deflection": 4.525
}
```

</details>

## Hall effect copper

![charged_particle / hall_effect_copper](hall_effect_copper.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "hall",
    "material": "copper",
    "current": 5,
    "field": 1.2,
    "thickness": 0.1,
    "width_of_plate": 10,
    "density": 8.5e+28
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "hall",
  "carriers": "electrons",
  "carriers_pushed_to": "top edge",
  "positive_edge": "bottom",
  "formulas": {
    "hall_voltage": "U_H = I B / (n e b), b the thickness along B",
    "force": "F = e v B",
    "hall_field": "E_H = v B"
  },
  "hall_voltage_V": 4.406e-06,
  "carrier_density_per_m3": 8.5e+28,
  "hall_coefficient_m3_per_C": -7.343e-11,
  "drift_speed_m_per_s": 0.0003671,
  "hall_field_V_per_m": 0.0004406,
  "magnetic_force_N": 7.059e-23
}
```

</details>

## Particle hits the plate

![charged_particle / particle_hits_the_plate](particle_hits_the_plate.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "deflection",
    "particle": "electron",
    "speed": 10000000.0,
    "voltage": 200,
    "gap": 4,
    "length": 12,
    "positive_plate": "bottom"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "deflection",
  "length_unit": "cm",
  "force_towards": "bottom plate",
  "path": "parabola between the plates, straight line after",
  "formulas": {
    "field": "E = U / d",
    "acceleration": "a = |q| U / (m d)",
    "trajectory": "y = |q| U x^2 / (2 m d v0^2)",
    "exit_deflection": "y_S = |q| U L^2 / (2 m d v0^2)",
    "exit_angle": "tan(alpha) = |q| U L / (m d v0^2)",
    "screen_deflection": "Y = |q| U L (L/2 + D) / (m d v0^2)",
    "speed": "v0 = sqrt(2 |q| U0 / m)"
  },
  "particle": "e^-",
  "charge_C": -1.602e-19,
  "mass_kg": 9.109e-31,
  "speed_m_per_s": 10000000.0,
  "kinetic_energy_J": 4.555e-17,
  "kinetic_energy_eV": 284.3,
  "field_V_per_m": 5000.0,
  "force_N": 8.011e-16,
  "acceleration_m_per_s2": 879400000000000.0,
  "force_to_weight": 89640000000000.0,
  "hits_plate": true,
  "time_between_plates_s": 6.744e-09,
  "impact_x": 6.744,
  "smallest_speed_to_get_out_m_per_s": 17790000.0
}
```

</details>

## Potassium isotopes

![charged_particle / potassium_isotopes](potassium_isotopes.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Separating two isotopes of potassium",
  "scene": {
    "type": "spectrograph",
    "ions": [
      {
        "charge_number": 1,
        "mass_u": 38.964,
        "label": "{}^{39}\\mathrm{K}^+"
      },
      {
        "charge_number": 1,
        "mass_u": 40.962,
        "label": "{}^{41}\\mathrm{K}^+"
      }
    ],
    "accelerating_voltage": 1000,
    "field": 0.1
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "spectrograph",
  "length_unit": "cm",
  "field_direction": "in",
  "impacts_side": "right",
  "formulas": {
    "speed": "v = sqrt(2 |q| U / m)",
    "radius": "R = (1/B) sqrt(2 m U / |q|)",
    "impact": "OI = 2 R",
    "ratio": "R1 / R2 = sqrt(m1 / m2) for the same charge"
  },
  "ions": [
    {
      "ion": "{}^{39}\\mathrm{K}^+",
      "mass_kg": 6.47e-26,
      "charge_C": 1.602e-19,
      "speed_m_per_s": 70370.0,
      "radius": 28.42,
      "impact_distance": 56.84
    },
    {
      "ion": "{}^{41}\\mathrm{K}^+",
      "mass_kg": 6.802e-26,
      "charge_C": 1.602e-19,
      "speed_m_per_s": 68640.0,
      "radius": 29.14,
      "impact_distance": 58.28
    }
  ],
  "separations": [
    {
      "between": [
        "{}^{39}\\mathrm{K}^+",
        "{}^{41}\\mathrm{K}^+"
      ],
      "distance": 1.439
    }
  ]
}
```

</details>

## Proton half circle

![charged_particle / proton_half_circle](proton_half_circle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "magnetic",
    "particle": "proton",
    "speed": 2000000.0,
    "field": 0.5,
    "direction": "out"
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnetic",
  "length_unit": "cm",
  "region": "half_plane",
  "rotation": "clockwise",
  "path": "half circle",
  "formulas": {
    "force": "F = |q| v B, towards the centre",
    "radius": "R = m v / (|q| B)",
    "period": "T = 2 pi m / (|q| B)",
    "work": "the magnetic force does no work: v stays constant",
    "deviation": "sin(theta) = l / R"
  },
  "particle": "p",
  "charge_C": 1.602e-19,
  "mass_kg": 1.673e-27,
  "speed_m_per_s": 2000000.0,
  "kinetic_energy_J": 3.345e-15,
  "kinetic_energy_eV": 20880.0,
  "field_T": 0.5,
  "force_N": 1.602e-13,
  "radius": 4.176,
  "period_s": 1.312e-07,
  "frequency_Hz": 7623000.0,
  "time_in_field_s": 6.559e-08,
  "deviation_deg": 180.0,
  "exit_distance": 8.352
}
```

</details>

## Proton statement french

![charged_particle / proton_statement_french](proton_statement_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "statement": true,
  "scene": {
    "type": "deflection",
    "particle": "proton",
    "speed": 500000,
    "voltage": 400,
    "gap": 4,
    "length": 10
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "deflection",
  "length_unit": "cm",
  "force_towards": "bottom plate",
  "path": "parabola between the plates, straight line after",
  "formulas": {
    "field": "E = U / d",
    "acceleration": "a = |q| U / (m d)",
    "trajectory": "y = |q| U x^2 / (2 m d v0^2)",
    "exit_deflection": "y_S = |q| U L^2 / (2 m d v0^2)",
    "exit_angle": "tan(alpha) = |q| U L / (m d v0^2)",
    "screen_deflection": "Y = |q| U L (L/2 + D) / (m d v0^2)",
    "speed": "v0 = sqrt(2 |q| U0 / m)"
  },
  "particle": "p",
  "charge_C": 1.602e-19,
  "mass_kg": 1.673e-27,
  "speed_m_per_s": 500000.0,
  "kinetic_energy_J": 2.091e-16,
  "kinetic_energy_eV": 1305.0,
  "field_V_per_m": 10000.0,
  "force_N": 1.602e-15,
  "acceleration_m_per_s2": 957900000000.0,
  "force_to_weight": 97640000000.0,
  "hits_plate": false,
  "time_between_plates_s": 2e-07,
  "exit_deflection": 1.916,
  "exit_angle_deg": 20.96,
  "exit_vy_m_per_s": 191600.0,
  "exit_speed_m_per_s": 535400.0,
  "energy_gained_J": 3.069e-17,
  "largest_voltage_to_get_out_V": 417.6
}
```

</details>

## Wien filter

![charged_particle / wien_filter](wien_filter.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "velocity_selector",
    "particle": "proton",
    "voltage": 2000,
    "gap": 4,
    "length": 20,
    "field": 0.1,
    "speeds": [
      470000,
      500000,
      530000
    ]
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "velocity_selector",
  "length_unit": "cm",
  "field_direction": "in",
  "forces_opposed": true,
  "formulas": {
    "electric_force": "F_E = |q| E",
    "magnetic_force": "F_B = |q| v B",
    "selected_speed": "v = E / B"
  },
  "particle": "p",
  "charge_C": 1.602e-19,
  "mass_kg": 1.673e-27,
  "electric_field_V_per_m": 50000.0,
  "field_T": 0.1,
  "selected_speed_m_per_s": 500000.0,
  "particles": [
    {
      "speed_m_per_s": 470000.0,
      "electric_force_N": 8.011e-15,
      "magnetic_force_N": 7.53e-15,
      "bends_towards": "bottom",
      "exit_deflection": 0.5607
    },
    {
      "speed_m_per_s": 500000.0,
      "electric_force_N": 8.011e-15,
      "magnetic_force_N": 8.011e-15,
      "bends_towards": "straight",
      "exit_deflection": 0.0
    },
    {
      "speed_m_per_s": 530000.0,
      "electric_force_N": 8.011e-15,
      "magnetic_force_N": 8.492e-15,
      "bends_towards": "top",
      "exit_deflection": 0.5455
    }
  ]
}
```

</details>

## Wien filter principle

![charged_particle / wien_filter_principle](wien_filter_principle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "qualitative": true,
  "scene": {
    "type": "velocity_selector",
    "particle": "electron",
    "positive_plate": "bottom"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "velocity_selector",
  "length_unit": "cm",
  "field_direction": "out",
  "forces_opposed": true,
  "formulas": {
    "electric_force": "F_E = |q| E",
    "magnetic_force": "F_B = |q| v B",
    "selected_speed": "v = E / B"
  }
}
```

</details>
