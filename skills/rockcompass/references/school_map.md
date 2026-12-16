# `school_map`: outline maps for geography lessons

Vector outline maps of the **world**, **Africa** and **Cameroon** (its ten
regions), ready for a lesson, a test or its correction. Places to locate are
numbered on the map; the statement leaves blank lines to name them, the
solution lists their names. The outlines come from
[Natural Earth](https://www.naturalearthdata.com), which is in the public
domain.

## Base maps

| `map` | Content | Projection | Default width |
|---|---|---|---|
| `world` | 176 countries, main rivers and lakes | Equal Earth | 16 cm |
| `africa` | the 54 countries of Africa, with Europe and Arabia in grey | Lambert azimuthal equal-area | 13 cm |
| `cameroon` | the ten regions, with the neighbouring countries in grey | Lambert azimuthal equal-area | 11 cm |

The regional maps have a north arrow and a scale bar by default. The world map
has no single scale, so it has no scale bar.

## Places

A place is written as a string or an object:

```json
"Nigeria"
{"place": "Lake Chad"}
{"place": "Niger", "kind": "river"}
{"place": "Garoua", "name": "Garoua (river port)"}
{"lon": 9.17, "lat": 4.22, "name": "Mount Cameroon"}
```

- **Countries** by English or French name or ISO 3166 alpha-3 code
  (`"CMR"`, `"Cameroun"`, `"DRC"`, `"RDC"`, `"Ivory Coast"`).
- **Cameroon regions** by English or French name (`"Far North"`,
  `"Extreme-Nord"`, `"Adamawa"`, `"Adamaoua"`, `"Sud-Ouest"`...).
- **Rivers and lakes** of the base map. `"Lake Chad"` is a lake and
  `"Niger River"` a river; `kind` settles any other shared name.
- **Cities**: national capitals of the world and the main cities of Cameroon.
- **Any point** by `lon`, `lat` (degrees, east and north positive) and `name`.

An unknown name is reported with the places, rivers and lakes the map knows.

## Fields

| Field | Meaning |
|---|---|
| `map` | `world`, `africa` or `cameroon` |
| `title` | Title above the map |
| `highlight` | Countries or regions filled in colour (`color`: gray, yellow, orange, red, green, blue, purple, pink, brown, teal) |
| `markers` | Places to locate, numbered on the map |
| `marker_style` | `numbers` (1, 2, 3) or `letters` (A, B, C) |
| `cities` | Reference cities, drawn as dots with their names (a square for a capital) |
| `statement` | `true`: the legend leaves a blank line for each numbered place |
| `style` | `color` (light sea and land) or `blank` (white, for printing) |
| `show.borders` | Inner borders (`false` keeps the outline only) |
| `show.place_names` | Name every country or region on the map |
| `show.rivers`, `show.lakes` | Main rivers and lakes (lakes follow rivers by default) |
| `show.graticule` | Parallels and meridians with their degrees |
| `show.north_arrow`, `show.scale_bar` | North arrow, scale bar in km |
| `show.legend` | Legend under the map |
| `width` | Width of the map in cm (8 to 24) |

A small place gets its number outside, with a leader line to it. A river is
numbered halfway along its course, and a numbered river or lake is drawn even
when `show.rivers` is off.

## Facts

`facts` returns the projection, the scale (`km_per_cm` and `1:...`) of the
regional maps, the numbered places with their names, the highlighted places,
the coordinates of the cities and the great-circle distances between them
(for two to six cities).

## Examples

The ten regions of Cameroon, statement and solution:

```json
{
  "map": "cameroon",
  "title": "Name the ten regions of Cameroon",
  "statement": true,
  "markers": ["Far North", "North", "Adamawa", "Northwest", "Southwest",
              "West", "Littoral", "Centre", "East", "South"],
  "cities": ["Yaoundé"]
}
```

Set `"statement": false` for the correction. Rivers and lakes of Africa,
lettered:

```json
{
  "map": "africa",
  "markers": ["Nile River", "Congo River", "Niger River", "Lake Victoria", "Lake Chad"],
  "marker_style": "letters",
  "show": {"rivers": true, "borders": false}
}
```

A printable blank map with the regions named:

```json
{"map": "cameroon", "style": "blank", "show": {"place_names": true}}
```

## Source

Outlines, rivers, lakes and cities: Natural Earth, public domain
(1:110m for the world, 1:50m for Africa, 1:10m for Cameroon), simplified
with `scripts/build_map_data.py`. Borders are drawn as Natural Earth shows
them; some are disputed.
