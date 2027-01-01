# `lab_apparatus`: laboratory setups

Draws the usual setups of a chemistry laboratory with their parts named, numbered
for a quiz, or bare: titration, reflux, distillation, filtration, vacuum
filtration, separating funnel, gas collected over water, calorimeter, and the four
steps of a dilution, whose missing value is computed.

## Specification

```json
{
  "title": "Making an ester under reflux",
  "scene": {
    "type": "reflux",
    "contents": "CH3COOH + C2H5OH",
    "contents_color": "yellow",
    "heating": "mantle",
    "guard": false
  },
  "parts": "names",
  "mirror": false,
  "statement": false,
  "results": false,
  "width": 13,
  "language": "en",
  "style": {
    "glassware": {"width": 1.1},
    "condenser": {"label": "bulb condenser"},
    "cooling_water": {"fill": "cyan!18"},
    "solution": {"fill": "yellow!45"},
    "water_in_arrow": {"color": "blue!75!black", "width": 1.2},
    "water_out_arrow": {"color": "red!75!black", "width": 1.2},
    "heating_mantle": {"fill": "gray!35"},
    "stand": {"fill": "gray!55"},
    "clamp": {"label_position": "left"},
    "boiling_chips": {"show": true, "fill": "black!50"},
    "part_names": {"size": 9, "color": "black"},
    "leaders": {"color": "gray!70", "width": 0.4},
    "leader_dots": {"size": 1}
  }
}
```

Only the data of the exercise are required; every other field has a default.

A specification has one `scene`, chosen by its `type`, and the shared fields
below. The fields of the scene can also be written at the top level, with
`type`.

A number can also be a text with its unit: `"0,1 mol/L"`, `"25 mL"`, `"10 min"`,
`"50 kJ/mol"`. It is converted, and a unit of another kind is refused. Formulas
are written as people type them: `CH3COOH`, `Fe2+`, `SO4^2-`.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `title` | text |  | Title above the figure. |
| `statement` | true/false | `false` | Draw only the setup and the data, for an exercise. |
| `qualitative` | true/false | `false` | Symbols instead of numbers. |
| `results` | true/false | `false` | Write the main computed values under the figure. |
| `width` | number (≥ 5, ≤ 30) | `12.0` | Width of the figure, in cm. |
| `digits` | integer (≥ 2, ≤ 6) | `3` | Significant digits of the values written. |
| `language` | `en`, `fr` | `en` | Language of the words written by the tool. |
| `decimal_sign` | `.`, `,` |  | Decimal sign; a comma in French and a point in English when omitted. |
| `monochrome` | true/false | `false` | Black and grey only, for photocopies. |
| `grid` | true/false |  | Grid lines on the graphs, to read or to plot values. |
| `unknown` | list of text |  | Symbols whose value the reader has to find: ['d'] writes 'd = ?' instead of the value. Giving '?' as a value does it too. |
| `labels` | object |  | Other names for the symbols written by the tool: {'B': 'B_0', 'E_1': 'E_A'}. null hides a label. |
| `concentration_unit` | `mol/L`, `mol.L-1`, `mol/dm3`, `mol.dm-3`, `M` |  | How concentrations are written; mol/L in English and mol.L-1 in French when omitted. |
| `volume_unit` | `mL`, `cm3` | `mL` | How volumes are written. |
| `parts` | `names`, `numbers`, `none` | `names` | The parts named, numbered (for the pupils to name; the key is in the facts, and under the figure with 'results') or not labelled. |
| `mirror` | true/false | `false` | The assembly drawn the other way round: the stand on the other side. Texts stay readable. |

## Scene `titration`

A burette over a beaker or a conical flask.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `burette` | text |  | What the burette holds: 'NaOH, 0.10 mol/L'. A formula is set as a formula. |
| `beaker` | text |  | What is titrated. |
| `burette_color` | text |  |  |
| `beaker_color` | text |  |  |
| `vessel` | `beaker`, `conical_flask` | `beaker` |  |
| `probe` | `pH`, `conductivity`, `potential`, `none` | `pH` | The electrode and its meter; 'none' for a titration with an indicator. |
| `reading` | text |  | What the meter shows: '4.76'. |
| `volume_added` | number (≥ 0, ≤ 25) |  | Volume already poured, in mL: it sets the level in the burette (25 mL, zero at the top). |
| `stirrer` | true/false | `true` | The magnetic stirrer and its bar. |

## Scene `reflux`

Heating under reflux.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `contents` | text |  | What the flask holds. |
| `contents_color` | text |  |  |
| `heating` | `mantle`, `water_bath` | `mantle` |  |
| `guard` | true/false | `false` | A drying tube on top of the condenser. |

## Scene `distillation`

Simple or fractional distillation; steam distillation with water and plants in the flask.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `column` | true/false | `true` | A Vigreux column: fractional distillation. false for a simple one. |
| `contents` | text |  | What the flask holds. |
| `distillate` | text |  | What is collected. |
| `contents_color` | text |  |  |
| `distillate_color` | text |  |  |
| `temperature` | number (≥ -50, ≤ 400) |  | Read at the head of the column, in degrees C. |
| `layers` | true/false | `false` | Two layers in the receiver: an essential oil over water. |

## Scene `filtration`

A funnel with its filter paper.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `contents` | text |  | The solid kept by the paper. |
| `filtrate` | text |  |  |
| `filtrate_color` | text |  |  |
| `contents_color` | text |  |  |

## Scene `vacuum_filtration`

A Buchner funnel on a flask under vacuum.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `contents` | text |  | The solid kept by the paper. |
| `filtrate` | text |  |  |
| `filtrate_color` | text |  |  |
| `contents_color` | text |  |  |
| `trap` | true/false | `true` | A safety flask before the pump. |

## Scene `separating_funnel`

Two liquids that do not mix, in a separating funnel.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `layers` | list of object (`layer`) | **required** | The two liquids, the upper one first unless their densities are given. |

`layer`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `name` | text | **required** |  |
| `density` | number (> 0, ≤ 25) |  | In g/mL: the denser liquid is drawn at the bottom. |
| `color` | text |  |  |

## Scene `gas_collection`

A gas made in a flask and collected over water.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `contents` | text |  | What the flask holds: 'Zn + HCl'. |
| `contents_color` | text |  |  |
| `funnel` | text |  | What the dropping funnel holds; no funnel when it is empty. |
| `gas` | text |  | The gas collected: 'H2'. |
| `volume` | number (≥ 0, ≤ 100) |  | Gas in the graduated cylinder (100 mL), in mL. |

## Scene `calorimeter`

An insulated vessel with its lid, water, a thermometer, a stirrer and the solid
put in the water.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `contents` | text (at most 60 characters) |  | The liquid: 'water, 200 g'. Named 'water' when omitted. |
| `contents_color` | text (at most 20 characters) |  | A colour word, or the solute that colours the liquid. |
| `body` | text (at most 60 characters) |  | The solid in the liquid: 'copper block, 100 g'. None when omitted. |
| `temperature` | number (≥ -50, ≤ 150) |  | Read on the thermometer, in degrees C. |
| `stirrer` | true/false | `true` | The stirrer through the lid. |
| `resistor` | true/false | `false` | A heating resistor in the liquid, with its two terminals. |

## Scene `dilution`

The steps of a dilution: pipette, flask, water, mark.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `species` | text |  |  |
| `stock` | number (> 0) |  | Concentration of the stock solution, in mol/L. |
| `concentration` | number (> 0) |  | Concentration wanted, in mol/L. |
| `volume` | number (> 0) |  | Volume of the flask, in mL. |
| `pipette` | number (> 0) |  | Volume taken, in mL. Of the four values, three give the fourth. |
| `contents_color` | text |  |  |

## Look

Every element of the figure has a name. In the `style`, a name takes a colour (`"stand": "red"`), `false` to hide it, or an
object: `color`, `fill`, `width` (pt), `line` (`solid`, `dashed`, `dotted`), `size`, `head`, `opacity`, `label` (another
name), `position` and `shift` (where its name goes), `label_color`, `label_size`, `bold`, `italic`. `size` is a factor for a
point or a symbol (`1` is its usual size, `1.5` already stands out) and a size in pt for a text. The most precise name
wins, and `rockcompass elements lab_apparatus SPEC.json` lists the names of a figure.

| Part of the figure | Names |
|---|---|
| Glassware | `burette`, `beaker`, `conical_flask`, `round_bottom_flask`, `condenser`, `column`, `funnel`, `separating_funnel`, `dropping_funnel`, `vacuum_flask`, `safety_flask`, `cylinder`, `volumetric_flask`, `pipette`, `receiver`, `adapter`, `delivery_tube`, `trough`; `glassware` for all of it |
| Support and heating | `stand`, `clamp`, `ring`, `lab_jack` (`support`); `heating_mantle`, `hot_plate`, `water_bath`, `magnetic_stirrer` (`heating`) |
| Small parts | `stopcock`, `stopper`, `stirring_bar`, `boiling_chips`, `thermometer`, `glass_rod`, `filter_paper`, `rubber_cone`, `electrode`, `cable`, `meter`, `hose`, `mark` |
| Contents | `solution`, `solution_burette`, `solution_beaker`, `solution_funnel`, `solution_diluted`, `distillate`, `filtrate`, `residue`, `layer_upper`, `layer_lower`, `oil`, `gas`, `water`, `cooling_water`, `bubbles`, `drops`, `solid` |
| Arrows and texts | `water_in_arrow`, `water_out_arrow`, `pump_arrow`, `pour_arrow`; `part_names`, `part_numbers` (`marker`: `circle` or `square` frames them), `leaders`, `leader_dots`, `graduations`, `graduation_values`, `meter_reading`, `temperature`, `step_texts` |
| In every figure | `title`, `data`, `results`, `text`, `labels`, `values`, `lines`, `fills`, `all`, and each symbol written |

The `label` of a part is its name on the figure, its `position` (`left` or `right`) the column of that name, `"part_names": false` with
`"leaders": true` leaves the lines for the reader to complete.

## Rules

- `parts: "numbers"` writes numbers on the figure and the key under it;
  `statement: true` leaves the key out. `parts: "none"` writes nothing.
- The volumes of the liquids in the glassware are illustrative; the graduations of
  the burette and of the cylinder are to scale.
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

## Facts

The parts and their numbers, the volume to take for a dilution and the dilution
factor, which liquid is on top.

## Examples

- `buchner_french`: vacuum filtration, in French
- `complete`: every main field and the look of each element, as shown at the top of this guide.
- `dilution_french`: the four steps of a dilution, in French
- `filtration`: filtration through paper
- `fractional_distillation`: fractional distillation with a Vigreux column
- `hydrogen_over_water`: hydrogen collected over water
- `indicator_titration_french`: titration in a conical flask, in French
- `ph_titration`: titration followed with a pH meter
- `reflux_french`: heating under reflux, in French
- `reflux_numbered`: the same, with numbers and a key
- `separating_funnel_french`: two liquids that do not mix, in French
- `steam_distillation_french`: an essential oil, in French
