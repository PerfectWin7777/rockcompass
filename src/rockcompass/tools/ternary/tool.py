"""The ``ternary`` tool: ternary diagrams and classification triangles."""

from __future__ import annotations

import math
import re
from typing import Any, Dict, List, Optional, Tuple

from ...drafting.drawing import text_size
from ...registry import register
from ...render.escape import safe_text
from ...scene import Cell, P, Ref, Scene, Table
from ...style import part, table_cell, wanted
from ...words import word
from .._axis import _crosses, _overlap
from .._base import BaseTool
from ..stereonet.schema import COLORS
from ..stereonet.tool import add_marker, symbol
from .engine import (SQ3, composition_header, composition_text, facts, field_shapes, place, side_of,
                     template_of, xy)
from .schema import TernarySpec

BLANK = r"\rule{2.2cm}{0.4pt}"
FILLS = ("blue", "orange", "green", "purple", "teal", "red", "brown", "magenta", "gray")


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


def per_cent(title: str) -> str:
    """``Clay (%)`` in the language of the figure."""
    return f"{word(title[:-4])} (%)" if title.endswith(" (%)") else word(title)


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
        shown = wanted("field_labels", self.labels != "none")
        self.labels = "none" if not shown else "names" if self.labels == "none" else self.labels
        self.grid = wanted("grid", self.tpl.grid if show.grid is None else show.grid)
        self.ticks = wanted("ticks", self.tpl.ticks if show.ticks is None else show.ticks)
        self.key = wanted("key", (self.labels == "numbers" and bool(self.tpl.fields)) if show.key is None else show.key)
        self.apices = list(spec.apices) if spec.apices else list(self.tpl.apices)
        self.field_boxes: List[Tuple[float, float, float, float]] = []       # the names written inside the fields

    # -- frame -------------------------------------------------------------
    def corners(self):
        s, h = self.s, self.h
        return (0.0, h), (-s / 2, 0.0), (s / 2, 0.0), (0.0, -h)

    def grid_lines(self, scene: Scene) -> None:
        halves = ("upper", "lower") if self.tpl.double else ("upper",)
        for half in halves:
            for k in range(1, 10):
                v = k / 10
                for a, b in (((v, 1 - v, 0), (v, 0, 1 - v)), ((1 - v, v, 0), (0, v, 1 - v)),
                             ((1 - v, 0, v), (0, 1 - v, v))):
                    with part("grid"):
                        scene.line([xy(half, a, self.s), xy(half, b, self.s)], "gray!40, line width=0.25pt")

    def tick_labels(self, scene: Scene) -> None:
        s = self.s
        f = r"font=\scriptsize\sffamily, text=black!70"
        for k in range(0, 11):
            with part("ticks", "tick_labels"):
                v = k / 10
                # top component along the left edge
                x, y = xy("upper", (v, 1 - v, 0), s)
                scene.node((x - 0.08, y), str(k * 10), f"{f}, anchor=east")
                # left component along the bottom edge (increasing to the left)
                x, y = xy("upper", (0, v, 1 - v), s)
                scene.node((x + 0.05, y - 0.08), str(k * 10), f"{f}, anchor=north, rotate=60")
                # right component along the right edge (increasing downwards)
                x, y = xy("upper", (1 - v, 0, v), s)
                scene.node((x + 0.08, y + 0.05), str(k * 10), f"{f}, anchor=west")
        titles = self.tpl.axis_titles if self.spec.template != "custom" else tuple(f"{a} (%)" for a in self.apices)
        if titles:
            T = [chem(per_cent(t)) for t in titles]
            h = self.h
            with part("axis_titles", self.apices[0]):
                scene.node((-s / 4 - 0.85, h / 2 + 0.43), T[0], r"font=\small\sffamily, rotate=60, anchor=south")
            with part("axis_titles", self.apices[1]):
                scene.node((0, -0.95), T[1], r"font=\small\sffamily, anchor=north")
            with part("axis_titles", self.apices[2]):
                scene.node((s / 4 + 0.85, h / 2 + 0.43), T[2], r"font=\small\sffamily, rotate=-60, anchor=south")

    def frame(self, scene: Scene) -> None:
        T, L, R, F = self.corners()
        with part("frame"):
            scene.line([T, L, R], "line width=1pt, line join=round", closed=True)
            if self.tpl.double:
                scene.line([L, F, R], "line width=1pt, line join=round")
        f = r"font=\bfseries\sffamily"
        a = [chem(word(x)) for x in self.apices]
        with part("apices", self.apices[0]):
            scene.node((T[0], T[1] + 0.12), a[0], f"{f}, anchor=south")
        if self.ticks:
            with part("apices", self.apices[1]):
                scene.node((L[0] - 0.25, L[1] - 0.05), a[1], f"{f}, anchor=north east")
            with part("apices", self.apices[2]):
                scene.node((R[0] + 0.25, R[1] - 0.05), a[2], f"{f}, anchor=north west")
        elif self.tpl.double:
            with part("apices", self.apices[1]):
                scene.node((L[0] - 0.12, L[1]), a[1], f"{f}, anchor=east")
            with part("apices", self.apices[2]):
                scene.node((R[0] + 0.12, R[1]), a[2], f"{f}, anchor=west")
            with part("apices", self.apices[3]):
                scene.node((F[0], F[1] - 0.12), a[3], f"{f}, anchor=north")
        else:
            with part("apices", self.apices[1]):
                scene.node((L[0] - 0.05, L[1] - 0.05), a[1], f"{f}, anchor=north east")
            with part("apices", self.apices[2]):
                scene.node((R[0] + 0.05, R[1] - 0.05), a[2], f"{f}, anchor=north west")

    # -- fields ------------------------------------------------------------
    def fields(self, scene: Scene) -> None:
        shapes = field_shapes(self.spec)
        show = self.spec.show
        if wanted("field_fills", show.fill):
            for i, sh in enumerate(shapes):
                c = COLORS[FILLS[i % len(FILLS)]]
                with part("fields", "field_fills", sh.field.name):
                    for poly in sh.polygons:
                        scene.fill(P.poly(poly, closed=True), f"{c}!10!white")
        if self.grid:
            self.grid_lines(scene)
        if wanted("boundaries", show.fields):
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
                        with part("boundaries"):
                            scene.line([a, b], "black!75, line width=0.5pt")
        if self.labels != "none" and shapes:
            numbers = self.labels == "numbers"
            for sh in shapes:
                fd = sh.field
                text = _num(fd.id) if numbers else self.field_label(fd)
                if not numbers and not fd.label:
                    text = safe_text(word(fd.name))
                font = r"\scriptsize\sffamily" if numbers else r"\scriptsize\sffamily\itshape"
                x, y = sh.label_xy
                with part("field_labels", sh.field.name, f"label_{sh.field.name}"):
                    if fd.outside:
                        # straight out to the side of the triangle at the label's height
                        edge = (self.h - max(y, 0.0)) / self.h * self.s / 2 if y >= 0 else self.s / 2
                        sign = 1 if fd.outside == "right" else -1
                        tx = sign * (edge + 0.9)
                        ty = y + 0.25
                        with part("leaders"):
                            scene.line([(x, y), (tx - sign * 0.05, ty)], "black!55, line width=0.3pt")
                        anchor = "west" if sign > 0 else "east"
                        scene.node((tx, ty), text, f"font={font}, anchor={anchor}, text=black!80")
                    else:
                        w, h = text_size(text, r"\scriptsize")
                        self.field_boxes.append((x - w / 2, y - h / 2, x + w / 2, y + h / 2))
                        scene.node((x, y), text, f"font={font}, align=center, text=black!80, inner sep=1pt")

    # -- points ------------------------------------------------------------
    def color_of(self, i: int) -> str:
        p = self.spec.points[i]
        return COLORS[p.color or self.spec.color]

    def marker_of(self, i: int) -> str:
        return self.spec.points[i].marker or self.spec.marker

    def lines(self, scene: Scene) -> None:
        from .engine import normalise
        for ln in self.spec.lines:
            with part("segments", *([ln.label] if ln.label else [])):
                ends = []
                for v in (ln.start, ln.end):
                    half, fr, _pct, _t = normalise(self.tpl, v)
                    ends.append(xy(half, fr, self.s))
                style = {"solid": "", "dashed": ", dashed", "dotted": ", dotted",
                         "arrow": ", -{Stealth[length=2.5mm]}"}[ln.style]
                col = COLORS[ln.color]
                scene.line(ends, f"{col}, line width=0.9pt{style}")
                if ln.label:
                    # the label sits on the middle of the segment, along it, above it
                    (x0, y0), (x1, y1) = ends
                    angle = math.degrees(math.atan2(y1 - y0, x1 - x0))
                    if angle > 90 or angle < -90:
                        angle += 180 if angle < 0 else -180
                    scene.node(((x0 + x1) / 2, (y0 + y1) / 2), safe_text(ln.label),
                               f"rotate={angle:.4f}, anchor=south, font=\\scriptsize\\sffamily")

    def field_label(self, fd) -> str:
        """The name written in a field, on two lines where the template gives two (on any break for a translation)."""
        name = word(fd.name)
        if name == fd.name or not fd.label:
            return fd.label or safe_text(name)
        words = name.replace("-", "- ").split()
        cut = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:])))) \
            if len(words) > 1 else 0
        lines = [" ".join(words[:cut]), " ".join(words[cut:])] if cut else words
        return "\\\\".join(safe_text(x.replace("- ", "-")) for x in lines)

    def label_places(self) -> List[str]:
        """Where each point's label goes: the place asked for, or the first one clear of the fields' names, of the
        sides of the triangle, of the other points and of their labels."""
        T, L, R, F = self.corners()
        sides = [L, T, R, F, L] if self.tpl.double else [L, T, R, L]
        dots = [(p.x - 0.09, p.y - 0.09, p.x + 0.09, p.y + 0.09) for p in self.placed]
        taken: List[Tuple[float, float, float, float]] = []
        out = []
        for i, p in enumerate(self.placed):
            w, h = text_size(p.label, r"\scriptsize")
            h *= 0.75

            def box(place: str) -> Tuple[float, float, float, float]:
                _, dx, dy = _ANCHORS[place]
                x = p.x + 0.1 * dx + (dx - 1) * w / 2
                y = p.y + 0.1 * dy + (dy - 1) * h / 2
                return x, y, x + w, y + h

            def cost(place: str) -> float:
                b = box(place)
                return (3 * sum(_overlap(b, t) for t in taken) + 3 * sum(_overlap(b, d) for j, d in enumerate(dots) if j != i)
                        + 2 * sum(_overlap(b, f) for f in self.field_boxes) + 2 * _crosses(sides, b, 0.0))

            asked = self.spec.points[i]
            place = asked.position if "position" in asked.model_fields_set else min(_ANCHORS, key=cost)
            taken.append(box(place))
            out.append(place)
        return out

    def points(self, scene: Scene) -> None:
        places = self.label_places()
        if self.spec.connect and len(self.placed) > 1:
            for a, b in zip(self.placed[:-1], self.placed[1:]):
                with part("path_arrows"):
                    scene.line([(a.x, a.y), (b.x, b.y)], "black!65, line width=0.7pt, -{Stealth[length=2mm]}, "
                               "shorten >=1.2mm, shorten <=1.2mm")
        for i, p in enumerate(self.placed):
            with part("points", p.label):
                add_marker(scene, self.marker_of(i), p.x, p.y, self.color_of(i), 0.085)
                if wanted("point_labels", self.spec.show.point_labels) and self.spec.points[i].label:
                    anchor, dx, dy = _ANCHORS[places[i]]
                    with part("point_labels"):
                        scene.node((p.x + 0.05 * dx, p.y + 0.05 * dy), chem(p.label),
                                   f"font=\\scriptsize\\bfseries\\sffamily, text={self.color_of(i)}!75!black, "
                                   f"anchor={anchor}, inner sep=1.5pt")

    # -- table -------------------------------------------------------------
    def table(self) -> Tuple[Optional[Table], Optional[Table]]:
        spec = self.spec
        rows = None
        if spec.points and wanted("table", spec.show.table):
            classified = bool(self.tpl.fields)
            head = composition_header(self.tpl, self.placed)
            rows = Table(r"@{}c@{\hspace{6pt}}l l" + (" l" if classified else "") + "@{}")
            hdr = ["", rf"\textbf{{{word('Point')}}}", rf"\textbf{{{chem(' / '.join(word(k) for k in head.split(' / ')))} (\%)}}"]
            if classified:
                hdr.append(rf"\textbf{{{word('Field')}}}")
            rows.add(*hdr)
            rows.rule()
            for i, p in enumerate(self.placed):
                with part("points", p.label):
                    sym = "" if spec.statement else symbol(self.marker_of(i), self.color_of(i))
                comp = composition_text(self.tpl, p, head == "Composition")
                row = [sym, table_cell(chem(p.label), "table", p.label), table_cell(comp, "table", "compositions", p.label)]
                if classified:
                    if spec.statement:
                        row.append(BLANK)
                    elif p.field is None:
                        row.append(rf"\textit{{{word('outside the fields')}}}")
                    else:
                        num = _num(p.field.id) + " " if self.labels == "numbers" else ""
                        row.append(table_cell(f"{num}{safe_text(word(p.field.name))}", "table", "field_names", p.label))
                rows.add(*row)
        key = None
        if self.key and self.tpl.fields:
            key = Table("@{}r l@{}", tabcolsep="2.5pt")       # half the gap each: a coloured name leaves the number clear
            key.add(Cell(rf"\textbf{{{word('Fields')}}}", span=2, spec="@{}l"))
            for fd in self.tpl.fields:
                key.add(table_cell(_num(fd.id), "key", fd.name), table_cell(safe_text(word(fd.name)), "key", fd.name))
        return rows, key

    def draw(self) -> Scene:
        spec = self.spec
        scene = Scene(options="x=1cm, y=1cm, font=\\sffamily")
        self.fields(scene)
        if self.ticks:
            self.tick_labels(scene)
        self.frame(scene)
        self.lines(scene)
        if not spec.statement:
            self.points(scene)
        rows, key = self.table()
        right = self.s / 2 + (1.6 if self.ticks else 0.9)
        top = self.h
        if rows is not None:
            with part("table"):
                scene.node((right, top), rows, "anchor=north west, font=\\footnotesize\\sffamily, inner sep=0pt",
                           name="rctable")
        if key is not None:
            at = Ref("rctable", "south west", yshift="-0.45cm") if rows is not None else (right, top)
            with part("key"):
                scene.node(at, key, "anchor=north west, font=\\scriptsize\\sffamily, inner sep=0pt")
        bottom = -self.h if self.tpl.double else 0.0
        notes = []
        if self.tpl.note:
            notes.append(safe_text(self.tpl.note))
        title = spec.title if spec.title is not None else (self.tpl.title or None)
        if title:
            with part("title"):
                scene.node((0, self.h + 0.75), chem(word(title)), "font=\\bfseries\\sffamily, anchor=south")
        if notes:
            y = bottom - (1.5 if self.ticks else 0.7)
            with part("notes"):
                scene.node((0, y), " ".join(notes), "font=\\scriptsize\\sffamily\\itshape, text=black!70, anchor=north")
        return scene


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

    def to_scene(self, spec: Any) -> Scene:
        return _Diagram(self.validate(spec)).draw()

    def facts(self, spec: Any) -> Dict[str, Any]:
        return facts(self.validate(spec))
