"""Command line interface: ``rockcompass``."""

import argparse
import json
import os
import sys
from pathlib import Path
from typing import List, Optional

from . import __version__, texsetup
from .api import describe_tools, draw, elements, examples, guide, schema, validate
from .errors import RockCompassError
from .render.vector import CONVERTERS, external_converters

#: LaTeX files the built-in tools need (kept for compatibility).
REQUIRED_PACKAGES = texsetup.REQUIRED_FILES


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


def _layout_args(args: argparse.Namespace) -> dict:
    """The print layout options of ``draw``: the flags, then the profile file (``--layout``)."""
    call = {}
    for name in ("print_width", "font_size", "fit"):
        value = getattr(args, name, None)
        if value is not None:
            call[name] = value
    if getattr(args, "allow_overlap", False):
        call["allow_overlap"] = True
    return {"layout": call or None, "profile": getattr(args, "layout", None)}


def _cmd_draw(args: argparse.Namespace) -> int:
    style = _read_spec(args.style) if args.style else None
    figure = draw(args.tool, _read_spec(args.spec), engine=args.engine, style=style, theme=args.theme, **_layout_args(args))
    output = Path(args.output or f"{figure.tool}.png")
    options = {"transparent": True} if args.transparent and output.suffix.lower() == ".png" else {}
    figure.save(output, dpi=args.dpi, svg_converter=args.svg_converter, **options)
    # the message goes to stderr so that --facts prints clean JSON on stdout
    print(f"Saved {output}", file=sys.stderr if args.facts else sys.stdout)
    if args.facts:
        print(json.dumps(figure.facts, indent=2, ensure_ascii=False))
    return 0


def _cmd_elements(args: argparse.Namespace) -> int:
    found = elements(args.tool, _read_spec(args.spec) if args.spec else next(iter(examples(args.tool).values())))
    if args.json:
        print(json.dumps([{"name": e.name, "groups": e.groups, "texts": e.texts, "drawn": e.drawn} for e in found],
                         indent=2, ensure_ascii=False))
        return 0
    width = max([len(e.name) for e in found] or [0])
    for e in found:
        notes = [f"in {', '.join(e.groups)}"] if e.groups else []
        if e.texts:
            notes.append("writes " + ", ".join(e.texts[:3]) + ("..." if len(e.texts) > 3 else ""))
        if not e.drawn:
            notes.append(f'not drawn; {{"{e.name}": true}} draws it')
        print(f"{e.name:<{width}}  {'; '.join(notes)}".rstrip())
    print("\nGroups for every figure: all, lines, fills, text, values.")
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


def _describe_tectonic(report: "texsetup.Report") -> str:
    if report.bundled_tectonic:
        return f"{report.bundled_tectonic} (shipped by rockcompass-tex)"
    if report.installed_tectonic:
        return f"{report.installed_tectonic} (installed by rockcompass setup)"
    if report.path_tectonic:
        return f"{report.path_tectonic} (on the PATH)"
    return "not found"


def _print_report(report: "texsetup.Report") -> None:
    import platform

    print(f"RockCompass {__version__}, Python {platform.python_version()}, "
          f"{platform.system()} {platform.machine()}")
    print("\nLaTeX")
    distribution = f" ({report.distribution})" if report.distribution else ""
    print(f"  pdflatex     {(report.pdflatex or 'not found') + (distribution if report.pdflatex else '')}")
    print(f"  lualatex     {report.lualatex or 'not found'}")
    print(f"  tectonic     {_describe_tectonic(report)}")
    if report.tex_engine:
        if report.missing_files is None:
            files = "not checked (kpsewhich not found)"
        elif report.missing_files:
            files = "missing " + ", ".join(report.missing_files)
        else:
            files = f"all {len(texsetup.REQUIRED_FILES)} found"
        print(f"  packages     {files}")
    print(f"  engine used  {report.engine or 'none'}")
    print("\nOutput formats")
    from .render import typst as typst_engine

    typst_only = not report.can_render and typst_engine.available()
    if report.can_render:
        raster = "yes"
    else:
        raster = "yes, with Typst" if typst_only else "no (needs LaTeX or Typst)"
    print(f"  PDF PNG JPG WebP  {raster}")
    found = external_converters()
    fallback = f", fallback {' then '.join(found)}" if found else ""
    svg_text = f"yes (built in{fallback})" if report.can_render else raster
    print(f"  SVG               {svg_text}")
    print("  TEX TikZ          yes")
    _print_typst()
    print("\nAgents")
    mcp_text = "available" if report.mcp else 'not installed: pip install "rockcompass[mcp]"'
    print(f"  MCP server   {mcp_text}")
    for note in report.notes:
        print(f"\nNote: {note}")


def _print_typst() -> None:
    import os

    from .registry import all_tools
    from .render import typst as typst_engine

    tools = all_tools()
    ported = sorted(t.name for t in tools if t.has_scene())
    print("\nTypst engine (engine=\"typst\")")
    if typst_engine.available():
        found = typst_engine.version()
        note = "packages and fonts built in"
        if found and not typst_engine.tested_version(found):
            note = f"RockCompass is tested with {typst_engine.TESTED}: pip install -U \"rockcompass-core[typst]\""
        print(f"  typst        {found or 'installed'} ({note})")
        try:
            import pyclipper  # noqa: F401

            clipper = "installed"
        except ImportError:
            clipper = ('not installed: patterns inside curved clips (cross-sections) may be misplaced '
                       'by Chrome\'s PDF viewer and in PNG; pip install pyclipper')
        print(f"  pyclipper    {clipper}")
    else:
        print('  typst        not installed: pip install "rockcompass-core[typst]"')
    others = "" if len(ported) == len(tools) else "; the others fall back to LaTeX"
    print(f"  tools        {len(ported)} of {len(tools)} drawn with Typst{others}")
    chosen = os.environ.get("ROCKCOMPASS_ENGINE", "").strip()
    from .api import latex_available

    if chosen:
        print(f"  default      {chosen} (from ROCKCOMPASS_ENGINE)")
    elif typst_engine.available() and not latex_available():
        print("  default      typst, as no LaTeX engine is installed")
    else:
        print("  default      latex; set ROCKCOMPASS_ENGINE=typst to make Typst the default")


def _cmd_doctor(args: argparse.Namespace) -> int:
    report = texsetup.inspect()
    _print_report(report)
    step = texsetup.plan(report)
    from .render import typst as typst_engine

    typst_only = not report.can_render and typst_engine.available()
    if typst_only:
        print("\nNo LaTeX engine: figures are drawn with Typst (a molecule given as chemfig code needs LaTeX).")
    elif not report.can_render:
        print("\nNo LaTeX engine and no Typst: figures cannot be rendered (the LaTeX source still can).")
        print('Install either: LaTeX with `pip install rockcompass` or `rockcompass setup --install`, '
              'or Typst with `pip install "rockcompass-core[typst]"`.')
    if step.kind == "nothing":
        print("\n" + step.text)
    else:
        print("\nTo add LaTeX, run: rockcompass setup --install" if typst_only
              else "\nTo fix it, run: rockcompass setup --install")
        print("  " + step.text.replace("\n", "\n  "))
    return 0 if report.can_render or typst_only else 1


def _cmd_setup(args: argparse.Namespace) -> int:
    report = texsetup.inspect()
    step = texsetup.plan(report, prefer=args.with_)
    if not args.install:
        if step.kind == "nothing":
            print(step.text)
            return 0
        print("What `rockcompass setup --install` would do:")
        print("  " + step.text.replace("\n", "\n  "))
        return 0 if report.can_render else 1
    ok = texsetup.install(step, echo=print)
    if ok and step.kind != "nothing":
        after = texsetup.inspect()
        print(f"RockCompass will now render with {after.engine}.")
    return 0 if ok else 1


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
    p.add_argument("--engine", help="typst, latex (default), or a LaTeX engine by name: "
                   "pdflatex, lualatex or tectonic (default: $ROCKCOMPASS_ENGINE, else latex, or typst "
                   "when no LaTeX engine is installed)")
    p.add_argument("--transparent", action="store_true", help="transparent PNG background")
    p.add_argument("--svg-converter", default="auto", choices=CONVERTERS,
                   help="SVG converter: auto (default: built in, then dvisvgm or pdftocairo if it fails), "
                        "builtin, dvisvgm, pdftocairo or external")
    p.add_argument("--facts", action="store_true", help="also print the computed facts")
    layout = p.add_argument_group(
        "print layout",
        "Fit the figure to a column and to the document's type. Only the geometry follows the width: "
        "text, lines and arrow tips keep their size. These flags win over the specification's \"layout\", "
        "which wins over --layout.")
    layout.add_argument("--print-width", metavar="LENGTH",
                        help="width of the exported file, margin included: 80mm, 8cm, 3.15in, 226pt, or mm")
    layout.add_argument("--font-size", metavar="SIZE", help="size of the normal text in pt, for example 9")
    layout.add_argument("--fit", choices=("shrink", "exact"),
                        help="shrink (default): only reduce a wider figure; exact: also enlarge a narrower one")
    layout.add_argument("--allow-overlap", action="store_true",
                        help="reach the width even if labels start to overlap")
    layout.add_argument("--layout", metavar="FILE",
                        help="layout profile: a JSON file with print_width, font_size... (a book's settings)")
    look = p.add_argument_group("appearance", "Colours, sizes, texts and visibility of each element, by name "
                                "(rockcompass elements TOOL SPEC lists the names).")
    look.add_argument("--style", metavar="JSON", help="a style, as a JSON file or text: '{\"force\": \"blue\", \"text\": false}'; "
                      "it wins over the specification's \"style\"")
    look.add_argument("--theme", metavar="NAME", help="a style for all your figures: a JSON file, or mono, mute, symbols, blanks")
    p.set_defaults(func=_cmd_draw)

    p = sub.add_parser("elements", help="list the elements of a figure that a style can name")
    p.add_argument("tool")
    p.add_argument("spec", nargs="?", help="JSON file, '-' for standard input, or the JSON text itself (default: the "
                   "tool's first example)")
    p.add_argument("--json", action="store_true", help="print as JSON")
    p.set_defaults(func=_cmd_elements)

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

    p = sub.add_parser("doctor", help="check the LaTeX installation and what RockCompass can export")
    p.set_defaults(func=_cmd_doctor)

    p = sub.add_parser(
        "setup",
        help="say what LaTeX RockCompass would install; --install does it",
        description="Without options, says what is missing and what --install would do. "
        "With --install: if no LaTeX is found, downloads Tectonic (checked against its "
        "known SHA-256) and the LaTeX packages RockCompass uses; with TeX Live or TinyTeX, "
        "installs the missing packages with tlmgr; with MiKTeX, lets MiKTeX install them.",
    )
    p.add_argument("--install", action="store_true", help="install what is missing")
    p.add_argument("--with", dest="with_", choices=("tectonic", "tex"),
                   help="tectonic: install Tectonic even if a TeX distribution is there; "
                   "tex: complete the TeX distribution instead of installing Tectonic")
    p.set_defaults(func=_cmd_setup)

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
