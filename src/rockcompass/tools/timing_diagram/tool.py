"""The ``timing_diagram`` tool: chronograms of logic signals, gates and flip-flops."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

from ...registry import register
from ...style import Ink, Parts, part, wanted
from ...render.escape import safe_text
from .._base import BaseTool
from ..truth_table.boolean import var_tex
from .engine import Simulation, facts, runs
from .schema import TimingDiagramSpec

OUT_COLOR = "blue!70!black"


def _name_tex(name: str) -> str:
    if name.replace("_", "").isalnum():
        return "$" + var_tex(name) + "$"
    return safe_text(name)


class _Chrono:
    def __init__(self, spec: TimingDiagramSpec) -> None:
        self.spec = spec
        self.sim = Simulation(spec)
        self.n = self.sim.n
        self.sw = spec.width / self.n
        self.rh = spec.row_height
        self.swing = 0.55 * spec.row_height

    def x(self, i: float) -> float:
        return i * self.sw

    def clock_edges(self) -> List[Tuple[str, str]]:
        pairs = []
        for o in self.spec.outputs:
            if o.flip_flop and (o.flip_flop.clock, o.flip_flop.edge) not in pairs:
                pairs.append((o.flip_flop.clock, o.flip_flop.edge))
        if not pairs:
            pairs = [(s.name, "rising") for s in self.spec.signals if s.clock][:1]
        return pairs

    def trace(self, wave, y: float, is_out: bool, upto: Optional[int] = None) -> List[str]:
        lo, hi = y, y + self.swing
        color = OUT_COLOR if is_out else "black"
        out: List[str] = Parts()
        path: List[str] = []
        end = self.n if upto is None else upto

        def flush():
            if len(path) > 1:
                out.append(rf"\draw[{color}, line width=0.9pt, line join=round] " + " -- ".join(path) + ";")
            path.clear()

        for a, b, v in runs(wave[:end]):
            xa, xb = self.x(a), self.x(b)
            if v == "x":
                flush()
                with part("unknown_state"):
                    out.append(rf"\fill[pattern=north east lines, pattern color=black!45] ({xa:.3f},{lo:.3f}) "
                               rf"rectangle ({xb:.3f},{hi:.3f});")
                    out.append(Ink(rf"\draw[{color}, line width=0.9pt] ({xa:.3f},{lo:.3f}) rectangle ({xb:.3f},{hi:.3f});"))
                continue
            lvl = hi if v == "1" else lo
            path.append(f"({xa:.3f},{lvl:.3f})")
            path.append(f"({xb:.3f},{lvl:.3f})")
            if self.spec.show.values and is_out and xb - xa > 0.25:
                with part("level_values"):
                    out.append(rf"\node[font=\scriptsize, text=black!55] at ({(xa + xb) / 2:.3f},{(lo + hi) / 2:.3f}) "
                               rf"{{{v}}};")
        flush()
        return out

    def draw(self) -> str:
        spec, sim = self.spec, self.sim
        rows = [(s.name, False) for s in spec.signals] + [(o.name, True) for o in spec.outputs]
        top = 0.0
        bottom = -(len(rows) - 1) * self.rh
        width = self.x(self.n)
        out: List[str] = Parts([r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily, every node/.style={font=\small}]"])
        if spec.title:
            with part("title"):
                out.append(rf"\node[font=\bfseries] at ({width / 2:.3f},{top + self.swing + 0.6:.3f}) "
                           rf"{{{safe_text(spec.title)}}};")
        edges = self.clock_edges()
        if wanted("grid", spec.show.grid):
            with part("grid"):
                ys, ye = bottom - 0.15, top + self.swing + 0.15
                if edges:
                    clk, kind = edges[0]
                    for i in sim.active_edges(clk, kind):
                        out.append(rf"\draw[black!30, dashed, line width=0.4pt] ({self.x(i):.3f},{ys:.3f}) -- "
                                   rf"({self.x(i):.3f},{ye:.3f});")
                else:
                    for i in range(1, self.n):
                        out.append(rf"\draw[black!18, line width=0.3pt] ({self.x(i):.3f},{ys:.3f}) -- "
                                   rf"({self.x(i):.3f},{ye:.3f});")
        n_in = len(spec.signals)
        if spec.outputs:
            ysep = -(n_in - 1) * self.rh - (self.rh - self.swing) / 2 - 0.02
            with part("separator"):
                out.append(rf"\draw[black!35, line width=0.4pt] (-1.2,{ysep:.3f}) -- ({width:.3f},{ysep:.3f});")
        for k, (name, is_out) in enumerate(rows):
            y = -k * self.rh
            with part("signal_names", name):
                out.append(rf"\node[anchor=east] at (-0.2,{y + self.swing / 2:.3f}) {{{_name_tex(name)}}};")
            if is_out and spec.statement:
                with part("writing_lines"):
                    for lvl in (y, y + self.swing):
                        out.append(rf"\draw[black!25, dotted] (0,{lvl:.3f}) -- ({width:.3f},{lvl:.3f});")
                o = spec.outputs[k - n_in]
                if o.flip_flop and o.flip_flop.initial != "x":
                    first = sim.active_edges(o.flip_flop.clock, o.flip_flop.edge)
                    if first:
                        with part("signals", "outputs", name):
                            for line in self.trace(sim.waves[name], y, True, upto=first[0]):
                                out.plain(line)
                continue
            with part("signals", "outputs" if is_out else "inputs", name):
                for line in self.trace(sim.waves[name], y, is_out):
                    out.plain(line)
            if wanted("active_edges", spec.show.edges) and not is_out:
                for clk, kind in edges:
                    if clk != name:
                        continue
                    for i in sim.active_edges(clk, kind):
                        a, b = (y, y + self.swing) if kind == "rising" else (y + self.swing, y)
                        mid = (a + b) / 2 + (0.06 if kind == "rising" else -0.06)
                        with part("active_edges"):
                            out.append(rf"\draw[-{{Stealth[length=4pt]}}, line width=0.9pt] ({self.x(i):.3f},{a:.3f}) "
                                       rf"-- ({self.x(i):.3f},{mid:.3f});")
        if wanted("time", spec.show.time):
            with part("time"):
                for i in range(self.n):
                    out.append(rf"\node[font=\scriptsize, text=black!60] at ({self.x(i + 0.5):.3f},{bottom - 0.35:.3f}) "
                               rf"{{{i}}};")
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)


@register
class TimingDiagramTool(BaseTool):
    name = "timing_diagram"
    reads_tikz = True
    aliases = ("chronogram", "chronogramme", "timing_chart", "waveform", "waveforms", "timing")
    domain = "computing"
    layout_strategy = "width"
    layout_width_field = "width"
    summary = ("Timing diagrams of logic signals: inputs and clocks as waves, outputs computed from gates or "
               "D, T, JK and SR flip-flops on rising or falling edges, blank outputs for exercises")
    spec_model = TimingDiagramSpec

    def to_tikz(self, spec: Any) -> str:
        return _Chrono(self.validate(spec)).draw()

    def facts(self, spec: Any) -> Dict[str, Any]:
        return facts(self.validate(spec))
