"""The ``timeline`` tool: history timelines with periods and events, drawn with TikZ."""

from __future__ import annotations

import math
from typing import Any, Dict, List

from ...registry import register
from ...style import Parts, part, table_cell, wanted
from ...render.escape import safe_text
from ...words import word
from .._base import BaseTool
from .engine import BAND_GAP, BAND_H, BAND_Y0, CHAR, event_date_text, facts, layout, year_text
from .schema import COLORS, PALETTE, TimelineSpec


QUAD = r" \quad "


def _tex(text: str, n: int = 60) -> str:
    return safe_text(text, max_length=n)


def _year_tex(year: float, era: str) -> str:
    text = year_text(year, era)
    return text.replace("-", "$-$") if era == "signed" else text


class _Timeline:
    def __init__(self, spec: TimelineSpec) -> None:
        self.spec = spec
        self.show = spec.show
        self.lay = layout(spec)

    def draw(self) -> str:
        spec, lay, show = self.spec, self.lay, self.show
        W = spec.width
        period_names, period_years = wanted("period_names", show.period_names), wanted("period_years", show.period_years)
        out: List[str] = Parts([
            r"\begin{tikzpicture}[x=1cm, y=1cm, >={Stealth[length=3mm]}, font=\sffamily]",
            r"\tikzset{rc ribbon/.style={fill=gray!12, draw=gray!70, line width=0.9pt, rounded corners=2pt},"
            r" rc pin/.style={circle, fill, inner sep=0pt, minimum size=6pt, draw=white, line width=1.2pt},"
            r" rc label/.style={align=center, inner sep=2pt, font=\footnotesize\sffamily,"
            r" execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}}}",
        ])
        # Ribbon with the graduations
        with part("ribbon"):
            out.append(rf"\draw[rc ribbon] (-0.6,-0.3) rectangle ({W + 0.6:.2f},0.3);")
        with part("time_arrow"):
            out.append(rf"\draw[->, line width=1.4pt, gray!80!black] ({W + 0.6:.2f},0) -- ({W + 1.4:.2f},0) "
                       rf"node[right, font=\footnotesize\bfseries\sffamily] {{{word('Time')}}};")
        for year in lay.ticks:
            X = (year - spec.start) * lay.scale
            with part("ticks"):
                out.append(rf"\draw[line width=0.7pt, gray!70] ({X:.3f},-0.3) -- ({X:.3f},-0.17) ({X:.3f},0.17) -- ({X:.3f},0.3);")
            if wanted("graduations", show.graduations):
                with part("graduations", f"year_{abs(year):g}" + ("_bce" if year < 0 else "")):
                    out.append(rf"\node[font=\scriptsize\bfseries\sffamily, text=black!75, fill=gray!12, inner sep=1pt] "
                               rf"at ({X:.3f},0) {{{_year_tex(year, spec.era)}}};")

        # Stems first, so that the bands and the pins cover them
        for b in lay.events:
            e = spec.events[b.index]
            color = COLORS[e.color or "red"]
            y0 = -0.3 if b.side == "below" else 0.3
            with part("events", f"event_{b.number}", e.title, "stems"):
                out.append(rf"\draw[line width=0.9pt, dashed, {color}] ({b.x:.3f},{y0}) -- ({b.x:.3f},{b.y:.3f});")

        # Periods
        legend = []
        for band in lay.periods:
            p = spec.periods[band.index]
            color = COLORS[p.color or PALETTE[(band.number - 1) % len(PALETTE)]]
            y0 = BAND_Y0 + band.row * (BAND_H + BAND_GAP)
            y1 = y0 + BAND_H
            w = band.x1 - band.x0
            with part("periods", p.name):
                out.append(rf"\fill[{color}, rounded corners=3pt] ({band.x0:.3f},{y0:.2f}) rectangle "
                           rf"({band.x1:.3f},{y1:.2f});")
            for clipped, xe, sign in ((band.clipped_left, band.x0, -1), (band.clipped_right, band.x1, 1)):
                if clipped:
                    with part("periods", p.name):
                        out.append(rf"\draw[->, line width=1.1pt, {color}] ({xe:.3f},{(y0 + y1) / 2:.2f}) -- "
                                   rf"({xe + sign * 0.45:.3f},{(y0 + y1) / 2:.2f});")
            years = rf"{_year_tex(p.start, spec.era)}--{_year_tex(p.end, spec.era)}"
            name = _tex(p.name)
            name_lines = math.ceil(len(p.name) * CHAR / max(w - 0.2, 0.1))
            years_fit = len(year_text(p.start, spec.era) + year_text(p.end, spec.era)) * 0.13 + 0.45 <= w - 0.15
            fits = w >= 1.2 and name_lines <= 2 and (not period_years or (years_fit and name_lines + 1 <= 3))
            if period_names and fits:
                text = name + (rf"\\[-1pt]{{\scriptsize({years})}}" if period_years else "")
            else:
                text = rf"\textbf{{{band.number}}}"
                if period_names:
                    legend.append(rf"\textbf{{{band.number}}} {name}"
                                  + (rf" ({years})" if period_years else ""))
                elif period_years and w >= 2.4:
                    text += rf"\\[-1pt]{{\scriptsize({years})}}"
            with part("periods", p.name, "period_labels"):
                out.append(rf"\node[rc label, text=white, font=\footnotesize\bfseries\sffamily, "
                           rf"text width={max(0.5, w - 0.15):.2f}cm] at ({(band.x0 + band.x1) / 2:.3f},"
                           rf"{(y0 + y1) / 2:.2f}) {{{text}}};")

        # Events
        for b in lay.events:
            e = spec.events[b.index]
            color = COLORS[e.color or "red"]
            y_pin = -0.3 if b.side == "below" else 0.3
            with part("events", f"event_{b.number}", e.title, "pins"):
                out.append(rf"\node[rc pin, {color}] at ({b.x:.3f},{y_pin}) {{}};")
            lines = []
            named = ("events", f"event_{b.number}", e.title)
            if wanted("event_years", show.event_years):
                lines.append(table_cell(rf"\textbf{{{_tex(event_date_text(e, spec.era))}}}", *named, "event_years"))
            if wanted("event_titles", show.event_titles):
                lines.append(table_cell(_tex(e.title), *named, "event_titles"))
                if e.subtitle:
                    lines.append(table_cell(rf"\textit{{{_tex(e.subtitle)}}}", *named, "event_subtitles"))
            else:
                lines.insert(0, rf"\textbf{{({b.number})}}")
                lines.append(r"\rule{2.2cm}{0.4pt}")
            cx = min(max(b.x, b.width / 2 - 0.6), W + 0.6 - b.width / 2)
            anchor = "north" if b.side == "below" else "south"
            body = "\\\\".join(lines)
            with part("events", f"event_{b.number}", e.title, "event_labels"):
                out.append(rf"\node[rc label, fill=white, anchor={anchor}, text width={b.width:.2f}cm] at ({cx:.3f},{b.y:.3f}) "
                           rf"{{{body}}};")

        # Title and legend of the narrow periods
        top = max([lay.band_top] + [b.y + b.height for b in lay.events if b.side == "above"])
        if spec.title:
            with part("title"):
                out.append(rf"\node[font=\large\bfseries\sffamily, anchor=south] at ({W / 2:.2f},{top + 0.35:.2f}) "
                           rf"{{{_tex(spec.title, 80)}}};")
        if legend:
            bottom = min([-0.3] + [b.y - b.height for b in lay.events if b.side == "below"]) - 0.45
            with part("legend"):
                out.append(rf"\node[anchor=north west, font=\scriptsize\sffamily, align=flush left, text width={W:.1f}cm] "
                           rf"at (-0.6,{bottom:.2f}) {{{QUAD.join(legend)}}};")
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)


@register
class TimelineTool(BaseTool):
    name = "timeline"
    reads_tikz = True
    aliases = ("historical_timeline", "chronology", "time_line", "frise", "frise_chronologique")
    domain = "humanities"
    layout_strategy = "width"
    layout_width_field = "width"
    summary = ("History timelines: periods as coloured bands and dated events placed to scale, labels kept "
               "apart, years before the common era, and numbered blanks for statements.")
    spec_model = TimelineSpec

    def to_tikz(self, spec: TimelineSpec) -> str:
        return _Timeline(spec).draw()

    def facts(self, spec: TimelineSpec) -> Dict[str, Any]:
        return facts(spec)
