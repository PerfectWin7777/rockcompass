"""The ``beam`` tool: a loaded beam with its supports, and its shear, moment and deflection diagrams.

Every value comes from :mod:`.engine`; the drawing goes through the shared
drafting kernel, which places the texts without overlaps.
"""

from typing import Any, Dict, List, Tuple

from ...drafting import Drawing, NumberFormat, physical
from ...errors import SpecError
from ...registry import register
from ...style import current, part, symbol_name, wanted
from ...render.escape import safe_text
from .._base import BaseTool
from .engine import BeamError, BeamResult, facts, solve
from .schema import BeamSpec

BEAM_WIDTH_CM = 12.0
BEAM_HALF = 0.09
LOAD_HEIGHT = 0.9
DIAGRAM_HEIGHT = 1.7
DEFLECTION_HEIGHT = 1.0



def _arrow_length() -> float:
    """Length of a force arrow: 0.9 cm, and at least 7.5 mm on paper when a print layout shrinks the beam."""
    return max(0.9, physical(0.75))

class _BeamFigure:
    def __init__(self, spec: BeamSpec, res: BeamResult):
        self.spec, self.res = spec, res
        self.d = Drawing()
        self.k = BEAM_WIDTH_CM / spec.length
        self.bottom = -BEAM_HALF          # lowest height drawn so far (the diagrams stack below it)
        self.top = BEAM_HALF
        self.nf = NumberFormat(spec.decimal_sign)
        self.dec = spec.decimals
        self.fu = spec.force_unit
        self.qu = f"{spec.force_unit}/{spec.length_unit}"
        self.mu = f"{spec.force_unit}$\\cdot${spec.length_unit}"

    def X(self, x: float) -> float:
        return x * self.k

    def n(self, value: float) -> str:
        return self.nf.num(value, self.dec, math_mode=True)

    def length_text(self, value: float) -> str:
        if self.spec.length_unit == "m":
            return f"{self.nf.fixed(value, 2)} m"
        return f"{self.nf.num(value, 1)} {self.spec.length_unit}"

    # ---------------------------------------------------------------- the loaded beam
    def beam(self) -> None:
        d, spec = self.d, self.spec
        L = self.X(spec.length)
        with part("beam"):
            d.rect((0, -BEAM_HALF), (L, BEAM_HALF), "rc thick", fill="black!8")
        ground = -BEAM_HALF
        for s in spec.supports:
            with part("supports", f"support_{s.name}"):
                p = (self.X(s.x), -BEAM_HALF)
                if s.type == "pin":
                    ground = min(ground, d.support_pin(p))
                elif s.type == "roller":
                    ground = min(ground, d.support_roller(p))
                else:
                    side = -1 if s.x < spec.length / 2 else 1
                    d.support_fixed((self.X(s.x), 0), height=1.0, side=side)
                    ground = min(ground, -0.5)
        self.bottom = ground
        self._point_loads()       # arrows first: the text of a distributed load avoids them
        self._distributed()
        self._couples()
        self._support_names()
        if spec.show.reactions != "none" and wanted("reactions"):
            with part("reactions"):
                self._reactions()
        if wanted("dimensions", spec.show.dimensions):
            self._dimensions()

    def _support_names(self) -> None:
        d, spec = self.d, self.spec
        for s in spec.supports:
            px = self.X(s.x)
            if s.type == "fixed":
                outward = -1 if s.x < spec.length / 2 else 1
                cands = [((px + outward * 0.3, 0.62), "south east" if outward < 0 else "south west"),
                         ((px + outward * 0.3, -0.62), "north east" if outward < 0 else "north west")]
            else:
                side = max(0.45, physical(0.2))
                cands = [((px - side, -0.3), "east"), ((px + side, -0.3), "west"), ((px, 0.35), "south")]
            with part("support_names", s.name):
                d.place_text(cands, rf"\textbf{{{s.name}}}", r"\small")

    def _distributed(self) -> None:
        d, spec = self.d, self.spec
        if not spec.distributed_loads:
            return
        qmax = max(max(abs(l.q_start), abs(l.q_end)) for l in spec.distributed_loads)
        top = BEAM_HALF
        many = len(spec.distributed_loads) > 1
        for i, l in enumerate(spec.distributed_loads, 1):
            name = l.name or (f"q_{i}" if many else "q")
            h1 = LOAD_HEIGHT * abs(l.q_start) / qmax
            h2 = LOAD_HEIGHT * abs(l.q_end) / qmax
            x1, x2 = self.X(l.x_start), self.X(l.x_end)
            down = l.q_start > 0 or l.q_end > 0
            with part("loads", "distributed_loads", symbol_name(f"${name}$")):
                d.line([(x1, top), (x1, top + h1), (x2, top + h2), (x2, top)], "rc thin")
                count = max(2, int((x2 - x1) / 0.42))
                for j in range(count + 1):
                    x = x1 + (x2 - x1) * j / count
                    h = h1 + (h2 - h1) * j / count
                    if h > 0.12:
                        a, b = ((x, top + h), (x, top + 0.01)) if down else ((x, top + 0.01), (x, top + h))
                        d.arrow(a, b, "rc thin", "Stealth[length=1.5mm,width=0.9mm]")
            self.top = max(self.top, top + max(h1, h2))
            with part("loads", "distributed_loads", symbol_name(f"${name}$")):
                uniform = abs(l.q_start - l.q_end) < 1e-9
                if uniform or not spec.show.load_values:
                    text = (rf"${name} = {self.n(abs(l.q_start))}$ {self.qu}" if spec.show.load_values
                            else rf"${name}$")
                    anchor_pt = ((x1 + x2) / 2, top + max(h1, h2) + 0.08)
                    d.place_text([(anchor_pt, "south"), ((x1 + (x2 - x1) * 0.75, anchor_pt[1]), "south"),
                                  ((x1 + (x2 - x1) * 0.25, anchor_pt[1]), "south"),
                                  ((anchor_pt[0], anchor_pt[1] + 0.35), "south")], text)
                else:
                    for x, q, h in ((x1, l.q_start, h1), (x2, l.q_end, h2)):
                        if abs(q) > 1e-9:
                            d.label((x, top + h), rf"${self.n(abs(q))}$ {self.qu}", "above")

    def _point_loads(self) -> None:
        d, spec = self.d, self.spec
        top = BEAM_HALF + (LOAD_HEIGHT + 0.45 if spec.distributed_loads else 0)
        many = len(spec.point_loads) > 1
        for i, p in enumerate(sorted(spec.point_loads, key=lambda p: p.x), 1):
            x = self.X(p.x)
            name = p.name or (f"F_{i}" if many else "F")
            label = rf"${name} = {self.n(abs(p.value))}$ {self.fu}" if spec.show.load_values else f"${name}$"
            with part("loads", "point_loads", symbol_name(f"${name}$")):
                if p.value > 0:      # downward, above the beam
                    tail = (x, top + _arrow_length())
                    d.arrow(tail, (x, BEAM_HALF + 0.01), "line width=1pt", "Stealth[length=2.6mm,width=1.6mm]")
                    g = physical(0.12)
                    d.place_text([((x, tail[1] + physical(0.05)), "south"), ((x + g, tail[1] - 0.2), "west"),
                                  ((x - g, tail[1] - 0.2), "east")], label)
                    self.top = max(self.top, tail[1] + 0.35)
                else:                # upward, below the beam
                    tail = (x, self.bottom - _arrow_length())
                    d.arrow(tail, (x, -BEAM_HALF - 0.01), "line width=1pt", "Stealth[length=2.6mm,width=1.6mm]")
                    g = physical(0.12)
                    d.place_text([((x + g, tail[1] + 0.2), "west"), ((x - g, tail[1] + 0.2), "east"),
                                  ((x, tail[1] - physical(0.05)), "north")], label)
                    self.bottom = min(self.bottom, tail[1] - 0.35)

    def _couples(self) -> None:
        d, spec = self.d, self.spec
        many = len(spec.couples) > 1
        for i, c in enumerate(spec.couples, 1):
            x = self.X(c.x)
            a0, a1 = (-60, 240) if c.value > 0 else (240, -60)
            name = c.name or (f"C_{i}" if many else "C")
            label = rf"${name} = {self.n(abs(c.value))}$ {self.mu}" if spec.show.load_values else f"${name}$"
            with part("loads", "couples", symbol_name(f"${name}$")):
                d.arc((x, 0), 0.42, a0, a1, "line width=0.9pt", arrow=True)
            loaded = any(l.x_start - 1e-9 <= c.x <= l.x_end + 1e-9 for l in spec.distributed_loads)
            with part("loads", "couples"):
                if loaded:
                    d.label((x, -0.42), label, "below", distance=0.1)
                else:
                    d.label((x, 0.42), label, "above", distance=0.1)

    def _reactions(self) -> None:
        d, spec, res = self.d, self.spec, self.res
        y_top = self.bottom - 0.12
        y_tail = y_top - _arrow_length()
        lowest = y_tail
        for s in spec.supports:
            r = res.reactions[s.name]
            x = self.X(s.x)
            top, tail = y_top, y_tail
            if s.type == "fixed":   # arrow beside the wall, away from the moment arc
                top, tail = -BEAM_HALF - 0.05, -BEAM_HALF - 0.05 - max(0.95, physical(0.75))
                x += max(0.9, physical(0.45)) * (1 if s.x < spec.length / 2 else -1)
            if s.type == "fixed" and (abs(r["M"]) > 1e-9 or spec.show.reactions == "unknown"):
                xw = self.X(s.x)
                a0, a1 = (-70, 70) if r["M"] >= 0 else (70, -70)
                if s.x > spec.length / 2:
                    a0, a1 = 180 - a0, 180 - a1
                r_arc = max(0.32, physical(0.24))   # still an arc, not a blot, in a narrow print layout
                with part(f"M_{s.name}"):
                    d.arc((xw, 0), r_arc, a0, a1, "line width=0.9pt", arrow=True)
                mtext = (rf"$M_{{{s.name}}}$" if spec.show.reactions == "unknown"
                         else rf"$M_{{{s.name}}} = {self.n(abs(r['M']))}$ {self.mu}")
                out = -1 if s.x < spec.length / 2 else 1     # the side of the wall
                anchor = "east" if out < 0 else "west"
                aside = xw + out * max(0.3, physical(0.24))
                d.place_text([((aside, y), anchor) for y in (-0.75, -1.1, 0.75)], mtext)
            up = r["V"] >= 0
            a, b = ((x, tail), (x, top)) if up else ((x, top), (x, tail))
            if abs(r["V"]) > 1e-9 or spec.show.reactions == "unknown":
                with part(f"R_{s.name}"):
                    d.arrow(a, b, "line width=1pt", "Stealth[length=2.6mm,width=1.6mm]")
                name = rf"\vec{{R}}_{{{s.name}}}"
                text = (rf"${name}$" if spec.show.reactions == "unknown"
                        else rf"$R_{{{s.name}}} = {self.n(abs(r['V']))}$ {self.fu}")
                g = physical(0.12)
                places = [((x + g, (top + tail) / 2), "west"), ((x - g, (top + tail) / 2), "east")]
                if s.type == "fixed":   # towards the span, else outside, under the moment's text
                    out = -1 if s.x < spec.length / 2 else 1
                    aside = self.X(s.x) + out * max(0.3, physical(0.24))
                    if out > 0:
                        places.reverse()
                    places += [((aside, -0.75 - physical(k)), "east" if out < 0 else "west") for k in (0.42, 0.84)]
                d.place_text(places, text)
            lowest = min(lowest, tail)
        self.bottom = min(self.bottom, lowest - 0.1)

    def _dimensions(self) -> None:
        d, spec = self.d, self.spec
        marks = sorted({round(v, 9) for v in (0.0, spec.length, *[s.x for s in spec.supports],
                                                *[p.x for p in spec.point_loads], *[c.x for c in spec.couples],
                                                *[v for l in spec.distributed_loads for v in (l.x_start, l.x_end)])})
        y = self.bottom - 0.45
        pts = [(self.X(x), y) for x in marks]
        with part("dimensions", "extension_lines"):
            for x in marks:
                d.segment_around_texts((self.X(x), -BEAM_HALF - 0.05), (self.X(x), y - 0.12))
        if len(marks) > 2:
            for (a, b), (xa, xb) in zip(zip(pts, pts[1:]), zip(marks, marks[1:])):
                d.dimension(a, b, 0, self.length_text(xb - xa), extension_lines=False)
            y -= 0.65
            with part("dimensions", "extension_lines"):
                d.segment((0, y + 0.65), (0, y - 0.12), "rc thin", register=False)
                d.segment((self.X(spec.length), y + 0.65), (self.X(spec.length), y - 0.12), "rc thin", register=False)
        d.dimension((0, y), (self.X(spec.length), y), 0, self.length_text(spec.length), extension_lines=False)
        self.bottom = y - 0.4

    # ---------------------------------------------------------------- diagrams
    def _frame(self, title: str, y0: float, up: float, down: float) -> None:
        d, res = self.d, self.res
        L = self.X(self.spec.length)
        with part("axis"):
            d.arrow((-0.2, y0), (L + 0.6, y0), "rc thin", "Stealth[length=1.6mm]")
            d.put_text((L + 0.65, y0), "$x$", "west")
        with part("diagram_names"):
            d.put_text((-0.35, y0 + 0.25), title, "east")
        with part("reference_lines"):
            for x in res.key_x:        # reference lines up to the beam (values avoid them)
                d.segment((self.X(x), y0 + max(up, 0.25)), (self.X(x), y0 + min(down, -0.25)),
                          "rc thin, densely dotted")

    def diagram(self, kind: str, mode: str) -> None:
        d, spec, res = self.d, self.spec, self.res
        L = self.X(spec.length)
        is_m = kind == "M"
        fn = res.moment if is_m else res.shear
        extremes = [abs(fn(x, s)) for x in res.key_x for s in ("-", "+")]
        if is_m:
            extremes.append(abs(res.max_moment[1]))
        vmax = max(extremes) or 1.0
        sign = (-1 if spec.moment_positive_down else 1) if is_m else 1
        scale = sign * DIAGRAM_HEIGHT / vmax
        curve: List[Tuple[float, float]] = []
        for x1, x2 in res.segments():
            count = 40
            for i in range(count + 1):
                x = x1 + (x2 - x1) * i / count
                curve.append((x, fn(x, "+" if i < count else "-") * scale))
        values = [v for _, v in curve]
        up = max([0.0] + values)
        down = min([0.0] + values)
        if mode == "blank":
            up, down = DIAGRAM_HEIGHT, -DIAGRAM_HEIGHT
        y0 = self.bottom - 0.5 - up
        first_text = len(d.texts)
        unit = self.mu if is_m else self.fu
        letter = "M" if is_m else spec.shear_symbol
        self._frame(rf"${letter}(x)$ ({unit})", y0, up, down)
        if mode == "drawn":
            pts = [(0.0, y0)] + [(self.X(x), y0 + v) for x, v in curve] + [(L, y0)]
            # vertical hatching, as in strength of materials courses
            step = max(0.18, L / 60)
            lines = []
            for i in range(int(L / step) + 1):
                xp = i * step
                x = xp / self.k
                v = fn(min(max(x, 1e-7), spec.length - 1e-7)) * scale
                if abs(v) > 0.03:
                    lines.append(f"({xp:.3f},{y0:.3f}) -- ({xp:.3f},{y0 + v:.3f})")
            if current(kind="fills").get("fill"):                      # the style asks for a ground under the diagram
                d.raw(r"\fill[white] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + " -- cycle;")
            if lines:
                with part("diagram_hatching"):
                    d.raw(r"\draw[rc thin] " + " ".join(lines) + ";")
            with part("curve"):
                d.line(pts, "rc thick")
            if wanted("diagram_values", spec.show.values):
                with part("diagram_values"):
                    skip = res.max_moment[0] if (is_m and spec.show.max_moment) else None
                    self._diagram_values(fn, scale, y0, skip)
            if is_m and wanted("maximum", spec.show.max_moment):
                with part("maximum"):
                    xm, mm = res.max_moment
                    on_key = any(abs(xm - k) < 1e-6 for k in res.key_x)
                    p = (self.X(xm), y0 + mm * scale)
                    d.dot(p, 0.035)
                    below = (mm * scale) < 0
                    text = rf"$M_{{\max}} = {self.n(mm)}$ {self.mu}"
                    if not on_key:
                        text += rf" ($x = {self.n(xm)}$ {spec.length_unit})"
                        d.segment((p[0], y0), p, "rc thin, densely dotted", register=False)
                    d.label(p, text, "below" if below else "above", distance=0.12)
                    for xo in res.shear_zeros:     # the other local extremes of M
                        mo = res.moment(xo)
                        if abs(xo - xm) < 1e-6 or abs(mo) < 1e-9:
                            continue
                        q = (self.X(xo), y0 + mo * scale)
                        d.dot(q, 0.03)
                        d.segment((q[0], y0), q, "rc thin, densely dotted", register=False)
                        d.label(q, rf"${self.n(mo)}$ ($x = {self.n(xo)}$)", "below" if mo * scale < 0 else "above",
                                distance=0.12)
            if not is_m and spec.show.max_moment:
                with part("shear_zeros"):
                    for z in res.shear_zeros:
                        d.label((self.X(z), y0), rf"$x_0 = {self.n(z)}$", "above right", font=r"\scriptsize")
        lowest = min([y0 + min(down, -0.25)] + [b.y0 for b in d.texts[first_text:]])
        self.bottom = lowest - 0.25

    def _diagram_values(self, fn, scale: float, y0: float, skip_x=None) -> None:
        """One value at the start of each segment, and at its end only when it changed (no repeats on a
        plateau); the maximum moment is written apart."""
        d, res = self.d, self.res
        spots = []
        previous = None
        for x1, x2 in res.segments():
            start, end = fn(x1, "+"), fn(x2, "-")
            if previous is None or abs(previous - start) > 0.005:
                spots.append((x1, "+", start))
            previous = end
            if abs(end - start) > 0.005:
                spots.append((x2, "-", end))
        written = set()
        for x, side, v in spots:
            key = (round(x, 6), round(v, 2))
            if key in written or abs(v) < 0.005:
                continue
            if skip_x is not None and abs(x - skip_x) < 1e-6:
                continue
            written.add(key)
            p = (self.X(x), y0 + v * scale)
            outward = "above" if v * scale >= 0 else "below"
            horiz = "left" if side == "-" else "right"
            d.label(p, f"${self.n(v)}$", f"{outward} {horiz}", distance=0.08)

    def deflection(self) -> None:
        d, spec, res = self.d, self.spec, self.res
        xm, vm = res.max_deflection
        vmax = abs(vm) or 1.0
        scale = DEFLECTION_HEIGHT / vmax
        samples = []
        for i in range(161):
            x = spec.length * i / 160
            samples.append((x, res.ei_deflection(x) * scale))
        up = max([0.0] + [v for _, v in samples])
        down = min([0.0] + [v for _, v in samples])
        y0 = self.bottom - 0.5 - up
        first_text = len(d.texts)
        self._frame("$v(x)$" + (f" ({spec.length_unit})" if spec.EI else ""), y0, up, down)
        with part("supports"):
            for s in spec.supports:
                d.dot((self.X(s.x), y0), 0.04)
        with part("curve"):
            d.line([(self.X(x), y0 + v) for x, v in samples], "rc thick")
        p = (self.X(xm), y0 + vm * scale)
        with part("maximum"):
            d.dot(p, 0.035)
        with part("maximum"):
            if spec.EI:
                value = vm / spec.EI
                text = rf"$v_{{\max}} = {self.nf.num(value, 6, math_mode=True)}$ {spec.length_unit}"
            else:
                text = rf"$EI\,v_{{\max}} = {self.n(vm)}$"
            on_key = any(abs(xm - k) < 1e-6 for k in res.key_x)
            if not on_key:
                text += rf" ($x = {self.n(xm)}$ {spec.length_unit})"
                d.segment((p[0], y0), p, "rc thin, densely dotted", register=False)
            d.label(p, text, "below" if vm < 0 else "above", distance=0.12)
        lowest = min([y0 + min(down, -0.25)] + [b.y0 for b in d.texts[first_text:]])
        self.bottom = lowest - 0.25


@register
class BeamTool(BaseTool):
    name = "beam"
    reads_tikz = True
    aliases = ("beam_diagram", "shear_moment", "bending_moment")
    domain = "engineering"
    summary = "Beams on supports: reactions, shear force, bending moment and deflection diagrams."
    spec_model = BeamSpec

    def _solve(self, spec: BeamSpec) -> BeamResult:
        try:
            return solve(spec)
        except BeamError as exc:
            raise SpecError(f"Invalid specification for the 'beam' tool: {exc}") from None

    def to_tikz(self, spec: BeamSpec) -> str:
        res = self._solve(spec)
        fig = _BeamFigure(spec, res)
        fig.beam()
        if spec.title:
            highest = max([fig.top + 0.5] + [b.y1 + physical(0.12) for b in fig.d.texts])
            with part("title"):
                fig.d.put_text((fig.X(spec.length) / 2, highest), rf"\textbf{{{safe_text(spec.title, 80)}}}",
                               "south", r"\small")
        if spec.show.shear != "none":
            with part("diagrams", "shear"):
                fig.diagram("V", spec.show.shear)
        if spec.show.moment != "none":
            with part("diagrams", "moment"):
                fig.diagram("M", spec.show.moment)
        if spec.show.deflection != "none":
            with part("diagrams", "deflection"):
                fig.deflection()
        return fig.d.to_tikz()

    def facts(self, spec: BeamSpec) -> Dict[str, Any]:
        return facts(spec, self._solve(spec))
