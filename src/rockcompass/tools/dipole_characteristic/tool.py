"""The ``dipole_characteristic`` tool: characteristics, load lines, operating points and measured points."""

import bisect
import math
from typing import Any, Dict, List, Tuple

from ...registry import register
from ...style import part, symbol_name, wanted
from .._physics import Graph, PhysicsTool, Sketch, axis_name, clip_line, prefix_for, unit_vector
from .engine import GENERATORS, solve
from .schema import DipoleCharacteristicSpec

Point = Tuple[float, float]


@register
class DipoleCharacteristicTool(PhysicsTool):
    name = "dipole_characteristic"
    reads_tikz = True
    aliases = ("characteristic", "iv_curve", "current_voltage_characteristic", "operating_point", "load_line")
    domain = "physics"
    layout_strategy = "width"
    layout_width_field = "width"
    summary = ("Current-voltage characteristics: resistors, generators, motors and electrolysers, diodes, LEDs, Zener "
               "diodes, lamps, measured points with their fitted line, receivers in series, and the operating point "
               "computed where a generator meets a receiver.")
    spec_model = DipoleCharacteristicSpec

    def values(self, spec: DipoleCharacteristicSpec) -> Dict[str, Any]:
        return solve(spec)["facts"]

    def figure(self, spec: DipoleCharacteristicSpec) -> str:
        sk = Sketch(spec)
        o = solve(spec)
        st = spec.statement
        umin, umax, imin, imax = o["box"]
        fu, pu = prefix_for(max(abs(umin), abs(umax)), "V")
        fi, pi = prefix_for(max(abs(imin), abs(imax)), "A")
        flip = spec.axes == "U(I)"
        ur, ir = (umin / fu, umax / fu), (imin / fi, imax / fi)
        un, in_ = axis_name(sk, "U", "V", pu), axis_name(sk, "I", "A", pi)
        size = (spec.width - 2.2, 0.62 * (spec.width - 2.2))
        show = not spec.symbolic
        g = Graph(sk, (0, 0), size, ir if flip else ur, ur if flip else ir, in_ if flip else un, un if flip else in_,
                  6, 5, spec.show.grid and show, show, show)

        def at(u: float, i: float) -> Point:
            return g.at(i / fi, u / fu) if flip else g.at(u / fu, i / fi)

        a, b = (0.0, 0.0), size
        ends: List[Tuple[List[Point], str, str, str]] = []
        for k, (d, name, points) in enumerate(zip(o["dipoles"], o["names"], o["curves"])):
            role = ("path", "second", "third", "fourth", "force")[k % 5]
            style = sk.series(k) if k < 4 else f"{sk.color(role)}, very thick"
            drawn = [at(*q) for q in points]
            if d.kind in ("measured", "lamp"):
                for u, i in d.points:
                    with part("measured_points", f"dipole_{k + 1}"):
                        x, y = at(u, i)
                        if -0.01 <= x <= b[0] + 0.01 and -0.01 <= y <= b[1] + 0.01:
                            for s in (1, -1):
                                sk.segment((x - 0.08, y - 0.08 * s), (x + 0.08, y + 0.08 * s), f"{sk.color(role)}, thick",
                                           register=False)
            if d.kind == "measured":
                if k in o["fits"] and not st:
                    slope, start = o["fits"][k]
                    far = 1.3 * max(abs(imin), abs(imax))
                    drawn = [at(start - slope * far, -far) if imin < 0 else at(start, 0.0), at(start + slope * far, far)]
                else:
                    drawn = [] if d.fit else drawn
            if st and d.kind not in ("measured", "lamp") and any(x.kind in GENERATORS for x in o["dipoles"]) \
                    and d.kind in GENERATORS:
                drawn = []                                   # the load line is the student's to draw
            if not wanted("curves", spec.show.curves, f"dipole_{k + 1}"):
                continue
            text = sk.name(d.label) if d.label else ""
            if d.label is None and d.kind == "resistor" and len(o["dipoles"]) > 1:           # curves told apart
                text = f"$R_{{{k + 1}}}$" if spec.symbolic else f"$R = {sk.q(d.resistance, chr(92) + 'Omega')}$"
            for run in clip_line(drawn, a, b) if len(drawn) > 1 else []:
                with part(f"dipole_{k + 1}", symbol_name(text), family=("curves",)):
                    sk.line(run, style)
                ends.append((run, text, role, f"dipole_{k + 1}"))
        if o["total"] and not st and wanted("series", spec.show.curves, "curves"):
            for run in clip_line([at(*q) for q in o["total"]], a, b):
                with part("series", symbol_name(sk.name(spec.series)), family=("curves",)):
                    sk.line(run, f"{sk.color('force')}, very thick, dashed")
                ends.append((run, sk.name(spec.series), "force", "series"))
        if not st and spec.show.curves:
            self._marks(sk, spec, o, g, at, show)
        for run, text, role, name in ends:
            if text:
                with part("curve_names", name):
                    self._name(sk, run, text, role)
        for k, (slope, start) in o["fits"].items():
            if slope < 0:
                sk.result("E", start, "V")
                sk.result("r", -slope, "\\Omega")
            else:
                sk.result("R", slope, "\\Omega")
                if abs(start) > 0.02 * max(abs(u) for u, _ in o["dipoles"][k].points):
                    sk.result("E'", start, "V")
        for n, (_, _, (u, i)) in enumerate(o["points"], 1):
            tail = f"_{n}" if len(o["points"]) > 1 else ""
            sk.result(f"U_{{P{tail}}}" if tail else "U_P", u, "V")
            sk.result(f"I_{{P{tail}}}" if tail else "I_P", i, "A")
        if st:
            sk.data(*[f"${'E' if d.kind == 'generator' else 'E^{,}'} = {sk.q(d.emf, 'V')}\\quad r = {sk.q(d.resistance, chr(92) + 'Omega')}$"
                      for d in o["dipoles"] if d.kind == "generator"])
        return sk.done()

    @staticmethod
    def _name(sk: Sketch, run: List[Point], text: str, role: str) -> None:
        """The name of a curve: beside it, first near its end, where it touches neither a line nor a text."""
        lengths = [0.0]
        for p, q in zip(run, run[1:]):
            lengths.append(lengths[-1] + math.dist(p, q))
        found: List[Tuple[Point, str]] = []
        for f in (0.8, 0.65, 0.9, 0.5, 0.35):
            goal = f * lengths[-1]
            k = min(max(bisect.bisect_left(lengths, goal), 1), len(run) - 1)
            p, q = run[k - 1], run[k]
            t = (goal - lengths[k - 1]) / max(lengths[k] - lengths[k - 1], 1e-9)
            u = unit_vector(q[0] - p[0], q[1] - p[1])
            c = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
            for way in (1, -1):
                n = (-u[1] * way, u[0] * way)
                corner = ("south" if n[1] > 0 else "north") + (" west" if n[0] > 0.05 else " east" if n[0] < -0.05 else "")
                found.append(((c[0] + 0.08 * n[0], c[1] + 0.08 * n[1]), corner))
        end = max(run)
        found.insert(4, ((end[0] + 0.08, end[1]), "west"))
        sk.place_text(found, text, "\\small", options=sk._text_color(role))

    @staticmethod
    def _marks(sk: Sketch, spec: DipoleCharacteristicSpec, o: Dict[str, Any], g: Graph, at: Any, show: bool) -> None:
        help_ = f"{sk.color('help')}, thin, dashed"
        for d in o["dipoles"]:
            if d.kind == "generator" and wanted("intercepts", spec.show.intercepts):
                with part("intercepts"):
                    p = at(d.emf, 0.0)
                    sk.point(p, 0.05)
                    sk.tag(p, "$E$", "above right")
                    if d.resistance:
                        q = at(0.0, d.emf / d.resistance)
                        if q[0] <= g.size[0] + 0.01 and q[1] <= g.size[1] + 0.01:
                            sk.point(q, 0.05)
                            sk.tag(q, "$I_{cc}$" if sk.spec.language == "fr" else "$I_{sc}$", "above right")
        for n, (_, _, (u, i)) in enumerate(o["points"], 1):
            p = at(u, i)
            with part("guides"):
                sk.segment(at(0.0, i), p, help_, register=False)
                sk.segment(at(u, 0.0), p, help_, register=False)
            symbol = "$P$" if len(o["points"]) == 1 else f"$P_{{{n}}}$"
            with part("operating_point", symbol_name(symbol)):
                sk.point(p, 0.07)
                sk.tag(p, symbol, "above right")
