# geometry2d

Plane geometry constructions (points, lines, circles, triangles, transformations) with measures.

[All the tools](../README.md) · [Guide of `geometry2d`](../../../src/rockcompass/tools/geometry2d/guide.md)

[Circumcircle](#circumcircle) · [Complete](#complete) · [Hexagon and sector](#hexagon-and-sector) · [Incircle and bisectors](#incircle-and-bisectors) · [Pythagoras](#pythagoras) · [Rotation](#rotation) · [Tangents from a point](#tangents-from-a-point) · [Vectors parallelogram](#vectors-parallelogram)

## Circumcircle

![geometry2d / circumcircle](circumcircle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        6,
        0
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        1.6,
        4
      ]
    },
    {
      "type": "perpendicular_bisector",
      "id": "m1",
      "of": [
        "A",
        "B"
      ]
    },
    {
      "type": "perpendicular_bisector",
      "id": "m2",
      "of": [
        "B",
        "C"
      ]
    },
    {
      "type": "intersection",
      "ids": [
        "O"
      ],
      "of": [
        "m1",
        "m2"
      ]
    },
    {
      "type": "circumcircle",
      "id": "c",
      "triangle": [
        "A",
        "B",
        "C"
      ]
    },
    {
      "type": "midpoint",
      "id": "I",
      "of": [
        "A",
        "B"
      ]
    },
    {
      "type": "midpoint",
      "id": "J",
      "of": [
        "B",
        "C"
      ]
    },
    {
      "type": "draw_circles",
      "circles": [
        "c"
      ],
      "labels": {
        "c": "\\mathcal{C}"
      },
      "style": {
        "color": "blue"
      }
    },
    {
      "type": "draw_lines",
      "lines": [
        "m1",
        "m2"
      ],
      "style": {
        "color": "gray",
        "line": "dashed",
        "thickness": "thin"
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C"
      ],
      "style": {
        "thickness": "thick",
        "fill": "blue!10",
        "opacity": 0.6
      }
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "B",
        "I",
        "O"
      ]
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "C",
        "J",
        "O"
      ]
    },
    {
      "type": "mark_equal",
      "segments": [
        [
          "A",
          "I"
        ],
        [
          "I",
          "B"
        ]
      ],
      "ticks": 1
    },
    {
      "type": "mark_equal",
      "segments": [
        [
          "B",
          "J"
        ],
        [
          "J",
          "C"
        ]
      ],
      "ticks": 2
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "O",
          "A"
        ]
      ],
      "style": {
        "color": "red",
        "line": "dashed"
      }
    },
    {
      "type": "label_segment",
      "segment": [
        "O",
        "A"
      ],
      "text": "R",
      "side": "right",
      "color": "red"
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C",
        "O",
        "I",
        "J"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "A": [
      0.0,
      0.0
    ],
    "B": [
      6.0,
      0.0
    ],
    "C": [
      1.6,
      4.0
    ],
    "O": [
      3.0,
      1.12
    ],
    "I": [
      3.0,
      0.0
    ],
    "J": [
      3.8,
      2.0
    ]
  },
  "lines": {
    "m1": "x = 3",
    "m2": "y = 1.1 x - 2.18"
  },
  "circles": {
    "c": {
      "center": [
        3.0,
        1.12
      ],
      "radius": 3.2022,
      "circumference": 20.1203,
      "area": 32.2151
    }
  },
  "segments": {
    "AI": 3.0,
    "IB": 3.0,
    "BJ": 2.9732,
    "JC": 2.9732,
    "OA": 3.2022
  },
  "polygons": [
    {
      "vertices": "ABC",
      "perimeter": 16.2546,
      "area": 12.0
    }
  ],
  "angles": {
    "BIO": 90.0,
    "CJO": 90.0
  }
}
```

</details>

## Complete

![geometry2d / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 1,
    "grid": false,
    "axes": false,
    "decimals": 2
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        6,
        0
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        1.6,
        4
      ]
    },
    {
      "type": "perpendicular_bisector",
      "id": "m1",
      "of": [
        "A",
        "B"
      ]
    },
    {
      "type": "perpendicular_bisector",
      "id": "m2",
      "of": [
        "B",
        "C"
      ]
    },
    {
      "type": "intersection",
      "ids": [
        "O"
      ],
      "of": [
        "m1",
        "m2"
      ]
    },
    {
      "type": "circumcircle",
      "id": "c",
      "triangle": [
        "A",
        "B",
        "C"
      ]
    },
    {
      "type": "midpoint",
      "id": "I",
      "of": [
        "A",
        "B"
      ]
    },
    {
      "type": "midpoint",
      "id": "J",
      "of": [
        "B",
        "C"
      ]
    },
    {
      "type": "draw_circles",
      "circles": [
        "c"
      ],
      "labels": {
        "c": "\\mathcal{C}"
      },
      "style": {
        "color": "blue"
      }
    },
    {
      "type": "draw_lines",
      "lines": [
        "m1",
        "m2"
      ],
      "style": {
        "color": "gray",
        "line": "dashed",
        "thickness": "thin"
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C"
      ],
      "style": {
        "thickness": "thick",
        "fill": "blue!10",
        "opacity": 0.6
      }
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "B",
        "I",
        "O"
      ]
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "C",
        "J",
        "O"
      ]
    },
    {
      "type": "mark_equal",
      "segments": [
        [
          "A",
          "I"
        ],
        [
          "I",
          "B"
        ]
      ],
      "ticks": 1
    },
    {
      "type": "mark_equal",
      "segments": [
        [
          "B",
          "J"
        ],
        [
          "J",
          "C"
        ]
      ],
      "ticks": 2
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "O",
          "A"
        ]
      ],
      "style": {
        "color": "red",
        "line": "dashed"
      }
    },
    {
      "type": "label_segment",
      "segment": [
        "O",
        "A"
      ],
      "text": "R",
      "side": "right",
      "color": "red"
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C",
        "O",
        "I",
        "J"
      ]
    }
  ],
  "style": {
    "c": {
      "color": "blue!80!black",
      "width": 1.4,
      "fill": "blue!5"
    },
    "m_1": {
      "color": "gray",
      "line": "dash_dot"
    },
    "m_2": {
      "color": "gray",
      "line": "dash_dot"
    },
    "ABC": {
      "color": "black",
      "fill": "orange!15",
      "width": 1.4
    },
    "OA": {
      "color": "red!80!black",
      "label": "r",
      "width": 1.2
    },
    "right_angle": {
      "color": "green!50!black"
    },
    "equal_marks": {
      "color": "violet"
    },
    "points": {
      "color": "black",
      "size": 1.2
    },
    "O": {
      "color": "red!80!black"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "A": [
      0.0,
      0.0
    ],
    "B": [
      6.0,
      0.0
    ],
    "C": [
      1.6,
      4.0
    ],
    "O": [
      3.0,
      1.12
    ],
    "I": [
      3.0,
      0.0
    ],
    "J": [
      3.8,
      2.0
    ]
  },
  "lines": {
    "m1": "x = 3",
    "m2": "y = 1.1 x - 2.18"
  },
  "circles": {
    "c": {
      "center": [
        3.0,
        1.12
      ],
      "radius": 3.2022,
      "circumference": 20.1203,
      "area": 32.2151
    }
  },
  "segments": {
    "AI": 3.0,
    "IB": 3.0,
    "BJ": 2.9732,
    "JC": 2.9732,
    "OA": 3.2022
  },
  "polygons": [
    {
      "vertices": "ABC",
      "perimeter": 16.2546,
      "area": 12.0
    }
  ],
  "angles": {
    "BIO": 90.0,
    "CJO": 90.0
  }
}
```

</details>

## Hexagon and sector

![geometry2d / hexagon_and_sector](hexagon_and_sector.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "unit": "cm"
  },
  "steps": [
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "regular_polygon",
      "ids": [
        "A",
        "B",
        "C",
        "D",
        "E",
        "F"
      ],
      "center": "O",
      "radius": 3,
      "start_angle": 0
    },
    {
      "type": "circle",
      "id": "c",
      "center": "O",
      "through": "A"
    },
    {
      "type": "draw_sector",
      "center": "O",
      "start": "A",
      "end": "B",
      "style": {
        "color": "orange",
        "fill": "orange",
        "opacity": 0.3
      }
    },
    {
      "type": "draw_circles",
      "circles": [
        "c"
      ],
      "style": {
        "color": "gray"
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C",
        "D",
        "E",
        "F"
      ],
      "style": {
        "color": "blue",
        "thickness": "thick"
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "O",
          "A"
        ],
        [
          "O",
          "B"
        ]
      ],
      "style": {
        "color": "orange!70!black"
      }
    },
    {
      "type": "mark_angle",
      "angle": [
        "A",
        "O",
        "B"
      ],
      "label": "measure",
      "radius": 0.7
    },
    {
      "type": "mark_equal",
      "segments": [
        [
          "A",
          "B"
        ],
        [
          "B",
          "C"
        ],
        [
          "C",
          "D"
        ],
        [
          "D",
          "E"
        ],
        [
          "E",
          "F"
        ],
        [
          "F",
          "A"
        ]
      ]
    },
    {
      "type": "label_segment",
      "segment": [
        "O",
        "A"
      ],
      "text": "length",
      "side": "right"
    },
    {
      "type": "draw_points",
      "points": [
        "O",
        "A",
        "B",
        "C",
        "D",
        "E",
        "F"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "O": [
      0.0,
      0.0
    ],
    "A": [
      3.0,
      0.0
    ],
    "B": [
      1.5,
      2.5981
    ],
    "C": [
      -1.5,
      2.5981
    ],
    "D": [
      -3.0,
      0.0
    ],
    "E": [
      -1.5,
      -2.5981
    ],
    "F": [
      1.5,
      -2.5981
    ]
  },
  "circles": {
    "c": {
      "center": [
        0.0,
        0.0
      ],
      "radius": 3.0,
      "circumference": 18.8496,
      "area": 28.2743
    }
  },
  "segments": {
    "OA": 3.0,
    "OB": 3.0,
    "AB": 3.0,
    "BC": 3.0,
    "CD": 3.0,
    "DE": 3.0,
    "EF": 3.0,
    "FA": 3.0
  },
  "polygons": [
    {
      "vertices": "ABCDEF",
      "perimeter": 18.0,
      "area": 23.3827
    }
  ],
  "angles": {
    "AOB": 60.0
  }
}
```

</details>

## Incircle and bisectors

![geometry2d / incircle_and_bisectors](incircle_and_bisectors.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        7,
        0
      ]
    },
    {
      "type": "third_vertex",
      "id": "C",
      "base": [
        "A",
        "B"
      ],
      "kind": "angles",
      "angles": [
        64,
        48
      ]
    },
    {
      "type": "angle_bisector",
      "id": "dA",
      "angle": [
        "B",
        "A",
        "C"
      ]
    },
    {
      "type": "angle_bisector",
      "id": "dB",
      "angle": [
        "A",
        "B",
        "C"
      ]
    },
    {
      "type": "intersection",
      "ids": [
        "I"
      ],
      "of": [
        "dA",
        "dB"
      ]
    },
    {
      "type": "incircle",
      "id": "w",
      "triangle": [
        "A",
        "B",
        "C"
      ]
    },
    {
      "type": "line",
      "id": "AB",
      "through": [
        "A",
        "B"
      ]
    },
    {
      "type": "projection",
      "id": "H",
      "point": "I",
      "line": "AB"
    },
    {
      "type": "draw_circles",
      "circles": [
        "w"
      ],
      "style": {
        "color": "teal",
        "thickness": "thick",
        "fill": "teal",
        "opacity": 0.08
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C"
      ],
      "style": {
        "thickness": "thick"
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "A",
          "I"
        ],
        [
          "B",
          "I"
        ]
      ],
      "style": {
        "color": "gray",
        "line": "dashed"
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "I",
          "H"
        ]
      ],
      "style": {
        "color": "teal"
      }
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "I",
        "H",
        "B"
      ],
      "color": "teal"
    },
    {
      "type": "mark_angle",
      "angle": [
        "B",
        "A",
        "I"
      ],
      "radius": 1.1,
      "color": "blue"
    },
    {
      "type": "mark_angle",
      "angle": [
        "I",
        "A",
        "C"
      ],
      "radius": 1.1,
      "color": "blue"
    },
    {
      "type": "mark_angle",
      "angle": [
        "A",
        "B",
        "I"
      ],
      "radius": 0.9,
      "arcs": 2,
      "color": "red"
    },
    {
      "type": "mark_angle",
      "angle": [
        "I",
        "B",
        "C"
      ],
      "radius": 0.9,
      "arcs": 2,
      "color": "red"
    },
    {
      "type": "label_segment",
      "segment": [
        "I",
        "H"
      ],
      "text": "r",
      "side": "left",
      "color": "teal"
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C",
        "I",
        "H"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "A": [
      0.0,
      0.0
    ],
    "B": [
      7.0,
      0.0
    ],
    "C": [
      2.4595,
      5.0427
    ],
    "I": [
      2.9124,
      1.8199
    ],
    "H": [
      2.9124,
      0.0
    ]
  },
  "lines": {
    "dA": "y = 0.6249 x",
    "dB": "y = -0.4452 x + 3.1166",
    "AB": "y = 0"
  },
  "circles": {
    "w": {
      "center": [
        2.9124,
        1.8199
      ],
      "radius": 1.8199,
      "circumference": 11.4348,
      "area": 10.405
    }
  },
  "segments": {
    "AI": 3.4343,
    "BI": 4.4744,
    "IH": 1.8199
  },
  "polygons": [
    {
      "vertices": "ABC",
      "perimeter": 19.3962,
      "area": 17.6496
    }
  ],
  "angles": {
    "IHB": 90.0,
    "BAI": 32.0,
    "IAC": 32.0,
    "ABI": 24.0,
    "IBC": 24.0
  }
}
```

</details>

## Pythagoras

![geometry2d / pythagoras](pythagoras.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 0.7
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        4,
        0
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        0,
        3
      ]
    },
    {
      "type": "square",
      "ids": [
        "B1",
        "A1"
      ],
      "base": [
        "A",
        "B"
      ],
      "side": "right"
    },
    {
      "type": "square",
      "ids": [
        "A2",
        "C2"
      ],
      "base": [
        "C",
        "A"
      ],
      "side": "right"
    },
    {
      "type": "square",
      "ids": [
        "C3",
        "B3"
      ],
      "base": [
        "B",
        "C"
      ],
      "side": "right"
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "B1",
        "A1"
      ],
      "style": {
        "color": "blue",
        "fill": "blue",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "C",
        "A",
        "A2",
        "C2"
      ],
      "style": {
        "color": "red",
        "fill": "red",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "B",
        "C",
        "C3",
        "B3"
      ],
      "style": {
        "color": "teal",
        "fill": "teal",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C"
      ],
      "style": {
        "thickness": "very thick"
      }
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "B",
        "A",
        "C"
      ],
      "size": 0.3
    },
    {
      "type": "text",
      "text": "$a^2 = 16$",
      "at": [
        2,
        -2
      ],
      "color": "blue"
    },
    {
      "type": "text",
      "text": "$b^2 = 9$",
      "at": [
        -1.5,
        1.5
      ],
      "color": "red"
    },
    {
      "type": "text",
      "text": "$c^2 = 25$",
      "at": [
        3.5,
        3.5
      ],
      "color": "teal"
    },
    {
      "type": "label_segment",
      "segment": [
        "A",
        "B"
      ],
      "text": "a",
      "side": "left"
    },
    {
      "type": "label_segment",
      "segment": [
        "C",
        "A"
      ],
      "text": "b",
      "side": "left"
    },
    {
      "type": "label_segment",
      "segment": [
        "B",
        "C"
      ],
      "text": "c",
      "side": "left"
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C"
      ],
      "positions": {
        "A": "below left"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "A": [
      0.0,
      0.0
    ],
    "B": [
      4.0,
      0.0
    ],
    "C": [
      0.0,
      3.0
    ],
    "B1": [
      4.0,
      -4.0
    ],
    "A1": [
      0.0,
      -4.0
    ],
    "A2": [
      -3.0,
      0.0
    ],
    "C2": [
      -3.0,
      3.0
    ],
    "C3": [
      3.0,
      7.0
    ],
    "B3": [
      7.0,
      4.0
    ]
  },
  "segments": {
    "AB": 4.0,
    "CA": 3.0,
    "BC": 5.0
  },
  "polygons": [
    {
      "vertices": "ABB1A1",
      "perimeter": 16.0,
      "area": 16.0
    },
    {
      "vertices": "CAA2C2",
      "perimeter": 12.0,
      "area": 9.0
    },
    {
      "vertices": "BCC3B3",
      "perimeter": 20.0,
      "area": 25.0
    },
    {
      "vertices": "ABC",
      "perimeter": 12.0,
      "area": 6.0
    }
  ],
  "angles": {
    "BAC": 90.0
  }
}
```

</details>

## Rotation

![geometry2d / rotation](rotation.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "grid": true,
    "axes": true,
    "window": [
      [
        -5,
        -1
      ],
      [
        5,
        5
      ]
    ],
    "scale": 0.8
  },
  "steps": [
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "A",
      "at": [
        2,
        1
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        4,
        1
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        2,
        3
      ]
    },
    {
      "type": "rotation",
      "id": "A'",
      "point": "A",
      "center": "O",
      "angle": 90
    },
    {
      "type": "rotation",
      "id": "B'",
      "point": "B",
      "center": "O",
      "angle": 90
    },
    {
      "type": "rotation",
      "id": "C'",
      "point": "C",
      "center": "O",
      "angle": 90
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C"
      ],
      "style": {
        "color": "blue",
        "thickness": "thick",
        "fill": "blue",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A'",
        "B'",
        "C'"
      ],
      "style": {
        "color": "red",
        "thickness": "thick",
        "fill": "red",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "O",
          "B"
        ],
        [
          "O",
          "B'"
        ]
      ],
      "style": {
        "color": "gray",
        "line": "dashed",
        "thickness": "thin"
      }
    },
    {
      "type": "draw_arc",
      "center": "O",
      "start": "B",
      "end": "B'",
      "style": {
        "color": "gray",
        "line": "dotted"
      }
    },
    {
      "type": "mark_angle",
      "angle": [
        "B",
        "O",
        "B'"
      ],
      "label": "90^\\circ",
      "radius": 0.7
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C",
        "A'",
        "B'",
        "C'"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "O": [
      0.0,
      0.0
    ],
    "A": [
      2.0,
      1.0
    ],
    "B": [
      4.0,
      1.0
    ],
    "C": [
      2.0,
      3.0
    ],
    "A'": [
      -1.0,
      2.0
    ],
    "B'": [
      -1.0,
      4.0
    ],
    "C'": [
      -3.0,
      2.0
    ]
  },
  "segments": {
    "OB": 4.1231,
    "OB'": 4.1231
  },
  "polygons": [
    {
      "vertices": "ABC",
      "perimeter": 6.8284,
      "area": 2.0
    },
    {
      "vertices": "A'B'C'",
      "perimeter": 6.8284,
      "area": 2.0
    }
  ],
  "angles": {
    "BOB'": 90.0
  }
}
```

</details>

## Tangents from a point

![geometry2d / tangents_from_a_point](tangents_from_a_point.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "unit": "cm",
    "decimals": 2
  },
  "steps": [
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "circle",
      "id": "c",
      "center": "O",
      "radius": 2
    },
    {
      "type": "point",
      "id": "P",
      "at": [
        5,
        1
      ]
    },
    {
      "type": "tangents_from",
      "ids": [
        "T1",
        "T2"
      ],
      "circle": "c",
      "point": "P"
    },
    {
      "type": "draw_circles",
      "circles": [
        "c"
      ],
      "labels": {
        "c": "\\mathcal{C}"
      },
      "style": {
        "color": "blue",
        "thickness": "thick"
      }
    },
    {
      "type": "draw_rays",
      "rays": [
        [
          "P",
          "T1"
        ],
        [
          "P",
          "T2"
        ]
      ],
      "style": {
        "color": "red"
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "O",
          "T1"
        ],
        [
          "O",
          "T2"
        ],
        [
          "O",
          "P"
        ]
      ],
      "style": {
        "line": "dashed",
        "color": "gray"
      }
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "O",
        "T1",
        "P"
      ]
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "O",
        "T2",
        "P"
      ]
    },
    {
      "type": "label_segment",
      "segment": [
        "P",
        "T1"
      ],
      "text": "length",
      "side": "right"
    },
    {
      "type": "mark_angle",
      "angle": [
        "T1",
        "P",
        "T2"
      ],
      "label": "measure",
      "radius": 0.9,
      "fill": "orange"
    },
    {
      "type": "draw_points",
      "points": [
        "O",
        "P",
        "T1",
        "T2"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "O": [
      0.0,
      0.0
    ],
    "P": [
      5.0,
      1.0
    ],
    "T1": [
      0.4084,
      1.9579
    ],
    "T2": [
      1.13,
      -1.6502
    ]
  },
  "circles": {
    "c": {
      "center": [
        0.0,
        0.0
      ],
      "radius": 2.0,
      "circumference": 12.5664,
      "area": 12.5664
    }
  },
  "segments": {
    "OT1": 2.0,
    "OT2": 2.0,
    "OP": 5.099,
    "PT1": 4.6904
  },
  "angles": {
    "OT1P": 90.0,
    "OT2P": 90.0,
    "T1PT2": 46.1869
  }
}
```

</details>

## Vectors parallelogram

![geometry2d / vectors_parallelogram](vectors_parallelogram.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "grid": true
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        4,
        1
      ]
    },
    {
      "type": "point",
      "id": "D",
      "at": [
        1,
        3
      ]
    },
    {
      "type": "parallelogram",
      "id": "C",
      "vertices": [
        "B",
        "A",
        "D"
      ]
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C",
        "D"
      ],
      "style": {
        "color": "gray",
        "line": "dashed",
        "fill": "orange",
        "opacity": 0.12
      }
    },
    {
      "type": "draw_vectors",
      "vectors": [
        [
          "A",
          "B"
        ],
        [
          "A",
          "D"
        ]
      ],
      "labels": [
        "\\vec{u}",
        "\\vec{v}"
      ],
      "style": {
        "color": "blue",
        "thickness": "thick"
      }
    },
    {
      "type": "draw_vectors",
      "vectors": [
        [
          "A",
          "C"
        ]
      ],
      "labels": [
        "\\vec{u} + \\vec{v}"
      ],
      "style": {
        "color": "red",
        "thickness": "thick"
      }
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C",
        "D"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "A": [
      0.0,
      0.0
    ],
    "B": [
      4.0,
      1.0
    ],
    "D": [
      1.0,
      3.0
    ],
    "C": [
      5.0,
      4.0
    ]
  },
  "polygons": [
    {
      "vertices": "ABCD",
      "perimeter": 14.5708,
      "area": 11.0
    }
  ],
  "vectors": {
    "AB": [
      4.0,
      1.0
    ],
    "AD": [
      1.0,
      3.0
    ],
    "AC": [
      5.0,
      4.0
    ]
  }
}
```

</details>
