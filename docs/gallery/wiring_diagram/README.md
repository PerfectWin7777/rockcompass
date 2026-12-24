# wiring_diagram

Circuits of a dwelling: single, double and two-way switching, intermediate switches, impulse relay, timer, sockets; every conductor, a single line with the number of conductors, or the principle. The positions of the switches tell which lamps are on.

[All the tools](../README.md) · [Guide of `wiring_diagram`](../../../src/rockcompass/tools/wiring_diagram/guide.md)

[Complete](#complete) · [Double switch french](#double-switch-french) · [Four places principle](#four-places-principle) · [Impulse relay french](#impulse-relay-french) · [Impulse relay principle french](#impulse-relay-principle-french) · [Single switch](#single-switch) · [Sockets french](#sockets-french) · [Sockets single line](#sockets-single-line) · [Three places](#three-places) · [Two way french](#two-way-french) · [Two way lit](#two-way-lit) · [Two way principle french](#two-way-principle-french) · [Two way single line french](#two-way-single-line-french)

## Complete

![wiring_diagram / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "One lamp from two places",
  "circuit": "two_way",
  "view": "multi_line",
  "state": [
    1,
    1
  ],
  "lamps": 1,
  "standard": "NF",
  "rating": 16,
  "section": 1.5,
  "lamp_power": "60 W",
  "voltage": "230 V",
  "orientation": "horizontal",
  "mirror": false,
  "earth": true,
  "show_ratings": true,
  "show_names": true,
  "show_conductors": true,
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 15,
  "language": "en",
  "style": {
    "live": {
      "color": "brown",
      "label": "L"
    },
    "neutral": {
      "color": "blue!75!black"
    },
    "earth": {
      "color": "green!60!black",
      "second_color": "yellow"
    },
    "travellers": {
      "color": "orange!90!black"
    },
    "switched_live": {
      "color": "violet"
    },
    "energised": {
      "width": 2
    },
    "lit_lamp": {
      "fill": "yellow!70"
    },
    "device_frames": {
      "color": "gray",
      "line": "dashed"
    },
    "contacts": {
      "width": 1.4
    },
    "terminals": {
      "size": 1.1,
      "fill": "white"
    },
    "S1": {
      "label": "S1"
    },
    "device_references": {
      "bold": true,
      "size": 9
    },
    "device_names": {
      "italic": true
    },
    "ratings": {
      "color": "red!80!black"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "circuit": "two_way",
  "devices": {
    "S1": "two_way_switch",
    "S2": "two_way_switch",
    "E1": "lamp"
  },
  "standard": "NF C 15-100, table 10-1F",
  "breaker_A": 16.0,
  "section_mm2": 1.5,
  "conductors_at_each_device": {
    "S1": 3,
    "S2": 3,
    "E1": 3
  },
  "truth_table": {
    "positions_of": [
      "S1",
      "S2"
    ],
    "on": [
      {
        "positions": [
          0,
          0
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          0,
          1
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          1
        ],
        "lamps_on": [
          "E1"
        ]
      }
    ]
  },
  "on": [
    "E1"
  ],
  "current_A": 0.2609,
  "power_W": 60.0,
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Double switch french

![wiring_diagram / double_switch_french](double_switch_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "circuit": "double_switch",
  "lamps": [
    1,
    2
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "circuit": "double_switch",
  "devices": {
    "S1": "double_switch",
    "E1": "lamp",
    "E2": "lamp",
    "E3": "lamp"
  },
  "standard": "NF C 15-100, table 10-1F",
  "breaker_A": 16,
  "section_mm2": 1.5,
  "conductors_at_each_device": {
    "S1": 3,
    "E1": 3,
    "E2": 3,
    "E3": 3
  },
  "truth_table": {
    "positions_of": [
      "S1 left",
      "S1 right"
    ],
    "on": [
      {
        "positions": [
          0,
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          0,
          1
        ],
        "lamps_on": [
          "E2",
          "E3"
        ]
      },
      {
        "positions": [
          1,
          0
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          1,
          1
        ],
        "lamps_on": [
          "E1",
          "E2",
          "E3"
        ]
      }
    ]
  },
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Four places principle

![wiring_diagram / four_places_principle](four_places_principle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "circuit": "intermediate",
  "switches": 4,
  "view": "developed",
  "state": [
    0,
    1,
    0,
    1
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "circuit": "intermediate",
  "devices": {
    "S1": "two_way_switch",
    "S2": "intermediate_switch",
    "S3": "intermediate_switch",
    "S4": "two_way_switch",
    "E1": "lamp"
  },
  "standard": "NF C 15-100, table 10-1F",
  "breaker_A": 16,
  "section_mm2": 1.5,
  "conductors_at_each_device": {
    "S1": 3,
    "S2": 4,
    "S3": 4,
    "S4": 3,
    "E1": 3
  },
  "truth_table": {
    "positions_of": [
      "S1",
      "S2",
      "S3",
      "S4"
    ],
    "on": [
      {
        "positions": [
          0,
          0,
          0,
          0
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          0,
          0,
          0,
          1
        ],
        "lamps_on": []
      },
      {
        "positions": [
          0,
          0,
          1,
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          0,
          0,
          1,
          1
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          0,
          1,
          0,
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          0,
          1,
          0,
          1
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          0,
          1,
          1,
          0
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          0,
          1,
          1,
          1
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          0,
          0,
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          0,
          0,
          1
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          1,
          0,
          1,
          0
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          1,
          0,
          1,
          1
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          1,
          0,
          0
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          1,
          1,
          0,
          1
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          1,
          1,
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          1,
          1,
          1
        ],
        "lamps_on": [
          "E1"
        ]
      }
    ]
  },
  "on": [
    "E1"
  ],
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Impulse relay french

![wiring_diagram / impulse_relay_french](impulse_relay_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "circuit": "impulse_relay",
  "switches": 3,
  "width": 17
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "circuit": "impulse_relay",
  "devices": {
    "K1": "relay",
    "S1": "push_button",
    "S2": "push_button",
    "S3": "push_button",
    "E1": "lamp"
  },
  "standard": "NF C 15-100, table 10-1F",
  "breaker_A": 16,
  "section_mm2": 1.5,
  "conductors_at_each_device": {
    "K1": 4,
    "S1": 2,
    "S2": 2,
    "S3": 2,
    "E1": 3
  },
  "truth_table": {
    "positions_of": [
      "K1"
    ],
    "on": [
      {
        "positions": [
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1
        ],
        "lamps_on": [
          "E1"
        ]
      }
    ]
  },
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Impulse relay principle french

![wiring_diagram / impulse_relay_principle_french](impulse_relay_principle_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "circuit": "impulse_relay",
  "switches": 3,
  "view": "developed"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "circuit": "impulse_relay",
  "devices": {
    "K1": "relay",
    "S1": "push_button",
    "S2": "push_button",
    "S3": "push_button",
    "E1": "lamp"
  },
  "standard": "NF C 15-100, table 10-1F",
  "breaker_A": 16,
  "section_mm2": 1.5,
  "conductors_at_each_device": {
    "K1": 4,
    "S1": 2,
    "S2": 2,
    "S3": 2,
    "E1": 3
  },
  "truth_table": {
    "positions_of": [
      "K1"
    ],
    "on": [
      {
        "positions": [
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1
        ],
        "lamps_on": [
          "E1"
        ]
      }
    ]
  },
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Single switch

![wiring_diagram / single_switch](single_switch.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "circuit": "single_switch"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "circuit": "single_switch",
  "devices": {
    "S1": "switch",
    "E1": "lamp"
  },
  "standard": "NF C 15-100, table 10-1F",
  "breaker_A": 16,
  "section_mm2": 1.5,
  "conductors_at_each_device": {
    "S1": 2,
    "E1": 3
  },
  "truth_table": {
    "positions_of": [
      "S1"
    ],
    "on": [
      {
        "positions": [
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1
        ],
        "lamps_on": [
          "E1"
        ]
      }
    ]
  },
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Sockets french

![wiring_diagram / sockets_french](sockets_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "circuit": "sockets",
  "sockets": 5
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "circuit": "sockets",
  "devices": {
    "X1": "socket",
    "X2": "socket",
    "X3": "socket",
    "X4": "socket",
    "X5": "socket"
  },
  "standard": "NF C 15-100, table 10-1F",
  "breaker_A": 20,
  "section_mm2": 2.5,
  "conductors_at_each_device": {
    "X1": 3,
    "X2": 3,
    "X3": 3,
    "X4": 3,
    "X5": 3
  },
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Sockets single line

![wiring_diagram / sockets_single_line](sockets_single_line.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "circuit": "sockets",
  "sockets": 5,
  "view": "single_line",
  "standard": "BS"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "circuit": "sockets",
  "devices": {
    "X1": "socket",
    "X2": "socket",
    "X3": "socket",
    "X4": "socket",
    "X5": "socket"
  },
  "standard": "BS 7671, usual domestic circuits",
  "breaker_A": 20,
  "section_mm2": 2.5,
  "conductors_at_each_device": {
    "X1": 3,
    "X2": 3,
    "X3": 3,
    "X4": 3,
    "X5": 3
  },
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Three places

![wiring_diagram / three_places](three_places.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "circuit": "intermediate",
  "switches": 3,
  "width": 16
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "circuit": "intermediate",
  "devices": {
    "S1": "two_way_switch",
    "S2": "intermediate_switch",
    "S3": "two_way_switch",
    "E1": "lamp"
  },
  "standard": "NF C 15-100, table 10-1F",
  "breaker_A": 16,
  "section_mm2": 1.5,
  "conductors_at_each_device": {
    "S1": 3,
    "S2": 4,
    "S3": 3,
    "E1": 3
  },
  "truth_table": {
    "positions_of": [
      "S1",
      "S2",
      "S3"
    ],
    "on": [
      {
        "positions": [
          0,
          0,
          0
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          0,
          0,
          1
        ],
        "lamps_on": []
      },
      {
        "positions": [
          0,
          1,
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          0,
          1,
          1
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          1,
          0,
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          0,
          1
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          1,
          1,
          0
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          1,
          1,
          1
        ],
        "lamps_on": []
      }
    ]
  },
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Two way french

![wiring_diagram / two_way_french](two_way_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "circuit": "two_way"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "circuit": "two_way",
  "devices": {
    "S1": "two_way_switch",
    "S2": "two_way_switch",
    "E1": "lamp"
  },
  "standard": "NF C 15-100, table 10-1F",
  "breaker_A": 16,
  "section_mm2": 1.5,
  "conductors_at_each_device": {
    "S1": 3,
    "S2": 3,
    "E1": 3
  },
  "truth_table": {
    "positions_of": [
      "S1",
      "S2"
    ],
    "on": [
      {
        "positions": [
          0,
          0
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          0,
          1
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          1
        ],
        "lamps_on": [
          "E1"
        ]
      }
    ]
  },
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Two way lit

![wiring_diagram / two_way_lit](two_way_lit.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "circuit": "two_way",
  "state": [
    1,
    1
  ],
  "standard": "BS"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "circuit": "two_way",
  "devices": {
    "S1": "two_way_switch",
    "S2": "two_way_switch",
    "E1": "lamp"
  },
  "standard": "BS 7671, usual domestic circuits",
  "breaker_A": 6,
  "section_mm2": 1.5,
  "conductors_at_each_device": {
    "S1": 3,
    "S2": 3,
    "E1": 3
  },
  "truth_table": {
    "positions_of": [
      "S1",
      "S2"
    ],
    "on": [
      {
        "positions": [
          0,
          0
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          0,
          1
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          1
        ],
        "lamps_on": [
          "E1"
        ]
      }
    ]
  },
  "on": [
    "E1"
  ],
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Two way principle french

![wiring_diagram / two_way_principle_french](two_way_principle_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "circuit": "two_way",
  "view": "developed"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "circuit": "two_way",
  "devices": {
    "S1": "two_way_switch",
    "S2": "two_way_switch",
    "E1": "lamp"
  },
  "standard": "NF C 15-100, table 10-1F",
  "breaker_A": 16,
  "section_mm2": 1.5,
  "conductors_at_each_device": {
    "S1": 3,
    "S2": 3,
    "E1": 3
  },
  "truth_table": {
    "positions_of": [
      "S1",
      "S2"
    ],
    "on": [
      {
        "positions": [
          0,
          0
        ],
        "lamps_on": [
          "E1"
        ]
      },
      {
        "positions": [
          0,
          1
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          1
        ],
        "lamps_on": [
          "E1"
        ]
      }
    ]
  },
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Two way single line french

![wiring_diagram / two_way_single_line_french](two_way_single_line_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "circuit": "two_way",
  "view": "single_line",
  "lamps": 2
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "circuit": "two_way",
  "devices": {
    "S1": "two_way_switch",
    "S2": "two_way_switch",
    "E1": "lamp",
    "E2": "lamp"
  },
  "standard": "NF C 15-100, table 10-1F",
  "breaker_A": 16,
  "section_mm2": 1.5,
  "conductors_at_each_device": {
    "S1": 3,
    "S2": 3,
    "E1": 3,
    "E2": 3
  },
  "truth_table": {
    "positions_of": [
      "S1",
      "S2"
    ],
    "on": [
      {
        "positions": [
          0,
          0
        ],
        "lamps_on": [
          "E1",
          "E2"
        ]
      },
      {
        "positions": [
          0,
          1
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          0
        ],
        "lamps_on": []
      },
      {
        "positions": [
          1,
          1
        ],
        "lamps_on": [
          "E1",
          "E2"
        ]
      }
    ]
  },
  "note": "teaching diagram: not a document of conformity"
}
```

</details>
