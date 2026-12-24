"""The currents and voltages of a circuit, by Kirchhoff's laws.

Every branch is written ``V_from - V_to = Z i + e`` with ``i`` counted from
``from_node`` to ``to_node``. DC circuits are solved in their steady state (a
capacitor lets nothing through, a coil is its resistance), sinusoidal ones with
complex RMS values. Diodes conduct or block, motors turn one way, the other, or
stay still: the states that agree with the laws are searched. What the laws do
not fix (the potential of an isolated part, the share of two parallel wires) is
reported as unknown, never invented.
"""

import cmath
import itertools
import math
import re
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

#: The unit of ``quantity`` for each component, and the units its ``value`` text may use.
UNITS = {
    "resistor": "ohm", "variable_resistor": "ohm", "potentiometer": "ohm", "lamp": "ohm", "photoresistor": "ohm",
    "thermistor": "ohm", "box": "ohm", "capacitor": "F", "polarized_capacitor": "F", "inductor": "H",
    "battery": "V", "cell": "V", "ac_generator": "V", "square_generator": "V", "motor": "V", "current_source": "A",
    "zener": "V", "diode": "V", "led": "V", "fuse": "A",
}
RESISTIVE = {"resistor", "variable_resistor", "potentiometer", "lamp", "photoresistor", "thermistor", "box"}
SHORTS = {"wire", "switch_closed", "ammeter", "fuse", "galvanometer"}
OPENS = {"switch_open", "voltmeter", "push_button", "ohmmeter"}
_PREFIX = {"": 1.0, "k": 1e3, "M": 1e6, "G": 1e9, "m": 1e-3, "u": 1e-6, "µ": 1e-6, "μ": 1e-6, "n": 1e-9, "p": 1e-12}
MAX_STATES = 4000


def parse_value(text: Optional[str], component: str) -> Optional[float]:
    """The number in a value such as ``"4.7\\,\\mathrm{k}\\Omega"``, in SI units, or None."""
    unit = UNITS.get(component)
    if not text or not unit:
        return None
    s = text.replace("$", "")
    s = re.sub(r"\\(?:mathrm|text|textrm|rm|mathbf|unit|si|SI)\b", "", s)
    s = re.sub(r"\\mu\b|\\micro\b|\\textmu\b", "u", s)
    s = re.sub(r"\\(?:Omega|ohm|varOmega)\b", "ohm", s)
    s = s.replace("\u03a9", "ohm").replace("\u2126", "ohm").replace("{,}", ".")
    s = re.sub(r"\\times\s*10\s*\^\s*\{?\s*(-?\s*\d+)\s*\}?", lambda m: "e" + m.group(1).replace(" ", ""), s)
    s = re.sub(r"\\[,;:! ]|~|[{}\s]", "", s).replace(",", ".")
    m = re.fullmatch(r"(?:[A-Za-z_']\w*=)?(-?\d+(?:\.\d+)?(?:e-?\d+)?)([kMGmunpµμ]?)(ohms?|Ohms?|OHM|F|H|V|A)?", s)
    if not m:
        return None
    number, prefix, found = m.groups()
    if found is None and (prefix or component == "fuse"):
        return None
    if found and found.lower().rstrip("s") != unit.lower() and found != unit:
        return None
    if found is None:
        return None                # "100" alone could be anything: only a value with its unit is trusted
    return float(number) * _PREFIX[prefix]


def quantity_of(branch: Any) -> Optional[float]:
    if branch.quantity is not None:
        return branch.quantity
    return parse_value(branch.value, branch.component)


class Unsolved(Exception):
    """Why a circuit has no computed values."""


def _law(branch: Any, state: int, omega: Optional[float], name: str) -> Optional[Tuple[complex, complex]]:
    """(Z, e) of a branch, or None when nothing goes through it."""
    c = branch.component
    x = quantity_of(branch)
    r = branch.internal_resistance or 0.0
    if c in SHORTS:
        return 0.0, 0.0
    if c in OPENS:
        return None
    if x is None and c in ("diode", "led"):
        x = 0.0
    if x is None:
        raise Unsolved(f"{name} has no value")
    if c in RESISTIVE:
        return x, 0.0
    if c in ("capacitor", "polarized_capacitor"):
        return None if omega is None else (1 / (1j * omega * x), 0.0)
    if c == "inductor":
        return (r, 0.0) if omega is None else (r + 1j * omega * x, 0.0)
    if c in ("battery", "cell"):                       # its + pole at to_node
        return (r, -x) if omega is None else (r, 0.0)
    if c in ("ac_generator", "square_generator"):
        if omega is None or c == "square_generator":
            raise Unsolved(f"{name} is an alternating source: give 'frequency' in 'config'"
                           if c == "ac_generator" else f"{name} is a square wave source")
        return r, -x * cmath.exp(1j * math.radians(branch.phase))
    if c == "motor":
        return (r, state * x)
    if c in ("diode", "led", "zener"):
        if omega is not None:
            raise Unsolved(f"{name} is not linear: no sinusoidal solution")
        if c == "zener":
            return (r, 0.0) if state == 1 else (r, -x) if state == -1 else None
        return (r, x) if state == 1 else None
    raise Unsolved(f"{name} is not solved")            # current sources are handled apart


def _states(branch: Any) -> Tuple[int, ...]:
    if branch.component in ("diode", "led"):
        return (0, 1)
    if branch.component == "zener":
        return (0, 1, -1)
    if branch.component == "motor" and quantity_of(branch):
        return (1, -1, 0)
    return (1,)


def _agrees(branch: Any, state: int, i: Optional[complex], u: Optional[complex]) -> bool:
    c = branch.component
    x = quantity_of(branch) or 0.0
    if c in ("diode", "led", "zener"):
        if state == 1:
            return i is None or i.real >= -1e-12
        if state == -1:
            return i is None or i.real <= 1e-12
        if u is None:
            return True
        top = x if c != "zener" else 0.0
        return u.real <= top + 1e-9 and (c != "zener" or u.real >= -x - 1e-9)
    if c == "motor" and x:
        if state:
            return i is None or state * i.real > 0
        return i is None or u is None or abs(u) <= x + 1e-9
    return True


def _linear(spec: Any, names: List[str], states: Tuple[int, ...], omega: Optional[float]) -> Tuple[list, list]:
    """Currents and potentials for one set of states; None where the laws leave them free."""
    index = {node.id: k for k, node in enumerate(spec.nodes)}
    n, m = len(index), len(spec.branches)
    parent = list(range(n))

    def find(k: int) -> int:
        while parent[k] != k:
            k = parent[k]
        return k

    for b in spec.branches:
        parent[find(index[b.from_node])] = find(index[b.to_node])
    grounds = [index[g.at_node] for g in spec.special_markers if g.marker_type == "ground"]
    reference: Dict[int, int] = {}
    for g in grounds:
        reference.setdefault(find(g), g)
    for b in spec.branches:
        if b.component in ("battery", "cell", "ac_generator", "current_source"):
            reference.setdefault(find(index[b.from_node]), index[b.from_node])
    for k in range(n):
        reference.setdefault(find(k), k)
    rows, right = [], []
    for k in range(n):                                  # Kirchhoff's current law
        row = np.zeros(n + m, complex)
        if reference[find(k)] == k:
            row[k] = 1.0
        else:
            for j, b in enumerate(spec.branches):
                if index[b.from_node] == k:
                    row[n + j] += 1
                if index[b.to_node] == k:
                    row[n + j] -= 1
        rows.append(row)
        right.append(0.0)
    for g in grounds:
        if reference[find(g)] != g:
            row = np.zeros(n + m, complex)
            row[g] = 1.0
            rows.append(row)
            right.append(0.0)
    scale = max([abs(quantity_of(b) or 0) for b in spec.branches if b.component in RESISTIVE] or [1.0]) or 1.0
    for j, b in enumerate(spec.branches):
        row = np.zeros(n + m, complex)
        if b.component == "current_source":
            x = quantity_of(b)
            if x is None:
                raise Unsolved(f"{names[j]} has no value")
            row[n + j] = 1.0
            rows.append(row)
            right.append(x if omega is None else 0.0)
            continue
        law = _law(b, states[j], omega, names[j])
        if law is None:
            row[n + j] = 1.0
            rows.append(row)
            right.append(0.0)
            continue
        z, e = law
        row[index[b.from_node]] += 1
        row[index[b.to_node]] -= 1
        row[n + j] = -z
        rows.append(row)
        right.append(e)
    A, y = np.array(rows), np.array(right, complex)
    A = A.copy()
    A[:, n:] /= scale                                    # currents counted in volts over the largest resistance
    x, _, rank, sv = np.linalg.lstsq(A, y, rcond=1e-12)
    if np.abs(A @ x - y).max() > 1e-7 * max(1.0, np.abs(y).max()):
        raise Unsolved("short circuit: a source is closed on no resistance, or two sources disagree")
    free = np.zeros(n + m, bool)
    if rank < n + m:
        _, s_, vh = np.linalg.svd(A)
        small = np.concatenate([s_ < 1e-12 * s_[0], np.ones(vh.shape[0] - len(s_), bool)])
        free = (np.abs(vh[small]) > 1e-8).any(axis=0)
    v: List[Optional[complex]] = [None if free[k] else complex(x[k]) for k in range(n)]
    i: List[Optional[complex]] = [None if free[n + j] else complex(x[n + j]) / scale for j in range(m)]
    # a voltage can be known between two nodes whose potentials are not
    pairs: List[Optional[complex]] = []
    null = None
    if rank < n + m:
        null = vh[small]
    for b in spec.branches:
        p, q = index[b.from_node], index[b.to_node]
        known = null is None or (np.abs(null[:, p] - null[:, q]) < 1e-8).all()
        pairs.append(complex(x[p] - x[q]) if known else None)
    return i, [v, pairs]


def branch_names(spec: Any) -> List[str]:
    """A name for every branch: its label, or its kind and rank."""
    out, count = [], {}
    for b in spec.branches:
        count[b.component] = count.get(b.component, 0) + 1
        out.append(b.label or f"{b.component}_{count[b.component]}")
    return out


def _expanded(spec: Any) -> Tuple[Any, List[Tuple[int, ...]]]:
    """Each potentiometer as two resistors that meet at its wiper; and the parts of every branch."""
    if not any(b.wiper for b in spec.branches):
        return spec, [(k,) for k in range(len(spec.branches))]
    out, parts = [], []
    for b in spec.branches:
        if not b.wiper:
            parts.append((len(out),))
            out.append(b)
            continue
        total = quantity_of(b)
        parts.append((len(out), len(out) + 1))
        for a, c, share in ((b.from_node, b.wiper, b.position), (b.wiper, b.to_node, 1 - b.position)):
            piece = {"from_node": a, "to_node": c, "component": "potentiometer", "label": b.label}
            out.append(type(b)(**piece, quantity=None if total is None else share * total))
    copy = spec.model_copy()
    copy.branches = out
    return copy, parts


def solve(spec: Any) -> Dict[str, Any]:
    """The solved circuit: ``i`` and ``u`` (from - to) of every branch, ``v`` of every node, ``states``."""
    whole, parts = _expanded(spec)
    out = _solve(whole)
    if whole is not spec:
        names = branch_names(spec)
        u = [None if any(out["u"][k] is None for k in p) else sum(out["u"][k] for k in p) for p in parts]
        out.update(names=names, u=u, second=[out["i"][p[-1]] for p in parts], i=[out["i"][p[0]] for p in parts],
                   states=tuple(out["states"][p[0]] for p in parts))
    return out


def _solve(spec: Any) -> Dict[str, Any]:
    names = branch_names(spec)
    omega = 2 * math.pi * spec.config.frequency if spec.config.frequency else None
    if omega is not None and any(b.component in ("battery", "cell") for b in spec.branches):
        raise Unsolved("a DC source in an AC circuit: solve one regime at a time")
    choices = [_states(b) for b in spec.branches]
    if math.prod(len(c) for c in choices) > MAX_STATES:
        raise Unsolved("too many diodes and motors to try every state")
    reason = "no state of the diodes agrees with the laws of the circuit"
    for states in itertools.product(*choices):
        try:
            i, (v, u) = _linear(spec, names, states, omega)
        except Unsolved as exc:
            if len(choices) == sum(len(c) for c in choices):
                raise
            if "short" not in str(exc):
                raise
            continue
        if all(_agrees(b, s, a, w) for b, s, a, w in zip(spec.branches, states, i, u)):
            return {"names": names, "omega": omega, "i": i, "u": u, "v": dict(zip((n.id for n in spec.nodes), v)),
                    "states": states}
    raise Unsolved(reason)


def thevenin(spec: Any, target: Any) -> Tuple[complex, complex, Tuple[str, str]]:
    """Emf, resistance (impedance) and terminals of the source equivalent to the circuit.

    ``target`` is a pair of nodes, and everything belongs to the source; or the
    name of a component, and the source is what this component sees: the circuit
    without it.
    """
    if isinstance(target, str):
        k = load_index(spec, target)
        b = spec.branches[k]
        a, b_ = b.from_node, b.to_node
        spec = spec.model_copy(deep=True)
        del spec.branches[k]
    else:
        a, b_ = target
    base = solve(spec)
    va, vb = base["v"].get(a), base["v"].get(b_)
    if va is None or vb is None:
        raise Unsolved(f"the voltage between {a} and {b_} is not fixed by the circuit")
    probe = spec.model_copy(deep=True)
    from .schema import Branch

    # a resistor across the two nodes: its current gives the resistance behind them
    probe.branches.append(Branch(from_node=a, to_node=b_, component="resistor", quantity=1.0))
    loaded = solve(probe)
    e, u = va - vb, loaded["u"][-1]
    current = loaded["i"][-1]
    if abs(e) > 1e-12:
        return e, (e - u) / current, (a, b_)
    # no voltage by itself: push a current of one ampere instead
    probe.branches[-1] = Branch(from_node=b_, to_node=a, component="current_source", quantity=1.0)
    if base["omega"] is not None:
        raise Unsolved("no voltage between these nodes")
    pushed = solve(probe)["v"]
    return e, pushed[a] - pushed[b_], (a, b_)


def load_index(spec: Any, name: str) -> int:
    """The branch of the component called ``name``."""
    found = [k for k, b in enumerate(spec.branches) if b.label == name]
    if len(found) != 1:
        raise Unsolved(f"thevenin: {len(found) or 'no'} component{'s' if len(found) > 1 else ''} called '{name}'")
    return found[0]


def across(spec: Any, a: str, b: str) -> List[int]:
    """The components joined to both nodes, directly or by wires."""
    parent = {n.id: n.id for n in spec.nodes}

    def find(x: str) -> str:
        while parent[x] != x:
            x = parent[x]
        return x

    for branch in spec.branches:
        if branch.component in SHORTS:
            parent[find(branch.from_node)] = find(branch.to_node)
    ends = {find(a), find(b)}
    return [k for k, branch in enumerate(spec.branches)
            if branch.component not in SHORTS | OPENS and {find(branch.from_node), find(branch.to_node)} == ends]


# -- what the figure and the facts say ----------------------------------------------------

SOURCES = {"battery", "cell", "ac_generator", "square_generator", "current_source"}


def _power(b: Any, i: complex, u: complex) -> complex:
    """Complex power received by a branch."""
    return u * i.conjugate()


def facts(spec: Any) -> Dict[str, Any]:
    """The solution as facts, or why there is none. Empty when the circuit has no value at all."""
    from .._physics import sig

    if all(quantity_of(b) is None for b in spec.branches):
        return {}
    try:
        out = solve(spec)
        extra = thevenin(spec, spec.config.thevenin) if spec.config.thevenin else None
    except Unsolved as exc:
        return {"not_solved": str(exc)}
    ac = out["omega"] is not None

    most = {"i": max([abs(x) for x in out["i"] if x is not None] or [0]),
            "u": max([abs(x) for x in out["u"] if x is not None] or [0])}

    def show(x: complex, kind: str = "u") -> float:
        """A value, zero when it is only the rounding of the solution."""
        return sig(abs(x) if ac else x.real + 0.0) if abs(x) > max(1e-9 * most.get(kind, 0), 1e-14) else 0.0

    noise = 1e-9 * most["i"] * most["u"] + 1e-18

    rows = []
    received = supplied = 0.0
    for k, (b, name, i, u, state) in enumerate(zip(spec.branches, out["names"], out["i"], out["u"], out["states"])):
        if b.component == "wire":
            continue
        row: Dict[str, Any] = {"branch": name, "from": b.from_node, "to": b.to_node, "component": b.component}
        if i is not None:
            row["current_A"] = show(i, "i")
            if ac and abs(i) > 1e-14:
                row["current_phase_deg"] = sig(math.degrees(cmath.phase(i)))
        if b.wiper and out.get("second") and out["second"][k] is not None:
            row["current_after_the_wiper_A"] = show(out["second"][k], "i")
        if u is not None:
            row["voltage_V"] = show(u)
            if ac and abs(u) > 1e-14:
                row["voltage_phase_deg"] = sig(math.degrees(cmath.phase(u)))
        if i is not None and u is not None and not b.wiper:
            p = _power(b, i, u).real
            if b.component in SOURCES:
                row["power_supplied_W"] = sig(-p) if abs(p) > noise else 0.0
                supplied -= p
            elif abs(p) > noise:
                row["power_received_W"] = sig(p)
                received += p
        if not ac and u is not None:
            c = quantity_of(b)
            if b.component in ("capacitor", "polarized_capacitor") and c:
                row.update(charge_C=sig(c * abs(u)), energy_J=sig(0.5 * c * abs(u) ** 2))
            if b.component == "inductor" and c and i is not None:
                row["energy_J"] = sig(0.5 * c * abs(i) ** 2)
        if b.component in ("diode", "led", "zener"):
            row["state"] = {0: "blocked", 1: "conducting", -1: "regulating"}[state]
        if b.component == "motor" and quantity_of(b) and i is not None and state == 0:
            row["state"] = "stopped"
        rows.append(row)
    result: Dict[str, Any] = {"regime": "sinusoidal, RMS values" if ac else "direct current, steady state",
                              "branches": rows,
                              "potentials_V": {n: show(v) for n, v in out["v"].items() if v is not None},
                              "power_supplied_W": sig(supplied)}
    if ac:
        result["frequency_Hz"] = spec.config.frequency
    live = [k for k, b in enumerate(spec.branches) if b.component in SOURCES]
    if len(live) == 1 and spec.branches[live[0]].component != "current_source":
        i, u, b = out["i"][live[0]], out["u"][live[0]], spec.branches[live[0]]
        if i is not None and u is not None and abs(i) > 1e-14:
            z = u / i * (-1)
            if ac:
                s = -_power(b, i, u)
                result.update(impedance_ohm=sig(abs(z)), phase_of_voltage_over_current_deg=sig(math.degrees(cmath.phase(z))),
                              apparent_power_VA=sig(abs(s)), reactive_power_var=sig(s.imag), power_factor=sig(math.cos(cmath.phase(z))))
            elif not any(b.component in ("diode", "led", "zener", "motor") for b in spec.branches):
                result["equivalent_resistance_ohm"] = sig(z.real)
    if extra is not None:
        e, z, ends = extra
        row = {"between": list(ends), "emf_V": show(e), "resistance_ohm" if not ac else "impedance_ohm": show(z, "")}
        if isinstance(spec.config.thevenin, str):
            row["seen_by"] = spec.config.thevenin
        else:
            inside = [out["names"][k] for k in across(spec, *ends)]
            if inside:
                row["includes"] = inside
                row["note"] = (f"{', '.join(inside)} between the terminals is part of this source: to leave a load out, "
                               "give its name instead of the two nodes")
        if abs(z) > 1e-12 and abs(e) > 1e-12:
            row["short_circuit_current_A"] = show(e / z, "")
        result["thevenin"] = row
    return {"solution": result}


def presented(spec: Any) -> Any:
    """The specification as drawn: every value the solution uses, and the computed values when asked.

    A reader must find the results again from the figure alone, so nothing that
    enters the computation is left out of it: internal resistances and phases
    are written after the value of their component, the frequency and the place
    of a sliding contact on a line under the diagram, in an exercise as in its
    solution.
    """
    from .._physics import canonical, quantity

    config = spec.config
    if config.title:
        from ...render.escape import safe_mixed

        xs, high = [n.coords[0] for n in spec.nodes], max(n.coords[1] for n in spec.nodes)
        at = {n.id: n.coords for n in spec.nodes}
        busy = any(b.component != "wire" and min(at[b.from_node][1], at[b.to_node][1]) > high - 0.1 for b in spec.branches) \
            or any(at[g.at_node][1] > high - 0.1 for g in spec.special_markers) \
            or any(at[n.node_id][1] > high - 0.1 for n in spec.node_labels)
        title = ((min(xs) + max(xs)) / 2, high + (1.05 if busy else 0.35), rf"\textbf{{{safe_mixed(config.title, 120)}}}")
        spec = spec.model_copy()
        object.__setattr__(spec, "title_text", title)
    hidden = {canonical(name) for name in config.unknown}
    if not hidden and not config.results and config.frequency is None and all(
            b.quantity is None and not b.internal_resistance and not b.phase and not b.wiper for b in spec.branches):
        return spec

    def write(x: float, unit: str) -> str:
        return quantity(x, {"ohm": "\\Omega"}.get(unit, unit), max(config.digits, _digits(x)), config.decimal_comma)

    def computed(x: float, unit: str) -> str:
        return quantity(x, {"ohm": "\\Omega"}.get(unit, unit), config.digits, config.decimal_comma)

    given, titled = spec, getattr(spec, "title_text", None)
    spec = spec.model_copy(deep=True)
    if titled:
        object.__setattr__(spec, "title_text", titled)
    data: List[Tuple[str, str]] = []
    taken = _resistance_names(spec)
    if config.frequency is not None:
        data.append(("f", write(config.frequency, "Hz")))
    for k, b in enumerate(spec.branches):
        if b.label and canonical(b.label) in hidden:
            b.value = "\\,?"
        elif b.quantity is not None and b.component in UNITS:
            value = write(b.quantity, UNITS[b.component])
            if not b.value and b.component in ("diode", "led"):              # D (1.8 V): a threshold, not a value of D
                b.label = f"{b.label}\\;({value})" if b.label else value
            elif not b.value:
                b.value = value
            elif parse_value(b.value, b.component) != b.quantity:      # a text of the user's own: the number goes below
                data.append((b.label or b.component, value))
        if b.wiper and quantity_of(given.branches[k]) is not None and "?" not in str(b.value):
            data.append((b.label or "P", _portions(given, given.branches[k], write)))
        if b.internal_resistance:
            secret = canonical(taken[k]) in hidden
            more = f"{taken[k]} = {chr(92) + ',?' if secret else write(b.internal_resistance, 'ohm')}"
            if b.value or b.component not in ("diode", "led"):
                b.value = _joined(b.value, more)
            else:
                b.label = _joined(b.label, more)
        if b.phase and b.component == "ac_generator":
            b.value = _joined(b.value, f"\\varphi = {write(b.phase, 'deg')}")
    texts: List[Tuple[str, str]] = []
    if config.results:
        _computed(given, spec, texts, computed)
    object.__setattr__(spec, "results_texts", _lines(spec, data, texts))
    return spec


def _digits(x: float) -> int:
    """Significant digits a given value needs: a datum is written as it was given, never rounded away."""
    return min(len(f"{abs(x):.6g}".split("e")[0].replace(".", "").strip("0")) or 1, 6)


def _joined(value: Optional[str], more: str) -> str:
    return f"{value},\\;{more}" if value else more


def _resistance_names(spec: Any) -> Dict[int, str]:
    """The name of each internal resistance: r, r_1 for E_1, or r_E and r_L when two would share a name."""
    names = {}
    for k, b in enumerate(spec.branches):
        if b.internal_resistance:
            index = re.search(r"_(\{[^{}]*\}|\w)$", b.label or "")
            names[k] = f"r_{index.group(1)}" if index else "r"
    shared = {n for n in names.values() if list(names.values()).count(n) > 1}
    for k, n in names.items():
        if n in shared:
            label = spec.branches[k].label
            names[k] = f"r_{{{label}}}" if label and re.fullmatch(r"\w+", label) else f"r_{{{k + 1}}}"
    return names


def _portions(spec: Any, b: Any, write: Any) -> str:
    """The two parts of a potentiometer, from the top or from the left, on each side of the contact."""
    at = {n.id: n.coords for n in spec.nodes}
    (ax, ay), (bx, by) = at[b.from_node], at[b.to_node]
    x = quantity_of(b)
    parts = [x * b.position, x * (1 - b.position)]
    if (by - ay > 1e-9) or (abs(by - ay) <= 1e-9 and bx < ax):
        parts.reverse()
    return " + ".join(write(p, "ohm") for p in parts)


def _computed(given: Any, spec: Any, texts: List[Tuple[str, str]], write: Any) -> None:
    """The values of the named currents and voltages, the readings of the meters, the equivalent source."""
    from .tool import RECEIVERS

    config = spec.config
    try:
        out = solve(given)
    except Unsolved:
        return

    def size(x: complex) -> float:
        x = abs(x) if out["omega"] is not None else x.real
        return 0.0 if abs(x) < 1e-12 else x

    for b, i, u in zip(spec.branches, out["i"], out["u"]):
        if b.current and i is not None:
            way = 1 if b.current.direction == "forward" else -1
            texts.append((b.current.label, write(size(way * i), "A")))
        if b.voltage and u is not None:
            way = 1 if (b.voltage.direction == "forward") == (b.component in RECEIVERS) else -1
            texts.append((b.voltage.label, write(size(way * u), "V")))
        if not b.value:
            if b.component in ("ammeter", "galvanometer") and i is not None and not b.current:
                b.value = write(abs(size(i)), "A")
            elif b.component == "voltmeter" and u is not None and not b.voltage:
                b.value = write(abs(size(u)), "V")
    if config.thevenin:
        try:
            emf, inside, _ = thevenin(given, config.thevenin)
        except Unsolved:
            return
        texts += [("E_{Th}", write(size(emf), "V")),
                  ("Z_{Th}" if out["omega"] is not None else "R_{Th}", write(size(inside), "ohm"))]


def _lines(spec: Any, *groups: List[Tuple[str, str]]) -> List[Tuple[float, float, str]]:
    """The data, then the computed values under the diagram: (x, y, text) of each line."""
    from ...render.escape import safe_math
    from .._physics import label_size

    lists = [list(dict.fromkeys(f"${safe_math(name)} = {value}$" for name, value in texts if safe_math(name)))
             for texts in groups]
    if not any(lists):
        return []
    xs, ys = [n.coords[0] for n in spec.nodes], [n.coords[1] for n in spec.nodes]
    low = min(ys)
    at = {n.id: n.coords for n in spec.nodes}
    busy = any(b.component != "wire" and max(at[b.from_node][1], at[b.to_node][1]) < low + 1.0 for b in spec.branches) \
        or any(g.marker_type == "ground" and at[g.at_node][1] < low + 0.5 for g in spec.special_markers)
    y = low - (1.35 if busy else 0.6)
    width, rows = max(max(xs) - min(xs), 5.0), []
    for items in lists:
        for n, item in enumerate(items):
            if not n or sum(label_size(t, "\\normalsize")[0] + 0.7 for t in rows[-1] + [item]) > width:
                rows.append([])
            rows[-1].append(item)
    return [((max(xs) + min(xs)) / 2, y - 0.6 * k, "\\quad ".join(row)) for k, row in enumerate(rows)]
