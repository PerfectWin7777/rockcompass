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

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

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

## Complete example and appearance

**Required:** nothing: `map` is the `world`, `africa` or `cameroon`. Places go in
`cities`, `highlights` and `labels`. Everything else has a default.

```json
{
  "map": "cameroon", "title": "Main cities and rivers of Cameroon",
  "cities": [
    {"place": "Yaoundé"},
    {"place": "Douala"},
    {"place": "Garoua"},
    {"place": "Maroua"},
    {"place": "Bamenda"},
    {"place": "Bafoussam"},
    {"place": "Ngaoundéré"},
    {"place": "Bertoua"},
    {"place": "Ebolowa"},
    {"place": "Buea"},
    {"place": "Kribi"}
  ],
  "statement": false,
  "show": {
    "borders": true, "place_names": false, "rivers": true, "lakes": true, "graticule": true,
    "legend": true
  },
  "width": 11,
  "style": {
    "preset": "blank", "land": {"fill": "yellow!12"}, "sea": {"fill": "cyan!20"},
    "context": {"fill": "gray!12"},
    "rivers": {"color": "blue!70", "width": 0.9},
    "sanaga": {"width": 2},
    "cities": {"fill": "red!70", "size": 1.2},
    "capitals": {"fill": "black"},
    "douala": {"fill": "orange", "size": 1.6},
    "graticule": {"color": "gray!40"},
    "source": false,
    "title": {"size": 12, "bold": true}
  }
}
```

- **Direction and place:** `region` or `bounds` frames a part of the map; `position`
  places the name of a city around its dot.
- **Show or hide:** `show` turns off the rivers, the lakes, the borders, the graticule
  or the names; `"kribi": false` hides one city, `"sanaga": false` one river.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("school_map", spec)` lists the
  names of a figure.
- **Names:** `sea`, `context`, `republic_of_the_congo`,
  `democratic_republic_of_the_congo`, `central_african_republic`, `nigeria`, `lakes`,
  `chad`, `gabon`, `rivers`, `niger`, `equatorial_guinea`, `sao_tome_and_principe`,
  `coast`, `areas`, `land`, `south`, `far_north`, `north`, `adamawa`, `northwest`,
  `southwest`, `east`, `littoral`, `west`, `center`, `borders`, `border_south`,
  `border_far_north`, `border_north`, `benue`, `chari`, `dja`, `kadei`, `logone`, `lom`,
  `mbam`, `sanaga`, `sangha`, `ubangi`, `vina`, `mbakaou`, `graticule`, `place_names`,
  `frame`, `cities`, `capitals`, `yaounde`, `douala`, `garoua`, `maroua`, `bamenda`,
  `bafoussam`, `ngaoundere`, `bertoua`, `ebolowa`, `buea`, `kribi`, `title`, `source`...

