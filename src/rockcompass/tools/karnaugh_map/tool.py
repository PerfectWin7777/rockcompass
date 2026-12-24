"""The ``karnaugh_map`` tool: Karnaugh maps in Gray code with the groups of the simplified expression."""

from __future__ import annotations

from typing import Any, Dict, List

from ...registry import register
from ...style import Parts, current, part, wanted
from ...render.escape import safe_text
from .._base import BaseTool
from ..stereonet.schema import COLORS
from ..truth_table.boolean import cube_literals, var_tex
from .engine import Map, facts
from .schema import KarnaughSpec

PALETTE = ("red", "blue", "green", "orange", "purple", "teal", "magenta", "brown")


def _bits(v: int, n: int) -> str:
    return format(v, f"0{n}b") if n else ""


class _Drawing:
    def __init__(self, spec: KarnaughSpec) -> None:
        self.spec = spec
        self.m = Map(spec)

    def term_tex(self, cube) -> str:
        lits = cube_literals(cube, self.m.names)
        if self.spec.form == "sop":
            if not lits:
                return "1"
            return r" \cdot ".join(var_tex(v) if b else r"\overline{" + var_tex(v) + "}" for v, b in lits)
        if not lits:
            return "0"
        s = " + ".join(r"\overline{" + var_tex(v) + "}" if b else var_tex(v) for v, b in lits)
        return rf"\left({s}\right)" if len(lits) > 1 else s

    def draw(self) -> str:
        spec, show, m = self.spec, self.spec.show, self.m
        s = spec.cell
        R, C = len(m.rg), len(m.cg)
        W, H = C * s, R * s
        out = Parts([r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily]"])
        filled = not spec.statement
        # cells
        for r in range(R):
            for c in range(C):
                k = m.minterm(r, c)
                x, y = (c + 0.5) * s, -(r + 0.5) * s
                v = m.f.value(k)
                kind = "ones" if v == 1 else "zeros" if v == 0 else "dont_cares"
                with part("cells", kind, f"cell_{k}"):
                    if filled and current(kind="fills").get("fill"):
                        out.append(rf"\fill[white] ({c * s:.3f},{-(r + 1) * s:.3f}) rectangle ({(c + 1) * s:.3f},{-r * s:.3f});")
                if filled and show.values and (v != 0 or show.zeros):
                    txt = r"$\times$" if v == "X" else str(v)
                    faint = 1 if spec.form == "sop" else 0
                    style = "font=\\large" + (", text=black!45" if v == 1 - faint else "")
                    with part("cells", kind, f"cell_{k}"):
                        out.append(rf"\node[{style}] at ({x:.3f},{y:.3f}) {{{txt}}};")
                if wanted("indices", show.indices):
                    with part("indices", f"index_{k}"):
                        out.append(rf"\node[font=\tiny, text=black!45, anchor=north east, inner sep=1.5pt] at "
                                   rf"({(c + 1) * s:.3f},{-r * s:.3f}) {{{k}}};")
        with part("grid"):
            out.append(rf"\draw[black!70] (0,0) grid[step={s:.3f}] ({W:.3f},{-H:.3f});")
        with part("frame"):
            out.append(rf"\draw[line width=1pt] (0,0) rectangle ({W:.3f},{-H:.3f});")
        # labels
        for c in range(C):
            with part("column_codes"):
                out.append(rf"\node[font=\small] at ({(c + 0.5) * s:.3f},0.28) {{{_bits(m.cg[c], m.nc)}}};")
        for r in range(R):
            with part("row_codes"):
                out.append(rf"\node[font=\small, anchor=east] at (-0.08,{-(r + 0.5) * s:.3f}) {{{_bits(m.rg[r], m.nr)}}};")
        rows_tex = "".join(var_tex(v) for v in m.names[:m.nr])
        cols_tex = "".join(var_tex(v) for v in m.names[m.nr:])
        d = 0.9
        with part("corner"):
            out.append(rf"\draw (0,0) -- (-{d:.2f},{d:.2f});")
        with part("variables", "row_variables"):
            out.append(rf"\node[font=\small, anchor=north east, inner sep=1pt] at (-0.4,0.3) {{${rows_tex}$}};")
        with part("variables", "column_variables"):
            out.append(rf"\node[font=\small, anchor=south west, inner sep=1pt] at (-0.3,0.5) {{${cols_tex}$}};")
        # groups
        cover = m.cover() if filled else []
        circled = wanted("groups", show.groups)
        colors = [COLORS[PALETTE[i % len(PALETTE)]] for i in range(len(cover))]
        for i in range(len(cover)):
            with part("groups", f"group_{i + 1}"):
                colors[i] = current().get("color", colors[i])
        if cover and circled:
            out.append(r"\begin{scope}")
            out.append(rf"\clip (0,0) rectangle ({W:.3f},{-H:.3f});")
            for i, cube in enumerate(cover):
                inset = 0.09 + 0.055 * (i % 4)
                for r0, r1, c0, c1, ot, ob, ol, orr in m.rectangles(cube):
                    x0 = c0 * s + inset - (0.5 * s if ol else 0)
                    x1 = (c1 + 1) * s - inset + (0.5 * s if orr else 0)
                    y0 = -r0 * s - inset + (0.5 * s if ot else 0)
                    y1 = -(r1 + 1) * s + inset - (0.5 * s if ob else 0)
                    with part("groups", f"group_{i + 1}"):
                        out.append(rf"\draw[{colors[i]}, line width=1.3pt, rounded corners=7pt, fill={colors[i]}, "
                                   rf"fill opacity=0.08] ({x0:.3f},{y0:.3f}) rectangle ({x1:.3f},{y1:.3f});")
            out.append(r"\end{scope}")
        # result
        name = var_tex(spec.name) if spec.name.replace("_", "").isascii() and spec.name.replace("_", "").isalnum() else safe_text(spec.name)
        if filled and wanted("result", show.result):
            if cover:
                sep = " + " if spec.form == "sop" else r" \cdot "
                body = sep.join(rf"\textcolor{{{colors[i]}}}{{{self.term_tex(c)}}}" if circled else self.term_tex(c)
                                for i, c in enumerate(cover))
            else:
                body = "0" if spec.form == "sop" else "1"
            with part("result"):
                out.append(rf"\node[anchor=north, font=\small] at ({W / 2:.3f},{-H - 0.25:.3f}) {{${name} = {body}$}};")
        if spec.title:
            with part("title"):
                out.append(rf"\node[anchor=south, font=\bfseries] at ({W / 2:.3f},1.0) {{{safe_text(spec.title)}}};")
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)


@register
class KarnaughMapTool(BaseTool):
    name = "karnaugh_map"
    reads_tikz = True
    aliases = ("karnaugh", "kmap", "k_map", "veitch_diagram", "tableau_de_karnaugh", "table_de_karnaugh")
    domain = "computing"
    layout_strategy = "text"
    summary = ("Karnaugh maps of 2 to 4 variables in Gray code: the ones, zeros and don't cares, the groups of a "
               "minimal sum of products or product of sums circled in colour, wrapping round the edges")
    spec_model = KarnaughSpec

    def to_tikz(self, spec: Any) -> str:
        return _Drawing(self.validate(spec)).draw()

    def facts(self, spec: Any) -> Dict[str, Any]:
        return facts(self.validate(spec))
