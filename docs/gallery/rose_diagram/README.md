# rose_diagram

Rose diagrams of fractures, lineations or currents: counts and percentages per class, modal class, mean direction and resultant, linear or equal-area petals.

[All the tools](../README.md) · [Guide of `rose_diagram`](../../../src/rockcompass/tools/rose_diagram/guide.md)

[Complete](#complete) · [Palaeocurrents](#palaeocurrents) · [Quarry joints](#quarry-joints) · [Quarry joints statement](#quarry-joints-statement)

## Complete

![rose_diagram / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Palaeocurrents from cross-bedding",
  "values": [
    252,
    281,
    227,
    275,
    244,
    243,
    297,
    254,
    249,
    268,
    278,
    249,
    265,
    226,
    241,
    239,
    217,
    212,
    209,
    244,
    246,
    242,
    252,
    217,
    248,
    256,
    269,
    229,
    240,
    200,
    237,
    195,
    215,
    278,
    195,
    270,
    258,
    242,
    261,
    263,
    276,
    244,
    235,
    235,
    225,
    249,
    230,
    277
  ],
  "label": "Current directions",
  "axial": false,
  "bin_width": 30,
  "scale": "area",
  "unit": "count",
  "color": "orange",
  "statement": false,
  "radius": 4,
  "show": {
    "circles": true,
    "spokes": true,
    "azimuths": true,
    "mean": true,
    "table": true,
    "values": true
  },
  "style": {
    "petals": {
      "fill": "teal!35",
      "color": "teal!60!black"
    },
    "modal_class": {
      "fill": "orange!70"
    },
    "mean": {
      "color": "red!80!black",
      "width": 2
    },
    "circles": {
      "color": "gray!50",
      "line": "dotted"
    },
    "spokes": {
      "color": "gray!30"
    },
    "values": {
      "size": 8
    },
    "north": {
      "bold": true,
      "size": 11
    },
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
  "n": 48,
  "axial": false,
  "bin_width": 30,
  "classes": [
    {
      "from": 0,
      "to": 30,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 30,
      "to": 60,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 60,
      "to": 90,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 90,
      "to": 120,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 120,
      "to": 150,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 150,
      "to": 180,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 180,
      "to": 210,
      "count": 4.0,
      "percent": 8.33
    },
    {
      "from": 210,
      "to": 240,
      "count": 13.0,
      "percent": 27.08
    },
    {
      "from": 240,
      "to": 270,
      "count": 23.0,
      "percent": 47.92
    },
    {
      "from": 270,
      "to": 300,
      "count": 8.0,
      "percent": 16.67
    },
    {
      "from": 300,
      "to": 330,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 330,
      "to": 360,
      "count": 0.0,
      "percent": 0.0
    }
  ],
  "modal_class": [
    "240-270"
  ],
  "mean_direction": 245.0,
  "mean_resultant_length": 0.92,
  "circular_variance": 0.08
}
```

</details>

## Palaeocurrents

![rose_diagram / palaeocurrents](palaeocurrents.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Palaeocurrents from cross-bedding",
  "label": "Current directions",
  "values": [
    252,
    281,
    227,
    275,
    244,
    243,
    297,
    254,
    249,
    268,
    278,
    249,
    265,
    226,
    241,
    239,
    217,
    212,
    209,
    244,
    246,
    242,
    252,
    217,
    248,
    256,
    269,
    229,
    240,
    200,
    237,
    195,
    215,
    278,
    195,
    270,
    258,
    242,
    261,
    263,
    276,
    244,
    235,
    235,
    225,
    249,
    230,
    277
  ],
  "axial": false,
  "bin_width": 30,
  "unit": "count",
  "scale": "area",
  "color": "orange",
  "show": {
    "values": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "n": 48,
  "axial": false,
  "bin_width": 30,
  "classes": [
    {
      "from": 0,
      "to": 30,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 30,
      "to": 60,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 60,
      "to": 90,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 90,
      "to": 120,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 120,
      "to": 150,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 150,
      "to": 180,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 180,
      "to": 210,
      "count": 4.0,
      "percent": 8.33
    },
    {
      "from": 210,
      "to": 240,
      "count": 13.0,
      "percent": 27.08
    },
    {
      "from": 240,
      "to": 270,
      "count": 23.0,
      "percent": 47.92
    },
    {
      "from": 270,
      "to": 300,
      "count": 8.0,
      "percent": 16.67
    },
    {
      "from": 300,
      "to": 330,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 330,
      "to": 360,
      "count": 0.0,
      "percent": 0.0
    }
  ],
  "modal_class": [
    "240-270"
  ],
  "mean_direction": 245.0,
  "mean_resultant_length": 0.92,
  "circular_variance": 0.08
}
```

</details>

## Quarry joints

![rose_diagram / quarry_joints](quarry_joints.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Joints of the Mbalmayo quarry",
  "label": "Joint strikes",
  "values": [
    33,
    39,
    33,
    32,
    28,
    33,
    44,
    38,
    43,
    37,
    38,
    36,
    22,
    42,
    39,
    39,
    21,
    21,
    28,
    31,
    37,
    35,
    39,
    30,
    37,
    38,
    30,
    49,
    39,
    45,
    30,
    29,
    32,
    34,
    40,
    37,
    31,
    27,
    31,
    45,
    112,
    122,
    124,
    105,
    120,
    133,
    100,
    117,
    119,
    112,
    125,
    119,
    105,
    128,
    127,
    129,
    134,
    124,
    121,
    107,
    126,
    114,
    115,
    107,
    110,
    151,
    170,
    85,
    120,
    11,
    126,
    116,
    179,
    148,
    51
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
  "n": 75,
  "axial": true,
  "bin_width": 10,
  "classes": [
    {
      "from": 0,
      "to": 10,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 10,
      "to": 20,
      "count": 1.0,
      "percent": 1.33
    },
    {
      "from": 20,
      "to": 30,
      "count": 7.0,
      "percent": 9.33
    },
    {
      "from": 30,
      "to": 40,
      "count": 26.0,
      "percent": 34.67
    },
    {
      "from": 40,
      "to": 50,
      "count": 7.0,
      "percent": 9.33
    },
    {
      "from": 50,
      "to": 60,
      "count": 1.0,
      "percent": 1.33
    },
    {
      "from": 60,
      "to": 70,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 70,
      "to": 80,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 80,
      "to": 90,
      "count": 1.0,
      "percent": 1.33
    },
    {
      "from": 90,
      "to": 100,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 100,
      "to": 110,
      "count": 5.0,
      "percent": 6.67
    },
    {
      "from": 110,
      "to": 120,
      "count": 9.0,
      "percent": 12.0
    },
    {
      "from": 120,
      "to": 130,
      "count": 12.0,
      "percent": 16.0
    },
    {
      "from": 130,
      "to": 140,
      "count": 2.0,
      "percent": 2.67
    },
    {
      "from": 140,
      "to": 150,
      "count": 1.0,
      "percent": 1.33
    },
    {
      "from": 150,
      "to": 160,
      "count": 1.0,
      "percent": 1.33
    },
    {
      "from": 160,
      "to": 170,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 170,
      "to": 180,
      "count": 2.0,
      "percent": 2.67
    }
  ],
  "modal_class": [
    "030-040"
  ],
  "mean_direction": 41.5,
  "mean_resultant_length": 0.182,
  "circular_variance": 0.818,
  "mean_axis": "041-221"
}
```

</details>

## Quarry joints statement

![rose_diagram / quarry_joints_statement](quarry_joints_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: draw the rose of the joints",
  "label": "Joint strikes",
  "values": [
    33,
    32,
    44,
    37,
    22,
    39,
    28,
    35,
    37,
    49,
    30,
    34,
    31,
    45,
    124,
    133,
    119,
    119,
    127,
    124,
    126,
    107,
    170,
    11,
    179
  ],
  "bin_width": 20,
  "unit": "count",
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "n": 25,
  "axial": true,
  "bin_width": 20,
  "classes": [
    {
      "from": 0,
      "to": 20,
      "count": 1.0,
      "percent": 4.0
    },
    {
      "from": 20,
      "to": 40,
      "count": 11.0,
      "percent": 44.0
    },
    {
      "from": 40,
      "to": 60,
      "count": 3.0,
      "percent": 12.0
    },
    {
      "from": 60,
      "to": 80,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 80,
      "to": 100,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 100,
      "to": 120,
      "count": 3.0,
      "percent": 12.0
    },
    {
      "from": 120,
      "to": 140,
      "count": 5.0,
      "percent": 20.0
    },
    {
      "from": 140,
      "to": 160,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 160,
      "to": 180,
      "count": 2.0,
      "percent": 8.0
    }
  ],
  "modal_class": [
    "020-040"
  ],
  "mean_direction": 27.6,
  "mean_resultant_length": 0.283,
  "circular_variance": 0.717,
  "mean_axis": "028-208"
}
```

</details>
