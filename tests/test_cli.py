"""Behaviour a command-line user relies on, checked the way they would use it."""

import json
import subprocess
import sys

import pytest

import rockcompass as rc
from rockcompass.cli import main
from rockcompass.tools._base import field_names

from .conftest import needs_latex

AND_GATE = {"variables": ["A", "B"], "outputs": {"S": "A.B"}}


def test_list_is_compact_and_long_adds_aliases(capsys):
    assert main(["list"]) == 0
    short = capsys.readouterr().out
    assert "grain_size" in short and "also:" not in short
    assert main(["list", "-l"]) == 0
    assert "also:" in capsys.readouterr().out


def test_list_json_parses(capsys):
    assert main(["list", "--json"]) == 0
    tools = json.loads(capsys.readouterr().out)
    assert {tool["name"] for tool in tools} == set(rc.list_tools())


def test_inline_json_spec(capsys):
    assert main(["validate", "truth_table", json.dumps(AND_GATE)]) == 0
    assert main(["tikz", "truth_table", json.dumps(AND_GATE)]) == 0
    assert "tikzpicture" in capsys.readouterr().out


def test_spec_from_stdin(monkeypatch, capsys):
    import io

    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps(AND_GATE)))
    assert main(["validate", "truth_table", "-"]) == 0


def test_missing_file_and_bad_json_are_clean_errors(tmp_path, capsys):
    assert main(["validate", "truth_table", str(tmp_path / "nope.json")]) == 1
    assert capsys.readouterr().err.startswith("error:")
    bad = tmp_path / "bad.json"
    bad.write_text("{not json")
    assert main(["validate", "truth_table", str(bad)]) == 1
    assert capsys.readouterr().err.startswith("error:")


def test_unknown_tool_suggests_the_closest(capsys):
    assert main(["validate", "grain_sise", "{}"]) == 1
    assert "Did you mean 'grain_size'?" in capsys.readouterr().err
    with pytest.raises(rc.ToolNotFoundError, match="Did you mean 'stereonet'"):
        rc.get_tool("stereonett")


def test_tool_name_without_underscores_is_accepted():
    assert rc.get_tool("grainsize").name == "grain_size"
    assert rc.get_tool("Truth-Table").name == "truth_table"


def test_unknown_field_suggests_the_closest():
    spec = dict(AND_GATE, variabels=["A"])
    with pytest.raises(rc.SpecError) as error:
        rc.validate("truth_table", spec)
    message = str(error.value)
    assert "variabels: unknown field; did you mean 'variables'?" in message
    assert "Value error, " not in message


def test_unknown_nested_field_suggests_from_nested_models():
    assert "minimal" in field_names(rc.get_tool("truth_table").spec_model)
    spec = dict(AND_GATE, show={"minimall": True})
    with pytest.raises(rc.SpecError, match="did you mean 'minimal'"):
        rc.validate("truth_table", spec)


def test_unsupported_extension_raises(tmp_path):
    figure = rc.draw("truth_table", AND_GATE)
    with pytest.raises(rc.OutputFormatError, match=r"\.webp"):
        figure.save(tmp_path / "out.gif")
    assert isinstance(rc.OutputFormatError("x"), ValueError)


def test_tikz_and_tex_outputs_need_no_latex(tmp_path):
    figure = rc.draw("truth_table", AND_GATE)
    assert "tikzpicture" in figure.save(tmp_path / "a.tikz").read_text()
    assert "\\documentclass" in figure.save(tmp_path / "a.tex").read_text()


@needs_latex
@pytest.mark.parametrize("suffix, mode", [(".jpg", "RGB"), (".webp", "RGB"), (".png", None)])
def test_bitmap_formats(tmp_path, suffix, mode):
    from PIL import Image

    path = rc.draw("truth_table", AND_GATE).save(tmp_path / ("out" + suffix), dpi=100)
    with Image.open(path) as image:
        assert image.width > 50
        if mode:
            assert image.mode == mode


@needs_latex
def test_draw_with_facts_keeps_stdout_clean(tmp_path, capsys):
    out = tmp_path / "s.svg"
    assert main(["draw", "truth_table", json.dumps(AND_GATE), "-o", str(out), "--facts"]) == 0
    captured = capsys.readouterr()
    json.loads(captured.out)
    assert "Saved" in captured.err and out.exists()


def test_broken_pipe_exits_quietly():
    """`rockcompass list -l | head -1` must not print a traceback."""
    reader = subprocess.Popen(
        [sys.executable, "-c", "pass"], stdin=subprocess.PIPE
    )
    reader.wait()  # the reader is gone before anything is written
    writer = subprocess.run(
        [sys.executable, "-m", "rockcompass", "list", "-l"] * 1,
        stdout=reader.stdin,
        stderr=subprocess.PIPE,
        text=True,
        env=_env(),
    )
    reader.stdin.close()
    assert "Traceback" not in writer.stderr
    assert writer.returncode == 0


def _env():
    import os
    from pathlib import Path

    env = dict(os.environ)
    src = str(Path(rc.__file__).resolve().parent.parent)
    env["PYTHONPATH"] = src + os.pathsep + env.get("PYTHONPATH", "")
    return env
