"""The ``reinforced_concrete`` tool: reinforcement drawings of beams, columns and pad footings.

Bar and stirrup positions, detailing checks and steel areas come from
:mod:`.engine`; the drawing goes through the shared drafting kernel.
"""

from itertools import groupby
from typing import Any, Dict, List, Tuple

from ...drafting import Drawing, NumberFormat, choose_scale, paper_factor, pt, scale_fraction, stacked_views
from ...errors import SpecError
from ...registry import register
from ...style import part, wanted
from ...render.escape import safe_text
from ...words import word
from .._base import BaseTool
from .engine import (ConcreteError, bar_label, beam_section, beam_stirrups, column_section, column_stirrups,
                     facts, footing_mesh, stirrup_label)
from .schema import ReinforcedConcreteSpec

GAP_BETWEEN_VIEWS = 2.2   # paper cm between two views

Point = Tuple[float, float]


def _extent(d: Drawing) -> Tuple[float, float, float, float]:
    """The left, bottom, right and top of what a drawing holds so far."""
    xs = [p[0] for s in d.segments for p in s] + [b.x0 for b in d.texts] + [b.x1 for b in d.texts]
    ys = [p[1] for s in d.segments for p in s] + [b.y0 for b in d.texts] + [b.y1 for b in d.texts]
    return min(xs), min(ys), max(xs), max(ys)


class _Sheet:
    def __init__(self, spec: ReinforcedConcreteSpec):
        self.spec = spec
        self.d = Drawing()
        self.nf = NumberFormat(spec.sign)

    # ---------------------------------------------------------------- helpers
    def cm(self, value: float) -> str:
        return self.nf.num(value, 1)

    def title(self, center_x: float, top_y: float, title: str, scale) -> None:
        with part("view_names"):
            self.d.put_text((center_x, top_y + 0.75), rf"\textbf{{{title}}}", "south", r"\small")
        with part("scale"):
            self.d.put_text((center_x, top_y + 0.3), f"{word('Scale')} {scale_fraction(scale)}", "south", r"\footnotesize")

    def bar_dot(self, p: Point, diameter_mm: int, k: float) -> None:
        with part("bars"):
            self.d.dot(p, max(0.045, diameter_mm / 20 * k))

    def zigzag(self, a: Point, b: Point) -> None:
        """Break line where a member is cut short."""
        with part("break_line"):
            self.d.raw(r"\draw[rc thin, decorate, decoration={zigzag, amplitude=1pt, segment length=4pt}] "
                       f"{pt(a)} -- {pt(b)};")

    def stirrup_rect(self, p0: Point, p1: Point) -> None:
        with part("stirrups"):
            self.d.raw(rf"\draw[rc rebar, rounded corners=1.5pt] {pt(p0)} rectangle {pt(p1)};")
        self.d._register([p0, (p1[0], p0[1]), p1, (p0[0], p1[1]), p0])

    def spacing_chain(self, coords: List[float], values_cm: List[float], fixed: float, vertical: bool) -> None:
        """Grouped spacing dimensions: '7', '3x12', '8x20'."""
        steps = [round(b - a, 1) for a, b in zip(values_cm, values_cm[1:])]
        i = 0
        for value, run in groupby(steps):
            n = len(list(run))
            label = f"{n}×{self.cm(value)}" if n > 1 else self.cm(value)
            if vertical:
                a, b = (fixed, coords[i]), (fixed, coords[i + n])
            else:
                a, b = (coords[i], fixed), (coords[i + n], fixed)
            self.d.dimension(a, b, 0, label, extension_lines=False)
            i += n

    # ---------------------------------------------------------------- beam
    def beam_section(self, ox: float, oy: float) -> float:
        d, spec = self.d, self.spec
        b, h = spec.width, spec.height
        scale = choose_scale(b, h, "cm", 5.5, 8.5)
        k = paper_factor(scale, "cm")
        S = lambda x, y: (ox + x * k, oy + y * k)   # noqa: E731
        lay = beam_section(spec)
        with part("concrete"):
            d.polygon([S(0, 0), S(b, 0), S(b, h), S(0, h)], "rc thick")
        x0, y0, x1, y1 = lay.stirrup_rect
        self.stirrup_rect(S(x0, y0), S(x1, y1))
        # 135 degree hooks of the stirrup, at the top left corner
        st = spec.stirrups.diameter / 10
        hook = max(0.18, 6 * st * k)
        for dx, dy in ((0.0, -0.9), (0.9, 0.0)):
            start = S(x0 + dx * (st + 0.6), y1 + dy * (st + 0.6))
            with part("stirrups"):
                d.segment(start, (start[0] + hook * 0.707, start[1] - hook * 0.707), "rc rebar", register=False)
        for _, bars, role in lay.groups:
            with part("bars", f"{role}_bars"):
                for bar in bars:
                    self.bar_dot(S(bar.x, bar.y), bar.diameter, k)
        right = ox + b * k
        if wanted("bar_labels", spec.show.bar_labels):
            for g, bars, role in lay.groups:
                bar = bars[-1]
                with part("bars", f"{role}_bars", "bar_labels"):
                    d.leader(S(bar.x, bar.y), bar_label(spec, g), (right + 0.9, S(0, bar.y)[1]))
            with part("stirrups", "bar_labels"):
                d.leader(S(x1, (y0 + y1) / 2), f"{word('Stirrup')} {stirrup_label(spec)}", (right + 0.9, S(0, h / 2)[1]), dot=False)
        if wanted("dimensions", spec.show.dimensions):
            d.dimension(S(0, 0), S(b, 0), -0.6, self.cm(b))
            d.dimension(S(0, h), S(0, 0), -0.6, self.cm(h))
            d.dimension(S(b, h), S(b, h - spec.c), 0.35, self.cm(spec.c))
        self.title(ox + b * k / 2, oy + h * k, f"{word('Section')} {spec.section_name}-{spec.section_name}", scale)
        if wanted("steel_area", spec.show.steel_area):
            As = sum(g.area for g in spec.bottom)
            with part("steel_area"):
                d.put_text((ox + b * k / 2, oy - 1.3),
                           rf"$A_s = {self.nf.num(As, 2, math_mode=True)}\,\mathrm{{cm^2}}$", "north")
        return right

    def beam_elevation(self, ox: float, oy: float) -> None:
        d, spec = self.d, self.spec
        span, h, sw, c = spec.length, spec.height, spec.support_width, spec.c
        scale = choose_scale(span + 2 * sw, h, "cm", 15.0, 6.0)
        half = paper_factor(scale, "cm") * h < 1.2   # too flat at full length: draw half the beam
        if half:
            scale = choose_scale(span / 2 + sw, h, "cm", 13.0, 6.0)
        k = paper_factor(scale, "cm")
        E = lambda x, y: (ox + (x + sw) * k, oy + y * k)   # noqa: E731
        end = span / 2 if half else span + sw
        stub = min(45.0, 1.4 * h)
        with part("concrete"):
            if half:
                d.line([E(end, h), E(-sw, h), E(-sw, -stub)], "rc thick")
                d.line([E(end, 0), E(0, 0), E(0, -stub)], "rc thick")
            else:
                d.line([E(0, -stub), E(0, 0), E(span, 0), E(span, -stub)], "rc thick")
                d.line([E(-sw, -stub), E(-sw, h), E(span + sw, h), E(span + sw, -stub)], "rc thick")
        for x_left in ([-sw] if half else [-sw, span]):
            with part("supports"):
                d.hatch([E(x_left, -stub), E(x_left + sw, -stub), E(x_left + sw, 0), E(x_left, 0)], "concrete")
                self.zigzag(E(x_left - 3, -stub), E(x_left + sw + 3, -stub))
        if half:
            d.axis(E(end, -8), E(end, h + 8), 0.15)
            with part("axis_name"):
                d.put_text((E(end, 0)[0], E(0, h)[1] + 1.25), word("axis of symmetry"), "south", r"\scriptsize")
        x_from, x_to = -sw + c, (end if half else span + sw - c)
        lay = beam_section(spec)
        hook = min(15.0, (h - 2 * c) / 2 - 2)   # anchorage hooks: the top and bottom ones never meet
        for _, bars, role in lay.groups:
            y = bars[0].y
            down = -hook if role == "top" else hook
            pts = [E(x_from, y + down), E(x_from, y), E(x_to, y)]
            if not half:
                pts.append(E(x_to, y + down))
            with part("bars", f"{role}_bars"):
                d.line(pts, "rc rebar")
        positions = [p for p in beam_stirrups(spec) if not half or p <= span / 2 + 1e-6]
        for p in positions:
            with part("stirrups"):
                d.segment(E(p, c), E(p, h - c), "rc medium")
        xc = span / 4 if half else span / 2
        if len(positions) > 1:   # the cutting plane goes between two stirrups
            xc = min(positions, key=lambda p: abs(p - xc)) + (positions[1] - positions[0]) / 2
        d.section_marks(E(xc, h + 9), E(xc, -9), spec.section_name, (-1, 0))
        if wanted("bar_labels", spec.show.bar_labels):
            right = E(end, 0)[0] + (0.6 if half else 0.9)
            for g, bars, role in lay.groups:
                with part("bars", f"{role}_bars", "bar_labels"):
                    d.leader(E(span * 0.15 if half else span * 0.35, bars[0].y), bar_label(spec, g),
                             (right, E(0, bars[0].y)[1]))
            if positions:
                p = positions[-1] if half else positions[min(len(positions) - 1, len(positions) // 2 + 1)]
                # above the beam: the bar labels take the right-hand side at the height of the bars
                with part("stirrups", "bar_labels"):
                    d.leader(E(p, h - c), f"{word('Stirrups')} {stirrup_label(spec)}", (right, E(0, h)[1] + 0.45), dot=False)
        if wanted("dimensions", spec.show.dimensions):
            y_top = E(0, h)[1] + 0.95   # above the cutting plane marks
            if half:
                d.dimension((E(0, 0)[0], y_top), (E(end, 0)[0], y_top), 0,
                            f"{self.nf.fixed(span / 200, 2)} m ({word('half span')})", extension_lines=False)
            else:
                d.dimension((E(0, 0)[0], y_top), (E(span, 0)[0], y_top), 0,
                            f"{self.nf.fixed(span / 100, 2)} m ({word('clear span')})", extension_lines=False)
            d.dimension(E(-sw, -stub), E(0, -stub), -0.5, self.cm(sw))
        if wanted("stirrup_spacing", spec.show.stirrup_spacing) and positions:
            with part("stirrup_spacing"):
                xs = [0.0] + positions
                y = E(0, -stub)[1] - 1.2
                for p in xs:
                    d.segment((E(p, 0)[0], E(0, 0)[1]), (E(p, 0)[0], y - 0.12), "rc thin, densely dotted", register=False)
                self.spacing_chain([E(p, 0)[0] for p in xs], xs, y, vertical=False)
        title = word("Half elevation, reinforcement" if half else "Elevation, reinforcement")
        self.title((E(-sw, 0)[0] + E(end, 0)[0]) / 2, E(0, h)[1] + 1.6, title, scale)
        if wanted("steel_area", spec.show.steel_area) and positions:
            with part("steel_area"):
                d.put_text(((E(-sw, 0)[0] + E(end, 0)[0]) / 2, E(0, -stub)[1] - 2.2),
                           f"{len(beam_stirrups(spec))} {word('stirrups')} {stirrup_label(spec)} {word('in all')}", "north")

    # ---------------------------------------------------------------- column
    def column_section(self, ox: float, oy: float) -> float:
        d, spec = self.d, self.spec
        b = spec.width
        h = spec.width if spec.circular else spec.height
        scale = choose_scale(b, h, "cm", 5.5, 7.0)
        k = paper_factor(scale, "cm")
        S = lambda x, y: (ox + x * k, oy + y * k)   # noqa: E731
        lay = column_section(spec)
        st = spec.stirrups.diameter / 10
        if spec.circular:
            with part("concrete"):
                d.circle(S(b / 2, b / 2), b / 2 * k, "rc thick")
            with part("stirrups"):
                d.circle(S(b / 2, b / 2), (b / 2 - spec.c - st / 2) * k, "rc rebar")
            d.center_mark(S(b / 2, b / 2), b / 2 * k + 0.1)
        else:
            with part("concrete"):
                d.polygon([S(0, 0), S(b, 0), S(b, h), S(0, h)], "rc thick")
            x0, y0, x1, y1 = lay.stirrup_rect
            self.stirrup_rect(S(x0, y0), S(x1, y1))
        for bar in lay.bars:
            self.bar_dot(S(bar.x, bar.y), bar.diameter, k)
        right = ox + b * k
        if wanted("bar_labels", spec.show.bar_labels):
            bar = max(lay.bars, key=lambda br: (br.x, br.y))
            with part("bar_labels"):
                d.leader(S(bar.x, bar.y), bar_label(spec, spec.longitudinal), (right + 0.9, S(0, bar.y)[1] + 0.3))
            if spec.circular:
                rr = b / 2 - spec.c - st / 2
                target = S(b / 2 + rr * 0.7071, b / 2 - rr * 0.7071)
            else:
                target = S(b - spec.c - st / 2, h * 0.3)
            with part("bar_labels"):
                d.leader(target, f"{word('Tie')} {stirrup_label(spec)}", (right + 0.9, S(0, h * 0.2)[1]), dot=False)
        if wanted("dimensions", spec.show.dimensions):
            if spec.circular:
                d.dimension(S(0, 0), S(b, 0), -0.6, f"Ø{self.cm(b)}")
            else:
                d.dimension(S(0, 0), S(b, 0), -0.6, self.cm(b))
                d.dimension(S(0, h), S(0, 0), -0.6, self.cm(h))
        self.title(ox + b * k / 2, oy + h * k, f"{word('Section')} {spec.section_name}-{spec.section_name}", scale)
        if wanted("steel_area", spec.show.steel_area):
            with part("steel_area"):
                d.put_text((ox + b * k / 2, oy - 1.3),
                           rf"$A_s = {self.nf.num(spec.longitudinal.area, 2, math_mode=True)}\,\mathrm{{cm^2}}$", "north")
        return right

    def column_elevation(self, ox: float, oy: float) -> None:
        d, spec = self.d, self.spec
        H, b, c = spec.length, spec.width, spec.c
        st = spec.stirrups.diameter / 10
        scale = choose_scale(b, H, "cm", 6.0, 12.0)
        k = paper_factor(scale, "cm")
        E = lambda x, y: (ox + x * k, oy + y * k)   # noqa: E731
        with part("concrete"):
            d.line([E(0, H), E(0, 0)], "rc thick")
            d.line([E(b, H), E(b, 0)], "rc thick")
        base = [E(-25, -30), E(b + 25, -30), E(b + 25, 0), E(-25, 0)]
        with part("footing"):
            d.polygon(base, "rc thick")
            d.hatch(base, "concrete")
        self.zigzag(E(-4, H), E(b + 4, H))
        r = spec.longitudinal.diameter / 20
        with part("bars"):
            for x in (c + st + r, b - c - st - r):   # bars bent outward at the foot
                d.line([E(x, H), E(x, -25), E(x + (-12 if x < b / 2 else 12), -25)], "rc rebar")
        positions = column_stirrups(spec)
        with part("stirrups"):
            for p in positions:
                d.segment(E(c, p), E(b - c, p), "rc medium")
        d.section_marks(E(-9, H / 2), E(b + 9, H / 2), spec.section_name, (0, 1))
        right = E(b, 0)[0]
        if wanted("bar_labels", spec.show.bar_labels):
            with part("bar_labels"):
                d.leader(E(b - c - st - r, H * 0.8), bar_label(spec, spec.longitudinal), (right + 1.0, E(0, H * 0.8)[1]))
            if positions:
                p = positions[min(2, len(positions) - 1)]
                with part("bar_labels"):
                    d.leader(E(b / 2, p), f"{word('Ties')} {stirrup_label(spec)}", (right + 1.0, E(0, p)[1]), dot=False)
        if wanted("dimensions", spec.show.dimensions):
            d.dimension(E(0, 0), E(0, H), 0.7, self.cm(H))
        if wanted("stirrup_spacing", spec.show.stirrup_spacing) and len(positions) > 1:
            with part("stirrup_spacing"):
                xs = [0.0] + positions
                self.spacing_chain([E(0, p)[1] for p in xs], xs, E(b, 0)[0] + 2.6, vertical=True)
        self.title(E(b / 2, 0)[0], E(0, H)[1] + 0.3, word("Elevation, reinforcement"), scale)
        if wanted("steel_area", spec.show.steel_area) and positions:
            with part("steel_area"):
                d.put_text((E(b / 2, 0)[0], E(0, -30)[1] - 0.3),
                           f"{len(positions)} {word('ties')} {stirrup_label(spec)}", "north")

    # ---------------------------------------------------------------- footing
    def footing_section(self, ox: float, oy: float) -> float:
        d, spec = self.d, self.spec
        A, hs, c = spec.length, spec.height, spec.c
        a = spec.column_width
        col_h = 50.0
        scale = choose_scale(A + 10, hs + col_h + 5, "cm", 9.0, 7.5)
        k = paper_factor(scale, "cm")
        S = lambda x, y: (ox + x * k, oy + y * k)   # noqa: E731
        mesh = footing_mesh(spec)
        xa = (A - a) / 2
        with part("concrete"):
            d.line([S(xa, hs + col_h), S(xa, hs), S(0, hs), S(0, 0), S(A, 0), S(A, hs), S(xa + a, hs),
                    S(xa + a, hs + col_h)], "rc thick")
        self.zigzag(S(xa - 3, hs + col_h), S(xa + a + 3, hs + col_h))
        if spec.blinding:
            lean = [S(-5, -5), S(A + 5, -5), S(A + 5, 0), S(-5, 0)]
            with part("blinding"):
                d.polygon(lean, "rc medium")
                d.hatch(lean, "concrete")
        ga, gb = mesh["A"]["group"], mesh["B"]["group"]
        ya = c + ga.diameter / 20
        with part("bars", "bars_a"):
            d.line([S(c, ya + 12), S(c, ya), S(A - c, ya), S(A - c, ya + 12)], "rc rebar")
        yb = c + ga.diameter / 10 + gb.diameter / 20
        with part("bars", "bars_b"):
            for x in mesh["B"]["positions"]:
                self.bar_dot(S(x, yb), gb.diameter, k)
        if spec.starters:
            r = spec.starters.diameter / 20
            with part("bars", "starter_bars"):
                for x, sign in ((xa + c + r, -1), (xa + a - c - r, 1)):
                    d.line([S(x, hs + col_h), S(x, yb + 2), S(x + sign * 20, yb + 2)], "rc rebar")
        right = ox + A * k
        if wanted("bar_labels", spec.show.bar_labels):
            with part("bar_labels"):
                d.leader(S(A * 0.8, ya), f"{mesh['A']['label']} ({word('parallel to')} A)", (right + 0.9, S(0, ya)[1] - 0.2))
            with part("bar_labels"):
                d.leader(S(mesh["B"]["positions"][-2], yb), f"{mesh['B']['label']} ({word('parallel to')} B)",
                         (right + 0.9, S(0, yb)[1] + 0.35))
            if spec.starters:
                with part("bar_labels"):
                    d.leader(S(xa + a - c - spec.starters.diameter / 20, hs + col_h * 0.6),
                             f"{bar_label(spec, spec.starters)} ({word('starter bars')})", (right + 0.9, S(0, hs + col_h * 0.6)[1]))
        if wanted("dimensions", spec.show.dimensions):
            d.dimension(S(0, 0), S(A, 0), -0.9 if spec.blinding else -0.6, self.cm(A))
            d.dimension(S(0, hs), S(0, 0), -0.6, self.cm(hs))
            d.dimension(S(xa, hs + col_h), S(xa + a, hs + col_h), 0.4, self.cm(a))
        self.title(ox + A * k / 2, oy + (hs + col_h) * k + 0.4, f"{word('Section')} {spec.section_name}-{spec.section_name}",
                   scale)
        if wanted("steel_area", spec.show.steel_area):
            area = rf"$A_{{s,A}} = {self.nf.num(mesh['A']['area'], 2, math_mode=True)}\,\mathrm{{cm^2}}$"
            with part("steel_area"):
                d.put_text((ox + A * k / 2, oy - (1.6 if spec.show.dimensions else 0.6)), area, "north")
        return right

    def footing_plan(self, ox: float, oy: float) -> None:
        d, spec = self.d, self.spec
        A, B, c = spec.length, spec.width, spec.c
        a, b = spec.column_width, spec.column_depth
        scale = choose_scale(A, B, "cm", 8.0, 8.0)
        k = paper_factor(scale, "cm")
        S = lambda x, y: (ox + x * k, oy + y * k)   # noqa: E731
        mesh = footing_mesh(spec)
        with part("concrete"):
            d.polygon([S(0, 0), S(A, 0), S(A, B), S(0, B)], "rc thick")
        col = [S((A - a) / 2, (B - b) / 2), S((A + a) / 2, (B - b) / 2), S((A + a) / 2, (B + b) / 2),
               S((A - a) / 2, (B + b) / 2)]
        with part("bars", "bars_a"):
            for y in mesh["A"]["positions"]:       # bars parallel to A (horizontal)
                d.segment(S(c, y), S(A - c, y), "line width=0.6pt", register=False)
        with part("bars", "bars_b"):
            for x in mesh["B"]["positions"]:       # bars parallel to B (vertical)
                d.segment(S(x, c), S(x, B - c), "line width=0.6pt", register=False)
        with part("column"):
            d.polygon(col, "rc thick", fill="white")
            d.hatch(col, "concrete")
        d.axis(S(A / 2, -6), S(A / 2, B + 6), 0.1)
        d.axis(S(-6, B / 2), S(A + 6, B / 2), 0.1)
        d.section_marks(S(-10, B / 2 + 0.01), S(A + 10, B / 2 + 0.01), spec.section_name, (0, -1))
        right = ox + A * k
        if wanted("bar_labels", spec.show.bar_labels):
            y1 = mesh["A"]["positions"][1]
            with part("bar_labels"):
                d.leader(S(A - c - 3, y1), f"{mesh['A']['label']} {word('at')} {self.cm(mesh['A']['spacing'])}",
                         (right + 0.9, S(0, y1)[1]))
            x1 = mesh["B"]["positions"][-2]
            with part("bar_labels"):
                d.leader(S(x1, B - c - 3), f"{mesh['B']['label']} {word('at')} {self.cm(mesh['B']['spacing'])}",
                         (right + 0.9, S(0, B)[1] + 0.2))
        if wanted("dimensions", spec.show.dimensions):
            d.dimension(S(0, 0), S(A, 0), -0.6, f"A = {self.cm(A)}")
            d.dimension(S(0, B), S(0, 0), -0.6, f"B = {self.cm(B)}")
            d.dimension(S((A - a) / 2, (B + b) / 2), S((A + a) / 2, (B + b) / 2), 0.35, self.cm(a))
        self.title(ox + A * k / 2, oy + B * k + 0.3, word("Plan view, bottom bars"), scale)


@register
class ReinforcedConcreteTool(BaseTool):
    name = "reinforced_concrete"
    reads_tikz = True
    aliases = ("concrete", "rc_detailing", "rebar", "reinforcement")
    domain = "engineering"
    layout_strategy = "drafting"
    layout_stacks = True
    summary = "Reinforcement drawings of beams, columns and pad footings, with bars placed and checked."
    spec_model = ReinforcedConcreteSpec

    @staticmethod
    def _guard(fn, *args):
        try:
            return fn(*args)
        except ConcreteError as exc:
            raise SpecError(f"Invalid specification for the 'reinforced_concrete' tool: {exc}") from None

    def to_tikz(self, spec: ReinforcedConcreteSpec) -> str:
        return self._guard(self._draw, spec)

    def _draw(self, spec: ReinforcedConcreteSpec) -> str:
        sheet = _Sheet(spec)
        d = sheet.d
        right = 0.0
        if spec.element == "beam":
            first, second = sheet.beam_section, sheet.beam_elevation
            label_room = 2.8
        elif spec.element == "column":
            first, second = sheet.column_section, sheet.column_elevation
            label_room = 2.8
        else:
            first, second = sheet.footing_section, sheet.footing_plan
            label_room = 4.2
        both = spec.view in ("section_and_elevation", "section_and_plan")
        if both and stacked_views():
            # a narrow print width: the long view on top, the section under it
            second(0.0, 0.0)
            probe = _Sheet(spec)
            getattr(probe, first.__name__)(0.0, 0.0)
            top = _extent(probe.d)[3]
            bottom = _extent(d)[1]
            first(0.0, bottom - GAP_BETWEEN_VIEWS / 2 - top)
        else:
            if spec.view.startswith("section"):
                right = first(0.0, 0.0) + (label_room if spec.show.bar_labels else 0.8)
            if spec.view in ("elevation", "plan", "section_and_elevation", "section_and_plan"):
                second(right + (GAP_BETWEEN_VIEWS if right else 0.0), 0.0)
        if spec.title:
            xs = [b.x0 for b in d.texts] + [b.x1 for b in d.texts]
            top = max(b.y1 for b in d.texts)
            with part("title"):
                d.put_text(((min(xs) + max(xs)) / 2, top + 0.3), rf"\textbf{{{safe_text(spec.title, 80)}}}",
                           "south", r"\normalsize")
        return d.to_tikz()

    def facts(self, spec: ReinforcedConcreteSpec) -> Dict[str, Any]:
        return self._guard(facts, spec)
