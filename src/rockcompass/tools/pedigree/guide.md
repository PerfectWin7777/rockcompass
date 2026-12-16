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
