"""The ``chart`` tool's figures as scenes, for the Typst engine.

The LaTeX engine keeps PGFPlots (see :mod:`.tool`). Typst gets the same
figures from :class:`~rockcompass.tools._axis.Axis`, which follows PGFPlots'
own rules, from the same numbers: every bar end, quartile, density, regression
line and sample is computed once, by :mod:`.stats` and the helpers of
:mod:`.tool`. A pie has no axis: its TikZ is read back as it is.
"""

import math
from typing import List, Optional, Sequence, Tuple

from ...drafting.drawing import text_size
from ...render.escape import safe_mixed
from ...scene import P, Scene
from ...style import no_styling, part, stack
from ...words import word
from .._axis import _crosses, _overlap, Axis, AxisTicks, LegendEntry, draw_mark, drawn_lines, smooth_path
from . import stats
from .schema import DEFAULT_PALETTE, ChartSpec

PT = 2.54 / 72.27   # centimetres per TeX point


def _spots(items):
    """The boxes of the texts, marks and filled shapes of a scene (cm)."""
    for item in items:
        if hasattr(item, "items") and not hasattr(item, "path"):
            yield from _spots(item.items)
        elif hasattr(item, "path"):
            points = [p for op in item.path.ops for p in op[1:] if isinstance(p, tuple) and len(p) == 2
                      and all(isinstance(c, (int, float)) for c in p)]
            if points and getattr(item, "command", "") != "draw":
                xs, ys = [p[0] for p in points], [p[1] for p in points]
                yield min(xs) - 0.05, min(ys) - 0.05, max(xs) + 0.05, max(ys) + 0.05
        elif hasattr(item, "at") and isinstance(getattr(item, "content", None), str) and isinstance(item.at, tuple):
            w, h = text_size(item.content, "\\footnotesize")
            x, y = item.at
            yield x - w, y - h, x + w, y + h


class ChartScene:
    """One chart drawn with an :class:`Axis`, in PGFPlots' painting order."""

    def __init__(self, spec: ChartSpec) -> None:
        from .tool import _named

        self.spec = spec
        self.c = spec.config
        self.chart = spec.chart
        self.palette = list(self.c.palette or DEFAULT_PALETTE)
        self.legend_wanted = _named(spec.chart)
        self.scene = Scene()
        self.axis: Optional[Axis] = None
        self.entries: List[LegendEntry] = []

    # -- helpers --------------------------------------------------------------------------
    def color(self, index: int, explicit: Optional[str]) -> str:
        return explicit or self.palette[index % len(self.palette)]

    @staticmethod
    def text(value: Optional[str]) -> str:
        return safe_mixed(value) if value else ""

    def frame(self, x_range: Tuple[float, float], y_range: Tuple[float, float], grid: Optional[str],
              x_ticks: Optional[AxisTicks] = None, y_ticks: Optional[AxisTicks] = None,
              middle: bool = False, x_marks: bool = True, y_marks: bool = True,
              x_label_options: str = "") -> Axis:
        """The axis of the chart (``_Axis.header`` for PGFPlots), with its grid and ticks drawn."""
        c = self.c
        if middle:
            # enlarge x limits={rel=0.04, upper}
            x_range = (x_range[0], x_range[1] + 0.04 * (x_range[1] - x_range[0]))
            x_label_options = "fill=white, fill opacity=0.85, text opacity=1, inner sep=1pt"
        self.axis = axis = Axis(
            width=c.width, height=c.height, x_range=x_range, y_range=y_range,
            lines="middle" if middle else "left", arrows=middle,
            x_ticks=x_ticks or AxisTicks(step=c.x_step), y_ticks=y_ticks or AxisTicks(step=c.y_step),
            grid="major" if (c.grid and grid) else "none", grid_axes=grid or "both",
            grid_options="thin, gray!25", tick_label_font="\\small",
            x_tick_marks=x_marks, y_tick_marks=y_marks, x_tick_label_options=x_label_options,
        )
        axis.draw_background(self.scene)
        self.data_from = len(self.scene.items)
        return axis

    def p(self, x: float, y: float) -> Tuple[float, float]:
        return self.axis.p(x, y)

    def legend(self, name: Optional[str], entry: LegendEntry) -> None:
        if self.c.legend and name:
            entry.text = self.text(name)
            entry.names = stack()
            self.entries.append(entry)

    def finish(self, x_label: str = "", y_label: str = "", middle: bool = False) -> Scene:
        """Axis labels, title and legend, drawn after the data as PGFPlots draws them."""
        c, axis, scene = self.c, self.axis, self.scene
        x_text = self.text(c.x_label) if c.x_label else x_label
        y_text = self.text(c.y_label) if c.y_label else y_label
        axis.draw_labels(scene, x_text, y_text, middle_style=middle)
        if c.title:
            axis.draw_title(scene, self.text(c.title), 6.0 + (2 * 4.30554 if middle else 0.0))
        if c.legend and self.legend_wanted and self.entries:
            for entry in self.entries:
                axis.add_legend(entry)
            axis.draw_legend(scene, self.legend_place(), "left", font="\\small")
        return scene

    def legend_place(self) -> str:
        """The place asked for, or the first corner of the frame where the legend covers nothing that is drawn."""
        if self.c.legend_position:
            return self.c.legend_position
        axis = self.axis
        sizes = [text_size(entry.text, "\\small") for entry in self.entries]
        w = max(size[0] for size in sizes) + 1.05                          # with its frame and the samples
        h = sum(max(size[1], 0.36) for size in sizes) + 0.25
        lines = drawn_lines(self.scene.items[self.data_from:])
        spots = list(_spots(self.scene.items[self.data_from:]))
        for name, u, v in (("north east", 1, 1), ("north west", 0, 1), ("south east", 1, 0), ("south west", 0, 0)):
            x = 0.97 * axis.w - w if u else 0.03 * axis.w
            y = 0.97 * axis.h - h if v else 0.03 * axis.h
            box = (x, y, x + w, y + h)
            if not any(_overlap(box, spot) for spot in spots) and not any(_crosses(line, box) for line in lines):
                return name
        return "outer north east"

    def plot_options(self, color: str, line: str = "solid") -> str:
        """A ``\\addplot[color, thick, ...]`` line as scene options."""
        options = [f"draw={color}", "thick"]
        if line == "dashdotted":
            options.append("dash pattern=on 3pt off 2pt on \\the\\pgflinewidth off 2pt")
        elif line != "solid":
            options.append(line)
        return ", ".join(options)

    def marks(self, points: Sequence[Tuple[float, float]], mark: str, color: str,
              size: float = 2.0, thick: bool = True) -> None:
        """PGFPlots' marks: filled with the colour (``mark options={fill=color, solid}``)."""
        if mark == "none":
            return
        width = ", thick" if thick else ""
        fill = f", fill={color}" if mark not in ("x", "+", "o") else (", fill=white" if mark == "o" else "")
        for x, y in points:
            draw_mark(self.scene, mark, self.p(x, y), size, f"draw={color}{fill}{width}")

    def mark_entry(self, mark: str, color: str, line: Optional[str], size: float = 2.0) -> LegendEntry:
        fill = f", fill={color}" if mark not in ("x", "+", "o") else (", fill=white" if mark == "o" else "")
        return LegendEntry("", image="line" if line is not None else "mark",
                           options=line or "", mark=None if mark == "none" else mark,
                           mark_options=f"draw={color}{fill}, thick", mark_size=size)

    def node(self, x: float, y: float, text: str, options: str) -> None:
        self.scene.node(self.p(x, y), text, options)

    def series(self, index: int, name: Optional[str]):
        """The part of one series: its number, and its own name when it has one."""
        return part("series", f"series_{index + 1}", *([name] if name else []))

    # -- charts -------------------------------------------------------------------------------
    def build(self) -> Scene:
        return getattr(self, "_" + self.chart.type)()

    def _bar(self) -> Scene:
        from .tool import _math, _value_range, mix

        chart, d = self.chart, self.c.decimals
        n, k = len(chart.categories), len(chart.series)
        colors = [self.color(j, s.color) for j, s in enumerate(chart.series)]
        rects = []
        totals = [0.0] * n
        for i in range(n):
            base = 0.0
            for j, s in enumerate(chart.series):
                value = s.values[i]
                if chart.stacked:
                    a, b = i + 1 - chart.bar_width / 2, i + 1 + chart.bar_width / 2
                    rects.append((a, b, base, base + value, colors[j], value, i, j))
                    base += value
                else:
                    w = chart.bar_width / k
                    a = i + 1 - chart.bar_width / 2 + j * w
                    rects.append((a, a + w, 0.0, value, colors[j], value, i, j))
            totals[i] = base
        values = [r[3] for r in rects] + [r[2] for r in rects]
        v_range = (self.c.x_range if chart.horizontal else self.c.y_range) or _value_range(min(values), max(values))
        c_range = (0.4, n + 0.6)
        names = [self.text(c) for c in chart.categories]

        def pos(i: float) -> float:
            return n + 1 - i if chart.horizontal else i

        labels = list(reversed(names)) if chart.horizontal else names
        ticks = AxisTicks(explicit=[(i + 1, labels[i]) for i in range(n)])
        if chart.horizontal:
            self.frame(v_range, c_range, "x", y_ticks=ticks, y_marks=False)
        else:
            rotate = "rotate=35, anchor=north east" if max(len(c) for c in chart.categories) > 10 and n > 4 else ""
            self.frame(c_range, v_range, "y", x_ticks=ticks, x_marks=False, x_label_options=rotate)
        for j, s in enumerate(chart.series):
            with self.series(j, s.name):
                self.legend(s.name, LegendEntry("", image="area", options=f"fill={colors[j]}, draw={mix(colors[j], 60, 'black')}"))

        def at(value: float, place: float) -> Tuple[float, float]:
            return (value, place) if chart.horizontal else (place, value)

        for a, b, low, high, color, value, i, j in rects:
            middle = pos((a + b) / 2)
            p, q = middle - (b - a) / 2, middle + (b - a) / 2
            with part("bars", chart.categories[i], f"series_{j + 1}", *([chart.series[j].name] if chart.series[j].name else [])):
                self.scene.rect(self.p(*at(low, p)), self.p(*at(high, q)),
                                f"fill={color}, draw={mix(color, 60, 'black')}", "filldraw")
            if not chart.value_labels:
                continue
            with part("value_labels", chart.categories[i]):
                if chart.stacked:
                    if abs(high - low) > 0.06 * (v_range[1] - v_range[0]):
                        self.node(*at((low + high) / 2, middle), _math(value, d), "font=\\scriptsize, white")
                elif chart.horizontal:
                    self.node(*at(value, middle), _math(value, d), f"anchor={'west' if value >= 0 else 'east'}, font=\\footnotesize")
                else:
                    self.node(*at(value, middle), _math(value, d), f"anchor={'south' if value >= 0 else 'north'}, font=\\footnotesize")
        if chart.stacked and chart.value_labels:
            for i, total in enumerate(totals):
                anchor = "west" if chart.horizontal else "south"
                with part("value_labels", "totals"):
                    self.node(*at(total, pos(i + 1)), _math(total, d), f"anchor={anchor}, font=\\footnotesize\\bfseries")
        return self.finish()

    def _stem(self) -> Scene:
        from .tool import _math, _value_range

        chart, d = self.chart, self.c.decimals
        xs = sorted(chart.x)
        gap = min((b - a for a, b in zip(xs, xs[1:])), default=1.0)
        x_range = self.c.x_range or (xs[0] - 0.6 * gap, xs[-1] + 0.6 * gap)
        values = [v for s in chart.series for v in s.values]
        y_range = self.c.y_range or _value_range(min(values), max(values))
        x_ticks = AxisTicks(explicit=[(x, None) for x in xs]) if len(xs) <= 25 and not self.c.x_step else None
        self.frame(x_range, y_range, "y", x_ticks=x_ticks)
        k = len(chart.series)
        for j, s in enumerate(chart.series):
            with self.series(j, s.name):
                color = self.color(j, s.color)
                shift = (j - (k - 1) / 2) * 0.12 * gap
                points = [(x + shift, v) for x, v in zip(chart.x, s.values)]
                for x, v in points:
                    with part("stems"):
                        self.scene.line([self.p(x, 0), self.p(x, v)], f"draw={color}, very thick")
                with part("points"):
                    self.marks(points, s.mark, color)
                with part("points"):
                    self.legend(s.name, self.mark_entry(s.mark, color, None))
                if chart.value_labels:
                    for x, v in points:
                        with part("value_labels"):
                            self.node(x, v, _math(v, d), f"anchor={'south' if v >= 0 else 'north'}, font=\\footnotesize, yshift=1pt")
        return self.finish()

    def _histogram(self) -> Scene:
        from .tool import _math, _value_range

        chart, d = self.chart, self.c.decimals
        bars, density = stats.histogram(chart)
        low, high = bars[0].lower, bars[-1].upper
        span = high - low
        if chart.polygon:
            low -= (bars[0].upper - bars[0].lower) / 2
            high += (bars[-1].upper - bars[-1].lower) / 2
        x_range = self.c.x_range or (low - 0.05 * span, high + 0.05 * span)
        y_range = self.c.y_range or _value_range(0, max(b.height for b in bars))
        bounds = sorted({b.lower for b in bars} | {b.upper for b in bars})
        x_ticks = AxisTicks(explicit=[(x, None) for x in bounds]) if not self.c.x_step else None
        self.frame(x_range, y_range, "y", x_ticks=x_ticks)
        for k, b in enumerate(bars, start=1):
            with part("bars", f"class_{k}"):
                self.scene.rect(self.p(b.lower, 0), self.p(b.upper, b.height), f"fill={chart.color}, draw=black", "filldraw")
            if chart.value_labels:
                with part("value_labels", f"value_{k}"):
                    self.node((b.lower + b.upper) / 2, b.height, _math(b.count, d), "anchor=south, font=\\footnotesize")
        if chart.polygon:
            first, last = bars[0], bars[-1]
            points = [(first.lower - (first.upper - first.lower) / 2, 0.0)]
            points += [((b.lower + b.upper) / 2, b.height) for b in bars]
            points.append((last.upper + (last.upper - last.lower) / 2, 0.0))
            color = "red!80!black"
            with part("polygon"):
                self.scene.line([self.p(x, y) for x, y in points], f"draw={color}, thick")
                self.marks(points, "*", color, size=1.5)
        return self.finish(y_label=word("Frequency density" if density else "Count"))

    def _line(self) -> Scene:
        from .tool import _pad

        chart = self.chart
        xs = [p[0] for s in chart.series for p in s.points]
        ys = [p[1] for s in chart.series for p in s.points]
        x_range = self.c.x_range or _pad(min(xs), max(xs), 0.05)
        y_range = self.c.y_range or _pad(min(ys), max(ys), 0.12)
        self.frame(x_range, y_range, "both")
        for j, s in enumerate(chart.series):
            with self.series(j, s.name):
                color = self.color(j, s.color)
                options = self.plot_options(color, s.line)
                points = [self.p(x, y) for x, y in s.points]
                with part("curves"):
                    if s.smooth and len(points) > 2:
                        self.scene.draw(smooth_path(points), options)
                    else:
                        self.scene.line(points, options)
                with part("points"):
                    self.marks(s.points, s.mark, color)
                self.legend(s.name, self.mark_entry(s.mark, color, options))
        return self.finish()

    def _scatter(self) -> Scene:
        from .tool import _pad, num

        chart, d = self.chart, self.c.decimals
        points = [p for s in chart.series for p in s.points]
        xs, ys = [p[0] for p in points], [p[1] for p in points]
        x_range = self.c.x_range or _pad(min(xs), max(xs))
        y_range = self.c.y_range or _pad(min(ys), max(ys), 0.12)
        self.frame(x_range, y_range, "both")
        for j, s in enumerate(chart.series):
            with self.series(j, s.name):
                color = self.color(j, s.color)
                with part("points"):
                    self.marks(s.points, s.mark, color)
                with part("points"):
                    self.legend(s.name, self.mark_entry(s.mark, color, None))
        reg = chart.regression
        if reg and reg.show:
            fit = stats.regression(points)
            sign = "+" if fit.intercept >= 0 else "-"
            equation = f"y = {num(fit.slope, max(d, 2))}x {sign} {num(abs(fit.intercept), max(d, 2))}"
            a, b = x_range
            options = f"draw={reg.color}, thick"
            with part("regression"):
                self.scene.line([self.p(a, fit.slope * a + fit.intercept), self.p(b, fit.slope * b + fit.intercept)], options)
            if self.c.legend and reg.equation_in_legend:
                with part("regression"):
                    self.entries.append(LegendEntry(f"${equation}$", options=options, names=stack()))
            if reg.mean_point:
                with part("regression", "mean_point"):
                    draw_mark(self.scene, "square*", self.p(fit.mean_x, fit.mean_y), 2.2,
                              f"draw={reg.color}, fill={reg.color}")
                    self.node(fit.mean_x, fit.mean_y, self.text(reg.mean_point_label),
                              f"anchor=north west, {reg.color}, font=\\small")
        return self.finish()

    def _boxplot(self) -> Scene:
        from .tool import _math, _pad, mix

        chart, d = self.chart, self.c.decimals
        boxes = [stats.box(s, chart.quartiles, chart.outliers) for s in chart.series]
        k = len(boxes)
        low = min(min([b.minimum] + b.outliers) for b in boxes)
        high = max(max([b.maximum] + b.outliers) for b in boxes)
        v_range = (self.c.x_range if chart.horizontal else self.c.y_range) or _pad(low, high, 0.06)
        c_range = (0.4, k + 0.6)
        names = [self.text(b.name) if b.name else str(i + 1) for i, b in enumerate(boxes)]
        show_names = k > 1 or bool(boxes[0].name)
        labels = list(reversed(names)) if chart.horizontal else names
        ticks = AxisTicks(explicit=[(i + 1, labels[i]) for i in range(k)] if show_names else [])
        if chart.horizontal:
            self.frame(v_range, c_range, "x", y_ticks=ticks, y_marks=False)
        else:
            self.frame(c_range, v_range, "y", x_ticks=ticks, x_marks=False)

        def P_(value: float, position: float) -> Tuple[float, float]:
            return self.p(value, position) if chart.horizontal else self.p(position, value)

        h, cap = 0.25, 0.12
        for i, (b, s) in enumerate(zip(boxes, chart.series)):
            with part("series", f"series_{i + 1}", *([b.name] if b.name else [])):
                color = self.color(i, s.color)
                dark = mix(color, 70, "black")
                p = k - i if chart.horizontal else i + 1
                with part("boxes"):
                    self.scene.rect(P_(b.q1, p - h), P_(b.q3, p + h), f"fill={mix(color, 20, 'white')}, draw={dark}, thick", "filldraw")
                with part("medians"):
                    self.scene.line([P_(b.median, p - h), P_(b.median, p + h)], f"draw={dark}, very thick")
                for end, edge in ((b.whisker_low, b.q1), (b.whisker_high, b.q3)):
                    with part("whiskers"):
                        self.scene.line([P_(edge, p), P_(end, p)], f"draw={dark}, thick")
                        self.scene.line([P_(end, p - cap), P_(end, p + cap)], f"draw={dark}, thick")
                for v in b.outliers:
                    with part("outliers"):
                        self.scene.circle(P_(v, p), 2 * PT, f"draw={dark}, fill=white", "filldraw")
                if chart.show_mean and b.mean is not None:
                    with part("means"):
                        self.scene.node(P_(b.mean, p), "$\\times$", f"{dark}, inner sep=0pt")
                if chart.value_labels:
                    anchor = "north" if chart.horizontal else "east"
                    for value in sorted({b.whisker_low, b.q1, b.median, b.q3, b.whisker_high}):
                        with part("value_labels"):
                            self.scene.node(P_(value, p - h - 0.02), _math(value, d), f"anchor={anchor}, font=\\scriptsize, inner sep=2pt")
        return self.finish()

    def _periodic(self) -> Scene:
        from .tool import _UNITS, _next_peak, num

        chart, d = self.chart, self.c.decimals
        longest = max(s.T for s in chart.signals)
        unit = chart.time_unit
        if unit == "auto":
            unit = "s" if longest >= 1 else ("ms" if longest >= 1e-3 else "us")
        scale, unit_text = _UNITS[unit]
        t0, t1 = self.c.x_range or (0.0, chart.periods * longest)
        top = max(abs(s.offset) + s.amplitude for s in chart.signals)
        y_range = self.c.y_range or (-1.35 * top, 1.35 * top)
        self.frame((t0 * scale, t1 * scale), y_range, "both", middle=True)
        scene = self.scene
        if chart.amplitude_lines:
            for j, s in enumerate(chart.signals):
                for sign in (1, -1):
                    level = s.offset + sign * s.amplitude
                    with self.series(j, s.name), part("amplitude_lines"):
                        scene.line([self.p(t0 * scale, level), self.p(t1 * scale, level)],
                                   f"densely dotted, draw={self.color(j, s.color)}")
        for j, s in enumerate(chart.signals):
            with self.series(j, s.name):
                color = self.color(j, s.color)
                options = self.plot_options(color, s.line)
                if s.waveform in ("sine", "cosine"):
                    samples = int(min(1500, max(200, 60 * (t1 - t0) / s.T)))
                    points = []
                    for i in range(samples):
                        t = t0 + (t1 - t0) * i / (samples - 1)
                        points.append(self.p(t * scale, stats.signal_value(s, t)))
                else:
                    points = [self.p(t * scale, v) for t, v in stats.polyline(s, t0, t1)]
                with part("curves"):
                    scene.line(points, options)
                    self.legend(s.name, LegendEntry("", options=options))
                if s.envelope:
                    for sign in (1, -1):
                        pts = []
                        for i in range(80):
                            t = t0 + (t1 - t0) * i / 79
                            pts.append(self.p(t * scale, s.offset + sign * s.amplitude * math.exp(-t / s.damping)))
                        with part("envelope"):
                            scene.line(pts, f"draw={color}, dashed, thin")
        if chart.period_mark:
            s = chart.signals[0]
            start = _next_peak(s, t0 + 0.2 * (t1 - t0))
            if start + s.T > t1:
                start = _next_peak(s, t0)
            if start + s.T <= t1:
                y = s.offset + s.amplitude * 1.12
                a, b = start * scale, (start + s.T) * scale
                with part("period_mark", "T"):
                    self._span(a, b, y, stats.signal_value(s, start), stats.signal_value(s, start + s.T),
                               f"$T = {num(s.T * scale, d)}$ {unit_text}", "above")
        if chart.phase_shift:
            names = [s.name for s in chart.signals]
            ref, other = (chart.signals[names.index(n)] for n in chart.phase_shift.between)
            delta, shift = stats.time_shift(ref, other)
            if abs(shift) > 1e-15:
                first = _next_peak(ref, t0 + 0.3 * (t1 - t0))
                a, b = first, first + shift
                if max(a, b) > t1:
                    a, b = a - ref.T, b - ref.T
                if min(a, b) < t0:
                    a, b = a + ref.T, b + ref.T
                if max(a, b) <= t1:
                    text = (f"$\\Delta t = {num(abs(shift) * scale, d)}$ {unit_text}, "
                            f"$\\varphi = {num(math.degrees(abs(delta)), 1)}^\\circ$")
                    with part("phase_shift"):
                        self._span(a * scale, b * scale, top * 1.2, stats.signal_value(ref, a),
                                   stats.signal_value(other, b), text, "above=2pt")
        return self.finish(x_label=f"$t$ ({unit_text})", y_label="$u$" if not self.c.y_label else "", middle=True)

    def _span(self, a: float, b: float, y: float, ya: float, yb: float, text: str, above: str) -> None:
        """Dotted guides from the signal up to ``y`` and an arrow between them, with its text."""
        with part("guides"):
            self.scene.line([self.p(a, ya), self.p(a, y)], "densely dotted, gray")
            self.scene.line([self.p(b, yb), self.p(b, y)], "densely dotted, gray")
        self.scene.draw(P().move(self.p(a, y)).line(self.p(b, y)), "<->, >=stealth, thick")
        middle = self.p((a + b) / 2, y)
        # A node on the thick arrow: its outer sep is half that line width.
        self.scene.node(middle, text, f"{above}, thick, font=\\small, fill=white, inner sep=1pt")

    def _pie(self) -> Scene:
        from ...scene.reader import from_tikz
        from .tool import _render

        lines = _render(self.spec)[0]
        with no_styling():                                                   # the lines have their looks
            return from_tikz("\n".join(lines))
