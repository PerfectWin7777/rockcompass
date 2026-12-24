"""The ``electrical_plan`` tool: the installation drawn on the plan, with its links and its legend."""

import math
from typing import Any, Dict, List, Tuple

from ...registry import register
from .._base import BaseTool
from .._installation import HouseSketch, label_size, physical
from ..building_plan.engine import room_inner
from ..building_plan.tool import _Plan
from . import engine as e
from .schema import LIGHTS, SOCKETS, ElectricalPlanSpec

NAMES = {"light": "light point", "board": "distribution board", "cooker_socket": "cooker socket"}


def circuit_name(text: str) -> str:
    """``C2`` for the circuit 2; a name of the user's as it is."""
    return f"C{text}" if text.isdigit() else text


class Plan:
    """One figure being drawn."""

    def __init__(self, spec: ElectricalPlanSpec) -> None:
        self.spec = spec
        self.sk = HouseSketch(spec, {"cooker socket": "prise 32 A (cuisson)", "two-pole switch": "interrupteur bipolaire", "circuit of the board": "circuit du tableau"})
        self.plan = _Plan(spec.building())
        p = self.plan
        side = 1.5 if spec.dimensions else 0.0
        p.k = min((spec.width - side) / (p.maxx - p.minx + spec.exterior_wall), 3.2)
        p.d = self.sk
        self.items = e.placed(spec, p.k)
        self.scale = min(1.0, max(0.75, p.k / 1.3))
        self.places: Dict[str, Tuple[float, float]] = {}

    def spot(self, item: e.Placed) -> Tuple[float, float]:
        """The point of the paper where a symbol is drawn: a little inside the room for those that stand off the wall."""
        x, y = self.plan.P(item.x, item.y)
        if item.angle is None or item.kind in SOCKETS:
            return x, y
        off = {"board": 0.13, "wall_light": 0.32, "data_socket": 0.2, "television_socket": 0.2, "bell": 0.2, "two_way_switch": 0.32, "intermediate_switch": 0.36}.get(item.kind, 0.14) * self.scale
        if item.kind in ("data_socket", "television_socket", "bell") and abs(math.cos(math.radians(item.angle))) > 0.7:
            off += 0.1
        a = math.radians(item.angle)
        return x + off * math.cos(a), y + off * math.sin(a)

    def link(self, a: Tuple[float, float], b: Tuple[float, float], bend: float) -> None:
        """A dashed curve from a switch to a light, from one symbol to the other."""
        d = math.dist(a, b)
        if d < 0.6:
            return
        u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
        c = ((a[0] + b[0]) / 2 - bend * d * u[1], (a[1] + b[1]) / 2 + bend * d * u[0])
        points = [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * c[0] + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * c[1] + t * t * b[1])
                  for t in [i / 40 for i in range(41)]]
        s = self.scale
        points = [p for p in points if math.dist(p, a) > 0.2 * s and math.dist(p, b) > 0.22 * s]
        self.sk.line(points, "black, line width=0.6pt, dash dot" if self.sk.mono else "blue!70!black, line width=0.6pt, dashed")

    def draw(self) -> HouseSketch:
        spec, sk, plan = self.spec, self.sk, self.plan
        plan.walls()
        plan.openings()
        where = {id(i): self.spot(i) for i in self.items}
        by = {i.ref: i for i in self.items if i.kind in LIGHTS}
        if spec.show_links:
            seen = set()
            for ref, lights in e.controlled(self.items).items():
                start = next(i for i in self.items if i.ref == ref)
                chain: List[Any] = [start]
                rest = [by[r] for r in lights]
                double = start.kind == "double_switch"
                while rest:
                    here = where[id(chain[0] if double and len(chain) == 2 else chain[-1])]
                    near = min(rest, key=lambda q: math.dist(where[id(q)], here))
                    rest.remove(near)
                    key = frozenset((here, where[id(near)]))
                    if key not in seen:
                        seen.add(key)
                        self.link(here, where[id(near)], 0.13)
                    chain.append(near)
        labels = []
        for i in self.items:
            p = where[id(i)]
            keep = sk.plan_symbol(i.kind, p, 90.0 if i.angle is None else i.angle, self.scale)
            rows = []
            if spec.show_references and i.ref:
                rows.append(sk.t(i.ref))
            if i.circuit:
                rows.append(sk.t(circuit_name(i.circuit)))
            if rows:
                labels.append((i, p, keep, "~".join(rows)))
        # names after every symbol, so that each finds a free place
        for i, p, keep, text in labels:
            near = 0.16 if i.kind not in LIGHTS else 0.24
            a = math.radians(i.angle if i.angle is not None else 45.0)
            u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
            spots = []
            for along, across in ((0.2, 0.26), (0.2, -0.26), (keep, 0.0), (0.4, 0.3), (0.4, -0.3), (0.1, 0.4), (0.1, -0.4), (0.7, 0.2), (0.7, -0.2)):
                q = (p[0] + along * u[0] + across * n[0], p[1] + along * u[1] + across * n[1])
                dx, dy = q[0] - p[0], q[1] - p[1]
                spots.append((q, ("west" if dx > 0 else "east") if abs(dx) >= abs(dy) else ("south" if dy > 0 else "north")))
            if i.angle is None:
                spots = [((p[0] + near, p[1]), "west"), ((p[0] - near, p[1]), "east"), ((p[0], p[1] + near), "south"), ((p[0], p[1] - near), "north"),
                         ((p[0] + near, p[1] + 0.2), "west"), ((p[0] - near, p[1] + 0.2), "east"), ((p[0] + near, p[1] - 0.2), "west"),
                         ((p[0] - near, p[1] - 0.2), "east")]
            sk.place_text(spots, text, "\\scriptsize")
        if spec.show_room_names:
            for r in spec.rooms:
                x0, y0, x1, y1 = room_inner(plan.spec, r, plan.ws)
                spots = [(plan.P(x0 + (x1 - x0) * fx, y0 + (y1 - y0) * fy), "center") for fx, fy in (
                    (0.5, 0.5), (0.5, 0.68), (0.5, 0.32), (0.5, 0.8), (0.5, 0.2), (0.35, 0.65), (0.65, 0.35), (0.35, 0.35), (0.65, 0.65), (0.3, 0.5),
                    (0.7, 0.5), (0.3, 0.8), (0.7, 0.8), (0.3, 0.2), (0.7, 0.2))]
                sk.place_text(spots, rf"~\textbf{{{sk.t(r.name)}}}~", "\\footnotesize")
        if spec.dimensions:
            plan.dimensions()
        if spec.legend:
            self.legend()
        return sk

    def legend(self) -> None:
        """The symbols and their names, in columns under the plan."""
        spec, sk = self.spec, self.sk
        kinds: List[str] = list(spec.legend) if isinstance(spec.legend, list) else []
        if not kinds:
            for i in self.items:
                if i.kind not in kinds:
                    kinds.append(i.kind)
        if not kinds:
            return
        box = sk.bounds()
        texts = [sk.t(NAMES.get(k, k.replace("_", "-", 1).replace("_", " ") if k in ("two_way_switch", "two_pole_switch") else k.replace("_", " ")))
                 for k in kinds]
        texts = [sk.t("two-way switch") if k == "two_way_switch" else sk.t("two-pole switch") if k == "two_pole_switch" else t for k, t in zip(kinds, texts)]
        cell = max(label_size(t, "\\footnotesize")[0] for t in texts) + 1.25
        columns = max(1, min(len(kinds), int((max(spec.width, box.x1 - box.x0) + 0.3) / cell)))
        row = max(physical(0.62), 0.72)
        plan = self.plan
        foot = plan.P(0, plan.miny - spec.exterior_wall / 2)[1]
        low = min(box.y0, foot) - 0.6
        for j, (k, t) in enumerate(zip(kinds, texts)):
            x, y = box.x0 + (j % columns) * cell + 0.35, low - (j // columns) * row
            at = (x, y - 0.24) if k in SOCKETS else (x + 0.2, y) if k == "wall_light" else (x, y)
            sk.plan_symbol(k, at, 0.0 if k == "wall_light" else 90.0, 0.9)
            sk.put_text((x + 0.5, y), t, "west", "\\footnotesize")
        circuits = sorted({i.circuit for i in self.items if i.circuit}, key=lambda c: (len(c), c))
        if circuits:
            names = ", ".join(sk.t(circuit_name(c)) for c in circuits)
            y = low - ((len(kinds) - 1) // columns + 1) * row
            sk.put_text((box.x0 + 0.15, y), f"{names}{'~:' if spec.language == 'fr' else ':'} {sk.t('circuit of the board')}", "west", "\\footnotesize")


@register
class ElectricalPlanTool(BaseTool):
    name = "electrical_plan"
    reads_tikz = True
    aliases = ("house_electrical_plan", "architectural_wiring_plan", "installation_plan", "plan_electrique", "lighting_plan", "socket_plan")
    domain = "engineering"
    layout_strategy = "width"
    layout_clear_labels = True
    layout_width_field = "width"
    summary = ("Electrical plan of a dwelling: lights, switches, sockets, board and detectors with their symbols on the plan of the rooms, dashed links "
               "from the switches to their lights, legend and counts. Places not given are found: switches at the doors, sockets spread.")
    spec_model = ElectricalPlanSpec

    def to_tikz(self, spec: ElectricalPlanSpec) -> str:
        return Plan(spec).draw().done()

    def facts(self, spec: ElectricalPlanSpec) -> Dict[str, Any]:
        return e.facts(spec)
