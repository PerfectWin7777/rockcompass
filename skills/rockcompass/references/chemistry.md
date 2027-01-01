# `chemistry`: molecules, equations and reaction schemes

Draws chemistry figures from a description a person or a language model can
write without knowing any drawing package: molecules given by their SMILES,
chemical equations written as text, and reaction schemes with conditions on
the arrows. RockCompass reads every SMILES, lays the molecule out in 2D
(regular rings, fused and spiro rings, 120-degree zigzag chains) and draws it
in TikZ as a skeletal, condensed or developed formula. Equations are checked
atom by atom and charge by charge, and balanced on request. The figure
returns what it computed as facts: formulas, molar masses, rings, functional
groups, coefficients and the balance of every element.

## Specification

```json
{
  "config": {"display": "skeletal", "columns": 3},
  "scene": {
    "type": "molecules",
    "molecules": [
      {"smiles": "CCO", "label": "ethanol"},
      {"smiles": "CC(=O)O", "label": "ethanoic acid"}
    ]
  }
}
```

A specification has a `config` (optional) and one `scene`, whose `type` is
`molecules`, `equation` or `reaction`.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Config

| Field | Default | Meaning |
|---|---|---|
| `display` | `skeletal` | How SMILES structures are written: `skeletal` (carbons are corners and line ends, other atoms with their H: `OH`, `NH2`), `condensed` (every carbon written with its hydrogens: `CH3-CH2-OH`), `developed` (every hydrogen drawn with its bond). |
| `style` | by display | `zigzag` (chains at 120 degrees) or `straight` (horizontal main chain, branches at right angles, the school way of writing condensed and developed formulas). Default: `zigzag` for skeletal, `straight` otherwise. |
| `aromatic` | `kekule` | Aromatic rings with alternating double bonds (`kekule`) or with a `circle`. |
| `bond_length` | by display | Bond length in cm: 0.8 (skeletal), 1.2 (condensed), 0.9 (developed). |
| `columns` | 4 | Molecules per row in a `molecules` scene. |
| `show_formula` | false | Write the molecular formula under each SMILES structure. |

## Structures

A structure is one of the items of a `molecules` scene or of a reaction
stage. Give exactly one of `smiles`, `formula` or `chemfig`.

| Field | Meaning |
|---|---|
| `smiles` | SMILES of the species: `CCO`, `CC(=O)O`, `c1ccccc1O`, `[NH4+]`, `CC(=O)[O-].[Na+]`. RockCompass lays it out and draws it, and computes its facts. |
| `formula` | A formula written as text, set with mhchem: `H2O`, `SO4^2-`, `Fe^3+`, `CuSO4.5H2O`. Its molar mass and charge are computed. |
| `chemfig` | Raw chemfig code, without `\chemfig{...}`: `*6(-=-(-OH)=-=)`. Drawn as written; no facts. Only chemfig's own commands are accepted. |
| `label` | Name written under the structure; math between dollars. |
| `coefficient` | In a reaction, the number written before the species: `2`, `"1/2"`. |
| `display`, `style` | Override the config for this structure. |
| `rotate` | Turns the structure, in degrees, counterclockwise. |
| `flip` | Mirrors the structure left to right. |

### Writing SMILES

* Atoms: `C N O S P F Cl Br I B` without brackets; any other element, a
  charge, an isotope or explicit hydrogens in brackets: `[Na+]`, `[O-]`,
  `[NH4+]`, `[13C]`, `[Fe+3]`.
* Bonds: nothing or `-` for single, `=` double, `#` triple.
* Branches in parentheses: `CC(C)C` is 2-methylpropane.
* Rings: a digit opens and closes a ring: `C1CCCCC1` is cyclohexane.
* Aromatic atoms in lower case: `c1ccccc1` is benzene, `c1ccncc1` pyridine,
  `c1cc[nH]c1` pyrrole (the `[nH]` carries the hydrogen).
* Separate species with `.`: `[NH4+].[Cl-]`.
* Stereo marks (`@`, `/`, `\`) are accepted and ignored: the drawing is flat.

Hydrogens are added from the usual valences (C 4, N 3, O 2, S 2, halogens 1).

### Layout

Rings are regular polygons; fused rings share an edge (naphthalene,
steroids, purines) and spiro rings share an atom. Bridged rings (norbornane,
adamantane) cannot be laid out with regular rings: the tool says so, and such
a molecule is written with the `chemfig` field. Chains zigzag; a carbon with
a triple bond, or two double bonds, is linear. Substituents leave a ring
outward. When two parts of a large molecule fall on each other, the facts
carry a `layout_warning`: turn the structure (`rotate`, `flip`) or use
another `style`.

## Scene `molecules`

| Field | Meaning |
|---|---|
| `molecules` | One to 24 structures, laid out in rows of `config.columns`. |

## Scene `equation`

| Field | Default | Meaning |
|---|---|---|
| `equation` | | The equation in mhchem style (see below). |
| `balance` | false | Compute the smallest whole coefficients and write them. |
| `show_states` | true | Keep the state symbols written in the equation. |
| `size` | `Large` | Text size: `normal`, `large`, `Large` or `huge`. |

Writing an equation:

* species separated by ` + ` (a space on each side);
* an arrow with a space on each side: `->`, `<-`, `<=>` (equilibrium),
  `<->` (resonance), `<=>>`, `<<=>`, `=`;
* conditions after the arrow in brackets, above then below:
  `->[H2SO4][heat]`; a formula such as `H2SO4` is set as a formula, any other
  text as text;
* coefficients before the species: `2 H2`, `1/2 O2`;
* charges with `^`: `Fe^3+`, `SO4^2-`, `H^+`, the electron `e-`;
* states in parentheses after the species: `NaCl(aq)`, `H2O(l)`, `CO2(g)`;
* hydrates with a dot: `CuSO4.5H2O`.

Backslashes, braces and dollars are not accepted in an equation.

## Scene `reaction`

| Field | Meaning |
|---|---|
| `stages` | Two to six groups of structures, left to right; the structures of a group are joined by `+`. |
| `arrows` | One arrow between each pair of stages: `{"kind", "above", "below", "length"}`. `kind` is `->` (reaction), `<=>` (equilibrium), `<->` (resonance), `<-` (reverse) or `=>` (retrosynthesis). Plain `->` arrows when omitted. |
| `check_balance` | Report whether atoms and charge balance between the first and the last stage (true; needs a SMILES or a formula for every species of those stages). |

Labels are written on one line under the scheme.

## Rules

* Each structure has exactly one of `smiles`, `formula` or `chemfig`.
* A SMILES must be valid: closed rings and branches, valences that exist
  (a carbon has at most four bonds), known elements.
* A reaction has one arrow fewer than stages.
* `balance: true` refuses an equation that cannot be balanced, or that can be
  balanced in several independent ways (give the coefficients yourself).
* Text fields cannot contain `\ { } % # & ~`.

## Facts

* Every SMILES structure: `smiles`, `formula` (Hill order: C, H, then
  alphabetical), `molar_mass` (g/mol), `atoms` (count per element), `rings`,
  `aromatic_rings`, `double_bonds`, `triple_bonds` (aromatic bonds are not
  counted), `unsaturation` (rings plus pi bonds), `charge` and
  `functional_groups` (carboxylic acid, carboxylate, acid anhydride, ester,
  amide, acyl halide, nitrile, aldehyde, ketone, alcohol, phenol, thiol,
  primary, secondary or tertiary amine, imine, nitro, ether, alkene, alkyne,
  alkyl, vinyl or aryl halide, aromatic ring).
* A `formula` structure: `formula`, `molar_mass`, `charge`.
* `equation`: each species with its formula, molar mass, state and
  coefficient; `atoms` (left and right count of each element), `charge`
  (left and right), `balanced`, `unbalanced_elements`, `coefficients` when
  balanced by the tool, and `mass` (total molar mass of each side, equal when
  the equation is balanced).
* `reaction`: the facts of every structure by stage, the arrows, and
  `balance` between the first and last stages.

## Examples

Functional groups with their formulas:

```json
{"config": {"show_formula": true},
 "scene": {"type": "molecules", "molecules": [
   {"smiles": "CC=O", "label": "ethanal"},
   {"smiles": "CC(C)=O", "label": "propanone"},
   {"smiles": "CC(=O)OCC", "label": "ethyl ethanoate"}]}}
```

A combustion balanced by the tool:

```json
{"scene": {"type": "equation", "equation": "C3H8(g) + O2(g) -> CO2(g) + H2O(l)", "balance": true}}
```

An esterification:

```json
{"scene": {"type": "reaction",
  "stages": [[{"smiles": "CC(=O)O", "label": "ethanoic acid"}, {"smiles": "CCO", "label": "ethanol"}],
             [{"smiles": "CC(=O)OCC", "label": "ethyl ethanoate"}, {"formula": "H2O", "label": "water"}]],
  "arrows": [{"kind": "<=>", "above": "H2SO4", "below": "heat"}]}}
```

## Complete example and appearance

**Required:** the `scene`: `molecules`, an `equation`, or a `reaction` with its `stages`
and `arrows`. A molecule is a `smiles` or a `formula`. Everything else has a default.

```json
{
  "config": {"display": "skeletal", "aromatic": "kekule", "columns": 4, "show_formula": false},
  "scene": {
    "type": "reaction",
    "stages": [
      [
        {"smiles": "CC(=O)O", "label": "ethanoic acid", "rotate": 0, "flip": false},
        {"smiles": "CCO", "label": "ethanol", "rotate": 0, "flip": false}
      ],
      [
        {"smiles": "CC(=O)OCC", "label": "ethyl ethanoate", "rotate": 0, "flip": false},
        {"formula": "H2O", "label": "water", "rotate": 0, "flip": false}
      ]
    ],
    "arrows": [{"kind": "<=>", "above": "H2SO4", "below": "heat", "length": 1.8}],
    "check_balance": true
  },
  "style": {
    "bonds": {"width": 1}, "O": {"color": "red!80!black"},
    "ethanoic_acid": {"color": "blue!70!black"},
    "arrow_1": {"color": "gray!50!black", "width": 1.2},
    "conditions": {"color": "violet", "size": 8},
    "plus": {"size": 14}, "captions": {"italic": true},
    "name_ethyl_ethanoate": {"bold": true}
  }
}
```

- **Direction and place:** `rotate` turns a molecule and `flip` mirrors it; the `kind`
  of an arrow is `->`, `<=>`, `<->`...
- **Show or hide:** `"captions": false` hides the names, `"conditions": false` what is
  written on the arrow, `"water": false` one molecule.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("chemistry", spec)` lists the
  names of a figure.
- **Names:** `molecules`, `C2H4O2`, `ethanoic_acid`, `bonds`, `single_bonds`,
  `bond_c_c`, `C2H6O`, `ethanol`, `C4H8O2`, `ethyl_ethanoate`, `bond_1`, `double_bonds`,
  `bond_c_o`, `bond_2`, `atoms`, `O`, `atom_3`, `atom_4`, `plus`, `arrows`, `arrow_1`,
  `conditions`, `above_1`, `below_1`, `H2O`, `water`, `captions`, `name_ethanoic_acid`,
  `name_ethanol`, `name_ethyl_ethanoate`, `name_water`...
