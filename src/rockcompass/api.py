"""The public Python API."""

import os
import warnings
from typing import Any, Dict, List, Mapping, Optional, Union

from pydantic import BaseModel

from .errors import RockCompassWarning, TypstNotFoundError
from .figure import Figure
from .registry import all_tools, get_tool

SpecInput = Union[Mapping[str, Any], str, BaseModel]


ENGINE_VARIABLE = "ROCKCOMPASS_ENGINE"


def resolve_engine(engine: Optional[str] = None) -> Optional[str]:
    """The engine to use: the argument, else ``ROCKCOMPASS_ENGINE``, else LaTeX.

    Returns ``"typst"`` for the Typst engine, or the LaTeX engine's name
    (``None`` meaning the default LaTeX engine). ``"latex"`` asks for the
    default LaTeX engine.
    """
    wanted = engine if engine is not None else os.environ.get(ENGINE_VARIABLE, "")
    wanted = (wanted or "").strip()
    if not wanted or wanted.lower() == "latex":
        return None
    if wanted.lower() == "typst":
        return "typst"
    return wanted


def draw(tool: str, spec: SpecInput, engine: Optional[str] = None) -> Figure:
    """Validate a specification and return the figure it describes.

    Args:
        tool: tool name or alias, for example ``"circuit"`` or ``"variation"``.
        spec: the specification, as a dict, a JSON string or a pydantic model.
        engine: ``"typst"`` for the Typst engine (needs
            ``pip install "rockcompass[typst]"``), ``"latex"`` for the default
            LaTeX engine, or a LaTeX engine by name (``"pdflatex"``,
            ``"lualatex"``...). When omitted, the ``ROCKCOMPASS_ENGINE``
            environment variable decides, and LaTeX is the default. A tool that
            has no Typst version yet is drawn with LaTeX, with a warning.

    Raises:
        ToolNotFoundError: the tool does not exist.
        SpecError: the specification is invalid; the message lists every problem.

    Example:
        >>> import rockcompass as rc
        >>> fig = rc.draw("sign", {"x_values": ["-\\\\infty", "2", "+\\\\infty"],
        ...     "lines": [{"label": "x-2", "contents": ["-", "+"], "separators": ["", "z", ""]}]})
        >>> fig.save("sign.png")  # doctest: +SKIP
    """
    figure_tool = get_tool(tool)
    validated = figure_tool.validate(spec)
    chosen = resolve_engine(engine)
    scene = figure_tool.to_scene(validated) if figure_tool.has_scene() else None
    if chosen == "typst" and scene is None:
        warnings.warn(
            f"The tool '{figure_tool.name}' has no Typst version yet: it is drawn with LaTeX.",
            RockCompassWarning,
            stacklevel=2,
        )
        chosen = None
    if chosen == "typst":
        from .render.typst import available

        if not available():
            raise TypstNotFoundError('The Typst engine needs the typst package: pip install "rockcompass[typst]"')
    return Figure(
        tool=figure_tool.name,
        spec=validated,
        tikz=scene.tikz() if scene is not None and not figure_tool.own_tikz() else figure_tool.to_tikz(validated),
        facts=figure_tool.facts(validated),
        engine=chosen,
        scene=scene,
    )


def validate(tool: str, spec: SpecInput) -> BaseModel:
    """Check a specification without drawing it. Returns the validated model."""
    return get_tool(tool).validate(spec)


def guide(tool: str) -> str:
    """The guide of a tool (Markdown)."""
    return get_tool(tool).guide()


def schema(tool: str) -> Dict[str, Any]:
    """The JSON Schema of a tool's specification."""
    return get_tool(tool).json_schema()


def examples(tool: str) -> Dict[str, Dict[str, Any]]:
    """The example specifications shipped with a tool, by name."""
    return get_tool(tool).examples()


def describe_tools() -> List[Dict[str, Any]]:
    """Name, aliases, domain and summary of every tool."""
    return [
        {
            "name": t.name,
            "aliases": list(t.aliases),
            "domain": t.domain,
            "summary": t.summary,
            "examples": t.example_names(),
        }
        for t in all_tools()
    ]
