"""Render every built-in example into docs/gallery/.

Each example becomes ``docs/gallery/<tool>/<example>.png`` (and ``.svg``), and
``docs/gallery/README.md`` lists every image with the JSON that produced it and
the facts the tool computed. Run from the repository root:

    python scripts/build_gallery.py [--dpi 200] [--no-svg]
"""

import argparse
import json
import sys
from pathlib import Path

import rockcompass as rc

ROOT = Path(__file__).resolve().parent.parent
GALLERY = ROOT / "docs" / "gallery"


def title(name: str) -> str:
    return name.replace("_", " ").capitalize()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dpi", type=int, default=200)
    parser.add_argument("--no-svg", action="store_true", help="skip the SVG files")
    args = parser.parse_args()

    lines = [
        '# <img src="../assets/rockcompass_icon.png" width="36" align="center" alt=""> RockCompass gallery',
        "",
        "Every figure on this page was drawn by RockCompass from the JSON shown under it,",
        "with `rockcompass draw <tool> <spec.json> -o figure.png`. The same JSON files ship",
        "with the package: `rockcompass example <tool> <name>` prints any of them.",
        "",
        "Regenerate this page with `python scripts/build_gallery.py`.",
        "",
    ]
    lines.append("| Tool | Examples |")
    lines.append("| --- | --- |")
    for tool in rc.list_tools():
        links = ", ".join(f"[{title(n)}](#{tool}-{n.replace('_', '-')})" for n in rc.examples(tool))
        lines.append(f"| [`{tool}`](#{tool}) | {links} |")
    lines.append("")

    count = 0
    for tool in rc.list_tools():
        info = rc.get_tool(tool)
        lines += [f"## {tool}", "", info.summary, ""]
        for name, spec in rc.examples(tool).items():
            figure = rc.draw(tool, spec)
            folder = GALLERY / tool
            figure.save(folder / f"{name}.png", dpi=args.dpi, padding=12)
            if not args.no_svg:
                figure.save(folder / f"{name}.svg")
            lines += [
                f'<a id="{tool}-{name.replace("_", "-")}"></a>',
                f"### {title(name)}",
                "",
                f"![{tool} / {name}]({tool}/{name}.png)",
                "",
                "<details><summary>Specification (JSON)</summary>",
                "",
                "```json",
                json.dumps(spec, indent=2, ensure_ascii=False),
                "```",
                "",
                "</details>",
                "",
                "<details><summary>Computed facts</summary>",
                "",
                "```json",
                json.dumps(figure.facts, indent=2, ensure_ascii=False),
                "```",
                "",
                "</details>",
                "",
            ]
            count += 1
            print(f"rendered {tool}/{name}")
    (GALLERY / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"{count} figures written to {GALLERY}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
