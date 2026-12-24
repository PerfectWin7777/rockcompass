# school_map

Outline maps of the world, Africa and Cameroon (regions) from Natural Earth: places to locate, highlighted countries, rivers, lakes, cities, graticule, north arrow and scale bar.

[All the tools](../README.md) · [Guide of `school_map`](../../../src/rockcompass/tools/school_map/guide.md)

[Africa countries solution](#africa-countries-solution) · [Africa countries statement](#africa-countries-statement) · [Africa rivers lakes](#africa-rivers-lakes) · [Cameroon cities rivers](#cameroon-cities-rivers) · [Cameroon regions solution](#cameroon-regions-solution) · [Cameroon regions statement](#cameroon-regions-statement) · [Complete](#complete) · [World capitals](#world-capitals)

## Africa countries solution

![school_map / africa_countries_solution](africa_countries_solution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "africa",
  "title": "Twelve countries of Africa",
  "statement": false,
  "highlight": [
    "Cameroon"
  ],
  "markers": [
    "Nigeria",
    "Chad",
    "Egypt",
    "Algeria",
    "Democratic Republic of the Congo",
    "Kenya",
    "South Africa",
    "Madagascar",
    "Senegal",
    "Ethiopia",
    "Gabon",
    "Rwanda"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "africa",
  "projection": "Lambert azimuthal equal-area",
  "source": "Natural Earth (public domain)",
  "km_per_cm": 601.8,
  "scale": "1:60,000,000",
  "highlighted": [
    "Cameroon"
  ],
  "markers": [
    {
      "label": "1",
      "name": "Nigeria",
      "kind": "country"
    },
    {
      "label": "2",
      "name": "Chad",
      "kind": "country"
    },
    {
      "label": "3",
      "name": "Egypt",
      "kind": "country"
    },
    {
      "label": "4",
      "name": "Algeria",
      "kind": "country"
    },
    {
      "label": "5",
      "name": "Democratic Republic of the Congo",
      "kind": "country"
    },
    {
      "label": "6",
      "name": "Kenya",
      "kind": "country"
    },
    {
      "label": "7",
      "name": "South Africa",
      "kind": "country"
    },
    {
      "label": "8",
      "name": "Madagascar",
      "kind": "country"
    },
    {
      "label": "9",
      "name": "Senegal",
      "kind": "country"
    },
    {
      "label": "10",
      "name": "Ethiopia",
      "kind": "country"
    },
    {
      "label": "11",
      "name": "Gabon",
      "kind": "country"
    },
    {
      "label": "12",
      "name": "Rwanda",
      "kind": "country"
    }
  ]
}
```

</details>

## Africa countries statement

![school_map / africa_countries_statement](africa_countries_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "africa",
  "title": "Locate these countries",
  "statement": true,
  "highlight": [
    "Cameroon"
  ],
  "markers": [
    "Nigeria",
    "Chad",
    "Egypt",
    "Algeria",
    "Democratic Republic of the Congo",
    "Kenya",
    "South Africa",
    "Madagascar",
    "Senegal",
    "Ethiopia",
    "Gabon",
    "Rwanda"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "africa",
  "projection": "Lambert azimuthal equal-area",
  "source": "Natural Earth (public domain)",
  "km_per_cm": 601.8,
  "scale": "1:60,000,000",
  "highlighted": [
    "Cameroon"
  ],
  "markers": [
    {
      "label": "1",
      "name": "Nigeria",
      "kind": "country"
    },
    {
      "label": "2",
      "name": "Chad",
      "kind": "country"
    },
    {
      "label": "3",
      "name": "Egypt",
      "kind": "country"
    },
    {
      "label": "4",
      "name": "Algeria",
      "kind": "country"
    },
    {
      "label": "5",
      "name": "Democratic Republic of the Congo",
      "kind": "country"
    },
    {
      "label": "6",
      "name": "Kenya",
      "kind": "country"
    },
    {
      "label": "7",
      "name": "South Africa",
      "kind": "country"
    },
    {
      "label": "8",
      "name": "Madagascar",
      "kind": "country"
    },
    {
      "label": "9",
      "name": "Senegal",
      "kind": "country"
    },
    {
      "label": "10",
      "name": "Ethiopia",
      "kind": "country"
    },
    {
      "label": "11",
      "name": "Gabon",
      "kind": "country"
    },
    {
      "label": "12",
      "name": "Rwanda",
      "kind": "country"
    }
  ]
}
```

</details>

## Africa rivers lakes

![school_map / africa_rivers_lakes](africa_rivers_lakes.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "africa",
  "title": "Great rivers and lakes of Africa",
  "markers": [
    "Nile River",
    "Congo River",
    "Niger River",
    "Zambezi River",
    "Orange River",
    "Senegal River",
    "Lake Victoria",
    "Lake Tanganyika",
    "Lake Chad"
  ],
  "marker_style": "letters",
  "show": {
    "rivers": true,
    "lakes": true,
    "borders": false,
    "graticule": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "africa",
  "projection": "Lambert azimuthal equal-area",
  "source": "Natural Earth (public domain)",
  "km_per_cm": 601.8,
  "scale": "1:60,000,000",
  "markers": [
    {
      "label": "A",
      "name": "Nile",
      "kind": "river"
    },
    {
      "label": "B",
      "name": "Congo River",
      "kind": "river"
    },
    {
      "label": "C",
      "name": "Niger River",
      "kind": "river"
    },
    {
      "label": "D",
      "name": "Zambezi River",
      "kind": "river"
    },
    {
      "label": "E",
      "name": "Orange River",
      "kind": "river"
    },
    {
      "label": "F",
      "name": "Senegal River",
      "kind": "river"
    },
    {
      "label": "G",
      "name": "Lake Victoria",
      "kind": "lake"
    },
    {
      "label": "H",
      "name": "Lake Tanganyika",
      "kind": "lake"
    },
    {
      "label": "I",
      "name": "Lake Chad",
      "kind": "lake"
    }
  ]
}
```

</details>

## Cameroon cities rivers

![school_map / cameroon_cities_rivers](cameroon_cities_rivers.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "cameroon",
  "title": "Main cities and rivers of Cameroon",
  "style": "blank",
  "cities": [
    "Yaoundé",
    "Douala",
    "Garoua",
    "Maroua",
    "Bamenda",
    "Bafoussam",
    "Ngaoundéré",
    "Bertoua",
    "Ebolowa",
    "Buea",
    "Kribi"
  ],
  "show": {
    "borders": false,
    "rivers": true,
    "lakes": true,
    "graticule": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "cameroon",
  "projection": "Lambert azimuthal equal-area",
  "source": "Natural Earth (public domain)",
  "km_per_cm": 100.2,
  "scale": "1:10,000,000",
  "cities": [
    {
      "name": "Yaoundé",
      "lon": 11.515,
      "lat": 3.869
    },
    {
      "name": "Douala",
      "lon": 9.708,
      "lat": 4.062
    },
    {
      "name": "Garoua",
      "lon": 13.39,
      "lat": 9.3
    },
    {
      "name": "Maroua",
      "lon": 14.325,
      "lat": 10.596
    },
    {
      "name": "Bamenda",
      "lon": 10.15,
      "lat": 5.96
    },
    {
      "name": "Bafoussam",
      "lon": 10.41,
      "lat": 5.49
    },
    {
      "name": "Ngaoundéré",
      "lon": 13.58,
      "lat": 7.32
    },
    {
      "name": "Bertoua",
      "lon": 13.68,
      "lat": 4.58
    },
    {
      "name": "Ebolowa",
      "lon": 11.15,
      "lat": 2.9
    },
    {
      "name": "Buea",
      "lon": 9.231,
      "lat": 4.155
    },
    {
      "name": "Kribi",
      "lon": 9.91,
      "lat": 2.94
    }
  ]
}
```

</details>

## Cameroon regions solution

![school_map / cameroon_regions_solution](cameroon_regions_solution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "cameroon",
  "title": "The ten regions of Cameroon",
  "statement": false,
  "markers": [
    "Far North",
    "North",
    "Adamawa",
    "Northwest",
    "Southwest",
    "West",
    "Littoral",
    "Centre",
    "East",
    "South"
  ],
  "cities": [
    "Yaoundé"
  ],
  "show": {
    "lakes": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "cameroon",
  "projection": "Lambert azimuthal equal-area",
  "source": "Natural Earth (public domain)",
  "km_per_cm": 100.2,
  "scale": "1:10,000,000",
  "markers": [
    {
      "label": "1",
      "name": "Far North",
      "kind": "region"
    },
    {
      "label": "2",
      "name": "North",
      "kind": "region"
    },
    {
      "label": "3",
      "name": "Adamawa",
      "kind": "region"
    },
    {
      "label": "4",
      "name": "Northwest",
      "kind": "region"
    },
    {
      "label": "5",
      "name": "Southwest",
      "kind": "region"
    },
    {
      "label": "6",
      "name": "West",
      "kind": "region"
    },
    {
      "label": "7",
      "name": "Littoral",
      "kind": "region"
    },
    {
      "label": "8",
      "name": "Centre",
      "kind": "region"
    },
    {
      "label": "9",
      "name": "East",
      "kind": "region"
    },
    {
      "label": "10",
      "name": "South",
      "kind": "region"
    }
  ],
  "cities": [
    {
      "name": "Yaoundé",
      "lon": 11.515,
      "lat": 3.869
    }
  ]
}
```

</details>

## Cameroon regions statement

![school_map / cameroon_regions_statement](cameroon_regions_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "cameroon",
  "title": "Name the ten regions of Cameroon",
  "statement": true,
  "markers": [
    "Far North",
    "North",
    "Adamawa",
    "Northwest",
    "Southwest",
    "West",
    "Littoral",
    "Centre",
    "East",
    "South"
  ],
  "cities": [
    "Yaoundé"
  ],
  "show": {
    "lakes": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "cameroon",
  "projection": "Lambert azimuthal equal-area",
  "source": "Natural Earth (public domain)",
  "km_per_cm": 100.2,
  "scale": "1:10,000,000",
  "markers": [
    {
      "label": "1",
      "name": "Far North",
      "kind": "region"
    },
    {
      "label": "2",
      "name": "North",
      "kind": "region"
    },
    {
      "label": "3",
      "name": "Adamawa",
      "kind": "region"
    },
    {
      "label": "4",
      "name": "Northwest",
      "kind": "region"
    },
    {
      "label": "5",
      "name": "Southwest",
      "kind": "region"
    },
    {
      "label": "6",
      "name": "West",
      "kind": "region"
    },
    {
      "label": "7",
      "name": "Littoral",
      "kind": "region"
    },
    {
      "label": "8",
      "name": "Centre",
      "kind": "region"
    },
    {
      "label": "9",
      "name": "East",
      "kind": "region"
    },
    {
      "label": "10",
      "name": "South",
      "kind": "region"
    }
  ],
  "cities": [
    {
      "name": "Yaoundé",
      "lon": 11.515,
      "lat": 3.869
    }
  ]
}
```

</details>

## Complete

![school_map / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "cameroon",
  "title": "Main cities and rivers of Cameroon",
  "cities": [
    {
      "place": "Yaoundé"
    },
    {
      "place": "Douala"
    },
    {
      "place": "Garoua"
    },
    {
      "place": "Maroua"
    },
    {
      "place": "Bamenda"
    },
    {
      "place": "Bafoussam"
    },
    {
      "place": "Ngaoundéré"
    },
    {
      "place": "Bertoua"
    },
    {
      "place": "Ebolowa"
    },
    {
      "place": "Buea"
    },
    {
      "place": "Kribi"
    }
  ],
  "statement": false,
  "show": {
    "borders": true,
    "place_names": false,
    "rivers": true,
    "lakes": true,
    "graticule": true,
    "legend": true
  },
  "width": 11,
  "style": {
    "preset": "blank",
    "land": {
      "fill": "yellow!12"
    },
    "sea": {
      "fill": "cyan!20"
    },
    "context": {
      "fill": "gray!12"
    },
    "rivers": {
      "color": "blue!70",
      "width": 0.9
    },
    "sanaga": {
      "width": 2
    },
    "cities": {
      "fill": "red!70",
      "size": 1.2
    },
    "capitals": {
      "fill": "black"
    },
    "douala": {
      "fill": "orange",
      "size": 1.6
    },
    "graticule": {
      "color": "gray!40"
    },
    "source": false,
    "title": {
      "size": 12,
      "bold": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "cameroon",
  "projection": "Lambert azimuthal equal-area",
  "source": "Natural Earth (public domain)",
  "km_per_cm": 100.2,
  "scale": "1:10,000,000",
  "cities": [
    {
      "name": "Yaoundé",
      "lon": 11.515,
      "lat": 3.869
    },
    {
      "name": "Douala",
      "lon": 9.708,
      "lat": 4.062
    },
    {
      "name": "Garoua",
      "lon": 13.39,
      "lat": 9.3
    },
    {
      "name": "Maroua",
      "lon": 14.325,
      "lat": 10.596
    },
    {
      "name": "Bamenda",
      "lon": 10.15,
      "lat": 5.96
    },
    {
      "name": "Bafoussam",
      "lon": 10.41,
      "lat": 5.49
    },
    {
      "name": "Ngaoundéré",
      "lon": 13.58,
      "lat": 7.32
    },
    {
      "name": "Bertoua",
      "lon": 13.68,
      "lat": 4.58
    },
    {
      "name": "Ebolowa",
      "lon": 11.15,
      "lat": 2.9
    },
    {
      "name": "Buea",
      "lon": 9.231,
      "lat": 4.155
    },
    {
      "name": "Kribi",
      "lon": 9.91,
      "lat": 2.94
    }
  ]
}
```

</details>

## World capitals

![school_map / world_capitals](world_capitals.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "world",
  "title": "Some capitals of the world",
  "highlight": [
    {
      "place": "Cameroon",
      "color": "green"
    }
  ],
  "cities": [
    "Yaoundé",
    "Paris",
    "Washington, D.C.",
    "Brasília",
    "Beijing",
    "Moscow",
    "Canberra",
    "New Delhi",
    "Cairo",
    "Tokyo"
  ],
  "show": {
    "graticule": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "world",
  "projection": "Equal Earth",
  "source": "Natural Earth (public domain)",
  "highlighted": [
    "Cameroon"
  ],
  "cities": [
    {
      "name": "Yaoundé",
      "lon": 11.515,
      "lat": 3.869
    },
    {
      "name": "Paris",
      "lon": 2.331,
      "lat": 48.869
    },
    {
      "name": "Washington,  D.C.",
      "lon": -77.011,
      "lat": 38.901
    },
    {
      "name": "Brasília",
      "lon": -47.918,
      "lat": -15.781
    },
    {
      "name": "Beijing",
      "lon": 116.386,
      "lat": 39.931
    },
    {
      "name": "Moscow",
      "lon": 37.614,
      "lat": 55.754
    },
    {
      "name": "Canberra",
      "lon": 149.129,
      "lat": -35.283
    },
    {
      "name": "New Delhi",
      "lon": 77.2,
      "lat": 28.6
    },
    {
      "name": "Cairo",
      "lon": 31.248,
      "lat": 30.052
    },
    {
      "name": "Tokyo",
      "lon": 139.749,
      "lat": 35.687
    }
  ]
}
```

</details>
