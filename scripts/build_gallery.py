"""Render every built-in example into docs/gallery/.

Each example becomes ``docs/gallery/<tool>/<example>.png`` (and ``.svg``), and
``docs/gallery/<tool>/README.md`` shows the figures of a tool with the JSON that
produced them and the facts the tool computed. ``docs/gallery/README.md`` is a
short table of the tools: one page for everything would be cut, since GitHub
stops displaying a README after 500 KiB. Run from the repository root:

    python scripts/build_gallery.py [--tool circuit] [--dpi 200] [--no-svg]

``--tool`` (repeatable) renders the figures of these tools only; the table is
always written again.
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

import rockcompass as rc

ROOT = Path(__file__).resolve().parent.parent
GALLERY = ROOT / "docs" / "gallery"


def title(name: str) -> str:
    return name.replace("_", " ").capitalize()


def anchor(name: str) -> str:
    """The address GitHub gives to the heading ``title(name)``."""
    return title(name).lower().replace(" ", "-")


def index() -> str:
    """The table of the tools, by domain, each with a figure of the main README."""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    tools = rc.list_tools()
    domains: Dict[str, List[str]] = {}
    for tool in tools:
        domains.setdefault(rc.get_tool(tool).domain, []).append(tool)
    lines = [
        '# <img src="../assets/rockcompass_icon.png" width="36" align="center" alt=""> RockCompass gallery',
        "",
        f"{len(tools)} tools, {sum(len(rc.examples(t)) for t in tools)} figures. The page of a tool shows each of its",
        "figures with the JSON that produced it and the facts it computed. The same JSON files ship with the",
        "package: `rockcompass example <tool> <name>` prints one, `rockcompass draw <tool> <spec.json> -o figure.png`",
        "draws it.",
        "",
        "Regenerate these pages with `python scripts/build_gallery.py`.",
        "",
        " · ".join(f"[{title(d)}](#{anchor(d)})" for d in sorted(domains)),
        "",
    ]
    for domain in sorted(domains):
        lines += [f"## {title(domain)}", "", "| | Tool | What it draws | Figures |", "| --- | --- | --- | --- |"]
        for tool in domains[domain]:
            names = list(rc.examples(tool))
            known = re.search(rf"docs/gallery/{tool}/(\w+)\.png", readme)
            shown = known.group(1) if known and known.group(1) in names else names[0]
            page = f"{tool}/README.md"
            lines.append(f'| <a href="{page}"><img src="{tool}/{shown}.png" alt="{tool}" height="90"></a> '
                         f"| [`{tool}`]({page}) | {rc.get_tool(tool).summary.replace('|', chr(92) + '|')} | {len(names)} |")
        lines.append("")
    return "\n".join(lines)


def page(tool: str, facts: Dict[str, Any]) -> str:
    """The figures of one tool, with their JSON and their facts."""
    examples = rc.examples(tool)
    lines = [
        f"# {tool}", "",
        rc.get_tool(tool).summary, "",
        f"[All the tools](../README.md) · [Guide of `{tool}`](../../../src/rockcompass/tools/{tool}/guide.md)", "",
        " · ".join(f"[{title(n)}](#{anchor(n)})" for n in examples), "",
    ]
    for name, spec in examples.items():
        lines += [f"## {title(name)}", "", f"![{tool} / {name}]({name}.png)", ""]
        for heading, content in (("Specification (JSON)", spec), ("Computed facts", facts[name])):
            lines += [f"<details><summary>{heading}</summary>", "", "```json",
                      json.dumps(content, indent=2, ensure_ascii=False), "```", "", "</details>", ""]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--tool", action="append", choices=rc.list_tools(), metavar="TOOL", help="only this tool (repeatable)")
    parser.add_argument("--dpi", type=int, default=200)
    parser.add_argument("--no-svg", action="store_true", help="skip the SVG files")
    args = parser.parse_args()

    count = 0
    for tool in args.tool or rc.list_tools():
        folder = GALLERY / tool
        facts = {}
        for name, spec in rc.examples(tool).items():
            figure = rc.draw(tool, spec)
            figure.save(folder / f"{name}.png", dpi=args.dpi, padding=12)
            if not args.no_svg:
                figure.save(folder / f"{name}.svg")
            facts[name] = figure.facts
            count += 1
            print(f"rendered {tool}/{name}")
        (folder / "README.md").write_text(page(tool, facts), encoding="utf-8")
    (GALLERY / "README.md").write_text(index(), encoding="utf-8")
    print(f"{count} figures written to {GALLERY}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
