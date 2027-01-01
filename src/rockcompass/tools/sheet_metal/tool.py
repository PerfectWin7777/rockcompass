"""The ``sheet_metal`` tool: a sheet metal part and its development (flat pattern).

The part is drawn in elevation with a half plan view and numbered
generatrices; the development is drawn from the values computed by
:mod:`.engine`. Both share one scale, chosen so that they fit side by side.
"""

import math
from typing import Any, Dict, List, Sequence, Tuple

from ...drafting import Drawing, NumberFormat, choose_scale, paper_factor, pt, scale_fraction
from ...registry import register
from ...style import current, part, wanted
from ...render.escape import safe_text
from ...words import word
from .._base import BaseTool
from .engine import angles, bent_part, bent_profile, cone, cut_angle, facts, generatrix_heights, generatrix_label
from .schema import SheetMetalSpec

GAP = 2.0          # paper cm between the part and its development
Point = Tuple[float, float]


def _offset(pts: List[Point], dist: float) -> List[Point]:
    out = []
    for i, p in enumerate(pts):
        a = pts[max(i - 1, 0)]
        b = pts[min(i + 1, len(pts) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy) or 1
        out.append((p[0] - dy / n * dist, p[1] + dx / n * dist))
    return out


class _Sheet:
    def __init__(self, spec: SheetMetalSpec):
        self.spec = spec
        self.d = Drawing()
        self.nf = NumberFormat(spec.sign)

    def mm(self, value: float) -> str:
        return self.nf.num(value, 1)

    def deg(self, value: float, decimals: int = 2) -> str:
        return self.nf.num(value, decimals, math_mode=True)

    def heading(self, x: float, y: float, text: str) -> None:
        with part("view_names"):
            self.d.put_text((x, y + 0.45), rf"\textbf{{{text}}}", "south", r"\small")

    # ------------------------------------------------------------------ cylindrical parts
    def half_plan(self, r: float, k: float, cx: float, cy: float) -> None:
        """Half plan view under the elevation (first-angle projection), with the numbered generatrices."""
        d, spec, n = self.d, self.spec, self.spec.generatrices
        with part("plan_view"):
            d.raw(rf"\draw[rc thick] {pt((cx + r * k, cy))} arc[start angle=0, end angle=-180, radius={r * k:.3f}];")
        d.axis((cx - r * k - 0.2, cy), (cx + r * k + 0.2, cy), 0.05)
        for i in range(n // 2 + 1):
            a = math.pi * i / (n // 2)
            p = (cx - r * k * math.cos(a), cy - r * k * math.sin(a))
            if wanted("generatrices", spec.show.generatrices):
                with part("generatrices"):
                    d.segment((cx, cy), p, "rc thin", register=False)
                with part("generatrix_numbers"):
                    d.label(p, generatrix_label(i, n), "below" if 0 < i < n // 2 else ("left" if i == 0 else "right"),
                            font=r"\scriptsize", distance=0.08 if 0 < i < n // 2 else 0.32)       # past the end of the axis

    def cylinder_part(self, k: float, ox: float) -> Tuple[float, float]:
        """Elevation and half plan view; returns the right and top edges in paper cm."""
        spec, d, n = self.spec, self.d, self.spec.generatrices
        if spec.part == "elbow":
            return self.elbow_part(k, ox)
        r = spec.mean(spec.diameter) / 2
        hs = generatrix_heights(spec)
        xs = [-r * math.cos(a) for a in angles(n)]

        def X(x: float) -> float:
            return ox + (x + r) * k

        if spec.part == "branch":
            return self.branch_part(k, ox, r, X)
        h_left, h_right = hs[0], hs[n // 2]
        with part("elevation"):
            d.polygon([(X(-r), 0), (X(r), 0), (X(r), h_right * k), (X(-r), h_left * k)], "rc thick")
        if wanted("generatrices", spec.show.generatrices):
            with part("generatrices"):
                for i in range(1, n // 2):
                    d.segment((X(xs[i]), 0), (X(xs[i]), hs[i] * k), "rc thin")
        d.axis((X(0), -0.05), (X(0), max(hs) * k + 0.2), 0.05)
        if wanted("dimensions", spec.show.dimensions):
            d.dimension((X(-r), 0), (X(r), 0), -0.5, rf"$\varnothing${self.mm(2 * r)}")
            d.dimension((X(-r), h_left * k), (X(-r), 0), -0.5, self.mm(h_left))
            if spec.part == "oblique_cylinder":
                d.dimension((X(r), 0), (X(r), h_right * k), -0.5, self.mm(h_right))
                with part("cut_angle"):
                    d.segment((X(r), h_right * k), (X(r) - 1.4, h_right * k), "rc thin", register=False)
                    d.arc((X(r), h_right * k), 1.1, 180, 180 + spec.cut_angle, "rc thin")
                    d.label((X(r) - 1.15, h_right * k - 0.25), rf"${self.deg(spec.cut_angle, 1)}^\circ$", "left",
                            font=r"\footnotesize")
        self.half_plan(r, k, X(0), -r * k - 0.8)
        return X(r), max(hs) * k

    def branch_part(self, k: float, ox: float, r: float, X) -> Tuple[float, float]:
        spec, d, n = self.spec, self.d, self.spec.generatrices
        rc = spec.mean(spec.main_diameter) / 2
        H = spec.height
        with part("main_pipe"):
            d.circle((X(0), 0), rc * k, "rc thick")
        d.center_mark((X(0), 0), rc * k + 0.2)
        foot = math.sqrt(rc * rc - r * r) * k
        with part("branch"):
            d.segment((X(-r), foot), (X(-r), H * k), "rc thick")
            d.segment((X(r), foot), (X(r), H * k), "rc thick")
            d.segment((X(-r), H * k), (X(r), H * k), "rc thick")
        for i in range(1, n // 2):
            x = -r * math.cos(math.pi * i / (n // 2))
            if wanted("generatrices", spec.show.generatrices):
                with part("generatrices"):
                    d.segment((X(x), math.sqrt(rc * rc - x * x) * k), (X(x), H * k), "rc thin")
        d.axis((X(0), rc * k), (X(0), H * k + 0.2), 0.05)
        if wanted("dimensions", spec.show.dimensions):
            d.dimension((X(-r), H * k), (X(r), H * k), 0.45, rf"$\varnothing${self.mm(2 * r)}")
            d.dimension((X(-rc), -rc * k), (X(rc), -rc * k), -0.5, rf"$\varnothing${self.mm(2 * rc)}")
            d.dimension((X(r) + (rc - r) * k + 0.1, 0), (X(r) + (rc - r) * k + 0.1, H * k), -0.6, self.mm(H))
        self.half_plan(r, k, X(0), -rc * k - 0.9)
        return X(rc), H * k

    def elbow_part(self, k: float, ox: float) -> Tuple[float, float]:
        spec, d = self.spec, self.d
        r = spec.mean(spec.diameter) / 2
        Rc = spec.bend_radius
        beta = math.radians(cut_angle(spec))
        total = math.radians(spec.bend_angle)
        planes = [0.0] + [beta * (2 * j - 1) for j in range(1, spec.elements)] + [total]

        def P(theta: float, rho: float) -> Point:
            return (ox + rho * math.cos(theta) * k, rho * math.sin(theta) * k)

        def radius(theta: float, rho: float) -> float:
            end = abs(theta) < 1e-9 or abs(theta - total) < 1e-9
            return rho if end else rho / math.cos(beta)

        for a, b in zip(planes, planes[1:]):
            with part("elevation"):
                d.polygon([P(a, radius(a, Rc - r)), P(a, radius(a, Rc + r)), P(b, radius(b, Rc + r)),
                           P(b, radius(b, Rc - r))], "rc thick")
        axis_pts = [P(t, radius(t, Rc)) for t in planes]
        for p, q in zip(axis_pts, axis_pts[1:]):
            d.axis(p, q, 0.0)
        with part("points", "O"):
            d.dot((ox, 0), 0.04)
            d.label((ox, 0), "O", "below left", font=r"\footnotesize")
        if wanted("dimensions", spec.show.dimensions):
            d.dimension((ox, -0.4), (ox + Rc * k, -0.4), 0, f"R = {self.mm(Rc)}", extension_lines=False)
            d.dimension(P(0, Rc - r), P(0, Rc + r), -0.5, rf"$\varnothing${self.mm(2 * r)}")
            with part("beta"):
                d.segment((ox, 0), P(beta, (Rc - r) / math.cos(beta)), "rc thin", register=False)
                d.label(P(beta, (Rc - r) * 0.55), rf"$\beta = {self.deg(math.degrees(beta))}^\circ$", "right",
                        font=r"\footnotesize")
        xs = [P(t, rad)[0] for t in planes for rad in (Rc - r, Rc + r)]
        ys = [P(t, rad)[1] for t in planes for rad in (Rc - r, Rc + r)]
        self.half_plan(r, k, P(0, Rc)[0], -0.9 - r * k)
        return max(xs), max(ys)

    def cylinder_development(self, k: float, ox: float) -> Tuple[float, float]:
        spec, d, n = self.spec, self.d, self.spec.generatrices
        L = math.pi * spec.mean(spec.diameter)
        hs = generatrix_heights(spec)
        elbow = spec.part == "elbow"
        factor = 2 if elbow else 1

        def X(i: int) -> float:
            return ox + L * i / n * k

        self.ground([(X(i), hs[i] * k) for i in range(n + 1)] + [(X(i), -hs[i] * k if elbow else 0.0) for i in range(n, -1, -1)])
        with part("development"):
            for sign in ((1, -1) if elbow else (1,)):
                pts = [(X(i), sign * hs[i] * k) for i in range(n + 1)]
                if spec.part == "cylinder":
                    d.line(pts, "rc thick")
                else:
                    d.raw(r"\draw[rc thick] plot[smooth] coordinates {" + " ".join(pt(p) for p in pts) + "};")
                    d._register(pts)
        if not elbow:
            with part("development"):
                d.segment((X(0), 0), (X(n), 0), "rc thick")
        for i in range(n + 1):
            top, bottom = hs[i] * k, (-hs[i] * k if elbow else 0)
            if wanted("generatrices", spec.show.generatrices) or i in (0, n):
                with part("development" if i in (0, n) else "generatrices"):
                    d.segment((X(i), bottom), (X(i), top), "rc thick" if i in (0, n) else "rc thin")
            if wanted("generatrices", spec.show.generatrices):
                with part("generatrix_numbers"):
                    d.put_text((X(i), bottom - 0.08), generatrix_label(i, n), "north", r"\scriptsize")
        if elbow:
            d.axis((X(0) - 0.2, 0), (X(n) + 0.2, 0), 0.0)
        low = (min(-h * k for h in hs) if elbow else 0) - 0.45
        if wanted("dimensions", spec.show.dimensions):
            lab = rf"$\pi D_m = {self.nf.num(L, 1, math_mode=True)}$" if spec.show.values else r"$\pi D_m$"
            d.dimension((X(0), low), (X(n), low), -0.15, lab, extension_lines=False)
            if spec.part == "cylinder":
                d.dimension((X(n), 0), (X(n), hs[0] * k), -0.45, self.mm(hs[0]))
            elif spec.show.values:
                d.dimension((X(0), -hs[0] * k if elbow else 0), (X(0), hs[0] * k), 0.45, self.mm(hs[0] * factor))
                half = n // 2
                d.dimension((X(half), -hs[half] * k if elbow else 0), (X(half), hs[half] * k), -0.45,
                            self.mm(hs[half] * factor))
        self.heading((X(0) + X(n)) / 2, max(hs) * k + 0.4,
                     word("Development of a full element" if elbow else "Development"))
        if wanted("table", spec.show.table):
            with part("table"):
                self.table(hs, X(0), low - 1.0, factor)
        return X(n), max(hs) * k

    def table(self, hs: List[float], x0: float, y0: float, factor: int) -> None:
        """Lengths of the generatrices 0 to n/2."""
        d, n = self.d, self.spec.generatrices
        cols = n // 2 + 1
        w, h, head = 0.95, 0.42, 1.8
        right = x0 + head + w * cols
        d.rect((x0, y0 - 2 * h), (right, y0), "rc medium")
        d.segment((x0, y0 - h), (right, y0 - h), "rc thin")
        d.segment((x0 + head, y0), (x0 + head, y0 - 2 * h), "rc thin")
        d.put_text((x0 + head / 2, y0 - h / 2), word("Generatrix"), "center", r"\scriptsize")
        d.put_text((x0 + head / 2, y0 - 1.5 * h), word("Length (mm)"), "center", r"\scriptsize")
        for i in range(cols):
            x = x0 + head + i * w
            d.segment((x, y0), (x, y0 - 2 * h), "rc thin")
            d.put_text((x + w / 2, y0 - h / 2), str(i), "center", r"\scriptsize")
            d.put_text((x + w / 2, y0 - 1.5 * h), self.mm(hs[i] * factor), "center", r"\scriptsize")

    # ------------------------------------------------------------------ frustum
    def cone_part(self, k: float, ox: float) -> Tuple[float, float]:
        spec, d, n = self.spec, self.d, self.spec.generatrices
        c = cone(spec)
        R, r, H = c["R"], c["r"], spec.height

        def X(x: float) -> float:
            return ox + (x + R) * k

        with part("elevation"):
            d.polygon([(X(-R), 0), (X(R), 0), (X(r), H * k), (X(-r), H * k)], "rc thick")
        d.axis((X(0), -0.05), (X(0), H * k + 0.2), 0.05)
        if wanted("generatrices", spec.show.generatrices):
            with part("generatrices"):
                for i in range(1, n // 2):
                    a = math.pi * i / (n // 2)
                    d.segment((X(-R * math.cos(a)), 0), (X(-r * math.cos(a)), H * k), "rc thin")
        if wanted("dimensions", spec.show.dimensions):
            d.dimension((X(-R), 0), (X(R), 0), -0.5, rf"$\varnothing${self.mm(2 * R)}")
            d.dimension((X(-r), H * k), (X(r), H * k), 0.45, rf"$\varnothing${self.mm(2 * r)}")
            d.dimension((X(R), 0), (X(R), H * k), -0.7, self.mm(H))
        cy = -R * k - 0.8
        for rad in (R, r):
            if rad > 0:
                with part("plan_view"):
                    d.raw(rf"\draw[rc thick] {pt((X(0) + rad * k, cy))} arc[start angle=0, end angle=-180, "
                          rf"radius={rad * k:.3f}];")
        d.axis((X(-R) - 0.2, cy), (X(R) + 0.2, cy), 0.05)
        if wanted("generatrices", spec.show.generatrices):
            for i in range(n // 2 + 1):
                a = math.pi * i / (n // 2)
                p = (X(0) - R * k * math.cos(a), cy - R * k * math.sin(a))
                q = (X(0) - r * k * math.cos(a), cy - r * k * math.sin(a))
                with part("generatrices"):
                    d.segment(q, p, "rc thin", register=False)
                with part("generatrix_numbers"):
                    d.label(p, generatrix_label(i, n), "below" if 0 < i < n // 2 else ("left" if i == 0 else "right"),
                            font=r"\scriptsize", distance=0.08 if 0 < i < n // 2 else 0.32)       # past the end of the axis
        return X(R), H * k

    def ground(self, pts: Sequence[Point]) -> None:
        """The inside of a developed shape, when the style gives it a colour."""
        with part("development"):
            if current(kind="fills").get("fill"):
                self.d.raw(r"\fill[white] " + " -- ".join(pt(p) for p in pts) + " -- cycle;")

    def cone_development(self, k: float, ox: float) -> Tuple[float, float]:
        spec, d, n = self.spec, self.d, self.spec.generatrices
        c = cone(spec)
        Rg, rg, theta = c["Rg"], c["rg"], c["theta"]
        a0 = 90 + theta / 2                     # the sector is symmetric about the vertical
        span = 2 * Rg * k * (math.sin(math.radians(theta / 2)) if theta < 180 else 1)
        cx = ox + span / 2
        if theta > 180:
            lowest = min(Rg * math.sin(math.radians(a0 - theta * t)) for t in (0, 0.5, 1))
        else:
            lowest = min(rg * math.sin(math.radians(a0)), Rg * math.sin(math.radians(a0)))
        cy = -lowest * k

        def pol(rad: float, ang: float) -> Point:
            return (cx + rad * k * math.cos(math.radians(ang)), cy + rad * k * math.sin(math.radians(ang)))

        turn = [a0 - theta * i / 60 for i in range(61)]
        self.ground([pol(Rg, a) for a in turn] + [pol(rg, a) for a in reversed(turn)])
        for rad in (Rg, rg):
            if rad > 0:
                with part("development"):
                    d.raw(rf"\draw[rc thick] {pt(pol(rad, a0))} arc[start angle={a0:.3f}, end angle={a0 - theta:.3f}, "
                          rf"radius={rad * k:.3f}];")
                    d._register([pol(rad, a0 - theta * i / 24) for i in range(25)])
        with part("development"):
            d.segment(pol(rg, a0), pol(Rg, a0), "rc thick")
            d.segment(pol(rg, a0 - theta), pol(Rg, a0 - theta), "rc thick")
        for i in range(n + 1):
            a = a0 - theta * i / n
            if wanted("generatrices", spec.show.generatrices):
                if 0 < i < n:
                    with part("generatrices"):
                        d.segment(pol(rg, a), pol(Rg, a), "rc thin")
                with part("generatrix_numbers"):
                    d.put_text(pol(Rg + 0.25 / k, a), generatrix_label(i, n), "center", r"\scriptsize")
        for a in (a0, a0 - theta):
            with part("construction_lines"):
                d.segment((cx, cy), pol(rg, a), "rc thin", register=False)
        with part("points", "S"):
            d.dot((cx, cy), 0.035)
        if wanted("dimensions", spec.show.dimensions):
            values = spec.show.values
            d.dimension((cx, cy), pol(Rg, a0 - theta), -0.4, f"R = {self.mm(Rg)}" if values else "R")
            if rg > 0:
                d.dimension((cx, cy), pol(rg, a0), 0.3, f"r = {self.mm(rg)}" if values else "r")
            ar = max(rg, Rg * 0.3) * k * 0.5
            with part("sector_angle"):
                d.arc((cx, cy), ar, a0 - theta, a0, "rc thin")
            d.put_text((cx, cy + ar + 0.06), r"$\theta$", "south", r"\footnotesize")
            if values:
                low = min(cy, pol(rg, a0)[1], pol(Rg, a0 - theta)[1])
                with part("sector_angle"):
                    d.put_text((cx, low - 0.85), rf"$\theta = {self.deg(theta)}^\circ$", "north", r"\footnotesize")
        with part("points", "S"):                                              # above the dot, in the arc of theta or out of it
            d.place_text([((cx, cy + 0.05), "south"), ((cx - 0.06, cy + 0.04), "south east"), ((cx + 0.06, cy + 0.04), "south west"),
                          ((cx - 0.06, cy - 0.05), "north east"), ((cx + 0.06, cy - 0.05), "north west")], "S", r"\footnotesize")
        top = cy + Rg * k
        self.heading(cx, top + 0.45, word("Development (mean diameters)"))
        xs = [pol(rad, a0 - theta * t / 20)[0] for rad in (rg, Rg) for t in range(21)]
        return max(xs), top

    # ------------------------------------------------------------------ bent part
    def bent_part(self, k: float, ox: float) -> Tuple[float, float]:
        spec, d = self.spec, self.d
        mid, starts = bent_profile(spec)
        xs, ys = [p[0] for p in mid], [p[1] for p in mid]
        minx, miny = min(xs), min(ys)

        def T(p: Point) -> Point:
            return (ox + (p[0] - minx) * k, (p[1] - miny) * k)

        e = spec.thickness
        inner = [T(p) for p in _offset(mid, e / 2)]
        outer = [T(p) for p in _offset(mid, -e / 2)]
        with part("sheet"):
            d.polygon(inner + list(reversed(outer)), "rc thick", fill="black!25")
        if wanted("dimensions", spec.show.dimensions):
            for i, length in enumerate(spec.straight_lengths):
                a, b = mid[starts[i]], mid[starts[i] + 1]
                d.dimension(T(a), T(b), -0.45 - e / 2 * k, self.mm(length))
            with part("data"):
                d.put_text((ox, -0.6), rf"$e = {self.nf.num(e, 1, math_mode=True)}$, "
                                       rf"$R_i = {self.nf.num(spec.inner_radius, 1, math_mode=True)}$",
                           "north west", r"\footnotesize")
        return ox + (max(xs) - minx) * k, (max(ys) - miny) * k

    def bent_development(self, k: float, ox: float) -> Tuple[float, float]:
        spec, d = self.spec, self.d
        b = bent_part(spec)
        L, W = b["length"], spec.width
        with part("development"):
            d.rect((ox, 0), (ox + L * k, W * k), "rc thick")
        x = 0.0
        marks = [0.0]
        for i, length in enumerate(spec.straight_lengths):
            x += length
            marks.append(x)
            if i < len(b["arcs"]):
                bend = ox + (x + b["arcs"][i] / 2) * k        # bend line: middle of the bend allowance
                with part("bend_lines"):
                    d.segment((bend, -0.15), (bend, W * k + 0.15), "rc axis", register=False)
                x += b["arcs"][i]
                marks.append(x)
        if wanted("dimensions", spec.show.dimensions):
            labels = []
            for i, length in enumerate(spec.straight_lengths):
                labels.append(self.mm(length))
                if i < len(b["arcs"]):
                    labels.append(self.mm(b["arcs"][i]) if spec.show.values else "?")
            d.chain_dimensions([(ox + m * k, -0.45) for m in marks], 0, labels)
            d.dimension((ox, -1.2), (ox + L * k, -1.2), 0, f"L = {self.mm(L)}" if spec.show.values else "L = ?",
                        extension_lines=False)
            d.dimension((ox + L * k, 0), (ox + L * k, W * k), -0.45, self.mm(W))
        self.heading(ox + L * k / 2, W * k + 0.35, word("Flat blank (bend lines dash-dotted)"))
        return ox + L * k, W * k

    # ------------------------------------------------------------------ sheet
    def extents(self) -> Tuple[float, float, float, float]:
        """Width and height (mm) of the part and of its development, for the scale."""
        spec = self.spec
        if spec.part == "frustum":
            c = cone(spec)
            sector = 2 * c["Rg"] * (math.sin(math.radians(c["theta"] / 2)) if c["theta"] < 180 else 1)
            return 2 * c["R"], spec.height + 2 * c["R"], sector, c["Rg"] * 1.6
        if spec.part == "bent_part":
            mid, _ = bent_profile(spec)
            return (max(p[0] for p in mid) - min(p[0] for p in mid), max(p[1] for p in mid) - min(p[1] for p in mid),
                    bent_part(spec)["length"], spec.width)
        dm = spec.mean(spec.diameter)
        hs = generatrix_heights(spec)
        if spec.part == "elbow":
            return spec.bend_radius + dm, spec.bend_radius + 2 * dm, math.pi * dm, 2 * max(hs)
        if spec.part == "branch":
            dc = spec.mean(spec.main_diameter)
            return dc, spec.height + dc, math.pi * dm, max(hs)
        return dm, max(hs) + dm, math.pi * dm, max(hs)

    def draw(self) -> str:
        spec, d = self.spec, self.d
        show_part = spec.figure in ("part", "part_and_development")
        show_dev = spec.figure in ("development", "part_and_development")
        part_w, part_h, dev_w, dev_h = self.extents()
        width = (part_w if show_part else 0) + (dev_w if show_dev else 0)
        height = max(part_h if show_part else 0, dev_h if show_dev else 0)
        scale = choose_scale(width, height, "mm", 15.0 - (GAP if show_part and show_dev else 0), 11.0)
        k = paper_factor(scale, "mm")
        x, top = 0.0, 0.0
        if show_part:
            if spec.part == "frustum":
                right, top = self.cone_part(k, 0.0)
            elif spec.part == "bent_part":
                right, top = self.bent_part(k, 0.0)
            else:
                right, top = self.cylinder_part(k, 0.0)
            self.heading(right / 2, top + 0.6,
                         word("Profile of the part" if spec.part == "bent_part" else "Elevation and half plan view"))
            x = right + GAP + 0.8
        if show_dev:
            if spec.part == "frustum":
                _, t2 = self.cone_development(k, x)
            elif spec.part == "bent_part":
                _, t2 = self.bent_development(k, x)
            else:
                _, t2 = self.cylinder_development(k, x)
            top = max(top, t2)
        xs = [b.x0 for b in d.texts] + [b.x1 for b in d.texts]
        y_top = max([b.y1 for b in d.texts] + [top]) + 0.3
        center = (min(xs) + max(xs)) / 2 if xs else 0
        if spec.title:
            with part("title"):
                d.put_text((center, y_top + 0.45), rf"\textbf{{{safe_text(spec.title, 80)}}}", "south", r"\normalsize")
        with part("scale"):
            d.put_text((center, y_top), f"{word('Scale')} {scale_fraction(scale)}, {word('dimensions in mm')}", "south", r"\footnotesize")
        return d.to_tikz()


@register
class SheetMetalTool(BaseTool):
    name = "sheet_metal"
    reads_tikz = True
    aliases = ("development", "flat_pattern", "sheet_metal_development", "plate_work")
    domain = "engineering"
    layout_strategy = "drafting"
    summary = ("Sheet metal parts and their developments: cylinders, oblique cuts, frustums, branch pipes, "
               "segmented elbows and bent parts, with radii, sector angle and generatrix lengths computed.")
    spec_model = SheetMetalSpec

    def to_tikz(self, spec: SheetMetalSpec) -> str:
        return _Sheet(spec).draw()

    def facts(self, spec: SheetMetalSpec) -> Dict[str, Any]:
        return facts(spec)
