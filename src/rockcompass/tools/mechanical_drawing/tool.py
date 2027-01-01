"""The ``mechanical_drawing`` tool: views of a machined part in first-angle projection.

The views, with their hidden edges, and the section A-A are computed from the
solid by the engine; the dimensions come from the parameters of the features;
the title block gives the scale and the mass.
"""

import math
from typing import Any, Dict, List, Tuple

from ...drafting import Box, Drawing, NumberFormat, choose_scale, paper_factor, scale_fraction
from ...registry import register
from ...style import part, wanted
from ...render.escape import safe_text
from ...words import word
from .._base import BaseTool
from .engine import Model, ViewLines, build, compute_section, compute_view, facts, section_plane
from .schema import MechanicalDrawingSpec

GAP = 1.6            # paper cm between two views (room for the dimensions)
TITLES = {"front": "Front view", "top": "Top view", "left": "Left view", "right": "Right view",
          "bottom": "Bottom view", "iso": "Isometric view"}
DIAM = r"$\varnothing$"
ISO_WIDTH = 4.0     # paper cm kept for the isometric view


def _near(p: Tuple[float, float], a: Tuple[float, float], b: Tuple[float, float], reach: float) -> bool:
    """Whether the segment from ``a`` to ``b`` passes within ``reach`` of ``p``."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / ((dx * dx + dy * dy) or 1.0)
    t = min(max(t, 0.0), 1.0)
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy) < reach


def model_to_view(view: str, x: float, y: float, z: float) -> Tuple[float, float]:
    """Sheet coordinates (mm) of a model point in an orthographic view."""
    return {"front": (x, z), "top": (x, y), "left": (-y, z), "right": (y, z), "bottom": (x, -y)}[view]


class _Sheet:
    def __init__(self, spec: MechanicalDrawingSpec):
        self.spec = spec
        self.nf = NumberFormat(spec.sign)
        self.d = Drawing()
        self.model: Model = build(spec)
        self.views: Dict[str, ViewLines] = {}
        self.cells: List[Tuple[float, float, float, float]] = []
        for view in spec.views:
            if view == "front" and spec.section:
                self.views[view], self.cells = compute_section(self.model, section_plane(spec))
            else:
                self.views[view] = compute_view(self.model, view)
        self.boxes = {v: lines.bbox() for v, lines in self.views.items()}
        L, W, H = spec.base.extent
        fb = self.boxes["front"]
        H = fb[3] - fb[1]
        views = spec.views
        width = L + (W if "left" in views else 0) + (W if "right" in views else 0)
        height = H + (W if "top" in views else 0) + (W if "bottom" in views else 0)
        iso_w = iso_h = 0.0     # the isometric view has a fixed paper size: above the left view, else on the right
        self.iso_paper = ISO_WIDTH if "left" in views else ISO_WIDTH * 0.75
        if "iso" in views:
            ib = self.boxes["iso"]
            if "left" in views:
                iso_h = self.iso_paper * (ib[3] - ib[1]) / (ib[2] - ib[0]) + GAP + 0.4
            else:
                iso_w = self.iso_paper + GAP
        n_w = sum(v in views for v in ("left", "right"))
        n_h = sum(v in views for v in ("top", "bottom"))
        self.scale = choose_scale(width, height, "mm", 15.5 - GAP * n_w - iso_w, 15.0 - GAP * n_h - iso_h)
        self.k = paper_factor(self.scale, "mm")
        if "iso" in views:
            ib = self.boxes["iso"]
            self.iso_k = min(self.k, self.iso_paper / (ib[2] - ib[0]))
        else:
            self.iso_k = self.k
        self.origin: Dict[str, Tuple[float, float]] = {}
        self._layout()

    def mm(self, v: float) -> str:
        return self.nf.num(v, 1)

    def shown(self, view: str) -> bool:
        return view in self.origin and view not in self.spec.blank_views

    # ------------------------------------------------------------ layout
    def _layout(self) -> None:
        """First-angle projection: top view UNDER the front view, left view on its RIGHT, right view on its
        left, bottom view above."""
        k, b, spec = self.k, self.boxes, self.spec
        fx0, fy0, fx1, fy1 = b["front"]
        self.origin["front"] = (0.0, 0.0)
        dims = spec.show.dimensions and "front" not in spec.blank_views
        gap_below = GAP + ((1.4 if spec.base.type == "shaft" else 0.6) if dims else 0)
        if "top" in b:
            self.origin["top"] = (0.0, fy0 * k - gap_below - b["top"][3] * k)
        if "bottom" in b:
            self.origin["bottom"] = (0.0, fy1 * k + GAP + (0.6 if dims else 0) - b["bottom"][1] * k)
        if "left" in b:
            self.origin["left"] = (fx1 * k + GAP - b["left"][0] * k, 0.0)
        if "right" in b:
            self.origin["right"] = (fx0 * k - GAP - (0.6 if dims else 0) - b["right"][2] * k, 0.0)
        if "iso" in b:
            x0, y0, x1, y1 = b["iso"]
            if "left" in b:
                lx = self.origin["left"][0] + b["left"][0] * k
                bottom = fy1 * k + GAP + (0.6 if dims else 0) + 0.3
            else:
                lx = fx1 * k + GAP
                bottom = (fy0 + fy1) / 2 * k - (y1 - y0) / 2 * self.iso_k
            self.origin["iso"] = (lx - x0 * self.iso_k, bottom - y0 * self.iso_k)

    def P(self, view: str, x: float, y: float, z: float) -> Tuple[float, float]:
        u, v = model_to_view(view, x, y, z)
        o = self.origin[view]
        return o[0] + u * self.k, o[1] + v * self.k

    def V(self, view: str, p) -> Tuple[float, float]:
        k = self.iso_k if view == "iso" else self.k
        o = self.origin[view]
        return o[0] + p[0] * k, o[1] + p[1] * k

    # ------------------------------------------------------------ views
    def draw_views(self) -> None:
        d, spec = self.d, self.spec
        for view, lines in self.views.items():
            with part(f"{view}_view"):
                x0, y0, x1, y1 = self.boxes[view]
                section = view == "front" and spec.section
                if view in spec.blank_views:
                    a, b = self.V(view, (x0, y0)), self.V(view, (x1, y1))
                    with part("blank_view"):
                        d.rect((a[0] - 0.3, a[1] - 0.3), (b[0] + 0.3, b[1] + 0.3), "rc thin")
                else:
                    if section and self.cells:
                        self.hatch_cells(view)
                    with part("outlines"):
                        for line in lines.visible:
                            d.line([self.V(view, p) for p in line], "rc thick")
                    if wanted("hidden_edges", spec.show.hidden_edges) and not section and view != "iso":
                        with part("hidden_edges"):
                            for line in lines.hidden:
                                d.line([self.V(view, p) for p in line], "rc hidden", register=False)
                top = self.V(view, (x0, y1))[1]
                cx = (self.V(view, (x0, 0))[0] + self.V(view, (x1, 0))[0]) / 2
                title = word("Section A-A" if section else TITLES[view])
                lift = 0.85 if view in ("front", "bottom") and spec.show.dimensions and self.shown(view) else 0.4
                with part("view_names"):
                    d.put_text((cx, top + lift), rf"\textbf{{{title}}}", "south", r"\footnotesize")

    def hatch_cells(self, view: str) -> None:
        d = self.d
        rects = []
        xs, ys = [], []
        for x0, z0, x1, z1 in self.cells:
            a, b = self.V(view, (x0, z0)), self.V(view, (x1, z1))
            rects.append(f"({a[0]:.4f},{a[1]:.4f}) rectangle ({b[0]:.4f},{b[1]:.4f})")
            xs += [a[0], b[0]]
            ys += [a[1], b[1]]
        d.raw(r"\begin{scope}\clip " + " ".join(rects) + ";")
        box = Box(min(xs), min(ys), max(xs), max(ys))
        with part("hatching"):
            d._hatch_lines(box, 45, 0.1)
        d.raw(r"\end{scope}")
        d.soft.append(box)

    # ------------------------------------------------------------ axes
    def draw_axes(self) -> None:
        d, spec = self.d, self.spec
        b = spec.base
        L, W, H = b.extent
        if b.type == "shaft":
            r = W / 2
            if self.shown("front"):
                d.axis(self.P("front", 0, r, r), self.P("front", L, r, r), 0.25)
            if self.shown("top"):
                d.axis(self.P("top", 0, r, 0), self.P("top", L, r, 0), 0.25)
            if self.shown("bottom"):
                d.axis(self.P("bottom", 0, r, 0), self.P("bottom", L, r, 0), 0.25)
            for side in ("left", "right"):
                if self.shown(side):
                    d.center_mark(self.P(side, 0, r, r), r * self.k + 0.15)
            return
        holes = [(f.x, f.y, f.diameter, f.depth) for f in spec.features if f.type in ("hole", "counterbore")]
        center = (L / 2, W / 2)
        for f in spec.features:
            if f.type == "bore":
                holes.append((center[0], center[1], f.diameter, None))
            if f.type == "hole_circle":
                for i in range(f.count):
                    a = math.radians(f.start_angle + 360 * i / f.count)
                    holes.append((center[0] + f.pitch_diameter / 2 * math.cos(a),
                                  center[1] + f.pitch_diameter / 2 * math.sin(a), f.diameter, None))
                for view in ("top", "bottom"):
                    if self.shown(view):
                        c = self.P(view, center[0], center[1], 0)
                        d.raw(rf"\draw[rc axis] ({c[0]:.3f},{c[1]:.3f}) circle ({f.pitch_diameter / 2 * self.k:.3f});")
        y_cut = section_plane(spec) if spec.section else None
        for x, y, dia, depth in holes:
            for view in ("top", "bottom"):
                if self.shown(view):
                    d.center_mark(self.P(view, x, y, 0), dia / 2 * self.k + 0.12)
            z0 = H - depth if depth else 0
            if self.shown("front") and (y_cut is None or abs(y - y_cut) < dia / 2):
                d.axis(self.P("front", x, y, z0), self.P("front", x, y, H), 0.15)
            for side in ("left", "right"):
                if self.shown(side):
                    d.axis(self.P(side, x, y, z0), self.P(side, x, y, H), 0.15)
        if b.type == "disc":
            if self.shown("front"):
                d.axis(self.P("front", L / 2, 0, 0), self.P("front", L / 2, 0, H), 0.25)
            for side in ("left", "right"):
                if self.shown(side):
                    d.axis(self.P(side, 0, W / 2, 0), self.P(side, 0, W / 2, H), 0.25)
            for view in ("top", "bottom"):
                if self.shown(view):
                    d.center_mark(self.P(view, L / 2, W / 2, 0), L / 2 * self.k + 0.2)

    # ------------------------------------------------------------ dimensions
    def draw_dimensions(self) -> None:
        if self.spec.base.type == "shaft":
            self.shaft_dimensions()
        else:
            self.plate_dimensions()

    def shaft_dimensions(self) -> None:
        d, spec = self.d, self.spec
        b = spec.base
        L, W, H = b.extent
        r = W / 2
        if not self.shown("front"):
            return
        x, marks = 0.0, [0.0]
        for s in b.segments:
            xc = x + s.length / 2
            d.dimension(self.P("front", xc, r, r - s.diameter / 2), self.P("front", xc, r, r + s.diameter / 2), 0,
                        DIAM + self.mm(s.diameter), extension_lines=False)
            x += s.length
            marks.append(x)
        y_dim = self.P("front", 0, 0, 0)[1] - 0.6
        x0 = self.P("front", 0, 0, 0)[0]
        pts = [(x0 + m * self.k, y_dim) for m in marks]
        for m in marks:
            seg = spec.segment_at(min(max(m, 1e-6), L - 1e-6))
            with part("dimensions", "extension_lines"):
                d.segment((x0 + m * self.k, self.P("front", 0, r, r - seg.diameter / 2)[1] - 0.05),
                          (x0 + m * self.k, y_dim - 0.12), "rc thin", register=False)
        d.chain_dimensions(pts, 0, [self.mm(s.length) for s in b.segments])
        d.dimension((pts[0][0], y_dim - 0.65), (pts[-1][0], y_dim - 0.65), 0, self.mm(L), extension_lines=False)
        top_y = self.P("front", 0, 0, W)[1]
        for f in spec.features:
            seg = spec.segment_at(f.x)
            if f.type == "groove":
                target = self.P("front", f.x, r, r + seg.diameter / 2 - f.depth)
                d.leader(target, f"{word('groove')} {self.mm(f.width)} $\\times$ {self.mm(f.depth)}",
                         (target[0] + 1.0, top_y + 0.5))
            if f.type == "keyway":
                target = self.P("front", f.x, r, r + seg.diameter / 2 - f.depth / 2)
                d.leader(target, f"{word('keyway')} {self.mm(f.width)} $\\times$ {self.mm(f.depth)}, {word('length')} "
                                 f"{self.mm(f.length)}", (target[0] - 0.5, top_y + 0.95))
        if b.chamfer:
            with part("chamfers"):
                d.put_text((pts[0][0], y_dim - 1.25), f"{word('chamfers')} {self.mm(b.chamfer)} $\\times$ 45$^\\circ$",
                           "north west", r"\footnotesize")

    def circle_holes(self, f) -> List[Tuple[float, float]]:
        """The centres of a circle of holes, in the top view."""
        L, W, _ = self.spec.base.extent
        c = self.P("top", L / 2, W / 2, 0)
        r = f.pitch_diameter / 2 * self.k
        return [(c[0] + r * math.cos(t), c[1] + r * math.sin(t))
                for t in (math.radians(f.start_angle + 360 * i / f.count) for i in range(f.count))]

    def holes_crossed(self, a, b, own=None) -> int:
        """How many holes of the circles a line from ``a`` to ``b`` goes through, not counting ``own``."""
        n = 0
        for f in self.spec.features:
            if f.type != "hole_circle":
                continue
            reach = (f.counterbore_diameter or f.diameter) / 2 * self.k + 0.06
            for p in self.circle_holes(f):
                if own is None or math.hypot(p[0] - own[0], p[1] - own[1]) > 1e-6:
                    n += _near(p, a, b, reach)
        return n

    def plate_dimensions(self) -> None:
        d, spec = self.d, self.spec
        b = spec.base
        L, W, H = b.extent
        has_top = self.shown("top")
        if self.shown("front"):
            if b.type == "block":
                d.dimension(self.P("front", 0, 0, 0), self.P("front", L, 0, 0), -0.55, self.mm(L))
            elif not has_top:
                d.dimension(self.P("front", 0, 0, 0), self.P("front", L, 0, 0), -0.55, DIAM + self.mm(L))
            d.dimension(self.P("front", 0, 0, H), self.P("front", 0, 0, 0), -0.55, self.mm(H))
            for f in spec.features:
                if f.type == "boss":
                    x1 = f.x + f.length / 2
                    d.dimension(self.P("front", x1, 0, H + f.height), self.P("front", x1, 0, H), 0.55,
                                self.mm(f.height))
        if b.type == "block":
            if has_top:
                d.dimension(self.P("top", L, 0, 0), self.P("top", L, W, 0), -(1.1 if spec.section else 0.55),
                            self.mm(W))
            elif self.shown("left"):
                d.dimension(self.P("left", 0, W, 0), self.P("left", 0, 0, 0), -0.55, self.mm(W))
        elif has_top:
            c = self.P("top", L / 2, W / 2, 0)
            yb = c[1] - L / 2 * self.k - 0.75
            d.dimension((c[0] - L / 2 * self.k, yb), (c[0] + L / 2 * self.k, yb), 0, DIAM + self.mm(L),
                        extension_lines=False)
        if not has_top:
            return
        holes = [f for f in spec.features if f.type == "hole"]
        located = [f for f in spec.features if f.type in ("hole", "counterbore")]
        far = 1.1 if spec.section else 0.55        # room for the cutting-plane marks
        if located and b.type == "block":
            xs = sorted({round(f.x, 3) for f in located})
            ys = sorted({round(f.y, 3) for f in located})
            y_dim = self.P("top", 0, 0, 0)[1] - 0.55
            marks = [0.0] + xs
            pts = [(self.P("top", m, 0, 0)[0], y_dim) for m in marks]
            for m in xs:
                with part("dimensions", "extension_lines"):
                    d.segment((self.P("top", m, 0, 0)[0], self.P("top", 0, 0, 0)[1] - 0.05),
                              (self.P("top", m, 0, 0)[0], y_dim - 0.12), "rc thin", register=False)
            d.chain_dimensions(pts, 0, [self.mm(bb - aa) for aa, bb in zip(marks, marks[1:])])
            x_dim = self.P("top", 0, 0, 0)[0] - far
            ymarks = [0.0] + ys
            ypts = [(x_dim, self.P("top", 0, m, 0)[1]) for m in ymarks]
            for m in ys:
                left_hole = min(f.x for f in located if abs(f.y - m) < 1e-6)
                with part("dimensions", "extension_lines"):
                    d.segment((self.P("top", left_hole, m, 0)[0] - 0.3, self.P("top", 0, m, 0)[1]),
                              (x_dim - 0.12, self.P("top", 0, m, 0)[1]), "rc thin", register=False)
            with part("dimensions", "extension_lines"):
                d.segment((self.P("top", 0, 0, 0)[0] - 0.05, self.P("top", 0, 0, 0)[1]),
                          (x_dim - 0.12, self.P("top", 0, 0, 0)[1]), "rc thin", register=False)
            for (p, q), (ya, yb) in zip(zip(ypts, ypts[1:]), zip(ymarks, ymarks[1:])):
                d.dimension(q, p, 0, self.mm(yb - ya), extension_lines=False)
        left_x = self.P("top", 0, 0, 0)[0] - (far + 0.9 if located and b.type == "block" else 0.8)
        right_x = self.P("top", L, 0, 0)[0] + (far + 0.6 if b.type == "block" else 0.8)

        def note(x_model: float, target_right, target_left, label: str, dy: float = 0.0) -> None:
            """Leader to the nearer side of the view, so that it crosses no other feature."""
            if x_model <= L / 2 and b.type == "block":
                d.leader(target_left, label, (left_x, target_left[1] + dy), dot=False)
            else:
                d.leader(target_right, label, (right_x, target_right[1] + dy), dot=False)

        def rim(f_x: float, f_y: float, r: float):
            c = self.P("top", f_x, f_y, 0)
            a = r * self.k * 0.707
            return (c[0] + a, c[1] + a), (c[0] - a, c[1] + a)

        groups: Dict[Tuple, List] = {}
        for f in holes:
            groups.setdefault((f.diameter, f.depth or 0, f.counterbore_diameter, f.counterbore_depth), []).append(f)
        for (dia, depth, cb_d, cb_p), fs in groups.items():
            f = max(fs, key=lambda g: (g.y, g.x))
            label = (f"{len(fs)} {word('holes')} " if len(fs) > 1 else "") + DIAM + self.mm(dia) \
                + (f" {word('depth')} {self.mm(depth)}" if depth else "")
            if cb_d:
                label += f", {word('counterbored')} {DIAM}{self.mm(cb_d)} {word('depth')} {self.mm(cb_p)}"
            note(f.x, *rim(f.x, f.y, dia / 2), label, 0.6)
        recesses: Dict[Tuple[float, float], List] = {}
        for f in spec.features:
            if f.type == "counterbore":
                recesses.setdefault((f.diameter, f.depth), []).append(f)
        for (dia, depth), fs in recesses.items():
            f = max(fs, key=lambda g: (g.y, g.x))
            label = (f"{len(fs)} {word('counterbores')}" if len(fs) > 1 else word("counterbore")) \
                + f" {DIAM}{self.mm(dia)} {word('depth')} {self.mm(depth)}"
            note(f.x, *rim(f.x, f.y, dia / 2), label, 0.5)
        for f in spec.features:
            c0 = self.P("top", L / 2, W / 2, 0)
            if f.type == "bore":
                r = f.diameter / 2 * self.k
                spots = [((c0[0] + r * math.cos(t), c0[1] + r * math.sin(t)), (right_x, c0[1] + up))
                         for up in (0.9, 1.4, 1.9) for t in (math.pi / 4, math.pi / 6, math.pi / 3, math.pi / 12)]
                target, at = min(spots, key=lambda s: self.holes_crossed(s[0], s[1]))
                d.leader(target, f"{word('bore')} {DIAM}{self.mm(f.diameter)}", at, dot=False)
            elif f.type == "hole_circle":
                at = (right_x, c0[1] - 0.3)
                hp = min(self.circle_holes(f), key=lambda p: (self.holes_crossed(p, at, own=p),
                                                              round(math.hypot(p[0] - at[0], p[1] - at[1]), 3)))
                cb = (f", {word('counterbored')} {DIAM}{self.mm(f.counterbore_diameter)} {word('depth')} "
                      f"{self.mm(f.counterbore_depth)}" if f.counterbore_diameter else "")
                d.leader(hp, f"{f.count} {word('holes')} {DIAM}{self.mm(f.diameter)} {word('on')} {DIAM}{self.mm(f.pitch_diameter)}{cb}",
                         at, dot=False)
            elif f.type == "slot":
                c = self.P("top", f.x, W * 0.97, 0)
                note(f.x, c, c, f"{word('slot')} {self.mm(f.width)} $\\times$ {self.mm(f.depth)}")
            elif f.type == "pocket":
                c = self.P("top", f.x, f.y, 0)
                note(f.x, c, c, f"{word('pocket')} {self.mm(f.length)} $\\times$ {self.mm(f.width)} {word('depth')} {self.mm(f.depth)}",
                     -0.3)
            elif f.type == "boss":
                a = self.P("top", f.x + f.length / 2, f.y + f.width / 2, 0)
                bb = self.P("top", f.x - f.length / 2, f.y + f.width / 2, 0)
                note(f.x, a, bb, f"{word('boss')} {self.mm(f.length)} $\\times$ {self.mm(f.width)} $\\times$ "
                                 f"{self.mm(f.height)}", 0.4)

    def section_marks(self) -> None:
        if not self.spec.section or not self.shown("top"):
            return
        L, W, H = self.spec.base.extent
        y = section_plane(self.spec)
        a, b = self.P("top", 0, y, 0), self.P("top", L, y, 0)
        self.d.section_marks((a[0] - 0.5, a[1]), (b[0] + 0.5, b[1]), "A", (0, 1))

    def title_block(self) -> None:
        if not wanted("title_block", self.spec.show.title_block):
            return
        info = facts(self.spec, self.model)
        xs = [bx.x1 for bx in self.d.texts] + [p[0] for seg in self.d.segments for p in seg]
        ys = [bx.y0 for bx in self.d.texts] + [p[1] for seg in self.d.segments for p in seg]
        if not xs:                                                           # everything is hidden
            return
        mass = f"{self.nf.num(info['mass_kg'], 3)} kg" if self.spec.show.mass else ""
        rows = [(word("Part"), self.spec.name), (word("Material"), word(self.spec.material.replace("_", " "))),
                (word("Scale"), scale_fraction(self.scale)), (word("Mass"), mass)]
        self.d.title_block((max(xs), min(ys) - 0.6 - 0.45 * len(rows)), rows, width=7.0, row_height=0.45)

    def draw(self) -> str:
        self.draw_views()
        if wanted("center_lines", self.spec.show.axes):
            self.draw_axes()
        self.section_marks()
        if wanted("dimensions", self.spec.show.dimensions):
            self.draw_dimensions()
        self.title_block()
        return self.d.to_tikz()


@register
class MechanicalDrawingTool(BaseTool):
    name = "mechanical_drawing"
    reads_tikz = True
    aliases = ("machine_part", "part_drawing", "technical_drawing", "orthographic_views", "engineering_drawing")
    domain = "engineering"
    layout_strategy = "drafting"
    summary = ("Machined parts described by their features (block, disc or stepped shaft; holes, counterbores, "
               "bores, pockets, slots, bosses, grooves, keyways), drawn in first-angle views with hidden edges, "
               "a section and dimensions, with the mass computed.")
    spec_model = MechanicalDrawingSpec

    def to_tikz(self, spec: MechanicalDrawingSpec) -> str:
        return _Sheet(spec).draw()

    def facts(self, spec: MechanicalDrawingSpec) -> Dict[str, Any]:
        return facts(spec)
