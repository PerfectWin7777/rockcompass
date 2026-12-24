# titration

Titration curves computed from the solutions: pH (strong and weak acids and bases, polyacids, mixtures), conductivity and electrode potential, with the equivalence, the method of tangents, the derivative, the half-equivalence, coloured indicators, measured points and the unknown concentration.

[All the tools](../README.md) · [Guide of `titration`](../../../src/rockcompass/tools/titration/guide.md)

[Ammonia concentration french](#ammonia-concentration-french) · [Chloride silver nitrate french](#chloride-silver-nitrate-french) · [Complete](#complete) · [Conductivity hydrochloric acid](#conductivity-hydrochloric-acid) · [Iron permanganate](#iron-permanganate) · [Phosphoric acid](#phosphoric-acid) · [Strong acid indicators french](#strong-acid-indicators-french) · [Three acids compared](#three-acids-compared) · [Vinegar measured french](#vinegar-measured-french) · [Vinegar statement](#vinegar-statement) · [Weak acid tangents](#weak-acid-tangents)

## Ammonia concentration french

![titration / ammonia_concentration_french](ammonia_concentration_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "acid_base",
    "analyte": {
      "species": "NH3",
      "volume": 20
    },
    "titrant": {
      "species": "HCl",
      "concentration": 0.1
    },
    "equivalence_volume": 14.2,
    "show": {
      "half_equivalence": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "reaction": [
    "NH3 + H3O^+ -> NH4^+ + H2O"
  ],
  "initial_pH": 11.05,
  "equivalences": [
    {
      "volume_mL": 14.2,
      "pH": 5.32,
      "jump": true,
      "forms": "NH4^+"
    }
  ],
  "computed": {
    "analyte_concentration_mol_L": 0.071
  },
  "pKa_used": {
    "NH3": [
      9.25
    ]
  },
  "half_equivalences": [
    {
      "volume_mL": 7.1,
      "pH": 9.25,
      "pKa": 9.25
    }
  ],
  "tangents": [
    {
      "volume_mL": 14.2,
      "pH": 5.35
    }
  ]
}
```

</details>

## Chloride silver nitrate french

![titration / chloride_silver_nitrate_french](chloride_silver_nitrate_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "conductivity",
    "analyte": {
      "species": "NaCl",
      "volume": 100
    },
    "titrant": {
      "species": "AgNO3",
      "concentration": 0.1
    },
    "equivalence_volume": 12.4,
    "water": 200
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "equivalences": [
    {
      "volume_mL": 12.37,
      "value": 0.4823,
      "read_with": "the crossing of the two lines"
    }
  ],
  "lines": [
    {
      "slope_per_mL": -0.003181,
      "intercept": 0.5217,
      "R2": 0.99996
    },
    {
      "slope_per_mL": 0.04019,
      "intercept": -0.01469,
      "R2": 0.99998
    }
  ],
  "equivalence_volumes_mL": [
    12.4
  ],
  "reaction": [
    "Ag^+ + Cl^- -> AgCl(s)"
  ],
  "pKs_used": 9.75,
  "molar_conductivities_mS_m2_per_mol": {
    "Na^+": 5.01,
    "Cl^-": 7.63,
    "Ag^+": 6.19,
    "NO3^-": 7.14
  },
  "computed": {
    "analyte_concentration_mol_L": 0.0124
  }
}
```

</details>

## Complete

![titration / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Titration of ethanoic acid by sodium hydroxide",
  "scene": {
    "type": "acid_base",
    "analyte": {
      "species": "CH3COOH",
      "concentration": "0.1 mol/L",
      "volume": "10 mL"
    },
    "titrant": {
      "species": "NaOH",
      "concentration": "0.1 mol/L"
    },
    "volume_max": "20 mL",
    "x_step": "2 mL",
    "y_range": [
      0,
      14
    ],
    "y_step": 2,
    "indicators": [
      "phenolphthalein"
    ],
    "show": {
      "curve": true,
      "points": false,
      "equivalence": true,
      "values": true,
      "half_equivalence": true,
      "tangents": true,
      "derivative": false,
      "species": true,
      "grid": true
    }
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "curve": {
      "color": "blue!70!black",
      "width": 1.8
    },
    "tangents": {
      "color": "orange!90!black",
      "line": "dashed",
      "width": 0.8
    },
    "equivalence_point": {
      "color": "red!80!black",
      "size": 1.3
    },
    "equivalence_guides": {
      "color": "red!80!black",
      "line": "dotted"
    },
    "half_equivalence_guides": {
      "color": "teal",
      "line": "dotted"
    },
    "V_E": {
      "color": "red!80!black"
    },
    "indicators": {
      "opacity": 0.8
    },
    "grid": {
      "color": "gray!30",
      "width": 0.3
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
    },
    "results": [
      "V_E",
      "pH_E"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "reaction": [
    "CH3COOH + OH^- -> CH3COO^- + H2O"
  ],
  "initial_pH": 2.88,
  "equivalences": [
    {
      "volume_mL": 10.0,
      "pH": 8.73,
      "jump": true,
      "forms": "CH3COO^-"
    }
  ],
  "pKa_used": {
    "CH3COOH": [
      4.76
    ]
  },
  "half_equivalences": [
    {
      "volume_mL": 5.0,
      "pH": 4.76,
      "pKa": 4.76
    }
  ],
  "tangents": [
    {
      "volume_mL": 10.0,
      "pH": 8.69
    }
  ],
  "indicators": [
    {
      "name": "phenolphthalein",
      "zone": [
        8.2,
        10.0
      ],
      "suitable": true,
      "equivalence_mL": 10.0,
      "holds_the_equivalence_pH": true
    }
  ]
}
```

</details>

## Conductivity hydrochloric acid

![titration / conductivity_hydrochloric_acid](conductivity_hydrochloric_acid.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "conductivity",
    "analyte": {
      "species": "HCl",
      "volume": 100
    },
    "titrant": {
      "species": "NaOH",
      "concentration": 0.1
    },
    "equivalence_volume": 10,
    "water": 150
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "equivalences": [
    {
      "volume_mL": 9.973,
      "value": 0.4859,
      "read_with": "the crossing of the two lines"
    }
  ],
  "lines": [
    {
      "slope_per_mL": -0.12,
      "intercept": 1.682,
      "R2": 0.99998
    },
    {
      "slope_per_mL": 0.09154,
      "intercept": -0.427,
      "R2": 0.99998
    }
  ],
  "computed": {
    "analyte_concentration_mol_L": 0.01
  },
  "equivalence_volumes_mL": [
    10.0
  ],
  "molar_conductivities_mS_m2_per_mol": {
    "H3O^+": 34.97,
    "OH^-": 19.8,
    "Cl^-": 7.63,
    "Na^+": 5.01
  }
}
```

</details>

## Iron permanganate

![titration / iron_permanganate](iron_permanganate.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "redox",
    "analyte": {
      "species": "Fe^2+",
      "concentration": 0.1,
      "volume": 20
    },
    "titrant": {
      "species": "MnO4^-",
      "concentration": 0.02
    },
    "show": {
      "half_equivalence": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "reaction": "5 Fe^2+ + MnO4^- + 8 H^+ -> 5 Fe^3+ + Mn^2+ + 4 H2O",
  "electrons": 5,
  "log10_K_at_this_pH": 62.2,
  "equivalence": {
    "volume_mL": 20.0,
    "potential_V": 1.384
  },
  "potentials_V": {
    "Fe^3+/Fe^2+": 0.771,
    "MnO4^-/Mn^2+": 1.507
  },
  "potential_at_half_equivalence_V": 0.771,
  "reference": "SHE",
  "tangents": [
    {
      "volume_mL": 20.0,
      "potential_V": 1.006
    }
  ]
}
```

</details>

## Phosphoric acid

![titration / phosphoric_acid](phosphoric_acid.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "width": 15,
  "scene": {
    "type": "acid_base",
    "analyte": {
      "species": "H3PO4",
      "concentration": 0.05,
      "volume": 20
    },
    "titrant": {
      "species": "NaOH",
      "concentration": 0.1
    },
    "show": {
      "derivative": true,
      "species": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "reaction": [
    "H3PO4 + OH^- -> H2PO4^- + H2O",
    "H2PO4^- + OH^- -> HPO4^2- + H2O",
    "HPO4^2- + OH^- -> PO4^3- + H2O"
  ],
  "initial_pH": 1.81,
  "equivalences": [
    {
      "volume_mL": 10.0,
      "pH": 4.73,
      "jump": true,
      "forms": "H2PO4^-"
    },
    {
      "volume_mL": 20.0,
      "pH": 9.63,
      "jump": true,
      "forms": "HPO4^2-"
    },
    {
      "volume_mL": 30.0,
      "pH": 12.1,
      "jump": false,
      "forms": "PO4^3-"
    }
  ],
  "pKa_used": {
    "H3PO4": [
      2.16,
      7.21,
      12.32
    ]
  },
  "half_equivalences": [
    {
      "volume_mL": 5.0,
      "pH": 2.35,
      "pKa": 2.16
    },
    {
      "volume_mL": 15.0,
      "pH": 7.21,
      "pKa": 7.21
    },
    {
      "volume_mL": 25.0,
      "pH": 11.78,
      "pKa": 12.32
    }
  ],
  "tangents": [
    {
      "volume_mL": 10.0,
      "pH": 4.74
    },
    {
      "volume_mL": 19.99,
      "pH": 9.59
    }
  ],
  "note": "no visible jump at 30 mL: the acid or the base is too weak or too dilute there"
}
```

</details>

## Strong acid indicators french

![titration / strong_acid_indicators_french](strong_acid_indicators_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "acid_base",
    "analyte": {
      "species": "HCl",
      "concentration": 0.1,
      "volume": 20
    },
    "titrant": {
      "species": "NaOH",
      "concentration": 0.1
    },
    "indicators": [
      "phenolphthalein",
      "bromothymol_blue",
      "methyl_orange"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "reaction": [
    "H3O^+ + OH^- -> 2 H2O"
  ],
  "initial_pH": 1.0,
  "equivalences": [
    {
      "volume_mL": 20.0,
      "pH": 7.0,
      "jump": true,
      "forms": "H2O"
    }
  ],
  "tangents": [
    {
      "volume_mL": 20.0,
      "pH": 6.78
    }
  ],
  "indicators": [
    {
      "name": "phénolphtaléine",
      "zone": [
        8.2,
        10.0
      ],
      "suitable": true,
      "equivalence_mL": 20.0,
      "holds_the_equivalence_pH": false
    },
    {
      "name": "bleu de bromothymol",
      "zone": [
        6.0,
        7.6
      ],
      "suitable": true,
      "equivalence_mL": 20.0,
      "holds_the_equivalence_pH": true
    },
    {
      "name": "hélianthine",
      "zone": [
        3.1,
        4.4
      ],
      "suitable": true,
      "equivalence_mL": 20.0,
      "holds_the_equivalence_pH": false
    }
  ]
}
```

</details>

## Three acids compared

![titration / three_acids_compared](three_acids_compared.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "acid_base",
    "analyte": {
      "species": "HCl",
      "concentration": 0.1,
      "volume": 20
    },
    "titrant": {
      "species": "NaOH",
      "concentration": 0.1
    },
    "others": [
      {
        "species": "CH3COOH"
      },
      {
        "species": "NH4Cl"
      }
    ],
    "show": {
      "equivalence": false
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "reaction": [
    "H3O^+ + OH^- -> 2 H2O"
  ],
  "initial_pH": 1.0,
  "equivalences": [
    {
      "volume_mL": 20.0,
      "pH": 7.0,
      "jump": true,
      "forms": "H2O"
    }
  ],
  "tangents": [
    {
      "volume_mL": 20.0,
      "pH": 6.78
    }
  ],
  "others": [
    {
      "species": "CH3COOH",
      "initial_pH": 2.88,
      "equivalence_mL": 20.0,
      "pH_at_equivalence": 8.73
    },
    {
      "species": "NH4Cl",
      "initial_pH": 5.12,
      "equivalence_mL": 20.0,
      "pH_at_equivalence": 10.97
    }
  ]
}
```

</details>

## Vinegar measured french

![titration / vinegar_measured_french](vinegar_measured_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "acid_base",
    "analyte": {
      "species": "CH3COOH",
      "volume": 10,
      "label": "vinaigre dilué"
    },
    "titrant": {
      "species": "NaOH",
      "concentration": 0.1
    },
    "measurements": [
      [
        0.0,
        2.83
      ],
      [
        1.0,
        3.7
      ],
      [
        2.0,
        4.03
      ],
      [
        4.0,
        4.42
      ],
      [
        6.0,
        4.71
      ],
      [
        8.0,
        4.98
      ],
      [
        10.0,
        5.31
      ],
      [
        11.0,
        5.55
      ],
      [
        12.0,
        5.94
      ],
      [
        12.5,
        6.38
      ],
      [
        13.0,
        10.94
      ],
      [
        13.5,
        11.47
      ],
      [
        14.0,
        11.7
      ],
      [
        15.0,
        11.94
      ],
      [
        17.0,
        12.19
      ],
      [
        20.0,
        12.38
      ]
    ],
    "show": {
      "tangents": true,
      "half_equivalence": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "equivalence": {
    "volume_mL": 12.76,
    "value": 8.711,
    "read_with": "parallel tangents"
  },
  "steepest_point_mL": 12.75,
  "pH_at_half_equivalence": 4.76,
  "computed": {
    "analyte_concentration_mol_L": 0.1276
  }
}
```

</details>

## Vinegar statement

![titration / vinegar_statement](vinegar_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": true,
  "unknown": [
    "C_A"
  ],
  "scene": {
    "type": "acid_base",
    "analyte": {
      "species": "CH3COOH",
      "volume": 10
    },
    "titrant": {
      "species": "NaOH",
      "concentration": 0.1
    },
    "measurements": [
      [
        0.0,
        2.83
      ],
      [
        1.0,
        3.7
      ],
      [
        2.0,
        4.03
      ],
      [
        4.0,
        4.42
      ],
      [
        6.0,
        4.71
      ],
      [
        8.0,
        4.98
      ],
      [
        10.0,
        5.31
      ],
      [
        11.0,
        5.55
      ],
      [
        12.0,
        5.94
      ],
      [
        12.5,
        6.38
      ],
      [
        13.0,
        10.94
      ],
      [
        13.5,
        11.47
      ],
      [
        14.0,
        11.7
      ],
      [
        15.0,
        11.94
      ],
      [
        17.0,
        12.19
      ],
      [
        20.0,
        12.38
      ]
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "equivalence": {
    "volume_mL": 12.76,
    "value": 8.711,
    "read_with": "parallel tangents"
  },
  "steepest_point_mL": 12.75,
  "pH_at_half_equivalence": 4.76,
  "computed": {
    "analyte_concentration_mol_L": 0.1276
  }
}
```

</details>

## Weak acid tangents

![titration / weak_acid_tangents](weak_acid_tangents.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "acid_base",
    "analyte": {
      "species": "CH3COOH",
      "concentration": 0.1,
      "volume": 10
    },
    "titrant": {
      "species": "NaOH",
      "concentration": 0.1
    },
    "show": {
      "tangents": true,
      "half_equivalence": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "reaction": [
    "CH3COOH + OH^- -> CH3COO^- + H2O"
  ],
  "initial_pH": 2.88,
  "equivalences": [
    {
      "volume_mL": 10.0,
      "pH": 8.73,
      "jump": true,
      "forms": "CH3COO^-"
    }
  ],
  "pKa_used": {
    "CH3COOH": [
      4.76
    ]
  },
  "half_equivalences": [
    {
      "volume_mL": 5.0,
      "pH": 4.76,
      "pKa": 4.76
    }
  ],
  "tangents": [
    {
      "volume_mL": 10.0,
      "pH": 8.69
    }
  ]
}
```

</details>
