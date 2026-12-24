"""The ``grain_size`` tool: particle-size distribution curves and the Casagrande chart, drawn with TikZ."""

from __future__ import annotations

import math
import re
from typing import Any, Dict, List, Optional, Tuple

from ...drafting.numbers import signed
from ...registry import register
from ...style import Parts, part, wanted
from ...render.escape import safe_text
from .._base import BaseTool
from .engine import CLASSES, Analysis, a_line, analyse, facts, sample_facts, u_line
from .schema import ASTM_SIEVES, GrainSizeSpec

PALETTE = ("blue!75!black", "red!75!black", "green!50!black", "orange!90!black", "violet!80!black", "teal")
MARKS = ("*", "square*", "triangle*", "diamond*", "o", "x")

WORDS = {
    "en": {"size": "Particle size (mm)", "passing": "Percent passing (\\%)", "retained": "Percent retained (\\%)",
           "ll": "Liquid limit LL (\\%)", "pi": "Plasticity index PI (\\%)", "aline": "A-line",
           "uline": "U-line", "chart": "Plasticity chart", "sieve": "Sieve (mm)", "mass": "Retained",
           "pct": "Retained (\\%)", "cum": "Cum. retained (\\%)", "pass": "Passing (\\%)", "pan": "pan",
           "total": "Total", "freq": "Retained (\\%)",
           "classes": {}},
    "fr": {"size": "Diam\\`etre des grains (mm)", "passing": "Tamisats cumul\\'es (\\%)",
           "retained": "Refus cumul\\'es (\\%)", "ll": "Limite de liquidit\\'e $w_L$ (\\%)",
           "pi": "Indice de plasticit\\'e $I_p$ (\\%)", "aline": "Ligne A", "uline": "Ligne U",
           "chart": "Abaque de Casagrande", "sieve": "Tamis (mm)", "mass": "Refus",
           "pct": "Refus (\\%)", "cum": "Refus cumul\\'es (\\%)", "pass": "Tamisats (\\%)", "pan": "fond",
           "total": "Total", "freq": "Refus (\\%)",
           "classes": {"boulders": "blocs", "cobbles": "cailloux", "coarse gravel": "gros graviers",
                       "medium gravel": "graviers moyens", "fine gravel": "graviers fins",
                       "coarse sand": "sable grossier", "medium sand": "sable moyen", "fine sand": "sable fin",
                       "silt": "limons", "clay": "argiles", "fines": "fines", "pebbles": "galets",
                       "granules": "granules", "very coarse sand": "sable tr\\`es grossier",
                       "very fine sand": "sable tr\\`es fin"}},
}

FR_TERMS = {
    "cobbles and boulders": "cailloux et blocs", "gravel": "graves", "sand": "sables", "silt": "limons",
    "clay": "argiles", "fines": "fines", "silt and clay": "limons et argiles",
    "well graded": "bien grad\\'u", "poorly graded": "mal grad\\'u", "uniform (poorly graded)": "uniforme",
    "gap graded (Cc out of 1 to 3)": "grad\\'u discontinu",
    "very well sorted": "tr\\`es bien class\\'e", "well sorted": "bien class\\'e",
    "moderately well sorted": "assez bien class\\'e", "moderately sorted": "moyennement class\\'e",
    "poorly sorted": "mal class\\'e", "very poorly sorted": "tr\\`es mal class\\'e",
    "extremely poorly sorted": "extr\\^emement mal class\\'e",
    "very fine skewed": "tr\\`es asym\\'etrique vers les fins", "fine skewed": "asym\\'etrique vers les fins",
    "symmetrical": "sym\\'etrique", "coarse skewed": "asym\\'etrique vers les grossiers",
    "very coarse skewed": "tr\\`es asym\\'etrique vers les grossiers",
    "very platykurtic": "tr\\`es platykurtique", "platykurtic": "platykurtique", "mesokurtic": "m\\'esokurtique",
    "leptokurtic": "leptokurtique", "very leptokurtic": "tr\\`es leptokurtique",
    "extremely leptokurtic": "extr\\^emement leptokurtique",
}

FR_ZONES = {"CL": "Ap", "CH": "At", "ML": "Lp", "MH": "Lt", "CL-ML": "Ap-Lp", "OL": "Op", "OH": "Ot"}


def _f(v: float) -> str:
    return f"{v:.3f}".rstrip("0").rstrip(".") if abs(v) < 1e6 else f"{v:.0f}"


def _p(q: Tuple[float, float]) -> str:
    return f"({_f(q[0])},{_f(q[1])})"


def mm(d: Optional[float]) -> str:
    """A size in mm with three significant digits at most and no trailing zeros."""
    if d is None:
        return "--"
    if d >= 100:
        return f"{d:.0f}"
    digits = max(0, 2 - int(math.floor(math.log10(d))))
    text = f"{d:.{digits}f}"
    return text.rstrip("0").rstrip(".") if "." in text else text


def num(v: Optional[float], dec: int = 1) -> str:
    if v is None:
        return "--"
    text = f"{v:.{dec}f}"
    return text.rstrip("0").rstrip(".") if "." in text else text


class _Draw:
    def __init__(self, spec: GrainSizeSpec) -> None:
        self.spec = spec
        self.w = WORDS[spec.language]
        self.blank = set(spec.blanks())
        self.analyses: List[Analysis] = analyse(spec)
        self.facts = [sample_facts(a, spec) for a in self.analyses]
        self.out: List[str] = Parts()
        self.W, self.H = spec.width, spec.height
        sizes = [d for a in self.analyses for d, _ in a.points]
        if spec.x_range:
            lo, hi = spec.x_range
        elif sizes:
            lo = 10 ** math.floor(math.log10(min(sizes)) - 1e-9)
            hi = 10 ** math.ceil(math.log10(max(sizes)) + 1e-9)
            lo = min(lo, 0.01)
            hi = max(hi, 10.0)
        else:
            lo, hi = 0.001, 100.0
        self.lo, self.hi = lo, hi
        self.grading = any(a.curve is not None or a.rows for a in self.analyses)
        show_pc = spec.show.plasticity_chart
        self.plasticity = show_pc if show_pc is not None else any(s.has_plasticity for s in spec.samples)

    # -- coordinates ---------------------------------------------------------------
    def mm(self, d: Optional[float]) -> str:
        return signed(mm(d), self.spec)

    def num(self, v: Optional[float], dec: int = 1) -> str:
        return signed(num(v, dec), self.spec)

    def X(self, d: float) -> float:
        t = (math.log10(d) - math.log10(self.lo)) / (math.log10(self.hi) - math.log10(self.lo))
        if self.spec.direction == "decreasing":
            t = 1 - t
        return self.W * t

    def Y(self, p: float) -> float:
        return self.H * p / 100

    def color(self, i: int) -> str:
        return self.spec.samples[i].color or PALETTE[i % len(PALETTE)]

    # -- drawing -------------------------------------------------------------------
    def draw(self) -> str:
        out = self.out
        out.append(r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily]")
        y_bottom = -1.25
        if self.grading:
            with part("grid"):
                self.grid()
            if wanted("fractions", self.spec.show.fractions):
                with part("fractions"):
                    self.class_band()
            self.curves()
            self.frame()
            if wanted("histogram", self.spec.show.histogram):
                with part("histogram"):
                    y_bottom = self.histogram(y_bottom - 0.2)
        x_right = self.W + 2.5 if self.grading else 0.0
        if self.plasticity:
            with part("plasticity_chart"):
                self.casagrande(x_right, 0.0 if self.grading else 0.0)
        if self.spec.title:
            width = (x_right + 7.5) if self.plasticity else self.W
            top = (self.H + (1.3 if self.spec.show.fractions else 0.6)) if self.grading else 7.6
            if wanted("sieve_numbers", self.spec.show.sieve_numbers) and self.grading:
                top += 0.45
            with part("title"):
                out.append(rf"\node[font=\bfseries, anchor=south] at {_p((width / 2, top))} "
                           rf"{{{safe_text(self.spec.title, 80)}}};")
        y = y_bottom
        if wanted("results", self.spec.show.results) and "results" not in self.blank:
            with part("results"):
                y = self.results(y)
        if (wanted("table", self.spec.show.table) or self.spec.statement) and any(a.rows for a in self.analyses):
            with part("table"):
                y = self.tables(y - 0.3)
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)

    def grid(self) -> None:
        if not wanted("grid", self.spec.show.grid):
            return
        major, minor = [], []
        e = math.floor(math.log10(self.lo))
        while 10 ** e <= self.hi * (1 + 1e-9):
            for k in range(1, 10):
                d = k * 10 ** e
                if self.lo * (1 - 1e-9) <= d <= self.hi * (1 + 1e-9):
                    x = self.X(d)
                    (major if k == 1 else minor).append(f"{_p((x, 0))} -- {_p((x, self.H))}")
            e += 1
        for p in range(10, 100, 10):
            major.append(f"{_p((0, self.Y(p)))} -- {_p((self.W, self.Y(p)))}")
        if minor:
            with part("minor_grid"):
                self.out.append(r"\draw[black!10, line width=0.25pt] " + " ".join(minor) + ";")
        self.out.append(r"\draw[black!25, line width=0.4pt] " + " ".join(major) + ";")

    def class_band(self) -> None:
        out = self.out
        classes = CLASSES[self.spec.standard]
        y0, y1 = self.H + 0.05, self.H + 0.55
        bounds = []
        for i, (name, short, lo) in enumerate(classes):
            hi = classes[i - 1][2] if i > 0 else math.inf
            a, b = max(lo, self.lo), min(hi, self.hi)
            if a >= b:
                continue
            xa, xb = sorted((self.X(a), self.X(b)))
            main = name.split()[-1]
            fill = {"boulders": "black!12", "cobbles": "black!8", "gravel": "orange!18", "pebbles": "orange!18",
                    "granules": "orange!12", "sand": "yellow!22", "silt": "green!12", "clay": "brown!15",
                    "fines": "green!12"}.get(main, "white")
            with part(name):
                out.append(rf"\filldraw[fill={fill}, draw=black!60, line width=0.3pt] {_p((xa, y0))} rectangle "
                           rf"{_p((xb, y1))};")
            label = self.w["classes"].get(name, name)
            width = xb - xa
            words = label.split()
            if width > 0.15 * len(label):
                text = label
            elif len(words) > 1 and width > 0.15 * max(len(words[0]), len(" ".join(words[1:]))):
                text = words[0] + r"\\" + " ".join(words[1:])
            else:
                text = short if width > 0.12 * len(short) else ""
            with part(name):
                if text:
                    out.append(rf"\node[font=\tiny, align=center] at {_p(((xa + xb) / 2, (y0 + y1) / 2))} {{{text}}};")
            if lo > self.lo:
                bounds.append(self.X(lo))
        if bounds:
            with part("fraction_limits"):
                self.out.append(r"\draw[black!45, dashed, line width=0.3pt] " +
                                " ".join(f"{_p((x, 0))} -- {_p((x, self.H))}" for x in bounds) + ";")
        if wanted("sieve_numbers", self.spec.show.sieve_numbers):
            for name, d in ASTM_SIEVES.items():
                if not name.startswith("no") or not self.lo <= d <= self.hi:
                    continue
                if name not in ("no4", "no10", "no20", "no40", "no60", "no100", "no200"):
                    continue
                x = self.X(d)
                with part("sieve_numbers"):
                    out.append(rf"\draw[line width=0.3pt] {_p((x, y1))} -- {_p((x, y1 + 0.1))};")
                    out.append(rf"\node[font=\tiny, anchor=south] at {_p((x, y1 + 0.08))} {{\#{name[2:]}}};")

    def curves(self) -> None:
        out = self.out
        hide_curve = "curve" in self.blank
        hide_points = hide_curve or "points" in self.blank
        for i, a in enumerate(self.analyses):
            c = self.color(i)
            if a.curve is not None and not hide_curve:
                pts = [(self.X(d), self.Y(p)) for d, p in a.curve.sampled()
                       if self.lo * (1 - 1e-9) <= d <= self.hi * (1 + 1e-9)]
                if len(pts) >= 2:
                    with part("curves", a.sample.name):
                        out.append(rf"\draw[{c}, line width=1pt, line join=round] " +
                                   " -- ".join(_p(q) for q in pts) + ";")
            if wanted("points", self.spec.show.points) and not hide_points:
                mark = MARKS[i % len(MARKS)]
                hydro = {round(d, 9) for d, _ in (a.sample.hydrometer or [])}
                for d, p in a.points:
                    if self.lo <= d <= self.hi:
                        m = "o" if round(d, 9) in hydro else mark
                        with part("points", f"{a.sample.name}_points"):
                            out.append(self._mark(m, (self.X(d), self.Y(p)), c))
            if wanted("d_values", self.spec.show.d_values) and "d_values" not in self.blank and not hide_curve and \
                    len(self.analyses) <= 2 and a.curve is not None:
                with part("d_values"):
                    self.d_lines(a, c, i)

    def _mark(self, mark: str, q: Tuple[float, float], c: str) -> str:
        r = 0.06
        if mark == "*":
            return rf"\fill[{c}] {_p(q)} circle ({r});"
        if mark == "o":
            return rf"\draw[{c}, fill=white] {_p(q)} circle ({r});"
        if mark == "square*":
            return rf"\fill[{c}] {_p((q[0] - r, q[1] - r))} rectangle {_p((q[0] + r, q[1] + r))};"
        if mark == "triangle*":
            return (rf"\fill[{c}] {_p((q[0], q[1] + 1.3 * r))} -- {_p((q[0] - 1.2 * r, q[1] - r))} -- "
                    rf"{_p((q[0] + 1.2 * r, q[1] - r))} -- cycle;")
        if mark == "diamond*":
            return (rf"\fill[{c}] {_p((q[0], q[1] + 1.4 * r))} -- {_p((q[0] - r, q[1]))} -- "
                    rf"{_p((q[0], q[1] - 1.4 * r))} -- {_p((q[0] + r, q[1]))} -- cycle;")
        return (rf"\draw[{c}, line width=0.6pt] {_p((q[0] - r, q[1] - r))} -- {_p((q[0] + r, q[1] + r))} "
                rf"{_p((q[0] - r, q[1] + r))} -- {_p((q[0] + r, q[1] - r))};")

    def d_lines(self, a: Analysis, c: str, i: int) -> None:
        out = self.out
        d50 = a.D(50) or a.D(30) or a.D(60) or a.curve.dmin
        near_left = self.X(d50) < self.W / 2 if len(self.analyses) > 1 else self.spec.direction == "increasing"
        left = near_left
        x_axis = 0.0 if left else self.W
        for p in (10, 30, 60):
            d = a.D(p)
            if d is None or not self.lo <= d <= self.hi:
                continue
            x, y = self.X(d), self.Y(p)
            with part(f"D_{p}"):
                out.append(rf"\draw[{c}, dashed, line width=0.45pt] {_p((x_axis, y))} -- {_p((x, y))} -- "
                           rf"{_p((x, 0))};")
                out.append(rf"\fill[{c}] {_p((x, y))} circle (0.035);")
            label = rf"$D_{{{p}}}={self.mm(d)}$"
            anchor = "south west" if left else "south east"
            dy = 0.02 + 0.3 * i
            with part(f"D_{p}"):
                out.append(rf"\node[font=\tiny, text={c}, anchor={anchor}, inner sep=1pt, fill=white, "
                           rf"fill opacity=0.8, text opacity=1] at {_p((x, y + dy))} {{{label}}};")

    def frame(self) -> None:
        out = self.out
        W, H = self.W, self.H
        with part("frame"):
            out.append(rf"\draw[line width=0.6pt] {_p((0, 0))} rectangle {_p((W, H))};")
        e = math.floor(math.log10(self.lo))
        while 10 ** e <= self.hi * (1 + 1e-9):
            d = 10 ** e
            if self.lo * (1 - 1e-9) <= d:
                x = self.X(d)
                with part("axis", "ticks"):
                    out.append(rf"\draw[line width=0.5pt] {_p((x, 0))} -- {_p((x, -0.1))};")
                with part("axis", "tick_labels"):
                    out.append(rf"\node[font=\tiny, anchor=north] at {_p((x, -0.12))} {{{self.mm(d)}}};")
            e += 1
        for p in range(0, 101, 10):
            y = self.Y(p)
            with part("axis", "ticks"):
                out.append(rf"\draw[line width=0.5pt] {_p((0, y))} -- {_p((-0.1, y))} {_p((W, y))} -- "
                           rf"{_p((W + 0.1, y))};")
            with part("axis", "tick_labels"):
                out.append(rf"\node[font=\tiny, anchor=east] at {_p((-0.12, y))} {{{p}}};")
            with part("axis", "tick_labels", "retained_axis"):
                out.append(rf"\node[font=\tiny, anchor=west] at {_p((W + 0.12, y))} {{{100 - p}}};")
        with part("axis", "size_axis"):
            out.append(rf"\node[font=\scriptsize, anchor=north] at {_p((W / 2, -0.45))} {{{self.w['size']}}};")
        with part("axis", "passing_axis"):
            out.append(rf"\node[font=\scriptsize, rotate=90, anchor=south] at {_p((-0.6, H / 2))} "
                       rf"{{{self.w['passing']}}};")
        with part("axis", "retained_axis"):
            out.append(rf"\node[font=\scriptsize, rotate=-90, anchor=south] at {_p((W + 0.6, H / 2))} "
                       rf"{{{self.w['retained']}}};")
        if len(self.analyses) > 1 or self.spec.samples[0].name != "Sample":
            n = sum(1 for a in self.analyses if a.curve is not None or a.points)
            bw, bh = 3.2, 0.38 * n + 0.2
            pts = [(self.X(d), self.Y(p)) for a in self.analyses if a.curve is not None
                   for d, p in a.curve.sampled(8) if self.lo <= d <= self.hi]
            pts += [(self.X(d), self.Y(p)) for a in self.analyses for d, p in a.points if self.lo <= d <= self.hi]
            spots = [("east", W - 0.25, H - 0.25, W - bw, H - bh, W, H), ("west", 0.25, H - 0.25, 0, H - bh, bw, H),
                     ("east", W - 0.25, bh - 0.05, W - bw, 0, W, bh), ("west", 0.25, bh - 0.05, 0, 0, bw, bh)]
            anchor, x, y = spots[0][:3]
            for spot in spots:
                x0, y0, x1, y1 = spot[3:]
                if not any(x0 <= px <= x1 and y0 <= py <= y1 for px, py in pts):
                    anchor, x, y = spot[:3]
                    break
            for i, s in enumerate(self.spec.samples):
                with part("legend", f"legend_{s.name}"):
                    if self.analyses[i].curve is None and not self.analyses[i].points:
                        continue
                    c = self.color(i)
                    if anchor == "east":
                        out.append(rf"\node[font=\scriptsize, anchor=east, fill=white, inner sep=1pt] at "
                                   rf"{_p((x - 0.55, y))} {{{safe_text(s.name, 40)}}};")
                        out.append(rf"\draw[{c}, line width=1pt] {_p((x - 0.5, y))} -- {_p((x, y))};")
                        out.append(self._mark(MARKS[i % len(MARKS)], (x - 0.25, y), c))
                    else:
                        out.append(rf"\draw[{c}, line width=1pt] {_p((x, y))} -- {_p((x + 0.5, y))};")
                        out.append(self._mark(MARKS[i % len(MARKS)], (x + 0.25, y), c))
                        out.append(rf"\node[font=\scriptsize, anchor=west, fill=white, inner sep=1pt] at "
                                   rf"{_p((x + 0.55, y))} {{{safe_text(s.name, 40)}}};")
                    y -= 0.38

    def histogram(self, top: float) -> float:
        out = self.out
        h = 2.2
        base = top - h
        mx = 0.0
        bars = []
        for i, a in enumerate(self.analyses):
            rows = [r for r in a.rows if r["size"] > 0]
            for k, r in enumerate(rows):
                hi = rows[k - 1]["size"] if k > 0 else None
                if hi is None or r.get("retained_percent") is None:
                    continue
                bars.append((i, r["size"], hi, r["retained_percent"]))
                mx = max(mx, r["retained_percent"])
        if not bars or "curve" in self.blank:
            return top
        step = 10 if mx > 30 else 5 if mx > 12 else 2
        ymax = step * math.ceil(mx / step)
        n = len(self.analyses)
        for i, lo, hi, v in bars:
            with part("bars", f"{self.analyses[i].sample.name}_bars"):
                if not (self.lo <= lo and hi <= self.hi):
                    continue
                xa, xb = sorted((self.X(lo), self.X(hi)))
                wbar = (xb - xa) / n
                x0 = xa + i * wbar
                c = self.color(i)
                out.append(rf"\filldraw[fill={c}!35, draw={c}, line width=0.4pt] {_p((x0, base))} rectangle "
                           rf"{_p((x0 + wbar, base + h * v / ymax))};")
        with part("frame"):
            out.append(rf"\draw[line width=0.5pt] {_p((0, base))} rectangle {_p((self.W, top))};")
        v = 0.0
        while v <= ymax + 1e-9:
            y = base + h * v / ymax
            with part("ticks"):
                out.append(rf"\draw[line width=0.4pt] {_p((0, y))} -- {_p((-0.1, y))};")
            with part("tick_labels"):
                out.append(rf"\node[font=\tiny, anchor=east] at {_p((-0.12, y))} {{{self.num(v, 0)}}};")
            v += step
        with part("frequency_axis"):
            out.append(rf"\node[font=\scriptsize, rotate=90, anchor=south] at {_p((-0.6, base + h / 2))} "
                       rf"{{{self.w['freq']}}};")
        return base - 0.3

    # -- Casagrande chart -------------------------------------------------------------
    def casagrande(self, x0: float, y0: float) -> None:
        out = self.out
        lls = [s.liquid_limit for s in self.spec.samples if s.has_plasticity]
        llmax = max(100.0, 20 * math.ceil((max(lls) + 5) / 20)) if lls else 100.0
        pimax = max(60.0, 10 * math.ceil((max(s.plasticity_index for s in self.spec.samples
                                                  if s.has_plasticity) + 5) / 10)) if lls else 60.0
        W, H = 7.5, self.H if self.grading else 7.0
        sx, sy = W / llmax, H / pimax

        def P(ll, pi):
            return (x0 + ll * sx, y0 + pi * sy)

        # grid
        g = []
        for ll in range(10, int(llmax), 10):
            g.append(f"{_p(P(ll, 0))} -- {_p(P(ll, pimax))}")
        for pi in range(10, int(pimax), 10):
            g.append(f"{_p(P(0, pi))} -- {_p(P(llmax, pi))}")
        with part("grid"):
            out.append(r"\draw[black!15, line width=0.3pt] " + " ".join(g) + ";")
        # CL-ML band between PI 4 and 7, left of the A-line
        ll4, ll7 = 20 + 4 / 0.73, 20 + 7 / 0.73
        with part("cl_ml_band"):
            out.append(rf"\fill[black!12] {_p(P(4 / 0.9 + 8, 4))} -- {_p(P(ll4, 4))} -- {_p(P(ll7, 7))} -- "
                       rf"{_p(P(7 / 0.9 + 8, 7))} -- cycle;")
        # A-line and U-line
        a_end = min(llmax, 20 + pimax / 0.73)
        with part("a_line"):
            out.append(rf"\draw[line width=0.9pt] {_p(P(ll4, 4))} -- {_p(P(a_end, a_line(a_end)))};")
        u_end = min(llmax, 8 + pimax / 0.9)
        with part("u_line"):
            out.append(rf"\draw[line width=0.6pt, dashed] {_p(P(7 / 0.9 + 8, 7))} -- {_p(P(u_end, u_line(u_end)))};")
        with part("ll_50"):
            out.append(rf"\draw[line width=0.6pt] {_p(P(50, 0))} -- {_p(P(50, pimax))};")
        ang_a = math.degrees(math.atan2(0.73 * sy, sx))
        ang_u = math.degrees(math.atan2(0.9 * sy, sx))
        la = min(a_end - 12, 85)
        with part("a_line"):
            out.append(rf"\node[font=\tiny, rotate={_f(ang_a)}, anchor=north] at {_p(P(la, a_line(la)))} "
                       rf"{{{self.w['aline']}}};")
        lu = min(u_end - 8, 62)
        with part("u_line"):
            out.append(rf"\node[font=\tiny, rotate={_f(ang_u)}, anchor=south] at {_p(P(lu, u_line(lu)))} "
                       rf"{{{self.w['uline']}}};")
        fr = self.spec.language == "fr"
        zones = [("CL", 38, 22), ("CH", 72, 44), ("ML", 41, 2.2), ("MH", 78, 16), ("CL-ML", 17, 5.5)]
        for code, ll, pi in zones:
            if ll > llmax or pi > pimax:
                continue
            text = FR_ZONES[code] if fr else code + (" or OL" if code == "ML" else " or OH" if code == "MH" else "")
            with part("zones", code):
                if code == "CL-ML":
                    out.append(rf"\node[font=\tiny, anchor=east] at {_p(P(ll - 1, pi))} {{{text}}};")
                else:
                    out.append(rf"\node[font=\scriptsize] at {_p(P(ll, pi))} {{{text}}};")
        with part("frame"):
            out.append(rf"\draw[line width=0.6pt] {_p(P(0, 0))} rectangle {_p(P(llmax, pimax))};")
        for ll in range(0, int(llmax) + 1, 10):
            with part("ticks"):
                out.append(rf"\draw[line width=0.4pt] {_p(P(ll, 0))} -- {_p((x0 + ll * sx, y0 - 0.1))};")
            with part("tick_labels"):
                out.append(rf"\node[font=\tiny, anchor=north] at {_p((x0 + ll * sx, y0 - 0.12))} {{{ll}}};")
        for pi in range(0, int(pimax) + 1, 10):
            with part("ticks"):
                out.append(rf"\draw[line width=0.4pt] {_p(P(0, pi))} -- {_p((x0 - 0.1, y0 + pi * sy))};")
            with part("tick_labels"):
                out.append(rf"\node[font=\tiny, anchor=east] at {_p((x0 - 0.12, y0 + pi * sy))} {{{pi}}};")
        with part("ll_axis"):
            out.append(rf"\node[font=\scriptsize, anchor=north] at {_p((x0 + W / 2, y0 - 0.45))} {{{self.w['ll']}}};")
        with part("pi_axis"):
            out.append(rf"\node[font=\scriptsize, rotate=90, anchor=south] at {_p((x0 - 0.6, y0 + H / 2))} "
                       rf"{{{self.w['pi']}}};")
        with part("chart_title"):
            out.append(rf"\node[font=\scriptsize\bfseries, anchor=south] at {_p((x0 + W / 2, y0 + H + 0.05))} "
                       rf"{{{self.w['chart']}}};")
        if "plasticity" in self.blank:
            return
        for i, s in enumerate(self.spec.samples):
            if not s.has_plasticity:
                continue
            q = P(s.liquid_limit, s.plasticity_index)
            c = self.color(i)
            with part("soils", s.name):
                out.append(self._mark(MARKS[i % len(MARKS)], q, c))
                out.append(rf"\node[font=\tiny, text={c}, anchor=south west, inner sep=1.5pt] at {_p(q)} "
                           rf"{{{safe_text(s.name, 40)}}};")

    # -- texts -------------------------------------------------------------------------
    def tr(self, text: str) -> str:
        """English result words, or their French form when the figure is in French."""
        if self.spec.language != "fr":
            return text
        if text in FR_TERMS:
            return FR_TERMS[text]
        if text in self.w["classes"]:
            return self.w["classes"][text]
        for key, fr in (("finer than ", "passant \\`a "),):
            if text.startswith(key):
                return fr + signed(text[len(key):], self.spec)
        if " down to " in text:
            head, tail = text.split(" down to ", 1)
            return f"{self.tr(head)} jusqu'\\`a {signed(tail, self.spec)}"
        return text

    def results(self, top: float) -> float:
        out = self.out
        y = top
        fr = self.spec.language == "fr"
        ll_txt, pi_txt = (r"$w_L$", r"$I_p$") if fr else ("LL", "PI")
        width = (self.W if self.grading else 0) + ((2.5 if self.grading else 0) + 7.5 if self.plasticity else 0)
        for i, (a, f) in enumerate(zip(self.analyses, self.facts)):
            parts = []
            pct = f.get("percentiles_mm", {})
            if a.curve is not None:
                ds = [f"$D_{{{k}}}={self.mm(pct.get(f'D{k}'))}$" for k in (10, 30, 50, 60) if pct.get(f"D{k}")]
                if f.get("dmax_mm"):
                    ds.insert(0, f"$D_{{max}}={self.mm(f['dmax_mm'])}$")
                if ds:
                    parts.append(", ".join(ds) + " mm")
                if f.get("cu") is not None:
                    parts.append(rf"$C_u={self.num(f['cu'], 2)}$, $C_c={self.num(f['cc'], 2)}$"
                                 + (f" ({self.tr(f['grading'])})" if f.get("grading") else ""))
                elif f.get("cu_note"):
                    parts.append(r"$C_u$, $C_c$ " + (r"non d\'efinis ($D_{10}$ non atteint)" if fr
                                                    else r"undefined ($D_{10}$ not reached)"))
                fracs = f.get("fractions_percent", {})
                shown = [f"{self.tr(k)} {self.num(v, 1)}\\,\\%" for k, v in fracs.items() if v is not None and v > 0.05]
                if shown:
                    parts.append(", ".join(shown))
            pl = f.get("plasticity")
            if pl and pl.get("liquid_limit") is not None:
                parts.append(rf"{ll_txt} $={self.num(pl['liquid_limit'])}$, {pi_txt} $={self.num(pl['plasticity_index'])}$")
            elif pl and pl.get("non_plastic"):
                parts.append("NP")
            classes = []
            u = f.get("uscs")
            if u and u.get("symbol"):
                classes.append(rf"USCS \textbf{{{u['symbol']}}}" + (f" ({u['name']})" if u.get("name") and not fr
                                                                     else ""))
            elif u and u.get("candidates"):
                classes.append("USCS " + " / ".join(u["candidates"]) + "?")
            g = f.get("aashto")
            if g and g.get("group"):
                classes.append(rf"AASHTO \textbf{{{g['group']}}} ({g['group_index']})")
            t = f.get("gtr")
            if t and t.get("class"):
                extra = t.get("fraction_0_50_class") if not t["class"][2:] else None
                if isinstance(extra, list):
                    extra = " / ".join(extra) + "?"
                classes.append(rf"GTR \textbf{{{t['class']}}}" + (f" (0/50 mm: {extra})" if extra else ""))
            elif t and t.get("candidates"):
                classes.append("GTR " + " / ".join(t["candidates"]) + "?")
            elif t and t.get("if_fine"):
                classes.append(rf"GTR \textbf{{{t['if_fine']}}} " + ("(si sol fin)" if fr else "(if a fine soil)"))
            zone = (pl or {}).get("chart_zone")
            if fr and zone in FR_ZONES:
                classes.append(rf"LCPC \textbf{{{FR_ZONES[zone]}}}")
            if classes:
                parts.append("; ".join(classes))
            fw = f.get("folk_ward", {})
            if self.spec.standard == "wentworth" or self.spec.folk_ward:
                bits = []
                if "mean_phi" in fw:
                    bits.append(rf"$M_z={self.num(fw['mean_phi'], 2)}\,\phi$ ({self.tr(fw['mean_class'])})")
                if "sorting" in fw:
                    bits.append(rf"$\sigma_I={self.num(fw['sorting'], 2)}$ ({self.tr(fw['sorting_class'])})")
                if "skewness" in fw:
                    bits.append(rf"$Sk_I={self.num(fw['skewness'], 2)}$ ({self.tr(fw['skewness_class'])})")
                if "kurtosis" in fw:
                    bits.append(rf"$K_G={self.num(fw['kurtosis'], 2)}$ ({self.tr(fw['kurtosis_class'])})")
                if bits:
                    parts.append("Folk--Ward: " + ", ".join(bits))
            if not parts:
                continue
            c = self.color(i)
            text = rf"\textbf{{\textcolor{{{c}}}{{{safe_text(a.sample.name, 40)}}}}}: " + "; ".join(parts) + "."
            with part(f"results_{a.sample.name}"):
                out.append(rf"\node[font=\scriptsize, anchor=north west, text width={_f(width)}cm, align=left, "
                           rf"inner sep=0pt] at {_p((0, y))} {{{text}}};")
            plain = re.sub(r"\\[a-zA-Z]+|[{}$\\_^]", "", text)
            lines = max(1, math.ceil(len(plain) / (width * 7.8)))
            y -= 0.42 * lines + 0.15
        return y

    def tables(self, top: float) -> float:
        out = self.out
        y = top
        x = 0.0
        hide = "table" in self.blank
        for i, a in enumerate(self.analyses):
            if not a.rows:
                continue
            s = a.sample
            mass = s.by_mass
            cols = [self.w["sieve"]] + ([self.w["mass"]] if mass else []) + [self.w["pct"], self.w["cum"],
                                                                            self.w["pass"]]
            widths = [1.7] + ([1.5] if mass else []) + [1.7, 2.3, 1.8]
            rh = 0.36
            n = len(a.rows) + 1 + (1 if mass else 0)
            if x + sum(widths) > self.W + 9 and x > 0:
                x = 0.0
                y -= (n + 1) * rh + 0.4
            c = self.color(i)
            with part(f"table_{s.name}"):
                out.append(rf"\node[font=\scriptsize\bfseries, text={c}, anchor=south west] at {_p((x, y))} "
                           rf"{{{safe_text(s.name, 40)}}};")
            yy = y
            cx = x
            with part("headers"):
                for col, wd in zip(cols, widths):
                    out.append(rf"\node[font=\tiny\bfseries, anchor=north] at {_p((cx + wd / 2, yy - 0.04))} {{{col}}};")
                    cx += wd
            with part("rules"):
                out.append(rf"\draw[line width=0.4pt] {_p((x, yy))} -- {_p((x + sum(widths), yy))} "
                           rf"{_p((x, yy - rh))} -- {_p((x + sum(widths), yy - rh))};")
            yy -= rh
            for r in a.rows:
                cells = [self.w["pan"] if r["size"] == 0 else self.mm(r["size"])]
                if mass:
                    cells.append(self.num(r["retained"], 2))
                if hide:
                    cells += ["", "", ""]
                else:
                    cells += [self.num(r["retained_percent"], 1), self.num(r["cumulative_retained_percent"], 1),
                              self.num(r["passing"], 1)]
                cx = x
                with part("cells"):
                    for cell, wd in zip(cells, widths):
                        out.append(rf"\node[font=\tiny, anchor=north] at {_p((cx + wd / 2, yy - 0.06))} {{{cell}}};")
                        cx += wd
                yy -= rh
            if mass:
                cells = [self.w["total"], self.num(a.total, 2)]
                cx = x
                with part("total_row"):
                    for cell, wd in zip(cells, widths):
                        out.append(rf"\node[font=\tiny\bfseries, anchor=north] at {_p((cx + wd / 2, yy - 0.06))} "
                                   rf"{{{cell}}};")
                        cx += wd
                yy -= rh
            with part("rules"):
                out.append(rf"\draw[line width=0.4pt] {_p((x, yy))} -- {_p((x + sum(widths), yy))};")
            with part("rules"):
                out.append(rf"\draw[black!50, line width=0.3pt] {_p((x, y))} rectangle {_p((x + sum(widths), yy))};")
            if hide and s.has_plasticity:
                with part("limits"):
                    out.append(rf"\node[font=\tiny, anchor=north west] at {_p((x, yy - 0.08))} "
                               rf"{{LL $={self.num(s.liquid_limit)}$\,\%, PI $={self.num(s.plasticity_index)}$\,\%}};")
            x += sum(widths) + 0.5
        return y


@register
class GrainSizeTool(BaseTool):
    name = "grain_size"
    reads_tikz = True
    aliases = ("particle_size", "grain_size_distribution", "sieve_analysis", "granulometry", "gradation_curve",
               "casagrande", "plasticity_chart", "uscs", "granulometrie", "courbe_granulometrique",
               "abaque_de_casagrande")
    domain = "geology"
    layout_strategy = "width"
    layout_width_field = "width"
    layout_height_field = "height"
    summary = ("Particle-size distribution curves from a sieve analysis (masses or percentages) and hydrometer "
               "points: D10, D30, D60, Cu, Cc, fractions, Folk and Ward parameters, the Casagrande plasticity "
               "chart, and the USCS, AASHTO and GTR classes; statement or solution.")
    spec_model = GrainSizeSpec

    def to_tikz(self, spec: Any) -> str:
        return _Draw(spec).draw()

    def facts(self, spec: Any) -> Dict[str, Any]:
        return facts(spec)
