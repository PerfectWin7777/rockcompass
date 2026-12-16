"""The ``stereonet`` tool: Schmidt and Wulff nets with planes, lines, statistics and contours, drawn with TikZ."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np

from ...registry import register
from ...render.escape import safe_text
from .._base import BaseTool
from .engine import (
    auto_levels, compute, density_grid, facts, fmt_line, fmt_plane, great_circle, line_labels, marching_squares,
    net_grid, plane_labels, plane_of_pole, pole_of_plane, project, line_vector, small_circle, trend_plunge,
)
from .schema import COLORS, PALETTE, StereonetSpec

BLANK = r"\rule{1.5cm}{0.4pt}"
ROW_END = r" \\"


def _tex(text: Optional[str], n: int = 40) -> str:
    return safe_text(text, max_length=n)


def _path(points: Sequence[Tuple[float, float]], R: float) -> str:
    return " -- ".join(f"({x * R:.3f},{y * R:.3f})" for x, y in points)


def marker(kind: str, x: float, y: float, color: str, s: float) -> str:
    if kind == "dot":
        return rf"\fill[{color}] ({x:.3f},{y:.3f}) circle ({s:.3f});"
    if kind == "circle":
        return rf"\draw[{color}, line width=0.8pt, fill=white] ({x:.3f},{y:.3f}) circle ({s:.3f});"
    if kind == "square":
        a = s * 0.9
        return rf"\fill[{color}] ({x - a:.3f},{y - a:.3f}) rectangle ({x + a:.3f},{y + a:.3f});"
    if kind == "triangle":
        return (rf"\fill[{color}] ({x:.3f},{y + 1.25 * s:.3f}) -- ({x - 1.1 * s:.3f},{y - 0.65 * s:.3f}) -- "
                rf"({x + 1.1 * s:.3f},{y - 0.65 * s:.3f}) -- cycle;")
    if kind == "diamond":
        return (rf"\fill[{color}] ({x:.3f},{y + 1.3 * s:.3f}) -- ({x + s:.3f},{y:.3f}) -- ({x:.3f},{y - 1.3 * s:.3f})"
                rf" -- ({x - s:.3f},{y:.3f}) -- cycle;")
    if kind == "cross":
        return (rf"\draw[{color}, line width=0.9pt] ({x - s:.3f},{y - s:.3f}) -- ({x + s:.3f},{y + s:.3f}) "
                rf"({x - s:.3f},{y + s:.3f}) -- ({x + s:.3f},{y - s:.3f});")
    if kind == "star":
        return (rf"\node[star, star points=5, star point ratio=2.3, fill={color}, draw=white, line width=0.4pt, "
                rf"inner sep=0pt, minimum size={2.9 * s:.3f}cm] at ({x:.3f},{y:.3f}) {{}};")
    if kind == "mean":
        return (rf"\draw[{color}, line width=1pt, fill=white] ({x:.3f},{y:.3f}) circle ({s:.3f}); "
                rf"\fill[{color}] ({x:.3f},{y:.3f}) circle ({0.4 * s:.3f});")
    raise ValueError(kind)


def symbol(kind: str, color: str, s: float = 0.08) -> str:
    """A marker or a line sample to put in the table."""
    if kind in ("plane", "plane_dashed", "plane_dotted"):
        dash = {"plane": "", "plane_dashed": ", dashed", "plane_dotted": ", dash dot"}[kind]
        return rf"\tikz[baseline=-0.6ex]{{\draw[{color}, line width=1pt{dash}] (0,0) -- (0.5,0);}}"
    return (rf"\tikz[baseline=-0.6ex]{{\path (-0.15,0) -- (0.15,0); {marker(kind, 0, 0, color, s)}}}")


class _Net:
    def __init__(self, spec: StereonetSpec) -> None:
        self.spec = spec
        self.R = spec.radius
        self.lay = compute(spec)
        self.labels: List[str] = []
        self.colors = self._colors()

    def _colors(self) -> Dict[str, str]:
        used = [c for c in [p.color for p in self.spec.planes] + [ln.color for ln in self.spec.lines]
                + [d.color for d in self.spec.datasets] if c]
        free = [c for c in PALETTE if c not in used] or list(PALETTE)
        out: Dict[str, str] = {}
        k = 0
        for i, p in enumerate(self.spec.planes):
            out[f"p{i}"] = p.color or free[k % len(free)]
            k += 0 if p.color else 1
        for i, ln in enumerate(self.spec.lines):
            out[f"l{i}"] = ln.color or free[k % len(free)]
            k += 0 if ln.color else 1
        for i, d in enumerate(self.spec.datasets):
            out[f"d{i}"] = d.color or ("black" if not self.spec.planes and not self.spec.lines and i == 0
                                       else free[k % len(free)])
            k += 0 if d.color else 1
        return out

    def pos(self, v) -> Tuple[float, float]:
        x, y = project(v, self.spec.net, self.spec.hemisphere)
        return x * self.R, y * self.R

    def label_at(self, x: float, y: float, text: str, color: str, gap: float = 0.2) -> str:
        r = math.hypot(x, y)
        if r < 0.05:
            ang = 45.0
        else:
            ang = math.degrees(math.atan2(y, x))
        return (rf"\node[anchor={(ang + 180) % 360:.0f}, inner sep=1.5pt, font=\footnotesize\bfseries\sffamily, "
                rf"text={color}, fill=white, fill opacity=0.75, text opacity=1] at "
                rf"({x + gap * math.cos(math.radians(ang)):.3f},{y + gap * math.sin(math.radians(ang)):.3f}) "
                rf"{{{text}}};")

    # -- the frame -----------------------------------------------------------------
    def frame(self, out: List[str]) -> None:
        spec, R = self.spec, self.R
        if spec.show.grid:
            for pts, major in net_grid(spec.net, spec.grid_step):
                style = "gray!55, line width=0.35pt" if major else "gray!35, line width=0.2pt"
                out.append(rf"\draw[{style}] {_path(pts, R)};")
            out.append(rf"\draw[gray!55, line width=0.35pt] (0,{-R:.3f}) -- (0,{R:.3f}) ({-R:.3f},0) -- ({R:.3f},0);")
        if spec.show.ticks:
            for a in range(0, 360, 10):
                L = 0.24 if a % 90 == 0 else 0.13
                s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
                out.append(rf"\draw[line width=0.6pt] ({R * s:.3f},{R * c:.3f}) -- ({(R + L) * s:.3f},{(R + L) * c:.3f});")
        if spec.show.azimuths:
            for a in range(30, 360, 30):
                s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
                out.append(rf"\node[font=\scriptsize\sffamily, text=black!70] at ({(R + 0.5) * s:.3f},"
                           rf"{(R + 0.5) * c:.3f}) {{{a}}};")
        out.append(rf"\node[font=\bfseries\sffamily, anchor=south] at (0,{R + 0.27:.3f}) {{N}};")
        if spec.show.center:
            out.append(r"\draw[line width=0.6pt] (-0.12,0) -- (0.12,0) (0,-0.12) -- (0,0.12);")

    # -- data ----------------------------------------------------------------------------
    def contours(self, out: List[str], legend: List[str]) -> None:
        spec, R = self.spec, self.R
        for i, (d, st) in enumerate(zip(spec.datasets, self.lay.stats)):
            if not d.contours:
                continue
            X, Y, D = density_grid(st.vectors, spec.net, spec.hemisphere)
            inside = np.hypot(X, Y) <= 1.0
            dmax = float(np.where(inside, D, -1).max())
            levels = d.levels or auto_levels(dmax)
            base = self.colors[f"d{i}"]
            out.append(rf"\colorlet{{rccontour}}{{{COLORS['blue' if base == 'black' else base]}}}")
            color = "rccontour"
            out.append(rf"\begin{{scope}}\clip (0,0) circle ({R:.3f});")
            n = len(levels)
            for k, level in enumerate(levels):
                shade = 35 + int(round(65 * (k / max(1, n - 1))))
                width = 0.5 + 0.6 * k / max(1, n - 1)
                for line in marching_squares(X, Y, D, level):
                    if len(line) < 2:
                        continue
                    closed = abs(line[0][0] - line[-1][0]) < 1e-7 and abs(line[0][1] - line[-1][1]) < 1e-7
                    path = _path(line[:-1] if closed else line, R) + (" -- cycle" if closed else "")
                    out.append(rf"\draw[{color}!{shade}!white, line width={width:.2f}pt, line join=round] {path};")
            out.append(r"\end{scope}")
            text = ", ".join(f"{v:g}" for v in levels)
            legend.append(rf"{symbol('plane', color + '!70!white')} & \multicolumn{{2}}{{l}}{{Contours {text} "
                          rf"$\times$ uniform (max {dmax:.1f})}}" + ROW_END)

    def planes(self, out: List[str]) -> None:
        spec = self.spec
        names = plane_labels(spec)
        for i, p in enumerate(spec.planes):
            color = COLORS[self.colors[f"p{i}"]]
            mode = p.draw or spec.plane_style
            if mode in ("great_circle", "both"):
                pts = great_circle(p.dip_direction, p.dip, spec.net, spec.hemisphere)
                out.append(rf"\draw[{color}, line width=1.1pt] {_path(pts, self.R)};")
                if spec.show.labels:
                    x, y = self.pos(line_vector(p.dip_direction, p.dip))
                    self.labels.append(self.label_at(x, y, _tex(names[i], 12), color))
            if mode in ("pole", "both"):
                x, y = self.pos(line_vector(*pole_of_plane(p.dip_direction, p.dip)))
                out.append(marker("dot", x, y, color, 0.085))
                if spec.show.labels:
                    text = _tex(names[i], 12) + ("" if mode == "pole" else r"$^{\perp}$")
                    self.labels.append(self.label_at(x, y, text, color, 0.16))

    def lines(self, out: List[str]) -> None:
        spec = self.spec
        for i, (ln, name) in enumerate(zip(spec.lines, line_labels(spec))):
            color = COLORS[self.colors[f"l{i}"]]
            x, y = self.pos(line_vector(ln.trend, ln.plunge))
            out.append(marker("triangle", x, y, color, 0.09))
            if spec.show.labels:
                self.labels.append(self.label_at(x, y, _tex(name, 12), color, 0.18))

    def intersections(self, out: List[str]) -> None:
        for it in self.lay.intersections:
            if it.trend is None:
                continue
            x, y = self.pos(line_vector(it.trend, it.plunge))
            out.append(marker("diamond", x, y, "black!85", 0.09))
            if self.spec.show.labels:
                self.labels.append(self.label_at(x, y, it.name, "black!85", 0.17))

    def datasets(self, out: List[str]) -> None:
        spec = self.spec
        for i, (d, st) in enumerate(zip(spec.datasets, self.lay.stats)):
            color = COLORS[self.colors[f"d{i}"]]
            if d.points:
                size = 0.055 if st.n > 40 else 0.065
                for v in st.vectors:
                    x, y = self.pos(v)
                    out.append(marker(d.marker, x, y, color, size))
            if d.girdle:
                gt, gp = trend_plunge(st.eigenvectors[2])
                dd, dip = plane_of_pole(gt, gp)
                pts = great_circle(dd, dip, spec.net, spec.hemisphere)
                out.append(rf"\draw[{color}, line width=1pt, dash dot] {_path(pts, self.R)};")
                x, y = self.pos(st.eigenvectors[2])
                out.append(marker("star", x, y, color, 0.1))
                if spec.show.labels:
                    self.labels.append(self.label_at(x, y, r"$\beta$", color, 0.2))
            if d.cone and st.alpha95 is not None and st.alpha95 > 0:
                for run in small_circle(st.mean, st.alpha95, spec.net, spec.hemisphere):
                    out.append(rf"\draw[{color}, line width=0.8pt, dashed] {_path(run, self.R)};")
            if d.mean:
                if d.kind == "planes":
                    dd, dip = plane_of_pole(*trend_plunge(st.mean))
                    pts = great_circle(dd, dip, spec.net, spec.hemisphere)
                    out.append(rf"\draw[{color}, line width=1pt, dashed] {_path(pts, self.R)};")
                x, y = self.pos(st.mean)
                out.append(marker("mean", x, y, color, 0.12))
                if spec.show.labels:
                    self.labels.append(self.label_at(x, y, r"$\bar{m}$", color, 0.2))

    # -- the table -----------------------------------------------------------------------
    def table(self) -> List[str]:
        spec, lay = self.spec, self.lay
        st_mode = spec.statement
        rows: List[str] = []
        names = plane_labels(spec)
        head = "dip dir./dip" if spec.notation == "dip_direction/dip" else "strike/dip (RHR)"
        if spec.planes:
            rows.append(rf"\multicolumn{{3}}{{@{{}}l}}{{\textbf{{Planes}} ({head})}}" + ROW_END)
            for i, p in enumerate(spec.planes):
                color = COLORS[self.colors[f"p{i}"]]
                mode = p.draw or spec.plane_style
                sym = symbol("dot", color) if mode == "pole" and not st_mode else symbol("plane", color)
                if st_mode:
                    sym = ""
                pt, pp = pole_of_plane(p.dip_direction, p.dip)
                pole = "pole " + (BLANK if st_mode else fmt_line(pt, pp))
                rows.append(rf"{sym} & \textbf{{{_tex(names[i], 12)}}} {fmt_plane(p.dip_direction, p.dip, spec.notation)}"
                            rf" & {pole}" + ROW_END)
        if spec.lines:
            rows.append(r"\multicolumn{3}{@{}l}{\textbf{Lines} (trend/plunge)}" + ROW_END)
            for i, (ln, name) in enumerate(zip(spec.lines, line_labels(spec))):
                sym = "" if st_mode else symbol("triangle", COLORS[self.colors[f"l{i}"]])
                rows.append(rf"{sym} & \textbf{{{_tex(name, 12)}}} {fmt_line(ln.trend, ln.plunge)} & " + ROW_END)
        if lay.intersections:
            rows.append(r"\multicolumn{3}{@{}l}{\textbf{Intersections} (trend/plunge, angle)}" + ROW_END)
            for it in lay.intersections:
                sym = "" if st_mode else symbol("diamond", "black!85")
                pair = rf"{_tex(it.a, 12)} $\cap$ {_tex(it.b, 12)}"
                if st_mode:
                    value = BLANK
                elif it.trend is None:
                    value = "parallel"
                else:
                    value = rf"{fmt_line(it.trend, it.plunge)}, {it.angle:.0f}$^\circ$"
                rows.append(rf"{sym} & \textbf{{{it.name}}} = {pair} & {value}" + ROW_END)
        for i, (d, st) in enumerate(zip(spec.datasets, lay.stats)):
            color = COLORS[self.colors[f"d{i}"]]
            name = _tex(d.label or f"Set {i + 1}", 30)
            what = "poles of planes" if d.kind == "planes" else "lines"
            sym = "" if st_mode else symbol(d.marker, color, 0.065)
            rows.append(rf"{sym} & \multicolumn{{2}}{{l}}{{\textbf{{{name}}}: {st.n} {what}}}" + ROW_END)
            mt, mp = trend_plunge(st.mean)
            if d.mean or d.cone:
                if d.kind == "planes":
                    dd, dip = plane_of_pole(mt, mp)
                    value = BLANK if st_mode else (rf"pole {fmt_line(mt, mp)}, plane "
                                                   rf"{fmt_plane(dd, dip, spec.notation)}")
                else:
                    value = BLANK if st_mode else fmt_line(mt, mp)
                s2 = "" if st_mode else symbol("mean", color, 0.09)
                rows.append(rf"{s2} & Mean & {value}" + ROW_END)
                if not st_mode and st.kappa is not None:
                    kappa = r"$\infty$" if math.isinf(st.kappa) else f"{st.kappa:.1f}"
                    rows.append(rf" & & $k$ = {kappa}, $\alpha_{{95}}$ = {st.alpha95:.1f}$^\circ$" + ROW_END)
            if d.girdle:
                gt, gp = trend_plunge(st.eigenvectors[2])
                dd, dip = plane_of_pole(gt, gp)
                value = BLANK if st_mode else (rf"axis {fmt_line(gt, gp)}, plane {fmt_plane(dd, dip, spec.notation)}")
                s2 = "" if st_mode else symbol("star", color, 0.09)
                rows.append(rf"{s2} & Girdle, $\beta$ & {value}" + ROW_END)
        return rows

    def data_lists(self) -> List[str]:
        """The measurements of the datasets, written out (statement only)."""
        out = []
        for i, d in enumerate(self.spec.datasets):
            keys = ("trend", "plunge") if d.kind == "lines" else ("dip_direction", "dip")
            if d.kind == "lines":
                vals = [fmt_line(v[keys[0]], v[keys[1]]) for v in d.values]
            else:
                vals = [fmt_plane(v[keys[0]], v[keys[1]], self.spec.notation) for v in d.values]
            shown = vals[:80]
            more = f" (and {len(vals) - 80} more)" if len(vals) > 80 else ""
            out.append(rf"\textbf{{{_tex(d.label or f'Set {i + 1}', 30)}}}: " + ", ".join(shown) + more)
        return out

    def draw(self) -> str:
        spec, R = self.spec, self.R
        out = [r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily]"]
        self.frame(out)
        legend: List[str] = []
        if not spec.statement:
            self.contours(out, legend)
            self.datasets(out)
            self.planes(out)
            self.lines(out)
            self.intersections(out)
        out.append(rf"\draw[line width=1.1pt] (0,0) circle ({R:.3f});")
        out.extend(self.labels)
        net_name = "Schmidt net (equal-area)" if spec.net == "schmidt" else "Wulff net (equal-angle)"
        below = -R - (0.75 if spec.show.azimuths else 0.3)
        out.append(rf"\node[font=\footnotesize\sffamily, text=black!65, anchor=north] at (0,{below:.3f}) "
                   rf"{{{net_name}, {spec.hemisphere} hemisphere}};")
        rows = self.table() if spec.show.table else []
        if not spec.show.table and spec.show.legend and not spec.statement:
            rows = [r for r in self.table() if not r.startswith(" &")] if spec.datasets else []
        rows += legend if (spec.show.table or spec.show.legend) else []
        right = R + (0.9 if spec.show.azimuths else 0.6)
        top = R
        if rows:
            body = "\n".join(rows)
            out.append(rf"\node[anchor=north west, font=\small\sffamily, inner sep=0pt] at ({right:.2f},{top:.2f}) "
                       rf"{{\renewcommand{{\arraystretch}}{{1.25}}\begin{{tabular}}{{@{{}}c@{{\hspace{{4pt}}}}l l@{{}}}}"
                       f"\n{body}\n" + r"\end{tabular}};")
        if spec.statement and spec.datasets and spec.show.table:
            text = r"\par\smallskip ".join(self.data_lists())
            out.append(rf"\node[anchor=north west, font=\small\sffamily, text width=6.5cm, inner sep=0pt, align=left] "
                       rf"at ({-R:.2f},{-R - (1.35 if spec.show.azimuths else 0.9):.2f}) {{{text}}};")
        if spec.title:
            out.append(rf"\node[font=\large\bfseries\sffamily, anchor=south] at (0,{R + 0.85:.2f}) "
                       rf"{{{_tex(spec.title, 80)}}};")
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)


@register
class StereonetTool(BaseTool):
    name = "stereonet"
    aliases = ("stereogram", "stereographic_projection", "schmidt_net", "wulff_net", "equal_area_net",
               "pole_figure", "stereogramme", "canevas_de_schmidt", "canevas_de_wulff")
    domain = "geology"
    summary = ("Schmidt and Wulff nets: planes as great circles and poles, lines, intersections and angles, "
               "mean orientation with Fisher statistics, girdle and fold axis, density contours.")
    spec_model = StereonetSpec

    def to_tikz(self, spec: StereonetSpec) -> str:
        return _Net(spec).draw()

    def facts(self, spec: StereonetSpec) -> Dict[str, Any]:
        return facts(spec)
