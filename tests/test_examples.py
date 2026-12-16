"""Every example shipped with a tool validates, translates and compiles."""

import io

import pytest
from PIL import Image

import rockcompass as rc

from .conftest import needs_latex

CASES = [(tool, name) for tool in rc.list_tools() for name in rc.examples(tool)]


def test_every_tool_has_examples_and_a_guide():
    for tool in rc.list_tools():
        assert rc.examples(tool), f"{tool} has no example"
        assert rc.guide(tool).startswith(f"# `{tool}`"), f"{tool} has no guide"


@pytest.mark.parametrize("tool,name", CASES)
def test_example_translates(tool, name):
    figure = rc.draw(tool, rc.examples(tool)[name])
    assert figure.tikz.strip()
    assert isinstance(figure.facts, dict)
    assert "\\begin{document}" in figure.latex()


@needs_latex
@pytest.mark.parametrize("tool,name", CASES)
def test_example_compiles(tool, name):
    figure = rc.draw(tool, rc.examples(tool)[name])
    assert figure.pdf().startswith(b"%PDF")
    image = Image.open(io.BytesIO(figure.png(dpi=100)))
    assert image.width > 20 and image.height > 20
