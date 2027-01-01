"""The ``stereonet`` tool: Schmidt and Wulff nets with planes, lines, statistics and contours."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np

from ...registry import register
from ...render.escape import safe_text
from ...scene import Cell, P, Scene, Table
from ...style import ink, part, restored, stack, table_cell, wanted
from ...words import colon, comma, decimal, word
from .._base import BaseTool
from .engine import (
    auto_levels, compute, density_grid, facts, fmt_line, fmt_plane, great_circle, line_labels, marching_squares,
    net_grid, plane_labels, plane_of_pole, pole_of_plane, project, line_vector, small_circle, trend_plunge,
)
from .schema import COLORS, PALETTE, StereonetSpec

BLANK = r"\rule{1.5cm}{0.4pt}"


def _tex(text: Optional[str], n: int = 40) -> str:
    return safe_text(text, max_length=n)


def _poly(points: Sequence[Tuple[float, float]], R: float, closed: bool = False) -> P:
    return P.poly([(x * R, y * R) for x, y in points], closed=closed)


def add_marker(scene: Scene, kind: str, x: float, y: float, color: str, s: float) -> None:
    """Draw a point symbol (``dot``, ``circle``, ``square``... ``mean``) at (x, y)."""
    if kind == "dot":
        scene.fill(P().circle((x, y), s), color)
    elif kind == "circle":
        scene.draw(P().circle((x, y), s), f"{color}, line width=0.8pt, fill=white")
    elif kind == "square":
        a = s * 0.9
        scene.fill(P().rect((x - a, y - a), (x + a, y + a)), color)
    elif kind == "triangle":
        scene.fill(P.poly([(x, y + 1.25 * s), (x - 1.1 * s, y - 0.65 * s), (x + 1.1 * s, y - 0.65 * s)],
                          closed=True), color)
    elif kind == "diamond":
        scene.fill(P.poly([(x, y + 1.3 * s), (x + s, y), (x, y - 1.3 * s), (x - s, y)], closed=True), color)
    elif kind == "cross":
        scene.draw(P().move((x - s, y - s)).line((x + s, y + s)).move((x - s, y + s)).line((x + s, y - s)),
                   f"{color}, line width=0.9pt")
    elif kind == "star":
        scene.node((x, y), "", f"star, star points=5, star point ratio=2.3, fill={color}, draw=white, "
                   f"line width=0.4pt, inner sep=0pt, minimum size={2.9 * s:.3f}cm")
    elif kind == "mean":
        scene.draw(P().circle((x, y), s), f"{color}, line width=1pt, fill=white")
        with ink():
            scene.fill(P().circle((x, y), 0.4 * s), color)
    else:
        raise ValueError(kind)


def symbol(kind: str, color: str, s: float = 0.08) -> Scene:
    """A marker or a line sample to put in the table, as a small inline picture."""
    sample = Scene(baseline="-0.6ex")
    if kind in ("plane", "plane_dashed", "plane_dotted"):
        dash = {"plane": "", "plane_dashed": ", dashed", "plane_dotted": ", dash dot"}[kind]
        sample.draw(P().move((0, 0)).line((0.5, 0)), f"{color}, line width=1pt{dash}")
        return sample
    sample.path(P().move((-0.15, 0)).line((0.15, 0)))
    add_marker(sample, kind, 0, 0, color, s)
    return sample


class _Net:
    def __init__(self, spec: StereonetSpec) -> None:
        self.spec = spec
        self.R = spec.radius
        self.lay = compute(spec)
        self.colors = self._colors()
        self.scene = Scene(options="x=1cm, y=1cm, font=\\sffamily")
        self.label_items: List[Tuple[Tuple[float, float], str, str, Tuple[str, ...]]] = []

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

    def label_at(self, x: float, y: float, text: str, color: str, gap: float = 0.2) -> None:
        """A label beside a point, drawn after the frame so that it stays on top."""
        r = math.hypot(x, y)
        ang = 45.0 if r < 0.05 else math.degrees(math.atan2(y, x))
        at = (x + gap * math.cos(math.radians(ang)), y + gap * math.sin(math.radians(ang)))
        options = (f"anchor={(ang + 180) % 360:.0f}, inner sep=1.5pt, font=\\footnotesize\\bfseries\\sffamily, "
                   f"text={color}, fill=white, fill opacity=0.75, text opacity=1")
        self.label_items.append((at, text, options, stack()))

    # -- the frame -----------------------------------------------------------------
    def frame(self) -> None:
        spec, R, scene = self.spec, self.R, self.scene
        with part("grid"):
            if wanted("grid", spec.show.grid):
                for pts, major in net_grid(spec.net, spec.grid_step):
                    style = "gray!55, line width=0.35pt" if major else "gray!35, line width=0.2pt"
                    scene.draw(_poly(pts, R), style)
                scene.draw(P().move((0, -R)).line((0, R)).move((-R, 0)).line((R, 0)), "gray!55, line width=0.35pt")
        with part("ticks"):
            if wanted("ticks", spec.show.ticks):
                for a in range(0, 360, 10):
                    L = 0.24 if a % 90 == 0 else 0.13
                    s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
                    scene.draw(P().move((R * s, R * c)).line(((R + L) * s, (R + L) * c)), "line width=0.6pt")
        if wanted("azimuths", spec.show.azimuths):
            for a in range(30, 360, 30):
                s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
                with part("azimuths", f"azimuth_{a}"):
                    scene.node(((R + 0.5) * s, (R + 0.5) * c), str(a), "font=\\scriptsize\\sffamily, text=black!70")
        with part("north"):
            scene.node((0, R + 0.27), "N", "font=\\bfseries\\sffamily, anchor=south")
        if wanted("center", spec.show.center):
            with part("center"):
                scene.draw(P().move((-0.12, 0)).line((0.12, 0)).move((0, -0.12)).line((0, 0.12)), "line width=0.6pt")

    # -- data ----------------------------------------------------------------------------
    def contours(self, legend: List[List]) -> None:
        spec, R, scene = self.spec, self.R, self.scene
        for i, (d, st) in enumerate(zip(spec.datasets, self.lay.stats)):
            if not d.contours:
                continue
            X, Y, D = density_grid(st.vectors, spec.net, spec.hemisphere)
            inside = np.hypot(X, Y) <= 1.0
            dmax = float(np.where(inside, D, -1).max())
            levels = d.levels or auto_levels(dmax)
            base = self.colors[f"d{i}"]
            color = f"rccontour{i}"
            scene.color(color, COLORS["blue" if base == "black" else base])
            with part("contours", d.label or f"set_{i + 1}"), ink("contours"):
                n = len(levels)
                with scene.scope():
                    scene.clip(P().circle((0, 0), R))
                    for k, level in enumerate(levels):
                        shade = 35 + int(round(65 * (k / max(1, n - 1))))
                        width = 0.5 + 0.6 * k / max(1, n - 1)
                        for line in marching_squares(X, Y, D, level):
                            if len(line) < 2:
                                continue
                            closed = abs(line[0][0] - line[-1][0]) < 1e-7 and abs(line[0][1] - line[-1][1]) < 1e-7
                            scene.draw(_poly(line[:-1] if closed else line, R, closed),
                                       f"{color}!{shade}!white, line width={width:.2f}pt, line join=round")
            text = (" ; " if comma() else ", ").join(decimal(f"{v:g}") for v in levels)
            with part("contours", d.label or f"set_{i + 1}"), ink("contours"):
                sample = symbol("plane", color + "!70!white")
            legend.append([sample, Cell(rf"{word('Contours')} {text} $\times$ {word('uniform')} (max {decimal(f'{dmax:.1f}')})",
                                        span=2, spec="l")])

    def planes(self) -> None:
        spec, scene = self.spec, self.scene
        names = plane_labels(spec)
        for i, p in enumerate(spec.planes):
            with part("planes", names[i]):
                color = COLORS[self.colors[f"p{i}"]]
                mode = p.draw or spec.plane_style
                if mode in ("great_circle", "both"):
                    with part("great_circles"):
                        pts = great_circle(p.dip_direction, p.dip, spec.net, spec.hemisphere)
                        scene.draw(_poly(pts, self.R), f"{color}, line width=1.1pt")
                        if wanted("labels", spec.show.labels):
                            x, y = self.pos(line_vector(p.dip_direction, p.dip))
                            self.label_at(x, y, _tex(names[i], 12), color)
                if mode in ("pole", "both"):
                    with part("poles"):
                        x, y = self.pos(line_vector(*pole_of_plane(p.dip_direction, p.dip)))
                        add_marker(scene, "dot", x, y, color, 0.085)
                        if wanted("labels", spec.show.labels):
                            text = _tex(names[i], 12) + ("" if mode == "pole" else r"$^{\perp}$")
                            self.label_at(x, y, text, color, 0.16)

    def lines(self) -> None:
        spec = self.spec
        for i, (ln, name) in enumerate(zip(spec.lines, line_labels(spec))):
            with part("measured_lines", name):
                color = COLORS[self.colors[f"l{i}"]]
                x, y = self.pos(line_vector(ln.trend, ln.plunge))
                add_marker(self.scene, "triangle", x, y, color, 0.09)
                if wanted("labels", spec.show.labels):
                    self.label_at(x, y, _tex(name, 12), color, 0.18)

    def intersections(self) -> None:
        for it in self.lay.intersections:
            with part("intersections", it.name):
                if it.trend is None:
                    continue
                x, y = self.pos(line_vector(it.trend, it.plunge))
                add_marker(self.scene, "diamond", x, y, "black!85", 0.09)
                if wanted("labels", self.spec.show.labels):
                    self.label_at(x, y, it.name, "black!85", 0.17)

    def datasets(self) -> None:
        spec, scene = self.spec, self.scene
        for i, (d, st) in enumerate(zip(spec.datasets, self.lay.stats)):
            with part("sets", d.label or f"set_{i + 1}"):
                color = COLORS[self.colors[f"d{i}"]]
                if d.points:
                    with part("points"):
                        size = 0.055 if st.n > 40 else 0.065
                        for v in st.vectors:
                            x, y = self.pos(v)
                            add_marker(scene, d.marker, x, y, color, size)
                if d.girdle:
                    with part("girdle"):
                        gt, gp = trend_plunge(st.eigenvectors[2])
                        dd, dip = plane_of_pole(gt, gp)
                        pts = great_circle(dd, dip, spec.net, spec.hemisphere)
                        scene.draw(_poly(pts, self.R), f"{color}, line width=1pt, dash dot")
                        x, y = self.pos(st.eigenvectors[2])
                        with part("girdle_axis"):
                            add_marker(scene, "star", x, y, color, 0.1)
                            if wanted("labels", spec.show.labels):
                                self.label_at(x, y, r"$\beta$", color, 0.2)
                if d.cone and st.alpha95 is not None and st.alpha95 > 0:
                    with part("cone"):
                        for run in small_circle(st.mean, st.alpha95, spec.net, spec.hemisphere):
                            scene.draw(_poly(run, self.R), f"{color}, line width=0.8pt, dashed")
                if d.mean:
                    with part("mean"):
                        if d.kind == "planes":
                            dd, dip = plane_of_pole(*trend_plunge(st.mean))
                            pts = great_circle(dd, dip, spec.net, spec.hemisphere)
                            scene.draw(_poly(pts, self.R), f"{color}, line width=1pt, dashed")
                        x, y = self.pos(st.mean)
                        add_marker(scene, "mean", x, y, color, 0.12)
                        if wanted("labels", spec.show.labels):
                            self.label_at(x, y, r"$\bar{m}$", color, 0.2)

    # -- the table -----------------------------------------------------------------------
    def table(self) -> List[List]:
        """Rows of the table: lists of cells (a picture, a string or a :class:`Cell`)."""
        spec, lay = self.spec, self.lay
        st_mode = spec.statement
        rows: List[List] = []
        names = plane_labels(spec)
        head = word("dip dir./dip" if spec.notation == "dip_direction/dip" else "strike/dip (RHR)")

        def title(text: str) -> List:
            return [Cell(text, span=3, spec="@{}l")]

        if spec.planes:
            rows.append(title(rf"\textbf{{{word('Planes')}}} ({head})"))
            for i, p in enumerate(spec.planes):
                with part("planes", names[i]):
                    color = COLORS[self.colors[f"p{i}"]]
                    mode = p.draw or spec.plane_style
                    sym = "" if st_mode else symbol("dot", color) if mode == "pole" else symbol("plane", color)
                    pt, pp = pole_of_plane(p.dip_direction, p.dip)
                    pole = word("pole") + " " + (BLANK if st_mode else fmt_line(pt, pp))
                    rows.append([sym, rf"\textbf{{{_tex(names[i], 12)}}} {fmt_plane(p.dip_direction, p.dip, spec.notation)}",
                                 pole])
        if spec.lines:
            rows.append(title(rf"\textbf{{{word('Lines')}}} ({word('trend/plunge')})"))
            for i, (ln, name) in enumerate(zip(spec.lines, line_labels(spec))):
                with part("measured_lines", name):
                    sym = "" if st_mode else symbol("triangle", COLORS[self.colors[f"l{i}"]])
                    rows.append([sym, rf"\textbf{{{_tex(name, 12)}}} {fmt_line(ln.trend, ln.plunge)}", ""])
        if lay.intersections:
            rows.append(title(rf"\textbf{{{word('Intersections')}}} ({word('trend/plunge')}, {word('angle')})"))
            for it in lay.intersections:
                with part("intersections", it.name):
                    sym = "" if st_mode else symbol("diamond", "black!85")
                    pair = rf"{_tex(it.a, 12)} $\cap$ {_tex(it.b, 12)}"
                    if st_mode:
                        value = BLANK
                    elif it.trend is None:
                        value = word("parallel")
                    else:
                        value = rf"{fmt_line(it.trend, it.plunge)}, {it.angle:.0f}$^\circ$"
                    rows.append([sym, rf"\textbf{{{it.name}}} = {pair}", value])
        for i, (d, st) in enumerate(zip(spec.datasets, lay.stats)):
            with part("sets", d.label or f"set_{i + 1}"):
                color = COLORS[self.colors[f"d{i}"]]
                name = _tex(d.label or f"{word('Set')} {i + 1}", 30)
                what = word("poles of planes" if d.kind == "planes" else "lines")
                with part("points"):
                    sym = "" if st_mode else symbol(d.marker, color, 0.065)
                rows.append([sym, Cell(rf"\textbf{{{name}}}{colon()} {st.n} {what}", span=2, spec="l")])
                mt, mp = trend_plunge(st.mean)
                if d.mean or d.cone:
                    if d.kind == "planes":
                        dd, dip = plane_of_pole(mt, mp)
                        value = BLANK if st_mode else (rf"{word('pole')} {fmt_line(mt, mp)}, {word('plane')} "
                                                       rf"{fmt_plane(dd, dip, spec.notation)}")
                    else:
                        value = BLANK if st_mode else fmt_line(mt, mp)
                    with part("mean"):
                        sym = "" if st_mode else symbol("mean", color, 0.09)
                    rows.append([sym, word("Mean"), value])
                    if not st_mode and st.kappa is not None:
                        kappa = r"$\infty$" if math.isinf(st.kappa) else decimal(f"{st.kappa:.1f}")
                        rows.append([None, "", rf"$k$ = {kappa}, $\alpha_{{95}}$ = {decimal(f'{st.alpha95:.1f}')}$^\circ$"])
                if d.girdle:
                    gt, gp = trend_plunge(st.eigenvectors[2])
                    dd, dip = plane_of_pole(gt, gp)
                    value = BLANK if st_mode else (rf"{word('axis')} {fmt_line(gt, gp)}, {word('plane')} {fmt_plane(dd, dip, spec.notation)}")
                    with part("girdle", "girdle_axis"):
                        sym = "" if st_mode else symbol("star", color, 0.09)
                    rows.append([sym, word("Girdle") + r", $\beta$", value])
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
            more = f" ({word('and {0} more').format(len(vals) - 80)})" if len(vals) > 80 else ""
            out.append(rf"\textbf{{{_tex(d.label or word('Set') + f' {i + 1}', 30)}}}{colon()} " + ", ".join(shown) + more)
        return out

    def draw(self) -> Scene:
        spec, R, scene = self.spec, self.R, self.scene
        self.frame()
        legend: List[List] = []
        if not spec.statement:
            self.contours(legend)
            self.datasets()
            self.planes()
            self.lines()
            self.intersections()
        with part("outer_circle"):
            scene.draw(P().circle((0, 0), R), "line width=1.1pt")
        for at, text, options, names in self.label_items:
            with restored(names), part("labels", f"label_{text}"):
                scene.node(at, text, options)
        net_name = "Schmidt net (equal-area)" if spec.net == "schmidt" else "Wulff net (equal-angle)"
        below = -R - (0.75 if spec.show.azimuths else 0.3)
        with part("net_name"):
            scene.node((0, below), f"{word(net_name)}, {word(spec.hemisphere + ' hemisphere')}",
                       "font=\\footnotesize\\sffamily, text=black!65, anchor=north")
        shown = wanted("table", spec.show.table)
        rows = self.table() if shown else []
        if not shown and wanted("legend", spec.show.legend) and not spec.statement:
            # the legend keeps the symbol rows, not the statistics under them
            rows = [r for r in self.table() if r[0] is not None] if spec.datasets else []
        rows += legend if (shown or spec.show.legend) else []
        right = round(R + (0.9 if spec.show.azimuths else 0.6), 2)
        top = round(R, 2)
        if rows:
            table = Table("@{}c@{\\hspace{6pt}}l l@{}", arraystretch=1.25)
            for row in rows:
                table.add(*["" if cell is None else cell for cell in row])
            with part("table"):
                scene.node((right, top), table, "anchor=north west, font=\\small\\sffamily, inner sep=0pt")
        if spec.statement and spec.datasets and wanted("table", spec.show.table):
            text = r"\par\smallskip ".join(self.data_lists())
            with part("measurements"):
                scene.node((round(-R, 2), round(-R - (1.35 if spec.show.azimuths else 0.9), 2)), text,
                           "anchor=north west, font=\\small\\sffamily, text width=6.5cm, inner sep=0pt, align=left")
        if spec.title:
            with part("title"):
                scene.node((0, round(R + 0.85, 2)), _tex(spec.title, 80), "font=\\large\\bfseries\\sffamily, anchor=south")
        return scene


@register
class StereonetTool(BaseTool):
    name = "stereonet"
    aliases = ("stereogram", "stereographic_projection", "schmidt_net", "wulff_net", "equal_area_net",
               "pole_figure", "stereogramme", "canevas_de_schmidt", "canevas_de_wulff")
    domain = "geology"
    layout_strategy = "width"
    layout_width_field = "radius"
    summary = ("Schmidt and Wulff nets: planes as great circles and poles, lines, intersections and angles, "
               "mean orientation with Fisher statistics, girdle and fold axis, density contours.")
    spec_model = StereonetSpec

    def to_scene(self, spec: StereonetSpec) -> Scene:
        return _Net(spec).draw()

    def facts(self, spec: StereonetSpec) -> Dict[str, Any]:
        return facts(spec)
