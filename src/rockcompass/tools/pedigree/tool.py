"""The ``pedigree`` tool: family trees with the analysis of the mode of inheritance, drawn with TikZ."""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional

from ...registry import register
from ...style import Parts, ink, part, ruled, table_cell, wanted
from ...render.escape import safe_text
from ...words import colon, sentence, word
from .._base import BaseTool
from ..stereonet.schema import COLORS, parse_color
from .engine import MODE_NAMES, Layout, Problem, analyse, facts, genotype_label, roman
from .schema import MODES, PedigreeSpec

D = 1.3   # horizontal unit (cm)
V = 2.2   # distance between generations (cm)
S = 0.6   # size of a symbol (cm)


def _allele(a: str) -> str:
    return r"\_" if a == "_" else r"\textit{" + safe_text(a) + "}"


def geno_tex(label: str) -> str:
    """A genotype label such as 'Aa', 'A_', 'XAXa', 'XAX_' or 'AA/Aa' in TeX."""
    parts = []
    for part in label.split("/"):
        if part.startswith("X"):
            toks = re.findall(r"X([^XY]+)|(Y)", part)
            out = ""
            for x, y in toks:
                out += "Y" if y else r"X\textsuperscript{" + _allele(x) + "}"
            parts.append(out)
        elif part == "?":
            parts.append("?")
        else:
            parts.append("".join(_allele(ch) for ch in part))
    return "/".join(parts)


class _Tree:
    def __init__(self, spec: PedigreeSpec) -> None:
        self.spec = spec
        self.L = Layout(spec)
        self.analysis = analyse(spec, self.L.number)
        self.genotypes: Optional[Dict[str, List[str]]] = None
        if spec.inheritance:
            self.genotypes = Problem(spec, spec.inheritance).possible_genotypes()
        self.fill = COLORS[parse_color(spec.color)]
        style = spec.show.carrier_style
        if style == "auto":
            style = "dot" if (spec.inheritance or "").startswith("x_linked") else "half"
        self.carrier_style = style

    def xy(self, i: str):
        return self.L.x[i] * D, -self.L.gen[i] * V

    # symbols
    def shape(self, sex: str, x: float, y: float, s: float = S) -> str:
        h = s / 2
        if sex == "male":
            return f"({x - h:.3f},{y - h:.3f}) rectangle ({x + h:.3f},{y + h:.3f})"
        if sex == "female":
            return f"({x:.3f},{y:.3f}) circle ({h:.3f})"
        return f"({x - h:.3f},{y:.3f}) -- ({x:.3f},{y + h:.3f}) -- ({x + h:.3f},{y:.3f}) -- ({x:.3f},{y - h:.3f}) -- cycle"

    def symbol(self, sex: str, x: float, y: float, affected: bool, carrier: bool, deceased: bool,
               s: float = S) -> List[str]:
        out = Parts()
        shp = self.shape(sex, x, y, s)
        if affected:
            with part("affected"), ink("affected"):
                out.append(rf"\filldraw[fill={self.fill}, draw=black, line width=0.8pt] {shp};")
        else:
            with part(sex):
                out.append(rf"\filldraw[fill=white, draw=black, line width=0.8pt] {shp};")
            if carrier:
                with part("carriers"), ink("carriers"):
                    if self.carrier_style == "dot":
                        out.append(rf"\fill[{self.fill}] ({x:.3f},{y:.3f}) circle ({s * 0.13:.3f});")
                    else:
                        out.append(rf"\begin{{scope}}\clip {shp};\fill[{self.fill}] ({x - s:.3f},{y - s:.3f}) rectangle "
                                   rf"({x:.3f},{y + s:.3f});\end{{scope}}")
                        out.append(rf"\draw[line width=0.8pt] {shp};")
        if deceased:
            with part("deceased"):
                out.append(rf"\draw[line width=0.8pt] ({x - 0.75 * s:.3f},{y - 0.75 * s:.3f}) -- "
                           rf"({x + 0.75 * s:.3f},{y + 0.75 * s:.3f});")
        return out

    def draw(self) -> str:
        spec, L = self.spec, self.L
        show = spec.show
        by = {p.id: p for p in spec.individuals}
        out = Parts([r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily]"])
        h = S / 2
        cons = {frozenset(c.partners) for c in spec.couples if c.consanguineous}
        # couples and descent lines
        for a, b in L.unions:
            (xa, ya), (xb, yb) = self.xy(a), self.xy(b)
            if xa > xb:
                (xa, ya), (xb, yb) = (xb, yb), (xa, ya)
            if frozenset((a, b)) in cons:
                for d in (0.06, -0.06):
                    with part("couples", "consanguineous"):
                        out.append(rf"\draw[line width=0.8pt] ({xa + h:.3f},{ya + d:.3f}) -- ({xb - h:.3f},{yb + d:.3f});")
            else:
                with part("couples"):
                    out.append(rf"\draw[line width=0.8pt] ({xa + h:.3f},{ya:.3f}) -- ({xb - h:.3f},{yb:.3f});")
            kids = L.children.get(frozenset((a, b)), [])
            if not kids:
                continue
            xm, ym = (xa + xb) / 2, (ya + yb) / 2
            yk = max(self.xy(k)[1] for k in kids)
            ys = yk + h + 0.45
            xs = [self.xy(k)[0] for k in kids]
            with part("descent"):
                out.append(rf"\draw[line width=0.8pt] ({xm:.3f},{ym:.3f}) -- ({xm:.3f},{ys:.3f});")
                lo, hi = min(xs + [xm]), max(xs + [xm])
                if hi - lo > 1e-6:
                    out.append(rf"\draw[line width=0.8pt] ({lo:.3f},{ys:.3f}) -- ({hi:.3f},{ys:.3f});")
            with part("descent"):
                for k in kids:
                    xk, yk2 = self.xy(k)
                    out.append(rf"\draw[line width=0.8pt] ({xk:.3f},{ys:.3f}) -- ({xk:.3f},{yk2 + h:.3f});")
        # individuals
        show_geno = show.genotypes
        if show_geno == "auto":
            show_geno = "deduced" if (spec.inheritance and not spec.statement) else "given"
        if spec.statement and show_geno == "deduced":
            show_geno = "given"
        for p in spec.individuals:
            x, y = self.xy(p.id)
            with part("individuals", p.id):
                out += self.symbol(p.sex, x, y, p.affected, p.carrier, p.deceased)
            if p.proband:
                with part("proband"):
                    out.append(rf"\draw[-{{Stealth[length=2.2mm]}}, line width=1pt] ({x - h - 0.55:.3f},{y - h - 0.4:.3f}) -- "
                               rf"({x - h - 0.06:.3f},{y - h + 0.02:.3f});")
            lines = []
            if wanted("numbers", show.numbers):
                lines.append(r"{\scriptsize " + table_cell(L.number[p.id].split("-")[1], "numbers") + "}")
            if wanted("names", show.names) and p.name:
                lines.append(r"{\scriptsize " + table_cell(safe_text(p.name), "names", f"name_{p.id}") + "}")
            g = None
            if show_geno == "given" and p.genotype:
                g = p.genotype
            elif show_geno == "deduced":
                if p.genotype:
                    g = p.genotype
                elif self.genotypes is not None:
                    g = genotype_label(spec.inheritance, self.genotypes[p.id], spec.symbol) or None
            if g:
                lines.append(r"{\footnotesize\rmfamily " + table_cell(geno_tex(g), "genotypes", f"genotype_{p.id}") + "}")
            if lines:
                with part("individuals", f"label_{p.id}"):
                    out.append(rf"\node[anchor=north, align=center, inner sep=1pt] at ({x:.3f},{y - h - 0.06:.3f}) "
                               "{" + r"\\[-1pt] ".join(lines) + "};")
        xmax = max(L.x.values()) * D
        ymin = -(L.n_gen - 1) * V
        # generations
        if wanted("generations", show.generations):
            for g in range(L.n_gen):
                with part("generations", f"generation_{roman(g)}"):
                    out.append(rf"\node[font=\bfseries\sffamily, anchor=east] at ({-0.9:.3f},{-g * V:.3f}) {{{roman(g)}}};")
        # title
        if spec.title:
            with part("title"):
                out.append(rf"\node[font=\bfseries\sffamily, anchor=south] at ({xmax / 2:.3f},{0.75:.3f}) "
                           rf"{{{safe_text(spec.title)}}};")
        # legend
        if wanted("legend", show.legend):
            with part("legend"):
                out += self.legend(xmax + 1.6)
        # analysis
        an = show.analysis
        if an is None:
            an = not spec.inheritance and not spec.statement
        if spec.statement:
            an = False
        y_low = ymin - h - (1.25 if show_geno != "none" else 0.85)
        if an:
            with part("analysis"):
                out.append(rf"\node[anchor=north west, font=\footnotesize\sffamily, inner sep=0pt] at (-1.4,{y_low:.3f}) "
                           "{" + self.table() + "};")
        elif spec.inheritance and not spec.statement:
            info = self.analysis[spec.inheritance]
            txt = word("Mode of inheritance") + colon() + " " + word(MODE_NAMES[spec.inheritance])
            if not info["possible"]:
                txt += r" \textendash{} " + word("this tree cannot be explained by it") + colon() + " " + safe_text(sentence(info["reason"]))
            with part("mode"):
                out.append(rf"\node[anchor=north west, font=\footnotesize\sffamily, inner sep=0pt, align=flush left, text width={max(xmax + 1.4, 8):.2f}cm] "
                           rf"at (-1.4,{y_low:.3f}) {{{txt}}};")
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)

    def legend(self, x0: float) -> List[str]:
        spec = self.spec
        ppl = spec.individuals
        trait = safe_text(spec.trait) if spec.trait else word("the trait")
        items = []
        sexes = [sx for sx in ("male", "female", "unknown") if any(p.sex == sx for p in ppl)]
        names = {"male": "male", "female": "female", "unknown": "sex unknown"}
        for sx in sexes:
            items.append((sx, False, False, False, word(f"unaffected {names[sx]}")))
        for sx in sexes:
            if any(p.sex == sx and p.affected for p in ppl):
                items.append((sx, True, False, False, word(names[sx] + " with {0}").format(trait)))
        for sx in sexes:
            if any(p.sex == sx and p.carrier for p in ppl):
                items.append((sx, False, True, False, word(f"carrier {names[sx]}")))
        if any(p.deceased for p in ppl):
            items.append(("unknown" if not sexes else sexes[0], False, False, True, word("deceased")))
        out = Parts()
        y = 0.25
        for sx, aff, car, dec, text in items:
            out += self.symbol(sx, x0, y, aff, car, dec, s=0.38)
            out.append(rf"\node[anchor=west, font=\footnotesize\sffamily] at ({x0 + 0.35:.3f},{y:.3f}) {{{text}}};")
            y -= 0.55
        if any(p.proband for p in ppl):
            with part("proband"):
                out.append(rf"\draw[-{{Stealth[length=2mm]}}, line width=1pt] ({x0 - 0.25:.3f},{y - 0.12:.3f}) -- "
                           rf"({x0 + 0.15:.3f},{y + 0.12:.3f});")
            out.append(rf"\node[anchor=west, font=\footnotesize\sffamily] at ({x0 + 0.35:.3f},{y:.3f}) {{{word('proband')}}};")
        return out

    def table(self) -> str:
        rows = [r"\begin{tabular}{@{}l l p{9cm}@{}}",
                " & ".join(rf"\textbf{{{word(t)}}}" for t in ("Mode of inheritance", "Possible", "Why not")) + r" \\", r"\hline"]
        for m in MODES:
            info = self.analysis[m]
            ok = word("yes" if info["possible"] else "no")
            why = "" if info["possible"] else safe_text(sentence(info["reason"]))
            rows.append(" & ".join(table_cell(t, "analysis", f"mode_{m}") for t in (word(MODE_NAMES[m]), ok, why)) + r" \\")
        rows.append(r"\end{tabular}")
        return ruled("\n".join(rows))


@register
class PedigreeTool(BaseTool):
    name = "pedigree"
    reads_tikz = True
    aliases = ("pedigree_chart", "family_tree", "genetic_pedigree", "pedigree_analysis", "arbre_genealogique",
               "pedigree_genetique")
    domain = "biology"
    summary = ("Pedigrees in genetics: generations laid out and numbered, standard symbols, the modes of "
               "inheritance that can explain the tree and the genotypes deduced for a chosen mode")
    spec_model = PedigreeSpec

    def to_tikz(self, spec: Any) -> str:
        return _Tree(self.validate(spec)).draw()

    def facts(self, spec: Any) -> Dict[str, Any]:
        t = _Tree(self.validate(spec))
        return facts(t.spec, t.L, t.analysis, t.genotypes)
