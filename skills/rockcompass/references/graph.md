# `graph`: graph theory drawings

Draws a graph (in the sense of graph theory) with **tkz-graph**: vertices at the
positions you give, and edges between them, directed or not, weighted or not.
You place every vertex yourself, so the drawing is exactly the one you planned.

## Specification

```json
{
  "style": "Normal",
  "nodes": [
    {"id": "a", "label": "a", "x": 0, "y": 0},
    {"id": "b", "label": "b", "x": 3, "y": 1}
  ],
  "edges": [
    {"source": "a", "target": "b", "weight": "5", "directed": true}
  ]
}
```

| Field | Required | Meaning |
| --- | --- | --- |
| `style` | no (`"Normal"`) | Vertex look: `"Normal"` (plain circles), `"Art"` (coloured spheres), `"Shade"` (shaded spheres). |
| `nodes[].id` | yes | Unique identifier used by the edges. Short, no spaces (`"a"`, `"s1"`). Never shown. |
| `nodes[].label` | yes | Text shown in the vertex: math (`"a"`, `"A_1"`, `"v_3"`), or a name of three letters or more, written upright (`"Yaoundé"`). All the vertices take the size of the longest name, and the graph is spread out when they need more room. |
| `nodes[].x`, `nodes[].y` | yes | Position of the vertex centre, in centimetres. |
| `edges[].source`, `edges[].target` | yes | Ids of the two vertices. Both must exist. |
| `edges[].weight` | no | Weight or label written on the edge (`"8"`, `"1.5"`, `"B"`). |
| `edges[].directed` | no (`true`) | `true` draws an arrow from source to target, `false` a plain line. |
| `edges[].style_options` | no | Extra TikZ options, mostly `"bend left=15"` or `"bend right=15"` to curve an edge. |

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Rules checked before drawing

- vertex ids are unique;
- every edge joins two existing vertices.

## Computed facts

`vertices`, `edges`, `directed`, `degree` of each vertex, `out_degree` and
`in_degree` for directed graphs, and `total_weight` when every edge has a
numeric weight.

## Method

1. **Plan the coordinates first.** Sketch the layout and give every vertex a
   position that keeps edges apart (an ellipse or a grid works well).
2. List every edge once, with its weight.
3. Curve an edge (`bend left=15`) only when it would cross a vertex or overlap
   another edge, for example two opposite arcs between the same vertices.

## Example: a directed cycle

```json
{
  "nodes": [
    {"id": "A", "label": "A", "x": 0, "y": 0},
    {"id": "B", "label": "B", "x": 4, "y": 0},
    {"id": "C", "label": "C", "x": 2, "y": 3}
  ],
  "edges": [
    {"source": "A", "target": "B"},
    {"source": "B", "target": "C"},
    {"source": "C", "target": "A", "style_options": "bend right=20"}
  ]
}
```

More examples: `examples/` next to this guide (`weighted_digraph`, `undirected_k4`).

## Complete example and appearance

**Required:** `nodes` and `edges`. Without `x` and `y`, the vertices are placed for you.
Everything else has a default.

```json
{
  "nodes": [
    {"id": "a", "label": "a", "x": 0, "y": 2},
    {"id": "b", "label": "b", "x": 2, "y": 3.5},
    {"id": "c", "label": "c", "x": 5, "y": 3.5},
    {"id": "d", "label": "d", "x": 2.5, "y": 2},
    {"id": "e", "label": "e", "x": 1.5, "y": 0},
    {"id": "f", "label": "f", "x": 4, "y": 0},
    {"id": "g", "label": "g", "x": 6, "y": 0.5},
    {"id": "h", "label": "h", "x": 6, "y": 2.5}
  ],
  "edges": [
    {"source": "a", "target": "b", "weight": "8", "directed": true},
    {"source": "a", "target": "d", "weight": "3"},
    {"source": "a", "target": "e", "weight": "2"},
    {"source": "b", "target": "d", "weight": "1"},
    {"source": "c", "target": "b", "weight": "1", "style_options": "bend right=15"},
    {"source": "d", "target": "c", "weight": "3"},
    {"source": "d", "target": "f", "weight": "2"},
    {"source": "f", "target": "e", "weight": "7", "style_options": "bend left=15"},
    {"source": "f", "target": "g", "weight": "1"},
    {"source": "f", "target": "h", "weight": "3"},
    {"source": "h", "target": "c", "weight": "5"},
    {"source": "g", "target": "h", "weight": "1"}
  ],
  "style": {
    "preset": "Normal",
    "vertices": {"fill": "cyan!15", "color": "cyan!50!black"},
    "a": {"fill": "green!35"},
    "h": {"fill": "red!30", "label": "H"},
    "edges": {"color": "gray!60!black"},
    "edge_a_d": {"color": "red!80!black", "width": 2},
    "edge_d_f": {"color": "red!80!black", "width": 2},
    "edge_f_h": {"color": "red!80!black", "width": 2}
  }
}
```

- **Direction and place:** `directed` puts an arrow from `source` to `target`;
  `style_options` bends an edge (`bend left=15`).
- **Show or hide:** `"weights": false` hides the weights, `"edge_a_b": false` one edge,
  `"h": false` one vertex.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("graph", spec)` lists the names
  of a figure.
- **Names:** `vertices`, `a`, `b`, `c`, `d`, `e`, `f`, `g`, `h`, `edges`, `edge_a_b`,
  `edge_a_d`, `edge_a_e`, `edge_b_d`, `edge_c_b`, `edge_d_c`, `edge_d_f`, `edge_f_e`,
  `edge_f_g`, `edge_f_h`, `edge_h_c`, `edge_g_h`, `weights`.
