import json

import pytest

import rockcompass as rc
from rockcompass.cli import main
from rockcompass.render.escape import safe_text, strip_dollars

from .conftest import needs_external_svg, needs_latex

SIGN = {
    "x_values": ["-\\infty", "2", "+\\infty"],
    "lines": [{"label": "x-2", "contents": ["-", "+"], "separators": ["", "z", ""]}],
}


def test_list_tools():
    assert rc.list_tools() == ["ac_circuit", "acid_base_diagram", "age_pyramid", "beam", "building_plan", "building_section", "charged_particle", "chart", "chemistry", "circuit", "climate_chart", "cross_section", "dipole_characteristic", "distribution_board", "electric_field", "electrical_plan", "electrochemical_cell", "energy_profile", "foundation_section", "geometry2d", "geometry3d", "grain_size", "graph", "induction", "karnaugh_map", "lab_apparatus", "laplace_force", "logic_diagram", "magnetic_field", "mechanical_drawing", "mechanics", "optics", "oscilloscope", "pedigree", "plot", "project_schedule", "punnett_square", "reaction_kinetics", "reinforced_concrete", "rose_diagram", "school_map", "sheet_metal", "sign", "steel_frame", "steel_profile", "stereochemistry", "stereonet", "stratigraphic_log", "table", "ternary", "timeline", "timing_diagram", "titration", "transient", "truth_table", "variation", "wiring_diagram"]


def test_aliases_reach_the_same_tool():
    assert rc.get_tool("sign_table") is rc.get_tool("sign")
    assert rc.get_tool("Electrical-Circuit") is rc.get_tool("circuit")


def test_unknown_tool():
    with pytest.raises(rc.ToolNotFoundError, match="Available tools"):
        rc.draw("nope", {})


def test_spec_accepts_dict_json_and_model():
    from_dict = rc.draw("sign", SIGN)
    from_json = rc.draw("sign", json.dumps(SIGN))
    from_model = rc.draw("sign", from_dict.spec)
    assert from_dict.tikz == from_json.tikz == from_model.tikz


def test_unknown_field_is_rejected():
    with pytest.raises(rc.SpecError, match="colour"):
        rc.draw("sign", {**SIGN, "colour": "red"})


def test_sign_facts():
    facts = rc.draw("sign", SIGN).facts
    assert facts["zeros"] == ["2"]
    assert facts["positive_on"] == ["(2, +\\infty)"]
    assert facts["negative_on"] == ["(-\\infty, 2)"]


def test_sign_dimensions_are_checked():
    bad = {"x_values": ["0", "1", "2"], "lines": [{"label": "x", "contents": ["+"], "separators": ["", ""]}]}
    with pytest.raises(rc.SpecError) as error:
        rc.draw("sign", bad)
    assert "separators" in str(error.value) and "signs" in str(error.value)


def test_graph_rejects_unknown_vertex():
    spec = {"nodes": [{"id": "a", "label": "a", "x": 0, "y": 0}], "edges": [{"source": "a", "target": "b"}]}
    with pytest.raises(rc.SpecError, match="'b' is not the id of a vertex"):
        rc.draw("graph", spec)


def test_graph_facts():
    facts = rc.draw("graph", rc.examples("graph")["weighted_digraph"]).facts
    assert facts["vertices"] == 8 and facts["edges"] == 12
    assert facts["total_weight"] == 37


def test_circuit_rejects_unknown_node():
    spec = {
        "nodes": [{"id": "A", "coords": [0, 0]}, {"id": "B", "coords": [2, 0]}],
        "branches": [{"from_node": "A", "to_node": "C", "component": "resistor"}],
    }
    with pytest.raises(rc.SpecError, match="'C' is not a node"):
        rc.draw("circuit", spec)


def test_circuit_receiver_convention():
    spec = {
        "nodes": [{"id": "A", "coords": [0, 0]}, {"id": "B", "coords": [2, 0]}],
        "branches": [
            {"from_node": "A", "to_node": "B", "component": "resistor", "voltage": {"label": "u"}},
            {"from_node": "B", "to_node": "A", "component": "battery", "voltage": {"label": "E"}},
        ],
    }
    tikz = rc.draw("circuit", spec).tikz
    assert "R, v<={$u$}" in tikz
    assert "battery2, invert, v={$E$}" in tikz


def test_circuit_loops():
    facts = rc.draw("circuit", rc.examples("circuit")["parallel_motor"]).facts
    assert facts["independent_loops"] == 2


def test_variation_repairs_short_separators():
    spec = rc.examples("variation")["rational_asymptote"]
    spec["lines"][0]["separators"] = ["0", "d", "0"]
    figure = rc.draw("variation", spec)
    assert "\\tkzTabLine{,+,z,-,d,-,z,+,}" in figure.tikz


def test_variation_checks_extrema():
    spec = rc.examples("variation")["rational_asymptote"]
    spec["lines"][1]["points"][1]["type"] = "min"
    with pytest.raises(rc.SpecError, match="'min'"):
        rc.draw("variation", spec)


def test_variation_facts():
    facts = rc.draw("variation", rc.examples("variation")["rational_asymptote"]).facts
    assert facts["vertical_asymptotes"] == ["2"]
    assert {e["type"] for e in facts["extrema"]} == {"local minimum", "local maximum"}


def test_variation_without_derivative_infers_arrows():
    tikz = rc.draw("variation", rc.examples("variation")["square_without_derivative"]).tikz
    assert "\\tkzTabVar{+/{$9$},-/{$0$},+/{$9$}}" in tikz


def test_table_escapes_text_and_guards_brackets():
    spec = {"rows": [{"type": "header", "cells": ["A & B", "50%"]}, {"cells": ["[0, 25)", "$x_1$"]}]}
    tikz = rc.draw("table", spec).tikz
    assert "A \\& B" in tikz and "50\\%" in tikz
    assert "{}[0, 25)" in tikz and "$x_1$" in tikz


def test_safe_text():
    assert safe_text("x ≥ 2 & 50% α") == "x \\ensuremath{\\geq} 2 \\& 50\\% \\ensuremath{\\alpha}"
    assert safe_text("Α-Ω") == "A-\\ensuremath{\\Omega}"          # a Greek capital alpha is drawn like a Latin A
    assert safe_text("a" * 200, max_length=10) == "aaaaaaa\\ldots{}"
    assert strip_dollars("$x$") == "x"


def test_save_rejects_unknown_extension(tmp_path):
    with pytest.raises(ValueError):
        rc.draw("sign", SIGN).save(tmp_path / "figure.bmp")


def test_save_tikz_and_tex_without_latex(tmp_path):
    figure = rc.draw("sign", SIGN)
    assert figure.save(tmp_path / "f.tikz").read_text().startswith("\\begin{tikzpicture}")
    assert "\\documentclass" in figure.save(tmp_path / "f.tex").read_text()


@needs_latex
def test_save_png_and_pdf(tmp_path):
    figure = rc.draw("sign", SIGN)
    assert figure.save(tmp_path / "f.pdf").read_bytes().startswith(b"%PDF")
    assert figure.save(tmp_path / "f.png", dpi=120).read_bytes().startswith(b"\x89PNG")


@needs_latex
def test_save_svg(tmp_path):
    text = rc.draw("sign", SIGN).save(tmp_path / "f.svg").read_text()
    assert "<svg" in text and "<path" in text


@needs_external_svg
def test_svg_with_an_external_converter():
    assert "<svg" in rc.draw("sign", SIGN).svg(converter="external")


@needs_latex
def test_svg_unknown_converter():
    with pytest.raises(rc.RockCompassError):
        rc.draw("sign", SIGN).svg(converter="inkscape")


@needs_latex
def test_compile_error_reports_the_log():
    from rockcompass.render import compile_pdf

    with pytest.raises(rc.CompileError) as error:
        compile_pdf("\\undefinedcommand")
    assert "Undefined control sequence" in str(error.value)


def test_cli_list_and_example(capsys):
    assert main(["list"]) == 0
    assert "variation" in capsys.readouterr().out
    assert main(["example", "graph", "directed_cycle"]) == 0
    assert json.loads(capsys.readouterr().out)["nodes"][0]["id"] == "A"


def test_cli_validate_reports_errors(tmp_path, capsys):
    spec = tmp_path / "bad.json"
    spec.write_text(json.dumps({"x_values": ["0"], "lines": []}))
    assert main(["validate", "sign", str(spec)]) == 1
    assert "Invalid specification" in capsys.readouterr().err


def test_cli_tikz(tmp_path, capsys):
    spec = tmp_path / "s.json"
    spec.write_text(json.dumps(SIGN))
    assert main(["tikz", "sign", str(spec)]) == 0
    assert "\\tkzTabInit" in capsys.readouterr().out
