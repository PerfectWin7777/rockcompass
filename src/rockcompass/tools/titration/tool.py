"""The ``titration`` tool: pH, conductivity and potential curves, with the equivalence found on them.

Every value comes from :mod:`.engine`; this module only draws.
"""

import math
from typing import Any, Dict, List, Tuple

import numpy as np

from ...drafting.drawing import Box
from ...drafting.scales import physical
from ...registry import register
from ...style import current, ground_color, part, restored, text_names, wanted
from .._base import BaseTool
from .._chem import LabGraph, LabSketch, chem, cross, renamed, second_curve
from .._physics import Graph, clip_line, factor, label_size
from . import engine as e
from . import schema as s

Point = Tuple[float, float]
WORDS = {"colour change of": "virage :", "equivalence": "équivalence"}
SOLVE = {"acid_base": e.acid_base, "conductivity": e.conductivity, "redox": e.redox}


class Titration:
    """One figure being drawn."""

    def __init__(self, spec: s.TitrationSpec) -> None:
        self.spec, self.sc = spec, spec.scene
        self.o = SOLVE[self.sc.type](spec)
        self.sk = LabSketch(spec, WORDS)
        self.w, self.h = e.frame(spec)
        self.kind = self.sc.type
        # A titrated solution keeps the letter of what it is: C_A for an acid, C_B for a base
        d = self.o.get("setup")
        base_added = d.base if d is not None else True
        if self.kind == "acid_base" and d is None and self.sc.solutes:
            subs = self.sc.solutes[0].solute()
            base_added = subs.protons > 0 or bool(subs.forms) and subs.added < len(subs.pka)
        self.letters = ("A", "B") if base_added else ("B", "A")
        if self.kind == "redox" or self.kind == "conductivity" and d is not None and not d.groups:
            self.letters = ("1", "2")
        for who, letter in zip(("analyte", "titrant"), self.letters):
            for quantity in "CV":
                spec.means(f"{who}.{quantity}", f"{quantity}_{letter}")
        self.y_symbol, self.y_unit = {"acid_base": (r"\mathrm{pH}", ""), "redox": ("E", r"\mathrm{V}"),
                                      "conductivity": (r"\sigma", r"\mathrm{mS/cm}")}[self.kind]
        if self.kind == "conductivity" and getattr(self.sc, "quantity", "") == "conductance":
            self.y_symbol, self.y_unit = "G", r"\mathrm{mS}"
        elif self.kind == "conductivity" and self.sc.corrected:
            self.y_symbol = r"\sigma \, \frac{V_0 + V}{V_0}"

    # -- pieces -------------------------------------------------------------------------
    def data(self) -> None:
        """The solutions and what is known of them, above the figure."""
        spec, sc, sk, o = self.spec, self.sc, self.sk, self.o
        if spec.qualitative:
            return
        a, b = self.letters
        computed = o.get("computed") or (o["setup"].computed if o.get("setup") else {})
        items: List[str] = []

        def solution(item: Any, letter: str, who: str, index: int = 0, volume: bool = True) -> None:
            tail = f"_{{{letter}{index}}}" if index else f"_{letter}"
            parts = []
            for symbol, value, unit in (("C" + tail, item.concentration, spec.molar),
                                        (f"V_{letter}", item.volume, spec.millilitre)):
                if value is not None:
                    parts.append(sk.put(symbol, value, unit))
                elif symbol[0] == "C" and f"{who}_concentration" in computed or symbol[0] == "V" and f"{who}_volume" in computed:
                    if spec.statement:
                        parts.append(f"${symbol} = \\,?$")
                elif symbol[0] == "C" and spec.asks(symbol):
                    parts.append(sk.put(symbol, 0.0, unit))
            weak = None if self.kind == "redox" or not o.get("setup") else item.solute()
            if weak and weak.pka and not self.spec.statement and not sc.show.half_equivalence:
                for n, k in enumerate(weak.pka, 1):             # the constants the curve was computed with
                    parts.append(sk.pk(r"\mathrm{p}K_{a" + (str(n) if len(weak.pka) > 1 else "") + "}", k))
            if self.kind == "redox" and "couples" in o and not self.spec.statement:
                c = o["couples"][0 if who == "analyte" else 1]
                parts.append(sk.put(rf"E^\circ({chem(c.ox)}/{chem(c.red)})", c.e0, self.y_unit, max(4, spec.digits)))
            name = sk.name(item.label) if item.label and "$" in item.label else \
                sk.t(item.label) if item.label else (f"${chem(self._formula(item))}$" if item.species else "")
            text = "\\; ".join(parts)
            if name and text:
                line = f"{name}{sk.colon} {text}"
                if len(parts) > 2 and label_size(line)[0] > self.w + 1.0:      # its constants go to the next line
                    line, rest = f"{name}{sk.colon} " + "\\; ".join(parts[:2]), "\\; ".join(parts[2:])
                    items.extend((line, rest))
                else:
                    items.append(line)
            elif name or text:
                items.append(name or text)

        solutes = sc.solutes
        for k, item in enumerate(solutes):
            solution(item, a, "analyte", k + 1 if len(solutes) > 1 else 0)
        if sc.titrant:
            solution(sc.titrant, b, "titrant")
        if sc.water:
            items.append(sk.put(r"V_{\mathrm{" + ("eau" if spec.language == "fr" else "water") + "}}", sc.water, spec.millilitre))
        if self.kind == "redox" and any(c.h for c in o.get("couples", ())):      # the potential of these couples depends on it
            items.append(f"$\\mathrm{{pH}} = {sk.n(sc.pH)}$" if not spec.asks(r"\mathrm{pH}") else "$\\mathrm{pH} = \\,?$")
        if sc.equivalence_volume and (spec.statement or not (sc.show.equivalence and sc.show.values and sc.show.curve)):
            items.append(sk.put("V_E", sc.equivalence_volume, spec.millilitre))
        sk.data(*items)

    def _formula(self, item: Any) -> str:
        if self.kind == "redox":
            from .._redox import _key

            return _key(item.species)
        from .._chem import known_formula

        return known_formula(item.species)

    def y_range(self) -> Tuple[float, float]:
        sc, o = self.sc, self.o
        if sc.y_range:
            return sc.y_range
        if self.kind == "acid_base":
            return 0.0, 14.0
        ys = [y for _, y in sc.measurements]
        if o["f"] is not None:
            ys += list(np.asarray(o["f"](np.linspace(o.get("first", 0.0), o.get("last", o["end"]), 200)), float))
        ys += [m.y for m in o["marks"]]
        low, high = min(ys), max(ys)
        if self.kind == "conductivity":
            return 0.0, 1.12 * high
        pad = 0.08 * (high - low)
        return (0.0 if 0 <= low < 0.7 * high else low - pad), high + pad

    def curve_points(self, f: Any) -> List[Tuple[float, float]]:
        """Samples dense where the curve is steep."""
        o = self.o
        a, b = o.get("first", 0.0), o.get("last", o["end"])
        vs = [np.linspace(a, b, 500)]
        for m in e.equivalence_volumes(o["setup"]) if o.get("setup") and o["setup"].groups else [m.v for m in o["marks"]]:
            if a < m < b:
                near = m * np.concatenate([[0.0], np.logspace(-7, -0.8, 90)])
                vs += [m - near, m + near]
        v = np.unique(np.concatenate(vs))
        v = v[(v >= a) & (v <= b)]
        return list(zip(v.tolist(), np.asarray(f(v), float).tolist()))

    def indicators(self, g: Graph, first: int) -> None:
        """The colour change zones, behind the curve."""
        sk = self.sk
        taken: List[float] = []
        start = len(sk.commands)
        for item in self.sc.indicators:
            low, high = item.zone
            a, b = max(g.y(low), 0.0), min(g.y(high), self.h)
            if b <= a:
                continue
            acid, base = item.tints
            own = (item.name,) if item.name else ()
            if sk.mono:
                acid = base = "black!9"
            middle = (a + b) / 2
            for y0, y1, tint, side in ((a, middle, acid, "indicator_acid"), (middle, b, base, "indicator_base")):
                with part("indicators", *own, side):
                    fill = current(kind="fills")
                    tint = fill.get("fill", fill.get("color", tint)) if tint == "white" and fill.get("show") is not False else tint
                    if tint not in ("white", "none"):
                        sk.raw(rf"\fill[{tint}] ({0.0:.3f},{y0:.3f}) rectangle ({self.w:.3f},{y1:.3f});")
                        if fill.get("show") is not False:
                            sk.tints.append((Box(0.0, y0, self.w, y1), ground_color(tint, fill)))
            for y in (a, b):
                with part("indicators", *own, "indicator_limits"):
                    sk.segment((0, y), (self.w, y), f"{sk.color('help')}, thin, densely dotted", register=False)
            name = sk.t(item.written(self.spec.language))
            place = middle                                       # the names beside the graph, one under the other when two zones meet
            while any(abs(place - other) < physical(0.36) for other in taken):
                place -= 0.05
            taken.append(place)
            with part("indicators", *own, "indicator_names"):
                sk.put_text((self.w + 0.12, place), name, "west", "\\footnotesize")
        # the zones go under the grid and the axes
        zones = sk.commands[start:]
        del sk.commands[start:]
        sk.commands[first:first] = zones

    def equivalence(self, g: Graph, m: e.Mark, tail: str) -> None:
        """E, its dashed lines and its coordinates by the axes."""
        sk, spec, show = self.sk, self.spec, self.sc.show
        p = g.at(m.v, m.y)
        base = g.yr[0]
        with part("construction", "equivalence_guides", family=("guides",)):
            sk.segment(g.at(m.v, base), p, f"{sk.color('help')}, thin, dashed", register=False)
            sk.segment(g.at(0, m.y), p, f"{sk.color('help')}, thin, dashed", register=False)
        with part("equivalence_point"):
            sk.point(p, 0.065)
            larger = max(0.0, 0.08 * (factor() - 1.0))                    # a larger point pushes its name
        name = f"E{tail}"
        gap = physical(0.09) + larger
        up = self._rising(m.v)
        sides = ["below right", "above left", "right", "left"] if up else ["above right", "below left", "right", "left"]
        spots = {"below right": ((p[0] + gap, p[1] - gap), "north west"), "above left": ((p[0] - gap, p[1] + gap), "south east"),
                 "above right": ((p[0] + gap, p[1] + gap), "south west"), "below left": ((p[0] - gap, p[1] - gap), "north east"),
                 "right": ((p[0] + 2 * gap, p[1]), "west"), "left": ((p[0] - 2 * gap, p[1]), "east")}
        if self.kind == "conductivity":
            spots["above"] = ((p[0], p[1] + 1.4 * gap), "south")
            sides = ["above", "above left", "above right"]
        with part("labels", "equivalence_name"):
            sk.place_text([spots[x] for x in sides], renamed(f"${name}$", "equivalence_point"), "\\small")
        if not show.values:
            return
        sub = f"_{{E{tail.replace('_', '')}}}" if tail else "_E"
        v = sk.put(f"V{sub}", m.v, spec.millilitre)
        if self.kind == "acid_base":
            y_name = rf"\mathrm{{pH}}{sub}"
            y = f"${y_name}$" if spec.qualitative else f"${y_name} = \\,?$" if spec.asks(y_name) else \
                f"${y_name} = {sk.fixed(m.y, 1 if spec.digits <= 3 else 2)}$"
        else:
            y = sk.put(f"{'E' if self.kind == 'redox' else self.y_symbol}{sub if self.kind != 'redox' else '_{eq}'}", m.y,
                       self.y_unit) if self.kind == "redox" else ""
        x0, y0 = g.x(m.v), g.y(base)
        up_a, up_b = physical(0.1), physical(0.5)
        with part("labels", "volume_labels"):
            low = [((x0, y0 - physical(0.5)), "north")] if current(kind="text").get("label_position") == "below" else []      # under the graduations
            sk.place_text(low or [((x0 + gap, y0 + up_a), "south west"), ((x0 - gap, y0 + up_a), "south east"),
                                  ((x0 + gap, y0 + up_b), "south west"), ((x0 - gap, y0 + up_b), "south east")], v, "\\small")
        if y:
            with part("labels", "ph_labels" if self.kind == "acid_base" else "potential_labels"):
                sk.place_text([((g.x(0) + gap, p[1] + gap * 0.7), "south west"), ((g.x(0) + gap, p[1] - gap * 0.7), "north west")],
                              y, "\\small")

    def _rising(self, v: float) -> bool:
        f = self.o["f"]
        if f is None:
            return True
        a, b = np.asarray(f(np.array([0.9 * v, 1.1 * v])), float)
        return bool(b > a)

    def tangents(self, g: Graph, c: Dict[str, Any]) -> None:
        """Two parallel tangents, a perpendicular between them, the line half way."""
        sk = self.sk
        a = c["slope"]
        styles = [f"{sk.color('second')}, semithick"] * 2 + [f"{sk.color('second')}, semithick, dashed"]
        xs = [c["touch"][0][0], c["touch"][1][0], c["crossing"][0]]
        reach = 0.24 * self.w
        lines = []
        for style, b, x, name in zip(styles, c["intercepts"], xs, ("tangent_1", "tangent_2", "middle_parallel")):
            u = np.array([1.0, a * (self.h / (g.yr[1] - g.yr[0])) / (self.w / (g.xr[1] - g.xr[0]))])
            u = u / np.hypot(*u)
            p = np.array(g.at(x, a * x + b))
            for run in clip_line([tuple(p - u * reach), tuple(p + u * reach)], (0, 0), (self.w, self.h)):
                with part("construction", "tangents", name):
                    sk.line(run, style, register=False)
                lines.append(run)
        for x, y in c["touch"]:
            with part("construction", "contact_points"):
                sk.point(g.at(x, y), 0.045, "second")
        # the common perpendicular, near the outer end of the first tangent
        if len(lines) == 3:
            u = np.array([1.0, a * (self.h / (g.yr[1] - g.yr[0])) / (self.w / (g.xr[1] - g.xr[0]))])
            u = u / np.hypot(*u)
            n = np.array([-u[1], u[0]])
            p1, p2 = np.array(g.at(xs[0], a * xs[0] + c["intercepts"][0])), np.array(g.at(xs[1], a * xs[1] + c["intercepts"][1]))
            q = p1 - u * 0.62 * reach
            t = float(np.dot(p2 - q, n))
            q2 = q + n * t
            if 0 <= q[0] and 0 <= q2[0] and max(q[1], q2[1]) <= self.h and min(q[1], q2[1]) >= 0:
                with part("construction", "perpendicular"):
                    sk.segment(tuple(q), tuple(q2), f"{sk.color('second')}, thin", register=False)
                m = (q + q2) / 2
                for f in (0.25, 0.75):                         # the two halves are equal
                    k = q + (q2 - q) * f
                    d = 0.07 * (n * 0.5 + u)
                    with part("construction", "equal_marks"):
                        sk.segment(tuple(k - d), tuple(k + d), f"{sk.color('second')}, thin", register=False)
                mid = lines[2]
                if mid[0][0] > m[0]:
                    with part("construction", "tangents", "middle_parallel"):
                        sk.segment(tuple(m), mid[0], styles[2], register=False)

    def half(self, g: Graph, v: float, y: float, pka: Any, tail: str) -> None:
        sk, spec = self.sk, self.spec
        p = g.at(v, y)
        style = f"{sk.color('help')}, thin, dash dot"
        with part("construction", "half_equivalence_guides", family=("guides",)):
            sk.segment(g.at(v, g.yr[0]), p, style, register=False)
            sk.segment(g.at(0, y), p, style, register=False)
        with part("half_equivalence_point"):
            sk.point(p, 0.055)
        gap = physical(0.09)
        if self.kind == "acid_base":
            name = "\\mathrm{p}K_a" if not tail else f"\\mathrm{{p}}K_{{a{tail.replace('_', '')}}}"
            text = f"${name}$" if spec.qualitative else f"${name} = \\,?$" if spec.asks("pKa" + tail) else \
                f"${name} = {sk.fixed(y, 1 if spec.digits <= 3 else 2)}$"
        else:
            text = sk.put("E_{1/2}", y, self.y_unit)
        with part("labels", "pka_labels" if self.kind == "acid_base" else "potential_labels"):
            sk.place_text([((g.x(0) + gap, p[1] + 0.7 * gap), "south west"), ((g.x(0) + gap, p[1] - 0.7 * gap), "north west"),
                           ((p[0] + gap, p[1] - gap), "north west")], text, "\\small")
        half = "V_E/2" if not tail else ""
        if half:
            with restored(()), part(*text_names("$V_E$")):          # another name of V_E is written here too
                other = current(kind="text").get("label")
            if isinstance(other, str):
                half = f"{other.strip('$')}/2"
            with part("labels", "volume_labels", "half_volume_label"):
                sk.place_text([((p[0] + gap, g.y(g.yr[0]) + 0.1), "south west"), ((p[0] - gap, g.y(g.yr[0]) + 0.1), "south east")],
                              f"${half}$", "\\small")

    def bar(self, g: Graph) -> None:
        """The predominance bar at the right of the pH axis."""
        sk = self.sk
        d = self.o["setup"]
        family = next((sub for sub, _ in d.solutes if sub.forms), None) if d else None
        if family is None:
            return
        names = [b for b in sk.texts if b.x0 > self.w + 0.05 and b.y0 > 0.1]      # the indicators, beside the graph
        x0 = max([self.w + 0.65 + label_size(self.x_name())[0]] + [b.x1 + 0.3 for b in names])
        x1 = x0 + 1.15
        low, high = g.yr
        cuts = [low] + [k for k in family.pka if low < k < high] + [high]
        forms = [f for f, a, b in zip(family.forms, (-9,) + tuple(family.pka), tuple(family.pka) + (99,)) if b > low and a < high]
        shades = ["black!4", "black!14", "black!4", "black!14"] if sk.mono else ["red!10", "blue!10", "green!12", "orange!14"]
        for k, (a, b, form) in enumerate(zip(cuts, cuts[1:], forms)):
            ya, yb = g.y(a), g.y(b)
            with part("species", "species_names", f"species_{k + 1}_name"):
                text = renamed(f"${chem(form)}$", f"species_{k + 1}")
            tall = label_size(text, "\\footnotesize")[0] > x1 - x0
            with part("species", "species_bar", f"species_{k + 1}"):
                sk.raw(rf"\filldraw[fill={shades[k % 4]}, draw=black, thin] ({x0:.3f},{ya:.3f}) rectangle ({x1:.3f},{yb:.3f});")
            with part("species", "species_names", f"species_{k + 1}_name"):
                sk.put_text(((x0 + x1) / 2, (ya + yb) / 2), text, "center", "\\footnotesize", 90.0 if tall else 0.0, "fill=none")
        for k in cuts[1:-1]:
            free = not any(b.y0 - 0.03 < g.y(k) < b.y1 + 0.03 for b in names)
            with part("species", "species_limits"):
                sk.segment((g.x(0), g.y(k)), (x0 if free else self.w, g.y(k)), f"{sk.color('help')}, very thin, densely dotted", register=False)
        sk.reserve((x0, 0), (x1, self.h))

    def derivative(self) -> None:
        """dpH/dV under the curve, on the same volumes."""
        sk, o = self.sk, self.o
        h = 0.36 * self.h
        points = self.curve_points(o["f"])
        v = np.array([p[0] for p in points])
        y = np.array([p[1] for p in points])
        vs = np.linspace(v[0], v[-1], 1500)
        width = (v[-1] - v[0]) / 220                  # the interval of a real reading, 0.1 to 0.2 mL
        slope = (np.interp(vs + width, v, y) - np.interp(vs - width, v, y)) / (2 * width)
        slope[(vs < v[0] + width) | (vs > v[-1] - width)] = np.nan
        low, high = float(np.nanmin(slope)), float(np.nanmax(slope))
        show = not self.spec.qualitative
        unit = "" if self.spec.qualitative else f" (${self.spec.millilitre}^{{-1}}$)".replace(r"\mathrm{cm^3}^", r"\mathrm{cm^3}\,^")
        name = r"$\dfrac{\mathrm{d}" + self.y_symbol + r"}{\mathrm{d}V}$" + (unit if self.kind == "acid_base" else "")
        g = LabGraph(sk, (0.0, -h - 1.35), (self.w, h), (0.0, o["end"]), (min(0.0, 1.1 * low), max(0.0, 1.1 * high)),
                  self.x_name(), name, 8, 3, self.sc.show.grid and show, show, show, steps=(self.sc.x_step, None))
        ok = ~np.isnan(slope)
        with part(*second_curve("derivative_curve")):
            g.curve(list(zip(vs[ok].tolist(), slope[ok].tolist())), f"{sk.color('third')}, very thick")
        for m in o["marks"]:
            if m.visible:
                peak = float(np.interp(m.v, vs[ok], slope[ok]))
                with part("construction", "equivalence_guides", family=("guides",)):
                    sk.segment(g.at(m.v, 0), g.at(m.v, peak), f"{sk.color('help')}, thin, dashed", register=False)

    def x_name(self) -> str:
        letter = self.letters[1]
        return f"$V_{letter}$" if self.spec.qualitative else f"$V_{letter}$ (${self.spec.millilitre}$)"

    # -- the figure ---------------------------------------------------------------------
    def draw(self) -> LabSketch:
        spec, sc, sk, o = self.spec, self.sc, self.sk, self.o
        show, st = sc.show, spec.statement
        numbers = not spec.qualitative
        first = len(sk.commands)
        y_name = f"${self.y_symbol}$" + (f" (${self.y_unit}$)" if self.y_unit and numbers else "")
        low, high = self.y_range()
        ticks = 7 if self.kind == "acid_base" else 6
        g = LabGraph(sk, (0.0, 0.0), (self.w, self.h), (0.0, o["end"]), (low, high), self.x_name(), y_name, 8, ticks,
                  show.grid and numbers, numbers, numbers, steps=(sc.x_step, sc.y_step))
        if self.kind == "acid_base" and sc.indicators:
            self.indicators(g, first)
        names = []
        shown = wanted("curve", show.curve, "curves")
        if shown and self.kind != "conductivity":
            many = len(o["curves"]) > 1
            for k, (item, f, _) in enumerate(o["curves"]):
                style = sk.series(k) if k < 4 else f"{sk.color('force')}, very thick"
                names_ = ("curves", f"curve_{k + 1}") if many else ("curves", "curve")
                with part(*names_):
                    g.curve(self.curve_points(f), style)
                    if not (many and wanted("legend", True)):             # the key bears the names
                        sk.named_curve([g.at(*q) for q in self.curve_points(f)], style.split(",")[0])
                if many:
                    source = item or sc.solutes[0]
                    names.append((style, self._curve_name(source), *names_))
        if self.kind == "conductivity" and shown and o["f"] is not None and not sc.measurements:
            with part("curves", "curve"):
                g.curve(self.curve_points(o["f"]), sk.series(0))
                sk.named_curve([g.at(*q) for q in self.curve_points(o["f"])], sk.series(0).split(",")[0])
        if sc.measurements and wanted("measurements", show.points, "points"):
            for v, y in sc.measurements:
                x, yy = g.at(v, y)
                if -0.01 <= x <= self.w + 0.01 and -0.01 <= yy <= self.h + 0.01:
                    cross(sk, (x, yy))
        if not st and shown:
            self.solution(g)
        if names:
            rising = self._rising(o["marks"][0].v)
            h = sum(label_size(q[1])[1] + 0.08 for q in names)
            free = self.w - g.at(o["marks"][0].v, 0)[0] > max(label_size(q[1])[0] for q in names) + 1.1
            top = self.h + physical(0.5) + h if not free else 0.35 + h if rising else self.h - 0.15      # above the graph when the curve is in the way
            sk.legend(names, (self.w - 0.15, top), Box(0, 0, self.w, self.h))
        if self.kind == "acid_base" and not st and wanted("species", show.species):
            self.bar(g)
        if self.kind != "conductivity" and shown and wanted("derivative_curve", show.derivative, "curves"):
            self.derivative()
        self.data()
        self.results()
        return sk

    def _curve_name(self, item: Any) -> str:
        sk = self.sk
        if item.label:
            return sk.t(item.label)
        sub = item.solute()
        base = self.sc.solutes[0]
        text = f"${chem(sub.formula)}$"
        same = [x for x in [base, *self.sc.others] if x.solute().formula == sub.formula]
        if len(same) > 1 and not self.spec.qualitative:
            c = item.concentration or base.concentration
            if len({x.concentration or base.concentration for x in same}) > 1:
                text += f", ${sk.n(c)}\\,{self.spec.molar}$"
            else:
                text += f", {sk.pk(chr(92) + 'mathrm{p}K_a', sub.pka[-1])}" if sub.pka else ""
        elif len(sub.pka) == 1 and not self.spec.qualitative and not self.spec.statement:
            text += f" ({sk.pk(chr(92) + 'mathrm{p}K_a', sub.pka[0])})"
        return text

    def solution(self, g: Graph) -> None:
        sc, sk, o = self.sc, self.sk, self.o
        show = sc.show
        if self.kind == "conductivity" and wanted("regression_lines", show.tangents, "construction"):
            for k, line in enumerate(o["lines"]):
                a, b = line["span"]
                more = 0.12 * o["end"]
                xs = (0.0 if a <= 0 else a - more, b + more if k + 1 < len(o["lines"]) else o["end"])
                pts = [g.at(x, line["slope"] * x + line["intercept"]) for x in xs]
                for run in clip_line(pts, (0, 0), (self.w, self.h)):
                    with part("construction", "regression_lines", f"line_{k + 1}"):
                        sk.line(run, f"{sk.color('second')}, semithick" + (", dashed" if o["f"] is not None and not sc.measurements else ""))
        elif self.kind != "conductivity" and o["built"] and wanted("tangents", show.tangents, "construction"):
            for c in o["built"]:
                self.tangents(g, c)
        if show.equivalence:
            seen = [m for m in o["marks"] if m.visible]
            for k, m in enumerate(seen, 1):
                self.equivalence(g, m, f"_{k}" if len(seen) > 1 else "")
        if o.get("halves") and wanted("half_equivalence_point", show.half_equivalence, "points"):
            for k, (v, y, pka) in enumerate(o.get("halves", []), 1):
                self.half(g, v, y, pka, f"_{k}" if len(o["halves"]) > 1 else "")

    def results(self) -> None:
        spec, sk, o = self.spec, self.sk, self.o
        a, b = self.letters
        computed = o.get("computed") or (o["setup"].computed if o.get("setup") else {})
        for key, symbol, unit in (("analyte_concentration", f"C_{a}", spec.molar), ("analyte_volume", f"V_{a}", spec.millilitre),
                                  ("titrant_concentration", f"C_{b}", spec.molar)):
            if key in computed:
                sk.answer(symbol, computed[key], unit)
        seen = [m for m in o["marks"] if m.visible]
        for k, m in enumerate(seen, 1):
            tail = f"_{{E{k}}}" if len(seen) > 1 else "_E"
            sk.answer(f"V{tail}", m.v, spec.millilitre)
            if self.kind == "acid_base" and not spec.asks(f"pH{tail}"):
                sk.results.append(f"$\\mathrm{{pH}}{tail} = {sk.fixed(m.y, 1 if spec.digits <= 3 else 2)}$")
            elif self.kind == "redox":
                sk.answer("E_{eq}", m.y, self.y_unit)
        if self.kind == "acid_base" and o.get("setup") is None and o["halves"] and not spec.asks("pKa"):
            sk.results.append(f"$\\mathrm{{p}}K_a = {sk.fixed(o['halves'][0][1], 1 if spec.digits <= 3 else 2)}$")


@register
class TitrationTool(BaseTool):
    name = "titration"
    reads_tikz = True
    aliases = ("titration_curve", "ph_curve", "acid_base_titration", "conductometric_titration", "potentiometric_titration",
               "dosage", "neutralization_curve")
    domain = "chemistry"
    layout_strategy = "width"
    layout_clear_labels = True
    layout_width_field = "width"
    summary = ("Titration curves computed from the solutions: pH (strong and weak acids and bases, polyacids, mixtures), "
               "conductivity and electrode potential, with the equivalence, the method of tangents, the derivative, the "
               "half-equivalence, coloured indicators, measured points and the unknown concentration.")
    spec_model = s.TitrationSpec

    def to_tikz(self, spec: s.TitrationSpec) -> str:
        return Titration(spec).draw().done()

    def facts(self, spec: s.TitrationSpec) -> Dict[str, Any]:
        return SOLVE[spec.scene.type](spec)["facts"]
