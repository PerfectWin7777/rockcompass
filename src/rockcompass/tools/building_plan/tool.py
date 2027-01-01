"""The ``building_plan`` tool: floor plan or foundation plan of a building, with its quantities.

Walls, inside faces and quantities come from :mod:`.engine`; this module only
draws them with the shared drafting kernel: walls cut by the plan, doors with
their swing, windows, room names and areas, chained dimensions at the wall
axes, and, on a foundation plan, the strip footings under the walls.
"""

from typing import Any, Dict, Tuple

from ...drafting import Box, Drawing, NumberFormat, choose_scale, paper_factor, pt, scale_fraction
from ...registry import register
from ...style import current, part, table_cell, wanted
from ...render.escape import safe_text
from ...words import word
from .._base import BaseTool
from .engine import facts, is_exterior, opening_geometry, room_inner, walls
from .schema import BuildingPlanSpec

Point = Tuple[float, float]
WALL_FILL = "black!55"
FOUNDATION_WALL_FILL = "black!25"
DOUBLE_LEAF_FROM = 1.2      # m: a wider door or french window has two leaves


def _box(p: Point, q: Point) -> Box:
    return Box(min(p[0], q[0]), min(p[1], q[1]), max(p[0], q[0]), max(p[1], q[1]))


def _uncovered(horizontal: bool, c: float, outward: int, a: float, b: float, rects, earlier) -> list:
    """Parts of an edge [a, b] on line c that are on the outline of the union of the rectangles.

    A part is hidden when the ground just outside it lies in another rectangle,
    or when an earlier rectangle already has the same edge there.
    """
    cover = []
    for j, (x0, y0, x1, y1) in enumerate(rects):
        lo, hi, across0, across1 = (x0, x1, y0, y1) if horizontal else (y0, y1, x0, x1)
        if hi <= a + 1e-9 or lo >= b - 1e-9:
            continue
        beyond = c + outward * 1e-6
        same_edge = abs((across1 if outward > 0 else across0) - c) < 1e-9 and j in earlier
        if across0 < beyond < across1 or same_edge:
            cover.append((max(lo, a), min(hi, b)))
    out, start = [], a
    for lo, hi in sorted(cover):
        if lo > start + 1e-9:
            out.append((start, lo))
        start = max(start, hi)
    if b > start + 1e-9:
        out.append((start, b))
    return out


def _swing(a0: float, a1: float) -> Tuple[float, float]:
    """The quarter turn from a0 to a1, the short way round."""
    delta = ((a1 - a0 + 180) % 360) - 180
    return a0, a0 + delta


class _Plan:
    def __init__(self, spec: BuildingPlanSpec):
        self.spec = spec
        self.ws = walls(spec)
        self.nf = NumberFormat(spec.sign)
        xs = [v for r in spec.rooms for v in (r.x0, r.x1)]
        ys = [v for r in spec.rooms for v in (r.y0, r.y1)]
        self.minx, self.maxx, self.miny, self.maxy = min(xs), max(xs), min(ys), max(ys)
        self.xs = sorted({round(v, 6) for v in xs})
        self.ys = sorted({round(v, 6) for v in ys})
        self.scale = choose_scale(self.maxx - self.minx + 3, self.maxy - self.miny + 3, "m", 15.0, 11.0)
        self.k = paper_factor(self.scale, "m")
        self.d = Drawing()
        self.foundations = spec.figure == "foundations"

    def P(self, x: float, y: float) -> Point:
        return ((x - self.minx) * self.k, (y - self.miny) * self.k)

    def m(self, value: float) -> str:
        return self.nf.fixed(value, 2)

    # ------------------------------------------------------------------ walls
    def footings(self) -> None:
        """Outline of the strip footings: the edges of every footing that no other footing covers."""
        with part("footings"):
            fw, P = self.spec.footing_width, self.P
            rects = []
            for w in self.ws:
                a, b = w.a - fw / 2, w.b + fw / 2
                lo, hi = w.c - fw / 2, w.c + fw / 2
                rects.append((a, lo, b, hi) if w.orient == "h" else (lo, a, hi, b))
            for i, (x0, y0, x1, y1) in enumerate(rects):
                others = [r if j != i else (0.0, 0.0, 0.0, 0.0) for j, r in enumerate(rects)]
                for horizontal, c, out, a, b in ((True, y0, -1, x0, x1), (True, y1, 1, x0, x1),
                                                 (False, x0, -1, y0, y1), (False, x1, 1, y0, y1)):
                    for u, v in _uncovered(horizontal, c, out, a, b, others, range(i)):
                        p, q = ((u, c), (v, c)) if horizontal else ((c, u), (c, v))
                        self.d.segment(P(*p), P(*q), "rc hidden")

    def walls(self) -> None:
        spec, P = self.spec, self.P
        fill = FOUNDATION_WALL_FILL if self.foundations else WALL_FILL
        for w in self.ws:
            t = spec.exterior_wall if w.exterior else spec.interior_wall
            a, b = w.a - t / 2, w.b + t / 2      # closed corners and junctions
            if w.orient == "h":
                p, q = P(a, w.c - t / 2), P(b, w.c + t / 2)
            else:
                p, q = P(w.c - t / 2, a), P(w.c + t / 2, b)
            with part("walls", "exterior_walls" if w.exterior else "interior_walls"):
                self.d.raw(rf"\fill[{fill}] {pt(p)} rectangle {pt(q)};")
            self.d.soft.append(_box(p, q))

    # ------------------------------------------------------------------ openings
    def openings(self) -> None:
        spec, d, P = self.spec, self.d, self.P
        rooms = {r.name: r for r in spec.rooms}
        count: Dict[str, int] = {}
        for o in spec.openings:
            count[o.type] = count.get(o.type, 0) + 1
            names = ("openings", {"window": "windows", "door": "doors"}.get(o.type, "french_windows"),
                     f"{o.type}_{count[o.type]}")
            room = rooms[o.room]
            orient, c, a, b = opening_geometry(room, o)
            t = spec.exterior_wall if is_exterior(self.ws, orient, c, a, b) else spec.interior_wall
            if orient == "h":
                p, q = P(a, c - t / 2 - 0.01), P(b, c + t / 2 + 0.01)
                jambs = [(P(a, c - t / 2), P(a, c + t / 2)), (P(b, c - t / 2), P(b, c + t / 2))]
            else:
                p, q = P(c - t / 2 - 0.01, a), P(c + t / 2 + 0.01, b)
                jambs = [(P(c - t / 2, a), P(c + t / 2, a)), (P(c - t / 2, b), P(c + t / 2, b))]
            d.raw(rf"\fill[white] {pt(p)} rectangle {pt(q)};")
            with part(*names):
                for u, v in jambs:
                    d.segment(u, v, "rc thin")
                if o.type in ("window", "french_window"):
                    for off in (-t / 2, 0.0, t / 2):
                        if orient == "h":
                            d.segment(P(a, c + off), P(b, c + off), "rc thin")
                        else:
                            d.segment(P(c + off, a), P(c + off, b), "rc thin")
                if o.type in ("door", "french_window"):
                    self.door(o, orient, c, a, b, t)
            if wanted("opening_widths", spec.show.opening_widths):
                with part("opening_widths", f"width_{names[-1]}"):
                    text = self.m(o.width)
                    if orient == "h":
                        d.label(P((a + b) / 2, c), text, "below" if o.side == "south" else "above",
                                distance=t / 2 * self.k + 0.12, font=r"\scriptsize")
                    else:
                        d.label(P(c, (a + b) / 2), text, "left" if o.side == "west" else "right",
                                distance=t / 2 * self.k + 0.12, font=r"\scriptsize")

    def door(self, o, orient: str, c: float, a: float, b: float, t: float) -> None:
        """Door leaves with their swing; a wide opening gets two leaves."""
        inward = {"south": 1, "north": -1, "west": 1, "east": -1}[o.side] * (1 if o.opens_inside else -1)
        face = c + inward * t / 2
        if b - a > DOUBLE_LEAF_FROM:
            mid = (a + b) / 2
            leaves = [(a, mid), (b, mid)]
        else:
            leaves = [(a, b) if o.hinge == "left" else (b, a)]
        for hinge, other in leaves:
            width = abs(other - hinge)
            if orient == "h":
                h, tip = self.P(hinge, face), self.P(hinge, face + inward * width)
                leaf, closed = (90 if inward > 0 else -90), (0 if other > hinge else 180)
            else:
                h, tip = self.P(face, hinge), self.P(face + inward * width, hinge)
                leaf, closed = (0 if inward > 0 else 180), (90 if other > hinge else -90)
            self.d.segment(h, tip, "rc thick")
            a0, a1 = _swing(leaf, closed)
            with part("swing"):
                self.d.arc(h, width * self.k, a0, a1, "rc thin, densely dashed")

    # ------------------------------------------------------------------ texts
    def floors(self) -> None:
        """The floor of a room, only when the style gives it a colour."""
        for r in self.spec.rooms:
            x0, y0, x1, y1 = room_inner(self.spec, r, self.ws)
            with part("rooms", r.name):
                if current(kind="fills").get("fill"):
                    (ax, ay), (bx, by) = self.P(x0, y0), self.P(x1, y1)
                    self.d.raw(rf"\fill[white] ({ax:.3f},{ay:.3f}) rectangle ({bx:.3f},{by:.3f});")

    def rooms(self) -> None:
        spec = self.spec
        for r in spec.rooms:
            if current("rooms", r.name).get("show") is False:
                continue
            x0, y0, x1, y1 = room_inner(spec, r, self.ws)
            lines = []
            if wanted("room_names", spec.show.room_names):
                lines.append(table_cell(rf"\textbf{{{safe_text(r.name, 24)}}}", "rooms", r.name, "room_names", ground=False))
            if wanted("areas", spec.show.areas):
                lines.append(table_cell(rf"{self.m((x1 - x0) * (y1 - y0))} m$^2$", "rooms", "areas", ground=False))
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            qx, qy = (x1 - x0) / 4, (y1 - y0) / 4
            spots = [(cx, cy), (cx, cy + qy), (cx, cy - qy), (cx - qx, cy), (cx + qx, cy),
                     (cx - qx, cy + qy), (cx + qx, cy - qy), (cx - qx, cy - qy), (cx + qx, cy + qy)]
            if not lines:
                continue
            text = lines[0] if len(lines) == 1 else r"\shortstack{" + r"\\".join(lines) + "}"
            with part("rooms"):
                self.d.place_text([(self.P(x, y), "center") for x, y in spots], text, r"\footnotesize")

    def dimensions(self) -> None:
        d, P, te, k = self.d, self.P, self.spec.exterior_wall, self.k
        y_dim = -te / 2 * k - 0.7
        x_dim = -te / 2 * k - 0.7
        with part("dimensions", "extension_lines"):
            for x in self.xs:
                d.segment((P(x, 0)[0], -te / 2 * k - 0.08), (P(x, 0)[0], y_dim - 0.12), "rc thin", register=False)
            for y in self.ys:
                d.segment((-te / 2 * k - 0.08, P(0, y)[1]), (x_dim - 0.12, P(0, y)[1]), "rc thin", register=False)
        pts = [(P(x, self.miny)[0], y_dim) for x in self.xs]
        for (p, q), (xa, xb) in zip(zip(pts, pts[1:]), zip(self.xs, self.xs[1:])):
            d.dimension(p, q, 0, self.m(xb - xa), "ticks")
        overall_y = y_dim - 0.6
        left, right = P(self.minx - te / 2, 0)[0], P(self.maxx + te / 2, 0)[0]
        with part("dimensions", "extension_lines"):
            for x in (left, right):
                d.segment((x, -te / 2 * k - 0.08), (x, overall_y - 0.12), "rc thin", register=False)
        d.dimension((left, overall_y), (right, overall_y), 0, self.m(self.maxx - self.minx + te), "ticks")
        pts = [(x_dim, P(self.minx, y)[1]) for y in self.ys]
        for (p, q), (ya, yb) in zip(zip(pts, pts[1:]), zip(self.ys, self.ys[1:])):
            d.dimension(q, p, 0, self.m(yb - ya), "ticks")
        overall_x = x_dim - 0.6
        bottom, top = P(0, self.miny - te / 2)[1], P(0, self.maxy + te / 2)[1]
        with part("dimensions", "extension_lines"):
            for y in (bottom, top):
                d.segment((-te / 2 * k - 0.08, y), (overall_x - 0.12, y), "rc thin", register=False)
        d.dimension((overall_x, top), (overall_x, bottom), 0, self.m(self.maxy - self.miny + te), "ticks")

    def footing_label(self) -> None:
        spec, P = self.spec, self.P
        w0 = max(self.ws, key=lambda w: (w.exterior, w.length()))
        fw = spec.footing_width
        if w0.orient == "h":
            target = P((w0.a + w0.b) / 2, w0.c + fw / 2)
        else:
            target = P(w0.c + fw / 2, (w0.a + w0.b) / 2)
        text = f"{word('Strip footing')} {self.m(fw)} $\\times$ {self.m(spec.footing_depth)}"
        with part("footing_label"):
            self.d.leader(target, text, (P(self.maxx, 0)[0] + 1.0, target[1] + 0.4), dot=False)

    def north(self) -> None:
        with part("north"):
            nx, ny = self.P(self.maxx, self.maxy)[0] + 1.2, self.P(self.maxx, self.maxy)[1]
            self.d.arrow((nx, ny - 0.9), (nx, ny), "line width=0.9pt")
            self.d.put_text((nx, ny + 0.05), r"\textbf{N}", "south", r"\small")

    # ------------------------------------------------------------------ sheet
    def draw(self) -> str:
        spec, d = self.spec, self.d
        if self.foundations:
            self.footings()
        self.floors()
        self.walls()
        if not self.foundations:
            self.openings()
        self.rooms()
        if wanted("dimensions", spec.show.dimensions):
            self.dimensions()
        if self.foundations:
            self.footing_label()
        if wanted("north", spec.show.north):
            self.north()
        title = spec.title or word("Foundation plan" if self.foundations else "Floor plan")
        te = spec.exterior_wall
        top = self.P(0, self.maxy + te / 2)[1] + (spec.footing_width / 2 * self.k if self.foundations else 0) + 0.5
        cx = self.P((self.minx + self.maxx) / 2, 0)[0]
        with part("title"):
            d.put_text((cx, top + 0.45), rf"\textbf{{{safe_text(title, 80)}}}", "south", r"\small")
        with part("scale"):
            d.put_text((cx, top), f"{word('Scale')} {scale_fraction(self.scale)}, {word('dimensions in m at the wall axes')}", "south",
                       r"\footnotesize")
        return d.to_tikz()


@register
class BuildingPlanTool(BaseTool):
    name = "building_plan"
    reads_tikz = True
    aliases = ("floor_plan", "house_plan", "foundation_plan", "plan_view")
    domain = "engineering"
    layout_strategy = "drafting"
    summary = ("Floor plan or foundation plan of a building from its rooms and openings: walls, doors with their "
               "swing, windows, chained dimensions, floor areas and quantities.")
    spec_model = BuildingPlanSpec

    def to_tikz(self, spec: BuildingPlanSpec) -> str:
        return _Plan(spec).draw()

    def facts(self, spec: BuildingPlanSpec) -> Dict[str, Any]:
        return facts(spec)
