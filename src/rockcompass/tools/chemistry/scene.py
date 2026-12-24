"""The chemistry figures as scenes, for the Typst engine (LaTeX keeps the tool's own TikZ).

The same pieces as the TikZ: molecules in a ``\\matrix``, an equation in one
node, a reaction scheme as nodes placed after one another with arrows between
them. Formulas stay mhchem text (``\\ce``), which the Typst writer sets as
mhchem does; molecules are the tool's own TikZ drawings, read back.
"""

import math
from typing import List, Optional, Tuple

from ...scene import Matrix, Node, Ref, Scene
from ...scene.reader import TikzReadError, from_tikz
from ...style import Parts, no_styling, part, table_cell
from . import schema as s
from .tool import Built, build_structures, condition, equation_text

_ARROW_WIDTH = "line width=0.6pt"
_LATEX_TIP = "Latex[length=2.4mm, width=1.8mm]"


def _picture(built: Built) -> Scene:
    lines = Parts()
    for names, line in built.lines:
        with part(*names):
            lines.append(line)
    with no_styling():                                                       # the lines have their looks
        picture = from_tikz("\\begin{tikzpicture}\n" + "\n".join(lines) + "\n\\end{tikzpicture}")
    picture.baseline = "(current bounding box.center)"
    return picture


def _main(built: Built):
    item = built.item
    if item.smiles:
        return _picture(built)
    if item.formula:
        return built.content()
    raise TikzReadError("chemfig code is drawn by chemfig, in LaTeX only")


def _with_caption(main, caption: str):
    if not caption:
        return main if isinstance(main, str) else [main]
    if isinstance(main, str):
        return f"{main}\\\\[1.5mm]{caption}"
    return [main, f"\\\\[1.5mm]{caption}"]


def molecules(spec: s.ChemistrySpec) -> Scene:
    built = list(build_structures(spec).values())
    cols = spec.config.columns
    rows: List[List[Optional[Node]]] = []
    for r in range(math.ceil(len(built) / cols)):
        row = []
        for b in built[r * cols:(r + 1) * cols]:
            with part(*b.names()):
                caption = table_cell(b.caption(spec.config), "captions", f"name_{b.item.label or b.key}")
                content = _with_caption(_main(b), caption)
            row.append(Node((0.0, 0.0), content, "align=center, inner sep=1pt", b.key))
        rows.append(row)
    scene = Scene()
    scene.add(Matrix(rows, column_sep="9mm", row_sep="7mm", cell_options="anchor=center"))
    return scene


def equation(spec: s.ChemistrySpec) -> Scene:
    scene = Scene()
    with part("equation"):
        scene.node((0.0, 0.0), equation_text(spec, styled=True)[0], "inner sep=1pt")
    return scene


class _Chain:
    """Places items one after the other: ``gap`` cm east of the last node, plus an offset."""

    def __init__(self, scene: Scene):
        self.scene = scene
        self.prev: Optional[str] = None
        self.offset = 0.0   # cm east of the previous node's east anchor

    def at(self, extra: float = 0.0, y: float = 0.0) -> Ref:
        assert self.prev is not None
        return Ref(self.prev, "east", xshift=f"{self.offset + extra:.4g}cm", yshift=f"{y:.4g}cm" if y else "")

    def place(self, text, name: str, gap: float) -> None:
        at = (0.0, 0.0) if self.prev is None else self.at(gap)
        self.scene.node(at, text, "anchor=west, inner sep=1pt", name)
        self.prev, self.offset = name, 0.0


def _arrow(scene: Scene, chain: _Chain, kind: str, length: float) -> None:
    start, end = 0.3, 0.3 + length
    tip = "{" + _LATEX_TIP + "}"
    if kind in ("->", "<-", "<->"):
        tips = {"->": f"-{tip}", "<-": f"{tip}-", "<->": f"{tip}-{tip}"}[kind]
        scene.link([chain.at(start), chain.at(end)], f"{_ARROW_WIDTH}, {tips}")
    elif kind == "=>":
        scene.link([chain.at(start), chain.at(end)], "line width=0.5pt, double, double distance=2.2pt, -{Implies}")
    else:
        barb = "-{Straight Barb[left, length=2.2mm]}"
        scene.link([chain.at(start, 0.07), chain.at(end, 0.07)], f"{_ARROW_WIDTH}, {barb}")
        scene.link([chain.at(end, -0.07), chain.at(start, -0.07)], f"{_ARROW_WIDTH}, {barb}")


def reaction(spec: s.ChemistrySpec) -> Scene:
    scene_spec = spec.scene
    built = build_structures(spec)
    scene = Scene()
    chain = _Chain(scene)
    names: List[Tuple[str, Built]] = []
    k_node = 0
    for i, stage in enumerate(scene_spec.stages):
        for k, item in enumerate(stage):
            b = built[f"s{i}x{k}"]
            if k > 0:
                k_node += 1
                with part("plus"):
                    chain.place("$+$", f"plus{k_node}", 0.25)
            with part(*b.names()):
                main = _main(b)
            if item.coefficient:
                k_node += 1
                coef = item.coefficient
                text = f"${coef}$" if "/" not in coef else "$\\frac{%s}{%s}$" % tuple(coef.split("/", 1))
                with part("coefficients"):
                    chain.place(text, f"coef{k_node}", 0.25)
                with part(*b.names()):
                    chain.place(main, b.key, 0.08)
            else:
                with part(*b.names()):
                    chain.place(main, b.key, 0.25)
            names.append((b.key, b))
        if i < len(scene_spec.arrows):
            arrow = scene_spec.arrows[i]
            with part("arrows", f"arrow_{i + 1}"):
                _arrow(scene, chain, arrow.kind, arrow.length)
            off = "5pt" if arrow.kind == "<=>" else "2pt"
            middle = chain.at(0.3 + arrow.length / 2)
            if arrow.above:
                with part("conditions", f"above_{i + 1}"):
                    scene.node(middle, condition(arrow.above), f"above={off}, inner sep=1pt, font=\\small")
            if arrow.below:
                with part("conditions", f"below_{i + 1}"):
                    scene.node(middle, condition(arrow.below), f"below={off}, inner sep=1pt, font=\\small")
            chain.offset += 0.3 + arrow.length + 0.05
    captions = [(key, b.caption(spec.config), b.item.label or key) for key, b in names if b.caption(spec.config)]
    if captions:
        scene.node(Ref("current bounding box", "south"), "", "inner sep=0pt, outer sep=0pt", "low")
        for key, cap, name in captions:
            with part("captions", f"name_{name}"):
                scene.node(Ref(key, "south", y_of=Ref("low", "center")), cap, "anchor=north, font=\\small, align=center")
    return scene


def to_scene(spec: s.ChemistrySpec) -> Scene:
    if isinstance(spec.scene, s.MoleculesScene):
        return molecules(spec)
    if isinstance(spec.scene, s.EquationScene):
        return equation(spec)
    return reaction(spec)
