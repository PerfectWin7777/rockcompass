# `electrical_plan`: the installation on the plan

Draws the installation on the plan of a dwelling: lights, switches, sockets, board
and detectors with their symbols, dashed links from the switches to their lights,
a legend and the counts. Rooms and openings are those of `building_plan`. Places
that are not given are found: switches beside the doors, lights in the middle,
sockets spread along the walls.

## Specification

```json
{
  "title": "Lights and sockets of a bedroom and its hall",
  "standard": "NF",
  "rooms": [
    {"name": "Bedroom", "x0": 0, "y0": 0, "x1": 4, "y1": 3.5, "lights": 1, "sockets": 3},
    {"name": "Hall", "x0": 4, "y0": 0, "x1": 6.5, "y1": 3.5, "lights": 1}
  ],
  "openings": [
    {"room": "Bedroom", "side": "east", "position": 1.2, "width": 0.8, "type": "door", "hinge": "left", "opens_inside": true},
    {"room": "Bedroom", "side": "west", "position": 1.4, "width": 1.2, "type": "window"},
    {"room": "Hall", "side": "south", "position": 0.8, "width": 0.9, "type": "door"}
  ],
  "devices": [
    {"kind": "socket", "room": "Hall", "side": "north", "position": 1.2, "circuit": "2"}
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
    "walls": {"fill": "gray!70"},
    "floor_1": {"fill": "yellow!12"},
    "floor_2": {"fill": "blue!6"},
    "doors": {"color": "brown"},
    "windows": {"color": "blue!60!black"},
    "lights": {"color": "orange!90!black", "size": 1.1},
    "sockets": {"color": "blue!75!black"},
    "switch": {"color": "red!80!black"},
    "links": {"color": "red!60!black", "line": "dashed", "width": 0.7},
    "room_names": {"size": 10},
    "device_references": {"size": 8},
    "dimensions": {"color": "gray!80!black"},
    "legend": {"position": "right"}
  }
}
```

Only the data of the exercise are required; every other field has a default.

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

## Look

Every element of the figure has a name. In the `style`, a name takes a colour (`"links": "red"`), `false` to hide it, or an
object: `color`, `fill`, `width` (pt), `line` (`solid`, `dashed`, `dotted`), `size`, `head`, `opacity`, `label` (another
name), `position` and `shift` (where its name goes), `label_color`, `label_size`, `bold`, `italic`. `size` is a factor for a
point or a symbol (`1` is its usual size, `1.5` already stands out) and a size in pt for a text. The most precise name
wins, and `rockcompass elements electrical_plan SPEC.json` lists the names of a figure.

| Part of the figure | Names |
|---|---|
| The building | `walls` (`exterior_walls`, `interior_walls`), `floors` (`floor_1`..., or by the name of the room: `floor_hall`), `doors` (`door_1`...), `swing`, `windows`, `dimensions`, `extension_lines` |
| Devices | `lights`, `switch`, `sockets`, each kind (`wall_light`, `two_way_switch`, `double_socket`, `cooker_socket`, `data_socket`, `smoke_detector`, `board`) and each one by its mark (`E1`, `S1`, `X1`); `size` enlarges the symbol |
| Links and texts | `links` (`link_S1`), `device_references`, `circuit_names`, `room_names` (`room_1`..., `position`: `above left` for a corner) |
| The legend | `legend` (`position`: `right`, `left`, `above`), `key_symbols`, `key_names`; the `label` of a kind (`"socket": {"label": "outlet"}`) is its name there |
| In every figure | `title`, `data`, `results`, `text`, `labels`, `values`, `lines`, `fills`, `all`, and each symbol written |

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
  commas; `monochrome: true` replaces colours by greys and dashes, and keeps the colours that the `style` gives.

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
- `complete`: every main field and the look of each element, as shown at the top of this guide.
- `corridor_three_switches`: a corridor with three places of control
- `flat_french`: a whole flat, switches and sockets placed by the tool, in French
- `plan_to_complete_french`: a plan and its legend for the student to complete, in French
