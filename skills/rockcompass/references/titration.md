# `titration`: titration curves

Draws the curve of a titration: pH, conductivity or potential against the volume
added. The curve is computed from the charge balance of the whole solution, with
the dilution, or goes through measured points. The equivalence, the
half-equivalence, the parallel tangents, the derivative and the colour changes of
indicators are found on it.

## Specification

```json
{
  "results": true,
  "scene": {
    "type": "acid_base",
    "analyte": {
      "species": "CH3COOH",
      "concentration": 0.1,
      "volume": 10
    },
    "titrant": {
      "species": "NaOH",
      "concentration": 0.1
    },
    "show": {
      "tangents": true,
      "half_equivalence": true
    }
  }
}
```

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

## Scene `acid_base`

The pH against the volume added.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `analyte` | object (`solution`) or list of object (`solution`) |  | The solution titrated, in the beaker: {"species", "concentration", "volume"}. A list for a mixture of solutes (each with its own concentration, the volume given once). |
| `titrant` | object (`solution`) |  | The solution in the burette: {"species", "concentration"}. |
| `equivalence_volume` | number (> 0) |  | Volume read at the equivalence, in mL: the missing concentration (or volume) is computed from it. |
| `water` | number (≥ 0) | `0.0` | Water added to the beaker before the titration, in mL. |
| `measurements` | list of [number, number] |  | Measured points [volume in mL, value]. Without concentrations the curve goes through them and E is found on it. |
| `volume_max` | number (> 0) |  | End of the volume axis, in mL. |
| `y_range` | [number, number] |  | Range of the vertical axis. |
| `x_step` | number (> 0) |  | Graduations of the horizontal axis every so many units (mL); chosen when omitted. |
| `y_step` | number (> 0) |  | Graduations of the vertical axis every so many units: 1 for a line at each pH. |
| `others` | list of object (`solution`) |  | More curves: the same titration with another analyte. What an item leaves out (its volume, its concentration) is that of 'analyte'. |
| `indicators` | list of object (`indicator`) |  | Colour change zones: 'phenolphthalein', 'bromothymol_blue', 'methyl_orange'..., or {"name", "low", "high", "acid_color", "base_color"}. |
| `pKw` | number (≥ 11, ≤ 16) | `14.0` | pKw of water; 14 at 25 degrees C. |
| `show` | object (`curve_show`) |  |  |

`solution`: a solution: what is dissolved, its concentration and its volume.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `species` | text |  | Formula or name of the solute: 'HCl', 'CH3COOH', 'NH3', 'NaOH', 'Na2CO3', 'acetic acid', 'soude'... Its pKa and its ions are known. Leave it out and give 'kind' for an unnamed acid or base. |
| `kind` | `strong_acid`, `weak_acid`, `strong_base`, `weak_base` |  | For a solute the tool does not know, or an unnamed one (AH, B). |
| `pKa` | number or list of number |  | pKa of the couple; a list for a polyacid. Replaces the value of the table. |
| `pKb` | number |  | Or the pKb of a weak base. |
| `Ka` | number (> 0) |  | Or the constant itself. |
| `Kb` | number (> 0) |  |  |
| `concentration` | number (> 0, ≤ 20) |  | In mol/L (mol/dm3, M). |
| `volume` | number (> 0) |  | In mL (cm3). |
| `label` | text |  | Name written on the figure. |

`indicator`: a coloured indicator: one of the table, or its own zone and colours.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `name` | text | **required** | 'phenolphthalein', 'bromothymol_blue', 'methyl_orange'... |
| `low` | number |  | pH where the colour starts to change. |
| `high` | number |  | pH where the change is over. |
| `acid_color` | text |  | red, yellow, blue, violet, magenta, green, orange, pink or colourless. |
| `base_color` | text |  |  |

`curve_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `equivalence` | true/false | `true` | The equivalence point and its coordinates. |
| `values` | true/false | `true` | The coordinates written beside the axes, not only their symbols. |
| `tangents` | true/false | `false` | The construction of E by the method of parallel tangents. |
| `half_equivalence` | true/false | `false` | The point where pH = pKa, for a weak acid or base. |
| `derivative` | true/false | `false` | The curve of dpH/dV under the titration curve. |
| `points` | true/false | `true` | The measured points. |
| `curve` | true/false | `true` | The curve; false for empty axes, or for the measured points alone. |
| `grid` | true/false | `true` | Graph paper lines. |
| `species` | true/false | `false` | The species that dominates in each part of the curve. |

Give the concentrations and the volume, or `equivalence_volume` in place of the
one to find. With `measurements` and no concentration, the curve goes through the
points and the equivalence is read on it. `others` compares other acids.

## Scene `conductivity`

The conductivity against the volume added: two lines that meet at the equivalence.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `analyte` | object (`solution`) or list of object (`solution`) |  | The solution titrated, in the beaker: {"species", "concentration", "volume"}. A list for a mixture of solutes (each with its own concentration, the volume given once). |
| `titrant` | object (`solution`) |  | The solution in the burette: {"species", "concentration"}. |
| `equivalence_volume` | number (> 0) |  | Volume read at the equivalence, in mL: the missing concentration (or volume) is computed from it. |
| `water` | number (≥ 0) | `0.0` | Water added to the beaker before the titration, in mL. |
| `measurements` | list of [number, number] |  | Measured points [volume in mL, value]. Without concentrations the curve goes through them and E is found on it. |
| `volume_max` | number (> 0) |  | End of the volume axis, in mL. |
| `y_range` | [number, number] |  | Range of the vertical axis. |
| `x_step` | number (> 0) |  | Graduations of the horizontal axis every so many units (mL); chosen when omitted. |
| `y_step` | number (> 0) |  | Graduations of the vertical axis every so many units: 1 for a line at each pH. |
| `quantity` | `conductivity`, `conductance` | `conductivity` | What the measured points are: a conductivity (mS/cm) or a conductance (mS). |
| `corrected` | true/false | `false` | Conductivity multiplied by (V0 + V) / V0, to cancel the dilution. |
| `molar_conductivities` | object |  | Molar conductivity of ions the table does not hold, in mS m2/mol: {"Li^+": 3.87}. |
| `pKs` | number (> 0) |  | Precipitation: pKs of the solid, when it is not in the table. |
| `show` | object (`curve_show`) |  |  |

The curve is made of the molar conductivities of the ions at 25 °C, with the
dilution. The two straight lines and their crossing give the equivalence.

## Scene `redox`

The potential of a platinum electrode against the volume added.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `analyte` | object (`redox_solution`) |  | The oxidant or the reductant titrated, in the beaker. |
| `titrant` | object (`redox_solution`) |  | The solution in the burette. |
| `equivalence_volume` | number (> 0) |  | Volume read at the equivalence, in mL: the missing concentration (or volume) is computed from it. |
| `water` | number (≥ 0) | `0.0` | Water added to the beaker before the titration, in mL. |
| `measurements` | list of [number, number] |  | Measured points [volume in mL, value]. Without concentrations the curve goes through them and E is found on it. |
| `volume_max` | number (> 0) |  | End of the volume axis, in mL. |
| `y_range` | [number, number] |  | Range of the vertical axis. |
| `x_step` | number (> 0) |  | Graduations of the horizontal axis every so many units (mL); chosen when omitted. |
| `y_step` | number (> 0) |  | Graduations of the vertical axis every so many units: 1 for a line at each pH. |
| `pH` | number (≥ 0, ≤ 14) | `0.0` | pH of the beaker, for the couples that use H+. |
| `reference` | `SHE`, `SCE`, `Ag/AgCl` |  | Reference electrode of the potentials drawn; the hydrogen electrode (SHE) when omitted. |
| `show` | object (`curve_show`) |  |  |

`redox_solution`: an oxidant or a reductant in solution.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `species` | text | **required** | The ion or molecule dissolved: 'Fe^2+', 'MnO4^-', 'Ce^4+', 'I2', 'S2O3^2-', 'Cr2O7^2-', 'H2O2'... Its couple and its standard potential are known. |
| `pair` | text |  | Its couple 'Ox/Red', when the tool does not know it. |
| `E0` | number |  | Standard potential of the couple, in V; replaces the table's. |
| `n` | integer (≥ 1, ≤ 12) |  | Electrons of the half-equation, for a couple of your own. |
| `concentration` | number (> 0, ≤ 20) |  | In mol/L. |
| `volume` | number (> 0) |  | In mL. |
| `label` | text |  |  |

The potential is that of the couple in excess (Nernst), at the `pH` given for the
couples that use H+; it is written on the figure when it counts.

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
  commas; `monochrome: true` replaces colours by greys and dashes.

## Facts

Equivalence volumes and pH, the concentration computed, the pKa read at the
half-equivalence, the species before and after each equivalence, the indicators
that suit the titration, the balanced equation and the potentials used.

## Examples

- `ammonia_concentration_french`: ammonia by hydrochloric acid, its concentration computed, in French
- `chloride_silver_nitrate_french`: chloride ions by silver nitrate, followed by conductivity, in French
- `conductivity_hydrochloric_acid`: hydrochloric acid by soda, the two straight lines
- `iron_permanganate`: iron(II) by permanganate, the potential
- `phosphoric_acid`: two equivalences, the derivative and the species
- `strong_acid_indicators_french`: strong acid with three indicators, in French
- `three_acids_compared`: three acids of different strengths
- `vinegar_measured_french`: measured points of a vinegar, its concentration found, in French
- `vinegar_statement`: the same points, for an exercise
- `weak_acid_tangents`: ethanoic acid with the parallel tangents and pH = pKa
