"""The ``induction`` tool: emf and currents made by a changing flux.

Every value comes from :mod:`.engine`; this module only draws.
"""

import math
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np

from ...drafting import pt
from ...registry import register
from ...style import part, symbol_name, wanted
from .._physics import Graph, PhysicsTool, Sketch, prefix_for, signal_graph
from . import engine as e
from . import schema as s

WORDS = {"load": "charge", "core": "circuit magnétique", "source": "source", "primary": "primaire",
         "secondary": "secondaire", "entering": "entrée", "leaving": "sortie", "inside": "à l'intérieur"}
Point = Tuple[float, float]


def in_unit(sk: Sketch, symbol: str, value: Any, unit: str) -> str:
    if value is None or sk.spec.symbolic:
        return f"${symbol}$"
    return f"${symbol} = {sk.n(value)}\\,\\mathrm{{{unit}}}$"


def field_text(sk: Sketch, B: Any) -> str:
    return r"$\vec{B}$" if sk.spec.symbolic or B is None else f"$B = {sk.q(B, 'T')}$"


def draw_signal(sk: Sketch, origin: Point, size: Tuple[float, float], points: Sequence[Point], symbol: str, unit: str,
                role: str, blank: bool = False, span: Any = None) -> Graph:
    """A signal in SI units in its own graph; ``blank`` leaves the axes for the student."""
    span = span or (points[0][0], points[-1][0])
    ys = [y for _, y in points]
    if blank:           # nothing on the axes gives the answer away: neither its size nor its sign
        g, fx, fy = signal_graph(sk, origin, size, span, -1.0, 1.0, ("t", "s"), (symbol, ""), y_ticks=0)
    else:
        g, fx, fy = signal_graph(sk, origin, size, span, min(ys), max(ys), ("t", "s"), (symbol, unit))
        with part(f"curve_{symbol_name(symbol)}"):
            g.curve([(t / fx, y / fy) for t, y in points], f"{sk.color(role)}, very thick")
    return g


# ============================================================================ rod on rails

def draw_moving_rod(spec: s.InductionSpec) -> Sketch:
    sc: s.MovingRodScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.moving_rod(spec)
    st = spec.statement
    W, H = spec.width - 1.8, 3.4
    x_rod = 0.56 * W
    a, b = (0.9, -0.55), (W, H + 0.55)
    sk.tint(a, b)
    sk.field(a, b, sc.direction == "out")
    with part("rails"):
        for y in (0.0, H):
            sk.stroke((0, y), (W - 0.2, y), "black", "line width=1.6pt")
    if sc.open_circuit:
        with part("voltmeter"):
            sk.element("meter:V", (0, H), (0, 0))
            if r["e"] is not None and not st:
                sk.tag((0, H / 2), f"$U = {sk.q(r['e'], 'V')}$", "left", distance=0.4)
    else:
        label = f"$R = {sk.q(sc.resistance, chr(92) + 'Omega')}$" if sc.resistance and not spec.symbolic else "$R$"
        sk.element("resistor", (0, H), (0, 0), label, "left")
    with part("rod"):
        sk.raw(rf"\filldraw[fill={sk.color('metal')}, draw=black, thick] {pt((x_rod - 0.1, -0.3))} rectangle "
               rf"{pt((x_rod + 0.1, H + 0.3))};")
        sk._register([(x_rod, -0.3), (x_rod, H + 0.3)])
    with part("motion"):
        if sc.pulling_force is not None and sc.speed is None:
            sk.vector((x_rod + 0.1 * r["way"], 0.5 * H), (r["way"], 0), 1.5, sk.val("F", sc.pulling_force, "N"), "weight",
                      side="above")
        else:
            sk.vector((x_rod + 0.1 * r["way"], 0.5 * H), (r["way"], 0), 1.5, sk.val("v", sc.speed, "m/s"), "velocity",
                      side="above")
    if not st:
        up = r["rod"] > 0
        if not sc.open_circuit:
            for y, way in ((H, -1 if up else 1), (0.0, 1 if up else -1)):
                with part("current", "current_arrows"):
                    line = [(0.2, y), (x_rod - 0.2, y)]
                    sk.flow(line if way > 0 else line[::-1], "current", 0.45)
            with part("current"):
                sk.tag((0.45 * x_rod, H), sk.val("I", r["I"], "A"), "above", "current", distance=0.16)
            f0, f1 = (0.1, 0.27) if up else (0.9, 0.73)
            with part("current", "current_arrows"):
                sk.raw(rf"\draw[-{{Stealth[length=2.4mm, width=1.9mm]}}, {sk.color('current')}, very thick] "
                       rf"{pt((x_rod, f0 * H))} -- {pt((x_rod, f1 * H))};")
            sk.vector((x_rod - 0.1 * r["way"], 0.5 * H), (-r["way"], 0), 1.5, r"$\vec{F}_L$", "force", side="above")
        else:
            for y, sign in ((H, "+" if up else "-"), (0.0, "-" if up else "+")):
                with part("signs"):
                    sk.tag((x_rod, y), f"${sign}$", "above right" if y else "below right",
                           "plus" if sign == "+" else "minus", distance=0.36)
    with part("magnetic_field"):
        sk.write((W - 0.12, H + 0.1), field_text(sk, sc.field), "south east", "B")
    sk.measure((W + 0.25, 0), (W + 0.25, H), in_unit(sk, "L", sc.length, sc.length_unit), "right")
    if sc.mass is not None:
        sk.data(f"$m = {sk.n(sc.mass * 1000)}\\,\\mathrm{{g}}$" if sc.mass < 1
               else f"$m = {sk.n(sc.mass)}\\,\\mathrm{{kg}}$")
    if sc.speed is None:
        sk.result("v", r["v"], "m/s")
    sk.result(r"\left|e\right|", r["e"], "V")
    sk.result("I", r["I"], "A")
    sk.result("F_L", r["F"], "N")
    sk.result("P", r["P"], "W")
    return sk


# ============================================================================ magnet and coil

def draw_magnet_coil(spec: s.InductionSpec) -> Sketch:
    sc: s.MagnetCoilScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.magnet_coil(spec)
    st = spec.statement
    shown = min(max(sc.turns or 7, 3), 8 if spec.width > 10 else 5)
    H, length = 1.9, 0.52 * shown
    m, w = min(2.7, max(1.7, 0.27 * spec.width)), 0.85
    x0 = max(0.5 * spec.width - 0.6, m + 1.15)
    # the tube, its wires in front, the leads
    x1 = x0 + length
    with part("core"):
        sk.raw(rf"\filldraw[fill={sk.color('core')}, draw=black, thin] {pt((x0 - 0.3, -H / 2 + 0.06))} rectangle "
               rf"{pt((x1 + 0.3, H / 2 - 0.06))};")
        sk._register([(x0 - 0.3, -H / 2), (x1 + 0.3, -H / 2), (x1 + 0.3, H / 2), (x0 - 0.3, H / 2)], closed=True)
    lead = -H / 2 - 1.35
    left, right = x0 + 0.13, x0 + length + 0.13
    for i in range(shown):
        x = x0 + i * 0.52 + 0.13
        with part("coil"):
            sk.stroke((x, -H / 2), (x + 0.26, H / 2), "wire", "line width=1.6pt")
        if r["front"] and not st and i % 2 == (shown // 2) % 2:
            line = [(x, -H / 2), (x + 0.26, H / 2)]
            with part("current", "current_arrows"):
                sk.flow(line if r["front"] == "up" else line[::-1], "current", 0.55)
    with part("circuit", "wires"):
        sk.path([(left, -H / 2), (left, lead)], "wire", "line width=1.2pt")
        sk.path([(right, -H / 2 + 0.06), (right, lead)], "wire", "line width=1.2pt")
    with part("circuit", "galvanometer"):
        sk.element("meter:G", (left, lead), (right, lead))
    if r["front"] and not st:
        # the current climbs the front: it enters by the left lead
        line = [(left, lead), (left, -H / 2)] if r["front"] == "up" else [(left, -H / 2), (left, lead)]
        back = [(right, -H / 2), (right, lead)] if r["front"] == "up" else [(right, lead), (right, -H / 2)]
        with part("current", "current_arrows"):
            sk.flow(line, "current", 0.5)
            sk.flow(back, "current", 0.5)
        with part("current"):
            sk.tag((left, (lead - H / 2) / 2), sk.val("i", r["I"], "A") if r["I"] else "$i$", "left", "current",
                   distance=0.16)
    # the magnet
    c = (m / 2, 0.0)
    sk.magnet(c, 0.0 if sc.pole == "N" else 180.0, m, w)
    if sc.motion != "still":
        way = 1 if sc.motion == "towards" else -1
        at = (c[0] - 0.75 * way, w / 2 + 0.35)
        with part("motion"):
            sk.vector(at, (way, 0), 1.5, r"$\vec{v}$", "velocity", side="above")
    if not st and r["face"]:
        other = "S" if r["face"] == "N" else "N"
        for x, name, anchor in ((x0 - 0.42, r["face"], "east"), (x1 + 0.42, other, "west")):
            with part("faces"):
                sk.put_text((x, H / 2 - 0.25), rf"\textbf{{{name}}}", anchor, "\\normalsize", 0.0,
                            sk._text_color("plus" if name == "N" else "minus"))
        # the induced field inside
        way = -1 if r["face"] == "N" else 1
        y = H / 2 + 0.38
        mid = (x0 + x1) / 2
        with part("induced_field"):
            sk.vector((mid - 0.7 * way, y), (way, 0), 1.4, r"$\vec{B}_i$", "B", side="above")
    if sc.turns and not spec.symbolic:
        with part("turns"):
            sk.write(((x0 + x1) / 2 + 0.13, -H / 2 - 0.12), f"$N = {sc.turns}$", "north")
    if sc.flux_change is not None and sc.duration is not None:
        sk.given(rf"$\left|\Delta\varPhi\right| = {sk.q(abs(sc.flux_change), 'Wb')}$",
                 rf"$\Delta t = {sk.q(sc.duration, 's')}$")
        if sc.resistance is not None:
            sk.given(f"$R = {sk.q(sc.resistance, chr(92) + 'Omega')}$")
    sk.result(r"\left|e\right|", r["e"], "V")
    sk.result("I", r["I"], "A")
    return sk


# ============================================================================ a frame that crosses a field region

def draw_moving_loop(spec: s.InductionSpec) -> Sketch:
    sc: s.MovingLoopScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.moving_loop(spec)
    st = spec.statement
    a, b, D = sc.loop_width, sc.loop_height, sc.region
    total = D + 2.6 * a
    k = min((spec.width - 1.2) / total, 3.6 / b)
    a, b, D = k * a, k * b, k * D
    y0, y1 = -0.45, b + 0.45
    sk.tint((0, y0), (D, y1))
    sk.field((0, y0), (D, y1), sc.direction == "out", 0.75)
    with part("field_edges"):
        for x in (0, D):
            sk.stroke((x, y0), (x, y1), "B", "thin", "dashed")
    places: List[Tuple[float, str]] = [(-1.25 * a, "out")] if st else [(-0.5 * a, "entering")]
    if not st:
        if D > 1.3 * a:
            places.append((D - 0.5 * a, "leaving"))
        if D > 2.5 * a:
            places.insert(1, ((D - a) / 2, "inside"))
    for x, where in places:
        with part("loops", f"loop_{where}"):
            sk.raw(rf"\draw[line width=1.3pt, {sk.color('wire')}] {pt((x, 0))} rectangle {pt((x + a, b))};")
            sk._register([(x, 0), (x + a, 0), (x + a, b), (x, b)], closed=True)
        if where in ("entering", "leaving"):
            way = r["entering"] if where == "entering" else ("clockwise" if r["entering"] == "counterclockwise"
                                                             else "counterclockwise")
            loop = [(x, 0), (x + a, 0), (x + a, b), (x, b), (x, 0)]
            loop = loop if way == "counterclockwise" else loop[::-1]
            with part("current", "current_arrows"):
                for p, q in zip(loop, loop[1:]):
                    sk.flow([p, q], "current", 0.3)
            with part("current"):
                sk.tag((x + a / 2, b), "$i$", "above", "current", distance=0.14)
            # the side in the field pulls backwards
            side = x + a if where == "entering" else x
            sk.vector((side, 0.42 * b), (-1, 0), min(1.1, 0.45 * a + 0.3), r"$\vec{F}$", "force", side="below")
        elif where == "inside":
            with part("current"):
                sk.write((x + a / 2, b / 2), "$i = 0$", "center", "current")
    x = places[0][0]
    sk.vector((x + a, 0.75 * b), (1, 0), 1.2, sk.val("v", sc.speed, "m/s") if st else r"$\vec{v}$", "velocity",
              side="above")
    with part("magnetic_field"):
        sk.write((D - 0.1, y1 + 0.08), field_text(sk, sc.field), "south east", "B")
    sk.measure((x, y0 - 0.25), (x + a, y0 - 0.25), in_unit(sk, "a", sc.loop_width, sc.length_unit))
    sk.measure((x - 0.25, 0), (x - 0.25, b), in_unit(sk, "b", sc.loop_height, sc.length_unit), "left")
    y = y0 - 0.25 - (0.75 if x + a > 0 else 0.0)
    sk.measure((0, y), (D, y), in_unit(sk, "D", sc.region, sc.length_unit))
    sk.data(f"$v = {sk.q(sc.speed, 'm/s')}$" if sc.speed and not st else "", f"$N = {sc.turns}$" if sc.turns > 1 else "",
           f"$R = {sk.q(sc.resistance, chr(92) + 'Omega')}$" if sc.resistance else "")
    if sc.graphs:
        box = sk.bounds()
        g_w, g_h = spec.width - 2.2, 1.7
        x_g = (box.x0 + box.x1) / 2 - g_w / 2
        y = box.y0
        curves = [("\\Phi", "Wb", r["flux"], "B"), ("e", "V", r["emf"], "second")]
        if sc.resistance is not None:
            curves.append(("i", "A", [(t, u / sc.resistance) for t, u in r["emf"]], "current"))
        for symbol, unit, points, role in curves:
            y -= g_h + 1.0
            with part("graphs"):
                draw_signal(sk, (x_g, y), (g_w, g_h), points, symbol, unit, role, st)
    sk.result("\\Phi_m", r["peak"], "Wb")
    sk.result(r"\left|e\right|", r["e"], "V")
    sk.result("I", r["I"], "A")
    sk.result("F", r["F"], "N")
    return sk


# ============================================================================ alternator

def _alternator_data(sk: Sketch, sc: s.RotatingCoilScene) -> List[str]:
    spec = sk.spec
    return [f"$N = {sc.turns}$" if sc.turns > 1 else "", f"$B = {sk.q(sc.field, 'T')}$" if sc.field else "",
            f"$S = {sk.n(sc.area)}\\,\\mathrm{{{sc.area_unit[:-1]}^2}}$" if sc.area else "",
            f"$n = {sk.n(sc.speed_rpm)}\\,\\mathrm{{{'tr' if spec.language == 'fr' else 'rev'}/min}}$" if sc.speed_rpm
            else f"$f = {sk.q(sc.frequency, 'Hz')}$" if sc.frequency else "",
            f"$R = {sk.q(sc.resistance, chr(92) + 'Omega')}$" if sc.resistance else ""]


def _alternator_results(sk: Sketch, sc: s.RotatingCoilScene, r: Dict[str, Any]) -> None:
    spec = sk.spec
    if not spec.symbolic:
        sk.result("\\Phi_m", r["flux"], "Wb")
        sk.result("E_m", r["peak"], "V")
        sk.result("E", r["peak"] / math.sqrt(2), "V")
        sk.result("f", r["f"] if sc.speed_rpm else None, "Hz")
        sk.result("I", r["I"], "A")


def _alternator_curves(sk: Sketch, sc: s.RotatingCoilScene, r: Dict[str, Any]) -> Sketch:
    """The flux and the emf alone, on one time axis."""
    w = r["w"]
    ts = np.linspace(0, 2 / r["f"], 401)
    size = (sk.spec.width - 2.0, 2.3)
    draw_signal(sk, (0, 0), size, [(x, r["flux"] * math.cos(w * x + r["phase"])) for x in ts], "\\Phi", "Wb", "B",
                sk.spec.statement)
    draw_signal(sk, (0, -3.3), size, [(x, r["peak"] * math.sin(w * x + r["phase"])) for x in ts], "e", "V", "second",
                sk.spec.statement)
    sk.data(*_alternator_data(sk, sc))
    _alternator_results(sk, sc, r)
    return sk


def draw_rotating_coil(spec: s.InductionSpec) -> Sketch:
    sc: s.RotatingCoilScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.rotating_coil(spec)
    st = spec.statement
    if sc.view == "graph":
        return _alternator_curves(sk, sc, r)
    graphs = sc.graphs and sc.view == "both"
    beside = graphs and spec.width >= 10
    reach = 1.35
    gap = 2.15
    for way, name, role in ((-1, "N", "north"), (1, "S", "south")):
        x0, x1 = sorted((way * gap, way * (gap + 0.85)))
        with part("magnet", f"{role}_pole"):
            sk.raw(rf"\filldraw[fill={sk.color(role)}, draw=black, thin] {pt((x0, -1.6))} rectangle {pt((x1, 1.6))};")
            sk._register([(x0, -1.6), (x1, -1.6), (x1, 1.6), (x0, 1.6)], closed=True)
            sk.put_text(((x0 + x1) / 2, 0), rf"\textbf{{{name}}}", "center", "\\normalsize", 0.0, "fill=none")
    for y in np.linspace(-1.35, 1.35, 5):
        with part("field_lines"):
            sk.stroke((-gap, y), (gap, y), "B", "thin")
            sk.flow([(-gap, y), (gap, y)], "B", 0.93, "Stealth[length=1.8mm, width=1.4mm]")
    with part("magnetic_field"):
        sk.tag((gap - 0.3, 1.35), r"$\vec{B}$", "above", "B")
    a = math.radians(sc.angle)
    n, t = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    p, q = (reach * t[0], reach * t[1]), (-reach * t[0], -reach * t[1])
    with part("coil"):
        sk.stroke(p, q, "black", "line width=2pt")
    # e = N B S w sin(a) > 0 drives the current around n: out at the end t (n x t = z)
    drive = math.sin(a)
    for end, sign in ((p, 1), (q, -1)):
        with part("conductors"):
            if st or abs(drive) < 0.02:
                sk.point(end, 0.09)
            else:
                sk.symbol(end, sign * drive > 0, "current", 0.17, "thick")
    with part("axis"):
        sk.point((0, 0), 0.07)
    with part("normal"):
        sk.vector((0, 0), n, 1.15, r"$\vec{n}$", "black", width="thick")
    if 1 < sc.angle < 359:
        with part("axis"):
            sk.stroke((0, 0), (1.6, 0), "help", "thin", "dashed", register=False)
        sk.angle((0, 0), 0, sc.angle, 0.55, r"$\theta$")
    start = math.degrees(math.atan2(t[1], t[0]))
    with part("rotation"):
        sk.arc((0, 0), reach + 0.38, start + 8, start + 40, f"{sk.color('path')}, thick", arrow=True)
        b = math.radians(start + 24)
        sk.tag(((reach + 0.38) * math.cos(b), (reach + 0.38) * math.sin(b)), r"$\omega$", "above left", "path")
    sk.data(*_alternator_data(sk, sc))
    if graphs:
        box = sk.bounds()
        w, period = r["w"], 1 / r["f"]
        ts = np.linspace(0, 2 * period, 401)
        curves = [("\\Phi", "Wb", [(x, r["flux"] * math.cos(w * x + r["phase"])) for x in ts], "B"),
                  ("e", "V", [(x, r["peak"] * math.sin(w * x + r["phase"])) for x in ts], "second")]
        if beside:
            x_g, g_w, g_h, y = box.x1 + 1.35, spec.width - 7.6, 1.45, 0.3
            step = -(g_h + 0.75)
            g_w = max(g_w, 4.5)
        else:
            g_w, g_h = spec.width - 2.0, 1.8
            x_g, y, step = (box.x0 + box.x1) / 2 - g_w / 2, box.y0 - 2.7, -2.6
        for symbol, unit, points, role in curves:
            with part("graphs"):
                draw_signal(sk, (x_g, y), (g_w, g_h), points, symbol, unit, role, st)
            y += step
    _alternator_results(sk, sc, r)
    return sk


# ============================================================================ signals

def _stack(sk: Sketch, curves: Sequence[Tuple[str, str, Sequence[Point], str, bool]]) -> None:
    """Graphs on one time axis, one under the other, with guides at the corners of the first."""
    spec = sk.spec
    g_w, g_h = spec.width - 2.2, 2.2 if len(curves) == 2 else 1.8
    y, corners = 0.0, []
    for i, (symbol, unit, points, role, blank) in enumerate(curves):
        g = draw_signal(sk, (0, y), (g_w, g_h), points, symbol, unit, role, blank)
        if not i:
            corners = [g.x(t / _scale(points)) for t, _ in points[1:-1]]
        else:
            for x in corners:
                sk.segment((x, y), (x, y + g_h + 0.9), f"{sk.color('help')}, very thin, dashed", register=False)
        y -= g_h + 1.0


def _scale(points: Sequence[Point]) -> float:
    return prefix_for(max(abs(points[0][0]), abs(points[-1][0])), "s")[0]


def draw_changing_field(spec: s.InductionSpec) -> Sketch:
    sc: s.ChangingFieldScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.changing_field(spec)
    st = spec.statement
    flux = sc.quantity == "flux"
    curves = [("\\Phi" if flux else "B", "Wb" if flux else "T", r["given"], "third" if flux else "B", False)]
    if sc.show_flux and not flux:
        curves.append(("\\Phi", "Wb", r["flux"], "third", st))
    curves.append(("e", "V", r["emf"], "second", st))
    if sc.resistance is not None:
        curves.append(("i", "A", [(t, u / sc.resistance) for t, u in r["emf"]], "current", st))
    _stack(sk, curves)
    sk.data(f"$N = {sc.turns}$" if sc.turns > 1 or not flux else "", f"$S = {sk.n(sc.area)}\\,\\mathrm{{{sc.area_unit[:-1]}^2}}$" if not flux else "",
           rf"$\theta = {sk.n(sc.angle)}^\circ$" if sc.angle and not flux else "",
           f"$R = {sk.q(sc.resistance, chr(92) + 'Omega')}$" if sc.resistance else "")
    return sk


def draw_self_induction(spec: s.InductionSpec) -> Sketch:
    sc: s.SelfInductionScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.self_induction(spec)
    _stack(sk, [("i", "A", r["given"], "current", False),
                ("e" if sc.quantity == "emf" else "u", "V", r["curve"], "second", spec.statement)])
    sk.data(f"$L = {sk.q(sc.inductance, 'H')}$",
           f"$r = {sk.q(sc.resistance, chr(92) + 'Omega')}$" if sc.resistance else "")
    return sk


# ============================================================================ transformer

def draw_transformer(spec: s.InductionSpec) -> Sketch:
    sc: s.TransformerScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.transformer(spec)
    st = spec.statement
    W = min(4.6, 0.36 * spec.width)
    H, c = max(3.4, 0.95 * W), min(0.85, 0.2 * W)
    with part("core"):
        sk.raw(rf"\filldraw[even odd rule, fill={sk.color('core')}, draw=black, thick] (0,0) rectangle {pt((W, H))} "
               rf"{pt((c, c))} rectangle {pt((W - c, H - c))};")
    for box in ((0, 0, W, H), (c, c, W - c, H - c)):
        x0, y0, x1, y1 = box
        sk._register([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True)
    ratio = r["ratio"] or 0.5
    big = 8
    n1, n2 = (big, max(3, round(big * ratio))) if ratio <= 1 else (max(3, round(big / ratio)), big)
    margin = max(1.25, 0.5 * (spec.width - W) - 1.7)
    ends = []
    for x, n, way in ((0.0, n1, -1), (W - c, n2, 1)):
        gap = min(0.3, (H - 2 * c - 0.5) / n)
        low = H / 2 - gap * (n - 1) / 2
        for i in range(n):
            y = low + i * gap
            with part("coils", "primary" if way < 0 else "secondary"):
                sk.stroke((x - 0.06, y - 0.05), (x + c + 0.06, y + 0.05), "wire", "line width=1.5pt")
        side = x if way < 0 else x + c
        out = side + way * margin
        for y, corner in ((low - 0.05, 0.75), (low + (n - 1) * gap + 0.05, H - 0.75)):
            with part("wires", "primary_wires" if way < 0 else "secondary_wires"):
                sk.path([(side + way * 0.06, y), (side + way * 0.45, y), (side + way * 0.45, corner), (out, corner)], "wire",
                        "line width=1.2pt")
        ends.append((side, out))
    (s1, x1), (s2, x2) = ends
    with part("generator"):
        sk.element("source", (x1, H - 0.75), (x1, 0.75))
    with part("load"):
        sk.element("resistor", (x2, H - 0.75), (x2, 0.75))

    def known(symbol: str, x: Any, unit: str, given: Any) -> str:
        if x is None or spec.symbolic or (st and given is None):
            return f"${symbol}$"
        return f"${symbol} = {x}$" if not unit else f"${symbol} = {sk.q(x, unit)}$"

    with part("voltages"):
        sk.tag((x1, H / 2), known("U_1", r["U1"], "V", sc.primary_voltage), "left", distance=0.36)
        sk.tag((x2, H / 2), known("U_2", r["U2"], "V", sc.secondary_voltage), "right", distance=0.3)
    with part("turns"):
        sk.write((s1, H + 0.12), known("N_1", r["N1"], "", sc.primary_turns), "south" if W < 3.4 else "south west")
        sk.write((s2, H + 0.12), known("N_2", r["N2"], "", sc.secondary_turns), "south" if W < 3.4 else "south east")
    for (side, out), symbol, x, given, line in (
            ((s1, x1), "I_1", r["I1"], None, [(x1, H - 0.75), (s1 - 0.45, H - 0.75)]),
            ((s2, x2), "I_2", r["I2"], sc.secondary_current, [(s2 + 0.45, H - 0.75), (x2, H - 0.75)])):
        with part("current", "current_arrows"):
            sk.flow(line, "current", 0.5)
        with part("current"):
            sk.tag(((line[0][0] + line[1][0]) / 2, H - 0.75), known(symbol, x, "A", given), "above", "current", distance=0.14)
    # the flux in the core
    m = c / 2
    if not st:
        with part("flux"):
            sk.path([(m + 0.2 * W, H - m), (W - m - 0.2 * W, H - m)], "B", "thick", "dashed")
            sk.flow([(m + 0.2 * W, H - m), (W - m - 0.2 * W, H - m)], "B", 0.97)
            sk.path([(W - m - 0.2 * W, m), (m + 0.2 * W, m)], "B", "thick", "dashed")
            sk.flow([(W - m - 0.2 * W, m), (m + 0.2 * W, m)], "B", 0.97)
            sk.write((W / 2, H - c - 0.08), r"$\Phi$", "north", "B")
    sk.data(f"$R = {sk.q(sc.load, chr(92) + 'Omega')}$" if sc.load else "",
           rf"$\eta = {sk.n(100 * sc.efficiency)}\,\%$" if sc.efficiency < 1 else "",
           rf"$\cos\varphi = {sk.n(sc.power_factor)}$" if sc.power_factor < 1 else "")
    if r["ratio"] and not spec.symbolic and spec.results and not st:
        sk.results.append(f"$N_2/N_1 = {sk.n(r['ratio'])}$")
    sk.result("P_1", r["P1"], "W")
    sk.result("P_2", r["P2"], "W")
    return sk


DRAW = {"moving_rod": draw_moving_rod, "magnet_coil": draw_magnet_coil, "moving_loop": draw_moving_loop,
        "rotating_coil": draw_rotating_coil, "changing_field": draw_changing_field,
        "self_induction": draw_self_induction, "transformer": draw_transformer}


@register
class InductionTool(PhysicsTool):
    name = "induction"
    reads_tikz = True
    aliases = ("electromagnetic_induction", "lenz_law", "alternator", "transformer", "faraday")
    domain = "physics"
    layout_strategy = "width"
    layout_width_field = "width"
    summary = ("Electromagnetic induction: rod on rails, magnet and coil (Lenz's law), frame that crosses a field, "
               "alternator, coil in a changing field, self-induction, transformer, with fluxes, emfs, currents and "
               "forces computed and drawn against time.")
    spec_model = s.InductionSpec

    def figure(self, spec: s.InductionSpec) -> str:
        return DRAW[spec.scene.type](spec).done()

    def values(self, spec: s.InductionSpec) -> Dict[str, Any]:
        return getattr(e, spec.scene.type)(spec)["facts"]
