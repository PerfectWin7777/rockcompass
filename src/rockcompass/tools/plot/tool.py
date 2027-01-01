"""The ``plot`` tool: graphs of functions with PGFPlots."""

from __future__ import annotations

import importlib
import math
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from ...drafting.drawing import text_size
from ...registry import register
from ...render.escape import math_label, safe_mixed
from ...scene import Ref, Scene
from ...style import no_styling, part, wanted
from ...words import pgf_numbers
from .._axis import PT, Axis, AxisTicks, LegendEntry, draw_mark, drawn_lines, print_number, sample_pieces, smooth_path
from .._base import BaseTool

from .schema import (
    AreaElement,
    AsymptoteElement,
    FunctionElement,
    InlineLabel,
    PlotSpec,
    PointsElement,
    Style,
    TangentElement,
    TextElement,
)


class _Lazy:
    """A module imported on first use: sympy takes a quarter of a second to load."""

    def __init__(self, name: str):
        self._name = name
        self._module = None

    def __getattr__(self, attr: str):
        if self._module is None:
            self._module = importlib.import_module(self._name, __package__)
        return getattr(self._module, attr)


sympy = _Lazy("sympy")
ex = _Lazy(".expression")


def _num(value: float) -> str:
    return f"{float(value):.6g}"


def _line_options(style: Style) -> List[str]:
    options = [style.color, style.thickness]
    if style.line != "solid":
        options.append(style.line)
    return options


def _label_options(label: InlineLabel, default_color: str) -> str:
    options = [label.anchor, label.color or default_color]
    if label.rotate is not None:
        options.append(f"rotate={label.rotate:g}")
    return ", ".join(options)


def _place(label: InlineLabel, x: float, y: float, default_color: str) -> str:
    return (f"  \\node[{_label_options(label, default_color)}] at (axis cs:{_num(x)},{_num(y)}) "
            f"{{{math_label(label.text)}}};")


class _Plot:
    """Everything computed once for a specification: ranges, singularities, curves."""

    def __init__(self, spec: PlotSpec) -> None:
        self.spec = spec
        self.config = spec.config
        self.x_min, self.x_max = self.config.x_range
        self.vertical = [
            el.position for el in spec.elements if isinstance(el, AsymptoteElement) and el.orientation == "vertical"
        ]
        self.y_min, self.y_max = self.config.y_range or self._auto_y_range()

    # -- ranges --------------------------------------------------------------
    def domain(self, element) -> Tuple[float, float]:
        domain = getattr(element, "domain", None)
        if domain is None:
            return (self.x_min, self.x_max)
        return (max(domain[0], self.x_min), min(domain[1], self.x_max))

    def breaks(self, expr: sympy.Expr, domain: Tuple[float, float]) -> List[float]:
        points = set(ex.singularities(expr, domain))
        points.update(p for p in self.vertical if domain[0] < p < domain[1])
        return sorted(points)

    def _auto_y_range(self) -> Tuple[float, float]:
        values: List[float] = []
        for element in self.spec.elements:
            if isinstance(element, (FunctionElement, AreaElement)):
                expr = ex.parse(element.expression)
                a, b = self.domain(element)
                grid = np.linspace(a, b, 801)
                breaks = self.breaks(expr, (a, b))
                if breaks:
                    gap = 0.04 * (b - a)
                    keep = np.ones_like(grid, dtype=bool)
                    for p in breaks:
                        keep &= np.abs(grid - p) > gap
                    grid = grid[keep]
                y = ex.numeric(expr)(grid)
                y = y[np.isfinite(y)]
                if y.size:
                    low, high = np.percentile(y, [1, 99]) if breaks else (y.min(), y.max())
                    values += [float(low), float(high)]
                if isinstance(element, AreaElement):
                    values.append(0.0)
            elif isinstance(element, PointsElement):
                values += [y for _, y in element.coordinates]
            elif isinstance(element, AsymptoteElement) and element.orientation == "horizontal":
                values.append(element.position)
        if not values:
            return (-5.0, 5.0)
        low, high = min(values), max(values)
        span = high - low
        if span < 1e-9:
            return (low - 1, high + 1)
        if self.config.axes == "middle" and (low > 0 and low < 0.5 * span):
            low = 0.0
        if self.config.axes == "middle" and (high < 0 and -high < 0.5 * span):
            high = 0.0
        margin = 0.1 * (high - low)
        return (_nice(low - margin, down=True), _nice(high + margin, down=False))

    def curve_label(self, label: Optional[InlineLabel], f, a: float, b: float, color: str,
                    place=_place) -> list:
        """Put an inline label on the visible part of a curve, at the fraction ``pos`` of it."""
        if label is None:
            return []
        grid = np.linspace(a, b, 801)
        values = f(grid)
        inset = 0.03 * (self.y_max - self.y_min)
        visible = np.isfinite(values) & (values >= self.y_min + inset) & (values <= self.y_max - inset)
        if not visible.any():
            return []
        xs, ys = grid[visible], values[visible]
        index = min(len(xs) - 1, int(round(label.pos * (len(xs) - 1))))
        if label.anchor in ("above right", "below right", "north east", "south east") and self.config.axes != "box":
            w = (text_size(math_label(label.text), "\\normalsize")[0] + 0.15) * (self.x_max - self.x_min) / self.config.width
            if self.config.equal_axes:                                               # the height may set the scale
                w = max(w, w * self.config.width / (self.x_max - self.x_min) * (self.y_max - self.y_min)
                        / (self.config.height or 0.75 * self.config.width))
            while index > 0 and xs[index] + w > self.x_max and xs[0] + w < self.x_max:       # inside the frame
                index -= 1
        return [place(label, float(xs[index]), float(ys[index]), color)]

    def point_labels(self, el: PointsElement) -> List[Optional[str]]:
        """The labels of the points; a point of an axis keeps none when the axis writes the same number there."""
        out: List[Optional[str]] = []
        for (x, y), label in zip(el.coordinates, el.labels or []):
            bare = (label or "").strip("$ ").replace("{,}", ".").replace(",", ".").replace("\u2212", "-")
            value = y if x == 0 else x if y == 0 else None
            step = self.config.y_step if x == 0 else self.config.x_step
            explicit = self.config.y_ticks if x == 0 else self.config.x_ticks
            same = (self.config.axes == "middle" and value and step and not explicit and bare == f"{value:g}"
                    and abs(value / step - round(value / step)) < 1e-9)
            out.append(None if same else label)
        return out

    # -- LaTeX ---------------------------------------------------------------
    def header(self) -> List[str]:
        c = self.config
        height = c.height or 0.75 * c.width
        options = [
            f"width={c.width:g}cm",
            f"height={height:g}cm",
            f"xmin={_num(self.x_min)}, xmax={_num(self.x_max)}",
            f"ymin={_num(self.y_min)}, ymax={_num(self.y_max)}",
            f"xlabel={{{safe_mixed(c.x_label)}}}",
            f"ylabel={{{safe_mixed(c.y_label)}}}",
            "trig format plots=rad",
            "unbounded coords=jump",
            f"restrict y to domain*={_num(self.y_min - (self.y_max - self.y_min))}:"
            f"{_num(self.y_max + (self.y_max - self.y_min))}",
            "clip mode=individual",
            "tick label style={font=\\small}",
        ]
        if pgf_numbers():
            options.append(pgf_numbers())
        if c.axes == "middle":
            options += [
                "axis lines=middle",
                "every axis x label/.style={at={(ticklabel* cs:1)}, anchor=west}",
                "every axis y label/.style={at={(ticklabel* cs:1)}, anchor=south}",
            ]
        elif c.axes == "left":
            options.append("axis lines=left")
        elif c.axes == "none":
            options.append("axis lines=none")
        if c.grid != "none":
            options.append(f"grid={c.grid}")
            options.append("grid style={gray!25}")
        drawn = _PlotScene(self.spec)
        self.moved = drawn.moved_tick_labels() if c.axes == "middle" else {}
        self.moved_labels: List[str] = []
        for axis, ticks, step in (("x", c.x_ticks, c.x_step), ("y", c.y_ticks, c.y_step)):
            moved = {v: place for (which, v), place in self.moved.items() if which == axis}
            if moved:                                                      # PGFPlots writes the others, a node each of these
                shown, cross = (drawn.axis.xticks, drawn.axis.x0) if axis == "x" else (drawn.axis.yticks, drawn.axis.y0)
                texts = []
                for value, text in shown:
                    if text is None:
                        text = "" if abs(value - cross) < 1e-9 else f"${print_number(value)}$"
                    if value in moved:
                        dx, dy, anchor = moved[value]
                        at = f"{_num(value)},{_num(drawn.axis.y0)}" if axis == "x" else f"{_num(drawn.axis.x0)},{_num(value)}"
                        self.moved_labels.append(rf"  \node[font=\small, anchor={anchor}, xshift={dx:.3g}cm, yshift={dy:.3g}cm] "
                                                 rf"at (axis cs:{at}) {{{text}}};")
                        text = ""
                    texts.append(f"{{{text}}}")
                options.append(f"{axis}tick={{{','.join(_num(v) for v, _ in shown)}}}")
                options.append(f"{axis}ticklabels={{{','.join(texts)}}}")
            elif ticks:
                values = ",".join(_num(value) for value, _ in ticks)
                labels = ",".join(f"{{{math_label(text)}}}" for _, text in ticks)
                options.append(f"{axis}tick={{{values}}}")
                options.append(f"{axis}ticklabels={{{labels}}}")
            elif step:
                options.append(f"{axis}tick distance={_num(step)}")
        if c.equal_axes:
            options.append("axis equal image")
        if c.title:
            options.append(f"title={{{safe_mixed(c.title)}}}")
            if c.axes == "middle":
                options.append("title style={yshift=1.5ex}")
        if c.legend:
            if c.legend_position == "outer north east":
                options.append("legend style={at={(1.03,1)}, anchor=north west}")
            else:
                options.append(f"legend pos={c.legend_position}")
            options.append("legend cell align=left")
        return [r"\begin{tikzpicture}", r"\begin{axis}[", "    " + ",\n    ".join(options), "]"]

    def legend(self, options: List[str], entry: Optional[str]) -> Tuple[List[str], str]:
        """Plot options and the legend command for one plotted item."""
        if self.config.legend and entry:
            return options, f"\n  \\addlegendentry{{{safe_mixed(entry)}}}"
        return options + ["forget plot"], ""

    def function(self, el: FunctionElement) -> List[str]:
        expr = ex.parse(el.expression)
        a, b = self.domain(el)
        points = [a] + self.breaks(expr, (a, b)) + [b]
        margin = 1e-3 * (b - a)
        pieces = []
        for i in range(len(points) - 1):
            start = points[i] + (margin if i > 0 else 0)
            end = points[i + 1] - (margin if i < len(points) - 2 else 0)
            if end > start:
                pieces.append((start, end))
        lines = []
        pgf = ex.to_pgf(expr)
        for i, (start, end) in enumerate(pieces):
            options = _line_options(el.style) + [
                f"domain={_num(start)}:{_num(end)}",
                f"samples={el.samples}",
                "smooth",
            ]
            if i == 0:
                options, legend = self.legend(options, el.legend)
            else:
                options, legend = options + ["forget plot"], ""
            lines.append(f"  \\addplot[{', '.join(options)}] {{{pgf}}};{legend}")
        lines += self.curve_label(el.label, ex.numeric(expr), a, b, el.style.color)
        return lines

    def asymptote(self, el: AsymptoteElement) -> List[str]:
        options = _line_options(el.style)
        if el.orientation == "vertical":
            line = (
                f"  \\draw[{', '.join(options)}] (axis cs:{_num(el.position)},{_num(self.y_min)})"
                f" -- (axis cs:{_num(el.position)},{_num(self.y_max)});"
            )
            if self.config.legend and el.legend:
                line += f"\n  \\addlegendimage{{{', '.join(options)}}}\n  \\addlegendentry{{{safe_mixed(el.legend)}}}"
            lines = [line]
            if el.label:
                y = self.y_min + el.label.pos * (self.y_max - self.y_min)
                lines.append(_place(el.label, el.position, y, el.style.color))
            return lines
        if el.orientation == "horizontal":
            expr = sympy.Float(el.position)
        else:
            expr = ex.parse(el.expression)
        options += [f"domain={_num(self.x_min)}:{_num(self.x_max)}", "samples=2"]
        options, legend = self.legend(options, el.legend)
        lines = [f"  \\addplot[{', '.join(options)}] {{{ex.to_pgf(expr)}}};{legend}"]
        lines += self.curve_label(el.label, ex.numeric(expr), self.x_min, self.x_max, el.style.color)
        return lines

    def tangent(self, el: TangentElement) -> List[str]:
        info = tangent_facts(el)
        a, b = self.domain(el)
        line_expr = sympy.nsimplify(info["_slope"]) * (ex.X - el.at_x) + sympy.nsimplify(info["_value"])
        options = _line_options(el.style) + [f"domain={_num(a)}:{_num(b)}", "samples=2"]
        options, legend = self.legend(options, el.legend)
        line_expr = sympy.expand(line_expr)
        lines = [f"  \\addplot[{', '.join(options)}] {{{ex.to_pgf(line_expr)}}};{legend}"]
        lines += self.curve_label(el.label, ex.numeric(line_expr), a, b, el.style.color)
        if el.mark_point:
            lines.append(
                f"  \\addplot[only marks, mark=*, mark size=1.6pt, {el.style.color}, forget plot] "
                f"coordinates {{({_num(el.at_x)},{_num(info['_value'])})}};"
            )
        return lines

    def area(self, el: AreaElement) -> List[str]:
        a, b = el.domain
        grid = np.linspace(a, b, el.samples)
        upper = ex.numeric(ex.parse(el.expression))(grid)
        lower = (
            ex.numeric(ex.parse(el.lower_expression))(grid) if el.lower_expression else np.zeros_like(grid)
        )
        ok = np.isfinite(upper) & np.isfinite(lower)
        top = [f"({_num(x)},{_num(y)})" for x, y in zip(grid[ok], upper[ok])]
        bottom = [f"({_num(x)},{_num(y)})" for x, y in zip(grid[ok][::-1], lower[ok][::-1])]
        style = el.style
        options = [f"draw={style.color}", style.thickness]
        if style.fill:
            options.append(f"fill={style.fill}")
        if style.opacity is not None:
            options.append(f"fill opacity={style.opacity:g}")
        if style.hatch:
            options += [f"pattern={style.hatch}", f"pattern color={style.color}"]
        options, legend = self.legend(options, el.legend)
        lines = [f"  \\addplot[{', '.join(options)}] coordinates {{{' '.join(top + bottom)}}} -- cycle;{legend}"]
        if el.label:
            mid = (a + b) / 2
            y_top = float(ex.numeric(ex.parse(el.expression))([mid])[0])
            y_low = float(ex.numeric(ex.parse(el.lower_expression))([mid])[0]) if el.lower_expression else 0.0
            if math.isfinite(y_top) and math.isfinite(y_low):
                lines.append(
                    f"  \\node[{style.color}!70!black] at (axis cs:{_num(mid)},{_num((y_top + y_low) / 2)}) "
                    f"{{{math_label(el.label)}}};"
                )
        return lines

    def points(self, el: PointsElement) -> List[str]:
        style = el.style
        mark = style.mark or "*"
        coords = " ".join(f"({_num(x)},{_num(y)})" for x, y in el.coordinates)
        lines = []
        if el.projections:
            for x, y in el.coordinates:
                lines.append(
                    f"  \\draw[dotted, gray] (axis cs:{_num(x)},0) -- (axis cs:{_num(x)},{_num(y)})"
                    f" -- (axis cs:0,{_num(y)});"
                )
        lines.append(f"  \\addplot[only marks, mark={mark}, {style.color}, forget plot] coordinates {{{coords}}};")
        for (x, y), label in zip(el.coordinates, self.point_labels(el)):
            if label:
                lines.append(
                    f"  \\node[anchor={_opposite(el.label_anchor)}, {style.color}] at (axis cs:{_num(x)},{_num(y)}) "
                    f"{{{math_label(label)}}};"
                )
        return lines

    def text(self, el: TextElement) -> List[str]:
        options = [f"anchor={el.anchor}", el.color]
        if el.rotate is not None:
            options.append(f"rotate={el.rotate:g}")
        return [f"  \\node[{', '.join(options)}] at (axis cs:{_num(el.at[0])},{_num(el.at[1])}) {{{safe_mixed(el.text)}}};"]


#: The group of each kind of element, and the name of one of them (followed by its number).
_ELEMENT_NAMES = {"function": ("curves", "curve"), "asymptote": ("asymptotes", "asymptote"),
                  "tangent": ("tangents", "tangent"), "area": ("areas", "area"), "points": ("points", "points"),
                  "text": ("texts", "text")}
_OPPOSITE = {
    "north": "south", "south": "north", "east": "west", "west": "east",
    "above": "south", "below": "north", "left": "east", "right": "west",
}


def _opposite(position: str) -> str:
    """Anchor of a label that sits on the given side of its point."""
    words = position.replace("above", "north").replace("below", "south").replace("left", "west").replace(
        "right", "east"
    ).split()
    if words in (["center"],):
        return "center"
    return " ".join(_OPPOSITE.get(word, word) for word in words)


def _nice(value: float, down: bool) -> float:
    """Round a range bound outwards to a readable number."""
    if value == 0:
        return 0.0
    magnitude = 10 ** math.floor(math.log10(abs(value)))
    step = magnitude / 2
    return (math.floor if down else math.ceil)(value / step) * step


def tangent_facts(el: TangentElement) -> Dict[str, Any]:
    expr = ex.parse(el.expression)
    derivative = sympy.diff(expr, ex.X)
    value_exact = sympy.simplify(expr.subs(ex.X, sympy.nsimplify(el.at_x)))
    slope_exact = sympy.simplify(derivative.subs(ex.X, sympy.nsimplify(el.at_x)))
    value, slope = float(value_exact), float(slope_exact)
    line = sympy.expand(slope_exact * (ex.X - sympy.nsimplify(el.at_x)) + value_exact)
    return {
        "function": ex.to_latex(expr),
        "at_x": ex.round_number(el.at_x),
        "point": [ex.round_number(el.at_x), ex.round_number(value)],
        "slope": ex.round_number(slope),
        "equation": f"y = {sympy.latex(line, order='lex')}",
        "_value": value,
        "_slope": slope,
    }


def function_facts(el: FunctionElement, plot: _Plot) -> Dict[str, Any]:
    expr = ex.parse(el.expression)
    a, b = plot.domain(el)
    derivative = sympy.diff(expr, ex.X)
    evaluate = ex.numeric(expr)
    slope = ex.numeric(derivative)
    minima, maxima = [], []
    for zero in ex.zeros(derivative, (a, b)):
        x = zero["x"]
        h = 1e-4 * (b - a)
        left, right = slope([x - h, x + h])
        y = float(evaluate([x])[0])
        if not math.isfinite(y) or np.isnan(left) or np.isnan(right):
            continue
        item = {"x": x, "y": ex.round_number(y)}
        if "exact" in zero:
            item["x_exact"] = zero["exact"]
        if left < 0 < right:
            minima.append(item)
        elif left > 0 > right:
            maxima.append(item)
    facts: Dict[str, Any] = {
        "expression": ex.to_latex(expr),
        "domain": [ex.round_number(a), ex.round_number(b)],
        "derivative": ex.to_latex(sympy.simplify(derivative)),
        "zeros": ex.zeros(expr, (a, b)),
        "local_minima": minima,
        "local_maxima": maxima,
        "singularities": [ex.round_number(p) for p in plot.breaks(expr, (a, b))],
    }
    if a <= 0 <= b:
        y0 = float(evaluate([0.0])[0])
        if math.isfinite(y0):
            facts["y_intercept"] = ex.round_number(y0)
    return facts


def area_facts(el: AreaElement) -> Dict[str, Any]:
    upper = ex.parse(el.expression)
    lower = ex.parse(el.lower_expression) if el.lower_expression else sympy.Integer(0)
    difference = sympy.simplify(upper - lower)
    a, b = el.domain
    grid = np.linspace(a, b, 20001)
    values = ex.numeric(difference)(grid)
    ok = np.isfinite(values)
    trapezoid = getattr(np, "trapezoid", None) or getattr(np, "trapz")
    integral = float(trapezoid(values[ok], grid[ok]))
    area = float(trapezoid(np.abs(values[ok]), grid[ok]))
    facts: Dict[str, Any] = {
        "between": [ex.to_latex(upper), ex.to_latex(lower)],
        "interval": [ex.round_number(a), ex.round_number(b)],
        "integral": ex.round_number(integral),
        "area": ex.round_number(area),
    }
    if difference.is_polynomial(ex.X) or difference.is_rational_function(ex.X):
        try:
            exact = sympy.integrate(difference, (ex.X, sympy.nsimplify(a), sympy.nsimplify(b)))
            if exact.is_finite and not exact.has(sympy.Integral):
                facts["integral_exact"] = sympy.latex(sympy.nsimplify(exact))
        except Exception:
            pass
    return facts


class _PlotScene:
    """The same figure as :class:`_Plot` writes for PGFPlots, drawn as a scene (Typst engine)."""

    def __init__(self, spec: PlotSpec) -> None:
        self.plot = plot = _Plot(spec)
        c = plot.config
        ticks = []
        for explicit, step in ((c.x_ticks, c.x_step), (c.y_ticks, c.y_step)):
            if explicit:
                ticks.append(AxisTicks(explicit=[(v, math_label(text)) for v, text in explicit]))
            else:
                ticks.append(AxisTicks(step=step))
        self.axis = Axis(
            width=c.width, height=c.height or 0.75 * c.width,
            x_range=(plot.x_min, plot.x_max), y_range=(plot.y_min, plot.y_max),
            lines=c.axes, equal=c.equal_axes, x_ticks=ticks[0], y_ticks=ticks[1],
            grid=c.grid, grid_options="thin, gray!25", tick_label_font="\\small",
        )
        span = plot.y_max - plot.y_min
        self.restrict = (plot.y_min - span, plot.y_max + span)
        self.scene = Scene()

    def moved_tick_labels(self) -> Dict[Tuple[str, float], Tuple[float, float, str]]:
        """The numbers of the axes that a curve would cross, and where they go."""
        with no_styling():
            self._elements()
        self.axis.clear_tick_labels(drawn_lines(self.scene.items))
        return self.axis.moved

    def _elements(self) -> None:
        counts: Dict[str, int] = {}
        for element in self.plot.spec.elements:
            group, name = _ELEMENT_NAMES[element.type]
            counts[name] = counts.get(name, 0) + 1
            label = getattr(element, "label", None)
            label = getattr(label, "text", label) or getattr(element, "legend", None)
            with part(group, f"{name}_{counts[name]}", *([label] if label else [])):
                getattr(self, element.type)(element)

    def build(self) -> Scene:
        c, axis, scene = self.plot.config, self.axis, self.scene
        if c.axes == "middle":
            axis.moved = _PlotScene(self.plot.spec).moved_tick_labels()
        axis.draw_background(scene)
        self._elements()
        axis.draw_labels(scene, safe_mixed(c.x_label), safe_mixed(c.y_label))
        if c.title:
            axis.draw_title(scene, safe_mixed(c.title), 6.0 + (1.5 * 4.30554 if c.axes == "middle" else 0.0))
        if c.legend:
            axis.draw_legend(scene, c.legend_position, "left")
        return scene

    # -- helpers ----------------------------------------------------------------------------
    def _clipped(self, draw) -> None:
        with self.scene.scope():
            self.axis.clip(self.scene)
            draw()

    def _curve(self, f, a: float, b: float, samples: int, options: str, smooth: bool) -> None:
        pieces = sample_pieces(f, a, b, samples, self.restrict)
        paths = []
        for piece in pieces:
            points = [self.axis.p(x, y) for x, y in piece]
            if len(points) < 2:
                continue
            paths.append(smooth_path(points) if smooth else points)

        def draw() -> None:
            for path in paths:
                if isinstance(path, list):
                    self.scene.line(path, options)
                else:
                    self.scene.draw(path, options)
        self._clipped(draw)

    def _legend(self, entry: Optional[str], options: str) -> None:
        if self.plot.config.legend and entry:
            self.axis.add_legend(LegendEntry(safe_mixed(entry), options=options))

    def _place(self, label: InlineLabel, x: float, y: float, color: str) -> None:
        self.scene.node(self.axis.p(x, y), math_label(label.text), _label_options(label, color))

    def _curve_label(self, label: Optional[InlineLabel], f, a: float, b: float, color: str) -> None:
        self.plot.curve_label(label, f, a, b, color, place=self._place)

    # -- elements -----------------------------------------------------------------------------
    def function(self, el: FunctionElement) -> None:
        plot = self.plot
        expr = ex.parse(el.expression)
        a, b = plot.domain(el)
        points = [a] + plot.breaks(expr, (a, b)) + [b]
        margin = 1e-3 * (b - a)
        f = ex.numeric(expr)
        options = ", ".join(_line_options(el.style))
        for i in range(len(points) - 1):
            start = points[i] + (margin if i > 0 else 0)
            end = points[i + 1] - (margin if i < len(points) - 2 else 0)
            if end > start:
                start, end = float(_num(start)), float(_num(end))
                self._curve(f, start, end, el.samples, options, smooth=True)
        self._legend(el.legend, options)
        self._curve_label(el.label, f, a, b, el.style.color)

    def asymptote(self, el: AsymptoteElement) -> None:
        plot = self.plot
        options = ", ".join(_line_options(el.style))
        if el.orientation == "vertical":
            self.scene.line([self.axis.p(el.position, plot.y_min), self.axis.p(el.position, plot.y_max)], options)
            self._legend(el.legend, options)
            if el.label:
                y = plot.y_min + el.label.pos * (plot.y_max - plot.y_min)
                self._place(el.label, el.position, y, el.style.color)
            return
        expr = sympy.Float(el.position) if el.orientation == "horizontal" else ex.parse(el.expression)
        f = ex.numeric(expr)
        self._curve(f, plot.x_min, plot.x_max, 2, options, smooth=False)
        self._legend(el.legend, options)
        self._curve_label(el.label, f, plot.x_min, plot.x_max, el.style.color)

    def tangent(self, el: TangentElement) -> None:
        plot = self.plot
        info = tangent_facts(el)
        a, b = plot.domain(el)
        line_expr = sympy.expand(sympy.nsimplify(info["_slope"]) * (ex.X - el.at_x) + sympy.nsimplify(info["_value"]))
        f = ex.numeric(line_expr)
        options = ", ".join(_line_options(el.style))
        self._curve(f, a, b, 2, options, smooth=False)
        self._legend(el.legend, options)
        self._curve_label(el.label, f, a, b, el.style.color)
        if el.mark_point:
            with part("tangent_point"):
                draw_mark(self.scene, "*", self.axis.p(el.at_x, info["_value"]), 1.6, el.style.color)

    def area(self, el: AreaElement) -> None:
        a, b = el.domain
        grid = np.linspace(a, b, el.samples)
        upper = ex.numeric(ex.parse(el.expression))(grid)
        lower = ex.numeric(ex.parse(el.lower_expression))(grid) if el.lower_expression else np.zeros_like(grid)
        ok = np.isfinite(upper) & np.isfinite(lower)
        top = [self.axis.p(float(_num(x)), float(_num(y))) for x, y in zip(grid[ok], upper[ok])]
        bottom = [self.axis.p(float(_num(x)), float(_num(y))) for x, y in zip(grid[ok][::-1], lower[ok][::-1])]
        style = el.style
        options = [f"draw={style.color}", style.thickness]
        if style.fill:
            options.append(f"fill={style.fill}")
        if style.opacity is not None:
            options.append(f"fill opacity={style.opacity:g}")
        if style.hatch:
            options += [f"pattern={style.hatch}", f"pattern color={style.color}"]
        if top:
            self._clipped(lambda: self.scene.filldraw(top + bottom, ", ".join(options)))
        self._legend(el.legend, f"{style.color}, {style.thickness}")
        if el.label:
            mid = (a + b) / 2
            y_top = float(ex.numeric(ex.parse(el.expression))([mid])[0])
            y_low = float(ex.numeric(ex.parse(el.lower_expression))([mid])[0]) if el.lower_expression else 0.0
            if math.isfinite(y_top) and math.isfinite(y_low):
                self.scene.node(self.axis.p(mid, (y_top + y_low) / 2), math_label(el.label), f"{style.color}!70!black")

    def points(self, el: PointsElement) -> None:
        style = el.style
        if el.projections:
            for x, y in el.coordinates:
                with part("projections"):
                    self.scene.line([self.axis.p(x, 0), self.axis.p(x, y), self.axis.p(0, y)], "dotted, gray")
        labels = list(el.labels or []) + [None] * len(el.coordinates)
        for (x, y), label in zip(el.coordinates, labels):
            with part(*([label] if label else [])):
                draw_mark(self.scene, style.mark or "*", self.axis.p(x, y), 2.0, style.color)
        for (x, y), label in zip(el.coordinates, self.plot.point_labels(el)):
            with part(label or ""):
                if label:
                    self.scene.node(self.axis.p(x, y), math_label(label),
                                    f"anchor={_opposite(el.label_anchor)}, {style.color}")

    def text(self, el: TextElement) -> None:
        options = [f"anchor={el.anchor}", el.color]
        if el.rotate is not None:
            options.append(f"rotate={el.rotate:g}")
        self.scene.node(self.axis.p(*el.at), safe_mixed(el.text), ", ".join(options))


@register
class PlotTool(BaseTool):
    name = "plot"
    aliases = ("plot_function", "function_plot")
    domain = "mathematics"
    layout_strategy = "width"
    layout_width_field = "config.width"
    layout_height_field = "config.height"
    summary = "Graphs of functions: curves, asymptotes, tangents, areas, points, with PGFPlots."
    spec_model = PlotSpec

    def to_tikz(self, spec: PlotSpec) -> str:
        plot = _Plot(spec)
        lines = plot.header()
        for element in spec.elements:
            lines += getattr(plot, element.type)(element)
        lines += [*plot.moved_labels, r"\end{axis}", r"\end{tikzpicture}"]
        return "\n".join(lines)

    def to_scene(self, spec: PlotSpec) -> Scene:
        return _PlotScene(spec).build()

    def facts(self, spec: PlotSpec) -> Dict[str, Any]:
        plot = _Plot(spec)
        facts: Dict[str, Any] = {
            "x_range": [ex.round_number(plot.x_min), ex.round_number(plot.x_max)],
            "y_range": [ex.round_number(plot.y_min), ex.round_number(plot.y_max)],
            "functions": [],
            "tangents": [],
            "areas": [],
            "asymptotes": [],
        }
        for el in spec.elements:
            if isinstance(el, FunctionElement):
                facts["functions"].append(function_facts(el, plot))
            elif isinstance(el, TangentElement):
                facts["tangents"].append({k: v for k, v in tangent_facts(el).items() if not k.startswith("_")})
            elif isinstance(el, AreaElement):
                facts["areas"].append(area_facts(el))
            elif isinstance(el, AsymptoteElement):
                if el.orientation == "vertical":
                    facts["asymptotes"].append(f"x = {el.position:g}")
                elif el.orientation == "horizontal":
                    facts["asymptotes"].append(f"y = {el.position:g}")
                else:
                    facts["asymptotes"].append(f"y = {ex.to_latex(ex.parse(el.expression))}")
        return {key: value for key, value in facts.items() if value != []}
