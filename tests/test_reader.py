"""The TikZ reader: a tool's own TikZ read back into an engine-neutral scene."""

import re
import warnings

import pytest

import rockcompass as rc
from rockcompass.render import typst as typst_engine
from rockcompass.scene import Node, P, Scene, Table
from rockcompass.scene.latex import to_markup
from rockcompass.scene.model import Path, Ref, Scope
from rockcompass.scene.options import CMYKColor, State, mix
from rockcompass.scene.reader import TikzReadError, from_tikz, read_content

needs_typst = pytest.mark.skipif(not typst_engine.available(), reason="typst is not installed")


def picture(body: str, options: str = "") -> Scene:
    head = f"\\begin{{tikzpicture}}[{options}]" if options else "\\begin{tikzpicture}"
    return from_tikz(f"{head}\n{body}\n\\end{{tikzpicture}}")


def paths(scene: Scene):
    out = []
    for item in scene.items:
        if isinstance(item, Path):
            out.append(item)
        elif isinstance(item, Scope):
            out.extend(paths(Scene(items=item.items)))
    return out


def nodes(scene: Scene):
    out = []
    for item in scene.items:
        if isinstance(item, Node):
            out.append(item)
        elif isinstance(item, Scope):
            out.extend(nodes(Scene(items=item.items)))
    return out


def points(path: P):
    return [op[-1] for op in path.ops if op[0] in ("move", "line")]


# -- paths ------------------------------------------------------------------------------
def test_relative_points_grid_and_cycle():
    scene = picture(r"\draw (1,1) -- ++(1,0) -- +(0,1) -- cycle; \draw[step=1] (0,0) grid (2,1);")
    first, grid = paths(scene)
    assert points(first.path)[:3] == [(1.0, 1.0), (2.0, 1.0), (2.0, 2.0)]
    assert first.path.ops[-1][0] == "close"
    assert len(grid.path.ops) >= 10   # 3 vertical and 2 horizontal lines


def test_lengths_with_units_ignore_the_picture_unit():
    scene = picture(r"\fill (0,0) circle (1.3pt);", "x=2cm, y=2cm")
    circle = paths(scene)[0].path.ops[0]
    assert circle[0] == "circle"
    # 1.3pt is 1.3pt whatever x= says: radius in picture units of 2cm.
    assert circle[2] == pytest.approx(1.3 / 72.27 * 2.54 / 2, rel=1e-3)


def test_nodes_along_a_path_inherit_its_options():
    scene = picture(r"\draw[red, ->] (0,0) -- node[above] {a} (2,0);")
    (node,) = nodes(scene)
    assert node.at == pytest.approx((1.0, 0.0))
    assert "red" in node.options and "->" not in node.options


def test_lines_between_nodes_stop_at_their_borders():
    scene = picture(r"\node[circle, draw, minimum size=1cm, inner sep=0pt, outer sep=0pt] (a) at (0,0) {};"
                    r"\node[circle, draw, minimum size=1cm, inner sep=0pt, outer sep=0pt] (b) at (3,0) {};"
                    r"\draw (a) -- (b); \draw (a.east) -- (a.north);")
    line, anchors = paths(scene)
    assert points(line.path) == [pytest.approx((0.5, 0.0)), pytest.approx((2.5, 0.0))]
    assert points(anchors.path) == [pytest.approx((0.5, 0.0)), pytest.approx((0.0, 0.5))]


def test_text_node_placed_on_another_node_or_the_picture_box():
    scene = picture(r"\node (t) at (0,0) {Title}; \node[below] at (t.south) {sub};"
                    r"\node[anchor=north] at (current bounding box.south) {end};")
    _, sub, end = nodes(scene)
    assert sub.at == Ref("t", "south")
    assert end.at == Ref("current bounding box", "south")


def test_zigzag_snake_and_markings():
    scene = picture(r"\draw[decorate, decoration={zigzag, amplitude=1pt, segment length=4pt}] (0,0) -- (2,0);"
                    r"\draw[decorate, decoration={snake, amplitude=1pt, segment length=4pt}] (0,0) -- (1,0) -- (1,1);"
                    r"\draw[postaction={decorate}, decoration={markings, mark=at position 0.5 with {\arrow{>}}}]"
                    r" (0,0) -- (2,0);")
    zigzag, snake, line, mark = paths(scene)
    assert len(zigzag.path.ops) > 10
    curves = [op for op in snake.path.ops if op[0] == "curve"]
    assert len(curves) > 10 and points(snake.path)[-1] == (1.0, 1.0)
    assert points(mark.path)[-1] == pytest.approx((1.0, 0.0)) and ">" in mark.options


def test_colorlet_tikzset_and_default_arrow_tip():
    scene = picture(r"\colorlet{rcrose}{orange!90!black} \tikzset{>=Stealth}"
                    r"\filldraw[fill=rcrose!40, draw=rcrose] (0,0) rectangle (1,1); \draw[->] (0,0) -- (1,0);")
    assert ("rcrose", "orange!90!black") in scene.colors
    state = State().apply(scene.options)
    assert state.arrow_default is not None


def test_unreadable_tikz_raises():
    with pytest.raises(TikzReadError):
        picture(r"\shade (0,0) rectangle (1,1);")
    with pytest.raises(TikzReadError):
        picture(r"\draw[decorate, decoration={coil}] (0,0) -- (1,0);")


def test_bare_tabular_is_a_scene_with_one_table():
    scene = from_tikz(r"\begin{tabular}{|l|c|}\hline a & b \\ \hline\hline c & d \\ \hline\end{tabular}")
    (node,) = nodes(scene)
    assert isinstance(node.content, Table)


def test_nested_tabular_keeps_the_array_stretch():
    (table,) = read_content(r"\begin{tabular}{c}\begin{tabular}{c} a \\ b \end{tabular}\end{tabular}",
                            stretch=1.5)
    inner = table.rows[0][0].content[0]
    assert isinstance(inner, Table) and inner.arraystretch == 1.5


# -- colours and text -----------------------------------------------------------------------
def test_cmyk_mixes_follow_xcolor():
    color = mix("cyan!10")
    assert isinstance(color, CMYKColor)
    assert color.cmyk == pytest.approx((0.1, 0.0, 0.0, 0.0))
    assert mix("red!50") == pytest.approx((1.0, 0.5, 0.5))


def test_italic_correction_and_scripts_in_markup():
    markup, _ = to_markup(r"\textit{f} and \textit{f},")
    assert markup.count("#h(") == 1   # no correction before a comma
    markup, _ = to_markup(r"1\textsuperscript{st}")
    assert "RC Roman 7" in markup and "baseline: -" in markup


def test_scalebox_and_shortstack_markup():
    assert "rc-scalebox(0.5, 0.5)" in to_markup(r"\scalebox{0.5}{Height}")[0]
    assert "rc-shortstack((" in to_markup(r"\shortstack{a\\b}")[0]


def test_unit_vector_labels_are_math():
    from rockcompass.render.escape import math_label

    assert math_label(r"\vec{\imath}") == r"$\vec{\imath}$"
    assert math_label(r"\vec{\jmath}") == r"$\vec{\jmath}$"


# -- through Typst ------------------------------------------------------------------------------
@needs_typst
@pytest.mark.parametrize("body", [
    r"\node[anchor=west, text width=3cm, text depth=0pt] at (0,0) {one two three four five six seven};",
    r"\begin{scope}\clip (0,0) rectangle (3,2.5); \begin{scope}\clip (-9,-1) rectangle (9,9);"
    r"\fill[gray!20] (0,0) -- (2,0) -- (1,2) -- cycle; \begin{scope}\clip (0,0) -- (2,0) -- (1,2) -- cycle;"
    r"\draw (0,0.5) -- (3,0.5); \end{scope}\end{scope}\end{scope}",
    r"\node (t) at (0,0) {Title}; \node[anchor=north] at (current bounding box.south) {\scalebox{0.8}{x}};",
    r"\node at (0,0) {\begin{tabular}{|l|c|}\hline a & 1\textsuperscript{st} \\ \hline\end{tabular}};",
])
def test_read_pictures_compile_with_typst(body):
    source = picture(body).typst()
    assert typst_engine.warnings(source) == []


@needs_typst
def test_rectangle_clip_needs_no_tiling():
    source = picture(r"\begin{scope}\clip (0,0) rectangle (1,1); \draw (0,0) -- (2,2); \end{scope}").typst()
    assert "rect: (" in source and "tiling" not in source


def test_nested_clips_make_one_tiling_level():
    pytest.importorskip("pyclipper")
    source = picture(r"\clip (0,0) -- (4,0) -- (0,4) -- cycle;"
                     r"\begin{scope}\clip (0,0) circle (2);"
                     r"\fill[pattern=north east lines] (0,0) rectangle (3,3);"
                     r"\draw (0,0) -- (3,3);\end{scope}"
                     r"\fill[pattern=dots] (1,1) circle (1);").typst()
    # one clip group is left (the inner one, cut to the outer), holding no pattern
    assert source.count('(k: "clip"') == 1
    start = source.index('(k: "clip"')
    assert "tiling" not in source[start:source.index("},))", start)]


@needs_typst
def test_nested_clips_compile():
    pytest.importorskip("pyclipper")
    tikz = (r"\begin{tikzpicture}\clip (0,0) -- (4,0) -- (0,4) -- cycle;"
            r"\begin{scope}\clip (0,0) circle (2);\fill[pattern=north east lines] (0,0) rectangle (3,3);"
            r"\node at (1,1) {a};\end{scope}\begin{scope}\clip (5,5) circle (0.1);\node (far) at (5,5) {b};"
            r"\end{scope}\end{tikzpicture}")
    figure = rc.Figure("x", {}, tikz=tikz, scene=from_tikz(tikz), engine="typst")
    assert figure.pdf().startswith(b"%PDF")


def test_truth_table_reads_shifted_anchor_double_rule_and_rowcolor():
    from rockcompass.registry import get_tool
    tool = get_tool("truth_table")
    spec = next(iter(rc.examples("truth_table").values()))
    scene = from_tikz(tool.to_tikz(tool.validate(spec)))
    refs = [item.at for item in scene.items if isinstance(item, Node) and isinstance(item.at, Ref)]
    assert refs and all(ref.node == "T" and ref.yshift for ref in refs)
    source = picture(r"\node {\begin{tabular}{c||c}\rowcolor{green!12}a & b \\ \end{tabular}};").typst()
    assert "(0, 2, 0,)" in source and "fill: rgb(88%, 100%, 88%)" in source


def test_line_break_extra_space():
    source = picture(r"\node[align=left] {a\\[2pt]b\\c};").typst()
    assert re.search(r"gaps: \(1\.99\d*pt, 0pt\)", source)


def test_table_float_with_caption():
    scene = from_tikz("\\begin{table}[H]\n\\centering\n\\caption*{Title}\n\\begin{tabular}{lc}\na & b \\\\\n\\end{tabular}\n\\end{table}")
    caption = scene.items[1]
    assert caption.content == "Title" and isinstance(caption.at, Ref)


@needs_typst
def test_tool_reading_its_tikz_draws_with_typst():
    figure = rc.draw("timeline", next(iter(rc.examples("timeline").values())), engine="typst")
    assert figure.uses_typst
    assert isinstance(figure.scene, Scene)


@needs_typst
def test_unreadable_tikz_falls_back_to_latex_with_a_warning(monkeypatch):
    from rockcompass import api

    def broken(tikz):
        raise TikzReadError("test")

    monkeypatch.setattr(api, "from_tikz", broken)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        figure = rc.draw("timeline", next(iter(rc.examples("timeline").values())), engine="typst")
    assert not figure.uses_typst
    assert any(issubclass(w.category, rc.RockCompassWarning) for w in caught)


# -- logic gates (circuitikz ports) -------------------------------------------------------

def test_logic_gate_anchors_match_circuitikz():
    from rockcompass.scene.ports import Port

    gate = Port("american", "and", 2)
    assert gate.anchors["in 1"] == pytest.approx((-39.288, 7.937), abs=0.01)
    assert gate.anchors["out"] == pytest.approx((4.365, 0.0), abs=0.01)
    assert gate.anchors["north"] == pytest.approx((-17.461, 15.874), abs=0.01)
    box = Port("european", "nor", 2, scale=0.6)
    assert box.anchors["west"] == pytest.approx((-30.002, 0.0), abs=0.01)
    assert box.label[1] == r"$\geq 1$"
    ieee = Port("ieeestd", "or", 5)
    assert ieee.anchors["in 5"] == pytest.approx((-30.648, -12.699), abs=0.01)
    assert Port("american", "not", 1).anchors["in"] == pytest.approx((-19.842, 0.0), abs=0.01)


def test_logic_gate_becomes_paths_and_named_anchors():
    scene = picture(r"\node[ieeestd nand port, number inputs=2] (g) at (1,0) {};"
                    "\n" r"\draw (0,0.28) -- ([xshift=-0.2cm]g.in 1 |- 0,0.28) |- (g.in 1);"
                    "\n" r"\draw (g.out) -| ($(g.out)!0.5!(3,1)$) |- (3,1);", "x=1cm, y=1cm")
    drawn = paths(scene)
    assert any(path.command == "filldraw" and "fill=white" in path.options for path in drawn)
    wire = drawn[-2].path.ops
    pin = (1 - 30.648 / 72 * 2.54, 7.937 / 72 * 2.54)
    assert wire[-1][1] == pytest.approx(pin, abs=1e-3)
    assert wire[1][1][0] == pytest.approx(pin[0] - 0.2, abs=1e-3)
    turn = drawn[-1].path.ops
    assert turn[1][1][0] == pytest.approx((1 + 30.648 / 72 * 2.54 + 3) / 2, abs=1e-3)


def test_european_gate_has_its_label():
    scene = picture(r"\node[european xor port, number inputs=3] (g) at (0,0) {};")
    labels = [item for item in scene.items if isinstance(item, Node)]
    assert len(labels) == 1 and "normalsize" in labels[0].options


def test_logic_gate_with_text_is_not_read():
    with pytest.raises(TikzReadError):
        picture(r"\node[american and port] (g) at (0,0) {x};")


def test_all_logic_diagram_examples_read():
    from rockcompass.registry import get_tool

    tool = get_tool("logic_diagram")
    for spec in rc.examples("logic_diagram").values():
        if isinstance(spec.get("style"), dict):
            spec = {**spec, "style": spec["style"].get("preset", "european")}
        from_tikz(tool.to_tikz(tool.validate(spec)))
