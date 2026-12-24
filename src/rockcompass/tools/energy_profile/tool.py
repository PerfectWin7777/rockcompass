"""The ``energy_profile`` tool: reaction profiles with their barriers, enthalpy cycles."""

import math
import re
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from ...drafting.drawing import Box
from ...drafting.scales import physical
from ...errors import SpecError
from ...registry import register
from ...style import part, wanted
from .._base import BaseTool
from .._chem import LabSketch, chem, graduations, renamed, second_curve
from .._physics import TIP, label_size, sig
from . import schema as s

Point = Tuple[float, float]
KJ = r"\mathrm{kJ/mol}"
WORDS = {"reaction coordinate": "coordonnée de réaction", "energy": "énergie", "enthalpy": "enthalpie",
         "Gibbs energy": "enthalpie libre", "potential energy": "énergie potentielle", "reactants": "réactifs",
         "products": "produits", "transition state": "état de transition", "with a catalyst": "avec catalyseur",
         "without a catalyst": "sans catalyseur", "intermediate": "intermédiaire"}


def formula_text(text: str) -> str:
    """``2 HI + 1/2 Cl2(g)`` with its formulas set as formulas; other words as text; ``$...$`` as math."""
    if "$" in text:
        from ...render.escape import safe_mixed

        return safe_mixed(text)
    out = []
    for part in re.split(r"\s+\+\s+", text.strip()):
        m = re.match(r"^(\d+/\d+|\d+(?:\.\d+)?)?\s*(.+)$", part)
        coefficient, body = m.groups() if m else (None, part)
        front = ""
        if coefficient:
            a, _, b = coefficient.partition("/")
            front = rf"\frac{{{a}}}{{{b}}}\," if b else a + r"\,"
        out.append(front + chem(body))
    return "$" + " + ".join(out) + "$"


class Barrier:
    """A path: levels and the barriers between them, in kJ/mol above the reactants."""

    def __init__(self, levels: List[float], tops: List[float], names: List[Optional[str]], states: List[Optional[str]]) -> None:
        self.levels, self.tops, self.names, self.states = levels, tops, names, states


def written(sk: LabSketch, symbol: str, x: Optional[float], unit: str, given: bool = True) -> str:
    """An energy with four digits at least, so that the values printed add up; an exercise keeps what it does not give."""
    if sk.spec.statement and not given and not sk.spec.asks(symbol):
        return ""
    return sk.put(symbol, x, unit, max(4, sk.spec.digits))


def resolve(sc: s.ProfileScene, blank: bool) -> Dict[str, Any]:
    """The missing energies, and the paths."""
    ea, back, dh = sc.activation_energy, sc.reverse_activation_energy, sc.enthalpy
    computed: Dict[str, float] = {}
    guessed = []                                             # heights chosen for the drawing: never written as values
    if ea is not None and back is not None:
        if dh is None:
            dh = computed["enthalpy"] = ea - back
        elif abs(ea - back - dh) > 0.01 * max(abs(ea), abs(back)):
            raise SpecError(f"The data disagree: Ea - Ea' = {ea - back:g} kJ/mol, but the enthalpy given is {dh:g} kJ/mol")
    elif ea is None and back is not None and dh is not None:
        ea = computed["activation_energy"] = back + dh
        if ea <= 0:
            raise SpecError("these values give an activation energy below zero")
    if dh is None:
        if not blank and sc.exothermic is None:
            raise SpecError("Missing data: the 'enthalpy' of the reaction, in kJ/mol. For a drawing without values, set "
                            "'qualitative' to true and 'exothermic' to true or false.")
        dh = -45.0 if sc.exothermic is not False else 45.0
        guessed.append("enthalpy")
    if sc.steps:
        main = _path(sc.steps, dh, blank)
        if ea is None:
            ea = main.tops[0]
    else:
        if ea is None:
            if not blank and sc.exothermic is None:
                raise SpecError("Missing data: the 'activation_energy', in kJ/mol, or 'steps'")
            ea = max(dh, 0.0) + 60.0
            guessed.append("activation_energy")
        if ea <= dh:
            raise SpecError(f"the activation energy ({ea:g} kJ/mol) must exceed the enthalpy of an endothermic reaction ({dh:g})")
        main = Barrier([0.0, dh], [ea], [None, None], [None])
    fast = None
    if sc.catalysed:
        if sc.catalysed.steps:
            fast = _path(sc.catalysed.steps, dh, blank, 0.6)
        else:
            low = sc.catalysed.activation_energy or max(dh, 0.0) + 0.5 * (ea - max(dh, 0.0))
            if not sc.catalysed.activation_energy:
                guessed.append("catalysed")
            if low >= max(main.tops):
                raise SpecError("a catalyst lowers the activation energy: the catalysed barrier must be below the other")
            if low <= dh:
                raise SpecError("the catalysed barrier must stay above the products")
            fast = Barrier([0.0, dh], [low], [None, None], [None])
    return {"ea": ea, "dh": dh, "main": main, "fast": fast, "computed": computed, "guessed": guessed}


def _path(steps: List[s.Step], dh: float, blank: bool = False, size: float = 1.0) -> Barrier:
    levels, tops, names, states = [0.0], [], [None], []
    for k, step in enumerate(steps):
        last = k == len(steps) - 1
        here = levels[-1]
        top = step.transition if step.transition is not None else None if step.activation_energy is None else here + step.activation_energy
        after = dh if last else step.energy
        if after is None and blank:                            # a drawing without values: an intermediate above both ends
            after = max(0.0, dh) + 25.0 * size
        if top is None and blank:
            top = max(here, after) + (45.0 if k == 0 else 25.0) * size
        if top is None:
            raise SpecError(f"step {k + 1} needs its 'activation_energy' or its 'transition' energy")
        if after is None:
            raise SpecError(f"step {k + 1} needs the 'energy' of the intermediate it leads to")
        if top <= max(here, after):
            raise SpecError(f"step {k + 1}: its transition state ({top:g} kJ/mol) must lie above the levels it joins")
        tops.append(top)
        levels.append(after)
        names.append(step.label if not last else None)
        states.append(step.state)
    return Barrier(levels, tops, names, states)


def profile_facts(spec: s.EnergyProfileSpec) -> Dict[str, Any]:
    sc = spec.scene
    o = resolve(sc, spec.qualitative)
    valued = sc.enthalpy is not None or o["computed"]
    out: Dict[str, Any] = {"reaction": "exothermic" if o["dh"] < 0 else "endothermic" if o["dh"] > 0 else "athermal"}
    if spec.qualitative and not valued:
        return out
    main: Barrier = o["main"]
    no_dh, no_ea = "enthalpy" in o["guessed"], "activation_energy" in o["guessed"]
    if not no_dh:
        out["enthalpy_kJ_per_mol"] = sig(o["dh"])
    if not no_ea:
        out["activation_energy_kJ_per_mol"] = sig(max(main.tops) if len(main.tops) > 1 else o["ea"])
    if not no_dh and not no_ea:
        out["reverse_activation_energy_kJ_per_mol"] = sig(max(main.tops) - o["dh"])
    if o["guessed"]:
        out["drawn_without_value"] = list(o["guessed"])
    if o["computed"]:
        out["computed"] = {k: sig(v) for k, v in o["computed"].items()}
    if len(main.tops) > 1:
        barriers = [t - l for t, l in zip(main.tops, main.levels)]
        out["barriers_kJ_per_mol"] = [sig(b) for b in barriers]
        out["highest_transition_state"] = 1 + int(np.argmax(main.tops))
    if o["fast"] and "catalysed" not in o["guessed"]:
        out["catalysed_activation_energy_kJ_per_mol"] = sig(max(o["fast"].tops))
    return out


def draw_profile(spec: s.EnergyProfileSpec) -> LabSketch:
    sc: s.ProfileScene = spec.scene
    sk = LabSketch(spec, WORDS)
    o = resolve(sc, spec.qualitative)
    main, fast, st, show = o["main"], o["fast"], spec.statement, sc.show
    graded = sc.y_step is not None and not spec.qualitative
    w = spec.width - 1.6 - (physical(0.9) if graded else 0.0)
    h = min(0.62 * w, 8.0)
    everything = main.levels + main.tops + (fast.levels + fast.tops if fast else [])
    low, high = min(everything), max(everything)
    base, top = 0.16 * h, 0.86 * h

    def y(v: float) -> float:
        return base + (v - low) / max(high - low, 1e-9) * (top - base)

    axis = {"energy": "energy", "enthalpy": "enthalpy", "gibbs": "Gibbs energy", "potential": "potential energy"}[sc.quantity]
    with part("axes", "energy_axis"):
        sk.arrow((0, 0), (0, h), "semithick", TIP)
    with part("axes", "reaction_axis"):
        sk.arrow((0, 0), (w, 0), "semithick", TIP)
    with part("axis_names", "y_axis_name"):
        sk.write((0.12, h - 0.02), sk.t(axis) + (f" (${KJ}$)" if graded else ""), "west")
    if graded:
        if o["guessed"]:
            raise SpecError("y_step: values on the axis need the energies themselves; not given: " + ", ".join(o["guessed"]))
        unit = max(high - low, 1e-9) / (top - base)              # kJ/mol for a centimetre of paper
        first, last = (sc.reactants_energy + low + (at - base) * unit for at in (0.0, h - 0.45))
        skip = math.ceil(1.1 * label_size("$0$", "\\footnotesize")[1] * unit / sc.y_step)      # close graduations: not all of them written
        for v in graduations(first, last, sc.y_step, "y_step"):
            at = y(v - sc.reactants_energy)
            with part("ticks"):
                sk.segment((-0.06, at), (0.06, at), "thin", register=False)
            if round(v / sc.y_step) % skip:
                continue
            with part("ticks", "tick_labels"):
                sk.put_text((-physical(0.1), at), f"${sk.n(v)}$", "east", "\\footnotesize")
    with part("axis_names", "x_axis_name"):
        sk.write((w, -0.12), sk.t("reaction coordinate"), "north east")
    flat = 0.17 * w                              # the levels of the reactants and of the products

    def curve(b: Barrier, style: str) -> Dict[str, List[float]]:
        n = len(b.tops)
        x0, x1 = flat, w - flat - 0.25
        xs_top = [x0 + (x1 - x0) * (2 * k + 1) / (2 * n) for k in range(n)]
        xs_level = [x0 + (x1 - x0) * k / n for k in range(n + 1)]
        pts: List[Point] = [(0.1, y(b.levels[0]))]
        nodes = []
        for k in range(n):
            nodes += [(xs_level[k], y(b.levels[k])), (xs_top[k], y(b.tops[k]))]
        nodes.append((xs_level[n], y(b.levels[n])))
        for (xa, ya), (xb, yb) in zip(nodes, nodes[1:]):
            for t in np.linspace(0, 1, 60):
                pts.append((float(xa + (xb - xa) * t), float(ya + (yb - ya) * (1 - math.cos(math.pi * t)) / 2)))
        pts.append((w - 0.25, y(b.levels[-1])))
        sk.line(pts, style)
        if not (fast and wanted("legend", True)):                         # the key bears the names
            sk.named_curve(pts[70:-15], style.split(",")[0])
        return {"tops": xs_top, "levels": xs_level}

    if fast:
        dashed = "black, thick, dashed" if sk.mono else f"{sk.color('second')}, thick, dashed"
        with part(*second_curve("catalysed_curve")):
            f_at = curve(fast, dashed)
    with part("curves", "curve"):
        at = curve(main, f"{sk.color('path')}, very thick")
    gap = physical(0.1)
    # names of the levels, under them
    left = formula_text(sc.reactants) if sc.reactants else sk.t("reactants")
    right = formula_text(sc.products) if sc.products else sk.t("products")
    enthalpy = not (st and spec.qualitative) and abs(o["dh"]) > 1e-9 and wanted("enthalpy_arrow", show.enthalpy, "arrows")
    with part("level_names", "reactants"):
        sk.write((0.12 + flat / 2, y(0.0) - gap), left, "north") if label_size(left)[0] < flat + 0.4 else \
            sk.write((0.15, y(0.0) - gap), left, "north west")
    up = o["dh"] > 0 and enthalpy and not st                  # the arrow of the enthalpy comes from below
    with part("level_names", "products"):
        if label_size(right)[0] < flat + 0.4:
            sk.write((w - 0.25 - flat / 2, y(o["dh"]) + (gap if up else -gap)), right, "south" if up else "north")
        else:
            sk.write((w - 0.2, y(o["dh"]) + (gap if up else -gap)), right, "south east" if up else "north east")
    for k, name in enumerate(main.names):
        if name:
            with part("level_names", "intermediates", f"intermediate_{k}"):
                sk.place_text([((at["levels"][k], y(main.levels[k]) - gap), "north")], formula_text(name), "\\small")
    states = wanted("transition_state_names", show.transition_state, "labels")
    if states:
        for k, x in enumerate(at["tops"]):
            text = formula_text(main.states[k]) if main.states[k] else (sk.t("transition state") if len(at["tops"]) == 1 and not st else "")
            if text:
                with part("labels", "transition_state_names", f"transition_state_{k + 1}"):
                    sk.write((x, y(main.tops[k]) + gap), text, "south")
    if fast and states:
        for k, x in enumerate(f_at["tops"]):
            if fast.states[k]:
                with part("labels", "transition_state_names", "catalysed_state_names"):
                    sk.place_text([((x, y(fast.tops[k]) - gap), "north"), ((x, y(fast.tops[k]) + gap), "south")], formula_text(fast.states[k]),
                                  "\\small", options=sk._text_color("second"))
    if fast:
        n0 = sk.t(sc.catalysed.label) if sc.catalysed.label else sk.t("with a catalyst")
        items = [(f"{sk.color('path')}, very thick", sk.t("without a catalyst"), "curves", "curve"), (dashed, n0, *second_curve("catalysed_curve"))]
        above = h + 0.1
        peak = [label_size(t)[0] / 2 for t in [formula_text(main.states[0]) if main.states[0] else sk.t("transition state")]]
        if states and w - max(label_size(q[1])[0] for q in items) - 1.0 < at["tops"][-1] + peak[0]:
            above = max(above, y(max(main.tops)) + physical(0.6) + sum(label_size(q[1])[1] + 0.08 for q in items))      # above the name of the summit
        sk.legend(items, (w, above), Box(0, 0, w, h))
    if st and spec.qualitative:
        return sk
    help_ = f"{sk.color('help')}, thin, dashed"
    arrow = "Stealth[length=1.9mm,width=1.3mm]"

    def measure(x: float, a: float, b: float, text: str, side: str, role: str, name: str, *own: str) -> None:
        with part("arrows", f"{name}_arrow", *own):
            raise_to(x, a, b, text, side, role, name)

    def raise_to(x: float, a: float, b: float, text: str, side: str, role: str, name: str) -> None:
        """The arrow of an energy, from a level to another, and its value."""
        if not text:
            return
        sk.raw(rf"\draw[{sk.color(role)}, semithick, -{{{arrow}}}] ({x:.3f},{a:.3f}) -- ({x:.3f},{b:.3f});")
        sk._register([(x, a), (x, b)])
        m = (a + b) / 2
        found = [((x - gap, m), "east"), ((x + gap, m), "west")]
        for f in (0.35, 0.24, 0.14, 0.75):
            q = a + f * (b - a)
            found += [((x - gap, q), "east"), ((x + gap, q), "west")]
        found += [((x, max(a, b) + physical(0.55)), "south"), ((x, min(a, b) - gap), "north")]
        if abs(b - a) < physical(0.5) and role == "black":      # too low for a text: beside the arrow, clear of its lower line
            found = [((x + 0.32, min(a, b) - gap), "north west"), ((x, min(a, b) - gap), "north"), ((w - 0.12, m), "west"), *found]
            side = "left"
        elif abs(b - a) < physical(0.5):                        # or over the upper line
            found = [((x - 0.12, max(a, b) + gap), "south west"), ((x, max(a, b) + gap), "south"), *found]
            side = "left"
        if x < 1.0 and role == "force":                         # beside the axis: over the dashed line rather than across the axis
            found = [found[0], found[1], ((0.12, max(a, b) + gap), "south west"), *found[2:]]
        with part("labels", f"{name}_label"):
            sk.place_text(found if side == "left" else [found[1], found[0], *found[2:]], text, "\\small", options=sk._text_color(role))

    def help_line(p: Point, q: Point) -> None:
        with part("guides"):
            sk.segment(p, q, help_, register=False)

    valued = not spec.qualitative
    known_dh, known_ea, known_cat = (valued and k not in o["guessed"] for k in ("enthalpy", "activation_energy", "catalysed"))
    single = len(main.tops) == 1
    x_top = at["tops"][0]
    activation = wanted("activation_arrow", show.activation_energy, "arrows")
    if activation:
        for k, x in enumerate(at["tops"]):
            here, up = main.levels[k], main.tops[k]
            symbol = "E_a" if single else f"E_{{a{k + 1}}}"
            text = written(sk, symbol, up - here if known_ea else None, KJ, sc.activation_energy is not None if single else True)
            if not text:
                continue
            if single and (fast or y(up) - y(here) < 2.0):       # a low hill: the arrow stands on its left
                help_line((0.3, y(up)), (x, y(up)))
                measure(0.45, y(here), y(up), text, "right", "force", "activation")
                continue
            help_line((at["levels"][k] - (0 if k else 0.2), y(here)), (x, y(here)))
            measure(x, y(here), y(up), text, "left" if single else "right", "force", "activation", *([] if single else [f"step_{k + 1}"]))
    if fast and activation:
        n = len(fast.tops)
        for k, x in enumerate(f_at["tops"]):
            here, up = fast.levels[k], fast.tops[k]
            symbol = r"E_{a,\mathrm{cat}}" if n == 1 else rf"E'_{{a{k + 1}}}"
            if n == 1 and single:
                xs = x + 0.29 * w
                help_line((x_top, y(here)), (xs + 0.15, y(here)))
                help_line((x, y(up)), (xs + 0.15, y(up)))
                measure(xs, y(here), y(up), written(sk, symbol, up - here if known_cat else None, KJ), "right", "second", "catalysed")
            else:
                measure(x, y(here), y(up), written(sk, symbol, up - here if known_cat else None, KJ), "right", "second", "catalysed")
    x_dh = w - 0.62 * flat - 0.25
    if single and wanted("reverse_arrow", show.reverse, "arrows"):
        if enthalpy:                # its value stays clear of the arrow of the enthalpy, drawn after it
            sk._register([(x_dh, y(0.0)), (x_dh, y(o["dh"]))])
        x = x_top + (0.25 if not fast else 0.22) * w
        help_line((x_top, y(main.tops[0])), (x + 0.15, y(main.tops[0])))
        help_line((x - 0.1, y(o["dh"])), (w - flat - 0.2, y(o["dh"])))
        measure(x, y(o["dh"]), y(main.tops[0]), written(sk, "E'_a", main.tops[0] - o["dh"] if known_dh and known_ea else None, KJ, sc.reverse_activation_energy is not None), "right", "third", "reverse")
    if enthalpy:
        x = x_dh
        help_line((flat * 0.9 if o["dh"] > 0 or not single else x_top, y(0.0)), (x + 0.2, y(0.0)))
        name = {"energy": r"\Delta_r H", "enthalpy": r"\Delta_r H", "gibbs": r"\Delta_r G", "potential": r"\Delta E"}[sc.quantity]
        measure(x, y(0.0), y(o["dh"]), written(sk, name, o["dh"] if known_dh else None, KJ, sc.enthalpy is not None), "right", "black", "enthalpy")
    if o["computed"]:
        if "enthalpy" in o["computed"]:
            sk.answer(r"\Delta_r H", o["dh"], KJ, 4)
        else:
            sk.answer("E_a", o["ea"], KJ, 4)
    return sk


# -- cycles ---------------------------------------------------------------------------------

def close(sc: s.CycleScene) -> Dict[str, Any]:
    """The missing enthalpy, or a check that the two ways agree."""
    values = [leg.enthalpy for leg in sc.path]
    total = sc.direct.enthalpy
    computed: Optional[Any] = None
    if total is None:
        total = float(sum(values))                             # type: ignore[arg-type]
        computed = "direct"
    elif None in values:
        k = values.index(None)
        values[k] = total - sum(v for v in values if v is not None)
        computed = k
    elif abs(sum(values) - total) > max(0.005 * max(abs(v) for v in values), 0.5):   # type: ignore[arg-type,type-var]
        raise SpecError(f"The two ways disagree: the steps add up to {sum(values):g}, the direct enthalpy is {total:g}. "   # type: ignore[arg-type]
                        "Remove the one to be found.")
    return {"values": [float(v) for v in values], "total": float(total), "computed": computed}     # type: ignore[arg-type]


def cycle_facts(spec: s.EnergyProfileSpec) -> Dict[str, Any]:
    sc = spec.scene
    o = close(sc)
    out: Dict[str, Any] = {"unit": sc.unit, "steps": [{**({"label": leg.label} if leg.label else {}), "enthalpy": sig(v)}
                                                      for leg, v in zip(sc.path, o["values"])], "direct": sig(o["total"])}
    if o["computed"] is not None:
        out["computed"] = {"direct" if o["computed"] == "direct" else f"step {o['computed'] + 1}":
                           sig(o["total"] if o["computed"] == "direct" else o["values"][o["computed"]])}
    return out


def draw_cycle(spec: s.EnergyProfileSpec) -> LabSketch:
    """Levels joined by arrows: the long way on the left, then down to the last level; the short way on the right."""
    sc: s.CycleScene = spec.scene
    sk = LabSketch(spec, WORDS)
    o = close(sc)
    st = spec.statement
    unit = rf"\mathrm{{{sc.unit}}}"
    level = np.concatenate([[0.0], np.cumsum(o["values"])])
    n = len(o["values"])
    texts = [formula_text(sc.start)] + [formula_text(leg.to) if leg.to else "" for leg in sc.path[:-1]]
    last = sc.end or sc.path[-1].to or ""
    texts.append(formula_text(last) if last else "")
    # heights: in proportion, but with room for the texts between two neighbouring levels
    order = np.argsort(level, kind="stable")
    room = physical(0.95)
    h = max(7.0, room * (n + 1) * 1.15)
    if sc.to_scale:
        ys = (level - level.min()) / max(level.max() - level.min(), 1e-9) * h
    else:
        ys = np.empty(n + 1)
        ys[order] = np.arange(n + 1) * h / n
    for a, b in zip(order, order[1:]):
        if abs(level[a] - level[b]) > 1e-9 and ys[b] - ys[a] < room:
            shift = room - (ys[b] - ys[a])
            for c in order[list(order).index(b):]:
                ys[c] += shift
    w = spec.width
    peak = int(np.argmax(level))
    # columns: up the left side, down the right one
    x_mid = 0.5 * w
    x_left, x_right = 0.02 * w, 0.98 * w
    spans = []
    for k in range(n + 1):
        if k == peak and 0 < peak < n:
            spans.append((x_left, x_right))
        elif k < peak or peak == 0 and k == 0:
            spans.append((x_left, x_mid - 0.15))
        else:
            spans.append((x_mid + 0.15, x_right))
    monotone = peak in (0, n)
    if monotone:                                      # a cycle that only climbs or only falls: levels across the figure
        spans = [(x_left, 0.72 * w)] * (n + 1)
    spans[0] = (x_left, x_right) if monotone else spans[0]
    spans[n] = (x_left, x_right) if monotone else (x_mid + 0.15, x_right)
    for k, (a, b) in enumerate(spans):
        with part("levels", f"level_{k + 1}"):
            sk.stroke((a, ys[k]), (b, ys[k]), "black", "very thick")
        if texts[k]:
            wide = label_size(texts[k])[0]
            c = a + 0.1 if k != peak or monotone else (a + b) / 2 - wide / 2
            if not monotone and k > peak:
                c = b - 0.1 - wide
            with part("level_names", f"level_{k + 1}_name"):
                sk.write((c, ys[k] + physical(0.08)), renamed(texts[k], f"level_{k + 1}"), "south west")
    arrow = "Stealth[length=2.2mm,width=1.5mm]"
    computed = o["computed"]

    def leg_text(leg: s.Leg, value: float, hidden: bool, index: int) -> str:
        symbol = sk.name(leg.symbol.replace("$", "")).strip("$") if leg.symbol else (r"\Delta_r H" if index < 0 else rf"\Delta H_{{{index + 1}}}")
        asked = hidden and st or spec.asks(leg.symbol or symbol)
        value_text = f"${symbol} = \\,?$" if asked and not spec.qualitative else written(sk, symbol, value, unit)
        return value_text

    def arrow_between(x: float, a: float, b: float, leg: s.Leg, value: float, hidden: bool, index: int, side: str) -> None:
        with part("arrows", "rising_arrows" if value > 0 else "falling_arrows", f"step_{index + 1}" if index >= 0 else "direct_arrow"):
            draw_leg(x, a, b, leg, value, hidden, index, side)

    def draw_leg(x: float, a: float, b: float, leg: s.Leg, value: float, hidden: bool, index: int, side: str) -> None:
        role = "path" if value > 0 else "second"
        sk.raw(rf"\draw[{sk.color(role)}, very thick, -{{{arrow}}}] ({x:.3f},{a:.3f}) -- ({x:.3f},{b:.3f});")
        sk._register([(x, a), (x, b)])
        lines = ([sk.t(leg.label)] if leg.label else []) + [leg_text(leg, value, hidden, index)]
        sizes = [label_size(t)[1] + physical(0.06) for t in lines]
        m = (a + b) / 2
        y = m + sum(sizes) / 2
        # the level names sit just above their lines: keep the texts in the free middle
        g = physical(0.12)
        for t, height in zip(lines, sizes):
            yy = y - height / 2
            with part("labels", "step_names" if leg.label and t is lines[0] else "step_values"):
                sk.place_text([((x + g, yy), "west"), ((x - g, yy), "east")] if side == "right" else
                              [((x - g, yy), "east"), ((x + g, yy), "west")], t, "\\small", options=sk._text_color(role))
            y -= height

    for k, (leg, value) in enumerate(zip(sc.path, o["values"])):
        a, b = spans[k], spans[k + 1]
        lo, hi = max(a[0], b[0]), min(a[1], b[1])
        beside = [label_size(texts[i])[0] for i in range(n + 1) if texts[i] and (monotone or i < peak and k < peak or i > peak and k >= peak)]
        clear = max(beside, default=0.0) + 0.1 + physical(0.18)      # the arrows pass beside the names of the levels
        if monotone:
            x = max(0.3 * w, x_left + clear)
        elif k + 1 <= peak:
            x = max(lo + 0.42 * (hi - lo) if hi > lo else x_mid, min(x_left + clear, x_mid - 0.35))
        else:
            x = min(lo + 0.55 * (hi - lo) if hi > lo else x_mid, max(x_right - clear, x_mid + 0.4))
        arrow_between(x, ys[k], ys[k + 1], leg, value, computed == k, k, "right")
    x = 0.86 * w if monotone else None
    if x is None:
        # the short way: from the first level, prolonged by a dashed line, to the last one
        lo_y, hi_y = ys[0], ys[n]
        x = x_mid + 0.12 * (x_right - x_mid)
        with part("guides"):
            sk.segment((spans[0][1], lo_y), (x + 0.3, lo_y), f"{sk.color('help')}, semithick, dashed", register=False)
        arrow_between(x, lo_y, hi_y, sc.direct, o["total"], computed == "direct", -1, "left")
    else:
        arrow_between(x, ys[0], ys[n], sc.direct, o["total"], computed == "direct", -1, "right")
    # the enthalpy axis
    with part("axes", "energy_axis"):
        sk.arrow((x_left - 0.55, ys.min() - 0.3), (x_left - 0.55, ys.max() + 0.8), "semithick", TIP)
    with part("axis_names", "y_axis_name"):
        sk.write((x_left - 0.55, ys.max() + 0.85), "$H$", "south")
    if computed is not None:
        leg = sc.direct if computed == "direct" else sc.path[computed]
        symbol = sk.name(leg.symbol.replace("$", "")).strip("$") if leg.symbol else (r"\Delta_r H" if computed == "direct" else rf"\Delta H_{{{computed + 1}}}")
        sk.answer(symbol, o["total"] if computed == "direct" else o["values"][computed], unit, 4)
    return sk


@register
class EnergyProfileTool(BaseTool):
    name = "energy_profile"
    reads_tikz = True
    aliases = ("reaction_profile", "enthalpy_diagram", "born_haber_cycle", "hess_cycle", "activation_energy_diagram")
    domain = "chemistry"
    layout_strategy = "width"
    layout_clear_labels = True
    layout_width_field = "width"
    summary = ("Energies of a reaction: its profile with the activation energies, the enthalpy, several steps and a catalysed "
               "path, and enthalpy cycles (Hess, Born-Haber, bond energies) where the missing value is computed.")
    spec_model = s.EnergyProfileSpec

    def to_tikz(self, spec: s.EnergyProfileSpec) -> str:
        return (draw_profile if spec.scene.type == "profile" else draw_cycle)(spec).done()

    def facts(self, spec: s.EnergyProfileSpec) -> Dict[str, Any]:
        return (profile_facts if spec.scene.type == "profile" else cycle_facts)(spec)
