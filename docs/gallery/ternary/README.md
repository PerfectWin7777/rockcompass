# ternary

Ternary diagrams: QAPF (plutonic, volcanic), Folk sandstones, Shepard sediments, USDA soil texture or any three components, with every point placed and named

[All the tools](../README.md) · [Guide of `ternary`](../../../src/rockcompass/tools/ternary/guide.md)

[Cas system](#cas-system) · [Complete](#complete) · [Folk sandstones](#folk-sandstones) · [Qapf granitoids](#qapf-granitoids) · [Qapf statement](#qapf-statement) · [Qapf volcanic series](#qapf-volcanic-series) · [Shepard estuary](#shepard-estuary) · [Usda soil statement](#usda-soil-statement) · [Usda soil textures](#usda-soil-textures)

## Cas system

![ternary / cas_system](cas_system.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Phases of the CaO-Al2O3-SiO2 system (mol %)",
  "apices": [
    "SiO2",
    "CaO",
    "Al2O3"
  ],
  "points": [
    {
      "label": "quartz",
      "values": [
        1,
        0,
        0
      ],
      "position": "right"
    },
    {
      "label": "wollastonite",
      "values": [
        1,
        1,
        0
      ],
      "position": "left"
    },
    {
      "label": "larnite",
      "values": [
        1,
        2,
        0
      ],
      "position": "left"
    },
    {
      "label": "lime",
      "values": [
        0,
        1,
        0
      ],
      "position": "above left"
    },
    {
      "label": "anorthite",
      "values": [
        2,
        1,
        1
      ]
    },
    {
      "label": "gehlenite",
      "values": [
        1,
        2,
        1
      ],
      "position": "below"
    },
    {
      "label": "mullite",
      "values": [
        2,
        0,
        3
      ],
      "position": "right"
    },
    {
      "label": "corundum",
      "values": [
        0,
        0,
        1
      ],
      "position": "above right"
    }
  ],
  "lines": [
    {
      "from": [
        1,
        0,
        0
      ],
      "to": [
        2,
        1,
        1
      ],
      "style": "dashed"
    },
    {
      "from": [
        1,
        1,
        0
      ],
      "to": [
        2,
        1,
        1
      ],
      "style": "dashed"
    },
    {
      "from": [
        2,
        1,
        1
      ],
      "to": [
        2,
        0,
        3
      ],
      "style": "dashed"
    },
    {
      "from": [
        1,
        1,
        0
      ],
      "to": [
        1,
        2,
        1
      ],
      "style": "dashed"
    },
    {
      "from": [
        2,
        1,
        1
      ],
      "to": [
        1,
        2,
        1
      ],
      "style": "dashed"
    },
    {
      "from": [
        1,
        0,
        0
      ],
      "to": [
        2,
        0,
        3
      ],
      "style": "dashed"
    }
  ],
  "color": "blue",
  "marker": "square",
  "show": {
    "ticks": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "custom",
  "title": "Phases of the CaO-Al2O3-SiO2 system (mol %)",
  "components": [
    "SiO2",
    "CaO",
    "Al2O3"
  ],
  "apices": [
    "SiO2",
    "CaO",
    "Al2O3"
  ],
  "ratio": null,
  "fields": [],
  "points": [
    {
      "label": "quartz",
      "composition": {
        "SiO2": 100.0,
        "CaO": 0.0,
        "Al2O3": 0.0
      },
      "raw_total": 1.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        0.0,
        7.794
      ]
    },
    {
      "label": "wollastonite",
      "composition": {
        "SiO2": 50.0,
        "CaO": 50.0,
        "Al2O3": 0.0
      },
      "raw_total": 2.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        -2.25,
        3.897
      ]
    },
    {
      "label": "larnite",
      "composition": {
        "SiO2": 33.333,
        "CaO": 66.667,
        "Al2O3": 0.0
      },
      "raw_total": 3.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        -3.0,
        2.598
      ]
    },
    {
      "label": "lime",
      "composition": {
        "SiO2": 0.0,
        "CaO": 100.0,
        "Al2O3": 0.0
      },
      "raw_total": 1.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        -4.5,
        0.0
      ]
    },
    {
      "label": "anorthite",
      "composition": {
        "SiO2": 50.0,
        "CaO": 25.0,
        "Al2O3": 25.0
      },
      "raw_total": 4.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        0.0,
        3.897
      ]
    },
    {
      "label": "gehlenite",
      "composition": {
        "SiO2": 25.0,
        "CaO": 50.0,
        "Al2O3": 25.0
      },
      "raw_total": 4.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        -1.125,
        1.949
      ]
    },
    {
      "label": "mullite",
      "composition": {
        "SiO2": 40.0,
        "CaO": 0.0,
        "Al2O3": 60.0
      },
      "raw_total": 5.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        2.7,
        3.118
      ]
    },
    {
      "label": "corundum",
      "composition": {
        "SiO2": 0.0,
        "CaO": 0.0,
        "Al2O3": 100.0
      },
      "raw_total": 1.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        4.5,
        0.0
      ]
    }
  ],
  "unclassified": []
}
```

</details>

## Complete

![ternary / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Modal compositions of a granitoid suite",
  "template": "qapf_plutonic",
  "points": [
    {
      "values": [
        34,
        38,
        28,
        0
      ],
      "label": "G1",
      "position": "above right"
    },
    {
      "values": [
        28,
        22,
        50,
        0
      ],
      "label": "G2",
      "position": "above right"
    },
    {
      "values": [
        24,
        9,
        67,
        0
      ],
      "label": "G3",
      "position": "above left"
    },
    {
      "values": [
        26,
        2,
        72,
        0
      ],
      "label": "T1",
      "position": "below right"
    },
    {
      "values": [
        12,
        40,
        48,
        0
      ],
      "label": "M1",
      "position": "above right"
    },
    {
      "values": [
        3,
        6,
        91,
        0
      ],
      "label": "D1",
      "position": "above left"
    },
    {
      "values": [
        2,
        78,
        20,
        0
      ],
      "label": "S1",
      "position": "above right"
    },
    {
      "values": [
        0,
        55,
        10,
        35
      ],
      "label": "N1",
      "position": "above right"
    }
  ],
  "connect": false,
  "color": "red",
  "marker": "dot",
  "statement": false,
  "show": {
    "fields": true,
    "field_labels": "auto",
    "fill": true,
    "table": true,
    "point_labels": true
  },
  "style": {
    "granodiorite": {
      "fill": "orange!45"
    },
    "monzogranite": {
      "fill": "red!25"
    },
    "tonalite": {
      "fill": "yellow!50"
    },
    "boundaries": {
      "color": "gray!70!black"
    },
    "points": {
      "color": "blue!80!black",
      "size": 1.4
    },
    "T_1": {
      "color": "red!80!black"
    },
    "point_labels": {
      "bold": true
    },
    "apices": {
      "size": 13
    },
    "frame": {
      "width": 1.6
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
  "template": "qapf_plutonic",
  "title": "QAPF diagram, plutonic rocks",
  "components": [
    "Q",
    "A",
    "P",
    "F"
  ],
  "apices": [
    "Q",
    "A",
    "P",
    "F"
  ],
  "ratio": "P / (A + P)",
  "fields": [
    {
      "id": "1a",
      "name": "quartzolite"
    },
    {
      "id": "1b",
      "name": "quartz-rich granitoid"
    },
    {
      "id": "2",
      "name": "alkali-feldspar granite"
    },
    {
      "id": "3a",
      "name": "syenogranite"
    },
    {
      "id": "3b",
      "name": "monzogranite"
    },
    {
      "id": "4",
      "name": "granodiorite"
    },
    {
      "id": "5",
      "name": "tonalite"
    },
    {
      "id": "6*",
      "name": "quartz alkali-feldspar syenite"
    },
    {
      "id": "7*",
      "name": "quartz syenite"
    },
    {
      "id": "8*",
      "name": "quartz monzonite"
    },
    {
      "id": "9*",
      "name": "quartz monzodiorite / quartz monzogabbro"
    },
    {
      "id": "10*",
      "name": "quartz diorite / quartz gabbro / quartz anorthosite"
    },
    {
      "id": "6",
      "name": "alkali-feldspar syenite"
    },
    {
      "id": "7",
      "name": "syenite"
    },
    {
      "id": "8",
      "name": "monzonite"
    },
    {
      "id": "9",
      "name": "monzodiorite / monzogabbro"
    },
    {
      "id": "10",
      "name": "diorite / gabbro / anorthosite"
    },
    {
      "id": "6'",
      "name": "foid-bearing alkali-feldspar syenite"
    },
    {
      "id": "7'",
      "name": "foid-bearing syenite"
    },
    {
      "id": "8'",
      "name": "foid-bearing monzonite"
    },
    {
      "id": "9'",
      "name": "foid-bearing monzodiorite / monzogabbro"
    },
    {
      "id": "10'",
      "name": "foid-bearing diorite / gabbro / anorthosite"
    },
    {
      "id": "11",
      "name": "foid syenite"
    },
    {
      "id": "12",
      "name": "foid monzosyenite"
    },
    {
      "id": "13",
      "name": "foid monzodiorite / foid monzogabbro"
    },
    {
      "id": "14",
      "name": "foid diorite / foid gabbro"
    },
    {
      "id": "15",
      "name": "foidolite"
    }
  ],
  "points": [
    {
      "label": "G1",
      "composition": {
        "Q": 34.0,
        "A": 38.0,
        "P": 28.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "3b",
      "field": "monzogranite",
      "position_cm": [
        -0.375,
        2.208
      ],
      "P_over_A_plus_P": 42.424,
      "triangle": "QAP"
    },
    {
      "label": "G2",
      "composition": {
        "Q": 28.0,
        "A": 22.0,
        "P": 50.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "4",
      "field": "granodiorite",
      "position_cm": [
        1.05,
        1.819
      ],
      "P_over_A_plus_P": 69.444,
      "triangle": "QAP"
    },
    {
      "label": "G3",
      "composition": {
        "Q": 24.0,
        "A": 9.0,
        "P": 67.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "4",
      "field": "granodiorite",
      "position_cm": [
        2.175,
        1.559
      ],
      "P_over_A_plus_P": 88.158,
      "triangle": "QAP"
    },
    {
      "label": "T1",
      "composition": {
        "Q": 26.0,
        "A": 2.0,
        "P": 72.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "5",
      "field": "tonalite",
      "position_cm": [
        2.625,
        1.689
      ],
      "P_over_A_plus_P": 97.297,
      "triangle": "QAP"
    },
    {
      "label": "M1",
      "composition": {
        "Q": 12.0,
        "A": 40.0,
        "P": 48.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "8*",
      "field": "quartz monzonite",
      "position_cm": [
        0.3,
        0.779
      ],
      "P_over_A_plus_P": 54.545,
      "triangle": "QAP"
    },
    {
      "label": "D1",
      "composition": {
        "Q": 3.0,
        "A": 6.0,
        "P": 91.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "10",
      "field": "diorite / gabbro / anorthosite",
      "position_cm": [
        3.188,
        0.195
      ],
      "P_over_A_plus_P": 93.814,
      "triangle": "QAP"
    },
    {
      "label": "S1",
      "composition": {
        "Q": 2.0,
        "A": 78.0,
        "P": 20.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "7",
      "field": "syenite",
      "position_cm": [
        -2.175,
        0.13
      ],
      "P_over_A_plus_P": 20.408,
      "triangle": "QAP"
    },
    {
      "label": "N1",
      "composition": {
        "Q": 0.0,
        "A": 55.0,
        "P": 10.0,
        "F": 35.0
      },
      "raw_total": 100.0,
      "field_id": "12",
      "field": "foid monzosyenite",
      "position_cm": [
        -1.688,
        -2.273
      ],
      "P_over_A_plus_P": 15.385,
      "triangle": "FAP"
    }
  ],
  "unclassified": []
}
```

</details>

## Folk sandstones

![ternary / folk_sandstones](folk_sandstones.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Point counts of sandstones (Folk, 1980)",
  "template": "folk_sandstone",
  "points": [
    {
      "label": "A",
      "Q": 97,
      "F": 2,
      "R": 1,
      "position": "above left"
    },
    {
      "label": "B",
      "Q": 86,
      "F": 10,
      "R": 4
    },
    {
      "label": "C",
      "Q": 80,
      "F": 4,
      "R": 16
    },
    {
      "label": "D",
      "Q": 55,
      "F": 38,
      "R": 7
    },
    {
      "label": "E",
      "Q": 45,
      "F": 33,
      "R": 22
    },
    {
      "label": "F",
      "Q": 50,
      "F": 18,
      "R": 32
    },
    {
      "label": "G",
      "Q": 30,
      "F": 10,
      "R": 60
    }
  ],
  "color": "brown",
  "marker": "circle"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "folk_sandstone",
  "title": "Classification of sandstones (Folk, 1980)",
  "components": [
    "Q",
    "F",
    "R"
  ],
  "apices": [
    "Q",
    "F",
    "R"
  ],
  "ratio": "R / (F + R)",
  "fields": [
    {
      "id": "1",
      "name": "quartzarenite"
    },
    {
      "id": "2",
      "name": "subarkose"
    },
    {
      "id": "3",
      "name": "sublitharenite"
    },
    {
      "id": "4",
      "name": "arkose"
    },
    {
      "id": "5",
      "name": "lithic arkose"
    },
    {
      "id": "6",
      "name": "feldspathic litharenite"
    },
    {
      "id": "7",
      "name": "litharenite"
    }
  ],
  "points": [
    {
      "label": "A",
      "composition": {
        "Q": 97.0,
        "F": 2.0,
        "R": 1.0
      },
      "raw_total": 100.0,
      "field_id": "1",
      "field": "quartzarenite",
      "position_cm": [
        -0.045,
        7.56
      ],
      "ratio": 33.333
    },
    {
      "label": "B",
      "composition": {
        "Q": 86.0,
        "F": 10.0,
        "R": 4.0
      },
      "raw_total": 100.0,
      "field_id": "2",
      "field": "subarkose",
      "position_cm": [
        -0.27,
        6.703
      ],
      "ratio": 28.571
    },
    {
      "label": "C",
      "composition": {
        "Q": 80.0,
        "F": 4.0,
        "R": 16.0
      },
      "raw_total": 100.0,
      "field_id": "3",
      "field": "sublitharenite",
      "position_cm": [
        0.54,
        6.235
      ],
      "ratio": 80.0
    },
    {
      "label": "D",
      "composition": {
        "Q": 55.0,
        "F": 38.0,
        "R": 7.0
      },
      "raw_total": 100.0,
      "field_id": "4",
      "field": "arkose",
      "position_cm": [
        -1.395,
        4.287
      ],
      "ratio": 15.556
    },
    {
      "label": "E",
      "composition": {
        "Q": 45.0,
        "F": 33.0,
        "R": 22.0
      },
      "raw_total": 100.0,
      "field_id": "5",
      "field": "lithic arkose",
      "position_cm": [
        -0.495,
        3.507
      ],
      "ratio": 40.0
    },
    {
      "label": "F",
      "composition": {
        "Q": 50.0,
        "F": 18.0,
        "R": 32.0
      },
      "raw_total": 100.0,
      "field_id": "6",
      "field": "feldspathic litharenite",
      "position_cm": [
        0.63,
        3.897
      ],
      "ratio": 64.0
    },
    {
      "label": "G",
      "composition": {
        "Q": 30.0,
        "F": 10.0,
        "R": 60.0
      },
      "raw_total": 100.0,
      "field_id": "7",
      "field": "litharenite",
      "position_cm": [
        2.25,
        2.338
      ],
      "ratio": 85.714
    }
  ],
  "unclassified": []
}
```

</details>

## Qapf granitoids

![ternary / qapf_granitoids](qapf_granitoids.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Modal compositions of a granitoid suite",
  "template": "qapf_plutonic",
  "points": [
    {
      "label": "G1",
      "Q": 34,
      "A": 38,
      "P": 28
    },
    {
      "label": "G2",
      "Q": 28,
      "A": 22,
      "P": 50
    },
    {
      "label": "G3",
      "Q": 24,
      "A": 9,
      "P": 67,
      "position": "above left"
    },
    {
      "label": "T1",
      "Q": 26,
      "A": 2,
      "P": 72,
      "position": "below right"
    },
    {
      "label": "M1",
      "Q": 12,
      "A": 40,
      "P": 48
    },
    {
      "label": "D1",
      "Q": 3,
      "A": 6,
      "P": 91,
      "position": "above left"
    },
    {
      "label": "S1",
      "Q": 2,
      "A": 78,
      "P": 20
    },
    {
      "label": "N1",
      "A": 55,
      "P": 10,
      "F": 35
    }
  ],
  "color": "red"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "qapf_plutonic",
  "title": "QAPF diagram, plutonic rocks",
  "components": [
    "Q",
    "A",
    "P",
    "F"
  ],
  "apices": [
    "Q",
    "A",
    "P",
    "F"
  ],
  "ratio": "P / (A + P)",
  "fields": [
    {
      "id": "1a",
      "name": "quartzolite"
    },
    {
      "id": "1b",
      "name": "quartz-rich granitoid"
    },
    {
      "id": "2",
      "name": "alkali-feldspar granite"
    },
    {
      "id": "3a",
      "name": "syenogranite"
    },
    {
      "id": "3b",
      "name": "monzogranite"
    },
    {
      "id": "4",
      "name": "granodiorite"
    },
    {
      "id": "5",
      "name": "tonalite"
    },
    {
      "id": "6*",
      "name": "quartz alkali-feldspar syenite"
    },
    {
      "id": "7*",
      "name": "quartz syenite"
    },
    {
      "id": "8*",
      "name": "quartz monzonite"
    },
    {
      "id": "9*",
      "name": "quartz monzodiorite / quartz monzogabbro"
    },
    {
      "id": "10*",
      "name": "quartz diorite / quartz gabbro / quartz anorthosite"
    },
    {
      "id": "6",
      "name": "alkali-feldspar syenite"
    },
    {
      "id": "7",
      "name": "syenite"
    },
    {
      "id": "8",
      "name": "monzonite"
    },
    {
      "id": "9",
      "name": "monzodiorite / monzogabbro"
    },
    {
      "id": "10",
      "name": "diorite / gabbro / anorthosite"
    },
    {
      "id": "6'",
      "name": "foid-bearing alkali-feldspar syenite"
    },
    {
      "id": "7'",
      "name": "foid-bearing syenite"
    },
    {
      "id": "8'",
      "name": "foid-bearing monzonite"
    },
    {
      "id": "9'",
      "name": "foid-bearing monzodiorite / monzogabbro"
    },
    {
      "id": "10'",
      "name": "foid-bearing diorite / gabbro / anorthosite"
    },
    {
      "id": "11",
      "name": "foid syenite"
    },
    {
      "id": "12",
      "name": "foid monzosyenite"
    },
    {
      "id": "13",
      "name": "foid monzodiorite / foid monzogabbro"
    },
    {
      "id": "14",
      "name": "foid diorite / foid gabbro"
    },
    {
      "id": "15",
      "name": "foidolite"
    }
  ],
  "points": [
    {
      "label": "G1",
      "composition": {
        "Q": 34.0,
        "A": 38.0,
        "P": 28.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "3b",
      "field": "monzogranite",
      "position_cm": [
        -0.375,
        2.208
      ],
      "P_over_A_plus_P": 42.424,
      "triangle": "QAP"
    },
    {
      "label": "G2",
      "composition": {
        "Q": 28.0,
        "A": 22.0,
        "P": 50.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "4",
      "field": "granodiorite",
      "position_cm": [
        1.05,
        1.819
      ],
      "P_over_A_plus_P": 69.444,
      "triangle": "QAP"
    },
    {
      "label": "G3",
      "composition": {
        "Q": 24.0,
        "A": 9.0,
        "P": 67.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "4",
      "field": "granodiorite",
      "position_cm": [
        2.175,
        1.559
      ],
      "P_over_A_plus_P": 88.158,
      "triangle": "QAP"
    },
    {
      "label": "T1",
      "composition": {
        "Q": 26.0,
        "A": 2.0,
        "P": 72.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "5",
      "field": "tonalite",
      "position_cm": [
        2.625,
        1.689
      ],
      "P_over_A_plus_P": 97.297,
      "triangle": "QAP"
    },
    {
      "label": "M1",
      "composition": {
        "Q": 12.0,
        "A": 40.0,
        "P": 48.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "8*",
      "field": "quartz monzonite",
      "position_cm": [
        0.3,
        0.779
      ],
      "P_over_A_plus_P": 54.545,
      "triangle": "QAP"
    },
    {
      "label": "D1",
      "composition": {
        "Q": 3.0,
        "A": 6.0,
        "P": 91.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "10",
      "field": "diorite / gabbro / anorthosite",
      "position_cm": [
        3.188,
        0.195
      ],
      "P_over_A_plus_P": 93.814,
      "triangle": "QAP"
    },
    {
      "label": "S1",
      "composition": {
        "Q": 2.0,
        "A": 78.0,
        "P": 20.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "7",
      "field": "syenite",
      "position_cm": [
        -2.175,
        0.13
      ],
      "P_over_A_plus_P": 20.408,
      "triangle": "QAP"
    },
    {
      "label": "N1",
      "composition": {
        "Q": 0.0,
        "A": 55.0,
        "P": 10.0,
        "F": 35.0
      },
      "raw_total": 100.0,
      "field_id": "12",
      "field": "foid monzosyenite",
      "position_cm": [
        -1.688,
        -2.273
      ],
      "P_over_A_plus_P": 15.385,
      "triangle": "FAP"
    }
  ],
  "unclassified": []
}
```

</details>

## Qapf statement

![ternary / qapf_statement](qapf_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: name these plutonic rocks",
  "template": "qapf_plutonic",
  "statement": true,
  "points": [
    {
      "label": "R1",
      "Q": 30,
      "A": 30,
      "P": 40
    },
    {
      "label": "R2",
      "Q": 25,
      "A": 5,
      "P": 70
    },
    {
      "label": "R3",
      "Q": 1,
      "A": 45,
      "P": 54
    },
    {
      "label": "R4",
      "Q": 0,
      "A": 4,
      "P": 96
    },
    {
      "label": "R5",
      "A": 70,
      "P": 5,
      "F": 25
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "qapf_plutonic",
  "title": "QAPF diagram, plutonic rocks",
  "components": [
    "Q",
    "A",
    "P",
    "F"
  ],
  "apices": [
    "Q",
    "A",
    "P",
    "F"
  ],
  "ratio": "P / (A + P)",
  "fields": [
    {
      "id": "1a",
      "name": "quartzolite"
    },
    {
      "id": "1b",
      "name": "quartz-rich granitoid"
    },
    {
      "id": "2",
      "name": "alkali-feldspar granite"
    },
    {
      "id": "3a",
      "name": "syenogranite"
    },
    {
      "id": "3b",
      "name": "monzogranite"
    },
    {
      "id": "4",
      "name": "granodiorite"
    },
    {
      "id": "5",
      "name": "tonalite"
    },
    {
      "id": "6*",
      "name": "quartz alkali-feldspar syenite"
    },
    {
      "id": "7*",
      "name": "quartz syenite"
    },
    {
      "id": "8*",
      "name": "quartz monzonite"
    },
    {
      "id": "9*",
      "name": "quartz monzodiorite / quartz monzogabbro"
    },
    {
      "id": "10*",
      "name": "quartz diorite / quartz gabbro / quartz anorthosite"
    },
    {
      "id": "6",
      "name": "alkali-feldspar syenite"
    },
    {
      "id": "7",
      "name": "syenite"
    },
    {
      "id": "8",
      "name": "monzonite"
    },
    {
      "id": "9",
      "name": "monzodiorite / monzogabbro"
    },
    {
      "id": "10",
      "name": "diorite / gabbro / anorthosite"
    },
    {
      "id": "6'",
      "name": "foid-bearing alkali-feldspar syenite"
    },
    {
      "id": "7'",
      "name": "foid-bearing syenite"
    },
    {
      "id": "8'",
      "name": "foid-bearing monzonite"
    },
    {
      "id": "9'",
      "name": "foid-bearing monzodiorite / monzogabbro"
    },
    {
      "id": "10'",
      "name": "foid-bearing diorite / gabbro / anorthosite"
    },
    {
      "id": "11",
      "name": "foid syenite"
    },
    {
      "id": "12",
      "name": "foid monzosyenite"
    },
    {
      "id": "13",
      "name": "foid monzodiorite / foid monzogabbro"
    },
    {
      "id": "14",
      "name": "foid diorite / foid gabbro"
    },
    {
      "id": "15",
      "name": "foidolite"
    }
  ],
  "points": [
    {
      "label": "R1",
      "composition": {
        "Q": 30.0,
        "A": 30.0,
        "P": 40.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "3b",
      "field": "monzogranite",
      "position_cm": [
        0.375,
        1.949
      ],
      "P_over_A_plus_P": 57.143,
      "triangle": "QAP"
    },
    {
      "label": "R2",
      "composition": {
        "Q": 25.0,
        "A": 5.0,
        "P": 70.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "5",
      "field": "tonalite",
      "position_cm": [
        2.437,
        1.624
      ],
      "P_over_A_plus_P": 93.333,
      "triangle": "QAP"
    },
    {
      "label": "R3",
      "composition": {
        "Q": 1.0,
        "A": 45.0,
        "P": 54.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "8",
      "field": "monzonite",
      "position_cm": [
        0.338,
        0.065
      ],
      "P_over_A_plus_P": 54.545,
      "triangle": "QAP"
    },
    {
      "label": "R4",
      "composition": {
        "Q": 0.0,
        "A": 4.0,
        "P": 96.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "10",
      "field": "diorite / gabbro / anorthosite",
      "position_cm": [
        3.45,
        0.0
      ],
      "P_over_A_plus_P": 96.0,
      "triangle": "QAP"
    },
    {
      "label": "R5",
      "composition": {
        "Q": 0.0,
        "A": 70.0,
        "P": 5.0,
        "F": 25.0
      },
      "raw_total": 100.0,
      "field_id": "11",
      "field": "foid syenite",
      "position_cm": [
        -2.437,
        -1.624
      ],
      "P_over_A_plus_P": 6.667,
      "triangle": "FAP"
    }
  ],
  "unclassified": []
}
```

</details>

## Qapf volcanic series

![ternary / qapf_volcanic_series](qapf_volcanic_series.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Lavas of an alkaline volcano",
  "template": "qapf_volcanic",
  "points": [
    {
      "label": "L1",
      "Q": 2,
      "A": 8,
      "P": 90,
      "position": "above left"
    },
    {
      "label": "L2",
      "A": 8,
      "P": 72,
      "F": 20
    },
    {
      "label": "L3",
      "A": 30,
      "P": 45,
      "F": 25
    },
    {
      "label": "L4",
      "A": 55,
      "P": 15,
      "F": 30
    },
    {
      "label": "L5",
      "A": 62,
      "P": 3,
      "F": 35
    }
  ],
  "connect": true,
  "color": "orange",
  "marker": "triangle"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "qapf_volcanic",
  "title": "QAPF diagram, volcanic rocks",
  "components": [
    "Q",
    "A",
    "P",
    "F"
  ],
  "apices": [
    "Q",
    "A",
    "P",
    "F"
  ],
  "ratio": "P / (A + P)",
  "fields": [
    {
      "id": "2",
      "name": "alkali-feldspar rhyolite"
    },
    {
      "id": "3",
      "name": "rhyolite"
    },
    {
      "id": "4-5",
      "name": "dacite"
    },
    {
      "id": "6*",
      "name": "quartz alkali-feldspar trachyte"
    },
    {
      "id": "7*",
      "name": "quartz trachyte"
    },
    {
      "id": "8*",
      "name": "quartz latite"
    },
    {
      "id": "6",
      "name": "alkali-feldspar trachyte"
    },
    {
      "id": "7",
      "name": "trachyte"
    },
    {
      "id": "8",
      "name": "latite"
    },
    {
      "id": "6'",
      "name": "foid-bearing alkali-feldspar trachyte"
    },
    {
      "id": "7'",
      "name": "foid-bearing trachyte"
    },
    {
      "id": "8'",
      "name": "foid-bearing latite"
    },
    {
      "id": "9-10",
      "name": "andesite / basalt"
    },
    {
      "id": "11",
      "name": "phonolite"
    },
    {
      "id": "12",
      "name": "tephritic phonolite"
    },
    {
      "id": "13",
      "name": "phonolitic basanite / phonolitic tephrite"
    },
    {
      "id": "14",
      "name": "basanite / tephrite"
    },
    {
      "id": "15a",
      "name": "phonolitic foidite"
    },
    {
      "id": "15b",
      "name": "tephritic foidite"
    },
    {
      "id": "15c",
      "name": "foidite"
    }
  ],
  "points": [
    {
      "label": "L1",
      "composition": {
        "Q": 2.0,
        "A": 8.0,
        "P": 90.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "9-10",
      "field": "andesite / basalt",
      "position_cm": [
        3.075,
        0.13
      ],
      "P_over_A_plus_P": 91.837,
      "triangle": "QAP"
    },
    {
      "label": "L2",
      "composition": {
        "Q": 0.0,
        "A": 8.0,
        "P": 72.0,
        "F": 20.0
      },
      "raw_total": 100.0,
      "field_id": "14",
      "field": "basanite / tephrite",
      "position_cm": [
        2.4,
        -1.299
      ],
      "P_over_A_plus_P": 90.0,
      "triangle": "FAP"
    },
    {
      "label": "L3",
      "composition": {
        "Q": 0.0,
        "A": 30.0,
        "P": 45.0,
        "F": 25.0
      },
      "raw_total": 100.0,
      "field_id": "13",
      "field": "phonolitic basanite / phonolitic tephrite",
      "position_cm": [
        0.563,
        -1.624
      ],
      "P_over_A_plus_P": 60.0,
      "triangle": "FAP"
    },
    {
      "label": "L4",
      "composition": {
        "Q": 0.0,
        "A": 55.0,
        "P": 15.0,
        "F": 30.0
      },
      "raw_total": 100.0,
      "field_id": "12",
      "field": "tephritic phonolite",
      "position_cm": [
        -1.5,
        -1.949
      ],
      "P_over_A_plus_P": 21.429,
      "triangle": "FAP"
    },
    {
      "label": "L5",
      "composition": {
        "Q": 0.0,
        "A": 62.0,
        "P": 3.0,
        "F": 35.0
      },
      "raw_total": 100.0,
      "field_id": "11",
      "field": "phonolite",
      "position_cm": [
        -2.212,
        -2.273
      ],
      "P_over_A_plus_P": 4.615,
      "triangle": "FAP"
    }
  ],
  "unclassified": []
}
```

</details>

## Shepard estuary

![ternary / shepard_estuary](shepard_estuary.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Surface sediments of an estuary",
  "template": "shepard",
  "points": [
    {
      "label": "E1",
      "sand": 88,
      "silt": 8,
      "clay": 4
    },
    {
      "label": "E2",
      "sand": 62,
      "silt": 28,
      "clay": 10
    },
    {
      "label": "E3",
      "sand": 40,
      "silt": 42,
      "clay": 18
    },
    {
      "label": "E4",
      "sand": 22,
      "silt": 50,
      "clay": 28
    },
    {
      "label": "E5",
      "sand": 12,
      "silt": 45,
      "clay": 43
    },
    {
      "label": "E6",
      "sand": 5,
      "silt": 35,
      "clay": 60
    }
  ],
  "connect": true,
  "color": "teal"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "shepard",
  "title": "Sand-silt-clay classification (Shepard, 1954)",
  "components": [
    "sand",
    "silt",
    "clay"
  ],
  "apices": [
    "Sand",
    "Silt",
    "Clay"
  ],
  "ratio": null,
  "fields": [
    {
      "id": "1",
      "name": "sand"
    },
    {
      "id": "2",
      "name": "silt"
    },
    {
      "id": "3",
      "name": "clay"
    },
    {
      "id": "4",
      "name": "silty sand"
    },
    {
      "id": "5",
      "name": "clayey sand"
    },
    {
      "id": "6",
      "name": "sandy silt"
    },
    {
      "id": "7",
      "name": "clayey silt"
    },
    {
      "id": "8",
      "name": "sandy clay"
    },
    {
      "id": "9",
      "name": "silty clay"
    },
    {
      "id": "10",
      "name": "sand-silt-clay"
    }
  ],
  "points": [
    {
      "label": "E1",
      "composition": {
        "sand": 88.0,
        "silt": 8.0,
        "clay": 4.0
      },
      "raw_total": 100.0,
      "field_id": "1",
      "field": "sand",
      "position_cm": [
        -0.18,
        6.859
      ]
    },
    {
      "label": "E2",
      "composition": {
        "sand": 62.0,
        "silt": 28.0,
        "clay": 10.0
      },
      "raw_total": 100.0,
      "field_id": "4",
      "field": "silty sand",
      "position_cm": [
        -0.81,
        4.832
      ]
    },
    {
      "label": "E3",
      "composition": {
        "sand": 40.0,
        "silt": 42.0,
        "clay": 18.0
      },
      "raw_total": 100.0,
      "field_id": "6",
      "field": "sandy silt",
      "position_cm": [
        -1.08,
        3.118
      ]
    },
    {
      "label": "E4",
      "composition": {
        "sand": 22.0,
        "silt": 50.0,
        "clay": 28.0
      },
      "raw_total": 100.0,
      "field_id": "10",
      "field": "sand-silt-clay",
      "position_cm": [
        -0.99,
        1.715
      ]
    },
    {
      "label": "E5",
      "composition": {
        "sand": 12.0,
        "silt": 45.0,
        "clay": 43.0
      },
      "raw_total": 100.0,
      "field_id": "7",
      "field": "clayey silt",
      "position_cm": [
        -0.09,
        0.935
      ]
    },
    {
      "label": "E6",
      "composition": {
        "sand": 5.0,
        "silt": 35.0,
        "clay": 60.0
      },
      "raw_total": 100.0,
      "field_id": "9",
      "field": "silty clay",
      "position_cm": [
        1.125,
        0.39
      ]
    }
  ],
  "unclassified": []
}
```

</details>

## Usda soil statement

![ternary / usda_soil_statement](usda_soil_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: find the texture class of each sample",
  "template": "usda_soil",
  "statement": true,
  "show": {
    "field_labels": "none"
  },
  "points": [
    {
      "label": "S1",
      "sand": 35,
      "silt": 35,
      "clay": 30
    },
    {
      "label": "S2",
      "sand": 10,
      "silt": 60,
      "clay": 30
    },
    {
      "label": "S3",
      "sand": 65,
      "silt": 25,
      "clay": 10
    },
    {
      "label": "S4",
      "sand": 15,
      "silt": 82,
      "clay": 3
    },
    {
      "label": "S5",
      "sand": 20,
      "silt": 25,
      "clay": 55
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "usda_soil",
  "title": "USDA soil texture triangle",
  "components": [
    "clay",
    "sand",
    "silt"
  ],
  "apices": [
    "Clay",
    "Sand",
    "Silt"
  ],
  "ratio": null,
  "fields": [
    {
      "id": "1",
      "name": "sand"
    },
    {
      "id": "2",
      "name": "loamy sand"
    },
    {
      "id": "3",
      "name": "sandy loam"
    },
    {
      "id": "4",
      "name": "loam"
    },
    {
      "id": "5",
      "name": "silt loam"
    },
    {
      "id": "6",
      "name": "silt"
    },
    {
      "id": "7",
      "name": "sandy clay loam"
    },
    {
      "id": "8",
      "name": "clay loam"
    },
    {
      "id": "9",
      "name": "silty clay loam"
    },
    {
      "id": "10",
      "name": "sandy clay"
    },
    {
      "id": "11",
      "name": "silty clay"
    },
    {
      "id": "12",
      "name": "clay"
    }
  ],
  "points": [
    {
      "label": "S1",
      "composition": {
        "clay": 30.0,
        "sand": 35.0,
        "silt": 35.0
      },
      "raw_total": 100.0,
      "field_id": "8",
      "field": "clay loam",
      "position_cm": [
        0.0,
        2.338
      ]
    },
    {
      "label": "S2",
      "composition": {
        "clay": 30.0,
        "sand": 10.0,
        "silt": 60.0
      },
      "raw_total": 100.0,
      "field_id": "9",
      "field": "silty clay loam",
      "position_cm": [
        2.25,
        2.338
      ]
    },
    {
      "label": "S3",
      "composition": {
        "clay": 10.0,
        "sand": 65.0,
        "silt": 25.0
      },
      "raw_total": 100.0,
      "field_id": "3",
      "field": "sandy loam",
      "position_cm": [
        -1.8,
        0.779
      ]
    },
    {
      "label": "S4",
      "composition": {
        "clay": 3.0,
        "sand": 15.0,
        "silt": 82.0
      },
      "raw_total": 100.0,
      "field_id": "6",
      "field": "silt",
      "position_cm": [
        3.015,
        0.234
      ]
    },
    {
      "label": "S5",
      "composition": {
        "clay": 55.0,
        "sand": 20.0,
        "silt": 25.0
      },
      "raw_total": 100.0,
      "field_id": "12",
      "field": "clay",
      "position_cm": [
        0.225,
        4.287
      ]
    }
  ],
  "unclassified": []
}
```

</details>

## Usda soil textures

![ternary / usda_soil_textures](usda_soil_textures.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Texture of five soil horizons",
  "template": "usda_soil",
  "points": [
    {
      "label": "Ap",
      "sand": 42,
      "silt": 38,
      "clay": 20
    },
    {
      "label": "E",
      "sand": 18,
      "silt": 66,
      "clay": 16
    },
    {
      "label": "Bt",
      "sand": 24,
      "silt": 34,
      "clay": 42
    },
    {
      "label": "BC",
      "sand": 58,
      "silt": 17,
      "clay": 25
    },
    {
      "label": "C",
      "sand": 78,
      "silt": 14,
      "clay": 8
    }
  ],
  "color": "green",
  "marker": "square"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "usda_soil",
  "title": "USDA soil texture triangle",
  "components": [
    "clay",
    "sand",
    "silt"
  ],
  "apices": [
    "Clay",
    "Sand",
    "Silt"
  ],
  "ratio": null,
  "fields": [
    {
      "id": "1",
      "name": "sand"
    },
    {
      "id": "2",
      "name": "loamy sand"
    },
    {
      "id": "3",
      "name": "sandy loam"
    },
    {
      "id": "4",
      "name": "loam"
    },
    {
      "id": "5",
      "name": "silt loam"
    },
    {
      "id": "6",
      "name": "silt"
    },
    {
      "id": "7",
      "name": "sandy clay loam"
    },
    {
      "id": "8",
      "name": "clay loam"
    },
    {
      "id": "9",
      "name": "silty clay loam"
    },
    {
      "id": "10",
      "name": "sandy clay"
    },
    {
      "id": "11",
      "name": "silty clay"
    },
    {
      "id": "12",
      "name": "clay"
    }
  ],
  "points": [
    {
      "label": "Ap",
      "composition": {
        "clay": 20.0,
        "sand": 42.0,
        "silt": 38.0
      },
      "raw_total": 100.0,
      "field_id": "4",
      "field": "loam",
      "position_cm": [
        -0.18,
        1.559
      ]
    },
    {
      "label": "E",
      "composition": {
        "clay": 16.0,
        "sand": 18.0,
        "silt": 66.0
      },
      "raw_total": 100.0,
      "field_id": "5",
      "field": "silt loam",
      "position_cm": [
        2.16,
        1.247
      ]
    },
    {
      "label": "Bt",
      "composition": {
        "clay": 42.0,
        "sand": 24.0,
        "silt": 34.0
      },
      "raw_total": 100.0,
      "field_id": "12",
      "field": "clay",
      "position_cm": [
        0.45,
        3.274
      ]
    },
    {
      "label": "BC",
      "composition": {
        "clay": 25.0,
        "sand": 58.0,
        "silt": 17.0
      },
      "raw_total": 100.0,
      "field_id": "7",
      "field": "sandy clay loam",
      "position_cm": [
        -1.845,
        1.949
      ]
    },
    {
      "label": "C",
      "composition": {
        "clay": 8.0,
        "sand": 78.0,
        "silt": 14.0
      },
      "raw_total": 100.0,
      "field_id": "3",
      "field": "sandy loam",
      "position_cm": [
        -2.88,
        0.624
      ]
    }
  ],
  "unclassified": []
}
```

</details>
