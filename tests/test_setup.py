"""`rockcompass setup` and `doctor`: finding LaTeX, planning and installing it."""

import hashlib
import io
import stat
import sys
import tarfile
import types
import zipfile

import pytest

import rockcompass as rc
from rockcompass import texsetup
from rockcompass.cli import main
from rockcompass.render import latex

posix_only = pytest.mark.skipif(sys.platform == "win32", reason="stand-in programs are shell scripts")


def _program(folder, name, body='printf "%%PDF-1.4 fake" > figure.pdf\n'):
    path = folder / name
    path.write_text("#!/bin/sh\n" + body)
    path.chmod(path.stat().st_mode | stat.S_IEXEC)
    return path


def _report(**fields):
    return texsetup.Report(**fields)


# ------------------------------------------------------------------ plan


def test_complete_tex_needs_nothing():
    report = _report(pdflatex="/bin/pdflatex", distribution="TeX Live", missing_files=[])
    step = texsetup.plan(report)
    assert step.kind == "nothing" and "TeX Live" in step.text


def test_miktex_with_missing_files_lets_miktex_install_them():
    report = _report(pdflatex="pdflatex.exe", distribution="MiKTeX", missing_files=["chemfig.sty"])
    step = texsetup.plan(report)
    assert step.kind == "miktex" and step.files == ["chemfig.sty"]


def test_tex_live_with_missing_files_uses_tlmgr(monkeypatch):
    monkeypatch.setattr(texsetup, "_tlmgr_usable", lambda tlmgr: True)
    report = _report(pdflatex="/bin/pdflatex", distribution="TeX Live", tlmgr="/bin/tlmgr",
                     missing_files=["circuitikz.sty"])
    assert texsetup.plan(report).kind == "tlmgr"


def test_system_tex_live_without_tlmgr_prefers_tectonic(monkeypatch):
    monkeypatch.setattr(texsetup, "_platform_key", lambda: ("linux", "x86_64"))
    report = _report(pdflatex="/usr/bin/pdflatex", distribution="TeX Live",
                     missing_files=["tkz-tab.sty"])
    assert texsetup.plan(report).kind == "tectonic"


def test_with_tex_gives_the_package_manager_command(monkeypatch):
    monkeypatch.setattr(texsetup, "_system_package_manager", lambda: "apt")
    report = _report(pdflatex="/usr/bin/pdflatex", distribution="TeX Live",
                     missing_files=["tkz-tab.sty"])
    step = texsetup.plan(report, prefer="tex")
    assert step.kind == "manual"
    assert "tkz-tab.sty" in step.text and "sudo apt install" in step.text


def test_no_latex_at_all_installs_tectonic(monkeypatch):
    monkeypatch.setattr(texsetup, "_platform_key", lambda: ("windows", "x86_64"))
    step = texsetup.plan(_report())
    assert step.kind == "tectonic" and "x86_64-pc-windows-msvc.zip" in step.text


def test_unsupported_system_gets_a_manual_step(monkeypatch):
    monkeypatch.setattr(texsetup, "_platform_key", lambda: ("linux", "riscv64"))
    step = texsetup.plan(_report())
    assert step.kind == "manual" and "TeX Live" in step.text


def test_bundled_tectonic_needs_nothing():
    step = texsetup.plan(_report(bundled_tectonic="/site/rockcompass_tex/bin/tectonic"))
    assert step.kind == "nothing" and "rockcompass-tex" in step.text


def test_with_tectonic_installs_it_even_next_to_tex(monkeypatch):
    monkeypatch.setattr(texsetup, "_platform_key", lambda: ("darwin", "aarch64"))
    report = _report(pdflatex="/bin/pdflatex", distribution="TeX Live", missing_files=[])
    step = texsetup.plan(report, prefer="tectonic")
    assert step.kind == "tectonic" and "aarch64-apple-darwin" in step.text


def test_with_tex_and_no_tex_explains():
    step = texsetup.plan(_report(), prefer="tex")
    assert step.kind == "manual" and "MiKTeX" in step.text


def test_unknown_preference_is_refused():
    with pytest.raises(rc.RockCompassError):
        texsetup.plan(_report(), prefer="typst")


def test_every_known_system_has_an_asset_and_a_checksum():
    assert set(texsetup.TECTONIC_ASSETS) >= {
        ("linux", "x86_64"), ("linux", "aarch64"), ("darwin", "x86_64"),
        ("darwin", "aarch64"), ("windows", "x86_64"),
    }
    for asset, digest in texsetup.TECTONIC_ASSETS.values():
        assert texsetup.TECTONIC_VERSION in asset
        assert len(digest) == 64 and int(digest, 16) >= 0


# ------------------------------------------------------------------ install


def _archive(kind):
    program = b"#!/bin/sh\necho tectonic\n"
    buffer = io.BytesIO()
    if kind == "zip":
        with zipfile.ZipFile(buffer, "w") as archive:
            archive.writestr("tectonic.exe", program)
    else:
        with tarfile.open(fileobj=buffer, mode="w:gz") as archive:
            info = tarfile.TarInfo("tectonic")
            info.size = len(program)
            archive.addfile(info, io.BytesIO(program))
    return buffer.getvalue(), program


class _Response(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


@pytest.mark.parametrize("kind", ["tar.gz", "zip"])
def test_install_tectonic_checks_the_checksum(kind, monkeypatch, tmp_path):
    payload, program = _archive(kind)
    asset = f"tectonic-{texsetup.TECTONIC_VERSION}-test.{kind}"
    monkeypatch.setattr(texsetup, "_platform_key", lambda: ("test", "cpu"))
    monkeypatch.setattr(texsetup, "TECTONIC_ASSETS",
                        {("test", "cpu"): (asset, hashlib.sha256(payload).hexdigest())})
    monkeypatch.setenv("ROCKCOMPASS_HOME", str(tmp_path))
    urls = []

    def opener(url, timeout):
        urls.append(url)
        return _Response(payload)

    target = texsetup.install_tectonic(echo=lambda line: None, opener=opener)
    assert target.read_bytes() == program
    assert target.parent == tmp_path / "tectonic"
    assert urls == [f"https://github.com/tectonic-typesetting/tectonic/releases/download/"
                    f"tectonic%40{texsetup.TECTONIC_VERSION}/{asset}"]
    if sys.platform != "win32":
        assert target.stat().st_mode & stat.S_IXUSR
    assert texsetup.installed_tectonic() == target


def test_install_tectonic_refuses_a_wrong_checksum(monkeypatch, tmp_path):
    payload, _ = _archive("tar.gz")
    monkeypatch.setattr(texsetup, "_platform_key", lambda: ("test", "cpu"))
    monkeypatch.setattr(texsetup, "TECTONIC_ASSETS", {("test", "cpu"): ("t.tar.gz", "0" * 64)})
    monkeypatch.setenv("ROCKCOMPASS_HOME", str(tmp_path))
    with pytest.raises(rc.RockCompassError, match="checksum"):
        texsetup.install_tectonic(echo=lambda line: None, opener=lambda url, timeout: _Response(payload))
    assert not (tmp_path / "tectonic").exists()


def test_install_tectonic_reports_a_network_failure(monkeypatch, tmp_path):
    monkeypatch.setattr(texsetup, "_platform_key", lambda: ("linux", "x86_64"))
    monkeypatch.setenv("ROCKCOMPASS_HOME", str(tmp_path))

    def offline(url, timeout):
        raise OSError("no network")

    with pytest.raises(rc.RockCompassError, match="Could not download"):
        texsetup.install_tectonic(echo=lambda line: None, opener=offline)


def test_data_dir_follows_rockcompass_home(monkeypatch, tmp_path):
    monkeypatch.setenv("ROCKCOMPASS_HOME", str(tmp_path / "rc"))
    assert texsetup.data_dir() == tmp_path / "rc"


# ------------------------------------------------------------------ engines


def _fake_bundle(monkeypatch, tmp_path):
    folder = tmp_path / "bundle"
    folder.mkdir()
    program = _program(folder, "tectonic")
    module = types.ModuleType("rockcompass_tex")
    module.tectonic_path = lambda: str(program)
    module.cache_path = lambda: str(folder / "cache")
    monkeypatch.setitem(sys.modules, "rockcompass_tex", module)
    return program, folder / "cache"


@posix_only
def test_bundled_tectonic_comes_before_one_on_the_path(monkeypatch, tmp_path):
    program, _ = _fake_bundle(monkeypatch, tmp_path)
    path_dir = tmp_path / "path"
    path_dir.mkdir()
    _program(path_dir, "tectonic")
    monkeypatch.setenv("PATH", str(path_dir))
    monkeypatch.delenv("ROCKCOMPASS_LATEX", raising=False)
    assert latex.find_engine() == str(program)
    assert latex.find_engine("tectonic") == str(program)


@posix_only
def test_complete_tex_comes_before_bundled_tectonic(monkeypatch, tmp_path):
    _fake_bundle(monkeypatch, tmp_path)
    path_dir = tmp_path / "path"
    path_dir.mkdir()
    pdflatex = _program(path_dir, "pdflatex")
    monkeypatch.setenv("PATH", str(path_dir))
    monkeypatch.delenv("ROCKCOMPASS_LATEX", raising=False)
    monkeypatch.setattr(texsetup, "missing_latex_files", lambda kpsewhich=None: [])
    assert latex.find_engine() == str(pdflatex)


@posix_only
def test_incomplete_tex_gives_way_to_bundled_tectonic(monkeypatch, tmp_path):
    program, _ = _fake_bundle(monkeypatch, tmp_path)
    path_dir = tmp_path / "path"
    path_dir.mkdir()
    _program(path_dir, "pdflatex")
    monkeypatch.setenv("PATH", str(path_dir))
    monkeypatch.delenv("ROCKCOMPASS_LATEX", raising=False)
    monkeypatch.setattr(texsetup, "missing_latex_files", lambda kpsewhich=None: ["chemfig.sty"])
    assert latex.find_engine() == str(program)


@posix_only
def test_bundled_tectonic_runs_with_its_own_cache(monkeypatch, tmp_path):
    program, cache = _fake_bundle(monkeypatch, tmp_path)
    environment = texsetup.tectonic_environment(str(program))
    assert environment["TECTONIC_CACHE_DIR"] == str(cache)
    assert texsetup.tectonic_environment("/usr/bin/tectonic") is None


def _bundle_with(monkeypatch, tmp_path, body):
    folder = tmp_path / "bundle"
    folder.mkdir()
    program = _program(folder, "tectonic", body)
    module = types.ModuleType("rockcompass_tex")
    module.tectonic_path = lambda: str(program)
    module.cache_path = lambda: str(folder / "cache")
    monkeypatch.setitem(sys.modules, "rockcompass_tex", module)
    monkeypatch.setenv("PATH", str(tmp_path / "empty"))
    monkeypatch.delenv("ROCKCOMPASS_LATEX", raising=False)
    return folder


@posix_only
def test_bundled_tectonic_works_offline_first(monkeypatch, tmp_path):
    folder = _bundle_with(
        monkeypatch, tmp_path,
        f'echo "$@" >> {tmp_path}/calls\nprintf "%%PDF-1.4 fake" > figure.pdf\n',
    )
    assert latex.compile_pdf("x").startswith(b"%PDF")
    calls = (tmp_path / "calls").read_text().splitlines()
    assert len(calls) == 1 and "--only-cached" in calls[0]
    assert folder.exists()


@posix_only
def test_bundled_tectonic_goes_online_for_a_file_it_lacks(monkeypatch, tmp_path):
    _bundle_with(
        monkeypatch, tmp_path,
        f'echo "$@" >> {tmp_path}/calls\n'
        'case "$*" in *--only-cached*) exit 1;; esac\n'
        'printf "%%PDF-1.4 fake" > figure.pdf\n',
    )
    assert latex.compile_pdf("x").startswith(b"%PDF")
    calls = (tmp_path / "calls").read_text().splitlines()
    assert len(calls) == 2
    assert "--only-cached" in calls[0] and "--only-cached" not in calls[1]


@posix_only
def test_tectonic_on_the_path_is_run_as_it_is(monkeypatch, tmp_path):
    path_dir = tmp_path / "path"
    path_dir.mkdir()
    _program(path_dir, "tectonic", f'echo "$@" >> {tmp_path}/calls\nprintf "%%PDF-1.4 fake" > figure.pdf\n')
    monkeypatch.setenv("PATH", str(path_dir))
    monkeypatch.delenv("ROCKCOMPASS_LATEX", raising=False)
    monkeypatch.setitem(sys.modules, "rockcompass_tex", None)
    latex.compile_pdf("x", engine="tectonic")
    assert "--only-cached" not in (tmp_path / "calls").read_text()


@posix_only
def test_installed_tectonic_runs_with_its_own_cache(monkeypatch, tmp_path):
    monkeypatch.setenv("ROCKCOMPASS_HOME", str(tmp_path))
    (tmp_path / "tectonic").mkdir()
    program = _program(tmp_path / "tectonic", "tectonic")
    assert texsetup.installed_tectonic() == program
    environment = texsetup.tectonic_environment(str(program))
    assert environment["TECTONIC_CACHE_DIR"] == str(tmp_path / "tectonic-cache")


def test_a_missing_requested_engine_says_how_to_install(monkeypatch, tmp_path):
    monkeypatch.setenv("PATH", str(tmp_path))
    with pytest.raises(rc.LatexNotFoundError, match="rockcompass setup --install"):
        latex.find_engine("tectonic")


# ------------------------------------------------------------------ CLI


def test_setup_without_install_only_says_what_it_would_do(monkeypatch, capsys, tmp_path):
    monkeypatch.setenv("PATH", str(tmp_path))
    monkeypatch.setattr(texsetup, "_platform_key", lambda: ("linux", "x86_64"))
    called = []
    monkeypatch.setattr(texsetup, "install", lambda step, echo=print: called.append(step))
    assert main(["setup"]) == 1
    out = capsys.readouterr().out
    assert "would do" in out and "Download Tectonic" in out
    assert called == []


def test_setup_install_runs_the_plan(monkeypatch, capsys, tmp_path):
    monkeypatch.setenv("PATH", str(tmp_path))
    monkeypatch.setattr(texsetup, "_platform_key", lambda: ("linux", "x86_64"))
    called = []

    def fake_install(step, echo=print):
        called.append(step.kind)
        echo("installed")
        return True

    monkeypatch.setattr(texsetup, "install", fake_install)
    assert main(["setup", "--install"]) == 0
    assert called == ["tectonic"]
    assert "installed" in capsys.readouterr().out


def test_setup_install_failure_returns_1(monkeypatch, tmp_path):
    monkeypatch.setenv("PATH", str(tmp_path))
    monkeypatch.setattr(texsetup, "install", lambda step, echo=print: False)
    assert main(["setup", "--install"]) == 1


def test_setup_with_an_unknown_choice_is_an_error(capsys):
    with pytest.raises(SystemExit):
        main(["setup", "--with", "typst"])


def test_doctor_lists_every_section(capsys):
    main(["doctor"])
    out = capsys.readouterr().out
    for word in ("LaTeX", "pdflatex", "tectonic", "Output formats", "SVG", "MCP server"):
        assert word in out


@posix_only
def test_doctor_with_bundled_tectonic_and_nothing_else(monkeypatch, tmp_path, capsys):
    _fake_bundle(monkeypatch, tmp_path)
    monkeypatch.setenv("PATH", str(tmp_path / "empty"))
    assert main(["doctor"]) == 0
    out = capsys.readouterr().out
    assert "shipped by rockcompass-tex" in out and "rockcompass-tex" in out
