# `distribution_board`: the board of a dwelling

Draws the distribution board of a dwelling from the list of its circuits: main
breaker, residual current devices, breakers, sections of the conductors, as a
single-line diagram or seen from the front. The rating and the section of the
usual circuits are filled in, the circuits are shared between the residual
current devices, whose rating is computed, and powers give the currents.

## Specification

```json
{
  "language": "fr",
  "circuits": [
    {
      "kind": "cooker"
    },
    {
      "kind": "washing_machine"
    },
    {
      "kind": "lighting",
      "points": 8
    },
    {
      "kind": "lighting",
      "points": 6,
      "name": "éclairage chambres"
    },
    {
      "kind": "sockets",
      "points": 8
    },
    {
      "kind": "sockets",
      "points": 7,
      "name": "prises chambres"
    },
    {
      "kind": "kitchen_sockets",
      "points": 6
    },
    {
      "kind": "dishwasher"
    },
    {
      "kind": "oven"
    },
    {
      "kind": "water_heater"
    },
    {
      "kind": "ventilation"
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

- `flat_french`: a flat with eleven circuits, in French
- `flat_panel_french`: the same board from the front, in French
- `small_board_with_powers`: powers and the currents they give
- `statement_french`: ratings and sections to find, in French
- `uk_consumer_unit`: a British consumer unit
