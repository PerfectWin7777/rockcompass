# chemistry

Chemistry: molecules drawn from SMILES (skeletal, condensed or developed formulas, laid out by RockCompass), chemical equations checked and balanced, and reaction schemes with conditions, with formulas, molar masses and functional groups computed.

[All the tools](../README.md) · [Guide of `chemistry`](../../../src/rockcompass/tools/chemistry/guide.md)

[Aromatic circles](#aromatic-circles) · [Chemfig passthrough](#chemfig-passthrough) · [Combustion balanced](#combustion-balanced) · [Complete](#complete) · [Condensed formulas](#condensed-formulas) · [Developed formulas](#developed-formulas) · [Drugs](#drugs) · [Equilibrium](#equilibrium) · [Esterification](#esterification) · [Functional groups](#functional-groups) · [Ions and salts](#ions-and-salts) · [Redox permanganate](#redox-permanganate) · [Two step synthesis](#two-step-synthesis)

## Aromatic circles

![chemistry / aromatic_circles](aromatic_circles.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "aromatic": "circle",
    "columns": 4
  },
  "scene": {
    "type": "molecules",
    "molecules": [
      {
        "smiles": "c1ccccc1",
        "label": "benzene"
      },
      {
        "smiles": "Cc1ccccc1",
        "label": "toluene"
      },
      {
        "smiles": "c1ccc2ccccc2c1",
        "label": "naphthalene"
      },
      {
        "smiles": "c1ccncc1",
        "label": "pyridine"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "molecules",
  "molecules": [
    {
      "label": "benzene",
      "smiles": "c1ccccc1",
      "formula": "C6H6",
      "molar_mass": 78.114,
      "atoms": {
        "C": 6,
        "H": 6
      },
      "rings": 1,
      "aromatic_rings": 1,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 4,
      "charge": 0,
      "functional_groups": [
        "aromatic ring"
      ]
    },
    {
      "label": "toluene",
      "smiles": "Cc1ccccc1",
      "formula": "C7H8",
      "molar_mass": 92.141,
      "atoms": {
        "C": 7,
        "H": 8
      },
      "rings": 1,
      "aromatic_rings": 1,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 4,
      "charge": 0,
      "functional_groups": [
        "aromatic ring"
      ]
    },
    {
      "label": "naphthalene",
      "smiles": "c1ccc2ccccc2c1",
      "formula": "C10H8",
      "molar_mass": 128.174,
      "atoms": {
        "C": 10,
        "H": 8
      },
      "rings": 2,
      "aromatic_rings": 2,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 7,
      "charge": 0,
      "functional_groups": [
        "aromatic ring"
      ]
    },
    {
      "label": "pyridine",
      "smiles": "c1ccncc1",
      "formula": "C5H5N",
      "molar_mass": 79.102,
      "atoms": {
        "C": 5,
        "H": 5,
        "N": 1
      },
      "rings": 1,
      "aromatic_rings": 1,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 4,
      "charge": 0,
      "functional_groups": [
        "aromatic ring"
      ]
    }
  ]
}
```

</details>

## Chemfig passthrough

![chemistry / chemfig_passthrough](chemfig_passthrough.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "molecules",
    "molecules": [
      {
        "chemfig": "*6(-=-(-OH)=-=)",
        "label": "phenol (chemfig code)"
      },
      {
        "smiles": "Oc1ccccc1",
        "label": "phenol (SMILES)"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "molecules",
  "molecules": [
    {
      "label": "phenol (chemfig code)",
      "source": "chemfig"
    },
    {
      "label": "phenol (SMILES)",
      "smiles": "Oc1ccccc1",
      "formula": "C6H6O",
      "molar_mass": 94.113,
      "atoms": {
        "C": 6,
        "H": 6,
        "O": 1
      },
      "rings": 1,
      "aromatic_rings": 1,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 4,
      "charge": 0,
      "functional_groups": [
        "phenol",
        "aromatic ring"
      ]
    }
  ]
}
```

</details>

## Combustion balanced

![chemistry / combustion_balanced](combustion_balanced.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "equation",
    "equation": "C3H8(g) + O2(g) -> CO2(g) + H2O(l)",
    "balance": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "equation",
  "species": [
    {
      "species": "C3H8",
      "charge": 0,
      "formula": "C3H8",
      "molar_mass": 44.097,
      "state": "g",
      "coefficient": 1
    },
    {
      "species": "O2",
      "charge": 0,
      "formula": "O2",
      "molar_mass": 31.998,
      "state": "g",
      "coefficient": 5
    },
    {
      "species": "CO2",
      "charge": 0,
      "formula": "CO2",
      "molar_mass": 44.009,
      "state": "g",
      "coefficient": 3
    },
    {
      "species": "H2O",
      "charge": 0,
      "formula": "H2O",
      "molar_mass": 18.015,
      "state": "l",
      "coefficient": 4
    }
  ],
  "atoms": {
    "C": {
      "left": 3,
      "right": 3
    },
    "H": {
      "left": 8,
      "right": 8
    },
    "O": {
      "left": 10,
      "right": 10
    }
  },
  "charge": {
    "left": 0,
    "right": 0
  },
  "balanced": true,
  "unbalanced_elements": [],
  "coefficients": [
    1,
    5,
    3,
    4
  ],
  "mass": {
    "reactants": 204.087,
    "products": 204.087
  }
}
```

</details>

## Complete

![chemistry / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "display": "skeletal",
    "aromatic": "kekule",
    "columns": 4,
    "show_formula": false
  },
  "scene": {
    "type": "reaction",
    "stages": [
      [
        {
          "smiles": "CC(=O)O",
          "label": "ethanoic acid",
          "rotate": 0,
          "flip": false
        },
        {
          "smiles": "CCO",
          "label": "ethanol",
          "rotate": 0,
          "flip": false
        }
      ],
      [
        {
          "smiles": "CC(=O)OCC",
          "label": "ethyl ethanoate",
          "rotate": 0,
          "flip": false
        },
        {
          "formula": "H2O",
          "label": "water",
          "rotate": 0,
          "flip": false
        }
      ]
    ],
    "arrows": [
      {
        "kind": "<=>",
        "above": "H2SO4",
        "below": "heat",
        "length": 1.8
      }
    ],
    "check_balance": true
  },
  "style": {
    "bonds": {
      "width": 1
    },
    "O": {
      "color": "red!80!black"
    },
    "ethanoic_acid": {
      "color": "blue!70!black"
    },
    "arrow_1": {
      "color": "gray!50!black",
      "width": 1.2
    },
    "conditions": {
      "color": "violet",
      "size": 8
    },
    "plus": {
      "size": 14
    },
    "captions": {
      "italic": true
    },
    "name_ethyl_ethanoate": {
      "bold": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "reaction",
  "stages": [
    [
      {
        "label": "ethanoic acid",
        "smiles": "CC(=O)O",
        "formula": "C2H4O2",
        "molar_mass": 60.052,
        "atoms": {
          "C": 2,
          "H": 4,
          "O": 2
        },
        "rings": 0,
        "aromatic_rings": 0,
        "double_bonds": 1,
        "triple_bonds": 0,
        "unsaturation": 1,
        "charge": 0,
        "functional_groups": [
          "carboxylic acid"
        ]
      },
      {
        "label": "ethanol",
        "smiles": "CCO",
        "formula": "C2H6O",
        "molar_mass": 46.069,
        "atoms": {
          "C": 2,
          "H": 6,
          "O": 1
        },
        "rings": 0,
        "aromatic_rings": 0,
        "double_bonds": 0,
        "triple_bonds": 0,
        "unsaturation": 0,
        "charge": 0,
        "functional_groups": [
          "alcohol"
        ]
      }
    ],
    [
      {
        "label": "ethyl ethanoate",
        "smiles": "CC(=O)OCC",
        "formula": "C4H8O2",
        "molar_mass": 88.106,
        "atoms": {
          "C": 4,
          "H": 8,
          "O": 2
        },
        "rings": 0,
        "aromatic_rings": 0,
        "double_bonds": 1,
        "triple_bonds": 0,
        "unsaturation": 1,
        "charge": 0,
        "functional_groups": [
          "ester"
        ]
      },
      {
        "label": "water",
        "formula": "H2O",
        "molar_mass": 18.015,
        "charge": 0
      }
    ]
  ],
  "arrows": [
    "<=>"
  ],
  "balance": {
    "atoms": {
      "C": {
        "left": 4,
        "right": 4
      },
      "H": {
        "left": 10,
        "right": 10
      },
      "O": {
        "left": 3,
        "right": 3
      }
    },
    "charge": {
      "left": 0,
      "right": 0
    },
    "balanced": true,
    "unbalanced_elements": []
  }
}
```

</details>

## Condensed formulas

![chemistry / condensed_formulas](condensed_formulas.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "display": "condensed",
    "columns": 2
  },
  "scene": {
    "type": "molecules",
    "molecules": [
      {
        "smiles": "CCCO",
        "label": "propan-1-ol"
      },
      {
        "smiles": "CC(C)CO",
        "label": "2-methylpropan-1-ol"
      },
      {
        "smiles": "CC(C)(C)O",
        "label": "2-methylpropan-2-ol"
      },
      {
        "smiles": "CCC(=O)OC",
        "label": "methyl propanoate"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "molecules",
  "molecules": [
    {
      "label": "propan-1-ol",
      "smiles": "CCCO",
      "formula": "C3H8O",
      "molar_mass": 60.096,
      "atoms": {
        "C": 3,
        "H": 8,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "alcohol"
      ]
    },
    {
      "label": "2-methylpropan-1-ol",
      "smiles": "CC(C)CO",
      "formula": "C4H10O",
      "molar_mass": 74.123,
      "atoms": {
        "C": 4,
        "H": 10,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "alcohol"
      ]
    },
    {
      "label": "2-methylpropan-2-ol",
      "smiles": "CC(C)(C)O",
      "formula": "C4H10O",
      "molar_mass": 74.123,
      "atoms": {
        "C": 4,
        "H": 10,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "alcohol"
      ]
    },
    {
      "label": "methyl propanoate",
      "smiles": "CCC(=O)OC",
      "formula": "C4H8O2",
      "molar_mass": 88.106,
      "atoms": {
        "C": 4,
        "H": 8,
        "O": 2
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "ester"
      ]
    }
  ]
}
```

</details>

## Developed formulas

![chemistry / developed_formulas](developed_formulas.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "display": "developed",
    "columns": 3
  },
  "scene": {
    "type": "molecules",
    "molecules": [
      {
        "smiles": "CC",
        "label": "ethane"
      },
      {
        "smiles": "C=C",
        "label": "ethene"
      },
      {
        "smiles": "C#C",
        "label": "ethyne"
      },
      {
        "smiles": "CO",
        "label": "methanol"
      },
      {
        "smiles": "C=O",
        "label": "methanal"
      },
      {
        "smiles": "CN",
        "label": "methylamine"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "molecules",
  "molecules": [
    {
      "label": "ethane",
      "smiles": "CC",
      "formula": "C2H6",
      "molar_mass": 30.07,
      "atoms": {
        "C": 2,
        "H": 6
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": []
    },
    {
      "label": "ethene",
      "smiles": "C=C",
      "formula": "C2H4",
      "molar_mass": 28.054,
      "atoms": {
        "C": 2,
        "H": 4
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "alkene"
      ]
    },
    {
      "label": "ethyne",
      "smiles": "C#C",
      "formula": "C2H2",
      "molar_mass": 26.038,
      "atoms": {
        "C": 2,
        "H": 2
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 1,
      "unsaturation": 2,
      "charge": 0,
      "functional_groups": [
        "alkyne"
      ]
    },
    {
      "label": "methanol",
      "smiles": "CO",
      "formula": "CH4O",
      "molar_mass": 32.042,
      "atoms": {
        "C": 1,
        "H": 4,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "alcohol"
      ]
    },
    {
      "label": "methanal",
      "smiles": "C=O",
      "formula": "CH2O",
      "molar_mass": 30.026,
      "atoms": {
        "C": 1,
        "H": 2,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "aldehyde"
      ]
    },
    {
      "label": "methylamine",
      "smiles": "CN",
      "formula": "CH5N",
      "molar_mass": 31.058,
      "atoms": {
        "C": 1,
        "H": 5,
        "N": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "primary amine"
      ]
    }
  ]
}
```

</details>

## Drugs

![chemistry / drugs](drugs.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "columns": 3
  },
  "scene": {
    "type": "molecules",
    "molecules": [
      {
        "smiles": "CC(=O)Oc1ccccc1C(=O)O",
        "label": "aspirin"
      },
      {
        "smiles": "CC(=O)Nc1ccc(O)cc1",
        "label": "paracetamol"
      },
      {
        "smiles": "CN1C=NC2=C1C(=O)N(C(=O)N2C)C",
        "label": "caffeine"
      },
      {
        "smiles": "CC(C)Cc1ccc(cc1)C(C)C(=O)O",
        "label": "ibuprofen"
      },
      {
        "smiles": "CC12CCC3C(CCC4=CC(=O)CCC34C)C1CCC2O",
        "label": "testosterone"
      },
      {
        "smiles": "OC1C(O)C(O)C(CO)OC1O",
        "label": "glucose (ring form)"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "molecules",
  "molecules": [
    {
      "label": "aspirin",
      "smiles": "CC(=O)Oc1ccccc1C(=O)O",
      "formula": "C9H8O4",
      "molar_mass": 180.159,
      "atoms": {
        "C": 9,
        "H": 8,
        "O": 4
      },
      "rings": 1,
      "aromatic_rings": 1,
      "double_bonds": 2,
      "triple_bonds": 0,
      "unsaturation": 6,
      "charge": 0,
      "functional_groups": [
        "carboxylic acid",
        "ester",
        "aromatic ring"
      ]
    },
    {
      "label": "paracetamol",
      "smiles": "CC(=O)Nc1ccc(O)cc1",
      "formula": "C8H9NO2",
      "molar_mass": 151.165,
      "atoms": {
        "C": 8,
        "H": 9,
        "N": 1,
        "O": 2
      },
      "rings": 1,
      "aromatic_rings": 1,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 5,
      "charge": 0,
      "functional_groups": [
        "amide",
        "phenol",
        "aromatic ring"
      ]
    },
    {
      "label": "caffeine",
      "smiles": "CN1C=NC2=C1C(=O)N(C(=O)N2C)C",
      "formula": "C8H10N4O2",
      "molar_mass": 194.194,
      "atoms": {
        "C": 8,
        "H": 10,
        "N": 4,
        "O": 2
      },
      "rings": 2,
      "aromatic_rings": 0,
      "double_bonds": 4,
      "triple_bonds": 0,
      "unsaturation": 6,
      "charge": 0,
      "functional_groups": [
        "amide",
        "tertiary amine",
        "imine",
        "alkene"
      ]
    },
    {
      "label": "ibuprofen",
      "smiles": "CC(C)Cc1ccc(cc1)C(C)C(=O)O",
      "formula": "C13H18O2",
      "molar_mass": 206.285,
      "atoms": {
        "C": 13,
        "H": 18,
        "O": 2
      },
      "rings": 1,
      "aromatic_rings": 1,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 5,
      "charge": 0,
      "functional_groups": [
        "carboxylic acid",
        "aromatic ring"
      ]
    },
    {
      "label": "testosterone",
      "smiles": "CC12CCC3C(CCC4=CC(=O)CCC34C)C1CCC2O",
      "formula": "C19H28O2",
      "molar_mass": 288.431,
      "atoms": {
        "C": 19,
        "H": 28,
        "O": 2
      },
      "rings": 4,
      "aromatic_rings": 0,
      "double_bonds": 2,
      "triple_bonds": 0,
      "unsaturation": 6,
      "charge": 0,
      "functional_groups": [
        "ketone",
        "alcohol",
        "alkene"
      ]
    },
    {
      "label": "glucose (ring form)",
      "smiles": "OC1C(O)C(O)C(CO)OC1O",
      "formula": "C6H12O6",
      "molar_mass": 180.156,
      "atoms": {
        "C": 6,
        "H": 12,
        "O": 6
      },
      "rings": 1,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "alcohol",
        "ether"
      ]
    }
  ]
}
```

</details>

## Equilibrium

![chemistry / equilibrium](equilibrium.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "equation",
    "equation": "N2(g) + 3 H2(g) <=>[Fe][450 °C, 200 bar] 2 NH3(g)"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "equation",
  "species": [
    {
      "species": "N2",
      "charge": 0,
      "formula": "N2",
      "molar_mass": 28.014,
      "state": "g",
      "coefficient": 1
    },
    {
      "species": "H2",
      "charge": 0,
      "formula": "H2",
      "molar_mass": 2.016,
      "state": "g",
      "coefficient": 3
    },
    {
      "species": "NH3",
      "charge": 0,
      "formula": "H3N",
      "molar_mass": 17.031,
      "state": "g",
      "coefficient": 2
    }
  ],
  "atoms": {
    "H": {
      "left": 6,
      "right": 6
    },
    "N": {
      "left": 2,
      "right": 2
    }
  },
  "charge": {
    "left": 0,
    "right": 0
  },
  "balanced": true,
  "unbalanced_elements": [],
  "mass": {
    "reactants": 34.062,
    "products": 34.062
  }
}
```

</details>

## Esterification

![chemistry / esterification](esterification.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "reaction",
    "stages": [
      [
        {
          "smiles": "CC(=O)O",
          "label": "ethanoic acid"
        },
        {
          "smiles": "CCO",
          "label": "ethanol"
        }
      ],
      [
        {
          "smiles": "CC(=O)OCC",
          "label": "ethyl ethanoate"
        },
        {
          "formula": "H2O",
          "label": "water"
        }
      ]
    ],
    "arrows": [
      {
        "kind": "<=>",
        "above": "H2SO4",
        "below": "heat"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "reaction",
  "stages": [
    [
      {
        "label": "ethanoic acid",
        "smiles": "CC(=O)O",
        "formula": "C2H4O2",
        "molar_mass": 60.052,
        "atoms": {
          "C": 2,
          "H": 4,
          "O": 2
        },
        "rings": 0,
        "aromatic_rings": 0,
        "double_bonds": 1,
        "triple_bonds": 0,
        "unsaturation": 1,
        "charge": 0,
        "functional_groups": [
          "carboxylic acid"
        ]
      },
      {
        "label": "ethanol",
        "smiles": "CCO",
        "formula": "C2H6O",
        "molar_mass": 46.069,
        "atoms": {
          "C": 2,
          "H": 6,
          "O": 1
        },
        "rings": 0,
        "aromatic_rings": 0,
        "double_bonds": 0,
        "triple_bonds": 0,
        "unsaturation": 0,
        "charge": 0,
        "functional_groups": [
          "alcohol"
        ]
      }
    ],
    [
      {
        "label": "ethyl ethanoate",
        "smiles": "CC(=O)OCC",
        "formula": "C4H8O2",
        "molar_mass": 88.106,
        "atoms": {
          "C": 4,
          "H": 8,
          "O": 2
        },
        "rings": 0,
        "aromatic_rings": 0,
        "double_bonds": 1,
        "triple_bonds": 0,
        "unsaturation": 1,
        "charge": 0,
        "functional_groups": [
          "ester"
        ]
      },
      {
        "label": "water",
        "formula": "H2O",
        "molar_mass": 18.015,
        "charge": 0
      }
    ]
  ],
  "arrows": [
    "<=>"
  ],
  "balance": {
    "atoms": {
      "C": {
        "left": 4,
        "right": 4
      },
      "H": {
        "left": 10,
        "right": 10
      },
      "O": {
        "left": 3,
        "right": 3
      }
    },
    "charge": {
      "left": 0,
      "right": 0
    },
    "balanced": true,
    "unbalanced_elements": []
  }
}
```

</details>

## Functional groups

![chemistry / functional_groups](functional_groups.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "columns": 4,
    "show_formula": true
  },
  "scene": {
    "type": "molecules",
    "molecules": [
      {
        "smiles": "CCO",
        "label": "ethanol"
      },
      {
        "smiles": "CC=O",
        "label": "ethanal"
      },
      {
        "smiles": "CC(C)=O",
        "label": "propanone"
      },
      {
        "smiles": "CC(=O)O",
        "label": "ethanoic acid"
      },
      {
        "smiles": "CC(=O)OCC",
        "label": "ethyl ethanoate"
      },
      {
        "smiles": "CC(N)=O",
        "label": "ethanamide"
      },
      {
        "smiles": "CCN",
        "label": "ethanamine"
      },
      {
        "smiles": "CCOCC",
        "label": "ethoxyethane"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "molecules",
  "molecules": [
    {
      "label": "ethanol",
      "smiles": "CCO",
      "formula": "C2H6O",
      "molar_mass": 46.069,
      "atoms": {
        "C": 2,
        "H": 6,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "alcohol"
      ]
    },
    {
      "label": "ethanal",
      "smiles": "CC=O",
      "formula": "C2H4O",
      "molar_mass": 44.053,
      "atoms": {
        "C": 2,
        "H": 4,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "aldehyde"
      ]
    },
    {
      "label": "propanone",
      "smiles": "CC(C)=O",
      "formula": "C3H6O",
      "molar_mass": 58.08,
      "atoms": {
        "C": 3,
        "H": 6,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "ketone"
      ]
    },
    {
      "label": "ethanoic acid",
      "smiles": "CC(=O)O",
      "formula": "C2H4O2",
      "molar_mass": 60.052,
      "atoms": {
        "C": 2,
        "H": 4,
        "O": 2
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "carboxylic acid"
      ]
    },
    {
      "label": "ethyl ethanoate",
      "smiles": "CC(=O)OCC",
      "formula": "C4H8O2",
      "molar_mass": 88.106,
      "atoms": {
        "C": 4,
        "H": 8,
        "O": 2
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "ester"
      ]
    },
    {
      "label": "ethanamide",
      "smiles": "CC(N)=O",
      "formula": "C2H5NO",
      "molar_mass": 59.068,
      "atoms": {
        "C": 2,
        "H": 5,
        "N": 1,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "amide"
      ]
    },
    {
      "label": "ethanamine",
      "smiles": "CCN",
      "formula": "C2H7N",
      "molar_mass": 45.085,
      "atoms": {
        "C": 2,
        "H": 7,
        "N": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "primary amine"
      ]
    },
    {
      "label": "ethoxyethane",
      "smiles": "CCOCC",
      "formula": "C4H10O",
      "molar_mass": 74.123,
      "atoms": {
        "C": 4,
        "H": 10,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "ether"
      ]
    }
  ]
}
```

</details>

## Ions and salts

![chemistry / ions_and_salts](ions_and_salts.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "columns": 4
  },
  "scene": {
    "type": "molecules",
    "molecules": [
      {
        "smiles": "[NH4+]",
        "label": "ammonium"
      },
      {
        "smiles": "CC(=O)[O-].[Na+]",
        "label": "sodium ethanoate"
      },
      {
        "smiles": "C[N+](=O)[O-]",
        "label": "nitromethane"
      },
      {
        "formula": "SO4^2-",
        "label": "sulfate ion"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "molecules",
  "molecules": [
    {
      "label": "ammonium",
      "smiles": "[NH4+]",
      "formula": "H4N",
      "molar_mass": 18.039,
      "atoms": {
        "H": 4,
        "N": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 1,
      "functional_groups": []
    },
    {
      "label": "sodium ethanoate",
      "smiles": "CC(=O)[O-].[Na+]",
      "formula": "C2H3NaO2",
      "molar_mass": 82.034,
      "atoms": {
        "C": 2,
        "H": 3,
        "Na": 1,
        "O": 2
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "carboxylate"
      ]
    },
    {
      "label": "nitromethane",
      "smiles": "C[N+](=O)[O-]",
      "formula": "CH3NO2",
      "molar_mass": 61.04,
      "atoms": {
        "C": 1,
        "H": 3,
        "N": 1,
        "O": 2
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "nitro"
      ]
    },
    {
      "label": "sulfate ion",
      "formula": "O4S",
      "molar_mass": 96.056,
      "charge": -2
    }
  ]
}
```

</details>

## Redox permanganate

![chemistry / redox_permanganate](redox_permanganate.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "equation",
    "equation": "MnO4^- + Fe^2+ + H^+ -> Mn^2+ + Fe^3+ + H2O",
    "balance": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "equation",
  "species": [
    {
      "species": "MnO4^-",
      "charge": -1,
      "formula": "MnO4",
      "molar_mass": 118.934,
      "coefficient": 1
    },
    {
      "species": "Fe^2+",
      "charge": 2,
      "formula": "Fe",
      "molar_mass": 55.845,
      "coefficient": 5
    },
    {
      "species": "H^+",
      "charge": 1,
      "formula": "H",
      "molar_mass": 1.008,
      "coefficient": 8
    },
    {
      "species": "Mn^2+",
      "charge": 2,
      "formula": "Mn",
      "molar_mass": 54.938,
      "coefficient": 1
    },
    {
      "species": "Fe^3+",
      "charge": 3,
      "formula": "Fe",
      "molar_mass": 55.845,
      "coefficient": 5
    },
    {
      "species": "H2O",
      "charge": 0,
      "formula": "H2O",
      "molar_mass": 18.015,
      "coefficient": 4
    }
  ],
  "atoms": {
    "Fe": {
      "left": 5,
      "right": 5
    },
    "H": {
      "left": 8,
      "right": 8
    },
    "Mn": {
      "left": 1,
      "right": 1
    },
    "O": {
      "left": 4,
      "right": 4
    }
  },
  "charge": {
    "left": 17,
    "right": 17
  },
  "balanced": true,
  "unbalanced_elements": [],
  "coefficients": [
    1,
    5,
    8,
    1,
    5,
    4
  ],
  "mass": {
    "reactants": 406.223,
    "products": 406.223
  }
}
```

</details>

## Two step synthesis

![chemistry / two_step_synthesis](two_step_synthesis.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "reaction",
    "stages": [
      [
        {
          "smiles": "c1ccccc1",
          "label": "benzene"
        }
      ],
      [
        {
          "smiles": "[O-][N+](=O)c1ccccc1",
          "label": "nitrobenzene"
        }
      ],
      [
        {
          "smiles": "Nc1ccccc1",
          "label": "aniline"
        }
      ]
    ],
    "arrows": [
      {
        "kind": "->",
        "above": "HNO3",
        "below": "H2SO4, 50 °C"
      },
      {
        "kind": "->",
        "above": "Sn, HCl",
        "below": "then NaOH"
      }
    ],
    "check_balance": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "reaction",
  "stages": [
    [
      {
        "label": "benzene",
        "smiles": "c1ccccc1",
        "formula": "C6H6",
        "molar_mass": 78.114,
        "atoms": {
          "C": 6,
          "H": 6
        },
        "rings": 1,
        "aromatic_rings": 1,
        "double_bonds": 0,
        "triple_bonds": 0,
        "unsaturation": 4,
        "charge": 0,
        "functional_groups": [
          "aromatic ring"
        ]
      }
    ],
    [
      {
        "label": "nitrobenzene",
        "smiles": "[O-][N+](=O)c1ccccc1",
        "formula": "C6H5NO2",
        "molar_mass": 123.111,
        "atoms": {
          "C": 6,
          "H": 5,
          "N": 1,
          "O": 2
        },
        "rings": 1,
        "aromatic_rings": 1,
        "double_bonds": 1,
        "triple_bonds": 0,
        "unsaturation": 5,
        "charge": 0,
        "functional_groups": [
          "nitro",
          "aromatic ring"
        ]
      }
    ],
    [
      {
        "label": "aniline",
        "smiles": "Nc1ccccc1",
        "formula": "C6H7N",
        "molar_mass": 93.129,
        "atoms": {
          "C": 6,
          "H": 7,
          "N": 1
        },
        "rings": 1,
        "aromatic_rings": 1,
        "double_bonds": 0,
        "triple_bonds": 0,
        "unsaturation": 4,
        "charge": 0,
        "functional_groups": [
          "primary amine",
          "aromatic ring"
        ]
      }
    ]
  ],
  "arrows": [
    "->",
    "->"
  ]
}
```

</details>
