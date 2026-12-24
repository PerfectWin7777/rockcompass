# age_pyramid

Population pyramids by age and sex, in counts or per cent, with the shares under 15 and over 65, dependency ratio, median age and sex ratio, and the outline of another year to compare

[All the tools](../README.md) · [Guide of `age_pyramid`](../../../src/rockcompass/tools/age_pyramid/guide.md)

[Cameroon expansive](#cameroon-expansive) · [Complete](#complete) · [Country in thousands](#country-in-thousands) · [Japan constrictive](#japan-constrictive) · [Pyramid statement](#pyramid-statement) · [Town comparison](#town-comparison)

## Cameroon expansive

![age_pyramid / cameroon_expansive](cameroon_expansive.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Population pyramid of Cameroon",
  "subtitle": "around 2020, approximate values",
  "unit": "percent",
  "male": [
    7.9,
    7.0,
    6.3,
    5.6,
    4.8,
    4.0,
    3.4,
    2.9,
    2.3,
    1.8,
    1.4,
    1.1,
    0.8,
    0.6,
    0.4,
    0.25,
    0.2
  ],
  "female": [
    7.7,
    6.9,
    6.2,
    5.5,
    4.8,
    4.1,
    3.5,
    2.9,
    2.3,
    1.8,
    1.5,
    1.2,
    0.9,
    0.7,
    0.5,
    0.3,
    0.3
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "groups": 17,
  "unit": "percent",
  "total": 101.85,
  "male_total": 50.75,
  "female_total": 51.1,
  "sex_ratio": 99.3,
  "percent_under_15": 41.2,
  "percent_15_64": 55.6,
  "percent_65_and_over": 3.2,
  "dependency_ratio": 79.9,
  "young_dependency_ratio": 74.2,
  "old_dependency_ratio": 5.7,
  "median_age": 19.0,
  "median_age_male": 18.7,
  "median_age_female": 19.3,
  "mean_age": 23.3,
  "largest_group": "0-4",
  "shape": "expansive",
  "open_group_width_assumed": 10.0
}
```

</details>

## Complete

![age_pyramid / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Population pyramid of Cameroon",
  "subtitle": "around 2020, approximate values",
  "male": [
    7.9,
    7,
    6.3,
    5.6,
    4.8,
    4,
    3.4,
    2.9,
    2.3,
    1.8,
    1.4,
    1.1,
    0.8,
    0.6,
    0.4,
    0.25,
    0.2
  ],
  "female": [
    7.7,
    6.9,
    6.2,
    5.5,
    4.8,
    4.1,
    3.5,
    2.9,
    2.3,
    1.8,
    1.5,
    1.2,
    0.9,
    0.7,
    0.5,
    0.3,
    0.3
  ],
  "unit": "percent",
  "display": "auto",
  "open_width": 10,
  "labels": [
    "Men",
    "Women"
  ],
  "colors": [
    "teal",
    "orange"
  ],
  "statement": false,
  "width": 12,
  "height": 8,
  "show": {
    "values": false,
    "summary": true,
    "table": false,
    "legend": true,
    "grid": true
  },
  "style": {
    "male": {
      "fill": "teal!55",
      "color": "teal!60!black"
    },
    "female": {
      "fill": "orange!60",
      "color": "orange!60!black"
    },
    "age_0_4": {
      "width": 1.2
    },
    "values": {
      "show": true,
      "size": 7
    },
    "grid": {
      "color": "gray!50",
      "line": "dotted"
    },
    "male_title": {
      "label": "Men"
    },
    "female_title": {
      "label": "Women"
    },
    "title": {
      "size": 13,
      "bold": true
    },
    "summary": {
      "italic": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "groups": 17,
  "unit": "percent",
  "total": 101.85,
  "male_total": 50.75,
  "female_total": 51.1,
  "sex_ratio": 99.3,
  "percent_under_15": 41.2,
  "percent_15_64": 55.6,
  "percent_65_and_over": 3.2,
  "dependency_ratio": 79.9,
  "young_dependency_ratio": 74.2,
  "old_dependency_ratio": 5.7,
  "median_age": 19.0,
  "median_age_male": 18.7,
  "median_age_female": 19.3,
  "mean_age": 23.3,
  "largest_group": "0-4",
  "shape": "expansive",
  "open_group_width_assumed": 10.0
}
```

</details>

## Country in thousands

![age_pyramid / country_in_thousands](country_in_thousands.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "An imaginary country",
  "subtitle": "census counts in thousands, illustrative",
  "unit": "count",
  "unit_label": "thousands",
  "display": "count",
  "male": [
    1210,
    1150,
    1090,
    1020,
    940,
    860,
    780,
    700,
    620,
    540,
    450,
    370,
    290,
    220,
    150,
    90,
    60
  ],
  "female": [
    1180,
    1130,
    1070,
    1010,
    940,
    870,
    790,
    720,
    640,
    560,
    480,
    400,
    320,
    250,
    180,
    120,
    90
  ],
  "show": {
    "table": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "groups": 17,
  "unit": "count",
  "total": 21290.0,
  "male_total": 10540.0,
  "female_total": 10750.0,
  "sex_ratio": 98.0,
  "percent_under_15": 32.1,
  "percent_15_64": 62.5,
  "percent_65_and_over": 5.4,
  "dependency_ratio": 60.1,
  "young_dependency_ratio": 51.4,
  "old_dependency_ratio": 8.7,
  "median_age": 24.7,
  "median_age_male": 24.3,
  "median_age_female": 25.3,
  "mean_age": 28.3,
  "largest_group": "0-4",
  "shape": "expansive",
  "open_group_width_assumed": 10.0
}
```

</details>

## Japan constrictive

![age_pyramid / japan_constrictive](japan_constrictive.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Population pyramid of Japan",
  "subtitle": "around 2020, approximate values",
  "unit": "percent",
  "male": [
    1.8,
    2.0,
    2.1,
    2.2,
    2.5,
    2.5,
    2.6,
    2.9,
    3.3,
    3.9,
    3.5,
    3.1,
    2.9,
    3.3,
    3.6,
    2.5,
    3.3
  ],
  "female": [
    1.7,
    1.9,
    2.0,
    2.1,
    2.4,
    2.4,
    2.5,
    2.8,
    3.2,
    3.8,
    3.5,
    3.1,
    3.0,
    3.5,
    4.1,
    3.1,
    6.0
  ],
  "colors": [
    "teal",
    "orange"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "groups": 17,
  "unit": "percent",
  "total": 99.1,
  "male_total": 48.0,
  "female_total": 51.1,
  "sex_ratio": 93.9,
  "percent_under_15": 11.6,
  "percent_15_64": 58.7,
  "percent_65_and_over": 29.7,
  "dependency_ratio": 70.3,
  "young_dependency_ratio": 19.8,
  "old_dependency_ratio": 50.5,
  "median_age": 49.3,
  "median_age_male": 47.7,
  "median_age_female": 51.1,
  "mean_age": 48.1,
  "largest_group": "80+",
  "shape": "constrictive",
  "open_group_width_assumed": 10.0
}
```

</details>

## Pyramid statement

![age_pyramid / pyramid_statement](pyramid_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: draw the age pyramid of this village",
  "subtitle": "illustrative counts",
  "unit": "count",
  "groups": [
    "0-14",
    "15-29",
    "30-44",
    "45-59",
    "60-74",
    "75+"
  ],
  "male": [
    410,
    330,
    240,
    170,
    90,
    30
  ],
  "female": [
    400,
    340,
    250,
    180,
    110,
    50
  ],
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "groups": 6,
  "unit": "count",
  "total": 2600.0,
  "male_total": 1270.0,
  "female_total": 1330.0,
  "sex_ratio": 95.5,
  "percent_under_15": 31.2,
  "percent_15_64": 60.6,
  "percent_65_and_over": 8.2,
  "dependency_ratio": 64.9,
  "young_dependency_ratio": 51.4,
  "old_dependency_ratio": 13.5,
  "median_age": 26.0,
  "median_age_male": 25.2,
  "median_age_female": 26.7,
  "mean_age": 29.9,
  "largest_group": "0-14",
  "shape": "expansive",
  "open_group_width_assumed": 10.0
}
```

</details>

## Town comparison

![age_pyramid / town_comparison](town_comparison.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "An imaginary town, 2000 and 2025",
  "subtitle": "2025",
  "unit": "count",
  "unit_label": "people",
  "groups": [
    "0-9",
    "10-19",
    "20-29",
    "30-39",
    "40-49",
    "50-59",
    "60-69",
    "70-79",
    "80+"
  ],
  "male": [
    1180,
    1250,
    1100,
    1210,
    1290,
    1150,
    980,
    620,
    310
  ],
  "female": [
    1120,
    1190,
    1080,
    1230,
    1320,
    1210,
    1080,
    760,
    520
  ],
  "compare": {
    "label": "2000",
    "male": [
      1520,
      1480,
      1350,
      1300,
      1120,
      860,
      610,
      380,
      150
    ],
    "female": [
      1460,
      1430,
      1330,
      1310,
      1150,
      900,
      700,
      480,
      260
    ]
  },
  "show": {
    "values": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "groups": 9,
  "unit": "count",
  "total": 18600.0,
  "male_total": 9090.0,
  "female_total": 9510.0,
  "sex_ratio": 95.6,
  "percent_under_15": 18.9,
  "percent_15_64": 63.7,
  "percent_65_and_over": 17.4,
  "dependency_ratio": 57.1,
  "young_dependency_ratio": 29.7,
  "old_dependency_ratio": 27.4,
  "median_age": 39.8,
  "median_age_male": 38.4,
  "median_age_female": 41.0,
  "mean_age": 40.0,
  "largest_group": "40-49",
  "shape": "stationary",
  "open_group_width_assumed": 10.0,
  "compare": {
    "label": "2000",
    "total": 17790.0,
    "percent_under_15": 24.9,
    "percent_65_and_over": 10.8,
    "median_age": 31.2,
    "change_percent": 4.6
  }
}
```

</details>
