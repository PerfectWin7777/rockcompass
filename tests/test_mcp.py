"""The MCP server, driven by a real MCP client over stdio."""

import asyncio
import json
import os
import shutil
import sys
from pathlib import Path

import pytest

mcp = pytest.importorskip("mcp")
from mcp import ClientSession, StdioServerParameters  # noqa: E402
from mcp.client.stdio import stdio_client  # noqa: E402

import rockcompass as rc  # noqa: E402

SRC = str(Path(rc.__file__).resolve().parents[1])
CUBE = {"steps": [{"type": "cube", "id": "c", "side": 2}]}


def run(calls, tmp_path, **env):
    """Start the server, make the calls [(tool, arguments)], return the tool list and the results."""

    async def go():
        params = StdioServerParameters(
            command=sys.executable, args=["-m", "rockcompass", "mcp"],
            env={**os.environ, "PYTHONPATH": SRC, "ROCKCOMPASS_OUTPUT_DIR": str(tmp_path), **env},
        )
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                tools = [t.name for t in (await session.list_tools()).tools]
                results = [await session.call_tool(name, args) for name, args in calls]
                return tools, results

    return asyncio.run(go())


def texts(result):
    return [c.text for c in result.content if c.type == "text"]


def is_error(result):
    return bool(getattr(result, "is_error", getattr(result, "isError", False)))


def test_tools_guide_examples_and_validation(tmp_path):
    tools, (listing, guide, examples, valid, refused, latex) = run([
        ("list_figure_tools", {}),
        ("get_guide", {"tool": "geometry3d"}),
        ("get_examples", {"tool": "sign"}),
        ("validate_figure", {"tool": "geometry3d", "spec": CUBE}),
        ("validate_figure", {"tool": "geometry3d", "spec": {"steps": [{"type": "cube", "id": "c"}]}}),
        ("get_latex", {"tool": "geometry3d", "spec": json.dumps(CUBE)}),
    ], tmp_path)
    assert set(tools) == {"list_figure_tools", "get_guide", "get_examples", "get_schema", "validate_figure", "list_elements",
                          "get_latex", "draw_figure"}
    assert "geometry3d" in "".join(texts(listing))
    assert texts(guide)[0].startswith("# `geometry3d`")
    assert "quadratic_product" in "".join(texts(examples))
    assert '"volume": 8.0' in texts(valid)[0]
    assert is_error(refused) and "side" in texts(refused)[0] and "Fix these fields" in texts(refused)[0]
    assert texts(latex)[0].startswith("\\begin{tikzpicture}")


def test_unknown_tool_is_an_error(tmp_path):
    _, (result,) = run([("get_guide", {"tool": "nope"})], tmp_path)
    assert is_error(result) and "Available tools" in texts(result)[0]


@pytest.mark.skipif(not shutil.which("pdflatex"), reason="needs LaTeX")
def test_draw_returns_image_facts_and_file(tmp_path):
    _, (png, pdf, tikz) = run([
        ("draw_figure", {"tool": "geometry3d", "spec": CUBE, "file_name": "cube"}),
        ("draw_figure", {"tool": "sign", "spec": rc.examples("sign")["quadratic_product"], "file_format": "pdf"}),
        ("draw_figure", {"tool": "graph", "spec": rc.examples("graph")["directed_cycle"], "file_format": "tikz"}),
    ], tmp_path)
    assert [c.type for c in png.content] == ["image", "text", "text"]
    assert (tmp_path / "cube.png").exists()
    assert "Facts" in texts(png)[1]
    assert pdf.content[0].type == "image"
    assert list(tmp_path.glob("sign-*.pdf"))
    assert "\\begin{tikzpicture}" in texts(tikz)[1]


def test_draw_without_latex_returns_the_source(tmp_path):
    _, (result,) = run([("draw_figure", {"tool": "geometry3d", "spec": CUBE})], tmp_path,
                       ROCKCOMPASS_LATEX="no-such-latex-engine")
    text = texts(result)
    assert not is_error(result)
    assert "could not be rendered" in text[0] and "Typst" in text[0] and "\\documentclass" in text[1]
    assert not list(tmp_path.iterdir())


def test_typos_get_suggestions_and_listing_stays_lean(tmp_path):
    _, (listing, typo_tool, typo_field) = run([
        ("list_figure_tools", {}),
        ("get_guide", {"tool": "grain_sise"}),
        ("validate_figure", {"tool": "geometry3d", "spec": {"stepz": []}}),
    ], tmp_path)
    entries = json.loads(texts(listing)[0])["tools"]
    assert entries and all("aliases" not in entry for entry in entries)
    assert is_error(typo_tool) and "Did you mean 'grain_size'?" in texts(typo_tool)[0]
    assert is_error(typo_field) and "did you mean 'steps'?" in texts(typo_field)[0]


@pytest.mark.skipif(not shutil.which("pdflatex"), reason="needs LaTeX")
def test_draw_bitmap_formats_and_compact_names(tmp_path):
    _, (jpeg, webp, bad) = run([
        ("draw_figure", {"tool": "geometry3d", "spec": CUBE, "file_format": "jpeg", "file_name": "c", "dpi": 100}),
        ("draw_figure", {"tool": "geometry3d", "spec": CUBE, "file_format": "webp", "file_name": "c", "dpi": 100}),
        ("draw_figure", {"tool": "geometry3d", "spec": CUBE, "file_format": "gif"}),
    ], tmp_path)
    assert jpeg.content[0].type == "image" and (tmp_path / "c.jpg").exists()
    assert webp.content[0].type == "image" and (tmp_path / "c.webp").exists()
    assert is_error(bad) and "webp" in texts(bad)[0]
