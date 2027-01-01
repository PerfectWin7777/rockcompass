# `truth_table`: truth tables of Boolean functions

Builds the truth table of one or more Boolean functions, given as
expressions or as lists of minterms. Rows run in binary order (row `i` is
minterm `i`, the first variable being the most significant bit), the rows
where the first output is 1 are shaded, and the simplified expressions are
written under the table. Intermediate columns help students follow an
expression step by step.

## Specification

```json
{"title": "Full adder", "variables": ["A", "B", "Cin"],
 "outputs": {"S": "A xor B xor Cin", "Cout": "A.B + Cin.(A xor B)"}}
```

| Field | Meaning | Default |
|---|---|---|
| `variables` | input names in column order, at most 6 (alias `inputs`) | the variables of the expressions, sorted |
| `outputs` | list of outputs, or a dict `{"name": "expression"}` (alias `functions`) | required |
| `outputs[].name` | name of the output | `"F"` |
| `outputs[].expression` | Boolean expression (aliases `expr`, `function`, `formula`) | |
| `outputs[].minterms` | rows where the output is 1 (aliases `ones`, `m`) | |
| `outputs[].dont_cares` | rows where the output does not matter, written X (aliases `dc`, `d`, `x`) | `[]` |
| `columns` | extra intermediate columns, as expressions, e.g. `["A.B", "A'"]` | `[]` |
| `values` | `"01"`, `"TF"` (true/false), `"HL"` (high/low) or `"VF"` (vrai/faux) | `"01"` |
| `statement` | an exercise: the inputs filled in, the outputs left blank | `false` |
| `title` | title above the table | none |
| `show.index` | a first column with the row number | `true` |
| `show.steps` | a column for every sub-expression of the outputs | `false` |
| `show.minimal` | the simplified sum of products of each output | `true` |
| `show.canonical` | the canonical sum of minterms and product of maxterms | `false` |
| `show.pos` | the simplified product of sums as well | `false` |
| `show.highlight` | shade the rows where the first output is 1 | `true` |

Each output gives either an expression or its minterms. A single output can
also be given at the top level: `{"expression": "AB + C"}` or
`{"minterms": [1, 3, 5], "dont_cares": [7]}`.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Expression syntax

The same syntax serves `truth_table`, `karnaugh_map`, `logic_diagram` and
`timing_diagram`. From the loosest to the tightest binding:

| Operation | Written as |
|---|---|
| OR, NOR | `A + B`, `A \| B`, `A or B`; `A nor B` |
| XOR, XNOR | `A ^ B`, `A xor B`, `A ⊕ B`; `A xnor B` |
| AND, NAND | `A.B`, `A*B`, `A & B`, `A and B`, or side by side `AB`, `A(B + C)`; `A nand B` |
| NOT | `A'`, `!A`, `~A`, `not A`, `/A`; `(A + B)'` negates a bracket |
| constants | `0`, `1` |

A variable is one letter followed by digits or underscores (`A`, `x1`,
`S_0`), so `AB` reads as A AND B. A longer name such as `Cin` is read whole
when it is listed in `variables`.

## What is computed

`facts` gives, for each output, the minterms, maxterms and don't-cares, the
canonical forms `sum m(...)` and `prod M(...)`, and the minimal sum of
products and product of sums (Quine-McCluskey with an exact cover), with
their numbers of terms and literals.

## Examples

A function given by its minterms with a don't-care, with its canonical forms
and both simplified forms:

```json
{"variables": ["A", "B", "C"],
 "outputs": [{"name": "F", "minterms": [1, 3, 4, 6], "dont_cares": [7]}],
 "show": {"canonical": true, "pos": true}}
```

De Morgan's law checked column by column:

```json
{"variables": ["A", "B"], "outputs": {"X": "(A.B)'", "Y": "A' + B'"},
 "columns": ["A.B", "A'", "B'"], "show": {"minimal": false, "highlight": false}}
```

An exercise:

```json
{"title": "Exercise: complete the truth table", "variables": ["A", "B", "C"],
 "outputs": {"F": "A'B + AC'"}, "statement": true}
```

## Complete example and appearance

**Required:** `outputs`, each with its `expression`, or its `minterms` with `variables`.
Everything else has a default.

```json
{
  "title": "Majority of three voters", "variables": ["A", "B", "C"],
  "outputs": [{"name": "M", "expression": "AB + AC + BC"}],
  "values": "01", "statement": false,
  "show": {"index": true, "steps": true, "minimal": true, "canonical": false, "pos": false, "highlight": true},
  "style": {
    "header": {"fill": "gray!20", "bold": true},
    "highlight": {"show": true, "fill": "green!25"},
    "column_m": {"bold": true},
    "intermediate": {"color": "gray!60!black"},
    "indices": {"color": "gray", "size": 8},
    "inputs": {"color": "blue!80!black"},
    "title": {"size": 12, "bold": true}
  }
}
```

- **Direction and place:** `values` writes 0 and 1, T and F, or true and false.
- **Show or hide:** `show` turns off the index, the intermediate columns or the
  simplified form; `"M": false` leaves the output to fill in.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("truth_table", spec)` lists the
  names of a figure.
- **Names:** `intermediate`, `header`, `indices`, `inputs`, `column_a`, `A`, `column_b`,
  `B`, `C`, `cells`, `row_1`, `row_2`, `outputs`, `M`, `highlight`, `rules`, `results`,
  `expressions`, `title`...

