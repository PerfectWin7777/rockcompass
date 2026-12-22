"""Arabic labels: kept, laid out right to left, drawn by LuaLaTeX or Typst."""

import shutil
import subprocess

import pytest

import rockcompass as rc
from rockcompass.render.escape import has_arabic, safe_math, safe_mixed, safe_text, starts_right_to_left

try:
    import typst  # noqa: F401

    HAS_TYPST = True
except ImportError:  # pragma: no cover
    HAS_TYPST = False

needs_typst = pytest.mark.skipif(not HAS_TYPST, reason="typst is not installed")
# LuaLaTeX draws Arabic with fontspec (through luaotfload) and babel's bidi: an installation
# that has the program but not these packages cannot, and says so in its log
HAS_LUALATEX = bool(shutil.which("lualatex")) and all(
    subprocess.run(["kpsewhich", name], capture_output=True, text=True).stdout.strip()
    for name in ("fontspec.sty", "luaotfload.sty", "babel.sty")
) if shutil.which("kpsewhich") else False
needs_lualatex = pytest.mark.skipif(not HAS_LUALATEX, reason="LuaLaTeX with fontspec and babel is not installed")

TITLE = "مساحة بين منحنيين"
FUNCTION = "الدالة"


def plot_spec():
    spec = rc.examples("plot")["area_between_curves"] if "area_between_curves" in rc.examples("plot") else \
        rc.examples("plot")[rc.get_tool("plot").example_names()[0]]
    spec["config"]["title"] = TITLE
    return spec


def test_arabic_text_is_kept_and_marked_right_to_left():
    assert has_arabic(TITLE) and not has_arabic("Été 2026")
    assert safe_text(TITLE) == r"\rcarabic{" + TITLE + "}"
    assert safe_text("Area " + TITLE) == "Area " + TITLE   # starts left to right
    assert safe_text(TITLE, rtl=False) == TITLE
    assert safe_mixed(FUNCTION + " $f$") == r"\rcarabic{" + FUNCTION + " $f$}"
    assert starts_right_to_left("(1) " + TITLE) and not starts_right_to_left("x " + TITLE)


def test_arabic_math_keeps_the_math_and_reads_right_to_left():
    assert safe_math(FUNCTION + r" y = \sqrt{x}") == r"y = \sqrt{x}\ \text{" + FUNCTION + "}"
    assert safe_math(r"y = \sqrt{x} " + FUNCTION) == r"y = \sqrt{x}\ \text{" + FUNCTION + "}"


def test_pdflatex_refuses_arabic_with_a_clear_message():
    with pytest.raises(rc.LatexNotFoundError, match="Arabic"):
        rc.draw("plot", plot_spec(), engine="pdflatex")


def test_the_latex_document_sets_arabic_with_babel():
    figure = rc.draw("plot", plot_spec(), engine="lualatex")
    document = figure.latex()
    assert figure.arabic and "\\babelprovide[import, onchar=ids fonts]{arabic}" in document
    assert "Amiri-Regular.ttf" in document and "\\newcommand\\rcarabic" in document


@needs_typst
def test_default_engine_moves_to_typst():
    from .conftest import HAS_LATEX

    if HAS_LATEX:   # LaTeX is the default engine: the figure moves to Typst, with a warning
        with pytest.warns(rc.RockCompassWarning, match="Arabic labels: it is drawn with Typst"):
            figure = rc.draw("plot", plot_spec())
    else:           # without LaTeX, Typst is the default engine already
        figure = rc.draw("plot", plot_spec())
    assert figure.uses_typst
    source = figure.typ()
    assert "#text(dir: rtl)[" in source and 'show regex("[' in source
    figure.pdf()


@needs_lualatex
def test_lualatex_draws_arabic():
    figure = rc.draw("plot", plot_spec(), engine="lualatex")
    import pypdfium2 as pdfium

    page = pdfium.PdfDocument(figure.pdf())[0]
    text = page.get_textpage().get_text_range()
    assert has_arabic(text)
