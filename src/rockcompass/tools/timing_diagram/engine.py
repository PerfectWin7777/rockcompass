"""Simulation of the ``timing_diagram`` tool: levels of every signal and output, slot by slot."""

from itertools import product
from typing import Dict, List, Optional, Sequence

from ..truth_table.boolean import LogicError, Node, evaluate, parse, to_text, variables_of
from .schema import TimingDiagramSpec, parse_wave

Level = str  # "0", "1" or "x"


def _eval3(node: Node, env: Dict[str, Level]) -> Level:
    """Evaluate with unknown levels: x unless every way of filling them gives the same result."""
    unknown = sorted({v for v in variables_of(node) if env[v] == "x"})
    base = {k: int(v) for k, v in env.items() if v != "x"}
    results = set()
    for combo in product((0, 1), repeat=len(unknown)):
        results.add(evaluate(node, {**base, **dict(zip(unknown, combo))}))
        if len(results) > 1:
            return "x"
    return str(results.pop())


def _next(kind: str, q: Level, ins: Dict[str, Level]) -> Level:
    """Next state of a flip-flop, x where it depends on an unknown level or SR is forbidden."""
    names = ["q"] + sorted(ins)
    vals = {"q": q, **ins}
    unknown = [n for n in names if vals[n] == "x"]
    results = set()
    for combo in product((0, 1), repeat=len(unknown)):
        v = {n: (int(vals[n]) if vals[n] != "x" else None) for n in names}
        v.update(dict(zip(unknown, combo)))
        if kind == "D":
            r = v["d"]
        elif kind == "T":
            r = v["q"] ^ v["t"]
        elif kind == "JK":
            r = (v["j"] and not v["q"]) or (not v["k"] and v["q"])
        else:
            if v["s"] and v["r"]:
                return "x"
            r = 1 if v["s"] else 0 if v["r"] else v["q"]
        results.add(int(bool(r)))
        if len(results) > 1:
            return "x"
    return str(results.pop())


class Simulation:
    def __init__(self, spec: TimingDiagramSpec) -> None:
        self.spec = spec
        self.n = spec.slot_count()
        self.known = [s.name for s in spec.signals] + [o.name for o in spec.outputs]
        self.waves: Dict[str, List[Level]] = {}
        for s in spec.signals:
            if s.clock:
                half = s.period // 2
                self.waves[s.name] = [str(s.start ^ ((i // half) % 2)) for i in range(self.n)]
            else:
                w = parse_wave(s.wave)
                w = w[: self.n] + [w[-1]] * max(0, self.n - len(w))
                self.waves[s.name] = w
        self.trees: Dict[str, Dict[str, Node]] = {}
        for o in spec.outputs:
            srcs = {"f": o.expression} if o.expression is not None else o.flip_flop.inputs()
            trees = {}
            for k, text in srcs.items():
                try:
                    node = parse(text, self.known)
                except LogicError as exc:
                    raise ValueError(f"output {o.name}: {exc}") from None
                for v in variables_of(node):
                    if v not in self.known:
                        raise ValueError(f"output {o.name}: unknown signal {v!r} in {text!r}")
                trees[k] = node
            self.trees[o.name] = trees
        self._order_check()
        self.edges: Dict[str, List[int]] = {}
        self.forbidden: Dict[str, List[int]] = {}
        self._run()
        self.edges.clear()

    def _order_check(self) -> None:
        """A combinational output may use signals, flip-flops and outputs listed before it."""
        seen = {s.name for s in self.spec.signals} | {o.name for o in self.spec.outputs if o.flip_flop}
        for o in self.spec.outputs:
            if o.expression is not None:
                for v in variables_of(self.trees[o.name]["f"]):
                    if v not in seen:
                        raise ValueError(f"output {o.name} uses {v!r}, which is defined after it or is itself")
                seen.add(o.name)

    def active_edges(self, clock: str, edge: str) -> List[int]:
        key = f"{clock}:{edge}"
        if key not in self.edges:
            w = self.waves[clock]
            want = ("0", "1") if edge == "rising" else ("1", "0")
            self.edges[key] = [i for i in range(1, self.n) if (w[i - 1], w[i]) == want]
        return self.edges[key]

    def _run(self) -> None:
        outs = self.spec.outputs
        for o in outs:
            self.waves[o.name] = []
        inputs = [s.name for s in self.spec.signals]
        ff_names = [o.name for o in outs if o.flip_flop]
        ff_edges = {}
        for o in outs:
            if o.flip_flop:
                ff = o.flip_flop
                if ff.clock in inputs:
                    ff_edges[o.name] = set(self.active_edges(ff.clock, ff.edge))
                elif ff.clock not in ff_names[: ff_names.index(o.name)]:
                    raise ValueError(f"output {o.name}: a flip-flop is clocked by an input or by a flip-flop "
                                     f"listed before it")
                self.forbidden[o.name] = []
        for i in range(self.n):
            prev = {k: w[i - 1] for k, w in self.waves.items()} if i else None
            for o in outs:
                if not o.flip_flop:
                    continue
                ff = o.flip_flop
                if i == 0:
                    q = ff.initial
                else:
                    if o.name in ff_edges:
                        edge = i in ff_edges[o.name]
                    else:
                        want = ("0", "1") if ff.edge == "rising" else ("1", "0")
                        edge = (prev[ff.clock], self.waves[ff.clock][i]) == want
                    if edge:
                        ins = {k: _eval3(t, prev) for k, t in self.trees[o.name].items()}
                        if ff.type == "SR" and ins["s"] == "1" and ins["r"] == "1":
                            self.forbidden[o.name].append(i)
                        q = _next(ff.type, prev[o.name], ins)
                    else:
                        q = prev[o.name]
                self.waves[o.name].append(q)
            env = {k: w[i] for k, w in self.waves.items() if len(w) > i}
            for o in outs:
                if o.flip_flop:
                    continue
                v = _eval3(self.trees[o.name]["f"], env)
                self.waves[o.name].append(v)
                env[o.name] = v


def runs(wave: Sequence[Level]) -> List[tuple]:
    """Runs of equal levels as (start, end, level), end exclusive."""
    out = []
    start = 0
    for i in range(1, len(wave) + 1):
        if i == len(wave) or wave[i] != wave[start]:
            out.append((start, i, wave[start]))
            start = i
    return out


def facts(spec: TimingDiagramSpec) -> Dict[str, object]:
    sim = Simulation(spec)
    out: Dict[str, object] = {"steps": sim.n, "waves": {k: "".join(v) for k, v in sim.waves.items()}}
    clocks = [s for s in spec.signals if s.clock]
    if clocks:
        c = clocks[0]
        out["clock"] = {"name": c.name, "period_slots": c.period,
                        "rising_edges": sim.active_edges(c.name, "rising"),
                        "falling_edges": sim.active_edges(c.name, "falling")}
    expr, ffs = {}, {}
    for o in spec.outputs:
        if o.expression is not None:
            expr[o.name] = to_text(sim.trees[o.name]["f"])
        else:
            ff = o.flip_flop
            edges = sim.active_edges(ff.clock, ff.edge)
            info = {"type": ff.type, "clock": ff.clock, "edge": ff.edge,
                    "inputs": {k.upper(): to_text(t) for k, t in sim.trees[o.name].items()},
                    "states_after_edges": "".join(sim.waves[o.name][i] for i in edges)}
            if sim.forbidden.get(o.name):
                info["forbidden_SR_at"] = sim.forbidden[o.name]
            ffs[o.name] = info
    if expr:
        out["expressions"] = expr
    if ffs:
        out["flip_flops"] = ffs
        names = [o.name for o in spec.outputs if o.flip_flop]
        if len(names) > 1:
            first = next(o.flip_flop for o in spec.outputs if o.flip_flop)
            edges = [0] + sim.active_edges(first.clock, first.edge)
            seq = []
            for i in edges:
                bits = "".join(sim.waves[nm][i] for nm in reversed(names))
                seq.append(int(bits, 2) if "x" not in bits else "x")
            out["state_sequence"] = {"bits_msb_first": list(reversed(names)), "values": seq}
    return out
