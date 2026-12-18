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
