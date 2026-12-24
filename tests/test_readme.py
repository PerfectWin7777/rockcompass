"""The README's code works as written: every JSON block is valid for its tool and the Python runs."""

import contextlib
import io
import json
import re
from pathlib import Path

import pytest

import rockcompass as rc
from .conftest import HAS_LATEX
from rockcompass.render import typst as typst_engine

README = (Path(__file__).resolve().parent.parent / "README.md").read_text(encoding="utf-8")
GALLERY = Path(__file__).resolve().parent.parent / "docs" / "gallery"
# A JSON block belongs to the tool of the section it is in, or to the tool named by a
# "<!-- tool: name -->" marker before it (used in the worked examples)
SECTIONS = sorted(
    [(m.start(), m.group(1)) for m in re.finditer(r"^### `(\w+)`", README, re.M)]
    + [(m.start(), m.group(1)) for m in re.finditer(r"^<!-- tool(?:-of)?: (\w+) -->$", README, re.M)]
)


def _json_blocks():
    for m in re.finditer(r"```json\n(.*?)```", README, re.S):
        data = json.loads(m.group(1))
        if "mcpServers" in data:
            continue
        before = [name for start, name in SECTIONS if start < m.start()]
        line = README[:m.start()].count("\n") + 1
        yield pytest.param(before[-1] if before else None, data, id=f"line{line}")


@pytest.mark.parametrize("tool, data", list(_json_blocks()))
def test_json_blocks_are_valid(tool, data):
    assert tool is not None, "a JSON block of the README sits before the first tool section"
    figure = rc.draw(tool, data)
    assert figure.tikz.strip()


@pytest.mark.parametrize("code", re.findall(r"```python\n(.*?)```", README, re.S))
def test_python_blocks_run(code, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    if "print_width" in code and not HAS_LATEX:
        # fitting a print width measures the compiled figure: Typst does it without LaTeX
        if not typst_engine.available():
            pytest.skip("a print width needs LaTeX or Typst to measure the figure")
        monkeypatch.setenv("ROCKCOMPASS_ENGINE", "typst")
    # no LaTeX needed: saving writes the LaTeX source instead of compiling it
    monkeypatch.setattr(rc.Figure, "save", lambda self, path, **kw: Path(path).with_suffix(".tikz").write_text(self.tikz))
    monkeypatch.setattr(rc.Figure, "svg", lambda self, converter="auto": "<svg/>")
    namespace = {"rc": rc}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(code, namespace)
    from rockcompass.registry import _TOOLS

    _TOOLS.pop("label", None)  # the README's custom-tool example registers a tool


def _plain(spec):
    return {k: v for k, v in spec.items() if k != "style"}


@pytest.mark.parametrize("tool", re.findall(r"^<!-- tool: (\w+) -->$", README, re.M))
def test_a_worked_example_is_a_shipped_one_in_colour(tool):
    """Its JSON is an example of the tool with a style, and its figure is the one drawn from that JSON."""
    start = README.index(f"<!-- tool: {tool} -->")
    spec = json.loads(re.search(r"```json\n(.*?)```", README[start:], re.S).group(1))
    assert _plain(spec) in [_plain(s) for s in rc.examples(tool).values()], f"the worked example of {tool} is not one of its examples"
    assert len(spec["style"]) >= 3
    image = re.search(r'<img src="([^"]+)"', README[start:]).group(1)
    assert image == f"docs/assets/readme/{tool}.png"                       # scripts/build_readme_figures.py draws it
    assert (GALLERY.parent / "assets" / "readme" / f"{tool}.png").exists()


def test_the_latex_of_a_worked_example_is_its_own():
    for tool in re.findall(r"^<!-- tool: (\w+) -->$", README, re.M):
        start = README.index(f"<!-- tool: {tool} -->")
        section = README[start:README.index("**The figure**", start)]
        latex = re.search(r"```latex\n(.*?)```", section, re.S)
        if latex:
            spec = json.loads(re.search(r"```json\n(.*?)```", section, re.S).group(1))
            drawn = [line.strip() for line in rc.draw(tool, spec, engine="latex").tikz.splitlines()]
            for line in latex.group(1).splitlines():
                assert line.startswith("%") or line.strip() in drawn, (tool, line)


def test_the_figures_of_the_home_page_are_in_colour():
    """No plain example before the sections of the tools: the preview, the quick start and the comparison use styled ones."""
    head = README[:README.index("## The tools")]
    examples = re.findall(r'<img src="docs/gallery/(\w+)/(\w+)\.png"', head)
    assert len(examples) >= 36
    for tool, name in examples:
        assert rc.examples(tool)[name].get("style"), (tool, name)


def test_readme_anchors_exist():
    headings = re.findall(r"^#{2,3} (.+)$", README, re.M)
    anchors = {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in headings}
    for target in re.findall(r"\]\(#([\w\-]+)\)|href=\"#([\w\-]+)\"", README):
        name = target[0] or target[1]
        assert name in anchors, f"the README links to #{name}, which no heading makes"


def test_readme_lists_every_tool():
    for name in rc.list_tools():
        assert f"| `{name}` |" in README, f"the tools table of the README has no row for {name}"
        assert f"### `{name}`" in README, f"the README has no section for {name}"


#: The tools whose section shows the complete example: every main field, the style, and the figure it draws.
COMPLETE = [t for t in rc.list_tools() if "complete" in rc.examples(t)]


def _section(tool):
    return re.search(rf"^### `{tool}`.*?(?=^#{{2,3}} )", README, re.M | re.S).group(0)


@pytest.mark.parametrize("tool", COMPLETE)
def test_a_section_shows_the_figure_of_its_json(tool):
    """The JSON of a section is the complete example, and its first image is the one drawn from it."""
    section = _section(tool)
    assert json.loads(re.search(r"```json\n(.*?)```", section, re.S).group(1)) == rc.examples(tool)["complete"]
    # folded under the figure, with the blank lines GitHub needs to colour the block
    assert "<details>\n<summary>Full JSON</summary>\n\n```json\n" in section and "```\n\n</details>\n" in section
    assert re.search(r'<img src="([^"]+)"', section).group(1) == f"docs/gallery/{tool}/complete.png"
    assert (GALLERY / tool / "complete.png").exists()


@pytest.mark.parametrize("tool", COMPLETE)
def test_a_section_says_what_is_required(tool):
    assert "**Required:**" in _section(tool)


@pytest.mark.parametrize("tool", COMPLETE)
def test_a_complete_example_sets_the_look(tool):
    spec = rc.examples(tool)["complete"]
    assert len(spec["style"]) >= 5
    figure = rc.draw(tool, spec, engine="latex")
    assert figure.tikz != rc.draw(tool, {k: v for k, v in spec.items() if k != "style"}, engine="latex").tikz


def _bullet(section, title):
    m = re.search(rf"^- \*\*{title}[^*]*:\*\*(.*?)(?=^- |^\S|\Z)", section, re.M | re.S)
    return re.sub(r"\s*\n\s*", " ", m.group(1)) if m else ""


@pytest.mark.parametrize("tool", COMPLETE)
def test_the_names_of_a_section_exist(tool):
    """Every name that a section lists, or tells to hide, is one of the elements of the figures of its tool."""
    section, examples = _section(tool), rc.examples(tool)
    names = re.findall(r"`([^`\s\"]+)`", (_bullet(section, "Names") or _bullet(section, "Names in this scene")).split("... `rockcompass")[0])
    hidden = re.findall(r'"([^"]+)": false', _bullet(section, "Show or hide"))
    assert names
    fields = {"text", "values", "all"} | set(rc.get_tool(tool).spec_model.model_fields)
    left = {n for n in names + hidden if n not in fields}
    for spec in [examples["complete"], *examples.values()]:         # the complete figure first, then the other scenes
        for name in sorted(left):
            try:                                                    # a name that the figure does not have is refused
                rc.draw(tool, {**spec, "style": {**(spec.get("style") or {}), name: False}}, engine="latex")
            except rc.RockCompassError:
                continue
            left.discard(name)
        if not left:
            break
    assert left == set()
