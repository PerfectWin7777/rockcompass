"""The ``variation`` tool: variation tables with tkz-tab."""

from typing import Any, Dict, List, Optional

from ...registry import register
from ...render.escape import strip_dollars
from ...scene import Scene
from .._base import BaseTool
from .._tab import TabLayout
from ..sign.tool import cell, default_label_width
from .schema import VariationLine, VariationPoint, VariationSpec


def _number(text: Optional[str]) -> Optional[float]:
    if text is None:
        return None
    value = strip_dollars(text).replace(",", ".").strip()
    if "infty" in value:
        return float("-inf") if value.startswith("-") else float("inf")
    try:
        return float(value)
    except ValueError:
        return None


def _vertical(value: str) -> str:
    """'+' (top of the row) or '-' (bottom) for a limit or value shown after a double bar."""
    number = _number(value)
    return "+" if number is not None and number > 0 else "-"


def _directions(spec: VariationSpec) -> List[str]:
    """Direction of each arrow: '+' rising, '-' falling, 'h' hatched gap.

    Taken from the sign row when there is one. Without a sign row (tables
    without the derivative), it is inferred from the extrema and the values.
    """
    sign = next((line for line in spec.lines if line.type == "sign"), None)
    if sign is not None and sign.contents:
        return list(sign.contents)
    points = _variation(spec).points or []
    directions = []
    for index in range(len(points) - 1):
        left, right = points[index], points[index + 1]
        if right.type == "max" or left.type == "min":
            directions.append("+")
        elif right.type == "min" or left.type == "max":
            directions.append("-")
        else:
            a = _number(left.y_right if left.type == "discontinuity" else left.y)
            b = _number(right.y_left if right.type == "discontinuity" else right.y)
            directions.append("-" if a is not None and b is not None and b < a else "+")
    return directions


def _variation(spec: VariationSpec) -> VariationLine:
    return next(line for line in spec.lines if line.type == "variation")


def _math(value: Optional[str]) -> str:
    return cell(value)


@register
class VariationTool(BaseTool):
    name = "variation"
    aliases = ("variation_table",)
    domain = "mathematics"
    summary = "Variation tables: derivative sign, arrows, extrema, asymptotes, forbidden values."
    spec_model = VariationSpec

    @staticmethod
    def _options(spec: VariationSpec) -> List[str]:
        options = list(spec.options or [])
        if not any(option.strip().startswith("lgt") for option in options):
            options.insert(0, f"lgt={default_label_width(list(spec.labels)):g}")
        return options

    def to_scene(self, spec: VariationSpec) -> Scene:
        """The table for Typst, laid out as tkz-tab lays it out for LaTeX."""
        labels = [(cell(label), height) for label, height in spec.labels.items()]
        layout = TabLayout(labels, [_math(value) for value in spec.x_values], self._options(spec))
        scene = Scene()
        layout.frame(scene)
        row_of_variation = 0
        for row, line in enumerate(spec.lines, start=1):
            if line.type == "sign":
                layout.sign_line(scene, row, self._sign_items(line))
            else:
                layout.variation_line(scene, row, self._variation_items(spec, line))
                row_of_variation = row
        for number, (start, end, position, x, y) in enumerate(self._values(spec), start=1):
            layout.intermediate(scene, row_of_variation, start, end, position, x, y, number)
        return scene

    def to_tikz(self, spec: VariationSpec) -> str:
        labels = [f"{cell(label)}/{height:g}" for label, height in spec.labels.items()]
        values = [_math(value) for value in spec.x_values]
        body = [
            r"\begin{tikzpicture}",
            f"  \\tkzTabInit[{','.join(self._options(spec))}]{{{','.join(labels)}}}{{{','.join(values)}}}",
        ]
        for line in spec.lines:
            if line.type == "sign":
                body.append(f"  \\tkzTabLine{{{','.join(self._sign_items(line))}}}")
            else:
                body.append(f"  \\tkzTabVar{{{','.join(self._variation_items(spec, line))}}}")
        for start, end, position, x, y in self._values(spec):
            body.append(f"  \\tkzTabVal[draw]{{{start}}}{{{end}}}{{{position:g}}}{{{x}}}{{{y}}}")
        body.append(r"\end{tikzpicture}")
        return "\n".join(body)

    @staticmethod
    def _sign_items(line: VariationLine) -> List[str]:
        separators = ["z" if mark == "0" else mark for mark in (line.separators or [])]
        contents = line.contents or []
        parts = [separators[0]]
        for index, sign in enumerate(contents):
            parts.append(sign)
            parts.append(separators[index + 1])
        return parts

    @staticmethod
    def _variation_items(spec: VariationSpec, line: VariationLine) -> List[str]:
        directions = _directions(spec)
        parts = []
        for index, point in enumerate(line.points or []):
            if index == 0:
                # The first value sits at the top when the first arrow falls.
                position = "+" if directions and directions[0] == "-" else "-"
                prefix = "D" if point.type == "forbidden_start" else ""
                parts.append(f"{prefix}{position}/{_math(point.y)}")
                continue
            incoming = directions[index - 1] if index - 1 < len(directions) else ""
            if point.type in ("min", "max", "end"):
                parts.append(f"{incoming}/{_math(point.y)}")
            elif point.type == "discontinuity":
                parts.append(
                    f"{incoming}D{_vertical(point.y_right)}/{_math(point.y_left)}/{_math(point.y_right)}"
                )
            elif point.type == "forbidden_end":
                parts.append(f"{incoming}DH/{_math(point.y)}")
            elif point.type == "forbidden_start":
                outgoing = directions[index] if index < len(directions) else ""
                position = "+" if outgoing == "-" else "-"
                parts.append(f"D{position}/{_math(point.y)}")
            else:  # a 'start' placed after the first column is treated like a value reached by an arrow
                parts.append(f"{incoming}/{_math(point.y)}")
        return parts

    @staticmethod
    def _values(spec: VariationSpec) -> List[tuple]:
        """Each intermediate value: (start column, end column, position, x, y), columns from 1."""
        column = {value: index + 1 for index, value in enumerate(spec.x_values)}
        return [(column[value.on_interval[0]], column[value.on_interval[1]], value.position,
                 _math(value.point_x), _math(value.point_y))
                for value in spec.intermediate_values or []]

    def facts(self, spec: VariationSpec) -> Dict[str, Any]:
        x = [strip_dollars(value) for value in spec.x_values]
        points: List[VariationPoint] = _variation(spec).points or []
        directions = _directions(spec)
        increasing = [f"({x[i]}, {x[i + 1]})" for i, d in enumerate(directions) if d == "+"]
        decreasing = [f"({x[i]}, {x[i + 1]})" for i, d in enumerate(directions) if d == "-"]
        extrema = [
            {"type": "local minimum" if point.type == "min" else "local maximum", "x": x[i], "value": strip_dollars(point.y)}
            for i, point in enumerate(points)
            if point.type in ("min", "max")
        ]
        asymptotes = [x[i] for i, point in enumerate(points) if point.type == "discontinuity"]
        limits = {}
        if points and "infty" in x[0]:
            limits[f"x -> {x[0]}"] = strip_dollars(points[0].y)
        if points and "infty" in x[-1]:
            limits[f"x -> {x[-1]}"] = strip_dollars(points[-1].y)
        if points and points[0].type == "forbidden_start":
            limits[f"x -> {x[0]}^+"] = strip_dollars(points[0].y)
        if points and points[-1].type == "forbidden_end":
            limits[f"x -> {x[-1]}^-"] = strip_dollars(points[-1].y)
        for i, point in enumerate(points):
            if point.type == "discontinuity":
                limits[f"x -> {x[i]}^-"] = strip_dollars(point.y_left)
                limits[f"x -> {x[i]}^+"] = strip_dollars(point.y_right)
        return {
            "increasing_on": increasing,
            "decreasing_on": decreasing,
            "extrema": extrema,
            "vertical_asymptotes": asymptotes,
            "limits": limits,
        }
