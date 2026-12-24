# logic_diagram

Logic gate diagrams of Boolean expressions with input rails and their complements, in ANSI, IEC or IEEE symbols, as written, simplified, or with NAND or NOR gates only

[All the tools](../README.md) · [Guide of `logic_diagram`](../../../src/rockcompass/tools/logic_diagram/guide.md)

[Full adder](#full-adder) · [Ieee terminals](#ieee-terminals) · [Logic statement](#logic-statement) · [Nand only](#nand-only) · [Nor only xor](#nor-only-xor) · [Sum of products](#sum-of-products)

## Full adder

![logic_diagram / full_adder](full_adder.png)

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
  },
  "style": "european",
  "show": {
    "labels": true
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
  "outputs": {
    "S": "A xor B xor Cin",
    "Cout": "A.B + Cin.(A xor B)"
  },
  "gates": {
    "and": 2,
    "or": 1,
    "xor": 2
  },
  "gate_count": 5,
  "gate_inputs": 11,
  "inverted_inputs": [],
  "levels": 3
}
```

</details>

## Ieee terminals

![logic_diagram / ieee_terminals](ieee_terminals.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "expression": "not (A and B) xor C",
  "style": "ieee",
  "show": {
    "rails": false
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
  "outputs": {
    "F": "(A.B)' xor C"
  },
  "gates": {
    "nand": 1,
    "xor": 1
  },
  "gate_count": 2,
  "gate_inputs": 4,
  "inverted_inputs": [],
  "levels": 2
}
```

</details>

## Logic statement

![logic_diagram / logic_statement](logic_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: write the output of this circuit",
  "expression": "(A + B).C'",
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
  "outputs": {
    "F": "(A + B).C'"
  },
  "gates": {
    "and": 1,
    "not": 1,
    "or": 1
  },
  "gate_count": 3,
  "gate_inputs": 4,
  "inverted_inputs": [
    "C"
  ],
  "levels": 3
}
```

</details>

## Nand only

![logic_diagram / nand_only](nand_only.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "The same function with NAND gates only",
  "expression": "A'B + AC + BC'",
  "gates": "nand"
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
  "outputs": {
    "F": "B + AC"
  },
  "gates": {
    "nand": 3
  },
  "gate_count": 3,
  "gate_inputs": 4,
  "inverted_inputs": [
    "B"
  ],
  "levels": 3
}
```

</details>

## Nor only xor

![logic_diagram / nor_only_xor](nor_only_xor.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exclusive OR with NOR gates only",
  "expression": "A xor B",
  "gates": "nor"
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
  "outputs": {
    "F": "(A' + B').(A + B)"
  },
  "gates": {
    "nor": 5
  },
  "gate_count": 5,
  "gate_inputs": 6,
  "inverted_inputs": [
    "A",
    "B"
  ],
  "levels": 3
}
```

</details>

## Sum of products

![logic_diagram / sum_of_products](sum_of_products.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "expression": "A'B + AC + BC'"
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
  "outputs": {
    "F": "A'.B + A.C + B.C'"
  },
  "gates": {
    "and": 3,
    "not": 2,
    "or": 1
  },
  "gate_count": 6,
  "gate_inputs": 9,
  "inverted_inputs": [
    "A",
    "C"
  ],
  "levels": 3
}
```

</details>
