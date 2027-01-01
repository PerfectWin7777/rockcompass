"""The ``rose_diagram`` tool: roses of directions with computed classes and mean, drawn with TikZ."""

from __future__ import annotations

import math
from typing import Any, Dict, List

from ...registry import register
from ...style import Parts, part, swatch, table_cell, wanted
from ...render.escape import safe_text
from ...words import colon, decimal, word
from .._base import BaseTool
from ..stereonet.schema import COLORS
from .engine import _g, classes, facts, fmt_dir, radius_of, scale_max
from .schema import RoseSpec

BLANK = r"\rule{1.6cm}{0.4pt}"
ROW_END = r" \\"
ROWS = {"Classes": "class_width", "Modal class": "modal_class", "Mean direction": "mean",
        r"Mean resultant $\bar R$": "resultant"}


def _pt(az: float, r: float) -> str:
    a = math.radians(az)
    return f"({r * math.sin(a):.3f},{r * math.cos(a):.3f})"


class _Rose:
    def __init__(self, spec: RoseSpec) -> None:
        self.spec = spec
        self.res = classes(spec)
        self.outer, self.circles = scale_max(spec, self.res)

    def value(self, c) -> float:
        return c.percent if self.spec.unit == "percent" else c.count

    def draw(self) -> str:
        spec, res, R = self.spec, self.res, self.spec.radius
        show = spec.show
        color = COLORS[spec.color]
        out = Parts([r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily]",
                     rf"\colorlet{{rcrose}}{{{color}}}"])
        if wanted("spokes", show.spokes):
            for a in range(0, 180, 30):
                with part("spokes"):
                    out.append(rf"\draw[gray!45, line width=0.3pt] {_pt(a, R)} -- {_pt(a + 180, R)};")
        if wanted("circles", show.circles):
            for v in self.circles[:-1]:
                r = radius_of(v, self.outer, R, spec.scale)
                with part("circles"):
                    out.append(rf"\draw[gray!55, line width=0.35pt, dashed] (0,0) circle ({r:.3f});")
        # petals
        if not spec.statement:
            for c in res.classes:
                if c.count <= 0:
                    continue
                r = radius_of(self.value(c), self.outer, R, spec.scale)
                starts = [c.start, c.start + 180] if spec.axial else [c.start]
                for copy, s in enumerate(starts):
                    e = s + spec.bin_width
                    with part("petals", *(["modal_class"] if c in res.modal else []), f"petal_{c.start:g}"):
                        out.append(rf"\filldraw[fill=rcrose!40, draw=rcrose, line width=0.7pt, line join=round] (0,0) -- "
                                   rf"{_pt(s, r)} arc[start angle={90 - s:.3f}, end angle={90 - e:.3f}, radius={r:.3f}] "
                                   r"-- cycle;")
                    if wanted("values", show.values) and copy == 0 and r > 0.7:
                        mid = s + spec.bin_width / 2
                        with part("values", f"value_{c.start:g}"):
                            out.append(rf"\node[font=\scriptsize\sffamily, text=rcrose!70!black] at {_pt(mid, r + 0.25)} "
                                       rf"{{{_g(c.count)}}};")
            if wanted("mean", show.mean) and res.mean is not None:
                m = res.mean
                with part("mean"):
                    if spec.axial:
                        out.append(rf"\draw[black!80, line width=1.1pt, dashed] {_pt(m + 180, R + 0.15)} -- "
                                   rf"{_pt(m, R + 0.15)};")
                    else:
                        out.append(rf"\draw[black!80, line width=1.1pt, dashed, -{{Stealth[length=3mm]}}] (0,0) -- "
                                   rf"{_pt(m, R + 0.15)};")
        with part("outer_circle"):
            out.append(rf"\draw[line width=1pt] (0,0) circle ({R:.3f});")
        for a in range(0, 360, 10):
            L = 0.2 if a % 30 == 0 else 0.1
            with part("ticks"):
                out.append(rf"\draw[line width=0.5pt] {_pt(a, R)} -- {_pt(a, R + L)};")
        if wanted("azimuths", show.azimuths):
            for a in range(30, 360, 30):
                with part("azimuths", f"azimuth_{a}"):
                    out.append(rf"\node[font=\scriptsize\sffamily, text=black!75] at {_pt(a, R + 0.45)} {{{a}}};")
        with part("north"):
            out.append(rf"\node[font=\bfseries\sffamily, anchor=south] at (0,{R + 0.22:.3f}) {{N}};")
        if wanted("circles", show.circles):
            suffix = r"\,\%" if spec.unit == "percent" else ""
            for v in self.circles:
                r = min(radius_of(v, self.outer, R, spec.scale), R - 0.22)      # inside the outer circle, not across it
                with part("circles", "circle_labels"):
                    out.append(rf"\node[font=\tiny\sffamily, text=black!70, fill=white, inner sep=1pt, "
                               rf"fill opacity=0.8, text opacity=1] at {_pt(105, r)} {{{_g(v)}{suffix}}};")
        # table
        if wanted("table", show.table):
            rows = self.styled_rows(self.table())
            body = "\n".join(rows)
            with part("table"):
                out.append(rf"\node[anchor=north west, font=\small\sffamily, inner sep=0pt] at ({R + 0.9:.2f},{R:.2f}) "
                           rf"{{\renewcommand{{\arraystretch}}{{1.25}}\begin{{tabular}}{{@{{}}l l@{{}}}}"
                           f"\n{body}\n" + r"\end{tabular}};")
        if spec.statement:
            vals = ", ".join(fmt_dir(v) for v in spec.values[:120])
            more = f" ({word('and {0} more').format(len(spec.values) - 120)})" if len(spec.values) > 120 else ""
            with part("measurements"):
                out.append(rf"\node[anchor=north west, font=\small\sffamily, text width={2 * R + 0.5:.1f}cm, inner sep=0pt, "
                           rf"align=left] at ({-R:.2f},{-R - (0.85 if show.azimuths else 0.45):.2f}) {{\textbf{{{word('Measurements')}}}{colon()} {vals}{more}}};")
        if spec.title:
            with part("title"):
                out.append(rf"\node[font=\large\bfseries\sffamily, anchor=south] at (0,{R + 0.75:.2f}) "
                           rf"{{{safe_text(spec.title, max_length=80)}}};")
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)

    @staticmethod
    def styled_rows(rows: List[str]) -> List[str]:
        """Each line of the table answers to a name: ``modal_class``, ``mean``..."""
        out = []
        for row in rows:
            title, sep, value = row.partition(" & ")
            if not sep:
                out.append(row)
                continue
            name = ROWS.get(title, title)
            value = value[:-len(ROW_END)]
            value, _, sample = value.partition(" \\tikz")
            sample = f" {swatch(chr(92) + 'tikz' + sample, 'mean')}" if sample else ""
            out.append(f"{table_cell(word(title), 'table', name)} & {table_cell(value, 'table', name)}{sample}" + ROW_END)
        return out

    def table(self) -> List[str]:
        spec, res = self.spec, self.res
        st = spec.statement
        rows: List[str] = []
        if spec.label:
            rows.append(rf"\multicolumn{{2}}{{@{{}}l}}{{\textbf{{{safe_text(spec.label, max_length=40)}}}}}" + ROW_END)
        kind = word("axes, 0--180" if spec.axial else "directions, 0--360")
        rows.append(rf"Measurements & {res.n} ({kind})" + ROW_END)
        rows.append(rf"Classes & {spec.bin_width}$^\circ$" + ROW_END)
        unit = word("percent" if spec.unit == "percent" else "count")
        rows.append(rf"Scale & {unit}, {word('equal-area' if spec.scale == 'area' else 'linear')}" + ROW_END)
        if st:
            rows.append(rf"Modal class & {BLANK}" + ROW_END)
            rows.append(rf"Mean direction & {BLANK}" + ROW_END)
            return rows
        modal = ", ".join(f"{fmt_dir(c.start)}--{fmt_dir(c.end) if c.end < 360 else '360'}" for c in res.modal[:3])
        top = res.modal[0]
        share = rf"{_g(top.count)} ({decimal(f'{top.percent:.1f}')}\,\%)"
        rows.append(rf"Modal class & {modal}: {share}" + ROW_END)
        if res.mean is None:
            rows.append(f"Mean direction & {word('none')}" + ROW_END)
        else:
            mean = (rf"{fmt_dir(res.mean)}--{fmt_dir(res.mean + 180)}" if spec.axial else fmt_dir(res.mean))
            sample = r"\tikz[baseline=-0.6ex]{\draw[black!80, line width=1.1pt, dashed] (0,0) -- (0.45,0);}"
            rows.append(rf"Mean direction & {mean} {sample if spec.show.mean else ''}" + ROW_END)
        rows.append(rf"Mean resultant $\bar R$ & {decimal(f'{res.resultant:.2f}')}" + ROW_END)
        return rows


@register
class RoseDiagramTool(BaseTool):
    name = "rose_diagram"
    reads_tikz = True
    aliases = ("rose", "fracture_rose", "rose_of_directions", "direction_rose", "joint_rose", "rosette",
               "rose_des_directions", "rosace")
    domain = "geology"
    layout_strategy = "width"
    layout_width_field = "radius"
    summary = ("Rose diagrams of fractures, lineations or currents: counts and percentages per class, modal class, "
               "mean direction and resultant, linear or equal-area petals.")
    spec_model = RoseSpec

    def to_tikz(self, spec: RoseSpec) -> str:
        return _Rose(spec).draw()

    def facts(self, spec: RoseSpec) -> Dict[str, Any]:
        return facts(spec)
