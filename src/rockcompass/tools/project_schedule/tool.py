"""The ``project_schedule`` tool: project planning figures drawn with TikZ.

Figures: precedence table, ranks table, PERT network (activity on arrow), MPM
network (activity on node), Gantt chart and workload histogram. Every value
comes from the engine; the specification only describes the project.
"""

from __future__ import annotations

import math
from typing import Any, Dict, List

from ...drafting import NumberFormat
from ...registry import register
from ...render.escape import safe_text
from .._base import BaseTool
from .engine import Schedule, build_pert, calendar_days, compute_schedule, layered_layout, workload_profile
from .schema import ProjectScheduleSpec

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
          "October", "November", "December"]
DAY_LETTERS = ["M", "T", "W", "T", "F", "S", "S"]
UNIT_TITLES = {"days": "Days", "weeks": "Weeks", "hours": "Hours", "months": "Months"}
SEP = r" \quad "
START, END = "\x00start", "\x00end"


def ordinal(n: int) -> str:
    suffix = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return rf"{n}\textsuperscript{{{suffix}}}"


def _tex(text: str) -> str:
    return safe_text(text, max_length=60)


def _edge_path(name_s: str, name_d: str, bends, sx: float, sy: float) -> str:
    pts = "".join(f" -- ({x * sx:.2f},{y * sy:.2f})" for x, y in bends)
    return f"({name_s}){pts} -- ({name_d})"


def _label_anchor(start, end, bends, sx, sy):
    """Middle of the longest segment of an arc (cm) and its angle, kept readable."""
    pts = [(x * sx, y * sy) for x, y in [start] + list(bends) + [end]]
    (x1, y1), (x2, y2) = max(zip(pts, pts[1:]), key=lambda seg: math.dist(seg[0], seg[1]))
    angle = math.degrees(math.atan2(y2 - y1, x2 - x1))
    if angle > 90 or angle < -90:
        angle += 180
    return (x1 + x2) / 2, (y1 + y2) / 2, angle


class _Figure:
    def __init__(self, spec: ProjectScheduleSpec) -> None:
        self.spec = spec
        self.show = spec.show
        self.s: Schedule = compute_schedule(spec)
        self.fmt = NumberFormat(spec.decimal_sign)

    def n(self, value: float) -> str:
        return self.fmt.num(value, 2)

    # -- tables ----------------------------------------------------------
    def precedence_table(self) -> str:
        spec, show, s = self.spec, self.show, self.s
        has_workers = show.workers and any(t.workers is not None for t in spec.tasks)
        has_labels = show.labels and any(t.label for t in spec.tasks)
        cols, head = [], []
        if spec.rank_column:
            cols.append("c"); head.append(r"\textbf{Rank}")
        cols.append("c"); head.append(r"\textbf{Task}")
        if has_labels:
            cols.append("p{5.2cm}"); head.append(r"\textbf{Description}")
        cols.append("c"); head.append(r"\textbf{Predecessors}")
        cols.append("c")
        head.append(rf"\begin{{tabular}}{{@{{}}c@{{}}}}\textbf{{Duration}}\\\textbf{{({spec.duration_unit})}}\end{{tabular}}")
        if has_workers:
            cols.append("c"); head.append(r"\textbf{Workers}")
        rows = []
        for t in spec.tasks:
            cells = []
            if spec.rank_column:
                cells.append(str(s.ranks[t.id]) if show.ranks else "")
            cells.append(_tex(t.id))
            if has_labels:
                cells.append(_tex(t.label or ""))
            cells.append(", ".join(_tex(p) for p in t.predecessors) if t.predecessors else "--")
            cells.append(self.n(t.duration))
            if has_workers:
                cells.append("" if t.workers is None else str(t.workers))
            rows.append(" & ".join(cells) + r" \\ \hline")
        return (r"\renewcommand{\arraystretch}{1.35}"
                + rf"\begin{{tabular}}{{|{'|'.join(cols)}|}}\hline "
                + " & ".join(head) + r" \\ \hline\hline " + "\n".join(rows) + r"\end{tabular}")

    def ranks_table(self) -> str:
        by_rank: Dict[int, List[str]] = {}
        for t in self.s.order:
            by_rank.setdefault(self.s.ranks[t], []).append(t)
        n = max(by_rank)
        head = " & ".join(ordinal(r) for r in range(1, n + 1))
        cells = " & ".join((", ".join(_tex(t) for t in by_rank[r]) if self.show.ranks else r"\rule{0pt}{0.9cm}")
                           for r in range(1, n + 1))
        return (r"\renewcommand{\arraystretch}{1.45}"
                + rf"\begin{{tabular}}{{|l|{'c|' * n}}}\hline \textbf{{Rank}} & {head} \\ \hline "
                + rf"\textbf{{Tasks}} & {cells} \\ \hline\end{{tabular}}")

    # -- networks --------------------------------------------------------
    def pert(self) -> str:
        s, show = self.s, self.show
        net = build_pert(s)
        coords, bends, _ = layered_layout(net.nodes, [(a.source, a.target) for a in net.arcs])
        levels = max(x for x, _ in coords.values()) + 1
        sx = max(1.75, min(2.6, 21.0 / levels))
        sy = 1.45 if levels > 9 else 1.55
        r = 0.42 if sx >= 2.2 else 0.38
        out = [r"\begin{tikzpicture}[>={Stealth[length=2.6mm]}, font=\small]",
               rf"\tikzset{{rc event/.style={{circle, draw, line width=0.7pt, minimum size={2 * r}cm, inner sep=0pt}}}}"]
        for n in net.nodes:
            x, y = coords[n]
            X, Y = x * sx, y * sy
            style = "rc event, line width=1.3pt" if show.critical_path and n in net.critical_nodes else "rc event"
            out.append(rf"\node[{style}] (n{n}) at ({X:.2f},{Y:.2f}) {{}};")
            out.append(rf"\draw ({X - r:.2f},{Y:.2f}) -- ({X + r:.2f},{Y:.2f}); "
                       rf"\draw ({X:.2f},{Y:.2f}) -- ({X:.2f},{Y - r:.2f});")
            out.append(rf"\node at ({X:.2f},{Y + r * 0.45:.2f}) {{\textbf{{{n}}}}};")
            if show.dates:
                out.append(rf"\node[font=\scriptsize] at ({X - r * 0.45:.2f},{Y - r * 0.45:.2f}) {{{self.n(net.earliest[n])}}};")
                out.append(rf"\node[font=\scriptsize] at ({X + r * 0.45:.2f},{Y - r * 0.45:.2f}) {{{self.n(net.latest[n])}}};")
        for idx, arc in enumerate(net.arcs):
            bend = bends.get((idx, arc.source, arc.target), [])
            crit = show.critical_path and arc.critical and arc.task is not None
            style = ("->, dashed, line width=0.6pt" if arc.task is None
                     else ("->, line width=1.6pt" if crit else "->, line width=0.7pt"))
            out.append(rf"\draw[{style}, rounded corners=6pt] "
                       rf"{_edge_path(f'n{arc.source}', f'n{arc.target}', bend, sx, sy)};")
            if arc.task is not None:
                text = (rf"{_tex(arc.task)}\,({self.n(s.durations[arc.task])})" if show.durations
                        else _tex(arc.task))
                if crit:
                    text = rf"\textbf{{{text}}}"
                mx, my, angle = _label_anchor(coords[arc.source], coords[arc.target], bend, sx, sy)
                out.append(rf"\node[above, rotate={angle:.1f}, inner sep=2pt, font=\footnotesize] "
                           rf"at ({mx:.2f},{my:.2f}) {{{text}}};")
        bottom = min([coords[n][1] * sy - r for n in net.nodes]
                     + [y * sy for pts in bends.values() for _, y in pts]) - 0.45
        legend = [r"Event: number at the top; earliest date (bottom left); latest date (bottom right)"] \
            if show.dates else []
        if any(a.task is None for a in net.arcs):
            legend.append(r"\tikz\draw[dashed, ->] (0,0) -- (0.6,0); dummy task")
        if legend:
            out.append(rf"\node[anchor=north west, font=\scriptsize] at ({-r:.2f},{bottom:.2f}) {{{SEP.join(legend)}}};")
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)

    def mpm(self) -> str:
        s, show = self.s, self.show
        nodes = [START] + s.order + [END]
        names = {n: f"t{i}" for i, n in enumerate(nodes)}
        edges = []
        for t in s.order:
            if not s.predecessors[t]:
                edges.append((START, t))
            edges += [(p, t) for p in s.predecessors[t]]
            if not s.successors[t]:
                edges.append((t, END))
        coords, bends, _ = layered_layout(nodes, edges)
        levels = max(x for x, _ in coords.values()) + 1
        sx, sy = max(2.2, min(2.9, 24.0 / levels)), 1.65
        w, h = 1.5, 1.0
        crit = set(s.critical_tasks) if show.critical_path else set()
        total = s.total_duration

        def early(n):
            return 0.0 if n == START else (total if n == END else s.earliest_start[n])

        def late(n):
            return 0.0 if n == START else (total if n == END else s.latest_start[n])

        out = [r"\begin{tikzpicture}[>={Stealth[length=2.5mm]}, font=\small]"]
        for n in nodes:
            x, y = coords[n]
            X, Y = x * sx, y * sy
            lw = "1.3pt" if (n in crit or (show.critical_path and n in (START, END))) else "0.7pt"
            title = {START: "Start", END: "End"}.get(n) or _tex(n)
            out.append(rf"\node[draw, line width={lw}, minimum width={w}cm, minimum height={h}cm, inner sep=0pt] "
                       rf"({names[n]}) at ({X:.2f},{Y:.2f}) {{}};")
            out.append(rf"\draw[line width=0.5pt] ({X - w / 2:.2f},{Y:.2f}) -- ({X + w / 2:.2f},{Y:.2f}); "
                       rf"\draw[line width=0.5pt] ({X:.2f},{Y:.2f}) -- ({X:.2f},{Y - h / 2:.2f});")
            out.append(rf"\node at ({X:.2f},{Y + h / 4:.2f}) {{\textbf{{{title}}}}};")
            if show.dates:
                out.append(rf"\node[font=\scriptsize] at ({X - w / 4:.2f},{Y - h / 4:.2f}) {{{self.n(early(n))}}};")
                out.append(rf"\node[font=\scriptsize] at ({X + w / 4:.2f},{Y - h / 4:.2f}) {{{self.n(late(n))}}};")
        for idx, (a, b) in enumerate(edges):
            bend = bends.get((idx, a, b), [])
            finish = 0.0 if a == START else s.earliest_finish[a]
            on_crit = (show.critical_path and (a in crit or a == START) and (b in crit or b == END)
                       and abs(finish - early(b)) < 1e-9)
            out.append(rf"\draw[->, line width={'1.5pt' if on_crit else '0.7pt'}, rounded corners=6pt] "
                       rf"{_edge_path(names[a], names[b], bend, sx, sy)};")
            if show.durations:
                weight = 0 if a == START else s.durations[a]
                mx, my, angle = _label_anchor(coords[a], coords[b], bend, sx, sy)
                out.append(rf"\node[above, rotate={angle:.1f}, inner sep=2pt, font=\footnotesize] "
                           rf"at ({mx:.2f},{my:.2f}) {{{self.n(weight)}}};")
        if show.dates:
            bottom = min([coords[n][1] * sy - h / 2 for n in nodes]
                         + [y * sy for pts in bends.values() for _, y in pts]) - 0.45
            out.append(rf"\node[anchor=north west, font=\scriptsize] at ({-w / 2:.2f},{bottom:.2f}) "
                       r"{Task: name at the top; earliest start (bottom left); latest start (bottom right)};")
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)

    # -- Gantt and workload ----------------------------------------------
    def columns(self) -> int:
        return max(1, int(math.ceil(self.s.total_duration - 1e-9)))

    def time_axis(self, columns: int, cw: float, top: float) -> List[str]:
        spec = self.spec
        out = []
        days = calendar_days(spec.calendar, columns) if spec.duration_unit == "days" else [None] * columns
        if days[0] is not None:
            for k, d in enumerate(days):
                x = (k + 0.5) * cw
                out.append(rf"\node[font=\tiny] at ({x:.3f},{top + 0.22:.2f}) {{{DAY_LETTERS[d.weekday()]}}};")
                out.append(rf"\node[font=\tiny] at ({x:.3f},{top + 0.55:.2f}) {{{d.day}}};")
            start = 0
            for k in range(1, columns + 1):
                if k == columns or days[k].month != days[start].month:
                    mid = (start + k) / 2 * cw
                    width = (k - start) * cw
                    month = MONTHS[days[start].month - 1]
                    label = f"{month} {days[start].year}" if width > 2.2 else (month[:3] if width > 0.7 else "")
                    out.append(rf"\node[font=\scriptsize] at ({mid:.3f},{top + 0.95:.2f}) {{{label}}};")
                    if k < columns:
                        out.append(rf"\draw[line width=0.6pt] ({k * cw:.3f},{top}) -- ({k * cw:.3f},{top + 1.15:.2f});")
                    start = k
            out.append(rf"\draw[line width=0.5pt] (0,{top}) rectangle ({columns * cw:.3f},{top + 1.15:.2f}); "
                       rf"\draw (0,{top + 0.75:.2f}) -- ({columns * cw:.3f},{top + 0.75:.2f});")
        else:
            step = 1 if columns <= 32 else (2 if columns <= 60 else 5)
            for k in range(columns):
                if (k + 1) % step == 0 or k == 0:
                    out.append(rf"\node[font=\scriptsize] at ({(k + 0.5) * cw:.3f},{top + 0.28:.2f}) {{{k + 1}}};")
            out.append(rf"\node[font=\scriptsize\bfseries] at ({columns * cw / 2:.3f},{top + 0.78:.2f}) "
                       rf"{{{UNIT_TITLES[spec.duration_unit]}}};")
            out.append(rf"\draw[line width=0.5pt] (0,{top}) rectangle ({columns * cw:.3f},{top + 1.05:.2f}); "
                       rf"\draw (0,{top + 0.56:.2f}) -- ({columns * cw:.3f},{top + 0.56:.2f});")
        return out

    def gantt(self) -> str:
        spec, show, s = self.spec, self.show, self.s
        latest = spec.gantt_schedule == "latest"
        columns = self.columns()
        cw = max(0.26, min(0.62, 15.0 / columns))
        rh = 0.55
        tasks = [t.id for t in spec.tasks]
        labels = {t.id: t.label for t in spec.tasks}
        has_labels = show.labels and any(labels.values())
        lab_w = 4.6 if has_labels else 1.55
        n = len(tasks)
        crit = set(s.critical_tasks) if show.critical_path else set()
        out = [r"\begin{tikzpicture}[font=\small]"]
        for k in range(1, columns):
            out.append(rf"\draw[gray!55, line width=0.3pt] ({k * cw:.3f},0) -- ({k * cw:.3f},{-n * rh:.3f});")
        for i in range(n + 1):
            out.append(rf"\draw[line width=0.45pt] ({-lab_w:.2f},{-i * rh:.3f}) -- ({columns * cw:.3f},{-i * rh:.3f});")
        out.append(rf"\draw[line width=0.7pt] ({-lab_w:.2f},0) rectangle ({columns * cw:.3f},{-n * rh:.3f}); "
                   rf"\draw[line width=0.7pt] (0,0) -- (0,{-n * rh:.3f});")
        out.append(rf"\node[font=\small\bfseries] at ({-lab_w / 2:.2f},0.5) {{Tasks}};")
        out.append(rf"\draw[line width=0.5pt] ({-lab_w:.2f},0) rectangle (0,1.05);")
        out += self.time_axis(columns, cw, 0.0)
        starts = s.latest_start if latest else s.earliest_start
        for i, t in enumerate(tasks):
            y = -(i + 0.5) * rh
            text = rf"\textbf{{{_tex(t)}}}" + (rf" {_tex(labels[t] or '')}" if has_labels else "")
            anchor, x0 = ("west", -lab_w + 0.1) if has_labels else ("center", -lab_w / 2)
            out.append(rf"\node[anchor={anchor}, font=\footnotesize] at ({x0:.2f},{y:.3f}) {{{text}}};")
            if not show.bars:
                continue
            start = starts[t]
            end = start + s.durations[t]
            fill = "black!80" if t in crit else "gray!45"
            box = rf"({start * cw:.3f},{y - rh * 0.22:.3f}) rectangle ({end * cw:.3f},{y + rh * 0.22:.3f})"
            out.append(rf"\fill[{fill}] {box}; \draw[line width=0.5pt] {box};")
            if show.floats and not latest and s.total_float[t] > 1e-9:
                m_end = end + s.total_float[t]
                out.append(rf"\draw[dashed, line width=0.6pt] ({end * cw:.3f},{y:.3f}) -- ({m_end * cw:.3f},{y:.3f}); "
                           rf"\draw[line width=0.6pt] ({m_end * cw:.3f},{y - rh * 0.18:.3f}) -- "
                           rf"({m_end * cw:.3f},{y + rh * 0.18:.3f});")
        if show.bars and (show.critical_path or (show.floats and not latest)):
            legend = []
            if show.critical_path:
                legend.append(r"\tikz\fill[black!80] (0,0) rectangle (0.45,0.18); critical task")
            legend.append(r"\tikz\fill[gray!45] (0,0) rectangle (0.45,0.18); task")
            if show.floats and not latest:
                legend.append(r"\tikz\draw[dashed] (0,0.09) -- (0.45,0.09); total float")
            out.append(rf"\node[anchor=west, font=\scriptsize] at ({-lab_w:.2f},{-n * rh - 0.45:.3f}) {{{SEP.join(legend)}}};")
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)

    def profile(self) -> List[int]:
        workers = {t.id: (t.workers or 0) for t in self.spec.tasks}
        return workload_profile(self.s, workers, latest=self.spec.gantt_schedule == "latest")

    def workload(self) -> str:
        profile = self.profile()
        columns = len(profile)
        peak = max(profile) if profile else 1
        ymax = peak + (2 if peak < 20 else 4)
        ystep = 1 if ymax <= 12 else (2 if ymax <= 30 else 5)
        ymax = int(math.ceil(ymax / ystep) * ystep)
        cw = max(0.26, min(0.62, 15.0 / columns))
        yh = min(0.45, 8.0 / ymax)
        out = [r"\begin{tikzpicture}[font=\small]",
               rf"\draw[gray!50, line width=0.3pt, xstep={cw:.3f}, ystep={yh * ystep:.3f}] (0,0) grid "
               rf"({columns * cw:.3f},{ymax * yh:.3f});",
               rf"\draw[->, line width=0.7pt] (0,0) -- ({columns * cw + 0.5:.3f},0) node[right, font=\footnotesize] "
               rf"{{t ({self.spec.duration_unit})}};",
               rf"\draw[->, line width=0.7pt] (0,0) -- (0,{ymax * yh + 0.5:.3f}) node[above, font=\footnotesize] "
               r"{Workers};"]
        tstep = 1 if columns <= 32 else (2 if columns <= 60 else 5)
        for k in range(0, columns + 1, tstep):
            out.append(rf"\draw ({k * cw:.3f},0) -- ({k * cw:.3f},-0.08) node[below, font=\scriptsize] {{{k}}};")
        for v in range(0, ymax + 1, ystep):
            out.append(rf"\draw (0,{v * yh:.3f}) -- (-0.08,{v * yh:.3f}) node[left, font=\scriptsize] {{{v}}};")
        if self.show.curve:
            path = ["(0,0)"]
            for k, v in enumerate(profile):
                path += [f"({k * cw:.3f},{v * yh:.3f})", f"({(k + 1) * cw:.3f},{v * yh:.3f})"]
            path.append(f"({columns * cw:.3f},0)")
            out.append(rf"\fill[gray!25] {' -- '.join(path)} -- cycle;")
            out.append(rf"\draw[line width=1.1pt] {' -- '.join(path)};")
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)

    def draw(self) -> str:
        return getattr(self, self.spec.figure)()

    def facts(self) -> Dict[str, Any]:
        out = self.s.facts()
        out["unit"] = self.spec.duration_unit
        if self.spec.figure == "pert":
            net = build_pert(self.s)
            out["events"] = len(net.nodes)
            out["dummy_tasks"] = sum(1 for a in net.arcs if a.task is None)
        if any(t.workers is not None for t in self.spec.tasks):
            profile = self.profile()
            out["workload"] = profile
            out["peak_workers"] = max(profile) if profile else 0
        if self.spec.calendar and self.spec.duration_unit == "days":
            days = calendar_days(self.spec.calendar, self.columns())
            out["start_date"] = days[0].isoformat()
            out["end_date"] = days[-1].isoformat()
        return out


@register
class ProjectScheduleTool(BaseTool):
    name = "project_schedule"
    reads_tikz = True
    aliases = ("schedule", "pert", "gantt", "mpm", "critical_path", "project_planning", "planning")
    domain = "engineering"
    summary = ("Project planning: precedence and ranks tables, PERT and MPM networks, Gantt charts and workload "
               "histograms, with dates, floats and the critical path computed.")
    spec_model = ProjectScheduleSpec
    #: task boxes keep their size (text) while the network shrinks: below this they collide
    layout_min_scale = 0.8

    def to_tikz(self, spec: ProjectScheduleSpec) -> str:
        return _Figure(spec).draw()

    def facts(self, spec: ProjectScheduleSpec) -> Dict[str, Any]:
        return _Figure(spec).facts()
