"""The ``sign`` tool: sign tables with tkz-tab."""

import re
from typing import Any, Dict, List

from ...registry import register
from ...render.escape import safe_math, strip_dollars
from ...scene import Scene
from .._base import BaseTool
from .._tab import TabLayout
from .schema import SignLine, SignSpec


def _visible_length(latex: str) -> int:
    """Rough number of characters a LaTeX label shows (commands and braces removed)."""
    without_fractions = re.sub(r"\\[dt]?frac", "", latex)
    commands_as_two = re.sub(r"\\[a-zA-Z]+", "xx", without_fractions)
    return len(re.sub(r"[{}$^_ ]", "", commands_as_two))


def default_label_width(labels: List[str]) -> float:
    """Width (cm) of the first column, wide enough for the longest row title."""
    longest = max((_visible_length(label) for label in labels), default=1)
    return round(min(5.0, max(1.5, 0.6 + 0.25 * longest)), 1)


def cell(value) -> str:
    """A math value for a tkz-tab list: cleaned, and braced so a comma stays inside it.

    tkz-tab cuts some items at every slash, braces or not, so a slash is written as
    its character code, which TeX reads as the slash in text and in math."""
    math = safe_math(value).replace("/", "\\char47 ")
    return f"{{${math}$}}" if math else "{}"


def _math(value) -> str:
    math = safe_math(value)
    return f"${math}$" if math else ""


def _separator(mark: str) -> str:
    return "z" if mark == "0" else mark


def _open_interval(left: str, right: str) -> str:
    """An open interval in LaTeX, e.g. '(-\\infty, 2)'. A sign holds strictly inside it."""
    return f"({left}, {right})"


@register
class SignTool(BaseTool):
    name = "sign"
    aliases = ("sign_table",)
    domain = "mathematics"
    summary = "Sign tables: the sign of each factor and of the whole expression."
    spec_model = SignSpec

    @staticmethod
    def _options(spec: SignSpec) -> List[str]:
        options_list = list(spec.options or [])
        if not any(option.strip().startswith("lgt") for option in options_list):
            options_list.insert(0, f"lgt={default_label_width([line.label for line in spec.lines]):g}")
        return options_list

    def to_scene(self, spec: SignSpec) -> Scene:
        """The table for Typst, laid out as tkz-tab lays it out for LaTeX."""
        labels = [("$x$", 1.0)] + [(_math(line.label), line.height) for line in spec.lines]
        layout = TabLayout(labels, [_math(value) for value in spec.x_values], self._options(spec))
        scene = Scene()
        layout.frame(scene)
        for row, line in enumerate(spec.lines, start=1):
            layout.sign_line(scene, row, self._items(line))
        return scene

    def to_tikz(self, spec: SignSpec) -> str:
        labels = ["{$x$}/1"] + [f"{cell(line.label)}/{line.height:g}" for line in spec.lines]
        values = [cell(value) for value in spec.x_values]
        options = f"[{','.join(self._options(spec))}]"
        body = [
            r"\begin{tikzpicture}",
            f"  \\tkzTabInit{options}{{{','.join(labels)}}}{{{','.join(values)}}}",
        ]
        body.extend(f"  {self._line(line)}" for line in spec.lines)
        body.append(r"\end{tikzpicture}")
        return "\n".join(body)

    @staticmethod
    def _items(line: SignLine) -> List[str]:
        parts = [_separator(line.separators[0])]
        for index, sign in enumerate(line.contents):
            parts.append(sign)
            parts.append(_separator(line.separators[index + 1]))
        return parts

    @classmethod
    def _line(cls, line: SignLine) -> str:
        return f"\\tkzTabLine{{{','.join(cls._items(line))}}}"

    def facts(self, spec: SignSpec) -> Dict[str, Any]:
        conclusion = next((line for line in spec.lines if line.is_conclusion), spec.lines[-1])
        x = [strip_dollars(value) for value in spec.x_values]
        positive: List[str] = []
        negative: List[str] = []
        for index, sign in enumerate(conclusion.contents):
            if sign == "+":
                positive.append(_open_interval(x[index], x[index + 1]))
            elif sign == "-":
                negative.append(_open_interval(x[index], x[index + 1]))
        facts: Dict[str, Any] = {
            "expression": spec.studied_function or strip_dollars(conclusion.label),
            "zeros": [x[i] for i, mark in enumerate(conclusion.separators) if mark in ("0", "z")],
            "forbidden_values": [x[i] for i, mark in enumerate(conclusion.separators) if mark == "d"],
            "positive_on": positive,
            "negative_on": negative,
        }
        return facts
