# stereonet

Schmidt and Wulff nets: planes as great circles and poles, lines, intersections and angles, mean orientation with Fisher statistics, girdle and fold axis, density contours.

[All the tools](../README.md) · [Guide of `stereonet`](../../../src/rockcompass/tools/stereonet/guide.md)

[Complete](#complete) · [Faults intersections](#faults-intersections) · [Faults statement](#faults-statement) · [Fold pi diagram](#fold-pi-diagram) · [Joint sets contours](#joint-sets-contours) · [Lineation mean cone](#lineation-mean-cone)

## Complete

![stereonet / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Bedding and two faults",
  "net": "schmidt",
  "hemisphere": "lower",
  "notation": "dip_direction/dip",
  "planes": [
    {
      "dip_direction": 120,
      "dip": 30,
      "label": "S0"
    },
    {
      "dip_direction": 240,
      "dip": 60,
      "label": "F1"
    },
    {
      "dip_direction": 10,
      "dip": 75,
      "label": "F2",
      "draw": "both"
    }
  ],
  "lines": [
    {
      "trend": 300,
      "plunge": 20,
      "label": "L1"
    }
  ],
  "plane_style": "great_circle",
  "intersections": true,
  "statement": false,
  "grid_step": 10,
  "radius": 4.5,
  "show": {
    "grid": true,
    "labels": true,
    "ticks": true,
    "azimuths": false,
    "table": true,
    "legend": true,
    "center": true
  },
  "style": {
    "S_0": {
      "color": "green!50!black",
      "width": 2
    },
    "F_1": {
      "color": "red!80!black",
      "width": 1.6
    },
    "F_2": {
      "color": "orange!90!black",
      "width": 1.6,
      "line": "dashed"
    },
    "intersections": {
      "color": "black",
      "size": 1.3
    },
    "L_1": {
      "color": "blue",
      "size": 1.4
    },
    "grid": {
      "color": "gray!30"
    },
    "outer_circle": {
      "width": 1.6
    },
    "north": {
      "bold": true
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
  "net": "Schmidt (equal-area)",
  "hemisphere": "lower",
  "notation": "dip_direction/dip",
  "planes": [
    {
      "label": "S0",
      "dip_direction": 120.0,
      "dip": 30.0,
      "strike_rhr": 30.0,
      "pole_trend": 300.0,
      "pole_plunge": 60.0
    },
    {
      "label": "F1",
      "dip_direction": 240.0,
      "dip": 60.0,
      "strike_rhr": 150.0,
      "pole_trend": 60.0,
      "pole_plunge": 30.0
    },
    {
      "label": "F2",
      "dip_direction": 10.0,
      "dip": 75.0,
      "strike_rhr": 280.0,
      "pole_trend": 190.0,
      "pole_plunge": 15.0
    }
  ],
  "lines": [
    {
      "label": "L1",
      "trend": 300.0,
      "plunge": 20.0
    }
  ],
  "intersections": [
    {
      "name": "I1",
      "planes": [
        "S0",
        "F1"
      ],
      "trend": 163.9,
      "plunge": 22.6,
      "angle_between_planes": 77.5,
      "parallel": false
    },
    {
      "name": "I2",
      "planes": [
        "S0",
        "F2"
      ],
      "trend": 92.1,
      "plunge": 27.0,
      "angle_between_planes": 86.6,
      "parallel": false
    },
    {
      "name": "I3",
      "planes": [
        "F1",
        "F2"
      ],
      "trend": 295.3,
      "plunge": 44.6,
      "angle_between_planes": 65.9,
      "parallel": false
    }
  ]
}
```

</details>

## Faults intersections

![stereonet / faults_intersections](faults_intersections.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Bedding and two faults",
  "planes": [
    {
      "orientation": "120/30",
      "label": "S0"
    },
    {
      "orientation": "240/60",
      "label": "F1"
    },
    {
      "orientation": "010/75",
      "label": "F2",
      "draw": "both"
    }
  ],
  "lines": [
    {
      "orientation": "300/20",
      "label": "L1"
    }
  ],
  "intersections": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "net": "Schmidt (equal-area)",
  "hemisphere": "lower",
  "notation": "dip_direction/dip",
  "planes": [
    {
      "label": "S0",
      "dip_direction": 120.0,
      "dip": 30.0,
      "strike_rhr": 30.0,
      "pole_trend": 300.0,
      "pole_plunge": 60.0
    },
    {
      "label": "F1",
      "dip_direction": 240.0,
      "dip": 60.0,
      "strike_rhr": 150.0,
      "pole_trend": 60.0,
      "pole_plunge": 30.0
    },
    {
      "label": "F2",
      "dip_direction": 10.0,
      "dip": 75.0,
      "strike_rhr": 280.0,
      "pole_trend": 190.0,
      "pole_plunge": 15.0
    }
  ],
  "lines": [
    {
      "label": "L1",
      "trend": 300.0,
      "plunge": 20.0
    }
  ],
  "intersections": [
    {
      "name": "I1",
      "planes": [
        "S0",
        "F1"
      ],
      "trend": 163.9,
      "plunge": 22.6,
      "angle_between_planes": 77.5,
      "parallel": false
    },
    {
      "name": "I2",
      "planes": [
        "S0",
        "F2"
      ],
      "trend": 92.1,
      "plunge": 27.0,
      "angle_between_planes": 86.6,
      "parallel": false
    },
    {
      "name": "I3",
      "planes": [
        "F1",
        "F2"
      ],
      "trend": 295.3,
      "plunge": 44.6,
      "angle_between_planes": 65.9,
      "parallel": false
    }
  ]
}
```

</details>

## Faults statement

![stereonet / faults_statement](faults_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: plot the planes and find their intersections",
  "planes": [
    {
      "orientation": "120/30",
      "label": "S0"
    },
    {
      "orientation": "240/60",
      "label": "F1"
    },
    {
      "orientation": "010/75",
      "label": "F2",
      "draw": "both"
    }
  ],
  "lines": [
    {
      "orientation": "300/20",
      "label": "L1"
    }
  ],
  "intersections": true,
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "net": "Schmidt (equal-area)",
  "hemisphere": "lower",
  "notation": "dip_direction/dip",
  "planes": [
    {
      "label": "S0",
      "dip_direction": 120.0,
      "dip": 30.0,
      "strike_rhr": 30.0,
      "pole_trend": 300.0,
      "pole_plunge": 60.0
    },
    {
      "label": "F1",
      "dip_direction": 240.0,
      "dip": 60.0,
      "strike_rhr": 150.0,
      "pole_trend": 60.0,
      "pole_plunge": 30.0
    },
    {
      "label": "F2",
      "dip_direction": 10.0,
      "dip": 75.0,
      "strike_rhr": 280.0,
      "pole_trend": 190.0,
      "pole_plunge": 15.0
    }
  ],
  "lines": [
    {
      "label": "L1",
      "trend": 300.0,
      "plunge": 20.0
    }
  ],
  "intersections": [
    {
      "name": "I1",
      "planes": [
        "S0",
        "F1"
      ],
      "trend": 163.9,
      "plunge": 22.6,
      "angle_between_planes": 77.5,
      "parallel": false
    },
    {
      "name": "I2",
      "planes": [
        "S0",
        "F2"
      ],
      "trend": 92.1,
      "plunge": 27.0,
      "angle_between_planes": 86.6,
      "parallel": false
    },
    {
      "name": "I3",
      "planes": [
        "F1",
        "F2"
      ],
      "trend": 295.3,
      "plunge": 44.6,
      "angle_between_planes": 65.9,
      "parallel": false
    }
  ]
}
```

</details>

## Fold pi diagram

![stereonet / fold_pi_diagram](fold_pi_diagram.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Bedding around a fold: pi diagram",
  "datasets": [
    {
      "label": "Bedding S0",
      "values": [
        "118/24",
        "111/15",
        "304/34",
        "287/23",
        "123/27",
        "114/67",
        "302/60",
        "295/29",
        "296/15",
        "292/21",
        "307/27",
        "300/52",
        "111/61",
        "126/36",
        "301/24",
        "298/13",
        "299/41",
        "116/50",
        "114/35",
        "294/21",
        "296/55",
        "116/29",
        "301/52",
        "289/24",
        "298/66",
        "301/52",
        "307/54",
        "301/68",
        "119/62",
        "125/37",
        "119/25",
        "121/13",
        "310/32",
        "120/36",
        "122/35",
        "122/54",
        "294/46",
        "297/12",
        "297/56",
        "296/22",
        "122/35",
        "308/49",
        "301/60",
        "122/25",
        "303/56",
        "297/13",
        "311/44",
        "117/62",
        "103/40",
        "128/44",
        "304/30",
        "109/59",
        "296/49",
        "307/40",
        "136/68",
        "305/18",
        "128/50",
        "291/38",
        "300/55",
        "121/65"
      ],
      "contours": true,
      "girdle": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "net": "Schmidt (equal-area)",
  "hemisphere": "lower",
  "notation": "dip_direction/dip",
  "datasets": [
    {
      "label": "Bedding S0",
      "kind": "planes",
      "n": 60,
      "mean_pole": {
        "trend": 122.6,
        "plunge": 83.7
      },
      "mean_plane": {
        "dip_direction": 302.6,
        "dip": 6.3
      },
      "resultant_length": 44.271,
      "fisher_kappa": 3.75,
      "alpha95": 11.0,
      "eigenvalues": [
        0.595,
        0.4,
        0.005
      ],
      "shape_K": 0.09,
      "girdle_plane": {
        "dip_direction": 210.0,
        "dip": 89.8
      },
      "girdle_axis": {
        "trend": 30.0,
        "plunge": 0.2
      },
      "contours": {
        "method": "exponential Kamb (Vollmer 1995)",
        "k": 15.33,
        "unit": "multiples of a uniform distribution (% per 1 % area)",
        "levels": [
          1.0,
          2.0,
          3.0,
          4.0,
          5.0
        ],
        "max_density": 5.16,
        "max_at": {
          "trend": 120.5,
          "plunge": 48.3
        }
      }
    }
  ]
}
```

</details>

## Joint sets contours

![stereonet / joint_sets_contours](joint_sets_contours.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Two joint sets in a granite",
  "datasets": [
    {
      "label": "Joints",
      "values": [
        "101/82",
        "117/77",
        "101/80",
        "113/87",
        "101/72",
        "115/83",
        "121/86",
        "109/78",
        "128/78",
        "105/73",
        "111/81",
        "108/80",
        "112/84",
        "118/81",
        "097/84",
        "100/79",
        "100/80",
        "105/81",
        "133/80",
        "116/72",
        "108/84",
        "109/82",
        "111/74",
        "114/75",
        "123/77",
        "115/80",
        "117/76",
        "117/79",
        "119/84",
        "111/75",
        "115/83",
        "121/78",
        "114/83",
        "112/81",
        "111/76",
        "103/78",
        "114/89",
        "117/86",
        "115/84",
        "111/85",
        "122/78",
        "105/90",
        "112/86",
        "116/73",
        "127/90",
        "212/61",
        "211/48",
        "209/58",
        "220/61",
        "211/66",
        "203/61",
        "220/53",
        "194/48",
        "212/59",
        "224/47",
        "210/60",
        "209/36",
        "217/73",
        "219/48",
        "206/57",
        "232/60",
        "211/67",
        "209/70",
        "204/51",
        "216/66",
        "216/57",
        "194/49",
        "205/51",
        "215/52",
        "217/56",
        "207/56",
        "214/62",
        "206/53",
        "198/68",
        "223/54"
      ],
      "contours": true,
      "color": "purple"
    }
  ],
  "planes": [
    {
      "orientation": "110/80",
      "label": "J1",
      "color": "black"
    },
    {
      "orientation": "210/55",
      "label": "J2",
      "color": "black"
    }
  ],
  "intersections": true,
  "show": {
    "azimuths": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "net": "Schmidt (equal-area)",
  "hemisphere": "lower",
  "notation": "dip_direction/dip",
  "planes": [
    {
      "label": "J1",
      "dip_direction": 110.0,
      "dip": 80.0,
      "strike_rhr": 20.0,
      "pole_trend": 290.0,
      "pole_plunge": 10.0
    },
    {
      "label": "J2",
      "dip_direction": 210.0,
      "dip": 55.0,
      "strike_rhr": 120.0,
      "pole_trend": 30.0,
      "pole_plunge": 35.0
    }
  ],
  "intersections": [
    {
      "name": "I1",
      "planes": [
        "J1",
        "J2"
      ],
      "trend": 186.6,
      "plunge": 52.7,
      "angle_between_planes": 87.7,
      "parallel": false
    }
  ],
  "datasets": [
    {
      "label": "Joints",
      "kind": "planes",
      "n": 75,
      "mean_pole": {
        "trend": 96.9,
        "plunge": 0.4
      },
      "mean_plane": {
        "dip_direction": 276.9,
        "dip": 89.6
      },
      "resultant_length": 49.875,
      "fisher_kappa": 2.95,
      "alpha95": 11.7,
      "eigenvalues": [
        0.593,
        0.393,
        0.014
      ],
      "shape_K": 0.12,
      "girdle_plane": {
        "dip_direction": 8.6,
        "dip": 35.0
      },
      "girdle_axis": {
        "trend": 188.6,
        "plunge": 55.0
      },
      "contours": {
        "method": "exponential Kamb (Vollmer 1995)",
        "k": 18.67,
        "unit": "multiples of a uniform distribution (% per 1 % area)",
        "levels": [
          2.0,
          4.0,
          6.0,
          8.0
        ],
        "max_density": 9.16,
        "max_at": {
          "trend": 293.0,
          "plunge": 9.5
        }
      }
    }
  ]
}
```

</details>

## Lineation mean cone

![stereonet / lineation_mean_cone](lineation_mean_cone.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Stretching lineation on a Wulff net",
  "net": "wulff",
  "planes": [
    {
      "orientation": "N30W/60NE",
      "label": "S1"
    }
  ],
  "datasets": [
    {
      "kind": "lines",
      "label": "Stretching lineation",
      "values": [
        "040/30",
        "035/25",
        "048/35",
        "030/28",
        "044/22",
        "052/31",
        "038/40",
        "041/27",
        "046/33",
        "036/30"
      ],
      "mean": true,
      "cone": true,
      "marker": "triangle",
      "color": "red"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "net": "Wulff (equal-angle)",
  "hemisphere": "lower",
  "notation": "dip_direction/dip",
  "planes": [
    {
      "label": "S1",
      "dip_direction": 60.0,
      "dip": 60.0,
      "strike_rhr": 330.0,
      "pole_trend": 240.0,
      "pole_plunge": 30.0
    }
  ],
  "datasets": [
    {
      "label": "Stretching lineation",
      "kind": "lines",
      "n": 10,
      "mean_line": {
        "trend": 40.9,
        "plunge": 30.2
      },
      "resultant_length": 9.919,
      "fisher_kappa": 111.17,
      "alpha95": 4.6,
      "eigenvalues": [
        0.984,
        0.01,
        0.006
      ],
      "shape_K": 10.05,
      "girdle_plane": {
        "dip_direction": 90.4,
        "dip": 41.9
      },
      "girdle_axis": {
        "trend": 270.4,
        "plunge": 48.1
      }
    }
  ]
}
```

</details>
