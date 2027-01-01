"""The ``punnett_square`` tool: genetic crosses with their gametes, square and ratios, drawn with TikZ."""

from __future__ import annotations

from typing import Any, Dict, List

from ...registry import register
from ...style import Parts, part, ruled, swatch, table_cell, wanted
from ...render.escape import safe_text
from ...words import both, colon, word
from .._base import BaseTool
from ..stereonet.schema import COLORS
from .engine import Locus, _frac, canonical, compute, facts, phenotype, ratio
from .schema import COLORS_PHEN, PunnettSpec

BLANK = r"\rule{1.4cm}{0.4pt}"
ROW_END = r" \\"


def allele_tex(lo: Locus, a: str) -> str:
    """An allele in italics, with the X chromosome and multiple alleles as superscripts."""
    if lo.x_linked:
        if a == "Y":
            return "Y"
        return r"X\textsuperscript{\textit{" + safe_text(a[1:]) + "}}"
    if len(a) > 1 and a[0].isalpha():
        return r"\textit{" + safe_text(a[0]) + r"}\textsuperscript{\textit{" + safe_text(a[1:]) + "}}"
    return r"\textit{" + safe_text(a) + "}"


def genotype_tex(loci: List[Locus], pairs) -> str:
    return r"\,".join(allele_tex(lo, a) + allele_tex(lo, b) for lo, (a, b) in zip(loci, pairs))


def gamete_tex(loci: List[Locus], alleles) -> str:
    return "".join(allele_tex(lo, a) for lo, a in zip(loci, alleles))


class _Square:
    def __init__(self, spec: PunnettSpec) -> None:
        self.spec = spec
        self.c = compute(spec)
        rows, cols = len(self.c.gametes[0]), len(self.c.gametes[1])
        n = max(rows, cols)
        self.size = spec.cell or (2.0 if n <= 2 else 1.75 if n <= 4 else 1.4)
        self.rows, self.cols = rows, cols
        self.colors = {ph: COLORS[COLORS_PHEN[i % len(COLORS_PHEN)]] for i, (ph, _f) in enumerate(self.c.phenotypes)}

    def draw(self) -> str:
        spec, c, s = self.spec, self.c, self.size
        loci = c.loci
        show = spec.show
        out = Parts([r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily]"])
        W, H = self.cols * s, self.rows * s
        gametes = wanted("gametes", show.gametes)
        hg = 0.95 if gametes else 0.0  # header band for the gametes
        # cells
        for cl in c.cells:
            x0, y0 = cl.col * s, -cl.row * s
            if not spec.statement and wanted("colors", show.colors):
                with part("colors", cl.phenotype):
                    out.append(rf"\fill[{self.colors[cl.phenotype]}!14!white] ({x0:.3f},{y0:.3f}) rectangle "
                               rf"({x0 + s:.3f},{y0 - s:.3f});")
            if not spec.statement:
                cx, cy = x0 + s / 2, y0 - s / 2
                gt = genotype_tex(loci, cl.genotype)
                if wanted("phenotypes", show.phenotypes):
                    with part("genotypes", cl.text):
                        out.append(rf"\node[font=\small] at ({cx:.3f},{cy + 0.17 * s:.3f}) {{{gt}}};")
                    with part("phenotypes", f"phenotype_{cl.phenotype}"):
                        out.append(rf"\node[font=\tiny\sffamily, text={self.colors[cl.phenotype]}!60!black, align=center, "
                                   rf"text width={s - 0.12:.2f}cm] at ({cx:.3f},{cy - 0.2 * s:.3f}) "
                                   rf"{{{safe_text(both(cl.phenotype))}}};")
                else:
                    with part("genotypes", cl.text):
                        out.append(rf"\node[font=\small] at ({cx:.3f},{cy:.3f}) {{{gt}}};")
                if wanted("probabilities", show.probabilities):
                    with part("probabilities"):
                        out.append(rf"\node[font=\tiny, anchor=north east, text=black!55, inner sep=1.5pt] at "
                                   rf"({x0 + s:.3f},{y0:.3f}) {{{_frac(cl.prob)}}};")
        with part("grid"):
            out.append(rf"\draw[line width=0.5pt, black!70] (0,0) grid[step={s:.3f}] ({W:.3f},{-H:.3f});")
        with part("frame"):
            out.append(rf"\draw[line width=1pt] (0,0) rectangle ({W:.3f},{-H:.3f});")
        # gametes
        if gametes:
            for j, g in enumerate(c.gametes[1]):
                x = (j + 0.5) * s
                with part("gametes", "".join(g.alleles)):
                    out.append(rf"\node[draw, rounded corners=5pt, fill=white, font=\small, minimum height=0.5cm, "
                               rf"inner xsep=4pt] at ({x:.3f},{0.42:.3f}) {{{gamete_tex(loci, g.alleles)}}};")
                with part("gametes", "frequencies"):
                    out.append(rf"\node[font=\tiny, text=black!60] at ({x:.3f},{0.82:.3f}) {{{_frac(g.freq)}}};")
            for i, g in enumerate(c.gametes[0]):
                y = -(i + 0.5) * s
                with part("gametes", "".join(g.alleles)):
                    out.append(rf"\node[draw, rounded corners=5pt, fill=white, font=\small, minimum height=0.5cm, "
                               rf"inner xsep=4pt, anchor=east] at (-0.18,{y:.3f}) {{{gamete_tex(loci, g.alleles)}}};")
                with part("gametes", "frequencies"):
                    out.append(rf"\node[font=\tiny, text=black!60, anchor=north east] at (-0.18,{y - 0.27:.3f}) "
                               rf"{{{_frac(g.freq)}}};")
        # parents
        p1, p2 = c.parents
        g1 = genotype_tex(loci, [canonical(lo, p1.pairs[lo.key]) for lo in loci])
        g2 = genotype_tex(loci, [canonical(lo, p2.pairs[lo.key]) for lo in loci])
        with part("parents", "parent_2"):
            out.append(rf"\node[font=\small\bfseries\sffamily, anchor=south] at ({W / 2:.3f},{hg + 0.15:.3f}) "
                       rf"{{{word('Gametes of')} {safe_text(word(p2.label))} ({g2})}};")
        left = -1.25 if gametes else -0.2
        with part("parents", "parent_1"):
            out.append(rf"\node[font=\small\bfseries\sffamily, rotate=90, anchor=south] at ({left - 0.1:.3f},{-H / 2:.3f}) "
                       rf"{{{word('Gametes of')} {safe_text(word(p1.label))} ({g1})}};")
        title = spec.title
        if title is None:
            title = rf"{safe_text(word(p1.label))} {g1} $\times$ {safe_text(word(p2.label))} {g2}"
        else:
            title = safe_text(title)
        with part("title"):
            out.append(rf"\node[font=\bfseries\sffamily, anchor=south] at ({W / 2:.3f},{hg + 0.75:.3f}) {{{title}}};")
        # ratios
        if wanted("ratios", show.ratios):
            with part("ratios"):
                out.append(rf"\node[anchor=north west, font=\footnotesize\sffamily, inner sep=0pt] at ({W + 0.6:.3f},0) "
                           "{" + self.table() + "};")
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)

    def table(self) -> str:
        spec, c = self.spec, self.c
        loci = c.loci
        rows = [r"\begin{tabular}{@{}l l@{}}", rf"\textbf{{{word('Genotype')}}} & \textbf{{{word('Probability')}}}" + ROW_END, r"\hline"]
        by_text = {cl.text: cl.genotype for cl in c.cells}
        for g, f in c.genotypes:
            if spec.statement:
                rows.append(f"{BLANK} & {BLANK}" + ROW_END)
            else:
                rows.append(" & ".join((table_cell(genotype_tex(loci, by_text[g]), "ratios", "genotypes", g),
                                         table_cell(f"${_frac(f)}$", "ratios", "probabilities", g))) + ROW_END)
        rows.append(r"\noalign{\vspace{6pt}}")
        rows.append(rf"\textbf{{{word('Phenotype')}}} & \textbf{{{word('Probability')}}}" + ROW_END)
        rows.append(r"\hline")
        if spec.statement:
            for _ in c.phenotypes:
                rows.append(f"{BLANK} & {BLANK}" + ROW_END)
        else:
            for ph, f in c.phenotypes:
                sw = (swatch(rf"\tikz[baseline=-0.6ex]{{\fill[{self.colors[ph]}!35!white, draw={self.colors[ph]}] "
                      r"(0,-0.1) rectangle (0.25,0.12);}", "colors", ph) + r"\ " if wanted("colors", spec.show.colors) else "")
                name = table_cell(safe_text(both(ph)), "ratios", "phenotypes", f"phenotype_{ph}")
                rows.append(f"{sw}{name} & {table_cell(f'${_frac(f)}$', 'ratios', 'probabilities')}" + ROW_END)
        rows.append(r"\noalign{\vspace{6pt}}")
        gr = ":".join(map(str, ratio([f for _g, f in c.genotypes])))
        pr = ":".join(map(str, ratio([f for _p, f in c.phenotypes])))
        if spec.statement:
            gr = pr = BLANK
        rows.append(rf"\multicolumn{{2}}{{@{{}}l}}{{{word('Genotypic ratio')}{colon()} {gr}}}" + ROW_END)
        rows.append(rf"\multicolumn{{2}}{{@{{}}l}}{{{word('Phenotypic ratio')}{colon()} {pr}}}" + ROW_END)
        rows.append(r"\end{tabular}")
        return ruled("\n".join(rows))


@register
class PunnettSquareTool(BaseTool):
    name = "punnett_square"
    reads_tikz = True
    aliases = ("punnett", "genetic_cross", "cross", "monohybrid_cross", "dihybrid_cross", "echiquier_de_croisement",
               "echiquier_de_punnett", "tableau_de_croisement")
    domain = "biology"
    summary = ("Punnett squares of genetic crosses: gametes, offspring, genotypic and phenotypic ratios, with "
               "dominance, incomplete dominance, codominance, multiple alleles and X-linked genes")
    spec_model = PunnettSpec

    def to_tikz(self, spec: Any) -> str:
        return _Square(self.validate(spec)).draw()

    def facts(self, spec: Any) -> Dict[str, Any]:
        return facts(self.validate(spec))
