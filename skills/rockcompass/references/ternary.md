# `ternary`: ternary diagrams and classification triangles

Plots compositions of three components that add up to 100 % on a triangle,
and names the field of each point on the classical classification
diagrams. The values of a point can be any positive amounts (counts,
masses, moles): they are normalised to 100 %.

| Template | Diagram | Components (in point order) |
|---|---|---|
| `qapf_plutonic` | QAPF double triangle of Streckeisen for plutonic rocks, 27 fields | `Q`, `A`, `P`, `F` |
| `qapf_volcanic` | QAPF double triangle for volcanic rocks | `Q`, `A`, `P`, `F` |
| `folk_sandstone` | Folk (1980) classification of sandstones | `Q`, `F`, `R` |
| `shepard` | Shepard (1954) sand-silt-clay classification | `sand`, `silt`, `clay` |
| `usda_soil` | USDA soil texture triangle, 12 classes | `clay`, `sand`, `silt` |
| `custom` | any three components, with fields of your own if you want | the `apices` |

On QAPF, Q is quartz, A alkali feldspar (with albite An0-5), P plagioclase
(An5-100) and F the feldspathoids. A rock cannot hold both quartz and
feldspathoids, so a point has Q = 0 or F = 0: it falls in the upper (QAP)
or the lower (FAP) triangle. The fields are numbered as in the IUGS
classification (Le Maitre et al., 2002) and listed beside the diagram. In
the volcanic diagram, andesite and basalt share fields 9-10 and are told
apart by their silica content or colour index, and no name is given above
60 % quartz.

A value on a limit goes to the field on the upper side of it: Q = 20 % is in
the 20-60 % band, and P / (A + P) = 35 % gives a monzogranite.

With `"statement": true` the diagram is drawn with the table of
compositions and blanks for the names, without the points: the student
plots and names them. The facts give the answers.

## Specification

```json
{"template": "qapf_plutonic",
 "points": [{"label": "G1", "Q": 34, "A": 38, "P": 28},
            {"label": "N1", "A": 55, "P": 10, "F": 35}]}
```

| Field | Meaning | Default |
|---|---|---|
| `template` | `qapf_plutonic`, `qapf_volcanic`, `folk_sandstone`, `shepard`, `usda_soil` or `custom` | `custom` |
| `points` | up to 300 compositions (see below) | none |
| `apices` | labels of the apices (top, left, right); required for `custom` | the template's |
| `fields` | for `custom`: fields, each `{"name", "vertices": [[top, left, right], ...]}` | none |
| `lines` | up to 20 lines `{"from", "to", "label", "color", "style"}` between two compositions; style `solid`, `dashed`, `dotted` or `arrow` | none |
| `connect` | join the points in their order with arrows (a trend) | `false` |
| `color`, `marker` | default colour and marker of the points (`dot`, `circle`, `square`, `triangle`, `diamond`, `cross`, `star`) | `red`, `dot` |
| `statement` | the diagram, the table and blanks for the names, points not plotted | `false` |
| `side` | length of a side of the triangle, cm (5 to 14) | 9, or 7.5 for QAPF |
| `show` | `fields`, `field_labels` (`auto`, `names`, `numbers`, `none`), `fill`, `grid`, `ticks`, `key`, `table`, `point_labels` | see below |
| `title` | title over the diagram | the template's |

A point can be written in several ways:

- `{"label": "S1", "sand": 40, "silt": 40, "clay": 20}`: named components, in any order; missing ones are 0;
- `{"label": "S1", "values": [20, 40, 40]}` or `[20, 40, 40]`: in the order of the components;
- `"20/40/40"`: a string in the same order.

Each point may also have `color`, `marker` and `position` (where its label
goes: `above right`, `above left`, `below right`, `below left`, `above`,
`below`, `left`, `right`; by default the first place that is clear of the
names of the fields, of the sides and of the other points).

Labels such as `SiO2` or `Al2O3` are written with subscripts.

By default the QAPF diagrams show field numbers with a key, the other
templates show field names, and the grid and the percentages along the
edges are drawn on `usda_soil` and `custom`.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Facts

| Fact | Meaning |
|---|---|
| `points` | each point: `composition` in %, `raw_total`, `field_id`, `field`, `position_cm`; on QAPF also `triangle` (QAP or FAP) and `P_over_A_plus_P`; on Folk the `ratio` R / (F + R) in % |
| `fields` | the fields of the diagram, with their numbers |
| `unclassified` | labels of the points that fall in no field |
| `components`, `apices`, `ratio` | the components and the ratio that splits the fan-shaped fields |

## Examples

Soil horizons on the USDA triangle:

```json
{"template": "usda_soil",
 "points": [{"label": "Ap", "sand": 42, "silt": 38, "clay": 20},
            {"label": "Bt", "sand": 24, "silt": 34, "clay": 42}]}
```

An evolution of sediments along an estuary, joined by arrows:

```json
{"template": "shepard", "connect": true,
 "points": [{"label": "E1", "sand": 88, "silt": 8, "clay": 4},
            {"label": "E2", "sand": 40, "silt": 42, "clay": 18},
            {"label": "E3", "sand": 5, "silt": 35, "clay": 60}]}
```

A chemical system with phases and tie-lines:

```json
{"apices": ["SiO2", "CaO", "Al2O3"],
 "points": [{"label": "anorthite", "values": [2, 1, 1]}, {"label": "wollastonite", "values": [1, 1, 0]}],
 "lines": [{"from": [2, 1, 1], "to": [1, 1, 0], "style": "dashed"}]}
```

A custom diagram with its own fields:

```json
{"apices": ["Carbonate", "Clay", "Sand"],
 "fields": [{"name": "limestone", "vertices": [[100, 0, 0], [90, 10, 0], [90, 0, 10]]}],
 "points": [{"label": "M1", "values": [93, 4, 3]}]}
```

## Sources

Le Maitre R. W. et al. (2002), *Igneous Rocks: A Classification and
Glossary of Terms*, Cambridge University Press (QAPF of Streckeisen,
1976 and 1978). Folk R. L. (1980), *Petrology of Sedimentary Rocks*.
Shepard F. P. (1954), Nomenclature based on sand-silt-clay ratios,
*Journal of Sedimentary Petrology* 24. USDA, *Soil Survey Manual*.

## Complete example and appearance

**Required:** `template` or `apices`, and `points` with their `values`. Everything else
has a default.

```json
{
  "title": "Modal compositions of a granitoid suite",
  "template": "qapf_plutonic",
  "points": [
    {"values": [34, 38, 28, 0], "label": "G1", "position": "above left"},
    {"values": [28, 22, 50, 0], "label": "G2", "position": "above right"},
    {"values": [24, 9, 67, 0], "label": "G3", "position": "above left"},
    {"values": [26, 2, 72, 0], "label": "T1", "position": "above right"},
    {"values": [12, 40, 48, 0], "label": "M1", "position": "above right"},
    {"values": [3, 6, 91, 0], "label": "D1", "position": "above left"},
    {"values": [2, 78, 20, 0], "label": "S1", "position": "above left"},
    {"values": [0, 55, 10, 35], "label": "N1", "position": "above right"}
  ],
  "connect": false, "color": "red", "marker": "dot", "statement": false,
  "show": {"fields": true, "field_labels": "auto", "fill": true, "table": true, "point_labels": true},
  "style": {
    "granodiorite": {"fill": "orange!45"},
    "monzogranite": {"fill": "red!25"},
    "tonalite": {"fill": "yellow!50"},
    "boundaries": {"color": "gray!70!black"},
    "points": {"color": "blue!80!black", "size": 1.4},
    "T_1": {"color": "red!80!black"},
    "point_labels": {"bold": true}, "apices": {"size": 13}, "frame": {"width": 1.6},
    "title": {"size": 12, "bold": true}
  }
}
```

- **Direction and place:** `position` moves the name of a point; `connect` joins the
  points in the order of the list.
- **Show or hide:** `show` turns off the names of the fields, the table or the names of
  the points; `"foidolite": false`, `"S_1": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("ternary", spec)` lists the names
  of a figure.
- **Names:** `field_labels`, `grid`, `ticks`, `key`, `field_fills`, `fields`,
  `quartzolite`, `quartz_rich_granitoid`, `alkali_feldspar_granite`, `syenogranite`,
  `monzogranite`, `granodiorite`, `tonalite`, `quartz_alkali_feldspar_syenite`,
  `quartz_syenite`, `quartz_monzonite`, `quartz_monzodiorite_quartz_monzogabbro`,
  `quartz_diorite_quartz_gabbro_quartz_anorthosite`, `alkali_feldspar_syenite`,
  `syenite`, `monzonite`, `monzodiorite_monzogabbro`, `diorite_gabbro_anorthosite`,
  `foid_bearing_alkali_feldspar_syenite`, `foid_bearing_syenite`,
  `foid_bearing_monzonite`, `foid_bearing_monzodiorite_monzogabbro`,
  `foid_bearing_diorite_gabbro_anorthosite`, `foid_syenite`, `foid_monzosyenite`,
  `foid_monzodiorite_foid_monzogabbro`, `foid_diorite_foid_gabbro`, `foidolite`,
  `boundaries`, `label_quartzolite`, `label_quartz_rich_granitoid`,
  `label_alkali_feldspar_granite`, `label_syenogranite`,
  `label_quartz_alkali_feldspar_syenite`, `label_quartz_syenite`,
  `label_quartz_monzonite`, `label_quartz_monzodiorite_quartz_monzogabbro`,
  `label_quartz_diorite_quartz_gabbro_quartz_anorthosite`,
  `label_alkali_feldspar_syenite`, `frame`, `apices`, `points`, `table`, `compositions`,
  `field_names`, `G_1`, `G_2`, `G_3`, `T_1`, `M_1`, `D_1`, `S_1`, `N_1`, `point_labels`,
  `title`...
