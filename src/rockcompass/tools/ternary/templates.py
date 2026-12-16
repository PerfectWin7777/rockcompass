"""Classification diagrams drawn on a triangle (or the QAPF double triangle).

A template names the three components at the apices (top, left, right) and
lists its fields. A field is one or more convex pieces; each piece is a set of
linear inequalities on the component fractions, so the same data gives the
polygon to draw (by clipping the triangle) and the test that names a point.

Limits follow a single rule: a value on a limit belongs to the field on the
upper side of that limit (Q = 20 % is in the 20-60 % band).

Sources of the fields:

- QAPF (plutonic and volcanic): Streckeisen (1976, 1978) as given by
  Le Maitre et al. (2002), *Igneous Rocks: A Classification and Glossary of
  Terms*, IUGS.
- Folk (1980), *Petrology of Sedimentary Rocks*: Q-F-R classification of
  sandstones.
- Shepard (1954), *Journal of Sedimentary Petrology* 24: sand-silt-clay.
- USDA soil texture triangle (Soil Survey Manual, rules of the NRCS
  soil texture calculator).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, Sequence, Tuple

Vec = Tuple[float, float, float]

#: a constraint ``coeffs . x >= bound`` (``>`` when ``strict``) on fractions.
Constraint = Tuple[Vec, float, bool]


@dataclass
class Piece:
    half: str  # "upper" or "lower" (lower only in the QAPF double triangle)
    constraints: List[Constraint] = field(default_factory=list)
    polygon: Optional[List[Vec]] = None  # explicit polygon (non-convex fields)


@dataclass
class FieldDef:
    id: str
    name: str
    pieces: List[Piece]
    label: str = ""  # text drawn in the field when labels are names; defaults to the name
    label_at: Optional[Tuple[str, Vec]] = None  # (half, fractions) where to write the label
    outside: str = ""  # "left" or "right": label written outside the triangle with a leader line
    test: Optional[Callable[[Vec], bool]] = None  # explicit test on percentages (top, left, right)


@dataclass
class Template:
    name: str
    title: str
    keys: Tuple[str, ...]  # component keys: (top, left, right) or (Q, A, P, F) for QAPF
    apices: Tuple[str, ...]  # apex labels in the same order
    aliases: Dict[str, str]
    fields: List[FieldDef]
    double: bool = False
    labels: str = "names"  # default field labels: names or numbers
    grid: bool = False
    ticks: bool = False
    axis_titles: Tuple[str, ...] = ()  # titles along the ticked edges (top, left, right components)
    note: str = ""
    ratio: str = ""  # description of the ratio used by fan-shaped fields
    table_order: Tuple[str, ...] = ()  # order of the components in the table, if not the apex order


# ---------------------------------------------------------------------------
# constraint builders, for components ordered (top, left, right)

EPS = 1e-9


def ge(coeffs: Vec, bound: float) -> Constraint:
    return (coeffs, bound, False)


def gt(coeffs: Vec, bound: float) -> Constraint:
    return (coeffs, bound, True)


def top_band(lo: float, hi: float) -> List[Constraint]:
    """lo <= top < hi (hi = 1 is inclusive)."""
    out = []
    if lo > 0:
        out.append(ge((1, 0, 0), lo))
    if hi < 1:
        out.append(gt((-1, 0, 0), -hi))
    return out


def ratio_band(lo: float, hi: float) -> List[Constraint]:
    """lo <= right / (left + right) < hi (hi = 1 is inclusive)."""
    out = []
    if lo > 0:
        out.append(ge((0, -lo, 1 - lo), 0.0))
    if hi < 1:
        out.append(gt((0, hi, -(1 - hi)), 0.0))
    return out


def satisfied(constraints: Sequence[Constraint], x: Vec) -> bool:
    for coeffs, bound, strict in constraints:
        v = coeffs[0] * x[0] + coeffs[1] * x[1] + coeffs[2] * x[2]
        if strict:
            if not v > bound + EPS:
                return False
        elif not v >= bound - EPS:
            return False
    return True


def band(half: str, lo: float, hi: float, rlo: float = 0.0, rhi: float = 1.0) -> Piece:
    return Piece(half, top_band(lo, hi) + ratio_band(rlo, rhi))


# ---------------------------------------------------------------------------
# QAPF

QAPF_KEYS = ("Q", "A", "P", "F")
QAPF_ALIASES = {"q": "Q", "quartz": "Q", "a": "A", "alkali_feldspar": "A", "alkali-feldspar": "A",
                "alkali feldspar": "A", "k_feldspar": "A", "kfeldspar": "A", "orthoclase": "A",
                "p": "P", "plagioclase": "P", "plag": "P", "f": "F", "feldspathoid": "F", "feldspathoids": "F",
                "foid": "F", "foids": "F"}
RATIOS = (0.0, 0.1, 0.35, 0.65, 0.9, 1.0)


def _qapf_plutonic() -> List[FieldDef]:
    U, L = "upper", "lower"
    f = [FieldDef("1a", "quartzolite", [band(U, 0.9, 1.0)]),
         FieldDef("1b", "quartz-rich granitoid", [band(U, 0.6, 0.9)])]
    names = [("2", "alkali-feldspar granite"), ("3a", "syenogranite"), ("3b", "monzogranite"),
             ("4", "granodiorite"), ("5", "tonalite")]
    for (fid, name), lo, hi in zip(names, RATIOS[:-1], RATIOS[1:]):
        f.append(FieldDef(fid, name, [band(U, 0.2, 0.6, lo, hi)]))
    rows = [
        ("*", U, 0.05, 0.2, ["quartz alkali-feldspar syenite", "quartz syenite", "quartz monzonite",
                             "quartz monzodiorite / quartz monzogabbro",
                             "quartz diorite / quartz gabbro / quartz anorthosite"]),
        ("", U, 0.0, 0.05, ["alkali-feldspar syenite", "syenite", "monzonite", "monzodiorite / monzogabbro",
                            "diorite / gabbro / anorthosite"]),
        ("'", L, 0.0, 0.1, ["foid-bearing alkali-feldspar syenite", "foid-bearing syenite",
                            "foid-bearing monzonite", "foid-bearing monzodiorite / monzogabbro",
                            "foid-bearing diorite / gabbro / anorthosite"]),
    ]
    for mark, half, qlo, qhi, row in rows:
        for i, (name, lo, hi) in enumerate(zip(row, RATIOS[:-1], RATIOS[1:])):
            f.append(FieldDef(f"{6 + i}{mark}", name, [band(half, qlo, qhi, lo, hi)]))
    for fid, name, lo, hi in (("11", "foid syenite", 0.0, 0.1), ("12", "foid monzosyenite", 0.1, 0.5),
                              ("13", "foid monzodiorite / foid monzogabbro", 0.5, 0.9),
                              ("14", "foid diorite / foid gabbro", 0.9, 1.0)):
        f.append(FieldDef(fid, name, [band(L, 0.1, 0.6, lo, hi)]))
    f.append(FieldDef("15", "foidolite", [band(L, 0.6, 1.0)]))
    return f


def _qapf_volcanic() -> List[FieldDef]:
    U, L = "upper", "lower"
    f = [FieldDef("2", "alkali-feldspar rhyolite", [band(U, 0.2, 0.6, 0.0, 0.1)]),
         FieldDef("3", "rhyolite", [band(U, 0.2, 0.6, 0.1, 0.65)]),
         FieldDef("4-5", "dacite", [band(U, 0.2, 0.6, 0.65, 1.0)])]
    rows = [
        ("*", U, 0.05, 0.2, ["quartz alkali-feldspar trachyte", "quartz trachyte", "quartz latite"]),
        ("", U, 0.0, 0.05, ["alkali-feldspar trachyte", "trachyte", "latite"]),
        ("'", L, 0.0, 0.1, ["foid-bearing alkali-feldspar trachyte", "foid-bearing trachyte",
                            "foid-bearing latite"]),
    ]
    for mark, half, qlo, qhi, row in rows:
        for i, (name, lo, hi) in enumerate(zip(row, RATIOS[:3], RATIOS[1:4])):
            f.append(FieldDef(f"{6 + i}{mark}", name, [band(half, qlo, qhi, lo, hi)]))
    f.append(FieldDef("9-10", "andesite / basalt", [band(U, 0.0, 0.2, 0.65, 1.0), band(L, 0.0, 0.1, 0.65, 1.0)],
                      label_at=("upper", (0.07, 0.15, 0.78))))
    for fid, name, lo, hi in (("11", "phonolite", 0.0, 0.1), ("12", "tephritic phonolite", 0.1, 0.5),
                              ("13", "phonolitic basanite / phonolitic tephrite", 0.5, 0.9),
                              ("14", "basanite / tephrite", 0.9, 1.0)):
        f.append(FieldDef(fid, name, [band(L, 0.1, 0.6, lo, hi)]))
    f += [FieldDef("15a", "phonolitic foidite", [band(L, 0.6, 0.9, 0.0, 0.5)]),
          FieldDef("15b", "tephritic foidite", [band(L, 0.6, 0.9, 0.5, 1.0)]),
          FieldDef("15c", "foidite", [band(L, 0.9, 1.0)])]
    return f


# ---------------------------------------------------------------------------
# Folk (1980) sandstones: Q top, F left, R right; ratio R / (F + R)

def _folk() -> List[FieldDef]:
    U = "upper"
    return [
        FieldDef("1", "quartzarenite", [band(U, 0.95, 1.0)], outside="right"),
        FieldDef("2", "subarkose", [band(U, 0.75, 0.95, 0.0, 0.5)], outside="left"),
        FieldDef("3", "sublitharenite", [band(U, 0.75, 0.95, 0.5, 1.0)], outside="right"),
        FieldDef("4", "arkose", [band(U, 0.0, 0.75, 0.0, 0.25)]),
        FieldDef("5", "lithic arkose", [band(U, 0.0, 0.75, 0.25, 0.5)], label="lithic\\\\arkose"),
        FieldDef("6", "feldspathic litharenite", [band(U, 0.0, 0.75, 0.5, 0.75)],
                 label="feldspathic\\\\litharenite"),
        FieldDef("7", "litharenite", [band(U, 0.0, 0.75, 0.75, 1.0)]),
    ]


# ---------------------------------------------------------------------------
# Shepard (1954): sand top, silt left, clay right

def _shepard() -> List[FieldDef]:
    U = "upper"
    S, Si, C = (1, 0, 0), (0, 1, 0), (0, 0, 1)

    def diff(a: Vec, b: Vec) -> Vec:
        return (a[0] - b[0], a[1] - b[1], a[2] - b[2])

    def neg(a: Vec) -> Vec:
        return (-a[0], -a[1], -a[2])

    def lt(c: Vec, v: float) -> Constraint:
        return gt(neg(c), -v)

    return [
        FieldDef("1", "sand", [Piece(U, [ge(S, 0.75)])]),
        FieldDef("2", "silt", [Piece(U, [ge(Si, 0.75)])]),
        FieldDef("3", "clay", [Piece(U, [ge(C, 0.75)])]),
        FieldDef("4", "silty sand", [Piece(U, [lt(S, 0.75), ge(diff(S, Si), 0), gt(diff(Si, C), 0), lt(C, 0.2)])]),
        FieldDef("5", "clayey sand", [Piece(U, [lt(S, 0.75), ge(diff(S, C), 0), ge(diff(C, Si), 0), lt(Si, 0.2)])]),
        FieldDef("6", "sandy silt", [Piece(U, [lt(Si, 0.75), gt(diff(Si, S), 0), ge(diff(S, C), 0), lt(C, 0.2)])]),
        FieldDef("7", "clayey silt", [Piece(U, [lt(Si, 0.75), ge(diff(Si, C), 0), gt(diff(C, S), 0), lt(S, 0.2)])]),
        FieldDef("8", "sandy clay", [Piece(U, [lt(C, 0.75), gt(diff(C, S), 0), ge(diff(S, Si), 0), lt(Si, 0.2)])]),
        FieldDef("9", "silty clay", [Piece(U, [lt(C, 0.75), gt(diff(C, Si), 0), gt(diff(Si, S), 0), lt(S, 0.2)])]),
        FieldDef("10", "sand-silt-clay", [Piece(U, [ge(S, 0.2), ge(Si, 0.2), ge(C, 0.2)])], label="sand-\\\\silt-clay"),
    ]


# ---------------------------------------------------------------------------
# USDA soil texture: clay top, sand left, silt right (percentages)

def _usda_poly(points: Sequence[Tuple[float, float]]) -> List[Vec]:
    """(sand, clay) percentages to fractions (clay, sand, silt)."""
    return [(c / 100, s / 100, (100 - s - c) / 100) for s, c in points]


def _usda_class(p: Vec) -> str:
    c, s, si = p
    if si + 1.5 * c < 15:
        return "sand"
    if si + 2 * c < 30:
        return "loamy sand"
    if (7 <= c < 20 and s > 52) or (c < 7 and si < 50):
        return "sandy loam"
    if 7 <= c < 27 and 28 <= si < 50 and s <= 52:
        return "loam"
    if (si >= 50 and 12 <= c < 27) or (50 <= si < 80 and c < 12):
        return "silt loam"
    if si >= 80 and c < 12:
        return "silt"
    if 20 <= c < 35 and si < 28 and s > 45:
        return "sandy clay loam"
    if 27 <= c < 40 and 20 < s <= 45:
        return "clay loam"
    if 27 <= c < 40 and s <= 20:
        return "silty clay loam"
    if c >= 35 and s > 45:
        return "sandy clay"
    if c >= 40 and si >= 40:
        return "silty clay"
    return "clay"


def usda_class(p: Vec) -> str:
    """USDA texture class of percentages (clay, sand, silt), rounded to 1e-6 against float noise."""
    return _usda_class(tuple(round(v, 6) for v in p))  # type: ignore[arg-type]


USDA_POLYGONS = [
    ("1", "sand", [(100, 0), (85, 0), (90, 10)], (90.5, 3.5)),
    ("2", "loamy sand", [(85, 0), (90, 10), (85, 15), (70, 0)], (80, 5.5)),
    ("3", "sandy loam", [(70, 0), (85, 15), (80, 20), (52, 20), (52, 7), (43, 7), (50, 0)], (63, 10)),
    ("4", "loam", [(43, 7), (52, 7), (52, 20), (45, 27), (23, 27)], (41, 17)),
    ("5", "silt loam", [(50, 0), (43, 7), (23, 27), (0, 27), (0, 12), (8, 12), (20, 0)], (20, 15)),
    ("6", "silt", [(20, 0), (8, 12), (0, 12), (0, 0)], (7, 5)),
    ("7", "sandy clay loam", [(80, 20), (65, 35), (45, 35), (45, 27), (52, 20)], (60, 27.5)),
    ("8", "clay loam", [(45, 27), (45, 40), (20, 40), (20, 27)], (32.5, 33.5)),
    ("9", "silty clay loam", [(20, 27), (20, 40), (0, 40), (0, 27)], (9, 33.5)),
    ("10", "sandy clay", [(65, 35), (45, 55), (45, 35)], (51, 41)),
    ("11", "silty clay", [(20, 40), (0, 60), (0, 40)], (6.5, 46)),
    ("12", "clay", [(45, 40), (45, 55), (0, 100), (0, 60), (20, 40)], (22, 58)),
]

LABELS_USDA = {"sandy clay loam": "sandy clay\\\\loam", "silty clay loam": "silty clay\\\\loam",
               "sandy clay": "sandy\\\\clay", "silty clay": "silty\\\\clay", "loamy sand": "loamy\\\\sand"}


def _usda() -> List[FieldDef]:
    out = []
    for fid, name, poly, (ls, lc) in USDA_POLYGONS:
        out.append(FieldDef(fid, name, [Piece("upper", polygon=_usda_poly(poly))],
                            label=LABELS_USDA.get(name, ""),
                            label_at=("upper", (lc / 100, ls / 100, (100 - ls - lc) / 100)),
                            test=(lambda p, n=name: usda_class(p) == n)))
    return out


SEDIMENT_ALIASES = {"sand": "sand", "sands": "sand", "silt": "silt", "silts": "silt", "clay": "clay",
                    "clays": "clay"}

TEMPLATES: Dict[str, Template] = {
    "qapf_plutonic": Template(
        "qapf_plutonic", "QAPF diagram, plutonic rocks", QAPF_KEYS,
        ("Q", "A", "P", "F"), QAPF_ALIASES, _qapf_plutonic(), double=True, labels="numbers",
        note="Modal composition, valid when the mafic minerals are below 90 %.",
        ratio="P / (A + P)"),
    "qapf_volcanic": Template(
        "qapf_volcanic", "QAPF diagram, volcanic rocks", QAPF_KEYS,
        ("Q", "A", "P", "F"), QAPF_ALIASES, _qapf_volcanic(), double=True, labels="numbers",
        note="Andesite and basalt are told apart by the silica content or the colour index.",
        ratio="P / (A + P)"),
    "folk_sandstone": Template(
        "folk_sandstone", "Classification of sandstones (Folk, 1980)", ("Q", "F", "R"),
        ("Q", "F", "R"),
        {"q": "Q", "quartz": "Q", "f": "F", "feldspar": "F", "feldspars": "F", "r": "R", "l": "R",
         "lithics": "R", "lithic": "R", "rock_fragments": "R", "rock fragments": "R"},
        _folk(), ratio="R / (F + R)"),
    "shepard": Template(
        "shepard", "Sand-silt-clay classification (Shepard, 1954)", ("sand", "silt", "clay"),
        ("Sand", "Silt", "Clay"), SEDIMENT_ALIASES, _shepard()),
    "usda_soil": Template(
        "usda_soil", "USDA soil texture triangle", ("clay", "sand", "silt"),
        ("Clay", "Sand", "Silt"), SEDIMENT_ALIASES, _usda(), grid=True, ticks=True,
        axis_titles=("Clay (%)", "Sand (%)", "Silt (%)"), table_order=("sand", "silt", "clay")),
}

TEMPLATE_ALIASES = {"qapf": "qapf_plutonic", "streckeisen": "qapf_plutonic", "plutonic": "qapf_plutonic",
                    "qapf_volcanic": "qapf_volcanic", "volcanic": "qapf_volcanic", "folk": "folk_sandstone",
                    "sandstone": "folk_sandstone", "sandstones": "folk_sandstone", "soil": "usda_soil",
                    "usda": "usda_soil", "soil_texture": "usda_soil", "texture": "usda_soil",
                    "sand_silt_clay": "shepard", "shepard_1954": "shepard", "none": "custom", "blank": "custom"}
