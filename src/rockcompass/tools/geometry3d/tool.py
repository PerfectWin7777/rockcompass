"""TikZ translation of the ``geometry3d`` tool.

Space is projected onto the page in Python; the TikZ code holds only page
coordinates, so no 3D package is needed. Every line is split into visible
(solid) and hidden (dashed) parts by :class:`.engine.Visibility`.
"""

import math
from typing import Any, Dict, List, Tuple

import numpy as np

from ...drafting.drawing import text_size
from ...registry import register
from ...style import Parts, current, part, restored, stack, wanted
from ...render.escape import math_label, safe_mixed
from .._axis import _crosses
from .._base import BaseTool
from . import engine as g
from . import schema as s
from .construct import Draw, Scene

ARROW = "-{Stealth[length=2.6mm, width=1.8mm]}"
DIRECTIONS = ["right", "above right", "above", "above left", "left", "below left", "below", "below right"]


def _n(x: float) -> str:
    text = f"{float(x):.4f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


def _math(text) -> str:
    if not text:
        return ""
    if "$" in text:
        return safe_mixed(text)
    return math_label(text)


class _Figure:
    def __init__(self, spec: s.Geometry3DSpec):
        self.spec = spec
        self.config = spec.config
        self.scene: Scene = spec._scene
        self.proj = g.Projector(self.config.view)
        pts = list(self.scene.points.values())
        for sol in self.scene.solids.values():
            pts += sol.outline_points(self.proj)
        for d in self.scene.draws:
            pts += list(d.points)
        if self.config.axes and self.config.axes.show:
            o = g.vec(self.config.axes.origin)
            pts += [o] + [o + l * e for l, e in zip(self.config.axes.length, np.eye(3))]
        arr = np.array(pts) if pts else np.zeros((1, 3))
        self.size = float(np.linalg.norm(arr.max(axis=0) - arr.min(axis=0))) or 1.0
        self.vis = g.Visibility(list(self.scene.solids.values()), self.proj, self.size)
        flat = np.array([self.proj(p) for p in pts]) if pts else np.zeros((1, 2))
        self._outlines = None
        self.center2d = flat.mean(axis=0)
        self.layers: Dict[str, Parts] = {k: Parts() for k in ("fill", "hidden", "visible", "marks", "labels")}

    # ----------------------------------------------------------------- helpers
    def xy(self, p) -> str:
        x, y = self.proj(p)
        return f"({_n(x)},{_n(y)})"

    def path(self, pts) -> str:
        return " -- ".join(self.xy(p) for p in pts)

    def stroke(self, pts, visible: bool, color: str, thickness: str, line: str = "solid", closed: bool = False):
        pts = [p for i, p in enumerate(pts) if i == 0 or np.linalg.norm(p - pts[i - 1]) > 1e-9 * self.size]
        if len(pts) < 2:
            return
        if visible:
            style = [color, thickness] + ([line] if line != "solid" else [])
            layer = "visible"
        else:
            style = [color, "thin", line if line != "solid" else self.config.hidden_style]
            layer = "hidden"
        cycle = " -- cycle" if closed else ""
        names = stack()                                     # "SH" is more precise than "hidden_edges"
        with restored(names if visible else (*names[:-1], "hidden_edges", *names[-1:])):
            self.layers[layer].append(f"  \\draw[{', '.join(style)}] {self.path(pts)}{cycle};")

    def curve(self, pts, closed: bool, color: str, thickness: str, line: str = "solid", visibility: str = "auto"):
        if visibility != "auto":
            self.stroke(pts + ([pts[0]] if closed else []), visibility == "visible", color, thickness, line)
            return
        runs = self.vis.split(pts, closed=closed)
        if closed and len(runs) == 1:
            self.stroke(pts, runs[0][0], color, thickness, line, closed=True)
            return
        for visible, run in runs:
            self.stroke(run, visible, color, thickness, line)

    def outlines(self) -> List[List[Tuple[float, float]]]:
        """The lines of the figure on the page, in cm, which the names keep off."""
        if self._outlines is None:
            k, self._outlines = self.config.scale, []
            for sol in self.scene.solids.values():
                self._outlines += [[*c.points, *c.points[:1]] if c.closed else list(c.points) for c in sol.curves(self.proj)]
            for d in self.scene.draws:
                if d.kind in ("curve", "vector"):
                    self._outlines.append([*d.points, *d.points[:1]] if d.closed else list(d.points))
            self._outlines = [[tuple(k * q for q in self.proj(p)) for p in line] for line in self._outlines]
        return self._outlines

    def name_side(self, p, text: str, usual: str) -> str:
        """The side of a point where its name is clear of every line: the usual one, else the nearest free one."""
        k = self.config.scale
        x, y = (k * q for q in self.proj(p))
        w, h = text_size(text, "\\normalsize")
        w, h = 0.85 * w, 0.8 * h
        start = list(DIRECTIONS).index(usual)
        for turn in (0, 1, -1, 2, -2, 3, -3, 4):
            side = DIRECTIONS[(start + turn) % 8]
            dx = ("right" in side) - ("left" in side)
            dy = ("above" in side) - ("below" in side)
            cx, cy = x + dx * (w / 2 + 0.07), y + dy * (h / 2 + 0.07)
            box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
            if not any(_crosses(line, box, 0.0) for line in self.outlines()):
                return side
        return usual

    def anchor(self, p, wanted: str = "auto") -> str:
        if wanted != "auto":
            return wanted
        x, y = self.proj(p)
        dx, dy = x - self.center2d[0], y - self.center2d[1]
        if math.hypot(dx, dy) < 1e-9:
            return "above right"
        k = int(round(math.degrees(math.atan2(dy, dx)) / 45)) % 8
        return DIRECTIONS[k]

    # ----------------------------------------------------------------- drawing
    def build(self) -> str:
        for sol in self.scene.solids.values():
            with part("solids", sol.kind, sol.name):
                self.solid(sol)
        for d in self.scene.draws:
            with part(*d.names):
                getattr(self, "draw_" + d.kind)(d)
        if self.config.axes and wanted("axes", self.config.axes.show):
            with part("axes"):
                self.axes(self.config.axes)
        for name in self.scene.dots:
            with part("points", name):
                self.layers["marks"].append(f"  \\fill {self.xy(self.scene.points[name])} circle[radius=1.3pt];")
        if self.config.labels:
            for name, (text, pos) in self.scene.labels.items():
                if not text:
                    continue
                p = self.scene.points[name]
                side = self.name_side(p, _math(text), self.anchor(p)) if pos == "auto" else pos
                with part("points", name):
                    self.layers["labels"].append(f"  \\node[{side}, inner sep=2pt] at {self.xy(p)} "
                                                 f"{{{_math(text)}}};")
        k = self.config.scale
        body = [line for key in ("fill", "hidden", "visible", "marks", "labels") for line in self.layers[key]]
        head = f"\\begin{{tikzpicture}}[x={_n(k)}cm, y={_n(k)}cm, line join=round, line cap=round]"
        return "\n".join([head] + body + ["\\end{tikzpicture}"])

    def solid(self, sol: g.Solid):
        st = sol.style
        fill = st.fill or ("white" if current(kind="fills").get("fill") else "")      # a colour given by the style only
        if fill:
            hull = g.convex_hull_2d([self.proj(p) for p in sol.outline_points(self.proj)])
            path = " -- ".join(f"({_n(x)},{_n(y)})" for x, y in hull)
            self.layers["fill"].append(f"  \\fill[{fill}, opacity={_n(st.opacity if st.fill else 0.5)}] {path} -- cycle;")
        for c in sol.curves(self.proj):
            with part(self.edge_name(c.points) if c.kind == "edge" else c.kind, family=("edges",)):
                self.curve(c.points, c.closed, st.color, st.thickness)

    def edge_name(self, pts) -> str:
        """``AB`` for the edge between the points A and B."""
        ends = [next((n for n, p in self.scene.points.items() if np.linalg.norm(p - q) < 1e-6 * self.size), "")
                for q in (pts[0], pts[-1])]
        return "".join(ends) if all(ends) else ""

    def draw_curve(self, d: Draw):
        if d.extra.get("polyline") and len(d.points) > 2:
            seq = d.points + ([d.points[0]] if d.closed else [])
            for a, b in zip(seq, seq[1:]):
                with part(self.edge_name([a, b])):
                    self.curve([a, b], False, d.color, d.thickness, d.line, d.visibility)
        else:
            self.curve(list(d.points), d.closed, d.color, d.thickness, d.line, d.visibility)
        if d.label:
            a, b = d.points[0], d.points[1]
            self.side_label((a + b) / 2, a, b, d.label, d.color)

    def side_label(self, m, a, b, text, color):
        (ax, ay), (bx, by) = self.proj(a), self.proj(b)
        mx, my = self.proj(m)
        nx, ny = -(by - ay), bx - ax
        if nx * (mx - self.center2d[0]) + ny * (my - self.center2d[1]) < 0:
            nx, ny = -nx, -ny
        k = int(round(math.degrees(math.atan2(ny, nx)) / 45)) % 8
        self.layers["labels"].append(f"  \\node[{color}, {DIRECTIONS[k]}, inner sep=2pt] at ({_n(mx)},{_n(my)}) "
                                     f"{{{_math(text)}}};")

    def draw_fill(self, d: Draw):
        style = [d.fill, f"opacity={_n(d.opacity)}"] if not d.hatch else [f"pattern={d.hatch}",
                                                                           f"pattern color={d.fill}"]
        self.layers["fill"].append(f"  \\fill[{', '.join(style)}] {self.path(d.points)} -- cycle;")

    def draw_vector(self, d: Draw):
        a, b = d.points
        self.layers["marks"].append(f"  \\draw[{d.color}, thick, {ARROW}] {self.xy(a)} -- {self.xy(b)};")
        if d.label:
            self.side_label((a + b) / 2, a, b, d.label, d.color)

    def draw_plane(self, d: Draw):
        self.layers["fill"].append(f"  \\fill[{d.fill}, opacity={_n(d.opacity)}] {self.path(d.points)} -- cycle;")
        self.layers["fill"].append(f"  \\draw[{d.fill}!60!black, thin] {self.path(d.points)} -- cycle;")
        if d.label:
            corner = d.points[3] + 0.12 * (d.points[1] - d.points[3])
            self.layers["labels"].append(f"  \\node[{d.fill}!60!black] at {self.xy(corner)} {{{_math(d.label)}}};")
        normal = d.extra.get("normal")
        if normal is not None:
            with part("normal"):
                c = d.extra["center"]
                self.layers["marks"].append(f"  \\draw[red!70!black, thick, {ARROW}] {self.xy(c)} -- {self.xy(normal)} "
                                            f"node[right] {{{_math(d.extra['normal_label'])}}};")

    def draw_right_angle(self, d: Draw):
        o, a, b = d.points
        size = d.extra.get("size", 0.25)
        u, v = g.unit(a - o) * size, g.unit(b - o) * size
        self.curve([o + u, o + u + v, o + v], False, d.color, "thin")

    def draw_text(self, d: Draw):
        self.layers["labels"].append(f"  \\node[{d.color}, {d.position}] at {self.xy(d.points[0])} "
                                     f"{{{safe_mixed(d.label)}}};")

    def axes(self, ax: s.Axes):
        o = g.vec(ax.origin)
        style = "thick" if ax.unit_vectors else "thin"
        labels = ax.unit_vector_labels if ax.unit_vectors else ax.labels
        for length, e, text in zip(ax.length, np.eye(3), labels):
            tip = o + length * e
            self.layers["marks"].append(f"  \\draw[{style}, {ARROW}] {self.xy(o)} -- {self.xy(tip)} "
                                        f"node[{self.anchor(tip)}, inner sep=2pt] {{{_math(text)}}};")
        if ax.origin_label:
            ox, oy = self.proj(o)
            sx = sum(self.proj(o + e)[0] - ox for e in np.eye(3))
            sy = sum(self.proj(o + e)[1] - oy for e in np.eye(3))
            k = int(round(math.degrees(math.atan2(-sy, -sx)) / 45)) % 8
            with part("origin_name"):
                self.layers["labels"].append(f"  \\node[{DIRECTIONS[k]}, inner sep=2pt] at {self.xy(o)} "
                                             f"{{{_math(ax.origin_label)}}};")


@register
class Geometry3DTool(BaseTool):
    name = "geometry3d"
    reads_tikz = True
    aliases = ("geometry_3d", "space_geometry", "solid_geometry")
    domain = "mathematics"
    summary = ("Space geometry: cubes, prisms, pyramids, cylinders, cones and spheres with their hidden edges "
               "computed, sections by a plane, projections, intersections, planes and vectors, with volumes, "
               "areas, distances and angles.")
    spec_model = s.Geometry3DSpec

    def to_tikz(self, spec: s.Geometry3DSpec) -> str:
        return _Figure(spec).build()

    def facts(self, spec: s.Geometry3DSpec) -> Dict[str, Any]:
        return spec._scene.facts
