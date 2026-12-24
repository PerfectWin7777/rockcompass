"""What the chemistry tools share: solutions and their equilibria, reference data, formulas, a sketch with unknowns.

Equilibria are solved from the charge balance: every dissolved form and every
spectator ion counts, water included, so a titration curve is the solution of
an equation and not a drawn S. Concentrations stand for activities.
"""

import math
import re
from typing import Any, ClassVar, Dict, Iterator, List, Literal, Mapping, NamedTuple, Optional, Sequence, Set, Tuple, Union

import numpy as np
from pydantic import Field, PrivateAttr, model_validator

from ..drafting.drawing import Box
from ..drafting.scales import physical
from ..errors import SpecError
from ..render.escape import safe_math, safe_text
from ..style import _STYLING, Ready, current, label_font, part, record, restored, stack, text_names, write_label
from ._base import Spec, _rename_keys
from ._physics import SMALL_TIP, TIP, Graph, PhysicsSpec, Sketch, factor, label_size, number
from ._units import _plain as _spelled, read_number
from .chemistry.formula import FormulaError, parse_species

Point = Tuple[float, float]
R_GAS = 8.314462618
FARADAY = 96485.33212
#: RT ln(10) / F at 25 degrees C, in V.
NERNST = R_GAS * 298.15 * math.log(10) / FARADAY


def aliases(data: Any, names: Dict[str, str]) -> Any:
    """The other names of a field read as that field."""
    if isinstance(data, dict):
        data = dict(data)
        for alias, field in names.items():
            if alias in data and field not in data:
                data[field] = data.pop(alias)
    return data


# -- formulas ---------------------------------------------------------------------------

_CHARGE = re.compile(r"(?:\^\{?(\d*[+-])\}?|(?<=[A-Za-z\])\d])([+-]))$")
_STATE = re.compile(r"\((aq|s|l|g)\)$")


def split_charge(text: str) -> Tuple[str, str]:
    """``("SO4", "2-")`` from ``SO4^2-``, ``SO4^{2-}`` or ``SO4 2-``."""
    text = text.strip().replace("−", "-").replace("⁺", "+").replace("⁻", "-")
    m = re.match(r"^(.*\S)\s+(\d?[+-])$", text)
    if m:
        return m.group(1), m.group(2)
    m = re.match(r"^([A-Z][a-z]?)(\d)([+-])$", text) or re.match(r"^(.*[A-Za-z)\]]\d)(\d)([+-])$", text)
    if m and text not in ("I3-", "N3-", "O2-"):          # Fe2+ is Fe^2+, SO42- is SO4^2-
        return m.group(1), m.group(2) + m.group(3)
    m = _CHARGE.search(text)
    if not m:
        return text, ""
    return text[:m.start()], m.group(1) or m.group(2)


def formula_key(text: str) -> str:
    """One spelling of a formula: ``SO4^{2-}``, ``SO4 2-`` and ``SO4^2-`` give ``SO4^2-``."""
    body, charge = split_charge(_STATE.sub("", str(text).strip()))
    return body.replace(" ", "") + (f"^{charge}" if charge else "")


#: Formulas whose charges sit inside.
_WRITTEN = {"H3NCH2COO": r"\mathrm{{}^{+}H_3N-CH_2-COO^{-}}", "H3NCH2COOH^+": r"\mathrm{{}^{+}H_3N-CH_2-COOH}",
            "H2NCH2COO^-": r"\mathrm{H_2N-CH_2-COO^{-}}"}


def chem(text: str) -> str:
    """A formula for math mode: ``SO4^2-`` gives ``\\mathrm{SO_4^{2-}}``. Another text is written as text."""
    raw = str(text).strip()
    if raw in _WRITTEN:
        return _WRITTEN[raw]
    if "$" in raw or "\\" in raw:
        return safe_math(raw.replace("$", ""))
    state = _STATE.search(raw)
    body, charge = split_charge(_STATE.sub("", raw))
    try:
        parse_species(formula_key(raw))
    except (FormulaError, ValueError):
        if not re.fullmatch(r"(?:e|R|A|B|HA|BH|AH|H?2?A|Ar|Ph|Me|Et|[A-Z][a-z]?|[\d()\[\]=.-])+", body):
            return rf"\text{{{safe_text(raw, 60)}}}"
    out = ""
    for piece in re.findall(r"\d+|\.|[^\d.]+", body):
        if piece.isdigit():
            out += piece if not out or out.endswith(r"\cdot ") else "_" + (piece if len(piece) == 1 else f"{{{piece}}}")
        elif piece == ".":
            out += r"\cdot "
        else:
            out += piece
    if charge:
        out += f"^{{{charge}}}" if len(charge) > 1 else f"^{charge}"
    if state:
        out += f"\\,({state.group(1)})"
    return f"\\mathrm{{{out}}}"


def charge_of(text: str) -> int:
    """The charge written in a formula."""
    c = split_charge(text)[1]
    if not c:
        return 0
    size = int(c[:-1] or 1)
    return size if c[-1] == "+" else -size


# -- reference data at 25 degrees C ---------------------------------------------------------------

class Family(NamedTuple):
    """An acid and its conjugate bases, the most protonated form first."""

    forms: Tuple[str, ...]
    pka: Tuple[float, ...]


#: pKa in water at 25 degrees C (CRC Handbook of Chemistry and Physics, 84th ed., the values of the LibreTexts
#: tables E1 and E2; amino acids and the acids missing there from the CRC). A specification may give its own.
FAMILIES: Dict[str, Family] = {k: Family(tuple(f), tuple(p)) for k, f, p in (
    ("ethanoic", ["CH3COOH", "CH3COO^-"], [4.76]),
    ("methanoic", ["HCOOH", "HCOO^-"], [3.75]),
    ("propanoic", ["C2H5COOH", "C2H5COO^-"], [4.87]),
    ("benzoic", ["C6H5COOH", "C6H5COO^-"], [4.20]),
    ("lactic", ["C3H6O3", "C3H5O3^-"], [3.86]),
    ("salicylic", ["C7H6O3", "C7H5O3^-"], [2.98]),
    ("aspirin", ["C9H8O4", "C9H7O4^-"], [3.49]),
    ("ascorbic", ["C6H8O6", "C6H7O6^-"], [4.04]),
    ("chloroethanoic", ["CH2ClCOOH", "CH2ClCOO^-"], [2.87]),
    ("hydrofluoric", ["HF", "F^-"], [3.20]),
    ("nitrous", ["HNO2", "NO2^-"], [3.25]),
    ("hypochlorous", ["HClO", "ClO^-"], [7.40]),
    ("hydrocyanic", ["HCN", "CN^-"], [9.21]),
    ("boric", ["H3BO3", "H2BO3^-"], [9.27]),
    ("phenol", ["C6H5OH", "C6H5O^-"], [9.99]),
    ("ammonium", ["NH4^+", "NH3"], [9.25]),
    ("methylammonium", ["CH3NH3^+", "CH3NH2"], [10.66]),
    ("ethylammonium", ["C2H5NH3^+", "C2H5NH2"], [10.65]),
    ("dimethylammonium", ["(CH3)2NH2^+", "(CH3)2NH"], [10.73]),
    ("diethylammonium", ["(C2H5)2NH2^+", "(C2H5)2NH"], [10.84]),
    ("trimethylammonium", ["(CH3)3NH^+", "(CH3)3N"], [9.80]),
    ("anilinium", ["C6H5NH3^+", "C6H5NH2"], [4.60]),
    ("pyridinium", ["C5H5NH^+", "C5H5N"], [5.23]),
    ("hydrogensulfate", ["HSO4^-", "SO4^2-"], [1.99]),
    ("carbonic", ["H2CO3", "HCO3^-", "CO3^2-"], [6.35, 10.33]),
    ("sulfurous", ["H2SO3", "HSO3^-", "SO3^2-"], [1.85, 7.20]),
    ("oxalic", ["H2C2O4", "HC2O4^-", "C2O4^2-"], [1.25, 3.81]),
    ("phosphoric", ["H3PO4", "H2PO4^-", "HPO4^2-", "PO4^3-"], [2.16, 7.21, 12.32]),
    ("citric", ["C6H8O7", "C6H7O7^-", "C6H6O7^2-", "C6H5O7^3-"], [3.13, 4.76, 6.40]),
    ("glycine", ["H3NCH2COOH^+", "H3NCH2COO", "H2NCH2COO^-"], [2.35, 9.78]),
)}

#: Names people write for an acid, a base or a salt.
_NAMES = {
    "acetic acid": "CH3COOH", "ethanoic acid": "CH3COOH", "acide acetique": "CH3COOH", "acide ethanoique": "CH3COOH",
    "vinegar": "CH3COOH", "vinaigre": "CH3COOH", "formic acid": "HCOOH", "methanoic acid": "HCOOH",
    "acide formique": "HCOOH", "acide methanoique": "HCOOH", "benzoic acid": "C6H5COOH", "acide benzoique": "C6H5COOH",
    "propanoic acid": "C2H5COOH", "acide propanoique": "C2H5COOH", "lactic acid": "C3H6O3", "acide lactique": "C3H6O3",
    "aspirin": "C9H8O4", "aspirine": "C9H8O4", "acetylsalicylic acid": "C9H8O4",
    "acide acetylsalicylique": "C9H8O4", "ascorbic acid": "C6H8O6", "acide ascorbique": "C6H8O6", "vitamin c": "C6H8O6",
    "vitamine c": "C6H8O6", "salicylic acid": "C7H6O3", "acide salicylique": "C7H6O3",
    "ammonia": "NH3", "ammoniac": "NH3", "ammoniaque": "NH3", "ammonium": "NH4^+", "methylamine": "CH3NH2",
    "ethylamine": "C2H5NH2", "aniline": "C6H5NH2", "dimethylamine": "(CH3)2NH", "trimethylamine": "(CH3)3N",
    "diethylamine": "(C2H5)2NH", "pyridine": "C5H5N", "phenol": "C6H5OH",
    "hydrochloric acid": "HCl", "acide chlorhydrique": "HCl", "nitric acid": "HNO3", "acide nitrique": "HNO3",
    "sulfuric acid": "H2SO4", "sulphuric acid": "H2SO4", "acide sulfurique": "H2SO4", "phosphoric acid": "H3PO4",
    "acide phosphorique": "H3PO4", "citric acid": "C6H8O7", "acide citrique": "C6H8O7", "oxalic acid": "H2C2O4",
    "acide oxalique": "H2C2O4", "sodium hydroxide": "NaOH", "soude": "NaOH", "hydroxyde de sodium": "NaOH",
    "potassium hydroxide": "KOH", "potasse": "KOH", "hydroxyde de potassium": "KOH", "sodium carbonate": "Na2CO3",
    "carbonate de sodium": "Na2CO3", "sodium bicarbonate": "NaHCO3", "bicarbonate de sodium": "NaHCO3",
    "sodium ethanoate": "CH3COONa", "sodium acetate": "CH3COONa", "ethanoate de sodium": "CH3COONa",
    "acetate de sodium": "CH3COONa", "hypochlorous acid": "HClO", "acide hypochloreux": "HClO", "glycine": "H2NCH2COOH",
    "silver nitrate": "AgNO3", "nitrate d'argent": "AgNO3", "sodium chloride": "NaCl", "chlorure de sodium": "NaCl",
    "hydrofluoric acid": "HF", "acide fluorhydrique": "HF", "carbonic acid": "H2CO3", "acide carbonique": "H2CO3",
}
_SPELL = {"CH3CO2H": "CH3COOH", "HCO2H": "HCOOH", "CH3CO2^-": "CH3COO^-", "HCO2^-": "HCOO^-", "C6H5CO2H": "C6H5COOH",
          "HOCl": "HClO", "OCl^-": "ClO^-", "NaCH3COO": "CH3COONa", "CO2": "H2CO3", "CO2.H2O": "H2CO3", "NH4OH": "NH3",
          "H3O": "H3O^+", "OH": "OH^-", "H^+": "H3O^+", "HO^-": "OH^-", "C2H4O2": "CH3COOH",
          "NH2CH2COOH": "H2NCH2COOH"}

CATIONS = {"Na": 1, "K": 1, "Li": 1, "NH4": 1, "Ag": 1, "Ca": 2, "Mg": 2, "Ba": 2, "Sr": 2, "Cu": 2, "Zn": 2, "Pb": 2}
STRONG_ANIONS = {"Cl": 1, "Br": 1, "I": 1, "NO3": 1, "ClO4": 1}

#: Molar conductivity of the ions in water at 25 degrees C, in mS m2 / mol, for the whole ion
#: (CRC Handbook of Chemistry and Physics, 87th ed., p. 5-78, ionic conductivity at infinite dilution).
CONDUCTIVITY = {
    "H3O^+": 34.97, "Li^+": 3.87, "Na^+": 5.01, "K^+": 7.35, "NH4^+": 7.35, "Ag^+": 6.19, "Mg^2+": 10.60,
    "Ca^2+": 11.89, "Sr^2+": 11.89, "Ba^2+": 12.73, "Cu^2+": 10.72, "Zn^2+": 10.56, "Pb^2+": 14.2,
    "OH^-": 19.8, "F^-": 5.54, "Cl^-": 7.63, "Br^-": 7.81, "I^-": 7.68, "NO3^-": 7.14, "ClO4^-": 6.73, "HCO3^-": 4.45,
    "CO3^2-": 13.86, "CH3COO^-": 4.09, "HCOO^-": 5.46, "C6H5COO^-": 3.24, "C2H5COO^-": 3.58, "HSO4^-": 5.2,
    "SO4^2-": 16.0, "H2PO4^-": 3.6, "HPO4^2-": 11.4, "PO4^3-": 27.8, "CH3NH3^+": 5.87, "NO2^-": 7.18, "CN^-": 7.8,
}
#: Precipitates of one ion with one ion: pKs at 25 degrees C.
PRECIPITATES = {("Ag^+", "Cl^-"): ("AgCl", 9.75), ("Ag^+", "Br^-"): ("AgBr", 12.27), ("Ag^+", "I^-"): ("AgI", 16.07),
                ("Ba^2+", "SO4^2-"): ("BaSO4", 9.97)}


def _plain(name: str) -> str:
    import unicodedata

    text = unicodedata.normalize("NFKD", name.strip().lower())
    return " ".join("".join(c for c in text if not unicodedata.combining(c)).replace("’", "'").split())


def known_formula(name: str) -> str:
    """The formula of a species given by a name, a formula or another spelling."""
    if _plain(name) in _NAMES:
        return _NAMES[_plain(name)]
    key = formula_key(name)
    return _SPELL.get(key, key)


class Substance(NamedTuple):
    """What one mole of a solute gives in water."""

    formula: str
    forms: Tuple[str, ...]          # the acid-base family, most protonated first; empty for a strong one
    pka: Tuple[float, ...]
    added: int                      # which form was dissolved
    ions: Dict[str, float]          # spectator ions, per mole
    protons: int                    # H3O+ released completely, per mole (negative: OH-)


def _family(formula: str) -> Optional[Tuple[Family, int]]:
    for family in FAMILIES.values():
        if formula in family.forms:
            return family, family.forms.index(formula)
    return None


def substance(name: str) -> Substance:
    """Read a solute: an acid, a base or a salt."""
    f = known_formula(name)
    strong = {"HCl": "Cl^-", "HBr": "Br^-", "HI": "I^-", "HNO3": "NO3^-", "HClO4": "ClO4^-"}
    if f in strong:
        return Substance(f, (), (), 0, {strong[f]: 1}, 1)
    if f == "H3O^+":
        return Substance(f, (), (), 0, {"anion": 1}, 1)
    if f == "OH^-":
        return Substance(f, (), (), 0, {"cation": 1}, -1)
    if f == "H2SO4":
        fam = FAMILIES["hydrogensulfate"]
        return Substance(f, fam.forms, fam.pka, 0, {}, 1)
    if f == "H2NCH2COOH":
        fam = FAMILIES["glycine"]
        return Substance(f, fam.forms, fam.pka, 1, {}, 0)
    found = _family(f)
    if found:
        fam, i = found
        z = charge_of(f)
        return Substance(f, fam.forms, fam.pka, i, {} if z == 0 else {"cation" if z < 0 else "anion": abs(z)}, 0)
    m = re.fullmatch(r"(Na|K|Li|Ca|Ba|Sr)\(?OH\)?(2?)", f)
    if m and CATIONS[m.group(1)] == int(m.group(2) or 1):
        n = CATIONS[m.group(1)]
        return Substance(f, (), (), 0, {ion_name(m.group(1), n): 1}, -n)
    salt = _salt(f)
    if salt:
        return salt
    raise SpecError(f"'{name}' is not in the table of acids, bases and salts: give its 'kind' (weak_acid, weak_base, "
                    "strong_acid or strong_base) and, for a weak one, its 'pKa'")


def ion_name(body: str, charge: int) -> str:
    size = str(abs(charge)) if abs(charge) > 1 else ""
    return f"{body}^{size}{'+' if charge > 0 else '-'}"


def _salt(f: str) -> Optional[Substance]:
    """A soluble salt written cation first (``Na2CO3``, ``NH4Cl``, ``AgNO3``) or as an organic one (``CH3COONa``)."""
    for body in ("CH3COO", "HCOO", "C6H5COO", "C2H5COO"):
        for metal in ("Na", "K"):
            if f == body + metal:
                fam, i = _family(body + "^-")   # type: ignore[misc]
                return Substance(f, fam.forms, fam.pka, i, {metal + "^+": 1}, 0)
    anions: Dict[str, int] = dict(STRONG_ANIONS)
    for fam in FAMILIES.values():
        for form in fam.forms:
            if charge_of(form) < 0:
                anions[split_charge(form)[0]] = -charge_of(form)
    cations = dict(CATIONS)
    for fam in FAMILIES.values():
        if charge_of(fam.forms[0]) == 1 and len(fam.forms) == 2:
            cations[split_charge(fam.forms[0])[0]] = 1
    for cation in sorted(cations, key=len, reverse=True):
        zc = cations[cation]
        for anion, za in anions.items():
            g = math.gcd(zc, za)
            nc, na = za // g, zc // g
            left = cation if nc == 1 else (f"({cation})" if cation == "NH4" else cation) + str(nc)
            right = anion if na == 1 else (anion if re.fullmatch("[A-Z][a-z]?", anion) else f"({anion})") + str(na)
            if f != left + right:
                continue
            cat, an = ion_name(cation, zc), ion_name(anion, -za)
            weak_cation, weak_anion = _family(cat), _family(an)
            if weak_cation and weak_anion:
                return None                       # two families in one salt: give them as two solutes
            for weak, other, count, spectators in ((weak_cation, an, nc, na), (weak_anion, cat, na, nc)):
                if weak and count == 1:
                    return Substance(f, weak[0].forms, weak[0].pka, weak[1], {other: spectators}, 0)
            if not weak_cation and not weak_anion:
                return Substance(f, (), (), 0, {cat: nc, an: na}, 0)
    return None


# -- values with their unit --------------------------------------------------------------

_MOLAR = {"mol/l": 1.0, "m": 1.0, "mol.l-1": 1.0, "mol/dm3": 1.0, "mol.dm-3": 1.0, "mmol/l": 1e-3, "mm": 1e-3, "mmol.l-1": 1e-3,
          "mol/m3": 1e-3, "mol.m-3": 1e-3, "umol/l": 1e-6, "um": 1e-6, "umol.l-1": 1e-6}
_SECONDS = {"s": 1.0, "ms": 1e-3, "min": 60.0, "mn": 60.0, "h": 3600.0, "day": 86400.0, "days": 86400.0, "d": 86400.0, "j": 86400.0,
            "jours": 86400.0, "jour": 86400.0, "sec": 1.0, "seconds": 1.0, "secondes": 1.0, "minutes": 60.0, "minute": 60.0,
            "hours": 3600.0, "hour": 3600.0, "heures": 3600.0, "heure": 3600.0, "year": 31557600.0, "years": 31557600.0, "an": 31557600.0,
            "ans": 31557600.0}
#: The units read for each kind of quantity, and what one of them is worth in the unit of the field.
LAB_UNITS: Dict[str, Dict[str, float]] = {
    "mol/L": _MOLAR,
    "mL": {"ml": 1.0, "cm3": 1.0, "cc": 1.0, "cl": 10.0, "dl": 100.0, "l": 1000.0, "dm3": 1000.0, "ul": 1e-3, "mm3": 1e-3, "m3": 1e6},
    "kJ/mol": {"kj/mol": 1.0, "kj.mol-1": 1.0, "kj": 1.0, "j/mol": 1e-3, "j.mol-1": 1e-3, "kcal/mol": 4.184, "kcal.mol-1": 4.184,
               "ev": 96.48533212},
    "s": _SECONDS,
    "A": {"a": 1.0, "ma": 1e-3, "amperes": 1.0, "ka": 1e3},
    "V": {"v": 1.0, "mv": 1e-3, "volts": 1.0},
    "bar": {"bar": 1.0, "atm": 1.01325, "mbar": 1e-3, "hpa": 1e-3, "kpa": 1e-2, "pa": 1e-5, "mmhg": 1.33322e-3},
    "g/mL": {"g/ml": 1.0, "g/cm3": 1.0, "g.ml-1": 1.0, "g.cm-3": 1.0, "kg/l": 1.0, "kg/m3": 1e-3, "g/l": 1e-3},
    "L/mol": {"l/mol": 1.0, "l.mol-1": 1.0, "dm3/mol": 1.0, "dm3.mol-1": 1.0},
    "degC": {"degc": 1.0, "c": 1.0, "deg": 1.0, "k": 1.0, "degf": 1.0},
    "": {"": 1.0, "%": 0.01},
}
_ASKED = ("?", "??", "unknown", "inconnu", "inconnue")


def unit_key(text: str) -> str:
    """One spelling for a unit: ``mol·L⁻¹``, ``mol L^-1`` and ``mol.L-1`` are the same."""
    s = _spelled(text).replace("^", "").replace(" per ", "/").replace(" par ", "/").replace("*", ".").strip().lower()
    return re.sub(r"\s*/\s*", "/", re.sub(r"\s+", ".", s))


def lab_value(text: str, unit: str, name: str) -> float:
    """The number of a field in ``unit``, from a text with or without its own unit (``"25 mL"``, ``"0,1 mol/L"``)."""
    found = read_number(text)
    if found is None:
        raise ValueError(f"{name}: '{text}' is not a number")
    value, tail = found
    if not tail:
        return value
    key = unit_key(tail)
    if unit == "degC":
        if key == "k":
            return value - 273.15
        if key == "degf":
            return (value - 32) / 1.8
    factor = LAB_UNITS[unit].get(key)
    if factor is None:
        raise ValueError(f"{name}: '{text}' does not have the right unit; " +
                         (f"a value in {unit.replace('degC', 'degrees C')} is expected" if unit else "a plain number is expected"))
    return float(f"{value * factor:.12g}")


class LabPart(Spec):
    """A part of a chemistry specification: its numbers may be texts with their unit."""

    #: The unit of each number of the class (a key of :data:`LAB_UNITS`).
    units: ClassVar[Dict[str, str]] = {}

    @model_validator(mode="before")
    @classmethod
    def _quantities(cls, data: Any) -> Any:
        if not isinstance(data, Mapping):
            return data
        out = dict(data)
        for name, unit in cls.units.items():
            value = out.get(name)
            if isinstance(value, str):
                out[name] = lab_value(value, unit, name)
            elif isinstance(value, (list, tuple)):
                out[name] = [lab_value(v, unit, name) if isinstance(v, str) else v for v in value]
        return out


# -- solutions --------------------------------------------------------------------------

Numbers = Union[float, List[float]]


class Solution(LabPart):
    """A solution: what is dissolved, its concentration and its volume."""

    units = {"concentration": "mol/L", "volume": "mL", "pKa": "", "pKb": "", "Ka": "", "Kb": ""}

    species: Optional[str] = Field(None, max_length=60, description=(
        "Formula or name of the solute: 'HCl', 'CH3COOH', 'NH3', 'NaOH', 'Na2CO3', 'acetic acid', 'soude'... Its pKa "
        "and its ions are known. Leave it out and give 'kind' for an unnamed acid or base."))
    kind: Optional[Literal["strong_acid", "weak_acid", "strong_base", "weak_base"]] = Field(
        None, description="For a solute the tool does not know, or an unnamed one (AH, B).")
    pKa: Optional[Numbers] = Field(None, description="pKa of the couple; a list for a polyacid. Replaces the value of "
                                                     "the table.")
    pKb: Optional[float] = Field(None, description="Or the pKb of a weak base.")
    Ka: Optional[float] = Field(None, gt=0, description="Or the constant itself.")
    Kb: Optional[float] = Field(None, gt=0)
    concentration: Optional[float] = Field(None, gt=0, le=20, description="In mol/L (mol/dm3, M).")
    volume: Optional[float] = Field(None, gt=0, description="In mL (cm3).")
    label: Optional[str] = Field(None, max_length=60, description="Name written on the figure.")

    @model_validator(mode="before")
    @classmethod
    def _forms(cls, data: Any) -> Any:
        if isinstance(data, str):
            return {"species": data}
        return aliases(data, {"C": "concentration", "c": "concentration", "V": "volume", "v": "volume",
                              "formula": "species", "name": "species", "acid": "species", "base": "species",
                              "volume_mL": "volume", "type": "kind", "volume_ml": "volume", "pka": "pKa",
                              "pkb": "pKb", "ka": "Ka", "kb": "Kb"})

    @model_validator(mode="after")
    def _known(self) -> "Solution":
        if self.species is None and self.kind is None:
            raise ValueError("give the 'species' (HCl, CH3COOH, NaOH...) or the 'kind' of the solute")
        if self.species is not None and self.kind is None:
            try:
                substance(self.species)
            except SpecError as exc:
                if self.pKa is None:
                    raise ValueError(str(exc)) from None
                raise ValueError(f"'{self.species}' has a pKa but is it an acid or a base? give its 'kind'") from None
        if self.kind in ("weak_acid", "weak_base") and self.constants() is None and not self._table():
            raise ValueError(f"a {self.kind.replace('_', ' ')} needs its 'pKa'")
        return self

    def _table(self) -> Optional[Substance]:
        if self.species is None:
            return None
        try:
            return substance(self.species)
        except SpecError:
            return None

    def constants(self) -> Optional[Tuple[float, ...]]:
        if self.pKa is not None:
            values = self.pKa if isinstance(self.pKa, list) else [self.pKa]
            return tuple(sorted(float(v) for v in values))
        if self.Ka is not None:
            return (-math.log10(self.Ka),)
        if self.pKb is not None:
            return (14.0 - self.pKb,)
        if self.Kb is not None:
            return (14.0 + math.log10(self.Kb),)
        return None

    def solute(self) -> Substance:
        """The substance, with the constants of the specification."""
        known, given = self._table(), self.constants()
        if known is not None and (self.kind is None or known.forms or known.protons):
            if given is None:
                return known
            if known.forms and len(given) == len(known.pka):
                return known._replace(pka=given)
            if known.forms:
                raise SpecError(f"{known.formula} has {len(known.pka)} pKa; {len(given)} given")
            return known
        kind = self.kind or "weak_acid"
        name = formula_key(self.species) if self.species else ("AH" if "acid" in kind else "B")
        if kind == "strong_acid":
            return Substance(name, (), (), 0, {"anion": 1}, 1)
        if kind == "strong_base":
            return Substance(name, (), (), 0, {"cation": 1}, -1)
        pka = given or (4.8,)
        n = len(pka)
        if kind == "weak_acid":
            forms = (["AH", "A^-"] if n == 1 else [f"H{n}A"] + [
                f"{'H' + (str(n - k) if n - k > 1 else '') if n > k else ''}A^{str(k) if k > 1 else ''}-"
                for k in range(1, n + 1)])
            if self.species:
                forms[0] = name
                if n == 1:
                    forms[1] = _conjugate_base(name)
            return Substance(name, tuple(forms), pka, 0, {}, 0)
        forms = ["BH^+", "B"] if n == 1 else [f"BH{n - k if n - k > 1 else ''}^{n - k if n - k > 1 else ''}+"
                                                for k in range(n)] + ["B"]
        if self.species:
            forms[-1] = name
            if n == 1:
                forms[0] = f"{name}H^+"
        return Substance(name, tuple(forms), pka, n, {}, 0)


def _conjugate_base(name: str) -> str:
    if name.endswith("COOH"):
        return name[:-1] + "^-"
    if name.startswith("H") and not name.startswith("He"):
        return name[1:] + "^-"
    return "A^-"


class Mixture:
    """Solutes in one solution: ``[(substance, concentration in mol/L), ...]``."""

    def __init__(self, solutes: Sequence[Tuple[Substance, Any]], pkw: float = 14.0) -> None:
        self.solutes, self.pkw = list(solutes), pkw

    @staticmethod
    def fractions(s: Substance, ph: Any) -> List[Any]:
        """Share of each form of an acid-base family at a pH."""
        ph = np.asarray(ph, float)
        logs = [np.zeros_like(ph)]
        for k in s.pka:
            logs.append(logs[-1] + ph - k)
        top = np.maximum.reduce(logs)
        parts = [10.0 ** (v - top) for v in logs]
        total = sum(parts)
        return [p / total for p in parts]

    def balance(self, ph: Any) -> Any:
        """Sum of the charges; it falls when the pH rises, and is zero at equilibrium."""
        ph = np.asarray(ph, float)
        q = 10.0 ** (-ph) - 10.0 ** (ph - self.pkw)
        for s, c in self.solutes:
            for ion, n in s.ions.items():
                q = q + c * n * ion_charge(ion)
            if s.forms:
                for form, x in zip(s.forms, self.fractions(s, ph)):
                    q = q + c * x * charge_of(form)
        return q

    def ph(self) -> Any:
        """The pH: bisection of the charge balance."""
        shape = np.broadcast(*[np.asarray(c, float) for _, c in self.solutes]).shape if self.solutes else ()
        lo, hi = np.full(shape, -2.0), np.full(shape, self.pkw + 2.0)
        for _ in range(60):
            mid = (lo + hi) / 2
            up = self.balance(mid) > 0
            lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
        return (lo + hi) / 2

    def contents(self, ph: Any) -> Dict[str, Any]:
        """Concentration of every dissolved species at a pH."""
        out: Dict[str, Any] = {"H3O^+": 10.0 ** (-np.asarray(ph, float)), "OH^-": 10.0 ** (np.asarray(ph, float) - self.pkw)}
        for s, c in self.solutes:
            for ion, n in s.ions.items():
                out[ion] = out.get(ion, 0.0) + c * n
            if s.forms:
                for form, x in zip(s.forms, self.fractions(s, ph)):
                    out[form] = out.get(form, 0.0) + c * x
        return out


def ion_charge(ion: str) -> int:
    return {"cation": 1, "anion": -1}.get(ion) or charge_of(ion)


# -- indicators ----------------------------------------------------------------------------

#: Colour change of the usual indicators: (low, high, colour of the acid form, colour of the base form)
#: with the names in English and in French.
INDICATORS = {
    "methyl_orange": (3.1, 4.4, "red", "yellow", "methyl orange", "hélianthine"),
    "bromophenol_blue": (3.0, 4.6, "yellow", "violet", "bromophenol blue", "bleu de bromophénol"),
    "bromocresol_green": (3.8, 5.4, "yellow", "blue", "bromocresol green", "vert de bromocrésol"),
    "methyl_red": (4.2, 6.2, "red", "yellow", "methyl red", "rouge de méthyle"),
    "litmus": (5.0, 8.0, "red", "blue", "litmus", "tournesol"),
    "bromothymol_blue": (6.0, 7.6, "yellow", "blue", "bromothymol blue", "bleu de bromothymol"),
    "phenol_red": (6.6, 8.0, "yellow", "red", "phenol red", "rouge de phénol"),
    "cresol_red": (7.2, 8.8, "yellow", "red", "cresol red", "rouge de crésol"),
    "thymol_blue": (8.0, 9.6, "yellow", "blue", "thymol blue", "bleu de thymol"),
    "phenolphthalein": (8.2, 10.0, "colourless", "magenta", "phenolphthalein", "phénolphtaléine"),
    "thymolphthalein": (9.4, 10.6, "colourless", "blue", "thymolphthalein", "thymolphtaléine"),
    "alizarin_yellow": (10.1, 12.0, "yellow", "red", "alizarin yellow", "jaune d'alizarine"),
}
_INDICATOR_NAMES = {_plain(v[4]): k for k, v in INDICATORS.items()}
_INDICATOR_NAMES.update({_plain(v[5]): k for k, v in INDICATORS.items()})
_INDICATOR_NAMES.update({"helianthin": "methyl_orange", "bbt": "bromothymol_blue", "btb": "bromothymol_blue",
                         "pp": "phenolphthalein", "phenolphtaleine": "phenolphthalein", "phenolphtalein": "phenolphthalein",
                         "methylorange": "methyl_orange"})
#: What is seen between the two colours.
BETWEEN = {("red", "yellow"): "orange", ("yellow", "blue"): "green", ("yellow", "red"): "orange", ("red", "blue"): "violet",
           ("colourless", "magenta"): "magenta!12", ("colourless", "blue"): "blue!12", ("yellow", "violet"): "gray!30"}
TINTS = {"red": "red!30", "yellow": "yellow!45", "blue": "blue!25", "violet": "violet!28", "magenta": "magenta!28",
         "colourless": "white", "green": "green!25", "orange": "orange!35", "pink": "magenta!20"}


class Indicator(LabPart):
    """A coloured indicator: one of the table, or its own zone and colours."""

    units = {"low": "", "high": ""}

    name: str = Field(..., max_length=40, description="'phenolphthalein', 'bromothymol_blue', 'methyl_orange'...")
    low: Optional[float] = Field(None, description="pH where the colour starts to change.")
    high: Optional[float] = Field(None, description="pH where the change is over.")
    acid_color: Optional[str] = Field(None, max_length=20, description="red, yellow, blue, violet, magenta, green, "
                                                                       "orange, pink or colourless.")
    base_color: Optional[str] = Field(None, max_length=20)

    @model_validator(mode="before")
    @classmethod
    def _forms(cls, data: Any) -> Any:
        return {"name": data} if isinstance(data, str) else data

    @model_validator(mode="after")
    def _known(self) -> "Indicator":
        if self.key is None and (self.low is None or self.high is None):
            raise ValueError(f"unknown indicator '{self.name}': give its 'low' and 'high' pH, or one of "
                             + ", ".join(INDICATORS))
        if self.zone[0] >= self.zone[1]:
            raise ValueError("an indicator changes from its 'low' to its 'high' pH")
        return self

    @property
    def key(self) -> Optional[str]:
        k = _plain(self.name)
        return k.replace(" ", "_") if k.replace(" ", "_") in INDICATORS else _INDICATOR_NAMES.get(k)

    @property
    def zone(self) -> Tuple[float, float]:
        row = INDICATORS[self.key] if self.key else (0.0, 14.0)
        return (row[0] if self.low is None else self.low, row[1] if self.high is None else self.high)

    @property
    def middle(self) -> str:
        """The tint in the middle of the change."""
        row = INDICATORS[self.key] if self.key else (0, 0, "yellow", "blue")
        pair = ((self.acid_color or row[2]).lower(), (self.base_color or row[3]).lower())
        found = BETWEEN.get(pair, "gray!20")
        return TINTS.get(found, found)

    @property
    def tints(self) -> Tuple[str, str]:
        row = INDICATORS[self.key] if self.key else (0, 0, "yellow", "blue")
        names = [(self.acid_color or row[2]).lower(), (self.base_color or row[3]).lower()]
        return tuple(TINTS.get(n.replace("colorless", "colourless"), "white") for n in names)   # type: ignore[return-value]

    def written(self, language: str) -> str:
        if self.key and _plain(self.name).replace(" ", "_") == self.key or self.key and _plain(self.name) in _INDICATOR_NAMES:
            return INDICATORS[self.key][5 if language == "fr" else 4]
        return self.name


# -- the specification and the sketch ------------------------------------------------------

def _symbol(text: str) -> str:
    plain = re.sub(r"[^a-z0-9]", "", text.lower().replace("\\mathrm", "").replace("\\text", ""))
    return plain + ("'" if "'" in text or "\\prime" in text else "")          # E_a' is not E_a


#: The symbol of a field given as "?".
_ASKED_AS = {
    "concentration": "C", "C": "C", "c": "C", "volume": "V", "V": "V", "v": "V", "pKa": "\\mathrm{p}K_a", "pka": "\\mathrm{p}K_a", "equivalence_volume": "V_E",
    "V_E": "V_E", "VE": "V_E", "Veq": "V_E", "enthalpy": "\\Delta H", "delta_H": "\\Delta H", "dH": "\\Delta H", "deltaH": "\\Delta H",
    "activation_energy": "E_a", "Ea": "E_a", "rate_constant": "k", "k": "k", "half_life": "t_{1/2}", "t_half": "t_{1/2}", "E0": "E^\\circ",
    "duration": "t", "time": "t", "current": "I", "temperature": "T", "initial": "C_0", "C0": "C_0", "stock": "C_0", "V0": "V_0",
    "pipette": "V_0", "pH": "\\mathrm{pH}", "ph": "\\mathrm{pH}", "reverse_activation_energy": "E_a'",
}


class LabSpec(PhysicsSpec):
    """Fields shared by the chemistry tools."""

    concentration_unit: Optional[Literal["mol/L", "mol.L-1", "mol/dm3", "mol.dm-3", "M"]] = Field(
        None, description="How concentrations are written; mol/L in English and mol.L-1 in French when omitted.")
    volume_unit: Literal["mL", "cm3"] = Field("mL", description="How volumes are written.")

    #: Unknowns already written as "?" somewhere on the figure.
    _met: Set[str] = PrivateAttr(default_factory=set)
    #: What a field given as "?" is called on the figure: ``analyte.concentration`` is ``C_A``.
    _means: Dict[str, str] = PrivateAttr(default_factory=dict)

    @model_validator(mode="wrap")
    @classmethod
    def _tolerant_names(cls, data: Any, handler: Any) -> Any:
        """A ``label`` beside the scene is the scene's name, not the table of ``labels``."""
        if isinstance(data, Mapping):
            text = data.get("label")
            data = _rename_keys(cls, {k: v for k, v in data.items() if k != "label" or not isinstance(v, str)})
            if isinstance(text, str):
                data["label"] = text
        return handler(data)

    @model_validator(mode="before")
    @classmethod
    def _question_marks(cls, data: Any) -> Any:
        """The fields given as "?" are the unknowns of the exercise; their values are left out."""
        if not isinstance(data, dict):
            return data
        data = aliases(data, {"unknowns": "unknown"})
        found: List[str] = []

        def walk(node: Any, path: Tuple[str, ...]) -> Any:
            if isinstance(node, dict):
                out = {}
                for key, value in node.items():
                    if isinstance(value, str) and value.strip() in _ASKED:
                        found.append(cls.asked_as(path + (str(key),)))
                    else:
                        out[key] = walk(value, path + (str(key),))
                return out
            if isinstance(node, list):
                return [walk(v, path + (str(k),)) for k, v in enumerate(node)]
            return node

        data = {k: v if k in ("unknown", "labels", "title") else walk(v, () if k == "scene" else (str(k),)) for k, v in data.items()}
        if found:
            given = data.get("unknown") or []
            data["unknown"] = [*([given] if isinstance(given, str) else given), *found]
        return data

    @classmethod
    def asked_as(cls, path: Tuple[str, ...]) -> str:
        """The symbol of a field given as "?", from the way that leads to it."""
        return _ASKED_AS.get(path[-1], path[-1])

    def asks(self, symbol: str) -> bool:
        """Whether the reader has to find ``symbol``."""
        key = _symbol(symbol)
        for name in self.unknown:
            if self._means.get(_symbol(name), _symbol(name)) == key:
                self._met.add(_symbol(name))
                return True
        return False

    def means(self, field: str, symbol: str) -> None:
        self._means[_symbol(field)] = _symbol(symbol)

    @property
    def molar(self) -> str:
        """The unit of a concentration, in math."""
        unit = self.concentration_unit or ("mol.L-1" if self.language == "fr" else "mol/L")
        return {"mol/L": r"\mathrm{mol/L}", "mol.L-1": r"\mathrm{mol \cdot L^{-1}}", "mol/dm3": r"\mathrm{mol/dm^3}",
                "mol.dm-3": r"\mathrm{mol \cdot dm^{-3}}", "M": r"\mathrm{M}"}[unit]

    @property
    def millilitre(self) -> str:
        return r"\mathrm{cm^3}" if self.volume_unit == "cm3" else r"\mathrm{mL}"


def exact_digits(x: float, digits: int) -> int:
    """More digits for a value given with more: 1930 s stays 1930 s, so that the printed data give the printed results."""
    given = len(f"{abs(x):.9e}".split("e")[0].replace(".", "").rstrip("0"))
    return given if digits < given <= 5 else digits


class LabSketch(Sketch):
    """The physics sketch with formulas, unknown values and units written in full."""

    @property
    def colon(self) -> str:
        """French puts a space before a colon."""
        return "~:" if self.spec.language == "fr" else ":"

    def put(self, symbol: str, x: Optional[float], unit: str = "", digits: Optional[int] = None) -> str:
        """``$C_A = 0.1\\,\\mathrm{mol/L}$``; ``unit`` is math. ``?`` for an unknown, the symbol alone without numbers."""
        if self.spec.asks(symbol):
            return f"${symbol} = \\,?$"
        if x is None or self.spec.qualitative:
            return f"${symbol}$"
        shown = digits or self.spec.digits
        value = number(x, exact_digits(x, shown) if self._is_given(x) else shown, self.spec.comma)
        return f"${symbol} = {value}{chr(92) + ',' + unit if unit else ''}$"

    def _is_given(self, x: float) -> bool:
        """Whether the user wrote this value (a computed one keeps the digits of the figure)."""
        if not hasattr(self, "_given_values"):
            def walk(v: Any) -> Iterator[float]:
                if isinstance(v, dict):
                    for u in v.values():
                        yield from walk(u)
                elif isinstance(v, (list, tuple)):
                    for u in v:
                        yield from walk(u)
                elif isinstance(v, (int, float)) and not isinstance(v, bool):
                    yield float(v)
            self._given_values = set(walk(self.spec.model_dump(exclude_unset=True)))
        return float(x) in self._given_values

    def _write_given(self) -> None:
        """Only the unknowns that no part of the figure shows are written with the data."""
        whole = self.spec
        left = [u for u in whole.unknown if _symbol(u) not in whole._met and "." not in u]
        self.spec = whole.model_copy(update={"unknown": left})
        super()._write_given()
        self.spec = whole

    def pk(self, symbol: str, x: float) -> str:
        """A pKa: two decimals at most, whatever its size."""
        return self.put(symbol, x, "", max(self.spec.digits, 4) if abs(x) >= 10 else None)

    def fixed(self, x: float, decimals: int = 1) -> str:
        """A number with a fixed number of decimals (a pH, a burette reading)."""
        text = f"{x:.{decimals}f}"
        if float(text) == 0:
            text = text.lstrip("-")
        return text.replace(".", "{,}") if self.spec.comma else text

    def answer(self, symbol: str, x: Optional[float], unit: str = "", digits: Optional[int] = None) -> None:
        """A computed value written under the figure with ``results``, unless the exercise asks for it."""
        if x is not None and not self.spec.asks(symbol):
            self.results.append(self.put(symbol, x, unit, digits))

    def below(self, text: str, y: float, gap: float = 0.2) -> float:
        """A line of text centred under the figure; returns its bottom."""
        box = self.bounds()
        self.put_text(((box.x0 + box.x1) / 2, y - physical(gap)), text, "north", "\\small")
        return y - physical(gap) - label_size(text)[1]

    def legend(self, items: Sequence[Tuple[str, ...]], right: Point, area: Optional[Box] = None) -> float:
        """A key, its top right corner at ``right``: for each line its style, its text and the name of what it stands for.

        The style moves it as a whole: to a side of the figure, or to a corner inside it (inside ``area``, the graph).
        Returns its bottom.
        """
        with part("legend"):
            look = dict(current(kind="text"))
            if look.get("show") is False or look.get("label") is False:
                record(" ")
                return right[1]
            rows = []
            for number, (style, text, *names) in enumerate(items, 1):
                record(text)
                with restored(()), part(*names, *text_names(text)):
                    own = current(kind="text")
                with restored(()), part(*text_names(text)):
                    text = write_label(text, {k: v for k, v in current(kind="text").items() if k == "label" and isinstance(v, str)})
                with part(f"legend_{number}"):
                    row = dict(current(kind="text"))
                if own.get("show") is False or row.get("show") is False:        # a curve that is hidden leaves the key
                    record(text)
                    continue
                text = write_label(renamed(text, *names), row)
                font = label_font("\\small", row)
                points = row.get("label_size") or (row["size"] if row.get("size", 0) >= 4 else 9.0)
                w, h = (v * points / 9.0 for v in label_size(text, font))
                rows.append((font, number, style, text, names, w + 0.06 + 0.04 * w, h))       # LaTeX sets some formulas a little wider than measured
            if not rows:
                return right[1]
            x, y = self._legend_place(look, right, area, max(r[5] for r in rows) + 0.75, sum(r[6] + 0.08 for r in rows))
            outside = [n for n in stack() if n != "legend"]
        color = look.get("label_color") or look.get("color")
        with restored(outside):
            for font, number, style, text, names, w, h in rows:
                y -= h / 2
                with part(*names):
                    self.segment((x - w - 0.75, y), (x - w - 0.1, y), style, register=False)
                with part("legend", f"legend_{number}"):
                    self.put_text((x, y), Ready(text), "east", font, 0.0, f"text={color}" if color else "")
                y -= h / 2 + 0.08
        return y

    def point(self, p: Point, r: float = 0.055, role: str = "black") -> None:
        """A filled point, or the ``marker`` that the style asks for."""
        with part(family=("points",)):
            marker = current().get("marker", "dot")
            if marker != "dot":
                return draw_marker(self, p, marker, 1.2 * r * factor(), f"{self.color(role)}, semithick")
        super().point(p, r, role)

    def named_curve(self, points: Sequence[Point], color: str = "") -> None:
        """The name that the style gives to a curve ({"curve": {"label": "with a catalyst"}}), written along it."""
        look = current(kind="text")
        if not isinstance(look.get("label"), str) or len(points) < 2:
            return
        g, found = physical(0.12), []
        for f in (0.45, 0.6, 0.3, 0.75, 0.2, 0.9):
            x, y = points[int(f * (len(points) - 1))]
            found += [((x, y + g), "south"), ((x + g, y), "west"), ((x, y - g), "north"), ((x - g, y), "east"),
                      ((x + g, y + g), "south west"), ((x - g, y + g), "south east"), ((x + g, y - g), "north west"), ((x - g, y - g), "north east")]
        self.later(lambda: self.place_text(found, "~", "\\small", options=f"text={color}" if color else ""))

    def _legend_place(self, look: Dict[str, Any], right: Point, area: Optional[Box], w: float, h: float) -> Point:
        """The top right corner of a key, where the style sends it."""
        x, y = right
        side = look.get("label_position")
        if side:
            box, g = self.bounds(), physical(0.25)
            x = {"left": box.x0 - g, "right": box.x1 + g + w}.get(side, (box.x0 + box.x1 + w) / 2)
            y = {"above": box.y1 + g + h, "below": box.y0 - g}.get(side, (box.y0 + box.y1 + h) / 2)
            if " " in side or side == "center":                  # a corner, inside
                box = area or box
                x = box.x0 + g + w if "left" in side else box.x1 - g if "right" in side else (box.x0 + box.x1 + w) / 2
                y = box.y1 - g if "above" in side else box.y0 + g + h if "below" in side else (box.y0 + box.y1 + h) / 2
        dx, dy = look.get("label_shift", (0.0, 0.0))
        return x + physical(dx / 10), y + physical(dy / 10)


class LabGraph(Graph):
    """A graph whose graduations can be chosen: ``steps`` gives the one of each axis, None for the usual choice."""

    def __init__(self, *args: Any, steps: Tuple[Optional[float], Optional[float]] = (None, None), **options: Any) -> None:
        self.steps = steps
        super().__init__(*args, **options)

    def ticks(self, axis: int) -> List[float]:
        step = self.steps[axis]
        if step is None or not self.counts[axis]:
            return super().ticks(axis)
        lo, hi = self.xr if axis == 0 else self.yr
        return graduations(lo, hi, step, "xy"[axis] + "_step")


def graduations(lo: float, hi: float, step: float, field: str) -> List[float]:
    """The multiples of ``step`` between two values."""
    if (hi - lo) / step > 100:
        raise SpecError(f"{field}: {step:g} would draw {(hi - lo) / step:.0f} graduations between {lo:g} and {hi:g}; take a larger step")
    return [k * step for k in range(math.ceil(lo / step - 1e-9), math.floor(hi / step + 1e-9) + 1)]


class CornerGraph(LabGraph):
    """A graph whose axes start from its lower left corner, whatever the values (ln k, for instance)."""

    def axes(self) -> None:
        s, (x0, x1), (y0, y1) = self.s, self.xr, self.yr
        with part("grid"):
            self._grid_lines((x0, x1), (y0, y1))
        right, top = (self.x(x1) + 0.3, self.y(y0)), (self.x(x0), self.y(y1) + 0.3)
        with part(family=("axes",)):
            s.arrow(self.at(x0, y0), right, "semithick", TIP)
            s.arrow(self.at(x0, y0), top, "semithick", TIP)
        for axis in (0, 1):
            for v in self.ticks(axis):
                p = self.at(v, y0) if axis == 0 else self.at(x0, v)
                d = (0, 0.06) if axis == 0 else (0.06, 0)
                with part(family=("ticks",)):
                    s.segment((p[0] - d[0], p[1] - d[1]), (p[0] + d[0], p[1] + d[1]), "thin", register=False)
        if self.names[0]:
            with part("x_axis_name", family=("axis_names",)):
                s.place_text([((right[0] + 0.06, right[1]), "west"), ((right[0] + 0.02, right[1] - 0.1), "north")], self.names[0], "\\small")
        if self.names[1]:
            with part("y_axis_name", family=("axis_names",)):
                s.place_text([((top[0] + 0.12, top[1] - 0.05), "west"), ((top[0], top[1] + 0.05), "south")], self.names[1], "\\small")
        s.later(self._tick_labels)
        self._cross = (x0, y0)


def cross(sk: Sketch, p: Point, size: float = 0.075, style: str = "black, semithick") -> None:
    """A measured point: a cross, or the ``marker`` that the style asks for."""
    with part("points", "measurements"):
        draw_marker(sk, p, current().get("marker", "cross"), size * factor(), style)


def second_curve(name: str) -> Tuple[str, ...]:
    """The names of a curve drawn beside the main one: a style that speaks of ``curve`` is about the main one alone."""
    active = _STYLING.get()
    looks = active.style.looks if active else {}
    return (name,) if "curve" in looks and "curves" not in looks else ("curves", name)


def renamed(text: str, *names: str) -> str:
    """A text written for a drawn element, or the ``label`` that the style gives to this element.

    A label asked for on the text itself (``level_1_name``) wins over the one of the element (``level_1``).
    """
    if isinstance(current(kind="text").get("label"), str):
        return text
    with restored(()), part(*names):
        look = current(kind="text")
    if look.get("show") is False:
        return Ready("")
    return write_label("x", {"label": look["label"]}) if isinstance(look.get("label"), str) else text


def draw_marker(sk: Sketch, p: Point, marker: str, size: float, style: str) -> None:
    x, y = p
    if marker == "dot":
        sk.raw(rf"\fill[{style.split(',')[0]}] ({x:.3f},{y:.3f}) circle ({size:.3f});")
    elif marker == "circle":
        sk.raw(rf"\draw[{style}, fill=white] ({x:.3f},{y:.3f}) circle ({size:.3f});")
    elif marker == "square":
        sk.raw(rf"\filldraw[{style}] ({x - size:.3f},{y - size:.3f}) rectangle ({x + size:.3f},{y + size:.3f});")
    if marker in ("dot", "circle", "square"):
        sk._register([(x - size, y), (x + size, y)])
    r = 1.3 * size
    if marker in ("plus", "star"):
        sk.segment((x - r, y), (x + r, y), style)
        sk.segment((x, y - r), (x, y + r), style)
    if marker in ("cross", "star"):
        for sign in (1, -1):
            sk.segment((x - size, y - size * sign), (x + size, y + size * sign), style)


def couple_scale(sk: "LabSketch", rows: Sequence[Tuple[float, str, str]], pair: Optional[Tuple[Any, Any]], axis: str,
                 ends: Tuple[float, float], titles: Tuple[str, str], strengths: Sequence[Tuple[str, int]], asked: str,
                 written: Any = None, down: bool = False) -> float:
    """Couples ranked on a vertical axis, one form on each side, with the reaction of ``pair`` (the row whose left form
    reacts, the row whose right form reacts); ``down``: the values grow downwards. Returns the bottom of the figure."""
    spec = sk.spec
    written = written or (lambda v: sk.n(v, 4 if abs(v) >= 10 else None))
    low, high = min(ends[0], rows[0][0]), max(ends[1], rows[-1][0])
    h = max(6.5, 0.75 * len(rows))
    row = label_size("$\\mathrm{H_2^+}$")[1] + physical(0.12)
    if down:                                        # the values grow downwards: the rows are still laid from the bottom up
        rows = list(reversed(rows))

    def y(v: float) -> float:
        return (high - v if down else v - low) / (high - low) * h

    ys = [y(v) for v, _, _ in rows]                 # names spread out where two values are close
    for _ in range(300):
        moved = False
        for i in range(len(ys) - 1):
            gap = ys[i + 1] - ys[i]
            if gap < row:
                ys[i] -= (row - gap) / 2
                ys[i + 1] += (row - gap) / 2
                moved = moved or row - gap > 1e-3
        if not moved:
            break
    lw = max(label_size(f"${chem(a)}$")[0] for _, a, _ in rows)
    rw = max(label_size(f"${chem(b)}$")[0] for _, _, b in rows)
    bottom, top = min(0.0, ys[0]) - 0.45, max(h, ys[-1]) + 0.5
    with part("axis", family=("axes",)):
        sk.arrow(*(((0, top), (0, bottom)) if down else ((0, bottom), (0, top))), "thick", TIP)
    with part("axis_name", family=("axis_names",)):
        sk.write(*(((0, bottom - 0.05), axis, "north") if down else ((0, top + 0.05 + physical(0.1)), axis, "base")))
    texts = ["" if spec.qualitative else "?" if spec.asks(asked) or spec.asks(a) or spec.asks(b) else f"${written(v)}$"
             for v, a, b in rows]
    vmax = max(label_size(t, "\\footnotesize")[0] if t else 0.0 for t in texts)
    forms = {"acids": ("acid_names", "base_names"), "oxidants": ("oxidant_names", "reductant_names")}[titles[0]]
    for number_, ((v, a, b), yy, text) in enumerate(zip(rows, ys, texts), 1):
        with part("couples", f"couple_{len(rows) + 1 - number_ if down else number_}"):
            with part("couple_ticks"):
                sk.segment((-0.1, y(v)), (0.1, y(v)), "thick", register=False)
                for side in (-1, 1):
                    sk.segment((side * 0.1, y(v)), (side * 0.45, yy), "thin", register=False)
                    sk.segment((side * 0.45, yy), (side * 0.6, yy), "thin", register=False)
            for x, form, anchor, name, reacts in ((-0.7, a, "east", forms[0], pair and (v, a, b) == pair[0]),
                                                  (0.7, b, "west", forms[1], pair and (v, a, b) == pair[1])):
                with part(name, "reagent_names" if reacts else ""):
                    sk.write((x, yy), f"${chem(form)}$", anchor, "path" if reacts else "black")
            if text:
                with part("couple_values"):
                    sk.put_text((0.7 + rw + 0.35 + vmax, yy), text, "east", "\\footnotesize")
    middle = label_size(axis)[0] / 2 + physical(0.15)
    for side, wide, word in ((-1, lw, titles[0]), (1, rw, titles[1])):
        text = rf"\textbf{{{sk.t(word)}}}"
        x = max(0.7 + wide / 2, middle + label_size(text)[0] / 2)
        with part("headings"):
            sk.put_text((side * x, top + 0.05 + physical(0.1)), text, "base", "\\small")      # one line of writing for the three
    xs = (-0.7 - lw - 0.45, 0.7 + rw + 0.35 + vmax + 0.35)
    for (word, way), x, side in zip(strengths, xs, (-1, 1)):
        a, b = (h * 0.15, h * 0.85) if (way > 0) is not down else (h * 0.85, h * 0.15)
        with part("strengths", "strength_arrows"):
            sk.arrow((x, a), (x, b), "semithick", SMALL_TIP)
        with part("strengths", "strength_names"):
            sk.put_text((x + side * 0.08, h / 2), sk.t(word), "south" if side < 0 else "north", "\\footnotesize", 90.0)
    if pair and not spec.statement:                 # the two forms that react are joined, each gives the other of its couple
        ya, yb = ys[list(rows).index(pair[0])], ys[list(rows).index(pair[1])]
        style = f"{sk.color('path')}, very thick"
        with part("gamma"):
            sk.segment((0.62, yb), (-0.62, ya), style, register=False)
        for a, b in (((0.62, yb), (-0.62, yb)), ((-0.62, ya), (0.62, ya))):
            with part("gamma"):
                sk.raw(rf"\draw[{style}, -{{{TIP}}}] ({a[0]:.3f},{a[1]:.3f}) -- ({b[0]:.3f},{b[1]:.3f});")
    return sk.bounds().y0


def smooth(xs: Sequence[float], ys: Sequence[float]) -> Any:
    """A curve through measured points that adds no oscillation (monotone cubic, Fritsch-Carlson).

    Returns ``f(x) -> (y, slope)``."""
    x, y = np.asarray(xs, float), np.asarray(ys, float)
    h, d = np.diff(x), np.diff(y) / np.diff(x)
    m = np.zeros(len(x))
    if len(x) == 2:
        m[:] = d[0]
    else:
        for i in range(1, len(x) - 1):
            if d[i - 1] * d[i] > 0:
                w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
                m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
        for i, j, k in ((0, 0, 1), (-1, -1, -2)):
            v = ((2 * h[j] + h[k]) * d[j] - h[j] * d[k]) / (h[j] + h[k])
            m[i] = 0.0 if v * d[j] <= 0 else (3 * d[j] if d[j] * d[k] <= 0 and abs(v) > 3 * abs(d[j]) else v)

    def f(v: Any) -> Tuple[Any, Any]:
        v = np.clip(np.asarray(v, float), x[0], x[-1])
        i = np.clip(np.searchsorted(x, v, side="right") - 1, 0, len(h) - 1)
        t = (v - x[i]) / h[i]
        a, b = m[i] * h[i], m[i + 1] * h[i]
        dy = y[i + 1] - y[i]
        value = y[i] + t * (a + t * ((3 * dy - 2 * a - b) + t * (a + b - 2 * dy)))
        slope = (a + t * (2 * (3 * dy - 2 * a - b) + 3 * t * (a + b - 2 * dy))) / h[i]
        return value, slope

    return f


def line_fit(xs: Sequence[float], ys: Sequence[float]) -> Tuple[float, float, float]:
    """Slope, intercept and R2 of the least squares line."""
    x, y = np.asarray(xs, float), np.asarray(ys, float)
    a, b = np.polyfit(x, y, 1)
    rest, total = float(((y - a * x - b) ** 2).sum()), float(((y - y.mean()) ** 2).sum())
    return float(a), float(b), 1.0 if total == 0 else 1 - rest / total


def points_field(value: Any) -> List[Tuple[float, float]]:
    """Measured points given as pairs or as two lists (``{"x": [...], "y": [...]}``), sorted."""
    if isinstance(value, dict):
        lists = [v for v in value.values() if isinstance(v, (list, tuple))]
        if len(lists) == 2 and len(lists[0]) == len(lists[1]):
            value = list(zip(*lists))
    if isinstance(value, (list, tuple)) and len(value) == 2 and all(isinstance(v, (list, tuple)) and len(v) > 2 for v in value) \
            and len(value[0]) == len(value[1]):
        value = list(zip(*value))
    return value
