# `wiring_diagram`: circuits of a dwelling

Draws the circuits of a dwelling as they are taught: single and double switching,
two-way switching, intermediate switches, impulse relay, timer, sockets and
switched sockets. The same circuit is drawn with every conductor, on a single
line with the number of conductors, or as its principle between phase and
neutral. The positions of the switches tell which lamps are on.

## Specification

```json
{
  "title": "One lamp from two places",
  "circuit": "two_way",
  "view": "multi_line",
  "state": [1, 1],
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
    "live": {"color": "brown", "label": "L"},
    "neutral": {"color": "blue!75!black"},
    "earth": {"color": "green!60!black", "second_color": "yellow"},
    "travellers": {"color": "orange!90!black"},
    "switched_live": {"color": "violet"},
    "energised": {"width": 2},
    "lit_lamp": {"fill": "yellow!70"},
    "device_frames": {"color": "gray", "line": "dashed"},
    "contacts": {"width": 1.4},
    "terminals": {"size": 1.1, "fill": "white"},
    "S1": {"label": "S1"},
    "device_references": {"bold": true, "size": 9},
    "device_names": {"italic": true},
    "ratings": {"color": "red!80!black"}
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
| `width` | number (≥ 6, ≤ 30) | `14.0` | Width of the figure, in cm. |
| `digits` | integer (≥ 2, ≤ 6) | `3` | Significant digits of the values written. |
| `language` | `en`, `fr` | `en` | Language of the words written by the tool. |
| `decimal_sign` | `.`, `,` |  | Decimal sign; a comma in French and a point in English when omitted. |
| `monochrome` | true/false | `false` | Black and grey only, for photocopies. |
| `grid` | true/false |  | Grid lines on the graphs, to read or to plot values. |
| `unknown` | list of text |  | Symbols whose value the reader has to find: ['d'] writes 'd = ?' instead of the value. Giving '?' as a value does it too. |
| `labels` | object |  | Other names for the symbols written by the tool: {'B': 'B_0', 'E_1': 'E_A'}. null hides a label. |
| `standard` | `NF`, `BS`, `none` | `NF` | Where the ratings, sections and limits come from: 'NF' (France, NF C 15-100), 'BS' (United Kingdom, BS 7671) or 'none' (only the values given). |
| `circuit` | `single_switch`, `double_switch`, `two_way`, `intermediate`, `impulse_relay`, `timer`, `sockets`, `switched_sockets` | **required** | single_switch; double_switch (two lamps, one switch with two keys); two_way (one lamp from two places); intermediate (from three places or more); impulse_relay (push buttons); timer (push buttons, the light goes out by itself); sockets; switched_sockets. |
| `view` | `multi_line`, `single_line`, `developed` | `multi_line` | multi_line: every conductor; single_line: one line with the number of conductors; developed: the principle, between phase and neutral. |
| `mirror` | true/false | `false` | The supply on the right, the lamps on the left. |
| `orientation` | `horizontal`, `vertical` | `horizontal` | vertical: the developed diagram from top to bottom, the phase above and the neutral below. |
| `lamps` | integer or list of integer | `1` | Number of lamps in parallel; for a double switch, a list: lamps of each key. |
| `sockets` | integer (≥ 1, ≤ 8) | `3` |  |
| `switches` | integer (≥ 1, ≤ 6) |  | Places of control: 3 and more for 'intermediate', push buttons of a relay. |
| `state` | list of integer or true/false |  | Position of each switch, 0 or 1: the live path is drawn thicker and the lamps that are on are filled. For a relay, one value: its contact. |
| `rating` | number (> 0, ≤ 125) |  | Breaker, in A; the standard's when omitted. |
| `section` | number (> 0, ≤ 35) |  | Copper section, in mm2; the standard's when omitted. |
| `lamp_power` | number (> 0) |  | Power of a lamp, in W: the current is computed. |
| `voltage` | number (> 0, ≤ 1000) | `230.0` | In V. |
| `show_ratings` | true/false | `true` | The breaker and the section written. |
| `show_names` | true/false | `true` | The names of the devices under their references. |
| `show_conductors` | true/false | `true` | The names of the conductors: phase, neutral, earth, travellers. |
| `earth` | true/false | `true` | The protective conductor. |

## Look

Every element of the figure has a name. In the `style`, a name takes a colour (`"live": "red"`), `false` to hide it, or an
object: `color`, `fill`, `width` (pt), `line` (`solid`, `dashed`, `dotted`), `size`, `head`, `opacity`, `label` (another
name), `position` and `shift` (where its name goes), `label_color`, `label_size`, `bold`, `italic`. `size` is a factor for a
point or a symbol (`1` is its usual size, `1.5` already stands out) and a size in pt for a text. The most precise name
wins, and `rockcompass elements wiring_diagram SPEC.json` lists the names of a figure.

| Part of the figure | Names |
|---|---|
| Conductors | `live`, `neutral`, `earth` (`second_color` draws it in two colours), `travellers` (`traveller_1`...), `switched_lives` (`switched_live_1`...), `control_wires`, `energised` (what is live), `cable` (the single line), `junctions`, `conductor_strokes`, `conductor_names`; `conductors` for all of them |
| Devices | `switch`, `double_switch`, `two_way_switch`, `intermediate_switch`, `push_buttons`, `lamps`, `lit_lamps`, `sockets`, `relays`, `coils`, `breakers`, and each one by its mark: `S1`, `E1`, `X1`, `K1`, `Q1` |
| Their parts | `device_frames`, `contacts`, `terminals`, `mechanical_links` |
| What is written | `device_references`, `device_names`, `ratings`, `sections`, `legend` |
| In every figure | `title`, `data`, `results`, `text`, `labels`, `values`, `lines`, `fills`, `all`, and each symbol written |

The `label` of a mark renames it (`"S1": {"label": "A"}`), its `position` sends it to another side of the device.

## Rules

- These are teaching diagrams. The tool checks the few limits listed below and
  nothing else: a real installation follows the whole text of the standard in
  force where it is built, and is checked by a qualified person. Never present a
  figure as certified or compliant.
- `standard` chooses where the ratings, the sections and the colours come from:
  `NF` (France, the default), `BS` (United Kingdom) or `none` (only the values
  given). Other countries, Cameroon and the United States among them, are not
  covered: use `none` and give the values.
- `state` gives the position of each switch, 0 or 1: the live path is drawn thicker
  and the lamps that are on are filled. The facts hold the whole truth table.
- `view: "single_line"` counts the conductors of each stretch from the circuit; the
  strokes are not typed in.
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

The devices and how many conductors reach each, the truth table of the switches,
the lamps that are on, the rating and the section used and their source, the
current for a power given, and remarks when a value goes past a limit.

## Examples

- `complete`: every main field and the look of each element, as shown at the top of this guide.
- `double_switch_french`: two lamps with a double switch, in French
- `four_places_principle`: four places of control, the lamp on
- `impulse_relay_french`: an impulse relay with three push buttons, in French
- `impulse_relay_principle_french`: the principle of the impulse relay, in French
- `single_switch`: one lamp and its switch
- `sockets_french`: five sockets, in French
- `sockets_single_line`: the same circuit on a single line, British values
- `three_places`: two two-way switches and an intermediate one
- `two_way_french`: two-way switching with every conductor, in French
- `two_way_lit`: two-way switching with the lamp on, British colours
- `two_way_principle_french`: the principle of two-way switching, in French
- `two_way_single_line_french`: the number of conductors on each stretch, in French
