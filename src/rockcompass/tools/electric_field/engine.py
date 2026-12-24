"""Computations of the ``electric_field`` tool (SI units inside; positions in the scene's length unit)."""

import math
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from ...errors import SpecError
from .._physics import EPS_0, K_COULOMB, LENGTH, contour, require, sig
from . import schema as s

Point = Tuple[float, float]


class ChargeField:
    """Field and potential of point charges."""

    def __init__(self, scene: s.ChargesScene, metres: float):
        self.pos = np.array([c.at for c in scene.charges], dtype=float)
        self.q = np.array([c.q for c in scene.charges], dtype=float)
        self.metres = metres

    def E(self, x: float, y: float, skip: Optional[int] = None) -> np.ndarray:
        """The field (V/m) at a point, without the charge ``skip``."""
        d = (np.array([x, y]) - self.pos) * self.metres
        r = np.hypot(d[:, 0], d[:, 1])
        w = K_COULOMB * self.q / np.where(r > 0, r, math.inf) ** 3
        if skip is not None:
            w[skip] = 0.0
        return (w[:, None] * d).sum(axis=0)

    def one(self, i: int, x: float, y: float) -> np.ndarray:
        """The field of the charge ``i`` alone."""
        d = (np.array([x, y]) - self.pos[i]) * self.metres
        r = math.hypot(d[0], d[1])
        return K_COULOMB * self.q[i] * d / r ** 3 if r > 0 else np.zeros(2)

    def V(self, x: float, y: float) -> float:
        r = np.hypot(x - self.pos[:, 0], y - self.pos[:, 1]) * self.metres
        if (r == 0).any():
            return math.copysign(math.inf, self.q[int(np.argmin(r))])
        return float((K_COULOMB * self.q / r).sum())

    def V_grid(self, X: np.ndarray, Y: np.ndarray) -> np.ndarray:
        total = np.zeros_like(X)
        for p, q in zip(self.pos, self.q):
            total += K_COULOMB * q / (np.maximum(np.hypot(X - p[0], Y - p[1]), 1e-9) * self.metres)
        return total


def charges_box(scene: s.ChargesScene) -> Tuple[Point, Point]:
    """The part of the plane shown."""
    points = [c.at for c in scene.charges] + [p.at for p in scene.probes]
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    span = max(max(xs) - min(xs), max(ys) - min(ys)) or 2.0
    pad = 0.5 * span
    x_range = scene.x_range or (min(xs) - pad, max(xs) + pad)
    y_range = scene.y_range or (min(ys) - pad, max(ys) + pad)
    if scene.y_range is None and scene.x_range is None:
        # not flatter than 3:5, not taller than wide
        w, h = x_range[1] - x_range[0], y_range[1] - y_range[0]
        if h < 0.6 * w:
            middle = (y_range[0] + y_range[1]) / 2
            y_range = (middle - 0.3 * w, middle + 0.3 * w)
        elif h > w:
            middle = (x_range[0] + x_range[1]) / 2
            x_range = (middle - h / 2, middle + h / 2)
    return tuple(x_range), tuple(y_range)


def field_lines(field: ChargeField, count: int, box, charge_radius: float) -> List[Dict[str, Any]]:
    """Field lines as polylines in the direction of the field.

    Lines start evenly around each charge of the sign that holds more charge,
    in proportion to its size, so that every charge gets its share; they are
    followed with a fourth order Runge-Kutta method.
    """
    (x0, x1), (y0, y1) = box
    span = max(x1 - x0, y1 - y0)
    q = field.q
    qmax = np.abs(q).max()
    positive = q[q > 0].sum() >= -q[q < 0].sum()
    sources = [i for i in range(len(q)) if (q[i] > 0) == positive]
    sign = 1.0 if positive else -1.0
    far = 60.0 * span      # lines that leave the frame and come back are followed that far
    h0 = span / 300
    lines = []

    def direction(p: np.ndarray, way: float) -> Optional[np.ndarray]:
        e = field.E(p[0], p[1]) * way
        n = math.hypot(e[0], e[1])
        return e / n if n > 0 else None

    def follow(start: np.ndarray, i: int, way: float) -> Tuple[List[Point], Optional[int]]:
        p = start
        points = [tuple(field.pos[i]), tuple(p)]
        for _ in range(6000):
            outside = max(x0 - p[0], p[0] - x1, y0 - p[1], p[1] - y1, 0.0)
            near = np.hypot(field.pos[:, 0] - p[0], field.pos[:, 1] - p[1])
            h = h0 * (1 + 25 * outside / span) * min(1.0, 0.3 + near.min() / (0.15 * span))
            k1 = direction(p, way)
            if k1 is None:
                return points, None
            k2 = direction(p + 0.5 * h * k1, way)
            k3 = direction(p + 0.5 * h * k2, way) if k2 is not None else None
            k4 = direction(p + h * k3, way) if k3 is not None else None
            if k4 is None:
                return points, None
            p = p + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
            d = np.hypot(field.pos[:, 0] - p[0], field.pos[:, 1] - p[1])
            j = int(np.argmin(d))
            if j != i and d[j] < charge_radius and q[j] * q[i] < 0:
                points.append(tuple(field.pos[j]))
                return points, j
            points.append(tuple(p))
            if outside > far:
                return points, None
        return points, None

    arrived: Dict[int, List[float]] = {}
    for i in sources:
        n = max(2, int(round(count * abs(q[i]) / qmax)))
        others = [j for j in range(len(q)) if j != i]
        offset = math.pi / n
        if others:     # the fan is symmetric about the line to the nearest charge
            j = min(others, key=lambda k: np.hypot(*(field.pos[k] - field.pos[i])))
            offset += math.atan2(*(field.pos[j] - field.pos[i])[::-1])
        for k in range(n):
            a = offset + 2 * math.pi * k / n
            start = field.pos[i] + 0.5 * charge_radius * np.array([math.cos(a), math.sin(a)])
            points, end = follow(start, i, sign)
            if end is not None:
                before = points[-2]
                arrived.setdefault(end, []).append(math.atan2(before[1] - field.pos[end][1],
                                                              before[0] - field.pos[end][0]))
            lines.append({"points": points if positive else points[::-1], "from": i, "to": end})
    # a charge of the other sign that got fewer lines than its share: the rest comes from far away
    for j in range(len(q)):
        if j in sources:
            continue
        n = max(2, int(round(count * abs(q[j]) / qmax)))
        have = sorted(arrived.get(j, []))
        if len(have) >= n or (len(q) == 2 and len(have) >= n - 1):
            continue
        for k in range(n - len(have)):
            if not have:
                a = math.pi / n + 2 * math.pi * k / n
            else:           # in the middle of the widest gap
                gaps = [((have[(m + 1) % len(have)] - have[m]) % (2 * math.pi) or 2 * math.pi, have[m])
                        for m in range(len(have))]
                gap, begin = max(gaps)
                a = begin + gap / 2
                have = sorted([v % (2 * math.pi) for v in have + [a]])
            start = field.pos[j] + 0.5 * charge_radius * np.array([math.cos(a), math.sin(a)])
            points, end = follow(start, j, -sign)
            lines.append({"points": points[::-1] if positive else points, "from": j, "to": end})
    return lines


def equipotentials(field: ChargeField, box, levels: List[float]) -> List[Dict[str, Any]]:
    (x0, x1), (y0, y1) = box
    nx = 260
    ny = max(40, int(nx * (y1 - y0) / (x1 - x0)))
    xs, ys = np.linspace(x0, x1, nx), np.linspace(y0, y1, ny)
    V = field.V_grid(*np.meshgrid(xs, ys))
    top = 50 * max((abs(v) for v in levels), default=1.0) + 1e-300
    V = np.clip(V, -top, top)
    return [{"level": level, "points": line} for level in levels for line in contour(V, xs, ys, level)]


def round_value(x: float) -> float:
    """The nearest 1, 2 or 5 times a power of ten."""
    power = 10.0 ** math.floor(math.log10(abs(x)))
    m = min((1, 2, 5, 10), key=lambda v: abs(v * power - abs(x)))
    return math.copysign(m * power, x)


def default_levels(field: ChargeField, box) -> List[float]:
    """Round potentials whose curves spread over the figure."""
    (x0, x1), (y0, y1) = box
    span = max(x1 - x0, y1 - y0) * field.metres
    top = K_COULOMB * np.abs(field.q).max() / (0.07 * span)
    base = [round_value(top * f) for f in (1.0, 0.5, 0.25, 0.125)]
    base = sorted(set(base))
    out: List[float] = []
    if (field.q > 0).any():
        out += base
    if (field.q < 0).any():
        out += [-v for v in base]
        if (field.q > 0).any():
            out.append(0.0)
    return sorted(out)


def null_points(field: ChargeField, box) -> List[Point]:
    """Where the field vanishes: exact for two charges, searched in the frame for more."""
    q, pos = field.q, field.pos
    if len(q) < 2:
        return []
    if len(q) == 2:
        dist = float(np.hypot(*(pos[1] - pos[0])))
        if q[0] * q[1] > 0:
            p = pos[0] + (pos[1] - pos[0]) / (1.0 + math.sqrt(q[1] / q[0]))
            return [(float(p[0]), float(p[1]))]
        if abs(abs(q[0]) - abs(q[1])) < 1e-9 * np.abs(q).max():
            return []
        small, big = (0, 1) if abs(q[0]) < abs(q[1]) else (1, 0)
        r = dist / (math.sqrt(abs(q[big] / q[small])) - 1.0)
        p = pos[small] + (pos[small] - pos[big]) / dist * r
        return [(float(p[0]), float(p[1]))]
    (x0, x1), (y0, y1) = box
    span = max(x1 - x0, y1 - y0)
    scale = K_COULOMB * np.abs(q).max() / (span * field.metres) ** 2
    found: List[Point] = []
    for gx in np.linspace(x0, x1, 25):
        for gy in np.linspace(y0, y1, 25):
            p = np.array([gx, gy])
            for _ in range(40):
                e = field.E(*p)
                h = span * 1e-6
                jac = np.column_stack([(field.E(p[0] + h, p[1]) - e) / h, (field.E(p[0], p[1] + h) - e) / h])
                try:
                    step = np.linalg.solve(jac, -e)
                except np.linalg.LinAlgError:
                    break
                size = np.hypot(*step)
                p = p + step * min(1.0, 0.1 * span / size if size > 0 else 1.0)
                if size < 1e-9 * span:
                    break
            if not (x0 <= p[0] <= x1 and y0 <= p[1] <= y1) or np.hypot(*field.E(*p)) > 1e-6 * scale:
                continue
            if all(math.hypot(p[0] - a, p[1] - b) > 1e-3 * span for a, b in found):
                found.append((float(p[0]), float(p[1])))
    return found


def names_of(scene: s.ChargesScene) -> List[str]:
    return [c.label if c.label else (f"q_{i + 1}" if len(scene.charges) > 1 else "q") for i, c in enumerate(scene.charges)]


def charges_facts(spec: s.ElectricFieldSpec) -> Dict[str, Any]:
    sc: s.ChargesScene = spec.scene
    q = spec.qualitative
    unit = LENGTH[sc.length_unit]
    field = ChargeField(sc, unit)
    names = names_of(sc)
    facts: Dict[str, Any] = {
        "scene": "charges", "length_unit": sc.length_unit,
        "charges": [{"name": n, "q_C": c.q, "at": list(c.at)} for n, c in zip(names, sc.charges)],
        "total_charge_C": sig(float(field.q.sum())),
        "formulas": {"field": "E = k |q| / r^2", "potential": "V = k q / r", "force": "F = k |q1 q2| / r^2",
                     "k": "8.99e9 N m^2 / C^2"}}
    pairs, forces = [], []
    for i, c in enumerate(sc.charges):
        f = c.q * field.E(*c.at, skip=i)
        if len(sc.charges) > 1:
            forces.append({"on": names[i], "Fx_N": sig(f[0]), "Fy_N": sig(f[1]), "F_N": sig(math.hypot(*f)),
                           "angle_deg": sig(math.degrees(math.atan2(f[1], f[0])))})
        for j in range(i + 1, len(sc.charges)):
            o = sc.charges[j]
            r = math.hypot(c.at[0] - o.at[0], c.at[1] - o.at[1])
            pairs.append({"between": [names[i], names[j]], "distance": sig(r),
                          "F_N": sig(K_COULOMB * abs(c.q * o.q) / (r * unit) ** 2),
                          "potential_energy_J": sig(K_COULOMB * c.q * o.q / (r * unit)),
                          "kind": "repulsion" if c.q * o.q > 0 else "attraction"})
    if q:
        pairs = [{k: p[k] for k in ("between", "kind")} for p in pairs]
        forces = [{k: f[k] for k in ("on", "angle_deg")} for f in forces]
    if pairs:
        facts["pairs"], facts["forces"] = pairs, forces
    probes = []
    for i, p in enumerate(sc.probes):
        e = field.E(*p.at)
        row: Dict[str, Any] = {"name": p.label or f"P_{i + 1}", "at": list(p.at),
                               "angle_deg": sig(math.degrees(math.atan2(e[1], e[0])))}
        if not q:
            row.update({"Ex_V_per_m": sig(e[0]), "Ey_V_per_m": sig(e[1]), "E_V_per_m": sig(math.hypot(*e)),
                        "V_volt": sig(field.V(*p.at)),
                        "contributions": [{"from": names[k], "E_V_per_m": sig(math.hypot(*field.one(k, *p.at)))}
                                          for k in range(len(names))]})
            if p.charge:
                row["force_N"] = sig(abs(p.charge) * math.hypot(*e))
        probes.append(row)
    if probes:
        facts["probes"] = probes
    zero = null_points(field, charges_box(sc))
    if zero:
        facts["field_is_zero_at"] = [[sig(a), sig(b)] for a, b in zero]
    return facts


# -- capacitor ------------------------------------------------------------------------------

def capacitor(spec: s.ElectricFieldSpec) -> Dict[str, Any]:
    sc: s.CapacitorScene = spec.scene
    require(spec.qualitative, voltage=sc.voltage, gap=sc.gap)
    gap = sc.gap if sc.gap is not None else 4.0
    unit = LENGTH[sc.length_unit]
    out: Dict[str, Any] = {"gap": gap, "facts": {}}
    facts: Dict[str, Any] = {"scene": "capacitor", "length_unit": sc.length_unit,
                             "field_direction": f"from the {sc.positive_plate} plate to the other",
                             "formulas": {"field": "E = U / d", "potential": "V = E x (from the negative plate)",
                                          "capacitance": "C = eps0 epsr S / d", "charge": "Q = C U",
                                          "energy": "W = C U^2 / 2"}}
    if sc.voltage is not None and sc.gap is not None:
        E = sc.voltage / (sc.gap * unit)
        out["E"] = E
        facts["field_V_per_m"] = sig(E)
        if sc.area is not None:
            S = sc.area * 1e-4
            C = EPS_0 * sc.relative_permittivity * S / (sc.gap * unit)
            out["C"] = C
            facts.update({"capacitance_F": sig(C), "charge_C": sig(C * sc.voltage),
                          "energy_J": sig(0.5 * C * sc.voltage ** 2)})
        facts["points"] = [{"name": p.label or f"M_{i + 1}", "potential_V": sig(E * p.distance * unit)}
                           for i, p in enumerate(sc.points)] or None
        if facts["points"] is None:
            del facts["points"]
    body = sc.body
    if body is not None:
        # towards the positive plate for a negative charge
        toward_positive = body.q < 0
        side = sc.positive_plate if toward_positive else {"top": "bottom", "bottom": "top", "left": "right",
                                                          "right": "left"}[sc.positive_plate]
        out["force_side"] = side
        facts["electric_force_towards"] = side
        if "E" in out:
            F = abs(body.q) * out["E"]
            out["F"] = F
            facts["electric_force_N"] = sig(F)
            if body.mass is not None:
                P = body.mass * sc.g
                out["P"] = P
                facts["weight_N"] = sig(P)
                if sc.orientation == "horizontal":
                    net = (F if side == "top" else -F) - P
                    facts["net_force_up_N"] = sig(net) if abs(net) > 1e-3 * P else 0.0
                    facts["in_equilibrium"] = abs(net) <= 0.01 * P
                    if side == "top":
                        facts["voltage_for_equilibrium_V"] = sig(P * sc.gap * unit / abs(body.q))
    out["facts"] = facts
    return out


# -- pendulum -------------------------------------------------------------------------------

def pendulum(spec: s.ElectricFieldSpec) -> Dict[str, Any]:
    """tan(alpha) = |q| E / (m g) for a thread, 2 |q| E / (m g) for a uniform rod with the charge at its end."""
    sc: s.PendulumScene = spec.scene
    E = sc.electric_field
    computed: List[str] = []
    if E is None and sc.voltage is not None and sc.gap is not None:
        E = sc.voltage / (sc.gap * LENGTH[sc.length_unit])
        computed.append("electric_field")
    k = 1.0 if sc.support == "thread" else 2.0
    q, m, angle = (abs(sc.charge) if sc.charge is not None else None), sc.mass, sc.angle
    known = [v is not None for v in (q, m, E)]
    if all(known):
        found = math.degrees(math.atan(k * q * E / (m * sc.g)))
        if angle is not None and abs(found - angle) > 0.5 and not spec.qualitative:
            raise SpecError(f"The data disagree: charge, mass and field give an angle of {found:.1f} degrees, "
                            f"not {angle:g}. Leave out one of the four values and it will be computed.")
        if angle is None:
            angle = found
            computed.append("angle")
    elif angle is not None and sum(known) == 2:
        t = math.tan(math.radians(angle))
        if q is None:
            q = t * m * sc.g / (k * E)
            computed.append("charge")
        elif m is None:
            m = k * q * E / (sc.g * t)
            computed.append("mass")
        else:
            E = t * m * sc.g / (k * q)
            computed.append("electric_field")
    elif not spec.qualitative:
        require(False, charge=q, mass=m, electric_field=E, **({} if angle is not None else {"angle": None}))
    positive = (sc.charge > 0) if sc.charge is not None else sc.sign == "+"
    push = (1 if sc.field_direction == "right" else -1) * (1 if positive else -1)
    facts: Dict[str, Any] = {
        "scene": "pendulum", "support": sc.support, "charge_sign": "+" if positive else "-",
        "leans_to": "right" if push > 0 else "left",
        "formulas": {"equilibrium": "P + T + F = 0" if k == 1 else "moments about O: F L cos(a) = P (L/2) sin(a)",
                     "angle": "tan(alpha) = |q| E / (m g)" if k == 1 else "tan(alpha) = 2 |q| E / (m g)"}}
    out = {"angle": angle if angle is not None else 28.0, "push": push, "positive": positive, "q": q, "m": m, "E": E,
           "computed": computed}
    if q is not None and m is not None and E is not None:
        P, F = m * sc.g, q * E
        out.update(P=P, F=F, T=math.hypot(P, F))
        facts.update({"charge_C": sig(q if positive else -q), "mass_kg": sig(m), "field_V_per_m": sig(E),
                      "angle_deg": sig(angle), "weight_N": sig(P), "electric_force_N": sig(F),
                      ("tension_N" if k == 1 else "reaction_at_O_N"): sig(math.hypot(P, F)),
                      "computed": computed})
    out["facts"] = facts
    return out


# -- dipole ---------------------------------------------------------------------------------

def dipole(spec: s.ElectricFieldSpec) -> Dict[str, Any]:
    sc: s.DipoleScene = spec.scene
    p = sc.moment
    if p is None and sc.charge is not None and sc.separation is not None:
        p = sc.charge * sc.separation * LENGTH[sc.length_unit]
    if not spec.qualitative:
        require(False, **{"charge and separation (or moment)": p, "electric_field": sc.electric_field})
    a = math.radians(sc.angle)
    facts: Dict[str, Any] = {
        "scene": "dipole", "angle_deg": sc.angle,
        "turns": "not at all" if abs(math.sin(a)) < 1e-9 else "clockwise" if sc.angle > 0 else "counterclockwise",
        "equilibrium": {"stable": "p along E (0 degrees)", "unstable": "p opposite to E (180 degrees)"},
        "formulas": {"moment": "p = q d", "couple": "C = p E sin(theta)", "energy": "W = -p E cos(theta)"}}
    out: Dict[str, Any] = {"p": p, "facts": facts}
    if p is not None and sc.electric_field is not None:
        E = sc.electric_field
        facts.update({"dipole_moment_C_m": sig(p), "couple_N_m": sig(abs(p * E * math.sin(a))),
                      "energy_J": sig(-p * E * math.cos(a))})
        out["couple"] = abs(p * E * math.sin(a))
        if sc.charge is not None:
            facts["force_on_each_charge_N"] = sig(sc.charge * E)
            out["F"] = sc.charge * E
    return out
