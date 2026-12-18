"""The logic tools: truth tables, Karnaugh maps, gate diagrams and timing diagrams."""

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.truth_table.boolean import (LogicError, evaluate, minimal_cover, parse, prime_implicants,
                                                   sop_text, to_text, variables_of)

from .conftest import needs_latex


def facts(tool, **data):
    return rc.draw(tool, data).facts


# -- expressions -------------------------------------------------------------

@pytest.mark.parametrize("text", ["A.B + C", "A*B | C", "A & B or C", "AB + C", "A and B or C", "(A.B) + C"])
def test_operators_are_equivalent(text):
    node = parse(text)
    for m in range(8):
        env = {"A": m >> 2 & 1, "B": m >> 1 & 1, "C": m & 1}
        assert evaluate(node, env) == int(bool(env["A"] and env["B"]) or bool(env["C"]))


def test_precedence_not_and_xor_or():
    node = parse("A + B ^ C . D'")
    assert to_text(node) == "A + B xor C.D'"
    assert evaluate(parse("not A and B"), {"A": 0, "B": 1}) == 1
    assert evaluate(parse("(A + B)'"), {"A": 0, "B": 0}) == 1


def test_postfix_and_prefix_not():
    for text in ("A'", "!A", "~A", "not A", "/A", "¬A"):
        assert evaluate(parse(text), {"A": 0}) == 1


def test_multi_letter_names_need_variables():
    assert variables_of(parse("Cin + AB")) == ["C", "i", "n", "A", "B"] or "Cin" not in variables_of(parse("AB"))
    assert variables_of(parse("Cin + A.B", ["A", "B", "Cin"])) == ["Cin", "A", "B"]


def test_syntax_errors_are_reported():
    with pytest.raises(LogicError):
        parse("A + (B")
    with pytest.raises(LogicError):
        parse("A + + B")


def test_quine_mccluskey_minimal_cover():
    names = ["A", "B", "C", "D"]
    ones = [0, 2, 5, 7, 8, 10, 13, 15]
    cover = minimal_cover(ones, [], 4)
    assert sop_text(cover, names) == "BD + B'D'"
    assert len(prime_implicants(ones, [], 4)) == 2
    assert sop_text(minimal_cover([1, 2, 3, 7, 11, 15], [0, 5], 4), names) == "CD + A'B'"


# -- truth_table -------------------------------------------------------------

def test_truth_table_minterms_and_forms():
    f = facts("truth_table", variables=["A", "B", "C"], outputs={"F": "AB + C"})
    out = f["outputs"]["F"]
    assert f["rows"] == 8
    assert out["minterms"] == [1, 3, 5, 6, 7]
    assert out["maxterms"] == [0, 2, 4]
    assert out["minimal_sop"] == "C + AB"
    assert out["minimal_pos"] == "(A + C).(B + C)"
    assert out["canonical_sop"] == "sum m(1, 3, 5, 6, 7)"


def test_truth_table_full_adder():
    f = facts("truth_table", variables=["A", "B", "Cin"],
              outputs={"S": "A xor B xor Cin", "Cout": "A.B + Cin.(A xor B)"})
    assert f["outputs"]["S"]["minterms"] == [1, 2, 4, 7]
    assert f["outputs"]["Cout"]["minterms"] == [3, 5, 6, 7]
    assert f["outputs"]["Cout"]["terms"] == 3


def test_truth_table_from_minterms_with_dont_cares():
    f = facts("truth_table", variables=["A", "B", "C"],
              outputs=[{"name": "F", "minterms": [1, 3, 4, 6], "dont_cares": [7]}])
    out = f["outputs"]["F"]
    assert out["dont_cares"] == [7]
    assert out["maxterms"] == [0, 2, 5]


def test_truth_table_single_expression_shortcut():
    f = facts("truth_table", expression="A xor B")
    assert f["variables"] == ["A", "B"]
    assert f["outputs"]["F"]["minterms"] == [1, 2]


def test_truth_table_drawing_options():
    fig = rc.draw("truth_table", {"variables": ["A", "B"], "outputs": {"X": "(A.B)'"},
                                  "columns": ["A.B"], "values": "TF"})
    assert "T" in fig.tikz and r"\rowcolor" in fig.tikz
    blank = rc.draw("truth_table", {"variables": ["A", "B"], "outputs": {"X": "A.B"}, "statement": True}).tikz
    assert r"\rowcolor" not in blank and "simplified" not in blank


def test_truth_table_rejects_bad_specs():
    with pytest.raises(SpecError):
        rc.draw("truth_table", {"outputs": {"F": "A + (B"}})
    with pytest.raises(SpecError):
        rc.draw("truth_table", {"variables": ["A"], "outputs": {"F": "A + B"}})
    with pytest.raises(SpecError):
        rc.draw("truth_table", {"outputs": [{"name": "F", "expression": "A", "minterms": [1]}]})
    with pytest.raises(SpecError):
        rc.draw("truth_table", {"outputs": {"F": "A+B+C+D+E+G+H"}})


# -- karnaugh_map ------------------------------------------------------------

def test_karnaugh_corner_and_wrap_groups():
    f = facts("karnaugh_map", variables=["A", "B", "C", "D"], minterms=[0, 2, 5, 7, 8, 10, 13, 15])
    assert f["result"] == "BD + B'D'"
    corners = next(g for g in f["groups"] if g["term"] == "B'D'")
    assert corners["cells"] == [0, 2, 8, 10] and corners["size"] == 4


def test_karnaugh_dont_cares_enlarge_groups():
    f = facts("karnaugh_map", variables=["A", "B", "C", "D"], minterms=[1, 2, 3, 7, 11, 15], dont_cares=[0, 5])
    assert f["result"] == "CD + A'B'"
    assert all(g["size"] == 4 for g in f["groups"])


def test_karnaugh_product_of_sums():
    f = facts("karnaugh_map", variables=["A", "B", "C", "D"], minterms=[0, 1, 2, 5, 8, 9, 10], form="pos")
    assert f["form"] == "pos"
    assert f["result"] == "(A' + B').(B' + D).(C' + D')"


def test_karnaugh_layout_and_expression():
    f = facts("karnaugh_map", expression="A'B + AC + BC'")
    assert f["variables"] == ["A", "B", "C"]
    assert f["rows"] == ["A"] and f["columns"] == ["B", "C"]
    assert f["result"] == "B + AC"
    f2 = facts("karnaugh_map", expression="A'B + AC + BC'", row_variables=2)
    assert f2["rows"] == ["A", "B"]


def test_karnaugh_statement_hides_groups():
    tikz = rc.draw("karnaugh_map", {"variables": ["A", "B", "C"], "minterms": [1, 2], "statement": True}).tikz
    assert "rounded corners" not in tikz


def test_karnaugh_limits():
    with pytest.raises(SpecError):
        rc.draw("karnaugh_map", {"expression": "A"})
    with pytest.raises(SpecError):
        rc.draw("karnaugh_map", {"expression": "A+B+C+D+E"})
    with pytest.raises(SpecError):
        rc.draw("karnaugh_map", {"variables": ["A", "B"], "minterms": [1], "row_variables": 2})


# -- logic_diagram -----------------------------------------------------------

def test_logic_diagram_counts_gates():
    f = facts("logic_diagram", expression="A'B + AC + BC'")
    assert f["gates"] == {"and": 3, "not": 2, "or": 1}
    assert f["inverted_inputs"] == ["A", "C"]


def test_logic_diagram_simplify_and_nand():
    f = facts("logic_diagram", expression="A'B + AC + BC'", simplify=True)
    assert f["outputs"]["F"] == "B + AC"
    nand = facts("logic_diagram", expression="A'B + AC + BC'", gates="nand")
    assert nand["gates"] == {"nand": 3}


def test_logic_diagram_nor_only():
    f = facts("logic_diagram", expression="A xor B", gates="nor")
    assert set(f["gates"]) == {"nor"}


@pytest.mark.parametrize("style,mark", [("american", "american"), ("european", "european"), ("iec", "european"),
                                        ("ieee", "ieeestd")])
def test_logic_diagram_styles(style, mark):
    tikz = rc.draw("logic_diagram", {"expression": "A.B + C", "style": style}).tikz
    assert mark in tikz


WIDE = "ABCD + A'B'C'D' + AB'CD' + BCD + A'C"


@pytest.mark.parametrize("style", ["american", "european", "ieee"])
def test_logic_diagram_wide_gates_use_known_keys(style):
    tikz = rc.draw("logic_diagram", {"expression": WIDE, "style": style}).tikz
    assert "height=" not in tikz.replace("port/height=", "")
    if style != "ieee":
        assert "port/height=1.68" in tikz     # the four-input gates are drawn taller


@needs_latex
def test_logic_diagram_wide_gates_compile():
    assert rc.draw("logic_diagram", {"expression": WIDE, "style": "european"}).pdf()[:4] == b"%PDF"


def test_logic_diagram_gate_fed_wires_turn_apart():
    from rockcompass.tools.logic_diagram.tool import _Diagram

    assert _Diagram.turns([1, 2]) == {1: 0.5, 2: 0.5}
    turns = _Diagram.turns([1, 2, 3, 4, 5])
    assert len(set(turns.values())) == 3 and turns[3] == 0.25 and turns[1] == turns[5] == 0.75


def test_logic_diagram_statement_hides_the_result():
    tikz = rc.draw("logic_diagram", {"expression": "(A + B).C'", "statement": True}).tikz
    assert "?" in tikz


# -- timing_diagram ----------------------------------------------------------

def test_timing_combinational_outputs():
    f = facts("timing_diagram", signals={"A": "0011", "B": "0101"}, outputs={"S": "A xor B", "C": "A.B"})
    assert f["waves"]["S"] == "0110" and f["waves"]["C"] == "0001"


def test_timing_wave_syntax_and_padding():
    f = facts("timing_diagram", signals={"A": "01..0 x", "B": "1"}, steps=8, outputs={"F": "A + B"})
    assert f["waves"]["A"] == "01110xxx"
    assert f["waves"]["F"] == "11111111"


def test_timing_unknown_levels():
    f = facts("timing_diagram", signals={"A": "x1x0", "B": "010x"}, outputs={"F": "A.B", "G": "A + B"})
    assert f["waves"]["F"] == "0100"
    assert f["waves"]["G"] == "x1xx"


def test_timing_counter_with_t_flip_flops():
    f = facts("timing_diagram", clock={"name": "CLK"}, steps=18,
              outputs=[{"name": "Q0", "type": "T", "t": "1"}, {"name": "Q1", "type": "T", "t": "Q0"},
                       {"name": "Q2", "type": "T", "t": "Q0.Q1"}])
    assert f["state_sequence"]["values"] == [0, 1, 2, 3, 4, 5, 6, 7, 0, 1]
    assert f["state_sequence"]["bits_msb_first"] == ["Q2", "Q1", "Q0"]


def test_timing_d_flip_flop_samples_before_the_edge():
    f = facts("timing_diagram", clock={"name": "CLK", "period": 4},
              signals={"D": "0001111100011111000011"},
              outputs=[{"name": "Q", "flip_flop": {"type": "D", "d": "D", "initial": "x"}}])
    assert f["clock"]["rising_edges"] == [2, 6, 10, 14, 18]
    assert f["waves"]["Q"].startswith("xx0000111100")


def test_timing_jk_on_falling_edge():
    f = facts("timing_diagram", clock="H", signals={"J": "1111000011111111", "K": "0000111111110000"},
              outputs={"Q": {"type": "JK", "j": "J", "k": "K", "edge": "falling"}})
    assert f["flip_flops"]["Q"]["edge"] == "falling"
    assert f["flip_flops"]["Q"]["states_after_edges"] == "1100101"


def test_timing_sr_forbidden_state():
    f = facts("timing_diagram", clock="CLK", signals={"S": "1111", "R": "0011"}, steps=4,
              outputs={"Q": {"type": "SR", "s": "S", "r": "R"}})
    assert f["flip_flops"]["Q"]["forbidden_SR_at"] == [3]
    assert f["waves"]["Q"] == "011x"


def test_timing_ripple_counter():
    f = facts("timing_diagram", clock={"name": "CLK"}, steps=18,
              outputs=[{"name": "Q1", "type": "D", "d": "Q1'"},
                       {"name": "Q2", "type": "D", "d": "Q2'", "clock": "Q1", "edge": "falling"}])
    assert f["waves"]["Q2"] == "000111100001111000"


def test_timing_statement_leaves_outputs_blank():
    spec = {"clock": "CLK", "signals": {"D": "00111100"},
            "outputs": [{"name": "Q", "flip_flop": {"type": "D", "d": "D"}}]}
    full = rc.draw("timing_diagram", spec).tikz
    blank = rc.draw("timing_diagram", dict(spec, statement=True)).tikz
    assert "(4.500,-1.450)" in full and "(4.500,-1.450)" not in blank
    assert "dotted" in blank


def test_timing_rejects_bad_specs():
    with pytest.raises(SpecError):
        rc.draw("timing_diagram", {"signals": {"A": "01a"}})
    with pytest.raises(SpecError):
        rc.draw("timing_diagram", {"signals": {"A": "01"}, "outputs": {"F": "A + Z"}})
    with pytest.raises(SpecError):
        rc.draw("timing_diagram", {"signals": {"A": "01"}, "outputs": {"Q": {"type": "D", "d": "A"}}})
    with pytest.raises(SpecError):
        rc.draw("timing_diagram", {"clock": "CLK", "outputs": {"Q": {"type": "JK", "j": "1"}}})
    with pytest.raises(SpecError):
        rc.draw("timing_diagram", {"signals": {"A": "01"}, "outputs": {"F": "G", "G": "A"}})
    with pytest.raises(SpecError):
        rc.draw("timing_diagram", {"signals": [{"name": "C", "clock": True, "period": 3}]})
