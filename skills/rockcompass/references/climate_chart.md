# `climate_chart`: climate diagrams (Gaussen, Walter and Lieth)

Draws the climate diagram of a station from its twelve monthly normals:
precipitation as bars (or a curve) on the left axis, mean temperature as a
curve on the right axis, the two axes scaled so that **P = 2T** (Gaussen and
Bagnouls). A month is **dry** when its precipitation is below twice its
temperature: those months are shaded. Under the title the figure gives the
mean annual temperature, the annual precipitation and the
**Koppen-Geiger** climate type, and a table of the values sits under the
chart.

## Specification

```json
{"station": "Douala, Cameroon",
 "location": "4.0 N, 13 m, approximate normals",
 "latitude": 4.0,
 "temperature": [27.0, 27.4, 27.2, 26.9, 26.6, 25.7, 24.6, 24.6, 25.2, 25.6, 26.3, 26.8],
 "precipitation": [51, 77, 191, 233, 326, 416, 695, 712, 597, 423, 140, 56]}
```

| Field | Meaning | Default |
|---|---|---|
| `temperature` | 12 mean monthly temperatures from January, in degrees C (aliases `T`, `temperatures`) | required |
| `precipitation` | 12 monthly precipitation totals from January, in mm (aliases `P`, `rainfall`, `rain`) | required |
| `station` | name of the station, used as the title (aliases `city`, `place`, `name`) | none |
| `title` | title, instead of the station name | none |
| `location` | coordinates, altitude or source, written under the title | none |
| `latitude` | latitude in degrees, negative in the south: sets the hemisphere for the Koppen type | none |
| `t_min`, `t_max` | 12 mean minimum and maximum temperatures: a band around the temperature curve | none |
| `ratio` | scale of the axes, P = ratio x T; also the limit of a dry month | 2 |
| `precipitation_style` | `"bars"`, or `"line"` to fill the dry area between the two curves (orange) and the wet area (blue), as Gaussen drew it | `"bars"` |
| `compress` | `"above_100"` draws precipitation above 100 mm at one tenth of the scale (Walter and Lieth); `"none"` never; `"auto"` when a month passes 250 mm and would dwarf the temperature curve | `"auto"` |
| `start_month` | first month on the axis: `7` starts in July, the usual choice in the southern hemisphere | 1 |
| `month_labels` | 12 labels from January, e.g. `["Jan", "Feb", ...]` | J F M A M J J A S O N D |
| `hemisphere` | `"north"`, `"south"` or `"auto"` (from `latitude`, or else the warmer half of the year) | `"auto"` |
| `statement` | an exercise: the table of values and empty axes to draw on | `false` |
| `width`, `height` | size of the chart in cm | 12 and 7 |
| `show.dry_season` | shade the dry months | `true` |
| `show.values` | write each value on its bar and point | `false` |
| `show.table` | table of the monthly values | `true` |
| `show.summary` | mean temperature, annual precipitation and climate type under the title | `true` |
| `show.koppen` | the Koppen-Geiger type in the summary | `true` |
| `show.grid` | horizontal grid lines | `true` |

A list of month objects is also accepted: `"months": [{"T": 27.0, "P": 51}, ...]`.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## What is computed

`facts` returns the mean annual temperature, the annual range, the warmest
and coldest months, the annual precipitation, the wettest and driest
months, the dry months (`P < ratio x T`) and the dry seasons as runs of
consecutive months (wrapping round December), the hemisphere used, and the
Koppen-Geiger code with its name.

The Koppen-Geiger type follows Peel, Finlayson and McMahon (2007):

| Group | Rule |
|---|---|
| E (polar) | warmest month below 10 degrees C: ET above 0, EF otherwise |
| B (arid) | annual precipitation below 10 x Pth, where Pth = 2 x mean temperature, + 28 when 70 % of the rain falls in the summer half-year, + 14 when neither half gets 70 %; BW (desert) below 5 x Pth, BS (steppe) otherwise; h when the mean is at least 18 degrees C, k otherwise |
| A (tropical) | coldest month at least 18 degrees C: Af when the driest month gets 60 mm, Am when it gets 100 - P/25, Aw (or As) otherwise |
| C (temperate) | coldest month between 0 and 18 degrees C |
| D (continental) | coldest month at 0 degrees C or below |

C and D take a second letter, s (dry summer), w (dry winter) or f (no dry
season), and a third, a (hot summer, warmest month at least 22 degrees C),
b (4 months at 10 degrees C or more), c, or d (coldest month below -38
degrees C). The summer half-year is April to September in the north and
October to March in the south.

## Examples

A Mediterranean station with the dry summer filled between the curves:

```json
{"station": "Marseille, France", "latitude": 43.3, "precipitation_style": "line",
 "temperature": [7.3, 8.3, 11.1, 13.9, 17.8, 21.7, 24.6, 24.2, 20.6, 16.5, 11.3, 8.1],
 "precipitation": [53, 32, 33, 55, 41, 23, 8, 26, 63, 79, 63, 50]}
```

A southern station, its year starting in July, with the minimum and maximum
temperatures:

```json
{"station": "Sydney, Australia", "latitude": -33.9, "start_month": 7,
 "temperature": [23.0, 22.9, 21.7, 19.1, 16.3, 13.9, 13.0, 14.1, 16.4, 18.5, 20.3, 22.0],
 "precipitation": [101, 118, 130, 127, 123, 130, 98, 80, 69, 77, 84, 77],
 "t_min": [19.5, 19.6, 18.4, 15.3, 12.3, 9.9, 8.6, 9.6, 11.9, 14.3, 16.3, 18.1],
 "t_max": [26.5, 26.3, 25.1, 22.8, 20.1, 17.8, 17.3, 18.6, 20.9, 22.8, 24.0, 25.9]}
```

An exercise for students: the values and empty axes.

```json
{"title": "Exercise: draw the climate diagram of Garoua", "station": "Garoua", "latitude": 9.3,
 "temperature": [26.4, 28.9, 31.9, 32.9, 30.6, 27.8, 26.3, 25.9, 26.3, 27.4, 27.6, 26.4],
 "precipitation": [0, 0, 3, 30, 110, 155, 190, 240, 190, 60, 2, 0],
 "compress": "none", "statement": true}
```

The values in the examples are approximate normals: give the series of your
own source for real work.

## Complete example and appearance

**Required:** `temperature` and `precipitation`: twelve monthly means each, from
January. Everything else has a default.

```json
{
  "station": "Douala, Cameroon", "location": "4.0 N, 13 m, approximate normals",
  "temperature": [27, 27.4, 27.2, 26.9, 26.6, 25.7, 24.6, 24.6, 25.2, 25.6, 26.3, 26.8],
  "precipitation": [51, 77, 191, 233, 326, 416, 695, 712, 597, 423, 140, 56],
  "ratio": 2, "precipitation_style": "bars", "compress": "auto", "start_month": 1,
  "latitude": 4, "hemisphere": "auto", "statement": false, "width": 12, "height": 7,
  "show": {"dry_season": true, "values": false, "table": true, "summary": true, "koppen": true, "grid": true},
  "style": {
    "bars": {"fill": "cyan!45", "color": "cyan!50!black"},
    "temperature_curve": {"color": "red!80!black", "width": 1.8},
    "temperature_points": {"fill": "white", "color": "red!80!black"},
    "temperature_axis": {"color": "red!80!black"},
    "precipitation_axis": {"color": "cyan!50!black"},
    "grid": {"color": "gray!40", "line": "dotted"},
    "title": {"size": 13, "bold": true},
    "table": {"size": 8}
  }
}
```

- **Direction and place:** `start_month` starts the year in any month (7 in the southern
  hemisphere), `compress` shortens the rains above 100 mm.
- **Show or hide:** `show` turns on the values and off the table, the summary, the
  Köppen type or the dry season; `"bar_july": false` hides one month.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("climate_chart", spec)` lists the
  names of a figure.
- **Names:** `legend`, `dry_season`, `grid`, `axis`, `precipitation`,
  `precipitation_axis`, `temperature`, `temperature_axis`, `break_line`, `months`,
  `table`, `header`, `temperature_row`, `precipitation_row`, `month_january`,
  `month_february`, `ticks`, `frame`, `precipitation_title`, `bars`, `bar_january`,
  `bar_february`, `summary`, `koppen`, `title`, `year`, `rules`...
