"""The ``steel_frame`` tool: roof trusses and portal frames, with lengths, masses and member forces.

Joints, members, lengths and forces come from :mod:`.engine`; this module
only draws them, through the shared drafting kernel.
"""

import math
from typing import Any, Dict, Tuple

from ...drafting import Drawing, NumberFormat, choose_scale, paper_factor, scale_fraction
from ...errors import SpecError
from ...registry import register
from ...style import part, wanted
from ...render.escape import safe_text
from ...words import word
from .._base import BaseTool
from .engine import Frame, FrameError, Statics, build_frame, facts, solve
from .schema import SteelFrameSpec

Point = Tuple[float, float]
STYLE = {"top_chord": "line width=1.3pt, line cap=round", "bottom_chord": "line width=1.3pt, line cap=round",
         "rafters": "line width=1.9pt, line cap=round", "verticals": "line width=0.7pt, line cap=round",
         "diagonals": "line width=0.7pt, line cap=round"}
COLUMN_WIDTH_M = 0.25
LOAD_ARROW = 0.85


class _Figure:
    def __init__(self, spec: SteelFrameSpec, frame: Frame, statics: Statics):
        self.spec, self.f, self.st = spec, frame, statics
        self.d = Drawing()
        self.nf = NumberFormat(spec.sign)
        height = max(p[1] for p in frame.nodes)
        room_h = 9.0 if statics is None else 7.0
        self.scale = choose_scale(spec.span, height, "m", 18.0, room_h)
        self.k = paper_factor(self.scale, "m")
        self.portal = spec.structure == "portal_frame"

    def P(self, j: int) -> Point:
        x, y = self.f.nodes[j]
        return x * self.k, y * self.k

    def m(self, v: float) -> str:
        return self.nf.fixed(v, 2)

    def kn(self, v: float) -> str:
        return self.nf.num(abs(v), 2) + r"\,kN"

    # ------------------------------------------------------------------ members and supports
    def members(self) -> None:
        d, spec = self.d, self.spec
        for mem in self.f.members:
            if mem.family == "columns":
                continue
            with part("members", mem.family, f"b{self.f.members.index(mem) + 1}"):
                d.segment(self.P(mem.a), self.P(mem.b), STYLE[mem.family])
        if spec.truss != "none":
            feet = set(self.f.supports) if self.portal else set()
            with part("nodes"):
                for j in range(len(self.f.nodes)):
                    if j not in feet:
                        d.dot(self.P(j), 0.05)

    def columns(self) -> float:
        """Columns, bases and footings of a portal frame; returns the lowest height drawn."""
        d, spec, k = self.d, self.spec, self.k
        cw = max(COLUMN_WIDTH_M * k, 0.12)
        H = spec.column_height * k
        for x in (0.0, spec.span * k):
            with part("members", "columns"):
                for dx in (-cw / 2, cw / 2):
                    d.segment((x + dx, 0), (x + dx, H), "rc thick")
            d.axis((x, -0.3), (x, H + 0.3), 0.0)
            with part("footings"):
                foot = [(x - 0.55, -0.12), (x + 0.55, -0.12), (x + 0.55, -0.6), (x - 0.55, -0.6)]
                d.polygon(foot, "rc thick")
                d.hatch(foot, "concrete")
            with part("base_plates"):
                if spec.base == "fixed":
                    d.segment((x - cw * 1.4, 0), (x + cw * 1.4, 0), "line width=1.3pt")
                    d.segment((x - cw * 1.4, 0), (x - cw * 1.4, -0.12), "rc medium")
                    d.segment((x + cw * 1.4, 0), (x + cw * 1.4, -0.12), "rc medium")
                else:
                    d.circle((x, 0.07), 0.065, "rc medium", fill="white")
            if wanted("profiles", spec.show.profiles) and spec.profiles.columns:
                with part("profiles"):
                    d.put_text((x + (0.32 if x == 0 else -0.32), H / 2), safe_text(spec.profiles.columns, 24),
                               "center", r"\footnotesize", rotate=90)
        d.ground((-1.1, -0.12), (spec.span * k + 1.1, -0.12))
        return -0.6

    def truss_supports(self) -> float:
        pin, roller = self.f.supports
        y1 = self.d.support_pin(self.P(pin))
        y2 = self.d.support_roller(self.P(roller))
        return min(y1, y2)

    # ------------------------------------------------------------------ labels
    def node_numbers(self) -> None:
        feet = set(self.f.supports) if self.portal else set()
        for j, (x, y) in enumerate(self.f.nodes):
            if j in feet:
                continue
            on_bottom = abs(y - self.f.eaves) < 1e-7
            right_end = abs(x - self.spec.span) < 1e-7
            if on_bottom and j not in self.f.supports and not self.portal:
                prefer = "below left"
            elif on_bottom and self.portal:
                prefer = "below right" if not right_end else "below left"
            else:
                prefer = "above right" if right_end else "above left"
            with part("node_numbers", f"node_{j + 1}"):
                self.d.label(self.P(j), rf"\textbf{{{j + 1}}}", prefer, 0.1, r"\scriptsize")

    @staticmethod
    def _candidates(a: Point, b: Point, offsets, ts=(0.5, 0.35, 0.65)):
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        if ang > 90.01 or ang <= -90:
            ang -= 180 if ang > 0 else -180
        n = (-math.sin(math.radians(ang)), math.cos(math.radians(ang)))
        out = []
        for t in ts:
            m = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            for off in offsets:
                out.append(((m[0] + n[0] * off, m[1] + n[1] * off), "center", ang))
        return out

    def _along(self, a: Point, b: Point, text: str, offsets=(0.14, -0.14), font=r"\scriptsize") -> None:
        self.d.place_text(self._candidates(a, b, offsets), text, font)

    def member_labels(self) -> None:
        for k, mem in enumerate(self.f.members):
            with part("member_names", f"b{k + 1}"):
                self._along(self.P(mem.a), self.P(mem.b), f"b{k + 1}", (0.13, -0.13))

    def forces(self) -> None:
        for mem, v in zip(self.f.members, self.st.forces):
            if abs(v) < 1e-6 * max(1e-9, max(abs(x) for x in self.st.forces)):
                text = "0"
            else:
                text = ("+" if v > 0 else "$-$") + self.nf.num(abs(v), 1)
            with part("member_forces", f"force_b{self.f.members.index(mem) + 1}"):
                self._along(self.P(mem.a), self.P(mem.b), text, (0.15, -0.15, 0.32, -0.32))

    def loads(self, ground_y: float) -> None:
        d = self.d
        for j, (fx, fy) in sorted(self.st.loads.items()):
            with part("loads", f"load_{j + 1}"):
                p = self.P(j)
                mag = math.hypot(fx, fy)
                ux, uy = fx / mag, fy / mag
                tail = (p[0] - ux * LOAD_ARROW, p[1] - uy * LOAD_ARROW)
                d.arrow(tail, (p[0] - ux * 0.06, p[1] - uy * 0.06), "line width=0.6pt")
                side = "south" if uy < -0.5 else ("north" if uy > 0.5 else ("east" if ux > 0 else "west"))
                d.place_text([(tail, side), ((tail[0] + 0.1, tail[1]), "south west"), ((tail[0] - 0.1, tail[1]), "south east"),
                              ((tail[0] + 0.06, tail[1] - 0.18), "west"), ((tail[0] - 0.06, tail[1] - 0.18), "east")],
                             self.kn(mag), r"\scriptsize")

    def reactions(self, ground_y: float) -> None:
        d, unknown = self.d, self.spec.show.reactions == "unknown"
        pin = self.f.supports[0]
        for j, (rx, ry) in self.st.reactions.items():
            letter = "A" if j == pin else "B"
            if unknown:
                ry, rx = 1.0, (1.0 if j == pin else 0.0)
            x, _ = self.P(j)
            top = ground_y - 0.08
            if abs(ry) > 1e-9:
                with part(f"V_{letter}"):
                    a, b = (x, top - LOAD_ARROW), (x, top)
                    d.arrow(a if ry > 0 else b, b if ry > 0 else a, "line width=0.6pt")
                    d.place_text([((x + 0.08, top - LOAD_ARROW / 2), "west"), ((x - 0.08, top - LOAD_ARROW / 2), "east")],
                                 f"$V_{letter}$" if unknown else self.kn(ry), r"\scriptsize")
            if abs(rx) > 1e-9:
                with part(f"H_{letter}"):
                    y = self.P(j)[1] - 0.2
                    start = x - 0.55 - LOAD_ARROW if rx > 0 else x - 0.55
                    end = x - 0.55 if rx > 0 else x - 0.55 - LOAD_ARROW
                    d.arrow((start, y), (end, y), "line width=0.6pt")
                    d.place_text([((min(start, end), y), "east"), (((start + end) / 2, y + 0.06), "south")],
                                 f"$H_{letter}$" if unknown else self.kn(rx), r"\scriptsize")

    def chord_names(self) -> None:
        spec, d, f = self.spec, self.d, self.f
        pr = spec.profiles
        L = spec.span * self.k
        name = pr.top_chord or pr.rafters
        tops = [m for m in f.members if m.family in ("top_chord", "rafters") and self.P(m.a)[0] < L / 2 + 1e-6]
        if tops and name:
            cands = []
            for m in tops:
                cands += self._candidates(self.P(m.a), self.P(m.b), (0.3, 0.5), (0.5,))
            with part("profiles"):
                d.place_text(cands, safe_text(name, 24), r"\footnotesize")
        bottoms = [m for m in f.members if m.family == "bottom_chord"]
        if bottoms and pr.bottom_chord:
            order = sorted(bottoms, key=lambda m: abs(self.P(m.a)[0] + self.P(m.b)[0] - L))
            cands = []
            central, outer = order[:2], order[2:]
            for group in (central, outer):
                for off, anchor in ((-0.12, "north"), (-0.42, "north"), (0.1, "south"), (-0.7, "north")):
                    for m in group:
                        a, b = self.P(m.a), self.P(m.b)
                        cands.append((((a[0] + b[0]) / 2, a[1] + off), anchor))
            with part("profiles"):
                d.place_text(cands, safe_text(pr.bottom_chord, 24))

    def web_names(self, bottom_y: float) -> float:
        pr = self.spec.profiles
        web = [text for text in (f"{word('verticals')} {pr.verticals}" if pr.verticals else "",
                                 f"{word('diagonals')} {pr.diagonals}" if pr.diagonals else "") if text]
        if not web:
            return bottom_y
        with part("profiles"):
            self.d.put_text((self.spec.span * self.k / 2, bottom_y), safe_text("; ".join(web), 60), "north")
        return bottom_y - 0.5

    # ------------------------------------------------------------------ dimensions
    def dimensions(self, bottom_y: float) -> float:
        spec, d, f, k = self.spec, self.d, self.f, self.k
        L = spec.span * k
        eaves = f.eaves * k
        y_dim = bottom_y - 0.55
        xs = sorted({round(x, 6) for (x, y) in f.nodes if abs(y - f.eaves) < 1e-7})
        if spec.truss != "none" and len(xs) > 2:
            if self.portal:
                y_chain = eaves - 0.6
                with part("dimensions", "extension_lines"):
                    for x in xs:
                        d.segment((x * k, eaves - 0.08), (x * k, y_chain - 0.12), "rc thin, densely dotted", register=False)
            else:
                y_chain = y_dim
                y_dim -= 0.6
            d.chain_dimensions([(x * k, y_chain) for x in xs], 0, [self.m(b - a) for a, b in zip(xs, xs[1:])])
        d.dimension((0, y_dim), (L, y_dim), 0, self.m(spec.span), extension_lines=False)
        with part("dimensions", "extension_lines"):
            for x in (0.0, L):
                d.segment((x, (eaves if not self.portal else -0.6) - 0.1), (x, y_dim - 0.12), "rc thin", register=False)
        x_right = L + 1.2
        if self.portal:
            d.dimension((L, 0), (L, eaves), -1.2, self.m(spec.column_height))
        if f.rise:
            top = eaves + f.rise * k
            if spec.shape == "pitched":
                d.segment((L / 2 + 0.2, top), (x_right + 0.2, top), "rc thin")
            d.dimension((L, eaves), (L, top), -1.2, self.m(f.rise))
        if spec.shape == "pitched":
            slope = math.degrees(math.atan2(f.rise, spec.span / 2))
            a, b = (L / 2, eaves + f.rise * k), (L, eaves)
            cands = self._candidates(a, b, (0.55, 0.8, 1.05), (0.6, 0.75, 0.45, 0.88))
            cands += self._candidates((0, eaves), a, (0.55, 0.8), (0.4, 0.55, 0.25))
            with part("slope"):
                self.d.place_text(cands, f"{word('slope')} {self.nf.num(slope, 1)}°", r"\footnotesize")
        return y_dim - 0.45

    # ------------------------------------------------------------------ sheet
    def draw(self) -> str:
        spec, d = self.spec, self.d
        self.members()
        low = self.columns() if self.portal else self.truss_supports()
        if spec.shape == "pitched" and self.f.rise and wanted("dimensions", spec.show.dimensions):        # the loads keep clear of it
            y = (self.f.eaves + self.f.rise) * self.k
            d.segments.append(((spec.span * self.k / 2 + 0.2, y), (spec.span * self.k + 1.4, y)))
        if self.st and wanted("loads", spec.show.loads):
            self.loads(low)
        if self.st and spec.show.reactions != "none":
            self.reactions(low)
        if self.st and (wanted("loads", spec.show.loads) or spec.show.reactions != "none"):
            low -= LOAD_ARROW + 0.2
        if wanted("node_numbers", spec.show.node_numbers):
            self.node_numbers()
        if self.st and wanted("forces", spec.show.forces):
            self.forces()
        if wanted("member_labels", spec.show.member_labels):
            self.member_labels()
        if wanted("dimensions", spec.show.dimensions):
            low = self.dimensions(low)
        if wanted("profiles", spec.show.profiles):
            self.chord_names()
            low = self.web_names(low)
        if self.st and wanted("forces", spec.show.forces):
            with part("forces", "forces_note"):
                d.put_text((spec.span * self.k / 2, low), word("Member forces in kN: + tension, $-$ compression"),
                           "north", r"\footnotesize")
        top = max(b.y1 for b in d.texts) if d.texts else 0
        top = max(top, max(self.P(j)[1] for j in range(len(self.f.nodes))))
        default = "Portal frame, cross-section" if self.portal else "Roof truss" if spec.shape == "pitched" \
            else "Lattice girder"
        title = safe_text(spec.title, 80) if spec.title else word(default)
        cx = spec.span * self.k / 2
        with part("title"):
            d.put_text((cx, top + 0.75), rf"\textbf{{{title}}}", "south", r"\small")
        with part("scale"):
            d.put_text((cx, top + 0.3), f"{word('Scale')} {scale_fraction(self.scale)}, {word('dimensions in m')}", "south",
                       r"\footnotesize")
        return d.to_tikz()


@register
class SteelFrameTool(BaseTool):
    name = "steel_frame"
    reads_tikz = True
    aliases = ("truss", "roof_truss", "portal_frame", "steel_truss", "lattice_girder")
    domain = "engineering"
    layout_strategy = "drafting"
    summary = "Roof trusses and portal frames: geometry, lengths, masses and member forces by the method of joints."
    spec_model = SteelFrameSpec

    @staticmethod
    def _guard(fn, *args):
        try:
            return fn(*args)
        except FrameError as exc:
            raise SpecError(f"Invalid specification for the 'steel_frame' tool: {exc}") from None

    def to_tikz(self, spec: SteelFrameSpec) -> str:
        def draw():
            frame = build_frame(spec)
            return _Figure(spec, frame, solve(spec, frame)).draw()
        return self._guard(draw)

    def facts(self, spec: SteelFrameSpec) -> Dict[str, Any]:
        return self._guard(facts, spec)
