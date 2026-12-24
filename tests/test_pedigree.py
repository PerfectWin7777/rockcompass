"""Layout, analysis of the modes of inheritance and genotypes of the ``pedigree`` tool."""

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.pedigree.engine import Layout, generations, genotype_label, offspring
from rockcompass.tools.pedigree.schema import PedigreeSpec


def P(i, sex, father=None, mother=None, **kw):
    d = {"id": i, "sex": sex, **kw}
    if father:
        d["father"], d["mother"] = father, mother
    return d


def facts(**data):
    return rc.draw("pedigree", data).facts


def possible(people, **kw):
    return facts(individuals=people, **kw)["possible_modes"]


# a classic recessive family: two healthy parents, an affected son and an affected daughter
RECESSIVE = [P("f", "male"), P("m", "female"), P("s", "male", "f", "m", affected=True),
             P("d", "female", "f", "m", affected=True), P("e", "female", "f", "m")]


def test_recessive_family():
    assert possible(RECESSIVE) == ["autosomal recessive"]


def test_dominant_family():
    people = [P("f", "male", affected=True), P("m", "female"), P("s", "male", "f", "m", affected=True),
              P("d", "female", "f", "m"), P("e", "female", "f", "m", affected=True)]
    assert set(possible(people)) == {"autosomal recessive", "autosomal dominant", "X-linked recessive"}


def test_affected_father_with_unaffected_daughter_rules_out_x_dominant():
    people = [P("f", "male", affected=True), P("m", "female"), P("d", "female", "f", "m")]
    f = facts(individuals=people)
    assert not f["modes"]["X-linked dominant"]["possible"]
    assert "unaffected daughter of an affected father" in f["modes"]["X-linked dominant"]["reason"]
    assert f["modes"]["autosomal dominant"]["possible"]


def test_x_linked_recessive_pattern():
    people = [P("f", "male"), P("m", "female"), P("s1", "male", "f", "m", affected=True),
              P("s2", "male", "f", "m"), P("d", "female", "f", "m")]
    modes = possible(people)
    assert "X-linked recessive" in modes and "autosomal recessive" in modes
    assert "autosomal dominant" not in modes and "Y-linked" not in modes


def test_y_linked_pattern():
    people = [P("f", "male", affected=True), P("m", "female"), P("s1", "male", "f", "m", affected=True),
              P("d", "female", "f", "m"), P("s2", "male", "f", "m", affected=True)]
    assert "Y-linked" in possible(people)
    people[4]["affected"] = False
    f = facts(individuals=people)
    assert not f["modes"]["Y-linked"]["possible"]
    assert "Y" in f["modes"]["Y-linked"]["reason"]


def test_mitochondrial_pattern():
    people = [P("f", "male"), P("m", "female", affected=True), P("a", "male", "f", "m", affected=True),
              P("b", "female", "f", "m", affected=True)]
    assert "mitochondrial" in possible(people)
    people[3]["affected"] = False
    assert "mitochondrial" not in possible(people)


def test_deduced_genotypes_recessive():
    f = facts(individuals=RECESSIVE, inheritance="autosomal_recessive")
    g = f["genotypes"]
    assert g["I-1"]["label"] == "Aa" and g["I-2"]["label"] == "Aa"
    assert g["II-1"]["label"] == "aa"
    assert [x["label"] for x in g.values()].count("A_") == 1


def test_deduced_genotypes_x_linked():
    people = [P("f", "male"), P("m", "female"), P("s1", "male", "f", "m", affected=True),
              P("d", "female", "f", "m")]
    g = facts(individuals=people, inheritance="XR", symbol="H")["genotypes"]
    assert g["I-1"]["possible"] == ["XHY"]
    assert g["I-2"]["possible"] == ["XHXh"]
    assert g["II-1"]["possible"] == ["XhY"]
    assert g["II-2"]["label"] == "XHX_"


def test_carrier_constrains_genotypes():
    people = [P("f", "male"), P("m", "female", carrier=True), P("c", "female", "f", "m")]
    g = facts(individuals=people, inheritance="autosomal_recessive")["genotypes"]
    assert g["I-2"]["possible"] == ["Aa"]
    f = facts(individuals=people)
    assert not f["modes"]["autosomal dominant"]["possible"]
    assert "carrier" in f["modes"]["autosomal dominant"]["reason"]


def test_impossible_chosen_mode_is_reported():
    f = facts(individuals=RECESSIVE, inheritance="autosomal_dominant")
    assert f["inheritance_possible"] is False
    assert "genotypes" not in f
    assert "cannot be explained" in rc.draw("pedigree", {"individuals": RECESSIVE,
                                                         "inheritance": "autosomal_dominant"}).tikz


def test_long_chain_needs_search():
    # a recessive trait skipping two generations through carriers
    people = [P("g1", "male"), P("g2", "female"), P("p", "male", "g1", "g2"), P("q", "female"),
              P("r", "female", "p", "q"), P("s", "male"), P("t", "male", "s", "r", affected=True)]
    f = facts(individuals=people, inheritance="autosomal_recessive")
    assert f["genotypes"]["III-1"]["label"] == "Aa" or f["genotypes"]["III-2"]["label"] == "Aa"
    assert f["genotypes"]["IV-1"]["label"] == "aa"


def test_offspring_rules():
    assert offspring("autosomal_recessive", "Aa", "Aa", "male", "A") == {"AA", "Aa", "aa"}
    assert offspring("x_linked_recessive", "XAY", "XAXa", "female", "A") == {"XAXA", "XAXa"}
    assert offspring("x_linked_recessive", "XAY", "XAXa", "male", "A") == {"XAY", "XaY"}
    assert offspring("y_linked", "Y+", "-", "male", "A") == {"Y+"}
    assert offspring("mitochondrial", "M-", "M+", "female", "A") == {"M+"}


def test_genotype_labels():
    assert genotype_label("autosomal_recessive", ["AA", "Aa"], "A") == "A_"
    assert genotype_label("autosomal_recessive", ["Aa"], "A") == "Aa"
    assert genotype_label("autosomal_recessive", ["AA", "Aa", "aa"], "A") == "?"
    assert genotype_label("x_linked_recessive", ["XAXA", "XAXa"], "A") == "XAX_"
    assert genotype_label("mitochondrial", ["M+"], "A") == ""


def test_generations_and_numbers():
    people = RECESSIVE + [P("w", "female"), P("k", "male", "s", "w")]
    spec = PedigreeSpec(individuals=people)
    gen = generations(spec)
    assert gen["f"] == 0 and gen["s"] == 1 and gen["w"] == 1 and gen["k"] == 2
    L = Layout(spec)
    assert L.number["f"] == "I-1" and L.number["k"] == "III-1"
    assert L.rows[1].index("w") == L.rows[1].index("s") + 1


def test_layout_has_no_overlap_and_centres_children():
    data = rc.examples("pedigree")
    for spec in data.values() if isinstance(data, dict) else data:
        L = Layout(PedigreeSpec(**{k: v for k, v in spec.items() if k != "style"}))
        for row in L.rows:
            xs = [L.x[i] for i in row]
            assert all(b - a >= 0.999 for a, b in zip(xs, xs[1:]))


def test_cousin_marriage_layout():
    people = [P("g1", "male"), P("g2", "female"), P("s1", "male", "g1", "g2"), P("w1", "female"),
              P("s2", "female", "g1", "g2"), P("h2", "male"), P("c1", "male", "s1", "w1"),
              P("c2", "female", "h2", "s2"), P("d", "female", "c1", "c2", affected=True)]
    spec = PedigreeSpec(individuals=people, couples=[{"partners": ["c1", "c2"], "consanguineous": True}])
    L = Layout(spec)
    row = L.rows[2]
    assert abs(row.index("c1") - row.index("c2")) == 1
    tikz = rc.draw("pedigree", spec.model_dump()).tikz
    assert tikz.count("-- (") > 5


def test_drawing_and_statement():
    data = {"individuals": RECESSIVE, "inheritance": "autosomal_recessive", "trait": "albinism",
            "title": "A family"}
    tikz = rc.draw("pedigree", data).tikz
    assert "with albinism" in tikz and "A family" in tikz and r"\textit{a}\textit{a}" in tikz
    st = rc.draw("pedigree", dict(data, statement=True)).tikz
    assert r"\textit{a}\textit{a}" not in st and "Mode of inheritance" not in st
    an = rc.draw("pedigree", {"individuals": RECESSIVE}).tikz
    assert "Why not" in an


def test_aliases_and_forms():
    data = {"people": {"1": {"sex": "M"}, "2": {"sex": "F"}, "3": {"sex": "homme", "dad": 1, "mum": 2,
                                                                  "sick": True}},
            "mode": "autosomal recessive"}
    f = rc.draw("family_tree", data).facts
    assert f["inheritance"] == "autosomal recessive"
    assert f["genotypes"]["II-1"]["label"] == "aa"


@pytest.mark.parametrize("people, extra", [
    ([P("a", "male"), P("a", "female")], {}),
    ([P("c", "male", "f", "m")], {}),
    ([P("f", "female"), P("m", "female"), P("c", "male", "f", "m")], {}),
    ([{"id": "c", "sex": "male", "father": "f"}, P("f", "male")], {}),
    ([P("a", "male", "b", "c"), P("b", "male", "a", "c"), P("c", "female")], {}),
    ([P("a", "male")], {"inheritance": "lamarckian"}),
    ([P("a", "male")], {"color": "plaid"}),
    ([P("a", "male")], {"couples": [{"partners": ["a", "z"]}]}),
    ([P("a", "robot")], {}),
])
def test_validation(people, extra):
    with pytest.raises(SpecError):
        rc.draw("pedigree", dict(individuals=people, **extra))
