"""The ``truth_table`` tool: truth tables with intermediate columns and simplified expressions."""

from __future__ import annotations

from typing import Any, Dict, List

from ...registry import register
from ...style import Parts, current, part, ruled, symbol_name, table_cell, wanted
from ...render.escape import safe_text
from ...words import word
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
        if self.extra and not wanted("intermediate"):               # hidden as a whole: the columns go, not their content
            self.extra = []
            for row in self.rows:
                row["columns"] = []

    def draw(self) -> str:
        spec, show = self.spec, self.spec.show
        nin, nex, nout = len(self.order), len(self.extra), len(spec.outputs)
        colspec = ("c|" if show.index else "") + "c" * nin + ("|" + "c" * nex if nex else "") + "||" + "c" * nout
        head = []
        if show.index:
            head.append(table_cell(r"\textit{m}", "header", "indices"))
        names = [*self.order, *(symbol_name(f"${to_tex(n)}$") for _t, n in self.extra), *(o.name for o in spec.outputs)]
        head += [table_cell(f"${var_tex(v)}$", "header", "inputs", f"column_{v}", v) for v in self.order]
        head += [table_cell(f"${to_tex(n)}$", "header", "intermediate", f"column_{names[nin + k]}")
                 for k, (_t, n) in enumerate(self.extra)]
        head += [table_cell(f"${_name_tex(o.name)}$", "header", "outputs", f"column_{o.name}", o.name)
                 for o in spec.outputs]
        lines = [r"\begin{tabular}{" + colspec + "}", " & ".join(head) + r" \\ \hline\hline"]
        blank = r"\phantom{0}"
        for j, r in enumerate(self.rows, 1):
            row = f"row_{j}"
            cells = []
            if show.index:
                cells.append(table_cell(rf"\textcolor{{black!55}}{{{r['index']}}}", "indices", row))
            cells += [table_cell(_cell(v, spec.values), "cells", "inputs", row, f"column_{n}")
                      for n, v in zip(names, r["inputs"])]
            if spec.statement:
                cells += [blank] * (nex + nout)
            else:
                cells += [table_cell(_cell(v, spec.values), "cells", "intermediate", row, f"column_{n}")
                          for n, v in zip(names[nin:], r["columns"])]
                cells += [table_cell(rf"\textbf{{{_cell(v, spec.values)}}}", "cells", "outputs", row, f"column_{n}")
                          for n, v in zip(names[nin + nex:], r["outputs"])]
            pre = ""
            if not spec.statement and r["outputs"][0] == 1 and wanted("highlight", show.highlight):
                with part("highlight"):
                    look = current()
                pre = rf"\rowcolor{{{look.get('fill', look.get('color', 'green!12'))}}}"
            lines.append(pre + " & ".join(cells) + r" \\")
        lines.append(r"\end{tabular}")
        body = "\n".join(lines)
        out = Parts([r"\begin{tikzpicture}[font=\sffamily]"])
        out.plain(r"\node[inner sep=0pt] (T) {\renewcommand{\arraystretch}{1.15}" + ruled(body) + "};")
        below = []
        if not spec.statement:
            for o in spec.outputs:
                f = self.funcs[o.name]
                nm = _name_tex(o.name)
                if o.expression:
                    below.append(("expressions", rf"${nm} = {to_tex(parse(o.expression, self.order))}$"))
                if show.canonical:
                    ones = ", ".join(map(str, f.ones)) or r"\varnothing"
                    zs = ", ".join(map(str, f.zeros)) or r"\varnothing"
                    dc = rf" + \textstyle\sum d({', '.join(map(str, f.dont))})" if f.dont else ""
                    below.append(("canonical", rf"${nm} = \textstyle\sum m({ones}){dc} = \prod M({zs})$"))
                written = to_tex(parse(o.expression, self.order)) if o.expression else None
                if show.minimal and sop_tex(f.sop(), self.order) != written:
                    below.append(("simplified",
                                  rf"${nm} = {sop_tex(f.sop(), self.order)}$ \textcolor{{black!55}}{{({word('simplified')})}}"))
                if show.pos:
                    below.append(("product_of_sums", rf"${nm} = {pos_tex(f.pos_cover(), self.order)}$ "
                                                     r"\textcolor{black!55}{(product of sums)}"))
        if below:
            text = r"\\[2pt]".join(t for t in (table_cell(t, "results", name) for name, t in below) if t)
            out.plain(rf"\node[anchor=north, align=left, font=\small] at ([yshift=-8pt]T.south) {{{text}}};")
        if spec.title:
            with part("title"):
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
