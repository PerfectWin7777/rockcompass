"""The ``climate_chart`` tool: ombrothermic (Gaussen) and Walter-Lieth climate diagrams, drawn with TikZ."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Tuple

from ...registry import register
from ...style import Parts, part, ruled, swatch, table_cell, wanted
from ...render.escape import safe_text
from ...words import decimal, word
from .._base import BaseTool
from .engine import KOPPEN, dry_months, facts, hemisphere, koppen, nice_step
from .schema import ClimateSpec

P_COLOR = "blue!70!black"
T_COLOR = "red!75!black"
MONTH_NAMES = ("january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
               "november", "december")
DRY = "orange!25"
WET = "blue!10"


def _num(v: float) -> str:
    if abs(v - round(v)) < 1e-9:
        return str(int(round(v)))
    return decimal(f"{v:.1f}")


class _Chart:
    def __init__(self, spec: ClimateSpec) -> None:
        self.spec = spec
        r = spec.ratio
        T, P = spec.temperature, spec.precipitation
        order = [(spec.start_month - 1 + k) % 12 for k in range(12)]
        self.order = order
        self.T = [T[m] for m in order]
        self.P = [P[m] for m in order]
        self.tmin = [spec.t_min[m] for m in order] if spec.t_min else None
        self.tmax = [spec.t_max[m] for m in order] if spec.t_max else None
        labels = spec.month_labels or list(word("JFMAMJJASOND"))
        self.labels = [labels[m] for m in order]
        lows = list(self.T) + (self.tmin or [])
        highs = list(self.T) + (self.tmax or [])
        top_t = max(max(highs), 10.0)
        if spec.compress == "above_100":
            self.compress = max(P) > 100
        elif spec.compress == "none":
            self.compress = False
        else:
            self.compress = max(P) > 250 and max(P) / r > 3 * top_t
        top = max(top_t, self.pmap(max(P))) * (1.06 if spec.show.values else 1.0)
        low = min(0.0, min(lows))
        self.step = nice_step(top - low, 6)
        if self.step < 5 and top - low > 20:
            self.step = 5.0
        if self.compress:
            # the 100 mm line must fall on a tick
            b = 100 / r
            while abs(b / self.step - round(b / self.step)) > 1e-9:
                self.step /= 2
        self.lo = math.floor(low / self.step + 1e-9) * self.step
        self.hi = math.ceil(top / self.step - 1e-9) * self.step
        self.W, self.H = spec.width, spec.height
        self.dx = self.W / 12

    # -- scales -----------------------------------------------------------
    def pmap(self, p: float) -> float:
        """Precipitation in degrees C on the common axis."""
        r = self.spec.ratio
        if getattr(self, "compress", False) and p > 100:
            return 100 / r + (p - 100) / (10 * r)
        return p / r

    def pinv(self, t: float) -> float:
        r = self.spec.ratio
        if self.compress and t > 100 / r:
            return 100 + (t - 100 / r) * 10 * r
        return t * r

    def y(self, t: float) -> float:
        return (t - self.lo) / (self.hi - self.lo) * self.H

    def x(self, i: float) -> float:
        return (i + 0.5) * self.dx

    # -- drawing ----------------------------------------------------------
    def draw(self) -> str:
        spec, show = self.spec, self.spec.show
        W, H = self.W, self.H
        out = Parts([r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily]"])
        y0 = self.y(0)
        filled = not spec.statement
        dry = set(dry_months(spec))
        dry_idx = [i for i, m in enumerate(self.order) if m in dry]
        # dry season
        if filled and wanted("dry_season", show.dry_season):
            if spec.precipitation_style == "bars":
                for i in dry_idx:
                    with part("dry_season"):
                        out.append(rf"\fill[{DRY}] ({i * self.dx:.3f},0) rectangle ({(i + 1) * self.dx:.3f},{H:.3f});")
            else:
                out.extend(self._between())
        # grid and axes
        n = int(round((self.hi - self.lo) / self.step))
        for k in range(n + 1):
            t = self.lo + k * self.step
            yy = self.y(t)
            if wanted("grid", show.grid) and 0 < k < n:
                with part("grid"):
                    out.append(rf"\draw[black!15] (0,{yy:.3f}) -- ({W:.3f},{yy:.3f});")
            with part("axis", "precipitation", "precipitation_axis"):
                out.append(rf"\draw (0,{yy:.3f}) -- (-0.1,{yy:.3f}) node[left, font=\footnotesize, text={P_COLOR}] "
                           rf"{{{_num(self.pinv(t)) if t >= 0 else ''}}};")
            with part("axis", "temperature", "temperature_axis"):
                out.append(rf"\draw ({W:.3f},{yy:.3f}) -- ({W + 0.1:.3f},{yy:.3f}) node[right, font=\footnotesize, "
                           rf"text={T_COLOR}] {{{_num(t)}}};")
        if self.compress:
            yb = self.y(self.pmap(100))
            with part("break_line"):
                out.append(rf"\draw[black!50, dashed] (0,{yb:.3f}) -- ({W:.3f},{yb:.3f});")
        if self.lo < 0:
            with part("zero_line"):
                out.append(rf"\draw[black!60] (0,{y0:.3f}) -- ({W:.3f},{y0:.3f});")
        for i, lab in enumerate(self.labels):
            with part("months", f"month_{MONTH_NAMES[self.order[i]]}"):
                out.append(rf"\node[below, font=\footnotesize] at ({self.x(i):.3f},0) {{{safe_text(lab)}}};")
            if 0 < i:
                with part("ticks"):
                    out.append(rf"\draw ({i * self.dx:.3f},0) -- ({i * self.dx:.3f},-0.08);")
        with part("frame"):
            out.append(rf"\draw[line width=0.8pt] (0,0) rectangle ({W:.3f},{H:.3f});")
        with part("precipitation", "precipitation_axis", "precipitation_title"):
            out.append(rf"\node[rotate=90, font=\small, text={P_COLOR}] at (-1.15,{H / 2:.3f}) {{{word('Precipitation')} P (mm)}};")
        with part("temperature", "temperature_axis", "temperature_title"):
            out.append(rf"\node[rotate=-90, font=\small, text={T_COLOR}] at ({W + 1.05:.3f},{H / 2:.3f}) "
                       rf"{{{word('Temperature')} T ($^\circ$C)}};")
        if filled:
            out.extend(self._data(y0))
        # title and summary
        yt = H + 0.35
        if wanted("summary", show.summary) and not spec.statement:
            with part("summary"):
                out.append(rf"\node[anchor=south, font=\footnotesize, text=black!70] at ({W / 2:.3f},{yt:.3f}) "
                           rf"{{{self._summary()}}};")
            yt += 0.45
        title = spec.title or spec.station
        if title:
            with part("title"):
                out.append(rf"\node[anchor=south, font=\bfseries] at ({W / 2:.3f},{yt:.3f}) {{{safe_text(title)}}};")
        # legend and table
        yl = -0.75
        if filled:
            with part("legend"):
                out.append(self._legend(yl))
            yl -= 0.55
        if wanted("table", show.table) or spec.statement:
            with part("table"):
                out.append(self._table(yl))
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)

    def _summary(self) -> str:
        spec = self.spec
        T, P = spec.temperature, spec.precipitation
        parts = []
        if spec.location:
            parts.append(safe_text(spec.location))
        parts.append(rf"{word('mean')} {decimal(f'{sum(T) / 12:.1f}')}\,$^\circ$C")
        parts.append(rf"{sum(P):.0f}\,mm {word('per year')}")
        if wanted("koppen", spec.show.koppen):
            k = koppen(T, P, hemisphere(spec))
            parts.append(rf"K\"oppen {k} ({word(KOPPEN.get(k, ''))})")
        return r" \textperiodcentered{} ".join(parts)

    def _data(self, y0: float) -> List[str]:
        spec, show = self.spec, self.spec.show
        out: List[str] = Parts()
        if spec.precipitation_style == "bars":
            bw = 0.62 * self.dx
            for i, p in enumerate(self.P):
                yy = self.y(self.pmap(p))
                with part("precipitation", "bars", f"bar_{MONTH_NAMES[self.order[i]]}"):
                    out.append(rf"\fill[{P_COLOR}!55!white, draw={P_COLOR}, line width=0.4pt] "
                               rf"({self.x(i) - bw / 2:.3f},{y0:.3f}) rectangle ({self.x(i) + bw / 2:.3f},{yy:.3f});")
                if wanted("values", show.values):
                    with part("precipitation", "values"):
                        out.append(rf"\node[above, font=\tiny, text={P_COLOR}] at ({self.x(i):.3f},{yy:.3f}) "
                                   rf"{{{_num(p)}}};")
        else:
            pts = " -- ".join(f"({self.x(i):.3f},{self.y(self.pmap(p)):.3f})" for i, p in enumerate(self.P))
            with part("precipitation", "precipitation_curve"):
                out.append(rf"\draw[{P_COLOR}, line width=1.3pt] {pts};")
            for i, p in enumerate(self.P):
                yy = self.y(self.pmap(p))
                with part("precipitation", "precipitation_points"):
                    out.append(rf"\fill[{P_COLOR}] ({self.x(i):.3f},{yy:.3f}) circle (1.6pt);")
                if wanted("values", show.values):
                    with part("precipitation", "values"):
                        out.append(rf"\node[below, font=\tiny, text={P_COLOR}] at ({self.x(i):.3f},{yy:.3f}) "
                                   rf"{{{_num(p)}}};")
        if self.tmin and self.tmax:
            up = " -- ".join(f"({self.x(i):.3f},{self.y(t):.3f})" for i, t in enumerate(self.tmax))
            dn = " -- ".join(f"({self.x(i):.3f},{self.y(t):.3f})" for i, t in reversed(list(enumerate(self.tmin))))
            with part("temperature_range"):
                out.append(rf"\fill[{T_COLOR}!15, opacity=0.8] {up} -- {dn} -- cycle;")
        pts = " -- ".join(f"({self.x(i):.3f},{self.y(t):.3f})" for i, t in enumerate(self.T))
        with part("temperature", "temperature_curve"):
            out.append(rf"\draw[{T_COLOR}, line width=1.4pt] {pts};")
        for i, t in enumerate(self.T):
            yy = self.y(t)
            with part("temperature", "temperature_points"):
                out.append(rf"\fill[{T_COLOR}] ({self.x(i):.3f},{yy:.3f}) circle (1.7pt);")
            if wanted("values", show.values):
                with part("temperature", "values"):
                    out.append(rf"\node[above, font=\tiny, text={T_COLOR}] at ({self.x(i):.3f},{yy + 0.05:.3f}) "
                               rf"{{{_num(t)}}};")
        return out

    def _between(self) -> List[str]:
        """Fill between the temperature curve and the precipitation curve: dry where T is above P / ratio."""
        a = [self.pmap(p) for p in self.P]  # precipitation on the common axis
        b = list(self.T)
        out: List[str] = Parts()
        segs: List[Tuple[float, float, float]] = []  # (x, p, t) breakpoints
        for i in range(12):
            segs.append((float(i), a[i], b[i]))
            if i < 11:
                d0, d1 = b[i] - a[i], b[i + 1] - a[i + 1]
                if d0 * d1 < 0:
                    f = d0 / (d0 - d1)
                    segs.append((i + f, a[i] + f * (a[i + 1] - a[i]), b[i] + f * (b[i + 1] - b[i])))
        # group consecutive points by sign
        groups: List[Tuple[bool, List[Tuple[float, float, float]]]] = []
        for k, (x, p, t) in enumerate(segs):
            sign = t > p + 1e-9 if abs(t - p) > 1e-9 else None
            if sign is None:  # a crossing point: closes the current group and opens the next
                if groups:
                    groups[-1][1].append((x, p, t))
                nxt = segs[k + 1] if k + 1 < len(segs) else None
                if nxt is not None:
                    groups.append((nxt[2] > nxt[1], [(x, p, t)]))
                continue
            if groups and groups[-1][0] == sign:
                groups[-1][1].append((x, p, t))
            else:
                groups.append((sign, [(x, p, t)]))
        for dry, pts in groups:
            if len(pts) < 2:
                continue
            upper = " -- ".join(f"({self.x(x):.3f},{self.y(t if dry else p):.3f})" for x, p, t in pts)
            lower = " -- ".join(f"({self.x(x):.3f},{self.y(p if dry else t):.3f})" for x, p, t in reversed(pts))
            with part("dry_season" if dry else "wet_season"):
                out.append(rf"\fill[{DRY if dry else WET}] {upper} -- {lower} -- cycle;")
        return out

    def _legend(self, yl: float) -> str:
        spec = self.spec
        r = _num(spec.ratio)
        items = []
        if spec.precipitation_style == "bars":
            items.append((rf"\tikz\fill[{P_COLOR}!55!white, draw={P_COLOR}] (0,0) rectangle (0.3,0.22);", word("Precipitation"),
                          "precipitation", "bars"))
        else:
            items.append((rf"\tikz\draw[{P_COLOR}, line width=1.3pt] (0,0.1) -- (0.4,0.1);", word("Precipitation"),
                          "precipitation", "precipitation_curve"))
        items.append((rf"\tikz\draw[{T_COLOR}, line width=1.4pt] (0,0.1) -- (0.4,0.1);", word("Temperature"), "temperature", "temperature_curve"))
        if wanted("dry_season", spec.show.dry_season) and dry_months(spec):
            items.append((rf"\tikz\fill[{DRY}] (0,0) rectangle (0.3,0.22);", rf"{word('Dry months')} (P $<$ {r}T)", "dry_season"))
        if self.compress:
            items.append((r"\tikz\draw[black!50, dashed] (0,0.1) -- (0.4,0.1);", word("Scale reduced 10 times above 100 mm"),
                          "break_line"))
        written = [(swatch(sample, *names), text) for sample, text, *names in items]
        body = r"\quad ".join(f"{sample} {text}" for sample, text in written if sample)
        return rf"\node[anchor=north, font=\scriptsize] at ({self.W / 2:.3f},{yl:.3f}) {{{body}}};"

    def _table(self, yl: float) -> str:
        spec = self.spec
        months = [f"month_{MONTH_NAMES[m]}" for m in self.order] + ["year"]

        def line(name: str, title: str, cells: List[str], *groups: str) -> str:
            return " & ".join([table_cell(title, *groups, name)] + [
                table_cell(cell, *groups, name, m) for cell, m in zip(cells, months)])

        head = line("header", "", [safe_text(m) for m in self.labels] + [word("Year")])
        trow = line("temperature_row", r"T ($^\circ$C)", [_num(t) for t in self.T] + [decimal(f"{sum(self.T) / 12:.1f}")],
                    "temperature")
        prow = line("precipitation_row", "P (mm)", [_num(p) for p in self.P] + [_num(sum(self.P))], "precipitation")
        rows = [head + r" \\ \hline", trow + r" \\", prow]
        if self.tmin and self.tmax:
            rows.insert(2, line("t_min", "T min", [_num(t) for t in self.tmin] + [""], "temperature") + r" \\")
            rows.insert(3, line("t_max", "T max", [_num(t) for t in self.tmax] + [""], "temperature") + r" \\")
        tab = r"\begin{tabular}{l|" + "r" * 12 + "|r}" + " ".join(rows) + r"\end{tabular}"
        tab = ruled(tab)
        return rf"\node[anchor=north, font=\scriptsize] at ({self.W / 2:.3f},{yl:.3f}) {{{tab}}};"


@register
class ClimateChartTool(BaseTool):
    name = "climate_chart"
    reads_tikz = True
    aliases = ("climatogram", "climate_diagram", "ombrothermic_diagram", "gaussen_diagram", "walter_lieth",
               "climograph", "climatogramme", "diagramme_ombrothermique")
    domain = "geography"
    layout_strategy = "width"
    layout_width_field = "width"
    layout_height_field = "height"
    summary = ("Climate diagrams of a station: monthly precipitation and temperature on axes scaled P = 2T "
               "(Gaussen), the dry months, annual totals and the Koppen-Geiger climate type")
    spec_model = ClimateSpec

    def to_tikz(self, spec: Any) -> str:
        return _Chart(self.validate(spec)).draw()

    def facts(self, spec: Any) -> Dict[str, Any]:
        return facts(self.validate(spec))
