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
