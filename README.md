<h1 align="center"><img src="docs/assets/rockcompass_icon.png" width="44" align="center" alt="RockCompass icon"> RockCompass</h1>

<p align="center">
  <img src="docs/assets/rockcompass_logo.svg" width="560" alt="RockCompass logo">
</p>

<p align="center">
  <b>Exact scientific figures from validated JSON.</b><br>
  Variation and sign tables, electrical circuits, graphs and data tables, compiled with LaTeX into PNG, PDF and SVG.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="MIT License"></a>
  <img src="https://img.shields.io/badge/Python-3.9+-green.svg" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/output-PNG%20%7C%20PDF%20%7C%20SVG%20%7C%20TikZ-1e8bff.svg" alt="PNG, PDF, SVG and TikZ output">
  <a href="https://github.com/PerfectWin7777/rockcompass/actions/workflows/ci.yml"><img src="https://github.com/PerfectWin7777/rockcompass/actions/workflows/ci.yml/badge.svg?branch=dev" alt="CI"></a>
</p>

<p align="center">
  <a href="docs/gallery/README.md">Gallery</a> ·
  <a href="#installation">Installation</a> ·
  <a href="#python-api">Python API</a> ·
  <a href="#command-line">Command line</a> ·
  <a href="#the-tools">Tools</a> ·
  <a href="#writing-your-own-tool">Your own tool</a> ·
  <a href="#roadmap">Roadmap</a>
</p>

---

RockCompass turns a small JSON description of a figure into a publication-quality drawing.
You describe *what* the figure says (the x values of a variation table, the branches of a
circuit, the edges of a graph); RockCompass checks that the description is coherent, writes
the TikZ, tkz-tab or CircuiTikZ code, compiles it, and crops the result.

It is built for teachers who need figures for exercises and exams, for authors of
scientific papers, and for language models that should describe a figure instead of
drawing it pixel by pixel.

- **Validated, not guessed.** Every specification is checked with Pydantic before
  anything is drawn: a variation table whose arrows contradict its derivative, a circuit
  branch that points to a missing node or a graph edge to an unknown vertex is rejected
  with a message that lists every problem at once.
- **Facts, not only pictures.** Each tool also returns values computed from the
  specification: zeros and sign intervals, extrema and limits, independent loops of a
  circuit, degrees of a graph, column statistics of a table.
- **Real LaTeX output.** The figure body is plain TikZ you can paste into your own
  document, or a standalone `.tex` file, or a cropped PDF, PNG or SVG.
- **No model required.** The core has no dependency on any language model. It is a
  library and a command-line tool.

## Gallery

Every image below was drawn by RockCompass from one of the JSON examples that ship with
the package. Click an image to see its JSON and the facts computed from it, or browse the
[full gallery](docs/gallery/README.md) (PNG and SVG files are in [`docs/gallery/`](docs/gallery)).

<table>
<tr><td align="center" width="33%"><a href="docs/gallery/README.md#circuit-parallel-motor"><img src="docs/gallery/circuit/parallel_motor.png" alt="circuit: parallel_motor" height="160"></a><br><sub><code>circuit</code> · parallel motor</sub></td><td align="center" width="33%"><a href="docs/gallery/README.md#circuit-rc-charging"><img src="docs/gallery/circuit/rc_charging.png" alt="circuit: rc_charging" height="160"></a><br><sub><code>circuit</code> · rc charging</sub></td><td align="center" width="33%"><a href="docs/gallery/README.md#circuit-rlc-oscilloscope"><img src="docs/gallery/circuit/rlc_oscilloscope.png" alt="circuit: rlc_oscilloscope" height="160"></a><br><sub><code>circuit</code> · rlc oscilloscope</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/README.md#circuit-series-lamp"><img src="docs/gallery/circuit/series_lamp.png" alt="circuit: series_lamp" height="160"></a><br><sub><code>circuit</code> · series lamp</sub></td><td align="center" width="33%"><a href="docs/gallery/README.md#graph-directed-cycle"><img src="docs/gallery/graph/directed_cycle.png" alt="graph: directed_cycle" height="160"></a><br><sub><code>graph</code> · directed cycle</sub></td><td align="center" width="33%"><a href="docs/gallery/README.md#graph-undirected-k4"><img src="docs/gallery/graph/undirected_k4.png" alt="graph: undirected_k4" height="160"></a><br><sub><code>graph</code> · undirected k4</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/README.md#graph-weighted-digraph"><img src="docs/gallery/graph/weighted_digraph.png" alt="graph: weighted_digraph" height="160"></a><br><sub><code>graph</code> · weighted digraph</sub></td><td align="center" width="33%"><a href="docs/gallery/README.md#sign-hatched-domain"><img src="docs/gallery/sign/hatched_domain.png" alt="sign: hatched_domain" height="160"></a><br><sub><code>sign</code> · hatched domain</sub></td><td align="center" width="33%"><a href="docs/gallery/README.md#sign-quadratic-product"><img src="docs/gallery/sign/quadratic_product.png" alt="sign: quadratic_product" height="160"></a><br><sub><code>sign</code> · quadratic product</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/README.md#sign-rational-function"><img src="docs/gallery/sign/rational_function.png" alt="sign: rational_function" height="160"></a><br><sub><code>sign</code> · rational function</sub></td><td align="center" width="33%"><a href="docs/gallery/README.md#table-grade-distribution"><img src="docs/gallery/table/grade_distribution.png" alt="table: grade_distribution" height="160"></a><br><sub><code>table</code> · grade distribution</sub></td><td align="center" width="33%"><a href="docs/gallery/README.md#table-material-properties"><img src="docs/gallery/table/material_properties.png" alt="table: material_properties" height="160"></a><br><sub><code>table</code> · material properties</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/README.md#table-values-of-a-function"><img src="docs/gallery/table/values_of_a_function.png" alt="table: values_of_a_function" height="160"></a><br><sub><code>table</code> · values of a function</sub></td><td align="center" width="33%"><a href="docs/gallery/README.md#variation-cubic-inflection"><img src="docs/gallery/variation/cubic_inflection.png" alt="variation: cubic_inflection" height="160"></a><br><sub><code>variation</code> · cubic inflection</sub></td><td align="center" width="33%"><a href="docs/gallery/README.md#variation-intermediate-value-theorem"><img src="docs/gallery/variation/intermediate_value_theorem.png" alt="variation: intermediate_value_theorem" height="160"></a><br><sub><code>variation</code> · intermediate value theorem</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/README.md#variation-logarithm"><img src="docs/gallery/variation/logarithm.png" alt="variation: logarithm" height="160"></a><br><sub><code>variation</code> · logarithm</sub></td><td align="center" width="33%"><a href="docs/gallery/README.md#variation-rational-asymptote"><img src="docs/gallery/variation/rational_asymptote.png" alt="variation: rational_asymptote" height="160"></a><br><sub><code>variation</code> · rational asymptote</sub></td><td align="center" width="33%"><a href="docs/gallery/README.md#variation-square-without-derivative"><img src="docs/gallery/variation/square_without_derivative.png" alt="variation: square_without_derivative" height="160"></a><br><sub><code>variation</code> · square without derivative</sub></td></tr>
</table>

## Quick start

```python
import rockcompass as rc

figure = rc.draw("variation", {
    "labels": {"x": 1, "f'(x)": 1, "f(x)": 2.5},
    "x_values": ["-\\infty", "1", "2", "3", "+\\infty"],
    "lines": [
        {"type": "sign", "contents": ["+", "-", "-", "+"], "separators": ["", "0", "d", "0", ""]},
        {"type": "variation", "points": [
            {"type": "start", "y": "-\\infty"},
            {"type": "max", "y": "1"},
            {"type": "discontinuity", "y_left": "-\\infty", "y_right": "+\\infty"},
            {"type": "min", "y": "5"},
            {"type": "end", "y": "+\\infty"},
        ]},
    ],
})

figure.save("variation.png")     # also .pdf, .svg, .tex, .tikz
print(figure.facts["extrema"])
# [{'type': 'local maximum', 'x': '1', 'value': '1'}, {'type': 'local minimum', 'x': '3', 'value': '5'}]
```

<p align="center"><img src="docs/gallery/variation/rational_asymptote.png" alt="Variation table with a vertical asymptote" width="520"></p>

The same figure from the command line:

```bash
rockcompass example variation rational_asymptote > spec.json
rockcompass draw variation spec.json -o variation.png --facts
```

## Installation

```bash
pip install rockcompass
```

> RockCompass is not on PyPI yet. Until the first release, install it from GitHub:
> `pip install git+https://github.com/PerfectWin7777/rockcompass.git@dev`

Python 3.9 or newer is required. The Python dependencies are `pydantic`, `pypdfium2`,
`numpy` and `pillow`.

### LaTeX

Rendering needs a LaTeX distribution with `pdflatex` (or `lualatex`). Producing the TikZ
source, validating a specification and computing facts work without it.

| System | Command |
| --- | --- |
| Debian, Ubuntu | `sudo apt install texlive-latex-extra texlive-pictures texlive-science texlive-plain-generic lmodern` |
| Fedora | `sudo dnf install texlive-scheme-medium texlive-tkz-tab texlive-circuitikz texlive-chemfig` |
| macOS | install [MacTeX](https://www.tug.org/mactex/) |
| Windows | install [MiKTeX](https://miktex.org/) (missing packages are installed on first use) or TeX Live |

Then check the installation:

```bash
rockcompass doctor
```

`doctor` lists the programs it found (`pdflatex`, `lualatex`, `dvisvgm`, `pdftocairo`,
`kpsewhich`) and every LaTeX package of the preamble that is missing.

### SVG export

SVG files are made from the compiled PDF by `dvisvgm` (shipped with TeX Live and MiKTeX)
or, if that fails, by `pdftocairo` (Poppler: `apt install poppler-utils`, `brew install poppler`).
Recent `dvisvgm` versions need `mutool` (MuPDF) or a Ghostscript older than 10.01 to read
PDF files; when neither is present RockCompass falls back to `pdftocairo` automatically.

### Choosing the LaTeX engine

The engine is picked in this order: the `engine=` argument (or `--engine` on the command
line), the `ROCKCOMPASS_LATEX` environment variable, then `pdflatex`, then `lualatex`.

```bash
export ROCKCOMPASS_LATEX=lualatex
```

## Python API

| Function | What it does |
| --- | --- |
| `rc.draw(tool, spec, engine=None)` | Validate `spec` and return a `Figure`. Nothing is compiled yet. |
| `rc.validate(tool, spec)` | Validate `spec` and return the Pydantic model, or raise `SpecError`. |
| `rc.guide(tool)` | The tool's guide in Markdown: fields, rules, facts and examples. |
| `rc.schema(tool)` | The JSON Schema of the tool's specification. |
| `rc.examples(tool)` | The example specifications shipped with the tool, as `{name: dict}`. |
| `rc.describe_tools()` | Name, aliases, domain and summary of every tool. |
| `rc.list_tools()` | Names of the registered tools. |
| `rc.get_tool(name)` | The tool object for a name or an alias. |
| `rc.register` | Class decorator that adds a tool to the registry. |
| `rc.__version__` | The installed version. |

`spec` may be a `dict`, a JSON string or an already validated model.

### The `Figure` object

| Member | What it is |
| --- | --- |
| `figure.tool` | Name of the tool that drew it. |
| `figure.spec` | The validated specification (a Pydantic model). |
| `figure.tikz` | The LaTeX body of the figure, ready to paste into your document. |
| `figure.facts` | Values computed from the specification (see each tool below). |
| `figure.latex()` | A complete standalone LaTeX document. |
| `figure.pdf()` | PDF bytes, cropped to the drawing. Compiled once, then cached. |
| `figure.png(dpi=300, padding=0, transparent=False)` | PNG bytes. The longest side is capped at 4000 pixels. |
| `figure.svg()` | SVG text. |
| `figure.save(path, dpi=300, **png_options)` | Write a file. The extension picks the format: `.png`, `.pdf`, `.svg`, `.tex` (full document) or `.tikz` (body only). Returns the path. |

In Jupyter a `Figure` displays itself as an image.

### Errors

All errors derive from `rockcompass.RockCompassError`.

| Exception | Raised when |
| --- | --- |
| `ToolNotFoundError` (also a `KeyError`) | The tool name or alias is unknown. The message lists the available tools. |
| `SpecError` (also a `ValueError`) | The specification is invalid. The message lists every problem with its location. |
| `LatexNotFoundError` (also a `FileNotFoundError`) | No LaTeX engine was found. |
| `CompileError` (also a `RuntimeError`) | LaTeX failed. `error.log` holds the relevant lines of the log and `error.source` the document. |

```python
try:
    rc.draw("sign", {"x_values": ["0", "1", "2"], "lines": [{"label": "x", "contents": ["+"], "separators": ["", ""]}]})
except rc.SpecError as error:
    print(error)
# Invalid specification for the 'sign' tool (1 problem(s)):
# - (root): row 0 ('x') has 2 separators; it needs one under each of the 3 x values; row 0 ('x') has 1 signs; it needs one per interval, so 2
```

### Safety limits

Compilation runs in a temporary folder with `-no-shell-escape`, `-halt-on-error` and a
60 second timeout, and at most a few compilations run at the same time. A page larger
than 1134 pt (40 cm) is refused before rasterisation, and PNG output is capped at
4000 pixels on its longest side. Free text in tables and labels is escaped, so characters
such as `%`, `&`, `#`, `_` and Unicode symbols like `≥` or `α` cannot break the document.

## Command line

```text
rockcompass list [--json]
rockcompass draw TOOL SPEC [-o/--output OUTPUT] [--dpi DPI] [--engine ENGINE] [--transparent] [--facts]
rockcompass validate TOOL SPEC
rockcompass tikz TOOL SPEC [--full]
rockcompass guide TOOL
rockcompass schema TOOL
rockcompass example TOOL [NAME]
rockcompass doctor
rockcompass --version
```

| Command | What it does |
| --- | --- |
| `list` | List the tools with their aliases and summaries; `--json` for machine-readable output. |
| `draw` | Render a specification. `-o`/`--output` picks the file and its format (default `TOOL.png`); `--dpi` sets the PNG resolution (default 300); `--transparent` removes the white background; `--engine` picks `pdflatex` or `lualatex`; `--facts` also prints the computed facts as JSON. |
| `validate` | Check a specification without rendering it. Exits with status 1 and lists the problems if it is invalid. |
| `tikz` | Print the LaTeX body of the figure; `--full` prints a complete standalone document. |
| `guide` | Print the guide of a tool. |
| `schema` | Print the JSON Schema of a tool's specification. |
| `example` | Without `NAME`, list the tool's examples; with it, print that example as JSON. |
| `doctor` | Check the LaTeX installation and list missing packages. |

`SPEC` is a JSON file, or `-` to read standard input:

```bash
rockcompass example sign rational_function | rockcompass draw sign - -o sign.svg
```

`python -m rockcompass` works the same way. Any RockCompass error is printed as
`error: ...` and the command exits with status 1.

## The tools

Each tool lives in its own folder under [`src/rockcompass/tools/`](src/rockcompass/tools) with
its specification model, its translator, its guide and its examples. Tool names are case
insensitive, `-` and `_` are interchangeable, and each tool also answers to an alias.

| Tool | Alias | Domain | Draws | Guide |
| --- | --- | --- | --- | --- |
| `variation` | `variation_table` | mathematics | Variation tables: derivative sign, arrows, extrema, asymptotes, forbidden values | [guide](src/rockcompass/tools/variation/guide.md) |
| `sign` | `sign_table` | mathematics | Sign tables: the sign of each factor and of the whole expression | [guide](src/rockcompass/tools/sign/guide.md) |
| `graph` | `graph_drawing` | mathematics | Graphs, directed or not, weighted or not | [guide](src/rockcompass/tools/graph/guide.md) |
| `circuit` | `electrical_circuit` | physics | Electrical circuits with CircuiTikZ | [guide](src/rockcompass/tools/circuit/guide.md) |
| `table` | `generic_table` | general | Tables of values and data tables | [guide](src/rockcompass/tools/table/guide.md) |

### `variation`: variation tables

<p align="center">
  <img src="docs/gallery/variation/logarithm.png" alt="Variation table of ln x - x" height="170">
  <img src="docs/gallery/variation/intermediate_value_theorem.png" alt="Variation table with an intermediate value" height="170">
</p>

- Rows: one optional derivative sign row and exactly one variation row. Point types:
  `start`, `end`, `min`, `max`, `discontinuity` (with `y_left` and `y_right`),
  `forbidden_start` and `forbidden_end` (a double bar at a bound of the domain).
- `labels` sets the label and height of every row; `intermediate_values` marks a value
  such as α on an arrow (intermediate value theorem).
- The derivative row is optional: without it, the arrows are deduced from the extrema and
  the values.
- **Checked:** one variation row and at most one sign row, one label per row, one point
  per x value, one sign per interval, a `max` where the sign goes from + to −
  and a `min` where it goes from − to +, intermediate values inside the x range.
- **Repaired automatically:** a separator list that is two items short (missing bounds)
  is padded; separators are rebuilt from the point types; `0` becomes `z`; a
  discontinuity always gets a double bar.
- **Facts:** `increasing_on`, `decreasing_on`, `extrema`, `vertical_asymptotes`, `limits`.

### `sign`: sign tables

<p align="center">
  <img src="docs/gallery/sign/rational_function.png" alt="Sign table of a quotient" height="150">
  <img src="docs/gallery/sign/hatched_domain.png" alt="Sign table with a hatched interval" height="150">
</p>

```json
{
  "studied_function": "f(x) = \\frac{x-1}{x+2}",
  "x_values": ["-\\infty", "-2", "1", "+\\infty"],
  "lines": [
    {"label": "x-1", "contents": ["-", "-", "+"], "separators": ["", "t", "z", ""]},
    {"label": "x+2", "contents": ["-", "+", "+"], "separators": ["", "z", "t", ""]},
    {"label": "\\frac{x-1}{x+2}", "height": 1.5, "contents": ["+", "-", "+"], "separators": ["", "d", "z", ""], "is_conclusion": true}
  ]
}
```

- Signs: `+`, `-`, and `h` for a hatched interval where the expression is not defined.
- Separators under each x value: `z` (or `0`) for a zero, `d` for a forbidden value
  (double bar), `t` for a plain dotted line, `""` for nothing.
- A row with `is_conclusion: true` is the sign of the whole expression.
- **Checked:** at least two x values, one sign per interval and one separator per x value
  in every row.
- **Automatic layout:** the width of the label column grows with the longest label.
- **Facts:** `expression`, `zeros`, `forbidden_values`, `positive_on`, `negative_on`.

### `circuit`: electrical circuits

<p align="center">
  <img src="docs/gallery/circuit/series_lamp.png" alt="Series circuit with a lamp" height="170">
  <img src="docs/gallery/circuit/rlc_oscilloscope.png" alt="RLC circuit with oscilloscope channels" height="170">
</p>

```json
{
  "config": {"scale": 1.0},
  "nodes": [
    {"id": "A", "coords": [0, 3]},
    {"id": "B", "coords": [4, 3]},
    {"id": "C", "coords": [4, 0]},
    {"id": "D", "coords": [0, 0]}
  ],
  "branches": [
    {"from_node": "D", "to_node": "A", "component": "battery", "label": "E", "value": "6\\,\\mathrm{V}"},
    {"from_node": "A", "to_node": "B", "component": "switch_closed", "label": "K"},
    {"from_node": "B", "to_node": "C", "component": "resistor", "label": "R", "value": "100\\,\\Omega"},
    {"from_node": "C", "to_node": "D", "component": "lamp", "label": "L"}
  ],
  "node_labels": [
    {"node_id": "A", "label": "A", "position": "above left"},
    {"node_id": "B", "label": "B", "position": "above right"}
  ]
}
```

- You place the nodes; each branch joins two nodes through one component:
  `resistor`, `variable_resistor`, `capacitor`, `inductor`, `lamp`, `motor`, `diode`, `led`,
  `fuse`, `battery`, `ac_generator`, `ammeter`, `voltmeter`, `switch_open`,
  `switch_closed`, `wire`.
- Each branch can carry a label, a value, a current arrow and a voltage arrow, in either
  direction. Voltages follow the receiver convention on receivers and the generator
  convention on sources.
- `special_markers` adds a ground or oscilloscope channels 1 and 2; `junction_dots` and
  `node_labels` mark and name nodes.
- **Checked:** every branch joins two existing, distinct nodes; node ids are unique;
  every problem is reported at once.
- **Facts:** `components` (count per type), `sources`, `independent_loops`,
  `connected_parts`, `open_switch`.

### `graph`: graphs

<p align="center">
  <img src="docs/gallery/graph/weighted_digraph.png" alt="Weighted directed graph" height="170">
  <img src="docs/gallery/graph/undirected_k4.png" alt="Complete graph K4 in the Shade style" height="170">
</p>

```json
{
  "style": "Normal",
  "nodes": [
    {"id": "A", "label": "A", "x": 0, "y": 0},
    {"id": "B", "label": "B", "x": 4, "y": 0},
    {"id": "C", "label": "C", "x": 2, "y": 3}
  ],
  "edges": [
    {"source": "A", "target": "B"},
    {"source": "B", "target": "C"},
    {"source": "C", "target": "A", "style_options": "bend right=20"}
  ]
}
```

- Three looks: `Normal`, `Art` and `Shade`. Edges may be directed or not, weighted or not,
  and take any TikZ option such as `bend left=20`.
- **Checked:** vertex ids are unique and every edge joins two existing vertices.
- **Facts:** `vertices`, `edges`, `directed`, `degree` (or `out_degree` and `in_degree`),
  `total_weight`.

### `table`: tables of values and data tables

<p align="center">
  <img src="docs/gallery/table/values_of_a_function.png" alt="Table of values" height="70">
  <img src="docs/gallery/table/material_properties.png" alt="Material properties table" height="110">
</p>

```json
{
  "style": "classic_grid",
  "rows": [
    {"type": "header", "cells": ["$x$", "$-2$", "$-1$", "$0$", "$1$", "$2$", "$3$"]},
    {"type": "data_row", "cells": ["$f(x) = x^2 - 2x$", "$8$", "$3$", "$0$", "$-1$", "$0$", "$3$"]}
  ]
}
```

- Two styles: `modern` (horizontal rules, as in scientific papers) and `classic_grid`
  (every cell framed, as in school exercises). Optional title and column alignments,
  header rows in bold (`bold_header`), footer rows separated by a rule.
- Cells starting with `$` are LaTeX math; any other cell is escaped plain text.
- **Checked:** every row has the same number of cells and one alignment per column.
- **Facts:** `columns`, `header_rows`, `data_rows`, `footer_rows`, and under
  `numeric_columns` the `sum`, `mean`, `min` and `max` of every numeric column.

## Writing your own tool

A tool is a Pydantic model for its specification and a class that turns it into LaTeX.
Register it and every function and command of RockCompass can use it.

```python
import rockcompass as rc
from rockcompass import BaseTool, Spec, register
from rockcompass.render import safe_text


class LabelSpec(Spec):
    text: str
    width: float = 3.0


@register
class LabelTool(BaseTool):
    name = "label"
    summary = "A framed text label."
    spec_model = LabelSpec

    def to_tikz(self, spec: LabelSpec) -> str:
        return (
            "\\begin{tikzpicture}\n"
            f"\\node[draw, rounded corners, text width={spec.width}cm, align=center] {{{safe_text(spec.text)}}};\n"
            "\\end{tikzpicture}"
        )

    def facts(self, spec: LabelSpec) -> dict:
        return {"characters": len(spec.text)}


rc.draw("label", {"text": "Hello, RockCompass!"}).save("label.png")
```

`Spec` forbids unknown fields, so a misspelled key is reported instead of being ignored.
A tool may also set `aliases` and `domain`, and ship a `guide.md` and an `examples/`
folder of JSON files next to its module; `guide()` and `examples()` read them from there.
The LaTeX preamble (TikZ, PGFPlots, tkz-tab, tkz-euclide, tkz-graph, CircuiTikZ, chemfig,
mhchem, tikz-3dplot) is in
[`render/preamble.py`](src/rockcompass/render/preamble.py).

## Roadmap

Not built yet:

- more tools: 2D geometry, function plots, charts, mechanics diagrams;
- `describe()`: a figure from a sentence in plain language, through a language model that
  fills a specification which RockCompass then validates;
- an MCP server so that assistants can call the tools directly;
- integration in [RockTranslate](https://github.com/PerfectWin7777/rocktranslate).

## Development

```bash
git clone https://github.com/PerfectWin7777/rockcompass.git
cd rockcompass
pip install -e ".[test]"
pytest                                # compile tests are skipped when LaTeX is missing
python scripts/build_gallery.py       # regenerate docs/gallery
```

Branches follow the same flow as RockTranslate:

| Branch | Role |
| --- | --- |
| `dev` | Day-to-day development. Every push runs the tests. |
| `second` | Staging. Builds the package exactly as a release would. |
| `main` | Releases. A new version on `main` creates the GitHub release and, once enabled, publishes to PyPI. |

PyPI publishing uses trusted publishing and only runs when the repository variable
`PUBLISH_TO_PYPI` is `true`. Pre-release versions (`.dev`, `a`, `b`, `rc`) never create a
GitHub release.

The logo, icon, favicons and social preview live in `docs/assets/`. They are plain SVG
generated by `scripts/brand/make_brand.py` (Inter Display, SIL Open Font License), with
PNG copies for places that do not show SVG.

## License

[MIT](LICENSE) © 2026 Tony Winter (PerfectWin)
