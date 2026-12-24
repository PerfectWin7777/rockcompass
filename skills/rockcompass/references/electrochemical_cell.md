# `electrochemical_cell`: cells, electrolysis and potential scales

Draws a galvanic cell with its salt bridge, its polarity and the way of the
electrons, and computes its emf with Nernst's equation; an electrolysis with the
masses and the volumes of gas (Faraday); or a scale of standard potentials with
the gamma rule. The half-equations are written by the tool.

## Specification

```json
{
  "results": true,
  "scene": {
    "type": "galvanic",
    "left": {
      "couple": "Zn",
      "concentration": 0.1,
      "solution": "ZnSO4"
    },
    "right": {
      "couple": "Cu",
      "concentration": 0.1,
      "solution": "CuSO4"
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

## Scene `galvanic`

A cell that gives a current.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `left` | object (`half_cell`) | **required** |  |
| `right` | object (`half_cell`) | **required** |  |
| `separator` | `bridge`, `porous` | `bridge` | A salt bridge between two beakers, or a porous wall in one tank. |
| `bridge` | text | `KNO3` | Salt of the bridge: 'KNO3', 'KCl', 'NH4NO3', 'Na2SO4'. |
| `load` | `voltmeter`, `resistor`, `lamp`, `motor`, `ammeter` | `voltmeter` | What the wire holds. |
| `current` | number (> 0) |  | Current supplied, in A: with 'duration', the masses are computed. |
| `duration` | number (> 0) |  | In s. |
| `emf` | number (> 0) |  | Voltage measured without current, in V: the concentration left out is computed from it. |
| `show` | object (`cell_show`) |  |  |

`half_cell`: an electrode in its solution.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `couple` | text | **required** | A metal ('Zn', 'copper') or a couple 'Ox/Red': 'Cu^2+/Cu', 'Fe^3+/Fe^2+', 'H+/H2'. |
| `concentration` | number (> 0, ≤ 20) | `1.0` | Of the oxidised form, in mol/L. |
| `reduced_concentration` | number (> 0, ≤ 20) | `1.0` | Of the reduced form when it is dissolved, in mol/L. |
| `pH` | number (≥ 0, ≤ 14) | `0.0` | For the couples that use H+. |
| `pressure` | number (> 0, ≤ 200) | `1.0` | Of the gas, in bar. |
| `E0` | number |  | Standard potential in V; replaces the table's. |
| `n` | integer (≥ 1, ≤ 12) |  | Electrons, for a couple the tool does not know. |
| `electrode` | text |  | The conductor, when it is not the metal of the couple: 'Pt' (default) or 'C'. |
| `solution` | text |  | What is written in the beaker: 'ZnSO4'. |

`cell_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `electrons` | true/false | `true` | The way of the electrons in the wire. |
| `current` | true/false | `true` | The way of the current I. |
| `ions` | true/false | `true` | The ions of the solutions, and those that cross the bridge. |
| `polarity` | true/false | `true` | The + and - signs. |
| `names` | true/false | `true` | The words anode and cathode. |
| `equations` | true/false | `true` | The half-equations under the electrodes. |
| `notation` | true/false | `true` | The notation of the cell: Zn \| Zn2+ \|\| Cu2+ \| Cu. |
| `potentials` | true/false | `true` | The standard potentials used. |

A half-cell is a metal (`"Zn"`) or a couple (`"Fe3+/Fe2+"`) with its
concentrations. `emf` gives the voltage measured: the concentration left out, or
given as `"?"`, is computed from it. Concentrations left out are 1 mol/L.

## Scene `electrolysis`

A generator that forces a reaction.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `electrolyte` | text | **required** | What is dissolved (or molten): 'CuSO4', 'NaCl', 'H2SO4', 'CuCl2'... |
| `molten` | true/false | `false` | The pure salt, melted: no water takes part. |
| `electrodes` | list of text |  | Material of the electrodes, anode first when they differ: 'C', 'Pt', 'Cu', 'Ag'... A copper, silver, zinc, nickel or iron anode dissolves. |
| `anode` | text |  | Couple oxidised, when it is not the usual one: 'O2/H2O'. |
| `cathode` | text |  | Couple reduced, when it is not the usual one. |
| `vessel` | `beaker`, `tubes` | `beaker` | A beaker, or an electrolyser with two tubes that collect the gases. |
| `current` | number (> 0) |  | In A. |
| `duration` | number (> 0) |  | In s; with 'current', the masses and the gas volumes are computed. |
| `molar_volume` | number (> 0, ≤ 100) | `24.0` | Molar volume of the gases, in L/mol. |
| `show` | object (`cell_show`) |  |  |

The usual reactions at the electrodes are chosen from the ions, the water and the
electrodes; `anode` and `cathode` name others.

## Scene `potential_scale`

Couples ranked by their standard potential.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `couples` | list of text or object (`half_cell`) | **required** |  |
| `oxidant` | text |  | With 'reductant', the gamma rule is drawn and the constant is computed. |
| `reductant` | text |  |  |
| `direction` | `up`, `down` | `up` | The way the axis goes: the strong oxidants at the top, or at the bottom. |

## Rules

- The standard potentials are at 25 °C and are written on the figure; `E0` replaces
  one of them.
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

Emf, standard emf, potential of each half-cell, anode and cathode, the reaction and
its constant, charge, moles of electrons, masses deposited or dissolved, volumes
of gas, and the concentration computed from a voltage.

## Examples

- `brine_french`: electrolysis of brine, in French
- `copper_refining`: copper with electrodes that dissolve
- `copper_sulfate_electrolysis`: copper deposited, its mass computed
- `daniell_cell`: the Daniell cell and its emf
- `daniell_statement_french`: the same cell, for an exercise, in French
- `gamma_rule`: the gamma rule and the constant of a reaction
- `hydrogen_electrode`: a silver electrode against hydrogen
- `porous_wall_french`: a cell with a porous wall that drives a motor, in French
- `potential_scale_french`: couples ranked by their potential, in French
- `water_electrolyser_french`: water between two tubes that collect the gases, in French
