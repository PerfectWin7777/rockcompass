# `age_pyramid`: population pyramids

Draws the age pyramid of a population: males on the left, females on the
right, one bar per age group from the youngest at the bottom, in numbers of
people or in per cent of the whole population. Under the title it gives the
total, the shares under 15 and aged 65 and over, the median age and the sex
ratio. The outline of another year or place can be laid over the bars to
compare them.

## Specification

```json
{"title": "Population pyramid of Cameroon", "subtitle": "around 2020, approximate values",
 "unit": "percent",
 "male":   [7.9, 7.0, 6.3, 5.6, 4.8, 4.0, 3.4, 2.9, 2.3, 1.8, 1.4, 1.1, 0.8, 0.6, 0.4, 0.25, 0.2],
 "female": [7.7, 6.9, 6.2, 5.5, 4.8, 4.1, 3.5, 2.9, 2.3, 1.8, 1.5, 1.2, 0.9, 0.7, 0.5, 0.3, 0.3]}
```

| Field | Meaning | Default |
|---|---|---|
| `male`, `female` | population of each age group, youngest first (aliases `men`, `women`, `males`, `females`) | required |
| `groups` | labels of the age groups, e.g. `["0-14", "15-29", "30+"]`; `"80+"`, `"80 and over"` or `"under 5"` also work (aliases `ages`, `age_groups`) | 5-year groups `0-4`, `5-9`, ... with the last one open |
| `unit` | `"count"` (people) or `"percent"` (per cent of the whole population) | `"count"` |
| `display` | draw the bars as `"count"` or as `"percent"` of the total; `"auto"` keeps the unit | `"auto"` |
| `unit_label` | unit of the counts, e.g. `"thousands"` | none |
| `compare` | `{"label": "2000", "male": [...], "female": [...]}`: an outline of another year or place, with the same groups and unit | none |
| `open_width` | width in years assumed for the open last group (`80+`), for the median and mean ages | 10 |
| `labels` | names of the two halves | Males, Females |
| `colors` | colours of the two halves, from black, blue, red, green, orange, purple, teal, brown, magenta, gray | blue, red |
| `title`, `subtitle` | title, and a line under it for the place, the year or the source (aliases `country`, `place`) | none |
| `statement` | an exercise: empty axes with the age groups, and the table of values | `false` |
| `width`, `height` | size in cm | 12 and 8 |
| `show.values` | write each value at the end of its bar | `false` |
| `show.summary` | the line of indicators under the title | `true` |
| `show.table` | the table of values beside the pyramid | `false` |
| `show.legend` | the legend of the comparison | `true` |
| `show.grid` | vertical grid lines | `true` |

A list of rows is also accepted:
`"data": [{"age": "0-4", "male": 1210, "female": 1180}, ...]`.

## What is computed

`facts` returns the total and the total of each sex, the sex ratio (males
per 100 females), the shares under 15, from 15 to 64 and aged 65 and over,
the dependency ratios (young, old and total, per 100 people aged 15 to 64),
the median age of the whole population and of each sex, the mean age, the
largest group, and a rough reading of the shape: **expansive** (the base is
the widest part and each of the first three groups is larger than the next),
**constrictive** (the base is clearly narrower than the widest group) or
**stationary**. With `compare` it also gives the same indicators for the
outline and the change of the total in per cent.

Groups that straddle 15 or 65 (for example `10-19`) are split in proportion
to their years. The median is interpolated inside its group.

## Examples

Two years of an imaginary town, with the counts on the bars:

```json
{"title": "An imaginary town, 2000 and 2025", "subtitle": "2025", "unit": "count", "unit_label": "people",
 "groups": ["0-9", "10-19", "20-29", "30-39", "40-49", "50-59", "60-69", "70-79", "80+"],
 "male":   [1180, 1250, 1100, 1210, 1290, 1150, 980, 620, 310],
 "female": [1120, 1190, 1080, 1230, 1320, 1210, 1080, 760, 520],
 "compare": {"label": "2000",
             "male":   [1520, 1480, 1350, 1300, 1120, 860, 610, 380, 150],
             "female": [1460, 1430, 1330, 1310, 1150, 900, 700, 480, 260]},
 "show": {"values": true}}
```

An exercise: empty axes and the table of values.

```json
{"title": "Exercise: draw the age pyramid of this village", "unit": "count",
 "groups": ["0-14", "15-29", "30-44", "45-59", "60-74", "75+"],
 "male": [410, 330, 240, 170, 90, 30], "female": [400, 340, 250, 180, 110, 50],
 "statement": true}
```

The values for real countries in the examples are approximate: use the
figures of your own source for real work.
