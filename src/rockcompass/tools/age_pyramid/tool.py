"""The ``age_pyramid`` tool: population pyramids by age and sex, drawn with TikZ."""

from __future__ import annotations

from typing import Any, Dict, List

from ...registry import register
from ...style import Parts, part, ruled, swatch, table_cell, wanted
from ...render.escape import safe_text
from ...words import decimal, word
from .._base import BaseTool
from ..climate_chart.engine import nice_step
from ..stereonet.schema import COLORS, parse_color
from .engine import facts
from .schema import PyramidSpec

GAP = 1.4  # width of the column of ages between the two halves, in cm


def _num(v: float) -> str:
    return decimal(_plain(v))


def _plain(v: float) -> str:
    if abs(v - round(v)) < 1e-9:
        return f"{int(round(v)):,}".replace(",", r"\,")
    if abs(v) >= 100:
        return f"{v:,.0f}".replace(",", r"\,")
    return f"{v:.1f}" if abs(v) >= 1 else f"{v:.2f}"


class _Pyramid:
    def __init__(self, spec: PyramidSpec) -> None:
        self.spec = spec
        self.labels = spec.group_labels()
        self.n = len(self.labels)
        total = sum(spec.male) + sum(spec.female)
        self.percent = spec.display == "percent" or (spec.display == "auto" and spec.unit == "percent")
        conv = (lambda v: 100 * v / total) if self.percent and spec.unit == "count" else (lambda v: v)
        if spec.display == "count" and spec.unit == "percent":
            conv = (lambda v: v)
        self.m = [conv(v) for v in spec.male]
        self.f = [conv(v) for v in spec.female]
        self.cm = self.cf = None
        if spec.compare is not None:
            ctot = sum(spec.compare.male) + sum(spec.compare.female)
            cconv = (lambda v: 100 * v / ctot) if self.percent and spec.unit == "count" else (lambda v: v)
            self.cm = [cconv(v) for v in spec.compare.male]
            self.cf = [cconv(v) for v in spec.compare.female]
        vmax = max(self.m + self.f + (self.cm or []) + (self.cf or []))
        self.step = nice_step(vmax, 4)
        k = int(vmax / self.step - 1e-9) + 1
        self.top = k * self.step
        self.hw = (spec.width - GAP) / 2
        self.h = spec.height / self.n
        self.col = [COLORS[parse_color(c)] for c in spec.colors]

    def xm(self, v: float) -> float:
        return -GAP / 2 - v / self.top * self.hw

    def xf(self, v: float) -> float:
        return GAP / 2 + v / self.top * self.hw

    @staticmethod
    def side(side: str) -> str:
        return "male" if side == "left" else "female"

    def draw(self) -> str:
        spec, show = self.spec, self.spec.show
        n, h, hw = self.n, self.h, self.hw
        H = n * h
        filled = not spec.statement
        out = Parts([r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily]"])
        # grid and axis
        k = int(round(self.top / self.step))
        for j in range(k + 1):
            v = j * self.step
            for x in (self.xm(v), self.xf(v)):
                if wanted("grid", show.grid) and j > 0:
                    with part("grid"):
                        out.append(rf"\draw[black!12] ({x:.3f},0) -- ({x:.3f},{H:.3f});")
                with part("axis", "tick_labels"):
                    out.append(rf"\draw ({x:.3f},0) -- ({x:.3f},-0.1) node[below, font=\footnotesize] {{{_num(v)}}};")
        with part("axis"):
            out.append(rf"\draw[line width=0.7pt] ({self.xm(self.top):.3f},0) -- ({self.xm(0):.3f},0);")
            out.append(rf"\draw[line width=0.7pt] ({self.xf(0):.3f},0) -- ({self.xf(self.top):.3f},0);")
        unit = r"\% " + word("of the population") if self.percent else word("Population")
        if not self.percent and spec.unit_label:
            unit += f" ({safe_text(spec.unit_label)})"
        with part("axis", "axis_title"):
            out.append(rf"\node[font=\small] at (0,-0.85) {{{unit}}};")
        # ages
        for i, lab in enumerate(self.labels):
            with part("ages", f"age_{lab}"):
                out.append(rf"\node[font=\scriptsize] at (0,{(i + 0.5) * h:.3f}) {{{safe_text(lab)}}};")
        with part("age_title"):
            out.append(rf"\node[font=\scriptsize\bfseries, anchor=south] at (0,{H + 0.05:.3f}) {{Age}};")
        with part("male", "male_title"):
            out.append(rf"\node[font=\small\bfseries, text={self.col[0]}!80!black, anchor=south] at "
                       rf"({-GAP / 2 - hw / 2:.3f},{H + 0.05:.3f}) {{{safe_text(word(spec.labels[0]))}}};")
        with part("female", "female_title"):
            out.append(rf"\node[font=\small\bfseries, text={self.col[1]}!80!black, anchor=south] at "
                       rf"({GAP / 2 + hw / 2:.3f},{H + 0.05:.3f}) {{{safe_text(word(spec.labels[1]))}}};")
        if filled:
            bh = 0.86 * h
            for i in range(n):
                y0 = i * h + (h - bh) / 2
                for v, x, c, side in ((self.m[i], self.xm(self.m[i]), self.col[0], "left"),
                                      (self.f[i], self.xf(self.f[i]), self.col[1], "right")):
                    x0 = -GAP / 2 if side == "left" else GAP / 2
                    with part("bars", self.side(side), f"age_{self.labels[i]}", f"{self.side(side)}_{self.labels[i]}"):
                        if v > 0:
                            out.append(rf"\fill[{c}!45!white, draw={c}!75!black, line width=0.3pt] ({x0:.3f},{y0:.3f}) "
                                       rf"rectangle ({x:.3f},{y0 + bh:.3f});")
                    if wanted("values", show.values):
                        with part(self.side(side), "values"):
                            out.append(rf"\node[{side}, font=\tiny, inner sep=1.5pt] at ({x:.3f},{y0 + bh / 2:.3f}) "
                                       rf"{{{_num(v)}}};")
            if self.cm is not None:
                for vals, fx in ((self.cm, self.xm), (self.cf, self.xf)):
                    pts = []
                    for i, v in enumerate(vals):
                        pts.append(f"({fx(v):.3f},{i * h:.3f})")
                        pts.append(f"({fx(v):.3f},{(i + 1) * h:.3f})")
                    with part("comparison"):
                        out.append(r"\draw[black, line width=1.1pt] " + " -- ".join(pts) + ";")
        # title and summary
        yt = H + 0.6
        if wanted("summary", show.summary) and filled:
            with part("summary"):
                out.append(rf"\node[anchor=south, font=\footnotesize, text=black!70] at (0,{yt:.3f}) "
                           rf"{{{self._summary()}}};")
            yt += 0.42
        if spec.subtitle:
            with part("subtitle"):
                out.append(rf"\node[anchor=south, font=\small] at (0,{yt:.3f}) {{{safe_text(spec.subtitle)}}};")
            yt += 0.45
        if spec.title:
            with part("title"):
                out.append(rf"\node[anchor=south, font=\bfseries] at (0,{yt:.3f}) {{{safe_text(spec.title)}}};")
        if filled and wanted("legend", show.legend) and self.cm is not None:
            male = swatch(rf"\tikz\fill[{self.col[0]}!45!white, draw={self.col[0]}!75!black] (0,0) rectangle "
                          "(0.25,0.2);", "bars", "male")
            female = swatch(rf"\tikz\fill[{self.col[1]}!45!white, draw={self.col[1]}!75!black] (0,0) rectangle "
                            "(0.25,0.2);", "bars", "female")
            line = swatch(r"\tikz\draw[line width=1.1pt] (0,0.1) -- (0.4,0.1);", "comparison")
            with part("legend"):
                out.append(rf"\node[font=\scriptsize] at (0,-1.4) {{{male}\,{female} "
                           rf"{safe_text(spec.subtitle or word('Population'))}\quad {line} {safe_text(spec.compare.label)}}};")
        if wanted("table", show.table) or spec.statement:
            with part("table"):
                out.append(self._table(H))
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)

    def _summary(self) -> str:
        f = facts(self.spec)
        parts, share = [], (f["percent_under_15"], f["percent_65_and_over"], f["median_age"])
        if self.spec.unit == "count":
            t = _num(f["total"])
            if self.spec.unit_label:
                t += " " + safe_text(self.spec.unit_label)
            parts.append(word("total") + " " + t)
        parts.append(rf"{decimal(f'{share[0]:.1f}')}\,\% {word('under 15')}")
        parts.append(rf"{decimal(f'{share[1]:.1f}')}\,\% {word('aged 65 and over')}")
        parts.append(rf"{word('median age')} {decimal(f'{share[2]:.1f}')}")
        if f["sex_ratio"] is not None:
            parts.append(rf"{f['sex_ratio']:.0f} {word('males per 100 females')}")
        return r" \textperiodcentered{} ".join(parts)

    def _table(self, H: float) -> str:
        spec = self.spec
        unit = r"\%" if spec.unit == "percent" else (safe_text(spec.unit_label) if spec.unit_label else "")
        male, female = (table_cell(safe_text(word(t)), "table", "header", s) for t, s in zip(spec.labels, ("male", "female")))
        head = rf"{table_cell(word('Age'), 'table', 'header')} & {male} & {female} \\ \hline"
        rows = [" & ".join((table_cell(safe_text(a), "table", "ages", f"age_{a}"),
                            table_cell(_num(m), "table", "cells", "male", f"male_{a}"),
                            table_cell(_num(f), "table", "cells", "female", f"female_{a}"))) + r" \\" for a, m, f in
                zip(reversed(self.labels), reversed(spec.male), reversed(spec.female))]
        tab = r"\begin{tabular}{l|rr}" + head + " ".join(rows) + r"\hline " + word("Total") + " & " + _num(sum(spec.male)) + " & " + \
            _num(sum(spec.female)) + r"\end{tabular}"
        tab = ruled(tab)
        if unit:
            tab = r"\begin{tabular}{c}{\scriptsize (" + unit + r")}\\" + tab + r"\end{tabular}"
        x = GAP / 2 + self.hw + 0.6
        return rf"\node[anchor=west, font=\scriptsize] at ({x:.3f},{H / 2:.3f}) {{{tab}}};"


@register
class AgePyramidTool(BaseTool):
    name = "age_pyramid"
    reads_tikz = True
    aliases = ("population_pyramid", "age_sex_pyramid", "pyramid", "pyramide_des_ages", "demographic_pyramid")
    domain = "geography"
    layout_strategy = "width"
    layout_width_field = "width"
    layout_height_field = "height"
    summary = ("Population pyramids by age and sex, in counts or per cent, with the shares under 15 and over 65, "
               "dependency ratio, median age and sex ratio, and the outline of another year to compare")
    spec_model = PyramidSpec

    def to_tikz(self, spec: Any) -> str:
        return _Pyramid(self.validate(spec)).draw()

    def facts(self, spec: Any) -> Dict[str, Any]:
        return facts(self.validate(spec))
