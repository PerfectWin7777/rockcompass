"""A SMILES reader: atoms, bonds, charges, implicit hydrogens, rings and aromaticity.

It reads the SMILES that chemistry courses and databases use: the organic
subset (B C N O P S F Cl Br I and their aromatic forms), bracket atoms
(``[NH4+]``, ``[O-]``, ``[nH]``, ``[13C]``, ``[Na+]``), bonds ``- = # :``, branches,
ring closures (``1``...``9``, ``%10``...), and ``.`` between separate species.
Stereo marks (``@``, ``/``, ``\\``) are read and ignored. Aromatic rings are
kekulized so every atom gets its true hydrogen count.
"""

import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set, Tuple

from .elements import ELEMENTS

ORGANIC = {"B": (3,), "C": (4,), "N": (3, 5), "O": (2,), "P": (3, 5), "S": (2, 4, 6),
           "F": (1,), "Cl": (1,), "Br": (1,), "I": (1,)}
AROMATIC = {"b": "B", "c": "C", "n": "N", "o": "O", "p": "P", "s": "S"}
BRACKET_AROMATIC = {"b": "B", "c": "C", "n": "N", "o": "O", "p": "P", "s": "S", "se": "Se", "as": "As", "te": "Te"}


class SmilesError(ValueError):
    pass


@dataclass
class Atom:
    index: int
    element: str
    aromatic: bool = False
    charge: int = 0
    hydrogens: int = 0           # implicit + bracket hydrogens
    bracket: bool = False
    isotope: Optional[int] = None
    explicit_h: Optional[int] = None


@dataclass
class Bond:
    a: int
    b: int
    order: int                   # 1, 2 or 3 after kekulization
    aromatic: bool = False

    def other(self, i: int) -> int:
        return self.b if i == self.a else self.a


@dataclass
class Molecule:
    atoms: List[Atom] = field(default_factory=list)
    bonds: List[Bond] = field(default_factory=list)
    smiles: str = ""

    def neighbors(self, i: int) -> List[Tuple[int, Bond]]:
        return [(bd.other(i), bd) for bd in self.bonds if i in (bd.a, bd.b)]

    def bond(self, i: int, j: int) -> Optional[Bond]:
        for bd in self.bonds:
            if {bd.a, bd.b} == {i, j}:
                return bd
        return None

    def components(self) -> List[List[int]]:
        seen: Set[int] = set()
        out = []
        for atom in self.atoms:
            if atom.index in seen:
                continue
            stack, comp = [atom.index], []
            seen.add(atom.index)
            while stack:
                i = stack.pop()
                comp.append(i)
                for j, _ in self.neighbors(i):
                    if j not in seen:
                        seen.add(j)
                        stack.append(j)
            out.append(sorted(comp))
        return out


_TOKEN = re.compile(r"""
    (?P<bracket>\[[^\]]*\])
  | (?P<organic>Cl|Br|[BCNOPSFI])
  | (?P<arom>[bcnops])
  | (?P<bond>[-=\#:$/\\])
  | (?P<open>\()
  | (?P<close>\))
  | (?P<ring>%\d\d|\d)
  | (?P<dot>\.)
""", re.X)
_BRACKET = re.compile(r"^\[(?P<iso>\d+)?(?P<el>[A-Z][a-z]?|se|as|te|[bcnops])(?P<chir>@{1,2}(?:TH[12]|AL[12]|SP[1-3]|TB\d+|OH\d+)?)?"
                      r"(?P<h>H\d*)?(?P<charge>[+-]+\d*|[+-]\d+)?(?P<cls>:\d+)?\]$")


def parse_smiles(text: str) -> Molecule:
    text = text.strip()
    if not text:
        raise SmilesError("empty SMILES")
    mol = Molecule(smiles=text)
    stack: List[int] = []
    prev: Optional[int] = None
    pending_bond: Optional[str] = None
    rings: Dict[str, Tuple[int, Optional[str]]] = {}
    pos = 0

    def add_bond(a: int, b: int, sym: Optional[str]):
        if a == b or mol.bond(a, b):
            raise SmilesError(f"atoms {a + 1} and {b + 1} are bonded twice")
        if sym in ("=",):
            order, arom = 2, False
        elif sym == "#":
            order, arom = 3, False
        elif sym == "$":
            raise SmilesError("quadruple bonds are not supported")
        elif sym == ":":
            order, arom = 1, True
        elif sym is None and mol.atoms[a].aromatic and mol.atoms[b].aromatic:
            order, arom = 1, True
        else:
            order, arom = 1, False
        mol.bonds.append(Bond(a, b, order, arom))

    while pos < len(text):
        m = _TOKEN.match(text, pos)
        if not m:
            raise SmilesError(f"cannot read '{text[pos:]}' (character {pos + 1})")
        kind, tok = m.lastgroup, m.group()
        pos = m.end()
        if kind in ("bracket", "organic", "arom"):
            idx = len(mol.atoms)
            if kind == "organic":
                atom = Atom(idx, tok)
            elif kind == "arom":
                atom = Atom(idx, AROMATIC[tok], aromatic=True)
            else:
                b = _BRACKET.match(tok)
                if not b:
                    raise SmilesError(f"cannot read the bracket atom '{tok}'")
                el = b.group("el")
                aromatic = el in BRACKET_AROMATIC
                el = BRACKET_AROMATIC.get(el, el)
                if el not in ELEMENTS:
                    raise SmilesError(f"'{el}' is not an element (in '{tok}')")
                h = b.group("h")
                hcount = 0 if not h else (int(h[1:]) if len(h) > 1 else 1)
                charge = 0
                if b.group("charge"):
                    c = b.group("charge")
                    sign = 1 if c[0] == "+" else -1
                    digits = c.lstrip("+-")
                    charge = sign * (int(digits) if digits else len(c))
                atom = Atom(idx, el, aromatic=aromatic, charge=charge, hydrogens=hcount, bracket=True,
                            isotope=int(b.group("iso")) if b.group("iso") else None, explicit_h=hcount)
            mol.atoms.append(atom)
            if prev is not None:
                add_bond(prev, idx, pending_bond)
            pending_bond = None
            prev = idx
        elif kind == "bond":
            if prev is None:
                raise SmilesError(f"a bond '{tok}' with no atom before it")
            pending_bond = None if tok in "/\\" else tok
        elif kind == "open":
            if prev is None:
                raise SmilesError("a branch '(' with no atom before it")
            stack.append(prev)
        elif kind == "close":
            if not stack:
                raise SmilesError("a ')' with no '(' before it")
            prev = stack.pop()
        elif kind == "ring":
            if prev is None:
                raise SmilesError(f"a ring number '{tok}' with no atom before it")
            label = tok.lstrip("%")
            if label in rings:
                other, sym = rings.pop(label)
                add_bond(other, prev, pending_bond or sym)
            else:
                rings[label] = (prev, pending_bond)
            pending_bond = None
        elif kind == "dot":
            prev = None
            pending_bond = None
    if stack:
        raise SmilesError("a '(' is not closed")
    if rings:
        raise SmilesError("ring number(s) " + ", ".join(sorted(rings)) + " opened but not closed")
    _kekulize(mol)
    _implicit_hydrogens(mol)
    return mol


def _valence_sum(mol: Molecule, i: int) -> int:
    return sum(bd.order for _, bd in mol.neighbors(i))


def _kekulize(mol: Molecule) -> None:
    arom_bonds = [bd for bd in mol.bonds if bd.aromatic]
    if not arom_bonds:
        for atom in mol.atoms:
            if atom.aromatic and not atom.bracket:
                raise SmilesError(f"the aromatic atom '{atom.element.lower()}' is not in a ring")
        return
    need: Set[int] = set()
    for atom in mol.atoms:
        if not atom.aromatic:
            continue
        nbrs = mol.neighbors(atom.index)
        n_arom = sum(1 for _, bd in nbrs if bd.aromatic)
        other = sum(bd.order for _, bd in nbrs if not bd.aromatic)
        if n_arom == 0:
            raise SmilesError(f"the aromatic atom {atom.index + 1} has no aromatic bond")
        if atom.element in ("O", "S", "Se", "Te") and atom.charge == 0:
            continue
        hs = atom.explicit_h if atom.bracket else 0
        if atom.element == "N" and (hs or atom.charge == -1) and not (atom.charge == 1):
            continue
        if atom.element == "C" and atom.charge in (-1,) and atom.bracket:
            continue
        base = ORGANIC.get(atom.element, (4,))[0] + (1 if atom.element in ("N", "P") and atom.charge == 1 else 0)
        if base - other - hs - n_arom >= 1:
            need.add(atom.index)
    adj: Dict[int, List[Bond]] = {i: [] for i in need}
    for bd in arom_bonds:
        if bd.a in need and bd.b in need:
            adj[bd.a].append(bd)
            adj[bd.b].append(bd)
    order = sorted(need, key=lambda i: len(adj[i]))
    matched: Dict[int, Bond] = {}

    def solve(k: int) -> bool:
        while k < len(order) and order[k] in matched:
            k += 1
        if k == len(order):
            return True
        i = order[k]
        for bd in adj[i]:
            j = bd.other(i)
            if j not in matched:
                matched[i] = matched[j] = bd
                if solve(k + 1):
                    return True
                del matched[i], matched[j]
        return False

    if not solve(0):
        raise SmilesError("the aromatic ring cannot be kekulized: check the SMILES (a pyrrole-type nitrogen "
                          "is written [nH])")
    for bd in {id(b): b for b in matched.values()}.values():
        bd.order = 2


def _implicit_hydrogens(mol: Molecule) -> None:
    for atom in mol.atoms:
        if atom.bracket:
            atom.hydrogens = atom.explicit_h or 0
            continue
        total = _valence_sum(mol, atom.index)
        for v in ORGANIC[atom.element]:
            if v >= total:
                atom.hydrogens = v - total
                break
        else:
            raise SmilesError(f"the {atom.element} atom {atom.index + 1} has {total} bonds, more than it can have")


def ring_closures(mol: Molecule) -> List[List[int]]:
    """The smallest set of smallest rings, each as an ordered cycle of atom indices.

    For every bond, the shortest cycle through it is a candidate; candidates are
    taken from the smallest up and kept when they are independent of the rings
    already kept (over GF(2) on bonds), until the ring count E - V + C is reached.
    """
    n_rings = len(mol.bonds) - len(mol.atoms) + len(mol.components())
    if n_rings <= 0:
        return []
    bond_index = {(min(bd.a, bd.b), max(bd.a, bd.b)): k for k, bd in enumerate(mol.bonds)}
    candidates: List[List[int]] = []
    seen: Set[Tuple[int, ...]] = set()
    for bd in mol.bonds:
        path = _shortest_path(mol, bd.a, bd.b, skip=(bd.a, bd.b))
        if path and len(path) >= 3:
            key = tuple(sorted(path))
            if key not in seen:
                seen.add(key)
                candidates.append(path)
    candidates.sort(key=len)
    basis: Dict[int, int] = {}          # pivot bit -> reduced vector
    rings: List[List[int]] = []
    for cycle in candidates:
        vec = 0
        for i, a in enumerate(cycle):
            b = cycle[(i + 1) % len(cycle)]
            vec |= 1 << bond_index[(min(a, b), max(a, b))]
        while vec:
            pivot = vec.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = vec
                rings.append(cycle)
                break
            vec ^= basis[pivot]
        if len(rings) == n_rings:
            break
    return rings


def _shortest_path(mol: Molecule, a: int, b: int, skip: Tuple[int, int]) -> Optional[List[int]]:
    prev: Dict[int, Optional[int]] = {a: None}
    queue = [a]
    while queue:
        i = queue.pop(0)
        if i == b:
            break
        for j, _ in mol.neighbors(i):
            if (i, j) in (skip, skip[::-1]):
                continue
            if j not in prev:
                prev[j] = i
                queue.append(j)
    if b not in prev:
        return None
    path = [b]
    while path[-1] != a:
        path.append(prev[path[-1]])
    return path[::-1]
