# `geometry3d`: space geometry with real hidden lines

Draws space geometry the way it is taught: cubes, cuboids, prisms, pyramids,
frustums, tetrahedra, cylinders, cones and spheres, with points built on them
(midpoints, centroids, projections, intersections), plane sections, vectors,
planes and a coordinate system.

You never say which edges are hidden. RockCompass projects the scene onto the
page and finds, for every line, which parts are behind a solid, so hidden
edges are dashed and visible ones are solid, for any view. This works for the
edges of the solids, for segments drawn inside them (a space diagonal, a
height), for section outlines and for several solids at once.

Because RockCompass builds the figure itself, it also returns the measures:
volumes, areas, edge lengths, the shape and area of each section, distances
and angles, with exact forms such as `4*sqrt(3)` where the value allows one.

## Specification

```json
{
  "steps": [
    {"type": "cube", "id": "cube", "side": 4},
    {"type": "midpoint", "id": "I", "of": ["B", "F"]},
    {"type": "midpoint", "id": "J", "of": ["E", "H"]},
    {"type": "midpoint", "id": "K", "of": ["B", "C"]},
    {"type": "section", "id": "hexagon", "solid": "cube", "plane": ["I", "J", "K"], "names": ["L", "M", "N"]},
    {"type": "measure", "name": "IK", "distance": ["I", "K"]}
  ]
}
```

Point steps and solid steps define named points; the other steps refer to them
by id, before or after them. Ids start with a letter and may contain letters,
digits, `_` and `'` (`A`, `A'`, `O1`). Coordinates are `[x, y, z]`, with `z`
pointing up.

### `config`

| Field | Default | Meaning |
| --- | --- | --- |
| `view` | cavalier | How space is drawn on the page (see below). |
| `scale` | `1` | Centimetres per unit of length on the page. |
| `axes` | none | A coordinate system (see below). |
| `unit` | `"cm"` | Unit of the lengths, for the facts. |
| `labels` | `true` | Write the names of the points. |
| `hidden_style` | `"dashed"` | `"dashed"` or `"dotted"`: how hidden lines are drawn. |
| `decimals` | `2` | Decimals of the values written on the figure. |

### `config.view`

| Field | Default | Meaning |
| --- | --- | --- |
| `projection` | `"cavalier"` | `"cavalier"` (the school drawing: front face true size, depth drawn slanted), `"orthographic"` (a view from a direction) or `"isometric"`. |
| `angle` | `30` | Cavalier: angle of the depth (`y`) axis on the page, in degrees. |
| `ratio` | `0.5` | Cavalier: shortening of the depth axis. |
| `azimuth` | `30` | Orthographic: direction the viewer stands in, in degrees from the `x` axis toward `y`. |
| `elevation` | `20` | Orthographic: height of the viewer above the `xy` plane, in degrees. |

A regular prism or a pyramid with many faces often reads better in
`orthographic`, because the cavalier view can make vertices of the top and
bottom faces line up.

### `config.axes`

| Field | Default | Meaning |
| --- | --- | --- |
| `show` | `true` | Draw the axes. |
| `origin` | `[0, 0, 0]` | Where the axes start. |
| `length` | `[1, 1, 1]` | Length of each axis arrow. |
| `labels` | `["x", "y", "z"]` | Names written at the arrow tips. |
| `origin_label` | `"O"` | Name of the origin; `null` writes none. |
| `unit_vectors` | `false` | Draw the unit vectors instead of plain axes. |
| `unit_vector_labels` | i, j, k with arrows | Names of the unit vectors. |

### Point steps

Each defines one point. They all accept `label` (the text written, by default
the id; `""` writes nothing), `label_position` (`"auto"`, `"above"`,
`"below left"`...) and `dot`.

| `type` | Fields | Defines |
| --- | --- | --- |
| `point` | `id`, `at` | The point at `[x, y, z]`. |
| `midpoint` | `id`, `of` | The midpoint of two points. |
| `point_on_segment` | `id`, `segment`, `t` | `A + t x AB` for `segment = [A, B]` (0 gives A, 1 gives B). |
| `centroid` | `id`, `of` | The centroid of 2 to 12 points. |
| `translate` | `id`, `point`, `vector` or `by` | The image of a point by a vector `[x, y, z]`, or by the vector between two points `by = [A, B]`. |
| `projection` | `id`, `point`, `onto` | The orthogonal projection on a line (two points) or a plane (three points). |
| `intersection` | `id`, `line`, `with` | Where line `[A, B]` meets another line (two points) or a plane (three points). Refused when they do not meet. |

### Solid steps

Every solid takes an `id` and a `style`: `color`, `thickness`, `fill` (colour
of the visible faces; none by default) and `opacity` (`0.15`). Solids name
their vertices, so later steps can use them.

| `type` | Fields | Notes |
| --- | --- | --- |
| `cube` | `side`, `origin`, `names` | Vertices `A B C D` at the bottom, `E F G H` above them (`E` above `A`). |
| `cuboid` | `size` `[x, y, z]`, `origin`, `names` | Same naming as the cube. |
| `regular_polygon` | `sides`, `radius`, `center`, `rotation`, `names`, `draw` | A regular polygon in a horizontal plane, to use as a base. `draw: true` draws it alone. |
| `prism` | `base`, `vector`, `top_names` | The base polygon translated by `vector`. Top vertices default to the base names with `'`. A right prism, an oblique prism or a cuboid all come from here. |
| `pyramid` | `base`, `apex`, `apex_at` or `height` | `apex` names an existing point, or a new one placed at `apex_at`, or at `height` above the centroid of the base. A tetrahedron is a pyramid on a triangle. |
| `pyramid_frustum` | `base`, `apex`, `cut`, `top_names` | The pyramid on `base` with apex `apex` (not drawn), cut at the fraction `cut` of its height. |
| `cylinder` | `radius`, `height`, `base_center`, `axis`, `names` | `names` are the base centre, top centre and a point of the base circle (`O`, `O'`, `A`). |
| `cone` | `radius`, `height`, `top_radius`, `base_center`, `axis`, `names` | `top_radius` above 0 makes a frustum of a cone. Names: base centre, apex or top centre, a point of the base (`O`, `S`, `A`). |
| `sphere` | `radius`, `center`, `equator`, `show_radius`, `names` | Drawn with its outline and, by default, its equator (back half dashed). |

Cylinders and cones also take `axis` (any direction, `[0, 0, 1]` by default),
`show_axis` (draw the height and its end points) and `show_radius`.

A polyhedron must be convex and its faces flat: a base whose points are not in
one plane is refused with the reason.

### Drawing steps

| `type` | Fields | Draws |
| --- | --- | --- |
| `segment` | `points`, `closed`, `style`, `label` | A path through 2 to 24 points, hidden parts dashed. `label` is written along the first segment. |
| `line` | `through`, `extend`, `style`, `label` | A line through two points, extended by `extend` (a fraction of their distance) on each side. |
| `vector` | `start`, `end` or `components`, `label`, `color`, `id` | An arrow. With `components`, it starts at `start` and the end point is computed. |
| `plane` | `id`, `through`, `label`, `margin`, `fill`, `opacity`, `normal`, `normal_label` | A patch of the plane through three points, with an optional normal vector. Its equation goes in the facts. |
| `section` | `id`, `solid`, `plane`, `names`, `fill`, `opacity`, `hatch`, `color` | The cross-section of a solid by the plane through three points (see below). |
| `face` | `points`, `fill`, `opacity`, `hatch`, `outline` | Fills a flat polygon of existing points. |
| `right_angle` | `at`, `between`, `size` | The right-angle mark at a vertex between two points. |
| `label` | `point`, `text`, `position` | Writes or moves the name of a point. |
| `text` | `text`, `at` or `near`, `position`, `color` | Free text at a point of space or next to a named point. |
| `measure` | `name`, `distance` or `angle` | Asks for a value in the facts (see below). Draws nothing. |

`style` for segments and lines: `color`, `thickness` (`"thin"`,
`"semithick"`, `"thick"`, `"very thick"`), `line` (`"solid"`, `"dashed"`,
`"dotted"`) and `visibility`: `"auto"` (the default: the engine decides),
`"visible"` (always solid, for a line you want in front) or `"hidden"`
(always dashed).

### Sections

A `section` cuts a solid by the plane through three points and draws the
cross-section filled, with its outline split into visible and hidden parts.

- For a polyhedron, the section is a polygon. Its vertices that are already
  points keep their names; `names` gives names to the **new** vertices, in the
  order the facts list them. A wrong count is refused with the right number.
- For a sphere, the section is a circle (a disc).
- For a cylinder or a cone, the plane must be perpendicular to the axis; the
  section is then a disc.

The facts give the shape of a polygon section (`equilateral triangle`,
`right isosceles triangle`, `square`, `rectangle`, `rhombus`, `parallelogram`,
`trapezoid`, `regular hexagon`...), its side lengths, perimeter and area.

### Measures

| Field | Points | Value |
| --- | --- | --- |
| `distance` | 2 | The distance between two points. |
| `distance` | 3 | From the first point to the line through the other two. |
| `distance` | 4 | From the first point to the plane through the other three. |
| `angle` | 3 | The angle at the middle point. |
| `angle` | 4 | Between lines `AB` and `CD`. |
| `angle` | 5 | Between line `AB` and plane `CDE`. |
| `angle` | 6 | Between planes `ABC` and `DEF`. |

Distances also come with an exact form when one exists, for example
`{"value": 6.928203, "exact": "4*sqrt(3)"}`. Angles are in degrees.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## How the hidden lines are found

Each solid knows whether a ray from a point toward the viewer crosses it.
Every line drawn is cut into small pieces and each piece is tested against
every solid; the places where a line passes from visible to hidden are then
found exactly by bisection. For polyhedra the test is exact (half-spaces); for
round solids it is a minimisation along the ray. Outlines of round solids are
their true silhouettes for the chosen view.

## Facts

```json
{
  "unit": "cm",
  "points": {"A": [0, 0, 0], "G": [4, 4, 4], "M": [1.333333, 1.333333, 1.333333]},
  "solids": {"cube": {"kind": "cube", "vertices": 8, "edges": 12, "faces": 6, "volume": 64.0,
                      "surface_area": 96.0, "edge_lengths": {"AB": 4.0}, "space_diagonal": 6.928203}},
  "sections": {"t": {"vertices": ["B", "D", "E"], "sides": 3, "shape": "equilateral triangle",
                     "side_lengths": [5.656854, 5.656854, 5.656854], "perimeter": 16.970563, "area": 13.856406}},
  "segments": {"AG": 6.928203},
  "measures": {"AG": {"value": 6.928203, "exact": "4*sqrt(3)"}, "angle_AG_EBD": {"value": 90.0}}
}
```

- `solids`: for polyhedra the counts, `volume`, `surface_area`,
  `edge_lengths` and extras (`space_diagonal`, `base_area`, `height`); for
  round solids `radius`, `height`, `volume`, `lateral_area`, `surface_area`,
  `slant_height` and `half_apex_angle_deg` where they apply.
- `vectors`: components and norm of each vector with an `id`.
- `planes`: normal vector and Cartesian equation of each plane.

## Rules

- Without `names`, a solid takes the first free letters (a second cube after
  `A`...`H` gets `I`...`P`). A name given in `names` that is already taken is
  refused.
- A step that uses a point from a failed step is skipped, and only the first
  problem is reported.
- `intersection` and `projection` are refused when the result does not exist
  (parallel line and plane, points that do not define a plane).
- Lengths are in the units of the coordinates; only the page uses `scale`.

## Complete example and appearance

**Required:** `steps`: the points, then the solids and what is drawn on them. Everything
else has a default.

```json
{
  "config": {
    "view": {"projection": "cavalier", "angle": 30, "ratio": 0.5, "azimuth": 30, "elevation": 20},
    "scale": 1, "unit": "cm", "labels": true, "hidden_style": "dashed", "decimals": 2
  },
  "steps": [
    {"type": "point", "id": "A", "at": [0, 0, 0]},
    {"type": "point", "id": "B", "at": [4, 0, 0]},
    {"type": "point", "id": "C", "at": [4, 4, 0]},
    {"type": "point", "id": "D", "at": [0, 4, 0]},
    {"type": "pyramid", "id": "P", "base": ["A", "B", "C", "D"], "apex": "S", "height": 5},
    {"type": "projection", "id": "H", "point": "S", "onto": ["A", "B", "C"], "label_position": "below"},
    {"type": "segment", "points": ["S", "H"]},
    {"type": "segment", "points": ["A", "C"]},
    {"type": "segment", "points": ["B", "D"]},
    {"type": "right_angle", "at": "H", "between": ["S", "B"]},
    {"type": "measure", "name": "SA", "distance": ["S", "A"]},
    {"type": "measure", "name": "angle_SA_base", "angle": ["S", "A", "A", "B", "C"]}
  ],
  "style": {
    "P": {"fill": "cyan!40"}, "edges": {"width": 1.1},
    "hidden_edges": {"color": "gray", "line": "dotted"},
    "SH": {"color": "red!80!black", "width": 1.4},
    "right_angle": {"color": "red!80!black"},
    "SA": {"color": "blue!80!black", "width": 1.6},
    "S": {"color": "red!80!black", "label": "S"},
    "H": {"label": "O"}
  }
}
```

- **Direction and place:** `config.view` turns the solid: `projection`, `angle` and
  `ratio` for a cavalier view, `azimuth` and `elevation` for the others. Hidden edges
  follow.
- **Show or hide:** `"hidden_edges": false`, `"SH": false` or `"A": false` hides one
  element; `labels` in `config` turns off every name.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("geometry3d", spec)` lists the
  names of a figure.
- **Names:** `solids`, `pyramid`, `P`, `edges`, `hidden_edges`, `DC`, `CB`, `BA`, `AD`,
  `BS`, `SA`, `CS`, `DS`, `segments`, `SH`, `AC`, `BD`, `right_angle`, `points`, `H`,
  `A`, `B`, `C`, `D`, `S`.
