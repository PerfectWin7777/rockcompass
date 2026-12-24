"""Potentials, reactions and Faraday's law."""

import math
from typing import Any, Dict, List, Optional, Tuple

from ...errors import SpecError
from .._chem import CATIONS, FARADAY, NERNST, STRONG_ANIONS, charge_of, chem, formula_key, known_formula, split_charge, substance
from .._physics import sig
from .._redox import Couple, cell_equation, equation_text, find_couple
from ..chemistry.formula import parse_species
from . import schema as s

GASES = {"H2", "O2", "Cl2", "F2", "NO", "CO2"}
#: Metals of an anode that dissolves instead of letting the solution react.
ACTIVE = {"Cu", "Ag", "Zn", "Ni", "Fe", "Pb", "Sn", "Cd", "Co", "Mg", "Al"}
#: Cations that stay in solution: water gives hydrogen instead.
STAY = {"Li^+", "Na^+", "K^+", "Ca^2+", "Ba^2+", "Mg^2+", "Al^3+", "Sr^2+", "NH4^+"}
MATERIALS = {"graphite": "C", "carbon": "C", "carbone": "C", "platinum": "Pt", "platine": "Pt", "copper": "Cu", "cuivre": "Cu",
             "silver": "Ag", "argent": "Ag", "zinc": "Zn", "iron": "Fe", "fer": "Fe", "nickel": "Ni", "lead": "Pb", "plomb": "Pb"}


def material(name: str) -> str:
    return MATERIALS.get(name.strip().lower(), name.strip())


def activity(cell: s.HalfCell, c: Couple) -> float:
    ox = cell.pressure if c.ox in GASES else 1.0 if c.ox in ("H^+", "H2O") else cell.concentration
    red = 1.0 if c.metal or c.red == "H2O" else cell.pressure if c.red in GASES else cell.reduced_concentration
    ph = cell.pH if c.h or c.ox == "H^+" else 0.0
    if c.ox == "H^+":                                 # 2 H+ + 2 e- = H2
        return c.e0 - NERNST * ph - NERNST / 2 * math.log10(red)
    return c.potential(ox, red, ph)


def measured(sc: s.GalvanicScene, couples: List[Couple]) -> Tuple[Tuple[s.HalfCell, s.HalfCell], Optional[int]]:
    """The two half-cells, with the concentration that the measured voltage gives; the side computed."""
    cells = [sc.left, sc.right]
    if sc.emf is None:
        return (cells[0], cells[1]), None
    dissolved = [c.ox not in GASES and c.ox not in ("H^+", "H2O") for c in couples]
    left_out = [k for k in (0, 1) if dissolved[k] and "concentration" not in cells[k].model_fields_set]
    if not left_out:
        found = abs(activity(cells[0], couples[0]) - activity(cells[1], couples[1]))
        if abs(found - sc.emf) > 0.01:
            raise SpecError(f"The data disagree: these concentrations give {found:.3g} V, not {sc.emf:g} V")
        return (cells[0], cells[1]), None
    if len(left_out) == 2:
        raise SpecError("Missing data: give the concentration of one of the two half-cells, the voltage gives the other")
    k = left_out[0]
    other = activity(cells[1 - k], couples[1 - k])
    one = activity(cells[k].model_copy(update={"concentration": 1.0}), couples[k])
    slope = activity(cells[k].model_copy(update={"concentration": 10.0}), couples[k]) - one
    way = 1 if couples[k].e0 > couples[1 - k].e0 else -1
    c = 10 ** ((other + way * sc.emf - one) / slope) if abs((other + way * sc.emf - one) / slope) < 12 else 0.0
    if not 1e-9 < c <= 20:
        raise SpecError(f"no concentration of {couples[k].ox} gives {sc.emf:g} V with this couple")
    cells[k] = cells[k].model_copy(update={"concentration": c})
    return (cells[0], cells[1]), k


def galvanic(spec: s.ElectrochemicalCellSpec) -> Dict[str, Any]:
    sc: s.GalvanicScene = spec.scene
    couples = [c.pair() for c in (sc.left, sc.right)]
    cells, computed = measured(sc, couples)
    e = [activity(h, c) for h, c in zip(cells, couples)]
    if abs(e[0] - e[1]) < 1e-9:
        raise SpecError("the two half-cells have the same potential: this cell gives no current")
    plus = 0 if e[0] > e[1] else 1
    anode, cathode = couples[1 - plus], couples[plus]
    same = anode.name == cathode.name
    if same:                                            # a concentration cell
        left = {f"{cathode.ox} (concentrated)": 1}
        right = {f"{cathode.ox} (dilute)": 1}
        n = cathode.n
    else:
        left, right, n = cell_equation(anode, cathode)
    emf = e[plus] - e[1 - plus]
    standard = cathode.e0 - anode.e0
    facts: Dict[str, Any] = {
        "positive_electrode": "left" if plus == 0 else "right", "cathode": cathode.name, "anode": anode.name,
        "standard_potentials_V": {c.name: c.e0 for c in couples}, "potentials_V": {"left": sig(e[0]), "right": sig(e[1])},
        "emf_V": sig(emf), "standard_emf_V": sig(standard), "electrons": n,
        "reaction": equation_text(left, right) if not same else "the concentrated solution is diluted, the dilute one is concentrated",
    }
    if standard > 0 and not same:
        facts["log10_K"] = sig(n * standard / NERNST)
    if computed is not None:
        facts[f"concentration_{couples[computed].ox}_mol_per_L"] = sig(cells[computed].concentration)
    moles = None
    if sc.current and sc.duration:
        moles = sc.current * sc.duration / FARADAY
        facts.update(faraday_C_per_mol=96485, charge_C=sig(sc.current * sc.duration), electrons_mol=sig(moles),
                     **{"changes": [r for r in (_change(anode, moles, "ox"), _change(cathode, moles, "red")) if r]})
    return {"couples": couples, "e": e, "plus": plus, "emf": emf, "same": same, "equation": (left, right), "facts": facts,
            "moles": moles, "cells": cells, "computed": computed}


def _change(c: Couple, electrons: float, way: str) -> Optional[Dict[str, Any]]:
    """What a charge deposits, dissolves or releases at an electrode."""
    out: Dict[str, Any] = {}
    amount = electrons / c.n
    if c.metal:
        mass = amount * c.b * parse_species(c.red).molar_mass
        out = {"species": c.red, "amount_mol": sig(amount * c.b), "mass_g": sig(mass if way == "red" else -mass)}
    else:
        made, k = (c.red, c.b) if way == "red" else (c.ox, c.a)
        out = {"species": made, "amount_mol": sig(amount * k)}
    return out


def ions_of(name: str) -> List[str]:
    """The ions of a salt, an acid or a base."""
    return ["H^+" if i == "H3O^+" else "HO^-" if i == "OH^-" else i for i in _ions_of(name)]


def _ions_of(name: str) -> List[str]:
    f = known_formula(name)
    if f in ("H2O", "water", "eau"):
        return ["H3O^+", "OH^-"]
    try:
        sub = substance(f)
        out = [i for i in sub.ions if i not in ("cation", "anion")]
        if sub.protons > 0:
            out.insert(0, "H3O^+")
        elif sub.protons < 0:
            out.append("OH^-")
        if sub.forms:
            out.append(sub.forms[-1] if f == "H2SO4" else sub.forms[sub.added])
        return out
    except SpecError:
        pass
    anions = dict(STRONG_ANIONS)
    anions.update(SO4=2, OH=1, CO3=2, F=1, O=2, CH3COO=1)
    cations: Dict[str, int] = {}
    for c in [*CATIONS, "Fe", "Ni", "Sn", "Al", "Cr", "Co", "Cd", "Au", "Mn", "Hg"]:
        cations[c] = CATIONS.get(c, 0)
    body = formula_key(f)
    for cat in sorted(cations, key=len, reverse=True):
        for charge in ([cations[cat]] if cations[cat] else [2, 3, 1]):
            for an, za in anions.items():
                g = math.gcd(charge, za)
                nc, na = za // g, charge // g
                bare = len(an) <= 2 and an[1:].islower() or len(an) == 1
                right = an if na == 1 else (an if bare else f"({an})") + str(na)
                if body == cat + (str(nc) if nc > 1 else "") + right:
                    return [f"{cat}^{charge if charge > 1 else ''}+", f"{an}^{za if za > 1 else ''}-"]
    raise SpecError(f"the ions of '{name}' are not known: write a usual salt, acid or base (CuSO4, NaCl, H2SO4), and the couples in "
                    "'anode' and 'cathode' when they are unusual")


def electrolysis(spec: s.ElectrochemicalCellSpec) -> Dict[str, Any]:
    sc: s.ElectrolysisScene = spec.scene
    ions = ions_of(sc.electrolyte)
    metals = [material(m) for m in sc.electrodes]
    anode_m, cathode_m = metals[0], metals[-1]
    cations = [i for i in ions if charge_of(i) > 0]
    anions = [i for i in ions if charge_of(i) < 0]
    # at the cathode
    if sc.cathode:
        cathode = find_couple(sc.cathode, "ox")
    else:
        cathode = None
        for ion in cations:
            if ion == "H^+":
                cathode = cathode or find_couple("H^+/H2")
            elif sc.molten or ion not in STAY:
                try:
                    cathode = find_couple(f"{ion}/{split_charge(ion)[0]}")
                except SpecError:
                    continue
        cathode = cathode or find_couple("H2O/H2")
    # at the anode
    if sc.anode:
        anode = find_couple(sc.anode, "red")
    elif anode_m in ACTIVE:
        anode = find_couple(anode_m, "red")
    else:
        anode = None
        for ion in anions:
            if ion in ("I^-", "Br^-", "Cl^-", "F^-") and (sc.molten or ion != "F^-"):
                anode = find_couple(ion, "red")
        if anode is None and sc.molten:
            raise SpecError("the anode reaction of this melt is not known: write its couple in 'anode', for instance 'O2/O^2-' with "
                            "a halide, or use a chloride")
        anode = anode or find_couple("O2/H2O")
    left, right, n = cell_equation(anode, cathode)
    if anode.name == cathode.name:
        text = f"{anode.red}(anode) -> {anode.red}(cathode)"
        left, right = {anode.red: 1}, {anode.red: 1}
    else:
        both = [k for k in left if k in right]
        for k in both:
            m = min(left[k], right[k])
            left[k] -= m
            right[k] -= m
        left, right = {k: v for k, v in left.items() if v}, {k: v for k, v in right.items() if v}
        text = equation_text(left, right)
    facts: Dict[str, Any] = {"ions": ions, "cathode": {"couple": cathode.name, "electrode": cathode_m},
                             "anode": {"couple": anode.name, "electrode": anode_m}, "reaction": text, "electrons": n}
    usual = not (sc.anode and sc.cathode)
    if usual:
        facts["note"] = "the reactions are the ones usually observed; give 'anode' or 'cathode' for others"
    products: List[Tuple[str, str, float]] = []
    if sc.current and sc.duration:
        moles = sc.current * sc.duration / FARADAY
        facts.update(faraday_C_per_mol=96485, charge_C=sig(sc.current * sc.duration), electrons_mol=sig(moles))
        rows = []
        for c, way in ((cathode, "red"), (anode, "ox")):
            row = _change(c, moles, way)
            name, k = (c.red, c.b) if way == "red" else (c.ox, c.a)
            if name in GASES:
                volume = moles / c.n * k * sc.molar_volume
                row = {"species": name, "amount_mol": sig(moles / c.n * k), "volume_L": sig(volume)}
                products.append(("V", name, volume))
            elif c.metal:
                products.append(("m" if way == "red" else "-m", c.red, moles / c.n * c.b * parse_species(c.red).molar_mass))
            rows.append(row)
        facts["products"] = rows
        if any(p[0] == "V" for p in products):
            facts["molar_volume_L_per_mol"] = sc.molar_volume
    return {"ions": ions, "anode": anode, "cathode": cathode, "metals": (anode_m, cathode_m), "facts": facts, "products": products,
            "equation": (left, right), "same": anode.name == cathode.name}


def scale(spec: s.ElectrochemicalCellSpec) -> Dict[str, Any]:
    sc: s.PotentialScaleScene = spec.scene
    pairs = sorted({(c.e0, c.ox, c.red): c for c in sc.pairs()}.items())
    rows = [k for k, _ in pairs]
    facts: Dict[str, Any] = {"couples": [{"oxidant": o, "reductant": r, "E0_V": e} for e, o, r in rows]}
    out: Dict[str, Any] = {"rows": rows, "pair": None, "facts": facts}
    if sc.oxidant and sc.reductant:
        from .._redox import _key

        ox, red = _key(sc.oxidant), _key(sc.reductant)
        one = next((k for k in rows if k[1] == ox), None)
        two = next((k for k in rows if k[2] == red), None)
        if one is None or two is None:
            raise SpecError(f"'{sc.oxidant if one is None else sc.reductant}' is in none of the couples of the scale")
        if one == two:
            raise SpecError("the oxidant and the reductant are the two forms of one couple: nothing happens between them")
        a, c = dict(pairs)[two], dict(pairs)[one]
        left, right, n = cell_equation(a, c)
        gap = one[0] - two[0]
        out.update(pair=(one, two), equation=(left, right), gap=gap, n=n, log=n * gap / NERNST)
        facts["reaction"] = {"equation": equation_text(left, right), "electrons": n, "standard_emf_V": sig(gap),
                             "log10_K": sig(n * gap / NERNST), "favoured": gap > 0}
    return out


def cell_notation(o: Dict[str, Any], sc: s.GalvanicScene) -> str:
    """``Zn | Zn2+ || Cu2+ | Cu``, the negative electrode on the left."""
    cells = (sc.left, sc.right)
    minus = 1 - o["plus"]
    parts = []
    for k in (minus, o["plus"]):
        c, h = o["couples"][k], cells[k]
        if c.metal:
            pair = [chem(c.red), chem(c.ox)]
        else:
            pair = [chem(material(h.electrode or "Pt")), f"{chem(c.red)},\\,{chem(c.ox)}"]
            if c.red in GASES or c.ox in GASES:
                gas, other = (c.red, c.ox) if c.red in GASES else (c.ox, c.red)
                other = "H^+" if other == "H2O" else other
                pair = [chem(material(h.electrode or "Pt")), chem(gas), chem(other)]
        parts.append(pair if k == minus else pair[::-1])
    joint = r" \;\Vert\; " if sc.separator == "bridge" else r" \;\vert\; "
    return r" \;\vert\; ".join(parts[0]) + joint + r" \;\vert\; ".join(parts[1])
