# `karnaugh_map`: Karnaugh maps

Draws the Karnaugh map of a function of 2, 3 or 4 variables, rows and
columns in Gray code, with its 1s, 0s and don't-cares (X). The groups of a
minimal sum of products (or, with `form: "pos"`, the groups of zeros of a
minimal product of sums) are circled in colour, including groups that wrap
round the edges and the four corners, and the simplified expression is
written under the map with each term in the colour of its group.

## Specification

```json
{"variables": ["A", "B", "C", "D"], "minterms": [0, 2, 5, 7, 8, 10, 13, 15]}
```

| Field | Meaning | Default |
|---|---|---|
| `expression` | Boolean expression, in the syntax of `truth_table` (aliases `expr`, `function`) | |
| `minterms` | cells where the function is 1 (aliases `ones`, `m`) | |
| `dont_cares` | cells that do not matter (aliases `dc`, `d`, `x`) | `[]` |
| `variables` | 2 to 4 names, the first the most significant (alias `inputs`) | the variables of the expression, sorted |
| `name` | name of the function (alias `output`) | `"F"` |
| `form` | `"sop"` groups the ones, `"pos"` groups the zeros | `"sop"` |
| `row_variables` | how many variables go down the side | half, rounded down |
| `statement` | an exercise: the empty map with its labels | `false` |
| `title` | title above the map | none |
| `cell` | size of a cell in cm | 1.1 |
| `show.values` | write 0, 1 and X in the cells | `true` |
| `show.zeros` | write the zeros as well | `true` |
| `show.groups` | circle the groups | `true` |
| `show.result` | the simplified expression under the map | `true` |
| `show.indices` | the minterm number in a corner of each cell | `false` |

Give either `expression` or `minterms`. With four variables A, B, C, D, the
rows are AB = 00, 01, 11, 10 and the columns CD = 00, 01, 11, 10.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## What is computed

`facts` gives the minterms, maxterms and don't-cares, the canonical forms,
each group with its term, its cells, its size and its literals, and the
simplified result with its numbers of terms and literals. The cover is
minimal (Quine-McCluskey prime implicants and an exact search), so the
groups drawn are the essential ones plus the fewest others.

## Examples

Don't-care cells widen the groups; the cell numbers help when the function
was given by its minterms:

```json
{"variables": ["A", "B", "C", "D"], "minterms": [1, 2, 3, 7, 11, 15],
 "dont_cares": [0, 5], "show": {"indices": true}}
```

The product of sums, grouping the zeros:

```json
{"variables": ["A", "B", "C", "D"], "minterms": [0, 1, 2, 5, 8, 9, 10], "form": "pos"}
```

Segment a of a BCD seven-segment decoder, codes 10 to 15 unused:

```json
{"name": "a", "variables": ["A", "B", "C", "D"], "minterms": [0, 2, 3, 5, 6, 7, 8, 9],
 "dont_cares": [10, 11, 12, 13, 14, 15]}
```

## Complete example and appearance

**Required:** `variables` and `minterms` (or `maxterms`, or an `expression`). Everything
else has a default.

```json
{
  "title": "Don't-care cells widen the groups", "name": "F", "variables": ["A", "B", "C", "D"],
  "minterms": [1, 2, 3, 7, 11, 15], "dont_cares": [0, 5], "form": "sop", "statement": false,
  "cell": 1.1,
  "show": {"values": true, "zeros": true, "groups": true, "result": true, "indices": true},
  "style": {
    "ones": {"bold": true, "color": "black"},
    "zeros": {"color": "gray!60"},
    "dont_cares": {"fill": "yellow!40"},
    "indices": {"color": "gray", "size": 6},
    "group_1": {"color": "red!80!black", "width": 1.6},
    "group_2": {"color": "blue!80!black", "width": 1.6, "line": "dashed"},
    "row_codes": {"color": "violet"},
    "column_codes": {"color": "violet"},
    "title": {"size": 12, "bold": true}
  }
}
```

- **Direction and place:** `form` groups the ones (`sop`) or the zeros (`pos`).
- **Show or hide:** `show` turns off the zeros, the groups, the indices or the result;
  `"group_2": false` hides one group.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("karnaugh_map", spec)` lists the
  names of a figure.
- **Names:** `cells`, `dont_cares`, `cell_0`, `cell_5`, `times`, `indices`, `index_0`,
  `ones`, `index_1`, `zeros`, `grid`, `frame`, `column_codes`, `row_codes`, `corner`,
  `variables`, `row_variables`, `AB`, `column_variables`, `CD`, `groups`, `group_1`,
  `group_2`, `result`, `F`, `title`...
