"""The public Python API."""

from typing import Any, Dict, List, Mapping, Optional, Union

from pydantic import BaseModel

from .figure import Figure
from .registry import all_tools, get_tool

SpecInput = Union[Mapping[str, Any], str, BaseModel]


def draw(tool: str, spec: SpecInput, engine: Optional[str] = None) -> Figure:
    """Validate a specification and return the figure it describes.

    Args:
        tool: tool name or alias, for example ``"circuit"`` or ``"variation"``.
        spec: the specification, as a dict, a JSON string or a pydantic model.
        engine: LaTeX engine used when the figure is rendered
            (``"pdflatex"`` by default, or ``"lualatex"``).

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
    return Figure(
        tool=figure_tool.name,
        spec=validated,
        tikz=figure_tool.to_tikz(validated),
        facts=figure_tool.facts(validated),
        engine=engine,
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
