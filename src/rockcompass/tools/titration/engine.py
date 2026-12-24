"""Titration curves: the charge balance for a pH, the ions for a conductivity, the electrons for a potential."""

import math
from typing import Any, Callable, Dict, List, NamedTuple, Optional, Sequence, Tuple

import numpy as np

from ...drafting.scales import physical
from ...errors import SpecError
from .._chem import (CONDUCTIVITY, NERNST, PRECIPITATES, Mixture, Solution, Substance, formula_key, line_fit, smooth,
                     substance)
from .._physics import label_size, sig
from .._redox import Couple, cell_equation, equation_text, shares
from . import schema as s

Curve = Callable[[Any], Any]
#: Two successive equivalences closer than this in pKa give one jump.
MERGE = 3.5
REFERENCES = {None: 0.0, "SHE": 0.0, "SCE": 0.241, "Ag/AgCl": 0.197}


class Step(NamedTuple):
    """One acid-base reaction of the titration."""

    pka: float
    amount: float            # mol per litre of analyte solution
    weak: bool
    before: str              # form of the analyte before and after
    after: str


def fill(item: Solution, base: Solution) -> Solution:
    """A solution completed with what another one holds."""
    return item.model_copy(update={k: getattr(base, k) for k in ("concentration", "volume") if getattr(item, k) is None})


def steps_of(solutes: Sequence[Tuple[Substance, float]], acid: bool) -> List[Step]:
    """The reactions with a strong base (``acid``) or a strong acid, the easiest first."""
    out: List[Step] = []
    for sub, c in solutes:
        if acid:
            if sub.protons > 0:
                out.append(Step(0.0, sub.protons * c, False, "H3O^+", "H2O"))
            for k in range(sub.added, len(sub.pka)):
                out.append(Step(sub.pka[k], c, True, sub.forms[k], sub.forms[k + 1]))
        else:
            if sub.protons < 0:
                out.append(Step(13.5, -sub.protons * c, False, "OH^-", "H2O"))
            for k in range(sub.added, 0, -1):
                out.append(Step(sub.pka[k - 1], c, True, sub.forms[k], sub.forms[k - 1]))
    return sorted(out, key=lambda t: t.pka if acid else -t.pka)


def groups_of(steps: List[Step]) -> List[List[Step]]:
    out: List[List[Step]] = []
    for step in steps:
        if out and abs(step.pka - out[-1][-1].pka) < MERGE:
            out[-1].append(step)
        else:
            out.append([step])
    return out


def titrant_power(sub: Substance) -> Tuple[bool, float]:
    """Whether the titrant is a base, and the protons one mole of it takes or gives."""
    if sub.protons < 0:
        return True, -sub.protons
    if sub.protons > 0:
        return False, sub.protons + len(sub.pka) - sub.added
    if sub.forms:
        up, down = sub.added, len(sub.pka) - sub.added       # as a base, as an acid
        if up and not down:
            return True, up
        if down and not up:
            return False, down
        if up and down:
            raise SpecError(f"{sub.formula} is both an acid and a base: choose a strong acid or base as the titrant")
    raise SpecError(f"{sub.formula} is neither an acid nor a base: it cannot be the titrant of an acid-base titration")


class Setup(NamedTuple):
    """The data of an acid-base titration, complete."""

    solutes: List[Tuple[Substance, float]]
    titrant: Substance
    ct: float
    v0: float                # volume titrated, mL
    water: float
    base: bool               # the titrant is a base
    power: float
    groups: List[List[Step]]
    computed: Dict[str, float]


def complete(sc: Any, solutes: List[Solution]) -> Optional[Setup]:
    """Find the missing value of the titration, or return None when the data do not allow it."""
    if not solutes or sc.titrant is None:
        return None
    subs = [x.solute() for x in solutes]
    titrant = sc.titrant.solute()
    base, power = titrant_power(titrant)
    concentrations = [x.concentration for x in solutes]
    volume = next((x.volume for x in solutes if x.volume), None)
    ct, ve = sc.titrant.concentration, sc.equivalence_volume
    computed: Dict[str, float] = {}
    unit = groups_of(steps_of([(sub, 1.0) for sub in subs], base))
    if not unit:
        raise SpecError(f"{subs[0].formula} does not react with {titrant.formula}: titrate an acid with a base, or a "
                        "base with an acid")
    first = sum(t.amount for t in unit[0])       # per mol/L of a single solute
    missing = [n for n, v in (("the concentration of the analyte", concentrations[0]), ("the volume of the analyte", volume),
                              ("the concentration of the titrant", ct)) if v is None]
    if ve and len(missing) == 1 and len(subs) == 1:
        if concentrations[0] is None:
            concentrations[0] = computed["analyte_concentration"] = ct * power * ve / (volume * first)
        elif volume is None:
            volume = computed["analyte_volume"] = ct * power * ve / (concentrations[0] * first)
        else:
            ct = computed["titrant_concentration"] = concentrations[0] * volume * first / (power * ve)
    elif missing or None in concentrations:
        if sc.measurements:
            return None
        raise SpecError(f"Missing data: {', '.join(missing) or 'a concentration'}. Give the value(s), or give "
                        "'equivalence_volume' so that the missing one is computed.")
    pairs = [(sub, c) for sub, c in zip(subs, concentrations)]
    groups = groups_of(steps_of(pairs, base))
    if ve and not computed:
        expected = sum(t.amount for t in groups[0]) * volume / (ct * power)
        if abs(expected - ve) > 0.03 * ve:
            raise SpecError(f"The data disagree: with these concentrations the equivalence is at {expected:.3g} mL, not "
                            f"{ve:.3g} mL. Remove 'equivalence_volume' or one of the concentrations.")
    return Setup(pairs, titrant, ct, volume, sc.water, base, power, groups, computed)


def mixture(d: Setup, v: Any, pkw: float) -> Mixture:
    v = np.asarray(v, float)
    total = d.v0 + d.water + v
    return Mixture([(sub, c * d.v0 / total) for sub, c in d.solutes] + [(d.titrant, d.ct * v / total)], pkw)


def equivalence_volumes(d: Setup) -> List[float]:
    out, run = [], 0.0
    for group in d.groups:
        run += sum(t.amount for t in group)
        out.append(run * d.v0 / (d.ct * d.power))
    return out


class Mark(NamedTuple):
    """An equivalence point."""

    v: float
    y: float
    visible: bool
    before: str
    after: str


def frame(spec: s.TitrationSpec) -> Tuple[float, float]:
    """Size of the graph on the paper, in cm."""
    show = getattr(spec.scene, "show")
    w = spec.width - 2.3 - (2.9 if show.species and isinstance(spec.scene, s.AcidBaseScene) else 0.0)
    names = [item.written(spec.language) for item in getattr(spec.scene, "indicators", [])]      # written beside the graph
    w -= max([label_size(n, "\\footnotesize")[0] - 1.0 for n in names] + [0.0])
    solutes = getattr(spec.scene, "solutes", [])
    several = isinstance(spec.scene, s.AcidBaseScene) and any(q.species and len(q.solute().pka) > 1 for q in solutes)
    built = show.tangents or show.half_equivalence and show.equivalence
    w = max(w, physical(3.5 if spec.statement else 6.8 if several else 6.0 if built else 3.5))       # the labels need this room, whatever the width asked for
    return w, min(0.72 * w, 9.5)


def scales(spec: s.TitrationSpec, end: float, ys: Sequence[float]) -> Tuple[float, float]:
    """cm per mL and cm per unit of the vertical axis."""
    w, h = frame(spec)
    low, high = spec.scene.y_range or ((0.0, 14.0) if isinstance(spec.scene, s.AcidBaseScene) else (min(ys), max(ys)))
    return w / end, h / max(high - low, 1e-9)


def end_of(sc: Any, last: float) -> float:
    if sc.volume_max:
        return sc.volume_max
    top = max([1.8 * last] + [v for v, _ in sc.measurements])
    step = 10.0 ** math.floor(math.log10(top)) / 2
    return math.ceil(top / step - 1e-9) * step


def construction(f: Curve, ve: float, low: float, high: float, kx: float, ky: float) -> Optional[Dict[str, Any]]:
    """The method of tangents around the jump at ``ve``: two parallel tangents, the line half way, its crossing.

    ``kx`` and ``ky`` are the scales of the graph (cm per mL and per unit): the tangents are taken where the drawn
    curve has a moderate slope, as one does by hand."""
    vs = np.unique(np.concatenate([np.linspace(low, high, 3000), ve + (ve - low) * np.linspace(-0.2, 0.2, 2001)]))
    vs = vs[(vs >= low) & (vs <= high)]
    ys = f(vs)
    slope = np.gradient(ys, vs) * ky / kx
    up = 1.0 if ys[-1] >= ys[0] else -1.0
    slope = slope * up
    left, right = vs < ve, vs > ve
    if left.sum() < 10 or right.sum() < 10 or slope.max() < 1.2:
        return None
    m = max(0.45, 1.35 * float(slope[left].min()), 1.35 * float(slope[right].min()))
    if m > 0.6 * slope.max():
        return None
    peak = int(np.argmax(np.where(np.abs(vs - ve) < 0.15 * (high - low), slope, -1)))
    i = peak
    while i > 0 and slope[i] > m:
        i -= 1
    j = peak
    while j < len(vs) - 1 and slope[j] > m:
        j += 1
    if i == 0 or j == len(vs) - 1:
        return None
    a = m * up * kx / ky
    b1, b2 = ys[i] - a * vs[i], ys[j] - a * vs[j]
    b = (b1 + b2) / 2
    gap = ys - (a * vs + b)
    inside = np.arange(i, j + 1)
    k = next((int(n) for n in inside[:-1] if gap[n] * gap[n + 1] <= 0), None)
    if k is None:
        return None
    t = gap[k] / (gap[k] - gap[k + 1]) if gap[k] != gap[k + 1] else 0.5
    v = vs[k] + t * (vs[k + 1] - vs[k])
    return {"slope": a, "touch": [(float(vs[i]), float(ys[i])), (float(vs[j]), float(ys[j]))], "intercepts": (b1, b2, b),
            "crossing": (float(v), float(f(np.asarray([v]))[0]))}


# -- pH ---------------------------------------------------------------------------------------

def _is_visible(f: Curve, ve: float, start: float) -> bool:
    w = 0.02 * (ve - start)
    a, b, c, d = (float(f(np.asarray([v]))[0]) for v in (ve - 4 * w, ve - w, ve + w, ve + 4 * w))
    middle, sides = abs(c - b) / 2, (abs(b - a) + abs(d - c)) / 6
    return abs(c - b) > 0.45 and middle > 1.2 * sides


def acid_base(spec: s.TitrationSpec) -> Dict[str, Any]:
    sc: s.AcidBaseScene = spec.scene
    d = complete(sc, sc.solutes)
    if d is None:
        return measured(spec)
    ves = equivalence_volumes(d)
    end = end_of(sc, ves[-1] if len(ves) < 2 else ves[-1] / 1.35)

    def f(v: Any) -> Any:
        return mixture(d, v, sc.pKw).ph()

    kx, ky = scales(spec, end, (0, 14))
    marks, halves, start = [], [], 0.0
    for group, ve in zip(d.groups, ves):
        marks.append(Mark(ve, float(f([ve])[0]), _is_visible(f, ve, start), group[0].before, group[-1].after))
        if len(group) == 1 and group[0].weak:
            v = (start + ve) / 2
            halves.append((v, float(f([v])[0]), group[0].pka))
        start = ve
    if not any(m.visible for m in marks) and len(marks) > 1:
        marks[0] = marks[0]._replace(visible=False)
    curves = [(None, f, d)]
    for item in sc.others:
        other = complete(_with(sc, item), [fill(item, sc.solutes[0])])
        curves.append((item, (lambda v, o=other: mixture(o, v, sc.pKw).ph()), other))
    shown = [m for m in marks if m.v <= end]
    built = []
    for i, m in enumerate(shown):
        if m.visible:
            low = shown[i - 1].v + 0.25 * (m.v - shown[i - 1].v) if i else 0.0
            high = m.v + 0.75 * (marks[i + 1].v - m.v) if i + 1 < len(marks) else end
            c = construction(f, m.v, low, min(high, end), kx, ky)
            if c:
                built.append(c)
    facts: Dict[str, Any] = {
        "reaction": [f"{t.before} + {_partner(d)} -> {t.after} + {'H2O' if d.base else _spent(d)}".replace(
            "H3O^+ + OH^- -> H2O + H2O", "H3O^+ + OH^- -> 2 H2O").replace("OH^- + H3O^+ -> H2O + H2O", "H3O^+ + OH^- -> 2 H2O")
            for g in d.groups for t in g],
        "initial_pH": round(float(f([0.0])[0]), 2),
        "equivalences": [{"volume_mL": sig(m.v), "pH": round(m.y, 2), "jump": m.visible, "forms": m.after} for m in marks],
    }
    if d.computed:
        facts["computed"] = {k + ("_mL" if k.endswith("volume") else "_mol_L"): sig(v) for k, v in d.computed.items()}
    weak = {sub.formula: list(sub.pka) for sub, _ in d.solutes + [(d.titrant, 0)] if sub.pka}
    if weak:
        facts["pKa_used"] = weak
    if sc.pKw != 14.0:
        facts["pKw"] = sc.pKw
    if halves:
        facts["half_equivalences"] = [{"volume_mL": sig(v), "pH": round(y, 2), "pKa": sig(k)} for v, y, k in halves]
    if built:
        facts["tangents"] = [{"volume_mL": sig(c["crossing"][0]), "pH": round(c["crossing"][1], 2)} for c in built]
    if sc.others:
        facts["others"] = [_other_facts(item, g, o) for item, g, o in curves[1:]]
    if sc.indicators:
        facts["indicators"] = [suitable(i, f, marks, spec.language) for i in sc.indicators]
    hidden = [m for m in marks if not m.visible]
    if hidden:
        facts["note"] = ("no visible jump at " + ", ".join(f"{m.v:.3g} mL" for m in hidden)
                         + ": the acid or the base is too weak or too dilute there")
    return {"f": f, "end": end, "marks": shown, "halves": [h for h in halves if h[0] <= end], "curves": curves, "built": built,
            "setup": d, "facts": facts, "points": sc.measurements}


def _with(sc: Any, item: Solution) -> Any:
    return sc.model_copy(update={"analyte": item, "equivalence_volume": None, "measurements": []})


def _partner(d: Setup) -> str:
    if d.titrant.protons:
        return "OH^-" if d.base else "H3O^+"
    return d.titrant.forms[d.titrant.added]


def _spent(d: Setup) -> str:
    if d.titrant.protons:
        return "H2O"
    return d.titrant.forms[d.titrant.added + (-1 if d.base else 1)]


def _other_facts(item: Solution, f: Curve, d: Setup) -> Dict[str, Any]:
    ve = equivalence_volumes(d)[0]
    return {"species": item.label or item.solute().formula, "initial_pH": round(float(f([0.0])[0]), 2),
            "equivalence_mL": sig(ve), "pH_at_equivalence": round(float(f([ve])[0]), 2)}


def suitable(indicator: Any, f: Curve, marks: List[Mark], language: str) -> Dict[str, Any]:
    """The volume where an indicator changes, and whether it gives the equivalence within 1 %."""
    low, high = indicator.zone
    rows = {"name": indicator.written(language), "zone": [low, high]}
    for m in marks:
        if not m.visible:
            continue
        window = np.linspace(0.99 * m.v, 1.01 * m.v, 41)
        ys = np.sort(f(window))
        middle = (low + high) / 2
        if ys[0] <= middle <= ys[-1] or low <= m.y <= high:
            rows.update(suitable=True, equivalence_mL=sig(m.v), holds_the_equivalence_pH=bool(low <= m.y <= high))
            return rows
    rows["suitable"] = False
    return rows


def _jump(xs: np.ndarray, f: Any) -> float:
    vs = np.linspace(xs[0], xs[-1], 4001)
    return float(vs[int(np.argmax(np.abs(f(vs)[1])))])


def measured(spec: s.TitrationSpec) -> Dict[str, Any]:
    """A curve drawn through measured points; the equivalence is read on it."""
    sc = spec.scene
    xs, ys = np.array([p[0] for p in sc.measurements]), np.array([p[1] for p in sc.measurements])
    g = smooth(xs, ys)

    def f(v: Any) -> Any:
        return g(v)[0]

    peak = _jump(xs, g)
    kx, ky = scales(spec, sc.volume_max or end_of(sc, xs[-1] / 1.8), ys)
    built = construction(f, peak, xs[0], xs[-1], kx, ky)
    ve = sc.equivalence_volume or (built["crossing"][0] if built else peak)
    y = float(f([ve])[0])
    facts: Dict[str, Any] = {"equivalence": {"volume_mL": sig(ve), "value": sig(y),
                                             "read_with": "the volume given" if sc.equivalence_volume else
                                             "parallel tangents" if built else "the steepest point"},
                             "steepest_point_mL": sig(peak)}
    halves = []
    computed: Dict[str, float] = {}
    if isinstance(sc, s.AcidBaseScene):
        half = float(f([ve / 2])[0])
        weak = True
        if sc.solutes:
            sub = sc.solutes[0].solute()
            weak = bool(sub.forms)
            volume = sc.solutes[0].volume
            if sc.titrant and sc.titrant.concentration and volume and sc.solutes[0].concentration is None:
                base, power = titrant_power(sc.titrant.solute())
                first = sum(t.amount for t in groups_of(steps_of([(sub, 1.0)], base))[0])
                computed["analyte_concentration"] = sc.titrant.concentration * power * ve / (volume * first)
        if weak:
            halves = [(ve / 2, half, half)]
            facts["pH_at_half_equivalence"] = round(half, 2)
    if computed:
        facts["computed"] = {"analyte_concentration_mol_L": sig(computed["analyte_concentration"])}
    end = sc.volume_max or end_of(sc, xs[-1] / 1.8)
    mark = Mark(ve, y, True, "", "")
    if isinstance(sc, s.AcidBaseScene) and sc.indicators:
        facts["indicators"] = [suitable(i, f, [mark], spec.language) for i in sc.indicators]
    return {"f": f, "end": end, "last": float(xs[-1]), "first": float(xs[0]), "marks": [mark], "halves": halves,
            "curves": [(None, f, None)], "built": [built] if built else [], "setup": None, "facts": facts,
            "points": sc.measurements, "computed": computed}


# -- conductivity -----------------------------------------------------------------------------

def _lambda(ion: str, sc: s.ConductivityScene) -> float:
    given = {formula_key(k): v for k, v in sc.molar_conductivities.items()}
    given = {{"H^+": "H3O^+", "HO^-": "OH^-"}.get(k, k): v for k, v in given.items()}
    if ion in given:
        return given[ion]
    if ion in CONDUCTIVITY:
        return CONDUCTIVITY[ion]
    raise SpecError(f"the molar conductivity of {ion} is not in the table: give it in 'molar_conductivities' "
                    f"(mS m2/mol), for instance {{\"{ion}\": 4.0}}, and name the solutes so that their ions are known")


def conductivity(spec: s.TitrationSpec) -> Dict[str, Any]:
    sc: s.ConductivityScene = spec.scene
    solutes = sc.solutes
    subs = [x.solute() for x in solutes]
    computed: Dict[str, float] = {}
    pair = None
    d: Optional[Setup] = None
    if solutes and sc.titrant:
        t = sc.titrant.solute()
        pair = next(((a, b, sub) for sub in subs for a in t.ions for b in _ions(sub)
                     if (a, b) in PRECIPITATES or (b, a) in PRECIPITATES), None)
    if pair:
        return _precipitation(spec, pair, subs[0], sc.titrant.solute())
    if solutes and sc.titrant:
        d = complete(sc, solutes)
    if d is None:
        return _measured_lines(spec)
    ves = equivalence_volumes(d)
    end = end_of(sc, ves[-1])

    def f(v: Any) -> Any:
        v = np.asarray(v, float)
        m = mixture(d, v, 14.0)
        total = sum(_lambda(ion, sc) * c for ion, c in m.contents(m.ph()).items() if ion not in ("cation", "anion")
                    and _charged(ion))
        return total * 10.0 * ((d.v0 + d.water + v) / (d.v0 + d.water) if sc.corrected else 1.0)

    for sub, _ in d.solutes + [(d.titrant, 0)]:
        if set(sub.ions) & {"cation", "anion"}:
            raise SpecError(f"a conductivity needs every ion: name the compound ('NaOH', 'HCl', 'CH3COONa'), not {sub.formula}")
    lines = _segments(f, [0.0] + ves + [end])
    facts = _line_facts(_crossings(lines, ves), lines, sc)
    marks = [Mark(ve, float(f([ve])[0]), True, "", "") for ve in ves]
    computed = d.computed
    if computed:
        facts["computed"] = {k + ("_mL" if k.endswith("volume") else "_mol_L"): sig(v) for k, v in computed.items()}
    facts["equivalence_volumes_mL"] = [sig(v) for v in ves]
    ions = [i for i in mixture(d, 1.0, 14.0).contents(7.0) if _charged(i)]
    facts["molar_conductivities_mS_m2_per_mol"] = {i: _lambda(i, sc) for i in ions}
    weak = {sub.formula: list(sub.pka) for sub, _ in d.solutes if sub.pka}
    if weak:
        facts["pKa_used"] = weak
    return {"f": f, "end": end, "marks": marks, "lines": lines, "setup": d, "facts": facts, "points": sc.measurements,
            "curves": [(None, f, d)], "computed": computed, "unit": "mS/cm"}


def _charged(ion: str) -> bool:
    from .._chem import charge_of

    return charge_of(ion) != 0


def _ions(sub: Substance) -> List[str]:
    return list(sub.ions) + ([sub.forms[sub.added]] if sub.forms else [])


def _segments(f: Curve, cuts: List[float]) -> List[Dict[str, Any]]:
    """The straight line of each part of the curve, fitted away from the ends where it bends."""
    out = []
    for a, b in zip(cuts, cuts[1:]):
        if b - a <= 0:
            continue
        # near the break, where the dilution bends the lines least
        lo, hi = (0.45, 0.93) if a == cuts[0] else (0.07, 0.5) if b == cuts[-1] else (0.15, 0.85)
        vs = np.linspace(a + lo * (b - a), a + hi * (b - a), 30)
        slope, start, r2 = line_fit(vs, f(vs))
        out.append({"span": (a, b), "slope": slope, "intercept": start, "R2": r2})
    return out


def _crossings(lines: List[Dict[str, Any]], ves: List[float]) -> List[Mark]:
    marks = []
    for (p, q), ve in zip(zip(lines, lines[1:]), ves):
        if abs(p["slope"] - q["slope"]) < 1e-12:
            continue
        v = (q["intercept"] - p["intercept"]) / (p["slope"] - q["slope"])
        marks.append(Mark(v, p["slope"] * v + p["intercept"], True, "", ""))
    return marks


def _line_facts(marks: List[Mark], lines: List[Dict[str, Any]], sc: Any) -> Dict[str, Any]:
    return {"equivalences": [{"volume_mL": sig(m.v), "value": sig(m.y), "read_with": "the crossing of the two lines"}
                             for m in marks],
            "lines": [{"slope_per_mL": sig(x["slope"]), "intercept": sig(x["intercept"]), "R2": round(x["R2"], 5)}
                      for x in lines]}


def _measured_lines(spec: s.TitrationSpec) -> Dict[str, Any]:
    """Measured conductivities: the two straight lines that fit them best, and their crossing."""
    sc: s.ConductivityScene = spec.scene
    if len(sc.measurements) < 6:
        raise SpecError("two lines need at least six measurements")
    xs, ys = np.array([p[0] for p in sc.measurements]), np.array([p[1] for p in sc.measurements])
    best = None
    for k in range(3, len(xs) - 2):
        a, b = line_fit(xs[:k], ys[:k]), line_fit(xs[k:], ys[k:])
        rest = float(((ys[:k] - a[0] * xs[:k] - a[1]) ** 2).sum() + ((ys[k:] - b[0] * xs[k:] - b[1]) ** 2).sum())
        if best is None or rest < best[0]:
            best = (rest, k, a, b)
    _, k, a, b = best   # type: ignore[misc]
    if abs(a[0] - b[0]) < 1e-12:
        raise SpecError("these measurements lie on one line: there is no equivalence to read")
    v = (b[1] - a[1]) / (a[0] - b[0])
    lines = [{"span": (xs[0], v), "slope": a[0], "intercept": a[1], "R2": a[2]},
             {"span": (v, xs[-1]), "slope": b[0], "intercept": b[1], "R2": b[2]}]
    marks = [Mark(v, a[0] * v + a[1], True, "", "")]
    facts = _line_facts(marks, lines, sc)
    computed: Dict[str, float] = {}
    if sc.solutes and sc.titrant and sc.titrant.concentration and sc.solutes[0].volume and sc.solutes[0].concentration is None:
        base, power = titrant_power(sc.titrant.solute())
        first = sum(t.amount for t in groups_of(steps_of([(sc.solutes[0].solute(), 1.0)], base))[0])
        computed["analyte_concentration"] = sc.titrant.concentration * power * v / (sc.solutes[0].volume * first)
        facts["computed"] = {"analyte_concentration_mol_L": sig(computed["analyte_concentration"])}
    return {"f": None, "end": end_of(sc, xs[-1] / 1.8), "marks": marks, "lines": lines, "setup": None, "facts": facts,
            "points": sc.measurements, "curves": [], "computed": computed,
            "unit": "mS" if sc.quantity == "conductance" else "mS/cm"}


def _precipitation(spec: s.TitrationSpec, pair: Any, sub: Substance, titrant: Substance) -> Dict[str, Any]:
    """Ions that leave the solution as a solid: AgNO3 in a chloride, for instance."""
    sc: s.ConductivityScene = spec.scene
    a, b, _ = pair                              # ion of the titrant, ion of the analyte
    name, pks = PRECIPITATES.get((a, b)) or PRECIPITATES[(b, a)]
    ks = 10.0 ** -(sc.pKs or pks)
    item, t = sc.solutes[0], sc.titrant
    na = sub.ions.get(b, 1)
    nt = titrant.ions[a]
    c, v0, ct, ve = item.concentration, item.volume, t.concentration, sc.equivalence_volume
    computed: Dict[str, float] = {}
    missing = [n for n, v in (("concentration of the analyte", c), ("volume of the analyte", v0),
                              ("concentration of the titrant", ct)) if v is None]
    if ve and len(missing) == 1:
        if c is None:
            c = computed["analyte_concentration"] = ct * nt * ve / (v0 * na)
        elif v0 is None:
            v0 = computed["analyte_volume"] = ct * nt * ve / (c * na)
        else:
            ct = computed["titrant_concentration"] = c * na * v0 / (nt * ve)
    elif missing:
        if sc.measurements:
            out = _measured_lines(spec.model_copy(update={"scene": sc.model_copy(update={"titrant": None})}))
            if v0 and ct:
                value = ct * nt * out["marks"][0].v / (v0 * na)
                out["computed"]["analyte_concentration"] = value
                out["facts"]["computed"] = {"analyte_concentration_mol_L": sig(value)}
            return out
        raise SpecError(f"Missing data: {', '.join(missing)}. Give the value(s), or 'equivalence_volume'.")
    ve = c * na * v0 / (ct * nt)
    end = end_of(sc, ve)

    def f(v: Any) -> Any:
        v = np.asarray(v, float)
        total = v0 + sc.water + v
        ions: Dict[str, Any] = {}
        for ion, n in sub.ions.items():
            ions[ion] = ions.get(ion, 0) + n * c * v0 / total
        for ion, n in titrant.ions.items():
            ions[ion] = ions.get(ion, 0) + n * ct * v / total
        x, y = ions[a], ions[b]
        p = ((x + y) - np.sqrt((x - y) ** 2 + 4 * ks)) / 2       # what precipitates
        p = np.where(x * y > ks, p, 0.0)
        ions[a], ions[b] = x - p, y - p
        k = sum(_lambda(ion, sc) * q for ion, q in ions.items()) * 10.0
        return k * (total / (v0 + sc.water) if sc.corrected else 1.0)

    lines = _segments(f, [0.0, ve, end])
    facts = _line_facts(_crossings(lines, [ve]), lines, sc)
    marks = [Mark(ve, float(f([ve])[0]), True, "", "")]
    facts.update(equivalence_volumes_mL=[sig(ve)], reaction=[f"{a} + {b} -> {name}(s)"])
    facts["pKs_used"] = sc.pKs or pks
    facts["molar_conductivities_mS_m2_per_mol"] = {i: _lambda(i, sc) for i in list(sub.ions) + list(titrant.ions)}
    if computed:
        facts["computed"] = {k + ("_mL" if k.endswith("volume") else "_mol_L"): sig(v) for k, v in computed.items()}
    d = Setup([(sub, c)], titrant, ct, v0, sc.water, True, 1, [], computed)
    return {"f": f, "end": end, "marks": marks, "lines": lines, "setup": d, "facts": facts, "points": sc.measurements,
            "curves": [(None, f, None)], "computed": computed, "unit": "mS/cm"}


# -- potential --------------------------------------------------------------------------------

def redox(spec: s.TitrationSpec) -> Dict[str, Any]:
    sc: s.RedoxScene = spec.scene
    if sc.analyte is None or sc.titrant is None or (sc.titrant.concentration is None or sc.analyte.concentration is None
                                                    or sc.analyte.volume is None) and sc.equivalence_volume is None:
        if sc.measurements:
            return measured(spec)
    ca, ia = sc.analyte.couple("red")
    reduced = ia == "red"
    ct, it = sc.titrant.couple("ox" if reduced else "red")
    if ia == it:
        raise SpecError("the analyte and the titrant are both " + ("reductants" if reduced else "oxidants")
                        + ": one must oxidise the other")
    if (ct.e0 > ca.e0) != reduced:
        raise SpecError(f"{sc.titrant.species} does not react with {sc.analyte.species}: E0 of {ct.name} is {ct.e0} V and of "
                        f"{ca.name} {ca.e0} V")

    def electrons(c: Couple, form: str) -> float:
        return c.n / (c.b if form == "red" else c.a)

    na, nt = electrons(ca, ia), electrons(ct, it)
    c, v0, t, ve = sc.analyte.concentration, sc.analyte.volume, sc.titrant.concentration, sc.equivalence_volume
    computed: Dict[str, float] = {}
    missing = [n for n, v in (("concentration of the analyte", c), ("volume of the analyte", v0),
                              ("concentration of the titrant", t)) if v is None]
    if missing and not (ve and len(missing) == 1):
        raise SpecError(f"Missing data: {', '.join(missing)}. Give the value(s), or 'equivalence_volume'.")
    if missing:
        if c is None:
            c = computed["analyte_concentration"] = nt * t * ve / (na * v0)
        elif v0 is None:
            v0 = computed["analyte_volume"] = nt * t * ve / (na * c)
        else:
            t = computed["titrant_concentration"] = na * c * v0 / (nt * ve)
    ve = na * c * v0 / (nt * t)
    end = end_of(sc, ve)
    shift = REFERENCES[sc.reference]

    def total(couple: Couple, form: str, conc: Any) -> Any:
        return conc * (couple.a if form == "red" else couple.b)

    def f(v: Any) -> Any:
        v = np.maximum(np.asarray(v, float), 1e-3 * ve)
        whole = v0 + sc.water + v
        qa, qt = c * v0 / whole, t * v / whole
        ta, tt = total(ca, ia, qa), total(ct, it, qt)
        # electrons held by the reduced forms: conserved
        held = qa * ca.n / ca.b * (ia == "red") + qt * ct.n / ct.b * (it == "red")
        lo, hi = np.full_like(whole, -2.0), np.full_like(whole, 3.0)
        for _ in range(60):
            mid = (lo + hi) / 2
            now = shares(ca, ta, mid, sc.pH)[1] * ca.n / ca.b + shares(ct, tt, mid, sc.pH)[1] * ct.n / ct.b
            up = now > held
            lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
        return (lo + hi) / 2 - shift

    y = float(f([ve])[0])
    mark = Mark(ve, y, True, "", "")
    kx, ky = scales(spec, end, f([0.02 * ve, end]))
    built = construction(f, ve, 0.02 * ve, end, kx, ky)
    anode, cathode = (ca, ct) if reduced else (ct, ca)
    left, right, n = cell_equation(anode, cathode)
    gap = cathode.e0 - anode.e0 - NERNST * (cathode.h / cathode.n - anode.h / anode.n) * sc.pH
    facts: Dict[str, Any] = {
        "reaction": equation_text(left, right), "electrons": n, "log10_K_at_this_pH": sig(n * gap / NERNST),
        "equivalence": {"volume_mL": sig(ve), "potential_V": sig(y)},
        "potentials_V": {ca.name: ca.e0, ct.name: ct.e0},
        "potential_at_half_equivalence_V": sig(float(f([ve / 2])[0])),
        "reference": sc.reference or "SHE",
    }
    if built:
        facts["tangents"] = [{"volume_mL": sig(built["crossing"][0]), "potential_V": sig(built["crossing"][1])}]
    if computed:
        facts["computed"] = {k + ("_mL" if k.endswith("volume") else "_mol_L"): sig(v) for k, v in computed.items()}
    return {"f": f, "end": end, "first": 0.004 * ve, "marks": [mark], "halves": [(ve / 2, float(f([ve / 2])[0]), None)],
            "curves": [(None, f, None)], "built": [built] if built else [], "setup": None, "facts": facts,
            "points": sc.measurements, "computed": computed, "values": (c, v0, t), "couples": (ca, ct)}
