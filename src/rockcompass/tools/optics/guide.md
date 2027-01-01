# `optics`: geometrical optics with computed images

Draws the figures of geometrical optics: thin lenses and systems of lenses
(magnifier, microscope, telescope) with their characteristic rays, plane,
concave and convex mirrors, refraction at the boundary between two media
(with total internal reflection) and prisms, with one ray or several colours.
Nothing is placed by hand: images come from the conjugation formula, rays are
traced lens after lens, angles come from the law of refraction. The figure
returns what it computed as facts: image positions and sizes, magnifications,
vergences, angles, critical angle and deviation.

## Specification

```json
{
  "config": {"unit": "cm"},
  "scene": {
    "type": "lenses",
    "lenses": [{"id": "L", "kind": "converging", "focal_length": 3, "label": "L"}],
    "object": {"at": -7, "height": 2},
    "rays": {"focus": true}
  }
}
```

A specification has a `config` (optional) and one `scene`. The scene's `type`
is `lenses`, `mirror`, `refraction` or `prism`. Light always travels from
left to right (for a mirror: from the left towards the mirror). All lengths
are in the unit of `config.unit`, centimetres by default.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Config

| Field | Default | Meaning |
|---|---|---|
| `x_range`, `y_range` | computed | Visible interval; by default it fits the object, the foci and the images. |
| `width` | 14 | Width of the figure in centimetres, when `scale` is not given. |
| `scale` | none | Centimetres per unit of length; overrides `width`. |
| `y_scale` | 1 | Stretches the vertical direction, to show small objects or flat ray bundles. |
| `unit` | `cm` | Unit of the lengths, for the facts (vergences are given in dioptres for `m`, `cm` and `mm`). |
| `grid` | false | Light grid, one line per unit (useful with `exercise_mode`). |
| `decimals` | 2 | Decimals of the angle values written on the figure. |

## Scene `lenses`

| Field | Meaning |
|---|---|
| `lenses` | One to six thin lenses, listed from left to right. |
| `object` | `{"at", "height", "labels"}`: the object AB, its foot A on the axis. A negative height points down. |
| `source_at_infinity` | `{"angle"}`: an object at infinity seen under `angle` degrees (positive: its top above the axis). Use it instead of `object`. |
| `object_color` | Colour of the object (blue). |
| `rays` | `parallel` (on), `center` (on), `focus` (off), `arrows` (on), `construction_points` (off), `colors`. |
| `images` | `show` (on), `labels` (one pair per lens), `projection_lines`, `color`. |
| `exercise_mode` | Draws only the axis, the lenses, their foci and the object: the image is left to the student. |
| `axis_label` | Name of the optical axis, e.g. `\\Delta`. |
| `dimensions` | Dimension lines: `{"between": [x1, x2], "text": "$f'$", "y": -1}`. |
| `texts` | Free texts: `{"text", "at", "anchor", "color"}`. |

A lens has an `id`, a `kind` (`converging` or `diverging`), a `focal_length`
(its size; the sign follows the kind), `at` (abscissa of its centre O), and
optional `height`, `label`, `center_label` (`O`), `focus_labels` (`F`, `F'`),
`show_foci` (on), `show_double_foci` (marks `2F` and `2F'`) and
`focal_planes`.

Each ray starts at the top B of the object (or comes from the source at
infinity) and is traced through every lens with the thin lens relation: a ray
that meets a lens at height y leaves with its slope decreased by y/f'. A
virtual image is shown dashed, with the dashed back-extensions of the rays
that seem to come from it; a virtual object for the next lens gets the dashed
extension of the converging rays. When an image of one lens is at infinity
(object in the focal plane), the rays leave parallel.

Names written at the same point of the axis are merged (`F'_1 = F_2`), and
names too close to each other are staggered.

## Scene `mirror`

| Field | Meaning |
|---|---|
| `kind` | `plane`, `concave` or `convex`. |
| `focal_length` | Size of the focal length of a spherical mirror; none for a plane mirror. |
| `at` | Abscissa of the vertex S. |
| `object` | The object AB, on the left of the mirror. |
| `rays` | Any of `parallel`, `center` (through C), `focus` (through F) and `vertex` (towards S). A plane mirror always uses `parallel` and `vertex`. |
| `labels` | Names of S, F and C. |
| `image_labels`, `image_color`, `show_image`, `arrows`, `exercise_mode`, `height`, `texts` | As for lenses. |

A concave mirror has its focus F and centre C in front of it, a convex mirror
behind it. The image follows from 1/SA' + 1/SA = 2/SC. A virtual image, behind
the mirror, is dashed with the dashed extensions of the reflected rays.

## Scene `refraction`

| Field | Meaning |
|---|---|
| `first`, `second` | The two media, `{"index", "label", "fill"}`: the incident ray is in `first`, above the boundary. |
| `incidence` | Angle of incidence in degrees, from the normal (0 to 90). |
| `from_side` | `left` or `right`: side the incident ray comes from. |
| `length` | Length of each ray. |
| `show_reflected`, `show_normal` | Partial reflected ray; dashed normal. |
| `angle_labels` | Names of the angles of incidence and of refraction; an empty name writes the value. |
| `reflection_label` | Name of the angle of reflection. |
| `point_label` | Name of the point of incidence (`I`). |

The refracted angle follows n1 sin i1 = n2 sin i2. When n1 > n2 and the
incidence passes the critical angle, there is no refracted ray: the figure
draws the totally reflected ray instead and the facts say
`total_internal_reflection: true`.

## Scene `prism`

| Field | Meaning |
|---|---|
| `apex_angle` | Apex angle A, in degrees. |
| `index` | Refractive index of the prism (1.5). |
| `incidence` | Angle of incidence on the first face, in degrees (negative below the normal). |
| `side` | Length of the two faces that meet at the apex. |
| `entry` | Where the ray meets the first face, as a fraction from the apex (0.5). |
| `rays` | Several rays of different indices, to show dispersion: `{"index", "color", "label"}`. |
| `show_normals`, `show_angles` | Normals at the entry and exit points; marks of i, i' and of the deviation D. |
| `angle_labels`, `apex_label`, `fill`, `texts` | Names and colours. |

The ray is refracted at each face; if it meets a face beyond the critical
angle it is totally reflected inside, up to six times. The deviation D is
marked where the incoming and outgoing rays, extended, meet.

## Rules

* The object must be on the left of the first lens, or in front of the mirror.
* Lenses are listed from left to right, at different abscissas, with unique ids.
* A lens scene has either an `object` or a `source_at_infinity`, not both.
* A spherical mirror needs a `focal_length`; a plane mirror has none.
* `images.labels` gives one pair of names per lens.

## Facts

* `lenses`: per lens, its kind, signed focal length, the positions of O, F
  and F', its vergence, its object and image (position, height, OA, OA',
  real or virtual, or `at_infinity` with the angle) and its magnification;
  for several lenses, `system` with the final image, the total magnification
  and, for an afocal system, `angular_magnification` (tan α' / tan α, equal to
  -f'1/f'2 for an astronomical telescope).
* `mirror`: S, F, C, the radius, the object and the image (position, height,
  SA', real or virtual, magnification).
* `refraction`: n1, n2, the angles of incidence, reflection and refraction,
  the deviation, the critical angle when n1 > n2, and
  `total_internal_reflection`.
* `prism`: r, r', i', the deviation D = i + i' - A, the critical angle, the
  minimum deviation and its incidence; for several rays, the facts of each ray
  and the angular dispersion.

## Examples

A magnifying glass: the object is inside the focal length, the image is
virtual, upright and larger.

```json
{"scene": {"type": "lenses",
  "lenses": [{"id": "L", "kind": "converging", "focal_length": 4}],
  "object": {"at": -2.5, "height": 1.2}}}
```

Dispersion of white light by a prism:

```json
{"scene": {"type": "prism", "apex_angle": 60, "incidence": 50,
  "show_angles": false, "show_normals": false,
  "rays": [{"index": 1.47, "color": "red", "label": "red"},
           {"index": 1.52, "color": "green!60!black"},
           {"index": 1.58, "color": "violet", "label": "violet"}]}}
```

## Complete example and appearance

**Required:** the `scene` with its `type`, its lens or mirror, and the `object`.
Everything else has a default.

```json
{
  "config": {"width": 14, "y_scale": 1, "unit": "cm", "grid": false, "decimals": 2},
  "scene": {
    "type": "lenses",
    "lenses": [
      {
        "id": "L", "kind": "converging", "focal_length": 3, "at": 0, "label": "L",
        "center_label": "O", "focus_labels": ["F", "F'"], "show_foci": true,
        "show_double_foci": true
      }
    ],
    "object": {"at": -7, "height": 2, "labels": ["A", "B"]},
    "object_color": "blue",
    "rays": {
      "parallel": true, "center": true, "focus": true, "arrows": true,
      "construction_points": false, "colors": ["red", "orange!90!black", "teal"]
    },
    "images": {"show": true, "projection_lines": false, "color": "green!50!black"},
    "exercise_mode": false, "axis_label": "\\Delta"
  },
  "style": {
    "L": {"color": "cyan!50!black", "width": 1.8},
    "object": {"color": "blue!80!black", "width": 2.2},
    "image": {"color": "green!50!black", "width": 2.2},
    "parallel_ray": {"color": "red!80!black", "width": 1.2},
    "center_ray": {"color": "orange!90!black", "width": 1.2},
    "focus_ray": {"color": "violet", "width": 1.2, "line": "dashed"},
    "foci": {"size": 1.3}, "double_foci": false, "axis": {"color": "gray"}
  }
}
```

- **Direction and place:** light goes from left to right; `at` puts the object on either
  side of the lens, `height` below the axis when it is negative.
- **Show or hide:** `rays` turns each ray off; `"double_foci": false`, `"image": false`
  or `"axis": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("optics", spec)` lists the names
  of a figure.
- **Names:** `grid`, `axis`, `Delta`, `lenses`, `lens_1`, `L`, `center`, `O`, `foci`,
  `F`, `F'`, `double_foci`, `focal_planes`, `object`, `B`, `rays`, `ray_1`,
  `parallel_ray`, `ray_2`, `center_ray`, `ray_3`, `focus_ray`, `construction_points`,
  `images`, `image`, `A'`, `B'`, `projection_lines`, `A`.
