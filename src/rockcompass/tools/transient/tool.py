"""The ``transient`` tool: charge, discharge and free oscillations.

Every value comes from :mod:`.engine`; this module only draws.
"""

import math
from typing import Any, Dict, List, Tuple

from ...drafting.scales import text_factor
from ...registry import register
from ...style import part, symbol_name, wanted
from .._physics import Graph, PhysicsTool, Sketch, label_size, signal_graph
from . import engine as e
from . import schema as s

OHM = "\\Omega"
Point = Tuple[float, float]
UNIT = {"u_C": "V", "u_R": "V", "u_L": "V", "i": "A", "q": "C"}
ROLE = {"u_C": "second", "u_R": "third", "u_L": "second", "i": "path", "q": "fourth"}


def role_of(sc: Any, name: str) -> str:
    """The colour of a curve: that of the quantity, or that of the first resistance when several are compared."""
    return "second" if sc.other_resistances else ROLE[name]


def series_of(sk: Sketch, j: int) -> str:
    """The style of the j-th other resistance, the same in every graph."""
    return sk.series((0, 2, 3)[j - 1])


def circuit(sk: Sketch, parts: List[Tuple[str, str]], at: Point, currents: bool = True) -> None:
    """A loop: the source (or a switch) on the left, the others along the top and the right."""
    x, y = at
    W, H = 3.0, 2.5
    a, b, c, d = (x, y + H), (x + W, y + H), (x + W, y), (x, y)
    sides = [(d, a, "left"), (a, b, "above"), (b, c, "left"), (c, d, "below")]
    with part("circuit"):
        for (kind, label), (p, q, side) in zip(parts, sides[:len(parts)]):
            if kind == "battery":
                sk.element(kind, q, p, label, side)               # its + pole on top
            else:
                sk.element(kind, p, q, label, side)
    with part("circuit", "wires"):
        for p, q, _ in sides[len(parts):]:
            sk.stroke(p, q)
    if currents:
        with part("circuit", "current"):
            sk.flow([a, b], "current", 0.12)
            sk.tag((x + 0.12 * W, y + H), "$i$", "above", "current", distance=0.14)


def one_curve(sk: Sketch, origin: Point, size: Tuple[float, float], name: str, f: e.Curve, end: float, blank: bool,
              breaks: List[float], extra: List[float] = ()) -> Tuple[Graph, float, float]:
    """A signal against time, cut where it jumps."""
    ts = [end * k / 600 for k in range(601)]
    for b in breaks:
        ts += [b * (1 - 1e-9), b * (1 + 1e-9)]
    ts = sorted(t for t in ts if t <= end)
    ys = [f(t) for t in ts]
    lo, hi = min(ys + list(extra)), max(ys + list(extra))
    if hi < 1e-9 * abs(lo):
        hi = 0.0
    if lo > -1e-9 * abs(hi):
        lo = 0.0
    if blank:
        g, fx, fy = signal_graph(sk, origin, size, (0.0, end), -1.0 if lo < 0 else 0.0, 1.0, ("t", "s"), (name, ""), 6, 0)
        return g, fx, fy
    g, fx, fy = signal_graph(sk, origin, size, (0.0, end), lo, hi, ("t", "s"), (name, UNIT[name]))
    with part(f"curve_{symbol_name(name)}"):
        g.curve([(t / fx, y / fy) for t, y in zip(ts, ys)], f"{sk.color(role_of(sk.spec.scene, name))}, very thick")
    return g, fx, fy


def layout(spec: Any, shown: bool, count: int) -> Tuple[Point, Tuple[float, float], float, Point]:
    """Origin and size of the first graph, the step to the next one, and the corner of the circuit."""
    beside = shown and spec.width >= 11
    h = 2.6 if count == 1 else 2.2 if count == 2 else 1.7
    if beside:
        return (5.6, 0.0), (spec.width - 7.2, h if count > 1 else 3.4), h + 1.0, (0.9, 0.2 if count == 1 else -0.9)
    return (0.0, 0.0), (spec.width - 2.0, h), h + 1.0, (0.5 * spec.width - 2.5, h + 1.2)


def exponential(spec: s.TransientSpec, o: Dict[str, Any], parts: List[Tuple[str, str]], data: List[str]) -> Sketch:
    """The figure shared by RC and RL circuits."""
    sc = spec.scene
    sk = Sketch(spec)
    st = spec.statement
    names = list(dict.fromkeys(sc.curves))
    shown = wanted("circuit", sc.show.circuit) and sc.view != "graph"
    if sc.other_resistances and (st or sc.view == "circuit") and not spec.symbolic:       # no curves to name them
        sk.given(*[f"$R_{{{j}}} = {quantity_(spec, r, OHM)}$" for j, r in enumerate([o["R"], *sc.other_resistances], 1)])
    if sc.view == "circuit":
        circuit(sk, parts, (0.0, 0.0))
        sk.data(*data)
        return sk
    origin, size, step, corner = layout(spec, shown, len(names))
    if shown:
        circuit(sk, parts, corner)
    breaks = [o["turn"]] if o["turn"] else []
    tau, y = o["tau"], origin[1]
    for k, name in enumerate(names):
        f = o["functions"][name]
        g, fx, fy = one_curve(sk, (origin[0], y), size, name, f, o["end"], st and not sc.show.curve, breaks)
        y -= step
        if st:
            if sc.show.curve and k == 0 and not o["others"] and sc.show.tangent and "tangent" in sc.show.model_fields_set:
                first, last = f(1e-9 * tau), f((o["turn"] or 50 * tau) * (1 - 1e-9))
                top = last if abs(last) > 1e-6 * abs(first) else 0.0
                with part("tangent"):                                       # asked for: the pupils read tau on it
                    sk.segment(g.at(0, first / fy), g.at(tau / fx, top / fy), f"{sk.color('help')}, semithick, dashed", register=False)
            continue
        if k == 0 and sc.points:
            role = sk.color("path" if sk.color(role_of(sc, name)) != sk.color("path") else "second")
            with part("measured_points"):
                for t, value in sc.points:
                    a, b = g.at(t / fx, value / fy)
                    if t <= o["end"] * 1.001:
                        for s_ in (1, -1):
                            sk.segment((a - 0.08, b - 0.08 * s_), (a + 0.08, b + 0.08 * s_), f"{role}, thick", register=False)
        if o["others"]:
            for j, other in enumerate(o["others"], 1):
                with part(f"curve_{symbol_name(name)}", f"curve_{j + 1}"):
                    end = o["end"]
                    g.curve([(end * n / 400 / fx, other["functions"][name](end * n / 400) / fy) for n in range(401)],
                            series_of(sk, j))
            if k == 0:
                row = label_size("$R$")[1] + 0.1
                high = (len(o["others"]) + 1) * row
                left = size[0] - 3.4                                                # the free place at the right
                curves = [f, *(other["functions"][name] for other in o["others"])]
                heights = [g.y(c(o["end"] * n / 60) / fy) - g.origin[1] for c in curves for n in range(61)
                           if size[0] * n / 60 >= left]
                spots = [k / 20 for k in range(int(20 * (size[1] + 1.2))) if k / 20 - high >= 0.1]
                free = [t for t in spots if not any(t - high - 0.12 < h < t + 0.12 for h in heights)]
                with part("legend"):
                    _legend(sk, spec, sc, o, (g.origin[0] + size[0], g.origin[1] + (free or [size[1] + high])[0] - 0.05))
        first = f(1e-9 * tau)
        last = f(o["turn"] * (1 - 1e-9)) if o["turn"] else f(50 * tau) if not sc.duration else f(50 * tau)
        rising = abs(last) > abs(first)
        if o["others"] and name == "i":                                    # each curve has a limit of its own
            limit = 0.0
        elif rising:
            limit = last if not o["turn"] else o["E"] if name == "u_C" else last
            stop = min(o["turn"] or o["end"], o["end"])
            with part("limit"):
                g.guide((0, limit / fy), (stop / fx, limit / fy))
                text = {"u_C": "$E$", "q": "$CE$", "i": "$I$"}.get(name)
                if text:
                    sk.place_text([((g.x(0.985 * stop / fx), g.y(limit / fy) + 0.07), "south east")], text, "\\small")
        else:
            limit = last if abs(last) > 1e-6 * abs(first) else 0.0
        if k == 0 and wanted("tangent", sc.show.tangent) and not o["others"]:
            with part("tangent"):
                top = (tau, limit) if rising else (tau, limit)
                sk.segment(g.at(0, first / fy), g.at(top[0] / fx, top[1] / fy), f"{sk.color('help')}, semithick, dashed",
                           register=False)
        if k == 0 and wanted("marks", sc.show.marks) and not o["others"]:
            with part("marks"):
                v = f(tau)
                sk.point(g.at(tau / fx, v / fy), 0.055)
                g.guide((tau / fx, 0), (tau / fx, max(v, limit) / fy))
                g.guide((0, v / fy), (tau / fx, v / fy))
                sk.place_text([((g.x(tau / fx) + 0.06, g.y(0) + 0.06), "south west")], r"$\tau$", "\\small")
                share = (0.632 if rising else 0.368)
                word = {"u_C": "E", "i": "I", "q": "CE"}.get(name, "")
                if word:
                    p = g.at(tau / fx, v / fy)
                    number = f"{share:.2f}".replace(".", "{,}" if spec.comma else ".")
                    sk.place_text([((p[0] + 0.12, p[1] - 0.05), "north west"), ((p[0] + 0.12, p[1] + 0.08), "south west"),
                                   ((p[0] + 0.5, p[1] - 0.3), "north west")], f"${number}\\,{word}$", "\\small")
    sk.data(*data)
    return sk


def draw_rc(spec: s.TransientSpec) -> Sketch:
    sc: s.RcScene = spec.scene
    o = e.rc(spec)

    def text(symbol: str, x: Any, unit: str) -> str:
        from .._physics import quantity

        return f"${symbol}$" if spec.symbolic or x is None else f"${symbol} = {quantity(x, unit, spec.digits, spec.comma)}$"

    first = ("battery", text("E", sc.emf, "V")) if sc.process != "discharge" else ("switch", "$K$")
    resistor = "$R$" if sc.other_resistances else text("R", sc.resistance, OHM)
    parts = [first, ("resistor", resistor), ("capacitor", text("C", sc.capacitance, "F"))]
    data = [f"$E = {quantity_(spec, sc.emf, 'V')}$"] if sc.emf and sc.process == "discharge" else []
    if sc.time_constant and not (spec.statement and sc.show.curve):                 # else the pupils read it
        data.append(rf"$\tau = {quantity_(spec, sc.time_constant, 's')}$")
    if sc.discharge_resistance:
        data.append(f"$R' = {quantity_(spec, sc.discharge_resistance, OHM)}$")
    if not sc.show.circuit or sc.view == "graph":
        data = [text("E", sc.emf, "V"), "" if sc.other_resistances else text("R", sc.resistance, OHM),
                text("C", sc.capacitance, "F")] + data[-1:]
        data = list(dict.fromkeys(data))
    sk = exponential(spec, o, parts, data)
    if o["computed"]:
        sk.result("C" if o["computed"] == "capacitance" else "R", o["C"] if o["computed"] == "capacitance" else o["R"],
                  "F" if o["computed"] == "capacitance" else OHM)
    for j, other in enumerate([o, *o["others"]] if o["others"] else [], 1):           # what the curves do not share
        sk.result(f"\\tau_{{{j}}}", other["tau"], "s")
    if not sc.time_constant and not o["others"]:
        sk.result("\\tau", o["tau"], "s")
    if sc.discharge_resistance:
        sk.result("\\tau'", o["tau2"], "s")
    if not o["others"]:
        sk.result("I_0", o["E"] / o["R"], "A")
    sk.result("W", 0.5 * o["C"] * o["E"] ** 2, "J")
    return sk


def quantity_(spec: Any, x: float, unit: str) -> str:
    from .._physics import quantity

    return quantity(x, unit, spec.digits, spec.comma)


def draw_rl(spec: s.TransientSpec) -> Sketch:
    sc: s.RlScene = spec.scene
    o = e.rl(spec)

    def text(symbol: str, x: Any, unit: str) -> str:
        return f"${symbol}$" if spec.symbolic or x is None else f"${symbol} = {quantity_(spec, x, unit)}$"

    first = ("battery", text("E", sc.emf, "V")) if sc.process != "off" else ("switch", "$K$")
    coil = "$L, r$" if sc.coil_resistance else text("L", sc.inductance, "H")
    resistor = "$R$" if sc.other_resistances else text("R", sc.resistance, OHM)
    parts = [first, ("resistor", resistor), ("inductor", coil)]
    data = []
    if sc.process == "off" and sc.emf:
        data.append(text("E", sc.emf, "V"))
    if sc.coil_resistance:
        data += [text("L", sc.inductance, "H")] * (sc.inductance is not None) + [text("r", sc.coil_resistance, OHM)]
    if sc.time_constant and not (spec.statement and sc.show.curve):                 # else the pupils read it
        data.append(rf"$\tau = {quantity_(spec, sc.time_constant, 's')}$")
    if not sc.show.circuit or sc.view == "graph":
        data = [text("E", sc.emf, "V"), "" if sc.other_resistances else text("R", sc.resistance, OHM)] + data
        if not sc.coil_resistance and sc.inductance:
            data.append(text("L", sc.inductance, "H"))
    sk = exponential(spec, o, parts, list(dict.fromkeys(data)))
    if o["computed"] == "inductance":
        sk.result("L", o["L"], "H")
    if o["others"]:                                                                    # what the curves do not share
        for j, other in enumerate([o, *o["others"]], 1):
            sk.result(f"\\tau_{{{j}}}", other["tau"], "s")
        for j, other in enumerate([o, *o["others"]], 1):
            sk.result(f"I_{{{j}}}", other["I"], "A")
        return sk
    if not sc.time_constant:
        sk.result("\\tau", o["tau"], "s")
    sk.result("I", o["I"], "A")
    sk.result("W", 0.5 * o["L"] * o["I"] ** 2, "J")
    return sk


def draw_rlc(spec: s.TransientSpec) -> Sketch:
    sc: s.RlcScene = spec.scene
    sk = Sketch(spec)
    st = spec.statement
    o = e.rlc(spec)
    main, end = o["main"], o["end"]
    names = list(dict.fromkeys(sc.curves))
    shown = wanted("circuit", sc.show.circuit) and sc.view != "graph"
    origin, size, step, corner = layout(spec, shown, len(names))
    if sc.view == "circuit":
        names, corner = [], (0.0, 0.0)

    def text(symbol: str, x: Any, unit: str) -> str:
        return f"${symbol}$" if spec.symbolic or x is None else f"${symbol} = {quantity_(spec, x, unit)}$"

    if shown:
        with part("circuit"):
            W, H = 3.0, 2.5
            x, y = corner
            sk.element("capacitor", (x, y + H), (x, y), text("C", sc.capacitance, "F"), "left")
            sk.element("switch", (x, y + H), (x + W, y + H), "$K$", "above")
            sk.element("inductor", (x + W, y + H), (x + W, y), text("L", sc.inductance, "H"), "left")
            if sc.resistance or sc.other_resistances:
                sk.element("resistor", (x + W, y), (x, y), "$R$" if sc.other_resistances else text("R", sc.resistance, OHM), "below")
            else:
                sk.stroke((x + W, y), (x, y))
    y = origin[1]
    for name in names:
        if name == "energies":
            curves = e.energies(o)
            top = 0.5 * o["C"] * o["U"] ** 2
            g, fx, fy = signal_graph(sk, (origin[0], y), size, (0.0, end), 0.0, top, ("t", "s"), ("W", "" if st else "J"),
                                     y_ticks=0 if st else 4)
            if not st:
                for j, (n, f) in enumerate(curves):
                    with part(f"curve_{symbol_name(n)}"):
                        g.curve([(end * k / 600 / fx, f(end * k / 600) / fy) for k in range(601)], sk.series(j, "thick"))
                x = origin[0] + size[0]
                for j, (n, _) in enumerate(curves):
                    with part("legend", f"curve_{symbol_name(n)}"):
                        w, _h = label_size(f"${n}$")
                        yy = y + size[1] + 0.12
                        xx = x - (len(curves) - 1 - j) * 1.35 * text_factor()
                        sk.segment((xx - w - 0.55, yy), (xx - w - 0.08, yy), sk.series(j, "thick"), register=False)
                        sk.write((xx, yy), f"${n}$", "east")
            y -= step
            continue
        f = main["u"] if name == "u_C" else main["i"]
        reach = [o["U"], -o["U"] * (1.0 if main["w"] and not main["a"] else 0.0)] if name == "u_C" else []
        g, fx, fy = one_curve(sk, (origin[0], y), size, name, f, end, st and not sc.show.curve, [], reach)
        if not st and name == "u_C":
            if o["others"]:
                for j, other in enumerate(o["others"], 1):
                    with part(f"curve_{symbol_name(name)}", f"curve_{j + 1}"):
                        g.curve([(end * k / 500 / fx, other["u"](end * k / 500) / fy) for k in range(501)], series_of(sk, j))
                with part("legend"):
                    _legend(sk, spec, sc, o, (origin[0] + size[0], y + size[1] + 0.1))
            elif main["w"]:
                if main["a"] and wanted("envelope", sc.show.envelope):
                    with part("envelope"):
                        amp = o["U"] * math.hypot(1, main["a"] / main["w"])
                        for sign in (1, -1):
                            points = [(end * k / 200, sign * amp * math.exp(-main["a"] * end * k / 200)) for k in range(201)]
                            g.curve([(t / fx, v / fy) for t, v in points], f"{sk.color('help')}, thin, dashed")
                T = 2 * math.pi / main["w"]
                if wanted("period", sc.show.period) and 2 * T <= end * 1.001:
                    with part("period"):
                        t1, t2 = T, 2 * T
                        top = g.y(max(f(t1), f(t2)) / fy) + 0.22
                        for t in (t1, t2):
                            sk.segment((g.x(t / fx), g.y(f(t) / fy)), (g.x(t / fx), top + 0.08), f"{sk.color('help')}, very thin",
                                       register=False)
                        label = "T" if main["a"] else "T_0"
                        name = f"${label}$" if spec.symbolic else f"${label} = {sk.q(T, 's')}$"
                        if label_size(name)[0] > g.x(t2 / fx) - g.x(t1 / fx) - 0.1:       # its value goes with the results
                            name = f"${label}$"
                        sk.measure((g.x(t1 / fx), top), (g.x(t2 / fx), top), name)
        y -= step
    data = [text("U_0", sc.initial_voltage, "V")]
    if not shown:
        data += [text("L", sc.inductance, "H"), text("C", sc.capacitance, "F")]
        if sc.resistance and not sc.other_resistances:
            data.append(text("R", sc.resistance, OHM))
    if sc.other_resistances and (spec.statement or not shown or sc.view == "circuit"):
        sk.given(*[f"$R_{{{j}}} = {quantity_(spec, r, OHM)}$" for j, r in enumerate([sc.resistance, *sc.other_resistances], 1)])
    sk.data(*data)
    sk.result("T_0", o["T0"], "s")
    if main["w"] and main["a"] and not o["others"]:
        sk.result("T", 2 * math.pi / main["w"], "s")
    sk.result("R_c", main["critical"], OHM)
    sk.result("W_0", 0.5 * o["C"] * o["U"] ** 2, "J")
    return sk


def _legend(sk: Sketch, spec: Any, sc: Any, o: Dict[str, Any], at: Point) -> None:
    x, y = at
    styles = [f"{sk.color('second')}, very thick"] + [series_of(sk, j) for j in range(1, len(o["others"]) + 1)]
    for j, (r, style) in enumerate(zip([sc.resistance] + [k["R"] for k in o["others"]], styles)):
        text = f"$R_{{{j + 1}}}$" if spec.symbolic else f"$R_{{{j + 1}}} = {quantity_(spec, r, OHM)}$"
        w, h = label_size(text)
        yy = y - j * (h + 0.1)
        with part(f"curve_{j + 1}"):
            sk.segment((x - w - 0.7, yy), (x - w - 0.1, yy), style, register=False)
            sk.write((x, yy), text, "east")


DRAW = {"rc": draw_rc, "rl": draw_rl, "rlc": draw_rlc}


@register
class TransientTool(PhysicsTool):
    name = "transient"
    reads_tikz = True
    aliases = ("rc_circuit", "rl_circuit", "rlc_circuit", "capacitor_charge", "electrical_oscillations")
    domain = "physics"
    layout_strategy = "width"
    layout_width_field = "width"
    summary = ("Transient regimes: charge and discharge of a capacitor, current in a coil, free oscillations of an RLC "
               "circuit (damped, critical, aperiodic), with time constants, periods and energies computed and the "
               "curves of voltages and currents.")
    spec_model = s.TransientSpec

    def figure(self, spec: s.TransientSpec) -> str:
        return DRAW[spec.scene.type](spec).done()

    def values(self, spec: s.TransientSpec) -> Dict[str, Any]:
        return getattr(e, spec.scene.type)(spec)["facts"]
