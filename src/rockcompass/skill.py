"""The RockCompass agent skill: a folder an AI assistant reads to use RockCompass.

``write_skill(folder)`` writes ``SKILL.md`` (when and how to use RockCompass,
with the list of tools), ``references/<tool>.md`` (the guide of every tool)
and ``examples/<tool>/<name>.json`` (the example specifications). The folder
is built from the installed package, so it always matches the installed tools.
Assistants that load skills (agent skill folders) read ``SKILL.md`` first and
open a reference only when they need that tool.
"""

import json
import shutil
from pathlib import Path
from typing import Dict, Union

from . import __version__
from .api import describe_tools, examples, guide
from .errors import RockCompassError

SKILL_NAME = "rockcompass"

DESCRIPTION = (
    "Draw exact scientific and teaching figures (sign and variation tables, function plots, statistical "
    "charts, graphs, solved DC, AC and transient circuits, plane and space geometry, mechanics and optics diagrams, "
    "electric and magnetic fields, induction, molecules and chemical equations, titrations, kinetics, galvanic cells, lab setups, stereochemistry, household wiring, beam diagrams, steel sections, trusses, reinforced concrete, building plans, building sections, sheet metal, machined parts, PERT and Gantt charts, timelines, school maps, stereonets, rose diagrams, ternary diagrams, stratigraphic logs, geological cross-sections, grain-size curves and soil classes, Punnett squares, pedigrees, climate diagrams, age pyramids, truth tables, Karnaugh maps, logic gates, timing diagrams) from a "
    "JSON specification with the rockcompass Python package, and get the values it computes. Use it when "
    "the user wants a figure, diagram, table or schematic for a course, an exercise, a paper or a report, "
    "or its LaTeX/TikZ source."
)

HEADER = """\
---
name: {name}
description: {description}
---

# RockCompass

RockCompass turns a JSON specification into an exact figure, rendered with
LaTeX (TikZ) to PNG, PDF or SVG, and returns the **facts**: the values it
computed (roots and extrema, images of a lens, currents, volumes, section
shapes, distances...). You describe *what* to draw; RockCompass computes
*where* everything goes, so the figure is right by construction.

## Setup

```bash
pip install rockcompass        # Python 3.9+
rockcompass doctor             # checks LaTeX, which rendering needs
```

Rendering PNG, PDF and SVG needs a LaTeX distribution (TeX Live, MiKTeX or
MacTeX). Without one, `validate`, the facts and the LaTeX source (`tikz`)
still work. If `rockcompass` is not installed and you cannot install it, say
so instead of drawing the figure another way.

## Workflow

1. Pick the tool from the table below.
2. Read its reference, `references/<tool>.md`, before writing anything. It
   gives every field, the rules, the facts and a complete example. Examples
   that already work are in `examples/<tool>/`.
3. Write the specification to a JSON file and render it:

   ```bash
   rockcompass draw <tool> spec.json -o figure.png --facts
   ```

   `-o` picks the format by extension: `.png`, `.pdf`, `.svg`, `.jpg`,
   `.webp`, `.tex` (a complete document) or `.tikz` (the picture only, to
   paste into a document). `--dpi 300` sets the PNG resolution. SVG is
   converted in pure Python (glyphs as paths, hatching as real clipped
   lines, gradients as SVG gradients), so it opens and edits the same in
   Inkscape, Illustrator or a browser; `--svg-converter dvisvgm` picks an
   external converter instead.
   For a book, a paper or a slide, give the space the figure goes into:
   `--print-width 80mm --font-size 9` (or `"layout": {{"print_width":
   "80mm", "font_size": 9}}` in the specification). The file is then that
   wide, margin included, with its normal text in 9 pt: only the geometry
   follows the width, so labels stay readable. If the figure cannot get that
   narrow without labels overlapping, it stops at the narrowest readable width
   and the facts say so (`layout.min_width_mm`).
4. If the specification is refused, the message lists every problem with
   where it is (`steps.3 (section): ...`). Fix those fields and run again.
5. Read the facts printed by `--facts` and check them against the question
   before you rely on the figure or quote a value.

From Python:

```python
import rockcompass as rc

fig = rc.draw("geometry3d", spec)   # dict or JSON string
fig.save("cube.png", dpi=300)
print(fig.facts)
print(fig.tikz)
```

Other commands: `rockcompass list`, `rockcompass guide <tool>`,
`rockcompass example <tool> [name]`, `rockcompass validate <tool> spec.json`,
`rockcompass tikz <tool> spec.json [--full]`, `rockcompass schema <tool>`.

## Appearance

Every figure takes a `style`: what a user says of its look goes there, never in the
data. Keys name the elements of the figure, values say how they look:

```json
{{"style": {{"force": {{"color": "blue", "width": 2}}, "generator": false, "text": {{"size": 11}}}}}}
```

- `rockcompass elements <tool> spec.json` (`rc.elements(tool, spec)`) lists the names of
  a figure; the end of each reference gives those of its complete example. A name that
  does not exist is refused, with the closest ones.
- Groups that every figure has: `all`, `lines`, `fills`, `text`, `values`. The most
  precise name wins.
- A value is a colour (`"blue"`, `"red!80!black"`, `"#1a7f37"`), `false` to hide, `true`
  to draw what is off by default, or an object: `show`, `color`, `fill`, `width` (pt),
  `line` (`solid`, `dashed`, `dotted`, `dash_dot`), `opacity`, `size`, `head`, `length`,
  `count`, `spacing`, `label` (another name, or `false`), `write` (`both`, `symbol`,
  `value`, `blank`), `position` (`above`, `below left`...), `shift` (mm), `rotate`,
  `label_color`, `label_size`, `bold`, `italic`.
- `"results": ["F", "a"]` chooses and orders the results written.
- A direction is not a look: "the force to the left", "the electron downwards" change a
  field of the tool (`force_direction`, `deviation`), and everything is computed again.
- A tool that has a field `style` of its own (`graph`, `logic_diagram`, `table`,
  `school_map`, `cross_section`) takes it as `"style": {{"preset": "modern", ...}}`.

| The user says | Write |
| --- | --- |
| "put the force in blue" | `"force": "blue"` |
| "no dimensions" | `"dimensions": false` |
| "only the symbols" | `"values": {{"write": "symbol"}}` |
| "no text at all" | `"text": false` |
| "call it F_e" | `"F": {{"label": "F_e"}}` |
| "for a photocopy" | `"theme": "mono"` |

## Rules

- Give the data, not the drawing: a function, a construction, a circuit, a
  lens and an object. Do not compute coordinates, images, roots or hidden
  edges yourself when the tool does it.
- Follow the reference exactly: unknown fields are refused, not ignored.
- Write labels in the language of the user, Arabic included (RockCompass
  then draws with Typst or LuaLaTeX by itself); formulas in LaTeX math
  (`"f'(x)"`, `"\\\\vec{{u}}"`).
- One figure per specification. For several figures, run several specs.

## Tools

| Tool | Domain | Draws | Reference |
| --- | --- | --- | --- |
{rows}

Written by rockcompass {version}. Regenerate this folder with
`rockcompass skill <folder>` after upgrading the package.
"""


def skill_files() -> Dict[str, str]:
    """The files of the skill, by path relative to the skill folder."""
    tools = describe_tools()
    rows = "\n".join(
        f"| `{t['name']}` | {t['domain']} | {t['summary']} | [references/{t['name']}.md](references/{t['name']}.md) |"
        for t in tools
    )
    files = {
        "SKILL.md": HEADER.format(name=SKILL_NAME, description=DESCRIPTION, rows=rows, version=__version__)
    }
    for t in tools:
        files[f"references/{t['name']}.md"] = guide(t["name"]).rstrip() + "\n"
        for name, spec in examples(t["name"]).items():
            files[f"examples/{t['name']}/{name}.json"] = json.dumps(spec, indent=2, ensure_ascii=False) + "\n"
    return files


def write_skill(folder: Union[str, Path]) -> Path:
    """Write the skill to ``folder``, replacing an earlier RockCompass skill there."""
    folder = Path(folder).expanduser()
    if folder.exists():
        if not (folder / "SKILL.md").exists() and any(folder.iterdir()):
            raise RockCompassError(f"{folder} exists and is not a RockCompass skill folder; choose another folder.")
        for sub in ("references", "examples"):
            if (folder / sub).is_dir():
                shutil.rmtree(folder / sub)
    for rel, text in skill_files().items():
        path = folder / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return folder
