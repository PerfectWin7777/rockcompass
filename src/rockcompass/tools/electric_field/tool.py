"""The ``electric_field`` tool: point charges, a plane capacitor, a charged pendulum, a dipole.

Every value comes from :mod:`.engine`; this module only draws.
"""

import math
from typing import Any, Dict, List

import numpy as np

from ...drafting import pt
from ...registry import register
from ...style import current, part, wanted
from ...render.escape import safe_math
from .._physics import PhysicsTool, Sketch, View, clip_line, toward, unit_vector
from . import engine as e
from . import schema as s

WORDS: Dict[str, str] = {}


# ============================================================================ point charges

def draw_charges(spec: s.ElectricFieldSpec) -> Sketch:
    sc: s.ChargesScene = spec.scene
    sk = Sketch(spec, WORDS)
    show, st, q = sc.show, spec.statement, spec.symbolic
    field = e.ChargeField(sc, e.LENGTH[sc.length_unit])
    (x0, x1), (y0, y1) = box = e.charges_box(sc)
    k = spec.width / (x1 - x0)
    v = View(k, (-k * x0, -k * y0))
    radius = 0.19
    frame = [v(x0, y0), v(x1, y0), v(x1, y1), v(x0, y1)]
    names = e.names_of(sc)
    if wanted("grid", show.grid):
        with part("grid"):
            light = "black!15" if sk.mono else "gray!25"
            for x in range(math.ceil(x0), math.floor(x1) + 1):
                sk.segment(v(x, y0), v(x, y1), f"{light}, very thin", register=False)
            for y in range(math.ceil(y0), math.floor(y1) + 1):
                sk.segment(v(x0, y), v(x1, y), f"{light}, very thin", register=False)

    if wanted("equipotentials", show.equipotentials) and not st:
        levels = sc.potential_levels or e.default_levels(field, box)
        labelled = set()
        for curve in e.equipotentials(field, box, levels):
            points = v.all(curve["points"])
            sk.path(points, "equi", "semithick", "dash pattern=on 3pt off 1.6pt")
            if wanted("potentials", show.potentials) and not q and len(points) > 12:
                key = curve["level"]
                if key in labelled and len(points) < 60:
                    continue
                labelled.add(key)
                with part("equipotentials", "potentials"):
                    sk.later(lambda points=points, key=key: _label_curve(sk, points, f"${sk.q(key, 'V')}$", "equi"))
    if wanted("field_lines", show.field_lines) and not st:
        count = max(2, min(48, int(current("field_lines").get("count", sc.lines_per_charge))))
        for line in e.field_lines(field, count, box, 1.15 * radius / k):
            for run in clip_line(v.all(line["points"]), frame[0], frame[2]):
                sk.path(run, "line", "semithick")
                length = sum(math.dist(a, b) for a, b in zip(run, run[1:]))
                if length > 0.9:
                    sk.flow(run, "line", 0.5 if line["to"] is not None else 0.62 if show.forces else 0.45, "Stealth[length=2mm, width=1.5mm]")
    with part("frame"):
        sk.line(frame, f"{sk.color('help')}, very thin", closed=True, register=False)
    sk.reserve(frame[0], frame[2])

    for j, (p, c) in enumerate(zip([v(*c.at) for c in sc.charges], sc.charges), 1):
        with part(f"charge_{j}"):
            sk.charge(p, c.q > 0, radius)

    # forces between the charges
    if wanted("force", show.forces, "vectors") and not st and len(sc.charges) > 1:
        forces = [c.q * field.E(*c.at, skip=i) for i, c in enumerate(sc.charges)]
        top = max(np.hypot(*f) for f in forces) or 1.0
        for name, f in zip(names, forces):
            sk.result(f"F_{{{_plain(name)}}}", float(np.hypot(*f)), "N")
        for i, (c, f) in enumerate(zip(sc.charges, forces)):
            size = float(np.hypot(*f)) / top
            if size < 0.02:
                continue
            u = unit_vector(*f)
            p = v(*c.at)
            start = (p[0] + u[0] * radius, p[1] + u[1] * radius)
            label = (rf"$\vec{{F}}_{{{_plain(names[1 - i])}/{_plain(names[i])}}}$" if len(sc.charges) == 2
                     else rf"$\vec{{F}}_{{{_plain(names[i])}}}$")
            if c.label == "":
                label = r"$\vec{F}$"
            sk.vector(start, u, max(0.45, 1.3 * size), label, "force")
    # the field at the probes
    if sc.probes:
        parts = [[field.one(i, *p.at) for i in range(len(sc.charges))] for p in sc.probes]
        totals = [field.E(*p.at) for p in sc.probes]
        top = max([np.hypot(*t) for t in totals] + [np.hypot(*w) for ws in parts for w in ws if show.contributions]) or 1
        for i, (p, total, ws) in enumerate(zip(sc.probes, totals, parts)):
            at = v(*p.at)
            with part("points", p.label or f"P_{i + 1}"):
                sk.point(at, 0.06)
            letter = p.label or f"P_{i + 1}"
            if wanted("field_vectors", show.field_vectors) and not st:
                with part("contributions"):
                    if show.contributions and len(ws) > 1:
                        for j, w in enumerate(ws):
                            size = 1.9 * float(np.hypot(*w)) / top
                            if size > 0.15:
                                sk.vector(at, w, size, rf"$\vec{{E}}_{{{_plain(names[j])}}}$", "E",
                                          side="tip", width="semithick, densely dashed")
                        if len(ws) == 2:      # the parallelogram
                            tips = [(at[0] + 1.9 * w[0] / top, at[1] + 1.9 * w[1] / top) for w in ws]
                            end = (at[0] + 1.9 * total[0] / top, at[1] + 1.9 * total[1] / top)
                            for tip in tips:
                                sk.stroke(tip, end, "help", "thin", "densely dotted")
                size = 1.9 * float(np.hypot(*total)) / top
                if size > 0.12:
                    name = rf"$\vec{{E}}_{{{_plain(letter)}}}$" if len(sc.probes) > 1 or p.label else r"$\vec{E}$"
                    with part("field_vectors"):
                        sk.vector(at, total, size, name, "E")
                    if p.charge:
                        w = total * math.copysign(1, p.charge)
                        sk.vector(at, w, 0.7 * size, r"$\vec{F}$", "force")
            with part("points", letter):
                sk.tag(at, sk.name(letter), "below left")
            size = float(np.hypot(*total))
            sk.result(f"E_{{{_plain(letter)}}}", size, "V/m")
            sk.result(f"V_{{{_plain(letter)}}}", field.V(*p.at), "V")
    if wanted("null_point", show.null_point) and not st:
        for p in e.null_points(field, box):
            if x0 < p[0] < x1 and y0 < p[1] < y1:
                c = v(*p)
                r = 0.09
                with part("null_point"):
                    for sign in (1, -1):
                        sk.stroke((c[0] - r, c[1] - sign * r), (c[0] + r, c[1] + sign * r), "black", "thick")
                    sk.tag(c, r"$\vec{E} = \vec{0}$", "below", font="\\footnotesize", distance=0.14)
    if (show.distances or st) and len(sc.charges) > 1:
        done = set()
        for i in range(len(sc.charges)):
            for j in range(i + 1, len(sc.charges)):
                if len(sc.charges) > 3 and j != i + 1:
                    continue
                a, b = sc.charges[i].at, sc.charges[j].at
                r = math.dist(a, b)
                if (i, j) not in done:
                    done.add((i, j))
                    with part("distances"):
                        sk.join(v(*a), v(*b), radius)
                    text = f"${sk.n(r)}\\,\\mathrm{{{sc.length_unit}}}$" if not q else ("$d$" if len(sc.charges) == 2 else "")
                    m = v((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                    centre = v(*np.mean([o.at for o in sc.charges], axis=0))
                    n = unit_vector(-(b[1] - a[1]), b[0] - a[0])
                    if (m[0] - centre[0]) * n[0] + (m[1] - centre[1]) * n[1] < -1e-9:
                        n = (-n[0], -n[1])
                    with part("distances"):
                        sk.place_text([((m[0] + way * n[0] * 0.1, m[1] + way * n[1] * 0.1),
                                        toward((way * n[0], way * n[1]))) for way in (1, -1)], text, "\\small")
    elif len(sc.charges) == 2 and not q and show.values:
        sk.given(f"$d = {sk.n(math.dist(sc.charges[0].at, sc.charges[1].at))}\\,\\mathrm{{{sc.length_unit}}}$")
    busy = (show.field_lines or show.equipotentials) and not st        # short names among the lines, values above
    for i, (c, name) in enumerate(zip(sc.charges, names)):
        text = sk.name(name) if c.label != "" else ""
        if show.values and not q and not busy and "$" == text[:1]:
            text = f"${safe_math(name)} = {sk.q(c.q, 'C')}$"
        centre = np.mean([o.at for o in sc.charges], axis=0)
        away = "below left" if c.at[0] <= centre[0] else "below right"
        with part("charge_names", f"charge_{i + 1}"):
            sk.tag(v(*c.at), text, away, distance=0.24)
    if busy and show.values and not q:
        sk.data(*[f"${safe_math(name)} = {sk.q(c.q, 'C')}$" for c, name in zip(sc.charges, names) if "$" not in name])
    return sk


def _plain(name: str) -> str:
    """A name fit for a subscript: ``q_A`` gives ``A``."""
    text = safe_math(name)
    if text.startswith("q_"):
        inner = text[2:]
        return inner[1:-1] if inner.startswith("{") and inner.endswith("}") else inner
    return text


def _label_curve(sk: Sketch, points: List, text: str, role: str) -> None:
    """A value written on a curve where it touches no text and hides the fewest lines."""
    n = len(points)
    spots = [points[int(f * (n - 1))] for f in (0.25, 0.5, 0.75, 0.12, 0.37, 0.62, 0.87, 0.05, 0.95)]
    best = min(((sk.cost(sk._box(p, text, "center", "\\scriptsize", 0)), i) for i, p in enumerate(spots)))
    if best[0] < 1000:
        sk.write(spots[best[1]], text, "center", role, "\\scriptsize")


# ============================================================================ capacitor

def draw_capacitor(spec: s.ElectricFieldSpec) -> Sketch:
    sc: s.CapacitorScene = spec.scene
    sk = Sketch(spec, WORDS)
    res = e.capacitor(spec)
    st, q = spec.statement, spec.symbolic
    gap = res["gap"]
    standing = sc.orientation == "vertical"
    L = 0.62 * spec.width
    H = min(max(0.42 * L, 3.0), 4.6)

    def at(along: float, height: float) -> tuple:
        """A point of the capacitor: ``along`` the plates, ``height`` from the bottom (or left) plate, in cm."""
        return (height, along) if standing else (along, height)

    first_positive = sc.positive_plate in ("bottom", "left")
    if sc.dielectric or sc.relative_permittivity > 1:
        with part("dielectric"):
            sk.tint(at(0, 0), at(L, H), "fill")
    side = 1 if standing else -1
    sk.plate(at(0, 0), at(L, 0), first_positive, side, wired=sc.show.circuit)
    sk.plate(at(0, H), at(L, H), not first_positive, -side, wired=sc.show.circuit)

    def height(distance: float) -> float:
        """Height on the figure of a point at ``distance`` from the negative plate."""
        f = distance / gap
        return (1 - f) * H if first_positive else f * H

    lines = max(4, int(L / 1.15))
    spots = [(i + 0.5) * L / lines for i in range(lines)]
    if wanted("electric_field", sc.show.field_lines):
        for x in spots:
            a, b = (at(x, 0.02), at(x, H - 0.02)) if first_positive else (at(x, H - 0.02), at(x, 0.02))
            with part("field_lines"):
                sk.path([a, b], "E", "semithick")
                sk.flow([a, b], "E", 0.42)
        if wanted("fringe", sc.show.fringe):
            for end, way in ((0.0, -1), (L, 1)):
                bulge = [at(end + way * (0.05 + 0.55 * math.sin(math.pi * t / 30)), H * (t / 30)) for t in range(31)]
                if not first_positive:
                    bulge.reverse()
                with part("fringe"):
                    sk.path(bulge, "E", "semithick")
                    sk.flow(bulge, "E", 0.45)
        f = 0.875 if not first_positive else 0.125
        with part("electric_field"):
            sk.tag(at(spots[0], H * f), r"$\vec{E}$", "right" if not standing else "above", "E", distance=0.12)
    if wanted("equipotentials", sc.show.equipotentials) and not st:
        for i in (1, 2, 3):
            h = i * H / 4
            sk.stroke(at(0, h), at(L, h), "equi", "semithick", "dash pattern=on 3pt off 1.6pt")
            if sc.voltage is not None and not q:
                value = sc.voltage * (1 - i / 4 if first_positive else i / 4)
                with part("equipotentials", "potentials"):
                    sk.tag(at(L, h), f"${sk.q(value, 'V')}$", "right" if not standing else "above", "equi")
    names = sc.plate_labels or ("P", "N") if (sc.plate_labels or standing) else ("P", "N")
    low, high = (names[0], names[1]) if first_positive else (names[1], names[0])
    with part("plate_names"):
        for text, h, way in ((low, 0.0, -1), (high, H, 1)):
            p = at(L, h + way * 0.06)
            sk.place_text([((p[0], p[1] + 0.12), "south"), ((p[0], p[1] - 0.12), "north")] if standing
                          else [((p[0] + 0.12, p[1]), "west")], sk.name(text), "\\small")

    # data: the gap and the voltage
    x = -0.55
    if standing:
        sk.measure(at(-0.45, 0), at(-0.45, H), _length(sk, "d", sc.gap, sc.length_unit, q))
    else:
        sk.measure(at(x, 0), at(x, H), _length(sk, "d", sc.gap, sc.length_unit, q))
    if wanted("circuit", sc.show.circuit):
        out = 1.0
        a, b = (at(L / 2, -0.12), at(L / 2, H + 0.12))
        xr = L + 1.6
        if standing:
            top = L + 1.1
            low_p, high_p = (-out, L / 2), (H + out, L / 2)
            with part("circuit", "wires"):
                sk.path([a, low_p, (-out, top), (H / 2 - 0.5, top)], "black", "thick")
                sk.path([b, high_p, (H + out, top), (H / 2 + 0.5, top)], "black", "thick")
            ends = ((H / 2 - 0.5, top), (H / 2 + 0.5, top))
        else:
            low_p, high_p = (L / 2, -out), (L / 2, H + out)
            with part("circuit", "wires"):
                sk.path([a, low_p, (xr, -out), (xr, H / 2 - 0.5)], "black", "thick")
                sk.path([b, high_p, (xr, H + out), (xr, H / 2 + 0.5)], "black", "thick")
            ends = ((xr, H / 2 - 0.5), (xr, H / 2 + 0.5))
        plus, minus = ends if first_positive else ends[::-1]
        with part("circuit"):
            sk.element("battery", plus, minus, sk.val("U", sc.voltage, "V"), "above" if standing else "right")
    else:
        text = sk.val("U", sc.voltage, "V")
        if standing:
            with part("voltage"):
                sk.write((H / 2, L + 0.3), text, "south")
        else:
            with part("voltage"):
                sk.write((L / 2, H + 0.42), text, "south")
    if sc.dielectric or sc.relative_permittivity > 1:
        parts = [sk.name(sc.dielectric) if sc.dielectric and "$" in sc.dielectric else
                 (sk.t(sc.dielectric) if sc.dielectric else "")]
        if sc.relative_permittivity > 1:
            parts.append(rf"$\varepsilon_r = {sk.n(sc.relative_permittivity)}$" if not q else r"$\varepsilon_r$")
        text = ", ".join(p for p in parts if p)
        if standing:
            with part("dielectric", "dielectric_name"):
                sk.write((H / 2, -0.75), text, "north")
        else:
            with part("dielectric", "dielectric_name"):
                sk.write((L / 2, -0.45), text, "north")

    for i, p in enumerate(sc.points):
        at_p = at(p.along * L, height(p.distance))
        with part("points", p.label or f"M_{i + 1}"):
            sk.point(at_p, 0.065)
            sk.tag(at_p, sk.name(p.label or f"M_{i + 1}"), "above right")
    sk.result("E = U/d", res.get("E"), "V/m")
    if "C" in res:
        sk.result("C", res["C"], "F")
        sk.result("Q = CU", res["C"] * sc.voltage, "C")
        sk.result("W", 0.5 * res["C"] * sc.voltage ** 2, "J")
    sk.result("F", res.get("F"), "N")
    sk.result("P", res.get("P"), "N")
    if sc.area is not None:
        sk.given(f"$S = {sk.n(sc.area)}\\,\\mathrm{{cm^2}}$")
    body = sc.body
    if body is not None:
        if body.mass is not None:
            sk.given(f"$m = {_mass(sk, body.mass)}$", f"$g = {sk.n(sc.g)}\\,\\mathrm{{N/kg}}$")
        d = body.distance if body.distance is not None else gap / 2
        c = at(body.along * L, height(d))
        near = min(spots, key=lambda x: abs(x - body.along * L))
        if abs(near - body.along * L) < 0.35:      # between two field lines
            c = at(near + 0.5 * L / lines, height(d))
        with part("body"):
            sk.charge(c, body.q > 0, 0.16)
        text = sk.name(body.label or "q")
        if not q and text.startswith("$"):
            text = f"${safe_math(body.label or 'q')} = {sk.q(body.q, 'C')}$"
        direction = {"top": (0, 1), "bottom": (0, -1), "left": (-1, 0), "right": (1, 0)}[res["force_side"]]
        F, P = res.get("F"), res.get("P")
        if wanted("forces", sc.show.forces, "vectors") and not st:
            big = max(F or 1.0, P or 0.0)
            size = 1.15 * (F / big if F else 1.0)
            start = (c[0] + direction[0] * 0.16, c[1] + direction[1] * 0.16)
            sk.vector(start, direction, max(size, 0.35), r"$\vec{F}$", "force")
            if body.mass is not None:
                same = direction == (0, -1)
                start = (c[0] + (0.12 if same else 0), c[1] - 0.16)
                sk.vector(start, (0, -1), max(1.15 * (P / big if P else 1.0), 0.35), r"$\vec{P}$", "weight")
        with part("body"):
            sk.tag(c, text, "right", distance=0.24)
    return sk


def _length(sk: Sketch, symbol: str, value: Any, unit: str, qualitative: bool) -> str:
    """``$d = 4\\,\\mathrm{cm}$`` in the scene's own length unit."""
    if value is None or qualitative:
        return f"${symbol}$"
    return f"${symbol} = {sk.n(value)}\\,\\mathrm{{{unit}}}$"


# ============================================================================ pendulum

def draw_pendulum(spec: s.ElectricFieldSpec) -> Sketch:
    sc: s.PendulumScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.pendulum(spec)
    st = spec.statement
    push = r["push"]
    a = math.radians(r["angle"])
    if spec.symbolic:
        a = math.radians(min(max(r["angle"], 20.0), 40.0))
    drawn = min(max(a, math.radians(8)), math.radians(70))
    # the weight and the force, in centimetres
    ratio = math.tan(a)
    P = max(1.5 if ratio <= 1 else 1.5 / ratio, 0.6)
    F = max(0.35, P * ratio * (1.0 if sc.support == "thread" else 0.5))
    half = 0.32 * spec.width
    length = 4.2
    if sc.voltage is not None or sc.gap is not None:      # the ball and its force stay between the plates
        room = half - 0.35 - (F if sc.show.forces and not st else 0.3)
        length = min(length, max(room / math.sin(drawn), 2.2))
    o = (0.0, 0.0)
    ball = (push * length * math.sin(drawn), -length * math.cos(drawn))
    top, bottom = 0.0, -length - 1.9
    plates = sc.voltage is not None or sc.gap is not None
    rightwards = sc.field_direction == "right"
    # the field
    step = max((length + 0.6) / 3, 0.95)
    first = ball[1] + (math.floor((-0.75 - ball[1]) / step - 0.5) + 0.5) * step      # the ball lies between two lines
    rows = 1 + int((first + length + 1.75) / step)
    for i in range(rows):
        y = first - i * step
        x0, x1 = (-half, half)
        a0, b0 = ((x0, y), (x1, y)) if rightwards else ((x1, y), (x0, y))
        with part("field_lines"):
            sk.stroke(a0, b0, "E", "thin")
            sk.flow([a0, b0], "E", 0.93 if not plates else 0.9)
    corner = (half - 0.45, first) if rightwards else (-half + 0.45, first)
    with part("electric_field"):
        sk.tag(corner, r"$\vec{E}$", "above", "E")
    if plates:
        sk.plate((-half, bottom + 0.4), (-half, top - 0.45), rightwards, 1)
        sk.plate((half, bottom + 0.4), (half, top - 0.45), not rightwards, -1)
        y = bottom + 0.1
        sk.measure((-half, y), (half, y), _length(sk, "d", sc.gap, sc.length_unit, spec.symbolic))
        if sc.voltage is not None:
            with part("voltage"):
                sk.write((0, y - 0.42), sk.val("U", sc.voltage, "V"), "north")
    # the ceiling, the vertical and the thread
    with part("support"):
        sk.ground((0.7, 0), (-0.7, 0), -0.12)
    with part("vertical"):
        sk.stroke(o, (0, -length - 0.2), "help", "thin", "dashed")
    if sc.support == "rod":
        n = (math.cos(drawn) * 0.06, push * math.sin(drawn) * 0.06)
        with part("rod"):
            sk.raw(rf"\filldraw[fill={sk.color('metal')}, draw=black, semithick] {pt((o[0] - n[0], o[1] - n[1]))} -- "
                   rf"{pt((ball[0] - n[0], ball[1] - n[1]))} -- {pt((ball[0] + n[0], ball[1] + n[1]))} -- "
                   rf"{pt((o[0] + n[0], o[1] + n[1]))} -- cycle;")
            sk._register([o, ball])
        with part("points", "O"):
            sk.point(o, 0.08)
    else:
        with part("thread"):
            sk.stroke(o, ball, "black", "thick")
        with part("points", "O"):
            sk.point(o, 0.05)
    with part("points", "O"):
        sk.tag(o, "$O$", "above", distance=0.2)
    with part("ball"):
        sk.charge(ball, r["positive"], 0.2)
    if wanted("angle", spec.scene.show.angle):
        text = r"$\alpha$" if spec.symbolic or (st and "angle" in r["computed"]) or sc.angle is None and st else \
            rf"$\alpha = {sk.n(r['angle'])}^\circ$"
        sk.angle(o, -90, -90 + push * math.degrees(drawn), 1.25, text)
    if sc.length is not None and not spec.symbolic:
        m = (ball[0] / 2, ball[1] / 2)
        n = (-push * math.cos(drawn) * -1, math.sin(drawn))
        with part("length"):
            sk.place_text([((m[0] + n[0] * 0.15, m[1] + n[1] * 0.15), toward(n)),
                           ((m[0] + n[0] * 0.5, m[1] + n[1] * 0.5), toward(n))],
                          _length(sk, "L", sc.length, sc.length_unit, False), "\\small")
    if not st and wanted("forces", sc.show.forces, "vectors"):
        if sc.support == "thread":
            sk.vector(ball, (0, -1), P, r"$\vec{P}$", "weight", side="left" if push > 0 else "right")
            sk.vector(ball, (push, 0), F, r"$\vec{F}$", "force")
            sk.vector(ball, (-push * math.sin(drawn), math.cos(drawn)), math.hypot(P, F), r"$\vec{T}$", "velocity")
        else:
            g = (ball[0] / 2, ball[1] / 2)
            with part("points", "G"):
                sk.point(g)
            sk.tag(g, "$G$", "above right" if push > 0 else "above left")
            sk.vector(g, (0, -1), P, r"$\vec{P}$", "weight")
            sk.vector(ball, (push, 0), F, r"$\vec{F}$", "force")
            sk.vector(o, (-push * F, P), math.hypot(P, F) * 0.8, r"$\vec{R}$", "velocity")
        if wanted("force_triangle", sc.show.force_triangle):
            with part("force_triangle"):
                c = (half + 1.6, -1.6)
                k_ = 1.25
                p1 = (c[0], c[1] - P * k_)
                p2 = (p1[0] + push * F * k_, p1[1])
                sk.vector(c, (0, -1), P * k_, r"$\vec{P}$", "weight", side="left" if push > 0 else "right")
                sk.vector(p1, (push, 0), F * k_, r"$\vec{F}$", "force", side="below")
                back = (c[0] - p2[0], c[1] - p2[1])
                sk.vector(p2, back, math.hypot(*back), r"$\vec{T}$" if sc.support == "thread" else r"$\vec{R}$", "velocity",
                          side="right" if push > 0 else "left")
                sk.angle(c, -90, -90 + push * math.degrees(math.atan2(F, P)), 0.55, r"$\alpha$")
    text = sk.val("q", sc.charge, "C") if sc.charge is not None else "$q$"
    with part("ball"):
        sk.tag(ball, text, "below right" if push > 0 else "below left", distance=0.28)
    sk.result("E", r["E"], "V/m")
    sk.result("P", r.get("P"), "N")
    sk.result("F", r.get("F"), "N")
    sk.result("T" if sc.support == "thread" else "R", r.get("T"), "N")
    data = []
    if not spec.symbolic:
        if sc.mass is not None:
            data.append(f"$m = {_mass(sk, sc.mass)}$")
        if sc.electric_field is not None:
            data.append(sk.val("E", sc.electric_field, "V/m"))
    if any(v is not None for v in (sc.mass, sc.charge)):
        sk.given(f"$g = {sk.n(sc.g)}\\,\\mathrm{{N/kg}}$")
    y = sk.bounds().y1 - 0.2
    if data:
        with part("data"):
            sk.write((-half if push > 0 else half, y), ", ".join(data), "south west" if push > 0 else "south east")
    for name, symbol, x, unit in (("charge", "\\left|q\\right|", r["q"], "C"), ("electric_field", "E", r["E"], "V/m")):
        if name in r["computed"]:
            sk.result(symbol, x, unit)
    if "mass" in r["computed"]:
        sk.results.append(f"$m = {_mass(sk, r['m'])}$")
    return sk


def _mass(sk: Sketch, m: float) -> str:
    if 1e-6 <= m < 0.1:
        return f"{sk.n(m * 1000)}\\,\\mathrm{{g}}"
    return f"{sk.n(m)}\\,\\mathrm{{kg}}"


# ============================================================================ dipole

def draw_dipole(spec: s.ElectricFieldSpec) -> Sketch:
    sc: s.DipoleScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.dipole(spec)
    sk.result("p = qd", r["p"], "C\\,m")
    sk.result("F = qE", r.get("F"), "N")
    sk.result("pE\\sin\\theta", r.get("couple"), "N\\,m")
    st = spec.statement
    a = math.radians(sc.angle)
    u = (math.cos(a), math.sin(a))
    half = 1.7
    W = spec.width / 2
    H = 2.9
    plus, minus = (half * u[0], half * u[1]), (-half * u[0], -half * u[1])
    ys = [-2.7, -1.62, -0.54, 0.54, 1.62, 2.7]
    for y in ys:
        with part("field_lines"):
            sk.stroke((-W, y), (W, y), "E", "thin")
            sk.flow([(-W, y), (W, y)], "E", 0.94)
    with part("electric_field"):
        sk.tag((W - 0.3, 2.7), r"$\vec{E}$", "above", "E")
    with part("rod"):
        sk.stroke(minus, plus, "black", "very thick")
    with part("axis"):
        sk.stroke((0, 0), (2.4, 0), "help", "thin", "dashed")
    for p, positive in ((plus, True), (minus, False)):
        sk.charge(p, positive, 0.2)
        if not st:
            way = 1 if positive else -1
            start = (p[0] + way * 0.2, p[1])
            sk.vector(start, (way, 0), 1.3, r"$\vec{F}_{+}$" if positive else r"$\vec{F}_{-}$", "force")
    n = (-u[1], u[0])
    offset = 0.32
    start = (-0.75 * u[0] - offset * n[0], -0.75 * u[1] - offset * n[1])
    with part("moment"):
        sk.vector(start, u, 1.5, r"$\vec{p}$", "velocity")
    text = r"$\theta$" if spec.symbolic else rf"$\theta = {sk.n(sc.angle)}^\circ$"
    if abs(sc.angle) > 1:
        sk.angle((0, 0), 0, sc.angle, 0.85, text)
    if not st and abs(math.sin(a)) > 1e-6:
        turn = -30 if sc.angle > 0 else 30
        for base in (sc.angle, sc.angle + 180):
            with part("rotation"):
                sk.arc((0, 0), half + 0.5, base, base + turn, f"{sk.color('path')}, thick",
                       arrow=True)
    for p, name, positive in ((plus, "+q", True), (minus, "-q", False)):
        up = p[1] >= 0
        value = f"= {sk.q(sc.charge if positive else -sc.charge, 'C')}" if sc.charge and not spec.symbolic and positive else ""
        sk.tag(p, f"${name} {value}$" if value else f"${name}$", "above" if up else "below", distance=0.28)
    data = []
    if not spec.symbolic:
        if sc.moment is not None:
            data.append(sk.val("p", sc.moment, "C\\,m"))
        if sc.separation is not None:
            data.append(_length(sk, "d", sc.separation, sc.length_unit, False))
        if sc.electric_field is not None:
            data.append(sk.val("E", sc.electric_field, "V/m"))
    if data:
        sk.write((-W, H + 0.15), ", ".join(data), "south west")
    return sk


DRAW = {"charges": draw_charges, "capacitor": draw_capacitor, "pendulum": draw_pendulum, "dipole": draw_dipole}


@register
class ElectricFieldTool(PhysicsTool):
    name = "electric_field"
    reads_tikz = True
    aliases = ("electrostatics", "point_charges", "coulomb", "field_lines_of_charges", "plane_capacitor")
    domain = "physics"
    layout_strategy = "width"
    layout_width_field = "width"
    summary = ("Electric fields: field lines, equipotentials and Coulomb forces of point charges, the field at any "
               "point, a plane capacitor with a charged drop, a charged pendulum in equilibrium, a dipole and its "
               "couple.")
    spec_model = s.ElectricFieldSpec

    def figure(self, spec: s.ElectricFieldSpec) -> str:
        return DRAW[spec.scene.type](spec).done()

    def values(self, spec: s.ElectricFieldSpec) -> Dict[str, Any]:
        scene = spec.scene.type
        if scene == "charges":
            return e.charges_facts(spec)
        return getattr(e, scene)(spec)["facts"]
