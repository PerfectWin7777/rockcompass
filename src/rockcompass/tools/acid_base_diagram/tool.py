"""The ``acid_base_diagram`` tool: predominance diagrams, distribution curves and pKa scales."""

import math
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from ...drafting.scales import physical
from ...errors import SpecError
from ...registry import register
from .._base import BaseTool
from .._chem import LabSketch, Mixture, Substance, chem, known_formula
from .._physics import SMALL_TIP, TIP, Graph, label_size, sig
from . import schema as s

Point = Tuple[float, float]
WORDS = {"acids": "acides", "bases": "bases", "stronger and stronger acid": "acide de plus en plus fort",
         "stronger and stronger base": "base de plus en plus forte", "reaction": "réaction"}
SHADES = ("red!12", "blue!10", "green!12", "orange!16", "violet!12", "yellow!30")
GREYS = ("black!3", "black!13", "black!3", "black!13", "black!3", "black!13")


def predominant(forms: Tuple[str, ...], pka: Tuple[float, ...], ph: float) -> str:
    return forms[sum(1 for k in pka if ph > k)]


def percentages(forms: Tuple[str, ...], pka: Tuple[float, ...], ph: Any) -> List[Any]:
    return [100 * x for x in Mixture.fractions(Substance("", forms, pka, 0, {}, 0), ph)]


def pka_name(n: int, many: bool) -> str:
    return rf"\mathrm{{p}}K_{{a{n}}}" if many else r"\mathrm{p}K_a"


# -- predominance ----------------------------------------------------------------------------

def draw_predominance(spec: s.AcidBaseDiagramSpec) -> LabSketch:
    sc: s.PredominanceScene = spec.scene
    sk = LabSketch(spec, WORDS)
    st, blank = spec.statement, spec.qualitative
    low, high = sc.ph_range
    names = [sk.t(a.label) if a.label else "" for a in sc.acids] + [sk.t(i.written(spec.language)) for i in sc.indicators]
    left = max([label_size(n)[0] + 0.25 for n in names if n] or [0.0])
    w = spec.width - left - 1.0

    def x(ph: float) -> float:
        return left + (min(max(ph, low), high) - low) / (high - low) * w

    h, y = 0.8, 0.0
    shades = GREYS if sk.mono else SHADES
    rows = []
    for item, name in zip(sc.acids, names):
        forms, pka = item.family()
        inside = [k for k in pka if low < k < high]
        cuts = [low, *inside, high]
        first = sum(1 for k in pka if k <= low)
        for k, (a, b) in enumerate(zip(cuts, cuts[1:])):
            sk.raw(rf"\fill[{shades[(first + k) % 6]}] ({x(a):.3f},{y:.3f}) rectangle ({x(b):.3f},{y + h:.3f});")
        if sc.transition and not st:
            for k in inside:
                a, b = x(k - 1), x(k + 1)
                for j in range(int((b - a + h) / 0.16) + 1):
                    p, q = a - h + j * 0.16, a + j * 0.16
                    t0, t1 = max(0.0, (a - p) / h), min(1.0, (b - p) / h)
                    if t1 > t0:
                        sk.segment((p + t0 * h, y + t0 * h), (p + t1 * h, y + t1 * h), f"{sk.color('help')}, very thin",
                                   register=False)
        sk.rect((x(low), y), (x(high), y + h), "semithick")
        for n, k in enumerate(pka, 1):
            if not low < k < high:
                continue
            sk.segment((x(k), y - 0.12), (x(k), y + h), "thick", register=False)
            symbol = pka_name(n, len(pka) > 1)
            text = f"${symbol}$" if st else sk.pk(symbol, k)
            sk.place_text([((x(k), y - 0.16), "north"), ((x(k) + 0.05, y - 0.16), "north west"),
                           ((x(k) - 0.05, y - 0.16), "north east")], text, "\\small")
        for k, (a, b) in enumerate(zip(cuts, cuts[1:])):
            text = f"${chem(forms[first + k])}$"
            if st and spec.asks(forms[first + k]):
                text = "?"
            mid = (x(a) + x(b)) / 2
            if label_size(text)[0] < x(b) - x(a) - 0.05:
                sk.put_text((mid, y + h / 2), text, "center", "\\small", 0.0,
                            f"fill={shades[(first + k) % 6]}, inner sep=1.5pt" if sc.transition else "fill=none")
            else:                                # a narrow domain: its name above, with a line
                sk.segment((mid, y + h * 0.6), (mid, y + h + 0.12), "thin", register=False)
                sk.place_text([((mid, y + h + 0.14), "south"), ((x(a), y + h + 0.14), "south east"),
                               ((x(b), y + h + 0.14), "south west")], text, "\\small")
        if name:
            sk.write((left - 0.15, y + h / 2), name, "east")
        rows.append((y, y + h))
        y -= h + physical(1.0)
    for item, name in zip(sc.indicators, names[len(sc.acids):]):
        a, b = item.zone
        tints = ("black!3", "black!25") if sk.mono else item.tints
        for c, d, tint in ((low, a, tints[0]), (b, high, tints[1])):
            if tint != "white":
                sk.raw(rf"\fill[{tint}] ({x(c):.3f},{y:.3f}) rectangle ({x(d):.3f},{y + h:.3f});")
        sk.raw(rf"\fill[{'black!12' if sk.mono else item.middle}] ({x(a):.3f},{y:.3f}) rectangle ({x(b):.3f},{y + h:.3f});")
        sk.rect((x(low), y), (x(high), y + h), "semithick")
        for k in (a, b):
            sk.segment((x(k), y - 0.12), (x(k), y + h), "semithick", register=False)
        if not blank:
            one = x(b) - x(a) < 1.0
            for k, side in ((a, "north east" if one else "north"), (b, "north west" if one else "north")):
                sk.put_text((x(k), y - 0.16), f"${sk.fixed(k)}$", side, "\\small")
        sk.write((left - 0.15, y + h / 2), name, "east")
        rows.append((y, y + h))
        y -= h + physical(1.0)
    # the axis
    y = rows[-1][0] - physical(1.05)
    sk.arrow((x(low), y), (x(high) + 0.5, y), "semithick", TIP)
    sk.write((x(high) + 0.55, y), "$\\mathrm{pH}$", "west")
    if not blank:
        step = 1 if high - low > 3 else 0.5
        k = math.ceil(low / step) * step
        skip = 1
        while label_size("$14$", "\\footnotesize")[0] + 0.08 > x(low + step * skip) - x(low):
            skip += 1
        n = 0
        while k <= high + 1e-9:
            sk.segment((x(k), y - 0.06), (x(k), y + 0.06), "thin", register=False)
            if round(k / step) % skip == 0:
                sk.put_text((x(k), y - physical(0.1)), f"${sk.n(k)}$", "north", "\\footnotesize")
            k += step
            n += 1
    for k, ph in enumerate(sc.pH, 1):
        symbol = r"\mathrm{pH}" if len(sc.pH) == 1 else rf"\mathrm{{pH}}_{k}"
        sk.segment_around_texts((x(ph), y), (x(ph), rows[0][1] + 0.25), f"{sk.color('path')}, thick, dashed")
        sk.place_text([((x(ph), rows[0][1] + 0.28), "south")], sk.put(symbol, ph), "\\small", options=sk._text_color("path"))
    return sk


def facts_predominance(spec: s.AcidBaseDiagramSpec) -> Dict[str, Any]:
    rows = []
    for item in spec.scene.acids:
        forms, pka = item.family()
        row: Dict[str, Any] = {"forms": list(forms), "pKa": [sig(k) for k in pka],
                               "domains": [{"form": f, "from_pH": a, "to_pH": b} for f, a, b in
                                           zip(forms, (None, *pka), (*pka, None))]}
        if spec.scene.pH:
            row["at_pH"] = [_at(forms, pka, ph) for ph in spec.scene.pH]
        rows.append(row)
    return {"acids": rows}


def _at(forms: Tuple[str, ...], pka: Tuple[float, ...], ph: float) -> Dict[str, Any]:
    return {"pH": ph, "dominant": predominant(forms, pka, ph),
            "percent": {f: sig(float(p), 3) for f, p in zip(forms, percentages(forms, pka, ph))}}


# -- distribution ----------------------------------------------------------------------------

def draw_distribution(spec: s.AcidBaseDiagramSpec) -> LabSketch:
    sc: s.DistributionScene = spec.scene
    sk = LabSketch(spec, WORDS)
    forms, pka = sc.acid.family()
    st = spec.statement
    w, h = spec.width - 2.2, min(0.6 * (spec.width - 2.2), 8.0)
    show = not spec.qualitative
    wanted = None if sc.curves is None else {known_formula(c) for c in sc.curves}
    if wanted is not None and not wanted & set(forms):
        raise SpecError(f"'curves' names none of the forms {', '.join(forms)}")
    g = Graph(sk, (0.0, 0.0), (w, h), sc.ph_range, (0.0, 100.0), r"$\mathrm{pH}$", r"$\%$", 14 if w > 8 else 7, 5, sc.grid and show, show,
              show)
    phs = np.linspace(*sc.ph_range, 600)
    curves = percentages(forms, pka, phs)
    runs = []
    for k, (form, ys) in enumerate(zip(forms, curves)):
        if wanted is not None and form not in wanted:
            continue
        style = sk.series(k) if k < 4 else f"{sk.color('force')}, very thick"
        pts = list(zip(phs.tolist(), ys.tolist()))
        g.curve(pts, style)
        runs.append((k, form, ys))
    for k, form, ys in runs:                    # the name of a form at the top of its curve
        top = np.flatnonzero(ys >= 0.995 * ys.max())
        best = int(top[len(top) // 2])
        p = g.at(float(phs[best]), float(ys[best]))
        found = [((p[0], p[1] + 0.08), "south"), ((p[0], p[1] - 0.15), "north")]
        room = label_size(f"${chem(form)}$")[0] / 2
        if p[0] < room + 0.35 or p[0] > w - room:       # at an end: beside the slope of the curve
            side = -1 if k else 1
            for level in (0.8, 0.65, 0.9, 0.35):
                j = int(np.argmin(np.abs(ys - level * ys.max())))
                q = g.at(float(phs[j]), float(ys[j]))
                found.insert(0 if level == 0.8 else len(found), ((q[0] + side * 0.12, q[1]), "west" if side > 0 else "east"))
        sk.place_text(found,
                      f"${chem(form)}$" if not (st and spec.asks(form)) else "?", "\\small",
                      options=sk._text_color(("path", "second", "third", "fourth", "force", "help")[k % 6]))
    if sc.crossings and not st:
        for n, k in enumerate(pka, 1):
            if not sc.ph_range[0] < k < sc.ph_range[1]:
                continue
            y = float(percentages(forms, pka, k)[n - 1])
            g.guide((k, 0), (k, y))
            sk.point(g.at(k, y), 0.055)
            sk.place_text([((g.x(k) + 0.08, 0.12), "south west"), ((g.x(k) - 0.08, 0.12), "south east"),
                           ((g.x(k) + 0.08, 0.55), "south west")], sk.pk(pka_name(n, len(pka) > 1), k), "\\small")
    for n, ph in enumerate(sc.pH, 1):
        symbol = r"\mathrm{pH}" if len(sc.pH) == 1 else rf"\mathrm{{pH}}_{n}"
        sk.segment(g.at(ph, 0), g.at(ph, 100), f"{sk.color('force')}, semithick, dash dot", register=False)
        sk.place_text([((g.x(ph), h + 0.42), "south"), ((g.x(ph) + 0.08, h + 0.42), "south west")], sk.put(symbol, ph), "\\small",
                      options=sk._text_color("force"))
        if st:
            continue
        for f, v in zip(forms, percentages(forms, pka, ph)):
            v = float(v)
            if v < 2 or wanted is not None and f not in wanted:
                continue
            p = g.at(ph, v)
            sk.point(p, 0.055, "force")
            sk.place_text([((p[0] + 0.1, p[1] + 0.03), "south west"), ((p[0] - 0.1, p[1] + 0.03), "south east"),
                           ((p[0] + 0.1, p[1] - 0.03), "north west"), ((p[0] - 0.1, p[1] - 0.03), "north east")],
                          f"${sk.n(v, 2)}\\,\\%$", "\\footnotesize", options=sk._text_color("force"))
    return sk


def facts_distribution(spec: s.AcidBaseDiagramSpec) -> Dict[str, Any]:
    sc = spec.scene
    forms, pka = sc.acid.family()
    out: Dict[str, Any] = {"forms": list(forms), "pKa": [sig(k) for k in pka]}
    if len(pka) > 1:
        out["largest_percent"] = {f: sig(float(np.max(percentages(forms, pka, np.linspace(-2, 16, 3601))[k])), 3)
                                  for k, f in enumerate(forms) if 0 < k < len(forms) - 1}
    if sc.pH:
        out["at_pH"] = [_at(forms, pka, ph) for ph in sc.pH]
    return out


# -- pKa scale -------------------------------------------------------------------------------

def _rows(sc: s.PkaScaleScene) -> List[Tuple[float, str, str]]:
    rows = []
    for item in sc.couples:
        forms, pka = item.family()
        rows += [(k, a, b) for k, a, b in zip(pka, forms, forms[1:])]
    if sc.water:
        rows += [r for r in ((0.0, "H3O^+", "H2O"), (14.0, "H2O", "HO^-")) if not any(q[1:] == r[1:] for q in rows)]
    return sorted(rows)


def _reaction(sc: s.PkaScaleScene) -> Optional[Dict[str, Any]]:
    if sc.acid is None or sc.base is None:
        return None
    rows = _rows(sc)
    same = {"OH^-": "HO^-"}
    acid, base = (same.get(known_formula(n), known_formula(n)) for n in (sc.acid, sc.base))
    one = next((r for r in rows if r[1] == acid), None)
    two = next((r for r in reversed(rows) if r[2] == base), None)
    if one is None or two is None:
        raise SpecError(f"the reaction needs couples of the scale: {'the acid ' + acid if one is None else 'the base ' + base} "
                        "is in none of them")
    if one == two:
        raise SpecError("the acid and the base are the two forms of one couple: nothing happens between them")
    return {"acid": one, "base": two, "log10_K": two[0] - one[0]}


def draw_pka_scale(spec: s.AcidBaseDiagramSpec) -> LabSketch:
    sc: s.PkaScaleScene = spec.scene
    sk = LabSketch(spec, WORDS)
    rows, r = _rows(sc), _reaction(sc)
    low, high = min(0.0, rows[0][0]), max(14.0, rows[-1][0])
    h = max(6.5, 0.62 * len(rows) * 1.2)
    row = label_size("$\\mathrm{H_2^+}$")[1] + physical(0.12)

    def y(k: float) -> float:
        return (k - low) / (high - low) * h

    # names spread out where two pKa are close
    ys = [y(k) for k, _, _ in rows]
    for _ in range(300):
        moved = False
        for i in range(len(ys) - 1):
            gap = ys[i + 1] - ys[i]
            if gap < row:
                ys[i] -= (row - gap) / 2
                ys[i + 1] += (row - gap) / 2
                moved = moved or row - gap > 1e-3
        if not moved:
            break
    lw = max(label_size(f"${chem(a)}$")[0] for _, a, _ in rows)
    rw = max(label_size(f"${chem(b)}$")[0] for _, _, b in rows)
    base_y, top_y = min(0.0, ys[0]) - 0.45, max(h, ys[-1]) + 0.5
    sk.arrow((0, base_y), (0, top_y), "thick", TIP)
    sk.write((0, top_y + 0.05), "$\\mathrm{p}K_a$", "south")
    for (k, a, b), yy in zip(rows, ys):
        sk.segment((-0.1, y(k)), (0.1, y(k)), "thick", register=False)
        for side in (-1, 1):
            sk.segment((side * 0.1, y(k)), (side * 0.45, yy), "thin", register=False)
            sk.segment((side * 0.45, yy), (side * 0.6, yy), "thin", register=False)
        hot = [r and (k, a, b) == r["acid"], r and (k, a, b) == r["base"]]
        value = "" if spec.qualitative else "?" if spec.asks(a) or spec.asks("pKa") else sk.n(k, 4 if k >= 10 else None)
        vw = label_size(f"${value}$", "\\footnotesize")[0] if value else 0.0
        sk.write((-0.7, yy), f"${chem(a)}$", "east", "path" if hot[0] else "black")
        sk.write((0.7, yy), f"${chem(b)}$", "west", "path" if hot[1] else "black")
        if value:
            sk.put_text((0.7 + rw + 0.35 + vw, yy), f"${value}$" if value != "?" else "?", "east", "\\footnotesize")
    vmax = max([label_size(f"${sk.n(k, 4)}$", "\\footnotesize")[0] for k, _, _ in rows]) if not spec.qualitative else 0.0
    sk.put_text((-0.7 - lw / 2, top_y + 0.05), rf"\textbf{{{sk.t('acids')}}}", "south", "\\small")
    sk.put_text((0.7 + rw / 2, top_y + 0.05), rf"\textbf{{{sk.t('bases')}}}", "south", "\\small")
    # the two arrows of strength
    xl, xr = -0.7 - lw - 0.45, 0.7 + rw + 0.35 + vmax + 0.35
    sk.arrow((xl, h * 0.85), (xl, h * 0.15), "semithick", SMALL_TIP)
    sk.arrow((xr, h * 0.15), (xr, h * 0.85), "semithick", SMALL_TIP)
    sk.put_text((xl - 0.08, h / 2), sk.t("stronger and stronger acid"), "south", "\\footnotesize", 90.0)
    sk.put_text((xr + 0.08, h / 2), sk.t("stronger and stronger base"), "north", "\\footnotesize", 90.0)
    if r and not spec.statement:
        ya = ys[rows.index(r["acid"])]
        yb = ys[rows.index(r["base"])]
        style = f"{sk.color('path')}, very thick"
        # the acid and the base that react, then their products
        p0 = (0.62, yb)
        p1 = (-0.62, ya)
        sk.segment(p0, p1, style, register=False)
        q, z = (-0.62, yb), (0.62, ya)
        for a, b in ((p0, q), (p1, z)):
            sk.raw(rf"\draw[{style}, -{{{TIP}}}] ({a[0]:.3f},{a[1]:.3f}) -- ({b[0]:.3f},{b[1]:.3f});")
    if r:
        left = f"{chem(r['acid'][1])} + {chem(r['base'][2])}"
        right = f"{chem(r['acid'][2])} + {chem(r['base'][1])}"
        box = sk.bounds()
        yy = box.y0 - physical(0.25)
        if not spec.statement:
            text = f"${left} \\rightleftharpoons {right}$"
            sk.put_text(((box.x0 + box.x1) / 2, yy), text, "north", "\\small")
            if not spec.qualitative:
                yy -= label_size(text)[1] + physical(0.14)
                sk.put_text(((box.x0 + box.x1) / 2, yy), f"$K = 10^{{{sk.n(r['base'][0])} - {sk.n(r['acid'][0])}}} = "
                            f"{sk.n(10 ** r['log10_K'], 2)}$", "north", "\\small")
    return sk


def facts_pka_scale(spec: s.AcidBaseDiagramSpec) -> Dict[str, Any]:
    sc = spec.scene
    out: Dict[str, Any] = {"couples": [{"acid": a, "base": b, "pKa": sig(k)} for k, a, b in _rows(sc)]}
    r = _reaction(sc)
    if r:
        out["reaction"] = {"equation": f"{r['acid'][1]} + {r['base'][2]} <=> {r['acid'][2]} + {r['base'][1]}",
                           "K": sig(10 ** r["log10_K"], 3), "log10_K": sig(r["log10_K"]),
                           "favoured": r["log10_K"] > 0}
    return out


DRAW = {"predominance": draw_predominance, "distribution": draw_distribution, "pka_scale": draw_pka_scale}
FACTS = {"predominance": facts_predominance, "distribution": facts_distribution, "pka_scale": facts_pka_scale}


@register
class AcidBaseDiagramTool(BaseTool):
    name = "acid_base_diagram"
    reads_tikz = True
    aliases = ("predominance_diagram", "species_distribution", "speciation_diagram", "pka_scale", "ph_scale")
    domain = "chemistry"
    layout_strategy = "width"
    layout_width_field = "width"
    summary = ("Acid-base diagrams: predominance domains on a pH axis, distribution curves of the forms of a polyacid with "
               "the percentages at a pH, colours of an indicator, and a pKa scale with the gamma rule and the constant of "
               "the reaction.")
    spec_model = s.AcidBaseDiagramSpec

    def to_tikz(self, spec: s.AcidBaseDiagramSpec) -> str:
        return DRAW[spec.scene.type](spec).done()

    def facts(self, spec: s.AcidBaseDiagramSpec) -> Dict[str, Any]:
        return FACTS[spec.scene.type](spec)
