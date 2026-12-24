"""The ``ac_circuit`` tool: phasors, signals, resonance, powers and three-phase systems.

Every value comes from :mod:`.engine`; this module only draws.
"""

import cmath
import math
from typing import Any, Dict, List, Tuple

import numpy as np

from ...drafting.scales import text_factor
from ...registry import register
from ...style import part, wanted
from .._physics import Graph, PhysicsTool, Sketch, axis_name, label_size, prefix_for, signal_graph
from . import engine as e
from . import schema as s

WORDS = {"phase": "phase"}
OHM = "\\Omega"
Point = Tuple[float, float]


def rlc_data(sk: Sketch, sc: Any) -> List[str]:
    out = []
    for symbol, value, unit in (("R", sc.resistance, OHM), ("L", sc.inductance, "H"), ("r", sc.coil_resistance or None, OHM),
                                ("C", sc.capacitance, "F")):
        if value is not None:
            out.append(f"${symbol} = {sk.q(value, unit)}$")
    if sc.voltage is not None:
        out.append(f"$U = {sk.q(sc.voltage, 'V')}$")
    if sc.peak_voltage is not None:
        out.append(f"$U_m = {sk.q(sc.peak_voltage, 'V')}$")
    if sc.current is not None:
        out.append(f"$I = {sk.q(sc.current, 'A')}$")
    if getattr(sc, "frequency", None) is not None:
        out.append(f"$f = {sk.q(sc.frequency, 'Hz')}$")
    return out


# ============================================================================ phasors

def draw_phasors(spec: s.AcCircuitSpec) -> Sketch:
    """The vectors put end to end from the origin, the reference (i, or u in parallel) along the x axis."""
    sc: s.PhasorsScene = spec.scene
    sk = Sketch(spec, WORDS)
    o = e.phasors(spec)
    st = spec.statement
    parallel = sc.association == "parallel"
    vectors, (name, total) = o["vectors"], o["total"]
    # end to end
    points: List[complex] = [0j]
    for _, v in vectors:
        points.append(points[-1] + v)
    xs, ys = [p.real for p in points] + [total.real], [p.imag for p in points] + [total.imag]
    wide, high = max(xs) - min(min(xs), 0), max(ys) - min(ys)
    k = min((spec.width - 3.4) / max(wide, 1e-12), 7.5 / max(high, 1e-12), 0.62 * spec.width / max(wide, high, 1e-12))
    at = [(k * p.real, k * p.imag) for p in points]
    # vectors that come back over one another (U_L then U_C) are drawn side by side
    right = max(k * max(xs), 2.0) + 1.3
    with part("reference_axis"):
        sk.arrow((-0.4, 0), (right, 0), f"{sk.color('help')}, semithick", "Stealth[length=2.2mm, width=1.6mm]")
        sk.tag((right, 0), r"$\vec{U}$" if parallel else r"$\vec{I}$", "above", "help", distance=0.12)
    unit = "A" if parallel else "V" if sc.scale == "voltages" else OHM
    roles = {"U_R": "second", "I_R": "second", "R": "second", "U_r": "third", "r": "third", "U_L": "B", "I_L": "B",
             "L\\omega": "B", "U_C": "E", "I_C": "E", "\\dfrac{1}{C\\omega}": "E"}
    if not st:
        shift = 0.0
        for j, (n, v) in enumerate(vectors):
            a, b = at[j], at[j + 1]
            back = j and abs(vectors[j - 1][1].real) < 1e-12 and abs(v.real) < 1e-12 and vectors[j - 1][1].imag * v.imag < 0
            if back:
                shift = 0.14
            a, b = (a[0] + shift, a[1]), (b[0] + shift, b[1])
            arrow = f"\\vec{{{n}}}" if len(n) == 1 else f"\\vec{{{n[0]}}}{n[1:]}" if n[0] in "UI" else n
            text = f"${n if sc.scale == 'impedances' and not parallel else arrow}$"
            length = math.hypot(b[0] - a[0], b[1] - a[1])
            if length > 0.25:
                before = j + 1 < len(vectors) and abs(v.real) < 1e-12 and vectors[j + 1][1].imag * v.imag < 0
                side = "below" if abs(v.imag) < 1e-12 else "left" if before else "right"
                sk.vector(a, (b[0] - a[0], b[1] - a[1]), length, text, roles.get(n, "black"), side=side)
        end = (k * total.real, k * total.imag)
        label = name if sc.scale == "impedances" and not parallel else f"\\vec{{{name}}}"
        sk.vector((0, 0), end, math.hypot(*end), f"${label}$", "path", side="above" if total.imag >= 0 else "below")
        angle = math.degrees(cmath.phase(total))
        if abs(angle) > 2:
            text = r"$\varphi$" if spec.symbolic else rf"$\varphi = {sk.n(abs(angle) if parallel else angle)}^\circ$"
            sk.angle((0, 0), 0, angle, min(1.3, 0.45 * math.hypot(*end)), text)
    with part("points", "O"):
        sk.point((0, 0), 0.05)
        sk.tag((0, 0), "$O$", "below left")
    if not spec.symbolic:
        sk.data(*rlc_data(sk, sc))
        for n, v in vectors:
            plain = n.replace("\\dfrac{1}{C\\omega}", "1/(C\\omega)")
            if n not in ("R", "r"):
                sk.result(plain, abs(v), unit)
        sk.result("Z", o["Z"], OHM)
        sk.result("I" if sc.current is None else "U", o["I"] if sc.current is None else o["U"], "A" if sc.current is None else "V")
        sk.result("\\varphi", math.degrees(o["phi"]), "deg")
    return sk


# ============================================================================ signals

def two_signals(sk: Sketch, origin: Point, size: Tuple[float, float], o: Dict[str, Any], periods: float,
                st: bool) -> Graph:
    """u and i on one time axis, each with its own scale: u on the left, i on the right."""
    T = 1 / o["f"]
    um, im = o["U"] * math.sqrt(2), o["I"] * math.sqrt(2)
    g, fx, fy = signal_graph(sk, origin, size, (0.0, periods * T), -um, um, ("t", "s"), ("u", "V"))
    fi, pi = prefix_for(im, "A")
    ts = np.linspace(0, periods * T, 481)
    with part("curve_u"):
        g.curve([(t / fx, um * math.cos(o["w"] * t + o["phi"]) / fy) for t in ts], sk.series(1))
    ratio = 0.68 * um / fy                       # the current's peak at 68 % of the voltage's
    with part("curve_i"):
        g.curve([(t / fx, ratio * math.cos(o["w"] * t)) for t in ts], sk.series(0))
    # the scale of the current, on the right
    x = origin[0] + size[0] + 1.75 * text_factor()
    if not sk.spec.symbolic:
        with part("current_axis"):
            y0, y1 = g.y(-um / fy), g.y(um / fy)
            role = sk.color("path")
            sk.arrow((x, y0 - 0.1), (x, y1 + 0.45), f"{role}, semithick", "Stealth[length=2.2mm, width=1.6mm]")
            sk.write((x, y1 + 0.5), axis_name(sk, "i", "A", pi), "south", "path")
            from .._physics import nice_step

            step = nice_step(2 * im / fi, 4)
            top = int(im / fi * 1.45 / step)
            for n in range(-top, top + 1):
                v = n * step
                y = g.y(v * fi / im * ratio)
                if y0 - 0.05 <= y <= y1 + 0.1:
                    sk.segment((x - 0.06, y), (x + 0.06, y), f"{role}, thin", register=False)
                    sk.write((x + 0.1, y), f"${sk.n(v)}$", "west", "path", "\\footnotesize")
    else:
        sk.tag(g.at(T / fx, ratio), "$i(t)$", "above right", "path")
        sk.tag(g.at((T - o["phi"] / o["w"]) / fx if o["phi"] > 0 else -o["phi"] / o["w"] / fx, um / fy), "$u(t)$",
               "above", "second")
    if not st and abs(o["phi"]) > 0.03 and wanted("time_shift", True, "dimensions"):
        # between two maxima: u's at -phi/w, i's at 0, one period later
        with part("time_shift"):
            tu, ti = T - o["phi"] / o["w"], T
            y = g.y(1.09 * um / fy)
            with part("dimensions", "extension_lines"):
                for t in (tu, ti):
                    sk.segment((g.x(t / fx), g.y(0)), (g.x(t / fx), y + 0.1), f"{sk.color('help')}, very thin, dashed", register=False)
            a, b = sorted((g.x(tu / fx), g.x(ti / fx)))
            text = r"$\Delta t$" if sk.spec.symbolic else rf"$\Delta t = {sk.q(abs(o['phi']) / o['w'], 's')}$"
            for p, way in ((a, -1), (b, 1)):
                sk.arrow((p + 0.45 * way, y), (p, y), "rc thin", "Stealth[length=1.9mm,width=0.75mm]")
            sk.segment((a, y), (b, y), "rc thin")
            sk.place_text([((b + 0.5, y), "west"), (((a + b) / 2, y + 0.1), "south"), ((a - 0.5, y), "east")], text, "\\small")
    return g


def draw_signals(spec: s.AcCircuitSpec) -> Sketch:
    sc: s.SignalsScene = spec.scene
    sk = Sketch(spec, WORDS)
    o = e.signals(spec)
    size = (spec.width - (2.0 if spec.symbolic else 4.1), 4.2)
    two_signals(sk, (0, 0), size, o, sc.periods, spec.statement)
    if sc.show_power:
        um, im = o["U"] * math.sqrt(2), o["I"] * math.sqrt(2)
        T = 1 / o["f"]
        mean = o["U"] * o["I"] * math.cos(o["phi"])
        values = [um * im * math.cos(o["w"] * t + o["phi"]) * math.cos(o["w"] * t) for t in np.linspace(0, T, 200)]
        g, fx, fy = signal_graph(sk, (0, -3.6), (size[0], 2.5), (0.0, sc.periods * T), min(values), max(values),
                                 ("t", "s"), ("p", "W"))
        if not spec.statement:
            with part("curve_p"):
                g.curve([(t / fx, um * im * math.cos(o["w"] * t + o["phi"]) * math.cos(o["w"] * t) / fy)
                         for t in np.linspace(0, sc.periods * T, 481)], sk.series(2))
            with part("mean_power"):
                g.guide((0, mean / fy), (sc.periods * T / fx, mean / fy))
                sk.tag(g.at(sc.periods * T / fx, mean / fy), "$P$", "right")
    data = rlc_data(sk, sc)
    if sc.phase is not None and not spec.statement:
        data.append(rf"$\varphi = {sk.n(sc.phase)}^\circ$")
    sk.data(*data)
    if sc.phase is None:
        sk.result("Z", o["Z"], OHM)
        sk.result("I", o["I"] if sc.current is None else None, "A")
        sk.result("\\varphi", math.degrees(o["phi"]), "deg")
    sk.result("P", o["U"] * o["I"] * math.cos(o["phi"]), "W")
    return sk


# ============================================================================ resonance

def draw_resonance(spec: s.AcCircuitSpec) -> Sketch:
    sc: s.ResonanceScene = spec.scene
    sk = Sketch(spec, WORDS)
    o = e.resonance(spec)
    st = spec.statement
    lo, hi = o["range"]
    best = max(c["I0"] for c in o["curves"])
    ff, pf = prefix_for(hi, "Hz")
    fi, pi = prefix_for(best, "A")
    show = not spec.symbolic
    several = len(o["curves"]) > 1
    one = "_1" if several else ""                        # the construction is that of the first curve
    g = Graph(sk, (0, 0), (spec.width - 2.4, 5.4), (lo / ff, hi / ff), (0.0, 1.12 * best / fi),
              axis_name(sk, "f", "Hz", pf), axis_name(sk, "I", "A", pi), 6, 5, False, show, show)
    if not st:
        for j, c in enumerate(o["curves"]):
            fs = sorted(set(np.linspace(max(lo, hi * 1e-4), hi, 420)) | set(np.linspace(c["f1"], c["f2"], 60)) | {o["f0"]})
            with part(f"curve_{j + 1}"):
                g.curve([(f / ff, e.current_at(o, c["total"], f) / fi) for f in fs if lo <= f <= hi], sk.series(j))
        main = o["curves"][0]
        top, cut = main["I0"] / fi, main["I0"] / math.sqrt(2) / fi
        if wanted("maximum", sc.show.maximum):
            with part("maximum"):
                g.guide((o["f0"] / ff, 0), (o["f0"] / ff, top))
                sk.place_text([((g.x(o["f0"] / ff), -0.62 * text_factor() if show else -0.12), "north")], "$f_0$", "\\small")
        if wanted("bandwidth", sc.show.bandwidth) and lo < main["f1"] and main["f2"] < hi:
            with part("bandwidth"):
                g.guide((lo / ff, cut), (main["f2"] / ff, cut))
                for f in (main["f1"], main["f2"]):
                    g.guide((f / ff, 0), (f / ff, cut))
                y = g.y(0.5 * cut) if len(o["curves"]) == 1 else g.y(0.12 * cut)
                a, b = g.x(main["f1"] / ff), g.x(main["f2"] / ff)
                if b - a > 0.9:
                    sk.measure((a, y), (b, y), rf"$\Delta f{one}$")
                else:
                    for p, way in ((a, -1), (b, 1)):
                        sk.arrow((p + 0.5 * way, y), (p, y), "rc thin", "Stealth[length=1.9mm,width=0.75mm]")
                    sk.place_text([((b + 0.55, y), "west"), ((a - 0.55, y), "east")], rf"$\Delta f{one}$", "\\small")
                p = g.at(lo / ff, cut)
                sk.place_text([((p[0] + 0.12, p[1] + 0.05), "south west"), ((p[0] + 0.12, p[1] - 0.05), "north west")],
                              (r"$I_{0,1}/\sqrt{2}$" if several else r"$I_0/\sqrt{2}$"), "\\small")
        if several:
            x, y = spec.width - 2.5, 5.5
            for j, c in enumerate(o["curves"]):
                with part("legend", f"curve_{j + 1}"):
                    text = f"$R_{{{j + 1}}} = {sk.q(c['R'], OHM)}$" if show else f"$R_{{{j + 1}}}$"
                    w, h = label_size(text)
                    yy = y - j * (h + 0.12)
                    sk.segment((x - w - 0.75, yy), (x - w - 0.12, yy), sk.series(j), register=False)
                    sk.write((x, yy), text, "east")
    data = rlc_data(sk, sc)
    if several:
        data = [d for d in data if not d.startswith("$R =")]
        if st:                                   # the legend that names them is part of the answer
            data = [f"$R_{{{j}}} = {sk.q(c['R'], OHM)}$" for j, c in enumerate(o["curves"], 1)] + data
    sk.data(*data)
    main = o["curves"][0]
    sk.result("f_0", o["f0"], "Hz")
    if several:                                          # what the curves do not share
        for symbol, key, unit in (("\\Delta f", "band", "Hz"), ("Q", "Q", "")):
            for j, c in enumerate(o["curves"], 1):
                sk.result(f"{symbol}_{{{j}}}", c[key], unit)
        return sk
    sk.result("I_0", main["I0"], "A")
    sk.result("\\Delta f", main["band"], "Hz")
    sk.result("Q", main["Q"], "")
    return sk


# ============================================================================ powers

def draw_power(spec: s.AcCircuitSpec) -> Sketch:
    sc: s.PowerScene = spec.scene
    sk = Sketch(spec, WORDS)
    o = e.power(spec)
    st = spec.statement
    P, Q = o["P"], o["Q"]
    k = min((spec.width - 4.6) / P, 5.5 / max(abs(Q), 1e-9 * P))
    rows = o["rows"]
    end = (k * P, k * Q)
    with part("reference_axis"):
        sk.arrow((-0.3, 0), (end[0] + 1.0, 0), f"{sk.color('help')}, semithick", "Stealth[length=2.2mm, width=1.6mm]")
        sk.tag((end[0] + 1.0, 0), "$P$" if spec.symbolic else "$P$ (W)", "above", "help", distance=0.12)

    def value(symbol: str, x: float, unit: str) -> str:
        return f"${symbol}$" if spec.symbolic else f"${symbol} = {sk.q(x, unit)}$"

    if not st:
        if len(rows) > 1:
            x = y = 0.0
            for j, r in enumerate(rows):
                with part("loads", f"load_{j + 1}"):
                    nx, ny = x + k * r["P"], y + k * r["Q"]
                    sk.path([(x, y), (nx, y), (nx, ny)], "help", "thin", "dashed")
                    sk.path([(x, y), (nx, ny)], ("second", "third", "fourth", "B", "E", "force")[j % 6], "thick")
                    own = sc.loads[j].label
                    m = ((x + nx) / 2, (y + ny) / 2)
                    sk.tag(m, sk.name(own) if own else f"$S_{{{j + 1}}}$", "above left" if not j else "below right" if r["Q"] > 0 else "below",
                           ("second", "third", "fourth", "B", "E", "force")[j % 6])
                    x, y = nx, ny
        sk.vector((0, 0), end, math.hypot(*end), value("S", o["S"], "VA"), "path", side="above" if Q >= 0 else "below")
        with part("P"):
            sk.vector((0, 0), (1, 0), end[0], "", "second")
            way = -1 if Q >= 0 else 1
            sk.place_text([((end[0] * f, 0.12 * way), "north" if way < 0 else "south") for f in (0.5, 0.65, 0.35)],
                          value("P", P, "W"), "\\small", options=sk._text_color("second"))
            if abs(end[1]) > 0.1:
                with part("Q"):
                    sk.vector((end[0], 0), (0, Q), abs(end[1]), "", "B")
                x = end[0] + (0.95 if o["Q2"] is not None else 0.12)
                if o["Q2"] is not None:
                    y2 = k * o["Q2"]
                    with part("corrected_power"):
                        sk.stroke((0, 0), (end[0], y2), "path", "thick", "dashed")
                        sk.tag((0.6 * end[0], 0.6 * y2), "$S'$", "below right", "path")
                    sk.vector((end[0] + 0.18, end[1]), (0, -1), end[1] - y2, "$Q_C$", "E", side="right")
                    with part("corrected_power"):
                        sk.place_text([((end[0] + 0.12, 0.5 * y2), "west")], "$Q'$" if spec.symbolic else
                                      f"$Q' = {sk.q(o['Q2'], 'var')}$", "\\small", options=sk._text_color("B"))
                    sk.place_text([((end[0] + 0.1, end[1]), "south west"), ((end[0], end[1] + 0.12), "south")],
                                  value("Q", Q, "var"), "\\small", options=sk._text_color("B"))
                else:
                    sk.place_text([((x, f * end[1]), "west") for f in (0.5, 0.7, 0.3)], value("Q", Q, "var"), "\\small",
                                  options=sk._text_color("B"))
                angle = math.degrees(o["phi"])
                text = r"$\varphi$" if spec.symbolic else rf"$\varphi = {sk.n(angle)}^\circ$"
                sk.angle((0, 0), 0, angle, min(1.6, 0.3 * end[0]), text)
    data = []
    for j, load in enumerate(sc.loads, 1):
        tail = f"_{{{j}}}" if len(sc.loads) > 1 else ""
        data += [f"${name}{tail} = {sk.q(x, unit)}$" for name, x, unit in (
            ("P", load.power, "W"), ("S", load.apparent_power, "VA"), ("Q", load.reactive_power, "var")) if x is not None]
        if load.power_factor is not None or load.apparent_power is load.reactive_power is None:
            data.append(rf"$\cos\varphi{tail} = {sk.n(load.cos_phi)}$")
    if sc.voltage:
        data.append(f"$U = {sk.q(sc.voltage, 'V')}$")
    if sc.target_power_factor:
        data += [f"$f = {sk.q(sc.frequency, 'Hz')}$", rf"$\cos\varphi' = {sk.n(sc.target_power_factor)}$"]
    if st:
        with part("points", "O"):
            sk.point((0, 0), 0.05)
            sk.tag((0, 0), "$O$", "below left")
    sk.data(*data)
    sk.result("I", o["I"], "A")
    sk.result("Q_C", Q - o["Q2"] if o["Q2"] is not None else None, "var")
    sk.result("C", o["C"], "F")
    sk.result("I'", o["I2"], "A")
    if (len(rows) > 1 or sc.loads and sc.loads[0].power_factor is None) and not spec.symbolic:
        sk.results.append(rf"$\cos\varphi = {sk.n(P / o['S'])}$")
    return sk


# ============================================================================ three-phase

def draw_three_phase(spec: s.AcCircuitSpec) -> Sketch:
    sc: s.ThreePhaseScene = spec.scene
    sk = Sketch(spec, WORDS)
    o = e.three_phase(spec)
    st = spec.statement
    roles = ("path", "second", "third")
    r = 2.7
    if sc.view != "signals":
        tips = []
        for j in range(3):
            a = math.radians(90 - 120 * j)
            u = (math.cos(a), math.sin(a))
            tips.append((r * u[0], r * u[1]))
            with part("phase_voltages", f"V_{j + 1}"):
                sk.vector((0, 0), u, r, "", roles[j])
                m, n = (0.42 * r * u[0], 0.42 * r * u[1]), ((-1, 0), (0.5, 0.87), (-0.5, 0.87))[j]
                sk.place_text([((m[0] + 0.12 * n[0], m[1] + 0.12 * n[1]), ("east", "south west", "south east")[j])],
                              f"$\\vec{{V}}_{{{j + 1}}}$", "\\small", options=sk._text_color(roles[j]))
        if not st:
            # U12 = V1 - V2, from the tip of V2 to the tip of V1
            for j in range(3):
                with part("line_voltages", f"U_{j + 1}{(j + 1) % 3 + 1}"):
                    a, b = tips[(j + 1) % 3], tips[j]
                    sk.vector(a, (b[0] - a[0], b[1] - a[1]), math.hypot(b[0] - a[0], b[1] - a[1]), "", "help", width="thick")
                    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                    n = math.hypot(*m)
                    name = f"$\\vec{{U}}_{{{j + 1}{(j + 1) % 3 + 1}}}$"
                    sk.place_text([((m[0] * (1 + 0.14 / n), m[1] * (1 + 0.14 / n)), ("west", "north", "east")[j])], name, "\\small",
                                  options=sk._text_color("help"))
        with part("points", "O"):
            sk.point((0, 0), 0.05)
        with part("angle_120"):
            sk.arc((0, 0), 0.5, -30, -150, f"{sk.color('help')}, semithick")
            sk.write((0, -0.62), r"$120^\circ$", "north")
    if sc.view != "phasors":
        T = 1 / sc.frequency
        vm = o["V"] * math.sqrt(2)
        beside = sc.view == "both" and spec.width >= 11.5
        if sc.view == "signals":
            origin, size = (0.0, 0.0), (spec.width - 2.2, 4.2)
        elif beside:
            origin, size = (4.4, -1.7), (spec.width - 7.6, 3.4)
        else:
            origin, size = (-0.5 * spec.width + 1.2, -6.6), (spec.width - 2.4, 3.4)
        g, fx, fy = signal_graph(sk, origin, size, (0.0, 1.5 * T), -vm, vm, ("t", "s"), ("v", "V"))
        ts = np.linspace(0, 1.5 * T, 361)
        for j in range(3):
            with part(f"curve_{j + 1}"):
                g.curve([(t / fx, vm * math.sin(2 * math.pi * (t / T - j / 3)) / fy) for t in ts], sk.series(j))
                top = (0.25 + j / 3) * T
                sk.place_text([((g.x(top / fx), g.y(vm / fy) + 0.08), "south")], f"$v_{{{j + 1}}}$", "\\small",
                              options=sk._text_color(roles[j]))
    sk.data(f"$V = {sk.q(sc.phase_voltage, 'V')}$" if sc.phase_voltage else "",
            f"$U = {sk.q(sc.line_voltage, 'V')}$" if sc.line_voltage else "", f"$f = {sk.q(sc.frequency, 'Hz')}$",
            f"$Z = {sk.q(sc.impedance, OHM)}$" if sc.impedance else "",
            rf"$\cos\varphi = {sk.n(sc.power_factor)}$" if sc.impedance and sc.power_factor < 1 else "")
    sk.result("U" if sc.phase_voltage else "V", o["U"] if sc.phase_voltage else o["V"], "V")
    if sc.connection == "delta":
        sk.result("J", o["J"], "A")
    sk.result("I", o["I"], "A")
    sk.result("P", o["P"], "W")
    return sk


DRAW = {"phasors": draw_phasors, "signals": draw_signals, "resonance": draw_resonance, "power": draw_power,
        "three_phase": draw_three_phase}


@register
class AcCircuitTool(PhysicsTool):
    name = "ac_circuit"
    reads_tikz = True
    aliases = ("alternating_current", "phasor_diagram", "fresnel_diagram", "rlc_resonance", "power_triangle",
               "three_phase")
    domain = "physics"
    layout_strategy = "width"
    layout_width_field = "width"
    summary = ("The sinusoidal regime: Fresnel's phasors of RLC circuits, voltage and current against time, resonance "
               "and bandwidth, triangle of powers and power factor correction, balanced three-phase systems, with "
               "impedances, phases, currents and powers computed.")
    spec_model = s.AcCircuitSpec

    def figure(self, spec: s.AcCircuitSpec) -> str:
        return DRAW[spec.scene.type](spec).done()

    def values(self, spec: s.AcCircuitSpec) -> Dict[str, Any]:
        return getattr(e, spec.scene.type)(spec)["facts"]
