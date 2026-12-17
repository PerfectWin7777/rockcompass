"""RockCompass: exact scientific figures from validated specifications.

Quick start::

    import rockcompass as rc

    fig = rc.draw("circuit", spec)   # spec: dict, JSON string or pydantic model
    fig.save("circuit.png")          # .png, .pdf, .svg, .jpg, .webp, .tex or .tikz
    print(fig.tikz)                  # the LaTeX source
    print(fig.facts)                 # values computed from the specification
"""

__version__ = "0.1.0.dev0"

from .api import describe_tools, draw, examples, guide, schema, validate
from .errors import (
    CompileError,
    LatexNotFoundError,
    OutputFormatError,
    RockCompassError,
    SpecError,
    ToolNotFoundError,
)
from .figure import Figure
from .registry import get_tool, list_tools, register
from .tools._base import BaseTool, Spec

__all__ = [
    "__version__",
    "BaseTool",
    "CompileError",
    "Figure",
    "LatexNotFoundError",
    "OutputFormatError",
    "RockCompassError",
    "Spec",
    "SpecError",
    "ToolNotFoundError",
    "describe_tools",
    "draw",
    "examples",
    "get_tool",
    "guide",
    "list_tools",
    "register",
    "schema",
    "validate",
]
