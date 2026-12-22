"""The ``truth_table`` tool: truth tables with intermediate columns and simplified expressions."""

from __future__ import annotations

from typing import Any, Dict, List

from ...registry import register
from ...render.escape import safe_text
from .._base import BaseTool
from .boolean import parse, pos_tex, sop_tex, to_tex, var_tex
from .engine import columns, facts, table
from .schema import TruthTableSpec

SYMBOLS = {"01": ("0", "1"), "TF": ("F", "T"), "HL": ("L", "H"), "VF": ("F", "V")}


def _cell(v, values: str) -> str:
    if v == "X":
        return r"$\times$"
    return SYMBOLS[values][int(v)]


def _name_tex(name: str) -> str:
    return var_tex(name) if name.replace("_", "").isascii() and name.replace("_", "").isalnum() else safe_text(name)


class _Table:
    def __init__(self, spec: TruthTableSpec) -> None:
        self.spec = spec
        self.order = spec.variable_names()
        self.funcs = spec.functions()
        self.extra = columns(spec)
        self.rows = table(spec)

    def draw(self) -> str:
        spec, show = self.spec, self.spec.show
        nin, nex, nout = len(self.order), len(self.extra), len(spec.outputs)
        colspec = ("c|" if show.index else "") + "c" * nin + ("|" + "c" * nex if nex else "") + "||" + "c" * nout
        head = []
        if show.index:
            head.append(r"\textit{m}")
        head += [f"${var_tex(v)}$" for v in self.order]
        head += [f"${to_tex(n)}$" for _t, n in self.extra]
        for o in spec.outputs:
            label = f"${_name_tex(o.name)}$"
            if spec.statement or not o.expression:
                head.append(label)
            else:
                head.append(label)
        lines = [r"\begin{tabular}{" + colspec + "}", " & ".join(head) + r" \\ \hline\hline"]
        blank = r"\phantom{0}"
        for r in self.rows:
            cells = []
            if show.index:
                cells.append(rf"\textcolor{{black!55}}{{{r['index']}}}")
            cells += [_cell(v, spec.values) for v in r["inputs"]]
            if spec.statement:
                cells += [blank] * (nex + nout)
            else:
                cells += [_cell(v, spec.values) for v in r["columns"]]
                cells += [rf"\textbf{{{_cell(v, spec.values)}}}" for v in r["outputs"]]
            pre = ""
            if show.highlight and not spec.statement and r["outputs"][0] == 1:
                pre = r"\rowcolor{green!12}"
            lines.append(pre + " & ".join(cells) + r" \\")
        lines.append(r"\end{tabular}")
        body = "\n".join(lines)
        out = [r"\begin{tikzpicture}[font=\sffamily]",
               r"\node[inner sep=0pt] (T) {\renewcommand{\arraystretch}{1.15}" + body + "};"]
        below = []
        if not spec.statement:
            for o in spec.outputs:
                f = self.funcs[o.name]
                nm = _name_tex(o.name)
                if o.expression:
                    below.append(rf"${nm} = {to_tex(parse(o.expression, self.order))}$")
                if show.canonical:
                    ones = ", ".join(map(str, f.ones)) or r"\varnothing"
                    zs = ", ".join(map(str, f.zeros)) or r"\varnothing"
                    dc = rf" + \textstyle\sum d({', '.join(map(str, f.dont))})" if f.dont else ""
                    below.append(rf"${nm} = \textstyle\sum m({ones}){dc} = \prod M({zs})$")
                written = to_tex(parse(o.expression, self.order)) if o.expression else None
                if show.minimal and sop_tex(f.sop(), self.order) != written:
                    below.append(rf"${nm} = {sop_tex(f.sop(), self.order)}$ \textcolor{{black!55}}{{(simplified)}}")
                if show.pos:
                    below.append(rf"${nm} = {pos_tex(f.pos_cover(), self.order)}$ "
                                 r"\textcolor{black!55}{(product of sums)}")
        if below:
            text = r"\\[2pt]".join(below)
            out.append(rf"\node[anchor=north, align=left, font=\small] at ([yshift=-8pt]T.south) {{{text}}};")
        if spec.title:
            out.append(rf"\node[anchor=south, font=\bfseries] at ([yshift=8pt]T.north) {{{safe_text(spec.title)}}};")
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)


@register
class TruthTableTool(BaseTool):
    name = "truth_table"
    reads_tikz = True
    aliases = ("boolean_table", "logic_table", "table_de_verite", "truthtable")
    domain = "computing"
    layout_strategy = "text"
    summary = ("Truth tables of Boolean expressions or minterms, with intermediate columns, don't cares, the "
               "canonical forms and the simplified sum of products and product of sums")
    spec_model = TruthTableSpec

    def to_tikz(self, spec: Any) -> str:
        return _Table(self.validate(spec)).draw()

    def facts(self, spec: Any) -> Dict[str, Any]:
        return facts(self.validate(spec))
