# graph

Graphs (vertices and edges), directed or not, weighted or not.

[All the tools](../README.md) · [Guide of `graph`](../../../src/rockcompass/tools/graph/guide.md)

[Complete](#complete) · [Directed cycle](#directed-cycle) · [Undirected k4](#undirected-k4) · [Weighted digraph](#weighted-digraph)

## Complete

![graph / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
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
      "weight": "8",
      "directed": true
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
  ],
  "style": {
    "preset": "Normal",
    "vertices": {
      "fill": "cyan!15",
      "color": "cyan!50!black"
    },
    "a": {
      "fill": "green!35"
    },
    "h": {
      "fill": "red!30",
      "label": "H"
    },
    "edges": {
      "color": "gray!60!black"
    },
    "edge_a_d": {
      "color": "red!80!black",
      "width": 2
    },
    "edge_d_f": {
      "color": "red!80!black",
      "width": 2
    },
    "edge_f_h": {
      "color": "red!80!black",
      "width": 2
    }
  }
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

## Directed cycle

![graph / directed_cycle](directed_cycle.png)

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

## Undirected k4

![graph / undirected_k4](undirected_k4.png)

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

## Weighted digraph

![graph / weighted_digraph](weighted_digraph.png)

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
