"""Command line interface: ``rockcompass``."""

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import List, Optional

from . import __version__
from .api import describe_tools, draw, examples, guide, schema, validate
from .errors import RockCompassError

#: LaTeX packages the built-in tools need.
REQUIRED_PACKAGES = (
    "tikz.sty", "pgfplots.sty", "circuitikz.sty", "tkz-tab.sty", "tkz-euclide.sty",
    "tkz-graph.sty", "tikz-3dplot.sty", "chemfig.sty", "mhchem.sty", "booktabs.sty", "colortbl.sty",
    "standalone.cls", "lmodern.sty",
)


def _read_spec(source: str) -> str:
    """A specification from a file, standard input ('-') or inline JSON text."""
    if source == "-":
        return sys.stdin.read()
    if source.lstrip().startswith(("{", "[")):
        return source
    path = Path(source)
    if not path.exists():
        raise RockCompassError(f"Specification file not found: {source}")
    return path.read_text(encoding="utf-8")


def _cmd_list(args: argparse.Namespace) -> int:
    tools = describe_tools()
    if args.json:
        print(json.dumps(tools, indent=2))
        return 0
    width = max(len(tool["name"]) for tool in tools)
    for tool in tools:
        print(f"{tool['name']:<{width}}  {tool['domain']:<12}  {tool['summary']}")
        if args.long and tool["aliases"]:
            print(f"{'':<{width}}  {'':<12}  also: {', '.join(tool['aliases'])}")
    return 0


def _cmd_draw(args: argparse.Namespace) -> int:
    figure = draw(args.tool, _read_spec(args.spec), engine=args.engine)
    output = Path(args.output or f"{figure.tool}.png")
    options = {"transparent": True} if args.transparent and output.suffix.lower() == ".png" else {}
    figure.save(output, dpi=args.dpi, **options)
    # the message goes to stderr so that --facts prints clean JSON on stdout
    print(f"Saved {output}", file=sys.stderr if args.facts else sys.stdout)
    if args.facts:
        print(json.dumps(figure.facts, indent=2, ensure_ascii=False))
    return 0


def _cmd_validate(args: argparse.Namespace) -> int:
    validate(args.tool, _read_spec(args.spec))
    print("Valid.")
    return 0


def _cmd_tikz(args: argparse.Namespace) -> int:
    figure = draw(args.tool, _read_spec(args.spec))
    print(figure.latex() if args.full else figure.tikz)
    return 0


def _cmd_guide(args: argparse.Namespace) -> int:
    print(guide(args.tool))
    return 0


def _cmd_schema(args: argparse.Namespace) -> int:
    print(json.dumps(schema(args.tool), indent=2))
    return 0


def _cmd_example(args: argparse.Namespace) -> int:
    found = examples(args.tool)
    if not args.name:
        for name in found:
            print(name)
        return 0
    if args.name not in found:
        raise RockCompassError(
            f"No example '{args.name}' for '{args.tool}'. Available: {', '.join(found)}"
        )
    print(json.dumps(found[args.name], indent=2, ensure_ascii=False))
    return 0


def _cmd_doctor(args: argparse.Namespace) -> int:
    problems = 0
    for program in ("pdflatex", "lualatex", "tectonic", "dvisvgm", "pdftocairo", "kpsewhich"):
        path = shutil.which(program)
        print(f"{program:<11} {path or 'not found'}")
    has_tex = bool(shutil.which("pdflatex") or shutil.which("lualatex"))
    if not (has_tex or shutil.which("tectonic")):
        print("\nNo LaTeX engine: figures cannot be rendered (the LaTeX source still can).")
        problems += 1
    elif not has_tex:
        print("\nTectonic will download the LaTeX packages it needs the first time it uses them.")
    if has_tex and shutil.which("kpsewhich"):
        missing = []
        for package in REQUIRED_PACKAGES:
            result = subprocess.run(["kpsewhich", package], capture_output=True, text=True, check=False)
            if not result.stdout.strip():
                missing.append(package)
        if missing:
            problems += 1
            print("\nMissing LaTeX packages: " + ", ".join(missing))
        else:
            print("\nAll required LaTeX packages are installed.")
    if not (shutil.which("dvisvgm") or shutil.which("pdftocairo")):
        print("SVG export needs dvisvgm or pdftocairo.")
    return 1 if problems else 0


def _cmd_mcp(args: argparse.Namespace) -> int:
    try:
        from .mcp_server import main as serve
    except ImportError as exc:
        raise RockCompassError(str(exc)) from exc
    serve()
    return 0


def _cmd_skill(args: argparse.Namespace) -> int:
    from .skill import write_skill

    folder = write_skill(args.folder)
    print(f"Wrote the RockCompass skill to {folder}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rockcompass",
        description="Exact scientific figures from validated JSON specifications.",
    )
    parser.add_argument("--version", action="version", version=f"rockcompass {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("list", help="list the available tools")
    p.add_argument("--json", action="store_true", help="print as JSON")
    p.add_argument("-l", "--long", action="store_true", help="also list the other names of each tool")
    p.set_defaults(func=_cmd_list)

    p = sub.add_parser("draw", help="render a specification to PNG, PDF, SVG, TEX or TIKZ")
    p.add_argument("tool")
    p.add_argument("spec", help="JSON file, '-' for standard input, or the JSON text itself")
    p.add_argument("-o", "--output", help="output file; the extension picks the format (default: TOOL.png)")
    p.add_argument("--dpi", type=int, default=300, help="PNG resolution (default: 300)")
    p.add_argument("--engine", help="LaTeX engine: pdflatex (default), lualatex or tectonic")
    p.add_argument("--transparent", action="store_true", help="transparent PNG background")
    p.add_argument("--facts", action="store_true", help="also print the computed facts")
    p.set_defaults(func=_cmd_draw)

    p = sub.add_parser("validate", help="check a specification without rendering it")
    p.add_argument("tool")
    p.add_argument("spec", help="JSON file, '-' for standard input, or the JSON text itself")
    p.set_defaults(func=_cmd_validate)

    p = sub.add_parser("tikz", help="print the LaTeX source of a figure")
    p.add_argument("tool")
    p.add_argument("spec", help="JSON file, '-' for standard input, or the JSON text itself")
    p.add_argument("--full", action="store_true", help="print a complete standalone document")
    p.set_defaults(func=_cmd_tikz)

    p = sub.add_parser("guide", help="print the guide of a tool")
    p.add_argument("tool")
    p.set_defaults(func=_cmd_guide)

    p = sub.add_parser("schema", help="print the JSON Schema of a tool")
    p.add_argument("tool")
    p.set_defaults(func=_cmd_schema)

    p = sub.add_parser("example", help="list a tool's examples, or print one")
    p.add_argument("tool")
    p.add_argument("name", nargs="?")
    p.set_defaults(func=_cmd_example)

    p = sub.add_parser("doctor", help="check the LaTeX installation")
    p.set_defaults(func=_cmd_doctor)

    p = sub.add_parser("mcp", help="run the MCP server on stdio (needs: pip install \"rockcompass[mcp]\")")
    p.set_defaults(func=_cmd_mcp)

    p = sub.add_parser("skill", help="write the agent skill (SKILL.md and every tool's guide) to a folder")
    p.add_argument("folder", nargs="?", default="rockcompass-skill",
                   help="destination folder (default: ./rockcompass-skill)")
    p.set_defaults(func=_cmd_skill)
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except RockCompassError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except BrokenPipeError:
        # the output was piped into a command that stopped reading (head, less...)
        # Point stdout at devnull so the final flush at exit cannot fail again.
        try:
            devnull = os.open(os.devnull, os.O_WRONLY)
            os.dup2(devnull, sys.stdout.fileno())
        except (OSError, ValueError):
            pass
        return 0


if __name__ == "__main__":
    sys.exit(main())
