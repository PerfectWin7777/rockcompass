"""The ``electrical_plan`` tool: the installation drawn on the plan, with its links and its legend."""

import math
from typing import Any, Dict, List, Tuple

from ...registry import register
from ...style import POSITIONS, Ready, current, label_font, part, record, restored, wanted, write_label
from .._base import BaseTool
from ...drafting.drawing import Box
from .._installation import HouseSketch, label_size, physical
from .._physics import factor
from ..building_plan.engine import room_inner
from ..building_plan.tool import _Plan
from . import engine as e
from .schema import LIGHTS, SOCKETS, ElectricalPlanSpec

#: The group of a device, for the style.
GROUPS = {"light": ("lights",), "wall_light": ("lights",), "socket": ("sockets",), "double_socket": ("sockets",), "socket_20": ("sockets",),
          "cooker_socket": ("sockets",), "switch": ("switch",), "dimmer": ("switch",), "two_pole_switch": ("switch",), "double_switch": ("switch",),
          "two_way_switch": ("switch",), "intermediate_switch": ("switch",), "push_button": ("switch",)}
NAMES = {"light": "light point", "board": "distribution board", "cooker_socket": "cooker socket"}


def circuit_name(text: str) -> str:
    """``C2`` for the circuit 2; a name of the user's as it is."""
    return f"C{text}" if text.isdigit() else text


class Plan:
    """One figure being drawn."""

    @staticmethod
    def called(kind: str) -> Tuple[str, ...]:
        """The names of a kind of device for the style."""
        return (*GROUPS.get(kind, ()), kind)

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

    def floors(self) -> None:
        """The ground of the rooms, when the style colours it."""
        spec, sk, plan = self.spec, self.sk, self.plan
        for n, r in enumerate(spec.rooms, 1):
            with part("building", "floors", f"floor_{n}", f"floor_{r.name}"):
                look = current(kind="fills")
                for name in (f"floor_{n}", f"floor_{r.name}"):
                    wanted(name, False, "building", "floors")
                color = look.get("fill") or look.get("color")
                if not color or color == "none" or look.get("show") is False:
                    continue
                x0, y0, x1, y1 = room_inner(plan.spec, r, plan.ws)
                p, q = plan.P(x0, y0), plan.P(x1, y1)
                sk.raw(rf"\fill[{color}] ({p[0]:.3f},{p[1]:.3f}) rectangle ({q[0]:.3f},{q[1]:.3f});")
                sk.tints.append((Box(p[0], p[1], q[0], q[1]), color))

    def draw(self) -> HouseSketch:
        spec, sk, plan = self.spec, self.sk, self.plan
        self.floors()
        with part("building"):
            plan.walls()
            plan.openings()
        where = {id(i): self.spot(i) for i in self.items}
        by = {i.ref: i for i in self.items if i.kind in LIGHTS}
        if wanted("links", spec.show_links):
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
                        with part("links", f"link_{ref}"):
                            self.link(here, where[id(near)], 0.13)
                    chain.append(near)
        labels = []
        for i in self.items:
            p = where[id(i)]
            with part("devices", *self.called(i.kind), i.ref or ""):
                keep = sk.plan_symbol(i.kind, p, 90.0 if i.angle is None else i.angle, self.scale)
                if current().get("show") is False:
                    continue
            found = []
            if i.ref and wanted("device_reference", spec.show_references, "labels"):
                found.append((sk.t(i.ref), ("labels", "device_references", i.ref)))
            if i.circuit:
                found.append((sk.t(circuit_name(i.circuit)), ("labels", "circuit_names", f"circuit_{i.circuit}")))
            text = sk.pieces(*found, joint="~")
            if text:
                labels.append((i, p, keep, text, found[0][1] if len(found) == 1 else ("labels", "circuit_names", "device_references", i.ref)))
        # names after every symbol, so that each finds a free place
        for i, p, keep, text, names in labels:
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
            with part("devices", *names):
                look = current(kind="text")
                side = look.get("label_position")
                if side:                                             # the side that the style asks for
                    c = p
                    if i.kind in SOCKETS and i.angle is not None:
                        c = (p[0] + 0.22 * u[0], p[1] + 0.22 * u[1])
                        near = 0.55 if i.kind in ("cooker_socket", "double_socket") else 0.2
                    x, y = (("right" in side) - ("left" in side)) * near * 1.4, (("above" in side) - ("below" in side)) * near * 1.4
                    spots = [((c[0] + x, c[1] + y), POSITIONS[side])]
                sk.place_text(spots, text, "\\scriptsize")
        if wanted("room_names", spec.show_room_names, "labels"):
            for n, r in enumerate(spec.rooms, 1):
                with part("labels", "room_names", f"room_{n}", f"room_{r.name}"):
                    self.room_name(r)
        if wanted("dimensions", spec.dimensions):
            plan.dimensions()
        if wanted("legend", bool(spec.legend)):
            with part("legend", "key"):
                self.legend()
        return sk

    def room_name(self, r: Any) -> None:
        """The name of a room, where it is free, or in the corner that the style asks for."""
        sk, plan = self.sk, self.plan
        x0, y0, x1, y1 = room_inner(plan.spec, r, plan.ws)
        text = rf"~\textbf{{{sk.t(r.name)}}}~"
        look = current(kind="text")
        if isinstance(look.get("label"), str) and look.get("label_bold") is not False:
            record(r.name)
            text = Ready(rf"~\textbf{{{write_label(r.name, {'label': look['label']})}}}~")
        side = look.get("label_position")
        if side:
            w, h = label_size(text, label_font("\\footnotesize", look))
            (a, b), (c, d) = plan.P(x0, y0), plan.P(x1, y1)
            g = physical(0.2)
            places = []
            for down in range(5):                                # from that corner, the first place that is free
                for along in range(5):
                    dx, dy = 0.2 * along * max(0.0, c - a - w - 2 * g), 0.2 * down * max(0.0, d - b - h - 2 * g)
                    # the anchor is the one of a text on that side of a point
                    if "left" in side or "right" in side:
                        x = a + g + w + dx if "left" in side else c - g - w - dx
                    else:
                        x = (a + c) / 2 + (dx if along % 2 else -dx) / 2
                    if "above" in side or "below" in side:
                        y = d - g - h - dy if "above" in side else b + g + h + dy
                    else:
                        y = (b + d) / 2 + (dy if down % 2 else -dy) / 2
                    places.append(((x, y), POSITIONS[side]))
            sk.place_text(places, text, "\\footnotesize")
            return
        spots = [(plan.P(x0 + (x1 - x0) * fx, y0 + (y1 - y0) * fy), "center") for fx, fy in (
            (0.5, 0.5), (0.5, 0.68), (0.5, 0.32), (0.5, 0.8), (0.5, 0.2), (0.35, 0.65), (0.65, 0.35), (0.35, 0.35), (0.65, 0.65), (0.3, 0.5),
            (0.7, 0.5), (0.3, 0.8), (0.7, 0.8), (0.3, 0.2), (0.7, 0.2))]
        sk.place_text(spots, text, "\\footnotesize")

    def legend(self) -> None:
        """The symbols and their names, in columns under the plan, or on the side that the style asks for."""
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
        look = current(kind="text")
        side, shift = look.get("label_position", "below"), look.get("label_shift", (0.0, 0.0))
        if look.get("show") is False or look.get("label") is False:
            record(" ")
            return
        shown = []
        for k, t in zip(kinds, texts):
            with part("devices", *self.called(k)):
                gone = current().get("show") is False
            with part("labels", "key_names", *self.called(k)):
                shown.append("" if gone else write_label(t, {k: v for k, v in current(kind="text").items() if k in ("label", "write")}) or "~")
                record(t)
        kinds, texts = [k for k, t in zip(kinds, shown) if t], [t for t in shown if t]
        font = label_font("\\footnotesize", look)
        cell = max([label_size(t, font)[0] for t in texts] or [0.0]) + 1.25
        columns = max(1, min(len(kinds), int((max(spec.width, box.x1 - box.x0) + 0.3) / cell)))
        row = max(physical(0.62), 0.72)
        plan = self.plan
        foot = plan.P(0, plan.miny - spec.exterior_wall / 2)[1]
        left, low = box.x0, min(box.y0, foot) - 0.6
        count = (len(kinds) - 1) // columns + 1
        t2 = spec.exterior_wall / 2
        (wx0, wy0), (wx1, wy1) = plan.P(plan.minx - t2, plan.miny - t2), plan.P(plan.maxx + t2, plan.maxy + t2)
        box = Box(min(box.x0, wx0), min(box.y0, wy0), max(box.x1, wx1), max(box.y1, wy1))
        if "left" in side or "right" in side:                          # one column beside the plan
            columns, count = 1, len(kinds)
            left = box.x1 + 0.35 if "right" in side else box.x0 - 0.35 - cell
            low = box.y1 - 0.3 if "above" in side else box.y0 + row * count - 0.3 if "below" in side else (box.y0 + box.y1 + row * (count - 1)) / 2
        elif side == "above":
            low = box.y1 + 0.5 + row * count
        left, low = left + physical(shift[0] / 10), low + physical(shift[1] / 10)
        with restored(()):
            for j, (k, t) in enumerate(zip(kinds, texts)):
                x, y = left + (j % columns) * cell + 0.35, low - (j // columns) * row
                at = (x, y - 0.24) if k in SOCKETS else (x + 0.2, y) if k == "wall_light" else (x, y)
                with part("legend", "key", "devices", *self.called(k)):
                    self.key_symbol(k, at)
                self.key_text((x + 0.5, y), t, ("labels", "key_names", *self.called(k)))
            circuits = sorted({i.circuit for i in self.items if i.circuit and self.names_circuit(i)}, key=lambda c: (len(c), c))
            if circuits:
                names = ", ".join(sk.t(circuit_name(c)) for c in circuits)
                self.key_text((left + 0.15, low - count * row), f"{names}{'~:' if spec.language == 'fr' else ':'} {sk.t('circuit of the board')}",
                              ("labels", "circuit_note"))

    def names_circuit(self, i: Any) -> bool:
        """Whether the circuit of a device is written beside it: the key explains only what is on the plan."""
        for names in (("devices", *self.called(i.kind), i.ref or ""), ("labels", "circuit_names", f"circuit_{i.circuit}")):
            with part(*names):
                if current(kind="text").get("show") is False:
                    return False
        return True

    def key_symbol(self, kind: str, at: Tuple[float, float]) -> None:
        with part("key_symbols"):
            self.sk.plan_symbol(kind, at, 0.0 if kind == "wall_light" else 90.0, 0.9 / max(1.0, factor()))

    def key_text(self, p: Tuple[float, float], text: str, names: Tuple[str, ...]) -> None:
        """A text of the key: its place is already the one that the style asks for."""
        with part("legend", "key", *names):
            self.sk.symbol_text(p, text, "west", "\\footnotesize")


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
