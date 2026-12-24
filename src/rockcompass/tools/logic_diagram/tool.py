"""The ``logic_diagram`` tool: logic gate diagrams of Boolean expressions, drawn with circuitikz ports."""

from __future__ import annotations

from typing import Any, Dict, List, Tuple

from ...registry import register
from ...style import Parts, part, wanted
from ...render.escape import safe_text
from .._base import BaseTool
from ..truth_table.boolean import parse, to_tex, var_tex
from .engine import Gate, all_gates, facts, needs_inverters, networks
from .schema import LogicDiagramSpec

PITCH = 0.62  # vertical space per gate input, cm
GAP = 0.35  # extra space between gates fed by the inputs, cm
COL = 2.6  # distance between gate levels, cm
RAIL = 0.55  # distance between input rails, cm
INV = 1.45  # distance from a rail to its complement, cm


def _lit_tex(lit) -> str:
    v, b = lit
    if b == -1:
        return v
    return var_tex(v) if b else r"\overline{" + var_tex(v) + "}"


def _gate_tex(g: Gate) -> str:
    if g.node is not None:
        return to_tex(g.node)
    parts = [(_lit_tex(i) if isinstance(i, tuple) else "(" + _gate_tex(i) + ")") for i in g.inputs]
    if g.kind == "nand":
        return r"\overline{" + r" \cdot ".join(parts) + "}"
    if g.kind == "nor":
        return r"\overline{" + " + ".join(parts) + "}"
    return " ".join(parts)


class _Diagram:
    def __init__(self, spec: LogicDiagramSpec) -> None:
        self.spec = spec
        self.order = spec.variable_names()
        self.nets = networks(spec)
        self.inv = needs_inverters(spec)
        self.port = {"american": "american", "european": "european", "ieee": "ieeestd"}[spec.style]
        self.counter = 0
        self.drawn = 0

    # -- layout -------------------------------------------------------------
    def place(self, item, cursor: List[float]) -> float:
        """Give each gate a y, top to bottom; a literal input takes a slot of its own. Returns the y."""
        if not isinstance(item, Gate):
            y = cursor[0]
            cursor[0] -= PITCH
            return y
        ys = [self.place(i, cursor) for i in item.inputs]
        if all(not isinstance(i, Gate) for i in item.inputs):
            item.y = sum(ys) / len(ys)
            cursor[0] -= GAP
        else:
            gy = [y for i, y in zip(item.inputs, ys) if isinstance(i, Gate)]
            item.y = (max(ys) + min(ys)) / 2 if len(gy) != 1 else gy[0] if len(item.inputs) == 1 else \
                (max(ys) + min(ys)) / 2
        item.src = ys  # type: ignore[attr-defined]
        return item.y

    def draw(self) -> str:
        spec = self.spec
        out = Parts([r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily, every node/.style={font=\small}]"])
        # rails: each variable, then its complement right after it
        rails: List[Tuple[str, int]] = []
        for v in self.order:
            rails.append((v, 1))
            if v in self.inv:
                rails.append((v, 0))
        rail_x = {}
        x = 0.0
        for r in rails:
            if r[1] == 0:
                x += (INV if spec.gates == "any" else INV + 0.45) - RAIL
            rail_x[r] = x
            x += RAIL
        top = 0.0
        x_gates = rail_x[rails[-1]] + 1.5 if spec.show.rails else 1.6
        # gates of every output, stacked
        cursor = [-1.3 if self.inv else -0.6]
        roots = []
        for name, root, expr in self.nets:
            y = self.place(root, cursor)
            roots.append((name, root, expr, y))
            cursor[0] -= 0.6
        bottom = cursor[0] + 0.3
        depth = max([g.level for _n, r, _e, _y in roots for g in all_gates(r)] + [0])
        # inputs
        used = set()
        for _n, r, _e, _y in roots:
            for g in all_gates(r):
                for i in g.inputs:
                    if isinstance(i, tuple):
                        used.add(i)
            if isinstance(r, tuple):
                used.add(r)
        if spec.show.rails:
            for (v, b), x in rail_x.items():
                with part("rails", v if b == 1 else f"not_{v}"):
                    if b == 1:
                        out.append(rf"\node[anchor=south] at ({x:.3f},{top + 0.05:.3f}) {{${var_tex(v)}$}};")
                        out.append(rf"\draw ({x:.3f},{top:.3f}) -- ({x:.3f},{bottom:.3f});")
                    else:
                        xp = rail_x[(v, 1)]
                        yn = top - 0.45
                        with part("inverters"):
                            out.append(self.inverter(xp, x, yn))
                        out.append(rf"\draw ({x:.3f},{yn:.3f}) -- ({x:.3f},{bottom:.3f});")
                        out.append(rf"\node[anchor=south] at ({x:.3f},{top + 0.05:.3f}) {{${_lit_tex((v, 0))}$}};")
        # gates, deepest level last
        for name, root, expr, y in roots:
            gates = all_gates(root)
            if isinstance(root, Gate):
                root.root = True  # type: ignore[attr-defined]
            for g in gates:
                g.x = x_gates + (g.level - 1) * COL + 0.9
            for g in gates:
                self.counter += 1
                self.drawn += 1
                g.id = f"g{self.counter}"
                with part("gates", f"{g.kind}_gate", f"gate_{self.drawn}"):
                    out.append(self.gate_node(g))
            for g in gates:
                for line in self.wires(g, rail_x):
                    out.plain(line)
            # output
            xo = x_gates + (depth - 1) * COL + 0.6 + 1.6 if depth else x_gates + 1.0
            nm = var_tex(name) if name.replace("_", "").isalnum() else safe_text(name)
            if isinstance(root, Gate):
                start = f"({root.id}.out)"
            else:
                start = f"({rail_x.get(root, 0.0):.3f},{y:.3f})" if spec.show.rails else f"(0,{y:.3f})"
                if spec.show.rails:
                    with part("wires"):
                        out.append(rf"\fill {start} circle (1.4pt);")
            label = nm
            if spec.show.result and not spec.statement:
                label = rf"{nm} = {self.result_tex(root, expr)}"
            elif spec.statement:
                label = rf"{nm} = \ ?"
            with part("outputs", name):
                out.append(rf"\draw {start} -- ({xo:.3f},{y:.3f}) node[right] {{${label}$}};")
        if spec.title:
            with part("title"):
                out.append(rf"\node[anchor=south, font=\bfseries] at (current bounding box.north) "
                           rf"{{{safe_text(spec.title)}}};")
        out.append(r"\end{tikzpicture}")
        return "\n".join(o for o in out if o)

    def result_tex(self, root, expr: str) -> str:
        if self.spec.gates in ("nand", "nor") and isinstance(root, Gate):
            return _gate_tex(root)
        return to_tex(parse(expr, self.order))

    def inverter(self, x0: float, x1: float, y: float) -> str:
        """A NOT gate (or a NAND or NOR with its inputs tied) from rail x0 to rail x1 at height y."""
        kind = {"any": "not", "nand": "nand", "nor": "nor"}[self.spec.gates]
        self.counter += 1
        gid = f"n{self.counter}"
        xm = x0 + (0.72 if kind == "not" else 1.2)
        if kind == "not" and self.port == "european":
            # the european NOT box sits left of its centre (in -1.058 cm, out +0.118 cm at this
            # scale): centre it between the rails, or its input would start left of x0
            xm = x0 + (x1 - x0 - 1.176) / 2 + 1.058
        lines = [rf"\fill ({x0:.3f},{y:.3f}) circle (1.4pt);"]
        if kind == "not":
            lines.append(rf"\node[{self.port} not port, scale=0.6] ({gid}) at ({xm:.3f},{y:.3f}) {{}};")
            lines.append(rf"\draw ({x0:.3f},{y:.3f}) -- ({gid}.in);")
        else:
            lines.append(rf"\node[{self.port} {kind} port, number inputs=2, scale=0.6] ({gid}) at "
                         rf"({xm:.3f},{y:.3f}) {{}};")
            lines.append(self.tie(gid, f"({x0:.3f},{y:.3f})", 0.1))
        lines.append(rf"\draw ({gid}.out) -| ({x1:.3f},{y:.3f});")
        return "\n".join(lines)

    @staticmethod
    def tie(gid: str, source: str, d: float) -> str:
        """Both inputs of a gate joined and fed from one source at the gate's height."""
        src = source[1:-1]
        a, b = f"[xshift=-{d}cm]{gid}.in 1", f"[xshift=-{d}cm]{gid}.in 2"
        return (rf"\draw {source} -- ({a} |- {src}) ({a}) -- ({b}) ({a}) -- ({gid}.in 1) ({b}) -- ({gid}.in 2);"
                rf" \fill ({a} |- {src}) circle (1pt);")

    def gate_node(self, g: Gate) -> str:
        n = len(g.inputs)
        if g.kind == "not":
            return rf"\node[{self.port} not port] ({g.id}) at ({g.x:.3f},{g.y:.3f}) {{}};"
        if n == 1:
            return rf"\node[{self.port} {g.kind} port, number inputs=2] ({g.id}) at ({g.x:.3f},{g.y:.3f}) {{}};"
        return (rf"\node[{self.port} {g.kind} port, number inputs={n}{self.taller(g.kind, n)}] ({g.id}) "
                rf"at ({g.x:.3f},{g.y:.3f}) {{}};")

    def taller(self, kind: str, n: int) -> str:
        """Options that stretch a gate with four inputs or more, so its pins keep some room.
        IEEE gates keep their size: circuitikz scales them as a whole, width included."""
        if n <= 3 or self.port == "ieeestd":
            return ""
        h = n * 0.42
        key = f"circuitikz/tripoles/{self.port} {kind} port"
        out = f", {key}/height={h:.2f}"
        if self.port == "american":   # a wider body keeps the curve from bulging
            out += f", {key}/width={1.1 * (h / 0.8) ** 0.25:.2f}"
        return out

    @staticmethod
    def turns(pins: List[int]) -> Dict[int, float]:
        """Where, between the source gate and the pin, each gate-fed wire turns. With three such
        wires or more their vertical runs would lie on one line and read as joined, so each wire
        turns later the farther its pin is from the middle ones: the wires never cross."""
        if len(pins) <= 2:
            return {p: 0.5 for p in pins}
        mid = (len(pins) - 1) / 2
        far = max(abs(i - mid) for i in range(len(pins)))
        return {p: round(0.25 + 0.5 * abs(i - mid) / far, 3) for i, p in enumerate(pins)}

    def wires(self, g: Gate, rail_x) -> List[str]:
        out: List[str] = Parts()
        srcs = list(zip(g.inputs, g.src))  # type: ignore[attr-defined]
        order = sorted(range(len(srcs)), key=lambda k: -srcs[k][1])
        tied = len(g.inputs) == 1 and g.kind != "not"
        turn = self.turns([pin for pin, k in enumerate(order, start=1) if isinstance(srcs[k][0], Gate)])
        for pin, k in enumerate(order, start=1):
            with part("wires"):
                item, ys = srcs[k]
                if g.kind == "not":
                    target = f"({g.id}.in)"
                else:
                    target = f"({g.id}.in {pin})"
                jog = 0.22 + 0.13 * ((pin - 1) % 3)
                if isinstance(item, Gate):
                    if tied:
                        out.append(self.tie(g.id, f"({item.id}.out)", 0.12))
                    else:
                        out.append(rf"\draw ({item.id}.out) -| ($({item.id}.out)!{turn[pin]:g}!{target}$) |- {target};")
                    continue
                if self.spec.show.rails and item[1] != -1:
                    source = f"({rail_x[item]:.3f},{ys:.3f})"
                    with part("junctions"):
                        out.append(rf"\fill {source} circle (1.4pt);")
                else:
                    source = f"({g.x - 2.4:.3f},{ys:.3f})"
                    with part("inputs", _lit_tex(item)):
                        out.append(rf"\node[left] at {source} {{${_lit_tex(item)}$}};")
                if tied:
                    out.append(self.tie(g.id, source, 0.12))
                else:
                    elbow = f"([xshift=-{jog:.2f}cm]{target[1:-1]} |- {source[1:-1]})"
                    out.append(rf"\draw {source} -- {elbow} |- {target};")
        if wanted("gate_labels", self.spec.show.labels) and not self.spec.statement and g.level >= 1 and not getattr(g, "root", False):
            with part("gate_labels"):
                out.append(rf"\node[above, font=\scriptsize, text=black!65, inner sep=2pt] at ({g.id}.north) "
                           rf"{{${_gate_tex(g)}$}};")
        return out


@register
class LogicDiagramTool(BaseTool):
    name = "logic_diagram"
    reads_tikz = True
    aliases = ("logic_gates", "logic_circuit", "gate_diagram", "logigramme", "schema_logique")
    domain = "computing"
    layout_min_scale = 0.7
    summary = ("Logic gate diagrams of Boolean expressions with input rails and their complements, in ANSI, IEC "
               "or IEEE symbols, as written, simplified, or with NAND or NOR gates only")
    spec_model = LogicDiagramSpec

    def to_tikz(self, spec: Any) -> str:
        return _Diagram(self.validate(spec)).draw()

    def facts(self, spec: Any) -> Dict[str, Any]:
        return facts(self.validate(spec))
