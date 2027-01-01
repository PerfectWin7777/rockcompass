"""The ``laplace_force`` tool: forces of a magnetic field on currents.

Every value comes from :mod:`.engine`; this module only draws.
"""

import math
import re
from typing import Any, Dict

import numpy as np

from ...drafting import pt
from ...drafting.drawing import Box
from ...registry import register
from ...style import part, wanted
from .._physics import PhysicsTool, Sketch
from . import engine as e
from . import schema as s

WORDS = {"mercury": "mercure", "pan": "plateau", "core": "noyau", "rail": "rail", "rod": "tige"}


def in_unit(sk: Sketch, symbol: str, value: Any, unit: str) -> str:
    if value is None or sk.spec.symbolic:
        return f"${symbol}$"
    return f"${symbol} = {sk.n(value)}\\,\\mathrm{{{unit}}}$"


def mass_text(sk: Sketch, m: Any, symbol: str = "m") -> str:
    if m is None or sk.spec.symbolic:
        return f"${symbol}$"
    return f"${symbol} = {sk.n(m * 1000)}\\,\\mathrm{{g}}$" if m < 1 else f"${symbol} = {sk.n(m)}\\,\\mathrm{{kg}}$"


def field_text(sk: Sketch, B: Any) -> str:
    return r"$\vec{B}$" if sk.spec.symbolic or B is None else f"$B = {sk.q(B, 'T')}$"


# ============================================================================ rails

def draw_rails(spec: s.LaplaceForceSpec) -> Sketch:
    sc: s.RailsScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.rails(spec)
    st = spec.statement
    upright = sc.orientation == "vertical"
    first = sc.generator_side in ("left", "bottom")
    W, H = (0.62 * spec.width if upright else spec.width) - 1.6, 3.4

    def at(along: float, across: float) -> tuple:
        """A point given by its distance from the generator along the rails, and across them."""
        x = along if first else W - along
        return (-across, x) if upright else (x, across)

    def way(vector: tuple) -> tuple:
        return (-vector[1], vector[0]) if upright else vector

    def names(vector: tuple) -> str:
        """The side of the page a direction points to."""
        return ("right" if vector[0] > 0 else "left") if abs(vector[0]) > abs(vector[1]) else (
            "above" if vector[1] > 0 else "below")

    ahead = way((1, 0) if first else (-1, 0))                # along the rails, away from the generator
    aside = way((0, 1))                                      # across the rails, towards the second one
    # the current in the rod, on the page, and the force: a quarter turn clockwise from it when B comes out
    flow = {"up": (0, 1), "down": (0, -1), "right": (1, 0), "left": (-1, 0)}[r["current_direction"]]
    push = (flow[1], -flow[0]) if sc.direction == "out" else (-flow[1], flow[0])
    out = push[0] * ahead[0] + push[1] * ahead[1] > 0        # the force points away from the generator
    s_rod = {"near": 0.3, "middle": 0.52, "far": 0.74}.get(sc.rod_position, sc.rod_position) * W
    room = (W - 0.55 - s_rod) if out else (s_rod - 1.35)
    travel = max(0.7, min(0.32 * W, room)) * (1 if out else -1)
    a, b = at(1.4, -0.55), at(W, H + 0.55)
    sk.tint(a, b)
    with part("magnetic_field"):
        sk.field(a, b, sc.direction == "out")
    with part("rails"):
        for w in (0.0, H):
            sk.stroke(at(0, w), at(W - 0.2, w), "black", "line width=1.6pt")
    # the generator sends the current round the loop: out of its + end
    m, second = H / 2, flow[0] * aside[0] + flow[1] * aside[1] > 0
    plus, minus = (at(0, m + 0.35), at(0, m - 0.35)) if not second else (at(0, m - 0.35), at(0, m + 0.35))
    if wanted("generator", True, "circuit"):
        with part("circuit", "generator"):
            sk.stroke(at(0, 0), at(0, m - 0.35), "black", "thick")
            sk.stroke(at(0, m + 0.35), at(0, H), "black", "thick")
            text = "" if spec.symbolic or sc.emf is None else f"$E = {sk.q(sc.emf, 'V')}$"
            sk.element("battery", plus, minus, text or "$E$", names((-ahead[0], -ahead[1])))
    # the rod, wider than the rails
    with part("rod"):
        sk.raw(rf"\filldraw[fill={sk.color('metal')}, draw=black, thick] {pt(at(s_rod - 0.1, -0.3))} rectangle "
               rf"{pt(at(s_rod + 0.1, H + 0.3))};")
        sk._register([at(s_rod - 0.1, -0.3), at(s_rod - 0.1, H + 0.3), at(s_rod + 0.1, H + 0.3), at(s_rod + 0.1, -0.3)],
                     closed=True)
    if sc.rod_name:
        ends = re.findall(r"[A-Z]'?", sc.rod_name)
        spots = sorted([(at(s_rod, H + 0.3), at(s_rod, H)), (at(s_rod, -0.3), at(s_rod, 0))], key=lambda q: (-round(q[0][1], 6), q[0][0]))
        for letter, (p, inner) in zip(ends, spots):
            way = "above" if p[1] > inner[1] + 1e-6 else "below" if p[1] < inner[1] - 1e-6 else "right" if p[0] > inner[0] else "left"
            with part("points", letter):
                sk.tag(p, f"${letter}$", way)
    # currents
    with part("current", "current_arrows"):
        near, far = [at(0.3, H), at(s_rod - 0.3, H)], [at(s_rod - 0.3, 0), at(0.3, 0)]
        if second:
            near, far = near[::-1], far[::-1]
        for line in (near, far):
            sk.flow(line, "current", 0.4)
        f0, f1 = (0.12, 0.3) if second else (0.88, 0.7)
        sk.raw(rf"\draw[-{{Stealth[length=2.4mm, width=1.9mm]}}, {sk.color('current')}, very thick] "
               rf"{pt(at(s_rod, f0 * H))} -- {pt(at(s_rod, f1 * H))};")
    p = (near[0][0] + 0.4 * (near[1][0] - near[0][0]), near[0][1] + 0.4 * (near[1][1] - near[0][1]))
    with part("current"):
        sk.tag(p, sk.val("I", sc.current, "A"), names(aside), "current", distance=0.16)
    if not st:
        g = at(s_rod, H / 2)
        c = (g[0] + 0.1 * push[0], g[1] + 0.1 * push[1])
        side = names(aside) if not upright else "right"
        if wanted("force", True, "vectors"):
            sk.vector(c, push, 1.7, r"$\vec{F}$", "force", side=side)
        with part("application_point"):
            sk.point(g, 0.055)
        if sc.friction > 0:
            with part("friction"):
                q = (g[0] - 0.1 * push[0] - 0.7 * aside[0], g[1] - 0.1 * push[1] - 0.7 * aside[1])
                sk.vector(q, (-push[0], -push[1]), 0.9, r"$\vec{f}$", "weight", side="below" if not upright else "left")
        if sc.distance is not None:
            with part("final_position"):
                sk.stroke(at(s_rod + travel, -0.3), at(s_rod + travel, H + 0.3), "help", "semithick", "dashed")
            sk.measure(at(s_rod, -0.8), at(s_rod + travel, -0.8), in_unit(sk, "x", sc.distance, sc.length_unit),
                       "" if not upright else "right")
    text = field_text(sk, sc.field)
    corner = [at(W, -0.55), at(W, H + 0.55), at(1.4, -0.55), at(1.4, H + 0.55)]
    x, y, x_min = max(q[0] for q in corner) - 0.12, max(q[1] for q in corner), min(q[0] for q in corner)
    with part("magnetic_field"):
        sk.place_text([((x, y - 0.45), "south east"), ((x, y - 0.65), "north east"), ((x, y + 0.05), "south east")]
                      if not upright else [((x_min - 0.1, y - 0.5), "east"), ((x_min - 0.1, y - 1.2), "east")],
                      text, "\\small", options=sk._text_color("B"))
    sk.measure(at(W + 0.25, 0), at(W + 0.25, H), in_unit(sk, "L", sc.length, sc.length_unit), names(ahead))
    sk.data(mass_text(sk, sc.mass) if sc.mass is not None else "",
            f"$f = {sk.q(sc.friction, 'N')}$" if sc.friction else "",
            f"$R = {sk.q(sc.resistance, chr(92) + 'Omega')}$" if sc.resistance is not None else "")
    sk.result("I", r["I"] if sc.current is None else None, "A")
    sk.result("F", r["F"], "N")
    sk.result("a", r["a"], "m/s^2")
    sk.result("v", r["v"], "m/s")
    if st and sc.distance is not None:
        sk.given(in_unit(sk, "x", sc.distance, sc.length_unit))
    return sk


# ============================================================================ inclined rails

def draw_inclined_rails(spec: s.LaplaceForceSpec) -> Sketch:
    sc: s.InclinedRailsScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.inclined_rails(spec)
    st = spec.statement
    a = math.radians(sc.angle)
    drawn = max(a, math.radians(12))
    u, n = (math.cos(drawn), math.sin(drawn)), (-math.sin(drawn), math.cos(drawn))
    Lr = 0.62 * spec.width
    foot, head = (0.0, 0.0), (Lr * u[0], Lr * u[1])
    vertical = sc.field_orientation == "vertical"
    # the field, drawn first
    base = n if not vertical else (0.0, 1.0)
    for t in (0.12, 0.3, 0.7, 0.9):
        p = (Lr * t * u[0] - 0.55 * base[0], Lr * t * u[1] - 0.55 * base[1])
        q = (p[0] + 3.0 * base[0], p[1] + 3.0 * base[1])
        with part("field_lines"):
            sk.stroke(p, q, "B", "thin")
            sk.flow([p, q], "B", 0.9, "Stealth[length=1.8mm, width=1.4mm]")
    with part("magnetic_field"):
        sk.tag(q, field_text(sk, sc.field), "right", "B")
    with part("rails"):
        sk.stroke(foot, head, "black", "line width=1.6pt")
    with part("ground_line"):
        sk.stroke(foot, (Lr * u[0] + 0.3, 0), "black", "semithick")
    text = r"$\alpha$" if spec.symbolic else rf"$\alpha = {sk.n(sc.angle)}^\circ$"
    with part("slope"):
        sk.angle(foot, 0, math.degrees(drawn), 1.3, text)
    c = (0.5 * Lr * u[0] + 0.17 * n[0], 0.5 * Lr * u[1] + 0.17 * n[1])
    # F = I z x B: with B up (or along n), z x y = -x: up the slope needs the current going in for a slope to the right
    out = False
    with part("rod"):
        sk.symbol(c, out, "current", 0.17, "thick")
    sk.tag(c, sk.val("I", sc.current, "A"), "above left", "current", distance=0.24)
    if not st:
        P = r.get("P") or 1.0
        k = 1.9 / max(P, r.get("R") or 1.1 * P)
        F = r["F"] if r["F"] is not None else r["k"] * P
        R = r.get("R") or P * math.cos(a) + (F * math.sin(a) if vertical else 0)
        d = (1.0, 0.0) if vertical else u
        sk.vector(c, (0, -1), k * P, r"$\vec{P}$", "weight")
        with part("reaction"):
            sk.vector(c, n, k * R, r"$\vec{R}$", "velocity")
        sk.vector(c, d, max(0.5, k * F), r"$\vec{F}$", "force")
    sk.data(mass_text(sk, sc.mass) if sc.mass is not None else "",
           in_unit(sk, "L", sc.length, sc.length_unit) if sc.length is not None else "")
    units = {"current": ("I", "A"), "field": ("B", "T"), "mass": ("m", "kg"), "length": ("L", "m")}
    if r["computed"]:
        symbol, unit = units[r["computed"]]
        sk.result(symbol, r["values"][r["computed"]], unit)
    sk.result("P", r.get("P"), "N")
    sk.result("F", r.get("F"), "N")
    sk.result("R", r.get("R"), "N")
    sk.given(f"$g = {sk.n(sc.g)}\\,\\mathrm{{N/kg}}$")
    return sk


# ============================================================================ hanging rod

def draw_hanging_rod(spec: s.LaplaceForceSpec) -> Sketch:
    sc: s.HangingRodScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.hanging_rod(spec)
    st = spec.statement
    a = math.radians(min(max(r["angle"], 10.0), 65.0))
    if spec.symbolic:
        a = math.radians(26)
    way, length = r["way"], 4.0
    o, c = (0.0, 0.0), (way * length * math.sin(a), -length * math.cos(a))
    half = 0.3 * spec.width
    up = sc.field_direction == "up"
    for x in np.linspace(-half, half, 7):
        p, q = (x, -length - 1.5), (x, -1.3)
        p, q = (p, q) if up else (q, p)
        with part("field_lines"):
            sk.stroke(p, q, "B", "thin")
            sk.flow([p, q], "B", 0.92, "Stealth[length=1.8mm, width=1.4mm]")
    with part("magnetic_field"):
        sk.tag((half, -1.3), field_text(sk, sc.field), "right", "B")
    with part("support"):
        sk.ground((0.8, 0), (-0.8, 0), -0.12)
    with part("vertical"):
        sk.stroke(o, (0, -length - 0.2), "help", "thin", "dashed")
    if not (st and sc.angle is None):
        with part("threads"):
            sk.stroke(o, c, "black", "thick")
    else:
        c = (0.0, -length)
        with part("threads"):
            sk.stroke(o, c, "black", "thick")
    with part("points", "O"):
        sk.point(o, 0.05)
        sk.tag(o, "$O$", "above", distance=0.2)
    with part("rod"):
        sk.symbol(c, sc.current_direction == "out", "current", 0.18, "thick")
    if c[0]:
        text = r"$\alpha$" if spec.symbolic else rf"$\alpha = {sk.n(r['angle'])}^\circ$"
        sk.angle(o, -90, -90 + way * math.degrees(a), 1.3, text)
    if not st:
        t = math.tan(a)
        P = 1.5 if t <= 1 else 1.5 / t
        F = max(P * t, 0.45)
        sk.vector(c, (0, -1), P, r"$\vec{P}$", "weight")
        sk.vector(c, (way, 0), F, r"$\vec{F}$", "force")
        sk.vector(c, (-way * math.sin(a), math.cos(a)), math.hypot(P, P * t), r"$\vec{T}$", "velocity")
    sk.tag(c, sk.val("I", sc.current, "A"), "below right" if way > 0 else "below left", "current", distance=0.26)
    sk.data(mass_text(sk, sc.mass) if sc.mass is not None else "",
           in_unit(sk, "L", sc.length, sc.length_unit) if sc.length is not None else "")
    units = {"current": ("I", "A"), "field": ("B", "T"), "mass": ("m", "kg"), "length": ("L", "m")}
    if r["computed"] in units:
        symbol, unit = units[r["computed"]]
        sk.result(symbol, r["values"][r["computed"]], unit)
    sk.result("P", r["P"], "N")
    sk.result("F", r["F"], "N")
    sk.given(f"$g = {sk.n(sc.g)}\\,\\mathrm{{N/kg}}$")
    return sk


# ============================================================================ pivoted rod

def draw_pivoted_rod(spec: s.LaplaceForceSpec) -> Sketch:
    sc: s.PivotedRodScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.pivoted_rod(spec)
    st = spec.statement
    k = 5.4 / r["L"]
    L, top, height, way = 5.4, k * r["top"], k * r["height"], r["way"]
    a = math.radians(r["angle"])
    if spec.symbolic:
        a = math.radians(16)
    shown = 0.0 if st else a
    half = 0.27 * spec.width
    lo, hi = (-half, -top - height), (half, -top)
    sk.tint(lo, hi)
    sk.field(lo, hi, sc.direction == "out", 0.75)
    u = (way * math.sin(shown), -math.cos(shown))
    o, foot = (0.0, 0.0), (L * u[0], L * u[1])
    # the mercury bath
    y = -L * math.cos(shown) + 0.18
    x0, x1 = min(-1.0, foot[0] - 0.8), max(1.0, foot[0] + 0.8)
    with part("mercury"):
        sk.raw(rf"\fill[black!25] {pt((x0, y))} rectangle {pt((x1, y - 0.55))};")
        sk.line([(x0, y + 0.25), (x0, y - 0.55), (x1, y - 0.55), (x1, y + 0.25)], "black, thick")
        sk.stroke((x0, y), (x1, y), "black", "thin")
        sk.write((x1 + 0.1, y - 0.25), sk.t("mercury"), "west")
    if shown:
        with part("vertical"):
            sk.stroke(o, (0, -L), "help", "thin", "dashed")
    with part("rod"):
        sk.stroke(o, foot, "black", "line width=2pt")
    with part("points", "O"):
        sk.point(o, 0.09)
        sk.tag(o, "$O$", "left", distance=0.18)
    down = sc.current_direction == "down"
    p, q = (0.06, 0.24) if down else (0.24, 0.06)
    with part("current"):
        sk.raw(rf"\draw[-{{Stealth[length=2.4mm, width=1.9mm]}}, {sk.color('current')}, very thick] "
               rf"{pt((p * L * u[0], p * L * u[1]))} -- {pt((q * L * u[0], q * L * u[1]))};")
        sk.tag((0.15 * L * u[0], 0.15 * L * u[1]), sk.val("I", sc.current, "A"), "right", "current", distance=0.16)
    if shown:
        text = r"$\alpha$" if spec.symbolic else rf"$\alpha = {sk.n(r['angle'])}^\circ$"
        base = 1.9 if top > 2.1 else 0.95 * top + 0.4
        sk.angle(o, -90, -90 + way * math.degrees(shown), base, text)
        depth = (top + height / 2) / math.cos(shown)
        m = (depth * u[0], depth * u[1])
        g = (0.5 * L * u[0], 0.5 * L * u[1])
        normal = (way * math.cos(shown), math.sin(shown))
        with part("points", "M"):
            sk.point(m, 0.06)
        sk.vector(m, normal, 1.4, r"$\vec{F}$", "force")
        sk.tag(m, "$M$", "left" if way > 0 else "right")
        with part("points", "G"):
            sk.point(g, 0.06)
        sk.vector(g, (0, -1), 1.3, r"$\vec{P}$", "weight")
        sk.tag(g, "$G$", "above right" if way > 0 else "above left")
    with part("magnetic_field"):
        sk.write((-half + 0.1, -top - height + 0.08) if way > 0 else (half - 0.1, -top - height + 0.08), field_text(sk, sc.field),
                 "south west" if way > 0 else "south east", "B")
    x = half + 0.35
    sk.measure((x, -top), (x, -top - height), in_unit(sk, "h", sc.band_height, sc.length_unit), "right")
    if sc.band_top or spec.symbolic:
        with part("dimensions", "extension_lines"):
            sk.stroke((0.12, 0), (x + 0.1, 0), "help", "very thin", register=False)
        sk.measure((x, 0), (x, -top), in_unit(sk, "d", sc.band_top, sc.length_unit), "right")
    sk.data(mass_text(sk, sc.mass) if sc.mass is not None else "",
           in_unit(sk, "L", sc.length, sc.length_unit) if sc.length is not None else "")
    sk.result("F", r["F"], "N")
    sk.result("P", r.get("P"), "N")
    sk.result("\\alpha", r["angle"] if r["F"] else None, "deg")
    sk.given(f"$g = {sk.n(sc.g)}\\,\\mathrm{{N/kg}}$")
    return sk


# ============================================================================ Barlow's wheel

def draw_barlow(spec: s.LaplaceForceSpec) -> Sketch:
    sc: s.BarlowScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.barlow_wheel(spec)
    st = spec.statement
    R = 2.5
    half = 0.36 * spec.width
    sk.tint((-half, -R - 0.05), (half, R + 0.45))
    sk.field((-half, -R - 0.05), (half, R + 0.45), sc.direction == "out")
    disc = [(R * math.cos(t), R * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 73)]
    with part("wheel"):
        sk.raw(rf"\filldraw[fill={sk.color('metal')}, draw=black, thick] (0,0) circle ({R});")
    sk._register(disc)
    sk.tints.append((Box(-R, -R, R, R), sk.color("metal")))
    y = -R + 0.14
    with part("mercury"):
        sk.raw(rf"\fill[black!45] {pt((-1.25, y))} rectangle {pt((1.25, y - 0.6))};")
        sk.line([(-1.25, y + 0.22), (-1.25, y - 0.6), (1.25, y - 0.6), (1.25, y + 0.22)], "black, thick")
        sk.write((-1.4, y - 0.45), sk.t("mercury"), "east")
    with part("points", "O"):
        sk.point((0, 0), 0.1)
        sk.tag((0, 0), "$O$", "above left", distance=0.14)
    down = sc.current_direction == "down"
    line = [(0, -0.12), (0, -R)] if down else [(0, -R), (0, -0.12)]
    with part("current"):
        sk.path(line, "current", "thick")
        sk.flow(line, "current", 0.3 if down else 0.7)
        sk.tag((0, -0.33 * R), sk.val("I", sc.current, "A"), "right" if r["way"] < 0 else "left", "current")
    # the outside circuit
    xg = half + 0.9
    with part("circuit"):
        sk.path([(0, 0.0), (0.0, R + 0.95), (xg, R + 0.95), (xg, 0.45)], "black", "semithick")
        sk.path([(1.25, y - 0.45), (xg, y - 0.45), (xg, -0.45)], "black", "semithick")
        plus, minus = ((xg, 0.45), (xg, -0.45)) if down else ((xg, -0.45), (xg, 0.45))
    with part("generator"):
        sk.element("battery", plus, minus, "", "right")
    if not st:
        m = (0.0, -R / 2)
        with part("application_point"):
            sk.point(m, 0.06)
        sk.vector(m, (r["way"], 0), 1.35, r"$\vec{F}$", "force", side="below")
        a0, a1 = (120, 60) if r["way"] < 0 else (60, 120)
        with part("rotation"):
            sk.arc((0, 0), R + 0.22, a0, a1, f"{sk.color('path')}, thick", arrow=True)
    with part("magnetic_field"):
        sk.write((-half + 0.1, R + 0.35), field_text(sk, sc.field), "north west", "B")
    if sc.radius is not None or spec.symbolic:
        a = math.radians(35)
        tip = (R * math.cos(a), R * math.sin(a))
        with part("radius"):
            sk.stroke((0, 0), tip, "help", "semithick", "dashed")
            sk.tag((0.55 * tip[0], 0.55 * tip[1]), in_unit(sk, "R", sc.radius, sc.length_unit), "below right")
    sk.result("F", r["F"], "N")
    sk.result("M", r["M"], "N\\,m")
    sk.result("P", r["P"], "W")
    if sc.speed_rpm is not None:
        sk.given(f"$n = {sk.n(sc.speed_rpm)}\\,\\mathrm{{{'tr' if spec.language == 'fr' else 'rev'}/min}}$")
    return sk


# ============================================================================ coil

def draw_coil(spec: s.LaplaceForceSpec) -> Sketch:
    sc: s.CoilScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.coil(spec)
    st = spec.statement
    radial = sc.radial_field
    half_w = 0.5 * spec.width
    if radial:
        _meter(sk, sc, r, st)
    else:
        theta = math.radians(sc.angle)
        n = (math.cos(theta), math.sin(theta))        # the normal
        t = (-n[1], n[0])                               # the plane of the coil
        reach = 1.9
        for y in np.linspace(-2.7, 2.7, 6):
            with part("field_lines"):
                sk.stroke((-half_w, y), (half_w, y), "B", "thin")
                sk.flow([(-half_w, y), (half_w, y)], "B", 0.95)
        with part("magnetic_field"):
            sk.tag((half_w - 0.35, 2.7), r"$\vec{B}$", "above", "B")
        a, b = (reach * t[0], reach * t[1]), (-reach * t[0], -reach * t[1])
        with part("coil"):
            sk.stroke(a, b, "black", "line width=2pt")
        with part("points", "O"):
            sk.point((0, 0), 0.07)
            sk.tag((0, 0), "$O$", "below left")
        # the normal follows the current by the right hand rule: side a (on t) carries it along n x t = z: out
        with part("conductors"):
            sk.symbol(a, True, "current", 0.19, "thick")
            sk.symbol(b, False, "current", 0.19, "thick")
        with part("normal"):
            sk.vector((0, 0), n, 1.35, r"$\vec{n}$", "black", width="thick")
        text = r"$\theta$" if spec.symbolic else rf"$\theta = {sk.n(sc.angle)}^\circ$"
        if sc.angle > 1:
            with part("axis"):
                sk.stroke((0, 0), (1.9, 0), "help", "thin", "dashed")
            sk.angle((0, 0), 0, sc.angle, 0.75, text)
        if not st:
            for p, way, name in ((a, 1, r"$\vec{F}_1$"), (b, -1, r"$\vec{F}_2$")):
                sk.vector((p[0], p[1] + way * 0.19), (0, way), 1.2, name, "force")     # z x B(x) = +y for the current out
            if sc.angle not in (0.0, 180.0):
                start = math.degrees(math.atan2(t[1], t[0]))
                for base in (start, start + 180):
                    with part("rotation"):
                        sk.arc((0, 0), reach + 0.42, base - 8, base - 32, f"{sk.color('path')}, thick", arrow=True)
        for p, name in ((a, "$P$"), (b, "$Q$")):
            sk.tag(p, name, "left" if p[0] <= 0 else "right", distance=0.26)
    data = []
    if not spec.symbolic:
        if sc.turns > 1:
            data.append(f"$N = {sc.turns}$")
        if sc.current is not None:
            data.append(f"$I = {sk.q(sc.current, 'A')}$")
        if sc.field is not None:
            data.append(f"$B = {sk.q(sc.field, 'T')}$")
        if sc.height is not None and sc.coil_width is not None:
            data.append(f"$S = {sk.n(sc.height)} \\times {sk.n(sc.coil_width)}\\,\\mathrm{{{sc.length_unit}^2}}$")
        if sc.torsion_constant is not None:
            data.append(f"$C = {sk.q(sc.torsion_constant, 'N' + chr(92) + ',m/rad')}$")
    sk.data(*data)
    sk.result("F", r["F"], "N")
    sk.result("M", r["M"], "N\\,m")
    sk.result("\\alpha", r["alpha"], "deg")
    return sk


def _meter(sk: Sketch, sc: s.CoilScene, r: Dict[str, Any], st: bool) -> None:
    """A moving coil meter: curved poles, an iron core, the coil turned by its couple."""
    inner, outer, core = 2.05, 3.5, 1.35
    for way, name, role in ((-1, "N", "north"), (1, "S", "south")):
        arc = [(way * inner * math.cos(math.radians(a)), inner * math.sin(math.radians(a))) for a in range(-52, 53, 4)]
        shape = arc + [(way * outer, arc[-1][1]), (way * outer, arc[0][1])]
        with part("magnet", "north_pole" if role == "north" else "south_pole"):
            sk.raw(rf"\filldraw[fill={sk.color(role)}, draw=black, thin] " + " -- ".join(pt(p) for p in shape) + " -- cycle;")
            sk._register(shape, closed=True)
            sk.put_text((way * 2.85, 0), rf"\textbf{{{name}}}", "center", "\\normalsize", 0.0, "fill=none")
    with part("core"):
        sk.raw(rf"\filldraw[fill={sk.color('core')}, draw=black, thin] (0,0) circle ({core});")
    for a in (-40, -20, 0, 20, 40):
        c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
        for p, q in (((-inner * c, inner * s_), (-core * c, core * s_)), ((core * c, core * s_), (inner * c, inner * s_))):
            with part("field_lines"):
                sk.stroke(p, q, "B", "semithick")
                sk.flow([p, q], "B", 0.6, "Stealth[length=1.6mm, width=1.3mm]")
    alpha = r["alpha"] if r["alpha"] is not None else 25.0
    turn = 0.0 if st else -math.radians(min(alpha, 45.0))
    d = (math.cos(turn), math.sin(turn))
    reach = (inner + core) / 2
    for way, out in ((-1, False), (1, True)):       # B to the right: z x x = +y; the current out at the left goes up
        p = (way * reach * d[0], way * reach * d[1])
        current_out = way < 0
        with part("conductors"):
            sk.symbol(p, current_out, "current", 0.17, "thick")
        if not st:
            normal = (-d[1], d[0]) if current_out else (d[1], -d[0])
            start = (p[0] + 0.17 * normal[0], p[1] + 0.17 * normal[1])
            sk.vector(start, normal, 1.2, rf"$\vec{{F}}_{{{1 if way < 0 else 2}}}$", "force")
    with part("coil"):
        sk.stroke((-(reach - 0.17) * d[0], -(reach - 0.17) * d[1]), ((reach - 0.17) * d[0], (reach - 0.17) * d[1]), "black",
                  "semithick", "dashed", register=False)
    with part("pointer"):
        sk.point((0, 0), 0.07)
    # the pointer and its scale
    base = 90.0
    tip = math.radians(base + math.degrees(turn))
    with part("pointer"):
        sk.stroke((0, 0), (3.1 * math.cos(tip), 3.1 * math.sin(tip)), "black", "thick")
    with part("scale"):
        sk.arc((0, 0), 3.2, 145, 35, "black, semithick")
    for a in range(35, 146, 11):
        c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
        with part("scale"):
            sk.stroke((3.2 * c, 3.2 * s_), (3.33 * c, 3.33 * s_), "black", "thin")
    if not st and alpha > 1:
        with part("rest_position"):
            sk.stroke((0, 0), (0, 3.1), "help", "thin", "dashed")
        text = r"$\alpha$" if sk.spec.symbolic or r["alpha"] is None else rf"$\alpha = {sk.n(alpha)}^\circ$"
        sk.angle((0, 0), 90, base + math.degrees(turn), 2.45, text)


# ============================================================================ Cotton's balance

def draw_balance(spec: s.LaplaceForceSpec) -> Sketch:
    sc: s.BalanceScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.balance(spec)
    st = spec.statement
    total = 0.62 * spec.width
    left = total * sc.arm_field / (sc.arm_field + sc.arm_mass)
    left = min(max(left, 0.25 * total), 0.75 * total)
    right = total - left
    o = (0.0, 0.0)
    a, b = (-left, 0.0), (right, 0.0)
    drop, half = 2.4, 0.75
    lo, hi = (-left - 1.35, -drop - 0.7), (-left + 1.35, -drop + 0.8)
    sk.tint(lo, hi)
    sk.field(lo, hi, sc.direction == "out", 0.65)
    # the knife edge
    with part("knife_edge"):
        sk.polygon([o, (-0.28, -0.6), (0.28, -0.6)], "semithick", fill=sk.color("metal"))
        sk.ground((-0.6, -0.6), (0.6, -0.6))
    with part("beam"):
        sk.stroke(a, b, "black", "line width=2pt")
    with part("points", "O"):
        sk.point(o, 0.07)
        sk.tag(o, "$O$", "above")
    # the conductor: two sides whose forces go through the knife edge, a straight foot
    pts = [(a[0] - half, 0), (a[0] - half, -drop), (a[0] + half, -drop), (a[0] + half, 0)]
    with part("conductor"):
        sk.path(pts, "black", "thick")
        sk.stroke((a[0] - half, 0), a, "black", "line width=2pt")
    way = 1 if r["current_way"] == "right" else -1
    foot = [(a[0] - half, -drop), (a[0] + half, -drop)]
    with part("conductor"):
        sk.path(foot, "current", "line width=1.8pt")
        sk.flow(foot if way > 0 else foot[::-1], "current", 0.3)
    side = pts[:2] if way > 0 else pts[1::-1]
    with part("current"):
        sk.flow(side, "current", 0.4)
    with part("current"):
        sk.tag((a[0] - half, -0.4 * drop), sk.val("I", sc.current, "A"), "left", "current")
    # the pan
    with part("pan"):
        sk.path([b, (b[0], -1.3)], "black", "semithick")
        sk.path([(b[0] - 0.55, -1.9), (b[0], -1.3), (b[0] + 0.55, -1.9)], "black", "semithick")
        sk.stroke((b[0] - 0.7, -1.9), (b[0] + 0.7, -1.9), "black", "very thick")
    with part("mass"):
        sk.raw(rf"\filldraw[fill={sk.color('metal')}, draw=black, semithick] {pt((b[0] - 0.24, -1.88))} rectangle "
               rf"{pt((b[0] + 0.24, -1.45))};")
    with part("mass"):
        sk.tag((b[0] + 0.3, -1.65), mass_text(sk, sc.mass), "right", distance=0.3)
    if not st:
        sk.vector((a[0], -drop), (0, -1), 1.25, r"$\vec{F}$", "force")
        ratio = (r["P"] / r["F"]) if r["F"] else sc.arm_field / sc.arm_mass
        sk.vector((b[0], -1.9), (0, -1), min(max(1.25 * ratio, 0.5), 2.2), r"$\vec{P}$", "weight")
    for x, name in ((a[0], "d_1"), (b[0], "d_2")):
        with part("dimensions", "extension_lines"):
            sk.stroke((x, 0.12), (x, 0.75), "help", "very thin", register=False)
        sk.measure((0, 0.62), (x, 0.62), f"${name}$")
    with part("dimensions", "extension_lines"):
        sk.stroke((0, 0.35), (0, 0.75), "help", "very thin", register=False)
    y = -drop + 0.95                          # between the two sides, above the field
    if sc.length is not None or spec.symbolic:
        sk.measure((a[0] - half, y), (a[0] + half, y), in_unit(sk, "L", sc.length, sc.length_unit))
    with part("magnetic_field"):
        sk.place_text([((hi[0] - 0.08, hi[1] + 0.06), "south east"), ((hi[0] - 0.08, lo[1] - 0.06), "north east"),
                       ((lo[0], lo[1] - 0.06), "north west")], field_text(sk, sc.field), "\\small", options=sk._text_color("B"))
    units = {"current": ("I", "A"), "field": ("B", "T"), "mass": ("m", "kg"), "length": ("L", "m")}
    if r["computed"]:
        symbol, unit = units[r["computed"]]
        sk.result(symbol, r["values"][r["computed"]], unit)
    sk.result("F", r["F"], "N")
    sk.result("P", r["P"], "N")
    sk.given(f"$g = {sk.n(sc.g)}\\,\\mathrm{{N/kg}}$")
    return sk


# ============================================================================ parallel conductors

def draw_conductors(spec: s.LaplaceForceSpec) -> Sketch:
    sc: s.ConductorsScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.parallel_conductors(spec)
    st = spec.statement
    H, d = 5.0, 0.36 * spec.width
    for x, name, value, up in ((0.0, "I_1", sc.current_1, True), (d, "I_2", sc.current_2, sc.same_direction)):
        with part("conductors", f"conductor_{name[-1]}"):
            sk.stroke((x, 0), (x, H), "black", "line width=2pt")
            line = [(x, 0), (x, H)] if up else [(x, H), (x, 0)]
            sk.flow(line, "current", 0.86, "Stealth[length=3mm, width=2.4mm]")
            y = 0.86 * H if up else 0.14 * H
            sk.tag((x, y), sk.val(name, value, "A"), "left" if x == 0 else "right", "current", distance=0.18)
    if not st:
        way = 1 if sc.same_direction else -1
        c = H / 2
        sk.vector((0, c), (way, 0), 1.25, r"$\vec{F}_{2/1}$", "force")
        sk.vector((d, c), (-way, 0), 1.25, r"$\vec{F}_{1/2}$", "force")
        # the field of the first at the second: up x (to the right) = into the page
        for x, out, name in ((d, False, r"$\vec{B}_1$"), (0.0, sc.same_direction, r"$\vec{B}_2$")):
            p = (x, 0.68 * H)
            with part("magnetic_field", name):
                sk.symbol(p, out, "B", 0.15, "semithick")
                sk.tag(p, name, "right" if x else "left", "B", distance=0.22)
    sk.measure((0, -0.35), (d, -0.35), in_unit(sk, "d", sc.distance, sc.length_unit))
    if sc.length is not None:
        sk.measure((-1.9, 0), (-1.9, H), in_unit(sk, "L", sc.length, sc.length_unit))
    sk.result("B_1", r["B1"], "T")
    sk.result("F", r["F"], "N")
    return sk


DRAW = {"rails": draw_rails, "inclined_rails": draw_inclined_rails, "hanging_rod": draw_hanging_rod,
        "pivoted_rod": draw_pivoted_rod, "barlow_wheel": draw_barlow, "coil": draw_coil, "balance": draw_balance,
        "parallel_conductors": draw_conductors}


@register
class LaplaceForceTool(PhysicsTool):
    name = "laplace_force"
    reads_tikz = True
    aliases = ("electromagnetic_force", "force_on_a_current", "barlow_wheel", "cotton_balance", "motor_effect")
    domain = "physics"
    layout_strategy = "width"
    layout_width_field = "width"
    summary = ("The force of a magnetic field on a current: rod on horizontal or inclined rails, hanging and pivoted "
               "rods in equilibrium, Barlow's wheel, couple on a coil, moving coil meter, Cotton's balance, parallel "
               "conductors, with forces, angles and moments computed.")
    spec_model = s.LaplaceForceSpec

    def figure(self, spec: s.LaplaceForceSpec) -> str:
        return DRAW[spec.scene.type](spec).done()

    def values(self, spec: s.LaplaceForceSpec) -> Dict[str, Any]:
        return getattr(e, spec.scene.type)(spec)["facts"]
