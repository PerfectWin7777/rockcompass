"""The ``electrochemical_cell`` tool: galvanic cells, electrolysis, the scale of potentials."""

import itertools
from typing import Any, Dict, List, Optional, Sequence, Tuple

from ...drafting.drawing import Box
from ...drafting.scales import physical
from ...registry import register
from ...style import Ready, current, part, stack, wanted
from .._base import BaseTool
from .._chem import chem, couple_scale, renamed
from .._glassware import Bench
from .._physics import factor, label_size
from .._redox import Couple, equation_math, half_equation
from . import engine as e
from . import schema as s

Point = Tuple[float, float]
VOLT = r"\mathrm{V}"
WORDS = {"anode": "anode", "cathode": "cathode", "salt bridge": "pont salin", "porous wall": "paroi poreuse", "oxidants": "oxydants",
         "reductants": "réducteurs", "stronger and stronger oxidant": "oxydant de plus en plus fort",
         "stronger and stronger reductant": "réducteur de plus en plus fort", "molten": "fondu", "generator": "générateur",
         "dilute": "diluée", "oxidation": "oxydation", "reduction": "réduction"}
ARROW = "Stealth[length=1.9mm,width=1.4mm]"


class CellBench(Bench):
    middle: Optional[float] = None                       # the abscissa that parts the wire of the left electrode from the other

    def stroke(self, a: Point, b: Point, *args: Any, **options: Any) -> None:
        side = "" if self.middle is None or stack()[-1:] != ("wires",) else "wire_left" if a[0] + b[0] < 2 * self.middle else "wire_right"
        with part(side):
            super().stroke(a, b, *args, **options)

    def way(self, a: Point, b: Point, text: str, role: str, side: str, name: str) -> None:
        """A small arrow beside a wire, with its name."""
        with part("arrows", f"{name}_arrows"):
            self._way(a, b, text, role, side, name)

    def _way(self, a: Point, b: Point, text: str, role: str, side: str, name: str) -> None:
        self.raw(rf"\draw[{self.color(role)}, semithick, -{{{ARROW}}}] ({a[0]:.3f},{a[1]:.3f}) -- ({b[0]:.3f},{b[1]:.3f});")
        self._register([a, b])
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        g = physical(0.08)
        spots = {"above": ((m[0], m[1] + g), "south"), "below": ((m[0], m[1] - g), "north"),
                 "left": ((m[0] - g, m[1]), "east"), "right": ((m[0] + g, m[1]), "west")}
        with part("labels", f"{name}_labels"):
            self.place_text([spots[side], *[v for k, v in spots.items() if k != side]], text, "\\small", options=self._text_color(role))

    def sign(self, p: Point, plus: bool) -> None:
        with part("signs", "sign_plus" if plus else "sign_minus"):
            self._sign(p, plus)

    def _sign(self, p: Point, plus: bool) -> None:
        color = "black" if self.mono else ("red!75!black" if plus else "blue!65!black")
        f = factor()
        r = 0.08 * f
        self.raw(rf"\draw[{color}, thick] ({p[0]:.3f},{p[1]:.3f}) circle ({0.15 * f:.4g});")
        self.raw(rf"\draw[{color}, thick] ({p[0] - r:.3f},{p[1]:.3f}) -- ({p[0] + r:.3f},{p[1]:.3f});")
        if plus:
            self.raw(rf"\draw[{color}, thick] ({p[0]:.3f},{p[1] - r:.3f}) -- ({p[0]:.3f},{p[1] + r:.3f});")
        self.texts.append(Box(p[0] - 0.17, p[1] - 0.17, p[0] + 0.17, p[1] + 0.17))

    def column(self, x: float, y: float, lines: List[str], font: str = "\\small", names: Sequence[str] = ()) -> float:
        """Lines of text centred on ``x``, downwards; returns the last height."""
        for text, name in itertools.zip_longest(lines, names[:len(lines)], fillvalue=""):
            if text:
                with part(name):
                    self.put_text((x, y), text, "north", font)
                y -= label_size(text, font)[1] + physical(0.12)
        return y


def _solution_ions(cell: s.HalfCell, c: Couple) -> List[str]:
    if cell.solution:
        try:
            return e.ions_of(cell.solution)
        except Exception:
            return []
    if c.metal:
        return [c.ox]
    return [i for i in (c.ox, c.red) if i not in e.GASES and i != "H2O"] + (["H^+"] if c.h else [])


def draw_galvanic(spec: s.ElectrochemicalCellSpec) -> CellBench:
    sc: s.GalvanicScene = spec.scene
    sk = CellBench(spec, WORDS)
    o = e.galvanic(spec)
    st, show = spec.statement, sc.show
    w = spec.width
    bw = min(4.0, 0.31 * w)
    cl, cr = bw / 2 + 0.5, w - bw / 2 - 0.5
    bh, level = 3.1, 2.25
    cells = o["cells"]
    asked = [f"{side}.concentration" in spec.unknown or st and o["computed"] == k for k, side in enumerate(("left", "right"))]
    plus = o["plus"]
    sides = ("left", "right")
    porous = sc.separator == "porous"
    tints = []
    for h, c in zip(cells, o["couples"]):
        found = next((i for i in _solution_ions(h, c) if sk.liquid(i) != sk.liquid("?")), None)
        tints.append(sk.liquid(found) if found and not sk.mono else sk.liquid("colourless"))
    if porous:
        x0, x1, mid = 1.2, w - 1.2, w / 2
        cl, cr = (x0 + mid) / 2, (x1 + mid) / 2
        for a, b, t, name in ((x0, mid, tints[0], "solution_left"), (mid, x1, tints[1], "solution_right")):
            sk.beaker((a + b) / 2, 0, b - a, bh, level, t, wall=False, names=("", name))
        with part("glassware", "tank"):
            sk.glass([(x0 - 0.16, bh + 0.05), (x0, bh - 0.1), (x0, 0), (x1, 0), (x1, bh - 0.1), (x1 + 0.16, bh + 0.05)])
        with part("junction", "porous_wall"):
            sk.raw(rf"\fill[black!12] ({mid - 0.1:.3f},0) rectangle ({mid + 0.1:.3f},{bh - 0.15:.3f});")
            for d in (-0.1, 0.1):
                sk.segment((mid + d, 0), (mid + d, bh - 0.15), "black!75, semithick, dashed")
        ex = (x0 + 0.9, x1 - 0.9)
    else:
        for x, t, side in ((cl, tints[0], "left"), (cr, tints[1], "right")):
            sk.beaker(x, 0, bw, bh, level, t, names=(f"beaker_{side}", f"solution_{side}"))
        ex = (cl - 0.22 * bw, cr + 0.22 * bw)
    top, wire = bh + 0.75, bh + 2.35
    sk.middle = w / 2
    # the wire and what it holds
    with part("signs"):
        large = max(1.0, factor())
    kinds = {"voltmeter": "meter:V", "ammeter": "meter:A", "resistor": "resistor", "lamp": "lamp", "motor": "meter:M"}
    with part("circuit", "wires"):
        sk.stroke((ex[0], top), (ex[0], wire))
        sk.stroke((ex[1], top), (ex[1], wire))
    with part("circuit"):
        sk.element(kinds[sc.load], (ex[0], wire), (ex[1], wire))
    for k, (h, c, x) in enumerate(zip(cells, o["couples"], ex)):
        metal = c.red if c.metal else e.material(h.electrode or "Pt")
        gas = c.red if c.red in e.GASES else c.ox if c.ox in e.GASES else None
        sk.electrode(x, 0.45, top, metal, 0.42 if metal != "C" else 0.3, f"electrode_{sides[k]}")
        out = -1 if k == 0 else 1
        with part("labels", "electrode_names", f"electrode_{sides[k]}_name"):
            sk.place_text([((x + out * 0.32, top - 0.22), "east" if out < 0 else "west")], renamed(f"${chem(metal)}$", "electrodes", f"electrode_{sides[k]}"), "\\small")
        if gas:                                        # a bell that brings the gas on the electrode
            g0, g1 = x - 0.42, x + 0.42
            with part("glassware", "bells"):
                sk.glass([(g0, 0.35), (g0, bh + 0.25), (x - 0.21, bh + 0.45)])
                sk.glass([(g1, 0.35), (g1, bh + 0.25), (x + 0.21, bh + 0.45)])
            inlet = bh + 0.13
            with part("arrows", "gas_arrows"):
                sk.arrow((x + out * 1.15, inlet), (x + out * 0.44, inlet), "semithick", ARROW)
            text = f"${chem(gas)}$" + (f" (${sk.n(h.pressure)}\\,\\mathrm{{bar}}$)" if not spec.qualitative else "")
            with part("labels", "gas_names"):
                sk.place_text([((x + out * 1.15, inlet + 0.06), "south"), ((x + out * 1.38, inlet), "west" if out > 0 else "east")], text, "\\footnotesize")
            sk.bubbles(x + (0.15 if out < 0 else -0.15), 0.5, level - 0.1, 0.12, -out, f"bubbles_{sides[k]}")
        if not st and wanted("signs", show.polarity):
            sk.sign((x + out * (0.15 + 0.15 * large), top + 0.22), k == plus)
        if not st and wanted("role_names", show.names, "labels"):
            word = "cathode" if k == plus else "anode"
            with part("labels", "role_names", word):
                sk.place_text([((x + out * (0.25 + 0.3 * large), top + 0.22), "west" if out > 0 else "east"),
                               ((x + out * 0.1, top + 0.75), "west" if out > 0 else "east")], sk.t(word), "\\small")
    # what moves in the wire: electrons from the - to the +
    if not st:
        a, b = (ex[0], ex[1]) if plus == 1 else (ex[1], ex[0])
        way = 1 if b > a else -1
        half = (ex[1] - ex[0]) / 2                     # from an electrode to the symbol in the middle of the wire
        length = min(0.13 * w, 0.8 * half - 0.4)
        start = max(0.12, min(0.12 * w, half - 0.45 - length))
        if wanted("electron_arrows", show.electrons, "arrows"):
            x = a + way * start
            sk.way((x, wire + 0.18), (x + way * length, wire + 0.18), f"${chem('e^-')}$", "minus", "above", "electron")
        if wanted("current_arrows", show.current, "arrows"):
            x = b - way * start
            sk.way((x, wire + 0.18), (x - way * length, wire + 0.18), "$I$", "current", "above", "current")
    # the bridge
    ions_shown = wanted("ions", show.ions)
    dissolved = [[f"${chem(i)}$" for i in _solution_ions(h, c)[:3]] for h, c in zip(cells, o["couples"])] if ions_shown else [[], []]
    bx0, bx1, t = cl + 0.26 * bw, cr - 0.26 * bw, 0.34
    clear = bx0 - t / 2 - ex[0] - (0.42 if any(c.red in e.GASES or c.ox in e.GASES for c in o["couples"]) else 0.22)
    beside = porous or all(label_size(i)[0] + 0.1 < clear and 0.95 + label_size(i)[0] / 2 < bx0 - t / 2 - ex[0] for i in sum(dissolved, []))
    if not porous:
        y0, y1 = 0.95 if beside else 1.4, bh + 0.65
        r = 0.35
        outer = [(bx0 - t / 2, y0), (bx0 - t / 2, y1 - r), (bx0 - t / 2 + r, y1), (bx1 + t / 2 - r, y1), (bx1 + t / 2, y1 - r), (bx1 + t / 2, y0)]
        inner = [(bx1 - t / 2, y0), (bx1 - t / 2, y1 - t - 0.1), (bx1 - t / 2 - 0.1, y1 - t), (bx0 + t / 2 + 0.1, y1 - t),
                 (bx0 + t / 2, y1 - t - 0.1), (bx0 + t / 2, y0)]
        with part("junction", "bridge"):
            sk.fill(outer + inner, "black!8" if sk.mono else "yellow!22")
            sk.glass(outer)
            sk.glass(inner)
        for x in (bx0, bx1):                           # the porous plugs
            with part("junction", "bridge_plugs"):
                sk.raw(rf"\fill[black!55] ({x - t / 2:.3f},{y0:.3f}) rectangle ({x + t / 2:.3f},{y0 + 0.14:.3f});")
        xm = (bx0 + bx1) / 2
        room = bx1 - bx0 - t
        text = f"{sk.t('salt bridge')} (${chem(sc.bridge)}$)"
        text = renamed(text, "bridge")
        lines = [text] if isinstance(text, Ready) or label_size(text)[0] < room + 0.8 else [sk.t("salt bridge"), f"(${chem(sc.bridge)}$)"]
        yy, under = y1 + physical(0.1), 0.0
        with part("labels", "bridge_name"):
            if current(kind="text").get("label_position") == "below":      # under the tube, above the ions that cross it
                under = sum(label_size(line)[1] + physical(0.05) for line in lines)
                yy = y1 - t - under - physical(0.05)
            for line in reversed(lines):
                sk.put_text((xm, yy + (label_size(line)[1] if under else 0.0)), line, "south", "\\small")
                yy += label_size(line)[1] + physical(0.05)
        if ions_shown and not st:
            try:
                ions = e.ions_of(sc.bridge)
            except Exception:
                ions = []
            y = y1 - t - 0.32 - under
            gap = (cr - cl - bw) / 2 - 0.22                    # to the lip of a beaker
            wide = gap > 0.95
            for ion in ions[:2]:
                toward = 1 if (e.charge_of(ion) > 0) == (plus == 1) else -1
                a = xm + toward * 0.06 * room if wide else xm - toward * min(0.3, gap)
                sk.way((a, y), (a + toward * min(0.9, 0.32 * room, gap - 0.06 * room if wide else 2 * min(0.3, gap)), y), f"${chem(ion)}$", "help", "below", "bridge_ion")
                if not wide:
                    y -= 0.75
    else:
        with part("labels", "wall_name"):
            sk.place_text([((w / 2, -0.12), "north")], renamed(sk.t("porous wall"), "porous_wall"), "\\small")
        if ions_shown and not st:
            inner = []
            for h, c in zip(cells, o["couples"]):
                inner += [i for i in _solution_ions(h, c) if e.charge_of(i) < 0][:1]
            if inner:
                toward = -1 if plus == 1 else 1
                a, b = w / 2 - toward * 0.5, w / 2 + toward * 0.5
                sk.way((a, 0.75), (b, 0.75), "", "help", "above", "bridge_ion")
                with part("arrows", "bridge_ion_arrows", "labels", "bridge_ion_labels"):
                    sk.place_text([((a - toward * 0.06, 0.75), "west" if toward < 0 else "east")], f"${chem(inner[0])}$", "\\small",
                                  options=sk._text_color("help"))
    # the ions in the beakers
    def ion_name(k: int, p: Point, ion: str) -> None:
        with part("labels", "ions", f"ions_{sides[k]}"):
            sk.put_text(p, ion, "center", "\\small", 0.0, "fill=none")

    for k, (names, x) in enumerate(zip(dissolved, ex)):
        into = 1 if k == 0 else -1
        if beside:
            for n, ion in enumerate(names):
                ion_name(k, (x + into * (0.95 if not porous else 1.15), 1.75 - 0.55 * n), ion)
            continue
        # under the end of the bridge, side by side or one under the other
        gas = any(q in e.GASES for q in (o["couples"][k].red, o["couples"][k].ox))
        near, wall = x + into * (0.42 if gas else 0.22), (cl if k == 0 else cr) + into * bw / 2
        room = abs(wall - near)
        wide = [label_size(i)[0] for i in names]
        if sum(wide) + 0.12 * (len(names) + 1) < room:
            step = (room - sum(wide)) / (len(names) + 1)
            at = near
            for ion, u in zip(names, wide):
                ion_name(k, (at + into * (step + u / 2), 0.7), ion)
                at += into * (step + u)
        else:
            for n, ion in enumerate(names):
                ion_name(k, ((near + wall) / 2, 1.05 - 0.45 * n), ion)
    # under each beaker: concentrations, potentials, half-equations
    ends, columns, called = [], [], []
    potentials, equations = wanted("potentials", show.potentials), not st and wanted("half_equations", show.equations)
    for k, (h, c, x) in enumerate(zip(cells, o["couples"], (cl, cr))):
        lines, kinds_ = [], []
        if not spec.qualitative:
            if c.ox not in e.GASES and c.ox not in ("H^+", "H2O"):
                name = f"[{chem(c.ox)}]"
                lines.append(f"${name} = \\,?$" if asked[k] and st or asked[k] and o["computed"] != k else sk.put(name, h.concentration, spec.molar))
            if not c.metal and c.red not in e.GASES and c.red != "H2O":
                lines.append(sk.put(f"[{chem(c.red)}]", h.reduced_concentration, spec.molar))
            if c.h or c.ox == "H^+":
                lines.append(sk.put(r"\mathrm{pH}", h.pH))
            kinds_ = ["concentrations"] * len(lines)
            if potentials:
                lines.append(sk.put(rf"E^\circ({chem(c.ox)}/{chem(c.red)})", c.e0, VOLT, 4))
                kinds_.append("potentials")
        if equations:
            lines.append(f"${half_equation(c, 'red' if k == plus else 'ox')}$")
            kinds_.append("half_equations")
        columns.append(lines)
        called.append(kinds_)
    need = max([(label_size(a)[0] + label_size(b)[0]) / 2 for a, b in itertools.zip_longest(*columns, fillvalue="")] + [0.0]) + 0.3
    spread = max(0.0, need - (cr - cl)) / 2                  # two long lines side by side
    for x, lines, names in ((cl - spread, columns[0], called[0]), (cr + spread, columns[1], called[1])):
        ends.append(sk.column(x, -0.2 - (0.45 if porous else 0.0), lines, names=names))
    y = min(ends)
    if not st and wanted("notation", show.notation):
        with part("notation"):
            y = sk.below(f"$\\ominus\\; {e.cell_notation(o, sc)} \\;\\oplus$", y, 0.12)
    left, right = o["equation"]
    if not o["same"] and not st and wanted("equation", show.equations):
        with part("equation"):
            y = sk.below(f"${equation_math(left, right)}$", y, 0.12)
    if sc.current and not spec.qualitative:
        sk.data(sk.put("I", sc.current, r"\mathrm{A}"), sk.put("t", sc.duration, r"\mathrm{s}") if sc.duration else "")
    if sc.emf and not spec.qualitative:
        sk.data(sk.put("E", sc.emf, VOLT, 4))
        if o["computed"] is not None:
            sk.answer(f"[{chem(o['couples'][o['computed']].ox)}]", cells[o["computed"]].concentration, spec.molar)
    elif not any(asked) and not spec.asks("E"):              # two decimals at least: 1.10 V
        sk.results.append(f"$E = {sk.fixed(o['emf'], spec.digits - 1 if abs(o['emf']) >= 1 else spec.digits)}\\,{VOLT}$")
    for row in o["facts"].get("changes", []):
        if "mass_g" in row:
            sk.answer(rf"\Delta m_{{\mathrm{{{row['species']}}}}}", row["mass_g"], r"\mathrm{g}")
    return sk


# -- electrolysis ----------------------------------------------------------------------------

def draw_electrolysis(spec: s.ElectrochemicalCellSpec) -> CellBench:
    sc: s.ElectrolysisScene = spec.scene
    sk = CellBench(spec, WORDS)
    o = e.electrolysis(spec)
    st, show = spec.statement, sc.show
    w = min(spec.width, 11.0)
    x0 = w / 2
    gap = 0.17 * w
    ex = (x0 - gap, x0 + gap)
    sk.middle = x0
    found = next((i for i in o["ions"] if sk.liquid(i) != sk.liquid("?")), None)
    tint = sk.liquid(found) if found and not sk.mono else sk.liquid("colourless")
    if sc.molten and not sk.mono:
        tint = "orange!20"
    gases = [c.ox if c.ox in e.GASES and way == "ox" else c.red if c.red in e.GASES and way == "red" else None
             for c, way in ((o["anode"], "ox"), (o["cathode"], "red"))]
    tubes = sc.vessel == "tubes"
    bw, bh, level = 0.62 * w, 3.3, 2.5
    if tubes:
        bh, level = 2.6, 1.7
        sk.beaker(x0, 0, bw, bh, level, tint, names=("vessel", "solution"))
        volumes = [next((v for kind, name, v in o["products"] if kind == "V" and name == g), None) if g else None for g in gases]
        if not any(volumes):                              # the shares of the reaction
            left, right = o["equation"]
            volumes = [right.get(g) if g else None for g in gases]
        top_volume = max([v for v in volumes if v] or [1.0])
        for k, (x, metal, gas, v) in enumerate(zip(ex, o["metals"], gases, volumes)):
            a, b, t0, t1 = x - 0.33, x + 0.33, 0.95, 5.4
            high = 0.0 if st or not v else 2.9 * v / top_volume
            with part("contents", "solutions", "solution"):
                sk.fill([(a, t0), (b, t0), (b, t1 - high), (a, t1 - high)], tint)
            with part("glassware", "tubes", ("tube_left", "tube_right")[k]):
                sk.glass([(a, t0), (a, t1), (b, t1), (b, t0)])
            if high:
                with part("contents", "solutions", "solution", "surfaces"):
                    sk.line([(a, t1 - high), (b, t1 - high)], "black!55, thin", register=False)
            for m in range(1, 9):
                with part("graduations"):
                    sk.segment((b, t1 - 0.4 * m), (b - 0.14, t1 - 0.4 * m), "black!60, very thin", register=False)
            sk.electrode(x, 0.0, 1.35, metal, 0.12, ("electrode_left", "electrode_right")[k])
            sk.bubbles(x, 1.4, min(t1 - high - 0.1, 3.2), 0.12, 1 if k else -1, ("bubbles_left", "bubbles_right")[k]) if gas and not st else None
            if gas and not st:
                out = -1 if k == 0 else 1
                with part("labels", "gas_names"):
                    sk.place_text([((x + out * 0.45, t1 - 0.3), "west" if out > 0 else "east")], f"${chem(gas)}$", "\\small")
        wire = -1.5
        with part("circuit"):
            with part("wires"):
                for x in ex:
                    sk.stroke((x, 0.0), (x, wire))
            sk.element("battery", (ex[0], wire), (ex[1], wire))
        ends_y = wire
    else:
        sk.beaker(x0, 0, bw, bh, level, tint, names=("vessel", "solution"))
        top, wire = bh + 0.6, bh + 1.95
        for k, (x, metal, gas) in enumerate(zip(ex, o["metals"], gases)):
            sk.electrode(x, 0.5, top, metal, 0.42 if metal not in ("C", "Pt") else 0.28, ("electrode_left", "electrode_right")[k])
            with part("circuit", "wires"):
                sk.stroke((x, top), (x, wire))
            if gas and not st:
                side = 1 if k == 0 else -1
                sk.bubbles(x + side * 0.16, 0.6, level - 0.1, 0.16, side, ("bubbles_left", "bubbles_right")[k])
        with part("circuit"):
            sk.element("battery", (ex[0], wire), (ex[1], wire))
        ends_y = -0.05
    outs = (-1, 1)
    with part("signs"):
        large = max(1.0, factor())
    for k, (x, out, metal) in enumerate(zip(ex, outs, o["metals"])):
        y = (0.45 if tubes else bh + 0.38)
        with part("labels", "electrode_names", ("electrode_left_name", "electrode_right_name")[k]):
            sk.place_text([((x + out * 0.3, y) if not tubes else (x + out * 0.1, -0.35), "west" if out > 0 else "east")], renamed(f"${chem(metal)}$", "electrodes", ("electrode_left", "electrode_right")[k]), "\\small")
        base = (bh + 0.85) if not tubes else -0.85
        if wanted("signs", show.polarity):
            sk.sign((x + out * (0.15 + 0.15 * large), base), k == 0)
        if not st and wanted("role_names", show.names, "labels"):
            with part("labels", "role_names", "anode" if k == 0 else "cathode"):
                sk.place_text([((x + out * (0.25 + 0.3 * large), base), "west" if out > 0 else "east")], sk.t("anode" if k == 0 else "cathode"), "\\small")
    if not st:
        d = 0.18
        up = -1 if tubes else 1
        side = "below" if tubes else "above"
        # the current leaves the + of the generator and enters by the anode; electrons go the other way
        if wanted("current_arrows", show.current, "arrows"):
            sk.way((x0 - 0.35 * gap, wire + up * d), (x0 - 0.85 * gap, wire + up * d), "$I$", "current", side, "current")
        if wanted("electron_arrows", show.electrons, "arrows"):
            sk.way((x0 + 0.35 * gap, wire + up * d), (x0 + 0.85 * gap, wire + up * d), f"${chem('e^-')}$", "minus", side, "electron")
    if wanted("ions", show.ions):
        y = level - 0.55 if not tubes else 0.62
        shown = list(o["ions"])
        plus = [i for i in shown if e.charge_of(i) > 0]
        minus = [i for i in shown if e.charge_of(i) < 0]
        if st:
            with part("labels", "ions"):
                sk.put_text((x0, y), "\\quad ".join(f"${chem(i)}$" for i in plus + minus), "center", "\\small", 0.0, "fill=none")
        elif tubes:
            for ions, way in ((minus, -1), (plus, 1)):
                if ions:
                    sk.way((x0 + way * 0.08 * w * 0.3, y), (x0 + way * (gap - 0.5), y), f"${chem(ions[0])}$", "help", "above", "ion")
        else:
            for ion in plus:
                sk.way((x0 - 0.35, y), (x0 + 0.45, y), f"${chem(ion)}$", "plus", "above", "ion")
                y -= 0.72
            for ion in minus:
                sk.way((x0 + 0.35, y), (x0 - 0.45, y), f"${chem(ion)}$", "minus", "above", "ion")
                y -= 0.72
    # under the vessel
    name = f"${chem(e.known_formula(sc.electrolyte))}$" + (f" ({sk.t('molten')})" if sc.molten else "")
    yy = ends_y - physical(0.15) if not tubes else min(sk.bounds().y0, wire - 0.5)
    if tubes:
        with part("labels", "electrolyte"):
            sk.place_text([((x0 + bw / 2 + 0.15, 0.9), "west")], name, "\\small")
    else:
        with part("labels"):
            yy = sk.column(x0, yy, [name], names=["electrolyte"])
    if not st and wanted("half_equations", show.equations):
        for k, (x, c, way) in enumerate(((x0 - 0.27 * w, o["anode"], "ox"), (x0 + 0.27 * w, o["cathode"], "red"))):
            text = f"${half_equation(c, way)}$"
            wide = label_size(text)[0]
            if wide > 0.5 * w:                          # one under the other
                yy = sk.column(x0, yy, [f"{sk.t('anode' if k == 0 else 'cathode')}{sk.colon} {text}"], names=["half_equations"])
            else:
                last = sk.column(x, yy, [text], names=["half_equations"])
                yy = last if k else yy
        left, right = o["equation"]
        if not o["same"]:
            with part("equation"):
                sk.below(f"${equation_math(left, right)}$", sk.bounds().y0, 0.12)
    if sc.current:
        sk.data(sk.put("I", sc.current, r"\mathrm{A}"), sk.put("t", sc.duration, r"\mathrm{s}") if sc.duration else "",
                sk.put("V_m", sc.molar_volume, r"\mathrm{L/mol}") if any(p[0] == "V" for p in o["products"]) and sc.duration else "")
    for kind, species, value in o["products"]:
        if kind == "V":
            litres = value >= 1
            sk.answer(rf"V({chem(species)})", value if litres else 1e3 * value, r"\mathrm{L}" if litres else r"\mathrm{mL}")
        else:
            sk.answer(rf"\Delta m_{{\mathrm{{{species}}}}}" if kind == "-m" else rf"m({chem(species)})", -value if kind == "-m" else value,
                      r"\mathrm{g}")
    return sk


# -- scale of potentials ---------------------------------------------------------------------

def draw_scale(spec: s.ElectrochemicalCellSpec) -> Bench:
    sk = Bench(spec, WORDS)
    o = e.scale(spec)
    rows = o["rows"]
    low, high = min(0.0, rows[0][0]), max(0.0, rows[-1][0])
    y = couple_scale(sk, rows, o["pair"], r"$E^\circ$" + (r" ($\mathrm{V}$)" if not spec.qualitative else ""), (low, high),
                     ("oxidants", "reductants"), (("stronger and stronger oxidant", 1), ("stronger and stronger reductant", -1)), "E0",
                     lambda v: sk.fixed(v, 2 if spec.digits <= 3 else 3), spec.scene.direction == "down")
    if o["pair"] and not spec.statement:
        with part("equation"):
            y = sk.below(f"${equation_math(*o['equation'])}$", y)
        if not spec.qualitative:
            a, b = (sk.fixed(p[0], 2 if spec.digits <= 3 else 3) for p in o["pair"])
            gap = round(o["pair"][0][0], 2) - round(o["pair"][1][0], 2) if spec.digits <= 3 else o["gap"]
            b = f"({b})" if o["pair"][1][0] < 0 else b
            sk.below(f"$\\Delta E^\\circ = {a} - {b} = {sk.fixed(gap, 2 if spec.digits <= 3 else 3)}\\,{VOLT}$", y)
            if abs(o["log"]) < 300:
                sk.answer("K", 10.0 ** o["log"], "", 2)
    return sk


DRAW = {"galvanic": draw_galvanic, "electrolysis": draw_electrolysis, "potential_scale": draw_scale}
SOLVE = {"galvanic": e.galvanic, "electrolysis": e.electrolysis, "potential_scale": e.scale}


@register
class ElectrochemicalCellTool(BaseTool):
    name = "electrochemical_cell"
    reads_tikz = True
    aliases = ("galvanic_cell", "voltaic_cell", "daniell_cell", "electrolysis", "electrolytic_cell", "redox_scale", "potential_scale")
    domain = "chemistry"
    layout_strategy = "width"
    layout_clear_labels = True
    layout_width_field = "width"
    summary = ("Electrochemistry: galvanic cells with their salt bridge, polarity, electrons, half-equations and emf (Nernst), "
               "electrolysis with its products and Faraday's law, and the scale of standard potentials with the gamma rule.")
    spec_model = s.ElectrochemicalCellSpec

    def to_tikz(self, spec: s.ElectrochemicalCellSpec) -> str:
        return DRAW[spec.scene.type](spec).done()

    def facts(self, spec: s.ElectrochemicalCellSpec) -> Dict[str, Any]:
        return SOLVE[spec.scene.type](spec)["facts"]
