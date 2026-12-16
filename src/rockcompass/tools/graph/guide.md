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
| `nodes[].label` | yes | Text shown in the vertex, typeset as math (`"a"`, `"A_1"`, `"v_3"`). |
| `nodes[].x`, `nodes[].y` | yes | Position of the vertex centre, in centimetres. |
| `edges[].source`, `edges[].target` | yes | Ids of the two vertices. Both must exist. |
| `edges[].weight` | no | Weight or label written on the edge (`"8"`, `"1.5"`, `"B"`). |
| `edges[].directed` | no (`true`) | `true` draws an arrow from source to target, `false` a plain line. |
| `edges[].style_options` | no | Extra TikZ options, mostly `"bend left=15"` or `"bend right=15"` to curve an edge. |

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
