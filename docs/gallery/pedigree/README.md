# pedigree

Pedigrees in genetics: generations laid out and numbered, standard symbols, the modes of inheritance that can explain the tree and the genotypes deduced for a chosen mode

[All the tools](../README.md) · [Guide of `pedigree`](../../../src/rockcompass/tools/pedigree/guide.md)

[Albinism analysis](#albinism-analysis) · [Albinism genotypes](#albinism-genotypes) · [Complete](#complete) · [Cousin marriage](#cousin-marriage) · [Haemophilia x linked](#haemophilia-x-linked) · [Huntington dominant](#huntington-dominant) · [Mitochondrial leber](#mitochondrial-leber) · [Pedigree statement](#pedigree-statement)

## Albinism analysis

![pedigree / albinism_analysis](albinism_analysis.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Albinism in a family: which modes of inheritance are possible?",
  "trait": "albinism",
  "individuals": [
    {
      "id": "g1",
      "sex": "male"
    },
    {
      "id": "g2",
      "sex": "female"
    },
    {
      "id": "a",
      "sex": "male",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "w",
      "sex": "female"
    },
    {
      "id": "b",
      "sex": "female",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "h",
      "sex": "male"
    },
    {
      "id": "e",
      "sex": "male",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "c1",
      "sex": "male",
      "father": "a",
      "mother": "w",
      "affected": true,
      "proband": true
    },
    {
      "id": "c2",
      "sex": "female",
      "father": "a",
      "mother": "w"
    },
    {
      "id": "c3",
      "sex": "female",
      "father": "a",
      "mother": "w",
      "affected": true
    },
    {
      "id": "c4",
      "sex": "male",
      "father": "h",
      "mother": "b"
    },
    {
      "id": "c5",
      "sex": "female",
      "father": "h",
      "mother": "b"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "albinism",
  "generations": 3,
  "individuals": [
    {
      "id": "g1",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "g2",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a",
      "number": "II-1",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "w",
      "number": "II-2",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "b",
      "number": "II-3",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "h",
      "number": "II-4",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "e",
      "number": "II-5",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "c1",
      "number": "III-1",
      "generation": "III",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c2",
      "number": "III-2",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c3",
      "number": "III-3",
      "generation": "III",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c4",
      "number": "III-4",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    },
    {
      "id": "c5",
      "number": "III-5",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-1",
      "II-2"
    ],
    [
      "II-4",
      "II-3"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": false,
      "reason": "III-1 is affected but neither parent is"
    },
    "X-linked recessive": {
      "possible": false,
      "reason": "III-3 is an affected daughter of an unaffected father"
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "III-1 is an affected son of an unaffected mother"
    },
    "Y-linked": {
      "possible": false,
      "reason": "III-3 is an affected female"
    },
    "mitochondrial": {
      "possible": false,
      "reason": "III-1 and the mother II-2 differ, but a child gets the mother's mitochondria"
    }
  },
  "possible_modes": [
    "autosomal recessive"
  ]
}
```

</details>

## Albinism genotypes

![pedigree / albinism_genotypes](albinism_genotypes.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Albinism: genotypes deduced for an autosomal recessive trait",
  "trait": "albinism",
  "inheritance": "autosomal_recessive",
  "individuals": [
    {
      "id": "g1",
      "sex": "male"
    },
    {
      "id": "g2",
      "sex": "female"
    },
    {
      "id": "a",
      "sex": "male",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "w",
      "sex": "female"
    },
    {
      "id": "b",
      "sex": "female",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "h",
      "sex": "male"
    },
    {
      "id": "e",
      "sex": "male",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "c1",
      "sex": "male",
      "father": "a",
      "mother": "w",
      "affected": true,
      "proband": true
    },
    {
      "id": "c2",
      "sex": "female",
      "father": "a",
      "mother": "w"
    },
    {
      "id": "c3",
      "sex": "female",
      "father": "a",
      "mother": "w",
      "affected": true
    },
    {
      "id": "c4",
      "sex": "male",
      "father": "h",
      "mother": "b"
    },
    {
      "id": "c5",
      "sex": "female",
      "father": "h",
      "mother": "b"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "albinism",
  "generations": 3,
  "individuals": [
    {
      "id": "g1",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "g2",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a",
      "number": "II-1",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "w",
      "number": "II-2",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "b",
      "number": "II-3",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "h",
      "number": "II-4",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "e",
      "number": "II-5",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "c1",
      "number": "III-1",
      "generation": "III",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c2",
      "number": "III-2",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c3",
      "number": "III-3",
      "generation": "III",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c4",
      "number": "III-4",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    },
    {
      "id": "c5",
      "number": "III-5",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-1",
      "II-2"
    ],
    [
      "II-4",
      "II-3"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": false,
      "reason": "III-1 is affected but neither parent is"
    },
    "X-linked recessive": {
      "possible": false,
      "reason": "III-3 is an affected daughter of an unaffected father"
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "III-1 is an affected son of an unaffected mother"
    },
    "Y-linked": {
      "possible": false,
      "reason": "III-3 is an affected female"
    },
    "mitochondrial": {
      "possible": false,
      "reason": "III-1 and the mother II-2 differ, but a child gets the mother's mitochondria"
    }
  },
  "possible_modes": [
    "autosomal recessive"
  ],
  "inheritance": "autosomal recessive",
  "inheritance_possible": true,
  "genotypes": {
    "I-1": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "I-2": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-1": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "II-2": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "II-3": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-4": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-5": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-1": {
      "possible": [
        "aa"
      ],
      "label": "aa"
    },
    "III-2": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-3": {
      "possible": [
        "aa"
      ],
      "label": "aa"
    },
    "III-4": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-5": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    }
  }
}
```

</details>

## Complete

![pedigree / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Albinism: genotypes deduced for an autosomal recessive trait",
  "trait": "albinism",
  "individuals": [
    {
      "id": "g1",
      "sex": "male"
    },
    {
      "id": "g2",
      "sex": "female"
    },
    {
      "id": "a",
      "sex": "male",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "w",
      "sex": "female"
    },
    {
      "id": "b",
      "sex": "female",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "h",
      "sex": "male"
    },
    {
      "id": "e",
      "sex": "male",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "c1",
      "sex": "male",
      "affected": true,
      "proband": true,
      "father": "a",
      "mother": "w"
    },
    {
      "id": "c2",
      "sex": "female",
      "father": "a",
      "mother": "w"
    },
    {
      "id": "c3",
      "sex": "female",
      "affected": true,
      "father": "a",
      "mother": "w"
    },
    {
      "id": "c4",
      "sex": "male",
      "father": "h",
      "mother": "b"
    },
    {
      "id": "c5",
      "sex": "female",
      "father": "h",
      "mother": "b"
    }
  ],
  "inheritance": "autosomal_recessive",
  "symbol": "A",
  "color": "black",
  "statement": false,
  "show": {
    "numbers": true,
    "generations": true,
    "names": true,
    "genotypes": "auto",
    "legend": true,
    "carrier_style": "auto"
  },
  "style": {
    "affected": {
      "fill": "orange!70"
    },
    "male": {
      "color": "blue!70!black"
    },
    "female": {
      "color": "red!60!black"
    },
    "couples": {
      "width": 1.2
    },
    "descent": {
      "color": "gray!60!black"
    },
    "genotypes": {
      "color": "violet",
      "size": 8
    },
    "numbers": {
      "size": 7,
      "color": "gray"
    },
    "generations": {
      "bold": true
    },
    "c_1": {
      "width": 1.8
    },
    "title": {
      "size": 12,
      "bold": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "albinism",
  "generations": 3,
  "individuals": [
    {
      "id": "g1",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "g2",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a",
      "number": "II-1",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "w",
      "number": "II-2",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "b",
      "number": "II-3",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "h",
      "number": "II-4",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "e",
      "number": "II-5",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "c1",
      "number": "III-1",
      "generation": "III",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c2",
      "number": "III-2",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c3",
      "number": "III-3",
      "generation": "III",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c4",
      "number": "III-4",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    },
    {
      "id": "c5",
      "number": "III-5",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-1",
      "II-2"
    ],
    [
      "II-4",
      "II-3"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": false,
      "reason": "III-1 is affected but neither parent is"
    },
    "X-linked recessive": {
      "possible": false,
      "reason": "III-3 is an affected daughter of an unaffected father"
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "III-1 is an affected son of an unaffected mother"
    },
    "Y-linked": {
      "possible": false,
      "reason": "III-3 is an affected female"
    },
    "mitochondrial": {
      "possible": false,
      "reason": "III-1 and the mother II-2 differ, but a child gets the mother's mitochondria"
    }
  },
  "possible_modes": [
    "autosomal recessive"
  ],
  "inheritance": "autosomal recessive",
  "inheritance_possible": true,
  "genotypes": {
    "I-1": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "I-2": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-1": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "II-2": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "II-3": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-4": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-5": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-1": {
      "possible": [
        "aa"
      ],
      "label": "aa"
    },
    "III-2": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-3": {
      "possible": [
        "aa"
      ],
      "label": "aa"
    },
    "III-4": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-5": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    }
  }
}
```

</details>

## Cousin marriage

![pedigree / cousin_marriage](cousin_marriage.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "A recessive disease revealed by a marriage between first cousins",
  "trait": "the disease",
  "inheritance": "autosomal_recessive",
  "color": "blue",
  "couples": [
    {
      "partners": [
        "c1",
        "c2"
      ],
      "consanguineous": true
    }
  ],
  "individuals": [
    {
      "id": "g1",
      "sex": "male"
    },
    {
      "id": "g2",
      "sex": "female"
    },
    {
      "id": "s1",
      "sex": "male",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "w1",
      "sex": "female"
    },
    {
      "id": "s2",
      "sex": "female",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "h2",
      "sex": "male"
    },
    {
      "id": "c0",
      "sex": "female",
      "father": "s1",
      "mother": "w1"
    },
    {
      "id": "c1",
      "sex": "male",
      "father": "s1",
      "mother": "w1"
    },
    {
      "id": "c2",
      "sex": "female",
      "father": "h2",
      "mother": "s2"
    },
    {
      "id": "c3",
      "sex": "male",
      "father": "h2",
      "mother": "s2"
    },
    {
      "id": "d1",
      "sex": "male",
      "father": "c1",
      "mother": "c2"
    },
    {
      "id": "d2",
      "sex": "female",
      "father": "c1",
      "mother": "c2",
      "affected": true,
      "proband": true
    },
    {
      "id": "d3",
      "sex": "male",
      "father": "c1",
      "mother": "c2"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "the disease",
  "generations": 4,
  "individuals": [
    {
      "id": "g1",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "g2",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "s1",
      "number": "II-1",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "w1",
      "number": "II-2",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "s2",
      "number": "II-3",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "h2",
      "number": "II-4",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "c0",
      "number": "III-1",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c1",
      "number": "III-2",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c2",
      "number": "III-3",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    },
    {
      "id": "c3",
      "number": "III-4",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    },
    {
      "id": "d1",
      "number": "IV-1",
      "generation": "IV",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "III-2",
      "mother": "III-3",
      "name": null
    },
    {
      "id": "d2",
      "number": "IV-2",
      "generation": "IV",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "III-2",
      "mother": "III-3",
      "name": null
    },
    {
      "id": "d3",
      "number": "IV-3",
      "generation": "IV",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "III-2",
      "mother": "III-3",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-1",
      "II-2"
    ],
    [
      "II-4",
      "II-3"
    ],
    [
      "III-2",
      "III-3"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": false,
      "reason": "IV-2 is affected but neither parent is"
    },
    "X-linked recessive": {
      "possible": false,
      "reason": "IV-2 is an affected daughter of an unaffected father"
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "IV-2 is affected but neither parent is"
    },
    "Y-linked": {
      "possible": false,
      "reason": "IV-2 is an affected female"
    },
    "mitochondrial": {
      "possible": false,
      "reason": "IV-2 and the mother III-3 differ, but a child gets the mother's mitochondria"
    }
  },
  "possible_modes": [
    "autosomal recessive"
  ],
  "inheritance": "autosomal recessive",
  "inheritance_possible": true,
  "genotypes": {
    "I-1": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "I-2": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-1": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-2": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-3": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-4": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-1": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-2": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "III-3": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "III-4": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "IV-1": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "IV-2": {
      "possible": [
        "aa"
      ],
      "label": "aa"
    },
    "IV-3": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    }
  }
}
```

</details>

## Haemophilia x linked

![pedigree / haemophilia_x_linked](haemophilia_x_linked.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Haemophilia A: an X-linked recessive disease",
  "trait": "haemophilia",
  "symbol": "H",
  "inheritance": "x_linked_recessive",
  "color": "red",
  "individuals": [
    {
      "id": "f1",
      "sex": "male",
      "deceased": true
    },
    {
      "id": "m1",
      "sex": "female",
      "carrier": true,
      "deceased": true
    },
    {
      "id": "s1",
      "sex": "male",
      "father": "f1",
      "mother": "m1",
      "affected": true
    },
    {
      "id": "d1",
      "sex": "female",
      "father": "f1",
      "mother": "m1"
    },
    {
      "id": "h1",
      "sex": "male"
    },
    {
      "id": "d2",
      "sex": "female",
      "father": "f1",
      "mother": "m1"
    },
    {
      "id": "h2",
      "sex": "male"
    },
    {
      "id": "s2",
      "sex": "male",
      "father": "f1",
      "mother": "m1"
    },
    {
      "id": "k1",
      "sex": "male",
      "father": "h1",
      "mother": "d1",
      "affected": true,
      "proband": true
    },
    {
      "id": "k2",
      "sex": "female",
      "father": "h1",
      "mother": "d1"
    },
    {
      "id": "k3",
      "sex": "male",
      "father": "h1",
      "mother": "d1"
    },
    {
      "id": "k4",
      "sex": "female",
      "father": "h2",
      "mother": "d2"
    },
    {
      "id": "k5",
      "sex": "male",
      "father": "h2",
      "mother": "d2"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "haemophilia",
  "generations": 3,
  "individuals": [
    {
      "id": "f1",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": true,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "m1",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": false,
      "carrier": true,
      "deceased": true,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "s1",
      "number": "II-1",
      "generation": "II",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "d1",
      "number": "II-2",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "h1",
      "number": "II-3",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "d2",
      "number": "II-4",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "h2",
      "number": "II-5",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "s2",
      "number": "II-6",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "k1",
      "number": "III-1",
      "generation": "III",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-3",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "k2",
      "number": "III-2",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-3",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "k3",
      "number": "III-3",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-3",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "k4",
      "number": "III-4",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-5",
      "mother": "II-4",
      "name": null
    },
    {
      "id": "k5",
      "number": "III-5",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-5",
      "mother": "II-4",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-3",
      "II-2"
    ],
    [
      "II-5",
      "II-4"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": false,
      "reason": "I-2 is a healthy carrier, which this mode does not allow"
    },
    "X-linked recessive": {
      "possible": true,
      "reason": null
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "I-2 is a healthy carrier, which this mode does not allow"
    },
    "Y-linked": {
      "possible": false,
      "reason": "I-2 is a healthy carrier, which this mode does not allow"
    },
    "mitochondrial": {
      "possible": false,
      "reason": "I-2 is a healthy carrier, which this mode does not allow"
    }
  },
  "possible_modes": [
    "autosomal recessive",
    "X-linked recessive"
  ],
  "inheritance": "X-linked recessive",
  "inheritance_possible": true,
  "genotypes": {
    "I-1": {
      "possible": [
        "XHY"
      ],
      "label": "XHY"
    },
    "I-2": {
      "possible": [
        "XHXh"
      ],
      "label": "XHXh"
    },
    "II-1": {
      "possible": [
        "XhY"
      ],
      "label": "XhY"
    },
    "II-2": {
      "possible": [
        "XHXh"
      ],
      "label": "XHXh"
    },
    "II-3": {
      "possible": [
        "XHY"
      ],
      "label": "XHY"
    },
    "II-4": {
      "possible": [
        "XHXH",
        "XHXh"
      ],
      "label": "XHX_"
    },
    "II-5": {
      "possible": [
        "XHY"
      ],
      "label": "XHY"
    },
    "II-6": {
      "possible": [
        "XHY"
      ],
      "label": "XHY"
    },
    "III-1": {
      "possible": [
        "XhY"
      ],
      "label": "XhY"
    },
    "III-2": {
      "possible": [
        "XHXH",
        "XHXh"
      ],
      "label": "XHX_"
    },
    "III-3": {
      "possible": [
        "XHY"
      ],
      "label": "XHY"
    },
    "III-4": {
      "possible": [
        "XHXH",
        "XHXh"
      ],
      "label": "XHX_"
    },
    "III-5": {
      "possible": [
        "XHY"
      ],
      "label": "XHY"
    }
  }
}
```

</details>

## Huntington dominant

![pedigree / huntington_dominant](huntington_dominant.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Huntington's disease: an autosomal dominant disease",
  "trait": "Huntington's disease",
  "symbol": "H",
  "inheritance": "autosomal_dominant",
  "individuals": [
    {
      "id": "p1",
      "sex": "male",
      "affected": true,
      "deceased": true
    },
    {
      "id": "p2",
      "sex": "female",
      "deceased": true
    },
    {
      "id": "a1",
      "sex": "female",
      "father": "p1",
      "mother": "p2",
      "affected": true
    },
    {
      "id": "a1h",
      "sex": "male"
    },
    {
      "id": "a2",
      "sex": "male",
      "father": "p1",
      "mother": "p2"
    },
    {
      "id": "a2w",
      "sex": "female"
    },
    {
      "id": "a3",
      "sex": "male",
      "father": "p1",
      "mother": "p2",
      "affected": true
    },
    {
      "id": "a3w",
      "sex": "female"
    },
    {
      "id": "b1",
      "sex": "male",
      "father": "a1h",
      "mother": "a1",
      "affected": true
    },
    {
      "id": "b2",
      "sex": "female",
      "father": "a1h",
      "mother": "a1"
    },
    {
      "id": "b3",
      "sex": "female",
      "father": "a2",
      "mother": "a2w"
    },
    {
      "id": "b4",
      "sex": "male",
      "father": "a3",
      "mother": "a3w"
    },
    {
      "id": "b5",
      "sex": "female",
      "father": "a3",
      "mother": "a3w",
      "affected": true,
      "proband": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "Huntington's disease",
  "generations": 3,
  "individuals": [
    {
      "id": "p1",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": true,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "p2",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": true,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a1",
      "number": "II-1",
      "generation": "II",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "a1h",
      "number": "II-2",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a2",
      "number": "II-3",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "a2w",
      "number": "II-4",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a3",
      "number": "II-5",
      "generation": "II",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "a3w",
      "number": "II-6",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "b1",
      "number": "III-1",
      "generation": "III",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-2",
      "mother": "II-1",
      "name": null
    },
    {
      "id": "b2",
      "number": "III-2",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-2",
      "mother": "II-1",
      "name": null
    },
    {
      "id": "b3",
      "number": "III-3",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-3",
      "mother": "II-4",
      "name": null
    },
    {
      "id": "b4",
      "number": "III-4",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-5",
      "mother": "II-6",
      "name": null
    },
    {
      "id": "b5",
      "number": "III-5",
      "generation": "III",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-5",
      "mother": "II-6",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-2",
      "II-1"
    ],
    [
      "II-3",
      "II-4"
    ],
    [
      "II-5",
      "II-6"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": true,
      "reason": null
    },
    "X-linked recessive": {
      "possible": true,
      "reason": null
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "II-5 is an affected son of an unaffected mother"
    },
    "Y-linked": {
      "possible": false,
      "reason": "II-1 is an affected female"
    },
    "mitochondrial": {
      "possible": false,
      "reason": "II-1 and the mother I-2 differ, but a child gets the mother's mitochondria"
    }
  },
  "possible_modes": [
    "autosomal recessive",
    "autosomal dominant",
    "X-linked recessive"
  ],
  "inheritance": "autosomal dominant",
  "inheritance_possible": true,
  "genotypes": {
    "I-1": {
      "possible": [
        "Hh"
      ],
      "label": "Hh"
    },
    "I-2": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "II-1": {
      "possible": [
        "Hh"
      ],
      "label": "Hh"
    },
    "II-2": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "II-3": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "II-4": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "II-5": {
      "possible": [
        "Hh"
      ],
      "label": "Hh"
    },
    "II-6": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "III-1": {
      "possible": [
        "Hh"
      ],
      "label": "Hh"
    },
    "III-2": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "III-3": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "III-4": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "III-5": {
      "possible": [
        "Hh"
      ],
      "label": "Hh"
    }
  }
}
```

</details>

## Mitochondrial leber

![pedigree / mitochondrial_leber](mitochondrial_leber.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Leber's optic neuropathy: transmitted by the mother only",
  "trait": "the neuropathy",
  "inheritance": "mitochondrial",
  "color": "purple",
  "individuals": [
    {
      "id": "f",
      "sex": "male"
    },
    {
      "id": "m",
      "sex": "female",
      "affected": true
    },
    {
      "id": "a",
      "sex": "female",
      "father": "f",
      "mother": "m",
      "affected": true
    },
    {
      "id": "ah",
      "sex": "male"
    },
    {
      "id": "b",
      "sex": "male",
      "father": "f",
      "mother": "m",
      "affected": true
    },
    {
      "id": "bw",
      "sex": "female"
    },
    {
      "id": "a1",
      "sex": "male",
      "father": "ah",
      "mother": "a",
      "affected": true
    },
    {
      "id": "a2",
      "sex": "female",
      "father": "ah",
      "mother": "a",
      "affected": true
    },
    {
      "id": "b1",
      "sex": "female",
      "father": "b",
      "mother": "bw"
    },
    {
      "id": "b2",
      "sex": "male",
      "father": "b",
      "mother": "bw"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "the neuropathy",
  "generations": 3,
  "individuals": [
    {
      "id": "f",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "m",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a",
      "number": "II-1",
      "generation": "II",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "ah",
      "number": "II-2",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "b",
      "number": "II-3",
      "generation": "II",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "bw",
      "number": "II-4",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a1",
      "number": "III-1",
      "generation": "III",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-2",
      "mother": "II-1",
      "name": null
    },
    {
      "id": "a2",
      "number": "III-2",
      "generation": "III",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-2",
      "mother": "II-1",
      "name": null
    },
    {
      "id": "b1",
      "number": "III-3",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-3",
      "mother": "II-4",
      "name": null
    },
    {
      "id": "b2",
      "number": "III-4",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-3",
      "mother": "II-4",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-2",
      "II-1"
    ],
    [
      "II-3",
      "II-4"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": true,
      "reason": null
    },
    "X-linked recessive": {
      "possible": false,
      "reason": "II-1 is an affected daughter of an unaffected father"
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "III-3 is an unaffected daughter of an affected father"
    },
    "Y-linked": {
      "possible": false,
      "reason": "I-2 is an affected female"
    },
    "mitochondrial": {
      "possible": true,
      "reason": null
    }
  },
  "possible_modes": [
    "autosomal recessive",
    "autosomal dominant",
    "mitochondrial"
  ],
  "inheritance": "mitochondrial",
  "inheritance_possible": true,
  "genotypes": {
    "I-1": {
      "possible": [
        "M-"
      ],
      "label": ""
    },
    "I-2": {
      "possible": [
        "M+"
      ],
      "label": ""
    },
    "II-1": {
      "possible": [
        "M+"
      ],
      "label": ""
    },
    "II-2": {
      "possible": [
        "M-"
      ],
      "label": ""
    },
    "II-3": {
      "possible": [
        "M+"
      ],
      "label": ""
    },
    "II-4": {
      "possible": [
        "M-"
      ],
      "label": ""
    },
    "III-1": {
      "possible": [
        "M+"
      ],
      "label": ""
    },
    "III-2": {
      "possible": [
        "M+"
      ],
      "label": ""
    },
    "III-3": {
      "possible": [
        "M-"
      ],
      "label": ""
    },
    "III-4": {
      "possible": [
        "M-"
      ],
      "label": ""
    }
  }
}
```

</details>

## Pedigree statement

![pedigree / pedigree_statement](pedigree_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: find the mode of inheritance and the genotypes",
  "trait": "the disease",
  "statement": true,
  "inheritance": "autosomal_recessive",
  "individuals": [
    {
      "id": "g1",
      "sex": "male"
    },
    {
      "id": "g2",
      "sex": "female"
    },
    {
      "id": "a",
      "sex": "male",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "w",
      "sex": "female"
    },
    {
      "id": "b",
      "sex": "female",
      "father": "g1",
      "mother": "g2",
      "affected": true
    },
    {
      "id": "h",
      "sex": "male"
    },
    {
      "id": "c1",
      "sex": "female",
      "father": "a",
      "mother": "w"
    },
    {
      "id": "c2",
      "sex": "male",
      "father": "a",
      "mother": "w",
      "affected": true
    },
    {
      "id": "c3",
      "sex": "male",
      "father": "h",
      "mother": "b"
    },
    {
      "id": "c4",
      "sex": "female",
      "father": "h",
      "mother": "b"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "the disease",
  "generations": 3,
  "individuals": [
    {
      "id": "g1",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "g2",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a",
      "number": "II-1",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "w",
      "number": "II-2",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "b",
      "number": "II-3",
      "generation": "II",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "h",
      "number": "II-4",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "c1",
      "number": "III-1",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c2",
      "number": "III-2",
      "generation": "III",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c3",
      "number": "III-3",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    },
    {
      "id": "c4",
      "number": "III-4",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-1",
      "II-2"
    ],
    [
      "II-4",
      "II-3"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": false,
      "reason": "II-3 is affected but neither parent is"
    },
    "X-linked recessive": {
      "possible": false,
      "reason": "II-3 is an affected daughter of an unaffected father"
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "II-3 is affected but neither parent is"
    },
    "Y-linked": {
      "possible": false,
      "reason": "II-3 is an affected female"
    },
    "mitochondrial": {
      "possible": false,
      "reason": "II-3 and the mother I-2 differ, but a child gets the mother's mitochondria"
    }
  },
  "possible_modes": [
    "autosomal recessive"
  ],
  "inheritance": "autosomal recessive",
  "inheritance_possible": true,
  "genotypes": {
    "I-1": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "I-2": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "II-1": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "II-2": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "II-3": {
      "possible": [
        "aa"
      ],
      "label": "aa"
    },
    "II-4": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-1": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-2": {
      "possible": [
        "aa"
      ],
      "label": "aa"
    },
    "III-3": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "III-4": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    }
  }
}
```

</details>
