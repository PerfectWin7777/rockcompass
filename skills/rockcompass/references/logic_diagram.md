# `logic_diagram`: logic gate diagrams

Draws the gate diagram (logigram) of one or more Boolean functions: input
rails on the left with their complements through NOT gates, the gates of
each output in columns, and the output written on the right. The gates
follow the expression as written, or its simplified form, or are converted
to NAND gates only or NOR gates only. Symbols are ANSI (American), IEC
(European rectangles with &, >=1, =1) or IEEE.

## Specification

```json
{"title": "Full adder", "variables": ["A", "B", "Cin"],
 "outputs": {"S": "A xor B xor Cin", "Cout": "A.B + Cin.(A xor B)"},
 "style": "european", "show": {"labels": true}}
```

| Field | Meaning | Default |
|---|---|---|
| `outputs` | list of outputs or dict `{"name": "expression"}`, at most 4 (alias `functions`) | required |
| `outputs[].expression` | Boolean expression, in the syntax of `truth_table` | |
| `outputs[].minterms`, `outputs[].dont_cares` | the output given by its minterms (always simplified) | |
| `expression` | a single output F at the top level | |
| `variables` | input names, at most 8 (alias `inputs`) | the variables of the expressions, sorted |
| `simplify` | draw the minimal sum of products instead of the expression as written | `false` |
| `gates` | `"any"`, or `"nand"` / `"nor"` for the simplified function with NAND or NOR gates only | `"any"` |
| `style` | `"american"` (alias `ansi`), `"european"` (aliases `iec`, `din`) or `"ieee"` | `"american"` |
| `statement` | an exercise: the circuit drawn, the outputs written `F = ?` | `false` |
| `title` | title above the diagram | none |
| `show.labels` | the expression on the output of every inner gate | `false` |
| `show.result` | the full expression at each output | `true` |
| `show.rails` | vertical input rails with their complements; `false` gives one terminal per input | `true` |

With `gates: "nand"` the function is simplified to a sum of products and
drawn as two levels of NAND gates (De Morgan), complements made with NAND
gates whose inputs are tied. With `gates: "nor"` the product of sums is
drawn with NOR gates.

## What is computed

`facts` gives the expression drawn for each output, the number of gates of
each kind, the total number of gates and of gate inputs, the inputs that
need a complement, and the number of levels.

## Examples

The same function as written and with NAND gates only:

```json
{"expression": "A'B + AC + BC'"}
```

```json
{"expression": "A'B + AC + BC'", "gates": "nand"}
```

An exercise: find the output of the circuit.

```json
{"title": "Exercise: write the output of this circuit", "expression": "(A + B).C'", "statement": true}
```
