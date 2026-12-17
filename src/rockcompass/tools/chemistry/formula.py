"""Chemical formulas and equations: parsing, molar masses and balancing.

Formulas are written the way mhchem reads them: ``H2O``, ``Ca(OH)2``,
``CuSO4.5H2O``, ``Fe^3+``, ``SO4^2-``, ``OH-``, ``e-``, with an optional state
``(aq)``, ``(s)``, ``(l)`` or ``(g)``.
"""

import re
from dataclasses import dataclass, field
from fractions import Fraction
from typing import Dict, List, Optional, Tuple

from .elements import ELEMENTS, ISOTOPES, hill_order, weight

STATES = ("aq", "s", "l", "g", "sol", "solv", "cr")
_STATE = re.compile(r"\((%s)\)$" % "|".join(STATES))
_CHARGE = re.compile(r"(?:\^\{?([0-9]*)([+-])\}?|\^\{?([+-])([0-9]*)\}?|([+-]+))$")
ARROWS = ("<=>>", "<<=>", "<=>", "<->", "->", "<-", "=")


class FormulaError(ValueError):
    pass


@dataclass
class Species:
    text: str                     # as written, without coefficient or state
    counts: Dict[str, int]        # element -> number of atoms
    charge: int = 0
    state: Optional[str] = None

    @property
    def is_electron(self) -> bool:
        return not self.counts and self.charge == -1 and self.text.startswith("e")

    @property
    def molar_mass(self) -> float:
        return sum(weight(el) * n for el, n in self.counts.items())

    @property
    def hill(self) -> str:
        return hill_formula(self.counts)


def hill_formula(counts: Dict[str, int]) -> str:
    return "".join(el + (str(counts[el]) if counts[el] != 1 else "") for el in hill_order(counts))


def _parse_group(text: str, pos: int, closing: Optional[str]) -> Tuple[Dict[str, int], int]:
    counts: Dict[str, int] = {}
    pairs = {"(": ")", "[": "]", "{": "}"}
    while pos < len(text):
        ch = text[pos]
        if closing and ch == closing:
            return counts, pos + 1
        if ch in pairs:
            inner, pos = _parse_group(text, pos + 1, pairs[ch])
            m = re.match(r"\d+", text[pos:])
            mult = int(m.group()) if m else 1
            pos += m.end() if m else 0
            for el, n in inner.items():
                counts[el] = counts.get(el, 0) + n * mult
            continue
        m = re.match(r"([A-Z][a-z]?)(\d*)", text[pos:])
        if not m:
            raise FormulaError(f"cannot read '{text[pos:]}' in '{text}'")
        el = m.group(1)
        if el not in ELEMENTS and el not in ISOTOPES:
            raise FormulaError(f"'{el}' is not an element (in '{text}')")
        n = int(m.group(2)) if m.group(2) else 1
        counts[el] = counts.get(el, 0) + n
        pos += m.end()
    if closing:
        raise FormulaError(f"missing '{closing}' in '{text}'")
    return counts, pos


def parse_species(raw: str) -> Species:
    """Read one species (no coefficient)."""
    text = raw.strip()
    if not text:
        raise FormulaError("empty formula")
    state = None
    m = _STATE.search(text)
    if m:
        state = m.group(1)
        text = text[: m.start()].strip()
    charge = 0
    body = text
    m = _CHARGE.search(text)
    if m and m.group(0):
        if m.group(2):
            charge = int(m.group(1) or 1) * (1 if m.group(2) == "+" else -1)
        elif m.group(3):
            charge = int(m.group(4) or 1) * (1 if m.group(3) == "+" else -1)
        else:
            signs = m.group(5)
            if len(set(signs)) > 1:
                raise FormulaError(f"cannot read the charge of '{raw}'")
            charge = len(signs) * (1 if signs[0] == "+" else -1)
        body = text[: m.start()]
    if body in ("e", "e^"):
        if charge != -1:
            raise FormulaError("an electron is written 'e-'")
        return Species(text=text, counts={}, charge=-1, state=state)
    total: Dict[str, int] = {}
    for k, part in enumerate(re.split(r"[.·*•]", body)):
        part = part.strip()
        if not part:
            raise FormulaError(f"cannot read '{raw}'")
        mult = 1
        if k > 0:
            m2 = re.match(r"(\d+)\s*", part)
            if m2:
                mult = int(m2.group(1))
                part = part[m2.end():]
        counts, _ = _parse_group(part, 0, None)
        for el, n in counts.items():
            total[el] = total.get(el, 0) + n * mult
    return Species(text=text, counts=total, charge=charge, state=state)


@dataclass
class Term:
    coefficient: Optional[Fraction]   # None when not written
    species: Species

    @property
    def coef(self) -> Fraction:
        return self.coefficient if self.coefficient is not None else Fraction(1)


@dataclass
class Equation:
    left: List[Term]
    right: List[Term]
    arrow: str
    above: Optional[str] = None
    below: Optional[str] = None
    terms_text: List[str] = field(default_factory=list)

    @property
    def terms(self) -> List[Term]:
        return self.left + self.right


def _split_arrow(text: str) -> Tuple[str, str, str, Optional[str], Optional[str]]:
    for arrow in ARROWS:
        pattern = r"\s" + re.escape(arrow) + r"(\[[^\]]*\])?(\[[^\]]*\])?\s"
        m = re.search(pattern, " " + text + " ")
        if m:
            above = m.group(1)[1:-1] if m.group(1) else None
            below = m.group(2)[1:-1] if m.group(2) else None
            start, end = m.start() - 1, m.end() - 1
            return text[:max(start, 0)], arrow, text[end:], above, below
    raise FormulaError("no reaction arrow: write '->', '<=>' or '=' with a space on each side")


def _parse_term(raw: str) -> Term:
    raw = raw.strip()
    m = re.match(r"(\d+/\d+|\d+\.\d+|\d+)\s*(?=[A-Z(\[e])", raw)
    coef = None
    if m:
        coef = Fraction(m.group(1)) if "." not in m.group(1) else Fraction(m.group(1)).limit_denominator(1000)
        raw = raw[m.end():]
    if coef is not None and coef <= 0:
        raise FormulaError("coefficients must be positive")
    return Term(coefficient=coef, species=parse_species(raw))


def parse_equation(text: str) -> Equation:
    left, arrow, right, above, below = _split_arrow(text.strip())
    sides = []
    for side in (left, right):
        parts = [p for p in re.split(r"\s\+\s", " " + side.strip() + " ") if p.strip()]
        if not parts:
            raise FormulaError("each side of the equation needs at least one species")
        sides.append([_parse_term(p) for p in parts])
    return Equation(left=sides[0], right=sides[1], arrow=arrow, above=above, below=below)


def element_totals(terms: List[Term]) -> Tuple[Dict[str, Fraction], Fraction]:
    counts: Dict[str, Fraction] = {}
    charge = Fraction(0)
    for t in terms:
        for el, n in t.species.counts.items():
            counts[el] = counts.get(el, Fraction(0)) + t.coef * n
        charge += t.coef * t.species.charge
    return counts, charge


def balance(eq: Equation) -> List[int]:
    """Smallest positive integer coefficients that balance atoms and charge."""
    elements = sorted({el for t in eq.terms for el in t.species.counts})
    rows = []
    for el in elements:
        rows.append([t.species.counts.get(el, 0) for t in eq.left] + [-t.species.counts.get(el, 0) for t in eq.right])
    rows.append([t.species.charge for t in eq.left] + [-t.species.charge for t in eq.right])
    import sympy  # imported here: sympy is slow to load

    space = sympy.Matrix(rows).nullspace()
    if len(space) == 0:
        raise FormulaError("this equation cannot be balanced: check the formulas")
    if len(space) > 1:
        raise FormulaError("this equation can be balanced in more than one way (it combines independent "
                           "reactions): give the coefficients yourself")
    v = space[0]
    if all(x <= 0 for x in v):
        v = -v
    if any(x <= 0 for x in v):
        raise FormulaError("this equation cannot be balanced with positive coefficients: check which side "
                           "each species is on")
    lcm = sympy.ilcm(*[sympy.fraction(x)[1] for x in v])
    ints = [int(x * lcm) for x in v]
    g = sympy.igcd(*ints)
    return [i // g for i in ints]


def balance_report(eq: Equation) -> Dict[str, object]:
    left, qleft = element_totals(eq.left)
    right, qright = element_totals(eq.right)
    elements = sorted(set(left) | set(right))
    table = {el: {"left": _num(left.get(el, 0)), "right": _num(right.get(el, 0))} for el in elements}
    unbalanced = [el for el in elements if left.get(el, 0) != right.get(el, 0)]
    return {
        "atoms": table,
        "charge": {"left": _num(qleft), "right": _num(qright)},
        "balanced": not unbalanced and qleft == qright,
        "unbalanced_elements": unbalanced,
    }


def _num(x) -> object:
    x = Fraction(x)
    return int(x) if x.denominator == 1 else float(x)
