# `stratigraphic_log`: sedimentary logs and stratigraphic columns

Draws a sedimentary log (field log, core or well log) or a stratigraphic
column from a list of layers, from the base to the top. The width of the
column follows the grain size, each lithology gets its pattern, and the
margins carry the chronostratigraphy, the formations, the samples, the
height scale, the trends, the structures and fossils, measured curves such as
a gamma-ray log, the facies, the environments and a description. A legend
of everything drawn is built at the bottom.

The patterns follow the USGS (FGDC) conventions or the conventions taught
in francophone courses (`"symbols": "french"`), simplified for a figure.
Headers and legend can be written in English or in French
(`"language": "fr"`).

With `"statement": true` the log becomes an exercise: the lithology, the
grain sizes, the structures, the trends and the legend are left blank by
default (choose with `blank`), and the facts give the answers.

## Specification

```json
{"title": "Field log, Mungo River section",
 "layers": [
   {"thickness": 4, "lithology": "granite", "description": "Weathered basement"},
   {"hiatus": "Paleozoic to Lower Cretaceous missing"},
   {"thickness": 6, "lithology": "conglomerate", "grain": "pebble", "grain_top": "coarse",
    "base_contact": "unconformity", "structures": ["imbrication"], "stage": "Albian"},
   {"thickness": 3, "lithology": "sandstone/shale", "grain": "fine", "beds": 6},
   {"thickness": 4, "lithology": "shale", "fossils": ["ammonite"], "stage": "Turonian"}],
 "trends": [{"base": 4, "top": 10, "kind": "fining"}],
 "marks": [{"height": 12, "label": "MG-1"}]}
```

| Field | Meaning | Default |
|---|---|---|
| `layers` | 1 to 80 layers, from the base to the top (see below) | none |
| `order` | `bottom_up`, or `top_down` when the list starts at the top (a well) | `bottom_up` |
| `unit` | unit of the thicknesses: `m`, `cm`, `km` or `ft` | `m` |
| `axis` | `height` (0 at the base) or `depth` (grows downward from the top) | `height` |
| `origin` | value of the scale at the base (height) or at the top (depth), e.g. 1200 for a well section starting at 1200 m | 0 |
| `symbols` | `usgs` or `french` patterns | `usgs` |
| `language` | `en` or `fr` for the headers and the legend | `en` |
| `decimal_sign` | `.` or `,` for the numbers written | a comma in French, a point in English |
| `colors` | tint the lithologies | `true` |
| `grain_scale` | grain-size scale under the column: `auto`, `clastic`, `carbonate` (Dunham), `both` or `none` (a plain stratigraphic column, all layers the same width) | `auto` |
| `curves` | up to 4 measured curves (see below) | none |
| `trends` | intervals with a triangle: `fining`, `coarsening`, `thinning`, `thickening`, `deepening`, `shallowing`, `transgressive`, `regressive` | none |
| `marks` | samples and other points: `{"height", "label", "kind"}` with kind `sample`, `photo`, `fault`, `fossil_bed`, `key_bed` or `note` | none |
| `statement` | an exercise with blank columns | `false` |
| `blank` | columns left blank: `lithology`, `limits`, `grain`, `structures`, `description`, `chronostratigraphy`, `lithostratigraphy`, `facies`, `environment`, `curves`, `trends`, `legend` | `lithology`, `grain`, `structures`, `trends`, `legend` |
| `height` | height of the column in cm, 6 to 40 | 16 |
| `scale` | fixed vertical scale in cm per unit; overrides `height` | none |
| `column_width` | width of the column at the coarsest grain, cm | 4.5 |
| `description_width` | width of the description column, cm | 5.5 |
| `min_thickness` | thinnest drawn layer in cm; thinner layers are drawn at this thickness and listed in the facts | 0.12 |
| `show` | `chronostratigraphy`, `lithostratigraphy`, `axis`, `grain_axis`, `structures`, `description`, `facies`, `environment`, `legend`, `names`, `headers`, `thickness` (write each thickness in the description), `color`, `ages` | all `true` but `thickness` |
| `title`, `location` | title and subtitle | none |

A column appears only when some layer fills it: no `facies` in the layers,
no facies column.

## Layers

| Field | Meaning |
|---|---|
| `thickness` | thickness in the unit of the log |
| `lithology` | main rock (list below); `"sandstone/shale"` is an interbedded layer and `"limestone+shale"` a mixed one |
| `secondary`, `mix`, `ratio`, `beds` | second rock, how it occurs (`mixed`, `interbedded`, `lenses`, `nodules`), its share (0 to 1) and the number of beds of an interbedded layer |
| `grain` | grain size, which sets the width (list below); defaults to the usual grain of the lithology |
| `grain_top` | grain size at the top of a graded layer: the side of the column slopes |
| `base_contact` | `sharp` (default), `gradational` (dashed), `erosional` (wavy), `unconformity` (bold wavy, carried across the age columns), `fault` (red, with half-arrows) or `uncertain` (dotted, with a "?") |
| `structures`, `fossils` | up to 6 of each (lists below) |
| `name` | short label in the bed column, e.g. a bed number |
| `description`, `color` | text of the description column; the colour is added in italics |
| `system`, `series`, `stage` | chronostratigraphy; consecutive layers with the same value are merged, and known units get their ICS colour |
| `formation`, `member` | lithostratigraphy |
| `facies`, `environment` | facies code or name, depositional environment |
| `age_base`, `age_top` | ages in Ma, written in the margin; they must not grow upward |

A hiatus is a layer of its own, `{"hiatus": "Cenomanian missing"}`, with
`age_base` and `age_top` if known: the facts then give the missing time.

French names are accepted for the lithologies, contacts, structures and
fossils (`gres`, `calcaire`, `marne`, `argile`, `discordance`, `ravinement`,
`stratification oblique`, `ammonite`...).

**Lithologies.** Clastic: clay, claystone, shale, black_shale, mudstone,
silt, siltstone, sand, sandstone, arkose, greywacke, quartzite, gravel,
conglomerate, breccia, till. Carbonate and other chemical rocks: limestone,
chalk, oolitic_limestone, bioclastic_limestone, reef_limestone, travertine,
marl, dolomite, gypsum, anhydrite, halite, chert, ironstone, phosphorite.
Organic: coal, lignite. Volcanic: tuff, volcanic_breccia, basalt, andesite,
rhyolite. Plutonic and metamorphic: granite, diorite, gabbro, basement,
gneiss, schist, slate, marble. Surface: soil, laterite, covered (no
exposure).

**Grain sizes.** Clastic, from the narrowest: clay, silt, very_fine, fine,
medium, coarse, very_coarse, granule, pebble, cobble, boulder. Carbonate
(Dunham): lime_mudstone, wackestone, packstone, grainstone, boundstone,
floatstone, rudstone, crystalline.

**Structures.** planar_lamination, cross_bedding, trough_cross_bedding,
herringbone, hummocky, current_ripples, wave_ripples, climbing_ripples,
flaser, wavy_bedding, lenticular, graded_bedding, reverse_grading, massive,
imbrication, mud_clasts, flute_casts, load_casts, convolute, slump, dish,
mud_cracks, rain_prints, rootlets, bioturbation, burrows, fenestrae,
stylolites, nodules, concretions, hardground, karst.

**Fossils.** ammonite, belemnite, bivalve, gastropod, brachiopod, coral,
colonial_coral, rudist, crinoid, echinoid, bryozoan, sponge, trilobite,
graptolite, foraminifera, nummulite, radiolaria, ostracod, algae,
stromatolite, shell_fragments, fish, tooth, bone, plant, leaf, wood, spores.

## Curves

```json
{"name": "GR", "unit": "API", "fill": true,
 "points": [[0, 110], [6, 105], [12, 65], [19, 30]]}
```

Points are `[height, value]` pairs, heights in the unit of the log measured
from the base. `style` is `line`, `points`, `line_points` or `bars`;
`range` fixes the axis; `reverse` makes values grow to the left; `fill`
shades the area left of the curve.

## Facts

The facts give the total thickness and the scale; the thickness and share of
each lithology (a mixed or interbedded layer is split by its ratio); each
layer with its base and top; the exposed share; the sand share of the
clastics and the sand-to-shale ratio; the carbonate share; the surfaces
(erosional, unconformities, faults); the hiatuses with the missing time; the
graded beds and the fining- or coarsening-upward sequences of three beds or
more; the systems, series, stages, formations, members, facies and
environments with their extent; the sedimentation rates where ages are
given; the beds drawn thicker than the scale; and the marks.

## Complete example and appearance

**Required:** `layers`, each with its `thickness` and its `lithology`. Everything else
has a default.

```json
{
  "title": "Synthetic stratigraphic column of a rift basin",
  "location": "Formation thicknesses in metres (teaching example)",
  "layers": [
    {
      "thickness": 300, "lithology": "basement", "mix": "mixed", "name": "Basement",
      "system": "Precambrian"
    },
    {
      "thickness": 450, "lithology": "conglomerate", "secondary": "sandstone",
      "mix": "interbedded", "beds": 6, "base_contact": "unconformity", "system": "Cretaceous",
      "series": "Lower Cretaceous", "formation": "Lower Clastics", "age_base": 130
    },
    {
      "thickness": 250, "lithology": "halite", "secondary": "anhydrite", "mix": "interbedded",
      "system": "Cretaceous", "series": "Lower Cretaceous", "formation": "Salt",
      "age_top": 112
    },
    {
      "thickness": 600, "lithology": "limestone", "secondary": "marl", "mix": "interbedded",
      "system": "Cretaceous", "series": "Upper Cretaceous", "formation": "Platform"
    },
    {
      "thickness": 0, "lithology": "covered", "mix": "mixed", "age_base": 66, "age_top": 56,
      "hiatus": true, "label": "Paleocene missing"
    },
    {
      "thickness": 500, "lithology": "shale", "base_contact": "unconformity",
      "system": "Paleogene", "series": "Eocene", "formation": "Marine Shales", "age_base": 56
    },
    {
      "thickness": 350, "lithology": "sandstone", "system": "Neogene", "series": "Miocene",
      "formation": "Deltaic Sands"
    },
    {"thickness": 150, "lithology": "sand", "system": "Quaternary", "formation": "Recent"}
  ],
  "order": "bottom_up", "unit": "m", "axis": "height", "origin": 0, "symbols": "usgs",
  "colors": true, "language": "en", "grain_scale": "none", "statement": false, "height": 16,
  "column_width": 3, "description_width": 5.5, "curve_width": 2.6, "min_thickness": 0.12,
  "show": {
    "chronostratigraphy": true, "lithostratigraphy": true, "axis": true, "grain_axis": true,
    "structures": false, "description": false, "facies": true, "environment": true,
    "legend": true, "names": true, "headers": true, "thickness": false, "color": true,
    "ages": true
  },
  "style": {
    "limestone": {"fill": "cyan!35"},
    "sandstone": {"fill": "yellow!50"},
    "shale": {"fill": "green!25"}, "basement": {"fill": "red!25"},
    "unconformity": {"color": "red!80!black", "width": 1.8},
    "outline": {"width": 1.4},
    "ages": {"color": "blue!80!black"},
    "formation": {"fill": "gray!8"},
    "headers": {"bold": true},
    "title": {"size": 13, "bold": true}
  }
}
```

- **Direction and place:** `order` reads the list from the bottom or from the top,
  `axis` counts heights or depths.
- **Show or hide:** `show` turns off the ages, the names, the legend, the headers or the
  colours; `"series": false`, `"layer_3": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("stratigraphic_log", spec)` lists
  the names of a figure.
- **Names:** `ages`, `chronostratigraphy`, `lithostratigraphy`, `axis`, `names`,
  `structures`, `facies`, `environment`, `description`, `age_130`, `age_112`, `system`,
  `precambrian`, `headers`, `frame`, `cretaceous`, `paleogene`, `neogene`, `quaternary`,
  `series`, `lower_cretaceous`, `upper_cretaceous`, `eocene`, `miocene`, `formation`,
  `lower_clastics`, `salt`, `platform`, `marine_shales`, `deltaic_sands`, `recent`,
  `tick_labels`, `ticks`, `layers`, `legend`, `basement`, `conglomerate`, `layer_2`,
  `sandstone`, `halite`, `layer_3`, `limestone`, `bed_lines`, `anhydrite`, `marl`,
  `shale`, `sand`, `outline`, `contacts`, `unconformity`, `sharp`, `header_ages`,
  `header_system`, `location`, `title`, `legend_title`...
