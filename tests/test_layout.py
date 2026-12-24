"""Print layout: print_width and font_size (issue #2)."""

import json
import warnings

import pytest

import rockcompass as rc
from rockcompass.cli import main
from rockcompass.layout import (
    Layout,
    char_boxes,
    latex_font,
    length_mm,
    new_crossings,
    new_overlaps,
    overlap_pairs,
    pdf_width_mm,
    resolve,
    split_spec,
)
from rockcompass.render.preamble import PREAMBLE, build_document

from .conftest import needs_latex

try:
    import typst  # noqa: F401

    HAS_TYPST = True
except ImportError:  # pragma: no cover
    HAS_TYPST = False

needs_typst = pytest.mark.skipif(not HAS_TYPST, reason="typst is not installed")

SIGN = rc.examples("sign")["rational_function"]


# -- settings --------------------------------------------------------------------------

@pytest.mark.parametrize("text, mm", [("80mm", 80.0), ("8 cm", 80.0), ("3.15in", 80.01), (80, 80.0),
                                      ("226.8bp", 80.01), ("227.6pt", 80.0)])
def test_lengths(text, mm):
    assert length_mm(text) == pytest.approx(mm, abs=0.02)


def test_layout_validates_and_converts():
    layout = Layout(print_width="8cm", font_size="9pt")
    assert layout.print_width == pytest.approx(80.0)
    assert layout.font_size == pytest.approx(9.0)
    with pytest.raises(ValueError):
        Layout(font_size=40)
    with pytest.raises(ValueError):
        Layout(print_width="wide")
    with pytest.raises(ValueError):
        Layout(margin="1mm")


def test_split_spec_takes_the_layout_out():
    rest, layout = split_spec({**SIGN, "layout": {"print_width": "80mm"}})
    assert "layout" not in rest and layout.print_width == 80.0
    rest, layout = split_spec(json.dumps({**SIGN, "layout": {"font_size": 9}}))
    assert rest == SIGN and layout.font_size == 9.0
    assert split_spec(SIGN) == (SIGN, None)
    with pytest.raises(rc.SpecError):
        split_spec({**SIGN, "layout": "80mm"})
    with pytest.raises(rc.SpecError):
        split_spec({**SIGN, "layout": {"print_width": "eighty"}})


def test_call_wins_over_spec_which_wins_over_profile():
    call = Layout(font_size=9)
    spec = Layout(font_size=11, print_width=100)
    profile = Layout(font_size=12, print_width=140, fit="exact")
    chosen = resolve(call, spec, profile)
    assert (chosen.font_size, chosen.print_width, chosen.fit) == (9, 100, "exact")
    assert resolve(None, None, None) is None
    assert resolve(Layout(), None, None) is None


def test_profile_file(tmp_path):
    path = tmp_path / "book.json"
    path.write_text(json.dumps({"layout": {"print_width": "120mm", "font_size": 9.5}}))
    assert Layout.load(path).font_size == 9.5
    assert Layout.from_any(str(path)).print_width == 120
    with pytest.raises(rc.SpecError):
        Layout.load(tmp_path / "missing.json")


def test_every_schema_offers_the_layout():
    for name in rc.list_tools():
        properties = rc.schema(name)["properties"]
        assert set(properties["layout"]["properties"]) == {"print_width", "font_size", "fit", "allow_overlap"}
    assert rc.validate("sign", {**SIGN, "layout": {"print_width": 80}})


# -- what does not change ---------------------------------------------------------------

def test_no_layout_no_change():
    figure = rc.draw("sign", SIGN)
    assert figure.latex() == build_document(figure.tikz)
    assert figure.layout is None and "layout" not in figure.facts
    # a font size alone needs no compilation
    figure = rc.draw("sign", SIGN, font_size=10)
    assert figure.latex() == build_document(figure.tikz)


def test_font_size_rewrites_every_size():
    text = latex_font(9)
    assert "\\@setfontsize\\normalsize{9}{10.8}" in text
    assert "\\@setfontsize\\footnotesize{7.2}{8.55}" in text
    document = rc.draw("sign", SIGN, font_size=9).latex()
    assert document.startswith(PREAMBLE) and "\\@setfontsize\\small{8.1}{9.9}" in document


def test_tikz_file_lists_the_preamble_lines(tmp_path):
    figure = rc.draw("sign", SIGN, font_size=11)
    path = figure.save(tmp_path / "sign.tikz")
    head = path.read_text().splitlines()
    assert head[0].startswith("% RockCompass print layout") and "normalsize{11}" in "\n".join(head[:13])


# -- fitting with LaTeX -----------------------------------------------------------------

@needs_latex
def test_fits_the_width_and_keeps_the_text():
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        figure = rc.draw("sign", SIGN, print_width="80mm", font_size=9)
    assert pdf_width_mm(figure.pdf()) == pytest.approx(80, abs=0.25)
    facts = figure.facts["layout"]
    assert facts["strategy"] == "scale" and 0.3 < facts["scale"] < 1 and facts["overlaps"] == 0
    # text keeps its size: the characters are as tall as at the natural width
    natural = rc.draw("sign", SIGN, font_size=9)
    heights = sorted(t - b for _, b, _, t in char_boxes(natural.pdf()))
    fitted = sorted(t - b for _, b, _, t in char_boxes(figure.pdf()))
    assert fitted == pytest.approx(heights, abs=0.05)


@needs_latex
def test_layout_in_the_spec_and_on_save(tmp_path):
    figure = rc.draw("sign", {**SIGN, "layout": {"print_width": 70}})
    assert pdf_width_mm(figure.pdf()) == pytest.approx(70, abs=0.25)
    path = rc.draw("sign", SIGN).save(tmp_path / "s.pdf", print_width="75mm")
    assert pdf_width_mm(path.read_bytes()) == pytest.approx(75, abs=0.25)


@needs_latex
def test_shrink_keeps_a_narrow_figure_and_exact_enlarges_it():
    natural = pdf_width_mm(rc.draw("sign", SIGN).pdf())
    kept = rc.draw("sign", SIGN, print_width=natural + 40)
    assert pdf_width_mm(kept.pdf()) == pytest.approx(natural, abs=0.1)
    grown = rc.draw("sign", SIGN, layout={"print_width": natural + 40, "fit": "exact"})
    assert pdf_width_mm(grown.pdf()) == pytest.approx(natural + 40, abs=0.25)


@needs_latex
def test_a_chart_is_laid_out_again_at_the_width():
    spec = rc.examples("chart")["boxplots"]
    figure = rc.draw("chart", spec, print_width="80mm")
    facts = figure.facts["layout"]
    assert facts["strategy"] == "width" and facts["tool_width_cm"] < spec.get("config", {}).get("width", 11)
    assert pdf_width_mm(figure.pdf()) == pytest.approx(80, abs=0.5)


@needs_latex
def test_a_technical_drawing_keeps_a_standard_scale():
    spec = rc.examples("steel_frame")[rc.get_tool("steel_frame").example_names()[0]]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        figure = rc.draw("steel_frame", spec, print_width="150mm")
    scale = figure.facts["layout"]["drawing_scale"]
    num, den = scale.split(":")
    assert f"Scale {num}/{den}" in figure.tikz


@needs_latex
def test_labels_are_not_pushed_onto_each_other():
    spec = rc.examples("timeline")[rc.get_tool("timeline").example_names()[0]]
    with pytest.warns(rc.RockCompassWarning, match="overlap"):
        figure = rc.draw("timeline", spec, print_width="80mm", font_size=9)
    facts = figure.facts["layout"]
    assert facts["min_width_mm"] > 80 and facts["overlaps"] == 0
    forced = rc.draw("timeline", spec, print_width="80mm", font_size=9, layout={"allow_overlap": True})
    assert forced.facts["layout"]["overlaps"] > 0
    assert new_overlaps(rc.draw("timeline", spec, font_size=9).pdf(), forced.pdf()) > 0


@needs_latex
def test_a_table_only_takes_the_font_size():
    spec = rc.examples("truth_table")[rc.get_tool("truth_table").example_names()[0]]
    with pytest.warns(rc.RockCompassWarning, match="set by its text"):
        figure = rc.draw("truth_table", spec, print_width="40mm")
    assert figure.facts["layout"]["strategy"] == "text"


def test_overlap_pairs():
    assert overlap_pairs([(0, 0, 1, 1), (2.5, 0, 3.5, 1)]) == 0
    assert overlap_pairs([(0, 0, 1, 1), (2.0, 0, 3.0, 1)]) == 1   # 1 bp apart: touching
    assert overlap_pairs([(0, 0, 1, 1), (0.5, 0, 1.5, 1), (0.6, 0, 1.6, 1)]) == 3


@needs_latex
def test_cli_print_width(tmp_path, capsys):
    out = tmp_path / "sign.pdf"
    assert main(["draw", "sign", json.dumps(SIGN), "-o", str(out), "--print-width", "80mm",
                 "--font-size", "9", "--facts"]) == 0
    facts = json.loads(capsys.readouterr().out)
    assert facts["layout"]["font_size_pt"] == 9
    assert pdf_width_mm(out.read_bytes()) == pytest.approx(80, abs=0.25)
    profile = tmp_path / "book.json"
    profile.write_text(json.dumps({"print_width": "70mm"}))
    assert main(["draw", "sign", json.dumps(SIGN), "-o", str(out), "--layout", str(profile)]) == 0
    assert pdf_width_mm(out.read_bytes()) == pytest.approx(70, abs=0.25)


# -- fitting with Typst -------------------------------------------------------------------

@needs_typst
def test_typst_fits_the_width():
    figure = rc.draw("sign", SIGN, engine="typst", print_width="80mm", font_size=9)
    assert figure.uses_typst
    assert pdf_width_mm(figure.pdf()) == pytest.approx(80, abs=0.25)
    assert "\"RC Roman 9\", size: 8.9664pt" in figure.typ()  # 9 TeX pt, in Typst points


@needs_typst
def test_typst_default_document_is_unchanged():
    figure = rc.draw("stereonet", rc.examples("stereonet")[rc.get_tool("stereonet").example_names()[0]],
                     engine="typst")
    assert figure.typ() == figure.scene.typst()


@needs_latex
def test_a_drawing_puts_its_views_under_each_other_when_narrow():
    spec = rc.examples("reinforced_concrete")[rc.get_tool("reinforced_concrete").example_names()[0]]
    figure = rc.draw("reinforced_concrete", spec, print_width="80mm", font_size=9)
    facts = figure.facts["layout"]
    assert facts.get("stacked_views") is True
    assert facts["width_mm"] <= 80.5


@needs_latex
def test_a_log_fits_its_curves_too():
    spec = rc.examples("stratigraphic_log")[rc.get_tool("stratigraphic_log").example_names()[0]]
    natural = rc.draw("stratigraphic_log", spec, font_size=9)
    with pytest.warns(rc.RockCompassWarning, match="overlap|narrower"):
        narrow = rc.draw("stratigraphic_log", spec, print_width="80mm", font_size=9)
    assert narrow.facts["layout"]["width_mm"] < 0.65 * pdf_width_mm(natural.pdf())
    assert new_overlaps(natural.pdf(), narrow.pdf()) == 0


@needs_latex
def test_a_png_laid_out_to_a_width_is_that_wide():
    import io

    from PIL import Image

    spec = rc.examples("beam")[rc.get_tool("beam").example_names()[0]]
    figure = rc.draw("beam", spec, print_width="80mm", font_size=9)
    width_px = Image.open(io.BytesIO(figure.png(dpi=300))).size[0]
    assert abs(width_px / 300 * 25.4 - 80) < 0.3


@needs_typst
def test_typst_math_letters_are_seen_by_the_overlap_check():
    from rockcompass.layout import _chars

    spec = rc.examples("optics")[rc.get_tool("optics").example_names()[0]]
    text, boxes = _chars(rc.draw("optics", spec, engine="typst").pdf())
    assert "\U0001d43f" in text and len(text) == len(boxes)   # the math italic L of the lens names


@pytest.mark.parametrize("engine", [pytest.param("latex", marks=needs_latex), pytest.param("typst", marks=needs_typst)])
def test_moment_and_reaction_of_a_fixed_beam_stay_apart_at_80_mm(engine):
    spec = rc.examples("beam")["fixed_both_ends_comma"]
    figure = rc.draw("beam", spec, engine=engine, print_width="80mm", font_size=9)
    natural = rc.draw("beam", spec, engine=engine, font_size=9)
    assert figure.facts["layout"]["width_mm"] == pytest.approx(80, abs=0.3)
    assert figure.facts["layout"]["overlaps"] == 0
    assert figure.facts["layout"]["crossed_labels"] == new_crossings(natural.pdf(), figure.pdf()) == 0


@needs_typst
def test_a_line_through_a_label_is_reported():
    from rockcompass.scene import Scene

    def picture(height):
        scene = Scene()
        scene.node((1, 0), "$M_B = 12$", "anchor=center")
        scene.draw([(0, height), (2, height)], "thick")
        return scene

    def pdf(height):
        from rockcompass.render.typst import compile_typst

        return compile_typst(picture(height).typst(), "pdf")

    assert new_crossings(pdf(0.8), pdf(0.0)) == 1     # the line went through the label
    assert new_crossings(pdf(0.8), pdf(0.9)) == 0
    assert new_crossings(pdf(0.0), pdf(0.0)) == 0     # it was already there: nothing new
    assert new_overlaps(pdf(0.8), pdf(0.0)) == 0      # no text touches another text


@needs_typst
@pytest.mark.filterwarnings("ignore::rockcompass.errors.RockCompassWarning")
@pytest.mark.parametrize("tool", rc.list_tools())
def test_every_tool_draws_at_a_print_width(tool):
    examples = rc.examples(tool)
    widest = max(examples, key=lambda name: len(str(examples[name])))
    figure = rc.draw(tool, examples[widest], engine="typst", print_width="80mm", font_size=9)
    assert figure.pdf().startswith(b"%PDF")
