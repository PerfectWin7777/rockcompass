"""The ``charged_particle`` tool: charged particles in electric and magnetic fields.

Every value comes from :mod:`.engine`; this module only draws.
"""

import math
from typing import Any, Dict

from ...drafting import physical, pt, text_factor
from ...registry import register
from ...style import current, part, wanted
from .._physics import PhysicsTool, Sketch, View, label_size, mirrored, toward, unit_vector
from . import engine as e
from . import schema as s

WORDS = {"screen": "écran", "source": "source", "detector": "détecteur", "gun": "canon", "generator": "générateur"}


def length_label(sk: Sketch, symbol: str, value: Any, unit: str) -> str:
    """``$d = 4\\,\\mathrm{cm}$`` in the scene's own unit, or the symbol alone."""
    if value is None or sk.spec.symbolic:
        return f"${symbol}$"
    name = "\\mu\\mathrm{m}" if unit == "um" else f"\\mathrm{{{unit}}}"
    return f"${symbol} = {sk.n(value)}\\,{name}$"


def _launch(sk: Sketch, sc: Any, at: tuple, up: bool = False, way: int = 1) -> None:
    """The incoming particle, its velocity and the data that give its speed (``way``: 1 to the right, -1 to the left)."""
    p = sc.particle
    deflected = sc.type == "deflection"
    with part("particle"):
        sk.charge(at, p.q > 0, 0.13)
        with part("particle_name"):
            sk.tag(at, sk.name(p.symbol), "above", distance=0.2)
    if wanted("velocity", True, "vectors"):
        sk.vector((at[0] + 0.13 * way, at[1]), (way, 0), 1.05, r"$\vec{v}_0$" if deflected else r"$\vec{v}$", "velocity",
                  side="above")
    if sk.spec.symbolic:
        return
    if sc.speed is not None:
        text = f"${'v_0' if deflected else 'v'} = {sk.q(sc.speed, 'm/s')}$"
    elif getattr(sc, "accelerating_voltage", None) is not None:
        text = f"$U_0 = {sk.q(sc.accelerating_voltage, 'V')}$"
    else:
        return
    x = at[0] - 0.12 * way
    found = [((x, at[1] - 0.3), "north west" if way > 0 else "north east"),
             ((x, at[1] + 0.62), "south west" if way > 0 else "south east")]
    with part("speed_data"):
        sk.place_text(found[::-1] if up else found, text, "\\small")


def _given_particle(sk: Sketch, *particles: Any) -> None:
    """The charge and the mass of the particles that are not named ones."""
    own = [p for p in particles if p.name is None]
    if sk.spec.symbolic:
        return
    for j, p in enumerate(own, 1):
        tail = f"_{j}" if len(own) > 1 else ""
        mass = (f"{sk.n(p.mass_u, 6)}\\,\\mathrm{{u}}" if p.mass is None else f"{sk.n(p.mass)}\\,\\mathrm{{kg}}")
        sk.given(f"$m{tail} = {mass}$")
    for j, p in enumerate(own, 1):
        tail = f"_{j}" if len({p.q for p in own}) > 1 else ""
        if p.charge is None:
            z = p.charge_number
            sk.given(f"$q{tail} = {'' if z == 1 else '-' if z == -1 else z}e$")
        else:
            sk.given(f"$q{tail} = {sk.q(p.charge, 'C')}$")


# ============================================================================ deflection

def draw_deflection(spec: s.ChargedParticleSpec) -> Sketch:
    sc: s.DeflectionScene = spec.scene
    sk = Sketch(spec, WORDS)
    _given_particle(sk, sc.particle)
    r = e.deflection(spec)
    st, show = spec.statement, sc.show
    L, d, D = r["length"], r["gap"], r["D"]
    gun = wanted("gun", sc.gun)
    lead = 3.4 if gun else 2.9                   # cm before the plates
    extra = 2.0 if D is not None and not st else 0.6 if D is not None else 0.0        # cm after the screen
    after = D if D is not None else 0.45 * L
    k = (spec.width - lead - extra) / (L + after)
    reach = max(d / 2, abs(r["Y"] or 0.0), abs(r["y1"] + (0 if D is not None or r["hits"] else after * r["slope"])))
    if sc.height_scale is not None:
        ky = min(k * sc.height_scale, 5.0 / reach)
    else:
        ky = min(k, 3.4 / reach)
        if d * ky < 2.2:                         # flat plates: the height is stretched
            ky = min(2.2 / d, 3.4 / reach)
    stretched = abs(ky / k - 1) > 0.02
    m = 1 if sc.enters_from == "left" else -1    # the way the particle goes on the page
    total = lead + k * (L + after)

    def X(x: float) -> float:
        return x if m > 0 else total - x

    def v(x: float, y: float) -> tuple:
        return (X(lead + k * x), ky * y)

    def side(name: str) -> str:
        """A side of the page, or an anchor, for a figure drawn from right to left."""
        return name if m > 0 else mirrored(name)

    up = r["up"]
    over, under = ("above", "below") if up > 0 else ("below", "above")
    top = sc.positive_plate == "top"
    lines = current("field_lines")
    if wanted("electric_field", show.field):
        n = lines.get("count") or max(3, int(L * k / 1.2))
        with part("electric_field"):
            for i in range(n):
                x = (i + 0.5) * L / n
                a, b = v(x, d / 2), v(x, -d / 2)
                a, b = (a, b) if top else (b, a)
                with part("field_lines"):
                    sk.stroke(a, b, "E", "thin")
                    sk.flow([a, b], "E", 0.8, "Stealth[length=1.8mm, width=1.4mm]")
        x = (n - 0.5) * L / n
        corner = v(x, (0.36 if up < 0 or st else -0.36) * d)
    sk.plate(v(0, d / 2), v(L, d / 2), top, m)
    sk.plate(v(0, -d / 2), v(L, -d / 2), not top, -m)
    right = lead + k * (L + after)
    x_in = 0.25
    with part("axis"):
        sk.stroke((X(x_in), 0), (X(right), 0), "help", "thin", "dashed")
    if gun:
        with part("gun"):
            for x in (0.25, 1.55):
                for sgn in (1, -1):
                    with part("gun_plates"):
                        sk.stroke((X(x), sgn * 0.1), (X(x), sgn * 0.85), "black", "very thick")
            sign = ("-", "+") if sc.particle.q < 0 else ("+", "-")
            for x, t in ((0.25, sign[0]), (1.55, sign[1])):
                with part("signs", "gun_signs"):
                    sk.write((X(x), 0.88), f"${t}$", "south")
            sk.measure((X(0.25), -1.1), (X(1.55), -1.1), sk.val("U_0", sc.accelerating_voltage, "V"))
        with part("particle"):
            sk.charge((X(0.25 + 0.35), 0), sc.particle.q > 0, 0.13)
            with part("particle_name"):
                sk.tag((X(0.6), 0), sk.name(sc.particle.symbol), "above", distance=0.2)
        if wanted("velocity", True, "vectors"):
            sk.vector((X(1.7), 0), (m, 0), 0.95, r"$\vec{v}_0$", "velocity", side="above")
        if sc.speed is not None and not spec.symbolic:
            sk.write((X(1.7), -0.3), f"$v_0 = {sk.q(sc.speed, 'm/s')}$", side("north west"))
    else:
        _launch(sk, sc, (X(x_in + 0.1), 0), way=m)
    if D is not None:
        h = max(reach * ky + 0.5, d * ky / 2 + 0.3)
        with part("screen"):
            sk.stroke((X(right), -h), (X(right), h), "black", "line width=1.6pt")
            with part("screen_name"):
                sk.write((X(right), h + 0.05), sk.t("screen"), "south")
        with part("points", "O'"):
            sk.tag((X(right), 0), "$O'$", side("right" if r["Y"] is None or st else f"{under} right"))
    # trajectory
    y1, end = r["y1"], r["end"]
    exit_p = v(end, y1)
    if not st:
        curve = [v(end * i / 50, r["k"] * (end * i / 50) ** 2) for i in range(51)]
        if wanted("trajectory", show.trajectory):
            with part("trajectory"):
                with part("path_before"):
                    sk.path([(X(1.55 if gun else x_in + 0.25), 0), v(0, 0)], "path")
                with part("path_inside"):
                    sk.path(curve, "path")
                    sk.flow(curve, "path", 0.55)
                if not r["hits"]:
                    tail = [exit_p, v(L + after, y1 + after * r["slope"])]
                    with part("path_after"):
                        sk.path(tail, "path")
                        sk.flow(tail, "path", 0.6)
        if r["hits"]:
            with part("points", "impact", "I"):
                sk.point(exit_p, 0.07, "path")
                sk.tag(exit_p, "$I$", side(f"{under} right"))
        if wanted("force", show.force, "vectors"):
            x = 0.42 * end
            sk.vector(v(x, r["k"] * x * x), (0, up), 0.8, r"$\vec{F}$", "force")
        if not r["hits"]:
            y_exit = exit_p[1]
            if wanted("exit_deflection", show.deflections):
                with part("exit_deflection"):
                    sk.stroke(v(L, 0), exit_p, "help", "thin")
                    text = length_label(sk, "y_S", abs(y1), sc.length_unit)
                    room = abs(y_exit) > label_size(text)[1] + physical(0.02)
                    x, g = exit_p[0] + 0.1 * m, physical(0.08)
                    inside = [((x, y_exit / 2), side("west"))]
                    outside = [((x, -g * up), side("north west" if up > 0 else "south west")),
                               ((x, -(g + physical(0.42)) * up), side("north west" if up > 0 else "south west"))]
                    sk.place_text(inside + outside if room else outside + inside, text, "\\small")
                with part("points", "exit_point", "S"):
                    sk.point(exit_p, 0.05)
                    sk.tag(exit_p, "$S$", side(f"{over} left"), distance=0.14)
                if r["Y"] is not None:
                    impact = (X(right), ky * r["Y"])
                    with part("trajectory", "impact"):
                        sk.point(impact, 0.07, "path")
                    with part("screen_deflection"):
                        sk.measure((X(right + 0.35), 0), (X(right + 0.35), impact[1]),
                                   length_label(sk, "Y", abs(r["Y"]), sc.length_unit), side("right"))
            if wanted("exit_angle", show.exit_angle):
                with part("exit_angle"):
                    with part("tangent"):
                        sk.stroke(v(L / 2, 0), exit_p, "help", "thin", "dashed")
                    angle = math.degrees(math.atan2(r["slope"] * ky, k))
                    true = r["alpha"]
                    text = r"$\alpha$" if spec.symbolic else rf"$\alpha = {sk.n(abs(true))}^\circ$"
                    a0, a1 = (0, angle) if m > 0 else (180, 180 - angle)
                    arc = min(0.42 * L * k, 1.5)
                    centre = v(L / 2, 0)
                    # a narrow angle: its value is written on the free side of the axis
                    free = [((centre[0] + m * f * arc, -up * physical(0.1)), "north" if up > 0 else "south")
                            for f in (1.0, 0.8, 1.3, 1.5, 1.7)] if abs(angle) < 24 else []
                    if abs(angle) < 60 and D is not None:   # or beyond the plates
                        free.append(((v(L, 0)[0] + m * physical(0.12), -up * physical(0.1)),
                                     ("north " if up > 0 else "south ") + ("west" if m > 0 else "east")))
                    sk.angle(centre, a0, a1, arc, text, first=free)
            if wanted("exit_velocity", show.exit_velocity and D is None, "vectors", "velocity"):
                with part("exit_velocity"):
                    tip = sk.vector(exit_p, (m * k, r["slope"] * ky), 1.3, r"$\vec{v}_S$", "velocity")
                    with part("components"):
                        sk.stroke(tip, (tip[0], exit_p[1]), "help", "thin", "densely dotted")
                        sk.stroke(exit_p, (tip[0], exit_p[1]), "help", "thin", "densely dotted")
    if wanted("electric_field", show.field):
        with part("electric_field"):
            sk.tag(corner, r"$\vec{E}$", side("right"), "E")
    if wanted("axes", show.axes):
        with part("axes"):
            sk.vector(v(0, 0), (m, 0), 0.8, "$x$", "black", side="below", width="semithick")
            sk.vector(v(0, 0), (0, 1), 0.7, "$y$", "black", side=side("left"), width="semithick")
    # data
    y_top = v(0, d / 2)[1] + 0.42
    low = min(-d * ky / 2 - 0.42, -1.1 if gun else 0) - 0.22
    if r["hits"] and not st:                      # the point of impact, beyond the plate it is on
        to = 1 if up > 0 else -1
        y = y_top + 0.12 if to > 0 else low
        with part("dimensions", "extension_lines"):
            for x in (0, end):
                sk.stroke((v(x, 0)[0], to * (d * ky / 2 + 0.16)), (v(x, 0)[0], y + to * 0.1), "help", "very thin")
        sk.measure((v(0, 0)[0], y), (v(end, 0)[0], y), length_label(sk, "x_I", end, sc.length_unit))
        if to > 0:
            y_top += 0.7
        else:
            low -= 0.62
    with part("voltage"):
        sk.place_text([((v(L / 2, 0)[0], y_top), "south"), ((v(L * 0.3, 0)[0], y_top), "south")],
                      sk.val("U", sc.voltage, "V"), "\\small")
    if D is not None:
        low = min(low, -max(reach * ky + 0.5, d * ky / 2 + 0.3) - 0.3)
    with part("dimensions", "extension_lines"):
        for x in (0, L):
            sk.stroke((v(x, 0)[0], -d * ky / 2 - 0.36), (v(x, 0)[0], low - 0.1), "help", "very thin")
    with part("plate_length"):
        sk.measure((v(0, 0)[0], low), (v(L, 0)[0], low), length_label(sk, "L", sc.length, sc.length_unit))
    if D is not None:
        with part("screen_distance"):
            sk.measure((v(L, 0)[0], low), (X(right), low), length_label(sk, "D", sc.screen_distance, sc.length_unit))
    x = X(lead - 0.32)
    with part("gap"):
        sk.measure((x, -d * ky / 2), (x, d * ky / 2), length_label(sk, "d", sc.gap, sc.length_unit), side("left"),
                   at=(0.84, 0.16))
    with part("points", "O"):
        sk.tag(v(0, 0), "$O$", side(f"{under} right"))
    if stretched and not spec.symbolic:
        r["facts"]["drawing"] = f"heights drawn {ky / k:.2g} times larger than lengths"
    if sc.speed is None:
        sk.result("v_0", r["v0"], "m/s")
    sk.result("E", r["E"], "V/m")
    if r["E"] is not None:
        sk.result("F", abs(sc.particle.q) * r["E"], "N")
        sk.result("a", abs(r["a"]), "m/s^2")
        sk.result("v_S", r.get("v1"), "m/s")
    if r["v0"] is not None:
        sk.result("E_c", 0.5 * sc.particle.m * r["v0"] ** 2 / e.E_CHARGE, "eV")
    return sk


# ============================================================================ magnetic

def draw_magnetic(spec: s.ChargedParticleSpec) -> Sketch:
    sc: s.MagneticScene = spec.scene
    sk = Sketch(spec, WORDS)
    _given_particle(sk, sc.particle)
    r = e.magnetic(spec)
    if sc.radius is not None:
        sk.given(length_label(sk, "R", sc.radius, sc.length_unit))
    st, show = spec.statement, sc.show
    R, turn, total = r["R"], r["turn"], r["total"]
    out = sc.direction == "out"
    lead = 0.0 if sc.region == "plane" else 2.5
    c = (0.0, turn * R)

    def on(angle: float) -> tuple:
        """The point after turning by ``angle`` from the entrance."""
        return (R * math.sin(angle), turn * R * (1 - math.cos(angle)))

    strip = sc.region == "strip" and not r["half"]
    exit_p, u = on(total), (math.cos(total), turn * math.sin(total))
    if sc.region == "plane":
        x0, x1, y0, y1 = -R, R, min(0, 2 * c[1]), max(0, 2 * c[1])
        k = min(0.62 * spec.width / (2 * R), 7.0 / (2 * R))
        margin = 1.1
    elif strip:
        w = sc.strip_width
        far = sc.screen_distance if sc.screen_distance is not None else w + max(0.9 * w, 0.4 * R)
        end_y = exit_p[1] + (far - w) * math.tan(total)
        x0, x1 = 0.0, w
        ys = [0.0, end_y]
        if not st and (show.center or show.radius) and R < 2.2 * abs(far):
            ys.append(c[1])
        k = (spec.width - lead - (2.0 if sc.screen_distance else 0.8)) / far
        k = min(k, 7.5 / max(max(ys) - min(ys), 1e-9))
        margin = 1.0
        y0, y1 = min(ys), max(ys)
    else:
        x0, x1 = 0.0, (R if sc.region == "half_plane" else sc.strip_width)
        y0, y1 = min(0, 2 * c[1]), max(0, 2 * c[1])
        k = min((spec.width - lead - 0.9) / max(x1, R), 7.0 / (2 * R))
        margin = 0.9
    v = View(k)
    edge = 0.0 if sc.region != "plane" else margin
    a = (v(x0, 0)[0] - edge, k * y0 - margin)
    b = (v(x1, 0)[0] + (margin if sc.region != "strip" else 0), k * y1 + margin)
    sk.tint(a, b)
    sk.field(a, b, out)
    if sc.region != "plane":
        sk.stroke((0, a[1]), (0, b[1]), "B", "semithick")
        if sc.region == "strip":
            sk.stroke((b[0], a[1]), (b[0], b[1]), "B", "semithick")
            sk.measure((0, b[1] + 0.3), (b[0], b[1] + 0.3), length_label(sk, "\\ell", sc.strip_width, sc.length_unit))
    text = r"$\vec{B}$" if spec.symbolic or sc.field is None else rf"$B = {sk.q(sc.field, 'T')}$"
    corner_y = a[1] + 0.12 if turn > 0 or sc.region == "plane" else b[1] - 0.12
    low = corner_y == a[1] + 0.12
    with part("magnetic_field"):
        if strip and label_size(text)[0] > b[0] - a[0] - 0.2:          # a thin strip: beside it
            sk.write((b[0] + 0.12, corner_y), text, "south west" if low else "north west", "B")
        else:
            sk.write((b[0] - 0.12, corner_y), text, "south east" if low else "north east", "B")
    path = [v(*on(total * i / 120)) for i in range(121)]
    start = (0.0, 0.0)
    if sc.region == "plane":
        if st:
            _launch(sk, sc, start)
            return sk
        with part("trajectory"):
            sk.path(path, "path")
            for f in (0.12, 0.62):
                sk.flow(path, "path", f)
        with part("particle"):
            sk.charge(start, sc.particle.q > 0, 0.13)
            sk.tag(start, sk.name(sc.particle.symbol), "below" if turn > 0 else "above", distance=0.2)
    else:
        begin = (-lead + 0.2, 0)
        _launch(sk, sc, begin, up=turn < 0 and r["half"])
        if st:
            with part("axis"):
                sk.stroke((begin[0] + 1.2, 0), (0, 0), "help", "thin", "dashed")
            sk.tag(start, "$O$", "above right" if turn < 0 else "below right")
            return _strip_screen(sk, sc, spec, r, v, k, None) if strip and sc.screen_distance else sk
        with part("trajectory", "path_before"):
            sk.path([(begin[0] + 0.13, 0), start], "path")
        with part("trajectory"):
            if wanted("trajectory", show.trajectory):
                sk.path(path, "path")
                sk.flow(path, "path", 0.55 if strip else 0.72)
                if r["half"]:
                    tail = [v(0, 2 * c[1]), (-1.6, k * 2 * c[1])]
                    sk.path(tail, "path")
                    sk.flow(tail, "path", 0.75)
        sk.tag(start, "$O$", "below left" if turn > 0 else "above left")
    centre = v(*c)
    visible = a[1] - 0.4 <= centre[1] <= b[1] + 0.4
    if wanted("center", show.center) and visible:
        with part("center", "C"):
            sk.point(centre, 0.05)
            sk.tag(centre, "$C$", "left" if sc.region != "plane" else "right")
    label = "$R$" if spec.symbolic else length_label(sk, "R", R, sc.length_unit)
    if strip and spec.results and label_size(label)[0] > k * sc.strip_width:
        label = "$R$"                                    # its value goes with the results
        sk.results.append(length_label(sk, "R", R, sc.length_unit))
    with part("radius"):
        if wanted("radius", show.radius) and visible:
            where = v(*on(0.42 * total if not strip else total)) if sc.region != "plane" else v(*on(2.4))
            sk.stroke(centre, where, "help", "semithick", "dashed")
            m = ((centre[0] + where[0]) / 2, (centre[1] + where[1]) / 2)
            n = unit_vector(-(where[1] - centre[1]), where[0] - centre[0])
            if strip and n[0] < 0:
                n = (-n[0], -n[1])
            sk.place_text([((m[0] + 0.1 * n[0] * g, m[1] + 0.1 * n[1] * g), toward((n[0] * g, n[1] * g))) for g in (1, -1)],
                          label, "\\small")
            if strip:
                sk.stroke(centre, start, "help", "semithick", "dashed")
                text = r"$\theta$" if spec.symbolic else rf"$\theta = {sk.n(math.degrees(total))}^\circ$"
                base = -90 if turn > 0 else 90
                sk.angle(centre, base, base + turn * math.degrees(total), min(1.0, 0.3 * k * R), text)
    if wanted("vectors", show.vectors):
        thin = strip and k * R * math.sin(total) < 1.6          # one force is enough in a thin strip
        for t in ([0.0] if thin else [0.0, 0.62 * total] if sc.region != "plane" else [0.0, 1.35]):
            if t == 0.0 and sc.region != "plane":
                sk.vector(start, (0, turn), 0.8, r"$\vec{F}$", "force")
                continue
            p, q = v(*on(t)), (math.cos(t), turn * math.sin(t))
            if not strip:
                sk.vector(p, q, 1.0, r"$\vec{v}$", "velocity")
            sk.vector(p, (centre[0] - p[0], centre[1] - p[1]), 0.8, r"$\vec{F}$", "force")
    if strip:
        _strip_screen(sk, sc, spec, r, v, k, (exit_p, u, total))
    if r["half"]:
        out_p = v(0, 2 * c[1])
        with part("points", "S"):
            sk.point(out_p, 0.06)
            sk.tag(out_p, "$S$", "above left" if turn > 0 else "below left")
        text = "$OS = 2R$" if spec.symbolic else length_label(sk, "OS", 2 * R, sc.length_unit)
        sk.measure((-0.45, 0), (-0.45, out_p[1]), text)
    if sc.speed is None:
        sk.result("v", r["v"], "m/s")
    if r["v"] and r["B"]:
        q, m = abs(sc.particle.q), sc.particle.m
        sk.result("F", q * r["v"] * r["B"], "N")
        sk.result("T", 2 * math.pi * m / (q * r["B"]), "s")
        sk.result("B", r["B"] if "field" in r["computed"] else None, "T")
    if r["v"] is not None:
        sk.result("E_c", 0.5 * sc.particle.m * r["v"] ** 2 / e.E_CHARGE, "eV")
    return sk


def _strip_screen(sk: Sketch, sc: s.MagneticScene, spec: Any, r: Dict[str, Any], v: View, k: float, path: Any) -> Sketch:
    """After the strip: the straight path, the deviation, the screen and the deflection."""
    w = sc.strip_width
    far = sc.screen_distance
    turn = r["turn"]
    if path is not None:
        exit_p, u, total = path
        length = (far - w) / math.cos(total) if far is not None else max(0.9 * w, 0.4 * r["R"]) / math.cos(total)
        tip = (exit_p[0] + length * u[0], exit_p[1] + length * u[1])
        tail = [v(*exit_p), v(*tip)]
        with part("trajectory", "path_after"):
            sk.path(tail, "path")
            sk.flow(tail, "path", 0.6)
        with part("points", "S"):
            sk.point(v(*exit_p), 0.05)
            sk.tag(v(*exit_p), "$S$", "above left" if turn > 0 else "below left", distance=0.12)
        p = v(*exit_p)
        reach = min(1.5, 0.75 * k * length)
        with part("axis"):
            sk.stroke(p, (p[0] + reach + 0.2, p[1]), "help", "thin", "dashed")
        text = r"$\theta$"
        sk.angle(p, 0, turn * math.degrees(total), reach * 0.8, text)
    if far is not None:
        x = v(far, 0)[0]
        y = turn * k * r["Dm"] if r["Dm"] is not None else 0.0
        lo, hi = min(0, y) - 0.6, max(0, y) + 0.6
        with part("screen"):
            sk.stroke((x, lo), (x, hi), "black", "line width=1.6pt")
        with part("screen", "screen_name"):
            sk.write((x, hi + 0.05), sk.t("screen"), "south")
        with part("axis"):
            sk.stroke((0, 0), (x, 0), "help", "thin", "dashed")
        if path is not None:
            with part("trajectory", "impact"):
                sk.point((x, y), 0.07, "path")
            with part("screen_deflection"):
                sk.measure((x + 0.35, 0), (x + 0.35, y), length_label(sk, "D_m", r["Dm"], sc.length_unit), "right")
        low = sk.bounds().y0 - 0.35
        sk.measure((0, low), (x, low), length_label(sk, "D", far, sc.length_unit))
    return sk


# ============================================================================ spectrograph

def draw_spectrograph(spec: s.ChargedParticleSpec) -> Sketch:
    sc: s.SpectrographScene = spec.scene
    sk = Sketch(spec, WORDS)
    _given_particle(sk, *sc.ions)
    r = e.spectrograph(spec)
    st, side = spec.statement, r["side"]
    big = max(row["R"] for row in r["rows"])
    k = min((spec.width - 2.2) / (2 * big), 4.6 / big)
    span = 2 * big * k
    x0, x1 = (-1.1, span + 1.1) if side > 0 else (-span - 1.1, 1.1)
    depth = big * k + 0.75
    sk.tint((x0, -depth), (x1, 0))
    sk.field((x0, -depth), (x1, 0), r["out"])
    slit = 0.09
    det0, det1 = side * 0.45, side * (span + 0.6)
    with part("detector"):
        sk.raw(rf"\fill[{sk.color('metal')}] {pt((det0, 0))} rectangle {pt((det1, 0.12))};")
    with part("wall"):
        for a, b in ((x0, -slit), (slit, x1)):
            sk.stroke((a, 0), (b, 0), "black", "line width=1.2pt")
    sk.tag((0, 0), "$O$", "below left" if side > 0 else "below right")
    text = r"$\vec{B}$" if spec.symbolic or sc.field is None else rf"$B = {sk.q(sc.field, 'T')}$"
    with part("magnetic_field"):
        sk.write((x1 - 0.12 if side < 0 else x0 + 0.12, -depth + 0.12), text, "south east" if side < 0 else "south west", "B")
    if wanted("source", sc.show.source):
        up = max(1.5, 0.75 + 0.42 * len(sc.ions))
        with part("plates"):
            for a, b in ((-0.75, -slit), (slit, 0.75)):
                sk.stroke((a, up), (b, up), "black", "line width=1.2pt")
        with part("source"):
            sk.raw(rf"\filldraw[fill={sk.color('metal')}, draw=black, thin] {pt((-0.45, up + 0.25))} rectangle {pt((0.45, up + 0.75))};")
            sk._register([(-0.45, up + 0.25), (0.45, up + 0.25), (0.45, up + 0.75), (-0.45, up + 0.75)], closed=True)
        with part("source", "source_name"):
            sk.write((-0.55 * side, up + 0.5), sk.t("source"), "east" if side > 0 else "west")
        with part("trajectories", "beam"):
            sk.stroke((0, up + 0.25), (0, 0), "path", "thick")
            sk.flow([(0, up), (0, 0)], "path", 0.55)
        name = sk.val("U", sc.accelerating_voltage, "V") if sc.accelerating_voltage or spec.symbolic else ""
        sk.measure((-0.95 * side, 0), (-0.95 * side, up), name) if name else None
        plus = sc.ions[0].q > 0
        with part("signs"):
            for y, positive in ((up, plus), (0.0, not plus)):
                sk.write((-0.6 * side, y + (0.17 if y else 0.2)), "$+$" if positive else "$-$", "center", "plus" if positive else "minus")
    else:
        sk.vector((0, 1.2), (0, -1), 1.0, r"$\vec{v}$", "velocity")
    if st:
        with part("detector", "detector_name"):
            sk.write((det1, 0.17), sk.t("detector"), "south east" if side > 0 else "south west")
        return sk
    rows = sorted(r["rows"], key=lambda row: row["R"])
    for i, row in enumerate(rows):
        R = row["R"] * k
        arc = [(side * R * (1 - math.cos(math.pi * t / 90)), -R * math.sin(math.pi * t / 90)) for t in range(91)]
        role = ("path", "second", "third", "fourth")[i]
        with part("trajectories"):
            if wanted(f"trajectory_{i + 1}", sc.show.trajectories, "trajectories"):
                with part(f"trajectory_{i + 1}"):
                    sk.line(arc, sk.series(i))
                    sk.flow(arc, role if not sk.mono else "black", 0.35)
    for i, row in enumerate(rows):
        R = row["R"] * k
        role = ("path", "second", "third", "fourth")[i]
        a = math.radians(90 + 14 * i)
        p = (side * R * (1 - math.cos(a)), -R * math.sin(a))
        inward = unit_vector(side * R - p[0], -p[1])
        with part("ions", f"ion_{i + 1}"):
            sk.tag(p, sk.name(row["name"]), "above" if inward[1] > 0.7 else "left", role)
        x = side * 2 * R
        with part("impacts", f"impact_{i + 1}"):
            sk.point((x, 0), 0.07, role)
        if sc.show.impacts:
            index = f"_{{{i + 1}}}" if len(rows) > 1 else ""
            y = 0.42 + 0.42 * i
            with part("dimensions", "extension_lines"):
                sk.stroke((x, 0.12), (x, y + 0.1), "help", "very thin", register=False)
            text = f"$OI{index} = 2R{index}$" if spec.symbolic else length_label(sk, f"OI{index}", 2 * row["R"], sc.length_unit)
            with part("dimensions", f"diameter_{i + 1}"):
                sk.raw(rf"\draw[rc dim, {sk.color(role)}] {pt((0, y))} -- {pt((x, y))};")
                sk._register([(0, y), (x, y)])
                sk.place_text([((x * f, y + 0.02), "south") for f in (0.5, 0.35, 0.65)], text, "\\small", options=sk._text_color(role))
            sk.tag((x, 0), f"$I{index}$", "below right" if (i == len(rows) - 1) == (side > 0) else "below left", role)
            if row["v"]:
                sk.result(f"v{index}", row["v"], "m/s")
    return sk


# ============================================================================ velocity selector

def draw_selector(spec: s.ChargedParticleSpec) -> Sketch:
    sc: s.SelectorScene = spec.scene
    sk = Sketch(spec, WORDS)
    _given_particle(sk, sc.particle)
    r = e.velocity_selector(spec)
    st = spec.statement
    L, d = r["length"], r["gap"]
    lead, tail = 2.5, 3.4
    k = (spec.width - lead - tail) / L
    ky = min(k, 4.4 / d)
    if d * ky < 2.4:
        ky = 2.4 / d
    H = d * ky / 2

    def v(x: float, y: float) -> tuple:
        return (lead + k * x, ky * y)

    a, b = v(0, -d / 2), v(L, d / 2)
    sk.tint(a, b)
    if wanted("magnetic_field", sc.show.fields):
        sk.field(a, b, r["bz"] > 0, 0.8)
    top = sc.positive_plate == "top"
    sk.plate(v(0, d / 2), v(L, d / 2), top, 1)
    sk.plate(v(0, -d / 2), v(L, -d / 2), not top, -1)
    with part("axis"):
        sk.stroke((0.2, 0), (b[0] + 1.4, 0), "help", "thin", "dashed")
    if not st:
        ends = []
        for i, row in enumerate(r["rows"]):
            role = ("path", "second", "third", "fourth")[i]
            with part("trajectories", f"trajectory_{i + 1}"):
                points = [v(*p) for p in row["points"]]
                sk.line(points, sk.series(i))
                end = points[-1]
                if row["hit"] is None:
                    leaves = end[1]
                    u = unit_vector(k, row["slope"] * ky)
                    tip = (end[0] + 1.3 * u[0], end[1] + 1.3 * u[1])
                    sk.line([end, tip], sk.series(i))
                    sk.flow([end, tip], role if not sk.mono else "black", 0.6)
                    end = tip
                else:
                    sk.point(end, 0.07, role)
                if r["v_sel"] is None or spec.symbolic:
                    base = r["v_sel"] or 1.0
                    text = "$v = E/B$" if abs(row["v"] / base - 1) < 1e-9 else "$v > E/B$" if row["v"] > base else "$v < E/B$"
                else:
                    text = f"$v = {sk.q(row['v'], 'm/s')}$"
                if row["hit"] is None:
                    ends.append([end[1], end, text, role, leaves])
                else:
                    way = 1 if end[1] > 0 else -1
                    sk.place_text([((end[0], end[1] + 0.4 * way), "south" if way > 0 else "north")], text, "\\small",
                                  options=sk._text_color(role))
        # the names of the speeds, one under the other beside the ends of the paths
        ends.sort(key=lambda item: item[4])
        room = 0.42 * text_factor()
        for n in range(1, len(ends)):
            ends[n][0] = max(ends[n][0], ends[n - 1][0] + room)
        if ends:
            shift = sum(item[1][1] - item[0] for item in ends) / len(ends)
            x = max(item[1][0] for item in ends) + 0.12
            with part("speeds"):
                for y, _, text, role, _ in ends:
                    sk.write((x, y + shift), text, "west", role)
    p = sc.particle
    at = (0.35, 0)
    with part("particle"):
        sk.charge(at, p.q > 0, 0.13)
        sk.tag(at, sk.name(p.symbol), "above", distance=0.2)
    sk.vector((0.48, 0), (1, 0), 1.05, r"$\vec{v}$", "velocity", side="above")
    if sc.show.forces and not st:
        q = v(0.13 * L, 0)
        up = 1 if r["sign"] * r["ey"] > 0 else -1
        size = min(0.95, 0.62 * H)
        sk.vector(q, (0, up), size, r"$\vec{F}_E$", "E")
        other = -up if r["opposed"] else up
        if r["opposed"]:
            sk.vector(q, (0, other), size, r"$\vec{F}_B$", "B")
        else:
            sk.vector((q[0] + 0.45, 0), (0, other), size, r"$\vec{F}_B$", "B")
    data = [r"$\vec{E}$" if spec.symbolic or r["E"] is None else f"$E = {sk.q(r['E'], 'V/m')}$",
            r"$\vec{B}$" if spec.symbolic or sc.field is None else f"$B = {sk.q(sc.field, 'T')}$"]
    if sc.voltage is not None and not spec.symbolic:
        data[0] = f"$U = {sk.q(sc.voltage, 'V')}$"
    if spec.symbolic:
        xe = b[0] - 0.35
        y = 0.8 * H if top else -0.8 * H
        sk.vector((xe, y), (0, r["ey"]), 0.8, data[0], "E", side="left")
        sk.write((a[0] + 0.1, H - 0.1), data[1], "north west", "B")
    else:
        with part("data"):
            sk.write(((a[0] + b[0]) / 2, H + 0.42), "\\quad ".join(data), "south")
    if sc.gap is not None or spec.symbolic:
        sk.measure((a[0] - 0.3, -H), (a[0] - 0.3, H), length_label(sk, "d", sc.gap, sc.length_unit))
    if sc.length is not None and not spec.symbolic:
        sk.measure((a[0], -H - 0.6), (b[0], -H - 0.6), length_label(sk, "L", sc.length, sc.length_unit))
    if r["opposed"]:
        sk.result("v = E/B", r["v_sel"], "m/s")
    if st and sc.speeds and not spec.symbolic:
        sk.given(*[f"$v{f'_{j}' if len(sc.speeds) > 1 else ''} = {sk.q(v, 'm/s')}$" for j, v in enumerate(sc.speeds, 1)])
    return sk


# ============================================================================ cyclotron

def draw_cyclotron(spec: s.ChargedParticleSpec) -> Sketch:
    sc: s.CyclotronScene = spec.scene
    sk = Sketch(spec, WORDS)
    _given_particle(sk, sc.particle)
    r = e.cyclotron(spec)
    st = spec.statement
    R = min(0.33 * spec.width, 3.9)
    g = 0.32                                   # half of the gap
    out = sc.direction == "out"
    for way in (1, -1):
        arc = [(way * (g + R * math.cos(math.radians(t))), R * math.sin(math.radians(t))) for t in range(-90, 91, 3)]
        color = sk.color("zone")
        with part("dees"):
            sk.raw(rf"\fill[{color}] " + " -- ".join(pt(p) for p in arc) + " -- cycle;")
            sk.path(arc, "black", "thick", closed=True)

    def inside(x: float, y: float) -> bool:
        return abs(x) > g + 0.12 and math.hypot(abs(x) - g, y) < R - 0.15

    from ...drafting.drawing import Box

    sk.tints.append((Box(-R - g, -R, -g, R), sk.color("zone")))
    sk.tints.append((Box(g, -R, R + g, R), sk.color("zone")))
    sk.field((-R - g, -R), (R + g, R), out, 0.8, inside)
    name_y = 0.86 * R
    with part("dees", "dee_names"):
        sk.write((-g - 0.2, name_y), "$D_1$", "north east")
        sk.write((g + 0.2, name_y), "$D_2$", "north west")
    turn = -1.0 if (sc.particle.q > 0) == out else 1.0
    if not st and wanted("trajectory", sc.show_trajectory):
        # half circles joined by the crossings of the gap; first towards the right
        y, way, points = 0.0, 1, [(0.0, 0.0)]
        for rel in r["radii"]:
            rad = 0.93 * R * rel
            start = (way * g, y)
            centre = (start[0], y + turn * way * rad) if way > 0 else (start[0], y - turn * rad)
            a0 = math.atan2(start[1] - centre[1], start[0] - centre[0])
            points.append(start)
            points += [(centre[0] + rad * math.cos(a0 + turn * math.pi * i / 40),
                        centre[1] + rad * math.sin(a0 + turn * math.pi * i / 40)) for i in range(1, 41)]
            y, way = points[-1][1], -way
        points.append((way * g, y))
        # the source sits off the centre, so that the last turns are centred in the dees
        ys = [p[1] for p in points]
        shift = (max(ys) + min(ys)) / 2
        points = [(p[0], p[1] - shift) for p in points]
        with part("trajectory"):
            sk.path(points, "path", "thick")
            for f in (0.3, 0.55, 0.8, 0.97):
                sk.flow(points, "path", f)
            origin = points[0]
    else:
        origin = (0.0, 0.0)
    with part("particle"):
        sk.charge(origin, sc.particle.q > 0, 0.12)
        sk.tag(origin, sk.name(sc.particle.symbol), "below", distance=0.16)
    # the generator above the dees
    top = R + 0.9
    with part("circuit", "wires"):
        sk.path([(-g - 0.35, math.sqrt(max(R * R - 0.35 ** 2, 0))), (-g - 0.35, top), (-0.26, top)], "black", "thick")
        sk.path([(g + 0.35, math.sqrt(max(R * R - 0.35 ** 2, 0))), (g + 0.35, top), (0.26, top)], "black", "thick")
    with part("circuit"):
        sk.element("source", (-0.3, top), (0.3, top))
    text = "$u(t)$" if spec.symbolic or sc.voltage is None else rf"$U_{{\max}} = {sk.q(sc.voltage, 'V')}$"
    with part("voltage"):
        sk.write((0, top + 0.32), text, "south")
    text = r"$\vec{B}$" if spec.symbolic or sc.field is None else f"$B = {sk.q(sc.field, 'T')}$"
    with part("magnetic_field"):
        sk.write((R + g - 0.2, -R + 0.1), text, "south west", "B")
    if not spec.symbolic and sc.radius is not None:
        a = math.radians(-50)
        tip = (-(g + R * math.cos(a)), R * math.sin(a))
        with part("radius"):
            sk.stroke((-g, 0), tip, "help", "semithick", "dashed")
            sk.tag(tip, length_label(sk, "R", sc.radius, sc.length_unit), "below left", distance=0.06)
    sk.result("f", r.get("f"), "Hz")
    sk.result("v_{\\max}", r.get("v"), "m/s")
    if r.get("energy"):
        sk.result("E_{\\max}", r["energy"] / e.E_CHARGE, "eV")
    return sk


# ============================================================================ Hall effect

def draw_hall(spec: s.ChargedParticleSpec) -> Sketch:
    sc: s.HallScene = spec.scene
    sk = Sketch(spec, WORDS)
    r = e.hall(spec)
    st = spec.statement
    narrow = spec.width < 11
    lead = 1.15 if narrow else 1.7
    W = 0.56 * spec.width
    H = 2.9
    x0, x1 = 0.0, W
    sk.tint((x0, -H / 2), (x1, H / 2), "zone")
    sk.field((x0, -H / 2 + 0.35), (x1, H / 2 - 0.35), r["bz"] > 0, 0.85)
    with part("plate"):
        sk.line([(x0, -H / 2), (x1, -H / 2), (x1, H / 2), (x0, H / 2)], "black, thick", closed=True)
    # the current
    ix = r["ix"]
    left, right = x0 - lead, x1 + lead
    with part("current", "wires"):
        sk.stroke((left, 0), (x0, 0), "current", "thick")
        sk.stroke((x1, 0), (right, 0), "current", "thick")
    a, b = ((left, 0), (x0, 0)) if ix > 0 else ((x1, 0), (right, 0))
    a2, b2 = ((x1, 0), (right, 0)) if ix > 0 else ((left, 0), (x0, 0))
    with part("current"):
        for p, q in ((a, b), (a2, b2)):
            p, q = (p, q) if ix > 0 else (q, p)
            sk.flow([p, q], "current", 0.5)
    with part("current"):
        sk.write((x1 + 0.08, 0.12) if narrow else (left + 0.8, 0.12), sk.val("I", sc.current, "A"),
                 "south west" if narrow else "south", "current")
    if sc.material:
        with part("material"):
            sk.write((x0 + 0.12, -H / 2 - 0.08), sk.name(sc.material), "north west")
    # edges and voltmeter
    xv = x1 + lead - 0.75
    top_plus = r["top_positive"]
    with part("circuit", "voltmeter_wires"):
        sk.path([(W * 0.8, H / 2), (W * 0.8, H / 2 + 0.55), (xv + 1.35, H / 2 + 0.55), (xv + 1.35, 0.3)], "black", "semithick")
        sk.path([(W * 0.8, -H / 2), (W * 0.8, -H / 2 - 0.55), (xv + 1.35, -H / 2 - 0.55), (xv + 1.35, -0.3)], "black", "semithick")
    with part("circuit", "voltmeter"):
        sk.element("meter:V", (xv + 1.35, 0.32), (xv + 1.35, -0.32))
    text = sk.val("U_H", r["U"], "V") if not st or sc.hall_voltage else "$U_H$"
    with part("circuit", "voltmeter"):
        sk.write((xv + 1.7, 0), text, "west")
    if not st:
        count = 7
        with part("signs"):
            for y, plus in ((H / 2 - 0.16, top_plus), (-H / 2 + 0.16, not top_plus)):
                for i in range(count):
                    x = (i + 0.5) * W / count
                    sk.write((x, y), "$+$" if plus else "$-$", "center", "plus" if plus else "minus", "\\footnotesize")
        positive = sc.carriers == "holes"
        go = ix if positive else -ix
        c = (0.36 * W, 0.0)
        with part("carrier"):
            sk.charge(c, positive, 0.15)
            sk.tag(c, "$e^+$" if positive else "$e^-$", "below" if r["push"] > 0 else "above", distance=0.2)
        sk.vector((c[0] + go * 0.15, 0), (go, 0), min(1.0, 0.24 * W), r"$\vec{v}$", "velocity", side="above" if r["push"] < 0 else "below")
        sk.vector((c[0], 0.15 * r["push"]), (0, r["push"]), 0.72, r"$\vec{F}_B$", "force")
        xe = 0.7 * W
        down = -1 if top_plus else 1
        sk.vector((xe, -down * 0.6), (0, down), 1.2, r"$\vec{E}_H$", "E")
    text = r"$\vec{B}$" if spec.symbolic or sc.field is None else f"$B = {sk.q(sc.field, 'T')}$"
    with part("magnetic_field"):
        sk.write((x0 + 0.05, H / 2 + 0.12), text, "south west", "B")
    if sc.width_of_plate is not None and not spec.symbolic:
        sk.measure((x0 - 0.3, -H / 2), (x0 - 0.3, H / 2), length_label(sk, "a", sc.width_of_plate, sc.length_unit))
    data = []
    if sc.thickness is not None and not spec.symbolic:
        data.append(length_label(sk, "b", sc.thickness, sc.length_unit))
    if sc.density is not None and not spec.symbolic:
        data.append(f"$n = {sk.n(sc.density)}\\,\\mathrm{{m^{{-3}}}}$")
    if data:
        with part("data"):
            sk.write((W / 2 - 0.4, -H / 2 - 0.62), "\\quad ".join(data), "north")
    sk.result("n", r["n"] if sc.density is None else None, "m^{-3}")
    sk.result("v", r.get("v"), "m/s")
    return sk


DRAW = {"deflection": draw_deflection, "magnetic": draw_magnetic, "spectrograph": draw_spectrograph,
        "velocity_selector": draw_selector, "cyclotron": draw_cyclotron, "hall": draw_hall}


@register
class ChargedParticleTool(PhysicsTool):
    name = "charged_particle"
    reads_tikz = True
    aliases = ("lorentz_force", "particle_in_field", "mass_spectrometer", "electron_deflection", "cyclotron",
               "hall_effect")
    domain = "physics"
    layout_strategy = "width"
    layout_width_field = "width"
    summary = ("Charged particles in electric and magnetic fields: deflection between plates and on a screen, circles "
               "in a magnetic field, mass spectrograph, velocity selector, cyclotron and Hall effect, with speeds, "
               "radii and deflections computed.")
    spec_model = s.ChargedParticleSpec

    def figure(self, spec: s.ChargedParticleSpec) -> str:
        return DRAW[spec.scene.type](spec).done()

    def values(self, spec: s.ChargedParticleSpec) -> Dict[str, Any]:
        return getattr(e, spec.scene.type)(spec)["facts"]
