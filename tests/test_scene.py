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
    # A space after the last column is its right padding, as in LaTeX.
    columns, _, _ = parse_columns("@{\\hspace{3pt}}c@{\\hspace{2pt}}l@{\\hspace{5pt}}", 6.0)
    assert [c[2:] for c in columns] == [(3.0, 2.0), (0.0, 5.0)]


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
    # the default engine: LaTeX, or Typst on a machine without LaTeX
    assert figure.engine in (None, "typst") and figure.scene is not None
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


def test_figure_typst_cannot_draw_falls_back_to_latex(monkeypatch):
    # chemfig code is drawn by chemfig: that figure stays with LaTeX.
    monkeypatch.setenv("ROCKCOMPASS_ENGINE", "")
    spec = rc.examples("chemistry")["chemfig_passthrough"]
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        figure = rc.draw("chemistry", spec, engine="typst")
    assert figure.engine is None
    assert any(issubclass(w.category, rc.RockCompassWarning) and "chemfig" in str(w.message) for w in caught)
    with pytest.raises(rc.OutputFormatError):
        figure.typ()


def test_every_tool_has_a_scene():
    assert [t.name for t in rc.registry.all_tools() if not t.has_scene()] == []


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
PORTED = ["stereonet", "ternary", "sign", "plot", "variation", "graph", "chart", "circuit", "chemistry"]
#: Examples that stay with LaTeX under Typst (chemfig code).
LATEX_ONLY = {("chemistry", "chemfig_passthrough")}


@pytest.mark.parametrize("tool", PORTED)
def test_ported_tool_has_a_scene(tool):
    assert rc.registry.get_tool(tool).has_scene()


@needs_typst
@pytest.mark.parametrize("tool", PORTED)
def test_ported_tool_examples_compile_with_typst(tool):
    for name, data in rc.examples(tool).items():
        if (tool, name) in LATEX_ONLY:
            continue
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


def curve_scene() -> Scene:
    from rockcompass.scene import Ref

    scene = Scene()
    scene.node((0, 0), "$a$", "circle, draw", "A")
    scene.node((3, 1), "$b$", "circle, draw", "B")
    scene.link([Ref("A", ""), Ref("B", "")], "->", bend=30, labels=[(0.5, "$8$", "fill=white")])
    scene.link([Ref("A", ""), Ref("A", "")], "->, shorten >=1pt", out=105, into=75, looseness=8, min_distance=14.2)
    return scene


def test_curved_links_in_tikz():
    tikz = curve_scene().tikz()
    assert "(A) to[bend left=30] node[pos=0.5, fill=white] {$8$} (B);" in tikz
    assert "(A) to[out=105, in=75, looseness=8, min distance=14.2pt] (A);" in tikz


@needs_typst
def test_curved_links_in_typst():
    source = curve_scene().typst()
    assert "curve: (bend: 30, out: none, into: none, loose: 1" in source
    assert "out: 105, into: 75, loose: 8" in source
    assert '(k: "ln"' in source and source.count('(k: "n"') == 2
    assert typst_engine.warnings(source) == []


def test_to_tip_follows_arrows_meta():
    from rockcompass.scene.options import Tip
    from rockcompass.scene.typst import _tip_size, tip_shapes

    assert _tip_size(Tip("to"), 0.4)[0] == pytest.approx(1.6 + 2.2 * 0.4)
    # A double line sizes its tip by its whole width.
    assert _tip_size(Tip("to"), 0.8, 2.6)[0] == pytest.approx(1.6 + 2.2 * 2.6)
    (sub,), paint, back = tip_shapes(Tip("to"), (0.0, 0.0), (1.0, 0.0), 0.4)
    assert paint == "stroke-round" and back == pytest.approx(0.4)
    assert sub.segs[0][-1] == pytest.approx((-0.2, 0.0))


def test_graph_loops_and_label_options():
    tool = rc.registry.get_tool("graph")
    spec = tool.validate({"nodes": [{"id": "a", "label": "q_0", "x": 0, "y": 0},
                                    {"id": "b", "label": "q_1", "x": 3, "y": 0}],
                          "edges": [{"source": "a", "target": "a", "weight": "x", "style_options": "loop above"},
                                    {"source": "a", "target": "b", "weight": "y",
                                     "style_options": "bend left=20, below, near end, red"}]})
    links = [item for item in tool.to_scene(spec).items if type(item).__name__ == "Link"]
    loop, bent = links
    assert (loop.out, loop.into, loop.looseness) == (105, 75, 8.0)
    assert "above" in loop.labels[0][2] and "shorten >=1pt" in loop.options
    assert bent.bend == 20 and bent.labels[0][0] == 0.75 and "below" in bent.labels[0][2]
    assert "red" in bent.options and "bend" not in bent.options


def test_chart_legend_follows_pgfplots():
    from rockcompass.tools._axis import Axis, LegendEntry, legend_image

    image = legend_image(LegendEntry("a", options="draw=red, thick"))
    # PGFPlots' line image reaches half its line width past each end of the 0.6cm line.
    assert image.items[0].path.ops[0][1][0] == pytest.approx(-0.4 * 2.54 / 72.27)
    scene = Scene()
    axis = Axis(width=8, height=6, x_range=(0, 1), y_range=(0, 1), lines="left", arrows=False)
    axis.add_legend(LegendEntry("a"))
    axis.draw_legend(scene, "below", font="\\small")
    node = scene.items[-1]
    assert "font=\\small" in node.options and "anchor=north" in node.options


def test_chart_scene_uses_the_same_numbers():
    tool = rc.registry.get_tool("chart")
    spec = tool.validate(rc.examples("chart")["grouped_bars"])
    scene = tool.to_scene(spec)
    rects = [item for item in scene.items if type(item).__name__ == "Path" and item.command == "filldraw"]
    assert len(rects) == 10


def test_nodes_scale_with_transform_shape():
    import re

    scaled = Scene()
    with scaled.scope("scale=2, transform shape"):
        scaled.node((0, 0), "A", "draw")
    assert re.findall(r"scale: [0-9.]+", scaled.typst()) == ["scale: 2"]
    plain = Scene()
    with plain.scope("scale=2"):
        plain.node((0, 0), "A", "draw")
    assert "scale:" not in plain.typst()


def test_circuit_labels_hang_like_circuitikz():
    from rockcompass.tools.circuit.scene import _anchor_for_current, _anchor_for_voltage

    assert _anchor_for_current(0) == "south"
    assert _anchor_for_current(90) == "east"
    assert _anchor_for_current(270) == "west"
    assert _anchor_for_voltage(0, below=False) == "south"
    assert _anchor_for_voltage(90, below=True) == "west"
    assert _anchor_for_voltage(180, below=False) == "north"


def test_circuit_scene_draws_every_component():
    tool = rc.registry.get_tool("circuit")
    for name, data in rc.examples("circuit").items():
        spec = tool.validate({k: v for k, v in data.items() if k != "style"})
        scene = tool.to_scene(spec)
        assert scene.items, name
        assert "\\begin{tikzpicture}" in scene.tikz(), name


def test_mhchem_formulas_and_arrows():
    from rockcompass.scene.latex import to_markup
    from rockcompass.scene.mhchem import _tokens

    kinds = [k for k, _ in _tokens("2 H2 + O2 <=>[{heat}][x] 2H2O")]
    assert kinds == ["coef", "space", "species", "space", "plus", "space", "species", "space", "arrow",
                     "space", "coef", "species"]
    markup, unknown = to_markup(r"\ce{SO4^2- + Fe^3+ -> NH4+}")
    assert not unknown
    assert markup.count("#box(baseline: -") == 3      # three charges, raised
    assert "rc-ce-arrow(\"yields\"" in markup
    markup, _ = to_markup(r"\Large\ce{A <=>[{\ce{Fe}}][{450 bar}] B}")
    assert "rc-ce-arrow(\"equilibrium\"" in markup and "size: 14.4" in markup


def test_matrix_and_perpendicular_refs_in_tikz():
    from rockcompass.scene import Matrix, Node, Ref

    scene = Scene()
    scene.add(Matrix([[Node((0, 0), "a", name="m0"), None]], "9mm", "7mm", "anchor=center"))
    scene.node(Ref("m0", "south", y_of=Ref("low")), "c", "anchor=north")
    text = scene.tikz()
    assert r"\matrix[column sep=9mm, row sep=7mm, nodes={anchor=center}]" in text
    assert r"\node (m0) {a}; &" in text
    assert "(m0.south |- low.center)" in text


def test_straight_barb_and_implies_tips():
    st = State().apply("-{Straight Barb[left, length=2.2mm]}")
    tip = st.end_tips[0]
    assert tip.kind == "barb" and tip.side == "left"
    assert State().apply("-{Implies}").end_tips[0].kind == "implies"


def test_lone_subscripts_follow_tex():
    from rockcompass.scene.latex import to_markup

    markup, _ = to_markup("H$_{2}$O")
    assert '#box(baseline: 1.4944pt)[#text(font: "RC Roman 7", size: 6.9738pt)[#"2"]]' in markup
    markup, _ = to_markup("H$_{4}^{+}$")
    assert 'mi("{}_{4}^{+}")' in markup


@needs_typst
def test_chemistry_draws_with_typst():
    source = rc.draw("chemistry", rc.examples("chemistry")["functional_groups"], engine="typst").typ()
    assert '(k: "mx"' in source
    source = rc.draw("chemistry", rc.examples("chemistry")["esterification"], engine="typst").typ()
    assert "yref:" in source            # captions under the lowest point
    source = rc.draw("chemistry", rc.examples("chemistry")["equilibrium"], engine="typst").typ()
    assert 'rc-ce-arrow("equilibrium"' in source


def test_escaped_text_inside_math():
    from rockcompass.scene.latex import to_markup

    # safe labels in math: \text{...} holding escaped specials and \ensuremath
    markup, unknown = to_markup(r"$\text{a \textbackslash{} \~{} \^{} \# \ensuremath{\alpha}}B$")
    assert "\\~" not in markup and "ensuremath" not in markup
    assert "˜" in markup and "ˆ" in markup
    markup, _ = to_markup(r"$x \ensuremath{\alpha}$")
    assert "ensuremath" not in markup


@needs_typst
def test_hostile_math_label_compiles_with_typst():
    spec = rc.examples("graph")["directed_cycle"]
    spec = {**spec, "nodes": [dict(spec["nodes"][0], label="Été {x} $ \\ # % & _ ^ ~ \\textbf{")] + spec["nodes"][1:]}
    assert rc.draw("graph", spec, engine="typst").pdf().startswith(b"%PDF")


def test_a_prime_by_a_subscript_is_stacked_as_in_tex():
    from rockcompass.scene.latex import to_markup

    # TeX sets F_1' and F'_1 alike: the prime above the subscript (Typst would put it beside)
    for label in ("$F_1'$", "$F'_1$"):
        markup, _ = to_markup(label)
        assert "F_1^{\\\\prime}" in markup, markup
    markup, _ = to_markup("$A'_1B''_{12}$")
    assert "A_1^{\\\\prime}B_{12}^{\\\\prime\\\\prime}" in markup
    markup, _ = to_markup("$f'(x)$")
    assert "f'(x)" in markup


@needs_typst
def test_optics_primed_foci_compile_with_typst():
    figure = rc.draw("optics", rc.examples("optics")["microscope"], engine="typst")
    assert "F_1^{\\\\prime}" in figure.typ() and "F_1'" not in figure.typ()
    assert figure.pdf().startswith(b"%PDF")


def test_a_picture_inside_a_node_keeps_its_nodes_centred():
    """TikZ gives the anchor of the outer node to the nodes of the picture inside: the atoms moved off their bonds."""
    import rockcompass as rc

    spec = rc.examples("chemistry")["complete"]
    tikz = rc.draw("chemistry", spec).tikz
    assert tikz.count(r"\tikz[") == tikz.count("every node/.append style={anchor=center}") > 0
