# `mechanics`: mechanics diagrams with computed facts

Draws the figures of mechanics courses and exercises: blocks on inclines,
pulleys and ropes, springs, pendulums, free-body diagrams, beams on supports
with point and distributed loads, projectile motion, circular orbits and
floating bodies. The figure is built step by step from named objects, and the
geometry is computed in Python: a rope leaves a pulley along its true tangent,
a block sits flat on its slope, a vector called `normal` is perpendicular to
the surface. The physics is computed too: force components and resultants,
support reactions, the range of a projectile, the period of an orbit.

## Specification

```json
{
  "config": {"force_unit": "N"},
  "steps": [
    {"type": "incline", "id": "plane", "foot": [0, 0], "angle": 30, "length": 6},
    {"type": "block", "id": "A", "on": "plane", "position": 2.8, "label": "m_1", "mass": 2},
    {"type": "pulley", "id": "P", "top_of": "plane", "label": "(P)"},
    {"type": "ball", "id": "B", "hang_from": "P", "side": "right", "drop": 2.2, "label": "m_2", "mass": 1.5},
    {"type": "rope", "id": "r", "path": ["A", "P", "B"]},
    {"type": "vector", "id": "P1", "on": "A", "direction": "down", "value": 19.62, "label": "\\vec{P}_1"},
    {"type": "vector", "id": "T1", "on": "A", "at": "rope", "direction": "toward", "toward": "r", "value": 12.5, "label": "\\vec{T}_1"}
  ]
}
```

A specification has a `config` (optional) and a list of `steps`, run in order.
A step that creates an object has an `id` (a letter, then letters, digits, `_`
or `'`), and the other steps refer to it by that id, before or after it. The id
of an object is accepted wherever coordinates are expected.

`"statement": true`, beside `config`, draws the figure of an exercise: the
setup, the distances and the velocities, without the forces, their components,
the support reactions or the accelerations, which the reader has to find. The
loads of a beam that have a `value` stay, and so does a vector with
`"given": true`.

Coordinates are in drawing units: one unit is `scale` centimetres. Angles are
in degrees, counter-clockwise from the right (0 to the right, 90 up).

### Labels

* **Names** (the `label` of a point, block, ball, pulley, vector, spring, angle,
  the labels of axes and components) are written in math mode:
  `"m_1"`, `"\\vec{F}"`, `"\\alpha"`. A name that holds dollars is read as
  mixed text instead: `"$m$ = 2 kg"`.
* **Free text** (`text` of a dimension, `label` of a beam, load or fluid, the
  `body_label` of an orbit, the `text` step) is plain text, with math between
  dollars: `"$q = 2$ kN/m"`, `"water"`. Characters like `%`, `&` or `#` need no
  escaping.

### `config`

| Field | Default | Meaning |
| --- | --- | --- |
| `scale` | `1` | Centimetres per drawing unit. |
| `force_scale` | automatic | Centimetres per unit of force, for vectors that have a `value` and no `length`. When omitted, the largest force is drawn 2 cm long and the others in proportion. |
| `g` | `9.81` | Gravitational field strength in m/s², used for weights and projectiles. |
| `force_unit` | `"N"` | Unit of the forces, for the facts. |
| `length_unit` | `"m"` | Unit of the lengths, for the facts. |
| `decimals` | `2` | Decimals of the numbers written on the figure. Facts keep full precision. |

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Steps: the world

| Step | Fields | Draws |
| --- | --- | --- |
| `ground` | `id`, `y` (`0`), `x_range` | A hatched horizontal ground. Without `x_range` it spans what stands on it, with a margin. |
| `ceiling` | `id`, `at` (middle of its lower edge), `width` (`2`) | A hatched ceiling. |
| `wall` | `id`, `x`, `y_range` (`[0, 3]`), `side` (`"left"` or `"right"`: where the material is) | A hatched vertical wall. |
| `incline` | `id`, `foot`, `angle`, `length`, `rises` (`"right"` or `"left"`), `show_angle` (`true`), `angle_label` (`"\\alpha"`; `""` writes the value), `fill` | A right triangle whose hypotenuse is the slope, with its angle and the right-angle mark. |
| `profile` | `id`, `points` (from left to right) | A relief under the line through the points: a cliff, a step, a hill, hatched like the ground. Blocks and balls go `on` it, with their abscissa as `position`. |
| `track` | `id`, `center`, `radius`, `start` and `end` (degrees), `side` (`"outside"` or `"inside"`: where the material is), `labels` (the names of its two ends), `show_center`, `center_label`, `radius_label` | A circular track, for a loop or a bowl. Blocks and balls go `on` it, with their angle as `position`. |
| `point` | `id`, `at`, `label`, `label_position` | A named point, drawn as a dot when it has a label. |
| `fluid` | `id`, `corner` (bottom left), `size` (`[4, 3]`), `level` (`2`), `label`, `fill`, `wavy` (`true`) | A container with a liquid up to `level`. |

## Steps: bodies

| Step | Fields | Draws |
| --- | --- | --- |
| `block` | `id`, `at` (centre) **or** `on` (ground, incline or block) and `position`, `angle` (with `at` only), `width` (`1.4`), `height` (`0.9`), `label`, `mass` (kg), `fill` | A rectangle. On a ground, `position` is the x of its centre. On an incline it is the distance from the foot of the slope to the middle of its base, and the block follows the slope. On a block, it stands on top of it. |
| `ball` | `id`, `at` **or** `hang_from` (pulley, ceiling or point), `side` (`"left"`, `"right"`, `"center"`), `drop` (`2`), `radius` (`0.25`), `label`, `label_position`, `mass`, `fill` | A disc. Below a pulley it hangs from the side named by `side`; below a ceiling or a point a string is drawn. |
| `pulley` | `id`, `at` **or** `top_of` (an incline), `mount` (ceiling, wall or point), `radius` (`0.4`), `label`, `label_position` | A pulley with its axle. At the top of an incline it is placed so that the rope leaving it runs parallel to the slope. |
| `pivot` | `id`, `at`, `label`, `label_position` | A fixed pivot, for pendulums and rods. |

## Steps: connectors

| Step | Fields | Draws |
| --- | --- | --- |
| `rope` | `id`, `path` (two or more ids), `label`, `color` | A rope from the first object to the last, wound round each pulley in between along the true common tangents. The side it goes round is chosen from the turn of the path. |
| `spring` | `id`, `between` (two ids), `coils` (`8`), `width` (`0.3`), `label`, `stiffness` (N/m), `rest_length`, `length_value` | A zigzag spring between two objects or points. |
| `rod` | `id`, `between` (two ids), `label` | A rigid rod, for pendulums and linkages. |

## Steps: statics of beams

| Step | Fields | Draws |
| --- | --- | --- |
| `beam` | `id`, `between` (two point ids), `thickness` (`0.3`), `label`, `length_value`, `show_reactions` (`false`) | A beam. `length_value` is its real length, used for the statics; the drawn length otherwise. With `show_reactions`, the computed reactions are drawn in green. |
| `support` | `id`, `at` (a point id), `kind` (`"fixed"`, `"pin"`, `"roller"`), `side` (`"below"`, `"above"`, `"left"`, `"right"`: where the ground or wall is; `"below"` by default, `"left"` for a fixed support), `size` (`0.6`) | A built-in end, a pin (triangle) or a roller (triangle on wheels). |
| `load` | `id`, `beam`, `span` (`[0, 1]`, fractions of the beam from its first end), `value` (per unit length, downwards), `label`, `arrows` (`7`), `length` (`0.8`) | A distributed load: a row of arrows pressing on the beam. |
| `moment` | `id`, `at` (a point id), `direction` (`"counterclockwise"`, `"clockwise"`), `value`, `label`, `radius` (`0.5`) | A couple, drawn as a curved arrow. A couple on a beam enters its statics. |
| `dimension` | `between` (two point ids), `text`, `offset` (`-0.6`) | A dimension line with its text. Negative offsets go below a segment drawn from left to right. |

A force vector on a beam (`"on"` a beam id) is drawn pressing on the beam, its
tip on the beam's face, and its label at its free end.

## Steps: vectors and marks

### `vector`

| Field | Default | Meaning |
| --- | --- | --- |
| `id` | required | Name of the vector, used by `components`, `angle` and the facts. |
| `on` | required | Object it acts on. |
| `at` | `"center"` | Point of application: `center`, `contact` (base of a block, bottom of a ball), `top`, `bottom`, `front`, `back` (ends of a block along its base, or sides of a ball), `rope` (where the rope meets the body), or a point id. |
| `fraction` | none | On a beam, rod or spring: position of the point from its first end, from 0 to 1. |
| `direction` | required | An angle, or `up`, `down`, `left`, `right`, `normal` (perpendicular to a block's base, outwards), `up_slope`, `down_slope` (along the incline a block rests on), `toward` (see below). |
| `toward` | none | With `direction: "toward"`: a rope (the vector follows the rope away from the body: a tension) or any object (the vector points at it). |
| `value` | none | Size, e.g. a force in newtons. Sets the drawn length through `force_scale`, and enters the facts. |
| `length` | none | Drawn length in centimetres; overrides the scale. Without `value` nor `length`, a vector is 1.5 cm long. |
| `label`, `label_position` | none | Name of the vector. Placed past its tip, away from the arrow, by default. |
| `kind` | `"force"` | `force` (red), `velocity` (blue), `acceleration` (green) or `other` (black). Only forces enter resultants and statics. |
| `color` | none | Replaces the colour of the kind. |

### Other marks

| Step | Fields | Draws |
| --- | --- | --- |
| `components` | `vector`, `axes` (an axes id; horizontal and vertical when omitted), `labels` (two names), `construction_lines` (`true`) | The two components of a vector, with dashed construction lines. |
| `axes` | `id`, `origin` (point id or coordinates), `angle` (follows the incline under the origin by default), `labels` (`["x", "y"]`), `length` (`1.6`), `both_ways` (`false`), `draw` (`"both"`, `"x"`, `"y"`) | A pair of axes, tilted along a slope when the origin is on a block on an incline. |
| `angle` | `at` (point id or coordinates), `between` (two angles or two vector ids), `label`, `radius` (`0.8`), `reference_line` (`false`) | An angle mark, counter-clockwise from the first direction to the second. |
| `center_of_mass` | `on`, `label` (`"G"`) | A dot at the centre of a body. |
| `trajectory` | `points`, `smooth` (`true`), `arrow` (`true`), `color`, `dashed` (`true`) | A path through the given points. |
| `text` | `text`, `at`, `anchor` (`"center"`) | Free text. |

## Steps: complete scenes

### `projectile`

Draws the motion of a projectile launched at `speed` (m/s) and `angle` from
`height` (m), with its axes, the launch velocity, the angle, the apex `S`, the
point of impact `P` and the field `g`. The trajectory is computed and drawn to
scale so that its larger size is `width` centimetres.

Fields: `id`, `speed`, `angle` (`45`), `height` (`0`), `origin`, `width`
(`8`), `show_axes` (`true`), `axis_labels`, `velocity_label`, `angle_label`,
`apex_label` (`"S"`), `impact_label` (`"P"`), `show_gravity` (`true`). Set a
label to `null` to leave it out.

### `orbit`

Draws a central body and a satellite on a circular orbit, with its motion,
its velocity and the attraction toward the centre.

Fields: `id`, `center`, `body_radius` (`1.1`), `orbit_radius` (`2.4`),
`body_label` (`"Earth"`), `body_fill`, `satellite_angle` (`40`),
`satellite_label` (`"S"`), `center_label` (`"O"`), `motion`
(`"counterclockwise"`, `"clockwise"`, `"none"`), `velocity_label`,
`force_label`, `show_radius` (of the orbit),
`radius_label`, `show_body_radius`, `body_radius_label`, `show_altitude`,
`altitude_label`, and for the facts `central_mass` (kg) and
`orbit_radius_value` (m).

## Rules checked before drawing

The whole specification is checked first, and every error is reported at once
with its step number. For example:

* an id that no step defines, or defined twice;
* an object of the wrong kind (`"'plane' is an incline, but a pulley is needed here"`);
* a block given both `at` and `on`, or neither;
* a block placed beyond the end of its slope;
* `direction: "normal"` on something that is not a block, `up_slope` on a
  block that is not on an incline;
* `at: "rope"` or `toward` a rope that does not end at the body;
* a rope joining two surfaces, a beam whose two ends are the same point,
  an empty loaded span;
* a projectile that never leaves the ground.

## Computed facts

`figure.facts` holds what the figure shows, computed from the specification:

| Key | Content |
| --- | --- |
| `inclines` | For each incline: `angle_deg`, `slope_length`, `height`, `base`. |
| `ropes` | For each rope: `path`, `drawn_length`, and for each pulley the angle the rope wraps (`wrap_deg`) and its `sense`. |
| `springs` | `between`, `drawn_length`, and with `stiffness` and `rest_length`: `length`, `extension`, `force` (k times the extension) and `state` (`stretched`, `compressed` or `at rest`). |
| `vectors` | For each vector: `on`, `kind`, `direction_deg`, and with a `value`: `value`, the components `x` and `y`, and on a block on an incline the components `along_slope` and `normal`. |
| `components` | For each decomposed vector: its `axes` and its `first` and `second` components. |
| `bodies` | For each block or ball: `mass` and `weight` (m g) when a mass is given; the `forces` drawn on it with a value, their `resultant_x`, `resultant_y`, `resultant` and `resultant_direction_deg`, whether they are `balanced`, on an incline `resultant_along_slope` and `resultant_normal`, and with a mass the `acceleration` (resultant over mass). In a fluid: the `submerged_fraction` of an upright block. |
| `beams` | For each beam: `length`, its `loads` and `supports`, the `status` (`solved`, `statically indeterminate`, or `not in equilibrium` when the supports cannot hold the loads), the `reactions` of each support (`x`, `y`, `magnitude`, and `moment` for a fixed support), and the totals `total_load_x` and `total_load_y`. |
| `projectiles` | `speed`, `angle_deg`, `launch_height`, `g`, `time_of_flight`, `range`, `max_height`, `time_to_apex`, `impact_speed`, `impact_angle_below_horizontal_deg`, the `equation` of the trajectory and the `drawing_scale_cm_per_m`. |
| `orbits` | With `central_mass` and `orbit_radius_value`: `speed`, `period` and the `gravitational_field` on the orbit (G = 6.674 × 10⁻¹¹ SI). |

The facts only use the forces you give: a body with a weight and a tension
gets their resultant, never a force you did not draw.

## Method

* Rope pieces are the common tangents of consecutive objects, each pulley taken
  as a circle on the side the rope turns, so a rope is straight between
  contacts and wraps each pulley over the right arc.
* Beam reactions come from the three equations of statics (forces along x and
  y, moments about the first end). A pin gives two unknowns, a roller one
  (perpendicular to its ground), a fixed support three. A distributed load acts
  at the middle of its span with its total value.
* Projectile motion is uniform along x and uniformly accelerated along y; the
  time of flight is the positive root of y(t) = 0.
* A circular orbit has speed √(GM/r) and period 2πr/v.

## Example: a simply supported beam

```json
{
  "config": {"force_unit": "kN"},
  "steps": [
    {"type": "point", "id": "A", "at": [0, 0], "label": "A", "label_position": "above left"},
    {"type": "point", "id": "B", "at": [8, 0], "label": "B", "label_position": "above right"},
    {"type": "point", "id": "C", "at": [2, 0]},
    {"type": "beam", "id": "AB", "between": ["A", "B"], "length_value": 8, "show_reactions": true},
    {"type": "support", "id": "sA", "at": "A", "kind": "pin"},
    {"type": "support", "id": "sB", "at": "B", "kind": "roller"},
    {"type": "vector", "id": "F", "on": "AB", "at": "C", "direction": "down", "value": 10, "label": "\\vec{F}", "label_position": "left"},
    {"type": "load", "id": "q", "beam": "AB", "span": [0.5, 1], "value": 2, "label": "$q = 2$ kN/m"},
    {"type": "dimension", "between": ["A", "C"], "text": "2 m", "offset": -1.2},
    {"type": "dimension", "between": ["A", "B"], "text": "8 m", "offset": -1.9}
  ]
}
```

The facts give the reactions `R_A = 9.5 kN` and `R_B = 8.5 kN`: the 10 kN load
at 2 m and the 8 kN of distributed load centred at 6 m.

## Example: a projectile

```json
{
  "steps": [
    {"type": "projectile", "id": "shot", "speed": 15, "angle": 50, "height": 2}
  ]
}
```

The facts give a range of 24.16 m, a maximum height of 8.73 m and a time of
flight of 2.51 s.

## Complete example and appearance

**Required:** `steps`: the supports, the bodies, then the forces. Everything else has a
default.

```json
{
  "config": {"scale": 1, "g": 9.81, "force_unit": "N", "length_unit": "m", "decimals": 2},
  "steps": [
    {
      "type": "incline", "id": "plane", "foot": [0, 0], "angle": 25, "length": 7,
      "angle_label": "\\alpha"
    },
    {
      "type": "block", "id": "S", "on": "plane", "position": 3.6, "width": 1.6, "height": 1,
      "label": "S", "mass": 3
    },
    {
      "type": "axes", "id": "frame", "origin": "S", "labels": ["x", "y"], "length": 2.2,
      "both_ways": true
    },
    {"type": "vector", "id": "W", "on": "S", "direction": "down", "value": 29.43, "label": "\\vec{P}"},
    {"type": "components", "vector": "W", "axes": "frame", "labels": ["\\vec{P}_x", "\\vec{P}_y"]},
    {
      "type": "vector", "id": "N", "on": "S", "at": "contact", "direction": "normal",
      "value": 26.67, "label": "\\vec{R}_n"
    },
    {
      "type": "vector", "id": "f", "on": "S", "at": "contact", "direction": "up_slope",
      "value": 8, "label": "\\vec{f}"
    },
    {"type": "center_of_mass", "on": "S"}
  ],
  "style": {
    "P": {"color": "blue!80!black", "width": 2, "label": "\\vec{W}"},
    "R_n": {"color": "green!50!black", "width": 2},
    "f": {"color": "red!80!black", "width": 2},
    "components": {"color": "blue!50", "line": "dashed"},
    "construction_lines": {"line": "dotted"},
    "plane": {"fill": "brown!15"},
    "S": {"fill": "orange!30", "label": false},
    "axes": {"color": "gray"}, "alpha": {"label_size": 12}
  }
}
```

- **Direction and place:** `rises` tilts an incline to the left or to the right,
  `direction` sends a force `up`, `down`, `left`, `normal`, `up_slope` or along an
  angle.
- **Show or hide:** `"components": false`, `"axes": false` or `"f": false` hides one
  element; `"vectors": false` leaves the bare drawing.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("mechanics", spec)` lists the
  names of a figure.
- **Names:** `incline`, `plane`, `angle`, `alpha`, `right_angle`, `block`, `S`, `axes`,
  `frame`, `x`, `y`, `vectors`, `force`, `W`, `P`, `components`, `construction_lines`,
  `P_x`, `P_y`, `N`, `R_n`, `f`, `center_of_mass`, `G`.
