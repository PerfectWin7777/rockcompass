"""Support reactions of a beam in equilibrium: the three equations of plane statics.

For every beam with at least one load given by its value, the unknown reactions of
its supports (a pin: two forces; a roller: one force across its rolling surface;
a fixed support: two forces and a moment) are found from

    sum of forces along x = 0,   sum of forces along y = 0,   sum of moments = 0.

A beam with exactly three independent unknowns is solved; with more it is
statically indeterminate, with fewer (or a bad arrangement) it is not held.
"""

from typing import Any, Dict, List, Tuple

import numpy as np

from . import schema as s
from .geometry import project_on_segment, v

SIDE_PUSH = {"below": v(0, 1), "above": v(0, -1), "left": v(1, 0), "right": v(-1, 0)}


def support_side(step: s.SupportStep) -> str:
    return step.side or ("left" if step.kind == "fixed" else "below")


def _on_beam(p, beam) -> Tuple[bool, float]:
    t, dist = project_on_segment(p, beam.a, beam.b)
    span = float(np.hypot(*(beam.b - beam.a)))
    return (-1e-6 <= t <= 1 + 1e-6 and dist <= 1e-6 * max(span, 1.0)), t


def solve_beams(scene, config) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    objects = scene.objects
    for beam in [o for o in objects.values() if o.kind == "beam"]:
        span = float(np.hypot(*(beam.b - beam.a)))
        length = beam.step.length_value or span
        k = length / span                             # real length per drawing unit
        e = (beam.b - beam.a) / span

        def real(p):
            return k * (p - beam.a)

        # known loads: (force vector, point of application) and couples
        forces: List[Tuple[np.ndarray, np.ndarray]] = []
        couples: List[float] = []
        loads_found = []
        for o in objects.values():
            if o.kind == "vector" and o.on == beam.id and o.step.kind == "force" and o.value is not None:
                forces.append((o.value * o.d, real(o.point)))
                loads_found.append(o.id)
        for st, data in scene.items:
            if isinstance(st, s.LoadStep) and st.beam == beam.id and st.value is not None:
                f0, f1 = sorted(st.span)
                total = st.value * (f1 - f0) * length
                middle = beam.a + (f0 + f1) / 2 * (beam.b - beam.a)
                forces.append((v(0, -total), real(middle)))
                loads_found.append(st.id)
            if isinstance(st, s.MomentStep) and st.value is not None:
                on, _ = _on_beam(data, beam)
                if on:
                    couples.append(st.value if st.direction == "counterclockwise" else -st.value)
                    loads_found.append(st.id)
        if not loads_found:
            continue
        # unknowns: one column each of [Fx, Fy, M]
        columns, names = [], []
        supports = []
        for o in objects.values():
            if o.kind != "support":
                continue
            on, _ = _on_beam(o.p, beam)
            if not on:
                continue
            supports.append(o)
            r = real(o.p)
            kind = o.step.kind
            if kind in ("pin", "fixed"):
                columns += [[1.0, 0.0, -r[1]], [0.0, 1.0, r[0]]]
                names += [(o.id, "x"), (o.id, "y")]
            if kind == "roller":
                d = SIDE_PUSH[support_side(o.step)]
                columns.append([d[0], d[1], r[0] * d[1] - r[1] * d[0]])
                names.append((o.id, "roller"))
            if kind == "fixed":
                columns.append([0.0, 0.0, 1.0])
                names.append((o.id, "moment"))
        known = np.zeros(3)
        for f, r in forces:
            known += [f[0], f[1], r[0] * f[1] - r[1] * f[0]]
        known[2] += sum(couples)
        entry: Dict[str, Any] = {"length": length, "loads": loads_found, "supports": [o.id for o in supports]}
        A = np.array(columns).T if columns else np.zeros((3, 0))
        rank = np.linalg.matrix_rank(A) if columns else 0
        if len(columns) > 3:
            entry["status"] = "statically indeterminate"
            entry["detail"] = f"{len(columns)} unknown reactions for 3 equations of equilibrium"
        elif len(columns) < 3 or rank < 3:
            entry["status"] = "not in equilibrium"
            entry["detail"] = "the supports cannot hold the beam in every direction"
        else:
            x = np.linalg.solve(A, -known)
            reactions: Dict[str, Dict[str, float]] = {}
            for (sid, what), value in zip(names, x):
                r = reactions.setdefault(sid, {"x": 0.0, "y": 0.0})
                if what == "x":
                    r["x"] += value
                elif what == "y":
                    r["y"] += value
                elif what == "roller":
                    d = SIDE_PUSH[support_side(objects[sid].step)]
                    r["x"] += value * d[0]
                    r["y"] += value * d[1]
                else:
                    r["moment"] = value
            for sid, r in reactions.items():
                r["magnitude"] = float(np.hypot(r["x"], r["y"]))
                for key in list(r):
                    r[key] = round(float(r[key]), 6) + 0.0
            entry["status"] = "solved"
            entry["reactions"] = reactions
        entry["total_load_x"] = round(float(known[0]), 6) + 0.0
        entry["total_load_y"] = round(float(known[1]), 6) + 0.0
        out[beam.id] = entry
    return out
