# `distribution_board`: the board of a dwelling

Draws the distribution board of a dwelling from the list of its circuits: main
breaker, residual current devices, breakers, sections of the conductors, as a
single-line diagram or seen from the front. The rating and the section of the
usual circuits are filled in, the circuits are shared between the residual
current devices, whose rating is computed, and powers give the currents.

## Specification

```json
{
  "title": "The board of a small flat",
  "view": "single_line",
  "direction": "down",
  "standard": "NF",
  "main_rating": 45,
  "main_sensitivity": 500,
  "voltage": "230 V",
  "groups": [
    {
      "name": "kitchen",
      "rating": 63,
      "type": "A",
      "sensitivity": 30,
      "circuits": [
        {"kind": "cooker", "rating": 32, "section": 6},
        {"kind": "washing_machine", "rating": 20, "section": 2.5},
        {"kind": "sockets", "points": 8, "rating": 20, "section": 2.5}
      ]
    },
    {
      "name": "rooms",
      "rating": 63,
      "type": "AC",
      "sensitivity": 30,
      "circuits": [
        {"kind": "lighting", "points": 8, "rating": 16, "section": 1.5},
        {"kind": "water_heater", "rating": 20, "section": 2.5, "power": "2200 W"}
      ]
    }
  ],
  "show_numbers": true,
  "show_sections": true,
  "show_points": true,
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 16,
  "language": "en",
  "style": {
    "busbar": {"width": 2.6, "color": "orange!80!black"},
    "supply": {"width": 1.4},
    "main_name": {"label": "main breaker"},
    "rcd": {"color": "blue!70!black"},
    "breakers": {"width": 1.1},
    "cooker": {"color": "red!75!black"},
    "lighting": {"color": "teal"},
    "circuit_wires": {"width": 1.2},
    "conductor_strokes": {"show": true, "size": 1},
    "ratings": {"bold": true},
    "sections": {"color": "gray!80!black"},
    "circuit_names": {"size": 8, "italic": true}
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
| `width` | number (≥ 7, ≤ 40) | `17.0` | Width of the figure, in cm. |
| `digits` | integer (≥ 2, ≤ 6) | `3` | Significant digits of the values written. |
| `language` | `en`, `fr` | `en` | Language of the words written by the tool. |
| `decimal_sign` | `.`, `,` |  | Decimal sign; a comma in French and a point in English when omitted. |
| `monochrome` | true/false | `false` | Black and grey only, for photocopies. |
| `grid` | true/false |  | Grid lines on the graphs, to read or to plot values. |
| `unknown` | list of text |  | Symbols whose value the reader has to find: ['d'] writes 'd = ?' instead of the value. Giving '?' as a value does it too. |
| `labels` | object |  | Other names for the symbols written by the tool: {'B': 'B_0', 'E_1': 'E_A'}. null hides a label. |
| `standard` | `NF`, `BS`, `none` | `NF` | Where the ratings, sections and limits come from: 'NF' (France, NF C 15-100), 'BS' (United Kingdom, BS 7671) or 'none' (only the values given). |
| `groups` | list of object (`group`) |  | The residual current devices, each with its circuits. |
| `circuits` | list of object (`board_circuit`) |  | Or the circuits alone: the tool shares them between residual current devices, cooking and washing after a type A. |
| `main_rating` | number (> 0, ≤ 250) | `45.0` | Main breaker or switch, in A; null for none. |
| `main_sensitivity` | number (> 0, ≤ 1000) |  | Residual current of the main breaker, in mA; 500 with the French standard when omitted. |
| `view` | `single_line`, `panel` | `single_line` | single_line: the diagram; panel: the front of the board, row by row. |
| `direction` | `down`, `up` | `down` | Diagram: the supply at the top and the circuits below, or the supply at the bottom. |
| `voltage` | number (> 0, ≤ 1000) | `230.0` |  |
| `modules_per_row` | integer (≥ 8, ≤ 24) | `13` | Panel: width of a row, in modules of 18 mm. |
| `show_sections` | true/false | `true` |  |
| `show_points` | true/false | `true` | The number of lights or sockets under each circuit. |
| `show_numbers` | true/false | `true` | Q1, Q2... beside the breakers. |

`group`: a residual current device and the breakers after it.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `circuits` | list of object (`board_circuit`) | **required** |  |
| `rating` | number (> 0, ≤ 125) |  | Rating of the residual current device, in A; computed when omitted. |
| `type` | `A`, `AC`, `F`, `B` | `AC` | Its type. |
| `sensitivity` | number (> 0, ≤ 1000) | `30.0` | In mA. |
| `name` | text |  |  |

`board_circuit`: one breaker and the circuit it protects.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `kind` | text |  | lighting, sockets, kitchen_sockets, switched_sockets, cooker, oven, washing_machine, dishwasher, dryer, freezer, water_heater, shutters, ventilation, heating, ring, shower, spare...: it gives the rating, the section and the name. |
| `name` | text |  | What is written: 'Bedroom lights'. |
| `rating` | number (> 0, ≤ 125) |  | In A; the standard's when omitted. |
| `section` | number (> 0, ≤ 50) |  | Copper, in mm2; the standard's when omitted. |
| `points` | integer (≥ 1, ≤ 60) |  | Lights or sockets on the circuit. |
| `power` | number (> 0, ≤ 60000) |  | Power used, in W: the current is computed and compared with the rating. |
| `curve` | `B`, `C`, `D` |  |  |

## Look

Every element of the figure has a name. In the `style`, a name takes a colour (`"busbar": "red"`), `false` to hide it, or an
object: `color`, `fill`, `width` (pt), `line` (`solid`, `dashed`, `dotted`), `size`, `head`, `opacity`, `label` (another
name), `position` and `shift` (where its name goes), `label_color`, `label_size`, `bold`, `italic`. `size` is a factor for a
point or a symbol (`1` is its usual size, `1.5` already stands out) and a size in pt for a text. The most precise name
wins, and `rockcompass elements distribution_board SPEC.json` lists the names of a figure.

| Part of the figure | Names |
|---|---|
| Conductors | `supply`, `busbar`, `circuit_wires`, `conductor_strokes` |
| Devices | `main_breaker` (`Q0`), `rcd` (`F1`, `F2`...), `breakers` (`Q1`, `Q2`...) |
| A whole circuit | its kind (`lighting`, `sockets`, `cooker`...) or its number (`circuit_1`): the breaker, the wire and the texts. Its `label` is the name of the circuit |
| What is written | `device_references`, `main_name`, `rcd_names`, `ratings`, `sections`, `rcd_types`, `sensitivities`, `circuit_names` (`rotate`: 90 writes them upwards), `point_counts` |
| View `panel` | `enclosure`, `rails`, `modules`, `levers` |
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
- `circuits` alone is enough: `["lighting", "sockets", "cooker"]`. `groups` keeps your
  own sharing between the residual current devices.
- In France the rating of a residual current device is at least that of the main
  breaker, or the sum of the breakers after it if it is smaller: heating, hot water
  and vehicles count in full, the other circuits for half. `rating` replaces the
  value computed, and a remark says when it is too low.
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
- Rating of the residual current devices in France: Legrand, "Comment choisir le
  calibre d'un interrupteur différentiel ?", and the French ministry of education,
  "Choix des DDR".

## Facts

Every breaker with its circuit, its rating, its section and its points; the residual
current devices with the rating needed; currents and total power; the modules of
the panel; and remarks: too many points, a rating too high or a section too small
for the circuit, a wrong type of residual current device, more than eight breakers
after one of them.

## Examples

- `complete`: every main field and the look of each element, as shown at the top of this guide.
- `flat_french`: a flat with eleven circuits, in French
- `flat_panel_french`: the same board from the front, in French
- `small_board_with_powers`: powers and the currents they give
- `statement_french`: ratings and sections to find, in French
- `uk_consumer_unit`: a British consumer unit
