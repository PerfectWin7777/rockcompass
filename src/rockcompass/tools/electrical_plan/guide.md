# `electrical_plan`: the installation on the plan

Draws the installation on the plan of a dwelling: lights, switches, sockets, board
and detectors with their symbols, dashed links from the switches to their lights,
a legend and the counts. Rooms and openings are those of `building_plan`. Places
that are not given are found: switches beside the doors, lights in the middle,
sockets spread along the walls.

## Specification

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

A number can also be a text with its unit: `"16 A"`, `"2,5 mm²"`, `"3 kW"`. It is
converted, and a unit of another kind is refused.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `title` | text |  | Title above the figure. |
| `statement` | true/false | `false` | Draw only the setup and the data, for an exercise. |
| `qualitative` | true/false | `false` | Symbols instead of numbers. |
| `results` | true/false | `false` | Write the main computed values under the figure. |
| `width` | number (≥ 6, ≤ 30) | `14.0` | Width of the plan, in cm. |
| `digits` | integer (≥ 2, ≤ 6) | `3` | Significant digits of the values written. |
| `language` | `en`, `fr` | `en` | Language of the words written by the tool. |
| `decimal_sign` | `.`, `,` |  | Decimal sign; a comma in French and a point in English when omitted. |
| `monochrome` | true/false | `false` | Black and grey only, for photocopies. |
| `grid` | true/false |  | Grid lines on the graphs, to read or to plot values. |
| `unknown` | list of text |  | Symbols whose value the reader has to find: ['d'] writes 'd = ?' instead of the value. Giving '?' as a value does it too. |
| `labels` | object |  | Other names for the symbols written by the tool: {'B': 'B_0', 'E_1': 'E_A'}. null hides a label. |
| `standard` | `NF`, `BS`, `none` | `NF` | Where the ratings, sections and limits come from: 'NF' (France, NF C 15-100), 'BS' (United Kingdom, BS 7671) or 'none' (only the values given). |
| `rooms` | list of object (`plan_room`) | **required** | Rectangular rooms: name, x0, y0, x1, y1 in m, y towards the top. |
| `openings` | list of object (`opening`) |  | Doors and windows: room, side, position, width, type. |
| `devices` | list of object (`device`) |  |  |
| `exterior_wall` | number (≥ 0.1, ≤ 0.6) | `0.2` |  |
| `interior_wall` | number (≥ 0.05, ≤ 0.4) | `0.12` |  |
| `show_links` | true/false | `true` | Dashed lines from the switches to their lights. |
| `show_references` | true/false | `true` | S1, E1, X1... beside the devices. |
| `show_room_names` | true/false | `true` |  |
| `legend` | true/false or list of `light`, `wall_light`, `switch`, `two_way_switch`, `double_switch`, `intermediate_switch`, `two_pole_switch`, `dimmer`, `push_button`, `socket`, `double_socket`, `cooker_socket`, `data_socket`, `television_socket`, `board`, `junction_box`, `smoke_detector`, `bell` | `true` | The symbols used and their names; or the list of the symbols to explain, for a plan to complete. |
| `dimensions` | true/false | `false` | Dimensions of the rooms, in m. |

`plan_room`: a room, and the quick way to equip it: how many lights and sockets.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `name` | text | **required** | Room name, unique: 'Living room', 'Bedroom 1'. |
| `x0` | number (≥ 0, ≤ 100) | **required** | x of the axis of the left (west) wall, m. |
| `y0` | number (≥ 0, ≤ 100) | **required** | y of the axis of the bottom (south) wall, m. |
| `x1` | number (> 0, ≤ 100) | **required** | x of the axis of the right (east) wall, m. |
| `y1` | number (> 0, ≤ 100) | **required** | y of the axis of the top (north) wall, m. |
| `lights` | integer (≥ 0, ≤ 6) | `0` | Ceiling lights, spread and controlled by a switch at the door. |
| `sockets` | integer (≥ 0, ≤ 12) | `0` | Sockets, spread along the walls. |
| `switch` | `light`, `wall_light`, `switch`, `two_way_switch`, `double_switch`, `intermediate_switch`, `two_pole_switch`, `dimmer`, `push_button`, `socket`, `double_socket`, `cooker_socket`, `data_socket`, `television_socket`, `board`, `junction_box`, `smoke_detector`, `bell` | `switch` | The switch of the lights; 'two_way_switch' draws two; null for none. |

`opening`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `room` | text | **required** | Name of the room whose side carries the opening. |
| `side` | `north`, `south`, `east`, `west` | **required** | Side of the room; north is the top of the plan. |
| `position` | number (≥ 0) | **required** | Distance (m), along the wall axis, from the room's left corner (north and south sides) or bottom corner (east and west sides) to the edge of the opening. |
| `width` | number (> 0.3, ≤ 6) | **required** | Opening width (m). |
| `type` | `door`, `window`, `french_window` | `door` | A door (with its swing), a window, or a glazed door. |
| `hinge` | `left`, `right` | `left` | Door hinge, seen from the room's left or bottom corner: the end of the opening nearer to it (left) or farther (right). |
| `opens_inside` | true/false | `true` | A door opens into the room that carries it. |
| `sill` | number (≥ 0, ≤ 2.5) | `1.0` | Window: sill height (m). |
| `height` | number (> 0.3, ≤ 3) |  | Opening height (m) for the quantities; default 2.10 for a door, 1.20 for a window, 2.20 for a french window. |

`device`: a device of the installation.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `kind` | `light`, `wall_light`, `switch`, `two_way_switch`, `double_switch`, `intermediate_switch`, `two_pole_switch`, `dimmer`, `push_button`, `socket`, `double_socket`, `cooker_socket`, `data_socket`, `television_socket`, `board`, `junction_box`, `smoke_detector`, `bell` | **required** |  |
| `room` | text | **required** |  |
| `side` | `north`, `south`, `east`, `west` |  | The wall that carries it; found when omitted: switches at the door, sockets spread. North is the top of the plan. |
| `position` | number (≥ 0) |  | Distance (m) along the wall, from the left or the bottom corner of the room. |
| `x` | number |  | On the ceiling: x on the plan (m), like the walls; the middle when omitted. |
| `y` | number |  |  |
| `count` | integer (≥ 1, ≤ 12) | `1` |  |
| `ref` | text |  | S1, E1, X1... when omitted. |
| `controls` | list of text |  | Switch: the references of the lights it controls, those of its room when omitted; [] for none. |
| `circuit` | text |  | Number of its circuit, written beside it. |

## Rules

- These are teaching diagrams. The tool checks the few limits listed below and
  nothing else: a real installation follows the whole text of the standard in
  force where it is built, and is checked by a qualified person. Never present a
  figure as certified or compliant.
- `standard` chooses where the ratings, the sections and the colours come from:
  `NF` (France, the default), `BS` (United Kingdom) or `none` (only the values
  given). Other countries, Cameroon and the United States among them, are not
  covered: use `none` and give the values.
- The quick way: `"lights": 1, "sockets": 4` in a room. The other devices go in
  `devices`, with a `side` and a `position` in metres when their place matters.
- A switch controls the lights of its room; `controls` names others. `circuit` writes
  the number of the circuit beside a device.
- `legend: ["light", "switch", "socket"]` with no device draws a plan to complete.
- The places are not checked: bathroom zones, heights and the minimum number of
  sockets are left to the reader.
- Give the data of the exercise and nothing else: what follows from them is
  computed. When a value is missing the error names it, and when the data
  disagree it says by how much.
- `"?"` in place of a value, or its symbol in `unknown`, writes `C_A = ?` on the
  figure. `labels` renames what the tool writes, and `null` hides a label.
- `statement: true` keeps the data and leaves the answers out; the same
  specification without it gives the figure of the solution.
- `qualitative: true` draws the shapes with symbols and needs no numbers.
- `results: true` writes the main computed values under the figure.
- `language: "fr"` translates the words of the figure and writes decimal
  commas; `monochrome: true` replaces colours by greys and dashes.

## Sources

- Symbols: IEC 60617 (switches 11-14, socket outlets 11-13, lighting outlet, circuit
  breaker), read in the public pages of the IEC 60617 database. The intermediate
  switch is drawn with its usual four arms.
- France: ratings, sections and numbers of sockets of NF C 15-100, table 10-1F, as
  printed by Nexans; eight lights on a circuit and eight breakers after a residual
  current device, as stated by Legrand; type A for cooking and washing circuits, as
  stated by Hager and by the French ministry of education.
- United Kingdom: BS 7671, Appendix 15 for the socket circuits, and the usual
  domestic circuits listed by Sparky Facts.

## Facts

The devices of each room and of the whole plan, the lights of each switch, the
points of each circuit, and remarks: a light without a switch, a two-way switch
alone, too many points on a circuit.

## Examples

- `bedroom_two_way`: a bedroom with two-way switches and one circuit of sockets
- `corridor_three_switches`: a corridor with three places of control
- `flat_french`: a whole flat, switches and sockets placed by the tool, in French
- `plan_to_complete_french`: a plan and its legend for the student to complete, in French
