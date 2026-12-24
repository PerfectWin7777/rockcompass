"""The ``reaction_kinetics`` tool: progress curves, orders, Arrhenius plots and energy distributions."""

import math
import re
from typing import Any, Dict, List, Tuple

import numpy as np

from ...drafting.drawing import Box
from ...drafting.scales import physical
from ...registry import register
from ...style import current, part, wanted
from .._base import BaseTool
from .._chem import CornerGraph, LabGraph, LabSketch, chem, cross, second_curve
from .._physics import Graph, clip_line, label_size, nice_step
from . import engine as e
from . import schema as s

Point = Tuple[float, float]
WORDS = {"number of molecules": "nombre de molécules", "with a catalyst": "avec catalyseur", "without a catalyst": "sans catalyseur",
         "order": "ordre", "kinetic energy": "énergie cinétique", "Order 0": "Ordre 0", "Order 1": "Ordre 1", "Order 2": "Ordre 2"}
TIME = {"en": {"day": "day", "year": "year"}, "fr": {"day": "jour", "year": "an"}}


def unit_math(text: str) -> str:
    """``mol/L`` or ``L.mol-1.s-1`` in upright math."""
    body = re.sub(r"(?<=[A-Za-z])\^?(-?\d+)", r"^{\1}", text.strip().replace("·", "."))
    body = re.sub(r"[^A-Za-z0-9/^{}.%°-]", "", body).replace("%", r"\%").replace("°", r"^\circ ").replace(".", r"\cdot ")
    return rf"\mathrm{{{body}}}" if body.count("{") == body.count("}") else ""


def per(unit: str, time: str, spec: Any) -> str:
    """The unit of a rate."""
    m = re.fullmatch(r"\\mathrm\{(\w+)/(\w+)\}", unit)
    if m and spec.language == "fr":
        unit = rf"\mathrm{{{m.group(1)} \cdot {m.group(2)}^{{-1}}}}"
    if spec.language == "fr" or "^" in unit:
        return f"{unit} \\cdot \\mathrm{{{time}^{{-1}}}}"
    return f"{unit[:-1]}/{time}}}" if unit.endswith("}") else unit


class Kinetics:
    def __init__(self, spec: s.ReactionKineticsSpec) -> None:
        self.spec, self.sc = spec, spec.scene
        self.o = e.solve(spec)
        self.sk = LabSketch(spec, WORDS)
        self.time = TIME[spec.language].get(getattr(self.sc, "time_unit", "s"), getattr(self.sc, "time_unit", "s"))
        self.numbers = not spec.qualitative

    def y_unit(self) -> str:
        unit = getattr(self.sc, "unit", None)
        return self.spec.molar if unit in (None, "mol/L") else unit_math(unit)

    def y_symbol(self, species: Any = None, symbol: Any = None) -> str:
        if symbol:
            return self.sk.name(symbol.replace("$", "")).strip("$")
        return rf"[{chem(species)}]" if species else "C"

    def time_axis(self) -> str:
        return f"$t$ ($\\mathrm{{{self.time}}}$)" if self.numbers else "$t$"

    # -- a quantity against time --------------------------------------------------------
    def progress(self) -> LabSketch:
        sc, sk, o, spec = self.sc, self.sk, self.o, self.spec
        st, show = spec.statement, sc.show
        w, h = spec.width - 2.4, min(0.66 * (spec.width - 2.4), 9.0)
        name = self.y_symbol(sc.species, sc.symbol)
        unit = self.y_unit()
        ts = np.linspace(o["first"], o["end"], 500)
        ys = [np.asarray(c["f"](ts)[0]) for c in o["curves"]]
        top = max([float(y.max()) for y in ys] + [y for _, y in sc.measurements]
                  + ([float(o["product"](ts)[0].max())] if o["product"] else [])
                  + ([o["final"]] if sc.final else []))
        both = o["product"] is not None or sc.product
        y_name = (f"${name}$" if not both else sk.t("concentration")) + (f" (${unit}$)" if self.numbers and unit not in ("", r"\mathrm{}") else "")
        g = LabGraph(sk, (0.0, 0.0), (w, h), (0.0, o["end"]), (0.0, 1.1 * top), self.time_axis(), y_name, 8, 6,
                  show.grid and self.numbers, self.numbers, self.numbers, steps=(sc.x_step, sc.y_step))
        names = []
        shown = wanted("curve", show.curve, "curves")
        if shown:
            for k, c in enumerate(o["curves"]):
                style = sk.series(k) if k < 4 else f"{sk.color('force')}, very thick"
                last = c.get("last", o["end"])
                t = np.linspace(o["first"], min(last, o["end"]), 500)
                own = ("curves", f"curve_{k + 1}" if len(o["curves"]) > 1 else "curve")
                with part(*own):
                    g.curve(list(zip(t.tolist(), np.asarray(c["f"](t)[0]).tolist())), style)
                    if not ((len(o["curves"]) > 1 or o["product"]) and wanted("legend", True)):       # the key bears the names
                        sk.named_curve([g.at(*q) for q in zip(t.tolist(), np.asarray(c["f"](t)[0]).tolist())], style.split(",")[0])
                if len(o["curves"]) > 1:
                    names.append((style, self.run_name(c), *own))
            if o["product"]:
                with part(*second_curve("product_curve")):
                    g.curve(list(zip(ts.tolist(), np.asarray(o["product"](ts)[0]).tolist())), sk.series(1 if len(o["curves"]) == 1 else len(o["curves"])))
                made = f"${self.y_symbol(sc.product)}$"
                if len(o["curves"]) == 1:
                    names = [(sk.series(0), f"${name}$", "curves", "curve"), (sk.series(1), made, *second_curve("product_curve"))]
                else:                                      # every run of the reactant, then the product of the first one
                    names = [(style, f"${name}$, {text}", *own) for style, text, *own in names] + [(sk.series(len(o["curves"])), made, *second_curve("product_curve"))]
        if sc.measurements and wanted("measurements", show.points, "points"):
            for t, y in sc.measurements:
                p = g.at(t, y)
                if p[0] <= w + 0.01:
                    cross(sk, p)
        if not st and shown:
            self.progress_answers(g, name, unit)
        falling = (o["final"] or 0.0) <= o["curves"][0]["initial"] and not o["product"] if o["final"] is not None else False
        if names:
            total = sum(label_size(q[1])[1] + 0.08 for q in names)
            sk.legend(names, (w - 0.1, h - 0.1) if falling else (w - 0.1, 0.55 * h + total / 2), Box(0, 0, w, h))
        self.progress_data(name, unit)
        return sk

    def run_name(self, c: Dict[str, Any]) -> str:
        sk = self.sk
        if c["label"]:
            return sk.t(c["label"])
        cs = self.o["curves"]
        if c["temperature"] is not None:
            return f"${sk.n(c['temperature'])}\\,^\\circ\\mathrm{{C}}$"
        if len({q["k"] for q in cs}) > 1:
            return sk.put("k", c["k"], self.k_unit(self.sc.order))
        return sk.put("C_0", c["initial"], self.y_unit())

    def k_unit(self, order: int) -> str:
        t = rf"\mathrm{{{self.time}^{{-1}}}}"
        if order == 1:
            return t
        unit = self.y_unit()
        if order == 0:
            return per(unit, self.time, self.spec)
        if unit == self.spec.molar:
            return {r"\mathrm{M}": r"\mathrm{M^{-1}}", r"\mathrm{mol/dm^3}": r"\mathrm{dm^3 \cdot mol^{-1}}",
                    r"\mathrm{mol \cdot dm^{-3}}": r"\mathrm{dm^3 \cdot mol^{-1}}"}.get(unit, r"\mathrm{L \cdot mol^{-1}}") + r" \cdot " + t
        return rf"({unit})^{{-1}} \cdot " + t

    def progress_data(self, name: str, unit: str) -> None:
        sc, sk, o, spec = self.sc, self.sk, self.o, self.spec
        c = o["curves"][0]
        if c["k"] is None:
            for k, q in enumerate(o["tangents"], 1):
                sk.answer(f"v_{k}" if len(o["tangents"]) > 1 else "v", q["rate"], per(unit, self.time, spec))
            sk.answer("t_{1/2}", c["half"], rf"\mathrm{{{self.time}}}")
            if spec.statement:
                sk.data(*([sk.put(f"{name}_{{\\infty}}", o["final"], unit)] if sc.final is not None else []), *self.instants())
            return
        items = [f"{sk.t('order')} {sc.order}"]
        if len({q["initial"] for q in o["curves"]}) == 1:
            items.append(sk.put(f"{name}_0", c["initial"], unit))
        if len(o["curves"]) == 1 or len({q["k"] for q in o["curves"]}) == 1:
            if sc.half_life is not None:
                items.append(sk.put("t_{1/2}", sc.half_life, rf"\mathrm{{{self.time}}}"))
                sk.answer("k", c["k"], self.k_unit(sc.order))
            else:
                items.append(sk.put("k", c["k"], self.k_unit(sc.order)))
                sk.answer("t_{1/2}", c["half"], rf"\mathrm{{{self.time}}}")
        if sc.coefficient != 1:
            items.append(sk.put("a", sc.coefficient))
        if sc.activation_energy and sc.others:
            items.append(sk.put("E_a", sc.activation_energy, r"\mathrm{kJ/mol}"))
            items.append(sk.put("k", c["k"], self.k_unit(sc.order)) + (f" ($ {sk.n(sc.temperature)}\\,^\\circ\\mathrm{{C}}$)"
                                                                        if sc.temperature is not None else ""))
        for k, q in enumerate(o["tangents"], 1):
            sk.answer(f"v_{k}" if len(o["tangents"]) > 1 else "v", q["rate"], per(unit, self.time, spec))
        if spec.statement:
            items += self.instants()
        sk.data(*items)

    def instants(self) -> List[str]:
        """The times of the tangents to draw, in a statement that does not draw them."""
        ts = [q["t"] for q in self.o["tangents"]]
        return [self.sk.put(f"t_{n}" if len(ts) > 1 else "t", t, rf"\mathrm{{{self.time}}}") for n, t in enumerate(ts, 1)]

    def progress_answers(self, g: Graph, name: str, unit: str) -> None:
        sc, sk, o, spec = self.sc, self.sk, self.o, self.spec
        show = sc.show
        c = o["curves"][0]
        gap = physical(0.09)
        rising = o["final"] is not None and o["final"] > c["initial"]
        if o["final"] is not None and (rising or o["final"] > 0.02 * c["initial"]) and wanted("limit", show.limit):
            with part("limit", "limit_line"):
                g.guide((0, o["final"]), (o["end"], o["final"]))
            with part("limit", "limit_label"):
                sk.place_text([((g.x(0.6 * o["end"]), g.y(o["final"]) + gap), "south"), ((g.x(0.3 * o["end"]), g.y(o["final"]) + gap), "south")],
                              sk.put(f"{name}_{{\\infty}}", o["final"], unit), "\\small")
        if c["half"] is not None and len(o["curves"]) == 1 and wanted("half_life", show.half_life):
            for n in range(1, show.half_lives + 1 if c["k"] is not None else 2):
                if c["k"] is not None:
                    level = c["initial"] / 2 ** n
                    t = c["half"] * n if sc.order == 1 else (c["initial"] - level) / (sc.coefficient * c["k"]) if sc.order == 0 \
                        else (1 / level - 1 / c["initial"]) / (sc.coefficient * c["k"])
                else:
                    level, t = o["half_value"], c["half"]
                if t > o["end"] * 1.0001:
                    break
                p = g.at(t, level)
                with part("half_life", "half_life_guides"):
                    if n < 4:                                # the next ones would cross the names of the times
                        g.guide((0, level), (t, level))
                    g.guide((t, 0), (t, level))
                with part("half_life", "half_life_points"):
                    sk.point(p, 0.055)
                mult = "" if n == 1 else str(n)
                x_name = f"{mult}t_{{1/2}}" if sc.order == 1 or n == 1 else f"t_{{{n}}}"
                text = sk.put(x_name, t, rf"\mathrm{{{self.time}}}") if n == 1 else f"${x_name}$"
                if show.half_lives > 1 or n == 1 and self.short(g):
                    text = f"${x_name}$"                 # the value goes with the results
                spots = [((p[0] + gap, 0.09), "south west"), ((p[0] - gap, 0.09), "south east"), ((p[0] + gap, 0.5), "south west"),
                         ((p[0] - gap, 0.5), "south east"), ((p[0] + gap, 1.0), "south west"), ((p[0] - gap, 1.0), "south east")]
                with part("half_life", "half_life_labels"):
                    sk.later(lambda c=spots, v=text: sk.place_text(c, v, "\\small"))
                apart = g.y(c["initial"] / 2 ** n) - g.y(c["initial"] / 2 ** (n + 1))
                if c["k"] is not None and n < 4 and (n == 1 or apart > physical(0.32)):
                    with part("half_life", "level_labels"):
                        beside = [((p[0] + gap, p[1]), "west")] if current(kind="text").get("label_position") == "right" else []
                        sk.place_text(beside or [((gap, p[1] + 0.6 * gap), "south west"), ((gap, p[1] - 0.6 * gap), "north west"),
                                       ((p[0] + gap, p[1] + 0.6 * gap), "south west")],
                                      f"${name}_0/{2 ** n}$", "\\small")
        for k, q in enumerate(o["tangents"], 1):
            with part("tangents", f"tangent_{k}"):
                self.tangent(g, q, k)

    def short(self, g: Graph) -> bool:
        """Names alone on a small graph whose values are written under it."""
        return bool(self.spec.results) and g.size[0] < 7.0

    def tangent(self, g: Graph, q: Dict[str, float], k: int) -> None:
        """A tangent cut by the axes, with the rate it gives."""
        sk, o = self.sk, self.o
        many = len(o["tangents"]) > 1
        t, y, m = q["t"], q["y"], q["slope"]
        w, h = g.size
        ends = [g.at(x, y + m * (x - t)) for x in (-0.0, 1.5 * o["end"])]
        kx, ky = w / g.xr[1], h / g.yr[1]
        runs = clip_line(ends, (0, 0), (w, h))
        p = g.at(t, y)
        reach = 0.42 * w
        for run in runs:
            a, b = run[0], run[-1]
            u = np.array(b) - np.array(a)
            u = u / max(np.hypot(*u), 1e-9)
            if t > 0:
                da, db = float(np.dot(np.array(p) - a, u)), float(np.dot(np.array(b) - p, u))
                a = tuple(np.array(p) - u * min(da, reach))
                b = tuple(np.array(p) + u * min(db, reach))
            sk.line([a, b], f"{sk.color('third')}, thick")
        with part("contact_points"):
            sk.point(p, 0.06, "third")
        tail = f"_{k}" if many else ""
        spec = self.spec
        text = f"$v{tail}$" if self.short(g) else sk.put(f"v{tail}", q["rate"], per(self.y_unit(), self.time, spec))
        n = np.array([-m * ky, kx])
        n = n / np.hypot(*n) * (1 if n[1] > 0 else -1)
        gap = 0.12
        found = []
        for f in (0.68, 0.25, 0.45, 0.1) if self.short(g) else (0.45, 0.25, 0.65, 0.1):
            for run in runs[:1]:
                a, b = np.array(run[0]), np.array(run[-1])
                c = np.array(p) + (b - np.array(p)) * f if np.hypot(*(b - p)) > 1 else np.array(p)
                for s_ in (1, -1):
                    d = c + s_ * n * gap
                    found.append((tuple(d), ("south" if s_ * n[1] > 0 else "north") + (" west" if s_ * n[0] >= 0 else " east")))
        with part("rate_labels"):
            sk.place_text(found or [((p[0] + 0.2, p[1] + 0.2), "south west")], text, "\\small", options=sk._text_color("third"))

    # -- the order ----------------------------------------------------------------------
    def linear(self) -> LabSketch:
        sc, sk, o, spec = self.sc, self.sk, self.o, self.spec
        n = len(o["rows"])
        across = n if spec.width >= 5.2 * n else 1
        w = (spec.width - 2.3 * across) / across
        h = min((0.75 if n == 1 or across == 1 else 1.05) * w, 8.0)
        ts = o["ts"]
        name = self.y_symbol(sc.species)
        end = e.nice_end(float(ts[-1]))
        for i, r in enumerate(o["rows"]):
            origin = (i % across * (w + 2.3), -(i // across) * (h + (2.2 if n == 1 else 3.4)))
            symbol = {0: name, 1: rf"\ln {name}", 2: rf"1/{name}"}[r["order"]]
            line = lambda t, r=r: r["slope"] * t + r["intercept"]  # noqa: E731
            ys = list(map(float, r["ys"])) + ([line(0.0), line(float(ts[-1]))] if not spec.statement else [])
            low, high = min(ys), max(ys)
            step = nice_step(high - low, 4)
            low = 0.0 if 0 <= low < 0.45 * high else math.floor(low / step - 0.2) * step
            high = 0.0 if high < 0 < -0.45 * low + high else math.ceil(high / step + 0.2) * step
            unit = {0: self.y_unit(), 1: "", 2: {self.spec.molar: r"\mathrm{L/mol}"}.get(self.y_unit(), rf"({self.y_unit()})^{{-1}}")}[r["order"]]
            g = CornerGraph(sk, origin, (w, h), (0.0, end), (low, high), self.time_axis(),
                      f"${symbol}$" + (f" (${unit}$)" if unit and self.numbers else ""), 5 if n > 1 else 8, 5,
                      sc.grid and self.numbers, self.numbers, self.numbers)
            for t, y in zip(ts, r["ys"]):
                p = g.at(float(t), float(y))
                cross(sk, p)
            if spec.statement:
                continue
            a, b = g.at(0.0, line(0.0)), g.at(end, line(end))
            for run in clip_line([a, b], origin, (origin[0] + w, origin[1] + h)):
                with part("fit_line", *([f"line_{i + 1}"] if n > 1 else [])):
                    sk.line(run, f"{sk.color('path')}, thick")
            down = r["slope"] < 0
            rows = [sk.put("R^2", r["R2"], "", 4), sk.put("k", r["k"], self.k_unit(r["order"]))]
            if n > 1:
                rows.insert(0, rf"\textbf{{{sk.t('Order ' + str(r['order']))}}}")
            if n > 1:                      # under its graph
                y = origin[1] - physical(0.6)
                for text in rows:
                    with part("graph_names" if "Ord" in text and "textbf" in text else "fit_labels"):
                        sk.write((origin[0] + w / 2, y), text, "north")
                    y -= label_size(text)[1] + physical(0.1)
                continue
            y = origin[1] + (h - 0.1 if down else 0.15 + sum(label_size(t)[1] + 0.1 for t in rows))
            wide = max(label_size(t)[0] for t in rows)
            for text in rows:
                with part("fit_labels"):
                    sk.write((origin[0] + w - wide if down else origin[0] + w - 0.05, y), text, "north west" if down else "north east")
                y -= label_size(text)[1] + 0.1
            sk.answer(f"{name}_0", r["c0"], self.y_unit())
            sk.answer("t_{1/2}", r["half"], rf"\mathrm{{{self.time}}}")
        return sk

    # -- Arrhenius ----------------------------------------------------------------------
    def arrhenius(self) -> LabSketch:
        sc, sk, o, spec = self.sc, self.sk, self.o, self.spec
        w, h = spec.width - 2.6, min(0.66 * (spec.width - 2.6), 8.0)
        xs = [1e3 * x for x, _ in o["points"]]
        ys = [y for _, y in o["points"]]
        px, py = 0.12 * (xs[-1] - xs[0]), 0.12 * (max(ys) - min(ys))
        g = CornerGraph(sk, (0.0, 0.0), (w, h), (xs[0] - px, xs[-1] + px), (min(ys) - py, max(ys) + py),
                  r"$\dfrac{1}{T}$" + (r" ($10^{-3}\,\mathrm{K^{-1}}$)" if self.numbers else ""), r"$\ln k$", 6, 5,
                  sc.grid and self.numbers, self.numbers, self.numbers)
        for x, y in zip(xs, ys):
            p = g.at(x, y)
            cross(sk, p)
        if not spec.statement:
            def line(x: float) -> float:
                return o["slope"] * x / 1e3 + o["intercept"]

            for run in clip_line([g.at(g.xr[0], line(g.xr[0])), g.at(g.xr[1], line(g.xr[1]))], (0, 0), (w, h)):
                with part("fit_line"):
                    sk.line(run, f"{sk.color('path')}, thick")
            f = o["facts"]
            rows = [sk.put(r"\mathrm{slope}" if spec.language == "en" else r"\mathrm{pente}", o["slope"], r"\mathrm{K}"),
                    sk.put("E_a", f["activation_energy_kJ_per_mol"], r"\mathrm{kJ/mol}")]
            y = h - 0.1
            for text in rows:
                with part("fit_labels"):
                    sk.write((w - 0.05, y), text, "north east")
                y -= label_size(text)[1] + 0.1
            unit = unit_math(sc.rate_unit) if sc.rate_unit else ""
            sk.answer("E_a", f["activation_energy_kJ_per_mol"], r"\mathrm{kJ/mol}")
            sk.answer("A", f["pre_exponential_factor"], unit)
        return sk

    # -- energies of the molecules ------------------------------------------------------
    def boltzmann(self) -> LabSketch:
        sc, sk, spec = self.sc, self.sk, self.spec
        st = spec.statement
        w, h = spec.width - 1.8, min(0.55 * (spec.width - 1.8), 7.5)
        rts = [e.R_GAS * (t + 273.15) / 1e3 for t in sc.temperatures]
        end = max(6.2 * max(rts), 1.18 * (sc.activation_energy or 0.0))
        drawn = not (sc.activation_energy and sc.activation_energy > 9 * max(rts))
        if not drawn:                      # Ea far beyond the curves: the axis is cut to keep the shapes readable
            end = 7.5 * max(rts)
        fs = [e.energies(t) for t in sc.temperatures]
        top = max(float(f(rt / 2)) for f, rt in zip(fs, rts))
        g = Graph(sk, (0.0, 0.0), (w, h), (0.0, end), (0.0, 1.12 * top), f"$E_c$" + (r" ($\mathrm{kJ/mol}$)" if self.numbers and drawn else ""),
                  sk.t("number of molecules"), 7 if drawn else None, None, False, self.numbers and drawn, False)
        ea = [(sc.activation_energy, "E_a", 0), (sc.catalysed_energy, "E_{a,\\mathrm{cat}}", 1)]
        place = {}
        for value, symbol, k in ea:
            if value is None:
                continue
            x = value if drawn else end * (0.74 if k == 0 else 0.74 * value / sc.activation_energy)
            place[symbol] = x
        if place and not st and wanted("areas", sc.shade):
            for symbol, tone in (("E_{a,\\mathrm{cat}}", 1), ("E_a", 0)):
                if symbol not in place:
                    continue
                for k, f in reversed(list(enumerate(fs))):
                    xs = np.linspace(place[symbol], end, 160)
                    pts = [g.at(place[symbol], 0.0)] + [g.at(float(x), float(f(x))) for x in xs] + [g.at(end, 0.0)]
                    color = ("black!28", "black!14") if sk.mono else ("red!25", "orange!22")
                    if k and tone == 0:
                        color = ("black!14", "black!8") if sk.mono else ("blue!18", "orange!22")
                    with part("areas", "catalysed_area" if tone else ""):
                        sk.raw(rf"\fill[{color[tone]}] " + " -- ".join(f"({p[0]:.3f},{p[1]:.3f})" for p in pts) + " -- cycle;")
        names = []
        for k, (t, f) in enumerate(zip(sc.temperatures, fs)):
            xs = np.linspace(0, end, 500)
            own = ("curves", f"curve_{k + 1}" if len(fs) > 1 else "curve")
            with part(*own):
                g.curve(list(zip(xs.tolist(), f(xs).tolist())), sk.series(k))
            text = sk.put("T" if len(fs) == 1 else f"T_{k + 1}", t, r"^\circ\mathrm{C}")
            names.append((sk.series(k), text, *own))
        beside = max((g.x(x) for x in place.values()), default=0.0) + physical(1.5) < w - 1.0 - max(label_size(q[1])[0] for q in names)
        sk.legend(names, (w - 0.1, h - 0.1 if beside else h + physical(0.5) + sum(label_size(q[1])[1] + 0.08 for q in names)), Box(0, 0, w, h))
        marks = {symbol: sk.put(symbol, sc.activation_energy if symbol == "E_a" else sc.catalysed_energy, r"\mathrm{kJ/mol}") for symbol in place}
        ends = sorted(g.x(x) for x in place.values())
        near = len(ends) == 2 and ends[1] - ends[0] < label_size(list(marks.values())[1])[0] / 2      # two names side by side: the left one above
        for symbol, x in place.items():
            p = g.x(x)
            top_ = 0.62 * h if len(place) == 1 or (symbol == "E_a") is not near else 0.62 * h - physical(0.75)
            own = "activation_line" if symbol == "E_a" else "catalysed_line"
            with part("energy_lines", own):
                sk.segment((p, 0), (p, top_), f"{sk.color('help')}, semithick, dashed")
            with part("energy_labels", "activation_label" if symbol == "E_a" else "catalysed_label"):
                sk.place_text([((p, top_ + 0.06), "south")] * (not near) + [((p + 0.05, top_ + 0.06), "south west"), ((p - 0.05, top_ + 0.06), "south east"), ((p - 0.08, top_ - 0.1), "north east"),
                           ((p + 0.08, top_ - 0.1), "north west")],
                          marks[symbol], "\\small")
        if not drawn and place:            # the cut of the axis
            x = 0.5 * (g.x(max(place.values())) + g.x(min(6.4 * max(rts), 0.9 * end)))
            x = g.x(0.66 * end) if len(place) == 1 else x
            for d in (-0.05, 0.05):
                with part("axes", "axis_break"):
                    sk.segment((x + d - 0.05, -0.12), (x + d + 0.05, 0.12), "semithick", register=False)
        if sc.activation_energy and not st and self.numbers:
            for k, t in enumerate(sc.temperatures, 1):
                tail = f"_{k}" if len(fs) > 1 else ""
                sk.answer(f"N{tail}(E > E_a)/N", e.share_above(t, sc.activation_energy), "", 2)
        return sk


@register
class ReactionKineticsTool(BaseTool):
    name = "reaction_kinetics"
    reads_tikz = True
    aliases = ("kinetics", "rate_curve", "chemical_kinetics", "concentration_time", "arrhenius_plot", "maxwell_boltzmann")
    domain = "chemistry"
    layout_strategy = "width"
    layout_clear_labels = True
    layout_width_field = "width"
    summary = ("Chemical kinetics: a concentration against time for orders 0, 1 and 2 or through measured points, half-lives, "
               "the rate from a tangent, other temperatures or concentrations, the straight line that tells the order, "
               "Arrhenius plots and the Maxwell-Boltzmann distribution of energies.")
    spec_model = s.ReactionKineticsSpec

    def to_tikz(self, spec: s.ReactionKineticsSpec) -> str:
        k = Kinetics(spec)
        return getattr(k, spec.scene.type)().done()

    def facts(self, spec: s.ReactionKineticsSpec) -> Dict[str, Any]:
        return e.solve(spec)["facts"]
