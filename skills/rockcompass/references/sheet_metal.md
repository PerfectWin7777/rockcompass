# `sheet_metal`: developments (flat patterns) of sheet metal parts

Draws a sheet metal part and its development, as in a plate work or
boilermaking course: a cylindrical shell, a cylinder cut by an oblique plane,
a frustum of a right cone, a branch pipe on a main pipe, a segmented elbow,
or a part bent in a press brake. The part is drawn in elevation with a half
plan view divided into numbered generatrices; the development is drawn from
the computed radii, angles and generatrix lengths, always on the mean
diameter (the neutral fibre of the sheet).

The tool returns the numbers of the development as facts. With
`"show": {"values": false}` the same figure becomes a statement: the
development is drawn, its values are left for the student to compute.

## Specification

```json
{"part": "frustum", "large_diameter": 400, "small_diameter": 200, "height": 250, "thickness": 2}
```

| Field | Meaning | Default |
|---|---|---|
| `part` | `cylinder`, `oblique_cylinder`, `frustum`, `branch`, `elbow` or `bent_part` | required |
| `figure` | `part`, `development` or `part_and_development` | `part_and_development` |
| `thickness` | sheet thickness e, mm | 2 |
| `diameter_type` | the diameters given are `mean`, `inside` or `outside` diameters | `mean` |
| `generatrices` | number of generatrices, a multiple of 4 from 8 to 24 | 12 |
| `show` | `dimensions`, `generatrices`, `values` (computed values on the development), `table` (lengths of the generatrices) | all `true` but `table` |
| `title` | title over the figure | none |
| `decimal_sign` | `"."` or `","` | `","` in French, `"."` in English |

All lengths are in millimetres, angles in degrees. Each part takes its own
fields, and only those:

| Part | Fields |
|---|---|
| `cylinder` | `diameter`, `height` |
| `oblique_cylinder` | `diameter`, `min_height` (shortest generatrix), `cut_angle` (cutting plane against the horizontal, under 75°) |
| `frustum` | `large_diameter`, `small_diameter`, `height` |
| `branch` | `diameter` (of the branch), `main_diameter`, `height` (top of the branch above the axis of the main pipe); the axes are perpendicular and meet |
| `elbow` | `diameter`, `bend_radius` (at the axis), `bend_angle` (default 90), `elements` (default 3, the two end half-elements included) |
| `bent_part` | `straight_lengths` (the flats, in order), `bend_angles` (one fewer, signed: positive to the left), `inner_radius` (default 2), `neutral_factor` k (default 0.5), `width` (default 60) |

Accepted aliases: `shell`, `virole`, `cut_cylinder`, `cylindre_coupe_biais`,
`truncated_cone`, `tronc_de_cone`, `branch_pipe`, `tee`, `piquage`,
`segmented_elbow`, `lobster_back_bend`, `coude`, `folded_part`,
`piece_pliee` for the parts; `inner`, `outer`, `interieur`, `exterieur` for
the diameter type; `flat_pattern`, `both` for the figure.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## The figure

- Cylindrical parts: elevation, half plan view with its numbered generatrices
  0 to n/2, and the development, a length pi Dm with the generatrices
  numbered 0 1 2 ... n/2 ... 2 1 0 and their lengths.
- Frustum: elevation and half plan, and the development as a ring sector of
  radii R and r and angle theta about the apex S.
- Elbow: the elbow with its elements, and the development of a full element
  (two half-elements back to back).
- Bent part: the profile, shaded, with its flats dimensioned, and the flat
  blank with its bend lines dash-dotted and the chain of flats and bend
  allowances.
- The scale is the largest standard one at which the figure fits.

## Facts

For the specification above:

```json
{
  "part": "frustum", "unit": "mm", "thickness_mm": 2.0,
  "mean_diameters_mm": [400.0, 200.0],
  "slant_height_g_mm": 269.3,
  "development_outer_radius_R_mm": 538.5,
  "development_inner_radius_r_mm": 269.3,
  "sector_angle_theta_deg": 133.7
}
```

- Frustum: g = sqrt(H^2 + (R - r)^2), R_dev = g R / (R - r), r_dev = R_dev - g,
  theta = 360 R / R_dev, with R and r the mean radii.
- Cylinder, oblique cylinder, branch, elbow: `mean_diameter_mm`,
  `developed_length_mm` (pi Dm) and `generatrix_lengths_mm` from 0 to n/2.
  Oblique cylinder: h = h0 + r (1 - cos phi) tan(alpha). Branch:
  h = H - sqrt(Rc^2 - (r cos phi)^2). Elbow: beta = A / (2 (n - 1)) as
  `cut_angle_beta_deg`, and the lengths are those of a half-element.
- Bent part: `neutral_radius_mm` = Ri + k e, `bend_allowances_mm` =
  pi A / 180 (Ri + k e), `developed_length_mm` and the `blank_mm`.

## Checks

- Each part gets its required fields and no field of another part.
- The sheet is thinner than the diameters; a frustum's small diameter is less
  than its large one; a branch is not larger than its main pipe and rises
  above it; an elbow's bend radius exceeds the pipe radius.
- A bent part has n flats and n - 1 bend angles, each nonzero and at most
  180° either way.

## Rules

- Never write a radius, an angle or a length by hand: quote the facts.
- For a statement, set `"show": {"values": false}`; add `"table": true` to
  the solution when the student must find the generatrix lengths.

## Examples

- `frustum_statement`: a hopper to develop, the values left blank.
- `frustum_outside_diameters`: outside diameters, 16 generatrices, a sector
  wider than a half disc.
- `oblique_cylinder_table`: a cylinder cut at 30° with its table of lengths.
- `elbow_three_elements`: a 90° elbow in three elements.
- `branch_pipe`: a branch on a main pipe twice its diameter, with its table.
- `bent_part_comma`: a channel bent in a press brake, decimal comma.
- `cylinder_inside_diameter`: a shell given by its inside diameter, the
  development alone.

## Complete example and appearance

**Required:** `part`; each part has its sizes (here `height`, `large_diameter` and
`small_diameter`). Everything else has a default.

```json
{
  "part": "frustum", "figure": "part_and_development", "thickness": 3,
  "diameter_type": "outside", "generatrices": 16, "height": 300, "large_diameter": 500,
  "small_diameter": 150,
  "show": {"dimensions": true, "generatrices": true, "values": true, "table": false},
  "decimal_sign": ".",
  "style": {
    "development": {"fill": "cyan!15", "color": "blue!80!black", "width": 1.6},
    "elevation": {"fill": "gray!12"},
    "generatrices": {"color": "orange!80!black", "width": 0.5},
    "generatrix_numbers": {"size": 7, "color": "orange!60!black"},
    "center_lines": {"color": "red!70!black"},
    "dimensions": {"color": "gray!60!black"},
    "construction_lines": {"color": "gray", "line": "dashed"},
    "view_names": {"bold": true},
    "theta": {"color": "red!80!black"}
  }
}
```

- **Direction and place:** `figure` draws the part, its development or both.
- **Show or hide:** `show` turns off the dimensions, the generatrices or their numbers;
  `"construction_lines": false`, `"dimension_4": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("sheet_metal", spec)` lists the
  names of a figure.
- **Names:** `elevation`, `center_lines`, `generatrices`, `dimensions`, `varnothing`,
  `dimension_3`, `plan_view`, `generatrix_numbers`, `view_names`, `development`,
  `construction_lines`, `points`, `S`, `dimension_4`, `dimension_5`, `sector_angle`,
  `theta`, `scale`.
