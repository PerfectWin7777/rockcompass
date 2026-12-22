"""TikZ translation of the ``optics`` tool.

All positions come from :mod:`.engine`; this module only writes them out.
"""

import math
from typing import Any, Dict, List, Optional, Tuple

from ...registry import register
from ...render.escape import math_label, safe_math, safe_mixed, strip_dollars
from .._base import BaseTool
from . import engine as e
from . import schema as s

TIP = "{Stealth[length=2.2mm, width=1.6mm]}"
ARROW = "-{Latex[length=2.6mm, width=2mm]}"
MID = ("postaction={decorate}, decoration={markings, mark=at position 0.55 with "
       "{\\arrow{Stealth[length=2.2mm, width=1.7mm]}}}")


def _n(x: float) -> str:
    text = f"{float(x):.4f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


def _xy(p) -> str:
    return f"({_n(p[0])},{_n(p[1])})"


def _math(text: Optional[str]) -> str:
    if not text:
        return ""
    if "$" in text:
        return safe_mixed(text)
    return math_label(text)


def _text(text: Optional[str]) -> str:
    return safe_mixed(text) if text else ""


def _fmt(x: float, decimals: int) -> str:
    text = f"{x:.{decimals}f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


def _angle_name(name: str, value: float, decimals: int) -> str:
    return _math(name) if name else f"${_fmt(value, decimals)}^\\circ$"


class _Figure:
    def __init__(self, spec: s.OpticsSpec):
        self.spec = spec
        self.config = spec.config
        self.scene = spec.scene
        self.lines: List[str] = []
        self.facts: Dict[str, Any] = {"scene": self.scene.type}
        self.axis_labels: List[Tuple[float, str, str]] = []
        self.down_arrows: List[float] = []
        self.unit_cm = 1.0

    # ------------------------------------------------------------ helpers
    def add(self, *lines: str) -> None:
        self.lines.extend(lines)

    def segment(self, a, b, color: str, arrow: bool, dashed: bool = False, width: str = "semithick") -> None:
        style = [color, width]
        if dashed:
            style += ["dashed", "thin"]
            style.remove(width)
        elif arrow:
            style.append(MID)
        self.add(f"  \\draw[{', '.join(style)}] {_xy(a)} -- {_xy(b)};")

    def arc(self, center, a_from: float, a_to: float, radius: float, label: str, color: str = "black") -> None:
        delta = (a_to - a_from + 180) % 360 - 180
        if abs(delta) < 0.5:
            return
        c = center
        start = (c[0] + radius * math.cos(math.radians(a_from)), c[1] + radius * math.sin(math.radians(a_from)))
        self.add(f"  \\draw[{color}, thin] {_xy(start)} arc[start angle={_n(a_from)}, end angle={_n(a_from + delta)}, "
                 f"radius={_n(radius)}];")
        if label:
            mid = math.radians(a_from + delta / 2)
            spot = (c[0] + (radius + 0.28 * self.unit_cm) * math.cos(mid), c[1] + (radius + 0.28 * self.unit_cm) * math.sin(mid))
            self.add(f"  \\node[{color}, inner sep=1pt, font=\\small] at {_xy(spot)} {{{label}}};")

    def arrow_object(self, x: float, h: float, color: str, labels: Tuple[str, str], dashed: bool = False) -> None:
        style = f"{color}, very thick, {ARROW}" + (", dashed" if dashed else "")
        self.add(f"  \\draw[{style}] ({_n(x)},0) -- ({_n(x)},{_n(h)});")
        foot, top = ("below", "above") if h > 0 else ("above", "below")
        if h < 0:
            self.down_arrows.append(x)
        if labels[0] and foot == "below":
            self.axis_labels.append((x, labels[0], color))
        elif labels[0]:
            self.add(f"  \\node[{color}, {foot}, inner sep=2pt] at ({_n(x)},0) {{{_math(labels[0])}}};")
        if labels[1]:
            self.add(f"  \\node[{color}, {top}, inner sep=2pt] at ({_n(x)},{_n(h)}) {{{_math(labels[1])}}};")

    def axis(self, x_range, label: Optional[str] = None) -> None:
        node = f" node[right] {{{_math(label)}}}" if label else ""
        self.add(f"  \\draw[-{TIP}, thin] ({_n(x_range[0])},0) -- ({_n(x_range[1])},0){node};")

    def grid(self, x_range, y_range) -> None:
        if self.config.grid:
            x0, x1 = math.floor(x_range[0]), math.ceil(x_range[1])
            y0, y1 = math.floor(y_range[0]), math.ceil(y_range[1])
            self.add(f"  \\draw[gray!25, very thin, step=1] ({x0},{y0}) grid ({x1},{y1});")

    def point_on_axis(self, x: float, label: str, below: bool = True, color: str = "black") -> None:
        if not label:
            return
        self.add(f"  \\fill[{color}] ({_n(x)},0) circle[radius=1.2pt];")
        self.axis_labels.append((x, label, color))

    def flush_axis_labels(self, k: float) -> None:
        """Write the names under the axis, merging those at the same point and staggering close ones."""
        groups: List[List] = []
        for x, label, color in sorted(self.axis_labels, key=lambda t: t[0]):
            if groups and abs(groups[-1][0] - x) < 1e-6:
                groups[-1][1].append(label)
            else:
                groups.append([x, [label], color])
        last_x, staggered = None, False
        for x, labels, color in groups:
            names = list(dict.fromkeys(labels))
            shown = [m for m in (safe_math(n) for n in names) if m]
            text = "$" + " = ".join(shown) + "$" if shown else ""
            close = last_x is not None and (x - last_x) * k < 0.6
            staggered = close and not staggered
            shift = ", yshift=-10pt" if staggered else ""
            side = "below left" if any(abs(x - a) * k < 0.25 for a in self.down_arrows) else "below"
            self.add(f"  \\node[{color}, {side}, inner sep=3pt, font=\\small{shift}] at ({_n(x)},0) {{{text}}};")
            last_x = x

    def texts(self, items: List[s.Text]) -> None:
        for t in items:
            self.add(f"  \\node[{t.color}, anchor={t.anchor}] at {_xy(t.at)} {{{_text(t.text)}}};")

    def wrap(self, xscale: float, yscale: float) -> str:
        head = f"\\begin{{tikzpicture}}[x={_n(xscale)}cm, y={_n(yscale)}cm, line join=round, line cap=round]"
        return "\n".join([head] + self.lines + ["\\end{tikzpicture}"])

    def scale_for(self, x_range) -> float:
        if self.config.scale:
            return self.config.scale
        return self.config.width / max(x_range[1] - x_range[0], 1e-6)

    # ------------------------------------------------------------ scenes
    def build(self) -> str:
        return getattr(self, "_" + self.scene.type)()

    def _lenses(self) -> str:
        sc: s.LensesScene = self.scene
        sol = e.solve_lenses(sc, self.config)
        self.facts.update(sol.facts)
        k = self.scale_for(sol.x_range)
        self.unit_cm = 1 / k
        y_k = k * self.config.y_scale
        x_lo, x_hi = sol.x_range
        self.grid(sol.x_range, sol.y_range)
        self.axis(sol.x_range, sc.axis_label)

        # lenses
        for st in sol.stages:
            lens = st.lens
            hits = [abs(p[1]) for ray in sol.rays for p in ray.hits if abs(p[0] - lens.at) < 1e-9]
            sizes = hits + [abs(st.obj.h or 0), abs(st.img.h or 0) if not st.img.at_infinity else 0]
            half = lens.height / 2 if lens.height else max(1.15 * max(sizes, default=1.0), 0.6)
            if lens.kind == "converging":
                tips = "{Latex[length=2.8mm, width=2.4mm]}-{Latex[length=2.8mm, width=2.4mm]}"
            else:
                tips = "{Latex[length=2.8mm, width=2.4mm, reversed]}-{Latex[length=2.8mm, width=2.4mm, reversed]}"
            self.add(f"  \\draw[very thick, {tips}] ({_n(lens.at)},{_n(-half)}) -- ({_n(lens.at)},{_n(half)})"
                     + (f" node[above, inner sep=3pt] {{{_math(lens.label)}}};" if lens.label else ";"))
            if lens.center_label:
                self.add(f"  \\node[below right, inner sep=2pt, font=\\small] at ({_n(lens.at)},0) "
                         f"{{{_math(lens.center_label)}}};")
            if lens.show_foci:
                f_obj, f_img = lens.focus_labels
                self.point_on_axis(lens.at - st.f, f_obj)
                self.point_on_axis(lens.at + st.f, f_img)
            if lens.show_double_foci:
                for x, name in ((lens.at - 2 * st.f, lens.focus_labels[0]), (lens.at + 2 * st.f, lens.focus_labels[1])):
                    self.point_on_axis(x, "2" + strip_dollars(name) if name else "")
            if lens.focal_planes:
                for x in (lens.at - st.f, lens.at + st.f):
                    self.add(f"  \\draw[gray, dotted] ({_n(x)},{_n(sol.y_range[0])}) -- ({_n(x)},{_n(sol.y_range[1])});")

        # object
        if sc.object is not None:
            self.arrow_object(sc.object.at, sc.object.height, sc.object_color, sc.object.labels)

        if not sc.exercise_mode:
            for ray in sol.rays:
                pts = ray.points
                for a, b in zip(pts, pts[1:]):
                    if b[0] - a[0] > 1e-9:
                        self.segment(a, b, ray.color, sc.rays.arrows)
                for a, b in ray.virtual:
                    self.segment(a, b, ray.color, False, dashed=True)
            if sc.rays.construction_points and sc.object is not None:
                names = {"parallel": "I", "focus": "J"}
                for ray in sol.rays:
                    if ray.name in names and ray.hits:
                        p = ray.hits[0]
                        self.add(f"  \\fill {_xy(p)} circle[radius=1.3pt] node[above right, inner sep=1pt, "
                                 f"font=\\small] {{${names[ray.name]}$}};")
            if sc.images.show:
                self._lens_images(sc, sol)

        for d in sc.dimensions:
            a, b = (d.between[0], d.y), (d.between[1], d.y)
            self.add(f"  \\draw[{TIP}-{TIP}, thin] {_xy(a)} -- {_xy(b)} node[midway, fill=white, inner sep=1.5pt, "
                     f"font=\\small] {{{_text(d.text)}}};")
        self.flush_axis_labels(k)
        self.texts(sc.texts)
        return self.wrap(k, y_k)

    def _lens_images(self, sc: s.LensesScene, sol: e.LensSystem) -> None:
        n = len(sol.stages)
        if sc.images.labels:
            labels = [tuple(p) for p in sc.images.labels]
        elif n == 1:
            labels = [("A'", "B'")]
        else:
            labels = [(f"A_{i + 1}", f"B_{i + 1}") for i in range(n - 1)] + [("A'", "B'")]
        for (st, names) in zip(sol.stages, labels):
            img = st.img
            if img.at_infinity or not (sol.x_range[0] <= img.x <= sol.x_range[1]):
                continue
            real = img.x > st.lens.at
            self.arrow_object(img.x, img.h, sc.images.color, names, dashed=not real)
            if sc.images.projection_lines:
                self.add(f"  \\draw[gray, dotted] ({_n(img.x)},{_n(img.h)}) -- ({_n(st.lens.at)},{_n(img.h)});")

    def _mirror(self) -> str:
        sc: s.MirrorScene = self.scene
        sol = e.solve_mirror(sc, self.config)
        self.facts.update(sol.facts)
        k = self.scale_for(sol.x_range)
        self.unit_cm = 1 / k
        self.grid(sol.x_range, sol.y_range)
        self.axis(sol.x_range)
        x = sc.at
        sizes = [abs(sc.object.height)] + [abs(p[1]) for r in sol.rays for p in r.points[1:2]]
        if not sol.image.at_infinity:
            sizes.append(abs(sol.image.h))
        half = sc.height / 2 if sc.height else max(1.2 * max(sizes), 0.6)
        self.add(f"  \\draw[very thick] ({_n(x)},{_n(-half)}) -- ({_n(x)},{_n(half)});")
        if sc.kind != "plane":
            dx = -0.25 if sc.kind == "concave" else 0.25
            self.add(f"  \\draw[very thick] ({_n(x)},{_n(half)}) -- ++({dx}cm,0.22cm);",
                     f"  \\draw[very thick] ({_n(x)},{_n(-half)}) -- ++({dx}cm,-0.22cm);")
        # hatching behind the mirror
        steps = max(4, int(2 * half * k / 0.28))
        for i in range(steps + 1):
            y = -half + 2 * half * i / steps
            self.add(f"  \\draw[thin] ({_n(x)},{_n(y)}) -- ++(0.2cm,-0.2cm);")
        name_s, name_f, name_c = sc.labels
        self.add(f"  \\node[below right, inner sep=2pt, font=\\small] at ({_n(x)},0) {{{_math(name_s)}}};")
        if sol.f is not None:
            self.point_on_axis(x - sol.f, name_f)
            self.point_on_axis(x - 2 * sol.f, name_c)
        self.arrow_object(sc.object.at, sc.object.height, sc.object_color, sc.object.labels)
        if not sc.exercise_mode:
            for ray in sol.rays:
                pts = ray.points
                for a, b in zip(pts, pts[1:]):
                    self.segment(a, b, ray.color, sc.arrows)
                for a, b in ray.virtual:
                    self.segment(a, b, ray.color, False, dashed=True)
            img = sol.image
            if sc.show_image and not img.at_infinity and sol.x_range[0] <= img.x <= sol.x_range[1]:
                self.arrow_object(img.x, img.h, sc.image_color, sc.image_labels, dashed=img.x > x)
        self.flush_axis_labels(k)
        self.texts(sc.texts)
        return self.wrap(k, k * self.config.y_scale)

    def _refraction(self) -> str:
        sc: s.RefractionScene = self.scene
        f = e.refraction_facts(sc)
        self.facts.update(f)
        L = sc.length
        span = (-1.35 * L, 1.35 * L)
        k = self.config.scale or self.config.width / (span[1] - span[0])
        self.unit_cm = 1 / k
        dec = self.config.decimals
        tir = f.get("total_internal_reflection")
        top, bottom = 1.1 * L, (-0.45 * L if tir else -1.1 * L)
        if sc.first.fill:
            self.add(f"  \\fill[{sc.first.fill}] ({_n(span[0])},0) rectangle ({_n(span[1])},{_n(top)});")
        if sc.second.fill:
            self.add(f"  \\fill[{sc.second.fill}] ({_n(span[0])},{_n(bottom)}) rectangle ({_n(span[1])},0);")
        self.add(f"  \\draw[thick] ({_n(span[0])},0) -- ({_n(span[1])},0);")
        if sc.show_normal:
            self.add(f"  \\draw[dashed, gray] (0,{_n(top * 0.95)}) -- (0,{_n(bottom * 0.95)});")
        for medium, n_name, y, anchor in ((sc.first, "n_1", 0.92 * top, "north west"),
                                          (sc.second, "n_2", 0.92 * bottom, "south west")):
            name = (_text(medium.label) + " " if medium.label else "") + f"(${n_name} = {_fmt(medium.index, 3)}$)"
            self.add(f"  \\node[anchor={anchor}, font=\\small] at ({_n(span[0] + 0.05 * L)},{_n(y)}) {{{name}}};")
        sgn = 1 if sc.from_side == "left" else -1
        i1 = sc.incidence
        start = (-sgn * L * math.sin(math.radians(i1)), L * math.cos(math.radians(i1)))
        self.segment(start, (0, 0), "red", True, width="thick")
        radius = 0.32 * L
        self.arc((0, 0), 90, 90 + sgn * i1, radius, _angle_name(sc.angle_labels[0], i1, dec), "red")
        if sc.show_reflected or tir:
            end = (sgn * L * math.sin(math.radians(i1)), L * math.cos(math.radians(i1)))
            self.segment((0, 0), end, "red!70!black", True, width="thick" if tir else "semithick")
            self.arc((0, 0), 90, 90 - sgn * i1, radius * 0.8, _angle_name(sc.reflection_label, i1, dec), "red!70!black")
        if not tir:
            i2 = f["refraction_deg"]
            end = (sgn * L * math.sin(math.radians(i2)), -L * math.cos(math.radians(i2)))
            self.segment((0, 0), end, "blue!80!black", True, width="thick")
            self.arc((0, 0), -90, -90 + sgn * i2, radius, _angle_name(sc.angle_labels[1], i2, dec), "blue!80!black")
        if sc.point_label:
            self.add(f"  \\fill (0,0) circle[radius=1.3pt] node[below {'left' if sgn > 0 else 'right'}, inner sep=2pt] "
                     f"{{{_math(sc.point_label)}}};")
        self.texts(sc.texts)
        return self.wrap(k, k)

    def _prism(self) -> str:
        sc: s.PrismScene = self.scene
        sol = e.solve_prism(sc)
        self.facts.update(sol.facts)
        L = sc.side
        xs = [p[0] for path in sol.paths for p in path.points] + [sol.left_base[0], sol.right_base[0]]
        k = self.config.scale or self.config.width / max(max(xs) - min(xs), 1e-6)
        self.unit_cm = 1 / k
        dec = self.config.decimals
        self.add(f"  \\filldraw[fill={sc.fill}, draw=black, thick] {_xy(sol.apex)} -- {_xy(sol.left_base)} -- "
                 f"{_xy(sol.right_base)} -- cycle;")
        if sc.apex_label:
            self.add(f"  \\node[above, inner sep=3pt] at {_xy(sol.apex)} {{{_math(sc.apex_label)}}};")
        single = len(sol.paths) == 1
        for path in sol.paths:
            pts = path.points
            for i, (a, b) in enumerate(zip(pts, pts[1:])):
                self.segment(a, b, path.color, i in (0, len(pts) - 2), width="thick")
            if path.label and path.d_out is not None:
                self.add(f"  \\node[{path.color}, anchor=west, inner sep=2pt, font=\\small] at {_xy(pts[-1])} "
                         f"{{{_text(path.label)}}};")
        first = sol.paths[0]
        if sc.show_normals and single:
            entry = first.points[1]
            nrm = first.entry_normal
            self.add(f"  \\draw[gray, dashed] {_xy(_along(entry, nrm, 0.35 * L))} -- {_xy(_along(entry, nrm, -0.3 * L))};")
            if first.exit_normal is not None and first.d_out is not None:
                ex = first.points[-2]
                en = first.exit_normal
                self.add(f"  \\draw[gray, dashed] {_xy(_along(ex, en, 0.35 * L))} -- {_xy(_along(ex, en, -0.3 * L))};")
        if sc.show_angles and single and first.d_out is not None:
            entry, ex = first.points[1], first.points[-2]
            back = (-first.d_in[0], -first.d_in[1])
            r = 0.22 * L
            self.arc(entry, e.angle_of(first.entry_normal), e.angle_of(back), r,
                     _angle_name(sc.angle_labels[0], sc.incidence, dec), "red!70!black")
            emergence = first.facts.get("emergence_deg")
            self.arc(ex, e.angle_of(first.exit_normal), e.angle_of(first.d_out), r,
                     _angle_name(sc.angle_labels[1], emergence if emergence is not None else 0.0, dec), "red!70!black")
            q = _meet(entry, first.d_in, ex, first.d_out)
            if q is not None and math.hypot(q[0] - entry[0], q[1] - entry[1]) < 2.5 * L:
                self.segment(entry, q, "gray", False, dashed=True)
                self.segment(ex, q, "gray", False, dashed=True)
                dev = first.facts.get("deviation_deg", 0.0) or 0.0
                self.arc(q, e.angle_of(first.d_in), e.angle_of(first.d_out),
                         min(0.45 * math.hypot(ex[0] - q[0], ex[1] - q[1]), 0.25 * L),
                         _angle_name(sc.angle_labels[2], dev, dec), "black")
        self.texts(sc.texts)
        return self.wrap(k, k)


def _along(p, d, t):
    return (p[0] + t * d[0], p[1] + t * d[1])


def _meet(p, d, q, f) -> Optional[Tuple[float, float]]:
    den = d[0] * f[1] - d[1] * f[0]
    if abs(den) < 1e-9:
        return None
    t = ((q[0] - p[0]) * f[1] - (q[1] - p[1]) * f[0]) / den
    return (p[0] + t * d[0], p[1] + t * d[1])


@register
class OpticsTool(BaseTool):
    name = "optics"
    reads_tikz = True
    aliases = ("geometrical_optics", "optics_bench", "lens_diagram")
    domain = "physics"
    layout_strategy = "width"
    layout_width_field = "config.width"
    layout_resets = {'config.scale': None}
    summary = ("Geometrical optics: thin lenses and lens systems with their characteristic rays and images, plane and "
               "spherical mirrors, refraction at a boundary and prisms, with images, magnifications and angles "
               "computed.")
    spec_model = s.OpticsSpec

    def to_tikz(self, spec: s.OpticsSpec) -> str:
        return _Figure(spec).build()

    def facts(self, spec: s.OpticsSpec) -> Dict[str, Any]:
        fig = _Figure(spec)
        fig.build()
        return fig.facts
