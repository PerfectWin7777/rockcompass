"""The ``ternary`` tool: ternary diagrams and classification triangles drawn with TikZ."""

from __future__ import annotations

import re
from typing import Any, Dict, List, Tuple

from ...registry import register
from ...render.escape import safe_text
from .._base import BaseTool
from ..stereonet.schema import COLORS
from ..stereonet.tool import marker, symbol
from .engine import (SQ3, composition_header, composition_text, facts, field_shapes, place, side_of,
                     template_of, xy)
from .schema import TernarySpec

BLANK = r"\rule{2.2cm}{0.4pt}"
ROW_END = r" \\"
FILLS = ("blue", "orange", "green", "purple", "teal", "red", "brown", "magenta", "gray")


def _p(pt: Tuple[float, float]) -> str:
    return f"({pt[0]:.3f},{pt[1]:.3f})"


_FORMULA = re.compile(r"(?<![A-Za-z0-9\\])((?:[A-Z][a-z]?\d*){2,})(?![A-Za-z0-9])")
_ANCHORS = {"above right": ("south west", 1, 1), "above left": ("south east", -1, 1),
            "below right": ("north west", 1, -1), "below left": ("north east", -1, -1),
            "above": ("south", 0, 1), "below": ("north", 0, -1), "left": ("east", -1, 0),
            "right": ("west", 1, 0)}


def chem(text: str) -> str:
    """Escape a label and write the digits of chemical formulas (SiO2, Al2O3) as subscripts."""
    def sub(m: "re.Match[str]") -> str:
        word = m.group(1)
        if not any(c.isdigit() for c in word):
            return word
        return re.sub(r"(\d+)", r"\\textsubscript{\1}", word)
    return _FORMULA.sub(sub, safe_text(text))


def _num(fid: str) -> str:
    return safe_text(fid).replace("*", r"$^{*}$").replace("'", r"$'$")


class _Diagram:
    def __init__(self, spec: TernarySpec) -> None:
        self.spec = spec
        self.tpl = template_of(spec)
        self.s = side_of(spec)
        self.h = self.s * SQ3
        self.placed = place(spec)
        show = spec.show
        self.labels = show.field_labels
        if self.labels == "auto":
            self.labels = self.tpl.labels
        self.grid = self.tpl.grid if show.grid is None else show.grid
        self.ticks = self.tpl.ticks if show.ticks is None else show.ticks
        self.key = (self.labels == "numbers" and bool(self.tpl.fields)) if show.key is None else show.key
        self.apices = list(spec.apices) if spec.apices else list(self.tpl.apices)

    # -- frame -------------------------------------------------------------
    def corners(self):
        s, h = self.s, self.h
        return (0.0, h), (-s / 2, 0.0), (s / 2, 0.0), (0.0, -h)

    def grid_lines(self) -> List[str]:
        out = []
        halves = ("upper", "lower") if self.tpl.double else ("upper",)
        for half in halves:
            for k in range(1, 10):
                v = k / 10
                for a, b in (((v, 1 - v, 0), (v, 0, 1 - v)), ((1 - v, v, 0), (0, v, 1 - v)),
                             ((1 - v, 0, v), (0, 1 - v, v))):
                    out.append(rf"\draw[gray!40, line width=0.25pt] {_p(xy(half, a, self.s))} -- "
                               rf"{_p(xy(half, b, self.s))};")
        return out

    def tick_labels(self) -> List[str]:
        out = []
        s = self.s
        f = r"font=\scriptsize\sffamily, text=black!70"
        for k in range(0, 11):
            v = k / 10
            # top component along the left edge
            x, y = xy("upper", (v, 1 - v, 0), s)
            out.append(rf"\node[{f}, anchor=east] at ({x - 0.08:.3f},{y:.3f}) {{{k * 10}}};")
            # left component along the bottom edge (increasing to the left)
            x, y = xy("upper", (0, v, 1 - v), s)
            out.append(rf"\node[{f}, anchor=north, rotate=60] at ({x + 0.05:.3f},{y - 0.08:.3f}) {{{k * 10}}};")
            # right component along the right edge (increasing downwards)
            x, y = xy("upper", (1 - v, 0, v), s)
            out.append(rf"\node[{f}, anchor=west] at ({x + 0.08:.3f},{y + 0.05:.3f}) {{{k * 10}}};")
        titles = self.tpl.axis_titles if self.spec.template != "custom" else tuple(f"{a} (%)" for a in self.apices)
        if titles:
            T = [chem(t) for t in titles]
            h = self.h
            out.append(rf"\node[font=\small\sffamily, rotate=60, anchor=south] at ({-s / 4 - 0.85:.3f},{h / 2 + 0.43:.3f}) "
                       rf"{{{T[0]}}};")
            out.append(rf"\node[font=\small\sffamily, anchor=north] at (0,-0.95) {{{T[1]}}};")
            out.append(rf"\node[font=\small\sffamily, rotate=-60, anchor=south] at ({s / 4 + 0.85:.3f},{h / 2 + 0.43:.3f}) "
                       rf"{{{T[2]}}};")
        return out

    def frame(self) -> List[str]:
        T, L, R, F = self.corners()
        out = [rf"\draw[line width=1pt, line join=round] {_p(T)} -- {_p(L)} -- {_p(R)} -- cycle;"]
        if self.tpl.double:
            out.append(rf"\draw[line width=1pt, line join=round] {_p(L)} -- {_p(F)} -- {_p(R)};")
        f = r"font=\bfseries\sffamily"
        a = [chem(x) for x in self.apices]
        out.append(rf"\node[{f}, anchor=south] at ({T[0]:.3f},{T[1] + 0.12:.3f}) {{{a[0]}}};")
        if self.ticks:
            out.append(rf"\node[{f}, anchor=north east] at ({L[0] - 0.25:.3f},{L[1] - 0.05:.3f}) {{{a[1]}}};")
            out.append(rf"\node[{f}, anchor=north west] at ({R[0] + 0.25:.3f},{R[1] - 0.05:.3f}) {{{a[2]}}};")
        elif self.tpl.double:
            out.append(rf"\node[{f}, anchor=east] at ({L[0] - 0.12:.3f},{L[1]:.3f}) {{{a[1]}}};")
            out.append(rf"\node[{f}, anchor=west] at ({R[0] + 0.12:.3f},{R[1]:.3f}) {{{a[2]}}};")
            out.append(rf"\node[{f}, anchor=north] at ({F[0]:.3f},{F[1] - 0.12:.3f}) {{{a[3]}}};")
        else:
            out.append(rf"\node[{f}, anchor=north east] at ({L[0] - 0.05:.3f},{L[1] - 0.05:.3f}) {{{a[1]}}};")
            out.append(rf"\node[{f}, anchor=north west] at ({R[0] + 0.05:.3f},{R[1] - 0.05:.3f}) {{{a[2]}}};")
        return out

    # -- fields ------------------------------------------------------------
    def fields(self) -> List[str]:
        out: List[str] = []
        shapes = field_shapes(self.spec)
        show = self.spec.show
        if show.fill:
            for i, sh in enumerate(shapes):
                c = COLORS[FILLS[i % len(FILLS)]]
                for poly in sh.polygons:
                    out.append(rf"\fill[{c}!10!white] " + " -- ".join(_p(q) for q in poly) + " -- cycle;")
        if self.grid:
            out += self.grid_lines()
        if show.fields:
            seen = set()
            for sh in shapes:
                for poly in sh.polygons:
                    n = len(poly)
                    for i in range(n):
                        a, b = poly[i], poly[(i + 1) % n]
                        key = tuple(sorted(((round(a[0], 3), round(a[1], 3)), (round(b[0], 3), round(b[1], 3)))))
                        if key in seen or key[0] == key[1]:
                            continue
                        seen.add(key)
                        out.append(rf"\draw[black!75, line width=0.5pt] {_p(a)} -- {_p(b)};")
        if self.labels != "none" and shapes:
            numbers = self.labels == "numbers"
            for sh in shapes:
                fd = sh.field
                text = _num(fd.id) if numbers else (fd.label or safe_text(fd.name))
                if not numbers and not fd.label:
                    text = safe_text(fd.name)
                font = r"\scriptsize\sffamily" if numbers else r"\scriptsize\sffamily\itshape"
                x, y = sh.label_xy
                if fd.outside:
                    # straight out to the side of the triangle at the label's height
                    edge = (self.h - max(y, 0.0)) / self.h * self.s / 2 if y >= 0 else self.s / 2
                    sign = 1 if fd.outside == "right" else -1
                    tx = sign * (edge + 0.9)
                    ty = y + 0.25
                    out.append(rf"\draw[black!55, line width=0.3pt] ({x:.3f},{y:.3f}) -- ({tx - sign * 0.05:.3f},{ty:.3f});")
                    anchor = "west" if sign > 0 else "east"
                    out.append(rf"\node[font={font}, anchor={anchor}, text=black!80] at ({tx:.3f},{ty:.3f}) {{{text}}};")
                else:
                    out.append(rf"\node[font={font}, align=center, text=black!80, inner sep=1pt] at "
                               rf"({x:.3f},{y:.3f}) {{{text}}};")
        return out

    # -- points ------------------------------------------------------------
    def color_of(self, i: int) -> str:
        p = self.spec.points[i]
        return COLORS[p.color or self.spec.color]

    def marker_of(self, i: int) -> str:
        return self.spec.points[i].marker or self.spec.marker

    def lines(self) -> List[str]:
        out = []
        from .engine import normalise
        for ln in self.spec.lines:
            ends = []
            for v in (ln.start, ln.end):
                half, fr, _pct, _t = normalise(self.tpl, v)
                ends.append(xy(half, fr, self.s))
            style = {"solid": "", "dashed": ", dashed", "dotted": ", dotted",
                     "arrow": ", -{Stealth[length=2.5mm]}"}[ln.style]
            col = COLORS[ln.color]
            out.append(rf"\draw[{col}, line width=0.9pt{style}] {_p(ends[0])} -- {_p(ends[1])}"
                       + (rf" node[midway, sloped, above, font=\scriptsize\sffamily] {{{safe_text(ln.label)}}}"
                          if ln.label else "") + ";")
        return out

    def points(self) -> List[str]:
        out = []
        if self.spec.connect and len(self.placed) > 1:
            for a, b in zip(self.placed[:-1], self.placed[1:]):
                out.append(rf"\draw[black!65, line width=0.7pt, -{{Stealth[length=2mm]}}, shorten >=1.2mm, "
                           rf"shorten <=1.2mm] ({a.x:.3f},{a.y:.3f}) -- ({b.x:.3f},{b.y:.3f});")
        for i, p in enumerate(self.placed):
            out.append(marker(self.marker_of(i), p.x, p.y, self.color_of(i), 0.085))
            if self.spec.show.point_labels and self.spec.points[i].label:
                anchor, dx, dy = _ANCHORS[self.spec.points[i].position]
                out.append(rf"\node[font=\scriptsize\bfseries\sffamily, text={self.color_of(i)}!75!black, "
                           rf"anchor={anchor}, inner sep=1.5pt] at ({p.x + 0.05 * dx:.3f},{p.y + 0.05 * dy:.3f}) "
                           rf"{{{chem(p.label)}}};")
        return out

    # -- table -------------------------------------------------------------
    def table(self) -> List[str]:
        spec = self.spec
        rows: List[str] = []
        if spec.points and spec.show.table:
            classified = bool(self.tpl.fields)
            head = composition_header(self.tpl, self.placed)
            cols = r"@{}c@{\hspace{4pt}}l l" + (" l" if classified else "") + "@{}"
            rows.append(rf"\begin{{tabular}}{{{cols}}}")
            hdr = rf" & \textbf{{Point}} & \textbf{{{chem(head)} (\%)}}"
            if classified:
                hdr += r" & \textbf{Field}"
            rows.append(hdr + ROW_END)
            rows.append(r"\hline")
            for i, p in enumerate(self.placed):
                sym = "" if spec.statement else symbol(self.marker_of(i), self.color_of(i))
                comp = composition_text(self.tpl, p, head == "Composition")
                row = rf"{sym} & {chem(p.label)} & {comp}"
                if classified:
                    if spec.statement:
                        row += f" & {BLANK}"
                    elif p.field is None:
                        row += r" & \textit{outside the fields}"
                    else:
                        num = _num(p.field.id) + " " if self.labels == "numbers" else ""
                        row += f" & {num}{safe_text(p.field.name)}"
                rows.append(row + ROW_END)
            rows.append(r"\end{tabular}")
        key: List[str] = []
        if self.key and self.tpl.fields:
            key.append(r"\begin{tabular}{@{}r@{\hspace{5pt}}l@{}}")
            key.append(r"\multicolumn{2}{@{}l}{\textbf{Fields}}" + ROW_END)
            for fd in self.tpl.fields:
                key.append(rf"{_num(fd.id)} & {safe_text(fd.name)}" + ROW_END)
            key.append(r"\end{tabular}")
        return rows, key

    def draw(self) -> str:
        spec = self.spec
        out = [r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily]"]
        out += self.fields()
        if self.ticks:
            out += self.tick_labels()
        out += self.frame()
        out += self.lines()
        if not spec.statement:
            out += self.points()
        rows, key = self.table()
        right = self.s / 2 + (1.6 if self.ticks else 0.9)
        top = self.h
        if rows:
            out.append(rf"\node[anchor=north west, font=\footnotesize\sffamily, inner sep=0pt] at "
                       rf"({right:.3f},{top:.3f}) (rctable) {{" + "\n".join(rows) + "};")
        if key:
            body = "\n".join(key)
            if rows:
                out.append(r"\node[anchor=north west, font=\scriptsize\sffamily, inner sep=0pt] at "
                           r"([yshift=-0.45cm]rctable.south west) {" + body + "};")
            else:
                out.append(rf"\node[anchor=north west, font=\scriptsize\sffamily, inner sep=0pt] at "
                           rf"({right:.3f},{top:.3f}) {{" + body + "};")
        bottom = -self.h if self.tpl.double else 0.0
        notes = []
        if self.tpl.note:
            notes.append(safe_text(self.tpl.note))
        title = spec.title if spec.title is not None else (self.tpl.title or None)
        if title:
            out.append(rf"\node[font=\bfseries\sffamily, anchor=south] at (0,{self.h + 0.75:.3f}) "
                       rf"{{{chem(title)}}};")
        if notes:
            y = bottom - (1.5 if self.ticks else 0.7)
            out.append(rf"\node[font=\scriptsize\sffamily\itshape, text=black!70, anchor=north] at (0,{y:.3f}) "
                       rf"{{{' '.join(notes)}}};")
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)


@register
class TernaryTool(BaseTool):
    name = "ternary"
    aliases = ("ternary_diagram", "triangular_diagram", "triangle_plot", "qapf", "qapf_diagram",
               "streckeisen", "soil_texture_triangle", "texture_triangle", "folk_diagram", "shepard_diagram",
               "diagramme_ternaire", "triangle_des_textures")
    domain = "geology"
    summary = ("Ternary diagrams: QAPF (plutonic, volcanic), Folk sandstones, Shepard sediments, USDA soil "
               "texture or any three components, with every point placed and named")
    spec_model = TernarySpec

    def to_tikz(self, spec: Any) -> str:
        return _Diagram(self.validate(spec)).draw()

    def facts(self, spec: Any) -> Dict[str, Any]:
        return facts(self.validate(spec))
