# truth_table

Truth tables of Boolean expressions or minterms, with intermediate columns, don't cares, the canonical forms and the simplified sum of products and product of sums

[All the tools](../README.md) · [Guide of `truth_table`](../../../src/rockcompass/tools/truth_table/guide.md)

[Alarm true false](#alarm-true-false) · [Complete](#complete) · [De morgan](#de-morgan) · [From minterms](#from-minterms) · [Full adder](#full-adder) · [Majority vote](#majority-vote) · [Truth statement](#truth-statement)

## Alarm true false

![truth_table / alarm_true_false](alarm_true_false.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Car alarm: door open (D), engine on (E), belt fastened (B)",
  "variables": [
    "D",
    "E",
    "B"
  ],
  "outputs": {
    "Alarm": "D.E + E.B'"
  },
  "values": "TF"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "D",
    "E",
    "B"
  ],
  "rows": 8,
  "outputs": {
    "Alarm": {
      "minterms": [
        2,
        6,
        7
      ],
      "maxterms": [
        0,
        1,
        3,
        4,
        5
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(2, 6, 7)",
      "canonical_pos": "product M(0, 1, 3, 4, 5)",
      "minimal_sop": "DE + EB'",
      "minimal_pos": "E.(D + B')",
      "terms": 2,
      "literals": 4
    }
  }
}
```

</details>

## Complete

![truth_table / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Majority of three voters",
  "variables": [
    "A",
    "B",
    "C"
  ],
  "outputs": [
    {
      "name": "M",
      "expression": "AB + AC + BC"
    }
  ],
  "values": "01",
  "statement": false,
  "show": {
    "index": true,
    "steps": true,
    "minimal": true,
    "canonical": false,
    "pos": false,
    "highlight": true
  },
  "style": {
    "header": {
      "fill": "gray!20",
      "bold": true
    },
    "highlight": {
      "show": true,
      "fill": "green!25"
    },
    "column_m": {
      "bold": true
    },
    "intermediate": {
      "color": "gray!60!black"
    },
    "indices": {
      "color": "gray",
      "size": 8
    },
    "inputs": {
      "color": "blue!80!black"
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
  "variables": [
    "A",
    "B",
    "C"
  ],
  "rows": 8,
  "outputs": {
    "M": {
      "minterms": [
        3,
        5,
        6,
        7
      ],
      "maxterms": [
        0,
        1,
        2,
        4
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(3, 5, 6, 7)",
      "canonical_pos": "product M(0, 1, 2, 4)",
      "minimal_sop": "AB + AC + BC",
      "minimal_pos": "(A + B).(A + C).(B + C)",
      "terms": 3,
      "literals": 6
    }
  }
}
```

</details>

## De morgan

![truth_table / de_morgan](de_morgan.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "De Morgan's law: NOT (A AND B) = NOT A OR NOT B",
  "variables": [
    "A",
    "B"
  ],
  "outputs": {
    "X": "(A.B)'",
    "Y": "A' + B'"
  },
  "columns": [
    "A.B",
    "A'",
    "B'"
  ],
  "show": {
    "minimal": false,
    "highlight": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B"
  ],
  "rows": 4,
  "outputs": {
    "X": {
      "minterms": [
        0,
        1,
        2
      ],
      "maxterms": [
        3
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(0, 1, 2)",
      "canonical_pos": "product M(3)",
      "minimal_sop": "A' + B'",
      "minimal_pos": "(A' + B')",
      "terms": 2,
      "literals": 2
    },
    "Y": {
      "minterms": [
        0,
        1,
        2
      ],
      "maxterms": [
        3
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(0, 1, 2)",
      "canonical_pos": "product M(3)",
      "minimal_sop": "A' + B'",
      "minimal_pos": "(A' + B')",
      "terms": 2,
      "literals": 2
    }
  }
}
```

</details>

## From minterms

![truth_table / from_minterms](from_minterms.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "A function given by its minterms, with a don't-care",
  "variables": [
    "A",
    "B",
    "C"
  ],
  "outputs": [
    {
      "name": "F",
      "minterms": [
        1,
        3,
        4,
        6
      ],
      "dont_cares": [
        7
      ]
    }
  ],
  "show": {
    "canonical": true,
    "pos": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C"
  ],
  "rows": 8,
  "outputs": {
    "F": {
      "minterms": [
        1,
        3,
        4,
        6
      ],
      "maxterms": [
        0,
        2,
        5
      ],
      "dont_cares": [
        7
      ],
      "canonical_sop": "sum m(1, 3, 4, 6) + d(7)",
      "canonical_pos": "product M(0, 2, 5)",
      "minimal_sop": "AC' + A'C",
      "minimal_pos": "(A' + C').(A + C)",
      "terms": 2,
      "literals": 4
    }
  }
}
```

</details>

## Full adder

![truth_table / full_adder](full_adder.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Full adder",
  "variables": [
    "A",
    "B",
    "Cin"
  ],
  "outputs": {
    "S": "A xor B xor Cin",
    "Cout": "A.B + Cin.(A xor B)"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "Cin"
  ],
  "rows": 8,
  "outputs": {
    "S": {
      "minterms": [
        1,
        2,
        4,
        7
      ],
      "maxterms": [
        0,
        3,
        5,
        6
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(1, 2, 4, 7)",
      "canonical_pos": "product M(0, 3, 5, 6)",
      "minimal_sop": "A.B.Cin + A.B'.Cin' + A'.B.Cin' + A'.B'.Cin",
      "minimal_pos": "(A' + B' + Cin).(A' + B + Cin').(A + B' + Cin').(A + B + Cin)",
      "terms": 4,
      "literals": 12
    },
    "Cout": {
      "minterms": [
        3,
        5,
        6,
        7
      ],
      "maxterms": [
        0,
        1,
        2,
        4
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(3, 5, 6, 7)",
      "canonical_pos": "product M(0, 1, 2, 4)",
      "minimal_sop": "A.B + A.Cin + B.Cin",
      "minimal_pos": "(A + B).(A + Cin).(B + Cin)",
      "terms": 3,
      "literals": 6
    }
  }
}
```

</details>

## Majority vote

![truth_table / majority_vote](majority_vote.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Majority of three voters",
  "variables": [
    "A",
    "B",
    "C"
  ],
  "outputs": [
    {
      "name": "M",
      "expression": "AB + AC + BC"
    }
  ],
  "show": {
    "steps": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C"
  ],
  "rows": 8,
  "outputs": {
    "M": {
      "minterms": [
        3,
        5,
        6,
        7
      ],
      "maxterms": [
        0,
        1,
        2,
        4
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(3, 5, 6, 7)",
      "canonical_pos": "product M(0, 1, 2, 4)",
      "minimal_sop": "AB + AC + BC",
      "minimal_pos": "(A + B).(A + C).(B + C)",
      "terms": 3,
      "literals": 6
    }
  }
}
```

</details>

## Truth statement

![truth_table / truth_statement](truth_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: complete the truth table",
  "variables": [
    "A",
    "B",
    "C"
  ],
  "outputs": {
    "F": "A'B + AC'"
  },
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C"
  ],
  "rows": 8,
  "outputs": {
    "F": {
      "minterms": [
        2,
        3,
        4,
        6
      ],
      "maxterms": [
        0,
        1,
        5,
        7
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(2, 3, 4, 6)",
      "canonical_pos": "product M(0, 1, 5, 7)",
      "minimal_sop": "AC' + A'B",
      "minimal_pos": "(A' + C').(A + B)",
      "terms": 2,
      "literals": 4
    }
  }
}
```

</details>
