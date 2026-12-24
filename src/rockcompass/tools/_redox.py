"""Redox couples: standard potentials, half-equations and the Nernst law, shared by the chemistry tools.

Standard potentials at 25 degrees C against the hydrogen electrode, in V: CRC Handbook of
Chemistry and Physics values, as tabulated in the OpenStax Chemistry appendix L
"Standard Electrode (Half-Cell) Potentials"; thiosulfate and carbon dioxide from the CRC.
"""

import math
import re
from typing import Any, Dict, List, NamedTuple, Optional, Tuple

from ..errors import SpecError
from ._chem import NERNST, chem, formula_key, _plain


class Couple(NamedTuple):
    """``a Ox + h H+ + n e- = b Red + w H2O``."""

    ox: str
    red: str
    n: int
    e0: float
    a: int = 1
    b: int = 1
    h: int = 0
    w: int = 0

    @property
    def name(self) -> str:
        return f"{self.ox}/{self.red}"

    @property
    def metal(self) -> bool:
        """The reduced form is a metal (an electrode)."""
        return re.fullmatch("[A-Z][a-z]?", self.red) is not None and self.red not in ("I", "F")

    def potential(self, ox: float = 1.0, red: float = 1.0, ph: float = 0.0) -> float:
        """Nernst law at 25 degrees C; ``ox`` and ``red`` are activities (1 for a solid)."""
        return self.e0 + NERNST / self.n * (self.a * math.log10(ox) - self.b * math.log10(red) - self.h * ph)


_ROWS = [
    ("Li^+", "Li", 1, -3.04), ("K^+", "K", 1, -2.931), ("Ba^2+", "Ba", 2, -2.912), ("Ca^2+", "Ca", 2, -2.868),
    ("Na^+", "Na", 1, -2.71), ("Mg^2+", "Mg", 2, -2.372), ("Al^3+", "Al", 3, -1.662), ("Mn^2+", "Mn", 2, -1.185),
    ("Zn^2+", "Zn", 2, -0.7618), ("Cr^3+", "Cr", 3, -0.744), ("CO2", "H2C2O4", 2, -0.49, 2, 1, 2, 0),
    ("Fe^2+", "Fe", 2, -0.447), ("Cd^2+", "Cd", 2, -0.403), ("Co^2+", "Co", 2, -0.28), ("Ni^2+", "Ni", 2, -0.257),
    ("Sn^2+", "Sn", 2, -0.1375), ("Pb^2+", "Pb", 2, -0.1262), ("H3O^+", "H2", 2, 0.0, 2, 1, 0, 2),
    ("S4O6^2-", "S2O3^2-", 2, 0.08, 1, 2), ("Sn^4+", "Sn^2+", 2, 0.151), ("Cu^2+", "Cu", 2, 0.34),
    ("I2", "I^-", 2, 0.5355, 1, 2), ("O2", "H2O2", 2, 0.695, 1, 1, 2, 0), ("Fe^3+", "Fe^2+", 1, 0.771),
    ("Ag^+", "Ag", 1, 0.7996), ("Hg^2+", "Hg", 2, 0.851), ("NO3^-", "NO", 3, 0.957, 1, 1, 4, 2),
    ("Br2", "Br^-", 2, 1.0873, 1, 2), ("Pt^2+", "Pt", 2, 1.20), ("O2", "H2O", 4, 1.229, 1, 2, 4, 0),
    ("Cr2O7^2-", "Cr^3+", 6, 1.232, 1, 2, 14, 7), ("Cl2", "Cl^-", 2, 1.358, 1, 2), ("Au^3+", "Au", 3, 1.498),
    ("MnO4^-", "Mn^2+", 5, 1.507, 1, 1, 8, 4), ("Ce^4+", "Ce^3+", 1, 1.61), ("H2O2", "H2O", 2, 1.776, 1, 2, 2, 0),
    ("F2", "F^-", 2, 2.866, 1, 2), ("H2O", "H2", 2, -0.8277, 2, 1, 0, 0),
]
COUPLES: List[Couple] = [Couple(*row) for row in _ROWS]

_METALS = {"zinc": "Zn", "copper": "Cu", "cuivre": "Cu", "silver": "Ag", "argent": "Ag", "iron": "Fe", "fer": "Fe",
           "lead": "Pb", "plomb": "Pb", "tin": "Sn", "etain": "Sn", "nickel": "Ni", "aluminium": "Al", "aluminum": "Al",
           "magnesium": "Mg", "cadmium": "Cd", "cobalt": "Co", "gold": "Au", "or": "Au", "chromium": "Cr",
           "chrome": "Cr", "manganese": "Mn", "mercury": "Hg", "mercure": "Hg", "platinum": "Pt", "platine": "Pt"}
_SAME = {"H^+": "H3O^+", "H+": "H3O^+", "KMnO4": "MnO4^-", "K2Cr2O7": "Cr2O7^2-", "Na2S2O3": "S2O3^2-", "FeSO4": "Fe^2+",
         "I3^-": "I2", "KI": "I^-", "FeCl2": "Fe^2+"}


def _key(text: str) -> str:
    text = _METALS.get(_plain(text), text)
    f = formula_key(text)
    return _SAME.get(f, f)


def find_couple(text: str, role: Optional[str] = None) -> Couple:
    """A couple from ``"Fe^3+/Fe^2+"``, a metal, or one of its two forms (``role`` tells which when it matters)."""
    if "/" in text:
        ox, red = [_key(part) for part in text.split("/", 1)]
        for c in COUPLES:
            if {c.ox, c.red} == {ox, red}:
                return c
        raise SpecError(f"the couple '{text}' is not in the table: give its 'E0' and its number of electrons 'n'")
    k = _key(text)
    if role != "ox":
        for c in COUPLES:
            if c.red == k:
                return c
    if role != "red":
        for c in COUPLES:
            if c.ox == k:
                return c
    raise SpecError(f"no redox couple of the table holds '{text}': write the couple 'Ox/Red' with its 'E0' and 'n'")


def custom_couple(text: str, e0: float, n: int) -> Couple:
    """A couple of the specification with its own potential; its half-equation is taken as ``Ox + n e- = Red``."""
    try:
        return find_couple(text)._replace(e0=e0)
    except SpecError:
        if "/" not in text:
            raise
        ox, red = [formula_key(p) for p in text.split("/", 1)]
        return Couple(ox, red, n, e0)


def _coef(k: int) -> str:
    return "" if k == 1 else f"{k}\\,"


def half_equation(c: Couple, way: str = "ox", arrow: str = "\\rightarrow") -> str:
    """The half-equation in math: an oxidation (``ox``: Red gives Ox) or a reduction."""
    left = [f"{_coef(c.a)}{chem(c.ox)}"]
    if c.h:
        left.append(f"{_coef(c.h)}\\mathrm{{H^+}}")
    left.append(f"{_coef(c.n)}\\mathrm{{e^-}}")
    right = [f"{_coef(c.b)}{chem(c.red)}"]
    if c.ox == "H2O":                         # 2 H2O + 2 e- -> H2 + 2 HO-
        right.append(f"2\\,{chem('HO^-')}")
    elif c.w:
        right.append(f"{_coef(c.w)}{chem('H2O')}")
    if way == "ox":
        left, right = right, left
    return " + ".join(left) + f" {arrow} " + " + ".join(right)


def cell_equation(anode: Couple, cathode: Couple) -> Tuple[Dict[str, int], Dict[str, int], int]:
    """Reactants and products of ``anode`` oxidised by ``cathode``, and the electrons exchanged."""
    n = anode.n * cathode.n // math.gcd(anode.n, cathode.n)
    ka, kc = n // anode.n, n // cathode.n
    total: Dict[str, int] = {}

    def add(name: str, k: int) -> None:
        if k and name:
            total[name] = total.get(name, 0) + k

    for c, k, sign in ((anode, ka, -1), (cathode, kc, 1)):      # sign 1: a reduction
        add(c.ox, -sign * k * c.a)
        add(c.red, sign * k * c.b)
        add("H^+", -sign * k * c.h)
        add("H2O", sign * k * c.w)
        if c.ox == "H2O":
            add("HO^-", sign * k * 2)
    g = 0
    for v in total.values():
        g = math.gcd(g, abs(v))
    g = g or 1
    return ({s: -v // g for s, v in total.items() if v < 0}, {s: v // g for s, v in total.items() if v > 0}, n)


def equation_math(left: Dict[str, int], right: Dict[str, int], arrow: str = "\\rightarrow") -> str:
    sides = [" + ".join(f"{_coef(k)}{chem(s)}" for s, k in side.items()) for side in (left, right)]
    return f"{sides[0]} {arrow} {sides[1]}"


def equation_text(left: Dict[str, int], right: Dict[str, int]) -> str:
    return " -> ".join(" + ".join((f"{k} " if k > 1 else "") + s for s, k in side.items()) for side in (left, right))


def shares(c: Couple, total: Any, e: Any, ph: float) -> Tuple[Any, Any]:
    """Concentrations of Ox and Red at a potential when ``b [Ox] + a [Red] = total``."""
    import numpy as np

    ratio = 10.0 ** np.clip(c.n * (np.asarray(e, float) - c.e0) / NERNST + c.h * ph, -250, 250)    # [Ox]^a / [Red]^b
    total = np.asarray(total, float)
    if (c.a, c.b) == (1, 2):                 # 2 x + r = T, x = ratio r^2
        r = 2 * total / (1 + np.sqrt(1 + 8 * ratio * total))
        return (total - r) / 2, r
    if (c.a, c.b) == (2, 1):                 # x + 2 r = T, r = x^2 / ratio
        x = 2 * total / (1 + np.sqrt(1 + 8 * total / ratio))
        return x, (total - x) / 2
    r = total / (1 + ratio)
    return total - r, r
