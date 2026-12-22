"""SMILES reading, layout, functional groups, equations and validation of the ``chemistry`` tool."""

import json
import math
from pathlib import Path

import pytest

import rockcompass as rc
from rockcompass.tools.chemistry.formula import FormulaError, balance, parse_equation, parse_species
from rockcompass.tools.chemistry.functional import molecule_facts
from rockcompass.tools.chemistry.layout import Layout, LayoutError
from rockcompass.tools.chemistry.smiles import SmilesError, parse_smiles, ring_closures

EXAMPLES = Path(rc.__file__).parent / "tools" / "chemistry" / "examples"


def facts_of(smiles):
    mol = parse_smiles(smiles)
    return molecule_facts(mol, list(range(len(mol.atoms))), ring_closures(mol))


def molecules(*items, **config):
    spec = {"scene": {"type": "molecules", "molecules": list(items)}}
    if config:
        spec["config"] = config
    return rc.draw("chemistry", spec)


# ------------------------------------------------------------------ SMILES
@pytest.mark.parametrize("smiles,formula", [
    ("CCO", "C2H6O"),
    ("CC(=O)O", "C2H4O2"),
    ("c1ccccc1", "C6H6"),
    ("c1ccncc1", "C5H5N"),
    ("c1cc[nH]c1", "C4H5N"),
    ("c1ccc2ccccc2c1", "C10H8"),
    ("CC(=O)Oc1ccccc1C(=O)O", "C9H8O4"),
    ("CN1C=NC2=C1C(=O)N(C(=O)N2C)C", "C8H10N4O2"),
    ("C[N+](=O)[O-]", "CH3NO2"),
    ("[NH4+].[Cl-]", "ClH4N"),
    ("C#N", "CHN"),
    ("O=c1cc[nH]cc1", "C5H5NO"),
    ("[13CH4]", "CH4"),
    ("C1CC%10CC1%10", "C5H8"),
])
def test_formulas(smiles, formula):
    assert facts_of(smiles)["formula"] == formula


def test_hydrogens_and_charges():
    mol = parse_smiles("[NH4+]")
    assert mol.atoms[0].hydrogens == 4 and mol.atoms[0].charge == 1
    mol = parse_smiles("CC(=O)[O-]")
    assert [a.hydrogens for a in mol.atoms] == [3, 0, 0, 0]
    assert mol.atoms[3].charge == -1
    mol = parse_smiles("[Fe+3]")
    assert mol.atoms[0].charge == 3


def test_kekulization_gives_alternating_bonds():
    mol = parse_smiles("c1ccccc1")
    orders = sorted(b.order for b in mol.bonds)
    assert orders == [1, 1, 1, 2, 2, 2]
    for atom in mol.atoms:
        assert sum(b.order for _, b in mol.neighbors(atom.index)) == 3


@pytest.mark.parametrize("smiles,sizes", [
    ("c1ccccc1", [6]),
    ("c1ccc2ccccc2c1", [6, 6]),
    ("c1ccc2c(c1)[nH]c1ccccc12", [5, 6, 6]),
    ("CC12CCC3C(CCC4=CC(=O)CCC34C)C1CCC2O", [5, 6, 6, 6]),
    ("c1cc2ccc3cccc4ccc(c1)c2c34", [6, 6, 6, 6]),
    ("C1CCC2(CC1)CCCC2", [5, 6]),
    ("CCO", []),
])
def test_smallest_rings(smiles, sizes):
    rings = ring_closures(parse_smiles(smiles))
    assert sorted(len(r) for r in rings) == sizes


@pytest.mark.parametrize("smiles,message", [
    ("C1CC", "ring"),
    ("CC(C", "not closed"),
    ("C(C)(C)(C)(C)C", "bonds"),
    ("CXC", "cannot read"),
    ("", "empty"),
])
def test_bad_smiles(smiles, message):
    with pytest.raises(SmilesError) as err:
        parse_smiles(smiles)
    assert message in str(err.value).lower()


# ------------------------------------------------------------------ layout
@pytest.mark.parametrize("smiles", ["CCCCCC", "CC(C)(C)C", "c1ccccc1", "CC(=O)Oc1ccccc1C(=O)O",
                                    "CC12CCC3C(CCC4=CC(=O)CCC34C)C1CCC2O", "c1ccc2c(c1)[nH]c1ccccc12",
                                    "C1CCC2(CC1)CCCC2", "CC(C)Cc1ccc(cc1)C(C)C(=O)O"])
@pytest.mark.parametrize("style", ["zigzag", "straight"])
def test_bonds_have_unit_length_and_no_overlap(smiles, style):
    mol = parse_smiles(smiles)
    layout = Layout(mol, list(range(len(mol.atoms))), style)
    for bd in mol.bonds:
        (x1, y1), (x2, y2) = layout.pos[bd.a], layout.pos[bd.b]
        assert math.hypot(x2 - x1, y2 - y1) == pytest.approx(1, abs=1e-6)
    assert layout.overlaps() == 0


def test_zigzag_angles_are_120_degrees():
    mol = parse_smiles("CCCCC")
    pos = Layout(mol, list(range(5)), "zigzag").pos
    for k in range(1, 4):
        a, b, c = pos[k - 1], pos[k], pos[k + 1]
        v1 = (a[0] - b[0], a[1] - b[1])
        v2 = (c[0] - b[0], c[1] - b[1])
        cos = (v1[0] * v2[0] + v1[1] * v2[1])
        assert math.degrees(math.acos(max(-1, min(1, cos)))) == pytest.approx(120, abs=1e-3)


def test_triple_bond_is_linear():
    mol = parse_smiles("CC#CC")
    pos = Layout(mol, list(range(4))).pos
    ys = [pos[k][1] for k in range(4)]
    assert max(ys) - min(ys) == pytest.approx(0, abs=1e-6)


def test_regular_rings():
    mol = parse_smiles("C1CCCCC1")
    pos = Layout(mol, list(range(6))).pos
    cx = sum(p[0] for p in pos.values()) / 6
    cy = sum(p[1] for p in pos.values()) / 6
    for p in pos.values():
        assert math.hypot(p[0] - cx, p[1] - cy) == pytest.approx(1, abs=1e-6)


def test_bridged_ring_is_refused():
    mol = parse_smiles("C1CC2CCC1C2")
    with pytest.raises(LayoutError):
        Layout(mol, list(range(len(mol.atoms))))
    with pytest.raises(rc.SpecError) as err:
        molecules({"smiles": "C1CC2CCC1C2"})
    assert "chemfig" in str(err.value)


# ------------------------------------------------------------------ facts
@pytest.mark.parametrize("smiles,groups", [
    ("CCO", ["alcohol"]),
    ("CC=O", ["aldehyde"]),
    ("CC(C)=O", ["ketone"]),
    ("CC(=O)O", ["carboxylic acid"]),
    ("CC(=O)[O-]", ["carboxylate"]),
    ("CC(=O)OCC", ["ester"]),
    ("CC(=O)OC(C)=O", ["acid anhydride"]),
    ("CC(N)=O", ["amide"]),
    ("CC(=O)Cl", ["acyl halide"]),
    ("CC#N", ["nitrile"]),
    ("CCN", ["primary amine"]),
    ("CCNCC", ["secondary amine"]),
    ("CN(C)C", ["tertiary amine"]),
    ("CCOCC", ["ether"]),
    ("C[N+](=O)[O-]", ["nitro"]),
    ("CS", ["thiol"]),
    ("C=C", ["alkene"]),
    ("CC#C", ["alkyne"]),
    ("CCBr", ["alkyl halide"]),
    ("C=CCl", ["alkene", "vinyl halide"]),
    ("c1ccccc1O", ["phenol", "aromatic ring"]),
    ("c1ccccc1Br", ["aryl halide", "aromatic ring"]),
])
def test_functional_groups(smiles, groups):
    assert facts_of(smiles)["functional_groups"] == groups


def test_molecule_numbers():
    f = facts_of("CC(=O)Oc1ccccc1C(=O)O")
    assert f["molar_mass"] == pytest.approx(180.159, abs=0.01)
    assert f["rings"] == 1 and f["aromatic_rings"] == 1
    assert f["double_bonds"] == 2
    assert f["unsaturation"] == 6
    assert f["atoms"] == {"C": 9, "H": 8, "O": 4}
    assert facts_of("CC#CC")["triple_bonds"] == 1
    assert facts_of("[NH4+]")["charge"] == 1


# ------------------------------------------------------------------ formulas and equations
def test_species():
    sp = parse_species("CuSO4.5H2O")
    assert sp.counts == {"Cu": 1, "S": 1, "O": 9, "H": 10}
    assert sp.molar_mass == pytest.approx(249.68, abs=0.01)
    assert parse_species("SO4^2-").charge == -2
    assert parse_species("Fe^3+").charge == 3
    assert parse_species("NaCl(aq)").state == "aq"
    assert parse_species("Ca3(PO4)2").counts == {"Ca": 3, "P": 2, "O": 8}
    assert parse_species("e-").is_electron
    with pytest.raises(FormulaError):
        parse_species("Xx2")


@pytest.mark.parametrize("text,coefs", [
    ("H2 + O2 -> H2O", [2, 1, 2]),
    ("C3H8 + O2 -> CO2 + H2O", [1, 5, 3, 4]),
    ("MnO4^- + Fe^2+ + H^+ -> Mn^2+ + Fe^3+ + H2O", [1, 5, 8, 1, 5, 4]),
    ("Cr2O7^2- + I^- + H^+ -> Cr^3+ + I2 + H2O", [1, 6, 14, 2, 3, 7]),
    ("Fe + O2 -> Fe2O3", [4, 3, 2]),
    ("Cu^2+ + e- -> Cu", [1, 2, 1]),
])
def test_balance(text, coefs):
    assert balance(parse_equation(text)) == coefs


def test_equation_scene_facts():
    fig = rc.draw("chemistry", {"scene": {"type": "equation",
                                          "equation": "C3H8(g) + O2(g) -> CO2(g) + H2O(l)", "balance": True}})
    f = fig.facts
    assert f["coefficients"] == [1, 5, 3, 4]
    assert f["balanced"] is True
    assert f["mass"]["reactants"] == pytest.approx(f["mass"]["products"], abs=0.01)
    assert "\\ce{C3H8(g) + 5 O2(g) -> 3 CO2(g) + 4 H2O(l)}" in fig.tikz


def test_unbalanced_equation_is_reported():
    f = rc.draw("chemistry", {"scene": {"type": "equation", "equation": "H2 + O2 -> H2O"}}).facts
    assert f["balanced"] is False
    assert f["unbalanced_elements"] == ["O"]
    assert f["atoms"]["O"] == {"left": 2, "right": 1}


def test_equation_conditions():
    tikz = rc.draw("chemistry", {"scene": {"type": "equation",
                                           "equation": "N2 + 3 H2 <=>[Fe][450 °C] 2 NH3"}}).tikz
    assert "<=>[{\\ce{Fe}}][{450" in tikz


# ------------------------------------------------------------------ the tool
def test_molecules_scene():
    fig = molecules({"smiles": "CCO", "label": "ethanol"}, {"formula": "SO4^2-"}, {"chemfig": "*6(-=-=-=)"},
                    show_formula=True)
    mols = fig.facts["molecules"]
    assert mols[0]["formula"] == "C2H6O" and mols[0]["label"] == "ethanol"
    assert mols[1]["charge"] == -2
    assert mols[2] == {"source": "chemfig"}
    assert "\\chemfig{*6(-=-=-=)}" in fig.tikz
    assert "\\ce{C2H6O}" in fig.tikz


@pytest.mark.parametrize("display", ["skeletal", "condensed", "developed"])
def test_displays(display):
    tikz = molecules({"smiles": "CCO"}, display=display).tikz
    if display == "skeletal":
        assert "OH" not in tikz.replace("{O}", "") or "{H}" in tikz
        assert "{\\strut C}" not in tikz
    if display == "condensed":
        assert "{\\strut C}" in tikz and "H$_{3}$" in tikz
    if display == "developed":
        assert tikz.count("{\\strut H}") == 6


def test_aromatic_circle():
    tikz = molecules({"smiles": "c1ccc2ccccc2c1"}, aromatic="circle").tikz
    assert tikz.count("circle (") == 2


def test_reaction_scene():
    fig = rc.draw("chemistry", json.loads((EXAMPLES / "esterification.json").read_text()))
    f = fig.facts
    assert f["arrows"] == ["<=>"]
    assert f["balance"]["balanced"] is True
    assert "Straight Barb" in fig.tikz
    unbalanced = rc.draw("chemistry", {"scene": {"type": "reaction", "stages": [
        [{"smiles": "CCO"}], [{"smiles": "CC=O"}]]}}).facts
    assert unbalanced["balance"]["balanced"] is False
    assert unbalanced["balance"]["unbalanced_elements"] == ["H"]


def test_reaction_coefficients():
    f = rc.draw("chemistry", {"scene": {"type": "reaction", "stages": [
        [{"formula": "H2", "coefficient": 2}, {"formula": "O2"}], [{"formula": "H2O", "coefficient": 2}]]}}).facts
    assert f["balance"]["balanced"] is True


@pytest.mark.parametrize("scene,message", [
    ({"type": "molecules", "molecules": [{"smiles": "CCO", "formula": "C2H6O"}]}, "exactly one"),
    ({"type": "molecules", "molecules": [{}]}, "exactly one"),
    ({"type": "molecules", "molecules": [{"smiles": "C1CC"}]}, "SMILES"),
    ({"type": "molecules", "molecules": [{"formula": "Qq"}]}, "formula"),
    ({"type": "molecules", "molecules": [{"chemfig": "\\input{x}"}]}, "not allowed"),
    ({"type": "molecules", "molecules": [{"chemfig": "*6(-=-=-=)}"}]}, "braces"),
    ({"type": "molecules", "molecules": [{"smiles": "C", "label": "a\\b"}]}, "cannot contain"),
    ({"type": "equation", "equation": "H2 + O2 H2O"}, "arrow"),
    ({"type": "equation", "equation": "H2 + O2 -> \\H2O"}, "cannot contain"),
    ({"type": "equation", "equation": "H2 + O2 -> NaCl", "balance": True}, "cannot be balanced"),
    ({"type": "reaction", "stages": [[{"smiles": "C"}], [{"smiles": "C"}]],
      "arrows": [{"kind": "->"}, {"kind": "->"}]}, "arrow"),
    ({"type": "reaction", "stages": [[{"smiles": "C", "coefficient": "-2"}], [{"smiles": "C"}]]}, "coefficient"),
])
def test_validation(scene, message):
    with pytest.raises(rc.SpecError) as err:
        rc.draw("chemistry", {"scene": scene})
    assert message in str(err.value)


@pytest.mark.parametrize("path", sorted(EXAMPLES.glob("*.json")), ids=lambda p: p.stem)
def test_examples_draw(path):
    fig = rc.draw("chemistry", json.loads(path.read_text()))
    assert fig.tikz.startswith("\\begin{tikzpicture}")
    assert fig.facts["scene"]
    for mol in fig.facts.get("molecules", []):
        assert "layout_warning" not in mol


def test_atoms_stay_on_their_atoms_in_a_reaction_scheme():
    # The node holding a molecule is anchored west: its atoms' nodes must stay centred.
    tikz = rc.draw("chemistry", rc.examples("chemistry")["esterification"]).tikz
    assert "every node/.append style={anchor=center}" in tikz
