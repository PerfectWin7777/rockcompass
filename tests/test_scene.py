"""The engine-neutral scene and its two writers (TikZ and Typst)."""

import warnings

import pytest

import rockcompass as rc
from rockcompass.registry import _ALIASES, _TOOLS, _key
from rockcompass.render import typst as typst_engine
from rockcompass.scene import Cell, P, Scene, Table
from rockcompass.scene.latex import split_lines, to_markup
from rockcompass.scene.options import Font, State, length, mix, parse_arrows, split
from rockcompass.scene.typst import parse_columns
from rockcompass.tools._base import BaseTool, Spec

from .conftest import needs_latex

needs_typst = pytest.mark.skipif(not typst_engine.available(), reason="typst is not installed")


def sample_scene() -> Scene:
    scene = Scene()
    scene.draw(P().circle((0, 0), 1), "thick, fill=blue!20")
    scene.draw(P().move((0, 0)).line((2, 0)), "->, red")
    scene.node((0, 0), r"$x^2$ and \textbf{bold}", "above right")
    scene.node((2, 0), r"one\\two", "right, align=center, draw")
    with scene.scope("shift={(3,0)}"):
        scene.clip(P().rect((0, 0), (1, 1)))
        scene.draw(P().circle((0, 0), 1), "red, fill=red!30")
    table = Table("l|c")
    table.add(Cell("Legend", span=2, spec="l"))
    table.rule()
    table.add("a", "1")
    scene.node((0, -2), table, "below, font=\\small")
    return scene


# -- options --------------------------------------------------------------
def test_split_options_keeps_groups():
    assert split("draw=red, font={\\small, x}, ->") == [("draw", "red"), ("font", "\\small, x"), ("->", None)]


def test_lengths_and_colours():
    assert length("1cm") == pytest.approx(28.45274, rel=1e-4)
    assert length("2pt+1pt") == pytest.approx(3.0)
    assert length("1em", em=10) == pytest.approx(10.0)
    assert mix("red!50") == pytest.approx((1.0, 0.5, 0.5))
    assert mix("red!50!blue") == pytest.approx((0.5, 0.0, 0.5))


def test_arrows():
    start, end = parse_arrows("<->")
    assert len(start) == 1 and len(end) == 1
    start, end = parse_arrows("-{Stealth[length=2mm]}")
    assert start == [] and end[0].kind == "stealth"
    assert end[0].length == pytest.approx(length("2mm"))


def test_state_reads_tikz_options():
    state = State().apply("very thick, dashed, draw=blue, fill=red!20, font=\\bfseries\\small")
    assert state.line_width == pytest.approx(1.2)
    assert state.dash is not None
    assert state.font.bold and state.font.size < 10
    node = state.apply("above, font=\\sffamily", node=True)
    assert node.font.family == "sans" and not node.font.bold  # font= replaces


# -- LaTeX text ------------------------------------------------------------
def test_latex_text_to_typst_markup():
    markup, unknown = to_markup(r"\textbf{a} $x_1$ caf\'e -- 50\%", Font())
    assert "mi(" in markup and "#text(" in markup and not unknown
    assert split_lines(r"a\\b{c\\d}") == ["a", "b{c\\\\d}"]


def test_column_specification():
    columns, rules, unknown = parse_columns("@{}l|c|p{2cm}@{}", 6.0)
    assert [c[0] for c in columns] == ["l", "c", "l"]
    assert columns[2][1] == pytest.approx(length("2cm"))
    assert columns[0][2] == 0 and columns[-1][3] == 0
    assert rules[1] == 1 and rules[2] == 1
    assert not unknown


# -- writers ---------------------------------------------------------------
def test_tikz_writer():
    tikz = sample_scene().tikz()
    assert tikz.startswith("\\begin{tikzpicture}") and tikz.rstrip().endswith("\\end{tikzpicture}")
    assert "\\clip (0,0) rectangle (1,1);" in tikz
    assert "\\multicolumn{2}{l}{Legend}" in tikz


@needs_typst
def test_typst_document_compiles_to_every_format():
    source = sample_scene().typst()
    assert '@rockcompass/rc:1.0.0' in source
    assert typst_engine.compile_typst(source, "pdf").startswith(b"%PDF")
    assert typst_engine.compile_typst(source, "png").startswith(b"\x89PNG")
    assert b"<svg" in typst_engine.compile_typst(source, "svg")
    assert typst_engine.warnings(source) == []


@needs_typst
def test_typst_errors_are_rockcompass_errors():
    with pytest.raises(rc.TypstCompileError):
        typst_engine.compile_typst("#rc-canvas(", "pdf")


# -- engine selection ------------------------------------------------------
class _DemoSpec(Spec):
    r: float = 1.0


class _Demo(BaseTool):
    name = "demo-scene-tool"
    spec_model = _DemoSpec
    summary = "a test tool drawn as a scene"

    def to_scene(self, spec):
        scene = Scene()
        scene.draw(P().circle((0, 0), spec.r), "fill=blue!20")
        scene.node((0, 0), "$r$", "above")
        return scene


@pytest.fixture
def demo_tool():
    rc.register(_Demo)
    yield _Demo.name
    _TOOLS.pop(_key(_Demo.name), None)
    _ALIASES.pop(_key(_Demo.name), None)


def test_scene_tool_gets_tikz_for_free(demo_tool):
    figure = rc.draw(demo_tool, {"r": 2})
    assert figure.engine is None and figure.scene is not None
    assert "circle (2)" in figure.tikz
    assert "rc-canvas" in figure.typ()


@needs_typst
def test_typst_engine(demo_tool, tmp_path):
    figure = rc.draw(demo_tool, {"r": 1}, engine="typst")
    assert figure.uses_typst
    assert figure.pdf().startswith(b"%PDF")
    for suffix in (".png", ".svg", ".typ", ".tikz"):
        assert figure.save(tmp_path / f"f{suffix}").stat().st_size > 0
    assert "<svg" in figure.svg()


@needs_typst
def test_engine_from_environment(demo_tool, monkeypatch):
    monkeypatch.setenv("ROCKCOMPASS_ENGINE", "typst")
    assert rc.draw(demo_tool, {}).uses_typst
    assert not rc.draw(demo_tool, {}, engine="latex").uses_typst


def test_tool_without_scene_falls_back_to_latex(monkeypatch):
    monkeypatch.setenv("ROCKCOMPASS_ENGINE", "")
    tool = next(t for t in rc.registry.all_tools() if not t.has_scene())
    spec = next(iter(tool.examples().values()))
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        figure = rc.draw(tool.name, spec, engine="typst")
    assert figure.engine is None
    assert any(issubclass(w.category, rc.RockCompassWarning) for w in caught)
    with pytest.raises(rc.OutputFormatError):
        figure.typ()


def test_missing_typst_is_reported(demo_tool, monkeypatch):
    monkeypatch.setattr(typst_engine, "available", lambda: False)
    with pytest.raises(rc.TypstNotFoundError):
        rc.draw(demo_tool, {}, engine="typst")


@needs_latex
def test_scene_renders_with_latex(demo_tool):
    assert rc.draw(demo_tool, {}).pdf().startswith(b"%PDF")


# -- fonts, references and groups ---------------------------------------------------
def test_font_family_follows_latex_design_sizes():
    from rockcompass.scene.latex import family_name

    assert family_name(Font(size=10.0)) == "RC Roman 10"
    assert family_name(Font(size=8.0)) == "RC Roman 8"
    assert family_name(Font(size=8.0, family="sans")) == "RC Sans 8"
    assert family_name(Font(size=10.0, bold=True, italic=True)) == "RC Roman 10"
    assert family_name(Font(size=10.0, smallcaps=True)) == "RC Roman Caps 10"


def ref_scene() -> Scene:
    from rockcompass.scene import Ref

    scene = Scene()
    with scene.scope("local bounding box=grp"):
        scene.node((0, 0), "a", "anchor=north")
        scene.node((2, 0), "b", "anchor=north")
    scene.node(Ref("grp", "south", x=1.0), "below", "anchor=north")
    scene.node(Ref("grp", "west", y=0.5), "left", "anchor=east")
    scene.node(Ref("grp", "east", x=3.0, y=-1.0), "fixed")
    return scene


def test_references_with_coordinate_overrides_in_tikz():
    tikz = ref_scene().tikz()
    assert "local bounding box=grp" in tikz
    assert "(1,0 |- grp.south)" in tikz
    assert "(grp.west |- 0,0.5)" in tikz
    assert "(3,-1)" in tikz


@needs_typst
def test_references_with_coordinate_overrides_in_typst():
    source = ref_scene().typst()
    assert 'k: "group"' in source and 'name: "grp"' in source
    assert typst_engine.warnings(source) == []
    assert typst_engine.compile_typst(source, "svg")


# -- the pgfplots-like axis --------------------------------------------------------
def test_axis_tick_steps_follow_pgfplots():
    from rockcompass.tools._axis import auto_tick_step, step_ticks

    assert auto_tick_step(-4, 6, 400) == pytest.approx(1.0)
    assert auto_tick_step(0, 1.3, 150) == pytest.approx(0.2)
    assert step_ticks(-1, 1, 0.5) == pytest.approx([-1, -0.5, 0, 0.5, 1])


def test_axis_numbers_print_like_pgfmathprintnumber():
    from rockcompass.tools._axis import print_number

    assert print_number(0) == "0"
    assert print_number(1.5) == "1.5"
    assert print_number(-2) == "-2"
    assert print_number(0.333) == "0.33"
    assert print_number(12000) == "12{,}000"
    assert print_number(250000) == "2.5\\cdot 10^{5}"


def test_smooth_path_passes_through_its_points():
    from rockcompass.tools._axis import smooth_path

    tikz = Scene()
    tikz.draw(smooth_path([(0, 0), (1, 1), (2, 0)]))
    text = tikz.tikz()
    assert "(0,0)" in text and "(1,1)" in text and "(2,0)" in text and ".. controls" in text


# -- ported tools ------------------------------------------------------------------
PORTED = ["stereonet", "ternary", "sign", "plot", "variation"]


@pytest.mark.parametrize("tool", PORTED)
def test_ported_tool_has_a_scene(tool):
    assert rc.registry.get_tool(tool).has_scene()


@needs_typst
@pytest.mark.parametrize("tool", PORTED)
def test_ported_tool_examples_compile_with_typst(tool):
    for name, data in rc.examples(tool).items():
        figure = rc.draw(tool, data, engine="typst")
        assert figure.uses_typst, name
        assert figure.svg().startswith("<svg") or "<svg" in figure.svg(), name


@needs_typst
def test_double_lines_in_typst():
    scene = Scene()
    scene.draw(P().move((0, 0)).line((0, 1)), "draw=black, double=white")
    source = scene.typst()
    assert source.count("curve(") >= 2
    assert typst_engine.warnings(source) == []


# -- lines that stop at the border of nodes sized by their text ------------------------
def link_scene() -> Scene:
    from rockcompass.scene import Between, Ref

    scene = Scene()
    scene.node((0, 0), r"$-\infty$", "inner sep=2pt, outer sep=2pt, fill=white", "A")
    scene.node((3, 1.5), r"$\frac{1}{2}$", "inner sep=2pt, outer sep=2pt, fill=white", "B")
    scene.link([Ref("A", ""), Ref("B", "")], "->, >=latex', shorten >=2pt, shorten <=2pt")
    scene.node(Between(Ref("A"), Ref("B"), x=1.0), "$m$", "", "M")
    scene.link([(1.0, 3.0), Ref("M", "")], "->, dotted")
    scene.link([Ref("A", "north"), (2, 0), Ref("B", "")], "<->, double")
    return scene


def test_links_in_tikz():
    tikz = link_scene().tikz()
    assert r"\draw[->, >=latex', shorten >=2pt, shorten <=2pt] (A) -- (B);" in tikz
    assert "(intersection cs: first line={(A.center)--(B.center)}, second line={(1,0)--(1,1)})" in tikz
    assert "(A.north) -- (2,0) -- (B)" in tikz


@needs_latex
def test_links_compile_with_latex():
    from rockcompass.figure import Figure

    assert Figure("x", {}, tikz=link_scene().tikz()).pdf().startswith(b"%PDF")


@needs_typst
def test_links_in_typst():
    source = link_scene().typst()
    assert source.count('k: "e"') == 3
    assert "between:" in source
    assert typst_engine.warnings(source) == []
    assert typst_engine.compile_typst(source, "svg")


def test_latex_prime_arrow_tip():
    from rockcompass.scene.typst import _tip_size

    start, end = parse_arrows("-latex'")
    assert end[0].kind == "latex-legacy"
    assert _tip_size(end[0], 0.4)[0] == pytest.approx(4.0)


def test_link_border_only_at_its_ends():
    from rockcompass.scene import Ref

    scene = Scene()
    scene.node((0, 0), "a", "", "A")
    scene.link([(0, 1), Ref("A", ""), (1, 1)])
    with pytest.raises(ValueError):
        scene.typst()


@needs_typst
def test_variation_arrows_join_the_value_boxes():
    scene = rc.registry.get_tool("variation").to_scene(
        rc.registry.get_tool("variation").validate(rc.examples("variation")["intermediate_value_theorem"]))
    source = scene.typst()
    assert source.count('k: "e"') == 3      # two arrows and the dotted one from the x row
    assert "between:" in source
