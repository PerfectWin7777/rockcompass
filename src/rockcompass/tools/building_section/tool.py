"""The ``building_section`` tool: schematic sections of floors, flat roofs and timber trusses.

The parts and the values of the solution come from :mod:`.engine`; this module
only draws. The sections are schematic (not to scale), as in construction
technology statements, with circled numbers for the student to name or with
the names written.
"""

import math
from typing import Callable, Dict, List, Tuple

from ...drafting import NumberFormat
from ...registry import register
from ...style import Parts, ink, part, wanted
from ...render.escape import safe_text
from ...words import word
from .._base import BaseTool
from .engine import facts, has_upstand, parts
from .schema import BuildingSectionSpec

Pt = Tuple[float, float]
LABEL_STEP = 0.55
ZIGZAG = "thick, decorate, decoration={zigzag, segment length=6pt, amplitude=2pt}"
HEADER = (r"\begin{tikzpicture}[font=\large, line join=round,"
          r" num/.style={circle, draw, thick, inner sep=1.2pt, fill=white, font=\large\bfseries},"
          r" name/.style={fill=white, inner sep=1.5pt, font=\normalsize}]")


def _p(p: Pt) -> str:
    return f"({p[0]:.3f},{p[1]:.3f})"


def _poly(pts) -> str:
    return " -- ".join(_p(p) for p in pts) + " -- cycle"


def _bar(a: Pt, b: Pt, w: float) -> List[Pt]:
    """A rectangular piece of axis a->b and width w."""
    (x1, y1), (x2, y2) = a, b
    n = math.hypot(x2 - x1, y2 - y1)
    nx, ny = -(y2 - y1) / n * w / 2, (x2 - x1) / n * w / 2
    return [(x1 + nx, y1 + ny), (x2 + nx, y2 + ny), (x2 - nx, y2 - ny), (x1 - nx, y1 - ny)]


class _Fig:
    """TikZ commands, and the marks: part key -> (point aimed at, label position, anchor of a written name)."""

    def __init__(self, spec: BuildingSectionSpec) -> None:
        self.spec = spec
        self.nf = NumberFormat(spec.sign)
        self.cmds: List[str] = Parts()
        self.marks: Dict[str, Tuple[Pt, Pt, str]] = {}

    def c(self, value: float, decimals: int = 1) -> str:
        return self.nf.num(value, decimals)

    def add(self, cmd: str) -> None:
        self.cmds.append(cmd)

    def part(self, key: str, target: Pt, pos: Pt, anchor: str = "center") -> None:
        self.marks[key] = (target, pos, anchor)

    def dim_v(self, x: float, y0: float, y1: float, text: str) -> None:
        with part("dimensions"):
            self.add(rf"\draw[<->, thin] ({x:.3f},{y0:.3f}) -- ({x:.3f},{y1:.3f}) node[midway, right] {{{text}}};")

    def dim_h(self, y: float, x0: float, x1: float, text: str, where: str = "below") -> None:
        with part("dimensions"):
            self.add(rf"\draw[<->, thin] ({x0:.3f},{y:.3f}) -- ({x1:.3f},{y:.3f}) node[midway, {where}] {{{text}}};")

    def units_note(self, x: float) -> None:
        with part("units"):
            self.add(rf"\node[anchor=north west, font=\normalsize] at ({x:.3f},-0.15) {{{word('dimensions in cm')}}};")

    def _layout(self, items: List[Tuple[str, Pt, Pt, str]]) -> List[Tuple[str, Pt, Pt, str]]:
        """Written names: the labels above (and below) are stepped, each leader goes straight up (or down)
        from its target, the leftmost one farthest, so that no text crosses another leader."""
        if self.spec.labels != "names":
            return items
        out = list(items)
        for anchor, sign in (("south", 1), ("north", -1)):
            idx = sorted((i for i, p in enumerate(out) if p[3] == anchor), key=lambda i: out[i][1][0])
            if not idx:
                continue
            base = max(out[i][2][1] for i in idx)
            n = len(idx)
            for rank, i in enumerate(idx):
                name, t, _, _ = out[i]
                out[i] = (name, t, (t[0], base + sign * LABEL_STEP * (n - 1 - rank)), f"{anchor} west")
        return out

    def tikz(self) -> str:
        out = Parts()
        for line in self.cmds:
            out.plain(line)
        if self.spec.labels != "none":
            found = parts(self.spec)
            items = [(name, *self.marks[key]) for key, name in found]
            for i, (name, t, p, anchor) in enumerate(self._layout(items), 1):
                with part("labels", f"label_{found[i - 1][0]}"):
                    with part("leaders"):
                        out.append(rf"\draw[thick] {_p(t)} -- {_p(p)};")
                    if self.spec.labels == "numbers":
                        out.append(rf"\node[num] at {_p(p)} {{{i}}};")
                    else:
                        out.append(rf"\fill {_p(p)} circle (0.03); \node[name, anchor={anchor}] at {_p(p)} "
                                   rf"{{{safe_text(word(name), 60)}}};")
        if self.spec.title:
            with part("title"):
                out.append(rf"\node[anchor=north, font=\small\bfseries] at (current bounding box.south) "
                           rf"{{\rule{{0pt}}{{14pt}}{safe_text(self.spec.title, 80)}}};")
        return HEADER + "\n" + "\n".join(out) + "\n\\end{tikzpicture}"

    def bottom_labels_depth(self, n: int, first: float = -1.1) -> float:
        """Height under the lowest label below the figure (to place a dimension under it)."""
        return first - (LABEL_STEP * (n - 1) if self.spec.labels == "names" else 0)


# ----------------------------------------------------------------------------- floors
def _wall(f: _Fig, x0: float, x1: float, top: float, bottom: float) -> None:
    with part("wall"):
        f.add(rf"\fill[pattern=crosshatch, pattern color=gray!70] ({x0},{bottom}) rectangle ({x1},{top});"
              rf" \draw[thick] ({x0},{bottom}) -- ({x0},{top}) -- ({x1},{top}) -- ({x1},{bottom});")


def _rib_and_block(d: BuildingSectionSpec, f: _Fig) -> None:
    H = max(0.9, min(1.8, d.block_height * 0.075))           # hollow blocks
    S = max(0.3, min(0.55, d.topping * 0.09))                 # concrete topping
    x0 = 1.0 if d.show_wall else 0.0
    cs = [x0 + 2.0, x0 + 4.8]                                 # joist axes
    xr = x0 + 6.6
    if d.show_wall:
        _wall(f, 0, 1.0, 0, -2.2)
        with part("ring_beam"):
            f.add(rf"\fill[gray!25] (0,0) rectangle (1.0,{H + S}); \draw[thick] (0,0) rectangle (1.0,{H});")
            f.add(rf"\draw[thick, fill=none] (0.15,0.15) rectangle (0.85,{H - 0.15:.3f});")
            with ink():
                f.add("".join(rf"\fill ({x},{y:.3f}) circle (0.07);" for x in (0.27, 0.73) for y in (0.27, H - 0.27)))
    for c in cs:
        with part("joist"):
            pts = [(c - .3, 0), (c + .3, 0), (c + .3, .25), (c + .1, .25), (c + .1, H), (c - .1, H), (c - .1, .25),
                   (c - .3, .25)]
            f.add(rf"\filldraw[fill=gray!45, thick] {_poly(pts)};")
            with ink():
                f.add(rf"\fill ({c},0.12) circle (0.06);")
    spans = [(x0, cs[0])] + list(zip(cs, cs[1:])) + [(cs[-1], xr)]
    for i, (a, z) in enumerate(spans):
        with part("blocks"):
            first, last = i == 0, i == len(spans) - 1
            left = a if first else a + 0.3
            right = z if last else z - 0.3
            lo = left if first else left - 0.2
            ro = right if last else right + 0.2
            pts = [(left, 0), (right, 0), (right, .25), (ro, .25), (ro, H), (lo, H), (lo, .25), (left, .25)]
            f.add(rf"\filldraw[fill=white, thick] {_poly(pts)};")
            w = right - left
            for k in range(2):
                xa = left + 0.12 * w + k * 0.44 * w
                f.add(rf"\draw[thick, rounded corners=2pt] ({xa:.3f},0.35) rectangle ({xa + 0.32 * w:.3f},{H - 0.15:.3f});")
    with part("topping"):
        f.add(rf"\fill[gray!25] (0,{H:.3f}) rectangle ({xr},{H + S:.3f}); \draw[thick] (0,{H + S:.3f}) -- ({xr},{H + S:.3f});")
    if wanted("mesh", d.show_mesh):
        with part("mesh"):
            ym = H + S / 2
            f.add(rf"\draw[thick, dashed] (0.1,{ym:.3f}) -- ({xr - 0.1},{ym:.3f});" +
                  "".join(rf"\fill ({x:.2f},{ym:.3f}) circle (0.045);" for x in [0.3 + 0.7 * i for i in range(12)]
                          if x < xr - 0.15))
    with part("break_line"):
        f.add(rf"\draw[{ZIGZAG}] ({xr},-0.1) -- ({xr},{H + S + 0.1:.3f});")
    if not d.show_wall:
        with part("break_line"):
            f.add(rf"\draw[{ZIGZAG}] (0,-0.1) -- (0,{H + S + 0.1:.3f});")
    if wanted("dimensions", d.dimensions):
        f.dim_v(xr + 0.4, 0, H, f.c(d.block_height))
        f.dim_v(xr + 0.4, H, H + S, f.c(d.topping))
        f.dim_h(-0.45, cs[0], cs[1], f.c(d.joist_spacing))
        with part("dimensions", "extension_lines"):
            f.add(rf"\draw[densely dotted] ({cs[0]},0) -- ({cs[0]},-0.6) ({cs[1]},0) -- ({cs[1]},-0.6);")
        f.units_note(xr + 0.15)
    top = H + S + 1.2
    f.part("topping", (cs[0] - 0.6, H + S * 0.75), (cs[0] - 0.6, top), "south")
    f.part("mesh", ((cs[0] + cs[1]) / 2 + 0.2, H + S / 2), ((cs[0] + cs[1]) / 2 + 0.6, top), "south")
    f.part("blocks", (x0 + 0.9, H * 0.65), (x0 + 0.9, -1.4), "north")
    f.part("joist", (cs[1] + 0.2, 0.12), (cs[1] + 0.4, -1.4), "north")
    f.part("ring_beam", (0.5, H * 0.55), (-0.9, H * 0.55), "east")
    f.part("wall", (0.5, -1.2), (-0.9, -1.2), "east")


def _solid_slab(d: BuildingSectionSpec, f: _Fig) -> None:
    T = max(0.8, min(1.9, d.slab_thickness * 0.08))
    xr = 7.6
    x0 = 1.0 if d.show_wall else 0.0
    if d.show_wall:
        _wall(f, 0, 1.0, 0, -2.2)
    with part("slab"):
        f.add(rf"\fill[gray!30] (0,0) rectangle ({xr},{T:.3f}); \draw[thick] (0,0) rectangle ({xr},{T:.3f});")
        f.add(r"\fill[pattern=dots, pattern color=gray] (0,0) rectangle (" + f"{xr},{T:.3f});")
    yb, yt = 0.22, T - 0.2
    with part("bars"):
        f.add(rf"\draw[line width=1.1pt] (0.15,{yb}) -- ({xr - 0.05},{yb}); " +
              "".join(rf"\fill ({x:.2f},{yb + 0.12:.3f}) circle (0.07);" for x in [0.5 + 0.8 * i for i in range(9)]))
    if d.show_wall:
        with part("bars"):
            f.add(rf"\draw[line width=1.1pt] (0.15,{yb}) -- (0.15,{yt:.3f}) -- (2.2,{yt:.3f});")
    y = T
    finish = []
    if d.floor_finish in ("tiles", "screed"):
        with part("screed"):
            f.add(rf"\filldraw[fill=gray!10, thick] (0,{y:.3f}) rectangle ({xr},{y + 0.3:.3f});")
        finish.append(("screed", y + 0.15))
        y += 0.3
    if d.floor_finish == "tiles":
        with part("tiles"):
            f.add(rf"\filldraw[fill=white, thick] (0,{y:.3f}) rectangle ({xr},{y + 0.15:.3f});" +
                  "".join(rf"\draw ({x:.2f},{y:.3f}) -- ({x:.2f},{y + 0.15:.3f});" for x in (1.5, 3.0, 4.5, 6.0)))
        finish.append(("tiles", y + 0.08))
        y += 0.15
    with part("break_line"):
        f.add(rf"\draw[{ZIGZAG}] ({xr},-0.1) -- ({xr},{y + 0.1:.3f});")
    if not d.show_wall:
        with part("break_line"):
            f.add(rf"\draw[{ZIGZAG}] (0,-0.1) -- (0,{y + 0.1:.3f});")
    if wanted("dimensions", d.dimensions):
        f.dim_v(xr + 0.4, 0, T, f.c(d.slab_thickness))
        f.units_note(xr + 0.15)
    top = y + 1.1
    for k, (key, yy) in enumerate(reversed(finish)):
        f.part(key, (3.6 + 1.6 * k, yy), (3.6 + 1.6 * k, top), "south")
    f.part("slab", (x0 + 1.4, T * 0.6), (x0 + 1.4, -1.4), "north")
    f.part("bars", (4.9, yb + 0.12), (5.3, -1.4), "north")
    f.part("wall", (0.5, -1.2), (-0.9, -1.2), "east")


def _timber_floor(d: BuildingSectionSpec, f: _Fig) -> None:
    xr = 8.0
    bw = max(0.35, min(0.9, d.batten_width * 0.08))
    bh = max(0.3, min(1.2, d.batten_height * 0.1))
    tb = max(0.18, min(0.4, d.board_thickness * 0.1))
    step = 2.6
    xs = [1.0 + step * i for i in range(3)]
    with part("base"):
        f.add(rf"\fill[gray!30] (0,-0.9) rectangle ({xr},0); \fill[pattern=dots, pattern color=gray] (0,-0.9) rectangle ({xr},0);"
              rf" \draw[thick] (0,0) -- ({xr},0);")
    if d.batten_insulation:
        for a, b in zip([0.0] + [x + bw / 2 for x in xs], [x - bw / 2 for x in xs] + [xr]):
            with part("insulation"):
                f.add(rf"\fill[pattern=north east lines] ({a:.3f},0) rectangle ({b:.3f},{bh:.3f});")
    for x in xs:
        with part("batten"):
            f.add(rf"\filldraw[fill=brown!25, thick] ({x - bw / 2:.3f},0) rectangle ({x + bw / 2:.3f},{bh:.3f});"
                  rf" \draw ({x - bw / 2:.3f},0) -- ({x + bw / 2:.3f},{bh:.3f}) ({x - bw / 2:.3f},{bh:.3f}) -- ({x + bw / 2:.3f},0);")
    with part("boards"):
        f.add(rf"\filldraw[fill=brown!45, thick] (0,{bh:.3f}) rectangle ({xr},{bh + tb:.3f});" +
              "".join(rf"\draw[thick] ({x:.2f},{bh:.3f}) -- ({x:.2f},{bh + tb:.3f});" for x in (2.3, 4.9, 7.5) if x < xr))
    with part("break_line"):
        f.add(rf"\draw[{ZIGZAG}] (0,-1.0) -- (0,{bh + tb + 0.1:.3f}); \draw[{ZIGZAG}] ({xr},-1.0) -- ({xr},{bh + tb + 0.1:.3f});")
    if wanted("dimensions", d.dimensions):
        f.dim_v(xr + 0.4, 0, bh, f.c(d.batten_height))
        f.dim_v(xr + 0.4, bh, bh + tb, f.c(d.board_thickness))
        f.dim_h(-1.35, xs[0], xs[1], f.c(d.batten_spacing))
        with part("dimensions", "extension_lines"):
            f.add(rf"\draw[densely dotted] ({xs[0]},0) -- ({xs[0]},-1.5) ({xs[1]},0) -- ({xs[1]},-1.5);")
        f.units_note(xr + 0.15)
    top = bh + tb + 1.3
    f.part("boards", (2.9, bh + tb / 2), (2.9, top), "south")
    f.part("batten", (xs[1], bh * 0.55), (xs[1] + 0.9, top), "south")
    f.part("insulation", (xs[0] + step / 2, bh / 2), (-0.9, bh / 2), "east")
    f.part("base", (0.6, -0.45), (-0.9, -0.45), "east")


# ----------------------------------------------------------------------------- flat roof
def _flat_roof(d: BuildingSectionSpec, f: _Fig) -> None:
    layers = d.roof_layers
    xa = 7.5                                    # inner face of the parapet (or break line)
    slab_top = 0.8
    rise = 0.55 if "screed_to_falls" in layers else 0.0
    thick = {"screed_to_falls": 0.28, "vapour_barrier": 0.07, "insulation": 0.35, "waterproofing": 0.09,
             "protection": 0.28}
    ext = xa + 0.6 if d.parapet else xa
    if d.parapet:
        _wall(f, xa - 0.6, xa + 0.6, 0, -1.8)
    else:
        _wall(f, xa - 1.4, xa - 0.2, 0, -1.8)
    with part("slab"):
        f.add(rf"\fill[gray!35] {_poly([(0, 0), (ext, 0), (ext, slab_top), (0, slab_top)])};"
              rf" \draw[thick] (0,{slab_top}) -- (0,0) -- ({ext},0) -- ({ext},{slab_top});")
    # Layers from the bottom up; base(x) is the top of the layer under.
    base: Callable[[float], float] = lambda x: slab_top      # noqa: E731
    tops: Dict[str, Callable[[float], float]] = {}
    mids: Dict[str, float] = {}
    xm = 1.6                                    # where the marks of the layers aim
    upstand = has_upstand(d)
    for name in layers:
        t = thick[name]
        if name == "screed_to_falls":
            top = (lambda b: (lambda x: b(x) + t + rise * (1 - x / xa)))(base)
        else:
            top = (lambda b, tt: (lambda x: b(x) + tt))(base, t)
        xe = xa - 0.09 if (name == "protection" and upstand) else xa
        poly = [(0, base(0)), (xe, base(xe)), (xe, top(xe)), (0, top(0))]
        style = {"screed_to_falls": "fill=gray!12", "vapour_barrier": "fill=gray!70",
                 "insulation": "pattern=north east lines", "waterproofing": "fill=black",
                 "protection": "pattern=dots" if d.protection == "gravel" else "fill=white"}[name]
        with part("layers", name):
            f.add(rf"\fill[{style}] {_poly(poly)}; \draw[thick] (0,{top(0):.3f}) -- ({xe:.3f},{top(xe):.3f});")
            if name == "protection" and d.protection == "paving":
                n = 6
                for i in range(1, n):
                    x = xe * i / n
                    f.add(rf"\draw[thick] ({x:.3f},{base(x):.3f}) -- ({x:.3f},{top(x):.3f});")
        mids[name] = (base(xm) + top(xm)) / 2
        tops[name] = top
        base = top
    surface = base
    y_par = surface(xa) + 1.3 if d.parapet else surface(xa)
    if d.parapet:
        with part("parapet"):
            f.add(rf"\fill[gray!35] {_poly([(xa, slab_top), (ext, slab_top), (ext, y_par + 0.1), (xa, y_par)])};"
                  rf" \draw[thick] ({xa},{slab_top}) -- ({xa},{y_par:.3f}) -- ({ext},{y_par + 0.1:.3f}) -- ({ext},{slab_top});")
        if upstand:
            y_up = y_par - 0.45
            y0 = tops["waterproofing"](xa) - thick["waterproofing"]
            with part("upstand"):
                f.add(rf"\fill[black] ({xa - 0.09},{y0:.3f}) rectangle ({xa},{y_up:.3f});")
                f.add(rf"\draw[thick] ({xa - 0.25},{y_up + 0.1:.3f}) -- ({xa},{y_up + 0.1:.3f}) -- ({xa},{y_up - 0.25:.3f});")
    else:
        with part("break_line"):
            f.add(rf"\draw[{ZIGZAG}] ({xa},-0.1) -- ({xa},{surface(xa) + 0.1:.3f});")
    with part("break_line"):
        f.add(rf"\draw[{ZIGZAG}] (0,-0.1) -- (0,{surface(0) + 0.1:.3f});")
    if "screed_to_falls" in layers:
        s = lambda x: surface(x) + 0.5                       # noqa: E731
        with part("fall"):
            f.add(rf"\draw[->, thick] (0.6,{s(0.6):.3f}) -- (3.4,{s(3.4):.3f}) node[midway, above, sloped] "
                  rf"{{{word('fall')} {f.c(d.slope_percent)} \%}};")
    f.part("slab", (3.0, 0.4), (3.0, -1.0), "north")
    y_lab = 0.2
    for name in layers:
        y_lab = max(y_lab + 0.65, mids[name] - 0.3)
        f.part(name, (xm, mids[name]), (-0.9, y_lab), "east")
    if d.parapet:
        f.part("upstand", (xa - 0.045, y_par - 0.75), (xa - 1.3, y_par + 0.5), "south")
        f.part("parapet", (xa + 0.3, y_par - 0.5), (ext + 1.0, y_par - 0.5), "west")
        f.part("wall", (xa + 0.3, -1.1), (ext + 1.0, -1.1), "west")
    else:
        f.part("wall", (xa - 0.8, -1.1), (xa + 0.6, -1.1), "west")


# ----------------------------------------------------------------------------- timber truss
def _timber_truss(d: BuildingSectionSpec, f: _Fig) -> None:
    k = min(8.4 / d.span, 4.2 / d.rise)
    L, Hf = d.span / 2 * k, d.rise * k
    wood = "fill=brown!25, thick"
    if d.walls:
        for x in (-L, L):
            _wall(f, x - 0.35, x + 0.35, -0.15, -1.4)
    with part("tie_beam"):
        f.add(rf"\filldraw[{wood}] {_poly(_bar((-L - 0.3, 0), (L + 0.3, 0), 0.3))};")                  # tie beam
    for s in (-1, 1):
        with part("rafter"):
            f.add(rf"\filldraw[{wood}] {_poly(_bar((s * (L + 0.1), 0.05), (0, Hf), 0.3))};")             # rafters
    with part("king_post"):
        f.add(rf"\filldraw[{wood}] {_poly(_bar((0, 0.15), (0, Hf + 0.05), 0.3))};")                     # king post
    yr = lambda x: Hf * (1 - abs(x) / (L + 0.1))                                                     # noqa: E731
    if d.truss == "king_post_and_struts":
        for s in (-1, 1):
            tx = s * (L + 0.1) * 0.5
            with part("strut"):
                f.add(rf"\filldraw[{wood}] {_poly(_bar((0, 0.55), (tx * 0.98, yr(tx) - 0.12), 0.22))};")
    ang = math.atan2(Hf, L + 0.1)

    def purlin_center(s: int, t: float) -> Pt:
        x, y = s * (L + 0.1) * (1 - t), Hf * t
        return (x + s * 0.26 * math.sin(ang), y + 0.26 * math.cos(ang))

    n = d.purlins_per_side
    ts = [0.1 + 0.8 * (i + 0.5) / n for i in range(n)] if n else []
    for s in (-1, 1):
        for t in ts:
            cx, cy = purlin_center(s, t)
            a = -s * ang
            pts = [(cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a))
                   for dx, dy in ((-.18, -.13), (.18, -.13), (.18, .13), (-.18, .13))]
            with part("purlin"):
                f.add(rf"\filldraw[fill=brown!45, thick] {_poly(pts)};")
    if d.ridge_purlin:
        with part("ridge_purlin"):
            f.add(rf"\filldraw[fill=brown!45, thick] {_poly([(-.2, Hf - .02), (.2, Hf - .02), (.2, Hf + .38), (-.2, Hf + .38)])};")

    if wanted("dimensions", d.dimensions):
        below = 3 if d.truss == "king_post_and_struts" else 2
        yd = f.bottom_labels_depth(below) - 0.75 if d.labels != "none" else -1.85
        f.dim_h(yd, -L, L, f"{f.c(d.span, 2)} m")
        with part("dimensions", "extension_lines"):
            f.add(rf"\draw[densely dotted] ({-L:.3f},-1.45) -- ({-L:.3f},{yd - 0.15:.3f}) ({L:.3f},-1.45) -- ({L:.3f},{yd - 0.15:.3f});")
        xd = L + 0.9
        with part("dimensions", "extension_lines"):
            f.add(rf"\draw[densely dotted] (0.25,{Hf:.3f}) -- ({xd + 0.15:.3f},{Hf:.3f}) ({L + 0.35:.3f},0.15) -- ({xd + 0.15:.3f},0.15);")
        f.dim_v(xd, 0.15, Hf, f"{f.c(d.rise, 2)} m")

    f.part("tie_beam", (-L * 0.62, 0), (-L * 0.62, -1.1), "north")
    tm = (ts[0] + ts[1]) / 2 if n >= 2 else 0.45                    # between two purlins
    xa, ya = -(L + 0.1) * (1 - tm), Hf * tm
    nx, ny = -math.sin(ang), math.cos(ang)                          # outer normal of the left slope
    f.part("rafter", (xa, ya), (xa + nx * 1.4 - 0.2, ya + ny * 1.4), "south east")
    f.part("king_post", (0.05, 0.38), (L * 0.15, -1.1), "north")
    tx = (L + 0.1) * 0.5
    f.part("strut", (tx * 0.5, (0.55 + yr(tx) - 0.12) / 2), (L * 0.62, -1.1), "north")
    if n:
        t = ts[(len(ts) - 1) // 2]
        cx, cy = purlin_center(1, t)
        f.part("purlin", (cx, cy), (cx + math.sin(ang) * 1.2 + 0.2, cy + math.cos(ang) * 1.2), "south west")
    f.part("ridge_purlin", (0.2, Hf + 0.2), (1.3, Hf + 0.9), "south west")
    f.part("wall", (-L - 0.2, -0.8), (-L - 1.3, -0.8), "east")


DRAW = {"rib_and_block_floor": _rib_and_block, "solid_slab_floor": _solid_slab, "timber_floor": _timber_floor,
        "flat_roof": _flat_roof, "timber_truss": _timber_truss}


@register
class BuildingSectionTool(BaseTool):
    name = "building_section"
    reads_tikz = True
    aliases = ("construction_section", "floor_section", "roof_section", "construction_detail")
    domain = "engineering"
    summary = ("Schematic sections of floors (rib and block, solid slab, timber), flat roofs and timber trusses, "
               "with numbered parts to name.")
    spec_model = BuildingSectionSpec

    def to_tikz(self, spec: BuildingSectionSpec) -> str:
        f = _Fig(spec)
        DRAW[spec.kind](spec, f)
        return f.tikz()

    def facts(self, spec: BuildingSectionSpec) -> Dict[str, object]:
        return facts(spec)
