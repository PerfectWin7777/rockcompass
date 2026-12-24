"""The ``magnetic_field`` tool: the fields of wires, coils and magnets.

Every value comes from :mod:`.engine`; this module only draws.
"""

import math
import re
from typing import Any, Dict, List

import numpy as np

from ...drafting import pt
from ...registry import register
from ...style import current, part, wanted
from ...render.escape import safe_math
from .._physics import Graph, PhysicsTool, Sketch, View, clip_line, unit_vector
from . import engine as e
from . import schema as s

WORDS = {"North": "Nord", "East": "Est", "West": "Ouest", "north face": "face nord", "south face": "face sud",
         "magnetic north": "nord magnétique"}
HEAD = "Stealth[length=2mm, width=1.5mm]"


def line_count(sc: Any) -> int:
    """How many field lines: the ``count`` of the style, else the ``lines`` of the scene."""
    return max(1, min(40, int(current("field_lines").get("count", sc.lines))))


def _name(text: str) -> str:
    return text if "$" in text else f"${text}$"


def _field_vectors(sk: Sketch, v: View, sc: Any, spec: Any, field: Any, parts: Any = None) -> None:
    """The field at the points asked for, with what each source gives."""
    st = spec.statement
    if not sc.points:
        return
    totals = [field.B(*p.at) for p in sc.points]
    pieces = [parts(p.at) if parts else [] for p in sc.points]
    top = max([float(np.hypot(*t)) for t in totals] + [float(np.hypot(*w)) for ws in pieces for w in ws]) or 1.0
    for i, (p, total, ws) in enumerate(zip(sc.points, totals, pieces)):
        at = v(*p.at)
        letter = p.label or f"P_{i + 1}"
        index = "" if "$" in letter else safe_math(letter)
        with part("points", letter):
            sk.point(at, 0.06)
        if not st:
            with part("contributions"):
                if len(ws) > 1:
                    for j, w in enumerate(ws):
                        size = 1.9 * float(np.hypot(*w)) / top
                        if size > 0.15:
                            sk.vector(at, w, size, rf"$\vec{{B}}_{{{j + 1}}}$", "B", width="semithick, densely dashed")
                    with part("parallelogram"):
                        if len(ws) == 2:
                            end = (at[0] + 1.9 * total[0] / top, at[1] + 1.9 * total[1] / top)
                            for w in ws:
                                sk.stroke((at[0] + 1.9 * w[0] / top, at[1] + 1.9 * w[1] / top), end, "help", "thin",
                                          "densely dotted")
            size = 1.9 * float(np.hypot(*total)) / top
            if size > 0.06:
                name = r"$\vec{B}$" if len(sc.points) == 1 else rf"$\vec{{B}}_{{{index}}}$" if index else ""
                sk.vector(at, total, max(size, 0.4), name, "B")
        with part("points", letter):
            sk.tag(at, sk.name(letter), "below left")
        sk.result(f"B_{{{index}}}" if index else "B", float(np.hypot(*total)), "T")


# ============================================================================ wires

def draw_wires(spec: s.MagneticFieldSpec) -> Sketch:
    sc: s.WiresScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.wires(spec)
    field = r["field"]
    st = spec.statement
    (x0, x1), (y0, y1) = box = e.wires_box(sc)
    k = min(spec.width / (x1 - x0), 0.85 * spec.width / (y1 - y0))
    v = View(k, (-k * x0, -k * y0))
    a, b = v(x0, y0), v(x1, y1)
    if wanted("field_lines", sc.show.field_lines) and not st:
        for line in e.wire_lines(field, box, line_count(sc)):
            points = v.all(line)
            closed = math.dist(points[0], points[-1]) < 0.02
            with part("field_lines"):
                sk.path(points, "B", "semithick")
            size = max(p[0] for p in points) - min(p[0] for p in points)
            if size > 0.9:
                for f in ((0.12, 0.62) if closed and size > 2.4 else (0.45,)):
                    with part("field_lines"):
                        sk.flow(points, "B", f, HEAD)
        with part("frame"):
            sk.line([a, (b[0], a[1]), b, (a[0], b[1])], f"{sk.color('help')}, very thin", closed=True, register=False)
        sk.reserve(a, b)
    for i, w in enumerate(sc.wires):
        with part("wires", f"wire_{i + 1}"):
            sk.symbol(v(*w.at), w.direction == "out", "current", 0.17, "thick")
    if wanted("force", sc.show.forces, "vectors") and len(sc.wires) > 1 and not st:
        forces = []
        for i in range(len(sc.wires)):
            b_ = field.B(*sc.wires[i].at, skip=i)
            forces.append(field.i[i] * np.array([-b_[1], b_[0]]))       # z x B, per metre
        top = max(float(np.hypot(*f)) for f in forces) or 1.0
        for i, f in enumerate(forces):
            size = float(np.hypot(*f)) / top
            if size > 0.02:
                u = unit_vector(*f)
                c = v(*sc.wires[i].at)
                sk.vector((c[0] + 0.17 * u[0], c[1] + 0.17 * u[1]), u, max(0.45, 1.2 * size),
                          rf"$\vec{{F}}_{{{i + 1}}}$", "force")
                sk.result(f"F_{{{i + 1}}}/L", float(np.hypot(*f)), "N/m")
    _field_vectors(sk, v, sc, spec, field,
                   (lambda at: [field.one(j, *at) for j in range(len(sc.wires))]) if sc.show.contributions else None)
    if st and len(sc.wires) > 1:
        for p, q in zip(sc.wires, sc.wires[1:]):
            with part("distances"):
                sk.join(v(*p.at), v(*q.at), 0.17)
            m = v((p.at[0] + q.at[0]) / 2, (p.at[1] + q.at[1]) / 2)
            text = "$d$" if spec.symbolic else f"${sk.n(math.dist(p.at, q.at))}\\,\\mathrm{{{sc.length_unit}}}$"
            with part("distances"):
                sk.tag(m, text, "above")
    busy = sc.show.field_lines and not st                 # short names among the lines, values above
    data = []
    for j, (w, name) in enumerate(zip(sc.wires, r["names"]), 1):
        text = sk.name(name)
        if w.current is not None and sc.show.currents and not spec.symbolic and "$" not in name:
            data.append(f"{text[:-1]} = {sk.q(w.current, 'A')}$")
            text = text if busy else data[-1]
        with part("wire_names", f"wire_{j}"):
            sk.tag(v(*w.at), text, "above", "current", distance=0.24)
    if busy:
        sk.data(*data)
        if len(sc.wires) == 2 and sc.show.currents and not spec.symbolic:
            sk.given(f"$d = {sk.n(math.dist(sc.wires[0].at, sc.wires[1].at))}\\,\\mathrm{{{sc.length_unit}}}$")
    return sk


# ============================================================================ coils

def draw_coils(spec: s.MagneticFieldSpec) -> Sketch:
    sc: s.CoilsScene = spec.scene
    if sc.view == "graph":
        return draw_axis_graph(spec)
    sk = Sketch(spec, WORDS)
    r = e.coils(spec)
    field = r["field"]
    st, show = spec.statement, sc.show
    lo = min(c.position - c.length / 2 for c in sc.coils)
    hi = max(c.position + c.length / 2 for c in sc.coils)
    big = max(c.radius for c in sc.coils)
    pad = max(1.9 * big, 0.28 * (hi - lo))
    x0, x1 = lo - pad, hi + pad
    if sc.points:
        x0, x1 = min([x0] + [p.at[0] - 0.4 * big for p in sc.points]), max([x1] + [p.at[0] + 0.4 * big for p in sc.points])
    top = max([2.1 * big, big + 0.3 * (hi - lo)] + [abs(p.at[1]) + 0.4 * big for p in sc.points])
    k = spec.width / (x1 - x0)
    if 2 * top * k > 0.75 * spec.width:
        k = 0.75 * spec.width / (2 * top)
    v = View(k, (-k * x0, 0.0))
    box = ((x0, x1), (-top, top))
    a, b = v(x0, -top), v(x1, top)
    rightwards = field.B(sc.coils[0].position, 0)[0] > 0
    if sc.core_permeability:
        c = sc.coils[0]
        half = max(c.length / 2, 0.15 * c.radius)
        p, q = v(c.position - 1.06 * half, -0.86 * c.radius), v(c.position + 1.06 * half, 0.86 * c.radius)
        with part("core"):
            sk.raw(rf"\filldraw[fill={sk.color('core')}, draw=black, thin] {pt(p)} rectangle {pt(q)};")
    if wanted("field_lines", show.field_lines) and not st:
        long = sc.coils[0].length > 0
        # inside a solenoid the lines are a third of a centimetre apart at least, and their arrows are drawn outside
        lines = line_count(sc)
        count = min(lines, max(2, int(sc.coils[0].radius * k / 0.32))) if long else lines
        for line in e.coil_lines(field, sc, box, count):
            with part("field_lines"):
                for sign in (1, -1):
                    points = [v(p[0], sign * p[1]) for p in line]
                    for run in clip_line(points, a, b):
                        sk.path(run, "B", "semithick")
                        length = sum(math.dist(p, q) for p, q in zip(run, run[1:]))
                        if long and length > 1.2:
                            n = len(run) - 1
                            spots = [f / 20 for f in range(2, 19) if _outside(run[int(f / 20 * n)], sc, k, v)]
                            if spots:
                                for f in {spots[len(spots) // 5], spots[-1 - len(spots) // 5]} if length > 5 else {spots[len(spots) // 2]}:
                                    q = int(f * n)
                                    sk.flow(run[max(q - 3, 0):q + 4], "B", 0.5, HEAD)
                        elif length > 1.2:
                            # an arrow outside, and one in the middle of the coil
                            sk.flow(run, "B", 0.5 if length < 5 else 0.22, HEAD)
                            if length > 5:
                                sk.flow(run, "B", 0.72, HEAD)
        axis = [v(x0, 0), v(x1, 0)] if rightwards else [v(x1, 0), v(x0, 0)]
        same = len({c.top_current for c in sc.coils}) == 1
        if same:
            with part("field_lines", "axis_line"):
                sk.path(axis, "B", "semithick")
                sk.flow(axis, "B", 0.08, HEAD)
                sk.flow(axis, "B", 0.94, HEAD)
        with part("frame"):
            sk.line([a, (b[0], a[1]), b, (a[0], b[1])], f"{sk.color('help')}, very thin", closed=True, register=False)
        sk.reserve(a, b)
    else:
        with part("axis"):
            sk.stroke(v(x0, 0), v(x1, 0), "help", "thin", "dash dot")
            sk.tag(v(x1, 0), "$x$", "above left")
    for j, c in enumerate(sc.coils, 1):
        shown = 1 if c.length == 0 else min(c.turns, max(4, int(c.length * k / 0.34)), 26)
        size = min(0.13, 0.42 * c.length * k / max(shown, 1)) if c.length else 0.14
        with part("coils", f"coil_{j}"):
            for y, out in ((c.radius, c.top_current == "out"), (-c.radius, c.top_current != "out")):
                for i in range(shown):
                    x = c.position + (0 if c.length == 0 else ((i + 0.5) / shown - 0.5) * c.length)
                    sk.symbol(v(x, y), out, "current", size, "semithick")
        if wanted("faces", show.faces) and not st and len(sc.coils) == 1:
            right_n = c.top_current == "out"
            half = c.length / 2 * k + (0.32 if c.length else 0.42)
            p = v(c.position, 0)
            y = (0.55 if c.length else 0.62) * c.radius * k
            with part("faces"):
                for way in (1, -1):
                    n = (way > 0) == right_n
                    sk.place_text([((p[0] + way * (half + dx), y * f), "center") for dx in (0.0, 0.15) for f in (1, 0.8, 0.6, 1.25)],
                                  rf"\textbf{{{'N' if n else 'S'}}}", "\\small",
                                  options=sk._text_color("plus" if n else "minus"))
    if wanted("axis_field", show.axis_field) and not st and not sc.points:
        c = sc.coils[0]
        middle = c.position if len(sc.coils) == 1 else sum(c.position for c in sc.coils) / len(sc.coils)
        b_ = field.B(middle, 0)[0]
        if abs(b_) > 0:
            with part("axis_field"):
                sk.vector(v(middle, 0), (math.copysign(1, b_), 0), min(1.3, 0.4 * (hi - lo) * k + 0.8), r"$\vec{B}$", "B",
                          centered=True, width="line width=1.6pt")
            if len(sc.coils) > 1:
                sk.result("B", abs(b_), "T")
            elif sc.field is None and c.current is not None:
                sk.result("B", sc.per_ampere_turn(sc.used) * c.turns * c.current, "T")
    if len(sc.coils) == 1:
        c = sc.coils[0]
        mu = r"\mu_0 \mu_r" if sc.core_permeability else r"\mu_0"
        size = {"flat": "2 R", "long": "L", "exact": r"\sqrt{L^2 + 4 R^2}"}[sc.used]
        below = f"({size})" if sc.used == "flat" else size
        sk.explain("B", f"{mu} {'' if c.turns == 1 else 'N '}I / {below}")
        product = "2 R B" if sc.used == "flat" else f"B {size}"
        sk.explain("N", f"{product} / ({mu} I)")
        sk.explain("I", f"{product} / ({mu} N)" if c.turns != 1 else f"{product} / {mu}")
    _field_vectors(sk, v, sc, spec, field)
    if wanted("dimensions", show.dimensions):
        for i, c in enumerate(sc.coils):
            half = c.length / 2 * k
            p = v(c.position, 0)
            y = (min(-top, 0) * k - 0.35) if not st else -c.radius * k - 0.45
            unit = sc.length_unit

            def text(symbol: str, value: float) -> str:
                return f"${symbol}$" if spec.symbolic else f"${symbol} = {sk.n(value)}\\,\\mathrm{{{unit}}}$"

            if c.length > 0:
                sk.measure((p[0] - half, y), (p[0] + half, y), text("L", c.length))
            elif len(sc.coils) == 1:
                sk.measure((p[0], 0), (p[0], -c.radius * k + 0.14), "$R$", "right")
        data = []
        c = sc.coils[0]
        if not spec.symbolic:
            columns = (("N", [str(c.turns) if len(sc.coils) > 1 or c.turns > 1 else None for c in sc.coils]),
                       ("I", [sk.q(c.current, "A") if c.current is not None else None for c in sc.coils]),
                       ("R", [f"{sk.n(c.radius)}\\,\\mathrm{{{sc.length_unit}}}" for c in sc.coils]))
            for symbol, values in columns:                      # one value when the coils are alike
                same = len(set(values)) == 1
                data += [f"${symbol}{'' if same else f'_{j}'} = {value}$" for j, value in
                         enumerate(values[:1] if same else values, 1) if value and value != "1"]
            if sc.core_permeability:
                data.append(f"$\\mu_r = {sk.n(sc.core_permeability)}$")
        if data:
            y = (top * k + 0.12) if not st else c.radius * k + 0.35
            with part("data"):
                sk.write((v((x0 + x1) / 2, 0)[0], y), "\\quad ".join(data), "south")
        if len(sc.coils) == 2:
            p, q = (v(c.position, 0)[0] for c in sorted(sc.coils, key=lambda c: c.position))
            y = -top * k - 0.35 if not st else -big * k - 0.45
            d = abs(sc.coils[0].position - sc.coils[1].position)
            if not any(c.length for c in sc.coils):
                sk.measure((p, y), (q, y), "$d$" if spec.symbolic else f"$d = {sk.n(d)}\\,\\mathrm{{{sc.length_unit}}}$")
    if show.graph and not st or sc.view == "both":
        _axis_graph(sk, sc, field, (x0, x1), (0.0, sk.bounds().y0 - 0.9 - 2.4), (k * (x1 - x0), 2.4))
    return sk


def _axis_graph(sk: Sketch, sc: s.CoilsScene, field: Any, span: tuple, origin: tuple, size: tuple) -> None:
    """The curve of B along the axis."""
    show = not sk.spec.symbolic
    xs = np.linspace(*span, 241)
    values = [float(field.B(x, 0)[0]) for x in xs]
    factor, prefix = _prefix(max(abs(b) for b in values)) if show else (1.0, "")
    unit = f"${prefix}\\mathrm{{T}}$" if prefix.startswith("\\") else f"$\\mathrm{{{prefix}T}}$"
    g = Graph(sk, origin, size, span, (1.12 * min(0.0, *values) / factor, 1.12 * max(0.0, *values) / factor),
              f"$x$ ($\\mathrm{{{sc.length_unit}}}$)" if show else "$x$", f"$B$ ({unit})" if show else "$B$", 7, 4,
              x_labels=show, y_labels=show)
    if not sk.spec.statement:
        g.curve([(x, b / factor) for x, b in zip(xs, values)], f"{sk.color('B')}, very thick")


def draw_axis_graph(spec: s.MagneticFieldSpec) -> Sketch:
    """The curve of B along the axis alone, with the data above it."""
    sc: s.CoilsScene = spec.scene
    whole = draw_coils(spec.model_copy(update={"scene": sc.model_copy(update={"view": "field"})}))
    sk = Sketch(spec, WORDS)
    lo = min(c.position - c.length / 2 for c in sc.coils)
    hi = max(c.position + c.length / 2 for c in sc.coils)
    pad = max(1.9 * max(c.radius for c in sc.coils), 0.28 * (hi - lo))
    _axis_graph(sk, sc, e.CoilField(sc), (lo - pad, hi + pad), (0.0, 0.0), (spec.width - 1.8, 0.45 * spec.width))
    sk.data(*[part for text, _ in whole.labels for part in text.split("\\quad ")
              if re.match(r"\$(N|I|R|L|d|\\mu_r)(_\d)? = ", part)])
    sk.results = whole.results
    return sk


def _outside(p: tuple, sc: s.CoilsScene, k: float, v: View) -> bool:
    """A point of the figure clear of the first coil."""
    c = sc.coils[0]
    middle = v(c.position, 0)
    return abs(p[0] - middle[0]) > c.length / 2 * k + 0.4 or abs(p[1] - middle[1]) > c.radius * k + 0.4


def _prefix(x: float) -> tuple:
    for factor, name in ((1.0, ""), (1e-3, "m"), (1e-6, "\\mu")):
        if x >= factor:
            return factor, name
    return 1e-9, "n"


# ============================================================================ magnets

def draw_magnets(spec: s.MagneticFieldSpec) -> Sketch:
    sc: s.MagnetsScene = spec.scene
    sk = Sketch(spec, WORDS)
    field = e.magnets(spec)["field"]
    (x0, x1), (y0, y1) = box = e.magnets_box(sc)
    k = min(spec.width / (x1 - x0), spec.width / (y1 - y0))
    v = View(k, (-k * x0, -k * y0))
    a, b = v(x0, y0), v(x1, y1)
    if wanted("field_lines", sc.show.field_lines) and not spec.statement:
        for line in e.magnet_lines(field, sc.model_copy(update={"lines": line_count(sc)}), box):
            for run in clip_line(v.all(line), a, b):
                with part("field_lines"):
                    sk.path(run, "B", "semithick")
                    length = sum(math.dist(p, q) for p, q in zip(run, run[1:]))
                    if length > 0.8:
                        sk.flow(run, "B", 0.5, HEAD)
        with part("frame"):
            sk.line([a, (b[0], a[1]), b, (a[0], b[1])], f"{sk.color('help')}, very thin", closed=True, register=False)
        sk.reserve(a, b)
    names = ("N", "S") if sc.show.pole_names else ("", "")
    for j, m in enumerate(sc.magnets, 1):
        with part("magnets", f"magnet_{j}"):
            if m.kind == "bar":
                sk.magnet(v(*m.at), m.angle, m.length * k, m.width * k, names)
            else:
                _horseshoe(sk, v, m, k, names)
    for p in sc.needles:
        b_ = field.B(*p)
        c = v(*p)
        with part("needles", "needle_circles"):
            sk.raw(rf"\filldraw[fill=white, draw={sk.color('help')}, very thin] {pt(c)} circle (0.3);")
        if spec.statement:
            with part("needles"):
                sk.point(c, 0.04)
            sk.reserve((c[0] - 0.3, c[1] - 0.3), (c[0] + 0.3, c[1] + 0.3))
        else:
            sk.needle(c, math.degrees(math.atan2(b_[1], b_[0])))
    _field_vectors(sk, v, sc, spec, field)
    sk.results = []
    return sk


def _horseshoe(sk: Sketch, v: View, m: s.Magnet, k: float, names: tuple) -> None:
    a = math.radians(m.angle)
    u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))

    def at(p: float, w: float) -> tuple:
        return v(m.at[0] + u[0] * p + n[0] * w, m.at[1] + u[1] * p + n[1] * w)

    inner, outer = m.gap / 2, m.gap / 2 + m.width
    end, back = m.length / 2, -m.length / 2
    for sign, role, name in ((1, "north", names[0]), (-1, "south", names[1])):
        bend_out = [at(back - outer * math.sin(t), sign * outer * math.cos(t)) for t in np.linspace(0, math.pi / 2, 24)]
        bend_in = [at(back - inner * math.sin(t), sign * inner * math.cos(t)) for t in np.linspace(math.pi / 2, 0, 24)]
        shape = [at(end, sign * outer)] + bend_out + bend_in + [at(end, sign * inner)]
        with part(f"{role}_pole"):
            sk.raw(rf"\filldraw[fill={sk.color(role)}, draw=black, thin] " + " -- ".join(pt(p) for p in shape) + " -- cycle;")
            sk._register(shape, closed=True)
            if name:
                sk.put_text(at(end - 0.6 * m.width, sign * (inner + outer) / 2), rf"\textbf{{{name}}}", "center", "\\small",
                            0.0, "fill=none" + (", text=white" if sk.mono and role == "north" else ""))


# ============================================================================ compass

def draw_compass(spec: s.MagneticFieldSpec) -> Sketch:
    sc: s.CompassScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.compass(spec)
    st = spec.statement
    way = 1 if sc.coil_direction == "east" else -1
    big = max(r["B"], sc.earth_field)
    size = 3.0
    bh, bc = size * sc.earth_field / big, size * r["B"] / big
    o = (0.0, 0.0)
    coil = sc.turns is not None or sc.radius is not None or sc.length is not None
    if coil:
        with part("coil"):
            if sc.length:                         # a solenoid seen from above, its axis east-west
                half, high = min(3.4, 0.3 * spec.width), 1.0
                sk.line([(-half, -high), (half, -high), (half, high), (-half, high)], f"{sk.color('current')}, thick", closed=True)
                count = 17
                for i in range(count + 1):
                    x = -half + 2 * half * i / count
                    if abs(x) > 1.0:
                        sk.stroke((x, -high), (x, high), "current", "thin")
            else:                                 # a flat coil seen from above: its plane north-south
                for x in (-0.09, 0.0, 0.09):
                    sk.stroke((x, -2.6), (x, 2.6), "current", "semithick")
    with part("compass"):
        sk.raw(rf"\filldraw[fill=white, draw={sk.color('help')}, semithick] (0,0) circle (0.82);")
    if not st:
        sk.needle(o, 90 - way * r["angle"], 1.45, 0.26)
        sk.texts.pop()
        sk.vector(o, (0, 1), bh, r"$\vec{B}_H$", "minus", side="left" if way > 0 else "right")
        sk.vector(o, (way, 0), bc, r"$\vec{B}$", "current", side="below")
        with part("parallelogram"):
            sk.stroke((0, bh), (way * bc, bh), "help", "thin", "densely dotted")
            sk.stroke((way * bc, 0), (way * bc, bh), "help", "thin", "densely dotted")
        total = (way * bc, bh)
        sk.vector(o, total, math.hypot(*total), r"$\vec{B}_t$", "B")
        text = r"$\theta$" if spec.symbolic else rf"$\theta = {sk.n(r['angle'])}^\circ$"
        sk.angle(o, 90, 90 - way * r["angle"], 1.15, text)
    else:
        sk.needle(o, 90, 1.45, 0.26)
    # the directions
    x = -way * min(2.7, 0.27 * spec.width)
    with part("north_arrow"):
        sk.vector((x, 1.3), (0, 1), 1.0, "", "black", width="thick")
        sk.write((x, 2.38), sk.t("magnetic north"), "south", "black", "\\footnotesize")
    data = []
    if not spec.symbolic:
        data.append(f"$B_H = {sk.q(sc.earth_field, 'T')}$")
        if sc.coil_field is not None:
            data.append(f"$B = {sk.q(sc.coil_field, 'T')}$")
        if sc.turns is not None:
            data.append(f"$N = {sc.turns}$")
        if sc.current is not None:
            data.append(f"$I = {sk.q(sc.current, 'A')}$")
        for symbol, value in (("R", sc.radius), ("L", sc.length)):
            if value is not None:
                data.append(f"${symbol} = {sk.n(value)}\\,\\mathrm{{{sc.length_unit}}}$")
    if data:
        with part("data"):
            sk.write((0, sk.bounds().y0 - 0.25), "\\quad ".join(data), "north")
    sk.result("B", r["B"] if sc.coil_field is None else None, "T")
    if coil and sc.current is not None and sc.deviation is None:
        sk.explain("B", r"\mu_0 N I / " + ("L" if sc.length else "(2 R)"))
    if coil and sc.deviation is not None:
        sk.explain("I", ("B L" if sc.length else "2 R B") + r" / (\mu_0 N)")
    sk.result("B_t", math.hypot(r["B"], sc.earth_field), "T")
    return sk


DRAW = {"wires": draw_wires, "coils": draw_coils, "magnets": draw_magnets, "compass": draw_compass}


@register
class MagneticFieldTool(PhysicsTool):
    name = "magnetic_field"
    reads_tikz = True
    aliases = ("magnetostatics", "solenoid", "bar_magnet", "magnetic_field_lines", "biot_savart")
    domain = "physics"
    layout_strategy = "width"
    layout_width_field = "width"
    summary = ("Magnetic fields: field lines of straight wires, loops, solenoids, Helmholtz coils, bar and horseshoe "
               "magnets, the field at any point, the curve along an axis, compass needles and the Earth's field.")
    spec_model = s.MagneticFieldSpec

    def figure(self, spec: s.MagneticFieldSpec) -> str:
        return DRAW[spec.scene.type](spec).done()

    def values(self, spec: s.MagneticFieldSpec) -> Dict[str, Any]:
        return getattr(e, spec.scene.type)(spec)["facts"]
