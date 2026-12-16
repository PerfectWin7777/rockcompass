# <img src="../assets/rockcompass_icon.png" width="36" align="center" alt=""> RockCompass gallery

Every figure on this page was drawn by RockCompass from the JSON shown under it,
with `rockcompass draw <tool> <spec.json> -o figure.png`. The same JSON files ship
with the package: `rockcompass example <tool> <name>` prints any of them.

Regenerate this page with `python scripts/build_gallery.py`.

| Tool | Examples |
| --- | --- |
| [`circuit`](#circuit) | [Parallel motor](#circuit-parallel-motor), [Rc charging](#circuit-rc-charging), [Rlc oscilloscope](#circuit-rlc-oscilloscope), [Series lamp](#circuit-series-lamp) |
| [`graph`](#graph) | [Directed cycle](#graph-directed-cycle), [Undirected k4](#graph-undirected-k4), [Weighted digraph](#graph-weighted-digraph) |
| [`sign`](#sign) | [Hatched domain](#sign-hatched-domain), [Quadratic product](#sign-quadratic-product), [Rational function](#sign-rational-function) |
| [`table`](#table) | [Grade distribution](#table-grade-distribution), [Material properties](#table-material-properties), [Values of a function](#table-values-of-a-function) |
| [`variation`](#variation) | [Cubic inflection](#variation-cubic-inflection), [Intermediate value theorem](#variation-intermediate-value-theorem), [Logarithm](#variation-logarithm), [Rational asymptote](#variation-rational-asymptote), [Square without derivative](#variation-square-without-derivative) |

## circuit

Electrical circuits: resistors, capacitors, coils, sources, meters, switches, oscilloscope.

<a id="circuit-parallel-motor"></a>
### Parallel motor

![circuit / parallel_motor](circuit/parallel_motor.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 1.1
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "N1",
      "coords": [
        3,
        3
      ]
    },
    {
      "id": "C",
      "coords": [
        6,
        3
      ]
    },
    {
      "id": "D",
      "coords": [
        6,
        0
      ]
    },
    {
      "id": "N2",
      "coords": [
        3,
        0
      ]
    },
    {
      "id": "F",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "F",
      "to_node": "A",
      "component": "battery",
      "label": "E",
      "value": "12\\,\\mathrm{V}"
    },
    {
      "from_node": "A",
      "to_node": "N1",
      "component": "switch_closed",
      "label": "K",
      "current": {
        "label": "I",
        "direction": "forward"
      }
    },
    {
      "from_node": "N1",
      "to_node": "C",
      "component": "wire"
    },
    {
      "from_node": "N1",
      "to_node": "N2",
      "component": "motor",
      "label": "M"
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "resistor",
      "label": "R",
      "value": "100\\,\\Omega",
      "voltage": {
        "label": "U_R",
        "direction": "backward"
      }
    },
    {
      "from_node": "D",
      "to_node": "N2",
      "component": "wire"
    },
    {
      "from_node": "N2",
      "to_node": "F",
      "component": "wire"
    }
  ],
  "junction_dots": [
    "N1",
    "N2"
  ],
  "node_labels": [
    {
      "node_id": "N1",
      "label": "N_1",
      "position": "above"
    },
    {
      "node_id": "N2",
      "label": "N_2",
      "position": "below"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "motor": 1,
    "resistor": 1,
    "switch_closed": 1
  },
  "sources": 1,
  "independent_loops": 2,
  "connected_parts": 1,
  "open_switch": false
}
```

</details>

<a id="circuit-rc-charging"></a>
### Rc charging

![circuit / rc_charging](circuit/rc_charging.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "nodes": [
    {
      "id": "P",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "Q",
      "coords": [
        4,
        3
      ]
    },
    {
      "id": "S",
      "coords": [
        4,
        0
      ]
    },
    {
      "id": "N",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "N",
      "to_node": "P",
      "component": "battery",
      "label": "E",
      "value": "12\\,\\mathrm{V}"
    },
    {
      "from_node": "P",
      "to_node": "Q",
      "component": "switch_open",
      "label": "K"
    },
    {
      "from_node": "Q",
      "to_node": "S",
      "component": "resistor",
      "label": "R",
      "current": {
        "label": "i",
        "direction": "forward"
      },
      "voltage": {
        "label": "u_R",
        "direction": "forward"
      }
    },
    {
      "from_node": "S",
      "to_node": "N",
      "component": "capacitor",
      "label": "C",
      "voltage": {
        "label": "u_C",
        "direction": "forward"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "capacitor": 1,
    "resistor": 1,
    "switch_open": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": true
}
```

</details>

<a id="circuit-rlc-oscilloscope"></a>
### Rlc oscilloscope

![circuit / rlc_oscilloscope](circuit/rlc_oscilloscope.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 1.0
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "B",
      "coords": [
        4,
        3
      ]
    },
    {
      "id": "C",
      "coords": [
        8,
        3
      ]
    },
    {
      "id": "D",
      "coords": [
        8,
        0
      ]
    },
    {
      "id": "M",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "A",
      "to_node": "B",
      "component": "resistor",
      "label": "R",
      "value": "50\\,\\Omega",
      "current": {
        "label": "i(t)",
        "direction": "forward"
      },
      "voltage": {
        "label": "u_R(t)",
        "direction": "forward"
      }
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "inductor",
      "label": "L",
      "value": "0.1\\,\\mathrm{H}"
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "capacitor",
      "label": "C",
      "value": "10\\,\\mu\\mathrm{F}"
    },
    {
      "from_node": "D",
      "to_node": "M",
      "component": "wire"
    },
    {
      "from_node": "M",
      "to_node": "A",
      "component": "ac_generator",
      "label": "\\text{Signal generator}"
    }
  ],
  "special_markers": [
    {
      "at_node": "M",
      "marker_type": "ground"
    },
    {
      "at_node": "A",
      "marker_type": "oscilloscope_ch1"
    },
    {
      "at_node": "B",
      "marker_type": "oscilloscope_ch2"
    }
  ],
  "node_labels": [
    {
      "node_id": "A",
      "label": "A",
      "position": "left"
    },
    {
      "node_id": "B",
      "label": "B",
      "position": "below"
    },
    {
      "node_id": "M",
      "label": "M",
      "position": "left"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "ac_generator": 1,
    "capacitor": 1,
    "inductor": 1,
    "resistor": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false
}
```

</details>

<a id="circuit-series-lamp"></a>
### Series lamp

![circuit / series_lamp](circuit/series_lamp.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 1.0
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "B",
      "coords": [
        4,
        3
      ]
    },
    {
      "id": "C",
      "coords": [
        4,
        0
      ]
    },
    {
      "id": "D",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "D",
      "to_node": "A",
      "component": "battery",
      "label": "E",
      "value": "6\\,\\mathrm{V}"
    },
    {
      "from_node": "A",
      "to_node": "B",
      "component": "switch_closed",
      "label": "K"
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "resistor",
      "label": "R",
      "value": "100\\,\\Omega"
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "lamp",
      "label": "L"
    }
  ],
  "node_labels": [
    {
      "node_id": "A",
      "label": "A",
      "position": "above left"
    },
    {
      "node_id": "B",
      "label": "B",
      "position": "above right"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "lamp": 1,
    "resistor": 1,
    "switch_closed": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false
}
```

</details>

## graph

Graphs (vertices and edges), directed or not, weighted or not.

<a id="graph-directed-cycle"></a>
### Directed cycle

![graph / directed_cycle](graph/directed_cycle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "Normal",
  "nodes": [
    {
      "id": "A",
      "label": "A",
      "x": 0,
      "y": 0
    },
    {
      "id": "B",
      "label": "B",
      "x": 4,
      "y": 0
    },
    {
      "id": "C",
      "label": "C",
      "x": 2,
      "y": 3
    }
  ],
  "edges": [
    {
      "source": "A",
      "target": "B"
    },
    {
      "source": "B",
      "target": "C"
    },
    {
      "source": "C",
      "target": "A",
      "style_options": "bend right=20"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vertices": 3,
  "edges": 3,
  "directed": true,
  "degree": {
    "A": 2,
    "B": 2,
    "C": 2
  },
  "out_degree": {
    "A": 1,
    "B": 1,
    "C": 1
  },
  "in_degree": {
    "A": 1,
    "B": 1,
    "C": 1
  }
}
```

</details>

<a id="graph-undirected-k4"></a>
### Undirected k4

![graph / undirected_k4](graph/undirected_k4.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "Shade",
  "nodes": [
    {
      "id": "v1",
      "label": "v_1",
      "x": 0,
      "y": 0
    },
    {
      "id": "v2",
      "label": "v_2",
      "x": 3,
      "y": 0
    },
    {
      "id": "v3",
      "label": "v_3",
      "x": 3,
      "y": 3
    },
    {
      "id": "v4",
      "label": "v_4",
      "x": 0,
      "y": 3
    }
  ],
  "edges": [
    {
      "source": "v1",
      "target": "v2",
      "directed": false
    },
    {
      "source": "v2",
      "target": "v3",
      "directed": false
    },
    {
      "source": "v3",
      "target": "v4",
      "directed": false
    },
    {
      "source": "v4",
      "target": "v1",
      "directed": false
    },
    {
      "source": "v1",
      "target": "v3",
      "directed": false
    },
    {
      "source": "v2",
      "target": "v4",
      "directed": false
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vertices": 4,
  "edges": 6,
  "directed": false,
  "degree": {
    "v1": 3,
    "v2": 3,
    "v3": 3,
    "v4": 3
  }
}
```

</details>

<a id="graph-weighted-digraph"></a>
### Weighted digraph

![graph / weighted_digraph](graph/weighted_digraph.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "Normal",
  "nodes": [
    {
      "id": "a",
      "label": "a",
      "x": 0,
      "y": 2
    },
    {
      "id": "b",
      "label": "b",
      "x": 2,
      "y": 3.5
    },
    {
      "id": "c",
      "label": "c",
      "x": 5,
      "y": 3.5
    },
    {
      "id": "d",
      "label": "d",
      "x": 2.5,
      "y": 2
    },
    {
      "id": "e",
      "label": "e",
      "x": 1.5,
      "y": 0
    },
    {
      "id": "f",
      "label": "f",
      "x": 4,
      "y": 0
    },
    {
      "id": "g",
      "label": "g",
      "x": 6,
      "y": 0.5
    },
    {
      "id": "h",
      "label": "h",
      "x": 6,
      "y": 2.5
    }
  ],
  "edges": [
    {
      "source": "a",
      "target": "b",
      "weight": "8"
    },
    {
      "source": "a",
      "target": "d",
      "weight": "3"
    },
    {
      "source": "a",
      "target": "e",
      "weight": "2"
    },
    {
      "source": "b",
      "target": "d",
      "weight": "1"
    },
    {
      "source": "c",
      "target": "b",
      "weight": "1",
      "style_options": "bend right=15"
    },
    {
      "source": "d",
      "target": "c",
      "weight": "3"
    },
    {
      "source": "d",
      "target": "f",
      "weight": "2"
    },
    {
      "source": "f",
      "target": "e",
      "weight": "7",
      "style_options": "bend left=15"
    },
    {
      "source": "f",
      "target": "g",
      "weight": "1"
    },
    {
      "source": "f",
      "target": "h",
      "weight": "3"
    },
    {
      "source": "h",
      "target": "c",
      "weight": "5"
    },
    {
      "source": "g",
      "target": "h",
      "weight": "1"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vertices": 8,
  "edges": 12,
  "directed": true,
  "degree": {
    "a": 3,
    "b": 3,
    "c": 3,
    "d": 4,
    "e": 2,
    "f": 4,
    "g": 2,
    "h": 3
  },
  "out_degree": {
    "a": 3,
    "b": 1,
    "c": 1,
    "d": 2,
    "e": 0,
    "f": 3,
    "g": 1,
    "h": 1
  },
  "in_degree": {
    "a": 0,
    "b": 2,
    "c": 2,
    "d": 2,
    "e": 2,
    "f": 1,
    "g": 1,
    "h": 2
  },
  "total_weight": 37.0
}
```

</details>

## sign

Sign tables: the sign of each factor and of the whole expression.

<a id="sign-hatched-domain"></a>
### Hatched domain

![sign / hatched_domain](sign/hatched_domain.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "options": [
    "lgt=2.5",
    "espcl=2"
  ],
  "studied_function": "h(x) = \\sqrt{x^2-1}",
  "x_values": [
    "-\\infty",
    "-1",
    "1",
    "+\\infty"
  ],
  "lines": [
    {
      "label": "x^2-1",
      "contents": [
        "+",
        "-",
        "+"
      ],
      "separators": [
        "",
        "z",
        "z",
        ""
      ]
    },
    {
      "label": "\\sqrt{x^2-1}",
      "height": 1.2,
      "contents": [
        "+",
        "h",
        "+"
      ],
      "separators": [
        "",
        "z",
        "z",
        ""
      ],
      "is_conclusion": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "expression": "h(x) = \\sqrt{x^2-1}",
  "zeros": [
    "-1",
    "1"
  ],
  "forbidden_values": [],
  "positive_on": [
    "(-\\infty, -1)",
    "(1, +\\infty)"
  ],
  "negative_on": []
}
```

</details>

<a id="sign-quadratic-product"></a>
### Quadratic product

![sign / quadratic_product](sign/quadratic_product.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "studied_function": "g(x) = (x+3)(2-x)",
  "x_values": [
    "-\\infty",
    "-3",
    "2",
    "+\\infty"
  ],
  "lines": [
    {
      "label": "x+3",
      "contents": [
        "-",
        "+",
        "+"
      ],
      "separators": [
        "",
        "z",
        "t",
        ""
      ]
    },
    {
      "label": "2-x",
      "contents": [
        "+",
        "+",
        "-"
      ],
      "separators": [
        "",
        "t",
        "z",
        ""
      ]
    },
    {
      "label": "(x+3)(2-x)",
      "contents": [
        "-",
        "+",
        "-"
      ],
      "separators": [
        "",
        "z",
        "z",
        ""
      ],
      "is_conclusion": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "expression": "g(x) = (x+3)(2-x)",
  "zeros": [
    "-3",
    "2"
  ],
  "forbidden_values": [],
  "positive_on": [
    "(-3, 2)"
  ],
  "negative_on": [
    "(-\\infty, -3)",
    "(2, +\\infty)"
  ]
}
```

</details>

<a id="sign-rational-function"></a>
### Rational function

![sign / rational_function](sign/rational_function.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "studied_function": "f(x) = \\frac{x-1}{x+2}",
  "x_values": [
    "-\\infty",
    "-2",
    "1",
    "+\\infty"
  ],
  "lines": [
    {
      "label": "x-1",
      "contents": [
        "-",
        "-",
        "+"
      ],
      "separators": [
        "",
        "t",
        "z",
        ""
      ]
    },
    {
      "label": "x+2",
      "contents": [
        "-",
        "+",
        "+"
      ],
      "separators": [
        "",
        "z",
        "t",
        ""
      ]
    },
    {
      "label": "\\frac{x-1}{x+2}",
      "height": 1.5,
      "contents": [
        "+",
        "-",
        "+"
      ],
      "separators": [
        "",
        "d",
        "z",
        ""
      ],
      "is_conclusion": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "expression": "f(x) = \\frac{x-1}{x+2}",
  "zeros": [
    "1"
  ],
  "forbidden_values": [
    "-2"
  ],
  "positive_on": [
    "(-\\infty, -2)",
    "(1, +\\infty)"
  ],
  "negative_on": [
    "(-2, 1)"
  ]
}
```

</details>

## table

Tables of values and data tables, with rules or a full grid.

<a id="table-grade-distribution"></a>
### Grade distribution

![table / grade_distribution](table/grade_distribution.png)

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

<a id="table-material-properties"></a>
### Material properties

![table / material_properties](table/material_properties.png)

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

<a id="table-values-of-a-function"></a>
### Values of a function

![table / values_of_a_function](table/values_of_a_function.png)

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

## variation

Variation tables: derivative sign, arrows, extrema, asymptotes, forbidden values.

<a id="variation-cubic-inflection"></a>
### Cubic inflection

![variation / cubic_inflection](variation/cubic_inflection.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f'(x)": 1,
    "f(x)": 2.5
  },
  "x_values": [
    "-\\infty",
    "+\\infty"
  ],
  "lines": [
    {
      "type": "sign",
      "contents": [
        "+"
      ],
      "separators": [
        "",
        ""
      ]
    },
    {
      "type": "variation",
      "points": [
        {
          "type": "start",
          "y": "-\\infty"
        },
        {
          "type": "end",
          "y": "+\\infty"
        }
      ]
    }
  ],
  "intermediate_values": [
    {
      "on_interval": [
        "-\\infty",
        "+\\infty"
      ],
      "position": 0.5,
      "point_x": "0",
      "point_y": "0"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(-\\infty, +\\infty)"
  ],
  "decreasing_on": [],
  "extrema": [],
  "vertical_asymptotes": [],
  "limits": {
    "x -> -\\infty": "-\\infty",
    "x -> +\\infty": "+\\infty"
  }
}
```

</details>

<a id="variation-intermediate-value-theorem"></a>
### Intermediate value theorem

![variation / intermediate_value_theorem](variation/intermediate_value_theorem.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f'(x)": 1,
    "f(x) = 3x^2-2x-1": 2.5
  },
  "x_values": [
    "-1",
    "\\frac{1}{3}",
    "2"
  ],
  "lines": [
    {
      "type": "sign",
      "contents": [
        "-",
        "+"
      ],
      "separators": [
        "",
        "z",
        ""
      ]
    },
    {
      "type": "variation",
      "points": [
        {
          "type": "start",
          "y": "4"
        },
        {
          "type": "min",
          "y": "-\\frac{4}{3}"
        },
        {
          "type": "end",
          "y": "7"
        }
      ]
    }
  ],
  "intermediate_values": [
    {
      "on_interval": [
        "\\frac{1}{3}",
        "2"
      ],
      "position": 0.45,
      "point_x": "\\alpha",
      "point_y": "0"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(\\frac{1}{3}, 2)"
  ],
  "decreasing_on": [
    "(-1, \\frac{1}{3})"
  ],
  "extrema": [
    {
      "type": "local minimum",
      "x": "\\frac{1}{3}",
      "value": "-\\frac{4}{3}"
    }
  ],
  "vertical_asymptotes": [],
  "limits": {}
}
```

</details>

<a id="variation-logarithm"></a>
### Logarithm

![variation / logarithm](variation/logarithm.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f'(x)": 1,
    "f(x) = \\ln x - x": 2.5
  },
  "x_values": [
    "0",
    "1",
    "+\\infty"
  ],
  "lines": [
    {
      "type": "sign",
      "contents": [
        "+",
        "-"
      ],
      "separators": [
        "d",
        "z",
        ""
      ]
    },
    {
      "type": "variation",
      "points": [
        {
          "type": "forbidden_start",
          "y": "-\\infty"
        },
        {
          "type": "max",
          "y": "-1"
        },
        {
          "type": "end",
          "y": "-\\infty"
        }
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(0, 1)"
  ],
  "decreasing_on": [
    "(1, +\\infty)"
  ],
  "extrema": [
    {
      "type": "local maximum",
      "x": "1",
      "value": "-1"
    }
  ],
  "vertical_asymptotes": [],
  "limits": {
    "x -> +\\infty": "-\\infty",
    "x -> 0^+": "-\\infty"
  }
}
```

</details>

<a id="variation-rational-asymptote"></a>
### Rational asymptote

![variation / rational_asymptote](variation/rational_asymptote.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f'(x)": 1,
    "f(x)": 2.5
  },
  "x_values": [
    "-\\infty",
    "1",
    "2",
    "3",
    "+\\infty"
  ],
  "lines": [
    {
      "type": "sign",
      "contents": [
        "+",
        "-",
        "-",
        "+"
      ],
      "separators": [
        "",
        "z",
        "d",
        "z",
        ""
      ]
    },
    {
      "type": "variation",
      "points": [
        {
          "type": "start",
          "y": "-\\infty"
        },
        {
          "type": "max",
          "y": "1"
        },
        {
          "type": "discontinuity",
          "y_left": "-\\infty",
          "y_right": "+\\infty"
        },
        {
          "type": "min",
          "y": "5"
        },
        {
          "type": "end",
          "y": "+\\infty"
        }
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(-\\infty, 1)",
    "(3, +\\infty)"
  ],
  "decreasing_on": [
    "(1, 2)",
    "(2, 3)"
  ],
  "extrema": [
    {
      "type": "local maximum",
      "x": "1",
      "value": "1"
    },
    {
      "type": "local minimum",
      "x": "3",
      "value": "5"
    }
  ],
  "vertical_asymptotes": [
    "2"
  ],
  "limits": {
    "x -> -\\infty": "-\\infty",
    "x -> +\\infty": "+\\infty",
    "x -> 2^-": "-\\infty",
    "x -> 2^+": "+\\infty"
  }
}
```

</details>

<a id="variation-square-without-derivative"></a>
### Square without derivative

![variation / square_without_derivative](variation/square_without_derivative.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f(x) = x^2": 2
  },
  "x_values": [
    "-3",
    "0",
    "3"
  ],
  "lines": [
    {
      "type": "variation",
      "points": [
        {
          "type": "start",
          "y": "9"
        },
        {
          "type": "min",
          "y": "0"
        },
        {
          "type": "end",
          "y": "9"
        }
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(0, 3)"
  ],
  "decreasing_on": [
    "(-3, 0)"
  ],
  "extrema": [
    {
      "type": "local minimum",
      "x": "0",
      "value": "0"
    }
  ],
  "vertical_asymptotes": [],
  "limits": {}
}
```

</details>
