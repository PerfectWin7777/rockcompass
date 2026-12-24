"""RockCompass: exact scientific figures from validated specifications.

Quick start::

    import rockcompass as rc

    fig = rc.draw("circuit", spec)   # spec: dict, JSON string or pydantic model
    fig.save("circuit.png")          # .png, .pdf, .svg, .jpg, .webp, .tex or .tikz
    print(fig.tikz)                  # the LaTeX source
    rc.draw("stereonet", spec, engine="typst")  # Typst engine, for ported tools
    print(fig.facts)                 # values computed from the specification
    rc.draw("sign", spec, print_width="80mm", font_size=9)  # for a book column
"""

__version__ = "0.3.0"

from .api import describe_tools, draw, elements, examples, guide, schema, validate
from .errors import (
    CompileError,
    LatexNotFoundError,
    OutputFormatError,
    RockCompassError,
    RockCompassWarning,
    SpecError,
    ToolNotFoundError,
    TypstCompileError,
    TypstNotFoundError,
)
from .figure import Figure
from .layout import Layout
from .registry import get_tool, list_tools, register
from .style import Style, part
from .tools._base import BaseTool, Spec

__all__ = [
    "__version__",
    "BaseTool",
    "CompileError",
    "Figure",
    "LatexNotFoundError",
    "Layout",
    "OutputFormatError",
    "RockCompassError",
    "RockCompassWarning",
    "Spec",
    "SpecError",
    "Style",
    "ToolNotFoundError",
    "TypstCompileError",
    "TypstNotFoundError",
    "describe_tools",
    "draw",
    "elements",
    "examples",
    "get_tool",
    "guide",
    "list_tools",
    "part",
    "register",
    "schema",
    "validate",
]
