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
