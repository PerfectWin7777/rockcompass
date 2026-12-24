"""The figures of the worked examples of README.md, drawn from the JSON printed there.

Each block marked ``<!-- tool: name -->`` in the README is a specification; its figure goes to
``docs/assets/readme/<name>.png``. Run from the repository root after changing one of them::

    python scripts/build_readme_figures.py [tool ...]
"""

import json
import re
import sys
from pathlib import Path
from typing import Dict

import rockcompass as rc

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "assets" / "readme"


def specifications(readme: str) -> Dict[str, dict]:
    """The JSON of each worked example, by tool."""
    blocks = re.findall(r"^<!-- tool: (\w+) -->\n```json\n(.*?)```", readme, re.M | re.S)
    return {tool: json.loads(block) for tool, block in blocks}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for tool, spec in specifications((ROOT / "README.md").read_text(encoding="utf-8")).items():
        if len(sys.argv) > 1 and tool not in sys.argv[1:]:
            continue
        rc.draw(tool, spec).save(OUT / f"{tool}.png", dpi=200, padding=12)
        print(f"docs/assets/readme/{tool}.png")


if __name__ == "__main__":
    main()
