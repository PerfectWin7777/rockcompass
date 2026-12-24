# energy_profile

Energies of a reaction: its profile with the activation energies, the enthalpy, several steps and a catalysed path, and enthalpy cycles (Hess, Born-Haber, bond energies) where the missing value is computed.

[All the tools](../README.md) · [Guide of `energy_profile`](../../../src/rockcompass/tools/energy_profile/guide.md)

[Bond energies french](#bond-energies-french) · [Born haber sodium chloride](#born-haber-sodium-chloride) · [Catalysed french](#catalysed-french) · [Complete](#complete) · [Endothermic without values french](#endothermic-without-values-french) · [Hess carbon monoxide french](#hess-carbon-monoxide-french) · [Hydrogen iodide](#hydrogen-iodide) · [Two steps](#two-steps)

## Bond energies french

![energy_profile / bond_energies_french](bond_energies_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "statement": true,
  "scene": {
    "type": "cycle",
    "start": "H2(g) + Cl2(g)",
    "end": "2 HCl(g)",
    "path": [
      {
        "label": "rupture des liaisons",
        "enthalpy": 678,
        "to": "2 H(g) + 2 Cl(g)"
      },
      {
        "label": "formation des liaisons",
        "enthalpy": -862
      }
    ],
    "direct": {}
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "kJ/mol",
  "steps": [
    {
      "label": "rupture des liaisons",
      "enthalpy": 678.0
    },
    {
      "label": "formation des liaisons",
      "enthalpy": -862.0
    }
  ],
  "direct": -184.0,
  "computed": {
    "direct": -184.0
  }
}
```

</details>

## Born haber sodium chloride

![energy_profile / born_haber_sodium_chloride](born_haber_sodium_chloride.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "width": 14,
  "scene": {
    "type": "cycle",
    "start": "Na(s) + 1/2 Cl2(g)",
    "end": "NaCl(s)",
    "path": [
      {
        "label": "sublimation",
        "symbol": "\\Delta H_{sub}",
        "enthalpy": 107,
        "to": "Na(g) + 1/2 Cl2(g)"
      },
      {
        "label": "dissociation",
        "symbol": "\\frac{1}{2} D",
        "enthalpy": 122,
        "to": "Na(g) + Cl(g)"
      },
      {
        "label": "ionisation",
        "symbol": "E_i",
        "enthalpy": 496,
        "to": "Na^+(g) + Cl(g) + e^-"
      },
      {
        "label": "electron gain",
        "symbol": "A_e",
        "enthalpy": -349,
        "to": "Na^+(g) + Cl^-(g)"
      },
      {
        "label": "lattice",
        "symbol": "\\Delta H_{latt}"
      }
    ],
    "direct": {
      "label": "formation",
      "symbol": "\\Delta_f H",
      "enthalpy": -411
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "kJ/mol",
  "steps": [
    {
      "label": "sublimation",
      "enthalpy": 107.0
    },
    {
      "label": "dissociation",
      "enthalpy": 122.0
    },
    {
      "label": "ionisation",
      "enthalpy": 496.0
    },
    {
      "label": "electron gain",
      "enthalpy": -349.0
    },
    {
      "label": "lattice",
      "enthalpy": -787.0
    }
  ],
  "direct": -411.0,
  "computed": {
    "step 5": -787.0
  }
}
```

</details>

## Catalysed french

![energy_profile / catalysed_french](catalysed_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "profile",
    "reactants": "2 H2O2",
    "products": "2 H2O + O2",
    "activation_energy": 75,
    "enthalpy": -196,
    "catalysed": {
      "activation_energy": 23,
      "label": "avec la catalase"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "reaction": "exothermic",
  "enthalpy_kJ_per_mol": -196.0,
  "activation_energy_kJ_per_mol": 75.0,
  "reverse_activation_energy_kJ_per_mol": 271.0,
  "catalysed_activation_energy_kJ_per_mol": 23.0
}
```

</details>

## Complete

![energy_profile / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Hydrogen peroxide, with and without a catalyst",
  "scene": {
    "type": "profile",
    "reactants": "2 H2O2",
    "products": "2 H2O + O2",
    "activation_energy": 75,
    "enthalpy": -196,
    "catalysed": {
      "activation_energy": 56,
      "label": "with iodide ions"
    },
    "quantity": "energy",
    "reactants_energy": 0,
    "y_step": 50,
    "show": {
      "activation_energy": true,
      "reverse": false,
      "enthalpy": true,
      "transition_state": true
    }
  },
  "statement": false,
  "qualitative": false,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "curve": {
      "color": "black",
      "width": 1.8
    },
    "catalysed_curve": {
      "color": "teal",
      "width": 1.6,
      "line": "dashed"
    },
    "activation_arrow": {
      "color": "red!80!black",
      "width": 1.1
    },
    "catalysed_arrow": {
      "color": "teal",
      "width": 1.1
    },
    "enthalpy_arrow": {
      "color": "blue!70!black",
      "width": 1.1
    },
    "transition_state_names": {
      "italic": true
    },
    "guides": {
      "color": "gray!60",
      "line": "dotted"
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
  "reaction": "exothermic",
  "enthalpy_kJ_per_mol": -196.0,
  "activation_energy_kJ_per_mol": 75.0,
  "reverse_activation_energy_kJ_per_mol": 271.0,
  "catalysed_activation_energy_kJ_per_mol": 56.0
}
```

</details>

## Endothermic without values french

![energy_profile / endothermic_without_values_french](endothermic_without_values_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "qualitative": true,
  "scene": {
    "type": "profile",
    "exothermic": false,
    "show": {
      "reverse": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "reaction": "endothermic"
}
```

</details>

## Hess carbon monoxide french

![energy_profile / hess_carbon_monoxide_french](hess_carbon_monoxide_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "cycle",
    "start": "C(s) + O2(g)",
    "end": "CO2(g)",
    "path": [
      {
        "to": "CO(g) + 1/2 O2(g)"
      },
      {
        "enthalpy": -283
      }
    ],
    "direct": {
      "enthalpy": -393.5
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "kJ/mol",
  "steps": [
    {
      "enthalpy": -110.5
    },
    {
      "enthalpy": -283.0
    }
  ],
  "direct": -393.5,
  "computed": {
    "step 1": -110.5
  }
}
```

</details>

## Hydrogen iodide

![energy_profile / hydrogen_iodide](hydrogen_iodide.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "profile",
    "reactants": "H2 + I2",
    "products": "2 HI",
    "activation_energy": 173,
    "enthalpy": -9.4,
    "show": {
      "reverse": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "reaction": "exothermic",
  "enthalpy_kJ_per_mol": -9.4,
  "activation_energy_kJ_per_mol": 173.0,
  "reverse_activation_energy_kJ_per_mol": 182.4
}
```

</details>

## Two steps

![energy_profile / two_steps](two_steps.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "profile",
    "reactants": "(CH3)3CBr + HO^-",
    "products": "(CH3)3COH + Br^-",
    "enthalpy": -60,
    "steps": [
      {
        "activation_energy": 95,
        "energy": 70,
        "label": "(CH3)3C^+",
        "state": "TS1"
      },
      {
        "activation_energy": 12,
        "state": "TS2"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "reaction": "exothermic",
  "enthalpy_kJ_per_mol": -60.0,
  "activation_energy_kJ_per_mol": 95.0,
  "reverse_activation_energy_kJ_per_mol": 155.0,
  "barriers_kJ_per_mol": [
    95.0,
    12.0
  ],
  "highest_transition_state": 1
}
```

</details>
