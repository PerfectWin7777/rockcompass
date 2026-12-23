"""The ``age_pyramid`` tool: population pyramids by age and sex, drawn with TikZ."""

from __future__ import annotations

from typing import Any, Dict, List

from ...registry import register
from ...render.escape import safe_text
from .._base import BaseTool
from ..climate_chart.engine import nice_step
from ..stereonet.schema import COLORS, parse_color
from .engine import facts
from .schema import PyramidSpec

GAP = 1.4  # width of the column of ages between the two halves, in cm


def _num(v: float) -> str:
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

    def draw(self) -> str:
        spec, show = self.spec, self.spec.show
        n, h, hw = self.n, self.h, self.hw
        H = n * h
        filled = not spec.statement
        out = [r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily]"]
        # grid and axis
        k = int(round(self.top / self.step))
        for j in range(k + 1):
            v = j * self.step
            for x in (self.xm(v), self.xf(v)):
                if show.grid and j > 0:
                    out.append(rf"\draw[black!12] ({x:.3f},0) -- ({x:.3f},{H:.3f});")
                out.append(rf"\draw ({x:.3f},0) -- ({x:.3f},-0.1) node[below, font=\footnotesize] {{{_num(v)}}};")
        out.append(rf"\draw[line width=0.7pt] ({self.xm(self.top):.3f},0) -- ({self.xm(0):.3f},0);")
        out.append(rf"\draw[line width=0.7pt] ({self.xf(0):.3f},0) -- ({self.xf(self.top):.3f},0);")
        unit = r"\% of the population" if self.percent else "Population"
        if not self.percent and spec.unit_label:
            unit += f" ({safe_text(spec.unit_label)})"
        out.append(rf"\node[font=\small] at (0,-0.85) {{{unit}}};")
        # ages
        for i, lab in enumerate(self.labels):
            out.append(rf"\node[font=\scriptsize] at (0,{(i + 0.5) * h:.3f}) {{{safe_text(lab)}}};")
        out.append(rf"\node[font=\scriptsize\bfseries, anchor=south] at (0,{H + 0.05:.3f}) {{Age}};")
        out.append(rf"\node[font=\small\bfseries, text={self.col[0]}!80!black, anchor=south] at "
                   rf"({-GAP / 2 - hw / 2:.3f},{H + 0.05:.3f}) {{{safe_text(spec.labels[0])}}};")
        out.append(rf"\node[font=\small\bfseries, text={self.col[1]}!80!black, anchor=south] at "
                   rf"({GAP / 2 + hw / 2:.3f},{H + 0.05:.3f}) {{{safe_text(spec.labels[1])}}};")
        if filled:
            bh = 0.86 * h
            for i in range(n):
                y0 = i * h + (h - bh) / 2
                for v, x, c, side in ((self.m[i], self.xm(self.m[i]), self.col[0], "left"),
                                      (self.f[i], self.xf(self.f[i]), self.col[1], "right")):
                    x0 = -GAP / 2 if side == "left" else GAP / 2
                    if v > 0:
                        out.append(rf"\fill[{c}!45!white, draw={c}!75!black, line width=0.3pt] ({x0:.3f},{y0:.3f}) "
                                   rf"rectangle ({x:.3f},{y0 + bh:.3f});")
                    if show.values:
                        out.append(rf"\node[{side}, font=\tiny, inner sep=1.5pt] at ({x:.3f},{y0 + bh / 2:.3f}) "
                                   rf"{{{_num(v)}}};")
            if self.cm is not None:
                for vals, fx in ((self.cm, self.xm), (self.cf, self.xf)):
                    pts = []
                    for i, v in enumerate(vals):
                        pts.append(f"({fx(v):.3f},{i * h:.3f})")
                        pts.append(f"({fx(v):.3f},{(i + 1) * h:.3f})")
                    out.append(r"\draw[black, line width=1.1pt] " + " -- ".join(pts) + ";")
        # title and summary
        yt = H + 0.6
        if show.summary and filled:
            out.append(rf"\node[anchor=south, font=\footnotesize, text=black!70] at (0,{yt:.3f}) "
                       rf"{{{self._summary()}}};")
            yt += 0.42
        if spec.subtitle:
            out.append(rf"\node[anchor=south, font=\small] at (0,{yt:.3f}) {{{safe_text(spec.subtitle)}}};")
            yt += 0.45
        if spec.title:
            out.append(rf"\node[anchor=south, font=\bfseries] at (0,{yt:.3f}) {{{safe_text(spec.title)}}};")
        if filled and show.legend and self.cm is not None:
            out.append(rf"\node[font=\scriptsize] at (0,-1.4) {{\tikz\fill[{self.col[0]}!45!white, "
                       rf"draw={self.col[0]}!75!black] (0,0) rectangle (0.25,0.2);\,\tikz\fill[{self.col[1]}!45!white,"
                       rf" draw={self.col[1]}!75!black] (0,0) rectangle (0.25,0.2); "
                       rf"{safe_text(spec.subtitle or 'Population')}\quad "
                       rf"\tikz\draw[line width=1.1pt] (0,0.1) -- (0.4,0.1); {safe_text(spec.compare.label)}}};")
        if show.table or spec.statement:
            out.append(self._table(H))
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)

    def _summary(self) -> str:
        f = facts(self.spec)
        parts = []
        if self.spec.unit == "count":
            t = _num(f["total"])
            if self.spec.unit_label:
                t += " " + safe_text(self.spec.unit_label)
            parts.append("total " + t)
        parts.append(rf"{f['percent_under_15']:.1f}\,\% under 15")
        parts.append(rf"{f['percent_65_and_over']:.1f}\,\% aged 65 and over")
        parts.append(rf"median age {f['median_age']:.1f}")
        if f["sex_ratio"] is not None:
            parts.append(rf"{f['sex_ratio']:.0f} males per 100 females")
        return r" \textperiodcentered{} ".join(parts)

    def _table(self, H: float) -> str:
        spec = self.spec
        unit = r"\%" if spec.unit == "percent" else (safe_text(spec.unit_label) if spec.unit_label else "")
        head = rf"Age & {safe_text(spec.labels[0])} & {safe_text(spec.labels[1])} \\ \hline"
        rows = [f"{safe_text(a)} & {_num(m)} & {_num(f)} " + r"\\" for a, m, f in
                zip(reversed(self.labels), reversed(spec.male), reversed(spec.female))]
        tab = r"\begin{tabular}{l|rr}" + head + " ".join(rows) + r"\hline Total & " + _num(sum(spec.male)) + " & " + \
            _num(sum(spec.female)) + r"\end{tabular}"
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
