# `geometry2d`: plane geometry by construction

Draws plane geometry the way it is taught: you **construct** the figure step by
step (points, midpoints, perpendicular bisectors, intersections, circles,
tangents, images by a rotation...), then say what to **draw** and what to
**mark**. RockCompass computes every coordinate itself with exact formulas, so
the figure is right by construction: a circumcentre really is on the three
perpendicular bisectors, a tangent really touches its circle.

Because RockCompass knows the construction, it checks it (a right-angle mark on
an angle that is not 90 degrees is refused) and returns the measures: lengths,
angles, areas, line equations.

## Specification

```json
{
  "config": {"scale": 1},
  "steps": [
    {"type": "point", "id": "A", "at": [0, 0]},
    {"type": "point", "id": "B", "at": [6, 0]},
    {"type": "point", "id": "C", "at": [1.6, 4]},
    {"type": "circumcircle", "id": "c", "triangle": ["A", "B", "C"]},
    {"type": "draw_circles", "circles": ["c"], "style": {"color": "blue"}},
    {"type": "draw_polygon", "vertices": ["A", "B", "C"]},
    {"type": "draw_points", "points": ["A", "B", "C"]}
  ]
}
```

A construction step defines one or more named objects (a point, a line or a
circle); the other steps refer to them by id, before or after them. Drawing steps are
drawn in the order given, so put filled shapes first and points last.

Ids start with a letter and may contain letters, digits, `_` and `'`, for
example `A`, `B1`, `A'`, `d_1`. A digit after a letter is written as an index
(`T1` is shown as T₁). Use `names` in `draw_points` to show any other text.

### `config`

| Field | Default | Meaning |
| --- | --- | --- |
| `scale` | `1` | Centimetres per unit. |
| `window` | computed | `[[xmin, ymin], [xmax, ymax]]`. By default it fits everything that is drawn, with a margin. Lines and rays are clipped to it. |
| `grid` | `false` | Draw a unit grid. |
| `axes` | `false` | Draw the axes with integer ticks. |
| `decimals` | `2` | Decimals of the measures written on the figure. |
| `unit` | `""` | Unit written after lengths, for example `"cm"`. |

### Construction steps: points

| `type` | Fields | Defines |
| --- | --- | --- |
| `point` | `id`, `at` | A point at `[x, y]`. |
| `polar_point` | `id`, `origin`, `distance`, `angle` | The point at `distance` from `origin`, in direction `angle` (degrees). |
| `midpoint` | `id`, `of` | The midpoint of two points. |
| `point_on_line` | `id`, `through`, `ratio` | `A + ratio x AB` for `through = [A, B]` (0 gives A, 1 gives B). |
| `point_on_circle` | `id`, `circle`, `angle` | The point of the circle in direction `angle` from its centre. |
| `projection` | `id`, `point`, `line` | The orthogonal projection of a point on a line. |
| `reflection` | `id`, `point`, `over_line` or `center` | The image by a reflection over a line, or by a point reflection. |
| `rotation` | `id`, `point`, `center`, `angle` | The image by a rotation (degrees, counter-clockwise). |
| `translation` | `id`, `point`, `vector` | The image by the translation of vector `[A, B]`. |
| `homothety` | `id`, `point`, `center`, `ratio` | The image by a homothety (dilation). |
| `intersection` | `ids` (1 or 2), `of`, `exclude` | The meeting points of two lines, a line and a circle, or two circles. `exclude` skips a point already known to be on both. |
| `triangle_center` | `id`, `kind`, `triangle` | `centroid`, `orthocenter`, `circumcenter` or `incenter`. |
| `third_vertex` | `id`, `base`, `kind`, `angles`, `sides`, `side` | The third vertex C of a triangle on base `[A, B]`: `equilateral`, `isosceles_right` (right angle at C), `angles` (angles at A and B) or `sides` (lengths AC and BC). `side` is `left` or `right` of AB. |
| `square` | `ids`, `base`, `side` | The two other vertices of the square on `[A, B]`, in order: for base AB the square is A, B, `ids[0]`, `ids[1]`. |
| `rectangle` | `ids`, `base`, `width`, `side` | The same for a rectangle of the given `width`. |
| `parallelogram` | `id`, `vertices` | The fourth vertex D of the parallelogram ABCD from `[A, B, C]`. |
| `regular_polygon` | `ids`, `center`, `radius`, `start_angle` | The vertices of a regular polygon, counter-clockwise, the first one in direction `start_angle` (90 by default). |

With `intersection` of a line and a circle, the two points come in the order of
the line (from its first defining point towards its second). With two circles
`c1` and `c2`, the first point is on the left of the direction from the centre
of `c1` to the centre of `c2`.

### Construction steps: lines and circles

| `type` | Fields | Defines |
| --- | --- | --- |
| `line` | `id`, `through` | The line through two points. |
| `parallel` | `id`, `to`, `through` | The parallel to a line through a point. |
| `perpendicular` | `id`, `to`, `through` | The perpendicular to a line through a point. |
| `perpendicular_bisector` | `id`, `of` | The perpendicular bisector of a segment. |
| `angle_bisector` | `id`, `angle` | The bisector of the angle `[A, O, B]` (vertex in the middle). |
| `tangent` | `id`, `circle`, `at` | The tangent to a circle at one of its points. |
| `tangents_from` | `ids`, `circle`, `point` | The two points of contact of the tangents from an outside point. Draw the tangents with `draw_lines` after a `line` step, or with `draw_segments`. |
| `circle` | `id`, `center`, `through` or `radius` | A circle by its centre and a point, or its centre and radius. |
| `circle_diameter` | `id`, `diameter` | The circle with diameter `[A, B]`. |
| `circumcircle` | `id`, `triangle` | The circle through three points. |
| `incircle` | `id`, `triangle` | The circle inscribed in a triangle. |

### Drawing steps

| `type` | Fields | Draws |
| --- | --- | --- |
| `draw_points` | `points`, `labels`, `names`, `positions`, `color` | Dots and their names. A name goes in the widest free gap between the lines drawn at that point; `positions` forces a side (`"above"`, `"below left"`...). |
| `draw_segments` | `segments`, `style` | Segments `[A, B]`. |
| `draw_polygon` | `vertices`, `style` | A closed polygon, filled or hatched if `style` says so. |
| `draw_lines` | `lines`, `labels`, `style` | Whole lines across the figure, with an optional name at their end. |
| `draw_rays` | `rays`, `style` | Half-lines `[O, P)` from O through P to the edge. |
| `draw_circles` | `circles`, `labels`, `style` | Circles, filled if `style` says so. |
| `draw_arc` | `center`, `start`, `end`, `style` | The arc of centre O from A to B, counter-clockwise, of radius OA. |
| `draw_sector` | `center`, `start`, `end`, `style` | The filled circular sector of centre O from A to B. |
| `draw_vectors` | `vectors`, `labels`, `style` | Arrows from A to B, with optional names such as `\\vec{u}`. |
| `mark_angle` | `angle`, `label`, `arcs`, `radius`, `fill`, `color` | An arc on the angle `[A, O, B]`. `label: "measure"` writes its measure in degrees; `arcs` (1 to 3) shows equal angles. |
| `mark_right_angle` | `angle`, `size`, `color` | The small square of a right angle. |
| `mark_equal` | `segments`, `ticks`, `color` | Tick marks (1 to 3) on segments of the same length. |
| `label_segment` | `segment`, `text`, `side`, `color` | Text beside a segment; `"length"` (the default) writes its length. |
| `text` | `text`, `at`, `anchor`, `color` | Free text at a point id or at `[x, y]` (math between dollars). |

`style` takes `color` (any xcolor name or mix such as `"blue!60!black"`),
`thickness` (`thin`, `semithick`, `thick`, `very thick`), `line` (`solid`,
`dashed`, `dotted`, `dashdotted`), and for polygons, circles and sectors
`fill`, `opacity` and `hatch` (`north east lines`, `north west lines`,
`crosshatch`, `grid`, `dots`).

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Rules checked before drawing

Every problem is reported at once, each with the step where it happened:

- an id is defined by an earlier step, and only once;
- an id has the right kind (a point where a point is needed, a line or a circle
  where one is needed);
- two points that define a line, a base or a diameter are distinct;
- the objects of an `intersection` meet (no parallel lines, no circles apart);
- three points of a triangle are not on one line;
- `third_vertex` with `sides` respects the triangle inequality, and with
  `angles` the two angles add up to less than 180 degrees;
- the point of `tangent` is on the circle, the point of `tangents_from` is
  outside it;
- a `mark_right_angle` is on an angle that measures 90 degrees;
- `draw_vectors` has one label per vector, and `names`, `positions` and circle
  labels only refer to objects that are drawn;
- there is at least one drawing step.

A step that depends on a failed step is skipped, so one mistake does not cause
a cascade of errors.

## Computed facts

- `points`: the coordinates of every point, given or constructed;
- `lines`: their equations (`y = 1.1 x - 2.18`, `x = 3`);
- `circles`: centre, radius, circumference and area;
- `segments`: the length of every drawn, marked or labelled segment;
- `polygons`: perimeter and area of every drawn polygon;
- `angles`: the measure of every marked angle;
- `vectors`: the coordinates of every drawn vector.

The facts let a caller write the solution of an exercise from the same
specification that drew its figure.

## Method

1. Place the given points with `point` (or `polar_point`).
2. Build everything else with construction steps, never by computing
   coordinates by hand: midpoints, intersections, centres, images.
3. Draw the filled shapes first, then lines and circles, then marks, then
   `draw_points` last so the dots sit on top.
4. Mark what the exercise states: right angles, equal lengths, equal angles.
5. Add `grid` and `axes` for coordinate geometry and transformations.

## Example: the circumscribed circle

```json
{
  "steps": [
    {"type": "point", "id": "A", "at": [0, 0]},
    {"type": "point", "id": "B", "at": [6, 0]},
    {"type": "point", "id": "C", "at": [1.6, 4]},
    {"type": "perpendicular_bisector", "id": "m1", "of": ["A", "B"]},
    {"type": "perpendicular_bisector", "id": "m2", "of": ["B", "C"]},
    {"type": "intersection", "ids": ["O"], "of": ["m1", "m2"]},
    {"type": "circumcircle", "id": "c", "triangle": ["A", "B", "C"]},
    {"type": "midpoint", "id": "I", "of": ["A", "B"]},
    {"type": "draw_circles", "circles": ["c"], "labels": {"c": "\\mathcal{C}"}, "style": {"color": "blue"}},
    {"type": "draw_lines", "lines": ["m1", "m2"], "style": {"color": "gray", "line": "dashed"}},
    {"type": "draw_polygon", "vertices": ["A", "B", "C"], "style": {"thickness": "thick"}},
    {"type": "mark_right_angle", "angle": ["B", "I", "O"]},
    {"type": "mark_equal", "segments": [["A", "I"], ["I", "B"]]},
    {"type": "draw_points", "points": ["A", "B", "C", "O", "I"]}
  ]
}
```

The facts give `O = (3, 1.12)`, the radius of the circle and the equations of
both perpendicular bisectors.

## Example: tangents from a point

```json
{
  "config": {"unit": "cm"},
  "steps": [
    {"type": "point", "id": "O", "at": [0, 0]},
    {"type": "point", "id": "P", "at": [6, 1.5]},
    {"type": "circle", "id": "c", "center": "O", "radius": 2},
    {"type": "tangents_from", "ids": ["T1", "T2"], "circle": "c", "point": "P"},
    {"type": "line", "id": "t1", "through": ["P", "T1"]},
    {"type": "line", "id": "t2", "through": ["P", "T2"]},
    {"type": "draw_circles", "circles": ["c"], "style": {"color": "blue"}},
    {"type": "draw_lines", "lines": ["t1", "t2"], "style": {"color": "red"}},
    {"type": "mark_right_angle", "angle": ["O", "T1", "P"]},
    {"type": "label_segment", "segment": ["P", "T1"]},
    {"type": "draw_points", "points": ["O", "P", "T1", "T2"]}
  ]
}
```

The right-angle mark is accepted because RockCompass checks that OT₁ is
perpendicular to PT₁.

## Complete example and appearance

**Required:** `steps`, a list of constructions in the order of a compass-and-ruler
drawing. Everything else has a default.

```json
{
  "config": {"scale": 1, "grid": false, "axes": false, "decimals": 2},
  "steps": [
    {"type": "point", "id": "A", "at": [0, 0]},
    {"type": "point", "id": "B", "at": [6, 0]},
    {"type": "point", "id": "C", "at": [1.6, 4]},
    {"type": "perpendicular_bisector", "id": "m1", "of": ["A", "B"]},
    {"type": "perpendicular_bisector", "id": "m2", "of": ["B", "C"]},
    {"type": "intersection", "ids": ["O"], "of": ["m1", "m2"]},
    {"type": "circumcircle", "id": "c", "triangle": ["A", "B", "C"]},
    {"type": "midpoint", "id": "I", "of": ["A", "B"]},
    {"type": "midpoint", "id": "J", "of": ["B", "C"]},
    {
      "type": "draw_circles", "circles": ["c"],
      "labels": {"c": "\\mathcal{C}"},
      "style": {"color": "blue"}
    },
    {
      "type": "draw_lines", "lines": ["m1", "m2"],
      "style": {"color": "gray", "line": "dashed", "thickness": "thin"}
    },
    {
      "type": "draw_polygon", "vertices": ["A", "B", "C"],
      "style": {"thickness": "thick", "fill": "blue!10", "opacity": 0.6}
    },
    {"type": "mark_right_angle", "angle": ["B", "I", "O"]},
    {"type": "mark_right_angle", "angle": ["C", "J", "O"]},
    {"type": "mark_equal", "segments": [["A", "I"], ["I", "B"]], "ticks": 1},
    {"type": "mark_equal", "segments": [["B", "J"], ["J", "C"]], "ticks": 2},
    {"type": "draw_segments", "segments": [["O", "A"]], "style": {"color": "red", "line": "dashed"}},
    {"type": "label_segment", "segment": ["O", "A"], "text": "R", "side": "right", "color": "red"},
    {"type": "draw_points", "points": ["A", "B", "C", "O", "I", "J"]}
  ],
  "style": {
    "c": {"color": "blue!80!black", "width": 1.4, "fill": "blue!5"},
    "m_1": {"color": "gray", "line": "dash_dot"},
    "m_2": {"color": "gray", "line": "dash_dot"},
    "ABC": {"color": "black", "fill": "orange!15", "width": 1.4},
    "OA": {"color": "red!80!black", "label": "r", "width": 1.2},
    "right_angle": {"color": "green!50!black"},
    "equal_marks": {"color": "violet"},
    "points": {"color": "black", "size": 1.2},
    "O": {"color": "red!80!black"}
  }
}
```

- **Direction and place:** a label goes `above`, `below left`... with `label_position`;
  the points themselves are where you put them or where the construction does.
- **Show or hide:** `"right_angle": false`, `"equal_marks": false`, `"m_1": false` or
  `"I": false` hides one element; nothing else moves.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("geometry2d", spec)` lists the
  names of a figure.
- **Names:** `grid`, `axes`, `circles`, `c`, `points`, `C`, `m_1`, `m_2`, `polygon`,
  `ABC`, `right_angle`, `equal_marks`, `AI`, `IB`, `BJ`, `JC`, `segments`, `OA`,
  `segment_labels`, `R`, `A`, `B`, `O`, `I`, `J`.
