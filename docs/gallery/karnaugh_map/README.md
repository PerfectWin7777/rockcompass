# karnaugh_map

Karnaugh maps of 2 to 4 variables in Gray code: the ones, zeros and don't cares, the groups of a minimal sum of products or product of sums circled in colour, wrapping round the edges

[All the tools](../README.md) · [Guide of `karnaugh_map`](../../../src/rockcompass/tools/karnaugh_map/guide.md)

[Complete](#complete) · [Four variable wrap](#four-variable-wrap) · [Karnaugh statement](#karnaugh-statement) · [Product of sums](#product-of-sums) · [Seven segment a](#seven-segment-a) · [Three variables](#three-variables) · [With dont cares](#with-dont-cares)

## Complete

![karnaugh_map / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Don't-care cells widen the groups",
  "name": "F",
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    1,
    2,
    3,
    7,
    11,
    15
  ],
  "dont_cares": [
    0,
    5
  ],
  "form": "sop",
  "statement": false,
  "cell": 1.1,
  "show": {
    "values": true,
    "zeros": true,
    "groups": true,
    "result": true,
    "indices": true
  },
  "style": {
    "ones": {
      "bold": true,
      "color": "black"
    },
    "zeros": {
      "color": "gray!60"
    },
    "dont_cares": {
      "fill": "yellow!40"
    },
    "indices": {
      "color": "gray",
      "size": 6
    },
    "group_1": {
      "color": "red!80!black",
      "width": 1.6
    },
    "group_2": {
      "color": "blue!80!black",
      "width": 1.6,
      "line": "dashed"
    },
    "row_codes": {
      "color": "violet"
    },
    "column_codes": {
      "color": "violet"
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
    "C",
    "D"
  ],
  "minterms": [
    1,
    2,
    3,
    7,
    11,
    15
  ],
  "maxterms": [
    4,
    6,
    8,
    9,
    10,
    12,
    13,
    14
  ],
  "dont_cares": [
    0,
    5
  ],
  "canonical_sop": "sum m(1, 2, 3, 7, 11, 15) + d(0, 5)",
  "canonical_pos": "product M(4, 6, 8, 9, 10, 12, 13, 14)",
  "minimal_sop": "CD + A'B'",
  "minimal_pos": "(A' + C).(A' + D).(B' + D)",
  "terms": 2,
  "literals": 4,
  "form": "sop",
  "rows": [
    "A",
    "B"
  ],
  "columns": [
    "C",
    "D"
  ],
  "groups": [
    {
      "term": "CD",
      "cells": [
        3,
        7,
        11,
        15
      ],
      "size": 4,
      "literals": 2
    },
    {
      "term": "A'B'",
      "cells": [
        0,
        1,
        2,
        3
      ],
      "size": 4,
      "literals": 2
    }
  ],
  "result": "CD + A'B'"
}
```

</details>

## Four variable wrap

![karnaugh_map / four_variable_wrap](four_variable_wrap.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Four corners and wrapped edges",
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    0,
    2,
    5,
    7,
    8,
    10,
    13,
    15
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    0,
    2,
    5,
    7,
    8,
    10,
    13,
    15
  ],
  "maxterms": [
    1,
    3,
    4,
    6,
    9,
    11,
    12,
    14
  ],
  "dont_cares": [],
  "canonical_sop": "sum m(0, 2, 5, 7, 8, 10, 13, 15)",
  "canonical_pos": "product M(1, 3, 4, 6, 9, 11, 12, 14)",
  "minimal_sop": "BD + B'D'",
  "minimal_pos": "(B' + D).(B + D')",
  "terms": 2,
  "literals": 4,
  "form": "sop",
  "rows": [
    "A",
    "B"
  ],
  "columns": [
    "C",
    "D"
  ],
  "groups": [
    {
      "term": "BD",
      "cells": [
        5,
        7,
        13,
        15
      ],
      "size": 4,
      "literals": 2
    },
    {
      "term": "B'D'",
      "cells": [
        0,
        2,
        8,
        10
      ],
      "size": 4,
      "literals": 2
    }
  ],
  "result": "BD + B'D'"
}
```

</details>

## Karnaugh statement

![karnaugh_map / karnaugh_statement](karnaugh_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: fill the map and simplify F",
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    4,
    5,
    6,
    7,
    12,
    13
  ],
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
    "C",
    "D"
  ],
  "minterms": [
    4,
    5,
    6,
    7,
    12,
    13
  ],
  "maxterms": [
    0,
    1,
    2,
    3,
    8,
    9,
    10,
    11,
    14,
    15
  ],
  "dont_cares": [],
  "canonical_sop": "sum m(4, 5, 6, 7, 12, 13)",
  "canonical_pos": "product M(0, 1, 2, 3, 8, 9, 10, 11, 14, 15)",
  "minimal_sop": "A'B + BC'",
  "minimal_pos": "B.(A' + C')",
  "terms": 2,
  "literals": 4,
  "form": "sop",
  "rows": [
    "A",
    "B"
  ],
  "columns": [
    "C",
    "D"
  ],
  "groups": [
    {
      "term": "A'B",
      "cells": [
        4,
        5,
        6,
        7
      ],
      "size": 4,
      "literals": 2
    },
    {
      "term": "BC'",
      "cells": [
        4,
        5,
        12,
        13
      ],
      "size": 4,
      "literals": 2
    }
  ],
  "result": "A'B + BC'"
}
```

</details>

## Product of sums

![karnaugh_map / product_of_sums](product_of_sums.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Grouping the zeros: product of sums",
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    0,
    1,
    2,
    5,
    8,
    9,
    10
  ],
  "form": "pos"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    0,
    1,
    2,
    5,
    8,
    9,
    10
  ],
  "maxterms": [
    3,
    4,
    6,
    7,
    11,
    12,
    13,
    14,
    15
  ],
  "dont_cares": [],
  "canonical_sop": "sum m(0, 1, 2, 5, 8, 9, 10)",
  "canonical_pos": "product M(3, 4, 6, 7, 11, 12, 13, 14, 15)",
  "minimal_sop": "B'D' + B'C' + A'C'D",
  "minimal_pos": "(A' + B').(B' + D).(C' + D')",
  "terms": 3,
  "literals": 7,
  "form": "pos",
  "rows": [
    "A",
    "B"
  ],
  "columns": [
    "C",
    "D"
  ],
  "groups": [
    {
      "term": "(A' + B')",
      "cells": [
        12,
        13,
        14,
        15
      ],
      "size": 4,
      "literals": 2
    },
    {
      "term": "(B' + D)",
      "cells": [
        4,
        6,
        12,
        14
      ],
      "size": 4,
      "literals": 2
    },
    {
      "term": "(C' + D')",
      "cells": [
        3,
        7,
        11,
        15
      ],
      "size": 4,
      "literals": 2
    }
  ],
  "result": "(A' + B').(B' + D).(C' + D')"
}
```

</details>

## Seven segment a

![karnaugh_map / seven_segment_a](seven_segment_a.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Segment a of a BCD seven-segment decoder",
  "name": "a",
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    0,
    2,
    3,
    5,
    6,
    7,
    8,
    9
  ],
  "dont_cares": [
    10,
    11,
    12,
    13,
    14,
    15
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    0,
    2,
    3,
    5,
    6,
    7,
    8,
    9
  ],
  "maxterms": [
    1,
    4
  ],
  "dont_cares": [
    10,
    11,
    12,
    13,
    14,
    15
  ],
  "canonical_sop": "sum m(0, 2, 3, 5, 6, 7, 8, 9) + d(10, 11, 12, 13, 14, 15)",
  "canonical_pos": "product M(1, 4)",
  "minimal_sop": "A + C + BD + B'D'",
  "minimal_pos": "(B' + C + D).(A + B + C + D')",
  "terms": 4,
  "literals": 6,
  "form": "sop",
  "rows": [
    "A",
    "B"
  ],
  "columns": [
    "C",
    "D"
  ],
  "groups": [
    {
      "term": "A",
      "cells": [
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15
      ],
      "size": 8,
      "literals": 1
    },
    {
      "term": "C",
      "cells": [
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15
      ],
      "size": 8,
      "literals": 1
    },
    {
      "term": "BD",
      "cells": [
        5,
        7,
        13,
        15
      ],
      "size": 4,
      "literals": 2
    },
    {
      "term": "B'D'",
      "cells": [
        0,
        2,
        8,
        10
      ],
      "size": 4,
      "literals": 2
    }
  ],
  "result": "A + C + BD + B'D'"
}
```

</details>

## Three variables

![karnaugh_map / three_variables](three_variables.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "F",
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
  "minterms": [
    2,
    3,
    5,
    6,
    7
  ],
  "maxterms": [
    0,
    1,
    4
  ],
  "dont_cares": [],
  "canonical_sop": "sum m(2, 3, 5, 6, 7)",
  "canonical_pos": "product M(0, 1, 4)",
  "minimal_sop": "B + AC",
  "minimal_pos": "(A + B).(B + C)",
  "terms": 2,
  "literals": 3,
  "form": "sop",
  "rows": [
    "A"
  ],
  "columns": [
    "B",
    "C"
  ],
  "groups": [
    {
      "term": "B",
      "cells": [
        2,
        3,
        6,
        7
      ],
      "size": 4,
      "literals": 1
    },
    {
      "term": "AC",
      "cells": [
        5,
        7
      ],
      "size": 2,
      "literals": 2
    }
  ],
  "result": "B + AC"
}
```

</details>

## With dont cares

![karnaugh_map / with_dont_cares](with_dont_cares.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Don't-care cells widen the groups",
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    1,
    2,
    3,
    7,
    11,
    15
  ],
  "dont_cares": [
    0,
    5
  ],
  "show": {
    "indices": true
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
    "C",
    "D"
  ],
  "minterms": [
    1,
    2,
    3,
    7,
    11,
    15
  ],
  "maxterms": [
    4,
    6,
    8,
    9,
    10,
    12,
    13,
    14
  ],
  "dont_cares": [
    0,
    5
  ],
  "canonical_sop": "sum m(1, 2, 3, 7, 11, 15) + d(0, 5)",
  "canonical_pos": "product M(4, 6, 8, 9, 10, 12, 13, 14)",
  "minimal_sop": "CD + A'B'",
  "minimal_pos": "(A' + C).(A' + D).(B' + D)",
  "terms": 2,
  "literals": 4,
  "form": "sop",
  "rows": [
    "A",
    "B"
  ],
  "columns": [
    "C",
    "D"
  ],
  "groups": [
    {
      "term": "CD",
      "cells": [
        3,
        7,
        11,
        15
      ],
      "size": 4,
      "literals": 2
    },
    {
      "term": "A'B'",
      "cells": [
        0,
        1,
        2,
        3
      ],
      "size": 4,
      "literals": 2
    }
  ],
  "result": "CD + A'B'"
}
```

</details>
