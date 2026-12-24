"""Chemistry of the titration, acid-base, kinetics, energy, electrochemistry, laboratory and stereochemistry tools.

The expected values come from another route than the tools': a bisection on the
charge balance, step by step integration of the rate laws, numerical integrals,
or values known from textbooks.
"""

import math

import numpy as np
import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.registry import get_tool

NERNST = 8.314462618 * 298.15 / 96485.33212


def facts(tool, **spec):
    return get_tool(tool).facts(rc.validate(tool, spec))


def near(x, rel=2e-3):
    return pytest.approx(x, rel=rel)


# ------------------------------------------------------------------ titration

def ph_of(pkas, c, v, ct, added):
    """pH of an acid with these pKa after a volume of strong base, from the charge balance alone."""
    total = v + added
    ca, cb = c * v / total, ct * added / total

    def charge(ph):
        h = 10.0 ** -ph
        terms = [1.0]
        for k in pkas:
            terms.append(terms[-1] * 10.0 ** -k / h)
        anions = sum(i * t for i, t in enumerate(terms)) / sum(terms) * ca
        return h + cb - 1e-14 / h - anions

    low, high = 0.0, 14.0
    for _ in range(80):
        middle = (low + high) / 2
        low, high = (middle, high) if charge(middle) > 0 else (low, middle)
    return (low + high) / 2


@pytest.mark.parametrize("name,pkas,c", [("CH3COOH", [4.76], 0.1), ("H3PO4", [2.16, 7.21, 12.32], 0.05), ("HCOOH", [3.75], 0.02)])
def test_ph_against_a_charge_balance(name, pkas, c):
    acid = {"species": name, "concentration": c, "volume": 20, "pKa": pkas if len(pkas) > 1 else pkas[0]}
    out = facts("titration", type="acid_base", analyte=acid, titrant={"species": "NaOH", "concentration": 0.1})
    assert out["initial_pH"] == pytest.approx(ph_of(pkas, c, 20, 0.1, 0), abs=0.012)
    for k, mark in enumerate(out["equivalences"], 1):
        assert mark["volume_mL"] == near(k * c * 20 / 0.1)
        assert mark["pH"] == pytest.approx(ph_of(pkas, c, 20, 0.1, mark["volume_mL"]), abs=0.02 if k < 3 else 0.06)


def test_the_concentration_of_a_measured_vinegar():
    volumes = [0, 1, 2, 4, 6, 8, 10, 11, 11.5, 12, 12.5, 13, 13.5, 14, 16, 18, 20]
    points = [[v, round(ph_of([4.76], 0.122, 10, 0.1, v), 2)] for v in volumes]
    out = facts("titration", type="acid_base", analyte={"species": "CH3COOH", "volume": 10}, titrant={"species": "NaOH", "concentration": 0.1},
                measurements=points)
    assert out["computed"]["analyte_concentration_mol_L"] == pytest.approx(0.122, rel=0.01)


def test_the_missing_value_of_a_titration():
    spec = {"type": "acid_base", "analyte": {"species": "HCl", "volume": 10}, "titrant": {"species": "NaOH", "concentration": 0.1}, "V_E": 12.5}
    assert facts("titration", **spec)["computed"]["analyte_concentration_mol_L"] == near(0.125)


def test_potential_at_the_equivalence():
    """n1 E1 + n2 E2 over n1 + n2, at pH 0 with equal amounts of the forms: the relation taught."""
    out = facts("titration", type="redox", analyte={"species": "Fe2+", "C": 0.1, "V": 20}, titrant={"species": "KMnO4", "C": 0.02})
    assert out["equivalence"]["volume_mL"] == near(20)
    assert out["equivalence"]["potential_V"] == pytest.approx((0.771 + 5 * 1.507) / 6, abs=2e-3)


# ------------------------------------------------------------------ acid and base

@pytest.mark.parametrize("ph", [1.0, 4.0, 7.0, 10.0])
def test_percentages_from_the_constants(ph):
    row = facts("acid_base_diagram", type="distribution", acid="H3PO4", pH=[ph])["at_pH"][0]["percent"]
    pkas = facts("acid_base_diagram", type="distribution", acid="H3PO4")["pKa"]
    ratio = np.cumprod([1.0] + [10 ** (ph - k) for k in pkas])
    assert list(row.values()) == pytest.approx(list(100 * ratio / ratio.sum()), rel=6e-3)


def test_constant_of_a_reaction():
    out = facts("acid_base_diagram", type="pka_scale", couples=[{"species": "CH3COOH", "pKa": 4.8}, {"species": "NH4+", "pKa": 9.2}],
                acid="CH3COOH", base="NH3")
    assert "4.4" in str(out["reaction"])


# ------------------------------------------------------------------ kinetics

@pytest.mark.parametrize("order", [0, 1, 2])
def test_half_life_against_an_integration(order):
    k, c0, a = 0.03, 0.4, 2
    h, c, t = 1e-3, c0, 0.0
    while c > c0 / 2:
        m = c - h / 2 * a * k * c ** order
        c -= h * a * k * m ** order
        t += h
    out = facts("reaction_kinetics", type="progress", order=order, initial=c0, rate_constant=k, coefficient=a)
    assert out["half_life"] == pytest.approx(t, rel=2e-3)


def test_the_line_of_the_right_order():
    ts = list(range(0, 60, 10))
    for order, law in ((0, lambda t: 0.5 - 0.008 * t), (1, lambda t: 0.5 * math.exp(-0.04 * t)), (2, lambda t: 1 / (2 + 0.1 * t))):
        out = facts("reaction_kinetics", type="linear", orders=[0, 1, 2], measurements=[[t, law(t)] for t in ts])
        assert out["order_that_fits_best"] == order
        assert out["fits"][order]["rate_constant"] == near({0: 0.008, 1: 0.04, 2: 0.1}[order])


def test_activation_energy_of_an_arrhenius_line():
    points = [[t, 1e9 * math.exp(-62e3 / 8.314 / (t + 273.15))] for t in (20, 35, 50, 65)]
    out = facts("reaction_kinetics", type="arrhenius", measurements=points)
    assert out["activation_energy_kJ_per_mol"] == near(62) and out["pre_exponential_factor"] == pytest.approx(1e9, rel=0.02)


def test_share_of_the_molecules_above_the_activation_energy():
    out = facts("reaction_kinetics", type="boltzmann", temperatures=[25], activation_energy=15)["temperatures"][0]
    rt = 8.314 * 298.15 / 1e3
    e = np.linspace(15, 15 + 60 * rt, 400001)
    y = 2 / math.sqrt(math.pi) * rt ** -1.5 * np.sqrt(e) * np.exp(-e / rt)
    assert out["share_above_Ea"] == near(float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(e))), 5e-3)


def test_a_reactant_that_is_not_used_up_yet():
    """The half-life of measured points is the time when half of the reactant is left, not half of the change measured."""
    out = facts("reaction_kinetics", type="progress", measurements=[[0, 0.1], [5, 0.0707], [10, 0.05], [20, 0.025], [30, 0.0125]])
    assert out["half_reaction_time"] == pytest.approx(10, rel=0.01)
    rising = facts("reaction_kinetics", type="progress", measurements=[[0, 0], [5, 0.03], [10, 0.05], [20, 0.075]])
    assert "half_reaction_time" not in rising and "final" in rising["note"]


# ------------------------------------------------------------------ energy

def test_energies_that_follow_from_the_others():
    out = facts("energy_profile", type="profile", activation_energy=184, reverse_activation_energy=174)
    assert out["enthalpy_kJ_per_mol"] == near(10)
    out = facts("energy_profile", type="cycle", start="Na(s) + 1/2 Cl2(g)", end="NaCl(s)", direct={"enthalpy": -411},
                path=[{"enthalpy": 107}, {"enthalpy": 121}, {"enthalpy": 496}, {"enthalpy": -349}, {}])
    assert out["computed"] == {"step 5": near(-786)}
    with pytest.raises(SpecError, match="disagree"):
        facts("energy_profile", type="profile", activation_energy=100, reverse_activation_energy=50, enthalpy=10)


# ------------------------------------------------------------------ electrochemistry

def test_nernst_and_faraday():
    out = facts("electrochemical_cell", type="galvanic", left={"couple": "Zn", "C": 0.1}, right={"couple": "Ag", "C": 0.01})
    wanted = (0.7996 + NERNST * math.log(0.01)) - (-0.7618 + NERNST / 2 * math.log(0.1))
    assert out["emf_V"] == near(wanted) and out["positive_electrode"] == "right"
    assert out["reaction"] == "Zn + 2 Ag^+ -> Zn^2+ + 2 Ag"
    out = facts("electrochemical_cell", type="electrolysis", electrolyte="CuSO4", current=0.5, duration=1930)
    copper = next(p for p in out["products"] if p["species"] == "Cu")
    assert copper["mass_g"] == near(0.5 * 1930 / 96485 / 2 * 63.546)


def test_a_concentration_from_a_measured_voltage():
    out = facts("electrochemical_cell", type="galvanic", left={"couple": "Zn", "C": 1}, right={"couple": "Cu"}, emf="1.05 V")
    assert out["concentration_Cu^2+_mol_per_L"] == near(math.exp(2 * (1.05 - 0.34 - 0.7618) / NERNST), 5e-3)
    left = facts("electrochemical_cell", type="galvanic", left={"couple": "Zn"}, right={"couple": "Cu", "C": 1}, emf=1.15)
    assert left["concentration_Zn^2+_mol_per_L"] == near(math.exp(-2 * (1.15 - 0.34 - 0.7618) / NERNST), 5e-3)
    with pytest.raises(SpecError, match="disagree"):
        facts("electrochemical_cell", type="galvanic", left={"couple": "Zn", "C": 1}, right={"couple": "Cu", "C": 1}, emf=0.9)


# ------------------------------------------------------------------ laboratory

def test_dilution():
    assert facts("lab_apparatus", type="dilution", stock=0.5, concentration=0.05, volume=250)["pipette_mL"] == near(25)
    out = facts("lab_apparatus", type="separating_funnel", layers=[{"name": "water", "density": 1}, {"name": "ether", "density": 0.71}])
    assert out["upper_layer"] == "ether"


# ------------------------------------------------------------------ stereochemistry

@pytest.mark.parametrize("scene,molecule,configuration", [
    ("center", "L-alanine", "S"), ("center", "L-cysteine", "R"), ("center", "L-serine", "S"), ("center", "D-alanine", "R"),
    ("fischer", "D-glucose", "(2R,3S,4R,5R)"), ("fischer", "D-fructose", "(3S,4R,5R)"), ("fischer", "D-ribose", "(2R,3R,4R)"),
    ("fischer", "D-galactose", "(2R,3S,4S,5R)"), ("fischer", "D-mannose", "(2S,3S,4R,5R)"), ("fischer", "L-threonine", "(2S,3R)"),
])
def test_configurations_of_known_molecules(scene, molecule, configuration):
    assert facts("stereochemistry", type=scene, molecule=molecule)["configuration"] == configuration


def test_stereoisomers_of_tartaric_acid():
    out = facts("stereochemistry", type="fischer", molecule="tartaric acid", all_isomers=True)
    assert out["count"] == 3 and sum(bool(i.get("meso")) for i in out["stereoisomers"]) == 1


@pytest.mark.parametrize("left,right,wanted", [
    (["CH3", "H"], ["CH3", "H"], "Z"), (["CH3", "H"], ["H", "CH3"], "E"), (["Cl", "CH3"], ["CH2OH", "COOH"], "E"), (["Br", "F"], ["Cl", "H"], "Z")])
def test_z_or_e(left, right, wanted):
    assert facts("stereochemistry", type="alkene", left=left, right=right)["configuration"] == wanted


def test_no_configuration_with_two_identical_groups():
    out = facts("stereochemistry", type="center", groups=["CH3", "CH3", "OH", "H"])
    assert out["chiral"] is False and out["configuration"].startswith("none")


@pytest.mark.parametrize("tool,spec,words", [
    ("titration", {"type": "acid_base", "analyte": {"species": "HCl", "V": 20}, "titrant": {"species": "NaOH", "C": 0.1}}, "concentration of the analyte"),
    ("titration", {"type": "acid_base", "analyte": {"species": "HCl", "C": "5 V"}, "titrant": {"species": "NaOH", "C": 0.1}}, "'5 V'"),
    ("reaction_kinetics", {"type": "progress", "measurements": [[0, 1], [1, 0.5]]}, "three measurements"),
    ("electrochemical_cell", {"type": "galvanic", "left": "Cu", "right": "Cu"}, "same potential"),
    ("stereochemistry", {"type": "center", "groups": ["H", "OH", "CH3"]}, "four groups"),
    ("lab_apparatus", {"type": "dilution", "stock": 0.1, "concentration": 1, "volume": 50}, "concentr"),
])
def test_errors_say_what_is_wrong(tool, spec, words):
    with pytest.raises(SpecError) as caught:
        get_tool(tool).to_tikz(rc.validate(tool, spec))
    assert words in str(caught.value)


def test_an_energy_nobody_gave_is_not_in_the_facts():
    found = rc.draw("energy_profile", {"type": "profile", "exothermic": True, "activation_energy": 80, "catalysed": {}}, engine="typst").facts
    assert found["activation_energy_kJ_per_mol"] == 80
    assert found["drawn_without_value"] == ["enthalpy", "catalysed"]
    assert not {"enthalpy_kJ_per_mol", "reverse_activation_energy_kJ_per_mol", "catalysed_activation_energy_kJ_per_mol"} & set(found)
