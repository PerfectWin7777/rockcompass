"""Functional groups and composition facts of a molecule read from SMILES."""

from typing import Dict, List

from .elements import weight
from .formula import hill_formula
from .smiles import Molecule

HALOGENS = ("F", "Cl", "Br", "I")


def composition(mol: Molecule, atoms: List[int]) -> Dict[str, int]:
    counts: Dict[str, int] = {}
    for i in atoms:
        atom = mol.atoms[i]
        counts[atom.element] = counts.get(atom.element, 0) + 1
        if atom.hydrogens:
            counts["H"] = counts.get("H", 0) + atom.hydrogens
    return counts


def molar_mass(counts: Dict[str, int]) -> float:
    return round(sum(weight(el) * n for el, n in counts.items()), 3)


def unsaturation(counts: Dict[str, int]) -> float:
    """Degree of unsaturation (rings + pi bonds) from the formula."""
    c = counts.get("C", 0) + counts.get("Si", 0)
    n = counts.get("N", 0) + counts.get("P", 0)
    h = counts.get("H", 0) + sum(counts.get(x, 0) for x in HALOGENS)
    value = (2 * c + 2 + n - h) / 2
    return int(value) if value == int(value) else value


def functional_groups(mol: Molecule, atoms: List[int]) -> List[str]:
    """Names of the functional groups found, each listed once, in a fixed order."""
    found = set()
    inside = set(atoms)
    el = lambda i: mol.atoms[i].element
    nbrs = lambda i: [(j, bd) for j, bd in mol.neighbors(i) if j in inside]

    def carbonyl(c: int) -> bool:
        return el(c) == "C" and any(el(j) == "O" and bd.order == 2 for j, bd in nbrs(c))

    for i in atoms:
        atom = mol.atoms[i]
        e = atom.element
        if atom.aromatic:
            found.add("aromatic ring")
        if e == "C" and carbonyl(i):
            singles = [(j, bd) for j, bd in nbrs(i) if bd.order == 1]
            o_single = [j for j, _ in singles if el(j) == "O"]
            n_single = [j for j, _ in singles if el(j) == "N"]
            x_single = [j for j, _ in singles if el(j) in ("Cl", "Br")]
            if o_single:
                o = o_single[0]
                other = [j for j, _ in nbrs(o) if j != i]
                if not other and (mol.atoms[o].hydrogens or mol.atoms[o].charge < 0):
                    found.add("carboxylate" if mol.atoms[o].charge < 0 else "carboxylic acid")
                elif other and carbonyl(other[0]):
                    found.add("acid anhydride")
                elif other:
                    found.add("ester")
            elif n_single:
                found.add("amide")
            elif x_single:
                found.add("acyl halide")
            elif atom.hydrogens >= 1:
                found.add("aldehyde")
            else:
                carbons = [j for j, bd in nbrs(i) if el(j) == "C" and bd.order == 1]
                if len(carbons) >= 2:
                    found.add("ketone")
        if e == "O" and not atom.aromatic:
            heavy = [j for j, bd in nbrs(i) if el(j) != "H"]
            singles = all(bd.order == 1 for _, bd in nbrs(i))
            if singles and atom.hydrogens and len(heavy) == 1 and el(heavy[0]) == "C" and not carbonyl(heavy[0]):
                found.add("phenol" if mol.atoms[heavy[0]].aromatic else "alcohol")
            if singles and len(heavy) == 2 and all(el(j) == "C" and not carbonyl(j) for j in heavy):
                found.add("ether")
        if e == "N" and not atom.aromatic and atom.charge == 0:
            bonds = nbrs(i)
            if any(bd.order == 3 for _, bd in bonds):
                found.add("nitrile")
            elif all(bd.order == 1 for _, bd in bonds) and all(el(j) in ("C", "H") for j, _ in bonds) \
                    and not any(carbonyl(j) for j, _ in bonds):
                carbons = sum(1 for j, _ in bonds if el(j) == "C")
                found.add({1: "primary amine", 2: "secondary amine", 3: "tertiary amine"}.get(carbons, "amine")
                          if carbons else "ammonia")
            elif any(bd.order == 2 and el(j) == "C" for j, bd in bonds):
                found.add("imine")
        if e == "N" and atom.charge == 1:
            oxy = [j for j, bd in nbrs(i) if el(j) == "O"]
            if len(oxy) == 2:
                found.add("nitro")
        if e == "N" and atom.charge == 0 and not atom.aromatic:
            oxy = [j for j, bd in nbrs(i) if el(j) == "O"]
            if len(oxy) == 2 and any(bd.order == 2 for j, bd in nbrs(i) if el(j) == "O"):
                found.add("nitro")
                found.discard("imine")
        if e == "S" and atom.hydrogens and not atom.aromatic:
            found.add("thiol")
        if e in HALOGENS:
            heavy = [j for j, _ in nbrs(i)]
            if heavy and el(heavy[0]) == "C" and not carbonyl(heavy[0]):
                c = heavy[0]
                if mol.atoms[c].aromatic:
                    found.add("aryl halide")
                elif any(bd.order == 2 for _, bd in nbrs(c)):
                    found.add("vinyl halide")
                else:
                    found.add("alkyl halide")
    for bd in mol.bonds:
        if bd.a not in inside or bd.aromatic:
            continue
        if el(bd.a) == "C" and el(bd.b) == "C":
            if bd.order == 2:
                found.add("alkene")
            elif bd.order == 3:
                found.add("alkyne")
    order = ["carboxylic acid", "carboxylate", "acid anhydride", "ester", "amide", "acyl halide", "nitrile",
             "aldehyde", "ketone", "alcohol", "phenol", "thiol", "primary amine", "secondary amine",
             "tertiary amine", "ammonia", "imine", "nitro", "ether", "alkene", "alkyne", "alkyl halide",
             "vinyl halide", "aryl halide", "aromatic ring"]
    return [name for name in order if name in found]


def molecule_facts(mol: Molecule, atoms: List[int], rings: List[List[int]]) -> Dict[str, object]:
    counts = composition(mol, atoms)
    inside = set(atoms)
    my_rings = [r for r in rings if r[0] in inside]
    aromatic_rings = sum(1 for r in my_rings if all(mol.atoms[a].aromatic for a in r))
    bonds = [bd for bd in mol.bonds if bd.a in inside]
    facts: Dict[str, object] = {
        "formula": hill_formula(counts),
        "molar_mass": molar_mass(counts),
        "atoms": dict(sorted(counts.items())),
        "rings": len(my_rings),
        "aromatic_rings": aromatic_rings,
        "double_bonds": sum(1 for bd in bonds if bd.order == 2 and not bd.aromatic),
        "triple_bonds": sum(1 for bd in bonds if bd.order == 3),
        "unsaturation": len(my_rings) + sum(bd.order - 1 for bd in bonds),
        "charge": sum(mol.atoms[i].charge for i in atoms),
        "functional_groups": functional_groups(mol, atoms),
    }
    return facts
