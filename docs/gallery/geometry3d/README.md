# geometry3d

Space geometry: cubes, prisms, pyramids, cylinders, cones and spheres with their hidden edges computed, sections by a plane, projections, intersections, planes and vectors, with volumes, areas, distances and angles.

[All the tools](../README.md) · [Guide of `geometry3d`](../../../src/rockcompass/tools/geometry3d/guide.md)

[Axes plane](#axes-plane) · [Complete](#complete) · [Cone section](#cone-section) · [Cube diagonal](#cube-diagonal) · [Cube section](#cube-section) · [Cylinder](#cylinder) · [Frustum](#frustum) · [Prism](#prism) · [Pyramid](#pyramid) · [Sphere](#sphere) · [Tetrahedron](#tetrahedron) · [Vectors](#vectors)

## Axes plane

![geometry3d / axes_plane](axes_plane.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "view": {
      "projection": "orthographic",
      "azimuth": 25,
      "elevation": 22
    },
    "axes": {
      "length": [
        5,
        5,
        4.5
      ]
    }
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        3,
        0,
        0
      ],
      "dot": true
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        0,
        4,
        0
      ],
      "dot": true
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        0,
        0,
        3
      ],
      "dot": true
    },
    {
      "type": "face",
      "points": [
        "A",
        "B",
        "C"
      ],
      "fill": "blue",
      "opacity": 0.15,
      "outline": true
    },
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0,
        0
      ],
      "label": ""
    },
    {
      "type": "projection",
      "id": "H",
      "point": "O",
      "onto": [
        "A",
        "B",
        "C"
      ]
    },
    {
      "type": "segment",
      "points": [
        "O",
        "H"
      ],
      "style": {
        "color": "red!80!black",
        "visibility": "visible"
      }
    },
    {
      "type": "measure",
      "name": "distance_O_ABC",
      "distance": [
        "O",
        "A",
        "B",
        "C"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "A": [
      3.0,
      0.0,
      0.0
    ],
    "B": [
      0.0,
      4.0,
      0.0
    ],
    "C": [
      0.0,
      0.0,
      3.0
    ],
    "O": [
      0.0,
      0.0,
      0.0
    ],
    "H": [
      1.170732,
      0.878049,
      1.170732
    ]
  },
  "segments": {
    "OH": 1.874085
  },
  "measures": {
    "distance_O_ABC": {
      "value": 1.874085,
      "exact": "12*sqrt(41)/41"
    }
  }
}
```

</details>

## Complete

![geometry3d / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "view": {
      "projection": "cavalier",
      "angle": 30,
      "ratio": 0.5,
      "azimuth": 30,
      "elevation": 20
    },
    "scale": 1,
    "unit": "cm",
    "labels": true,
    "hidden_style": "dashed",
    "decimals": 2
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        4,
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        4,
        4,
        0
      ]
    },
    {
      "type": "point",
      "id": "D",
      "at": [
        0,
        4,
        0
      ]
    },
    {
      "type": "pyramid",
      "id": "P",
      "base": [
        "A",
        "B",
        "C",
        "D"
      ],
      "apex": "S",
      "height": 5
    },
    {
      "type": "projection",
      "id": "H",
      "point": "S",
      "onto": [
        "A",
        "B",
        "C"
      ],
      "label_position": "below"
    },
    {
      "type": "segment",
      "points": [
        "S",
        "H"
      ]
    },
    {
      "type": "segment",
      "points": [
        "A",
        "C"
      ]
    },
    {
      "type": "segment",
      "points": [
        "B",
        "D"
      ]
    },
    {
      "type": "right_angle",
      "at": "H",
      "between": [
        "S",
        "B"
      ]
    },
    {
      "type": "measure",
      "name": "SA",
      "distance": [
        "S",
        "A"
      ]
    },
    {
      "type": "measure",
      "name": "angle_SA_base",
      "angle": [
        "S",
        "A",
        "A",
        "B",
        "C"
      ]
    }
  ],
  "style": {
    "P": {
      "fill": "cyan!40"
    },
    "edges": {
      "width": 1.1
    },
    "hidden_edges": {
      "color": "gray",
      "line": "dotted"
    },
    "SH": {
      "color": "red!80!black",
      "width": 1.4
    },
    "right_angle": {
      "color": "red!80!black"
    },
    "SA": {
      "color": "blue!80!black",
      "width": 1.6
    },
    "S": {
      "color": "red!80!black",
      "label": "S"
    },
    "H": {
      "label": "O"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "A": [
      0.0,
      0.0,
      0.0
    ],
    "B": [
      4.0,
      0.0,
      0.0
    ],
    "C": [
      4.0,
      4.0,
      0.0
    ],
    "D": [
      0.0,
      4.0,
      0.0
    ],
    "S": [
      2.0,
      2.0,
      5.0
    ],
    "H": [
      2.0,
      2.0,
      0.0
    ]
  },
  "solids": {
    "P": {
      "kind": "pyramid",
      "vertices": 5,
      "edges": 8,
      "faces": 5,
      "volume": 26.666667,
      "surface_area": 59.081318,
      "edge_lengths": {
        "DC": 4.0,
        "CB": 4.0,
        "BA": 4.0,
        "AD": 4.0,
        "BS": 5.744563,
        "SA": 5.744563,
        "CS": 5.744563,
        "DS": 5.744563
      },
      "base_area": 16.0,
      "height": 5.0
    }
  },
  "segments": {
    "SH": 5.0,
    "AC": 5.656854,
    "BD": 5.656854
  },
  "measures": {
    "SA": {
      "value": 5.744563,
      "exact": "sqrt(33)"
    },
    "angle_SA_base": {
      "value": 60.503792
    }
  }
}
```

</details>

## Cone section

![geometry3d / cone_section](cone_section.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "cone",
      "id": "cone",
      "radius": 2.5,
      "height": 5
    },
    {
      "type": "point",
      "id": "K",
      "at": [
        0,
        0,
        2
      ]
    },
    {
      "type": "point",
      "id": "K1",
      "at": [
        1,
        0,
        2
      ],
      "label": ""
    },
    {
      "type": "point",
      "id": "K2",
      "at": [
        0,
        1,
        2
      ],
      "label": ""
    },
    {
      "type": "section",
      "id": "disc",
      "solid": "cone",
      "plane": [
        "K",
        "K1",
        "K2"
      ],
      "fill": "orange"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "O": [
      0.0,
      0.0,
      0.0
    ],
    "S": [
      0.0,
      0.0,
      5.0
    ],
    "A": [
      2.5,
      0.0,
      0.0
    ],
    "K": [
      0.0,
      0.0,
      2.0
    ],
    "K1": [
      1.0,
      0.0,
      2.0
    ],
    "K2": [
      0.0,
      1.0,
      2.0
    ]
  },
  "solids": {
    "cone": {
      "kind": "cone",
      "radius": 2.5,
      "height": 5.0,
      "volume": 32.724923,
      "slant_height": 5.59017,
      "lateral_area": 43.905092,
      "surface_area": 63.540046,
      "half_apex_angle_deg": 26.565051
    }
  },
  "sections": {
    "disc": {
      "shape": "circle",
      "center": [
        0.0,
        0.0,
        2.0
      ],
      "radius": 1.5,
      "area": 7.068583,
      "height_from_base": 2.0,
      "reduction_ratio": 0.6
    }
  }
}
```

</details>

## Cube diagonal

![geometry3d / cube_diagonal](cube_diagonal.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "cube",
      "id": "cube",
      "side": 4,
      "style": {
        "fill": "blue!30"
      }
    },
    {
      "type": "segment",
      "points": [
        "A",
        "G"
      ],
      "style": {
        "color": "red!80!black"
      }
    },
    {
      "type": "section",
      "id": "t",
      "solid": "cube",
      "plane": [
        "E",
        "B",
        "D"
      ],
      "fill": "orange"
    },
    {
      "type": "intersection",
      "id": "M",
      "line": [
        "A",
        "G"
      ],
      "with": [
        "E",
        "B",
        "D"
      ],
      "label_position": "right"
    },
    {
      "type": "measure",
      "name": "AG",
      "distance": [
        "A",
        "G"
      ]
    },
    {
      "type": "measure",
      "name": "AM",
      "distance": [
        "A",
        "M"
      ]
    },
    {
      "type": "measure",
      "name": "angle_AG_EBD",
      "angle": [
        "A",
        "G",
        "E",
        "B",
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
  "unit": "cm",
  "points": {
    "A": [
      0.0,
      0.0,
      0.0
    ],
    "B": [
      4.0,
      0.0,
      0.0
    ],
    "C": [
      4.0,
      4.0,
      0.0
    ],
    "D": [
      0.0,
      4.0,
      0.0
    ],
    "E": [
      0.0,
      0.0,
      4.0
    ],
    "F": [
      4.0,
      0.0,
      4.0
    ],
    "G": [
      4.0,
      4.0,
      4.0
    ],
    "H": [
      0.0,
      4.0,
      4.0
    ],
    "M": [
      1.333333,
      1.333333,
      1.333333
    ]
  },
  "solids": {
    "cube": {
      "kind": "cube",
      "vertices": 8,
      "edges": 12,
      "faces": 6,
      "volume": 64.0,
      "surface_area": 96.0,
      "edge_lengths": {
        "DC": 4.0,
        "CB": 4.0,
        "BA": 4.0,
        "AD": 4.0,
        "EF": 4.0,
        "FG": 4.0,
        "GH": 4.0,
        "HE": 4.0,
        "BF": 4.0,
        "EA": 4.0,
        "CG": 4.0,
        "DH": 4.0
      },
      "space_diagonal": 6.928203
    }
  },
  "sections": {
    "t": {
      "vertices": [
        "B",
        "D",
        "E"
      ],
      "coordinates": [
        [
          4.0,
          0.0,
          0.0
        ],
        [
          0.0,
          4.0,
          0.0
        ],
        [
          0.0,
          0.0,
          4.0
        ]
      ],
      "sides": 3,
      "shape": "equilateral triangle",
      "side_lengths": [
        5.656854,
        5.656854,
        5.656854
      ],
      "perimeter": 16.970563,
      "area": 13.856406
    }
  },
  "segments": {
    "AG": 6.928203
  },
  "measures": {
    "AG": {
      "value": 6.928203,
      "exact": "4*sqrt(3)"
    },
    "AM": {
      "value": 2.309401,
      "exact": "4*sqrt(3)/3"
    },
    "angle_AG_EBD": {
      "value": 90.0
    }
  }
}
```

</details>

## Cube section

![geometry3d / cube_section](cube_section.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "cube",
      "id": "cube",
      "side": 4
    },
    {
      "type": "midpoint",
      "id": "I",
      "of": [
        "B",
        "F"
      ]
    },
    {
      "type": "midpoint",
      "id": "J",
      "of": [
        "E",
        "H"
      ]
    },
    {
      "type": "midpoint",
      "id": "K",
      "of": [
        "B",
        "C"
      ]
    },
    {
      "type": "section",
      "id": "hexagon",
      "solid": "cube",
      "plane": [
        "I",
        "J",
        "K"
      ],
      "names": [
        "L",
        "M",
        "N"
      ]
    },
    {
      "type": "measure",
      "name": "IK",
      "distance": [
        "I",
        "K"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "A": [
      0.0,
      0.0,
      0.0
    ],
    "B": [
      4.0,
      0.0,
      0.0
    ],
    "C": [
      4.0,
      4.0,
      0.0
    ],
    "D": [
      0.0,
      4.0,
      0.0
    ],
    "E": [
      0.0,
      0.0,
      4.0
    ],
    "F": [
      4.0,
      0.0,
      4.0
    ],
    "G": [
      4.0,
      4.0,
      4.0
    ],
    "H": [
      0.0,
      4.0,
      4.0
    ],
    "I": [
      4.0,
      0.0,
      2.0
    ],
    "J": [
      0.0,
      2.0,
      4.0
    ],
    "K": [
      4.0,
      2.0,
      0.0
    ],
    "L": [
      0.0,
      4.0,
      2.0
    ],
    "M": [
      2.0,
      4.0,
      0.0
    ],
    "N": [
      2.0,
      0.0,
      4.0
    ]
  },
  "solids": {
    "cube": {
      "kind": "cube",
      "vertices": 8,
      "edges": 12,
      "faces": 6,
      "volume": 64.0,
      "surface_area": 96.0,
      "edge_lengths": {
        "DC": 4.0,
        "CB": 4.0,
        "BA": 4.0,
        "AD": 4.0,
        "EF": 4.0,
        "FG": 4.0,
        "GH": 4.0,
        "HE": 4.0,
        "BF": 4.0,
        "EA": 4.0,
        "CG": 4.0,
        "DH": 4.0
      },
      "space_diagonal": 6.928203
    }
  },
  "sections": {
    "hexagon": {
      "vertices": [
        "J",
        "L",
        "M",
        "K",
        "I",
        "N"
      ],
      "coordinates": [
        [
          0.0,
          2.0,
          4.0
        ],
        [
          0.0,
          4.0,
          2.0
        ],
        [
          2.0,
          4.0,
          0.0
        ],
        [
          4.0,
          2.0,
          0.0
        ],
        [
          4.0,
          0.0,
          2.0
        ],
        [
          2.0,
          0.0,
          4.0
        ]
      ],
      "sides": 6,
      "shape": "regular hexagon",
      "side_lengths": [
        2.828427,
        2.828427,
        2.828427,
        2.828427,
        2.828427,
        2.828427
      ],
      "perimeter": 16.970563,
      "area": 20.78461
    }
  },
  "measures": {
    "IK": {
      "value": 2.828427,
      "exact": "2*sqrt(2)"
    }
  }
}
```

</details>

## Cylinder

![geometry3d / cylinder](cylinder.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "cylinder",
      "id": "cyl",
      "radius": 2,
      "height": 5,
      "style": {
        "fill": "blue!20"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "O": [
      0.0,
      0.0,
      0.0
    ],
    "O'": [
      0.0,
      0.0,
      5.0
    ],
    "A": [
      2.0,
      0.0,
      0.0
    ]
  },
  "solids": {
    "cyl": {
      "kind": "cylinder",
      "radius": 2.0,
      "height": 5.0,
      "volume": 62.831853,
      "lateral_area": 62.831853,
      "surface_area": 87.964594
    }
  }
}
```

</details>

## Frustum

![geometry3d / frustum](frustum.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "cone",
      "id": "f",
      "radius": 3,
      "top_radius": 1.5,
      "height": 3,
      "names": [
        "O",
        "O'",
        "A"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "O": [
      0.0,
      0.0,
      0.0
    ],
    "O'": [
      0.0,
      0.0,
      3.0
    ],
    "A": [
      3.0,
      0.0,
      0.0
    ]
  },
  "solids": {
    "f": {
      "kind": "cone_frustum",
      "radius": 3.0,
      "height": 3.0,
      "volume": 49.480084,
      "slant_height": 3.354102,
      "lateral_area": 47.417499,
      "surface_area": 82.760417,
      "top_radius": 1.5
    }
  }
}
```

</details>

## Prism

![geometry3d / prism](prism.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "regular_polygon",
      "id": "base",
      "sides": 6,
      "radius": 2,
      "rotation": 0
    },
    {
      "type": "prism",
      "id": "P",
      "base": [
        "A",
        "B",
        "C",
        "D",
        "E",
        "F"
      ],
      "vector": [
        0,
        0,
        4
      ],
      "style": {
        "fill": "teal!40"
      }
    }
  ],
  "config": {
    "view": {
      "projection": "orthographic",
      "azimuth": 20,
      "elevation": 25
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "A": [
      2.0,
      0.0,
      0.0
    ],
    "B": [
      1.0,
      1.732051,
      0.0
    ],
    "C": [
      -1.0,
      1.732051,
      0.0
    ],
    "D": [
      -2.0,
      0.0,
      0.0
    ],
    "E": [
      -1.0,
      -1.732051,
      0.0
    ],
    "F": [
      1.0,
      -1.732051,
      0.0
    ],
    "A'": [
      2.0,
      0.0,
      4.0
    ],
    "B'": [
      1.0,
      1.732051,
      4.0
    ],
    "C'": [
      -1.0,
      1.732051,
      4.0
    ],
    "D'": [
      -2.0,
      0.0,
      4.0
    ],
    "E'": [
      -1.0,
      -1.732051,
      4.0
    ],
    "F'": [
      1.0,
      -1.732051,
      4.0
    ]
  },
  "solids": {
    "P": {
      "kind": "prism",
      "vertices": 12,
      "edges": 18,
      "faces": 8,
      "volume": 41.569219,
      "surface_area": 68.78461,
      "edge_lengths": {
        "FE": 2.0,
        "ED": 2.0,
        "DC": 2.0,
        "CB": 2.0,
        "BA": 2.0,
        "AF": 2.0,
        "A'B'": 2.0,
        "B'C'": 2.0,
        "C'D'": 2.0,
        "D'E'": 2.0,
        "E'F'": 2.0,
        "F'A'": 2.0,
        "BB'": 4.0,
        "A'A": 4.0,
        "CC'": 4.0,
        "DD'": 4.0,
        "EE'": 4.0,
        "FF'": 4.0
      },
      "base_area": 10.392305,
      "height": 4.0
    }
  }
}
```

</details>

## Pyramid

![geometry3d / pyramid](pyramid.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        4,
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        4,
        4,
        0
      ]
    },
    {
      "type": "point",
      "id": "D",
      "at": [
        0,
        4,
        0
      ]
    },
    {
      "type": "pyramid",
      "id": "P",
      "base": [
        "A",
        "B",
        "C",
        "D"
      ],
      "apex": "S",
      "height": 5
    },
    {
      "type": "projection",
      "id": "H",
      "point": "S",
      "onto": [
        "A",
        "B",
        "C"
      ],
      "label_position": "below"
    },
    {
      "type": "segment",
      "points": [
        "S",
        "H"
      ]
    },
    {
      "type": "segment",
      "points": [
        "A",
        "C"
      ]
    },
    {
      "type": "segment",
      "points": [
        "B",
        "D"
      ]
    },
    {
      "type": "right_angle",
      "at": "H",
      "between": [
        "S",
        "B"
      ]
    },
    {
      "type": "measure",
      "name": "SA",
      "distance": [
        "S",
        "A"
      ]
    },
    {
      "type": "measure",
      "name": "angle_SA_base",
      "angle": [
        "S",
        "A",
        "A",
        "B",
        "C"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "A": [
      0.0,
      0.0,
      0.0
    ],
    "B": [
      4.0,
      0.0,
      0.0
    ],
    "C": [
      4.0,
      4.0,
      0.0
    ],
    "D": [
      0.0,
      4.0,
      0.0
    ],
    "S": [
      2.0,
      2.0,
      5.0
    ],
    "H": [
      2.0,
      2.0,
      0.0
    ]
  },
  "solids": {
    "P": {
      "kind": "pyramid",
      "vertices": 5,
      "edges": 8,
      "faces": 5,
      "volume": 26.666667,
      "surface_area": 59.081318,
      "edge_lengths": {
        "DC": 4.0,
        "CB": 4.0,
        "BA": 4.0,
        "AD": 4.0,
        "BS": 5.744563,
        "SA": 5.744563,
        "CS": 5.744563,
        "DS": 5.744563
      },
      "base_area": 16.0,
      "height": 5.0
    }
  },
  "segments": {
    "SH": 5.0,
    "AC": 5.656854,
    "BD": 5.656854
  },
  "measures": {
    "SA": {
      "value": 5.744563,
      "exact": "sqrt(33)"
    },
    "angle_SA_base": {
      "value": 60.503792
    }
  }
}
```

</details>

## Sphere

![geometry3d / sphere](sphere.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "view": {
      "projection": "orthographic",
      "azimuth": 30,
      "elevation": 20
    }
  },
  "steps": [
    {
      "type": "sphere",
      "id": "ball",
      "radius": 3,
      "style": {
        "fill": "gray!25"
      }
    },
    {
      "type": "point",
      "id": "P",
      "at": [
        0,
        0,
        1.5
      ],
      "label": ""
    },
    {
      "type": "point",
      "id": "Q",
      "at": [
        1,
        0,
        1.5
      ],
      "label": ""
    },
    {
      "type": "point",
      "id": "R",
      "at": [
        0,
        1,
        1.5
      ],
      "label": ""
    },
    {
      "type": "section",
      "id": "cap",
      "solid": "ball",
      "plane": [
        "P",
        "Q",
        "R"
      ],
      "fill": "red"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "O": [
      0.0,
      0.0,
      0.0
    ],
    "A": [
      3.0,
      0.0,
      0.0
    ],
    "P": [
      0.0,
      0.0,
      1.5
    ],
    "Q": [
      1.0,
      0.0,
      1.5
    ],
    "R": [
      0.0,
      1.0,
      1.5
    ]
  },
  "solids": {
    "ball": {
      "kind": "sphere",
      "radius": 3.0,
      "volume": 113.097336,
      "surface_area": 113.097336
    }
  },
  "sections": {
    "cap": {
      "shape": "circle",
      "center": [
        0.0,
        0.0,
        1.5
      ],
      "radius": 2.598076,
      "area": 21.20575,
      "distance_to_center": 1.5
    }
  }
}
```

</details>

## Tetrahedron

![geometry3d / tetrahedron](tetrahedron.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "view": {
      "projection": "orthographic",
      "azimuth": -25,
      "elevation": 18
    }
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        4,
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        2,
        3.4641,
        0
      ]
    },
    {
      "type": "pyramid",
      "id": "T",
      "base": [
        "A",
        "B",
        "C"
      ],
      "apex": "D",
      "apex_at": [
        2,
        1.1547,
        3.266
      ]
    },
    {
      "type": "centroid",
      "id": "G",
      "of": [
        "A",
        "B",
        "C"
      ]
    },
    {
      "type": "segment",
      "points": [
        "D",
        "G"
      ],
      "style": {
        "color": "red!80!black"
      }
    },
    {
      "type": "measure",
      "name": "height",
      "distance": [
        "D",
        "A",
        "B",
        "C"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "A": [
      0.0,
      0.0,
      0.0
    ],
    "B": [
      4.0,
      0.0,
      0.0
    ],
    "C": [
      2.0,
      3.4641,
      0.0
    ],
    "D": [
      2.0,
      1.1547,
      3.266
    ],
    "G": [
      2.0,
      1.1547,
      0.0
    ]
  },
  "solids": {
    "T": {
      "kind": "tetrahedron",
      "vertices": 4,
      "edges": 6,
      "faces": 4,
      "volume": 7.5425,
      "surface_area": 27.712882,
      "edge_lengths": {
        "CB": 3.999999,
        "BA": 4.0,
        "AC": 3.999999,
        "BD": 4.000011,
        "DA": 4.000011,
        "CD": 4.000011
      },
      "base_area": 6.9282,
      "height": 3.266
    }
  },
  "segments": {
    "DG": 3.266
  },
  "measures": {
    "height": {
      "value": 3.266
    }
  }
}
```

</details>

## Vectors

![geometry3d / vectors](vectors.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "view": {
      "projection": "orthographic",
      "azimuth": 35,
      "elevation": 20
    },
    "axes": {
      "unit_vectors": true,
      "length": [
        1,
        1,
        1
      ]
    },
    "scale": 1.5
  },
  "steps": [
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0,
        0
      ],
      "label": ""
    },
    {
      "type": "point",
      "id": "M",
      "at": [
        2,
        3,
        2.5
      ],
      "dot": true
    },
    {
      "type": "vector",
      "id": "u",
      "start": "O",
      "end": "M",
      "label": "\\vec{u}"
    },
    {
      "type": "point",
      "id": "m",
      "at": [
        2,
        3,
        0
      ],
      "label": "M'"
    },
    {
      "type": "segment",
      "points": [
        "M",
        "m"
      ],
      "style": {
        "line": "dashed",
        "thickness": "thin"
      }
    },
    {
      "type": "point",
      "id": "mx",
      "at": [
        2,
        0,
        0
      ],
      "label": ""
    },
    {
      "type": "point",
      "id": "my",
      "at": [
        0,
        3,
        0
      ],
      "label": ""
    },
    {
      "type": "segment",
      "points": [
        "mx",
        "m",
        "my"
      ],
      "style": {
        "line": "dashed",
        "thickness": "thin"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "O": [
      0.0,
      0.0,
      0.0
    ],
    "M": [
      2.0,
      3.0,
      2.5
    ],
    "m": [
      2.0,
      3.0,
      0.0
    ],
    "mx": [
      2.0,
      0.0,
      0.0
    ],
    "my": [
      0.0,
      3.0,
      0.0
    ]
  },
  "segments": {
    "Mm": 2.5,
    "mxm": 3.0,
    "mmy": 2.0
  },
  "vectors": {
    "u": {
      "components": [
        2.0,
        3.0,
        2.5
      ],
      "norm": 4.387482
    }
  }
}
```

</details>
