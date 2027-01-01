# `punnett_square`: Punnett squares and genetic crosses

Draws the Punnett square of a cross between two parents: the gametes of each
parent with their frequencies, every offspring genotype in its cell coloured
by phenotype, and the table of genotypic and phenotypic probabilities with
the ratios (3:1, 9:3:3:1, 1:2:1, ...). It handles one to three genes
(independent assortment), complete and incomplete dominance, codominance,
multiple alleles (ABO blood groups) and X-linked genes.

## Writing genotypes

| Case | Example | Notes |
|---|---|---|
| Autosomal genes | `"Aa"`, `"AaBb"`, `"AaBbCc"` | one letter per gene, upper case = dominant allele |
| A cross in one string | `"Aa x aa"` (also `×` or `*`) | instead of a list of two parents |
| X-linked gene | `"XAXa"` (female), `"XaY"` (male) | `"XRXr"`, `"X^A X^a"` also work; one parent must be female and the other male |
| Autosomal and X-linked together | `"Bb XAXa"` and `"bb XaY"` | |
| Several alleles | `[["IA", "i"]]` | one pair of alleles per gene, with the gene described in `genes` |

With an X-linked gene the parents are labelled Mother and Father, otherwise
Parent 1 and Parent 2 (change them with `parent_labels`).

## Specification

```json
{"title": "Dihybrid cross of peas",
 "parents": ["RrYy", "RrYy"],
 "genes": [{"symbol": "R", "name": "seed shape", "dominant": "round", "recessive": "wrinkled"},
           {"symbol": "Y", "name": "seed colour", "dominant": "yellow", "recessive": "green"}]}
```

| Field | Meaning | Default |
|---|---|---|
| `parents` | the two genotypes, as a list or as `"Aa x aa"` (aliases `cross`, `genotypes`) | required |
| `parent_labels` | names of the two parents (aliases `labels`, `names`) | Parent 1 / Parent 2, or Mother / Father |
| `genes` | up to 3 descriptions of how each gene acts (aliases `characters`, `traits`, `loci`) | none: phenotypes are written `[A b]` |
| `merge_gametes` | list each kind of gamete once with its frequency; `false` repeats them (`AA` gives `A` and `A`) | `true` |
| `statement` | an exercise: the gametes and an empty square, with blanks for the genotypes, phenotypes and ratios | `false` |
| `cell` | size of a cell in cm, 0.9 to 3 | 2.0, 1.75 or 1.4 by square size |
| `title` | title above the figure | "P1 genotype × P2 genotype" |
| `show.gametes` | gametes and their frequencies | `true` |
| `show.phenotypes` | phenotype under the genotype in each cell | `true` |
| `show.colors` | colour cells by phenotype | `true` |
| `show.ratios` | table of probabilities and ratios | `true` |
| `show.probabilities` | probability of each cell in its corner | `false` |

A gene in `genes`:

| Field | Meaning |
|---|---|
| `symbol` | the letter of the gene (`"A"` for A and a, `"I"` for IA, IB, i), or `"X"` for the X-linked gene |
| `name` | the character, e.g. `"seed shape"` |
| `mode` | `"complete"` (default), `"incomplete"` (the heterozygote is intermediate) or `"codominant"` (both alleles show) |
| `dominant`, `recessive` | phenotypes, e.g. `"round"` and `"wrinkled"` |
| `intermediate` | phenotype of the heterozygote with incomplete dominance, e.g. `"pink"` |
| `alleles` | for several alleles, from the most dominant to the most recessive: `["IA", "IB", "i"]` |
| `codominant` | pairs of codominant alleles: `[["IA", "IB"]]` |
| `phenotypes` | phenotype of each allele: `{"IA": "A", "IB": "B", "i": "O"}` |

With an X-linked gene the phenotype is prefixed with the sex: `female red
eyes`, `male white eyes`.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Facts

`parents` (label, genotype, sex, phenotype), `genes`, `gametes` (per parent,
each gamete with its frequency), `square_size` (rows, columns), `cells` (row,
col, genotype, phenotype, probability), `genotypes` and `phenotypes` (with
probability and ratio), `genotypic_ratio` and `phenotypic_ratio`. With
`"statement": true` the facts hold the answers.

## Examples

Monohybrid cross with the probability of each cell:

```json
{"parents": "Pp x Pp",
 "genes": [{"symbol": "P", "dominant": "purple", "recessive": "white"}],
 "show": {"probabilities": true}}
```

X-linked eye colour in Drosophila:

```json
{"parents": ["XRXr", "XrY"],
 "genes": [{"symbol": "X", "dominant": "red eyes", "recessive": "white eyes"}]}
```

ABO blood groups:

```json
{"parents": [[["IA", "i"]], [["IB", "i"]]],
 "genes": [{"symbol": "I", "alleles": ["IA", "IB", "i"], "codominant": [["IA", "IB"]],
            "phenotypes": {"IA": "A", "IB": "B", "i": "O"}}]}
```

Incomplete dominance in snapdragons:

```json
{"parents": "Rr x Rr",
 "genes": [{"symbol": "R", "mode": "incomplete", "dominant": "red",
            "intermediate": "pink", "recessive": "white"}]}
```

An exercise for students:

```json
{"parents": ["AaBb", "Aabb"], "statement": true}
```

## Complete example and appearance

**Required:** `parents`, two genotypes. Everything else has a default.

```json
{
  "title": "Dihybrid cross of peas (Mendel)", "parents": ["RrYy", "RrYy"],
  "genes": [
    {
      "symbol": "R", "name": "seed shape", "mode": "complete", "dominant": "round",
      "recessive": "wrinkled"
    },
    {"symbol": "Y", "name": "seed colour", "dominant": "yellow", "recessive": "green"}
  ],
  "merge_gametes": true, "statement": false,
  "show": {"gametes": true, "phenotypes": true, "colors": true, "ratios": true, "probabilities": false},
  "style": {
    "round_yellow": {"fill": "yellow!45"},
    "round_green": {"fill": "green!30"},
    "wrinkled_yellow": {"fill": "orange!30"},
    "wrinkled_green": {"fill": "teal!30"},
    "genotypes": {"bold": true},
    "phenotypes": {"size": 7, "italic": true, "color": "black"},
    "gametes": {"color": "blue!80!black"},
    "frame": {"width": 1.6}, "grid": {"color": "gray"}, "title": {"size": 12}
  }
}
```

- **Direction and place:** the first parent is written above, the second on the left;
  swap them in the list to exchange the gametes.
- **Show or hide:** `show` turns off the gametes, the phenotypes, the colours or the
  ratios; `"genotypes": false` leaves the table to fill in.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("punnett_square", spec)` lists
  the names of a figure.
- **Names:** `gametes`, `colors`, `ratios`, `round_yellow`, `phenotypes`, `genotypes`,
  `probabilities`, `RRYY`, `phenotype_round_yellow`, `RRYy`, `RrYY`, `RrYy`,
  `round_green`, `RRyy`, `phenotype_round_green`, `rryy`, `wrinkled_yellow`, `rrYY`,
  `phenotype_wrinkled_yellow`, `rrYy`, `wrinkled_green`, `phenotype_wrinkled_green`,
  `grid`, `frame`, `RY`, `frequencies`, `Ry`, `rY`, `ry`, `parents`, `parent_2`,
  `parent_1`, `title`, `rules`.
