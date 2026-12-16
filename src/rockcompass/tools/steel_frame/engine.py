"""Geometry and statics of the ``steel_frame`` tool (no drawing here).

Pitched truss of span L, n panels and rise f: bottom joints at x_i = i L / n,
top joints at y_i = f (1 - |2 x_i / L - 1|). Pratt diagonals work in tension under
gravity and the verticals in compression: with parallel chords the diagonals
fall towards mid-span, in a pitched truss they rise towards the ridge. Howe
diagonals go the other way and work in compression. A Warren truss has parallel chords, its top joints at mid-panel and no
verticals.

Joints are numbered from left to right, the bottom joint before the top one
at the same abscissa. Members are numbered bottom chord, top chord,
verticals, diagonals, each family from left to right.

Member forces come from the method of joints: two equilibrium equations per
joint, solved together with the three reactions of a pin (left) and a
roller (right). A positive force is a tension.
"""

import math
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from ..steel_profile.catalog import parse
from .schema import SteelFrameSpec

Point = Tuple[float, float]
FAMILY_ORDER = ["bottom_chord", "top_chord", "verticals", "diagonals", "rafters", "columns"]
FAMILY_NAMES = {"top_chord": "top chord", "bottom_chord": "bottom chord", "verticals": "verticals",
                "diagonals": "diagonals", "columns": "columns", "rafters": "rafters"}


class FrameError(ValueError):
    """A frame that cannot be built or solved."""


@dataclass
class Member:
    a: int
    b: int
    family: str


@dataclass
class Frame:
    nodes: List[Point] = field(default_factory=list)
    members: List[Member] = field(default_factory=list)
    rise: float = 0.0
    eaves: float = 0.0                    # height of the bottom chord (0 for a truss alone)
    supports: List[int] = field(default_factory=list)    # truss: pin, roller; portal frame: column feet
    top_nodes: List[int] = field(default_factory=list)

    def length(self, m: Member) -> float:
        (xa, ya), (xb, yb) = self.nodes[m.a], self.nodes[m.b]
        return math.hypot(xb - xa, yb - ya)


class _Builder:
    def __init__(self):
        self.nodes: List[Point] = []
        self.members: List[Tuple[int, int, str]] = []

    def add(self, p: Point) -> int:
        p = (round(p[0], 9), round(p[1], 9))
        for i, q in enumerate(self.nodes):
            if abs(p[0] - q[0]) < 1e-7 and abs(p[1] - q[1]) < 1e-7:
                return i
        self.nodes.append(p)
        return len(self.nodes) - 1

    def link(self, a: int, b: int, family: str) -> None:
        self.members.append((a, b, family))


def rise_of(spec: SteelFrameSpec) -> float:
    if spec.shape == "parallel":
        return spec.depth
    if spec.rise:
        return spec.rise
    return spec.span / 2 * math.tan(math.radians(spec.slope or 15))


def build_frame(spec: SteelFrameSpec) -> Frame:
    b = _Builder()
    L, n = spec.span, spec.panels
    y0 = spec.column_height if spec.structure == "portal_frame" else 0.0
    rise = rise_of(spec)
    xs = [L * i / n for i in range(n + 1)]
    tops: List[int] = []
    if spec.truss == "none":
        left, ridge, right = b.add((0, y0)), b.add((L / 2, y0 + rise)), b.add((L, y0))
        b.link(left, ridge, "rafters")
        b.link(ridge, right, "rafters")
        tops = [left, ridge, right]
        ends = [left, right]
    elif spec.truss == "warren":
        bots = [b.add((x, y0)) for x in xs]
        tops = [b.add(((xs[i] + xs[i + 1]) / 2, y0 + rise)) for i in range(n)]
        for i in range(n):
            b.link(bots[i], bots[i + 1], "bottom_chord")
            b.link(bots[i], tops[i], "diagonals")
            b.link(tops[i], bots[i + 1], "diagonals")
        for i in range(n - 1):
            b.link(tops[i], tops[i + 1], "top_chord")
        ends = [bots[0], bots[n]]
    else:
        if spec.shape == "pitched":
            tops = [b.add((x, y0 + rise * (1 - abs(2 * x / L - 1)))) for x in xs]
        else:
            tops = [b.add((x, y0 + rise)) for x in xs]
        bots = [b.add((x, y0)) for x in xs]
        for i in range(n):
            b.link(tops[i], tops[i + 1], "top_chord")
            b.link(bots[i], bots[i + 1], "bottom_chord")
        for i in range(1, n):
            b.link(bots[i], tops[i], "verticals")
        if spec.shape == "parallel":           # end verticals
            b.link(bots[0], tops[0], "verticals")
            b.link(bots[n], tops[n], "verticals")
        first, last = (1, n - 1) if spec.shape == "pitched" else (0, n)
        for i in range(first, last):
            left = (i + 0.5) < n / 2
            # Pratt: diagonals in tension under gravity. With parallel chords they fall towards mid-span;
            # under the sloping chords of a pitched truss they rise towards the ridge. Howe: the other way.
            falls = (spec.truss == "pratt") == (spec.shape == "parallel")
            if falls:                      # top joint on the outer side, falls towards mid-span
                b.link(tops[i], bots[i + 1], "diagonals") if left else b.link(tops[i + 1], bots[i], "diagonals")
            else:                          # bottom joint on the outer side, rises towards mid-span
                b.link(bots[i], tops[i + 1], "diagonals") if left else b.link(bots[i + 1], tops[i], "diagonals")
        ends = [bots[0], bots[n]]
    feet: List[int] = []
    if spec.structure == "portal_frame":
        for x, top in ((0.0, ends[0]), (L, ends[1])):
            foot = b.add((x, 0.0))
            b.link(foot, top, "columns")
            feet.append(foot)

    # number the joints from left to right, bottom first
    order = sorted(range(len(b.nodes)), key=lambda i: (round(b.nodes[i][0], 6), b.nodes[i][1]))
    new = {old: k for k, old in enumerate(order)}
    frame = Frame(nodes=[b.nodes[i] for i in order], rise=rise, eaves=y0)

    def mid_x(m):
        return (b.nodes[m[0]][0] + b.nodes[m[1]][0]) / 2

    for a, c, fam in sorted(b.members, key=lambda m: (FAMILY_ORDER.index(m[2]), round(mid_x(m), 6))):
        a, c = sorted((new[a], new[c]))
        frame.members.append(Member(a, c, fam))
    frame.supports = [new[i] for i in (feet if feet else ends)]
    frame.top_nodes = sorted({new[i] for i in tops})
    return frame


# --------------------------------------------------------------------------- statics
@dataclass
class Statics:
    loads: Dict[int, Tuple[float, float]]           # joint -> (Fx, Fy), kN
    reactions: Dict[int, Tuple[float, float]]       # joint -> (Rx, Ry)
    forces: List[float]                             # per member, + tension


def joint_loads(spec: SteelFrameSpec, frame: Frame) -> Dict[int, Tuple[float, float]]:
    out: Dict[int, List[float]] = {}
    if spec.panel_point_load:
        P = spec.panel_point_load
        for j in frame.top_nodes:
            x = frame.nodes[j][0]
            over_support = abs(x) < 1e-7 or abs(x - spec.span) < 1e-7
            out.setdefault(j, [0.0, 0.0])[1] -= P / 2 if over_support else P
    for load in spec.loads:
        if load.node > len(frame.nodes):
            raise FrameError(f"load on joint {load.node}: this frame has joints 1 to {len(frame.nodes)} "
                             f"(see show.node_numbers)")
        v = out.setdefault(load.node - 1, [0.0, 0.0])
        v[0] += load.fx
        v[1] += load.fy
    return {j: (v[0], v[1]) for j, v in out.items() if abs(v[0]) > 1e-12 or abs(v[1]) > 1e-12}


def solve(spec: SteelFrameSpec, frame: Frame) -> Optional[Statics]:
    """Method of joints for a truss on a pin (left) and a roller (right); None without loads."""
    if spec.structure != "truss" or not (spec.loads or spec.panel_point_load):
        return None
    loads = joint_loads(spec, frame)
    nj, nm = len(frame.nodes), len(frame.members)
    pin, roller = frame.supports
    A = np.zeros((2 * nj, nm + 3))
    rhs = np.zeros(2 * nj)
    for k, m in enumerate(frame.members):
        (xa, ya), (xb, yb) = frame.nodes[m.a], frame.nodes[m.b]
        L = math.hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / L, (yb - ya) / L
        # tension pulls joint a towards b and joint b towards a
        A[2 * m.a, k], A[2 * m.a + 1, k] = ux, uy
        A[2 * m.b, k], A[2 * m.b + 1, k] = -ux, -uy
    A[2 * pin, nm], A[2 * pin + 1, nm + 1], A[2 * roller + 1, nm + 2] = 1, 1, 1
    for j, (fx, fy) in loads.items():
        rhs[2 * j] -= fx
        rhs[2 * j + 1] -= fy
    if A.shape[0] != A.shape[1] or np.linalg.matrix_rank(A) < A.shape[1]:
        raise FrameError("this truss is not statically determinate, so its member forces are not computed")
    x = np.linalg.solve(A, rhs)
    return Statics(loads=loads, reactions={pin: (x[nm], x[nm + 1]), roller: (0.0, x[nm + 2])},
                   forces=[float(v) for v in x[:nm]])


# --------------------------------------------------------------------------- facts
def _r(v: float, d: int = 3) -> float:
    v = round(v, d)
    return 0.0 if v == 0 else v


def member_name(frame: Frame, k: int) -> str:
    m = frame.members[k]
    return f"b{k + 1} ({m.a + 1}-{m.b + 1})"


def facts(spec: SteelFrameSpec) -> Dict[str, Any]:
    frame = build_frame(spec)
    out: Dict[str, Any] = {"units": "m, kN, kg", "structure": spec.structure, "span_m": spec.span}
    if spec.shape == "pitched":
        out["rise_m"] = _r(frame.rise)
        out["slope_deg"] = _r(math.degrees(math.atan2(frame.rise, spec.span / 2)), 2)
    else:
        out["depth_m"] = _r(frame.rise)
    if spec.structure == "portal_frame":
        out["column_height_m"] = spec.column_height
        out["ridge_height_m"] = _r(spec.column_height + (frame.rise if spec.shape == "pitched" else frame.rise))
        out["column_bases"] = spec.base
    out["number_of_joints"] = len(frame.nodes)
    out["number_of_members"] = len(frame.members)
    groups: Dict[str, List[float]] = {}
    for m in frame.members:
        groups.setdefault(m.family, []).append(frame.length(m))
    per: Dict[str, Any] = {}
    total = 0.0
    for fam in FAMILY_ORDER:
        if fam not in groups:
            continue
        lengths = groups[fam]
        entry: Dict[str, Any] = {"count": len(lengths), "lengths_m": sorted({_r(v) for v in lengths}),
                                 "total_length_m": _r(sum(lengths))}
        name = getattr(spec.profiles, fam, None)
        prof = parse(name) if name else None
        if prof:
            mass = prof.properties()["mass_kg_m"] * sum(lengths)
            entry.update({"section": prof.designation, "mass_kg": _r(mass, 1)})
            total += mass
        elif name:
            entry["section"] = name
        per[FAMILY_NAMES[fam]] = entry
    out["members"] = per
    if total:
        out["total_mass_kg"] = _r(total, 1)
    if spec.structure == "truss":
        j, m = len(frame.nodes), len(frame.members)
        out["determinacy"] = {"members_m": m, "joints_j": j, "reactions_r": 3,
                              "m_plus_r_equals_2j": m + 3 == 2 * j,
                              "verdict": "statically determinate" if m + 3 == 2 * j else
                              ("statically indeterminate" if m + 3 > 2 * j else "mechanism")}
        out["supports"] = {f"joint {frame.supports[0] + 1}": "pin", f"joint {frame.supports[1] + 1}": "roller"}
    st = solve(spec, frame)
    if st:
        out["sign_convention"] = "member forces in kN, positive in tension, negative in compression"
        out["joint_loads_kN"] = {f"joint {j + 1}": {"Fx": _r(fx), "Fy": _r(fy)} for j, (fx, fy) in sorted(st.loads.items())}
        out["total_load_kN"] = {"Fx": _r(sum(v[0] for v in st.loads.values())),
                                "Fy": _r(sum(v[1] for v in st.loads.values()))}
        pin, roller = frame.supports
        out["reactions_kN"] = {f"joint {pin + 1} (pin)": {"Rx": _r(st.reactions[pin][0]), "Ry": _r(st.reactions[pin][1])},
                               f"joint {roller + 1} (roller)": {"Ry": _r(st.reactions[roller][1])}}
        out["member_forces_kN"] = {member_name(frame, k): _r(v) for k, v in enumerate(st.forces)}
        tens = max(range(len(st.forces)), key=lambda k: st.forces[k])
        comp = min(range(len(st.forces)), key=lambda k: st.forces[k])
        if st.forces[tens] > 1e-9:
            out["max_tension_kN"] = {"member": member_name(frame, tens), "force": _r(st.forces[tens])}
        if st.forces[comp] < -1e-9:
            out["max_compression_kN"] = {"member": member_name(frame, comp), "force": _r(st.forces[comp])}
        scale = max(1e-9, max(abs(v) for v in st.forces))
        out["zero_force_members"] = [member_name(frame, k) for k, v in enumerate(st.forces) if abs(v) < 1e-6 * scale]
    return out
