"""RockCompass as an MCP server.

Any assistant that speaks the Model Context Protocol (a chat app, an IDE, an
agent) can use RockCompass through this server: the assistant reads a tool's
guide, writes the JSON specification, and RockCompass validates and renders
it. The server calls no language model and needs no API key; the assistant
that connects to it does the writing.

Run it with ``rockcompass mcp`` (stdio transport). It needs the ``mcp``
package (``pip install "rockcompass[mcp]"``). Rendering PNG, PDF and SVG needs
a LaTeX distribution on the machine, exactly like :meth:`Figure.save`; the
guides, validation, facts and LaTeX source work without one.
"""

import json
import os
import re
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

from . import __version__
from .api import describe_tools, draw, elements, examples, guide, schema
from .errors import CompileError, LatexNotFoundError, RockCompassError, SpecError
from .layout import split_spec

try:  # mcp 2.x
    from mcp.server.mcpserver import Image, MCPServer as _Server
    from mcp.server.mcpserver.exceptions import ToolError
except ImportError:  # pragma: no cover - mcp 1.x
    try:
        from mcp.server.fastmcp import FastMCP as _Server, Image
        from mcp.server.fastmcp.exceptions import ToolError
    except ImportError as exc:  # pragma: no cover
        raise ImportError(
            "The RockCompass MCP server needs the 'mcp' package: pip install \"rockcompass[mcp]\""
        ) from exc

FORMATS = ("png", "pdf", "svg", "jpg", "webp", "tex", "tikz")
PREVIEW_DPI = 150

INSTRUCTIONS = """\
RockCompass draws exact scientific figures (sign and variation tables,
function plots, charts, graphs, electrical circuits with their currents solved,
alternating current and phasors, RC, RL and RLC transients, oscilloscope
screens, characteristics of dipoles, plane and space geometry, mechanics,
optics, electric and magnetic fields, charged particles, Laplace force,
induction, chemistry, titrations, acid-base diagrams, reaction kinetics,
energy profiles, galvanic cells and electrolysis, laboratory setups,
stereochemistry, household wiring, distribution boards, electrical plans,
beam diagrams, steel sections, trusses, reinforced
concrete, building plans, foundations, floors and roofs, sheet metal
developments, machined parts, project schedules, history timelines, school
maps, stereonets, rose diagrams, ternary diagrams, stratigraphic logs,
topographic profiles and geological cross-sections, grain-size curves with the
Casagrande chart and soil classes (USCS, AASHTO, GTR), Punnett squares,
pedigrees, climate diagrams, age pyramids, truth tables, Karnaugh maps, logic
gates, timing diagrams...) from a JSON specification, and returns the values
it computed (the facts).

How to use it:
1. Call list_figure_tools to see the tools and what each draws.
2. Call get_guide for the tool you need, and read it before writing anything:
   it gives every field, the rules, and a complete example. get_examples gives
   more ready-made specifications.
3. Write the specification and call draw_figure. It returns the image, the
   facts and the path of the saved file.
4. If the specification is refused, the message lists every problem with its
   location. Fix those fields and call again.

Do not compute coordinates, images or values yourself when a tool can: give
the data (a function, a construction, a circuit) and let RockCompass compute.
Check the facts against the question before you rely on the figure.
"""

try:
    server = _Server(
        name="rockcompass", instructions=INSTRUCTIONS, version=__version__, log_level="WARNING"
    )
except TypeError:  # pragma: no cover - mcp 1.x takes no version
    server = _Server(name="rockcompass", instructions=INSTRUCTIONS, log_level="WARNING")


# ----------------------------------------------------------------------- helpers
def _error_text(exc: Exception) -> str:
    if isinstance(exc, SpecError):
        return f"The specification was refused.\n{exc}\nFix these fields and call again."
    return str(exc)


def _fail(exc: Exception) -> "ToolError":
    """The error the assistant sees, with RockCompass's own message (marked as a tool error)."""
    return ToolError(_error_text(exc))


def output_dir() -> Path:
    """Where rendered figures are saved: ``ROCKCOMPASS_OUTPUT_DIR`` or ``~/rockcompass-figures``."""
    env = os.environ.get("ROCKCOMPASS_OUTPUT_DIR")
    return Path(env).expanduser() if env else Path.home() / "rockcompass-figures"


def _target(tool: str, file_format: str, name: Optional[str]) -> Path:
    stem = re.sub(r"[^A-Za-z0-9_.-]+", "-", name or "").strip("-.") or f"{tool}-{time.strftime('%Y%m%d-%H%M%S')}"
    if Path(stem).suffix.lower().lstrip(".") in FORMATS:
        stem = Path(stem).stem
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{stem}.{file_format}"
    count = 2
    while path.exists():
        path = folder / f"{stem}-{count}.{file_format}"
        count += 1
    return path


def _facts_text(facts: Dict[str, Any]) -> str:
    return json.dumps(facts, indent=1, ensure_ascii=False, default=str)


# ----------------------------------------------------------------------- tools
@server.tool()
def list_figure_tools() -> Dict[str, Any]:
    """List the RockCompass drawing tools: name, domain, a one-line summary and the examples of each."""
    # Aliases (other names, often in French) are accepted everywhere but left out here: they only cost context.
    return {"tools": [{k: v for k, v in t.items() if k != "aliases"} for t in describe_tools()]}


@server.tool()
def get_guide(tool: str) -> str:
    """The full guide of one drawing tool (Markdown): every field of its JSON specification, the rules, the
    facts it returns and a complete example. Read it before writing a specification for that tool."""
    try:
        return guide(tool)
    except RockCompassError as exc:
        raise _fail(exc) from exc


@server.tool()
def get_examples(tool: str) -> Dict[str, Any]:
    """Ready-made example specifications of one drawing tool, by name. Each can be passed to draw_figure as is."""
    try:
        return examples(tool)
    except RockCompassError as exc:
        raise _fail(exc) from exc


@server.tool()
def get_schema(tool: str) -> Dict[str, Any]:
    """The JSON Schema of one tool's specification. The guide is usually easier to follow."""
    try:
        return schema(tool)
    except RockCompassError as exc:
        raise _fail(exc) from exc


def _draw_source(tool: str, spec: Union[Dict[str, Any], str]):
    """The figure without compiling: its layout's font size is kept, its print width is checked but not fitted."""
    rest, layout = split_spec(spec)
    return draw(tool, rest, font_size=layout.font_size if layout is not None else None)


@server.tool()
def validate_figure(tool: str, spec: Union[Dict[str, Any], str]) -> str:
    """Check a specification without rendering it, and return the facts RockCompass computes from it
    (lengths, roots, images, currents...). Needs no LaTeX."""
    try:
        figure = _draw_source(tool, spec)
    except RockCompassError as exc:
        raise _fail(exc) from exc
    return "Valid.\nFacts:\n" + _facts_text(figure.facts)


@server.tool()
def list_elements(tool: str, spec: Union[Dict[str, Any], str]) -> List[Dict[str, Any]]:
    """The elements of a figure that its "style" can name: colours, widths, sizes, texts, position, shown or hidden.
    Call it when someone wants the look of a figure changed ("the force in blue", "no text", "hide the dimensions"), then
    draw with e.g. "style": {"force": "blue", "dimensions": false, "text": {"size": 9}}. Every figure also has the groups
    all, lines, fills, text and values."""
    try:
        return [{"name": e.name, "groups": e.groups, "writes": e.texts[:4], **({} if e.drawn else {"drawn": False})}
                for e in elements(tool, spec)]
    except RockCompassError as exc:
        raise _fail(exc) from exc


@server.tool()
def get_latex(tool: str, spec: Union[Dict[str, Any], str], standalone: bool = False) -> str:
    """The LaTeX (TikZ) source of a figure, to paste into a document. With standalone=true, a complete
    document that compiles on its own. Needs no LaTeX on the machine. A "layout" in the specification sets the
    font size of the standalone document; fitting a print_width needs draw_figure, which compiles."""
    try:
        figure = _draw_source(tool, spec)
    except RockCompassError as exc:
        raise _fail(exc) from exc
    return figure.latex() if standalone else figure.tikz


@server.tool(structured_output=False)
def draw_figure(
    tool: str,
    spec: Union[Dict[str, Any], str],
    file_format: str = "png",
    file_name: Optional[str] = None,
    dpi: int = 300,
    print_width: Optional[Union[str, float]] = None,
    font_size: Optional[Union[str, float]] = None,
) -> List[Any]:
    """Render a figure from a tool name and its JSON specification.

    Returns a preview image, the facts computed from the specification, and the path of the saved file.
    file_format: png, pdf, svg (vector, editable in Inkscape or Illustrator, converted without any external program),
    jpg, webp, tex (complete document) or tikz (picture only). file_name: optional name of
    the file, without folder; files are saved in the RockCompass output folder. Rendering needs LaTeX on the
    machine; without it, the LaTeX source and the facts are still returned.
    print_width: width of the file for print, its 1 mm margin included ('80mm', '8cm', '3.15in', or a number of mm),
    to drop the figure into a column at 100 %. font_size: size of the normal text in pt (for example 9), to match
    the document's type. Only the geometry follows the width: text, lines and arrow tips keep their size. Both can
    also be given in the specification as "layout": {"print_width": ..., "font_size": ...}; these arguments win.
    """
    file_format = (file_format or "png").lower().lstrip(".")
    file_format = {"jpeg": "jpg", "tex_document": "tex"}.get(file_format, file_format)
    if file_format not in FORMATS:
        raise ToolError(f"Unknown file_format '{file_format}'. Use one of: {', '.join(FORMATS)}.")
    try:
        figure = draw(tool, spec, print_width=print_width, font_size=font_size)
    except LatexNotFoundError:
        if print_width is None:
            raise
        figure = draw(tool, spec, font_size=font_size)  # fitting a width compiles; the source still helps
    except RockCompassError as exc:
        raise _fail(exc) from exc

    facts = "Facts:\n" + _facts_text(figure.facts)
    path = _target(figure.tool, file_format, file_name)
    try:
        figure.save(path, dpi=max(50, min(int(dpi), 1200)))
        preview = figure.png(dpi=PREVIEW_DPI) if file_format != "png" or dpi > PREVIEW_DPI * 2 else path.read_bytes()
    except LatexNotFoundError as exc:
        if path.exists():
            path.unlink()
        return [
            f"The figure could not be rendered: {exc} Then run 'rockcompass doctor' to check it. "
            "The LaTeX source follows; it compiles in any LaTeX document or on Overleaf.",
            figure.latex(),
            facts,
        ]
    except CompileError as exc:
        raise ToolError(f"The figure could not be compiled.\n{exc}") from exc
    if file_format in ("tex", "tikz"):
        return [f"Saved {path}", path.read_text(encoding="utf-8"), facts]
    return [Image(data=preview, format="png"), f"Saved {path}", facts]


def main() -> None:
    """Run the server on standard input and output."""
    server.run()


if __name__ == "__main__":  # pragma: no cover
    main()
