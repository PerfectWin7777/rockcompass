# acid_base_diagram

Acid-base diagrams: predominance domains on a pH axis, distribution curves of the forms of a polyacid with the percentages at a pH, colours of an indicator, and a pKa scale with the gamma rule and the constant of the reaction.

[All the tools](../README.md) · [Guide of `acid_base_diagram`](../../../src/rockcompass/tools/acid_base_diagram/guide.md)

[Bromothymol blue french](#bromothymol-blue-french) · [Complete](#complete) · [Ethanoic acid domains](#ethanoic-acid-domains) · [Glycine distribution french](#glycine-distribution-french) · [Phosphoric distribution](#phosphoric-distribution) · [Phosphoric domains statement](#phosphoric-domains-statement) · [Pka scale french](#pka-scale-french) · [Pka scale gamma](#pka-scale-gamma) · [Three couples french](#three-couples-french)

## Bromothymol blue french

![acid_base_diagram / bromothymol_blue_french](bromothymol_blue_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "predominance",
    "acids": [
      {
        "forms": [
          "HIn",
          "In^-"
        ],
        "pKa": 7.0,
        "label": "indicateur"
      }
    ],
    "indicators": [
      "bromothymol_blue"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "acids": [
    {
      "forms": [
        "HIn",
        "In^-"
      ],
      "pKa": [
        7.0
      ],
      "domains": [
        {
          "form": "HIn",
          "from_pH": null,
          "to_pH": 7.0
        },
        {
          "form": "In^-",
          "from_pH": 7.0,
          "to_pH": null
        }
      ]
    }
  ]
}
```

</details>

## Complete

![acid_base_diagram / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "The three forms of glycine",
  "scene": {
    "type": "distribution",
    "acid": {
      "species": "glycine"
    },
    "pH": [
      3,
      9
    ],
    "ph_range": [
      0,
      14
    ],
    "x_step": 1,
    "y_step": 20,
    "crossings": true,
    "grid": true
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "curve_1": {
      "color": "red!80!black",
      "width": 1.8
    },
    "curve_2": {
      "color": "gray!80!black",
      "width": 1.8
    },
    "curve_3": {
      "color": "blue!75!black",
      "width": 1.8
    },
    "ph_lines": {
      "color": "orange!90!black",
      "line": "dashed"
    },
    "crossing_points": {
      "color": "black",
      "size": 1.3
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
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "forms": [
    "H3NCH2COOH^+",
    "H3NCH2COO",
    "H2NCH2COO^-"
  ],
  "pKa": [
    2.35,
    9.78
  ],
  "largest_percent": {
    "H3NCH2COO": 100.0
  },
  "at_pH": [
    {
      "pH": 3.0,
      "dominant": "H3NCH2COO",
      "percent": {
        "H3NCH2COOH^+": 18.3,
        "H3NCH2COO": 81.7,
        "H2NCH2COO^-": 1.36e-05
      }
    },
    {
      "pH": 9.0,
      "dominant": "H3NCH2COO",
      "percent": {
        "H3NCH2COOH^+": 1.92e-05,
        "H3NCH2COO": 85.8,
        "H2NCH2COO^-": 14.2
      }
    }
  ]
}
```

</details>

## Ethanoic acid domains

![acid_base_diagram / ethanoic_acid_domains](ethanoic_acid_domains.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "predominance",
    "acids": [
      "CH3COOH"
    ],
    "pH": [
      6.2
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "acids": [
    {
      "forms": [
        "CH3COOH",
        "CH3COO^-"
      ],
      "pKa": [
        4.76
      ],
      "domains": [
        {
          "form": "CH3COOH",
          "from_pH": null,
          "to_pH": 4.76
        },
        {
          "form": "CH3COO^-",
          "from_pH": 4.76,
          "to_pH": null
        }
      ],
      "at_pH": [
        {
          "pH": 6.2,
          "dominant": "CH3COO^-",
          "percent": {
            "CH3COOH": 3.5,
            "CH3COO^-": 96.5
          }
        }
      ]
    }
  ]
}
```

</details>

## Glycine distribution french

![acid_base_diagram / glycine_distribution_french](glycine_distribution_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "distribution",
    "acid": "glycine"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "forms": [
    "H3NCH2COOH^+",
    "H3NCH2COO",
    "H2NCH2COO^-"
  ],
  "pKa": [
    2.35,
    9.78
  ],
  "largest_percent": {
    "H3NCH2COO": 100.0
  }
}
```

</details>

## Phosphoric distribution

![acid_base_diagram / phosphoric_distribution](phosphoric_distribution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "distribution",
    "acid": "H3PO4",
    "pH": [
      7.4
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "forms": [
    "H3PO4",
    "H2PO4^-",
    "HPO4^2-",
    "PO4^3-"
  ],
  "pKa": [
    2.16,
    7.21,
    12.32
  ],
  "largest_percent": {
    "H2PO4^-": 99.4,
    "HPO4^2-": 99.4
  },
  "at_pH": [
    {
      "pH": 7.4,
      "dominant": "HPO4^2-",
      "percent": {
        "H3PO4": 0.000226,
        "H2PO4^-": 39.2,
        "HPO4^2-": 60.8,
        "PO4^3-": 0.000731
      }
    }
  ]
}
```

</details>

## Phosphoric domains statement

![acid_base_diagram / phosphoric_domains_statement](phosphoric_domains_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": true,
  "unknown": [
    "HPO4^2-"
  ],
  "scene": {
    "type": "predominance",
    "acids": [
      "H3PO4"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "acids": [
    {
      "forms": [
        "H3PO4",
        "H2PO4^-",
        "HPO4^2-",
        "PO4^3-"
      ],
      "pKa": [
        2.16,
        7.21,
        12.32
      ],
      "domains": [
        {
          "form": "H3PO4",
          "from_pH": null,
          "to_pH": 2.16
        },
        {
          "form": "H2PO4^-",
          "from_pH": 2.16,
          "to_pH": 7.21
        },
        {
          "form": "HPO4^2-",
          "from_pH": 7.21,
          "to_pH": 12.32
        },
        {
          "form": "PO4^3-",
          "from_pH": 12.32,
          "to_pH": null
        }
      ]
    }
  ]
}
```

</details>

## Pka scale french

![acid_base_diagram / pka_scale_french](pka_scale_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "pka_scale",
    "couples": [
      "CH3COOH",
      "HCOOH",
      "C6H5COOH",
      "NH3",
      "CH3NH2",
      "HCN"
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
      "acid": "H3O^+",
      "base": "H2O",
      "pKa": 0.0
    },
    {
      "acid": "HCOOH",
      "base": "HCOO^-",
      "pKa": 3.75
    },
    {
      "acid": "C6H5COOH",
      "base": "C6H5COO^-",
      "pKa": 4.2
    },
    {
      "acid": "CH3COOH",
      "base": "CH3COO^-",
      "pKa": 4.76
    },
    {
      "acid": "HCN",
      "base": "CN^-",
      "pKa": 9.21
    },
    {
      "acid": "NH4^+",
      "base": "NH3",
      "pKa": 9.25
    },
    {
      "acid": "CH3NH3^+",
      "base": "CH3NH2",
      "pKa": 10.66
    },
    {
      "acid": "H2O",
      "base": "HO^-",
      "pKa": 14.0
    }
  ]
}
```

</details>

## Pka scale gamma

![acid_base_diagram / pka_scale_gamma](pka_scale_gamma.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "pka_scale",
    "couples": [
      "CH3COOH",
      "NH3",
      "HF",
      "HClO"
    ],
    "acid": "CH3COOH",
    "base": "NH3"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "couples": [
    {
      "acid": "H3O^+",
      "base": "H2O",
      "pKa": 0.0
    },
    {
      "acid": "HF",
      "base": "F^-",
      "pKa": 3.2
    },
    {
      "acid": "CH3COOH",
      "base": "CH3COO^-",
      "pKa": 4.76
    },
    {
      "acid": "HClO",
      "base": "ClO^-",
      "pKa": 7.4
    },
    {
      "acid": "NH4^+",
      "base": "NH3",
      "pKa": 9.25
    },
    {
      "acid": "H2O",
      "base": "HO^-",
      "pKa": 14.0
    }
  ],
  "reaction": {
    "equation": "CH3COOH + NH3 <=> CH3COO^- + NH4^+",
    "K": 30900.0,
    "log10_K": 4.49,
    "favoured": true
  }
}
```

</details>

## Three couples french

![acid_base_diagram / three_couples_french](three_couples_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "predominance",
    "acids": [
      {
        "species": "CH3COOH",
        "label": "acide éthanoïque"
      },
      {
        "species": "NH3",
        "label": "ammoniac"
      },
      {
        "species": "H2CO3",
        "label": "dioxyde de carbone"
      }
    ],
    "transition": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "acids": [
    {
      "forms": [
        "CH3COOH",
        "CH3COO^-"
      ],
      "pKa": [
        4.76
      ],
      "domains": [
        {
          "form": "CH3COOH",
          "from_pH": null,
          "to_pH": 4.76
        },
        {
          "form": "CH3COO^-",
          "from_pH": 4.76,
          "to_pH": null
        }
      ]
    },
    {
      "forms": [
        "NH4^+",
        "NH3"
      ],
      "pKa": [
        9.25
      ],
      "domains": [
        {
          "form": "NH4^+",
          "from_pH": null,
          "to_pH": 9.25
        },
        {
          "form": "NH3",
          "from_pH": 9.25,
          "to_pH": null
        }
      ]
    },
    {
      "forms": [
        "H2CO3",
        "HCO3^-",
        "CO3^2-"
      ],
      "pKa": [
        6.35,
        10.33
      ],
      "domains": [
        {
          "form": "H2CO3",
          "from_pH": null,
          "to_pH": 6.35
        },
        {
          "form": "HCO3^-",
          "from_pH": 6.35,
          "to_pH": 10.33
        },
        {
          "form": "CO3^2-",
          "from_pH": 10.33,
          "to_pH": null
        }
      ]
    }
  ]
}
```

</details>
