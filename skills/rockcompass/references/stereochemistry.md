# `stereochemistry`: molecules in space

Draws molecules in space: wedges around an asymmetric carbon and its mirror image,
Fischer projections of sugars and amino acids, Newman projections and the energy
of a rotation, Z and E isomers, chairs of cyclohexane. R and S, Z and E are
computed with the Cahn-Ingold-Prelog rules, from the structure drawn.

## Specification

```json
{
  "title": "The two enantiomers of lactic acid",
  "scene": {
    "type": "center",
    "molecule": "lactic acid",
    "configuration": "R",
    "pair": true,
    "wedge": "right",
    "show_priorities": true,
    "show_rotation": true,
    "show_configuration": true
  },
  "statement": false,
  "width": 13,
  "language": "en",
  "style": {
    "bonds": {"width": 1.1},
    "wedge": {"color": "black", "size": 1.1},
    "hashed_bond": {"color": "gray!80!black", "count": 8},
    "group_OH": {"color": "red!80!black", "bold": true},
    "group_COOH": {"color": "blue!70!black"},
    "group_CH3": {"color": "black"},
    "priority_badges": {"color": "orange!90!black", "size": 1},
    "rotation_arrow": {"color": "teal", "width": 1, "head": 1.1},
    "mirror": {"color": "gray", "line": "dashed"},
    "mirror_name": {"italic": true},
    "molecule_name": {"size": 10},
    "text": {"size": 10, "font": "serif"}
  }
}
```

Only the data of the exercise are required; every other field has a default.

A specification has one `scene`, chosen by its `type`, and the shared fields
below. The fields of the scene can also be written at the top level, with
`type`.

Groups are written as people type them: `CH3`, `COOH`, `CH2OH`, `C6H5`, or as a
SMILES for others. The usual molecules have a name: `"lactic acid"`, `"D-glucose"`,
`"butane"`, in English or in French.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `title` | text |  | Title above the figure. |
| `statement` | true/false | `false` | Draw only the setup and the data, for an exercise. |
| `qualitative` | true/false | `false` | Symbols instead of numbers. |
| `results` | true/false | `false` | Write the main computed values under the figure. |
| `width` | number (≥ 4, ≤ 30) | `12.0` | Width available, in cm; a small molecule takes less. |
| `digits` | integer (≥ 2, ≤ 6) | `3` | Significant digits of the values written. |
| `language` | `en`, `fr` | `en` | Language of the words written by the tool. |
| `decimal_sign` | `.`, `,` |  | Decimal sign; a comma in French and a point in English when omitted. |
| `monochrome` | true/false | `false` | Black and grey only, for photocopies. |
| `grid` | true/false |  | Grid lines on the graphs, to read or to plot values. |
| `unknown` | list of text |  | Symbols whose value the reader has to find: ['d'] writes 'd = ?' instead of the value. Giving '?' as a value does it too. |
| `labels` | object |  | Other names for the symbols written by the tool: {'B': 'B_0', 'E_1': 'E_A'}. null hides a label. |
| `concentration_unit` | `mol/L`, `mol.L-1`, `mol/dm3`, `mol.dm-3`, `M` |  | How concentrations are written; mol/L in English and mol.L-1 in French when omitted. |
| `volume_unit` | `mL`, `cm3` | `mL` | How volumes are written. |

## Scene `center`

A tetrahedral carbon in perspective: two bonds in the plane, one to the front, one to the back.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `molecule` | text |  | A known molecule instead of 'groups': 'lactic acid', 'butan-2-ol', '2-bromobutane', 'glyceraldehyde', or an amino acid ('L-alanine'). |
| `groups` | list of text or object (`group`) |  | The four groups. With 'configuration' the tool finds their places; without it they are drawn in this order: up, left, front, back. |
| `configuration` | `R`, `S`, `D`, `L` |  | The configuration wanted (D or L for an amino acid). |
| `pair` | true/false | `false` | The molecule and its mirror image, with the mirror between them. |
| `show_priorities` | true/false | `false` | The ranks 1 to 4 of the groups. |
| `show_rotation` | true/false | `false` | The arrow that turns from 1 to 3, when the last group is at the back. |
| `show_configuration` | true/false | `true` | (R) or (S) under the drawing. |
| `label` | text |  | Name written under the drawing. |
| `wedge` | `right`, `left` | `right` | The side of the bonds that leave the page (the solid wedge and the hashed bond). The configuration stays the same. |

`group`: a substituent the tool does not know, or one with its own priority.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `name` | text | **required** |  |
| `smiles` | text |  | Its SMILES, the bonded atom first: 'CC(=O)O' for CH2COOH. |
| `priority` | integer (≥ 1, ≤ 4) |  | Its rank, instead of the one computed. |

The four `groups` take the places up, left, front and back. `configuration` puts
them for the isomer wanted; without it, R or S is that of the places given.

## Scene `fischer`

The Fischer projection of a chain, its most oxidised end at the top.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `molecule` | text |  | A known molecule instead of the groups: 'D-glucose', 'L-alanine', 'tartaric acid', 'L-threonine', 'D-glyceraldehyde'... |
| `top` | text or object (`group`) |  |  |
| `bottom` | text or object (`group`) |  |  |
| `centers` | list of object (`chain_carbon`) |  | The carbons of the chain between the two ends, top to bottom: [{"left": "H", "right": "OH"}, ...]. |
| `pair` | true/false | `false` | The molecule and its mirror image. |
| `all_isomers` | true/false | `false` | Every stereoisomer of the chain (four asymmetric carbons at most), the enantiomers side by side and the meso forms named. |
| `show_configuration` | true/false | `true` | R or S beside each asymmetric carbon. |
| `show_numbers` | true/false | `false` | The number of each carbon. |
| `show_series` | true/false | `false` | Circle the group that makes the molecule D or L. |
| `first_number` | integer (≥ 1, ≤ 20) | `2` | Number of the first carbon under the top group. |
| `label` | text |  |  |

`chain_carbon`: a carbon of a Fischer projection, with its two horizontal groups.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `left` | text or object (`group`) | `H` | 'CH3', 'OH', 'COOH', 'C6H5'... or {"name", "smiles", "priority"}. |
| `right` | text or object (`group`) | `H` | 'CH3', 'OH', 'COOH', 'C6H5'... or {"name", "smiles", "priority"}. |
| `carbonyl` | true/false | `false` | A C=O in the chain, as in fructose. |

## Scene `newman`

One conformation or several, seen along the bond.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `molecule` | text |  | 'ethane', 'propane', 'butane', '2-methylbutane', '1,2-dichloroethane', instead of the groups. |
| `front` | list of text or object (`group`) |  | The three groups of the front carbon, clockwise. |
| `back` | list of text or object (`group`) |  | The three groups of the back carbon, clockwise. |
| `angles` | list of number |  | Angle between the first group of the front and the first group of the back, in degrees: 0 eclipsed, 60 gauche, 180 anti. One drawing for each. |
| `show_names` | true/false | `true` | 'staggered', 'eclipsed', 'gauche', 'anti' under each drawing. |
| `show_angle` | true/false | `false` | The arc of the dihedral angle. |

## Scene `rotation`

The energy of the conformations against the angle.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `molecule` | text |  | 'ethane', 'propane', 'butane', '2-methylbutane', '1,2-dichloroethane', instead of the groups. |
| `front` | list of text or object (`group`) |  | The three groups of the front carbon, clockwise. |
| `back` | list of text or object (`group`) |  | The three groups of the back carbon, clockwise. |
| `energies` | list of number |  | Energies in kJ/mol at 0, 60, 120, 180, 240 and 300 degrees, when the groups are not H and CH3; known otherwise. |
| `show_projections` | true/false | `true` | The Newman projection over each extremum. |
| `grid` | true/false | `true` |  |

The energies of ethane, propane and butane come from tables of strain energies
(OpenStax, Organic Chemistry); `energies` gives others.

## Scene `alkene`

A double bond and its four groups.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `left` | list of text or object (`group`) | **required** | The two groups of the left carbon, the upper one first. |
| `right` | list of text or object (`group`) | **required** | The two groups of the right carbon, the upper one first. |
| `configuration` | `Z`, `E` |  | The isomer wanted: the groups are placed for it. |
| `pair` | true/false | `false` | Both isomers. |
| `show_priorities` | true/false | `false` |  |
| `show_configuration` | true/false | `true` |  |
| `label` | text |  | Name of the molecule without its descriptor: 'but-2-ene'. |

## Scene `chair`

Cyclohexane as a chair, and its other chair.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `substituents` | list of object (`ring_group`) |  | Without any, the axial and equatorial bonds are shown. |
| `flip` | true/false | `false` | The two chairs, with the equilibrium between them. |
| `show_hydrogens` | true/false | `false` | The other bond of each carbon that has a substituent, with its H. |
| `show_numbers` | true/false | `false` | The numbers of the carbons. |
| `show_names` | true/false | `true` | 'axial' or 'equatorial', and the more stable chair when it can be told. |

`ring_group`: a substituent of the ring.

| Field | Values | Default | Meaning |
|---|---|---|---|
| `position` | integer (≥ 1, ≤ 6) | **required** |  |
| `group` | text or object (`group`) | **required** | 'CH3', 'OH', 'COOH', 'C6H5'... or {"name", "smiles", "priority"}. |
| `place` | `up`, `down`, `axial`, `equatorial` | `equatorial` | Side of the ring, or place in the first chair. |

## Look

Every element of the figure has a name. In the `style`, a name takes a colour (`"wedge": "red"`), `false` to hide it, or an
object: `color`, `fill`, `width` (pt), `line` (`solid`, `dashed`, `dotted`), `size`, `head`, `opacity`, `label` (another
name), `position` and `shift` (where its name goes), `label_color`, `label_size`, `bold`, `italic`. `size` is a factor for a
point or a symbol (`1` is its usual size, `1.5` already stands out) and a size in pt for a text. The most precise name
wins, and `rockcompass elements stereochemistry SPEC.json` lists the names of a figure.

| Part of the figure | Names |
|---|---|
| Every scene | `bonds`, `groups`, each group by its formula (`group_OH`, `group_CH3`), `configuration`, `molecule_name`, `marks` |
| Scene `center` | `bond`, `wedge`, `hashed_bond` (`count`: its strokes), `group_up`, `group_left`, `group_front`, `group_back`, `priority_badges` (`priority_1`...), `rotation_arrow`, `mirror`, `mirror_name` |
| Scene `fischer` | `chain`, `side_bond`, `double_bond`, `group_top`, `group_bottom`, `group_left`, `group_right`, `carbon_2`... (a whole row), `atom_number`, `series_ring`, `meso`, `mirror` |
| Scenes `newman` and `rotation` | `front`, `back` (their bonds and groups), `front_bond`, `back_bond`, `circle`, `angle`, `conformation_name`; `curve`, `extremes` (a `marker` shows them), `extreme_values`, `projections`, `projection_links`, `legend` |
| Scenes `alkene` and `chair` | `double_bond`, `carbon`, `group_1` to `group_4`; `ring`, `axial`, `equatorial` (their bonds, groups and letters), `hydrogens`, `atom_number`, `equilibrium_arrows`, `conformation_name`, `stable_note` |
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

Configuration of each asymmetric carbon, priorities, meso compounds, number of
stereoisomers, names of the conformations and their energies, places of the
substituents of a chair.

## Examples

- `axial_equatorial`: the axial and equatorial bonds of a chair
- `but_2_ene_isomers`: the two isomers of but-2-ene
- `butane_newman_french`: four conformations of butane, in French
- `butane_rotation_energy`: the energy of butane against its dihedral angle
- `complete`: every main field and the look of each element, as shown at the top of this guide.
- `d_glucose`: D-glucose with its numbers
- `fructose_mirror`: fructose and its mirror image
- `l_alanine_french`: an amino acid, in French
- `lactic_acid_pair_french`: two enantiomers and their mirror, in French
- `methylcyclohexane_flip_french`: the two chairs of methylcyclohexane, in French
- `priorities_and_rotation`: priorities and the way of rotation
- `tartaric_acid_isomers_french`: the three isomers of tartaric acid, in French
- `z_e_priorities`: priorities on both sides of a double bond
