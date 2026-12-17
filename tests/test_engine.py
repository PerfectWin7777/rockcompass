"""Engine selection, including Tectonic, checked with a stand-in program."""

import os
import stat
import sys

import pytest

import rockcompass as rc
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
    assert "tectonic" in out and "download the LaTeX packages" in out


def test_doctor_without_any_engine(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("PATH", str(tmp_path))
    assert main(["doctor"]) == 1
    assert "No LaTeX engine" in capsys.readouterr().out
