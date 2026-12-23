"""Engine selection, including Tectonic, checked with a stand-in program."""

import stat
import sys

import pytest

import rockcompass as rc
from rockcompass import api
from rockcompass.cli import main
from rockcompass.render import latex

posix_only = pytest.mark.skipif(sys.platform == "win32", reason="stand-in program is a shell script")


def _fake_engine(folder, name, write_pdf=True):
    """A program that records its arguments and, if asked, writes a tiny PDF."""
    script = folder / name
    record = folder / "args.txt"
    body = f'printf "%s\\n" "$@" > "{record}"\n'
    if write_pdf:
        body += 'printf "%%PDF-1.4 fake" > figure.pdf\n'
    else:
        body += 'echo "error: figure.tex:3: Undefined control sequence" >&2\nexit 1\n'
    script.write_text("#!/bin/sh\n" + body)
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    return script, record


def test_is_tectonic():
    assert latex.is_tectonic("/usr/bin/tectonic")
    assert latex.is_tectonic("C:\\tools\\Tectonic.exe")
    assert not latex.is_tectonic("/usr/bin/pdflatex")


@posix_only
def test_tectonic_gets_its_own_options_and_a_long_timeout(tmp_path, monkeypatch):
    engine, record = _fake_engine(tmp_path, "tectonic")
    seen = {}
    real_run = latex.subprocess.run

    def spy(command, **kwargs):
        seen["timeout"] = kwargs.get("timeout")
        return real_run(command, **kwargs)

    monkeypatch.setattr(latex.subprocess, "run", spy)
    pdf = latex.compile_pdf("\\begin{tikzpicture}\\end{tikzpicture}", engine=str(engine))
    assert pdf.startswith(b"%PDF")
    args = record.read_text().split()
    assert "--untrusted" in args and "-interaction=nonstopmode" not in args
    assert seen["timeout"] >= latex.TECTONIC_MIN_TIMEOUT


@posix_only
def test_tectonic_errors_come_from_its_output(tmp_path):
    engine, _ = _fake_engine(tmp_path, "tectonic", write_pdf=False)
    with pytest.raises(rc.CompileError) as error:
        latex.compile_pdf("x", engine=str(engine))
    assert "Undefined control sequence" in error.value.log


@posix_only
def test_tectonic_is_found_when_it_is_the_only_engine(tmp_path, monkeypatch):
    _fake_engine(tmp_path, "tectonic")
    monkeypatch.setenv("PATH", str(tmp_path))
    monkeypatch.delenv("ROCKCOMPASS_LATEX", raising=False)
    assert latex.find_engine() == str(tmp_path / "tectonic")


@posix_only
def test_doctor_accepts_tectonic_alone(tmp_path, monkeypatch, capsys):
    _fake_engine(tmp_path, "tectonic")
    monkeypatch.setenv("PATH", str(tmp_path))
    assert main(["doctor"]) == 0
    out = capsys.readouterr().out
    assert "tectonic" in out and "downloads the LaTeX packages" in out


def _no_latex(tmp_path, monkeypatch, typst=True):
    """No LaTeX engine anywhere; Typst installed or not."""
    from rockcompass import texsetup
    from rockcompass.render import typst as typst_engine

    monkeypatch.setenv("PATH", str(tmp_path))
    monkeypatch.delenv("ROCKCOMPASS_LATEX", raising=False)
    monkeypatch.delenv("ROCKCOMPASS_ENGINE", raising=False)
    monkeypatch.setattr(texsetup, "bundled_tectonic", lambda: None)
    monkeypatch.setattr(texsetup, "installed_tectonic", lambda: None)
    latex._default_engine.cache_clear()
    if not typst:
        monkeypatch.setattr(typst_engine, "available", lambda: False)


def test_doctor_without_any_engine(tmp_path, monkeypatch, capsys):
    _no_latex(tmp_path, monkeypatch, typst=False)
    assert main(["doctor"]) == 1
    out = capsys.readouterr().out
    assert "No LaTeX engine and no Typst" in out
    assert "pip install rockcompass" in out and 'pip install "rockcompass-core[typst]"' in out


def test_error_without_any_engine_names_both_installs(tmp_path, monkeypatch):
    _no_latex(tmp_path, monkeypatch, typst=False)
    with pytest.raises(rc.LatexNotFoundError) as error:
        rc.draw("sign", rc.examples("sign")["quadratic_product"]).pdf()
    assert "pip install rockcompass" in str(error.value) and "rockcompass-core[typst]" in str(error.value)


typst_needed = pytest.mark.skipif(not __import__("rockcompass.render.typst", fromlist=["x"]).available(),
                                  reason="needs the typst package")


@typst_needed
def test_typst_is_the_default_without_latex(tmp_path, monkeypatch, capsys):
    _no_latex(tmp_path, monkeypatch)
    assert api.resolve_engine() == "typst"
    figure = rc.draw("sign", rc.examples("sign")["quadratic_product"])
    assert figure.uses_typst and figure.png().startswith(b"\x89PNG")
    assert api.resolve_engine("latex") is None  # an explicit choice still wins
    assert main(["doctor"]) == 0
    out = capsys.readouterr().out
    assert "figures are drawn with Typst" in out and "typst, as no LaTeX engine is installed" in out
    assert "PDF PNG JPG WebP  yes, with Typst" in out


@typst_needed
def test_cli_draws_with_typst_without_latex(tmp_path, monkeypatch):
    import json

    _no_latex(tmp_path, monkeypatch)
    spec = tmp_path / "spec.json"
    spec.write_text(json.dumps(rc.examples("sign")["quadratic_product"]))
    out = tmp_path / "sign.png"
    assert main(["draw", "sign", str(spec), "-o", str(out)]) == 0
    assert out.read_bytes().startswith(b"\x89PNG")


@typst_needed
def test_chemfig_without_latex_says_latex_is_needed(tmp_path, monkeypatch):
    _no_latex(tmp_path, monkeypatch)
    with pytest.warns(rc.RockCompassWarning):
        figure = rc.draw("chemistry", rc.examples("chemistry")["chemfig_passthrough"])
    assert not figure.uses_typst
    with pytest.raises(rc.LatexNotFoundError) as error:
        figure.png()
    message = str(error.value)
    assert "can only be drawn with LaTeX" in message and "chemfig" in message
    assert "pip install rockcompass" in message


def test_latex_set_by_variable_is_not_replaced_by_typst(monkeypatch):
    monkeypatch.delenv("ROCKCOMPASS_ENGINE", raising=False)
    monkeypatch.setenv("ROCKCOMPASS_LATEX", "no-such-latex-engine")
    assert api.resolve_engine() is None


def test_typst_versions_rockcompass_is_tested_with():
    import re
    from pathlib import Path

    from rockcompass.render import typst as typst_engine

    assert typst_engine.tested_version("0.15.2") and not typst_engine.tested_version("0.14.9")
    assert not typst_engine.tested_version("0.16.0")
    # the doctor's range is the one the typst extra asks for
    pyproject = (Path(__file__).resolve().parent.parent / "pyproject.toml").read_text(encoding="utf-8")
    assert re.search(r'"typst>=0\.15\.2,<0\.16"', pyproject)
