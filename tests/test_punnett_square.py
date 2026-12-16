"""Gametes, offspring and ratios of the ``punnett_square`` tool."""

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError


def facts(**data):
    return rc.draw("punnett_square", data).facts


PEAS = [{"symbol": "R", "dominant": "round", "recessive": "wrinkled"},
        {"symbol": "Y", "dominant": "yellow", "recessive": "green"}]


def test_monohybrid_ratios():
    f = facts(parents=["Aa", "Aa"])
    assert f["genotypic_ratio"] == "1:2:1"
    assert f["phenotypic_ratio"] == "3:1"
    assert [g["genotype"] for g in f["genotypes"]] == ["AA", "Aa", "aa"]
    assert f["square_size"] == [2, 2]


def test_dihybrid_is_9_3_3_1():
    f = facts(parents=["RrYy", "RrYy"], genes=PEAS)
    assert f["phenotypic_ratio"] == "9:3:3:1"
    assert f["genotypic_ratio"] == "1:2:1:2:4:2:1:2:1"
    assert f["square_size"] == [4, 4]
    assert f["phenotypes"][0] == {"phenotype": "round, yellow", "probability": "9/16", "ratio": 9}
    assert {g["gamete"] for g in f["gametes"][0]} == {"RY", "Ry", "rY", "ry"}


def test_testcross_is_1_1_1_1():
    f = facts(parents=["RrYy", "rryy"], genes=PEAS)
    assert f["phenotypic_ratio"] == "1:1:1:1"
    assert f["square_size"] == [4, 1]
    assert f["gametes"][1] == [{"gamete": "ry", "frequency": "1"}]


def test_trihybrid():
    f = facts(parents=["AaBbCc", "AaBbCc"])
    assert f["square_size"] == [8, 8]
    assert f["phenotypic_ratio"] == "27:9:9:9:3:3:3:1"
    assert len(f["genotypes"]) == 27


def test_string_cross_and_aliases():
    a = facts(parents="Aa x aa")
    b = facts(cross="Aa × aa")
    c = facts(genotypes=["Aa", "aa"])
    assert a["phenotypic_ratio"] == b["phenotypic_ratio"] == c["phenotypic_ratio"] == "1:1"


def test_x_linked_cross():
    genes = [{"symbol": "X", "dominant": "red eyes", "recessive": "white eyes"}]
    f = facts(parents=["XRXr", "XrY"], genes=genes)
    assert [p["label"] for p in f["parents"]] == ["Mother", "Father"]
    phen = {p["phenotype"]: p["probability"] for p in f["phenotypes"]}
    assert phen == {"female red eyes": "1/4", "male red eyes": "1/4",
                    "female white eyes": "1/4", "male white eyes": "1/4"}


def test_x_linked_carrier_mother():
    genes = [{"symbol": "X", "dominant": "healthy", "recessive": "haemophilia"}]
    f = facts(parents=["XHXh", "XHY"], genes=genes)
    phen = {p["phenotype"]: p["probability"] for p in f["phenotypes"]}
    assert phen == {"female healthy": "1/2", "male healthy": "1/4", "male haemophilia": "1/4"}


def test_father_first_is_accepted():
    f = facts(parents=["XAY", "XaXa"])
    assert [p["sex"] for p in f["parents"]] == ["male", "female"]


def test_autosomal_y_is_not_the_y_chromosome():
    f = facts(parents=["RrYy", "rryy"])
    assert f["phenotypic_ratio"] == "1:1:1:1"


def test_abo_blood_groups():
    gene = {"symbol": "I", "alleles": ["IA", "IB", "i"], "codominant": [["IA", "IB"]],
            "phenotypes": {"IA": "A", "IB": "B", "i": "O"}}
    f = facts(parents=[[["IA", "i"]], [["IB", "i"]]], genes=[gene])
    phen = {p["phenotype"]: p["probability"] for p in f["phenotypes"]}
    assert phen == {"AB": "1/4", "A": "1/4", "B": "1/4", "O": "1/4"}
    f = facts(parents=[[["IA", "IB"]], [["IA", "IB"]]], genes=[gene])
    phen = {p["phenotype"]: p["probability"] for p in f["phenotypes"]}
    assert phen == {"AB": "1/2", "A": "1/4", "B": "1/4"}


def test_incomplete_dominance():
    gene = {"symbol": "R", "mode": "incomplete", "dominant": "red", "intermediate": "pink",
            "recessive": "white"}
    f = facts(parents=["Rr", "Rr"], genes=[gene])
    phen = {p["phenotype"]: p["probability"] for p in f["phenotypes"]}
    assert phen == {"pink": "1/2", "red": "1/4", "white": "1/4"}
    assert f["phenotypic_ratio"] == "2:1:1"


def test_codominant_mode_shows_both_alleles():
    f = facts(parents=["Aa", "Aa"], genes=[{"symbol": "A", "mode": "codominant"}])
    assert f["phenotypic_ratio"] == "2:1:1"
    assert f["phenotypes"][0]["probability"] == "1/2"


def test_merge_gametes():
    merged = facts(parents=["AA", "aa"])
    assert merged["square_size"] == [1, 1]
    assert merged["genotypes"] == [{"genotype": "Aa", "probability": "1", "ratio": 1}]
    split = facts(parents=["AA", "aa"], merge_gametes=False)
    assert split["square_size"] == [2, 2]
    assert all(c["probability"] == "1/4" for c in split["cells"])


def test_probabilities_add_up_to_one():
    from fractions import Fraction
    for parents in (["AaBb", "Aabb"], ["AaBbCc", "aaBbcc"], ["Bb XAXa", "bb XaY"]):
        f = facts(parents=parents)
        assert sum(Fraction(c["probability"]) for c in f["cells"]) == 1
        assert sum(Fraction(g["probability"]) for g in f["genotypes"]) == 1
        assert sum(Fraction(p["probability"]) for p in f["phenotypes"]) == 1


def test_autosomal_and_x_linked_together():
    f = facts(parents=["Bb XAXa", "bb XaY"])
    assert f["square_size"] == [4, 2]
    assert len(f["phenotypes"]) == 8


def test_drawing():
    fig = rc.draw("punnett_square", {"parents": ["RrYy", "RrYy"], "genes": PEAS,
                                     "show": {"probabilities": True}})
    tikz = fig.tikz
    assert "Gametes of Parent 1" in tikz and "Gametes of Parent 2" in tikz
    assert "round, yellow" in tikz and "9/16" in tikz
    assert "Phenotypic ratio: 9:3:3:1" in tikz


def test_statement_hides_the_answers():
    fig = rc.draw("punnett_square", {"parents": ["AaBb", "Aabb"], "statement": True})
    tikz = fig.tikz
    assert "rule{1.4cm}" in tikz
    assert "3:3:1:1" not in tikz
    assert "[A B]" not in tikz and "Probability" in tikz
    assert fig.facts["phenotypic_ratio"] == "3:3:1:1"


def test_parent_labels():
    fig = rc.draw("punnett_square", {"parents": ["Aa", "aa"], "parent_labels": ["Tested plant", "Tester"]})
    assert "Gametes of Tested plant" in fig.tikz
    assert [p["label"] for p in fig.facts["parents"]] == ["Tested plant", "Tester"]


@pytest.mark.parametrize("data", [
    {"parents": ["Aa"]},
    {"parents": ["Aa", "Bb"]},
    {"parents": ["XAXa", "XAXa"]},
    {"parents": ["AaBbCcDd", "aabbccdd"]},
    {"parents": "Aa x aa", "genes": [{"symbol": "B"}]},
    {"parents": [[["IA", "q"]], [["IB", "i"]]], "genes": [{"symbol": "I", "alleles": ["IA", "IB", "i"]}]},
    {"parents": ["Aa", "aa"], "colour": "red"},
])
def test_validation(data):
    with pytest.raises(SpecError):
        rc.draw("punnett_square", data)


@pytest.mark.parametrize("name", ["punnett", "genetic_cross", "dihybrid_cross", "echiquier_de_croisement"])
def test_aliases(name):
    assert rc.draw(name, {"parents": ["Aa", "Aa"]}).facts["phenotypic_ratio"] == "3:1"
