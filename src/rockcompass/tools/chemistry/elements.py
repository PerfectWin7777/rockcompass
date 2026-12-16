"""Chemical elements: atomic number and standard atomic weight (g/mol).

Weights are the IUPAC conventional/abridged values; for elements without a
standard weight, the mass number of the longest-lived isotope is given.
"""

from typing import Dict, Tuple

#: symbol -> (atomic number, atomic weight)
ELEMENTS: Dict[str, Tuple[int, float]] = {
    "H": (1, 1.008), "He": (2, 4.0026), "Li": (3, 6.94), "Be": (4, 9.0122), "B": (5, 10.81),
    "C": (6, 12.011), "N": (7, 14.007), "O": (8, 15.999), "F": (9, 18.998), "Ne": (10, 20.180),
    "Na": (11, 22.990), "Mg": (12, 24.305), "Al": (13, 26.982), "Si": (14, 28.085), "P": (15, 30.974),
    "S": (16, 32.06), "Cl": (17, 35.45), "Ar": (18, 39.95), "K": (19, 39.098), "Ca": (20, 40.078),
    "Sc": (21, 44.956), "Ti": (22, 47.867), "V": (23, 50.942), "Cr": (24, 51.996), "Mn": (25, 54.938),
    "Fe": (26, 55.845), "Co": (27, 58.933), "Ni": (28, 58.693), "Cu": (29, 63.546), "Zn": (30, 65.38),
    "Ga": (31, 69.723), "Ge": (32, 72.630), "As": (33, 74.922), "Se": (34, 78.971), "Br": (35, 79.904),
    "Kr": (36, 83.798), "Rb": (37, 85.468), "Sr": (38, 87.62), "Y": (39, 88.906), "Zr": (40, 91.224),
    "Nb": (41, 92.906), "Mo": (42, 95.95), "Tc": (43, 98.0), "Ru": (44, 101.07), "Rh": (45, 102.91),
    "Pd": (46, 106.42), "Ag": (47, 107.87), "Cd": (48, 112.41), "In": (49, 114.82), "Sn": (50, 118.71),
    "Sb": (51, 121.76), "Te": (52, 127.60), "I": (53, 126.90), "Xe": (54, 131.29), "Cs": (55, 132.91),
    "Ba": (56, 137.33), "La": (57, 138.91), "Ce": (58, 140.12), "Pr": (59, 140.91), "Nd": (60, 144.24),
    "Pm": (61, 145.0), "Sm": (62, 150.36), "Eu": (63, 151.96), "Gd": (64, 157.25), "Tb": (65, 158.93),
    "Dy": (66, 162.50), "Ho": (67, 164.93), "Er": (68, 167.26), "Tm": (69, 168.93), "Yb": (70, 173.05),
    "Lu": (71, 174.97), "Hf": (72, 178.49), "Ta": (73, 180.95), "W": (74, 183.84), "Re": (75, 186.21),
    "Os": (76, 190.23), "Ir": (77, 192.22), "Pt": (78, 195.08), "Au": (79, 196.97), "Hg": (80, 200.59),
    "Tl": (81, 204.38), "Pb": (82, 207.2), "Bi": (83, 208.98), "Po": (84, 209.0), "At": (85, 210.0),
    "Rn": (86, 222.0), "Fr": (87, 223.0), "Ra": (88, 226.0), "Ac": (89, 227.0), "Th": (90, 232.04),
    "Pa": (91, 231.04), "U": (92, 238.03), "Np": (93, 237.0), "Pu": (94, 244.0), "Am": (95, 243.0),
    "Cm": (96, 247.0), "Bk": (97, 247.0), "Cf": (98, 251.0), "Es": (99, 252.0), "Fm": (100, 257.0),
    "Md": (101, 258.0), "No": (102, 259.0), "Lr": (103, 262.0), "Rf": (104, 267.0), "Db": (105, 270.0),
    "Sg": (106, 269.0), "Bh": (107, 270.0), "Hs": (108, 270.0), "Mt": (109, 278.0), "Ds": (110, 281.0),
    "Rg": (111, 281.0), "Cn": (112, 285.0), "Nh": (113, 286.0), "Fl": (114, 289.0), "Mc": (115, 289.0),
    "Lv": (116, 293.0), "Ts": (117, 293.0), "Og": (118, 294.0),
}

# Deuterium and tritium are accepted in formulas and counted as hydrogen isotopes.
ISOTOPES: Dict[str, Tuple[str, float]] = {"D": ("H", 2.014), "T": ("H", 3.016)}


def weight(symbol: str) -> float:
    if symbol in ISOTOPES:
        return ISOTOPES[symbol][1]
    return ELEMENTS[symbol][1]


def hill_order(counts: Dict[str, int]) -> list:
    """Hill system: C first, then H, then the rest alphabetically; without carbon, all alphabetically."""
    keys = [k for k, v in counts.items() if v]
    if "C" in keys:
        rest = sorted(k for k in keys if k not in ("C", "H"))
        return ["C"] + (["H"] if "H" in keys else []) + rest
    return sorted(keys)
