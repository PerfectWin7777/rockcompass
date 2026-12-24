# table

Tables of values and data tables, with rules or a full grid.

[All the tools](../README.md) · [Guide of `table`](../../../src/rockcompass/tools/table/guide.md)

[Complete](#complete) · [Grade distribution](#grade-distribution) · [Material properties](#material-properties) · [Values of a function](#values-of-a-function)

## Complete

![table / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "bold_header": true,
  "table_config": {
    "column_alignments": "lccc",
    "title": "Test scores of a class of 40 students"
  },
  "rows": [
    {
      "type": "header",
      "cells": [
        "Score range",
        "Count",
        "Frequency (%)",
        "Cumulative count"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[0, 25)",
        "4",
        "10",
        "4"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[25, 50)",
        "12",
        "30",
        "16"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[50, 75)",
        "18",
        "45",
        "34"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[75, 100]",
        "6",
        "15",
        "40"
      ]
    },
    {
      "type": "footer",
      "cells": [
        "Total",
        "40",
        "100",
        ""
      ]
    }
  ],
  "style": {
    "preset": "modern",
    "header": {
      "fill": "blue!70!black",
      "color": "white",
      "bold": true
    },
    "row_3": {
      "fill": "yellow!35"
    },
    "B_4": {
      "color": "red!80!black",
      "bold": true
    },
    "column_4": {
      "italic": true
    },
    "footer": {
      "fill": "gray!15"
    },
    "A_1": {
      "label": "Score"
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
  "columns": 4,
  "header_rows": 1,
  "data_rows": 4,
  "footer_rows": 1,
  "numeric_columns": {
    "Count": {
      "sum": 40.0,
      "mean": 10.0,
      "min": 4.0,
      "max": 18.0
    },
    "Frequency (%)": {
      "sum": 100.0,
      "mean": 25.0,
      "min": 10.0,
      "max": 45.0
    },
    "Cumulative count": {
      "sum": 94.0,
      "mean": 23.5,
      "min": 4.0,
      "max": 40.0
    }
  }
}
```

</details>

## Grade distribution

![table / grade_distribution](grade_distribution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "modern",
  "table_config": {
    "title": "Test scores of a class of 40 students",
    "column_alignments": "lccc"
  },
  "rows": [
    {
      "type": "header",
      "cells": [
        "Score range",
        "Count",
        "Frequency (%)",
        "Cumulative count"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[0, 25)",
        "4",
        "10",
        "4"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[25, 50)",
        "12",
        "30",
        "16"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[50, 75)",
        "18",
        "45",
        "34"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[75, 100]",
        "6",
        "15",
        "40"
      ]
    },
    {
      "type": "footer",
      "cells": [
        "Total",
        "40",
        "100",
        ""
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "columns": 4,
  "header_rows": 1,
  "data_rows": 4,
  "footer_rows": 1,
  "numeric_columns": {
    "Count": {
      "sum": 40.0,
      "mean": 10.0,
      "min": 4.0,
      "max": 18.0
    },
    "Frequency (%)": {
      "sum": 100.0,
      "mean": 25.0,
      "min": 10.0,
      "max": 45.0
    },
    "Cumulative count": {
      "sum": 94.0,
      "mean": 23.5,
      "min": 4.0,
      "max": 40.0
    }
  }
}
```

</details>

## Material properties

![table / material_properties](material_properties.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "modern",
  "table_config": {
    "title": "Mechanical properties of common materials",
    "column_alignments": "lrrr"
  },
  "rows": [
    {
      "type": "header",
      "cells": [
        "Material",
        "$E$ (GPa)",
        "$\\rho$ (kg/m$^3$)",
        "$\\sigma_y$ (MPa)"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "Structural steel S235",
        "210",
        "7850",
        "235"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "Aluminium 6061-T6",
        "69",
        "2700",
        "276"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "Titanium Ti-6Al-4V",
        "114",
        "4430",
        "880"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "Copper C11000 (annealed)",
        "117",
        "8940",
        "69"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "columns": 4,
  "header_rows": 1,
  "data_rows": 4,
  "footer_rows": 0,
  "numeric_columns": {
    "$E$ (GPa)": {
      "sum": 510.0,
      "mean": 127.5,
      "min": 69.0,
      "max": 210.0
    },
    "$\\rho$ (kg/m$^3$)": {
      "sum": 23920.0,
      "mean": 5980.0,
      "min": 2700.0,
      "max": 8940.0
    },
    "$\\sigma_y$ (MPa)": {
      "sum": 1460.0,
      "mean": 365.0,
      "min": 69.0,
      "max": 880.0
    }
  }
}
```

</details>

## Values of a function

![table / values_of_a_function](values_of_a_function.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "classic_grid",
  "rows": [
    {
      "type": "header",
      "cells": [
        "$x$",
        "$-2$",
        "$-1$",
        "$0$",
        "$1$",
        "$2$",
        "$3$"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "$f(x) = x^2 - 2x$",
        "$8$",
        "$3$",
        "$0$",
        "$-1$",
        "$0$",
        "$3$"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "columns": 7,
  "header_rows": 1,
  "data_rows": 1,
  "footer_rows": 0,
  "numeric_columns": {
    "$-2$": {
      "sum": 8.0,
      "mean": 8.0,
      "min": 8.0,
      "max": 8.0
    },
    "$-1$": {
      "sum": 3.0,
      "mean": 3.0,
      "min": 3.0,
      "max": 3.0
    },
    "$0$": {
      "sum": 0.0,
      "mean": 0.0,
      "min": 0.0,
      "max": 0.0
    },
    "$1$": {
      "sum": -1.0,
      "mean": -1.0,
      "min": -1.0,
      "max": -1.0
    },
    "$2$": {
      "sum": 0.0,
      "mean": 0.0,
      "min": 0.0,
      "max": 0.0
    },
    "$3$": {
      "sum": 3.0,
      "mean": 3.0,
      "min": 3.0,
      "max": 3.0
    }
  }
}
```

</details>
