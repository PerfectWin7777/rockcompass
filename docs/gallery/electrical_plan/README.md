# electrical_plan

Electrical plan of a dwelling: lights, switches, sockets, board and detectors with their symbols on the plan of the rooms, dashed links from the switches to their lights, legend and counts. Places not given are found: switches at the doors, sockets spread.

[All the tools](../README.md) · [Guide of `electrical_plan`](../../../src/rockcompass/tools/electrical_plan/guide.md)

[Bedroom two way](#bedroom-two-way) · [Complete](#complete) · [Corridor three switches](#corridor-three-switches) · [Flat french](#flat-french) · [Plan to complete french](#plan-to-complete-french)

## Bedroom two way

![electrical_plan / bedroom_two_way](bedroom_two_way.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "width": 9,
  "rooms": [
    {
      "name": "Bedroom",
      "x0": 0,
      "y0": 0,
      "x1": 4,
      "y1": 3.5
    }
  ],
  "openings": [
    {
      "room": "Bedroom",
      "side": "south",
      "position": 0.4,
      "width": 0.8
    },
    {
      "room": "Bedroom",
      "side": "north",
      "position": 1.3,
      "width": 1.4,
      "type": "window"
    }
  ],
  "devices": [
    {
      "kind": "light",
      "room": "Bedroom"
    },
    {
      "kind": "two_way_switch",
      "room": "Bedroom",
      "side": "south",
      "position": 1.5
    },
    {
      "kind": "two_way_switch",
      "room": "Bedroom",
      "side": "east",
      "position": 2.2
    },
    {
      "kind": "socket",
      "room": "Bedroom",
      "side": "east",
      "position": 2.8,
      "circuit": "2"
    },
    {
      "kind": "socket",
      "room": "Bedroom",
      "side": "east",
      "position": 0.6,
      "circuit": "2"
    },
    {
      "kind": "double_socket",
      "room": "Bedroom",
      "side": "west",
      "position": 1.7,
      "circuit": "2"
    },
    {
      "kind": "data_socket",
      "room": "Bedroom",
      "side": "west",
      "position": 2.6
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "devices": {
    "light": 1,
    "two_way_switch": 2,
    "socket": 2,
    "double_socket": 1,
    "data_socket": 1
  },
  "by_room": {
    "Bedroom": {
      "light": 1,
      "two_way_switch": 2,
      "socket": 2,
      "double_socket": 1,
      "data_socket": 1
    }
  },
  "switches": {
    "S1": [
      "E1"
    ],
    "S2": [
      "E1"
    ]
  },
  "circuits": {
    "2": {
      "sockets": 3
    }
  },
  "note": "teaching diagram: places not checked against the standard (bathroom zones, heights, minimum number of sockets)"
}
```

</details>

## Complete

![electrical_plan / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Lights and sockets of a bedroom and its hall",
  "standard": "NF",
  "rooms": [
    {
      "name": "Bedroom",
      "x0": 0,
      "y0": 0,
      "x1": 4,
      "y1": 3.5,
      "lights": 1,
      "sockets": 3
    },
    {
      "name": "Hall",
      "x0": 4,
      "y0": 0,
      "x1": 6.5,
      "y1": 3.5,
      "lights": 1
    }
  ],
  "openings": [
    {
      "room": "Bedroom",
      "side": "east",
      "position": 1.2,
      "width": 0.8,
      "type": "door",
      "hinge": "left",
      "opens_inside": true
    },
    {
      "room": "Bedroom",
      "side": "west",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Hall",
      "side": "south",
      "position": 0.8,
      "width": 0.9,
      "type": "door"
    }
  ],
  "devices": [
    {
      "kind": "socket",
      "room": "Hall",
      "side": "north",
      "position": 1.2,
      "circuit": "2"
    }
  ],
  "exterior_wall": 0.2,
  "interior_wall": 0.1,
  "show_links": true,
  "show_references": true,
  "show_room_names": true,
  "dimensions": true,
  "legend": true,
  "statement": false,
  "width": 15,
  "language": "en",
  "style": {
    "walls": {
      "fill": "gray!70"
    },
    "floor_1": {
      "fill": "yellow!12"
    },
    "floor_2": {
      "fill": "blue!6"
    },
    "doors": {
      "color": "brown"
    },
    "windows": {
      "color": "blue!60!black"
    },
    "lights": {
      "color": "orange!90!black",
      "size": 1.1
    },
    "sockets": {
      "color": "blue!75!black"
    },
    "switch": {
      "color": "red!80!black"
    },
    "links": {
      "color": "red!60!black",
      "line": "dashed",
      "width": 0.7
    },
    "room_names": {
      "size": 10
    },
    "device_references": {
      "size": 8
    },
    "dimensions": {
      "color": "gray!80!black"
    },
    "legend": {
      "position": "right"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "devices": {
    "light": 2,
    "switch": 2,
    "socket": 4
  },
  "by_room": {
    "Bedroom": {
      "light": 1,
      "switch": 1,
      "socket": 3
    },
    "Hall": {
      "light": 1,
      "switch": 1,
      "socket": 1
    }
  },
  "switches": {
    "S1": [
      "E1"
    ],
    "S2": [
      "E2"
    ]
  },
  "circuits": {
    "2": {
      "sockets": 1
    }
  },
  "note": "teaching diagram: places not checked against the standard (bathroom zones, heights, minimum number of sockets)"
}
```

</details>

## Corridor three switches

![electrical_plan / corridor_three_switches](corridor_three_switches.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "width": 14,
  "rooms": [
    {
      "name": "Corridor",
      "x0": 0,
      "y0": 0,
      "x1": 8,
      "y1": 1.8
    }
  ],
  "openings": [
    {
      "room": "Corridor",
      "side": "west",
      "position": 0.4,
      "width": 0.9
    },
    {
      "room": "Corridor",
      "side": "east",
      "position": 0.4,
      "width": 0.9
    },
    {
      "room": "Corridor",
      "side": "north",
      "position": 3.6,
      "width": 0.8,
      "opens_inside": false
    }
  ],
  "devices": [
    {
      "kind": "light",
      "room": "Corridor",
      "count": 2
    },
    {
      "kind": "two_way_switch",
      "room": "Corridor",
      "side": "south",
      "position": 0.8
    },
    {
      "kind": "intermediate_switch",
      "room": "Corridor",
      "side": "south",
      "position": 4
    },
    {
      "kind": "two_way_switch",
      "room": "Corridor",
      "side": "south",
      "position": 7.2
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "devices": {
    "light": 2,
    "two_way_switch": 2,
    "intermediate_switch": 1
  },
  "by_room": {
    "Corridor": {
      "light": 2,
      "two_way_switch": 2,
      "intermediate_switch": 1
    }
  },
  "switches": {
    "S1": [
      "E1",
      "E2"
    ],
    "S2": [
      "E1",
      "E2"
    ],
    "S3": [
      "E1",
      "E2"
    ]
  },
  "note": "teaching diagram: places not checked against the standard (bathroom zones, heights, minimum number of sockets)"
}
```

</details>

## Flat french

![electrical_plan / flat_french](flat_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "width": 16,
  "rooms": [
    {
      "name": "Séjour",
      "x0": 0,
      "y0": 0,
      "x1": 5,
      "y1": 4.2,
      "lights": 2,
      "sockets": 5,
      "switch": "double_switch"
    },
    {
      "name": "Cuisine",
      "x0": 5,
      "y0": 0,
      "x1": 8,
      "y1": 2.5,
      "lights": 1,
      "sockets": 4
    },
    {
      "name": "Douche",
      "x0": 5,
      "y0": 2.5,
      "x1": 8,
      "y1": 4.2,
      "lights": 1
    },
    {
      "name": "Chambre",
      "x0": 0,
      "y0": 4.2,
      "x1": 3.6,
      "y1": 7.5,
      "lights": 1,
      "sockets": 3,
      "switch": "two_way_switch"
    },
    {
      "name": "Chambre 2",
      "x0": 3.6,
      "y0": 4.2,
      "x1": 8,
      "y1": 7.5,
      "lights": 1,
      "sockets": 3
    }
  ],
  "openings": [
    {
      "room": "Séjour",
      "side": "south",
      "position": 2.0,
      "width": 0.9
    },
    {
      "room": "Séjour",
      "side": "west",
      "position": 1.2,
      "width": 1.6,
      "type": "window"
    },
    {
      "room": "Séjour",
      "side": "east",
      "position": 0.8,
      "width": 0.8
    },
    {
      "room": "Séjour",
      "side": "north",
      "position": 1.2,
      "width": 0.8,
      "opens_inside": false
    },
    {
      "room": "Séjour",
      "side": "north",
      "position": 3.9,
      "width": 0.8,
      "opens_inside": false
    },
    {
      "room": "Douche",
      "side": "west",
      "position": 0.4,
      "width": 0.7,
      "opens_inside": true
    },
    {
      "room": "Chambre",
      "side": "north",
      "position": 1.0,
      "width": 1.4,
      "type": "window"
    },
    {
      "room": "Cuisine",
      "side": "east",
      "position": 0.7,
      "width": 1.0,
      "type": "window"
    },
    {
      "room": "Chambre 2",
      "side": "east",
      "position": 1.2,
      "width": 1.2,
      "type": "window"
    }
  ],
  "devices": [
    {
      "kind": "board",
      "room": "Séjour"
    },
    {
      "kind": "smoke_detector",
      "room": "Séjour"
    },
    {
      "kind": "cooker_socket",
      "room": "Cuisine"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "devices": {
    "light": 6,
    "double_switch": 1,
    "socket": 15,
    "switch": 3,
    "two_way_switch": 2,
    "board": 1,
    "smoke_detector": 1,
    "cooker_socket": 1
  },
  "by_room": {
    "Séjour": {
      "light": 2,
      "double_switch": 1,
      "socket": 5,
      "board": 1,
      "smoke_detector": 1
    },
    "Cuisine": {
      "light": 1,
      "switch": 1,
      "socket": 4,
      "cooker_socket": 1
    },
    "Douche": {
      "light": 1,
      "switch": 1
    },
    "Chambre": {
      "light": 1,
      "two_way_switch": 2,
      "socket": 3
    },
    "Chambre 2": {
      "light": 1,
      "switch": 1,
      "socket": 3
    }
  },
  "switches": {
    "S1": [
      "E1",
      "E2"
    ],
    "S2": [
      "E3"
    ],
    "S3": [
      "E4"
    ],
    "S4": [
      "E5"
    ],
    "S5": [
      "E5"
    ],
    "S6": [
      "E6"
    ]
  },
  "note": "teaching diagram: places not checked against the standard (bathroom zones, heights, minimum number of sockets)"
}
```

</details>

## Plan to complete french

![electrical_plan / plan_to_complete_french](plan_to_complete_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "width": 10,
  "dimensions": true,
  "rooms": [
    {
      "name": "Chambre",
      "x0": 0,
      "y0": 0,
      "x1": 4,
      "y1": 3
    },
    {
      "name": "Entrée",
      "x0": 4,
      "y0": 0,
      "x1": 6,
      "y1": 3
    }
  ],
  "openings": [
    {
      "room": "Chambre",
      "side": "east",
      "position": 1.0,
      "width": 0.8
    },
    {
      "room": "Entrée",
      "side": "south",
      "position": 0.5,
      "width": 0.9
    }
  ],
  "legend": [
    "light",
    "switch",
    "two_way_switch",
    "socket",
    "board"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "devices": {},
  "by_room": {
    "Chambre": {},
    "Entrée": {}
  },
  "switches": {},
  "note": "teaching diagram: places not checked against the standard (bathroom zones, heights, minimum number of sockets)"
}
```

</details>
