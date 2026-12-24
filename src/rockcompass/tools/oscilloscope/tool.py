"""The ``oscilloscope`` tool: a graticule of 10 by 8 divisions, its signals, settings and readings."""

import math
from typing import Any, Dict, List, Tuple

from ...registry import register
from ...style import current, part, restored, wanted
from .._physics import PhysicsTool, Sketch
from .engine import screen, wave
from .schema import OscilloscopeSpec

JUMPS = {"square": (0.0, 0.5), "sawtooth": (0.5,)}
ROLES = ("path", "second")


@register
class OscilloscopeTool(PhysicsTool):
    name = "oscilloscope"
    reads_tikz = True
    aliases = ("scope", "oscillogram", "oscillograph", "lissajous")
    domain = "physics"
    layout_strategy = "width"
    layout_width_field = "width"
    summary = ("The screen of an oscilloscope with one or two signals (sine, square, triangle, sawtooth, rectified), its "
               "sensitivities and time base, the period, peak and phase shift read on it, or a Lissajous figure.")
    spec_model = OscilloscopeSpec

    def values(self, spec: OscilloscopeSpec) -> Dict[str, Any]:
        return screen(spec)["facts"]

    def figure(self, spec: OscilloscopeSpec) -> str:
        sk = Sketch(spec)
        o = screen(spec)
        d = (spec.width - 0.3) / 10
        with part("screen"):
            self._graticule(sk, d)
        if not wanted("signals", spec.show.trace, "curves"):
            pass
        elif spec.mode == "xy":
            self._lissajous(sk, spec, o, d)
        else:
            self._signals(sk, spec, o, d)
        self._texts(sk, spec, o, d)
        return sk.done()

    @staticmethod
    def _graticule(sk: Sketch, d: float) -> None:
        sk.tint((-5 * d, -4 * d), (5 * d, 4 * d), "zone")
        light = "black!28" if sk.mono else "gray!55"
        with part("grid"):
            for k in range(-4, 5):
                sk.segment((k * d, -4 * d), (k * d, 4 * d), f"{light}, very thin", register=False)
            for k in range(-3, 4):
                sk.segment((-5 * d, k * d), (5 * d, k * d), f"{light}, very thin", register=False)
        with part("axes"):
            for a, b in (((-5 * d, 0), (5 * d, 0)), ((0, -4 * d), (0, 4 * d))):
                sk.segment(a, b, "black!70, thin", register=False)
        with part("graduations"):
            for k in range(-25, 26):
                sk.segment((0.2 * k * d, -0.05), (0.2 * k * d, 0.05), "black!70, very thin", register=False)
            for k in range(-20, 21):
                sk.segment((-0.05, 0.2 * k * d), (0.05, 0.2 * k * d), "black!70, very thin", register=False)
        if current().get("show") is False:
            return
        with restored(()), part("frame"):                    # drawn last: the colour of the screen stays under the grid
            sk.line([(-5 * d, -4 * d), (5 * d, -4 * d), (5 * d, 4 * d), (-5 * d, 4 * d)], "black, thick", closed=True)

    @staticmethod
    def _value(c: Dict[str, Any], turns: float) -> float:
        """The signal in divisions, its position included."""
        s = c["spec"]
        return (s.offset + c["peak"] * wave(s.shape, turns)) / c["volts"] + s.position

    def _signals(self, sk: Sketch, spec: OscilloscopeSpec, o: Dict[str, Any], d: float) -> None:
        base = o["base"]
        tops: List[Tuple[float, float]] = []
        for k, c in enumerate(o["channels"]):
            s = c["spec"]

            def turns(x: float, c: Dict[str, Any] = c, s: Any = s) -> float:
                return x * base * c["f"] + s.phase / 360

            with part("signals", f"signal_{k + 1}", family=("curves",)):
                xs = [-5 + 10 * i / 800 for i in range(801)]
                for jump in JUMPS.get(s.shape, ()):
                    n0, n1 = math.floor(turns(-5)) - 1, math.ceil(turns(5)) + 1
                    for n in range(n0, n1):
                        x = (n + jump - s.phase / 360) / (base * c["f"])
                        xs += [x - 1e-7, x + 1e-7]
                run: List[Tuple[float, float]] = []
                for x in sorted(x for x in xs if -5 <= x <= 5):
                    y = self._value(c, turns(x))
                    if -4 <= y <= 4:
                        run.append((x * d, y * d))
                    elif run:
                        sk.path(run, ROLES[k] if not sk.mono else "black", "very thick", "" if not (sk.mono and k) else "dashed")
                        run = []
                if len(run) > 1:
                    sk.path(run, ROLES[k] if not sk.mono else "black", "very thick", "" if not (sk.mono and k) else "dashed")
                if s.shape in ("sine", "triangle"):
                    # the maximum nearest to the middle of the screen
                    n = round(turns(0) - 0.25)
                    tops.append(((n + 0.25 - s.phase / 360) / (base * c["f"]), self._value(c, 0.25)))
                with part("zero_marks"):
                    if s.position:
                        sk.segment((-5 * d - 0.12, s.position * d), (-5 * d, s.position * d), f"{sk.color(ROLES[k])}, thick",
                                   register=False)
        if not wanted("measures", spec.show.measures, "dimensions") or spec.statement or not tops:
            return
        with part("measures"):
            c = o["channels"][0]
            if c["spec"].shape not in ("sine", "triangle"):
                return
            period = 1 / c["f"] / base
            x, y = tops[0]
            a, b = (x - period, x) if x - period > -5 else (x, x + period)
            zero = c["spec"].offset / c["volts"] + c["spec"].position
            level = max(min(y, 4.0), -4.0)
            if b <= 5 and level > 3.5:                       # no room above the maxima: between two rises through zero
                sk.measure(((a - period / 4 + (period if a - period / 4 < -5 else 0)) * d, zero * d),
                           ((b - period / 4 + (period if a - period / 4 < -5 else 0)) * d, zero * d), "$T$")
            elif b <= 5:
                up = min(level + 0.32, 3.8)
                for q in (a, b):
                    with part("dimensions", "extension_lines"):
                        sk.segment((q * d, level * d), (q * d, up * d + 0.06), "black, very thin", register=False)
                sk.measure((a * d, up * d), (b * d, up * d), "$T$")
            q = b if b < 4.5 else a
            sk.measure((q * d, zero * d), (q * d, level * d), "$U_m$", "right")
            both = all(current("signals", f"signal_{k}").get("show") is not False for k in (1, 2))
            if len(tops) == 2 and both and o["shift"] and abs(o["shift"]) < 179:
                x2, y2 = tops[1]
                n = round((x2 - x) / period)
                x2 -= n * period
                low = min(zero, 0) - 0.55
                ea, eb = sorted((x, x2))
                # between the two rises through zero, a quarter of a period before the maxima
                ea, eb = ea - period / 4, eb - period / 4
                if ea > -5:
                    for q in (ea, eb):
                        with part("dimensions", "extension_lines"):
                            sk.segment((q * d, zero * d), (q * d, (low - 0.1) * d), "black, very thin", register=False)
                    sk.measure((ea * d, low * d), (eb * d, low * d), r"$\Delta t$")

    def _lissajous(self, sk: Sketch, spec: OscilloscopeSpec, o: Dict[str, Any], d: float) -> None:
        a, b = o["channels"]
        ratio = b["f"] / a["f"]
        # as many turns of channel 1 as it takes to close the curve
        turns = next((n for n in range(1, 13) if abs(n * ratio - round(n * ratio)) < 1e-6), 12)
        with part("signals", "lissajous", family=("curves",)):
            run = []
            for i in range(400 * turns + 1):
                t = i / 400
                x, y = self._value(a, t + a["spec"].phase / 360), self._value(b, t * ratio + b["spec"].phase / 360)
                if abs(x) <= 5 and abs(y) <= 4:
                    run.append((x * d, y * d))
                elif run:
                    sk.path(run, "path")
                    run = []
            if len(run) > 1:
                sk.path(run, "path")

    @staticmethod
    def _texts(sk: Sketch, spec: OscilloscopeSpec, o: Dict[str, Any], d: float) -> None:
        names = []
        for k, c in enumerate(o["channels"]):
            role = ROLES[k] if spec.mode == "time" else "black"
            name = f"$Y_{k + 1}$" if spec.mode == "time" else ("$X$", "$Y$")[k]
            if c["spec"].label:
                name += f": {sk.name(c['spec'].label)}"
            names.append((name, role))
        named = any(c["spec"].label for c in o["channels"])
        if wanted("channel_names", spec.show.names) and (named or len(names) > 1 and spec.mode == "time"):
            x = -5 * d
            for k, (name, role) in enumerate(names):
                style = f"{sk.color(role)}, very thick" + (", dashed" if sk.mono and k else "")
                if spec.mode == "time":
                    with part("channel_names", f"signal_{k + 1}", f"name_{k + 1}"):
                        sk.segment((x, 4 * d + 0.3), (x + 0.5, 4 * d + 0.3), style, register=False)
                    x += 0.62
                with part("channel_names", f"signal_{k + 1}", f"name_{k + 1}"):
                    sk.write((x, 4 * d + 0.3), name, "west", role)
                x += 4.6 * d
        if wanted("settings", spec.show.settings) and not spec.symbolic:
            unit = "div"
            items = []
            for k, c in enumerate(o["channels"]):
                symbol = f"Y_{k + 1}" if spec.mode == "time" else "XY"[k]
                items.append(f"${symbol}$: ${sk.q(c['volts'], 'V')}\\mathrm{{/{unit}}}$" if len(o["channels"]) > 1 else
                             f"${sk.q(c['volts'], 'V')}\\mathrm{{/{unit}}}$")
            if spec.mode == "xy":                # a frequency is not read on such a figure
                shown = o["channels"] if not spec.statement and o["channels"][1]["f"] != o["channels"][0]["f"] else o["channels"][:1]
                items += [f"$f_{'XY'[k]} = {sk.q(c['f'], 'Hz')}$" if o["shift"] is None else f"$f = {sk.q(c['f'], 'Hz')}$"
                          for k, c in enumerate(shown)]
            if spec.mode == "time":
                items.append(f"${sk.q(o['base'], 's')}\\mathrm{{/{unit}}}$")
            with part("settings"):
                sk.write((0, -4 * d - 0.15), "\\quad ".join(items), "north")
        c = o["channels"][0]
        if c["spec"].shape != "dc" and spec.mode == "time":
            f = c["f"] * (2 if c["spec"].shape == "rectified" else 1)
            sk.result("T", 1 / f, "s")
            sk.result("f", f, "Hz")
        for k, c in enumerate(o["channels"]):
            peak = "" if c["spec"].shape == "dc" else "m"
            several = len(o["channels"]) > 1
            sk.result("U" + (f"_{{{peak}{k + 1 if several else ''}}}" if peak or several else ""), c["peak"], "V")
        if o["shift"]:
            sk.result("\\varphi", abs(o["shift"]), "deg")
