"""The ``wiring_diagram`` tool: every conductor, a single line, or the principle between phase and neutral."""

from typing import Any, Dict, List, Optional, Tuple

from ...registry import register
from .._base import BaseTool
from .._installation import HouseSketch, label_size, physical, words_of
from .._turn import turn
from . import engine as e
from .schema import WiringDiagramSpec

Point = Tuple[float, float]
INK = "black, line width=0.9pt"
WIDTH = {"switch": 1.5, "double_switch": 1.9, "two_way_switch": 1.9, "intermediate_switch": 2.1, "lamp": 2.0, "socket": 1.7, "relay": 2.9, "push_button": 1.5}
PLAN = {"lamp": "light", "relay": ""}


class Wiring:
    """One figure being drawn."""

    def __init__(self, spec: WiringDiagramSpec) -> None:
        self.spec = spec
        self.sk = HouseSketch(spec)
        self.items = e.devices(spec)
        self.shown = [int(x) for x in spec.state] if spec.state is not None else e.rest(spec)
        self.hot = e.live(spec, self.shown) if spec.state is not None and not spec.statement else set()
        self.on = e.lit(spec, self.shown) if self.hot else []
        self.rating, self.section, _ = e.protection(spec)
        self.positions: Dict[str, int] = {}
        k = 0
        for d in self.items:
            if d.kind in ("switch", "two_way_switch", "intermediate_switch"):
                self.positions[d.ref] = self.shown[k]
                k += 1

    def style(self, net: str) -> str:
        return self.sk.wire_style(net, net in self.hot)

    def name(self, d: e.Device) -> str:
        word = {"switch": "switch", "double_switch": "double switch", "two_way_switch": "two-way switch", "intermediate_switch": "intermediate switch",
                "push_button": "push button", "relay": "impulse relay" if self.spec.circuit == "impulse_relay" else "timer"}.get(d.kind, "")
        return self.sk.t(word) if word and self.spec.show_names else ""

    def protection(self) -> List[str]:
        """The rating and the section, as written beside the breaker."""
        if not self.spec.show_ratings or self.spec.qualitative:
            return []
        rows = []
        for symbol, value, text in (("I_n", self.rating, self.sk.ampere(self.rating) if self.rating else ""),
                                    ("S", self.section, self.sk.section(self.section) if self.section else "")):
            asked = symbol in self.spec.unknown or symbol.replace("_", "") in self.spec.unknown
            if asked:
                rows.append(f"${symbol} = \\,?$")
            elif value:
                rows.append(text)
        return rows

    def captions(self, x: float, y: float, d: e.Device, room: float = 1.75) -> None:
        """The reference of a device and its name, under it."""
        self.sk.put_text((x, y), rf"\textbf{{{d.ref}}}", "north", "\\small")
        text = self.name(d)
        if text:
            words = words_of(text)
            rows = [text] if label_size(text, "\\scriptsize")[0] < room or len(words) == 1 else \
                [words[0], " ".join(words[1:]).replace("- ", "-")] if not words[0].endswith("two-") else [words[0] + words[1], " ".join(words[2:])]
            for i, row in enumerate(rows):
                self.sk.put_text((x, y - physical(0.36) - i * physical(0.3)), row, "north", "\\scriptsize")

    # -- every conductor -------------------------------------------------------------------------
    def multi_line(self) -> None:
        spec, sk = self.spec, self.sk
        natural = 3.0 + sum(WIDTH[d.kind] for d in self.items)
        k = min(1.35, max(0.72, (spec.width - 0.6) / natural))
        nets: List[str] = []
        for d in self.items:
            nets += [n for n in d.nets if n not in nets]
        inner = sorted((n for n in nets if n not in ("L", "N", "PE")), key=lambda n: ("TCR".index(n[0]), n))
        tracks = ["L", "N"] + (["PE"] if spec.earth else []) + inner
        step = 0.38
        level = {n: -i * step - (0.22 if n in inner else 0.0) for i, n in enumerate(tracks)}
        top = min(level.values()) - 0.55                                   # the top of the devices
        pins: Dict[str, List[float]] = {n: [] for n in tracks}
        drops: List[Tuple[str, float, float]] = []

        def pin(net: str, x: float, y: float) -> Point:
            pins[net].append(x)
            drops.append((net, x, y))
            return (x, y)

        x = 2.7 * k
        spots = []
        for d in self.items:
            if d.ref == "E1" and spec.circuit in ("double_switch", "two_way", "intermediate", "impulse_relay", "timer") and spec.show_conductors:
                x += 0.8 * k                                              # room for the name of the switched live
            w = WIDTH[d.kind] * k
            spots.append((d, x + w / 2))
            x += w
        boxes = []
        for d, cx in spots:
            boxes.append((d, cx, self.device(d, cx, top, k, pin)))
        # the horizontal conductors, then the drops
        key: List[Tuple[str, str, str]] = []
        named = set()
        for net in tracks:
            xs = pins[net]
            if not xs:
                continue
            y = level[net]
            a, b = (0.0, max(xs)) if net in ("L", "N", "PE") else (min(xs), max(xs))
            if net in ("L", "N", "PE"):
                x0, x1 = 0.55, 1.45
                poles = ("L", "N") if spec.standard != "BS" else ("L",)
                if net in poles:
                    sk.breaker((x0, y), (x1, y), self.style(net))
                    sk.line([(a, y), (x0, y)], self.style(net), register=True)
                    sk.line([(x1, y), (b, y)], self.style(net))
                else:
                    sk.line([(a, y), (b, y)], self.style(net))
                if spec.show_conductors:
                    sk.put_text((-0.08, y), net, "east", "\\small", 0.0, "" if sk.mono else "text=" + self.style(net).split(",")[0])
            elif b - a > 1e-6:
                sk.line([(a, y), (b, y)], self.style(net))
                if spec.show_conductors and net[0] in "TRC":
                    word = {"T": "traveller", "R": "switched live", "C": "control wire"}[net[0]]
                    many = net[0] == "T"
                    if spec.circuit == "switched_sockets" and net[0] == "R":
                        word = ""
                    if word and (not many or net == "T1"):
                        text = sk.t(word) + ("s" if many else "")
                        # over the conductor, in the widest stretch that no other wire crosses
                        # (the text may go past the ends of its own conductor, whose drops are under it)
                        half = 0.55 * label_size(text, "\\scriptsize")[0] + physical(0.14)
                        walls = sorted(q for n, q, low in drops if level[n] > y > low)
                        walls = [walls[0] - 9.0 if walls else a - 9.0, *walls, walls[-1] + 9.0 if walls else b + 9.0]
                        free = [(max(a, g0 + half), min(b, g1 - half), g0, g1) for g0, g1 in zip(walls, walls[1:])]
                        free = [f for f in free if f[1] >= f[0] and min(b, f[3]) - max(a, f[2]) > 0.4]
                        at = max(free, key=lambda f: min(b, f[3]) - max(a, f[2]), default=None)
                        color = "" if sk.mono else "text=" + self.style(net).split(",")[0]
                        if at:
                            middle = (max(a, at[2]) + min(b, at[3])) / 2
                            sk.put_text((min(max(middle, at[0]), at[1]), y + 0.05), text, "south", "\\scriptsize", options=color)
                            named.add(text)
                        elif text not in [t for _, t, _ in key]:                                              # it would hide another conductor: named under the figure
                            key.append((self.style(net), text, color))
        for net, px, py in drops:
            y = level[net]
            sk.line([(px, y), (px, py)], self.style(net))
            xs = pins[net]
            supply = net in ("L", "N", "PE")
            corner = px == max(xs) or (not supply and px == min(xs))
            if not corner or xs.count(px) > 1:
                sk.point((px, y), 0.05)
        if len(poles_shown := [n for n in (("L", "N") if spec.standard != "BS" else ("L",)) if n in tracks]) == 2:
            sk.line([(0.9, level["L"] + 0.1), (0.9, level["N"] + 0.1)], "black, line width=0.6pt, densely dashed", register=False)
        del poles_shown
        rows = self.protection()
        for i, row in enumerate(reversed(rows)):
            sk.put_text((1.0, level["L"] + 0.38 + i * physical(0.38)), row, "south", "\\small")
        sk.put_text((1.0, level["PE" if spec.earth else "N"] - 0.12), r"\textbf{Q1}", "north", "\\small")
        key = [q for q in key if q[1] not in named]
        if key:
            box = sk.bounds()
            low, right = box.y0 - physical(0.35), box.x0
            for style, text, color in key:
                wide = 0.7 + label_size(text, "\\scriptsize")[0]
                if right > box.x0 and right + wide > box.x1:
                    low, right = low - physical(0.38), box.x0
                sk.segment((right, low), (right + 0.5, low), style, register=False)
                sk.put_text((right + 0.6, low), text, "west", "\\scriptsize", options=color)
                right += wide + 0.45

    def device(self, d: e.Device, cx: float, top: float, k: float, pin: Any) -> float:
        """A device under the conductors; its terminals are given to ``pin``. Returns its bottom."""
        sk, spec = self.sk, self.spec
        half = WIDTH[d.kind] * k / 2 - 0.16
        y0, y1 = top - 1.12, top

        def box(low: float) -> None:
            sk.raw(rf"\draw[black!55, line width=0.6pt, dashed] ({cx - half:.3f},{low:.3f}) rectangle ({cx + half:.3f},{y1:.3f});")

        def node(p: Point) -> None:
            sk.raw(rf"\draw[black, line width=0.8pt, fill=white] ({p[0]:.3f},{p[1]:.3f}) circle (0.05);")

        def blade(a: Point, b: Point, net: Optional[str] = None) -> None:
            hot = net is not None and net in self.hot
            sk.line([a, b], "black, line width=" + ("1.6pt" if hot else "1.1pt"))

        g = 0.32 * k + 0.1
        if d.kind == "switch":
            box(y0 + 0.2)
            a, b = pin(d.nets[0], cx - g, top - 0.55), pin(d.nets[1], cx + g, top - 0.55)
            closed = self.positions[d.ref]
            blade(b, a if closed else (a[0] + 0.05, a[1] + 0.3), d.nets[1])
            node(a), node(b)
            low = y0 + 0.2
        elif d.kind == "push_button":
            box(y0 + 0.2)
            a, b = pin(d.nets[0], cx - g, top - 0.72), pin(d.nets[1], cx + g, top - 0.72)
            sk.line([(a[0], a[1] + 0.24), (b[0], b[1] + 0.24)], "black, line width=1.1pt")
            sk.line([(cx, a[1] + 0.24), (cx, a[1] + 0.5)], "black, line width=0.8pt")
            sk.line([(cx - 0.12, a[1] + 0.42), (cx - 0.12, a[1] + 0.5), (cx + 0.12, a[1] + 0.5), (cx + 0.12, a[1] + 0.42)], "black, line width=0.8pt")
            node(a), node(b)
            low = y0 + 0.2
        elif d.kind == "double_switch":
            box(y0)
            c = pin(d.nets[1], cx, top - 0.8)
            for i, side in ((0, -1), (2, 1)):
                q = pin(d.nets[i], cx + side * 1.35 * g, top - 0.42)
                closed = self.shown[0 if i == 0 else 1]
                blade(c, q if closed else (cx + side * 0.45 * g, top - 0.4), d.nets[i])
                node(q)
            node(c)
            low = y0
        elif d.kind == "two_way_switch":
            box(y0)
            c = pin(d.nets[1], cx, top - 0.85)
            ends = [pin(d.nets[0], cx - 1.35 * g, top - 0.45), pin(d.nets[2], cx + 1.35 * g, top - 0.45)]
            blade(c, ends[self.positions[d.ref]], d.nets[1])
            for q in (c, *ends):
                node(q)
            low = y0
        elif d.kind == "intermediate_switch":
            box(y0)
            two, one = pin(d.nets[0], cx - 1.7 * g, top - 0.88), pin(d.nets[1], cx - 0.85 * g, top - 0.4)
            three, four = pin(d.nets[2], cx + 0.85 * g, top - 0.4), pin(d.nets[3], cx + 1.7 * g, top - 0.88)
            for a, b, net in (((one, four, d.nets[1]), (two, three, d.nets[0])) if self.positions[d.ref] else ((one, three, d.nets[1]), (two, four, d.nets[0]))):
                blade(a, b, net)
            for q in (one, two, three, four):
                node(q)
            low = y0
        elif d.kind == "relay":
            low = y0
            box(low)
            a, b = pin(d.nets[0], cx - 2.6 * g, top - 0.55), pin(d.nets[1], cx - 0.8 * g, top - 0.55)
            blade(b, a if self.shown[0] else (a[0] + 0.05, a[1] + 0.3), d.nets[1])
            node(a), node(b)
            p, q = pin(d.nets[2], cx + 0.7 * g, top - 0.6), pin(d.nets[3], cx + 2.6 * g, top - 0.6)
            m = (p[0] + q[0]) / 2
            sk.line([p, (m - 0.25, top - 0.6)], self.style(d.nets[2]))
            sk.line([(m + 0.25, top - 0.6), q], self.style(d.nets[3]))
            sk.raw(rf"\draw[{INK}, fill=white] ({m - 0.25:.3f},{top - 0.78:.3f}) rectangle ({m + 0.25:.3f},{top - 0.42:.3f});")
            sk.line([(m - 0.25, top - 0.6), (cx - 0.1, top - 0.86), (cx - 1.7 * g, top - 0.86), (cx - 1.7 * g, top - 0.4 if not self.shown[0] else top - 0.55)],
                    "black, line width=0.5pt, densely dotted", register=False)
        elif d.kind == "lamp":
            low = top - (1.16 if spec.earth else 1.0)
            a, b = pin(d.nets[0], cx - 1.25 * g, top - 0.62), pin(d.nets[1], cx + 1.25 * g, top - 0.62)
            sk.line([a, (cx - 0.24, a[1])], self.style(d.nets[0]))
            sk.line([(cx + 0.24, b[1]), b], self.style(d.nets[1]))
            sk.lamp((cx, top - 0.62), 0.24, d.ref in self.on)
            if spec.earth:
                p = pin("PE", cx + 2.0 * g, top - 1.05)
                sk.line([p, (cx, p[1]), (cx, top - 0.86)], self.style("PE"))
        else:                                                            # a socket, seen from the front
            low = top - 1.1
            r = 0.36
            c = (cx, top - 0.68)
            fill = "white" if d.ref not in self.on or spec.circuit == "sockets" else "black!12" if sk.mono else "yellow!55"
            sk.raw(rf"\draw[{INK}, fill={fill}] ({c[0]:.3f},{c[1]:.3f}) circle ({r:.3f});")
            sk.reserve((cx - r, c[1] - r), (cx + r, c[1] + r))
            a, b = pin(d.nets[0], cx - 0.17, c[1] + 0.02), pin(d.nets[1], cx + 0.17, c[1] + 0.02)
            for q in (a, b):
                sk.raw(rf"\fill[black] ({q[0]:.3f},{q[1]:.3f}) circle (0.055);")
            if spec.earth:
                p = pin("PE", cx + 1.75 * g, c[1] - 0.17)
                sk.line([p, (cx, p[1])], self.style("PE"))
                sk.raw(rf"\fill[black] ({cx:.3f},{p[1]:.3f}) circle (0.055);")
        self.captions(cx, low - 0.08, d, 2 * half - 0.05)
        return low

    # -- a single line ------------------------------------------------------------------------------
    def single_line(self) -> None:
        spec, sk = self.spec, self.sk
        items = self.items
        supply = ["L", "N"] + (["PE"] if spec.earth else [])
        natural = 2.4 + 1.75 * len(items)
        k = min(1.4, max(0.8, spec.width / natural))
        gap = 1.75 * k
        x0 = 2.1 * k
        rows = self.protection()
        sk.breaker((0.0, 0.0), (1.1 * k, 0.0))
        for i, row in enumerate(reversed(rows)):
            sk.put_text((0.5 * k, 0.4 + i * physical(0.38)), row, "south", "\\small")
        sk.put_text((0.5 * k, -0.28), r"\textbf{Q1}", "north", "\\small")
        counts = e.cuts(items, supply)
        xs = [x0 + i * gap for i in range(len(items))]
        last = 1.1 * k
        for i, (d, x) in enumerate(zip(items, xs)):
            sk.line([(last, 0.0), (x, 0.0)], INK)
            sk.strokes(((last + x) / 2, 0.0), 0.0, counts[i])
            last = x
        for i, (d, x) in enumerate(zip(items, xs)):
            up = d.kind == "lamp"
            way = 1 if up else -1
            y = way * 1.35
            sk.line([(x, 0.0), (x, y - way * (0.2 if up else 0.12))], INK)
            sk.strokes((x, way * 0.62), 90.0, len(set(d.nets)))
            if i + 1 < len(items):
                sk.point((x, 0.0), 0.075)
            if d.kind == "relay":
                sk.raw(rf"\draw[{INK}, fill=white] ({x - 0.3:.3f},{y - 0.22:.3f}) rectangle ({x + 0.3:.3f},{y + 0.22:.3f});")
                sk.put_text((x, y), "$t$" if spec.circuit == "timer" else "TL" if spec.language == "fr" else "IR", "center", "\\footnotesize", 0.0, "fill=none")
                keep = 0.28
            elif up:
                sk.lamp((x, y), 0.2, d.ref in self.on)
                keep = 0.26
            else:
                keep = sk.plan_symbol({"socket": "socket"}.get(d.kind, d.kind), (x, y + (0.12 if d.kind == "socket" else 0.0)), 270.0)
            if up:
                sk.put_text((x, y + keep), rf"\textbf{{{d.ref}}}", "south", "\\small")
            else:
                self.captions(x, y - keep - 0.05, d)

    # -- the principle ----------------------------------------------------------------------------------
    def developed(self) -> None:
        spec, sk = self.spec, self.sk
        w = min(spec.width - 1.0, 11.5)
        lamps = [d for d in self.items if d.kind == "lamp"]
        rows: List[Tuple[str, Any]] = []
        c = spec.circuit
        switch = [d for d in self.items if d.kind not in ("lamp", "socket")]
        x1, x2 = 0.3 * w, 0.78 * w
        y = 0.0
        step = 1.25
        ys: List[float] = []

        def label(p: Point, text: str, side: str = "south") -> None:
            sk.place_text([(p, side)], rf"\textbf{{{text}}}", "\\small")

        def contact(a: Point, b: Point, closed: bool, net: str) -> None:
            """A contact between two points of a horizontal wire."""
            sk.line([b, a if closed else (a[0] + 0.05, a[1] + 0.26)], "black, line width=" + ("1.6pt" if net in self.hot else "1.1pt"))
            for q in (a, b):
                sk.raw(rf"\draw[black, line width=0.8pt, fill=white] ({q[0]:.3f},{q[1]:.3f}) circle (0.05);")

        def load(d: e.Device, a: float, yy: float, net: str) -> None:
            """A lamp (or a socket) between a net and the neutral rail."""
            sk.line([(a, yy), (x2 - 0.24, yy)], self.style(net))
            sk.line([(x2 + 0.24, yy), (w, yy)], self.style("N"))
            if d.kind == "lamp":
                sk.lamp((x2, yy), 0.24, d.ref in self.on)
            else:
                sk.raw(rf"\draw[{INK}, fill=white] ({x2 - 0.24:.3f},{yy - 0.17:.3f}) rectangle ({x2 + 0.24:.3f},{yy + 0.17:.3f});")
                sk.reserve((x2 - 0.24, yy - 0.17), (x2 + 0.24, yy + 0.17))
            label((x2, yy + 0.3), d.ref)
            ys.append(yy)

        def parallel(group: List[e.Device], a: float, yy: float, net: str) -> float:
            """Loads in parallel after the point ``a``; returns the height of the last one."""
            for i, d in enumerate(group):
                load(d, a, yy - i * step, net)
                if i:
                    sk.line([(a, yy - (i - 1) * step), (a, yy - i * step)], self.style(net))
                    if i < len(group):
                        sk.point((a, yy - (i - 1) * step), 0.05)
            return yy - (len(group) - 1) * step

        sockets = [d for d in self.items if d.kind == "socket"]
        fork = 0.62 * w
        if c == "sockets":
            for d in sockets:
                load(d, 0.0, y, "L")
                y -= step
            y += step
        elif c in ("single_switch", "switched_sockets"):
            a, b = (x1, y), (x1 + 0.8, y)
            sk.line([(0.0, y), a], self.style("L"))
            contact(a, b, bool(self.shown[0]), "R1")
            sk.line([b, (fork, y)], self.style("R1"))
            label(((a[0] + b[0]) / 2, y + 0.32), "S1")
            y = parallel(lamps or sockets, fork, y, "R1")
        elif c == "double_switch":
            groups = spec.lamp_groups()
            start = 0
            first = None
            for i, n in enumerate(groups):
                a, b = (x1, y), (x1 + 0.8, y)
                sk.line([(0.0, y), a], self.style("L"))
                contact(a, b, bool(self.shown[i]), f"R{i + 1}")
                sk.line([b, (fork, y)], self.style(f"R{i + 1}"))
                label(((a[0] + b[0]) / 2, y + 0.32), f"S1.{i + 1}")
                if first is None:
                    first = y
                y = parallel(lamps[start:start + n], fork, y, f"R{i + 1}")
                start += n
                y -= step if i == 0 else 0
        elif c in ("two_way", "intermediate"):
            n = len(switch)
            left, right = 0.1 * w, fork - 0.1
            pitch = (right - left) / n
            d_ = 0.28
            y -= 0.1
            sk.line([(0.0, y), (left, y)], self.style("L"))
            xs = [left + pitch * i for i in range(n)]
            wide = min(0.8, 0.55 * pitch)
            for i, sw in enumerate(switch):
                xa, xb = xs[i], xs[i] + wide
                pos = self.positions[sw.ref]
                if sw.kind == "two_way_switch" and i == 0:
                    t = [(xb, y + d_), (xb, y - d_)]
                    sk.line([(xa, y), t[pos]], "black, line width=" + ("1.6pt" if self.hot else "1.1pt"))
                    marks = [(xa, y), *t]
                elif sw.kind == "two_way_switch":
                    xa, xb = right - wide, right
                    t = [(xa, y + d_), (xa, y - d_)]
                    sk.line([(xb, y), t[pos]], "black, line width=" + ("1.6pt" if "R1" in self.hot else "1.1pt"))
                    marks = [(xb, y), *t]
                else:
                    up, down = y + d_, y - d_
                    pairs = ((up, down), (down, up)) if pos else ((up, up), (down, down))
                    nets = (sw.nets[1], sw.nets[0])
                    for (p, q), net in zip(pairs, nets):
                        sk.line([(xa, p), (xb, q)], "black, line width=" + ("1.6pt" if net in self.hot else "1.1pt"))
                    marks = [(xa, up), (xa, down), (xb, up), (xb, down)]
                for q in marks:
                    sk.raw(rf"\draw[black, line width=0.8pt, fill=white] ({q[0]:.3f},{q[1]:.3f}) circle (0.05);")
                label(((xa + xb) / 2, y + d_ + 0.16), sw.ref)
                if i + 1 < n:
                    nxt = xs[i + 1] if i + 2 < n else right - wide
                    for sign, net in ((1, f"T{2 * i + 1}"), (-1, f"T{2 * i + 2}")):
                        sk.line([(xb, y + sign * d_), (nxt, y + sign * d_)], self.style(net))
            sk.line([(right, y), (fork, y)], self.style("R1"))
            y = parallel(lamps, fork, y, "R1")
        else:
            a, b = (x1, y), (x1 + 0.8, y)
            sk.line([(0.0, y), a], self.style("L"))
            contact(a, b, bool(self.shown[0]), "R1")
            sk.line([b, (fork, y)], self.style("R1"))
            label(((a[0] + b[0]) / 2, y + 0.32), "K1")
            y = parallel(lamps, fork, y, "R1") - step
            coil = y
            buttons = [d for d in switch if d.kind == "push_button"]
            for i, d in enumerate(buttons):
                a, b = (x1, y), (x1 + 0.8, y)
                sk.line([(0.0, y), a], self.style("L"))
                sk.line([(a[0], y + 0.2), (b[0], y + 0.2)], "black, line width=1.1pt")
                m = (a[0] + b[0]) / 2
                sk.line([(m, y + 0.2), (m, y + 0.42)], "black, line width=0.8pt")
                sk.line([(m - 0.1, y + 0.42), (m + 0.1, y + 0.42)], "black, line width=0.8pt")
                for q in (a, b):
                    sk.raw(rf"\draw[black, line width=0.8pt, fill=white] ({q[0]:.3f},{q[1]:.3f}) circle (0.05);")
                label((m, y + 0.48), d.ref)
                sk.line([b, (fork, y)], self.style("C"))
                if i:
                    sk.line([(fork, y + step), (fork, y)], self.style("C"))
                    sk.point((fork, y + step), 0.05)
                ys.append(y)
                y -= step
            y += step
            sk.line([(fork, coil), (x2 - 0.28, coil)], self.style("C"))
            sk.raw(rf"\draw[{INK}, fill=white] ({x2 - 0.28:.3f},{coil - 0.18:.3f}) rectangle ({x2 + 0.28:.3f},{coil + 0.18:.3f});")
            sk.reserve((x2 - 0.28, coil - 0.18), (x2 + 0.28, coil + 0.18))
            sk.line([(x2 + 0.28, coil), (w, coil)], self.style("N"))
            label((x2, coil + 0.3), "K1")
        # the two rails
        roof = 1.75
        q_low = 0.55
        sk.breaker((0.0, roof), (0.0, q_low), self.style("L"))
        sk.put_text((0.0, roof + 0.05), "L", "south", "\\small", 0.0, "" if sk.mono else "text=" + self.style("L").split(",")[0])
        sk.put_text((w, roof + 0.05), "N", "south", "\\small", 0.0, "" if sk.mono else "text=" + self.style("N").split(",")[0])
        marks_l = sorted({round(v, 4) for v in (ys if c in ("sockets",) else self._left_ends(ys, c, step))}, reverse=True)
        low_l = min(marks_l)
        low_n = min(self._right_ends(ys, c, step))
        sk.line([(0.0, q_low), (0.0, low_l)], self.style("L"))
        sk.line([(w, roof), (w, low_n)], self.style("N"))
        for v in marks_l[:-1]:
            sk.point((0.0, v), 0.05)
        for v in sorted(set(round(v, 4) for v in self._right_ends(ys, c, step)), reverse=True)[:-1]:
            sk.point((w, v), 0.05)
        text = [r"\textbf{Q1}", *self.protection()]
        for i, row in enumerate(text):
            sk.put_text((-0.32, 1.5 - i * physical(0.4)), row, "east", "\\small")
        del rows

    def _left_ends(self, ys: List[float], c: str, step: float) -> List[float]:
        """Heights where a wire leaves the phase rail."""
        if c == "double_switch":
            return [0.0, -step * self.spec.lamp_groups()[0]]
        if c in ("impulse_relay", "timer"):
            n = self.spec.lamp_groups()[0]
            return [0.0] + [-(n + i) * step for i in range(self.spec.places())]
        return [-0.1 if c in ("two_way", "intermediate") else 0.0]

    def _right_ends(self, ys: List[float], c: str, step: float) -> List[float]:
        """Heights where a wire reaches the neutral rail."""
        if c in ("impulse_relay", "timer"):
            n = self.spec.lamp_groups()[0]
            return [-i * step for i in range(n + 1)]
        return ys

    def draw(self) -> HouseSketch:
        spec, sk = self.spec, self.sk
        getattr(self, spec.view)()
        if spec.orientation == "vertical":
            turn(sk, "quarter")
        if spec.mirror:
            turn(sk, "mirror")
        count = sum(d.kind == "lamp" for d in self.items)
        if spec.lamp_power and count and not spec.qualitative:
            power = sk.q(spec.lamp_power, "W")
            sk.data(f"$P = {count} \\times {power}$" if count > 1 else f"$P = {power}$", f"$U = {sk.q(spec.voltage, 'V')}$")
            sk.result("I", count * spec.lamp_power / spec.voltage, "A")
        return sk


@register
class WiringDiagramTool(BaseTool):
    name = "wiring_diagram"
    reads_tikz = True
    aliases = ("house_wiring", "lighting_circuit", "two_way_switching", "va_et_vient", "socket_circuit", "domestic_wiring", "electrical_installation")
    domain = "engineering"
    layout_strategy = "width"
    layout_clear_labels = True
    layout_width_field = "width"
    summary = ("Circuits of a dwelling: single, double and two-way switching, intermediate switches, impulse relay, timer, sockets; every conductor, "
               "a single line with the number of conductors, or the principle. The positions of the switches tell which lamps are on.")
    spec_model = WiringDiagramSpec

    def to_tikz(self, spec: WiringDiagramSpec) -> str:
        return Wiring(spec).draw().done()

    def facts(self, spec: WiringDiagramSpec) -> Dict[str, Any]:
        return e.facts(spec)
