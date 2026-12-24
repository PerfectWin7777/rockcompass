# climate_chart

Climate diagrams of a station: monthly precipitation and temperature on axes scaled P = 2T (Gaussen), the dry months, annual totals and the Koppen-Geiger climate type

[All the tools](../README.md) · [Guide of `climate_chart`](../../../src/rockcompass/tools/climate_chart/guide.md)

[Cairo desert](#cairo-desert) · [Climate statement](#climate-statement) · [Complete](#complete) · [Douala monsoon](#douala-monsoon) · [Maroua gaussen](#maroua-gaussen) · [Moscow continental](#moscow-continental) · [Paris oceanic](#paris-oceanic) · [Sydney southern](#sydney-southern) · [Yaounde savanna](#yaounde-savanna)

## Cairo desert

![climate_chart / cairo_desert](cairo_desert.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Cairo, Egypt",
  "location": "30.1 N, approximate normals",
  "latitude": 30.1,
  "temperature": [
    14.0,
    15.2,
    17.5,
    21.3,
    24.8,
    27.4,
    28.0,
    28.0,
    26.3,
    23.9,
    19.4,
    15.6
  ],
  "precipitation": [
    5,
    4,
    4,
    1,
    0,
    0,
    0,
    0,
    0,
    1,
    3,
    6
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Cairo, Egypt",
  "mean_temperature": 21.8,
  "annual_range": 14.0,
  "warmest_month": "July",
  "coldest_month": "January",
  "annual_precipitation": 24.0,
  "wettest_month": "December",
  "driest_month": "May",
  "ratio": 2.0,
  "dry_months": [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
  ],
  "dry_month_count": 12,
  "dry_seasons": [
    [
      "January",
      "December"
    ]
  ],
  "hemisphere": "north",
  "koppen": "BWh",
  "koppen_name": "hot desert"
}
```

</details>

## Climate statement

![climate_chart / climate_statement](climate_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: draw the climate diagram of Garoua (Cameroon)",
  "station": "Garoua",
  "latitude": 9.3,
  "temperature": [
    26.4,
    28.9,
    31.9,
    32.9,
    30.6,
    27.8,
    26.3,
    25.9,
    26.3,
    27.4,
    27.6,
    26.4
  ],
  "precipitation": [
    0,
    0,
    3,
    30,
    110,
    155,
    190,
    240,
    190,
    60,
    2,
    0
  ],
  "compress": "none",
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Garoua",
  "mean_temperature": 28.2,
  "annual_range": 7.0,
  "warmest_month": "April",
  "coldest_month": "August",
  "annual_precipitation": 980.0,
  "wettest_month": "August",
  "driest_month": "January",
  "ratio": 2.0,
  "dry_months": [
    "January",
    "February",
    "March",
    "April",
    "November",
    "December"
  ],
  "dry_month_count": 6,
  "dry_seasons": [
    [
      "November",
      "April"
    ]
  ],
  "hemisphere": "north",
  "koppen": "Aw",
  "koppen_name": "tropical savanna"
}
```

</details>

## Complete

![climate_chart / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Douala, Cameroon",
  "location": "4.0 N, 13 m, approximate normals",
  "temperature": [
    27,
    27.4,
    27.2,
    26.9,
    26.6,
    25.7,
    24.6,
    24.6,
    25.2,
    25.6,
    26.3,
    26.8
  ],
  "precipitation": [
    51,
    77,
    191,
    233,
    326,
    416,
    695,
    712,
    597,
    423,
    140,
    56
  ],
  "ratio": 2,
  "precipitation_style": "bars",
  "compress": "auto",
  "start_month": 1,
  "latitude": 4,
  "hemisphere": "auto",
  "statement": false,
  "width": 12,
  "height": 7,
  "show": {
    "dry_season": true,
    "values": false,
    "table": true,
    "summary": true,
    "koppen": true,
    "grid": true
  },
  "style": {
    "bars": {
      "fill": "cyan!45",
      "color": "cyan!50!black"
    },
    "temperature_curve": {
      "color": "red!80!black",
      "width": 1.8
    },
    "temperature_points": {
      "fill": "white",
      "color": "red!80!black"
    },
    "temperature_axis": {
      "color": "red!80!black"
    },
    "precipitation_axis": {
      "color": "cyan!50!black"
    },
    "grid": {
      "color": "gray!40",
      "line": "dotted"
    },
    "title": {
      "size": 13,
      "bold": true
    },
    "table": {
      "size": 8
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Douala, Cameroon",
  "mean_temperature": 26.2,
  "annual_range": 2.8,
  "warmest_month": "February",
  "coldest_month": "July",
  "annual_precipitation": 3917.0,
  "wettest_month": "August",
  "driest_month": "January",
  "ratio": 2.0,
  "dry_months": [
    "January"
  ],
  "dry_month_count": 1,
  "dry_seasons": [
    [
      "January",
      "January"
    ]
  ],
  "hemisphere": "north",
  "koppen": "Am",
  "koppen_name": "tropical monsoon"
}
```

</details>

## Douala monsoon

![climate_chart / douala_monsoon](douala_monsoon.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Douala, Cameroon",
  "location": "4.0 N, 13 m, approximate normals",
  "latitude": 4.0,
  "temperature": [
    27.0,
    27.4,
    27.2,
    26.9,
    26.6,
    25.7,
    24.6,
    24.6,
    25.2,
    25.6,
    26.3,
    26.8
  ],
  "precipitation": [
    51,
    77,
    191,
    233,
    326,
    416,
    695,
    712,
    597,
    423,
    140,
    56
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Douala, Cameroon",
  "mean_temperature": 26.2,
  "annual_range": 2.8,
  "warmest_month": "February",
  "coldest_month": "July",
  "annual_precipitation": 3917.0,
  "wettest_month": "August",
  "driest_month": "January",
  "ratio": 2.0,
  "dry_months": [
    "January"
  ],
  "dry_month_count": 1,
  "dry_seasons": [
    [
      "January",
      "January"
    ]
  ],
  "hemisphere": "north",
  "koppen": "Am",
  "koppen_name": "tropical monsoon"
}
```

</details>

## Maroua gaussen

![climate_chart / maroua_gaussen](maroua_gaussen.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Maroua, Cameroon",
  "location": "10.6 N, 420 m, approximate normals",
  "latitude": 10.6,
  "temperature": [
    25.3,
    27.9,
    31.4,
    33.4,
    31.6,
    28.6,
    26.6,
    25.8,
    26.5,
    27.6,
    26.9,
    25.3
  ],
  "precipitation": [
    0,
    0,
    3,
    22,
    66,
    117,
    193,
    250,
    140,
    33,
    1,
    0
  ],
  "precipitation_style": "line",
  "compress": "none"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Maroua, Cameroon",
  "mean_temperature": 28.1,
  "annual_range": 8.1,
  "warmest_month": "April",
  "coldest_month": "January",
  "annual_precipitation": 825.0,
  "wettest_month": "August",
  "driest_month": "January",
  "ratio": 2.0,
  "dry_months": [
    "January",
    "February",
    "March",
    "April",
    "October",
    "November",
    "December"
  ],
  "dry_month_count": 7,
  "dry_seasons": [
    [
      "October",
      "April"
    ]
  ],
  "hemisphere": "north",
  "koppen": "BSh",
  "koppen_name": "hot steppe"
}
```

</details>

## Moscow continental

![climate_chart / moscow_continental](moscow_continental.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Moscow, Russia",
  "location": "55.8 N, approximate normals",
  "latitude": 55.8,
  "temperature": [
    -6.2,
    -5.9,
    -0.7,
    6.9,
    13.4,
    17.2,
    19.2,
    17.0,
    11.3,
    5.4,
    -0.4,
    -4.4
  ],
  "precipitation": [
    53,
    44,
    39,
    37,
    61,
    78,
    84,
    78,
    66,
    71,
    55,
    52
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Moscow, Russia",
  "mean_temperature": 6.1,
  "annual_range": 25.4,
  "warmest_month": "July",
  "coldest_month": "January",
  "annual_precipitation": 718.0,
  "wettest_month": "July",
  "driest_month": "April",
  "ratio": 2.0,
  "dry_months": [],
  "dry_month_count": 0,
  "dry_seasons": [],
  "hemisphere": "north",
  "koppen": "Dfb",
  "koppen_name": "humid continental, warm summer"
}
```

</details>

## Paris oceanic

![climate_chart / paris_oceanic](paris_oceanic.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Paris, France",
  "location": "48.8 N, approximate normals",
  "latitude": 48.8,
  "temperature": [
    5.0,
    5.6,
    8.8,
    11.5,
    15.2,
    18.3,
    20.5,
    20.3,
    16.9,
    13.0,
    8.3,
    5.5
  ],
  "precipitation": [
    51,
    41,
    48,
    52,
    63,
    50,
    62,
    53,
    48,
    62,
    51,
    58
  ],
  "precipitation_style": "line",
  "t_min": [
    2.7,
    2.8,
    5.3,
    7.3,
    10.9,
    13.8,
    15.8,
    15.7,
    12.7,
    9.6,
    5.8,
    3.4
  ],
  "t_max": [
    7.2,
    8.3,
    12.2,
    15.6,
    19.6,
    22.7,
    25.2,
    25.0,
    21.1,
    16.3,
    10.8,
    7.5
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Paris, France",
  "mean_temperature": 12.4,
  "annual_range": 15.5,
  "warmest_month": "July",
  "coldest_month": "January",
  "annual_precipitation": 639.0,
  "wettest_month": "May",
  "driest_month": "February",
  "ratio": 2.0,
  "dry_months": [],
  "dry_month_count": 0,
  "dry_seasons": [],
  "hemisphere": "north",
  "koppen": "Cfb",
  "koppen_name": "temperate oceanic"
}
```

</details>

## Sydney southern

![climate_chart / sydney_southern](sydney_southern.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Sydney, Australia",
  "location": "33.9 S, approximate normals, year from July",
  "latitude": -33.9,
  "temperature": [
    23.0,
    22.9,
    21.7,
    19.1,
    16.3,
    13.9,
    13.0,
    14.1,
    16.4,
    18.5,
    20.3,
    22.0
  ],
  "precipitation": [
    101,
    118,
    130,
    127,
    123,
    130,
    98,
    80,
    69,
    77,
    84,
    77
  ],
  "start_month": 7
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Sydney, Australia",
  "mean_temperature": 18.4,
  "annual_range": 10.0,
  "warmest_month": "January",
  "coldest_month": "July",
  "annual_precipitation": 1214.0,
  "wettest_month": "March",
  "driest_month": "September",
  "ratio": 2.0,
  "dry_months": [],
  "dry_month_count": 0,
  "dry_seasons": [],
  "hemisphere": "south",
  "koppen": "Cfa",
  "koppen_name": "humid subtropical"
}
```

</details>

## Yaounde savanna

![climate_chart / yaounde_savanna](yaounde_savanna.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Yaounde, Cameroon",
  "location": "3.9 N, 760 m, approximate normals",
  "latitude": 3.9,
  "temperature": [
    24.4,
    25.0,
    24.7,
    24.4,
    24.0,
    23.2,
    22.3,
    22.4,
    22.9,
    23.0,
    23.8,
    24.1
  ],
  "precipitation": [
    16,
    46,
    136,
    176,
    200,
    152,
    63,
    87,
    215,
    293,
    122,
    23
  ],
  "show": {
    "values": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Yaounde, Cameroon",
  "mean_temperature": 23.7,
  "annual_range": 2.7,
  "warmest_month": "February",
  "coldest_month": "July",
  "annual_precipitation": 1529.0,
  "wettest_month": "October",
  "driest_month": "January",
  "ratio": 2.0,
  "dry_months": [
    "January",
    "February",
    "December"
  ],
  "dry_month_count": 3,
  "dry_seasons": [
    [
      "December",
      "February"
    ]
  ],
  "hemisphere": "north",
  "koppen": "Aw",
  "koppen_name": "tropical savanna"
}
```

</details>
