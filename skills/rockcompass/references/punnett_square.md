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
