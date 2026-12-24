# `acid_base_diagram`: predominance, distribution and pKa scales

Draws which form of an acid dominates at each pH: predominance diagrams with the
colours of an indicator, distribution curves in per cent, and scales of pKa with
the gamma rule and the constant of a reaction. The pKa of the usual acids are in
a table; others are given.

## Specification

```json
{
  "title": "The three forms of glycine",
  "scene": {
    "type": "distribution",
    "acid": {"species": "glycine"},
    "pH": [3, 9],
    "ph_range": [0, 14],
    "x_step": 1,
    "y_step": 20,
    "crossings": true,
    "grid": true
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "curve_1": {"color": "red!80!black", "width": 1.8},
    "curve_2": {"color": "gray!80!black", "width": 1.8},
    "curve_3": {"color": "blue!75!black", "width": 1.8},
    "ph_lines": {"color": "orange!90!black", "line": "dashed"},
    "crossing_points": {"color": "black", "size": 1.3},
    "grid": {"color": "gray!30", "width": 0.3},
    "axis_names": {"size": 11},
    "tick_labels": {"size": 8},
    "text": {"size": 9, "font": "serif"}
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
| `width` | number (≥ 5, ≤ 30) | `13.0` | Width of the figure, in cm. |
| `digits` | integer (≥ 2, ≤ 6) | `3` | Significant digits of the values written. |
| `language` | `en`, `fr` | `en` | Language of the words written by the tool. |
| `decimal_sign` | `.`, `,` |  | Decimal sign; a comma in French and a point in English when omitted. |
| `monochrome` | true/false | `false` | Black and grey only, for photocopies. |
| `grid` | true/false |  | Grid lines on the graphs, to read or to plot values. |
| `unknown` | list of text |  | Symbols whose value the reader has to find: ['d'] writes 'd = ?' instead of the value. Giving '?' as a value does it too. |
| `labels` | object |  | Other names for the symbols written by the tool: {'B': 'B_0', 'E_1': 'E_A'}. null hides a label. |
| `concentration_unit` | `mol/L`, `mol.L-1`, `mol/dm3`, `mol.dm-3`, `M` |  | How concentrations are written; mol/L in English and mol.L-1 in French when omitted. |
| `volume_unit` | `mL`, `cm3` | `mL` | How volumes are written. |

## Scene `predominance`

Which form dominates at each pH, on a pH axis.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `acids` | list of object (`acid_base`) | **required** | One diagram for each, one under the other. |
| `pH` | list of number |  | pH of a solution, marked across the diagrams. |
| `transition` | true/false | `false` | Hatch the zone pKa - 1 to pKa + 1, where neither form is negligible. |
| `indicators` | list of object (`indicator`) |  | Colours of an indicator, as one more row. |
| `ph_range` | [number, number] | `[0.0, 14.0]` | Ends of the pH axis. |

`acid_base`: an acid with its conjugate base or bases.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `species` | text |  | Any of its forms, or its name: 'CH3COOH', 'NH3', 'phosphoric acid', 'glycine'... The other forms and the pKa are known. |
| `forms` | list of text |  | The forms, the most acidic first, for an acid the tool does not know: ['HIn', 'In^-']. |
| `pKa` | number or list of number |  | pKa, or a list for a polyacid; replaces the table's. |
| `label` | text |  | Name written beside the diagram. |

`indicator`: a coloured indicator: one of the table, or its own zone and colours.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `name` | text | **required** | 'phenolphthalein', 'bromothymol_blue', 'methyl_orange'... |
| `low` | number |  | pH where the colour starts to change. |
| `high` | number |  | pH where the change is over. |
| `acid_color` | text |  | red, yellow, blue, violet, magenta, green, orange, pink or colourless. |
| `base_color` | text |  |  |

An acid is a name or a formula (`"NH4+"`), or its own `forms` and `pKa`:
`{"forms": ["H2A", "HA-", "A^2-"], "pKa": [2.9, 5.7]}`.

## Scene `distribution`

Percentage of each form against the pH.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `acid` | object (`acid_base`) | **required** |  |
| `pH` | list of number |  | pH where the percentages are read. |
| `crossings` | true/false | `true` | The points where two curves cross, at pH = pKa. |
| `curves` | list of text |  | Forms drawn; all when omitted. |
| `grid` | true/false | `true` |  |
| `ph_range` | [number, number] | `[0.0, 14.0]` |  |
| `x_step` | number (> 0) |  | Graduations of the horizontal axis every so many units of pH; chosen when omitted. |
| `y_step` | number (> 0) |  | Graduations of the vertical axis every so many units of %. |

## Scene `pka_scale`

Couples ranked on a pKa axis, acids on one side and bases on the other.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `couples` | list of object (`acid_base`) | **required** |  |
| `acid` | text |  | Acid of a reaction: with 'base', the gamma rule is drawn and the constant K is computed. |
| `base` | text |  |  |
| `water` | true/false | `true` | The couples of water, at 0 and 14. |
| `direction` | `up`, `down` | `up` | The way the axis goes: the large pKa at the top, or at the bottom. |

With `acid` and `base`, the reaction is drawn by the gamma rule and its constant
is computed: K = 10^(pKa of the base's couple - pKa of the acid's).

## Look

Every element of the figure has a name. In the `style`, a name takes a colour (`"curve_1": "red"`), `false` to hide it, or an
object: `color`, `fill`, `width` (pt), `line` (`solid`, `dashed`, `dotted`), `size`, `head`, `opacity`, `label` (another
name), `position` and `shift` (where its name goes), `label_color`, `label_size`, `bold`, `italic`. `size` is a factor for a
point or a symbol (`1` is its usual size, `1.5` already stands out) and a size in pt for a text. The most precise name
wins, and `rockcompass elements acid_base_diagram SPEC.json` lists the names of a figure.

| Part of the figure | Names |
|---|---|
| Scene `predominance` | `domains` (`domain_1`..., `acid_domain`, `middle_domains`, `base_domain`), `domain_names`, `frames`, `limits`, `pka_labels`, `mixed_zones`, `ph_lines`, `ph_labels`, `row_names`, `indicators` |
| Scene `distribution` | `curves` (`curve_1`...), `curve_names`, `crossing_points`, `crossing_guides`, `ph_lines`, `ph_labels`, `reading_points`, `percentages`, `grid` |
| Scene `pka_scale` | `axis`, `axis_name`, `couples` (`couple_1`...), `acid_names`, `base_names`, `couple_values`, `couple_ticks`, `reagent_names`, `gamma`, `strengths`, `headings`, `equation`, `constant` |
| In every figure | `title`, `data`, `results`, `text`, `labels`, `values`, `lines`, `fills`, `all`, and each symbol written |

## Rules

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

The pKa used, the form that dominates and the percentages at each pH given, the
pH where two curves cross, the constant of the reaction.

## Examples

- `bromothymol_blue_french`: the colours of bromothymol blue, in French
- `complete`: every main field and the look of each element, as shown at the top of this guide.
- `ethanoic_acid_domains`: ethanoic acid with a pH marked
- `glycine_distribution_french`: distribution of glycine, in French
- `phosphoric_distribution`: the four forms of phosphoric acid in per cent
- `phosphoric_domains_statement`: phosphoric acid, the domains to name
- `pka_scale_french`: couples ranked on a scale, in French
- `pka_scale_gamma`: the gamma rule and the constant of a reaction
- `three_couples_french`: three couples one under the other, with the zones pKa ± 1, in French
