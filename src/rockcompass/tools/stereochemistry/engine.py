"""Priorities of Cahn, Ingold and Prelog, and the handedness of a carbon from the places of its four groups.

A group is read as a graph of atoms (from its condensed formula or its
SMILES), so ``CH2OH`` ranks before ``C(CH3)3`` for the reason a chemist gives:
the substituents are compared sphere after sphere, a double bond counting
twice. Places are vectors in space; the handedness is the sign of a triple
product, so every drawing (perspective, Fischer, Newman) is read the same way.
"""

import re
from functools import lru_cache
from typing import Dict, List, NamedTuple, Optional, Sequence, Tuple

from ...errors import SpecError
from ..chemistry.elements import ELEMENTS
from ..chemistry.smiles import Molecule, SmilesError, parse_smiles

Vector = Tuple[float, float, float]

#: Condensed groups and their SMILES, the atom that is bonded first.
GROUPS: Dict[str, str] = {
    "H": "[H]", "D": "[2H]", "T": "[3H]", "F": "F", "Cl": "Cl", "Br": "Br", "I": "I", "OH": "O", "O^-": "[O-]", "SH": "S", "NH2": "N",
    "NH3^+": "[NH3+]", "NO2": "[N+](=O)[O-]", "OCH3": "OC", "OC2H5": "OCC", "OCH2CH3": "OCC", "SCH3": "SC", "NHCH3": "NC", "N(CH3)2": "N(C)C",
    "OCOCH3": "OC(=O)C", "OAc": "OC(=O)C", "NHCOCH3": "NC(=O)C", "OPO3^2-": "OP(=O)([O-])[O-]", "OPO3H2": "OP(=O)(O)O", "SO3H": "S(=O)(=O)O",
    "CH3": "C", "CH2CH3": "CC", "C2H5": "CC", "CH2CH2CH3": "CCC", "C3H7": "CCC", "C4H9": "CCCC", "CH2CH2CH2CH3": "CCCC", "CH(CH3)2": "C(C)C",
    "CH2CH(CH3)2": "CC(C)C", "CH(CH3)CH2CH3": "C(C)CC", "C(CH3)3": "C(C)(C)C", "CH=CH2": "C=C", "CHCH2": "C=C", "C2H3": "C=C", "CCH": "C#C",
    "C≡CH": "C#C", "CH2CH=CH2": "CC=C", "CH=CHCH3": "C=CC", "C6H5": "c1ccccc1", "Ph": "c1ccccc1", "CH2C6H5": "Cc1ccccc1", "CH2Ph": "Cc1ccccc1",
    "C6H11": "C1CCCCC1", "CH2OH": "CO", "CH2CH2OH": "CCO", "CH2OCH3": "COC", "CHOHCH3": "C(O)C", "CH(OH)CH3": "C(O)C", "CHOHCH2OH": "C(O)CO",
    "CHO": "C=O", "COOH": "C(=O)O", "CO2H": "C(=O)O", "COO^-": "C(=O)[O-]", "CO2^-": "C(=O)[O-]", "COCH3": "C(=O)C", "COOCH3": "C(=O)OC",
    "CO2CH3": "C(=O)OC", "COOC2H5": "C(=O)OCC", "CO2C2H5": "C(=O)OCC", "CO2Et": "C(=O)OCC", "CO2Me": "C(=O)OC", "CONH2": "C(=O)N", "COCl": "C(=O)Cl",
    "CN": "C#N", "CH2SH": "CS", "CH2CH2SCH3": "CCSC", "CH2NH2": "CN", "CH2F": "CF", "CH2Cl": "CCl", "CH2Br": "CBr", "CH2I": "CI", "CHCl2": "C(Cl)Cl",
    "CHBr2": "C(Br)Br", "CCl3": "C(Cl)(Cl)Cl", "CF3": "C(F)(F)F", "CH2COOH": "CC(=O)O", "CH2CO2H": "CC(=O)O", "CH2CH2COOH": "CCC(=O)O",
    "CH2CHO": "CC=O", "CH2CONH2": "CC(=O)N", "CH2CH2CONH2": "CCC(=O)N", "CH2C6H4OH": "Cc1ccc(O)cc1", "(CH2)4NH2": "CCCCN",
    "CH2CH2CH2CH2NH2": "CCCCN", "(CH2)3NHC(NH2)=NH": "CCCNC(N)=N", "CH2OPO3^2-": "COP(=O)([O-])[O-]", "CH2CN": "CC#N",
}
_SAME = {"Me": "CH3", "Et": "C2H5", "Pr": "C3H7", "nPr": "C3H7", "iPr": "CH(CH3)2", "i-Pr": "CH(CH3)2", "tBu": "C(CH3)3", "t-Bu": "C(CH3)3",
         "Bn": "CH2C6H5", "vinyl": "CH=CH2", "phenyl": "C6H5", "methyl": "CH3", "ethyl": "C2H5", "HO": "OH", "H2N": "NH2", "HOOC": "COOH",
         "H3C": "CH3", "OHC": "CHO", "HOH2C": "CH2OH", "HS": "SH", "hydrogen": "H", "bromo": "Br", "chloro": "Cl", "NC": "CN", "OMe": "OCH3",
         "OEt": "OC2H5", "HO2C": "CO2H", "O2N": "NO2", "CH2-OH": "CH2OH", "CH2-CH3": "CH2CH3", "NH3+": "NH3^+", "COO-": "COO^-", "O-": "O^-",
         "CO2-": "CO2^-", "deuterium": "D"}

#: What a group becomes at the left of its bond: the bonded atom is written last.
_LEFT = {"CH3": "H3C", "OH": "HO", "SH": "HS", "NH2": "H2N", "COOH": "HOOC", "CO2H": "HO2C", "CHO": "OHC", "CH2OH": "HOH2C", "C2H5": "H5C2",
         "CH2CH3": "H3CH2C", "NO2": "O2N", "CN": "NC", "OCH3": "H3CO", "C6H5": "H5C6", "CH=CH2": "H2C=HC", "CH2SH": "HSH2C", "CH2Br": "BrH2C",
         "CH2Cl": "ClH2C", "C(CH3)3": "(H3C)3C", "CH(CH3)2": "(H3C)2HC", "NH3^+": "^+H3N", "COO^-": "^-OOC", "COOCH3": "H3COOC", "CH2C6H5":
         "H5C6H2C", "C3H7": "H7C3", "CF3": "F3C", "CCl3": "Cl3C", "COCH3": "H3COC", "CONH2": "H2NOC", "CH2CH2CH3": "H3CH2CH2C"}


def group_key(text: str) -> str:
    """One spelling for a group: ``-CH2-OH``, ``HOCH2`` and ``CH2OH`` are the same when the table knows them."""
    s = re.sub(r"[\s_{}$]|\\mathrm", "", str(text)).lstrip("-–")
    s = _SAME.get(s, s)
    if s not in GROUPS:
        flat = s.replace("-", "") if not s.endswith("-") else s
        s = _SAME.get(flat, flat) if _SAME.get(flat, flat) in GROUPS else s
        back = next((k for k, v in _LEFT.items() if v == s), None)
        s = back or s
    return s


def left_side(key: str) -> str:
    """The group written from right to left, for the left of a bond."""
    return _LEFT.get(key, key)


class Group(NamedTuple):
    """A substituent: its name on the figure, its SMILES when it is known, its rank when the user gives it."""

    name: str
    smiles: Optional[str] = None
    rank: Optional[int] = None


def read_group(text: str, smiles: Optional[str] = None, rank: Optional[int] = None) -> Group:
    key = group_key(text)
    code = smiles or GROUPS.get(key)
    if code:
        _fragment(code)
    return Group(key, code, rank)


@lru_cache(maxsize=512)
def _fragment(smiles: str) -> Molecule:
    try:
        return parse_smiles(smiles)
    except SmilesError as exc:
        raise SpecError(f"the SMILES '{smiles}' of a group cannot be read: {exc}") from None


# -- priorities ------------------------------------------------------------------------------

_DEPTH = 9
Node = Tuple[int, float]            # atomic number, mass of a named isotope


class Tree:
    """The atoms seen from a stereocentre, as a tree; a multiple bond and a closed ring repeat an atom."""

    __slots__ = ("node", "children")

    def __init__(self, node: Node, children: List["Tree"]) -> None:
        self.node, self.children = node, children

    def spheres(self, by_mass: bool) -> Tuple:
        """What each sphere holds, the branches in their order of priority."""
        own = self.node if by_mass else (self.node[0],)
        below = sorted((c.spheres(by_mass) for c in self.children), reverse=True)
        out: List[Tuple] = [(own,)]
        if below:
            out.append(tuple(b[0][0] for b in below))
            deepest = max(len(b) for b in below)
            for k in range(1, deepest):
                out.append(tuple(b[k] if k < len(b) else () for b in below))
        return tuple(out)


PHANTOM: Node = (0, 0.0)


def _atom(mol: Molecule, i: int) -> Node:
    a = mol.atoms[i]
    return ELEMENTS[a.element][0], float(a.isotope or 0)


def tree(mol: Molecule, i: int, path: Tuple[int, ...], extra: Sequence[Tree] = ()) -> Tree:
    """The tree of atom ``i`` reached by ``path``; ``extra`` are branches outside the molecule."""
    node = _atom(mol, i)
    if len(path) >= _DEPTH:
        return Tree(node, [])
    children: List[Tree] = [Tree((1, 0.0), []) for _ in range(mol.atoms[i].hydrogens)] + list(extra)
    for j, bond in mol.neighbors(i):
        copies = bond.order - 1
        if path and j == path[-1]:
            children += [_copy(_atom(mol, j)) for _ in range(copies)]
            continue
        if j in path:                                            # the ring closes: a copy of the atom, with nothing after it
            children += [_copy(_atom(mol, j)) for _ in range(bond.order)]
            continue
        children.append(tree(mol, j, path + (i,)))
        children += [_copy(_atom(mol, j)) for _ in range(copies)]
    return Tree(node, children)


def _copy(node: Node) -> Tree:
    return Tree((node[0], 0.0), [Tree(PHANTOM, []) for _ in range(3)])


def group_tree(group: Group) -> Tree:
    if group.smiles is None:
        raise SpecError(f"the group '{group.name}' is not in the table: give its 'smiles' (bonded atom first), or its 'priority'")
    mol = _fragment(group.smiles)
    if group.smiles in ("[H]", "[2H]", "[3H]"):
        return Tree((1, float(mol.atoms[0].isotope or 0)), [])
    a = mol.atoms[0]
    t = tree(mol, 0, ())
    if not a.bracket and a.hydrogens:                            # the bond to the centre takes the place of one hydrogen
        t.children.pop(next(k for k, c in enumerate(t.children) if c.node == (1, 0.0) and not c.children))
    return t


def ranks(trees: Sequence[Tree]) -> List[int]:
    """The rank of each branch, 1 for the first; equal branches have the same rank."""
    keys = [(t.spheres(False), t.spheres(True)) for t in trees]
    order = sorted(set(keys), reverse=True)
    out = []
    for key in keys:
        higher = sum(1 for k in keys if k > key)
        out.append(higher + 1)
    assert len(order) >= 1
    return out


def priorities(groups: Sequence[Group]) -> List[int]:
    """The rank of the groups of one atom, from the user's or from the rules."""
    given = [g.rank for g in groups]
    if all(r is not None for r in given):
        if sorted(given) != list(range(1, len(groups) + 1)):     # type: ignore[type-var]
            raise SpecError(f"the priorities of {len(groups)} groups are 1 to {len(groups)}, each once")
        return [int(r) for r in given]                           # type: ignore[arg-type]
    if any(r is not None for r in given):
        raise SpecError("give the 'priority' of every group, or of none")
    return ranks([group_tree(g) for g in groups])


# -- handedness ------------------------------------------------------------------------------

UP, DOWN, LEFT, RIGHT = (0.0, 1.0, -0.6), (0.0, -1.0, -0.6), (-1.0, 0.0, 0.6), (1.0, 0.0, 0.6)       # Fischer: the viewer is at +z


def handedness(places: Sequence[Vector], rank: Sequence[int]) -> Optional[str]:
    """R or S from the place of each group and its rank; None when two groups are the same."""
    if len(set(rank)) < 4:
        return None
    a, b, c, d = (p for _, p in sorted(zip(rank, places)))
    u, v, w = ([x - y for x, y in zip(p, d)] for p in (a, b, c))
    det = (u[0] * (v[1] * w[2] - v[2] * w[1]) - u[1] * (v[0] * w[2] - v[2] * w[0]) + u[2] * (v[0] * w[1] - v[1] * w[0]))
    return "R" if det < 0 else "S"


# -- chains in Fischer projection ---------------------------------------------------------------

class Centre(NamedTuple):
    """A carbon of the vertical chain: its two horizontal groups, or a double bond O."""

    left: Optional[Group]
    right: Optional[Group]
    carbonyl: bool = False


def chain_trees(top: Group, centres: Sequence[Centre], bottom: Group) -> List[List[Tree]]:
    """For each carbon of the chain, its four branches: top, left, right, bottom."""
    n = len(centres)
    sides = [[] if c.carbonyl else [group_tree(c.left), group_tree(c.right)] for c in centres]       # type: ignore[arg-type]
    oxygen = [Tree((8, 0.0), [_copy((6, 0.0))]), _copy((8, 0.0))]
    down: List[Tree] = [group_tree(bottom)] * n                  # what each carbon sees below itself
    for k in range(n - 2, -1, -1):
        down[k] = Tree((6, 0.0), [down[k + 1]] + (oxygen if centres[k + 1].carbonyl else sides[k + 1]))
    up: List[Tree] = [group_tree(top)] * n
    for k in range(1, n):
        up[k] = Tree((6, 0.0), [up[k - 1]] + (oxygen if centres[k - 1].carbonyl else sides[k - 1]))
    return [[up[k], *sides[k], down[k]] if not c.carbonyl else [] for k, c in enumerate(centres)]


class Read(NamedTuple):
    """What is found at each carbon of a chain."""

    rank: List[int]                        # of top, left, right, bottom
    label: str                             # 'R', 'S', 'r', 's' (pseudoasymmetric) or ''


def read_chain(top: Group, centres: Sequence[Centre], bottom: Group) -> List[Read]:
    """The configuration of each carbon, top to bottom."""
    out: List[Read] = []
    branches = chain_trees(top, centres, bottom)
    for four in branches:
        if not four:
            out.append(Read([], ""))
            continue
        rank = ranks(four)
        out.append(Read(rank, handedness((UP, LEFT, RIGHT, DOWN), rank) or ""))
    for k, four in enumerate(branches):                          # two ends alike but of opposite hands: r or s
        if four and not out[k].label and out[k].rank[0] == out[k].rank[3] and len(set(out[k].rank)) == 3:
            above, below = [r.label for r in out[:k]][::-1], [r.label for r in out[k + 1:]]
            pair = next(((a, b) for a, b in zip(above, below) if a != b), None)
            if pair and set(pair) == {"R", "S"}:                 # R goes before S
                rank = list(out[k].rank)
                rank[3 if pair[0] == "R" else 0] += 1
                out[k] = Read(rank, (handedness((UP, LEFT, RIGHT, DOWN), rank) or "").lower())
    return out


def turned(centres: Sequence[Centre]) -> List[Centre]:
    """The chain after half a turn in the plane, which changes nothing in space: bottom first, sides exchanged."""
    return [Centre(c.right, c.left, c.carbonyl) for c in reversed(centres)]


def is_meso(top: Group, centres: Sequence[Centre], bottom: Group) -> bool:
    """A chain with stereocentres that is its own mirror image."""
    if top != bottom or not any(r.label for r in read_chain(top, centres, bottom)):
        return False
    mirror = [Centre(c.right, c.left, c.carbonyl) for c in centres]
    return turned(centres) == mirror


HETERO = ("OH", "NH2", "NH3^+")


def series_carbon(centres: Sequence[Centre]) -> Optional[int]:
    """The carbon that makes a molecule D or L: the one of the NH2 of an amino acid, otherwise the last that has an OH."""
    names = [() if c.carbonyl or c.left is None or c.right is None else (c.left.name, c.right.name) for c in centres]
    if names and names[0] and "H" in names[0] and set(names[0]) & {"NH2", "NH3^+"}:
        return 0
    return next((i for i in range(len(names) - 1, -1, -1) if "H" in names[i] and sum(n in HETERO for n in names[i]) == 1), None)


def carbohydrate_series(centres: Sequence[Centre]) -> Optional[str]:
    """D when the group of :func:`series_carbon` is at the right, L when it is at the left."""
    i = series_carbon(centres)
    if i is None:
        return None
    right = centres[i].right
    return "D" if right is not None and right.name in HETERO else "L"


# -- known molecules ----------------------------------------------------------------------------

#: Aldoses and ketoses of the D series: the side of each OH, from the top.
SUGARS: Dict[str, Tuple[str, str]] = {
    "glyceraldehyde": ("CHO", "R"), "erythrose": ("CHO", "RR"), "threose": ("CHO", "LR"), "ribose": ("CHO", "RRR"), "arabinose": ("CHO", "LRR"),
    "xylose": ("CHO", "RLR"), "lyxose": ("CHO", "LLR"), "allose": ("CHO", "RRRR"), "altrose": ("CHO", "LRRR"), "glucose": ("CHO", "RLRR"),
    "mannose": ("CHO", "LLRR"), "gulose": ("CHO", "RRLR"), "idose": ("CHO", "LRLR"), "galactose": ("CHO", "RLLR"), "talose": ("CHO", "LLLR"),
    "ribulose": ("CO", "RR"), "xylulose": ("CO", "LR"), "psicose": ("CO", "RRR"), "fructose": ("CO", "LRR"), "sorbose": ("CO", "RLR"),
    "tagatose": ("CO", "LLR"), "deoxyribose": ("CHO", "-RR"),
}
#: Side chains of the amino acids.
AMINO: Dict[str, str] = {
    "glycine": "H", "alanine": "CH3", "valine": "CH(CH3)2", "leucine": "CH2CH(CH3)2", "serine": "CH2OH", "cysteine": "CH2SH",
    "phenylalanine": "CH2C6H5", "tyrosine": "CH2C6H4OH", "methionine": "CH2CH2SCH3", "asparagine": "CH2CONH2", "glutamine": "CH2CH2CONH2",
    "aspartic_acid": "CH2COOH", "glutamic_acid": "CH2CH2COOH", "lysine": "(CH2)4NH2", "arginine": "(CH2)3NHC(NH2)=NH",
}
#: Molecules with one asymmetric carbon: the four groups, the last one at the back.
MOLECULES: Dict[str, Tuple[str, str, str, str]] = {
    "lactic_acid": ("COOH", "CH3", "OH", "H"), "butan_2_ol": ("C2H5", "CH3", "OH", "H"), "2_bromobutane": ("C2H5", "CH3", "Br", "H"),
    "2_chlorobutane": ("C2H5", "CH3", "Cl", "H"), "bromochlorofluoromethane": ("F", "Cl", "Br", "H"), "glyceraldehyde": ("CHO", "CH2OH", "OH", "H"),
    "1_phenylethanol": ("C6H5", "CH3", "OH", "H"), "ibuprofen": ("COOH", "CH3", "C6H4CH2CH(CH3)2", "H"), "mandelic_acid": ("COOH", "C6H5", "OH", "H"),
    "malic_acid": ("COOH", "CH2COOH", "OH", "H"), "2_aminobutane": ("C2H5", "CH3", "NH2", "H"),
}
GROUPS["C6H4CH2CH(CH3)2"] = "c1ccc(CC(C)C)cc1"
NAMES = {
    "acide_lactique": "lactic_acid", "2_butanol": "butan_2_ol", "butan2ol": "butan_2_ol", "acide_malique": "malic_acid", "2_hydroxypropanoic_acid":
    "lactic_acid", "acide_2_hydroxypropanoique": "lactic_acid", "acide_mandelique": "mandelic_acid", "acide_aspartique": "aspartic_acid",
    "acide_glutamique": "glutamic_acid", "ibuprofene": "ibuprofen", "aspartate": "aspartic_acid", "glutamate": "glutamic_acid",
    "2_bromobutane": "2_bromobutane", "acide_tartrique": "tartaric_acid", "sec_butanol": "butan_2_ol", "bromochlorofluoromethane":
    "bromochlorofluoromethane", "glycol": "glycol",
}


def plain_name(text: str) -> Tuple[str, Optional[str]]:
    """``L-Alanine`` gives ``("alanine", "L")``, ``(R)-butan-2-ol`` gives ``("butan_2_ol", "R")``."""
    import unicodedata

    s = "".join(c for c in unicodedata.normalize("NFKD", str(text)) if not unicodedata.combining(c)).strip()
    given = None
    m = re.match(r"^\(?([RSDL])\)?(?:\(?[+-]\)?)?[-\s]+", s)
    if m:
        given, s = m[1], s[m.end():]
    s = re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")
    m = re.match(r"^acide_([rsdl])_(.*)$", s)
    if m:
        given, s = m[1].upper(), "acide_" + m[2]
    if s.endswith("ine") is False and s + "" in NAMES:
        s = NAMES[s]
    return NAMES.get(s, s), given


# -- rotation about a single bond ------------------------------------------------------------------

#: Costs of the interactions between groups on neighbouring carbons, in kJ/mol (OpenStax, Organic Chemistry, table 3.5).
ECLIPSED = {("H", "H"): 4.0, ("CH3", "H"): 6.0, ("CH3", "CH3"): 11.0}
GAUCHE = {("CH3", "CH3"): 3.8}


def strain(front: Sequence[str], back: Sequence[str], turn: int) -> Optional[float]:
    """The energy of a conformation above one without strain; ``turn`` in steps of 60 degrees, 0 when eclipsed."""
    total = 0.0
    for k in range(3):
        if turn % 2 == 0:
            pair = tuple(sorted((front[k], back[(k - turn // 2) % 3])))
            if pair not in ECLIPSED:
                return None
            total += ECLIPSED[pair]
        else:
            for other in (back[(k - (turn - 1) // 2) % 3], back[(k - (turn + 1) // 2) % 3]):
                pair = tuple(sorted((front[k], other)))
                if "H" in pair:
                    if not set(pair) <= {"H", "CH3"}:
                        return None
                    continue
                if pair not in GAUCHE:
                    return None
                total += GAUCHE[pair]
    return total
