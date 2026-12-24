# electrochemical_cell

Electrochemistry: galvanic cells with their salt bridge, polarity, electrons, half-equations and emf (Nernst), electrolysis with its products and Faraday's law, and the scale of standard potentials with the gamma rule.

[All the tools](../README.md) · [Guide of `electrochemical_cell`](../../../src/rockcompass/tools/electrochemical_cell/guide.md)

[Brine french](#brine-french) · [Complete](#complete) · [Copper refining](#copper-refining) · [Copper sulfate electrolysis](#copper-sulfate-electrolysis) · [Daniell cell](#daniell-cell) · [Daniell statement french](#daniell-statement-french) · [Gamma rule](#gamma-rule) · [Hydrogen electrode](#hydrogen-electrode) · [Porous wall french](#porous-wall-french) · [Potential scale french](#potential-scale-french) · [Water electrolyser french](#water-electrolyser-french)

## Brine french

![electrochemical_cell / brine_french](brine_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "electrolysis",
    "electrolyte": "NaCl",
    "electrodes": [
      "C",
      "Fe"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ions": [
    "Na^+",
    "Cl^-"
  ],
  "cathode": {
    "couple": "H2O/H2",
    "electrode": "Fe"
  },
  "anode": {
    "couple": "Cl2/Cl^-",
    "electrode": "C"
  },
  "reaction": "2 Cl^- + 2 H2O -> Cl2 + H2 + 2 HO^-",
  "electrons": 2,
  "note": "the reactions are the ones usually observed; give 'anode' or 'cathode' for others"
}
```

</details>

## Complete

![electrochemical_cell / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "A Daniell cell",
  "scene": {
    "type": "galvanic",
    "left": {
      "couple": "Zn2+/Zn",
      "concentration": "0.1 mol/L",
      "solution": "ZnSO4"
    },
    "right": {
      "couple": "Cu2+/Cu",
      "concentration": "1 mol/L",
      "solution": "CuSO4"
    },
    "separator": "bridge",
    "bridge": "KNO3",
    "load": "voltmeter",
    "show": {
      "electrons": true,
      "current": true,
      "ions": true,
      "polarity": true,
      "names": true,
      "equations": true,
      "notation": true,
      "potentials": true
    }
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "electrode_left": {
      "fill": "gray!45"
    },
    "electrode_right": {
      "fill": "orange!70!brown"
    },
    "solution_left": {
      "fill": "gray!12"
    },
    "solution_right": {
      "fill": "blue!28"
    },
    "bridge": {
      "fill": "yellow!35"
    },
    "glassware": {
      "width": 1.1
    },
    "wires": {
      "width": 1.2
    },
    "electron_arrows": {
      "color": "blue!75!black",
      "width": 1.2,
      "head": 1.2
    },
    "current_arrows": {
      "color": "red!80!black",
      "width": 1.2,
      "head": 1.2
    },
    "signs": {
      "size": 1.2
    },
    "role_names": {
      "bold": true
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
  "positive_electrode": "right",
  "cathode": "Cu^2+/Cu",
  "anode": "Zn^2+/Zn",
  "standard_potentials_V": {
    "Zn^2+/Zn": -0.7618,
    "Cu^2+/Cu": 0.34
  },
  "potentials_V": {
    "left": -0.7914,
    "right": 0.34
  },
  "emf_V": 1.131,
  "standard_emf_V": 1.102,
  "electrons": 2,
  "reaction": "Zn + Cu^2+ -> Zn^2+ + Cu",
  "log10_K": 37.25
}
```

</details>

## Copper refining

![electrochemical_cell / copper_refining](copper_refining.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "electrolysis",
    "electrolyte": "CuSO4",
    "electrodes": [
      "Cu",
      "Cu"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ions": [
    "Cu^2+",
    "SO4^2-"
  ],
  "cathode": {
    "couple": "Cu^2+/Cu",
    "electrode": "Cu"
  },
  "anode": {
    "couple": "Cu^2+/Cu",
    "electrode": "Cu"
  },
  "reaction": "Cu(anode) -> Cu(cathode)",
  "electrons": 2,
  "note": "the reactions are the ones usually observed; give 'anode' or 'cathode' for others"
}
```

</details>

## Copper sulfate electrolysis

![electrochemical_cell / copper_sulfate_electrolysis](copper_sulfate_electrolysis.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "electrolysis",
    "electrolyte": "CuSO4",
    "electrodes": [
      "C"
    ],
    "current": 0.5,
    "duration": 1930
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ions": [
    "Cu^2+",
    "SO4^2-"
  ],
  "cathode": {
    "couple": "Cu^2+/Cu",
    "electrode": "C"
  },
  "anode": {
    "couple": "O2/H2O",
    "electrode": "C"
  },
  "reaction": "2 H2O + 2 Cu^2+ -> O2 + 4 H^+ + 2 Cu",
  "electrons": 4,
  "note": "the reactions are the ones usually observed; give 'anode' or 'cathode' for others",
  "faraday_C_per_mol": 96485,
  "charge_C": 965.0,
  "electrons_mol": 0.01,
  "products": [
    {
      "species": "Cu",
      "amount_mol": 0.005001,
      "mass_g": 0.3178
    },
    {
      "species": "O2",
      "amount_mol": 0.0025,
      "volume_L": 0.06001
    }
  ],
  "molar_volume_L_per_mol": 24.0
}
```

</details>

## Daniell cell

![electrochemical_cell / daniell_cell](daniell_cell.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "galvanic",
    "left": {
      "couple": "Zn",
      "concentration": 0.1,
      "solution": "ZnSO4"
    },
    "right": {
      "couple": "Cu",
      "concentration": 0.1,
      "solution": "CuSO4"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "positive_electrode": "right",
  "cathode": "Cu^2+/Cu",
  "anode": "Zn^2+/Zn",
  "standard_potentials_V": {
    "Zn^2+/Zn": -0.7618,
    "Cu^2+/Cu": 0.34
  },
  "potentials_V": {
    "left": -0.7914,
    "right": 0.3104
  },
  "emf_V": 1.102,
  "standard_emf_V": 1.102,
  "electrons": 2,
  "reaction": "Zn + Cu^2+ -> Zn^2+ + Cu",
  "log10_K": 37.25
}
```

</details>

## Daniell statement french

![electrochemical_cell / daniell_statement_french](daniell_statement_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "statement": true,
  "scene": {
    "type": "galvanic",
    "left": {
      "couple": "Zn",
      "concentration": 0.1,
      "solution": "ZnSO4"
    },
    "right": {
      "couple": "Cu",
      "concentration": 0.1,
      "solution": "CuSO4"
    },
    "bridge": "KNO3",
    "load": "resistor"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "positive_electrode": "right",
  "cathode": "Cu^2+/Cu",
  "anode": "Zn^2+/Zn",
  "standard_potentials_V": {
    "Zn^2+/Zn": -0.7618,
    "Cu^2+/Cu": 0.34
  },
  "potentials_V": {
    "left": -0.7914,
    "right": 0.3104
  },
  "emf_V": 1.102,
  "standard_emf_V": 1.102,
  "electrons": 2,
  "reaction": "Zn + Cu^2+ -> Zn^2+ + Cu",
  "log10_K": 37.25
}
```

</details>

## Gamma rule

![electrochemical_cell / gamma_rule](gamma_rule.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "potential_scale",
    "couples": [
      "Zn",
      "Fe^2+/Fe",
      "H+/H2",
      "Cu",
      "Ag",
      "Fe^3+/Fe^2+"
    ],
    "oxidant": "Cu^2+",
    "reductant": "Zn"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "couples": [
    {
      "oxidant": "Zn^2+",
      "reductant": "Zn",
      "E0_V": -0.7618
    },
    {
      "oxidant": "Fe^2+",
      "reductant": "Fe",
      "E0_V": -0.447
    },
    {
      "oxidant": "H^+",
      "reductant": "H2",
      "E0_V": 0.0
    },
    {
      "oxidant": "Cu^2+",
      "reductant": "Cu",
      "E0_V": 0.34
    },
    {
      "oxidant": "Fe^3+",
      "reductant": "Fe^2+",
      "E0_V": 0.771
    },
    {
      "oxidant": "Ag^+",
      "reductant": "Ag",
      "E0_V": 0.7996
    }
  ],
  "reaction": {
    "equation": "Zn + Cu^2+ -> Zn^2+ + Cu",
    "electrons": 2,
    "standard_emf_V": 1.102,
    "log10_K": 37.25,
    "favoured": true
  }
}
```

</details>

## Hydrogen electrode

![electrochemical_cell / hydrogen_electrode](hydrogen_electrode.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "galvanic",
    "left": {
      "couple": "H+/H2"
    },
    "right": {
      "couple": "Ag",
      "concentration": 0.01,
      "solution": "AgNO3"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "positive_electrode": "right",
  "cathode": "Ag^+/Ag",
  "anode": "H^+/H2",
  "standard_potentials_V": {
    "H^+/H2": 0.0,
    "Ag^+/Ag": 0.7996
  },
  "potentials_V": {
    "left": 0.0,
    "right": 0.6813
  },
  "emf_V": 0.6813,
  "standard_emf_V": 0.7996,
  "electrons": 2,
  "reaction": "H2 + 2 Ag^+ -> 2 H^+ + 2 Ag",
  "log10_K": 27.03
}
```

</details>

## Porous wall french

![electrochemical_cell / porous_wall_french](porous_wall_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "galvanic",
    "left": {
      "couple": "Fe^2+/Fe",
      "concentration": 0.2,
      "solution": "FeSO4"
    },
    "right": {
      "couple": "Cu",
      "concentration": 0.5,
      "solution": "CuSO4"
    },
    "separator": "porous",
    "load": "motor",
    "current": 0.2,
    "duration": 3600
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "positive_electrode": "right",
  "cathode": "Cu^2+/Cu",
  "anode": "Fe^2+/Fe",
  "standard_potentials_V": {
    "Fe^2+/Fe": -0.447,
    "Cu^2+/Cu": 0.34
  },
  "potentials_V": {
    "left": -0.4677,
    "right": 0.3311
  },
  "emf_V": 0.7988,
  "standard_emf_V": 0.787,
  "electrons": 2,
  "reaction": "Fe + Cu^2+ -> Fe^2+ + Cu",
  "log10_K": 26.61,
  "faraday_C_per_mol": 96485,
  "charge_C": 720.0,
  "electrons_mol": 0.007462,
  "changes": [
    {
      "species": "Fe",
      "amount_mol": 0.003731,
      "mass_g": -0.2084
    },
    {
      "species": "Cu",
      "amount_mol": 0.003731,
      "mass_g": 0.2371
    }
  ]
}
```

</details>

## Potential scale french

![electrochemical_cell / potential_scale_french](potential_scale_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "potential_scale",
    "couples": [
      "Mg",
      "Al",
      "Zn",
      "Fe^2+/Fe",
      "Pb",
      "H+/H2",
      "Cu",
      "Ag",
      "Au"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "couples": [
    {
      "oxidant": "Mg^2+",
      "reductant": "Mg",
      "E0_V": -2.372
    },
    {
      "oxidant": "Al^3+",
      "reductant": "Al",
      "E0_V": -1.662
    },
    {
      "oxidant": "Zn^2+",
      "reductant": "Zn",
      "E0_V": -0.7618
    },
    {
      "oxidant": "Fe^2+",
      "reductant": "Fe",
      "E0_V": -0.447
    },
    {
      "oxidant": "Pb^2+",
      "reductant": "Pb",
      "E0_V": -0.1262
    },
    {
      "oxidant": "H^+",
      "reductant": "H2",
      "E0_V": 0.0
    },
    {
      "oxidant": "Cu^2+",
      "reductant": "Cu",
      "E0_V": 0.34
    },
    {
      "oxidant": "Ag^+",
      "reductant": "Ag",
      "E0_V": 0.7996
    },
    {
      "oxidant": "Au^3+",
      "reductant": "Au",
      "E0_V": 1.498
    }
  ]
}
```

</details>

## Water electrolyser french

![electrochemical_cell / water_electrolyser_french](water_electrolyser_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "electrolysis",
    "electrolyte": "H2SO4",
    "electrodes": [
      "Pt"
    ],
    "vessel": "tubes",
    "current": 0.2,
    "duration": 965
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ions": [
    "H^+",
    "SO4^2-"
  ],
  "cathode": {
    "couple": "H^+/H2",
    "electrode": "Pt"
  },
  "anode": {
    "couple": "O2/H2O",
    "electrode": "Pt"
  },
  "reaction": "2 H2O -> O2 + 2 H2",
  "electrons": 4,
  "note": "the reactions are the ones usually observed; give 'anode' or 'cathode' for others",
  "faraday_C_per_mol": 96485,
  "charge_C": 193.0,
  "electrons_mol": 0.002,
  "products": [
    {
      "species": "H2",
      "amount_mol": 0.001,
      "volume_L": 0.024
    },
    {
      "species": "O2",
      "amount_mol": 0.0005001,
      "volume_L": 0.012
    }
  ],
  "molar_volume_L_per_mol": 24.0
}
```

</details>
