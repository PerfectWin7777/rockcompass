# `table`: tables of values and data tables

Draws a table with LaTeX `tabular`: a table of values of a function, a
statistics table, a table of measurements or of material properties.

## Specification

```json
{
  "style": "modern",
  "table_config": {"title": "Test scores of a class of 40 students", "column_alignments": "lccc"},
  "rows": [
    {"type": "header", "cells": ["Score range", "Count", "Frequency (%)", "Cumulative count"]},
    {"type": "data_row", "cells": ["[0, 25)", "4", "10", "4"]},
    {"type": "footer", "cells": ["Total", "40", "100", ""]}
  ]
}
```

| Field | Required | Meaning |
| --- | --- | --- |
| `style` | no (`"modern"`) | `"modern"`: horizontal rules only (booktabs), the look of scientific papers. `"classic_grid"`: every cell has a border, the look of school exercises. |
| `bold_header` | no (`true`) | Typeset header cells in bold. |
| `table_config.title` | no | Caption printed above the table. |
| `table_config.column_alignments` | no | One letter per column: `l`, `c` or `r` (e.g. `"lrrr"`). Default: everything centred. |
| `rows[].type` | no (`"data_row"`) | `"header"`, `"data_row"` or `"footer"` (a footer is separated by a rule). |
| `rows[].cells` | yes | Cell texts. A cell that starts with `$` is LaTeX math and is kept as is (`"$x^2$"`); any other cell is plain text and is escaped, so `%`, `&`, `_`, `#` are safe. |

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Rules checked before drawing

- every row has the same number of cells;
- `column_alignments` gives exactly one alignment per column.

## Computed facts

`columns`, the number of `header_rows`, `data_rows` and `footer_rows`, and for
every column whose data cells are all numbers: `sum`, `mean`, `min` and `max`
(under `numeric_columns`, keyed by the header text).

## Tips

- For a table of values, use `"classic_grid"` and put `$x$` and `$f(x)$` in the
  first column, with one column per value.
- Use the `footer` row type for totals.

More examples: `examples/` next to this guide.

## Complete example and appearance

**Required:** `rows`, each with its `type` and its `cells`. Everything else has a
default.

```json
{
  "bold_header": true,
  "table_config": {"column_alignments": "lccc", "title": "Test scores of a class of 40 students"},
  "rows": [
    {"type": "header", "cells": ["Score range", "Count", "Frequency (%)", "Cumulative count"]},
    {"type": "data_row", "cells": ["[0, 25)", "4", "10", "4"]},
    {"type": "data_row", "cells": ["[25, 50)", "12", "30", "16"]},
    {"type": "data_row", "cells": ["[50, 75)", "18", "45", "34"]},
    {"type": "data_row", "cells": ["[75, 100]", "6", "15", "40"]},
    {"type": "footer", "cells": ["Total", "40", "100", ""]}
  ],
  "style": {
    "preset": "modern",
    "header": {"fill": "blue!70!black", "color": "white", "bold": true},
    "row_3": {"fill": "yellow!35"},
    "B_4": {"color": "red!80!black", "bold": true},
    "column_4": {"italic": true}, "footer": {"fill": "gray!15"}, "A_1": {"label": "Score"},
    "title": {"size": 12}
  }
}
```

- **Direction and place:** `column_alignments` sets each column (`l`, `c`, `r`).
- **Show or hide:** `"B_2": false` empties one cell, `"row_4": false` one row,
  `"column_4": false` one column: a table to fill in.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("table", spec)` lists the names
  of a figure.
- **Names:** `title`, `header`, `row_1`, `column_1`, `A_1`, `column_2`, `B_1`, `C_1`,
  `D_1`, `cells`, `row_2`, `A_2`, `B_2`, `C_2`, `D_2`, `A_3`, `B_3`, `C_3`, `D_3`,
  `A_4`, `B_4`, `C_4`, `D_4`, `A_5`, `B_5`, `C_5`, `D_5`, `footer`, `A_6`, `B_6`, `C_6`,
  `D_6`, `rules`...
