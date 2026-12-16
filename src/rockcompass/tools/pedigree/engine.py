"""Generations, layout and analysis of a pedigree (no drawing here).

The analysis is exact: for a mode of inheritance, every individual gets the
set of genotypes that its phenotype allows, and the families (father, mother,
child) are constraints between them. A mode can explain the tree when the
constraints have a solution, found by propagation and backtracking; the
genotypes of an individual are the values it takes in some solution.
Penetrance is assumed complete and no new mutation is assumed.
"""

from __future__ import annotations

from typing import Any, Dict, FrozenSet, List, Optional, Sequence, Set, Tuple

from .schema import MODES

ROMAN = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII")

MODE_NAMES = {
    "autosomal_recessive": "autosomal recessive",
    "autosomal_dominant": "autosomal dominant",
    "x_linked_recessive": "X-linked recessive",
    "x_linked_dominant": "X-linked dominant",
    "y_linked": "Y-linked",
    "mitochondrial": "mitochondrial",
}


def roman(g: int) -> str:
    return ROMAN[g] if g < len(ROMAN) else str(g + 1)


# -- structure --------------------------------------------------------------

def unions(spec) -> List[Tuple[str, str]]:
    """Every couple, as (partner 1, partner 2): parents of children first, then the declared couples."""
    out: List[Tuple[str, str]] = []
    seen: Set[FrozenSet[str]] = set()
    for p in spec.individuals:
        if p.father is not None:
            key = frozenset((p.father, p.mother))
            if key not in seen:
                seen.add(key)
                out.append((p.father, p.mother))
    for c in spec.couples:
        key = frozenset(c.partners)
        if key not in seen:
            seen.add(key)
            out.append((c.partners[0], c.partners[1]))
    return out


def consanguineous(spec) -> Set[FrozenSet[str]]:
    return {frozenset(c.partners) for c in spec.couples if c.consanguineous}


def generations(spec) -> Dict[str, int]:
    """Generation of each individual: one below its lower parent; people who marry in take their partner's."""
    ids = [p.id for p in spec.individuals]
    by = {p.id: p for p in spec.individuals}
    gen = {i: 0 for i in ids}
    us = unions(spec)
    limit = len(ids) + 1
    changed = True
    while changed:
        changed = False
        for p in spec.individuals:
            if p.father is not None:
                g = max(gen[p.father], gen[p.mother]) + 1
                if g > gen[p.id]:
                    gen[p.id] = g
                    changed = True
        for a, b in us:
            for x, y in ((a, b), (b, a)):
                if by[x].father is None and gen[x] < gen[y]:
                    gen[x] = gen[y]
                    changed = True
        if max(gen.values()) > limit:
            raise ValueError("the tree has a loop: someone is their own ancestor")
    # a founder who only married into a lower generation stays with the partner; shift so the top is 0
    low = min(gen.values())
    return {i: g - low for i, g in gen.items()}


class Layout:
    """Positions of the individuals, in units of the spacing between two symbols."""

    def __init__(self, spec) -> None:
        self.spec = spec
        self.by = {p.id: p for p in spec.individuals}
        self.gen = generations(spec)
        self.unions = unions(spec)
        self.n_gen = max(self.gen.values()) + 1
        self.partners: Dict[str, List[str]] = {p.id: [] for p in spec.individuals}
        for a, b in self.unions:
            self.partners[a].append(b)
            self.partners[b].append(a)
        self.children: Dict[FrozenSet[str], List[str]] = {}
        for p in spec.individuals:
            if p.father is not None:
                self.children.setdefault(frozenset((p.father, p.mother)), []).append(p.id)
        self.rows: List[List[str]] = []
        self.gap: Dict[str, float] = {}  # gap to the left neighbour
        self.x: Dict[str, float] = {}
        self._order()
        self._place()
        self.number = {}
        for g, row in enumerate(self.rows):
            for k, i in enumerate(row, 1):
                self.number[i] = f"{roman(g)}-{k}"

    # ordering of each row
    def _order(self) -> None:
        spec, by, gen = self.spec, self.by, self.gen
        order_input = {p.id: k for k, p in enumerate(spec.individuals)}
        placed: Set[str] = set()

        def married_in(i: str) -> List[str]:
            return [s for s in self.partners[i] if by[s].father is None and gen[s] == gen[i] and s not in placed]

        for g in range(self.n_gen):
            row: List[str] = []
            gaps: List[float] = []
            if g == 0 or not self.rows:
                groups = [[p.id] for p in spec.individuals if gen[p.id] == g and by[p.id].father is None]
            else:
                pos = {i: k for r in self.rows for k, i in enumerate(r)}
                fams = []
                for key, kids in self.children.items():
                    kids = [k for k in kids if gen[k] == g]
                    if kids:
                        a, b = tuple(key)
                        fams.append(((pos.get(a, 0) + pos.get(b, 0)) / 2, min(order_input[k] for k in kids), kids))
                fams.sort(key=lambda t: (t[0], t[1]))
                groups = [f[2] for f in fams]
                # children who marry into a neighbouring family go to the facing edge
                where = {k: n for n, grp in enumerate(groups) for k in grp}
                for n, grp in enumerate(groups):
                    def side(k: str) -> int:
                        s = [where[q] for q in self.partners[k] if q in where and where[q] != n]
                        if not s:
                            return 0
                        return -1 if min(s) < n else 1
                    grp.sort(key=side)
                rest = [p.id for p in spec.individuals if gen[p.id] == g and p.id not in where]
                groups += [[i] for i in rest]
            for n, grp in enumerate(groups):
                first = True
                for i in grp:
                    if i in placed:
                        continue
                    row.append(i)
                    gaps.append(0.0 if not row[:-1] else (1.6 if first else 1.0))
                    placed.add(i)
                    first = False
                    for s in married_in(i):
                        row.append(s)
                        gaps.append(1.0)
                        placed.add(s)
            self.rows.append(row)
            for i, gp in zip(row, gaps):
                self.gap[i] = gp

    def _greedy(self, row: List[str], desired: Dict[str, float]) -> None:
        prev = None
        for i in row:
            x = desired[i]
            if prev is not None:
                x = max(x, self.x[prev] + max(self.gap[i], 1.0))
            self.x[i] = x
            prev = i

    def _place(self) -> None:
        for row in self.rows:
            x = 0.0
            for k, i in enumerate(row):
                x += self.gap[i] if k else 0.0
                self.x[i] = x
        for _ in range(3):
            self._down()
            self._up()
        self._down()
        low = min(self.x.values())
        for i in self.x:
            self.x[i] -= low

    def _down(self) -> None:
        for g in range(1, self.n_gen):
            row = self.rows[g]
            desired = {i: self.x[i] for i in row}
            # blocks: a run of siblings of one family with the people married to them
            blocks: List[List[str]] = []
            for i in row:
                p = self.by[i]
                key = frozenset((p.father, p.mother)) if p.father else None
                if blocks and key is not None and blocks[-1][0] == key:
                    blocks[-1][1].append(i)
                elif key is not None:
                    blocks.append([key, [i]])
                elif blocks and blocks[-1][0] is not None and any(i in self.partners[q] for q in blocks[-1][1]):
                    blocks[-1][1].append(i)
                else:
                    blocks.append([None, [i]])
            for key, members in blocks:
                if key is None:
                    continue
                a, b = tuple(key)
                centre = (self.x[a] + self.x[b]) / 2
                offs, o = [], 0.0
                for k, i in enumerate(members):
                    if k:
                        o += max(self.gap[i], self.x[i] - self.x[members[k - 1]])
                    offs.append(o)
                kids = [o for o, i in zip(offs, members) if self.by[i].father is not None
                        and frozenset((self.by[i].father, self.by[i].mother)) == key]
                c0 = (min(kids) + max(kids)) / 2
                for o, i in zip(offs, members):
                    desired[i] = centre - c0 + o
            self._greedy(row, desired)

    def _up(self) -> None:
        for g in range(self.n_gen - 2, -1, -1):
            row = self.rows[g]
            shift: Dict[str, List[float]] = {}
            for (a, b) in self.unions:
                kids = [k for k in self.children.get(frozenset((a, b)), []) if self.gen[k] == g + 1]
                if not kids or self.gen[a] != g or self.gen[b] != g:
                    continue
                xs = [self.x[k] for k in kids]
                d = (min(xs) + max(xs)) / 2 - (self.x[a] + self.x[b]) / 2
                shift.setdefault(a, []).append(d)
                shift.setdefault(b, []).append(d)
            desired = {i: self.x[i] + (sum(shift[i]) / len(shift[i]) if i in shift else 0.0) for i in row}
            self._greedy(row, desired)


# -- genetics ---------------------------------------------------------------

def domain(mode: str, sex: str, sym: str) -> List[str]:
    A, a = sym, sym.lower()
    if mode.startswith("autosomal"):
        return [A + A, A + a, a + a]
    if mode.startswith("x_linked"):
        fem = [f"X{A}X{A}", f"X{A}X{a}", f"X{a}X{a}"]
        mal = [f"X{A}Y", f"X{a}Y"]
        return fem if sex == "female" else mal if sex == "male" else fem + mal
    if mode == "y_linked":
        return ["Y+", "Y-"] if sex == "male" else ["-"] if sex == "female" else ["Y+", "Y-", "-"]
    return ["M+", "M-"]


def _alleles_x(g: str, sym: str) -> List[str]:
    """The two sex chromosomes of an X-linked genotype, as allele letters ('Y' for the Y chromosome)."""
    body = g[1:]
    if g.endswith("Y"):
        return [body[: -1], "Y"]
    k = body.index("X")
    return [body[:k], body[k + 1:]]


def is_affected(mode: str, g: str, sym: str) -> bool:
    A = sym
    if mode == "autosomal_recessive":
        return A not in (g[: len(A)], g[len(A):])
    if mode == "autosomal_dominant":
        return A in (g[: len(A)], g[len(A):])
    if mode == "x_linked_recessive":
        return A not in [x for x in _alleles_x(g, sym) if x != "Y"]
    if mode == "x_linked_dominant":
        return A in _alleles_x(g, sym)
    if mode == "y_linked":
        return g == "Y+"
    return g == "M+"


def is_carrier(mode: str, g: str, sym: str) -> bool:
    """A heterozygote who does not show the trait."""
    if mode.startswith("autosomal"):
        het = g[: len(sym)] != g[len(sym):]
    elif mode.startswith("x_linked"):
        al = _alleles_x(g, sym)
        het = "Y" not in al and al[0] != al[1]
    else:
        return False
    return het and not is_affected(mode, g, sym)


def offspring(mode: str, gf: str, gm: str, sex: str, sym: str) -> Set[str]:
    A, a = sym, sym.lower()
    out: Set[str] = set()
    if mode.startswith("autosomal"):
        f = [gf[: len(A)], gf[len(A):]]
        m = [gm[: len(A)], gm[len(A):]]
        for x in f:
            for y in m:
                out.add(x + y if x == A or y != A else y + x)
        return out
    if mode.startswith("x_linked"):
        f = _alleles_x(gf, sym)  # [X allele, 'Y']
        m = _alleles_x(gm, sym)
        if sex in ("female", "unknown"):
            for y in m:
                pair = sorted([f[0], y], key=lambda t: t != A)
                out.add(f"X{pair[0]}X{pair[1]}")
        if sex in ("male", "unknown"):
            for y in m:
                out.add(f"X{y}Y")
        return out
    if mode == "y_linked":
        if sex in ("male", "unknown"):
            out.add(gf)
        if sex in ("female", "unknown"):
            out.add("-")
        return out
    return {gm}


class Problem:
    def __init__(self, spec, mode: str) -> None:
        self.spec, self.mode, self.sym = spec, mode, spec.symbol
        self.ids = [p.id for p in spec.individuals]
        self.sex = {p.id: p.sex for p in spec.individuals}
        self.trios = [(p.father, p.mother, p.id) for p in spec.individuals if p.father is not None]
        self.by_var: Dict[str, List[int]] = {i: [] for i in self.ids}
        for k, (f, m, c) in enumerate(self.trios):
            for v in (f, m, c):
                self.by_var[v].append(k)
        self.dom: Dict[str, Set[str]] = {}
        for p in spec.individuals:
            d = set(domain(mode, p.sex, self.sym))
            d = {g for g in d if is_affected(mode, g, self.sym) == p.affected}
            if p.carrier:
                d = {g for g in d if is_carrier(mode, g, self.sym)}
            self.dom[p.id] = d

    def _propagate(self, dom: Dict[str, Set[str]], queue: Optional[List[int]] = None) -> bool:
        pending = set(range(len(self.trios))) if queue is None else set(queue)
        while pending:
            k = pending.pop()
            f, m, c = self.trios[k]
            sf, sm, sc = set(), set(), set()
            for gf in dom[f]:
                for gm in dom[m]:
                    kids = offspring(self.mode, gf, gm, self.sex[c], self.sym) & dom[c]
                    if kids:
                        sf.add(gf)
                        sm.add(gm)
                        sc |= kids
            for v, s in ((f, sf), (m, sm), (c, sc)):
                if not s:
                    return False
                if s != dom[v]:
                    dom[v] = s
                    pending.update(self.by_var[v])
        return True

    def solve(self, dom: Optional[Dict[str, Set[str]]] = None) -> Optional[Dict[str, str]]:
        dom = {k: set(v) for k, v in (dom or self.dom).items()}
        if any(not v for v in dom.values()) or not self._propagate(dom):
            return None
        return self._search(dom)

    def _search(self, dom: Dict[str, Set[str]]) -> Optional[Dict[str, str]]:
        open_ = [v for v in self.ids if len(dom[v]) > 1]
        if not open_:
            return {v: next(iter(dom[v])) for v in self.ids}
        v = min(open_, key=lambda t: len(dom[t]))
        for g in sorted(dom[v]):
            d2 = {k: set(s) for k, s in dom.items()}
            d2[v] = {g}
            if self._propagate(d2, self.by_var[v]):
                r = self._search(d2)
                if r is not None:
                    return r
        return None

    def possible_genotypes(self) -> Optional[Dict[str, List[str]]]:
        base = {k: set(v) for k, v in self.dom.items()}
        if any(not v for v in base.values()) or not self._propagate(base):
            return None
        if self._search(base) is None:
            return None
        out: Dict[str, List[str]] = {}
        order = domain(self.mode, "unknown", self.sym)
        for v in self.ids:
            ok = []
            for g in sorted(base[v], key=order.index):
                d2 = {k: set(s) for k, s in base.items()}
                d2[v] = {g}
                if self._propagate(d2, self.by_var[v]) and self._search(d2) is not None:
                    ok.append(g)
            out[v] = ok
        return out


def _reason(spec, mode: str, num: Dict[str, str]) -> str:
    """A short explanation of why a mode cannot explain the tree."""
    by = {p.id: p for p in spec.individuals}
    N = num.get
    for p in spec.individuals:
        if p.carrier:
            if mode in ("autosomal_dominant", "x_linked_dominant", "y_linked", "mitochondrial"):
                return f"{N(p.id)} is a healthy carrier, which this mode does not allow"
            if mode == "x_linked_recessive" and p.sex == "male":
                return f"{N(p.id)} is a carrier male, but a male has one X"
    if mode == "y_linked":
        for p in spec.individuals:
            if p.affected and p.sex == "female":
                return f"{N(p.id)} is an affected female"
    for p in spec.individuals:
        if p.father is None:
            continue
        f, m = by[p.father], by[p.mother]
        c = p
        if mode == "autosomal_dominant" and c.affected and not f.affected and not m.affected:
            return f"{N(c.id)} is affected but neither parent is"
        if mode == "autosomal_recessive" and not c.affected and f.affected and m.affected:
            return f"{N(c.id)} is unaffected but both parents are affected"
        if mode == "x_linked_recessive":
            if c.sex == "female" and c.affected and not f.affected:
                return f"{N(c.id)} is an affected daughter of an unaffected father"
            if c.sex == "male" and not c.affected and m.affected:
                return f"{N(c.id)} is an unaffected son of an affected mother"
            if c.affected and not f.affected and not m.affected and c.sex == "female":
                return f"{N(c.id)} is an affected daughter of an unaffected father"
        if mode == "x_linked_dominant":
            if c.sex == "female" and not c.affected and f.affected:
                return f"{N(c.id)} is an unaffected daughter of an affected father"
            if c.sex == "male" and c.affected and not m.affected:
                return f"{N(c.id)} is an affected son of an unaffected mother"
            if c.affected and not f.affected and not m.affected:
                return f"{N(c.id)} is affected but neither parent is"
        if mode == "y_linked" and c.sex == "male" and c.affected != f.affected:
            return f"{N(c.id)} and his father {N(f.id)} differ, but a son gets his father's Y"
        if mode == "mitochondrial" and c.affected != m.affected:
            return f"{N(c.id)} and the mother {N(m.id)} differ, but a child gets the mother's mitochondria"
    return "the genotypes cannot all be chosen to fit the tree"


def analyse(spec, num: Dict[str, str]) -> Dict[str, Dict[str, Any]]:
    out = {}
    for mode in MODES:
        sol = Problem(spec, mode).solve()
        out[mode] = {"possible": sol is not None, "reason": None if sol is not None else _reason(spec, mode, num)}
    return out


def genotype_label(mode: str, options: Sequence[str], sym: str) -> str:
    """Plain-text label of a set of possible genotypes: 'Aa', 'A_' (AA or Aa), 'AA/aa'."""
    if not options or mode in ("y_linked", "mitochondrial"):
        return ""
    A, a = sym, sym.lower()
    s = set(options)
    if len(s) == 1:
        return options[0]
    if s == {A + A, A + a}:
        return A + "_"
    if s == {f"X{A}X{A}", f"X{A}X{a}"}:
        return f"X{A}X_"
    if len(s) >= 3:
        return "?"
    return "/".join(options)


def facts(spec, layout: Layout, analysis: Dict[str, Dict[str, Any]],
          genotypes: Optional[Dict[str, List[str]]]) -> Dict[str, Any]:
    num = layout.number
    out: Dict[str, Any] = {
        "trait": spec.trait,
        "generations": layout.n_gen,
        "individuals": [
            {"id": p.id, "number": num[p.id], "generation": roman(layout.gen[p.id]), "sex": p.sex,
             "affected": p.affected, "carrier": p.carrier, "deceased": p.deceased,
             "father": num.get(p.father) if p.father else None,
             "mother": num.get(p.mother) if p.mother else None, "name": p.name}
            for p in sorted(spec.individuals, key=lambda q: (layout.gen[q.id], layout.x[q.id]))],
        "couples": [[num[a], num[b]] for a, b in layout.unions],
        "modes": {MODE_NAMES[m]: v for m, v in analysis.items()},
        "possible_modes": [MODE_NAMES[m] for m, v in analysis.items() if v["possible"]],
    }
    if spec.inheritance:
        out["inheritance"] = MODE_NAMES[spec.inheritance]
        out["inheritance_possible"] = analysis[spec.inheritance]["possible"]
        if genotypes is not None:
            out["genotypes"] = {num[i]: {"possible": g, "label": genotype_label(spec.inheritance, g, spec.symbol)}
                                for i, g in sorted(genotypes.items(), key=lambda t: (layout.gen[t[0]], layout.x[t[0]]))}
    return out
