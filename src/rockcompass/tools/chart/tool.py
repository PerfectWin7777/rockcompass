"""The ``chart`` tool: statistical charts and periodic signals with PGFPlots.

Every number that matters (bar ends, quartiles, densities, the regression line,
slice angles, the time shift between two signals) is computed in Python by
:mod:`.stats`; the LaTeX only draws them. Shapes such as bars and boxes are
drawn as plain rectangles in axis coordinates, so their position never depends
on PGFPlots heuristics.
"""

import math
from typing import Any, Dict, List, Optional, Sequence, Tuple

from ...registry import register
from ...style import Parts, no_styling, part
from ...render.escape import safe_mixed
from ...words import decimal, pgf_numbers, word
from .._base import BaseTool
from . import stats
from .schema import (
    DEFAULT_PALETTE,
    BarChart,
    BoxPlot,
    ChartConfig,
    ChartSpec,
    Histogram,
    LineChart,
    PeriodicChart,
    PieChart,
    ScatterPlot,
    StemChart,
)


def mix(color: str, percent: int, other: str) -> str:
    """``percent``% of ``color`` mixed with ``other``, valid for any xcolor expression."""
    if len(color.split("!")) % 2 == 0:  # 'teal!70' already means 'teal!70!white'
        color += "!white"
    return f"{color}!{percent}!{other}"


def _n(value: float) -> str:
    """A coordinate for LaTeX."""
    text = f"{float(value):.6g}"
    return "0" if text == "-0" else text


def num(value: float, decimals: int) -> str:
    """A number as written on the chart: rounded, without useless zeros."""
    rounded = round(float(value), decimals)
    if rounded == int(rounded) and abs(rounded) < 1e15:
        return str(int(rounded))
    text = f"{rounded:.{decimals}f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else decimal(text)


def _math(value: float, decimals: int) -> str:
    return f"${num(value, decimals)}$"


def _nice_step(span: float) -> float:
    raw = span / 6 if span > 0 else 1
    power = 10 ** math.floor(math.log10(raw))
    for factor in (1, 2, 2.5, 5, 10):
        if raw <= factor * power:
            return factor * power
    return 10 * power


def _pad(low: float, high: float, fraction: float = 0.08) -> Tuple[float, float]:
    span = high - low
    if span <= 0:
        span = abs(high) or 1.0
    return low - fraction * span, high + fraction * span


def _value_range(low: float, high: float, headroom: float = 0.12) -> Tuple[float, float]:
    """A range for bar values: it starts at zero and leaves room above for the labels."""
    low, high = min(0.0, low), max(0.0, high)
    span = high - low or 1.0
    step = _nice_step(span)
    top = math.ceil((high + headroom * span) / step) * step if high > 0 else 0.0
    bottom = math.floor((low - headroom * span) / step) * step if low < 0 else 0.0
    return bottom, top


class _Axis:
    """The PGFPlots frame shared by the charts that have axes."""

    def __init__(self, config: ChartConfig) -> None:
        self.c = config
        self.palette = list(config.palette or DEFAULT_PALETTE)
        self.has_legend = False
        self.legend_wanted = False
        self.legend_position = config.legend_position or "north east"

    def color(self, index: int, explicit: Optional[str]) -> str:
        return explicit or self.palette[index % len(self.palette)]

    def text(self, value: Optional[str]) -> str:
        return safe_mixed(value) if value else ""

    def header(self, x_range, y_range, extra: Sequence[str] = (), x_label=None, y_label=None,
               middle: bool = False) -> List[str]:
        c = self.c
        options = [
            f"width={c.width:g}cm",
            f"height={c.height:g}cm",
            "scale only axis=false",
            f"xmin={_n(x_range[0])}, xmax={_n(x_range[1])}",
            f"ymin={_n(y_range[0])}, ymax={_n(y_range[1])}",
            "scaled ticks=false",
            "tick label style={font=\\small}",
            "label style={font=\\small}",
            "trig format plots=rad",
            "clip=false",
        ]
        if pgf_numbers():
            options.append(pgf_numbers())
        x_text = self.text(c.x_label) if c.x_label else (x_label or "")
        y_text = self.text(c.y_label) if c.y_label else (y_label or "")
        if x_text:
            options.append(f"xlabel={{{x_text}}}")
        if y_text:
            options.append(f"ylabel={{{y_text}}}")
        if middle:
            options += [
                "axis lines=middle",
                "enlarge x limits={rel=0.04, upper}",
                "x tick label style={fill=white, fill opacity=0.85, text opacity=1, inner sep=1pt}",
                "every axis x label/.style={at={(ticklabel* cs:1)}, anchor=west}",
                "every axis y label/.style={at={(ticklabel* cs:1)}, anchor=south}",
            ]
        else:
            options += ["axis lines=left", "axis line style={-}"]
        if c.title:
            options.append(f"title={{{self.text(c.title)}}}")
            if middle:
                options.append("title style={yshift=2ex}")
        if c.x_step:
            options.append(f"xtick distance={_n(c.x_step)}")
        if c.y_step:
            options.append(f"ytick distance={_n(c.y_step)}")
        if c.legend and self.legend_wanted:
            options += self._legend_options()
        options += list(extra)
        return [r"\begin{tikzpicture}", r"\begin{axis}[", "    " + ",\n    ".join(options), "]"]

    def _legend_options(self) -> List[str]:
        position = self.legend_position
        common = "legend cell align=left"
        if position == "outer north east":
            return [common, "legend style={at={(1.03,1)}, anchor=north west, font=\\small}"]
        if position == "below":
            return [common, "legend style={at={(0.5,-0.2)}, anchor=north, legend columns=-1, font=\\small, "
                            "/tikz/every even column/.append style={column sep=0.4cm}}"]
        return [common, f"legend pos={position}", "legend style={font=\\small}"]

    def grid(self, axes: str) -> List[str]:
        if not self.c.grid:
            return []
        keys = {"x": ["xmajorgrids"], "y": ["ymajorgrids"], "both": ["xmajorgrids", "ymajorgrids"]}[axes]
        return keys + ["grid style={gray!25}"]

    def legend_entry(self, name: Optional[str]) -> str:
        if self.c.legend and name:
            self.has_legend = True
            return f"  \\addlegendentry{{{self.text(name)}}}"
        return ""

    @staticmethod
    def footer() -> List[str]:
        return [r"\end{axis}", r"\end{tikzpicture}"]


def _plot_options(color: str, mark: str, line: str = "solid", extra: Sequence[str] = ()) -> str:
    options = [color, "thick"]
    options.append("mark=none" if mark == "none" else f"mark={mark}")
    if mark not in ("none", "x", "+", "o"):
        options.append(f"mark options={{fill={color}, solid}}")
    elif mark != "none":
        options.append("mark options={solid}")
    if line != "solid":
        options.append(line)
    options += list(extra)
    return ", ".join(options)


def _coords(points: Sequence[Tuple[float, float]]) -> str:
    return " ".join(f"({_n(x)},{_n(y)})" for x, y in points)


def _skip_legend(name: Optional[str], axis: _Axis) -> List[str]:
    return [] if (axis.c.legend and name) else ["forget plot"]


# ===================================================================== charts
def _bar(chart: BarChart, axis: _Axis) -> Tuple[List[str], Dict[str, Any]]:
    d = axis.c.decimals
    n, k = len(chart.categories), len(chart.series)
    colors = [axis.color(j, s.color) for j, s in enumerate(chart.series)]
    rects = []  # (category position, low, high, start, end, color, value)
    totals = [0.0] * n
    for i in range(n):
        base = 0.0
        for j, s in enumerate(chart.series):
            value = s.values[i]
            if chart.stacked:
                a, b = i + 1 - chart.bar_width / 2, i + 1 + chart.bar_width / 2
                rects.append((a, b, base, base + value, colors[j], value))
                base += value
            else:
                w = chart.bar_width / k
                a = i + 1 - chart.bar_width / 2 + j * w
                rects.append((a, a + w, 0.0, value, colors[j], value))
        totals[i] = base

    values = [r[3] for r in rects] + [r[2] for r in rects]
    v_range = axis.c.x_range if chart.horizontal else axis.c.y_range
    v_range = v_range or _value_range(min(values), max(values))
    c_range = (0.4, n + 0.6)
    names = [axis.text(c) for c in chart.categories]

    def pos(i: float) -> float:  # categories from top to bottom when horizontal
        return n + 1 - i if chart.horizontal else i

    tick_values = ",".join(str(i + 1) for i in range(n))
    tick_labels = ",".join(f"{{{t}}}" for t in (reversed(names) if chart.horizontal else names))
    if chart.horizontal:
        extra = [f"ytick={{{tick_values}}}", f"yticklabels={{{tick_labels}}}", "major y tick style={draw=none}"]
        extra += axis.grid("x")
        lines = axis.header(v_range, c_range, extra)
    else:
        extra = [f"xtick={{{tick_values}}}", f"xticklabels={{{tick_labels}}}", "major x tick style={draw=none}"]
        if max(len(c) for c in chart.categories) > 10 and n > 4:
            extra.append("xticklabel style={rotate=35, anchor=north east}")
        extra += axis.grid("y")
        lines = axis.header(c_range, v_range, extra)

    for j, s in enumerate(chart.series):
        if axis.c.legend and s.name:
            lines.append(f"  \\addlegendimage{{area legend, fill={colors[j]}, draw={mix(colors[j], 60, 'black')}}}")
            lines.append(axis.legend_entry(s.name))
    for a, b, low, high, color, value in rects:
        p, q = pos((a + b) / 2) - (b - a) / 2, pos((a + b) / 2) + (b - a) / 2
        if chart.horizontal:
            corner1, corner2 = f"(axis cs:{_n(low)},{_n(p)})", f"(axis cs:{_n(high)},{_n(q)})"
        else:
            corner1, corner2 = f"(axis cs:{_n(p)},{_n(low)})", f"(axis cs:{_n(q)},{_n(high)})"
        lines.append(f"  \\filldraw[fill={color}, draw={mix(color, 60, 'black')}] {corner1} rectangle {corner2};")
        if chart.value_labels:
            middle = pos((a + b) / 2)
            if chart.stacked:
                if abs(high - low) > 0.06 * (v_range[1] - v_range[0]):
                    at = (low + high) / 2
                    xy = f"{_n(at)},{_n(middle)}" if chart.horizontal else f"{_n(middle)},{_n(at)}"
                    lines.append(f"  \\node[font=\\scriptsize, white] at (axis cs:{xy}) {{{_math(value, d)}}};")
            else:
                if chart.horizontal:
                    anchor = "west" if value >= 0 else "east"
                    lines.append(f"  \\node[anchor={anchor}, font=\\footnotesize] at (axis cs:{_n(value)},{_n(middle)}) {{{_math(value, d)}}};")
                else:
                    anchor = "south" if value >= 0 else "north"
                    lines.append(f"  \\node[anchor={anchor}, font=\\footnotesize] at (axis cs:{_n(middle)},{_n(value)}) {{{_math(value, d)}}};")
    if chart.stacked and chart.value_labels:
        for i, total in enumerate(totals):
            if chart.horizontal:
                lines.append(f"  \\node[anchor=west, font=\\footnotesize\\bfseries] at (axis cs:{_n(total)},{_n(pos(i + 1))}) {{{_math(total, d)}}};")
            else:
                lines.append(f"  \\node[anchor=south, font=\\footnotesize\\bfseries] at (axis cs:{_n(pos(i + 1))},{_n(total)}) {{{_math(total, d)}}};")

    facts: Dict[str, Any] = {"series": []}
    for s in chart.series:
        entry = {"name": s.name, **{key: _r(v) for key, v in stats.describe(s.values).items()}}
        best = max(range(n), key=lambda i: s.values[i])
        entry["largest_category"] = chart.categories[best]
        facts["series"].append(entry)
    if chart.stacked or len(chart.series) > 1:
        facts["category_totals"] = {c: _r(sum(s.values[i] for s in chart.series)) for i, c in enumerate(chart.categories)}
    return lines, facts


def _stem(chart: StemChart, axis: _Axis) -> Tuple[List[str], Dict[str, Any]]:
    d = axis.c.decimals
    xs = sorted(chart.x)
    gap = min((b - a for a, b in zip(xs, xs[1:])), default=1.0)
    x_range = axis.c.x_range or (xs[0] - 0.6 * gap, xs[-1] + 0.6 * gap)
    values = [v for s in chart.series for v in s.values]
    y_range = axis.c.y_range or _value_range(min(values), max(values))
    k = len(chart.series)
    extra = [f"xtick={{{','.join(_n(x) for x in xs)}}}"] if len(xs) <= 25 and not axis.c.x_step else []
    lines = axis.header(x_range, y_range, extra + axis.grid("y"))
    for j, s in enumerate(chart.series):
        color = axis.color(j, s.color)
        shift = (j - (k - 1) / 2) * 0.12 * gap
        points = [(x + shift, v) for x, v in zip(chart.x, s.values)]
        for x, v in points:
            lines.append(f"  \\draw[{color}, very thick] (axis cs:{_n(x)},0) -- (axis cs:{_n(x)},{_n(v)});")
        options = _plot_options(color, s.mark, extra=["only marks"] + _skip_legend(s.name, axis))
        lines.append(f"  \\addplot[{options}] coordinates {{{_coords(points)}}};")
        entry = axis.legend_entry(s.name)
        if entry:
            lines.append(entry)
        if chart.value_labels:
            for x, v in points:
                anchor = "south" if v >= 0 else "north"
                lines.append(f"  \\node[anchor={anchor}, font=\\footnotesize, yshift=1pt] at (axis cs:{_n(x)},{_n(v)}) {{{_math(v, d)}}};")
    facts: Dict[str, Any] = {"series": []}
    for s in chart.series:
        total = sum(s.values)
        entry: Dict[str, Any] = {"name": s.name, "total": _r(total)}
        if total > 0:
            mean = sum(x * v for x, v in zip(chart.x, s.values)) / total
            var = sum(v * (x - mean) ** 2 for x, v in zip(chart.x, s.values)) / total
            entry.update(mean=_r(mean), variance=_r(var), standard_deviation=_r(math.sqrt(var)),
                         median=_r(stats.weighted_median(chart.x, s.values)),
                         mode=_r(chart.x[max(range(len(chart.x)), key=lambda i: s.values[i])]))
        facts["series"].append(entry)
    return lines, facts


def _histogram(chart: Histogram, axis: _Axis) -> Tuple[List[str], Dict[str, Any]]:
    d = axis.c.decimals
    bars, density = stats.histogram(chart)
    low, high = bars[0].lower, bars[-1].upper
    span = high - low
    if chart.polygon:
        # the polygon closes on the midpoints of the empty classes on either side
        low -= (bars[0].upper - bars[0].lower) / 2
        high += (bars[-1].upper - bars[-1].lower) / 2
    x_range = axis.c.x_range or (low - 0.05 * span, high + 0.05 * span)
    y_range = axis.c.y_range or _value_range(0, max(b.height for b in bars))
    bounds = sorted({b.lower for b in bars} | {b.upper for b in bars})
    extra = [f"xtick={{{','.join(_n(x) for x in bounds)}}}"] if not axis.c.x_step else []
    y_label = word("Frequency density" if density else "Count")
    lines = axis.header(x_range, y_range, extra + axis.grid("y"), y_label=y_label)
    for b in bars:
        lines.append(f"  \\filldraw[fill={chart.color}, draw=black] (axis cs:{_n(b.lower)},0) rectangle "
                     f"(axis cs:{_n(b.upper)},{_n(b.height)});")
        if chart.value_labels:
            lines.append(f"  \\node[anchor=south, font=\\footnotesize] at (axis cs:{_n((b.lower + b.upper) / 2)},{_n(b.height)}) "
                         f"{{{_math(b.count, d)}}};")
    if chart.polygon:
        first, last = bars[0], bars[-1]
        points = [(first.lower - (first.upper - first.lower) / 2, 0.0)]
        points += [((b.lower + b.upper) / 2, b.height) for b in bars]
        points.append((last.upper + (last.upper - last.lower) / 2, 0.0))
        lines.append(f"  \\addplot[red!80!black, thick, mark=*, mark size=1.5pt, forget plot] coordinates {{{_coords(points)}}};")
    summary = stats.grouped_summary(bars)
    total = summary["total"]
    facts: Dict[str, Any] = {
        "heights": "density" if density else "count",
        "classes": [
            {"class": [_r(b.lower), _r(b.upper)], "count": _r(b.count), "width": _r(b.upper - b.lower),
             "height": _r(b.height), "relative_frequency": _r(b.count / total) if total else None}
            for b in bars
        ],
        **{key: _r(v) for key, v in summary.items()},
    }
    modal = max(bars, key=lambda b: b.height)
    facts["modal_class"] = [_r(modal.lower), _r(modal.upper)]
    return lines, facts


def _line(chart: LineChart, axis: _Axis) -> Tuple[List[str], Dict[str, Any]]:
    xs = [p[0] for s in chart.series for p in s.points]
    ys = [p[1] for s in chart.series for p in s.points]
    x_range = axis.c.x_range or _pad(min(xs), max(xs), 0.05)
    y_range = axis.c.y_range or _pad(min(ys), max(ys), 0.12)
    lines = axis.header(x_range, y_range, axis.grid("both"))
    facts: Dict[str, Any] = {"series": []}
    for j, s in enumerate(chart.series):
        extra = (["smooth"] if s.smooth else []) + _skip_legend(s.name, axis)
        lines.append(f"  \\addplot[{_plot_options(axis.color(j, s.color), s.mark, s.line, extra)}] coordinates {{{_coords(s.points)}}};")
        entry = axis.legend_entry(s.name)
        if entry:
            lines.append(entry)
        values = [p[1] for p in s.points]
        top = max(s.points, key=lambda p: p[1])
        bottom = min(s.points, key=lambda p: p[1])
        facts["series"].append({"name": s.name, "count": len(values), "mean": _r(sum(values) / len(values)),
                                "maximum": [_r(top[0]), _r(top[1])], "minimum": [_r(bottom[0]), _r(bottom[1])]})
    return lines, facts


def _scatter(chart: ScatterPlot, axis: _Axis) -> Tuple[List[str], Dict[str, Any]]:
    d = axis.c.decimals
    points = [p for s in chart.series for p in s.points]
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    x_range = axis.c.x_range or _pad(min(xs), max(xs))
    y_range = axis.c.y_range or _pad(min(ys), max(ys), 0.12)
    lines = axis.header(x_range, y_range, axis.grid("both"))
    for j, s in enumerate(chart.series):
        options = _plot_options(axis.color(j, s.color), s.mark, extra=["only marks"] + _skip_legend(s.name, axis))
        lines.append(f"  \\addplot[{options}] coordinates {{{_coords(s.points)}}};")
        entry = axis.legend_entry(s.name)
        if entry:
            lines.append(entry)
    facts: Dict[str, Any] = {"count": len(points), "mean_x": _r(sum(xs) / len(xs)), "mean_y": _r(sum(ys) / len(ys))}
    reg = chart.regression
    if reg and reg.show:
        fit = stats.regression(points)
        sign = "+" if fit.intercept >= 0 else "-"
        equation = f"y = {num(fit.slope, max(d, 2))}x {sign} {num(abs(fit.intercept), max(d, 2))}"
        options = [reg.color, "thick", f"domain={_n(x_range[0])}:{_n(x_range[1])}", "samples=2"]
        if not (axis.c.legend and reg.equation_in_legend):
            options.append("forget plot")
        lines.append(f"  \\addplot[{', '.join(options)}] {{{_n(fit.slope)}*x + {_n(fit.intercept)}}};")
        if axis.c.legend and reg.equation_in_legend:
            lines.append(f"  \\addlegendentry{{${equation}$}}")
            axis.has_legend = True
        if reg.mean_point:
            lines.append(f"  \\addplot[only marks, mark=square*, mark size=2.2pt, {reg.color}, forget plot] "
                         f"coordinates {{({_n(fit.mean_x)},{_n(fit.mean_y)})}};")
            lines.append(f"  \\node[anchor=north west, {reg.color}, font=\\small] at (axis cs:{_n(fit.mean_x)},{_n(fit.mean_y)}) "
                         f"{{{axis.text(reg.mean_point_label)}}};")
        facts["regression"] = {
            "slope": _r(fit.slope), "intercept": _r(fit.intercept), "equation": equation,
            "correlation": _r(fit.r) if fit.r is not None else None,
            "r_squared": _r(fit.r ** 2) if fit.r is not None else None,
            "mean_point": [_r(fit.mean_x), _r(fit.mean_y)],
        }
    return lines, facts


def _boxplot(chart: BoxPlot, axis: _Axis) -> Tuple[List[str], Dict[str, Any]]:
    d = axis.c.decimals
    boxes = [stats.box(s, chart.quartiles, chart.outliers) for s in chart.series]
    k = len(boxes)
    low = min(min([b.minimum] + b.outliers) for b in boxes)
    high = max(max([b.maximum] + b.outliers) for b in boxes)
    v_range = (axis.c.x_range if chart.horizontal else axis.c.y_range) or _pad(low, high, 0.06)
    c_range = (0.4, k + 0.6)
    names = [axis.text(b.name) if b.name else str(i + 1) for i, b in enumerate(boxes)]
    tick_values = ",".join(str(i + 1) for i in range(k))
    show_names = k > 1 or bool(boxes[0].name)
    if chart.horizontal:
        labels = ",".join(f"{{{t}}}" for t in reversed(names))
        extra = ([f"ytick={{{tick_values}}}", f"yticklabels={{{labels}}}"] if show_names else ["ytick=\\empty"])
        extra += ["major y tick style={draw=none}"] + axis.grid("x")
        lines = axis.header(v_range, c_range, extra)
    else:
        labels = ",".join(f"{{{t}}}" for t in names)
        extra = ([f"xtick={{{tick_values}}}", f"xticklabels={{{labels}}}"] if show_names else ["xtick=\\empty"])
        extra += ["major x tick style={draw=none}"] + axis.grid("y")
        lines = axis.header(c_range, v_range, extra)

    def P(value: float, position: float) -> str:
        return f"(axis cs:{_n(value)},{_n(position)})" if chart.horizontal else f"(axis cs:{_n(position)},{_n(value)})"

    h, cap = 0.25, 0.12
    for i, (b, s) in enumerate(zip(boxes, chart.series)):
        color = axis.color(i, s.color)
        dark = mix(color, 70, "black")
        p = k - i if chart.horizontal else i + 1
        lines.append(f"  \\filldraw[fill={mix(color, 20, 'white')}, draw={dark}, thick] {P(b.q1, p - h)} rectangle {P(b.q3, p + h)};")
        lines.append(f"  \\draw[{dark}, very thick] {P(b.median, p - h)} -- {P(b.median, p + h)};")
        for end, edge in ((b.whisker_low, b.q1), (b.whisker_high, b.q3)):
            lines.append(f"  \\draw[{dark}, thick] {P(edge, p)} -- {P(end, p)};")
            lines.append(f"  \\draw[{dark}, thick] {P(end, p - cap)} -- {P(end, p + cap)};")
        for v in b.outliers:
            lines.append(f"  \\draw[{dark}, fill=white] {P(v, p)} circle[radius=2pt];")
        if chart.show_mean and b.mean is not None:
            lines.append(f"  \\node[{dark}, inner sep=0pt] at {P(b.mean, p)} {{$\\times$}};")
        if chart.value_labels:
            anchor = "north" if chart.horizontal else "east"
            for value in sorted({b.whisker_low, b.q1, b.median, b.q3, b.whisker_high}):
                lines.append(f"  \\node[anchor={anchor}, font=\\scriptsize, inner sep=2pt] at {P(value, p - h - 0.02)} "
                             f"{{{_math(value, d)}}};")
    facts: Dict[str, Any] = {"quartile_method": chart.quartiles, "series": []}
    for b in boxes:
        entry: Dict[str, Any] = {
            "name": b.name, "minimum": _r(b.minimum), "q1": _r(b.q1), "median": _r(b.median), "q3": _r(b.q3),
            "maximum": _r(b.maximum), "interquartile_range": _r(b.q3 - b.q1), "range": _r(b.maximum - b.minimum),
        }
        if b.mean is not None:
            entry.update(mean=_r(b.mean), count=b.count)
        if chart.outliers:
            entry.update(whiskers=[_r(b.whisker_low), _r(b.whisker_high)], outliers=[_r(v) for v in b.outliers])
        facts["series"].append(entry)
    return lines, facts


def _pie_labels(labels: List[Tuple[float, str]], r: float, gap: float = 0.42) -> Tuple[List[str], float]:
    """Place slice labels in two columns beside the pie, pushed apart so they never overlap.

    Each label sits at the height of its slice's middle; labels on the same side that would be
    closer than ``gap`` are spread out, and a thin leader line joins each label to its slice.
    Returns the TikZ lines and the height of the highest label."""
    out: List[str] = Parts()
    top = -math.inf
    for side in (1, -1):
        items = []
        for middle, text in labels:
            x = math.cos(math.radians(middle))
            if (x >= 0) == (side == 1):
                items.append([1.15 * r * math.sin(math.radians(middle)), middle, text])
        items.sort(key=lambda it: -it[0])
        for k in range(1, len(items)):
            items[k][0] = min(items[k][0], items[k - 1][0] - gap)
        # if the column ran off the bottom, push it back up
        low = -1.15 * r - 0.3
        if items and items[-1][0] < low:
            shift = low - items[-1][0]
            for it in items:
                it[0] += shift
            for k in range(len(items) - 2, -1, -1):
                items[k][0] = max(items[k][0], items[k + 1][0] + gap)
        for y, middle, text in items:
            top = max(top, y)
            ax, ay = r * math.cos(math.radians(middle)), r * math.sin(math.radians(middle))
            bx, by = (r + 0.25) * math.cos(math.radians(middle)), (r + 0.25) * math.sin(math.radians(middle))
            ex = side * max(abs(bx) + 0.2, r * 0.55 + 0.6)
            anchor = "west" if side == 1 else "east"
            with part("leaders"):
                out.append(f"  \\draw[gray, thin] ({_n(ax)},{_n(ay)}) -- ({_n(bx)},{_n(by)}) -- ({_n(ex)},{_n(y)});")
            with part("slice_labels"):
                out.append(f"  \\node[anchor={anchor}, font=\\small, inner sep=2pt] at ({_n(ex)},{_n(y)}) {{{text}}};")
    return out, top


def _pie(chart: PieChart, axis: _Axis) -> Tuple[List[str], Dict[str, Any]]:
    d = axis.c.decimals
    r = chart.radius
    total = sum(s.value for s in chart.slices)
    lines = Parts([r"\begin{tikzpicture}"])
    angle = chart.start_angle
    facts: Dict[str, Any] = {"total": _r(total), "slices": []}
    inner = 0.5 * r if chart.donut else 0.0
    outside: List[Tuple[float, str]] = []
    for i, s in enumerate(chart.slices):
        sweep = 360 * s.value / total
        start, end = angle, angle - sweep
        color = axis.color(i, s.color)
        with part("slices", s.label):
            if len(chart.slices) == 1:
                lines.append(f"  \\filldraw[fill={color}, draw=white, thick] (0,0) circle[radius={_n(r)}];")
            else:
                lines.append(f"  \\filldraw[fill={color}, draw=white, thick] (0,0) -- ({_n(start)}:{_n(r)}) "
                             f"arc[start angle={_n(start)}, end angle={_n(end)}, radius={_n(r)}] -- cycle;")
        middle = (start + end) / 2
        numbers = []
        percent = 100 * s.value / total
        if chart.percentages:
            numbers.append(f"${num(percent, min(d, 1))}\\,\\%$")
        if chart.values:
            numbers.append(_math(s.value, d))
        if chart.angles:
            numbers.append(f"${num(sweep, min(d, 1))}^\\circ$")
        label = axis.text(s.label)
        if numbers and sweep >= 22:
            inside = (0.5 * (r + inner) + 0.05 * r) if chart.donut else 0.62 * r
            stacked = " \\\\ ".join(numbers)
            with part("slice_values", f"value_{i + 1}"):
                lines.append(f"  \\node[font=\\small, white, align=center] at ({_n(middle)}:{_n(inside)}) {{{stacked}}};")
        elif numbers:
            label = f"{label} ({', '.join(numbers)})"
        outside.append((middle, label))
        facts["slices"].append({"label": s.label, "value": _r(s.value), "percentage": _r(percent), "angle": _r(sweep)})
        angle = end
    if chart.donut:
        with part("hole"):
            lines.append(f"  \\fill[white] (0,0) circle[radius={_n(inner)}];")
    label_lines, top = _pie_labels(outside, r)
    lines.extend(label_lines)
    if axis.c.title:
        with part("title"):
            lines.append(f"  \\node[font=\\bfseries] at (0,{_n(max(r + 0.6, top + 0.55))}) {{{axis.text(axis.c.title)}}};")
    lines.append(r"\end{tikzpicture}")
    return lines, facts


_UNITS = {"s": (1.0, "s"), "ms": (1e3, "ms"), "us": (1e6, "\\textmu s")}


def _periodic(chart: PeriodicChart, axis: _Axis) -> Tuple[List[str], Dict[str, Any]]:
    d = axis.c.decimals
    longest = max(s.T for s in chart.signals)
    unit = chart.time_unit
    if unit == "auto":
        unit = "s" if longest >= 1 else ("ms" if longest >= 1e-3 else "us")
    scale, unit_text = _UNITS[unit]
    t0, t1 = axis.c.x_range or (0.0, chart.periods * longest)
    top = max(abs(s.offset) + s.amplitude for s in chart.signals)
    y_range = axis.c.y_range or (-1.35 * top, 1.35 * top)
    x_label = f"$t$ ({unit_text})"
    y_label = "$u$" if not axis.c.y_label else None
    extra: List[str] = []
    lines = axis.header((t0 * scale, t1 * scale), y_range, extra + axis.grid("both"),
                        x_label=x_label, y_label=y_label, middle=True)

    if chart.amplitude_lines:
        for j, s in enumerate(chart.signals):
            for sign in (1, -1):
                level = s.offset + sign * s.amplitude
                lines.append(f"  \\draw[densely dotted, {axis.color(j, s.color)}] (axis cs:{_n(t0 * scale)},{_n(level)}) -- "
                             f"(axis cs:{_n(t1 * scale)},{_n(level)});")
    for j, s in enumerate(chart.signals):
        color = axis.color(j, s.color)
        T = s.T * scale
        style = [color, "thick"] + ([s.line] if s.line != "solid" else []) + _skip_legend(s.name, axis)
        if s.waveform in ("sine", "cosine"):
            fn = "sin" if s.waveform == "sine" else "cos"
            decay = f"exp(-x/{_n(s.damping * scale)})*" if s.damping else ""
            expr = f"{_n(s.offset)} + {_n(s.amplitude)}*{decay}{fn}(2*pi*x/{_n(T)} + {_n(s.phase)})"
            samples = int(min(1500, max(200, 60 * (t1 - t0) / s.T)))
            style += [f"domain={_n(t0 * scale)}:{_n(t1 * scale)}", f"samples={samples}"]
            lines.append(f"  \\addplot[{', '.join(style)}] {{{expr}}};")
        else:
            points = [(t * scale, v) for t, v in stats.polyline(s, t0, t1)]
            lines.append(f"  \\addplot[{', '.join(style)}] coordinates {{{_coords(points)}}};")
        entry = axis.legend_entry(s.name)
        if entry:
            lines.append(entry)
        if s.envelope:
            for sign in (1, -1):
                lines.append(f"  \\addplot[{color}, dashed, thin, domain={_n(t0 * scale)}:{_n(t1 * scale)}, samples=80, forget plot] "
                             f"{{{_n(s.offset)} + {sign}*{_n(s.amplitude)}*exp(-x/{_n(s.damping * scale)})}};")

    if chart.period_mark:
        s = chart.signals[0]
        start = _next_peak(s, t0 + 0.2 * (t1 - t0))
        if start + s.T > t1:
            start = _next_peak(s, t0)
        if start + s.T <= t1:
            y = s.offset + s.amplitude * 1.12
            a, b = start * scale, (start + s.T) * scale
            lines.append(f"  \\draw[densely dotted, gray] (axis cs:{_n(a)},{_n(stats.signal_value(s, start))}) -- (axis cs:{_n(a)},{_n(y)});")
            lines.append(f"  \\draw[densely dotted, gray] (axis cs:{_n(b)},{_n(stats.signal_value(s, start + s.T))}) -- (axis cs:{_n(b)},{_n(y)});")
            lines.append(f"  \\draw[<->, >=stealth, thick] (axis cs:{_n(a)},{_n(y)}) -- (axis cs:{_n(b)},{_n(y)}) "
                         f"node[midway, above, font=\\small, fill=white, inner sep=1pt] {{$T = {num(s.T * scale, d)}$ {unit_text}}};")

    facts: Dict[str, Any] = {"time_unit": unit, "signals": []}
    for s in chart.signals:
        entry: Dict[str, Any] = {
            "name": s.name, "waveform": s.waveform, "amplitude": _r(s.amplitude), "peak_to_peak": _r(2 * s.amplitude),
            "period": _r(s.T), "frequency": _r(1 / s.T), "angular_frequency": _r(2 * math.pi / s.T),
            "phase_rad": _r(s.phase), "phase_deg": _r(math.degrees(s.phase)), "offset": _r(s.offset),
        }
        if s.damping is None:
            rms = {"sine": 1 / math.sqrt(2), "cosine": 1 / math.sqrt(2), "square": 1.0}.get(s.waveform, 1 / math.sqrt(3))
            entry["rms"] = _r(math.sqrt(s.offset ** 2 + (s.amplitude * rms) ** 2))
        else:
            entry["damping_time_constant"] = _r(s.damping)
        facts["signals"].append(entry)

    if chart.phase_shift:
        names = [s.name for s in chart.signals]
        ref, other = (chart.signals[names.index(n)] for n in chart.phase_shift.between)
        delta, shift = stats.time_shift(ref, other)
        facts["phase_shift"] = {
            "between": list(chart.phase_shift.between), "phase_difference_rad": _r(delta),
            "phase_difference_deg": _r(math.degrees(delta)), "time_shift": _r(shift),
            "lagging": chart.phase_shift.between[1] if delta > 1e-12 else (chart.phase_shift.between[0] if delta < -1e-12 else None),
        }
        if abs(shift) > 1e-15:
            first = _next_peak(ref, t0 + 0.3 * (t1 - t0))
            a, b = first, first + shift
            if max(a, b) > t1:
                a, b = a - ref.T, b - ref.T
            if min(a, b) < t0:
                a, b = a + ref.T, b + ref.T
            if max(a, b) <= t1:
                y = top * 1.2
                lines.append(f"  \\draw[densely dotted, gray] (axis cs:{_n(a * scale)},{_n(stats.signal_value(ref, a))}) -- (axis cs:{_n(a * scale)},{_n(y)});")
                lines.append(f"  \\draw[densely dotted, gray] (axis cs:{_n(b * scale)},{_n(stats.signal_value(other, b))}) -- (axis cs:{_n(b * scale)},{_n(y)});")
                lines.append(f"  \\draw[<->, >=stealth, thick] (axis cs:{_n(a * scale)},{_n(y)}) -- (axis cs:{_n(b * scale)},{_n(y)}) "
                             f"node[midway, above=2pt, font=\\small, fill=white, inner sep=1pt] "
                             f"{{$\\Delta t = {num(abs(shift) * scale, d)}$ {unit_text}, "
                             f"$\\varphi = {num(math.degrees(abs(delta)), 1)}^\\circ$}};")
    return lines, facts


def _next_peak(s, t0: float) -> float:
    """The first time at or after t0 where the signal (undamped) reaches its maximum."""
    peak_fraction = {"sine": 0.25, "cosine": 0.0, "square": 0.0, "triangle": 0.5, "sawtooth": 1.0}[s.waveform]
    base = (peak_fraction * 2 * math.pi - s.phase) / (2 * math.pi) * s.T
    k = math.ceil((t0 - base) / s.T - 1e-9)
    return base + k * s.T


def _r(value: Optional[float]) -> Optional[float]:
    if value is None:
        return None
    return round(float(value), 6) + 0.0


_DRAW = {
    "bar": _bar, "stem": _stem, "histogram": _histogram, "line": _line,
    "scatter": _scatter, "boxplot": _boxplot, "pie": _pie, "periodic": _periodic,
}


def _named(chart) -> bool:
    """Whether the chart has anything to put in a legend."""
    items = getattr(chart, "series", None) or getattr(chart, "signals", None) or []
    if chart.type in ("boxplot", "pie", "histogram"):
        return False
    if any(getattr(item, "name", None) for item in items):
        return True
    reg = getattr(chart, "regression", None)
    return bool(reg and reg.show and reg.equation_in_legend)


def _render(spec: ChartSpec) -> Tuple[List[str], Dict[str, Any]]:
    axis = _Axis(spec.config)
    axis.legend_wanted = _named(spec.chart)
    if spec.config.legend and axis.legend_wanted and not spec.config.legend_position and spec.chart.type != "pie":
        from .scene import ChartScene

        with no_styling():
            drawn = ChartScene(spec)
            drawn.build()
        axis.legend_position = drawn.legend_place() if drawn.entries else axis.legend_position
    lines, facts = _DRAW[spec.chart.type](spec.chart, axis)
    if spec.chart.type != "pie":
        lines += _Axis.footer()
    return [line for line in lines if line], facts


@register
class ChartTool(BaseTool):
    name = "chart"
    aliases = ("statistics", "statistic_chart", "stat_chart")
    domain = "statistics"
    layout_strategy = "width"
    layout_width_field = "config.width"
    layout_height_field = "config.height"
    summary = "Statistical charts (bars, stems, histograms, lines, scatter with regression, box plots, pies) and periodic signals."
    spec_model = ChartSpec

    def to_tikz(self, spec: ChartSpec) -> str:
        return "\n".join(_render(spec)[0])

    def to_scene(self, spec: ChartSpec):
        """The chart for Typst: the same numbers, drawn on a PGFPlots-like axis."""
        from .scene import ChartScene

        return ChartScene(spec).build()

    def facts(self, spec: ChartSpec) -> Dict[str, Any]:
        facts = _render(spec)[1]
        return {"type": spec.chart.type, **facts}
