"""The ``foundation_section`` tool: cross-section of a wall on a strip footing, for quantity surveying.

Levels, outlines and quantities come from :mod:`.engine`; this module only
draws them with the shared drafting kernel. A tall wall is drawn broken, its
true height dimensioned.
"""

import random
from typing import Any, Dict, List, Tuple

from ...drafting import Drawing, NumberFormat, choose_scale, paper_factor, pt, scale_fraction
from ...drafting.drawing import text_size
from ...registry import register
from ...style import part, wanted
from ...render.escape import safe_text
from ...words import word
from .._base import BaseTool
from .engine import facts, levels, outlines, part_names, widths
from .schema import FoundationSectionSpec

MAX_WALL_DRAWN = 60.0     # cm of wall drawn at most; a taller wall is broken
FONT = r"\footnotesize"
GROUND_OUT = 1.0          # paper cm of natural ground drawn beyond the trench

Point = Tuple[float, float]


class _Figure:
    def __init__(self, spec: FoundationSectionSpec):
        self.spec = spec
        self.d = Drawing()
        self.nf = NumberFormat(spec.sign)
        self.lv = levels(spec)
        self.w = widths(spec)
        self.parts = outlines(spec)
        # Everything is drawn with the slab (if any) on the right; a slab on the left mirrors the figure.
        self.m = -1.0 if spec.slab and spec.slab.side == "left" else 1.0
        lv = self.lv
        slab_top = lv.ground + (spec.slab.hardcore + spec.slab.thickness if spec.slab else 0.0)
        top_buried = max(slab_top, lv.sloped_top)     # the break goes above the ground and the slab
        drawn = spec.wall_height
        if spec.wall_height > MAX_WALL_DRAWN:
            drawn = max(MAX_WALL_DRAWN, top_buried - lv.sloped_top + 40.0)
        self.broken = drawn < spec.wall_height - 1e-9
        self.drawn_wall = min(drawn, spec.wall_height)
        self.wall_top = lv.sloped_top + self.drawn_wall
        self.ring_top = self.wall_top + spec.ring_beam_height
        self.break_y = (top_buried + self.wall_top) / 2
        slab_w = spec.slab.width if spec.slab else 0.0
        self.right_real = max(self.w["trench"] / 2, spec.wall_thickness / 2 + slab_w)
        self.top_buried = top_buried
        width_real = self.w["trench"] / 2 + self.right_real
        height_real = max(self.ring_top, slab_top)
        self.scale = choose_scale(width_real, height_real, "cm", 8.0, 9.0)
        self.k = paper_factor(self.scale, "cm")

    # ---------------------------------------------------------------- helpers
    def P(self, x: float, y: float) -> Point:
        return (self.m * x * self.k, y * self.k)

    def Ps(self, pts) -> List[Point]:
        return [self.P(x, y) for x, y in pts]

    def cm(self, value: float) -> str:
        return self.nf.num(value, 1)

    def wall_y(self, y: float) -> float:
        """Real height -> drawn height (the wall above the break is drawn shorter)."""
        if not self.broken or y <= self.break_y:
            return y
        if y >= self.lv.wall_top:
            return self.wall_top + (y - self.lv.wall_top)
        return self.break_y

    # ---------------------------------------------------------------- parts
    def ground_and_trench(self) -> None:
        d, lv, tr = self.d, self.lv, self.w["trench"] / 2
        g = self.P(0, lv.ground)[1]
        left, right = self.P(-tr, 0)[0], self.P(tr, 0)[0]
        lo, hi = min(left, right), max(left, right)
        far = max(abs(self.P(self.right_real, 0)[0]), hi) + 0.6
        d.ground((lo - GROUND_OUT, g), (lo, g))
        d.ground((hi, g), (far if self.m > 0 else hi + 0.6, g))
        if self.m < 0:
            d.ground((-far, g), (lo - GROUND_OUT, g))
        with part("trench"):
            d.line(self.Ps([(-tr, lv.ground), (-tr, 0), (tr, 0), (tr, lv.ground)]), "rc medium")
        self.ngl = (lo - GROUND_OUT, g) if self.m > 0 else (hi + GROUND_OUT, g)

    def backfill(self) -> None:
        s, lv, w = self.spec, self.lv, self.w
        if lv.ground <= lv.footing_top + 1e-9 or w["trench"] <= s.wall_thickness:
            return
        t, f, l, tr = s.wall_thickness / 2, w["footing"] / 2, w["lean"] / 2, w["trench"] / 2
        for side in (-1, 1):
            poly = [(side * tr, 0.0), (side * l, 0.0), (side * l, lv.lean_top), (side * f, lv.lean_top),
                    (side * f, lv.footing_top)]
            if lv.ground >= lv.sloped_top:
                poly += [(side * t, lv.sloped_top), (side * t, lv.ground)]
            else:
                x = f + (t - f) * (lv.ground - lv.footing_top) / s.sloped_top_height
                poly += [(side * x, lv.ground)]
            poly += [(side * tr, lv.ground)]
            with part("backfill"):
                self.d.hatch(self.Ps(poly), "earth", spacing=0.13)

    def concrete(self) -> None:
        d, s, lv = self.d, self.spec, self.lv
        if "lean" in self.parts:
            with part("lean"):
                d.polygon(self.Ps(self.parts["lean"]), "rc medium", fill="gray!15")
        t, f = s.wall_thickness / 2, s.footing_width / 2
        footing = [(-f, lv.lean_top), (f, lv.lean_top), (f, lv.footing_top)]
        footing += [(t, lv.sloped_top), (-t, lv.sloped_top)] if s.sloped_top_height > 0 else []
        footing += [(-f, lv.footing_top)]
        pts = self.Ps(footing)
        with part("footing"):
            d.hatch(pts, "concrete")
            d.polygon(pts, "rc thick")

    def wall(self) -> None:
        d, s, lv = self.d, self.spec, self.lv
        t = s.wall_thickness / 2
        wall = self.Ps([(-t, lv.sloped_top), (t, lv.sloped_top), (t, self.wall_top), (-t, self.wall_top)])
        with part("wall"):
            d.hatch(wall, "concrete" if s.wall_material == "concrete" else "masonry", spacing=0.12)
            d.polygon(wall, "rc thick")
        if s.ring_beam_height > 0:
            ring = self.Ps([(-t, self.wall_top), (t, self.wall_top), (t, self.ring_top), (-t, self.ring_top)])
            with part("ring_beam"):
                d.hatch(ring, "concrete")
                d.polygon(ring, "rc thick")
        if self.broken:
            xl, xr = sorted((self.P(-t, 0)[0], self.P(t, 0)[0]))
            yb = self.P(0, self.break_y)[1]
            e, h, a, gap = 0.15, 0.13, 0.07, 0.16
            xm = (xl + xr) / 2

            def zig(y):
                return [(xl - e, y), (xm - a, y), (xm, y + h), (xm + a, y - h), (xm + a * 1.6, y), (xr + e, y)]

            lower, upper = zig(yb - gap / 2), zig(yb + gap / 2)
            with part("break_mark"):
                d.raw(r"\fill[white] " + " -- ".join(pt(p) for p in lower + upper[::-1]) + " -- cycle;")
                d.line(lower, "rc thin")
                d.line(upper, "rc thin")

    def slab(self) -> None:
        s = self.spec.slab
        if not s:
            return
        d, lv, t = self.d, self.lv, self.spec.wall_thickness / 2
        a, b = t, t + s.width
        yh = lv.ground + s.hardcore
        ys = yh + s.thickness
        if s.hardcore > 0:
            with part("hardcore"):
                core = self.Ps([(a, lv.ground), (b, lv.ground), (b, yh), (a, yh)])
                d.polygon(core, "rc medium", fill="gray!20")
                xs, yv = sorted(p[0] for p in core), sorted(p[1] for p in core)
                rng = random.Random(7)
                r0 = min(0.07, (yv[-1] - yv[0]) / 3.2)
                x = xs[0] + r0 * 1.3
                while x < xs[-1] - r0 * 1.2:
                    for row in (0.32, 0.72):
                        y = yv[0] + (yv[-1] - yv[0]) * row
                        r = r0 * rng.uniform(0.6, 1.0)
                        d.raw(rf"\draw[rc thin] {pt((x + rng.uniform(-0.03, 0.03), y))} circle ({r:.3f});")
                    x += r0 * 2.6
        slab = self.Ps([(a, yh), (b, yh), (b, ys), (a, ys)])
        with part("slab"):
            d.hatch(slab, "concrete")
            d.polygon(slab, "rc thick")

    # ---------------------------------------------------------------- labels
    def targets(self) -> Dict[str, Point]:
        """Points inside each part, in real cm; the wall and the ring beam use drawn heights."""
        s, lv, w = self.spec, self.lv, self.w
        t, f, l, tr = s.wall_thickness / 2, w["footing"] / 2, w["lean"] / 2, w["trench"] / 2
        hi = self.break_y - 4 if self.broken else self.wall_top
        lo = max(lv.ground, lv.sloped_top)
        if hi - lo < 8:
            lo = lv.sloped_top
        out = {
            "lean": (0.8 * l, lv.lean_top / 2),
            "footing": (0.55 * f, (lv.lean_top + lv.footing_top) / 2),
            "sloped_top": (0.75 * (f + t) / 2, (lv.footing_top + lv.sloped_top) / 2),
            "wall": (0.35 * t, (lo + hi) / 2),
            "ring_beam": (0.35 * t, (self.wall_top + self.ring_top) / 2),
        }
        y = (max(lv.footing_top, min(lv.ground, lv.sloped_top)) + lv.ground) / 2
        if lv.ground > lv.sloped_top:
            y = (lv.sloped_top + lv.ground) / 2 if lv.ground - lv.sloped_top > 6 else (lv.footing_top + lv.ground) / 2
        edge = f + (t - f) * min(1.0, max(0.0, (y - lv.footing_top) / max(s.sloped_top_height, 1e-9))) \
            if s.sloped_top_height > 0 else f
        if y >= lv.sloped_top:
            edge = t
        out["backfill"] = ((tr + edge) / 2, y)
        if s.slab:
            mid = t + s.slab.width * 0.55
            out["hardcore"] = (mid, lv.ground + s.slab.hardcore / 2)
            out["slab"] = (mid + s.slab.width * 0.2, lv.ground + s.slab.hardcore + s.slab.thickness / 2)
        return out

    def labels(self) -> None:
        s, d = self.spec, self.d
        if s.labels == "none":
            return
        targets = self.targets()
        names = part_names(s)
        if s.labels == "numbers":
            for i, (key, _) in enumerate(names, 1):
                x, y = targets[key]
                if key == "lean":
                    x = 0.6 * s.footing_width / 2
                elif key == "sloped_top":
                    t, f = s.wall_thickness / 2, s.footing_width / 2
                    x, y = t + 0.3 * (f - t), self.lv.footing_top + 0.38 * s.sloped_top_height
                if key not in ("hardcore", "slab", "backfill"):
                    x = -x
                y = y if key in ("wall", "ring_beam") else self.wall_y(y)
                with part("labels", f"label_{key}"):
                    d.put_text(self.P(x, y), str(i), "center", r"\scriptsize",
                               options="circle, draw, fill=white, inner sep=0.7pt")
            return
        column = abs(self.P(self.right_real, 0)[0]) + 0.7
        for key, name in names:
            x, y = targets[key]
            p = self.P(x, y if key in ("wall", "ring_beam") else self.wall_y(y))
            with part("labels", f"label_{key}"):
                d.leader(p, word(name), (self.m * column, p[1]), FONT)

    # ---------------------------------------------------------------- dimensions
    def dimensions(self) -> None:
        s, d, lv, w = self.spec, self.d, self.lv, self.w
        if not wanted("dimensions", s.dimensions):
            return
        t, f, l, tr = s.wall_thickness / 2, w["footing"] / 2, w["lean"] / 2, w["trench"] / 2

        def hdim(xa, xb, y, offset, value):
            a, b = sorted((self.P(xa, y), self.P(xb, y)))
            d.dimension(a, b, offset, self.cm(value), "arrows", FONT)

        if s.lean_overhang > 0 and s.lean_thickness > 0:
            for (xa, xb), v in zip(((-l, -f), (-f, f), (f, l)), (s.lean_overhang, s.footing_width, s.lean_overhang)):
                hdim(xa, xb, 0.0, -0.45, v)
        else:
            hdim(-f, f, 0.0, -0.45, s.footing_width)
        if s.trench_overwidth > 0:
            hdim(-tr, tr, 0.0, -1.0, w["trench"])
        hdim(-t, t, self.ring_top, 0.4, s.wall_thickness)

        # Vertical chain on the side away from the labels.
        side = -self.m
        edge = abs(self.P(tr, 0)[0])
        x_chain = side * (edge + GROUND_OUT + 0.45)
        steps = [(0.0, lv.lean_top, s.lean_thickness, l), (lv.lean_top, lv.footing_top, s.footing_height, f),
                 (lv.footing_top, lv.sloped_top, s.sloped_top_height, t),
                 (lv.sloped_top, lv.wall_top, s.wall_height, t), (lv.wall_top, lv.ring_beam_top, s.ring_beam_height, t)]
        kept = [st for st in steps if st[2] > 0]
        marks = {}
        for ya, yb, _, half in kept:
            marks.setdefault(ya, half if ya != 0.0 else l)
            marks[yb] = half if yb > lv.footing_top else f
        marks[0.0] = l if s.lean_thickness > 0 else f
        with part("dimensions", "extension_lines"):
            for y, half in marks.items():
                py = self.P(0, self.wall_y(y))[1]
                d.segment((side * (abs(self.P(half, 0)[0]) + 0.08), py), (x_chain + side * 0.15, py), "rc thin")
        for ya, yb, v, _ in kept:
            a, b = (x_chain, self.P(0, self.wall_y(ya))[1]), (x_chain, self.P(0, self.wall_y(yb))[1])
            if self.broken and ya == lv.sloped_top:
                self.broken_dimension(a, b, v)
            else:
                d.dimension(a, b, 0, self.cm(v), "arrows", FONT, extension_lines=False)
        if abs(s.ground_above_footing) > 1e-9:
            xg = self.x_depth = side * (edge + 0.45)
            ya, yb = sorted((lv.sloped_top, lv.ground))
            d.dimension((xg, self.P(0, ya)[1]), (xg, self.P(0, yb)[1]), 0, self.cm(abs(s.ground_above_footing)),
                        "arrows", FONT, extension_lines=False)
            d.segments.append(((xg, self.P(0, ya)[1] - 0.45), (xg, self.P(0, yb)[1] + 0.45)))       # its arrows are outside

    def broken_dimension(self, a: Point, b: Point, value: float) -> None:
        """Dimension of the broken wall: the true height on a line drawn with a break mark."""
        self.d.dimension(a, b, 0, self.cm(value), "arrows", FONT, extension_lines=False)

    # ---------------------------------------------------------------- whole figure
    def draw(self) -> str:
        self.ground_and_trench()
        self.backfill()
        self.concrete()
        self.wall()
        self.slab()
        self.labels()
        self.dimensions()
        x, g = self.ngl
        sgn = -self.m
        # beside the dimension of its depth; without it, at the end of the ground line
        beside = self.x_depth + sgn * 0.1 if hasattr(self, "x_depth") else x - sgn * text_size(word("NGL"), FONT)[0]
        with part("ground_name"):
            self.d.place_text([((beside, g + 0.06), "south east" if sgn < 0 else "south west"),
                               ((x, g + 0.06), "south west" if sgn < 0 else "south east"),
                               ((x + sgn * 0.5, g + 0.06), "south"), ((x + sgn * 0.9, g + 0.06), "south"),
                               ((x, g + 0.4), "south west" if sgn < 0 else "south east")], word("NGL"), FONT)
        d = self.d
        xs = [p for seg in d.segments for p in (seg[0][0], seg[1][0])] + [b.x0 for b in d.texts] + [b.x1 for b in d.texts]
        ys = [p for seg in d.segments for p in (seg[0][1], seg[1][1])] + [b.y0 for b in d.texts]
        if not xs:                                                           # everything is hidden
            return d.to_tikz()
        cx, bottom = (min(xs) + max(xs)) / 2, min(ys) - 0.25
        title = safe_text(self.spec.title, 80) if self.spec.title else word("Section through the wall foundation")
        with part("title"):
            d.put_text((cx, bottom), rf"\textbf{{{title}}}", "north", r"\small")
        with part("scale"):
            d.put_text((cx, bottom - 0.45), f"{word('Scale')} {scale_fraction(self.scale)}, {word('dimensions in cm')}", "north", FONT)
        return d.to_tikz()


@register
class FoundationSectionTool(BaseTool):
    name = "foundation_section"
    reads_tikz = True
    aliases = ("wall_foundation", "strip_footing", "footing_section", "quantity_surveying")
    domain = "engineering"
    layout_strategy = "drafting"
    summary = ("Cross-section of a wall on a strip footing (blinding, footing, wall, ring beam, trench, backfill, "
               "slab), with the quantities of a bill of quantities.")
    spec_model = FoundationSectionSpec

    def to_tikz(self, spec: FoundationSectionSpec) -> str:
        return _Figure(spec).draw()

    def facts(self, spec: FoundationSectionSpec) -> Dict[str, Any]:
        return facts(spec)
