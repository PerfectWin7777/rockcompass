"""Computations of the ``magnetic_field`` tool.

Wires: Biot-Savart for infinite wires; the field lines are level curves of
the vector potential. Coils: exact sums of circular loops with complete
elliptic integrals; the field lines are level curves of the flux. Magnets:
their poles as spread magnetic charges (the usual model outside a magnet).
"""

import math
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from ...errors import SpecError
from .._physics import LENGTH, MU_0, contour, require, sig
from . import schema as s

Point = Tuple[float, float]


# -- wires ------------------------------------------------------------------------------------

class WireField:
    def __init__(self, scene: s.WiresScene) -> None:
        self.pos = np.array([w.at for w in scene.wires], dtype=float)
        self.i = np.array([(w.current or 1.0) * (1 if w.direction == "out" else -1) for w in scene.wires])
        self.metres = LENGTH[scene.length_unit]

    def one(self, k: int, x: float, y: float) -> np.ndarray:
        dx, dy = (x - self.pos[k, 0]) * self.metres, (y - self.pos[k, 1]) * self.metres
        r2 = dx * dx + dy * dy
        return MU_0 * self.i[k] / (2 * math.pi * r2) * np.array([-dy, dx]) if r2 > 0 else np.zeros(2)

    def B(self, x: float, y: float, skip: Optional[int] = None) -> np.ndarray:
        return sum((self.one(k, x, y) for k in range(len(self.i)) if k != skip), np.zeros(2))

    def potential(self, X: np.ndarray, Y: np.ndarray) -> np.ndarray:
        """The vector potential (up to a constant), in units of mu0 / 2 pi."""
        total = np.zeros_like(X)
        for p, i in zip(self.pos, self.i):
            total -= i * np.log(np.maximum(np.hypot(X - p[0], Y - p[1]), 1e-9))
        return total


def wires_box(sc: s.WiresScene) -> Tuple[Point, Point]:
    points = [w.at for w in sc.wires] + [p.at for p in sc.points]
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    span = max(max(xs) - min(xs), max(ys) - min(ys)) or 4.0
    pad = 0.6 * span
    x_range = sc.x_range or (min(xs) - pad, max(xs) + pad)
    y_range = sc.y_range or (min(ys) - pad, max(ys) + pad)
    return tuple(x_range), tuple(y_range)


def wire_lines(field: WireField, box, count: int) -> List[List[Point]]:
    """Field lines, oriented along the field, evenly spaced in flux."""
    (x0, x1), (y0, y1) = box
    span = max(x1 - x0, y1 - y0)
    xs, ys = np.linspace(x0, x1, 240), np.linspace(y0, y1, max(40, int(240 * (y1 - y0) / (x1 - x0))))
    A = field.potential(*np.meshgrid(xs, ys))
    strongest = np.abs(field.i).max()
    step = strongest * math.log(0.55 / 0.05) / count
    # one level passes 0.05 span from the strongest wire
    k = int(np.argmax(np.abs(field.i)))
    p = field.pos[k]
    start = float(field.potential(np.array([p[0] + 0.05 * span]), np.array([p[1]]))[0])
    lo, hi = float(A.min()), float(A.max())
    limit = strongest * abs(math.log(0.045))
    lines = []
    for n in range(-60, 61):
        level = start + n * step
        if not lo < level < hi or abs(n) * step > 6 * limit:
            continue
        for line in contour(A, xs, ys, level):
            near = min(math.hypot(q[0] - w[0], q[1] - w[1]) for q in line[::3] for w in field.pos)
            size = max(max(q[0] for q in line) - min(q[0] for q in line), max(q[1] for q in line) - min(q[1] for q in line))
            if near < 0.032 * span or size < 0.06 * span:
                continue
            m = len(line) // 2
            b = field.B(*line[m])
            if (line[m + 1][0] - line[m - 1][0]) * b[0] + (line[m + 1][1] - line[m - 1][1]) * b[1] < 0:
                line = line[::-1]
            lines.append(line)
    return lines


def wires(spec: s.MagneticFieldSpec) -> Dict[str, Any]:
    sc: s.WiresScene = spec.scene
    if not spec.qualitative:
        require(False, **{f"current of wire {i + 1}": w.current for i, w in enumerate(sc.wires)})
    field = WireField(sc)
    names = [w.label or (f"I_{i + 1}" if len(sc.wires) > 1 else "I") for i, w in enumerate(sc.wires)]
    facts: Dict[str, Any] = {
        "scene": "wires", "length_unit": sc.length_unit,
        "wires": [{"name": n, "current_A": w.current, "direction": w.direction,
                   "field_turns": "counterclockwise" if w.direction == "out" else "clockwise"}
                  for n, w in zip(names, sc.wires)],
        "formulas": {"field": "B = mu0 I / (2 pi r)", "force_per_metre": "F/L = mu0 I1 I2 / (2 pi d)"}}
    points = []
    for i, p in enumerate(sc.points):
        b = field.B(*p.at)
        row: Dict[str, Any] = {"name": p.label or f"P_{i + 1}", "at": list(p.at),
                               "angle_deg": sig(math.degrees(math.atan2(b[1], b[0])))}
        if not spec.qualitative:
            row.update({"Bx_T": sig(b[0]), "By_T": sig(b[1]), "B_T": sig(math.hypot(*b)),
                        "contributions": [{"from": names[k], "B_T": sig(math.hypot(*field.one(k, *p.at)))}
                                          for k in range(len(names))]})
        points.append(row)
    if points:
        facts["points"] = points
    forces = []
    for i in range(len(sc.wires)):
        for j in range(i + 1, len(sc.wires)):
            d = math.dist(sc.wires[i].at, sc.wires[j].at) * field.metres
            row = {"between": [names[i], names[j]],
                   "kind": "attraction" if field.i[i] * field.i[j] > 0 else "repulsion"}
            if not spec.qualitative:
                row["force_per_metre_N"] = sig(MU_0 * abs(field.i[i] * field.i[j]) / (2 * math.pi * d))
            forces.append(row)
    if forces:
        facts["forces"] = forces
    return {"field": field, "names": names, "facts": facts}


# -- coils ------------------------------------------------------------------------------------

def elliptic(m: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """Complete elliptic integrals K and E of the parameter m = k^2, by the arithmetic-geometric mean."""
    m = np.clip(np.asarray(m, dtype=float), 0.0, 1 - 1e-14)
    a, b = np.ones_like(m), np.sqrt(1 - m)
    total, power = 0.5 * m, 0.5
    for _ in range(40):
        a, b, c = (a + b) / 2, np.sqrt(a * b), (a - b) / 2
        power *= 2
        total = total + power * c * c
        if np.max(np.abs(c)) < 1e-16:
            break
    K = math.pi / (2 * a)
    return K, K * (1 - total)


class CoilField:
    """Coaxial circular loops along x; each coil is a set of loops spread over its length."""

    def __init__(self, scene: s.CoilsScene) -> None:
        f = self.metres = LENGTH[scene.length_unit]
        loops = []
        for c in scene.coils:
            n = 1 if c.length == 0 else min(80, max(12, c.turns))
            total = c.turns * (c.current or 1.0) * (1 if c.top_current == "out" else -1)
            for k in range(n):
                x = c.position + (0 if n == 1 else ((k + 0.5) / n - 0.5) * c.length)
                loops.append((x * f, c.radius * f, total / n))
        self.loops = loops

    def flux(self, X: np.ndarray, R: np.ndarray) -> np.ndarray:
        """r A (the flux through the circle of radius r, over 2 pi)."""
        r = np.maximum(np.abs(R) * self.metres, 1e-12)
        x = X * self.metres
        total = np.zeros_like(x)
        for x0, a, i in self.loops:
            m = 4 * a * r / ((a + r) ** 2 + (x - x0) ** 2)
            K, E = elliptic(m)
            total += MU_0 * i / math.pi / np.sqrt(m) * np.sqrt(a * r) * ((1 - m / 2) * K - E)
        return total

    def B(self, px: float, py: float) -> np.ndarray:
        """(Bx, By) in the plane of the figure, in T."""
        x, r = px * self.metres, abs(py) * self.metres
        bx = br = 0.0
        for x0, a, i in self.loops:
            z = x - x0
            if r < 1e-9 * a:
                bx += MU_0 * i * a * a / (2 * (a * a + z * z) ** 1.5)
                continue
            q = math.sqrt((a + r) ** 2 + z * z)
            low = (a - r) ** 2 + z * z
            K, E = (float(v) for v in elliptic(np.array(4 * a * r / (q * q))))
            c = MU_0 * i / (2 * math.pi * q)
            bx += c * (K + (a * a - r * r - z * z) / low * E)
            br += c * z / r * (-K + (a * a + r * r + z * z) / low * E)
        return np.array([bx, math.copysign(br, br * py) if py else 0.0])


def coils(spec: s.MagneticFieldSpec) -> Dict[str, Any]:
    sc: s.CoilsScene = spec.scene
    if not spec.qualitative:
        require(False, **{f"current of coil {i + 1}": c.current for i, c in enumerate(sc.coils)})
    field = CoilField(sc)
    mu = sc.core_permeability or 1.0
    facts: Dict[str, Any] = {"scene": "coils", "length_unit": sc.length_unit, "coils": [],
                             "formulas": {"loop": "B = mu0 N I / (2 R) at the centre",
                                          "solenoid": "B = mu0 n I, n = N / L, inside a long solenoid",
                                          "short_solenoid": "B = mu0 N I / sqrt(L^2 + 4 R^2) at the centre",
                                          "right_hand": "the field leaves by the north face"}}
    f = LENGTH[sc.length_unit]
    for i, c in enumerate(sc.coils):
        right = c.top_current == "out"
        row: Dict[str, Any] = {"kind": "solenoid" if c.length > 0 else ("flat coil" if c.turns > 1 else "loop"),
                               "north_face": "right" if right else "left"}
        if c.length > 0:
            row["length_to_diameter"] = sig(c.length / (2 * c.radius))
        if not spec.qualitative:
            alone = CoilField(s.CoilsScene(coils=[c], length_unit=sc.length_unit))
            row["B_centre_T"] = sig(abs(float(alone.B(c.position, 0)[0])) * mu)
            if c.length > 0:
                n = c.turns / (c.length * f)
                row["turns_per_metre"] = sig(n)
                row["B_long_solenoid_T"] = sig(MU_0 * n * c.current * mu)
                row["self_inductance_H"] = sig(MU_0 * mu * c.turns ** 2 * math.pi * (c.radius * f) ** 2 / (c.length * f))
        facts["coils"].append(row)
    if len(sc.coils) == 1 and not spec.qualitative:
        c = sc.coils[0]
        facts["B_written"] = {"value_T": sig(sc.per_ampere_turn(sc.used) * c.turns * c.current),
                              "formula": {"flat": "loop", "long": "solenoid", "exact": "short_solenoid"}[sc.used]}
    if sc.points and not spec.qualitative:
        facts["points"] = []
        for i, p in enumerate(sc.points):
            b = field.B(*p.at)
            facts["points"].append({"name": p.label or f"P_{i + 1}", "Bx_T": sig(b[0]), "By_T": sig(b[1]),
                                    "B_T": sig(math.hypot(*b))})
    if len(sc.coils) > 1 and not spec.qualitative:
        middle = sum(c.position for c in sc.coils) / len(sc.coils)
        facts["B_in_the_middle_T"] = sig(abs(float(field.B(middle, 0)[0])))
    return {"field": field, "facts": facts}


def coil_lines(field: CoilField, sc: s.CoilsScene, box, count: int) -> List[List[Point]]:
    """Field lines of the upper half plane, oriented, evenly spaced across the middle of the first coil."""
    (x0, x1), (_, y1) = box
    c = sc.coils[0]
    pad = 1.6 * (x1 - x0)          # lines that leave the frame close far away: a wider grid keeps them whole
    xs = np.unique(np.concatenate([np.linspace(x0, x1, 260), x0 - pad * np.linspace(0, 1, 40) ** 2,
                                   x1 + pad * np.linspace(0, 1, 40) ** 2]))
    top = max(y1, 1e-9)
    ys = np.unique(np.concatenate([np.linspace(1e-4 * top, top, 200), top + 2 * pad * np.linspace(0, 1, 40) ** 2]))
    F = field.flux(*np.meshgrid(xs, ys))
    if c.length > 0:                       # the axis is drawn too, and the turns are left free
        radii = [c.radius * 0.72 * (j + 1) / count for j in range(count)]
    else:
        radii = [c.radius * 0.97 * (j + 0.5) / count for j in range(count)]
    levels = [float(field.flux(np.array([c.position]), np.array([r]))[0]) for r in radii]
    lines = []
    for level in sorted(set(levels), key=abs):
        for line in contour(F, xs, ys, level):
            if len(line) < 6:
                continue
            m = len(line) // 2
            b = field.B(*line[m])
            if (line[m + 1][0] - line[m - 1][0]) * b[0] + (line[m + 1][1] - line[m - 1][1]) * b[1] < 0:
                line = line[::-1]
            lines.append(line)
    return lines


# -- magnets -----------------------------------------------------------------------------------

class MagnetField:
    """Poles as charges spread over the last part of a bar, or over the ends of a horseshoe's arms."""

    def __init__(self, magnets: List[s.Magnet]) -> None:
        self.charges: List[Tuple[float, float, float]] = []
        self.boxes: List[Tuple[Point, Point, float, float]] = []   # centre, direction, half length, half width
        self.starts: List[Tuple[Point, Point, float]] = []         # place, outward normal, strength
        for m in magnets:
            a = math.radians(m.angle)
            u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))

            def at(p: float, w: float, m: s.Magnet = m, u: Point = u, n: Point = n) -> Point:
                return (m.at[0] + u[0] * p + n[0] * w, m.at[1] + u[1] * p + n[1] * w)

            if m.kind == "bar":
                self.boxes.append((m.at, u, m.length / 2, m.width / 2))
                bars = [(1.0, 1, 0.0), (-1.0, -1, 0.0)]
                half, arm = m.width / 2, 0.36 * m.length
            else:
                w = (m.gap + m.width) / 2
                for sign in (1, -1):
                    self.boxes.append((at(0, sign * w), u, m.length / 2, m.width / 2))
                self.boxes.append((at(-m.length / 2 - m.width / 2, 0), u, m.width / 2, w + m.width / 2))
                bars = [(1.0, 1, w), (-1.0, 1, -w)]
                half, arm = m.width / 2, 0.42 * m.length
            for strength, end, w in bars:
                for i in range(6):
                    for j in range(5):
                        depth = (i / 5) ** 1.6 * arm
                        weight = (1.0 - 0.75 * depth / arm)
                        p = at(end * (m.length / 2 - depth), w + (j / 2 - 1) * half * 0.9)
                        self.charges.append((p[0], p[1], strength * m.strength * weight / 30))
                if strength > 0:      # field lines start around the north pole
                    size = 2 * half + 2 * 0.8 * arm
                    steps = 60
                    for i in range(steps):
                        t = (i + 0.5) / steps * size
                        if t < 0.8 * arm:
                            place, out = at(end * (m.length / 2 - 0.8 * arm + t), w + half), n
                        elif t < 0.8 * arm + 2 * half:
                            place, out = at(end * m.length / 2, w + half - (t - 0.8 * arm)), (u[0] * end, u[1] * end)
                        else:
                            place = at(end * (m.length / 2 - (t - 0.8 * arm - 2 * half)), w - half)
                            out = (-n[0], -n[1])
                        self.starts.append((place, out, m.strength))
        self.q = np.array(self.charges)

    def B(self, x: float, y: float) -> np.ndarray:
        dx, dy = x - self.q[:, 0], y - self.q[:, 1]
        r3 = np.maximum(dx * dx + dy * dy, 1e-4) ** 1.5
        w = self.q[:, 2] / r3
        return np.array([(w * dx).sum(), (w * dy).sum()])

    def inside(self, x: float, y: float) -> bool:
        for c, u, a, b in self.boxes:
            dx, dy = x - c[0], y - c[1]
            if abs(dx * u[0] + dy * u[1]) < a - 1e-6 and abs(-dx * u[1] + dy * u[0]) < b - 1e-6:
                return True
        return False


def magnets_box(sc: s.MagnetsScene) -> Tuple[Point, Point]:
    xs, ys = [], []
    for m in sc.magnets:
        reach = math.hypot(m.length / 2, m.width if m.kind == "bar" else m.gap / 2 + m.width)
        xs += [m.at[0] - reach, m.at[0] + reach]
        ys += [m.at[1] - reach * (0.75 if m.kind == "bar" and len(sc.magnets) == 1 else 1), m.at[1] + reach *
               (0.75 if m.kind == "bar" and len(sc.magnets) == 1 else 1)]
    points = list(sc.needles) + [p.at for p in sc.points]
    xs += [p[0] for p in points]
    ys += [p[1] for p in points]
    pad = 0.45 * (max(ys) - min(ys)) if len(sc.magnets) == 1 else 0.25 * (max(xs) - min(xs))
    return (sc.x_range or (min(xs) - pad, max(xs) + pad)), (sc.y_range or (min(ys) - pad, max(ys) + pad))


def magnet_lines(field: MagnetField, sc: s.MagnetsScene, box) -> List[List[Point]]:
    """Field lines from the north poles, evenly spaced in flux along the pole's outline."""
    (x0, x1), (y0, y1) = box
    span = max(x1 - x0, y1 - y0)
    strongest = max(m.strength for m in sc.magnets)
    lines = []
    for k in range(0, len(field.starts), 60):
        block = field.starts[k:k + 60]
        flux = [max(0.0, float(np.dot(field.B(p[0] + 1e-3 * n[0], p[1] + 1e-3 * n[1]), n))) for p, n, _ in block]
        total = sum(flux)
        if total <= 0:
            continue
        count = max(2, int(round(sc.lines * block[0][2] / strongest)))
        run, j = 0.0, 0
        for i in range(count):
            goal = (i + 0.5) / count * total
            while j < len(block) - 1 and run + flux[j] < goal:
                run += flux[j]
                j += 1
            f = (goal - run) / flux[j] - 0.5 if flux[j] > 0 else 0.0
            other = block[min(j + 1, len(block) - 1)] if f > 0 else block[max(j - 1, 0)]
            (p, n, _), f = block[j], abs(f)
            if other[1] == n:
                p = (p[0] + f * (other[0][0] - p[0]), p[1] + f * (other[0][1] - p[1]))
            q = np.array([p[0] + 0.01 * n[0], p[1] + 0.01 * n[1]])
            points = [p, tuple(q)]
            for _ in range(5000):
                outside = max(x0 - q[0], q[0] - x1, y0 - q[1], q[1] - y1, 0.0)
                h = span / 400 * (1 + 20 * outside / span)

                def d(v: np.ndarray) -> np.ndarray:
                    b = field.B(v[0], v[1])
                    size = math.hypot(b[0], b[1])
                    return b / size if size > 0 else b

                k1 = d(q)
                k2 = d(q + h / 2 * k1)
                k3 = d(q + h / 2 * k2)
                q = q + h * (k1 + 2 * k2 + 2 * k3 + d(q + h * k3)) / 6
                points.append((float(q[0]), float(q[1])))
                if field.inside(q[0], q[1]) or outside > 12 * span:
                    break
            if len(points) > 6:
                lines.append(points)
    return lines


def magnets(spec: s.MagneticFieldSpec) -> Dict[str, Any]:
    sc: s.MagnetsScene = spec.scene
    field = MagnetField(sc.magnets)
    facts: Dict[str, Any] = {"scene": "magnets", "rule": "outside a magnet the field lines go from the north pole to "
                                                         "the south pole; a needle points along the field",
                             "model": "poles as spread magnetic charges: the shape of the lines, not a measured field"}
    for name, places in (("needles", [{"at": p} for p in sc.needles]),
                         ("points", [{"name": p.label or f"P_{i + 1}", "at": p.at} for i, p in enumerate(sc.points)])):
        rows = []
        for item in places:
            b = field.B(*item["at"])
            rows.append({**item, "at": list(item["at"]), "angle_deg": sig(math.degrees(math.atan2(b[1], b[0])))})
        if rows:
            facts[name] = rows
    if len(sc.magnets) == 2 and all(m.kind == "bar" for m in sc.magnets):
        a, b = sc.magnets
        only = MagnetField([a])
        q = np.array(MagnetField([b]).charges)
        force = sum(c * only.B(x, y) for x, y, c in q)
        towards = np.dot(force, np.array(a.at) - np.array(b.at))
        facts["interaction"] = "attraction" if towards > 0 else "repulsion"
    return {"field": field, "facts": facts}


# -- compass ------------------------------------------------------------------------------------

def compass(spec: s.MagneticFieldSpec) -> Dict[str, Any]:
    sc: s.CompassScene = spec.scene
    f = LENGTH[sc.length_unit]
    B, how = sc.coil_field, "given"
    if B is None and None not in (sc.turns, sc.current) and (sc.radius or sc.length):
        if sc.length:
            B, how = MU_0 * sc.turns * sc.current / (sc.length * f), "B = mu0 N I / L (long solenoid)"
        else:
            B, how = MU_0 * sc.turns * sc.current / (2 * sc.radius * f), "B = mu0 N I / (2 R) (flat coil)"
    if sc.deviation is not None:
        found = sc.earth_field * math.tan(math.radians(sc.deviation))
        if B is not None and abs(B / found - 1) > 0.03 and not spec.qualitative:
            raise SpecError(f"The data disagree: the coil's field is {B:.3g} T, but a deviation of {sc.deviation:g} "
                            f"degrees needs {found:.3g} T. Leave out one of them.")
        if B is None:
            B, how = found, "B = B_H tan(deviation)"
    require(spec.qualitative, **{"coil_field (or turns, current and radius or length, or deviation)": B})
    if B is None:
        B = 0.8 * sc.earth_field
    angle = math.degrees(math.atan2(B, sc.earth_field))
    facts: Dict[str, Any] = {"scene": "compass", "turns_towards": sc.coil_direction,
                             "formulas": {"deviation": "tan(theta) = B / B_H", "total": "B_t = sqrt(B^2 + B_H^2)"}}
    if not spec.qualitative:
        facts.update({"coil_field_T": sig(B), "coil_field_from": how, "earth_field_T": sig(sc.earth_field),
                      "deviation_deg": sig(angle), "total_field_T": sig(math.hypot(B, sc.earth_field))})
    return {"B": B, "angle": angle, "facts": facts}
