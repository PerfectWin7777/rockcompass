# `pedigree`: family trees in genetics

Draws a pedigree with the standard symbols (square for a male, circle for a
female, filled when the person shows the trait), lays the generations out and
numbers every individual (I-1, II-3, ...). It then tests the six classical
modes of inheritance against the tree and says, for each one, whether it can
explain the tree and, if not, which individual rules it out. When a mode is
chosen, the genotype of every individual is deduced and written under its
symbol.

The analysis is exact: the tool looks for genotypes that fit every family
(father, mother, child) of the tree at once, with complete penetrance and no
new mutation. A genotype written `A_` means AA or Aa (the tree cannot tell
them apart), `XAX_` means XAXA or XAXa.

## Specification

```json
{"title": "Albinism in a family", "trait": "albinism",
 "individuals": [
   {"id": "f", "sex": "male"}, {"id": "m", "sex": "female"},
   {"id": "s", "sex": "male", "father": "f", "mother": "m", "affected": true, "proband": true},
   {"id": "d", "sex": "female", "father": "f", "mother": "m"}]}
```

| Field | Meaning | Default |
|---|---|---|
| `individuals` | up to 80 people (aliases `people`, `family`), as a list or as a dict id → person | required |
| `couples` | couples with no child in the tree, and couples of relatives: `{"partners": ["c1", "c2"], "consanguineous": true}` (double line) | none |
| `inheritance` | the mode used to deduce the genotypes: `autosomal_recessive`, `autosomal_dominant`, `x_linked_recessive`, `x_linked_dominant`, `y_linked`, `mitochondrial` (also `AR`, `AD`, `XR`, `XD`, `"autosomal recessive"`...) | none |
| `trait` | the trait or disease, used in the legend | "the trait" |
| `symbol` | letter of the gene: `A` (dominant) and `a` | `A` |
| `color` | fill of the affected symbols (`black`, `red`, `blue`, `green`, `purple`...) | `black` |
| `statement` | an exercise: the tree without genotypes nor analysis (the facts keep the answers) | `false` |
| `title` | title above the tree | none |
| `show.numbers` | number of each individual under its symbol | `true` |
| `show.generations` | Roman numerals of the generations | `true` |
| `show.names` | names given to the individuals | `true` |
| `show.genotypes` | `deduced`, `given` (only those written in the individuals), `none`, or `auto`: deduced when a mode is chosen and it is not a statement | `auto` |
| `show.analysis` | table of the six modes: possible or not, and why | shown when no mode is chosen |
| `show.legend` | legend of the symbols used | `true` |
| `show.carrier_style` | a carrier as a dot (`dot`) or a half-filled symbol (`half`); `auto` takes the dot for X-linked modes | `auto` |

An individual:

| Field | Meaning |
|---|---|
| `id` | a short identifier, used for `father`, `mother` and `couples` |
| `sex` | `male`, `female` or `unknown` (diamond); also `M`, `F` |
| `affected` | shows the trait |
| `carrier` | a known healthy heterozygote |
| `father`, `mother` | identifiers of the parents; give both or none (add an unknown parent to the tree if needed) |
| `deceased` | a slash across the symbol |
| `proband` | an arrow: the person through whom the family was found |
| `name` | a name under the symbol |
| `genotype` | a genotype to write under the symbol, e.g. `"Aa"` |

The generation of a person is one below its parents; a person who marries
into the family takes the generation of the partner. The rows are ordered so
that siblings stay together, each partner who marries in stands beside the
spouse, and children are centred under their parents.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Facts

`individuals` (id, number, generation, sex, affected, carrier, father and
mother as numbers), `couples`, `modes` (for each mode: `possible` and the
`reason` when it is not), `possible_modes` and, with `inheritance`,
`inheritance_possible` and `genotypes` (for each number: the `possible`
genotypes and the `label` written under the symbol).

## Examples

An X-linked recessive disease with a carrier mother:

```json
{"trait": "haemophilia", "symbol": "H", "inheritance": "x_linked_recessive", "color": "red",
 "individuals": [
   {"id": "f", "sex": "male"}, {"id": "m", "sex": "female", "carrier": true},
   {"id": "s", "sex": "male", "father": "f", "mother": "m", "affected": true},
   {"id": "d", "sex": "female", "father": "f", "mother": "m"}]}
```

A marriage between first cousins:

```json
{"inheritance": "AR",
 "couples": [{"partners": ["c1", "c2"], "consanguineous": true}],
 "individuals": [
   {"id": "g1", "sex": "male"}, {"id": "g2", "sex": "female"},
   {"id": "s1", "sex": "male", "father": "g1", "mother": "g2"}, {"id": "w1", "sex": "female"},
   {"id": "s2", "sex": "female", "father": "g1", "mother": "g2"}, {"id": "h2", "sex": "male"},
   {"id": "c1", "sex": "male", "father": "s1", "mother": "w1"},
   {"id": "c2", "sex": "female", "father": "h2", "mother": "s2"},
   {"id": "d", "sex": "female", "father": "c1", "mother": "c2", "affected": true}]}
```

An exercise:

```json
{"statement": true, "inheritance": "autosomal_recessive",
 "individuals": [
   {"id": "f", "sex": "male"}, {"id": "m", "sex": "female"},
   {"id": "a", "sex": "female", "father": "f", "mother": "m", "affected": true},
   {"id": "b", "sex": "male", "father": "f", "mother": "m"}]}
```

## Complete example and appearance

**Required:** `individuals`, each with its `id`, its `sex`, and the `father` and
`mother` of the children. Everything else has a default.

```json
{
  "title": "Albinism: genotypes deduced for an autosomal recessive trait",
  "trait": "albinism",
  "individuals": [
    {"id": "g1", "sex": "male"},
    {"id": "g2", "sex": "female"},
    {"id": "a", "sex": "male", "father": "g1", "mother": "g2"},
    {"id": "w", "sex": "female"},
    {"id": "b", "sex": "female", "father": "g1", "mother": "g2"},
    {"id": "h", "sex": "male"},
    {"id": "e", "sex": "male", "father": "g1", "mother": "g2"},
    {"id": "c1", "sex": "male", "affected": true, "proband": true, "father": "a", "mother": "w"},
    {"id": "c2", "sex": "female", "father": "a", "mother": "w"},
    {"id": "c3", "sex": "female", "affected": true, "father": "a", "mother": "w"},
    {"id": "c4", "sex": "male", "father": "h", "mother": "b"},
    {"id": "c5", "sex": "female", "father": "h", "mother": "b"}
  ],
  "inheritance": "autosomal_recessive", "symbol": "A", "color": "black", "statement": false,
  "show": {
    "numbers": true, "generations": true, "names": true, "genotypes": "auto", "legend": true,
    "carrier_style": "auto"
  },
  "style": {
    "affected": {"fill": "orange!70"},
    "male": {"color": "blue!70!black"},
    "female": {"color": "red!60!black"},
    "couples": {"width": 1.2},
    "descent": {"color": "gray!60!black"},
    "genotypes": {"color": "violet", "size": 8},
    "numbers": {"size": 7, "color": "gray"},
    "generations": {"bold": true}, "c_1": {"width": 1.8},
    "title": {"size": 12, "bold": true}
  }
}
```

- **Direction and place:** generations go from top to bottom and siblings from left to
  right in the order of the list.
- **Show or hide:** `show` turns off the numbers, the generations, the genotypes or the
  legend; `"mode": false`, `"c_4": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("pedigree", spec)` lists the
  names of a figure.
- **Names:** `couples`, `descent`, `individuals`, `g_1`, `a`, `h`, `e`, `c_4`, `legend`,
  `male`, `numbers`, `names`, `genotypes`, `genotype_g1`, `label_g1`, `g_2`, `w`, `b`,
  `c_2`, `female`, `genotype_g2`, `label_g2`, `affected`, `proband`, `generations`,
  `generation_i`, `generation_ii`, `generation_iii`, `title`, `unaffected_male`,
  `unaffected_female`, `male_with_albinism`, `female_with_albinism`, `mode`...
  `rockcompass elements pedigree` lists them all.
