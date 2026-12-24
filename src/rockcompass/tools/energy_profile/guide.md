# `energy_profile`: energy profiles and enthalpy cycles

Draws the energy of a reaction along its path: activation energy, enthalpy,
transition states and intermediates, with and without a catalyst; or an enthalpy
cycle (Hess, bond energies, Born-Haber) whose missing value is computed.

## Specification

```json
{
  "title": "Hydrogen peroxide, with and without a catalyst",
  "scene": {
    "type": "profile",
    "reactants": "2 H2O2",
    "products": "2 H2O + O2",
    "activation_energy": 75,
    "enthalpy": -196,
    "catalysed": {"activation_energy": 56, "label": "with iodide ions"},
    "quantity": "energy",
    "reactants_energy": 0,
    "y_step": 50,
    "show": {
      "activation_energy": true,
      "reverse": false,
      "enthalpy": true,
      "transition_state": true
    }
  },
  "statement": false,
  "qualitative": false,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "curve": {"color": "black", "width": 1.8},
    "catalysed_curve": {"color": "teal", "width": 1.6, "line": "dashed"},
    "activation_arrow": {"color": "red!80!black", "width": 1.1},
    "catalysed_arrow": {"color": "teal", "width": 1.1},
    "enthalpy_arrow": {"color": "blue!70!black", "width": 1.1},
    "transition_state_names": {"italic": true},
    "guides": {"color": "gray!60", "line": "dotted"},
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

## Scene `profile`

The energy along a reaction.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `reactants` | text |  | What is written on the first level: '2 HI', 'A + B'. |
| `products` | text |  | What is written on the last level. |
| `enthalpy` | number (≥ -5000, ≤ 5000) |  | Reaction enthalpy (or energy) in kJ/mol: negative when heat is released. |
| `activation_energy` | number (> 0, ≤ 5000) |  | In kJ/mol. |
| `reverse_activation_energy` | number (> 0, ≤ 5000) |  | In kJ/mol: with one of the two others, the third is computed. |
| `steps` | list of object (`step`) |  | Several steps instead of one barrier. |
| `catalysed` | object (`path`) |  | The path with a catalyst: its activation energy, or its steps. |
| `exothermic` | true/false |  | A drawing without values: which way the levels go. |
| `quantity` | `energy`, `enthalpy`, `gibbs`, `potential` | `energy` | What the vertical axis is. |
| `y_step` | number (> 0) |  | Values on the energy axis, every so many kJ/mol; none when omitted. |
| `reactants_energy` | number (≥ -5000, ≤ 5000) | `0.0` | With 'y_step': where the reactants stand on that axis, in kJ/mol. |
| `show` | object (`profile_show`) |  |  |

`step`: one elementary step: a barrier, then the species it leads to.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `activation_energy` | number (> 0, ≤ 5000) |  | Barrier from the species before it, in kJ/mol. |
| `transition` | number |  | Or the energy of the transition state, on the same scale as 'reactants'. |
| `energy` | number |  | Energy of the intermediate after this step; the last step ends on the products. |
| `label` | text |  | Name of the intermediate. |
| `state` | text |  | Name of the transition state, e.g. 'TS1' or '[A...B]'. |

`path`: another path between the same reactants and products.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `activation_energy` | number (> 0, ≤ 5000) |  |  |
| `steps` | list of object (`step`) |  |  |
| `label` | text |  |  |

`profile_show`: what is drawn.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `activation_energy` | true/false | `true` | The arrow Ea of the forward reaction. |
| `reverse` | true/false | `false` | The arrow of the reverse activation energy. |
| `enthalpy` | true/false | `true` | The arrow of the reaction enthalpy. |
| `transition_state` | true/false | `true` | The names of the transition states. |

Of `activation_energy`, `reverse_activation_energy` and `enthalpy`, two give the
third. `steps` draws several barriers. Without values, set `qualitative` and
`exothermic`.

## Scene `cycle`

Two ways from one state to another: Hess's law, a Born-Haber cycle, bond energies.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `start` | text | **required** | What the first level holds: 'Na(s) + 1/2 Cl2(g)'. |
| `end` | text |  | What the last level holds: 'NaCl(s)'. |
| `path` | list of object (`leg`) | **required** | The long way, step by step. |
| `direct` | object (`leg`) | **required** | The short way, from the first level to the last one. |
| `unit` | `kJ/mol`, `kJ`, `kcal/mol`, `eV` | `kJ/mol` |  |
| `to_scale` | true/false | `true` | Levels at heights in proportion to their enthalpies; false spaces them evenly. |

`leg`: one arrow of a cycle, from the level before it to the next one.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `enthalpy` | number |  | In kJ/mol; left out in one arrow of the cycle at most: it is computed. |
| `symbol` | text |  | Its symbol: 'E_i', '\Delta_f H'. |
| `label` | text |  | What happens: 'sublimation', 'ionisation'. |
| `to` | text |  | What the level it reaches holds: 'Na(g) + 1/2 Cl2(g)'. |

One enthalpy of the cycle can be left out: it is computed. When all are given they
must agree.

## Look

Every element of the figure has a name. In the `style`, a name takes a colour (`"curve": "red"`), `false` to hide it, or an
object: `color`, `fill`, `width` (pt), `line` (`solid`, `dashed`, `dotted`), `size`, `head`, `opacity`, `label` (another
name), `position` and `shift` (where its name goes), `label_color`, `label_size`, `bold`, `italic`. `size` is a factor for a
point or a symbol (`1` is its usual size, `1.5` already stands out) and a size in pt for a text. The most precise name
wins, and `rockcompass elements energy_profile SPEC.json` lists the names of a figure.

| Part of the figure | Names |
|---|---|
| Scene `profile` | `curve`, `catalysed_curve`, `activation_arrow`, `catalysed_arrow`, `reverse_arrow`, `enthalpy_arrow`, their labels (`activation_label`, `catalysed_label`, `reverse_label`, `enthalpy_label`), `guides`, `reactants`, `products`, `intermediates` (`intermediate_1`...), `transition_state_names`, `legend` |
| Scene `cycle` | `levels` (`level_1`...), `level_names`, `rising_arrows`, `falling_arrows`, `direct_arrow`, `step_1`..., `step_names`, `step_values` |
| The graph | `energy_axis`, `reaction_axis`, `x_axis_name`, `y_axis_name`, `ticks`, `tick_labels` |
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

Enthalpy, forward and reverse activation energies, whether the reaction gives or
takes heat, the rate-determining step, and the enthalpy computed by a cycle.

## Examples

- `bond_energies_french`: an enthalpy from bond energies, in French
- `born_haber_sodium_chloride`: Born-Haber cycle of sodium chloride
- `catalysed_french`: with and without a catalyst, in French
- `complete`: every main field and the look of each element, as shown at the top of this guide.
- `endothermic_without_values_french`: an endothermic reaction, symbols only, in French
- `hess_carbon_monoxide_french`: Hess's law for carbon monoxide, in French
- `hydrogen_iodide`: values of the decomposition of hydrogen iodide
- `two_steps`: two steps with an intermediate
