"""Engine of the ``project_schedule`` tool: computation only, no drawing.

- Ranks (level method).
- Scheduling (critical path method): earliest and latest dates, total and free
  floats, critical tasks and paths, total duration.
- PERT network (activity on arrow): events, the dummy tasks that are needed,
  numbering.
- Layered layout (ranks from left to right) with fewer crossings.
- Workers per unit of time (earliest or latest schedule) and a real calendar.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import Dict, List, Optional, Set, Tuple

from .schema import WEEKDAYS, ProjectScheduleSpec, ScheduleCalendar


# ------------------------------------------------------------------ scheduling
@dataclass
class Schedule:
    order: List[str]                       # tasks by rank, then in the order given
    durations: Dict[str, float]
    predecessors: Dict[str, List[str]]
    successors: Dict[str, List[str]]
    ranks: Dict[str, int]
    earliest_start: Dict[str, float]
    earliest_finish: Dict[str, float]
    latest_start: Dict[str, float]
    latest_finish: Dict[str, float]
    total_float: Dict[str, float]
    free_float: Dict[str, float]
    total_duration: float
    critical_tasks: List[str]
    critical_paths: List[List[str]]

    def facts(self) -> dict:
        by_rank: Dict[int, List[str]] = {}
        for t in self.order:
            by_rank.setdefault(self.ranks[t], []).append(t)
        return {
            "ranks": {str(r): ts for r, ts in sorted(by_rank.items())},
            "total_duration": num(self.total_duration),
            "critical_tasks": self.critical_tasks,
            "critical_paths": self.critical_paths,
            "dates": {
                t: {"earliest_start": num(self.earliest_start[t]), "earliest_finish": num(self.earliest_finish[t]),
                    "latest_start": num(self.latest_start[t]), "latest_finish": num(self.latest_finish[t]),
                    "total_float": num(self.total_float[t]), "free_float": num(self.free_float[t])}
                for t in self.order
            },
        }


def num(value: float):
    return int(round(value)) if abs(value - round(value)) < 1e-9 else round(value, 2)


def compute_schedule(data: ProjectScheduleSpec) -> Schedule:
    tasks = data.tasks
    durations = {t.id: float(t.duration) for t in tasks}
    preds = {t.id: list(t.predecessors) for t in tasks}
    succs: Dict[str, List[str]] = {t.id: [] for t in tasks}
    for t in tasks:
        for p in t.predecessors:
            succs[p].append(t.id)

    position = {t.id: i for i, t in enumerate(tasks)}
    ranks: Dict[str, int] = {}

    def rank_of(task_id: str) -> int:
        if task_id not in ranks:
            ranks[task_id] = 1 + max((rank_of(p) for p in preds[task_id]), default=0)
        return ranks[task_id]

    for t in tasks:
        rank_of(t.id)
    order = sorted(durations, key=lambda t: (ranks[t], position[t]))

    es: Dict[str, float] = {}
    ef: Dict[str, float] = {}
    for t in order:
        es[t] = max((ef[p] for p in preds[t]), default=0.0)
        ef[t] = es[t] + durations[t]
    total = max(ef.values())

    lf: Dict[str, float] = {}
    ls: Dict[str, float] = {}
    for t in reversed(order):
        lf[t] = min((ls[s] for s in succs[t]), default=total)
        ls[t] = lf[t] - durations[t]

    eps = 1e-9
    total_float = {t: max(0.0, ls[t] - es[t]) for t in order}
    free_float = {t: max(0.0, min((es[s] for s in succs[t]), default=total) - ef[t]) for t in order}
    critical = [t for t in order if total_float[t] < eps]

    paths: List[List[str]] = []

    def extend(path: List[str]):
        last = path[-1]
        nxt = [s for s in succs[last] if s in critical and abs(es[s] - ef[last]) < eps]
        if not nxt:
            if abs(ef[last] - total) < eps:
                paths.append(path)
            return
        for s in nxt:
            if len(paths) < 6:
                extend(path + [s])

    for start in [t for t in critical if es[t] < eps]:
        extend([start])

    return Schedule(order, durations, preds, succs, ranks, es, ef, ls, lf,
                    total_float, free_float, total, critical, paths)


# ------------------------------------------------------------------ PERT network (activity on arrow)
@dataclass
class PertArc:
    source: int
    target: int
    task: Optional[str]         # None: a dummy task
    critical: bool = False


@dataclass
class PertNetwork:
    nodes: List[int]                       # event numbers (1: start)
    arcs: List[PertArc]
    earliest: Dict[int, float]
    latest: Dict[int, float]
    critical_nodes: Set[int] = field(default_factory=set)


def build_pert(schedule: Schedule) -> PertNetwork:
    """Activity-on-arrow network with the dummy tasks that are needed, and no more in practice.

    Each distinct set of predecessors is a start event; a task ends in the start event of its
    successors when that is unambiguous, otherwise dummy tasks (dashed) link its end to the events
    concerned. Redundant dummies are then removed and equivalent events merged.
    """
    tasks = schedule.order
    preds = {t: frozenset(schedule.predecessors[t]) for t in tasks}
    groups: List[frozenset] = []
    for t in tasks:
        if preds[t] not in groups:
            groups.append(preds[t])

    # Provisional events: "S<n>" (start of a group of tasks), "E:<task>" (end of a task), "END"
    start_of = {g: f"S{idx}" for idx, g in enumerate(groups)}
    arcs: List[Tuple[str, str, Optional[str]]] = []
    for t in tasks:
        arcs.append((start_of[preds[t]], f"E:{t}", t))
    has_succ = {t: False for t in tasks}
    for g in groups:
        for p in g:
            has_succ[p] = True
            arcs.append((f"E:{p}", start_of[g], None))
    for t in tasks:
        if not has_succ[t]:
            arcs.append((f"E:{t}", "END", None))

    arcs = _simplify(arcs, real_tasks=set(tasks))

    # Events numbered by level (longest path from the start), then in a stable order
    names = sorted({a[0] for a in arcs} | {a[1] for a in arcs})
    level = _longest_levels(names, arcs)
    order = sorted(names, key=lambda n: (level[n], _first_task_index(n, arcs, tasks)))
    number = {n: i + 1 for i, n in enumerate(order)}

    durations = schedule.durations
    earliest: Dict[int, float] = {number[n]: 0.0 for n in names}
    for n in order:
        for s, d, t in arcs:
            if d == n:
                earliest[number[n]] = max(earliest[number[n]], earliest[number[s]] + (durations[t] if t else 0.0))
    total = max(earliest.values())
    latest: Dict[int, float] = {number[n]: total for n in names}
    for n in reversed(order):
        for s, d, t in arcs:
            if s == n:
                latest[number[n]] = min(latest[number[n]], latest[number[d]] - (durations[t] if t else 0.0))

    eps = 1e-9
    pert_arcs = []
    for s, d, t in arcs:
        u, v = number[s], number[d]
        w = durations[t] if t else 0.0
        crit = (abs(earliest[u] - latest[u]) < eps and abs(earliest[v] - latest[v]) < eps
                and abs(earliest[u] + w - earliest[v]) < eps)
        pert_arcs.append(PertArc(u, v, t, crit))
    critical_nodes = {n for n in earliest if abs(earliest[n] - latest[n]) < eps}
    return PertNetwork(sorted(number.values()), pert_arcs, earliest, latest, critical_nodes)


def _first_task_index(node: str, arcs, tasks) -> int:
    idx = [tasks.index(t) for s, d, t in arcs if s == node and t]
    return min(idx) if idx else 10_000


def _longest_levels(names, arcs) -> Dict[str, int]:
    level = {n: 0 for n in names}
    changed = True
    while changed:
        changed = False
        for s, d, _ in arcs:
            if level[d] < level[s] + 1:
                level[d] = level[s] + 1
                changed = True
    return level


def _simplify(arcs, real_tasks: Set[str]):
    """Merges events joined by a single dummy and removes redundant dummies, never creating two
    parallel tasks (same start and end events)."""
    arcs = list(dict.fromkeys(arcs))

    def out_arcs(n):
        return [a for a in arcs if a[0] == n]

    def in_arcs(n):
        return [a for a in arcs if a[1] == n]

    def reachable(src, dst, skip):
        stack, seen = [src], {src}
        while stack:
            n = stack.pop()
            for a in out_arcs(n):
                if a is skip or a == skip:
                    continue
                if a[1] == dst:
                    return True
                if a[1] not in seen:
                    seen.add(a[1])
                    stack.append(a[1])
        return False

    changed = True
    while changed:
        changed = False
        # 1. Redundant dummies (another path already joins the two events)
        for a in list(arcs):
            if a[2] is None and reachable(a[0], a[1], a):
                arcs.remove(a)
                changed = True
                break
        if changed:
            continue
        # 2. Merge u -> v (dummy) when u has no other exit, or v no other entry
        for a in list(arcs):
            if a[2] is not None:
                continue
            u, v = a[0], a[1]
            if len(out_arcs(u)) == 1 or len(in_arcs(v)) == 1:
                keep, drop = (v, u) if len(out_arcs(u)) == 1 else (u, v)
                candidate = [(keep if s == drop else s, keep if d == drop else d, t) for s, d, t in arcs if (s, d, t) != a]
                pairs = [(s, d) for s, d, t in candidate if t is not None]
                if len(pairs) != len(set(pairs)):
                    continue  # would create two parallel tasks: keep the dummy
                if any(s == d for s, d, _ in candidate):
                    continue
                arcs = list(dict.fromkeys(candidate))
                changed = True
                break
    return arcs


# ------------------------------------------------------------------ layered layout (PERT and MPM)
def layered_layout(nodes: List, edges: List[Tuple], sweeps: int = 24):
    """Layers: x is the level (longest path), y an order that reduces the crossings. Long arcs pass
    through virtual points. Returns (positions, bend points, levels)."""
    level = {n: 0 for n in nodes}
    changed = True
    while changed:
        changed = False
        for s, d in edges:
            if level[d] < level[s] + 1:
                level[d] = level[s] + 1
                changed = True

    virtual: Dict[Tuple, List] = {}
    layered_edges: List[Tuple] = []
    layers: Dict[int, List] = {}
    for n in nodes:
        layers.setdefault(level[n], []).append(n)
    for idx, (s, d) in enumerate(edges):
        chain = [s]
        for lv in range(level[s] + 1, level[d]):
            vnode = ("v", idx, lv)
            level[vnode] = lv
            layers.setdefault(lv, []).append(vnode)
            chain.append(vnode)
        chain.append(d)
        virtual[(idx, s, d)] = chain[1:-1]
        layered_edges += list(zip(chain, chain[1:]))

    up: Dict = {}
    down: Dict = {}
    for s, d in layered_edges:
        down.setdefault(s, []).append(d)
        up.setdefault(d, []).append(s)

    order = {lv: list(ns) for lv, ns in layers.items()}
    pos = {n: i for lv in order for i, n in enumerate(order[lv])}
    max_level = max(order)
    for sweep in range(sweeps):
        rng = range(1, max_level + 1) if sweep % 2 == 0 else range(max_level - 1, -1, -1)
        for lv in rng:
            neigh = up if sweep % 2 == 0 else down

            def bary(n):
                ns = neigh.get(n, [])
                return sum(pos[m] for m in ns) / len(ns) if ns else pos[n]

            order[lv].sort(key=bary)
            for i, n in enumerate(order[lv]):
                pos[n] = i

    # Coordinates: each layer centred vertically
    coords = {}
    for lv, ns in order.items():
        k = len(ns)
        for i, n in enumerate(ns):
            coords[n] = (lv, (k - 1) / 2.0 - i)
    bends = {key: [coords[v] for v in chain] for key, chain in virtual.items()}
    return coords, bends, level


# ------------------------------------------------------------------ workers and calendar
def workload_profile(schedule: Schedule, workers: Dict[str, int], latest: bool = False) -> List[int]:
    """Workers per unit of time (day, week...) for the earliest (or latest) schedule."""
    horizon = int(round(schedule.total_duration + 0.4999))
    profile = [0] * max(horizon, 1)
    starts = schedule.latest_start if latest else schedule.earliest_start
    for t in schedule.order:
        a, b = starts[t], starts[t] + schedule.durations[t]
        for k in range(len(profile)):
            overlap = min(b, k + 1) - max(a, k)
            if overlap > 1e-9:
                profile[k] += workers.get(t, 0) or 0
    return profile


def calendar_days(calendar: Optional[ScheduleCalendar], count: int) -> List[Optional[date]]:
    """Dates of the first `count` working days (None without a calendar)."""
    if not calendar or not calendar.start:
        return [None] * count
    days, current = [], calendar.start
    while len(days) < count:
        if WEEKDAYS[current.weekday()] in calendar.working_days:
            days.append(current)
        current += timedelta(days=1)
    return days
