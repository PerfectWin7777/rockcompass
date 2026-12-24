# `cross_section`: topographic profiles and geological cross-sections

Draws a section along a line, and goes as far as the inputs allow:

1. **Topographic profile.** With profile points read on a map, or with a
   digital elevation model (DEM) and the line, the tool draws the profile at
   a round vertical scale, with the vertical exaggeration, the scales, the
   places along the line and, on request, the points and the slope of each
   segment.
2. **Geological cross-section.** Add the units (oldest first) and the
   contacts where their bases crop out, with their dips: the boundaries are
   carried down at the apparent dip of the line, folds are bent through the
   outcrops, missing bases are drawn from the thicknesses, and faults offset
   everything by their throw. Unconformities cut the older boundaries; dykes
   and intrusive bodies are drawn across them; wells give the depth of every
   boundary they cross.
3. **Section from a map.** Give a DEM, a vector geological map (GeoJSON,
   shapefile or GeoPackage), its faults and its dip measurements, and the
   line: the tool reads the outcrops, the contacts, the faults and the
   nearest dips along the line and builds the section by itself.

Missing inputs are listed in the facts, with what they would add. Apparent
dips are computed from the true dips and the angle between the line and the
dip direction.

With `"statement": true` the figure becomes an exercise: with geology the
depth is left blank (the surface, the outcrops and the dips stay, the
student draws the section); without geology the topography is left blank
and the profile points are written on a strip along the distance axis, to
be plotted by hand. The facts give the answers.

## Specification

```json
{"title": "Folded sedimentary cover", "distance_unit": "km", "azimuth": 135,
 "profile": [[0, 310], [1.0, 395], [2.0, 415], [3.0, 330], [4.0, 390], [5.0, 470], [6.0, 400]],
 "units": [
   {"name": "t1", "lithology": "shale", "label": "Black shales", "age": "Silurian"},
   {"name": "t2", "lithology": "sandstone", "thickness": 150},
   {"name": "t3", "lithology": "limestone", "thickness": 120},
   {"name": "t4", "lithology": "marl"}],
 "contacts": [
   {"x": 0.35, "base_of": "t2", "dip": 35, "dip_direction": 135},
   {"x": 1.9, "base_of": "t4", "dip": 25, "dip_direction": "SE"},
   {"x": 3.9, "base_of": "t4", "dip": 30, "dip_direction": 315},
   {"x": 5.6, "base_of": "t2", "dip": 30, "dip_direction": "NW"}],
 "faults": [{"x": 4.8, "kind": "normal", "dip": 65, "toward": "right", "throw": 80}],
 "wells": [{"x": 3.0, "label": "BH1"}]}
```

| Field | Meaning | Default |
|---|---|---|
| `profile` | points `[distance, elevation]` or `[distance, elevation, "label"]` (or `{"x", "z", "label"}`), distances increasing | none |
| `dem` | a DEM: `{"path": "dem.tif"}` (GeoTIFF or ESRI ASCII grid `.asc`) or `{"grid": {"origin": [x, y], "cell": 50, "values": [[...], ...]}}` (rows from north to south, origin at the centre of the upper-left cell); `samples` points along the line | none |
| `line` | `{"start": [x, y], "end": [x, y]}` in the coordinates of the DEM and the map; `geographic` for longitude and latitude (read from a GeoTIFF when it says so) | none |
| `map` | the geological map (see below) | none |
| `distance_unit` | `m`, `km`, or `map_cm` (distances measured on the map, with `map_scale`) | `m` |
| `map_scale` | denominator of the map scale, e.g. 50000 | none |
| `elevation_unit` | `m` or `ft` | `m` |
| `azimuth` | azimuth of the line from A to A' (degrees, or N, NE, SSW...); computed from `line` | none |
| `length` | length of the line when nothing else gives it | none |
| `units` | units from the oldest to the youngest (`units_order: "youngest_first"` to reverse); see below | none |
| `contacts` | outcrops of the base of a unit: `{"x", "base_of", "dip", "dip_direction"}`, or `"toward": "right"`/`"left"` instead of a direction; a 0 or 90 degree dip needs neither | none |
| `faults` | `{"x", "kind", "dip", "throw", "label"}`, kind `normal`, `reverse`, `thrust`, `vertical` or `unknown`; `dip_direction` or `toward` give the side the fault plane dips to (needed unless the fault is vertical) | none |
| `dykes` | `{"x", "width", "unit", "dip", "dip_direction"}` | none |
| `bodies` | intrusive bodies, plutons, lenses: `{"unit", "points": [[distance, elevation], ...]}` | none |
| `places` | `{"x", "label", "kind"}` with kind `summit`, `village`, `river`, `road` or `point` | none |
| `wells` | boreholes `{"x", "label", "depth"}`; to the bottom of the section by default | none |
| `bottom` | elevation of the base of the drawing | computed |
| `vertical_exaggeration` | vertical scale over horizontal scale | 1 with geology, chosen for a round scale otherwise |
| `width`, `height` | size of the section in cm | 16, from the exaggeration |
| `style` | `smooth` (curved boundaries) or `kink` (straight segments, chevron folds) | `smooth` |
| `symbols` | `usgs` or `french` patterns | `usgs` |
| `language` | `en` or `fr` for the axes, the notes and the legend | `en` |
| `decimal_sign` | `.` or `,` for the numbers written | a comma in French, a point in English |
| `colors` | tint the units | `true` |
| `statement` | an exercise | `false` |
| `blank` | what a statement leaves out: `topography`, `geology`, `depth`, `faults`, `legend`, `labels`, `dips`, `wells` | `depth` with geology, `topography` without |
| `show` | `grid`, `slopes`, `points`, `legend`, `scale_bar`, `exaggeration`, `surface_dips`, `labels`, `right_axis`, `surface_geology` | all `true` but `slopes` and `points` |
| `start_label`, `end_label`, `title`, `location` | names of the ends of the line, title and subtitle | `A`, `A'` |

## Units

| Field | Meaning |
|---|---|
| `name` | short code used by the contacts, dykes and bodies, written in the section |
| `lithology` | pattern, as in `stratigraphic_log` (sandstone, shale, limestone, marl, granite, gneiss, basalt...) |
| `label`, `age` | text of the legend |
| `thickness` | true thickness, used when a base never crops out |
| `unconformity` | the base of the unit cuts the older boundaries (drawn with a wavy line) |
| `color` | TikZ colour of the fill |

A unit used only by dykes or bodies is intrusive: it has no base in the
stack and is drawn over the layers.

## Map

```json
{"path": "geology.gpkg", "layer": "units", "unit_field": "CODE",
 "faults": "faults", "measurements": "dips",
 "dip_field": "dip", "direction_field": "dip_direction"}
```

`path` is a GeoJSON, a shapefile (with its `.dbf`) or a GeoPackage; or give
the polygons inline in `features`. `faults` and `measurements` are paths,
tables of the same GeoPackage, GeoJSON, or (for measurements) a list of
`{"x", "y", "dip", "dip_direction"}`. Each contact between two units on the
line takes the nearest measurement within `max_distance` (a quarter of the
line by default); a fault takes its dip and kind from `fault_dip_field` and
`fault_kind_field`. The unit field is guessed from usual names (unit, code,
name, formation, lithology...). No GDAL is needed: the readers are written
in pure Python.

## Facts

The facts give the level reached and what is missing; the length, the
azimuth and the direction; the topography (lowest and highest points and
where, relief, true length, mean slope and overall gradient, steepest slope
and where, total climb and descent, and each segment of a profile); the
vertical exaggeration and both scales; the outcrops along the line; each
contact with its elevation, true and apparent dip and the side it dips to;
each fault with its apparent dip, hanging wall, throw, downthrown side and
movement; the true thickness of each unit bounded by two contacts; the
boundaries crossed by each well with their depth and elevation; the units in
and out of the section; the unconformities; and warnings for inconsistent
data (a boundary crossing an older one, a given thickness that the contacts
contradict, a fault whose measured offset contradicts its kind, a dip
measured far from a contact).

## Complete example and appearance

**Required:** `profile`, the points of the ground (or a `dem`). The geology comes from
`units` with their `contacts`, `faults`, `intrusions` and `wells`. Everything else has a
default.

```json
{
  "title": "A graben between two normal faults", "start_label": "A", "end_label": "A'",
  "distance_unit": "m", "elevation_unit": "m",
  "profile": [
    {"x": 0, "z": 520},
    {"x": 400, "z": 530},
    {"x": 800, "z": 545},
    {"x": 1200, "z": 520},
    {"x": 1600, "z": 470},
    {"x": 2000, "z": 450},
    {"x": 2400, "z": 455},
    {"x": 2800, "z": 490},
    {"x": 3200, "z": 540},
    {"x": 3600, "z": 560},
    {"x": 4000, "z": 555}
  ],
  "azimuth": 90,
  "units": [
    {"name": "B", "lithology": "granite", "label": "Granite basement"},
    {"name": "S", "lithology": "sandstone", "label": "Sandstones", "thickness": 120},
    {"name": "C", "lithology": "claystone", "label": "Claystones", "thickness": 90},
    {"name": "L", "lithology": "limestone", "label": "Limestones", "thickness": 100},
    {"name": "Q", "lithology": "sand", "label": "Alluvium"}
  ],
  "units_order": "oldest_first",
  "contacts": [
    {"dip": 6, "dip_direction": 90, "x": 300, "base_of": "L"},
    {"dip": 6, "dip_direction": 90, "x": 3500, "base_of": "L"}
  ],
  "faults": [
    {"dip": 65, "dip_direction": 90, "x": 1150, "kind": "normal", "throw": 150, "label": "F1"},
    {"dip": 65, "dip_direction": 270, "x": 2900, "kind": "normal", "throw": 150, "label": "F2"}
  ],
  "wells": [{"x": 2000, "label": "Borehole S1"}],
  "width": 16, "symbols": "usgs", "language": "en", "colors": true, "statement": false,
  "show": {
    "grid": true, "slopes": false, "points": false, "legend": true, "scale_bar": true,
    "exaggeration": true, "surface_dips": true, "labels": true, "right_axis": true,
    "surface_geology": true
  },
  "style": {
    "preset": "smooth", "granite": {"fill": "red!25"},
    "sandstone": {"fill": "yellow!45"},
    "claystone": {"fill": "green!25"},
    "limestone": {"fill": "cyan!30"},
    "sand": {"fill": "orange!30"},
    "faults": {"color": "red!80!black", "width": 1.8},
    "F_1": {"label": "West fault"}, "topography": {"width": 1.6}, "wells": {"color": "blue"},
    "title": {"size": 13, "bold": true}
  }
}
```

- **Direction and place:** `azimuth` is the bearing of the line from left to right:
  every dip is projected on it. A fault dips towards its `dip_direction` and moves by
  its `kind` and its `throw`.
- **Show or hide:** `show` turns off the grid, the legend, the scale bar or the right
  axis; `"surface_dips": false` or `"wells": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("cross_section", spec)` lists the
  names of a figure.
- **Names:** `grid`, `units`, `granite`, `legend`, `B`, `sandstone`, `S`, `claystone`,
  `C`, `limestone`, `L`, `sand`, `Q`, `contacts`, `base_s`, `base_c`, `labels`,
  `label_b`, `label_s`, `label_l`, `surface_geology`, `faults`, `F_1`, `F_2`,
  `fault_arrows`, `topography`, `points`, `slopes`, `surface_dips`, `wells`,
  `borehole_s1`, `well_tops`, `frame`, `axis`, `tick_labels`, `right_axis`, `ticks`,
  `elevation_axis`, `distance_axis`, `ends`, `start_label`, `end_label`, `title`,
  `exaggeration`, `scale_bar`, `legend_title`... `rockcompass elements cross_section`
  lists them all.
