# punnett_square

Punnett squares of genetic crosses: gametes, offspring, genotypic and phenotypic ratios, with dominance, incomplete dominance, codominance, multiple alleles and X-linked genes

[All the tools](../README.md) · [Guide of `punnett_square`](../../../src/rockcompass/tools/punnett_square/guide.md)

[Abo blood groups](#abo-blood-groups) · [Complete](#complete) · [Dihybrid peas](#dihybrid-peas) · [Dihybrid statement](#dihybrid-statement) · [Drosophila eye colour](#drosophila-eye-colour) · [Haemophilia carrier](#haemophilia-carrier) · [Monohybrid cross](#monohybrid-cross) · [Snapdragon incomplete dominance](#snapdragon-incomplete-dominance) · [Testcross](#testcross)

## Abo blood groups

![punnett_square / abo_blood_groups](abo_blood_groups.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "ABO blood groups: multiple alleles and codominance",
  "parents": [
    [
      [
        "IA",
        "i"
      ]
    ],
    [
      [
        "IB",
        "i"
      ]
    ]
  ],
  "parent_labels": [
    "Mother",
    "Father"
  ],
  "genes": [
    {
      "symbol": "I",
      "name": "blood group",
      "alleles": [
        "IA",
        "IB",
        "i"
      ],
      "codominant": [
        [
          "IA",
          "IB"
        ]
      ],
      "phenotypes": {
        "IA": "A",
        "IB": "B",
        "i": "O"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Mother",
      "genotype": "IAi",
      "sex": null,
      "phenotype": "A"
    },
    {
      "label": "Father",
      "genotype": "IBi",
      "sex": null,
      "phenotype": "B"
    }
  ],
  "genes": [
    {
      "key": "I",
      "x_linked": false,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "IA",
        "frequency": "1/2"
      },
      {
        "gamete": "i",
        "frequency": "1/2"
      }
    ],
    [
      {
        "gamete": "IB",
        "frequency": "1/2"
      },
      {
        "gamete": "i",
        "frequency": "1/2"
      }
    ]
  ],
  "square_size": [
    2,
    2
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "IAIB",
      "phenotype": "AB",
      "probability": "1/4"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "IAi",
      "phenotype": "A",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "IBi",
      "phenotype": "B",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "ii",
      "phenotype": "O",
      "probability": "1/4"
    }
  ],
  "genotypes": [
    {
      "genotype": "IAIB",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "IAi",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "IBi",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "ii",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "AB",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "A",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "B",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "O",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:1:1:1",
  "phenotypic_ratio": "1:1:1:1"
}
```

</details>

## Complete

![punnett_square / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Dihybrid cross of peas (Mendel)",
  "parents": [
    "RrYy",
    "RrYy"
  ],
  "genes": [
    {
      "symbol": "R",
      "name": "seed shape",
      "mode": "complete",
      "dominant": "round",
      "recessive": "wrinkled"
    },
    {
      "symbol": "Y",
      "name": "seed colour",
      "dominant": "yellow",
      "recessive": "green"
    }
  ],
  "merge_gametes": true,
  "statement": false,
  "show": {
    "gametes": true,
    "phenotypes": true,
    "colors": true,
    "ratios": true,
    "probabilities": false
  },
  "style": {
    "round_yellow": {
      "fill": "yellow!45"
    },
    "round_green": {
      "fill": "green!30"
    },
    "wrinkled_yellow": {
      "fill": "orange!30"
    },
    "wrinkled_green": {
      "fill": "teal!30"
    },
    "genotypes": {
      "bold": true
    },
    "phenotypes": {
      "size": 7,
      "italic": true,
      "color": "black"
    },
    "gametes": {
      "color": "blue!80!black"
    },
    "frame": {
      "width": 1.6
    },
    "grid": {
      "color": "gray"
    },
    "title": {
      "size": 12
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Parent 1",
      "genotype": "RrYy",
      "sex": null,
      "phenotype": "round, yellow"
    },
    {
      "label": "Parent 2",
      "genotype": "RrYy",
      "sex": null,
      "phenotype": "round, yellow"
    }
  ],
  "genes": [
    {
      "key": "R",
      "x_linked": false,
      "mode": "complete"
    },
    {
      "key": "Y",
      "x_linked": false,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "RY",
        "frequency": "1/4"
      },
      {
        "gamete": "Ry",
        "frequency": "1/4"
      },
      {
        "gamete": "rY",
        "frequency": "1/4"
      },
      {
        "gamete": "ry",
        "frequency": "1/4"
      }
    ],
    [
      {
        "gamete": "RY",
        "frequency": "1/4"
      },
      {
        "gamete": "Ry",
        "frequency": "1/4"
      },
      {
        "gamete": "rY",
        "frequency": "1/4"
      },
      {
        "gamete": "ry",
        "frequency": "1/4"
      }
    ]
  ],
  "square_size": [
    4,
    4
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "RRYY",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "RRYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 1,
      "col": 3,
      "genotype": "RrYY",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 1,
      "col": 4,
      "genotype": "RrYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "RRYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "RRyy",
      "phenotype": "round, green",
      "probability": "1/16"
    },
    {
      "row": 2,
      "col": 3,
      "genotype": "RrYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 2,
      "col": 4,
      "genotype": "Rryy",
      "phenotype": "round, green",
      "probability": "1/16"
    },
    {
      "row": 3,
      "col": 1,
      "genotype": "RrYY",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 3,
      "col": 2,
      "genotype": "RrYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 3,
      "col": 3,
      "genotype": "rrYY",
      "phenotype": "wrinkled, yellow",
      "probability": "1/16"
    },
    {
      "row": 3,
      "col": 4,
      "genotype": "rrYy",
      "phenotype": "wrinkled, yellow",
      "probability": "1/16"
    },
    {
      "row": 4,
      "col": 1,
      "genotype": "RrYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 4,
      "col": 2,
      "genotype": "Rryy",
      "phenotype": "round, green",
      "probability": "1/16"
    },
    {
      "row": 4,
      "col": 3,
      "genotype": "rrYy",
      "phenotype": "wrinkled, yellow",
      "probability": "1/16"
    },
    {
      "row": 4,
      "col": 4,
      "genotype": "rryy",
      "phenotype": "wrinkled, green",
      "probability": "1/16"
    }
  ],
  "genotypes": [
    {
      "genotype": "RRYY",
      "probability": "1/16",
      "ratio": 1
    },
    {
      "genotype": "RRYy",
      "probability": "1/8",
      "ratio": 2
    },
    {
      "genotype": "RRyy",
      "probability": "1/16",
      "ratio": 1
    },
    {
      "genotype": "RrYY",
      "probability": "1/8",
      "ratio": 2
    },
    {
      "genotype": "RrYy",
      "probability": "1/4",
      "ratio": 4
    },
    {
      "genotype": "Rryy",
      "probability": "1/8",
      "ratio": 2
    },
    {
      "genotype": "rrYY",
      "probability": "1/16",
      "ratio": 1
    },
    {
      "genotype": "rrYy",
      "probability": "1/8",
      "ratio": 2
    },
    {
      "genotype": "rryy",
      "probability": "1/16",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "round, yellow",
      "probability": "9/16",
      "ratio": 9
    },
    {
      "phenotype": "round, green",
      "probability": "3/16",
      "ratio": 3
    },
    {
      "phenotype": "wrinkled, yellow",
      "probability": "3/16",
      "ratio": 3
    },
    {
      "phenotype": "wrinkled, green",
      "probability": "1/16",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:2:1:2:4:2:1:2:1",
  "phenotypic_ratio": "9:3:3:1"
}
```

</details>

## Dihybrid peas

![punnett_square / dihybrid_peas](dihybrid_peas.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Dihybrid cross of peas (Mendel)",
  "parents": [
    "RrYy",
    "RrYy"
  ],
  "genes": [
    {
      "symbol": "R",
      "name": "seed shape",
      "dominant": "round",
      "recessive": "wrinkled"
    },
    {
      "symbol": "Y",
      "name": "seed colour",
      "dominant": "yellow",
      "recessive": "green"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Parent 1",
      "genotype": "RrYy",
      "sex": null,
      "phenotype": "round, yellow"
    },
    {
      "label": "Parent 2",
      "genotype": "RrYy",
      "sex": null,
      "phenotype": "round, yellow"
    }
  ],
  "genes": [
    {
      "key": "R",
      "x_linked": false,
      "mode": "complete"
    },
    {
      "key": "Y",
      "x_linked": false,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "RY",
        "frequency": "1/4"
      },
      {
        "gamete": "Ry",
        "frequency": "1/4"
      },
      {
        "gamete": "rY",
        "frequency": "1/4"
      },
      {
        "gamete": "ry",
        "frequency": "1/4"
      }
    ],
    [
      {
        "gamete": "RY",
        "frequency": "1/4"
      },
      {
        "gamete": "Ry",
        "frequency": "1/4"
      },
      {
        "gamete": "rY",
        "frequency": "1/4"
      },
      {
        "gamete": "ry",
        "frequency": "1/4"
      }
    ]
  ],
  "square_size": [
    4,
    4
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "RRYY",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "RRYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 1,
      "col": 3,
      "genotype": "RrYY",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 1,
      "col": 4,
      "genotype": "RrYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "RRYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "RRyy",
      "phenotype": "round, green",
      "probability": "1/16"
    },
    {
      "row": 2,
      "col": 3,
      "genotype": "RrYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 2,
      "col": 4,
      "genotype": "Rryy",
      "phenotype": "round, green",
      "probability": "1/16"
    },
    {
      "row": 3,
      "col": 1,
      "genotype": "RrYY",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 3,
      "col": 2,
      "genotype": "RrYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 3,
      "col": 3,
      "genotype": "rrYY",
      "phenotype": "wrinkled, yellow",
      "probability": "1/16"
    },
    {
      "row": 3,
      "col": 4,
      "genotype": "rrYy",
      "phenotype": "wrinkled, yellow",
      "probability": "1/16"
    },
    {
      "row": 4,
      "col": 1,
      "genotype": "RrYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 4,
      "col": 2,
      "genotype": "Rryy",
      "phenotype": "round, green",
      "probability": "1/16"
    },
    {
      "row": 4,
      "col": 3,
      "genotype": "rrYy",
      "phenotype": "wrinkled, yellow",
      "probability": "1/16"
    },
    {
      "row": 4,
      "col": 4,
      "genotype": "rryy",
      "phenotype": "wrinkled, green",
      "probability": "1/16"
    }
  ],
  "genotypes": [
    {
      "genotype": "RRYY",
      "probability": "1/16",
      "ratio": 1
    },
    {
      "genotype": "RRYy",
      "probability": "1/8",
      "ratio": 2
    },
    {
      "genotype": "RRyy",
      "probability": "1/16",
      "ratio": 1
    },
    {
      "genotype": "RrYY",
      "probability": "1/8",
      "ratio": 2
    },
    {
      "genotype": "RrYy",
      "probability": "1/4",
      "ratio": 4
    },
    {
      "genotype": "Rryy",
      "probability": "1/8",
      "ratio": 2
    },
    {
      "genotype": "rrYY",
      "probability": "1/16",
      "ratio": 1
    },
    {
      "genotype": "rrYy",
      "probability": "1/8",
      "ratio": 2
    },
    {
      "genotype": "rryy",
      "probability": "1/16",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "round, yellow",
      "probability": "9/16",
      "ratio": 9
    },
    {
      "phenotype": "round, green",
      "probability": "3/16",
      "ratio": 3
    },
    {
      "phenotype": "wrinkled, yellow",
      "probability": "3/16",
      "ratio": 3
    },
    {
      "phenotype": "wrinkled, green",
      "probability": "1/16",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:2:1:2:4:2:1:2:1",
  "phenotypic_ratio": "9:3:3:1"
}
```

</details>

## Dihybrid statement

![punnett_square / dihybrid_statement](dihybrid_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: complete the square and give the ratios",
  "parents": [
    "AaBb",
    "Aabb"
  ],
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Parent 1",
      "genotype": "AaBb",
      "sex": null,
      "phenotype": "[A B]"
    },
    {
      "label": "Parent 2",
      "genotype": "Aabb",
      "sex": null,
      "phenotype": "[A b]"
    }
  ],
  "genes": [
    {
      "key": "A",
      "x_linked": false,
      "mode": "complete"
    },
    {
      "key": "B",
      "x_linked": false,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "AB",
        "frequency": "1/4"
      },
      {
        "gamete": "Ab",
        "frequency": "1/4"
      },
      {
        "gamete": "aB",
        "frequency": "1/4"
      },
      {
        "gamete": "ab",
        "frequency": "1/4"
      }
    ],
    [
      {
        "gamete": "Ab",
        "frequency": "1/2"
      },
      {
        "gamete": "ab",
        "frequency": "1/2"
      }
    ]
  ],
  "square_size": [
    4,
    2
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "AABb",
      "phenotype": "[A B]",
      "probability": "1/8"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "AaBb",
      "phenotype": "[A B]",
      "probability": "1/8"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "AAbb",
      "phenotype": "[A b]",
      "probability": "1/8"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "Aabb",
      "phenotype": "[A b]",
      "probability": "1/8"
    },
    {
      "row": 3,
      "col": 1,
      "genotype": "AaBb",
      "phenotype": "[A B]",
      "probability": "1/8"
    },
    {
      "row": 3,
      "col": 2,
      "genotype": "aaBb",
      "phenotype": "[a B]",
      "probability": "1/8"
    },
    {
      "row": 4,
      "col": 1,
      "genotype": "Aabb",
      "phenotype": "[A b]",
      "probability": "1/8"
    },
    {
      "row": 4,
      "col": 2,
      "genotype": "aabb",
      "phenotype": "[a b]",
      "probability": "1/8"
    }
  ],
  "genotypes": [
    {
      "genotype": "AABb",
      "probability": "1/8",
      "ratio": 1
    },
    {
      "genotype": "AAbb",
      "probability": "1/8",
      "ratio": 1
    },
    {
      "genotype": "AaBb",
      "probability": "1/4",
      "ratio": 2
    },
    {
      "genotype": "Aabb",
      "probability": "1/4",
      "ratio": 2
    },
    {
      "genotype": "aaBb",
      "probability": "1/8",
      "ratio": 1
    },
    {
      "genotype": "aabb",
      "probability": "1/8",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "[A B]",
      "probability": "3/8",
      "ratio": 3
    },
    {
      "phenotype": "[A b]",
      "probability": "3/8",
      "ratio": 3
    },
    {
      "phenotype": "[a B]",
      "probability": "1/8",
      "ratio": 1
    },
    {
      "phenotype": "[a b]",
      "probability": "1/8",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:1:2:2:1:1",
  "phenotypic_ratio": "3:3:1:1"
}
```

</details>

## Drosophila eye colour

![punnett_square / drosophila_eye_colour](drosophila_eye_colour.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "X-linked eye colour in Drosophila",
  "parents": [
    "XRXr",
    "XrY"
  ],
  "genes": [
    {
      "symbol": "X",
      "name": "eye colour",
      "dominant": "red eyes",
      "recessive": "white eyes"
    }
  ],
  "show": {
    "probabilities": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Mother",
      "genotype": "XRXr",
      "sex": "female",
      "phenotype": "female red eyes"
    },
    {
      "label": "Father",
      "genotype": "XrY",
      "sex": "male",
      "phenotype": "male white eyes"
    }
  ],
  "genes": [
    {
      "key": "X",
      "x_linked": true,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "XR",
        "frequency": "1/2"
      },
      {
        "gamete": "Xr",
        "frequency": "1/2"
      }
    ],
    [
      {
        "gamete": "Xr",
        "frequency": "1/2"
      },
      {
        "gamete": "Y",
        "frequency": "1/2"
      }
    ]
  ],
  "square_size": [
    2,
    2
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "XRXr",
      "phenotype": "female red eyes",
      "probability": "1/4"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "XRY",
      "phenotype": "male red eyes",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "XrXr",
      "phenotype": "female white eyes",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "XrY",
      "phenotype": "male white eyes",
      "probability": "1/4"
    }
  ],
  "genotypes": [
    {
      "genotype": "XRXr",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "XRY",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "XrXr",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "XrY",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "female red eyes",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "male red eyes",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "female white eyes",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "male white eyes",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:1:1:1",
  "phenotypic_ratio": "1:1:1:1"
}
```

</details>

## Haemophilia carrier

![punnett_square / haemophilia_carrier](haemophilia_carrier.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Haemophilia: carrier mother and healthy father",
  "parents": [
    "XHXh",
    "XHY"
  ],
  "genes": [
    {
      "symbol": "X",
      "name": "blood clotting",
      "dominant": "healthy",
      "recessive": "haemophilia"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Mother",
      "genotype": "XHXh",
      "sex": "female",
      "phenotype": "female healthy"
    },
    {
      "label": "Father",
      "genotype": "XHY",
      "sex": "male",
      "phenotype": "male healthy"
    }
  ],
  "genes": [
    {
      "key": "X",
      "x_linked": true,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "XH",
        "frequency": "1/2"
      },
      {
        "gamete": "Xh",
        "frequency": "1/2"
      }
    ],
    [
      {
        "gamete": "XH",
        "frequency": "1/2"
      },
      {
        "gamete": "Y",
        "frequency": "1/2"
      }
    ]
  ],
  "square_size": [
    2,
    2
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "XHXH",
      "phenotype": "female healthy",
      "probability": "1/4"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "XHY",
      "phenotype": "male healthy",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "XHXh",
      "phenotype": "female healthy",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "XhY",
      "phenotype": "male haemophilia",
      "probability": "1/4"
    }
  ],
  "genotypes": [
    {
      "genotype": "XHXH",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "XHXh",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "XHY",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "XhY",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "female healthy",
      "probability": "1/2",
      "ratio": 2
    },
    {
      "phenotype": "male healthy",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "male haemophilia",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:1:1:1",
  "phenotypic_ratio": "2:1:1"
}
```

</details>

## Monohybrid cross

![punnett_square / monohybrid_cross](monohybrid_cross.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Monohybrid cross: two heterozygous pea plants",
  "parents": "Pp x Pp",
  "genes": [
    {
      "symbol": "P",
      "name": "flower colour",
      "dominant": "purple",
      "recessive": "white"
    }
  ],
  "show": {
    "probabilities": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Parent 1",
      "genotype": "Pp",
      "sex": null,
      "phenotype": "purple"
    },
    {
      "label": "Parent 2",
      "genotype": "Pp",
      "sex": null,
      "phenotype": "purple"
    }
  ],
  "genes": [
    {
      "key": "P",
      "x_linked": false,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "P",
        "frequency": "1/2"
      },
      {
        "gamete": "p",
        "frequency": "1/2"
      }
    ],
    [
      {
        "gamete": "P",
        "frequency": "1/2"
      },
      {
        "gamete": "p",
        "frequency": "1/2"
      }
    ]
  ],
  "square_size": [
    2,
    2
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "PP",
      "phenotype": "purple",
      "probability": "1/4"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "Pp",
      "phenotype": "purple",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "Pp",
      "phenotype": "purple",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "pp",
      "phenotype": "white",
      "probability": "1/4"
    }
  ],
  "genotypes": [
    {
      "genotype": "PP",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "Pp",
      "probability": "1/2",
      "ratio": 2
    },
    {
      "genotype": "pp",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "purple",
      "probability": "3/4",
      "ratio": 3
    },
    {
      "phenotype": "white",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:2:1",
  "phenotypic_ratio": "3:1"
}
```

</details>

## Snapdragon incomplete dominance

![punnett_square / snapdragon_incomplete_dominance](snapdragon_incomplete_dominance.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Incomplete dominance: snapdragon flower colour",
  "parents": "Rr x Rr",
  "genes": [
    {
      "symbol": "R",
      "name": "flower colour",
      "mode": "incomplete",
      "dominant": "red",
      "intermediate": "pink",
      "recessive": "white"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Parent 1",
      "genotype": "Rr",
      "sex": null,
      "phenotype": "pink"
    },
    {
      "label": "Parent 2",
      "genotype": "Rr",
      "sex": null,
      "phenotype": "pink"
    }
  ],
  "genes": [
    {
      "key": "R",
      "x_linked": false,
      "mode": "incomplete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "R",
        "frequency": "1/2"
      },
      {
        "gamete": "r",
        "frequency": "1/2"
      }
    ],
    [
      {
        "gamete": "R",
        "frequency": "1/2"
      },
      {
        "gamete": "r",
        "frequency": "1/2"
      }
    ]
  ],
  "square_size": [
    2,
    2
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "RR",
      "phenotype": "red",
      "probability": "1/4"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "Rr",
      "phenotype": "pink",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "Rr",
      "phenotype": "pink",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "rr",
      "phenotype": "white",
      "probability": "1/4"
    }
  ],
  "genotypes": [
    {
      "genotype": "RR",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "Rr",
      "probability": "1/2",
      "ratio": 2
    },
    {
      "genotype": "rr",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "pink",
      "probability": "1/2",
      "ratio": 2
    },
    {
      "phenotype": "red",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "white",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:2:1",
  "phenotypic_ratio": "2:1:1"
}
```

</details>

## Testcross

![punnett_square / testcross](testcross.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Testcross of a double heterozygote",
  "parents": [
    "RrYy",
    "rryy"
  ],
  "parent_labels": [
    "Tested plant",
    "Tester"
  ],
  "genes": [
    {
      "symbol": "R",
      "dominant": "round",
      "recessive": "wrinkled"
    },
    {
      "symbol": "Y",
      "dominant": "yellow",
      "recessive": "green"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Tested plant",
      "genotype": "RrYy",
      "sex": null,
      "phenotype": "round, yellow"
    },
    {
      "label": "Tester",
      "genotype": "rryy",
      "sex": null,
      "phenotype": "wrinkled, green"
    }
  ],
  "genes": [
    {
      "key": "R",
      "x_linked": false,
      "mode": "complete"
    },
    {
      "key": "Y",
      "x_linked": false,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "RY",
        "frequency": "1/4"
      },
      {
        "gamete": "Ry",
        "frequency": "1/4"
      },
      {
        "gamete": "rY",
        "frequency": "1/4"
      },
      {
        "gamete": "ry",
        "frequency": "1/4"
      }
    ],
    [
      {
        "gamete": "ry",
        "frequency": "1"
      }
    ]
  ],
  "square_size": [
    4,
    1
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "RrYy",
      "phenotype": "round, yellow",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "Rryy",
      "phenotype": "round, green",
      "probability": "1/4"
    },
    {
      "row": 3,
      "col": 1,
      "genotype": "rrYy",
      "phenotype": "wrinkled, yellow",
      "probability": "1/4"
    },
    {
      "row": 4,
      "col": 1,
      "genotype": "rryy",
      "phenotype": "wrinkled, green",
      "probability": "1/4"
    }
  ],
  "genotypes": [
    {
      "genotype": "RrYy",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "Rryy",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "rrYy",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "rryy",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "round, yellow",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "round, green",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "wrinkled, yellow",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "wrinkled, green",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:1:1:1",
  "phenotypic_ratio": "1:1:1:1"
}
```

</details>
