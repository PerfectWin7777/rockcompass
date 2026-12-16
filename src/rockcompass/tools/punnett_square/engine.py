"""Computation for the ``punnett_square`` tool: gametes, offspring, phenotypes and ratios."""

from __future__ import annotations

import itertools
import math
import re
from dataclasses import dataclass, field
from fractions import Fraction
from typing import Any, Dict, List, Optional, Sequence, Tuple

#: an X-linked gene in a genotype: XAXa, X^AX^a, XAY
_X_RE = re.compile(r"X\^?([A-Za-z+])\s*(?:X\^?([A-Za-z+])|(Y))")


@dataclass
class Locus:
    key: str  # gene key: upper-case letter, 'X' for the X-linked gene, or the first allele of a gene
    x_linked: bool
    gene: Any = None  # the Gene description, if given
    order: List[str] = field(default_factory=list)  # alleles from the most dominant


@dataclass
class Parent:
    label: str
    pairs: Dict[str, Tuple[str, str]]  # locus key -> two alleles ('Y' for the male's Y)
    sex: Optional[str]  # 'female', 'male' or None


@dataclass
class Gamete:
    alleles: Tuple[str, ...]  # one allele per locus, in locus order
    freq: Fraction


@dataclass
class Cell:
    row: int
    col: int
    genotype: Tuple[Tuple[str, str], ...]
    text: str
    phenotype: str
    sex: Optional[str]
    prob: Fraction


@dataclass
class Cross:
    loci: List[Locus]
    parents: List[Parent]
    gametes: List[List[Gamete]]
    cells: List[Cell]
    genotypes: List[Tuple[str, Fraction]]
    phenotypes: List[Tuple[str, Fraction]]


def _split_letters(text: str) -> List[Tuple[str, str]]:
    letters = [c for c in text if not c.isspace()]
    if not letters:
        return []
    if len(letters) % 2:
        raise ValueError(f"'{text}' has an odd number of alleles: write two letters per gene, e.g. 'AaBb'")
    pairs = []
    for a, b in zip(letters[0::2], letters[1::2]):
        if not (a.isalpha() and b.isalpha()) or a.upper() != b.upper():
            raise ValueError(f"'{a}{b}' is not a gene: the two alleles use the same letter, e.g. 'Aa'")
        pairs.append((a, b))
    return pairs


def _parse_one(value: Any, genes: Sequence[Any]) -> Tuple[List[Tuple[str, Tuple[str, str], bool]], Optional[str]]:
    """Loci of one parent as (key, alleles, x_linked), and its sex."""
    out: List[Tuple[str, Tuple[str, str], bool]] = []
    sex = None
    if isinstance(value, list):
        for pair in value:
            if not isinstance(pair, (list, tuple)) or len(pair) != 2:
                raise ValueError("an explicit genotype is a list of pairs of alleles, e.g. [['IA', 'i']]")
            a, b = str(pair[0]).strip(), str(pair[1]).strip()
            key = _gene_key_for((a, b), genes)
            out.append((key, (a, b), False))
        return out, sex
    text = str(value).strip()
    m = _X_RE.search(text)
    if m:
        if m.group(3):
            out_x = ("X" + m.group(1), "Y")
            sex = "male"
        else:
            out_x = ("X" + m.group(1), "X" + m.group(2))
            sex = "female"
        rest = (text[:m.start()] + " " + text[m.end():]).strip()
        if _X_RE.search(rest) or "X" in rest.replace("x", "").upper() and "X" in rest:
            raise ValueError(f"'{text}': one X-linked gene at most")
        for a, b in _split_letters(rest):
            out.append((a.upper(), (a, b), False))
        out.append(("X", out_x, True))
        return out, sex
    if re.search(r"Y", text) and not re.search(r"[Yy]{2}|Yy|yY", text):
        raise ValueError(f"'{text}': write an X-linked gene as 'XAXa' or 'XaY'")
    for a, b in _split_letters(text):
        out.append((a.upper(), (a, b), False))
    return out, sex


def _gene_key_for(pair: Tuple[str, str], genes: Sequence[Any]) -> str:
    for g in genes:
        if g.alleles and pair[0] in g.alleles and pair[1] in g.alleles:
            return g.symbol.upper()
    if len(pair[0]) == 1 and len(pair[1]) == 1 and pair[0].upper() == pair[1].upper():
        return pair[0].upper()
    raise ValueError(f"alleles {pair[0]} and {pair[1]}: describe their gene in 'genes' with its 'alleles'")


def parse_parents(spec) -> Tuple[List[Locus], List[Parent]]:
    genes = list(spec.genes)
    parsed = []
    for v in spec.parents:
        try:
            parsed.append(_parse_one(v, genes))
        except ValueError:
            raise
    keys = [[k for k, _p, _x in loci] for loci, _s in parsed]
    if not keys[0]:
        raise ValueError("a parent has no gene")
    if sorted(keys[0]) != sorted(keys[1]):
        raise ValueError(f"the parents do not have the same genes ({', '.join(keys[0])} and {', '.join(keys[1])})")
    if len(set(keys[0])) != len(keys[0]):
        raise ValueError("a gene appears twice in a genotype")
    if len(keys[0]) > 3:
        raise ValueError("three genes at most (an 8 x 8 square)")
    sexes = [s for _l, s in parsed]
    if any(s is not None for s in sexes) and sorted(map(str, sexes)) != ["female", "male"]:
        raise ValueError("with an X-linked gene, one parent is a female (XAXa) and the other a male (XAY)")
    gene_by = {g.symbol.upper(): g for g in genes}
    for g in genes:
        if g.symbol.upper() not in keys[0]:
            raise ValueError(f"gene '{g.symbol}' is described but absent from the genotypes")
    loci = []
    for key, _pair, xl in parsed[0][0]:
        g = gene_by.get(key)
        order: List[str] = list(g.alleles) if (g is not None and g.alleles) else []
        loci.append(Locus(key, xl, g, order))
    labels = list(spec.parent_labels) if spec.parent_labels else ["Parent 1", "Parent 2"]
    parents = []
    for i, (loc, sex) in enumerate(parsed):
        if spec.parent_labels is None and sex is not None:
            labels[i] = "Mother" if sex == "female" else "Father"
        parents.append(Parent(labels[i], {k: p for k, p, _x in loc}, sex))
    for lo in loci:
        if lo.order:
            for p in parents:
                for a in p.pairs[lo.key]:
                    if a not in lo.order:
                        raise ValueError(f"allele '{a}' is not among the alleles of gene '{lo.key}'")
    return loci, parents


# ---------------------------------------------------------------------------
# dominance and phenotypes

def _rank(lo: Locus, allele: str) -> Tuple[int, str]:
    if lo.x_linked and allele == "Y":
        return (99, allele)
    a = allele[1:] if lo.x_linked else allele
    if lo.order:
        return (lo.order.index(allele), allele)
    return (0 if a[:1].isupper() else 1, a)


def canonical(lo: Locus, pair: Tuple[str, str]) -> Tuple[str, str]:
    return tuple(sorted(pair, key=lambda a: _rank(lo, a)))  # type: ignore[return-value]


def _codominant(lo: Locus, a: str, b: str) -> bool:
    g = lo.gene
    if g is None:
        return False
    if g.codominant:
        for pair in g.codominant:
            if set(pair) == {a, b}:
                return True
    return False


def _allele_token(lo: Locus, a: str) -> str:
    """Phenotype word of an allele expressed alone."""
    g = lo.gene
    core = a[1:] if lo.x_linked else a
    if g is not None and g.phenotypes and a in g.phenotypes:
        return g.phenotypes[a]
    if g is not None and not g.alleles:
        if core[:1].isupper() and g.dominant:
            return g.dominant
        if core[:1].islower() and g.recessive:
            return g.recessive
    return core


def _named(lo: Locus) -> bool:
    g = lo.gene
    return bool(g is not None and (g.dominant or g.recessive or g.intermediate or g.phenotypes))


def locus_phenotype(lo: Locus, pair: Tuple[str, str]) -> str:
    a, b = canonical(lo, pair)
    if lo.x_linked and b == "Y":  # hemizygous male
        return _allele_token(lo, a)
    if a == b:
        return _allele_token(lo, a)
    mode = lo.gene.mode if lo.gene is not None else "complete"
    if lo.order:
        if _codominant(lo, a, b) or mode == "codominant":
            ta, tb = _allele_token(lo, a), _allele_token(lo, b)
            return ta + tb if len(ta) == 1 and len(tb) == 1 else f"{ta} and {tb}"
        return _allele_token(lo, a)
    if mode == "complete":
        return _allele_token(lo, a)
    if mode == "incomplete":
        g = lo.gene
        if g is not None and g.intermediate:
            return g.intermediate
        return a + b if not lo.x_linked else a[1:] + b[1:]
    ta, tb = _allele_token(lo, a), _allele_token(lo, b)
    return f"{ta},{tb}" if not _named(lo) else f"{ta} and {tb}"


def phenotype(loci: List[Locus], genotype: Sequence[Tuple[str, str]]) -> Tuple[str, Optional[str]]:
    tokens = []
    named = []
    sex = None
    for lo, pair in zip(loci, genotype):
        if lo.x_linked:
            sex = "male" if "Y" in pair else "female"
        tokens.append(locus_phenotype(lo, pair))
        named.append(_named(lo))
    if not any(named):
        text = "[" + " ".join(tokens) + "]"
    else:
        text = ", ".join(t if n else f"[{t}]" for t, n in zip(tokens, named))
    if sex:
        text = f"{sex} {text}"
    return text, sex


# ---------------------------------------------------------------------------
# the cross

def gametes(loci: List[Locus], parent: Parent, merge: bool) -> List[Gamete]:
    choices = [parent.pairs[lo.key] for lo in loci]
    n = len(loci)
    out: List[Gamete] = []
    for combo in itertools.product(*choices):
        f = Fraction(1, 2 ** n)
        if merge:
            for g in out:
                if g.alleles == combo:
                    g.freq += f
                    break
            else:
                out.append(Gamete(tuple(combo), f))
        else:
            out.append(Gamete(tuple(combo), f))
    return out


def genotype_text(loci: List[Locus], genotype: Sequence[Tuple[str, str]]) -> str:
    return "".join(a + b for a, b in genotype)


def ratio(values: Sequence[Fraction]) -> List[int]:
    if not values:
        return []
    lcm = 1
    for v in values:
        lcm = lcm * v.denominator // math.gcd(lcm, v.denominator)
    ints = [int(v * lcm) for v in values]
    g = 0
    for i in ints:
        g = math.gcd(g, i)
    return [i // g for i in ints]


def compute(spec) -> Cross:
    loci, parents = parse_parents(spec)
    gs = [gametes(loci, p, spec.merge_gametes) for p in parents]
    cells: List[Cell] = []
    geno: Dict[Tuple[Tuple[str, str], ...], Fraction] = {}
    phen: Dict[str, Fraction] = {}
    for i, g1 in enumerate(gs[0]):
        for j, g2 in enumerate(gs[1]):
            gt = tuple(canonical(lo, (a, b)) for lo, a, b in zip(loci, g1.alleles, g2.alleles))
            ph, sex = phenotype(loci, gt)
            prob = g1.freq * g2.freq
            cells.append(Cell(i, j, gt, genotype_text(loci, gt), ph, sex, prob))
            geno[gt] = geno.get(gt, Fraction(0)) + prob
            phen[ph] = phen.get(ph, Fraction(0)) + prob

    def gkey(item):
        gt = item[0]
        return tuple(r for lo, pair in zip(loci, gt) for r in (_rank(lo, pair[0]), _rank(lo, pair[1])))

    genotypes = [(genotype_text(loci, gt), f) for gt, f in sorted(geno.items(), key=gkey)]
    order = {c.phenotype: k for k, c in enumerate(cells)}
    phenotypes = sorted(phen.items(), key=lambda kv: (-kv[1], order[kv[0]]))
    return Cross(loci, parents, gs, cells, genotypes, phenotypes)


def _frac(f: Fraction) -> str:
    return f"{f.numerator}/{f.denominator}" if f.denominator != 1 else str(f.numerator)


def facts(spec) -> Dict[str, Any]:
    c = compute(spec)
    gr = ratio([f for _g, f in c.genotypes])
    pr = ratio([f for _p, f in c.phenotypes])
    return {
        "parents": [{"label": p.label, "genotype": genotype_text(c.loci, [p.pairs[lo.key] for lo in c.loci]),
                     "sex": p.sex,
                     "phenotype": phenotype(c.loci, [canonical(lo, p.pairs[lo.key]) for lo in c.loci])[0]}
                    for p in c.parents],
        "genes": [{"key": lo.key, "x_linked": lo.x_linked,
                   "mode": lo.gene.mode if lo.gene is not None else "complete"} for lo in c.loci],
        "gametes": [[{"gamete": "".join(g.alleles), "frequency": _frac(g.freq)} for g in gs] for gs in c.gametes],
        "square_size": [len(c.gametes[0]), len(c.gametes[1])],
        "cells": [{"row": cl.row + 1, "col": cl.col + 1, "genotype": cl.text, "phenotype": cl.phenotype,
                   "probability": _frac(cl.prob)} for cl in c.cells],
        "genotypes": [{"genotype": g, "probability": _frac(f), "ratio": r} for (g, f), r in zip(c.genotypes, gr)],
        "phenotypes": [{"phenotype": p, "probability": _frac(f), "ratio": r} for (p, f), r in zip(c.phenotypes, pr)],
        "genotypic_ratio": ":".join(map(str, gr)),
        "phenotypic_ratio": ":".join(map(str, pr)),
    }
