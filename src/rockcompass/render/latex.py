"""Compile a LaTeX document to PDF.

The compilation runs in a private temporary directory, with a timeout and a
process-wide limit on how many compilations run at the same time, so that a
server can call it from many threads without being overloaded.
"""

import multiprocessing
import os
import re
import shutil
import subprocess
import tempfile
import threading
from pathlib import Path
from functools import lru_cache
from typing import Optional, Sequence

from .. import texsetup
from ..errors import CompileError, LatexNotFoundError
from .preamble import build_document

#: Engines tried in this order when none is requested.
DEFAULT_ENGINES = ("pdflatex", "lualatex", "tectonic")

#: Seconds before a compilation is stopped.
DEFAULT_TIMEOUT = 60

#: Tectonic downloads the LaTeX packages it needs the first time it uses them,
#: so its first compilation can take minutes on a slow connection.
TECTONIC_MIN_TIMEOUT = 600

MAX_CONCURRENT_COMPILATIONS = max(2, multiprocessing.cpu_count())
_SEMAPHORE = threading.Semaphore(MAX_CONCURRENT_COMPILATIONS)


def find_engine(engine: Optional[str] = None) -> str:
    """Return the path of a LaTeX engine.

    Args:
        engine: ``"pdflatex"``, ``"lualatex"``, ``"tectonic"`` or a path. When
            omitted, the ``ROCKCOMPASS_LATEX`` environment variable is used,
            then pdflatex or lualatex from a TeX distribution, then Tectonic:
            the one shipped by rockcompass-tex, the one installed by
            ``rockcompass setup --install``, then one on the PATH. A TeX
            distribution that lacks some of the packages RockCompass needs is
            passed over when RockCompass has its own Tectonic.

    Raises:
        LatexNotFoundError: no engine could be found.
    """
    wanted = engine or os.environ.get("ROCKCOMPASS_LATEX")
    if wanted:
        if wanted == "tectonic":
            found = texsetup.tectonic_candidates()
            if found:
                return str(found[0])
        else:
            path = shutil.which(wanted)
            if path:
                return path
        raise LatexNotFoundError(f"LaTeX engine {wanted!r} not found. {_how_to_install()}")
    return _default_engine(os.environ.get("PATH", ""))


def _how_to_install() -> str:
    text = "Install LaTeX with `pip install rockcompass` (Tectonic included), `rockcompass setup --install`, TeX Live or MiKTeX"
    from . import typst as typst_engine

    if not typst_engine.available():
        return text + "; or install the Typst engine with `pip install \"rockcompass-core[typst]\"`, which then draws the figures."
    return text + '; or draw with Typst, which is installed: engine="typst" (`--engine typst`).'


@lru_cache(maxsize=4)
def _default_engine(path_variable: str) -> str:
    tex = shutil.which("pdflatex") or shutil.which("lualatex")
    managed = [p for p in (texsetup.bundled_tectonic(), texsetup.installed_tectonic()) if p]
    if tex and (not managed or not texsetup.missing_latex_files()):
        return tex
    if managed:
        return str(managed[0])
    on_path = shutil.which("tectonic")
    if on_path:
        return on_path
    raise LatexNotFoundError(
        "No LaTeX engine found (looked for pdflatex, lualatex and tectonic). " + _how_to_install()
    )


def is_tectonic(executable: str) -> bool:
    """True when the engine is Tectonic, which takes different options."""
    name = re.split(r"[\\/]", executable)[-1].lower()
    return name in ("tectonic", "tectonic.exe")


_ERROR_LINE = re.compile(r"^(!|.*\.tex:\d+: )")


def _log_tail(log_text: str, lines: int = 25) -> str:
    """Keep the useful part of a LaTeX log: from the first error if there is one."""
    all_lines = log_text.splitlines()
    for index, line in enumerate(all_lines):
        if _ERROR_LINE.match(line):
            return "\n".join(all_lines[index:index + lines])
    return "\n".join(all_lines[-lines:])


def compile_pdf(
    body: str,
    engine: Optional[str] = None,
    timeout: float = DEFAULT_TIMEOUT,
    preamble: Optional[str] = None,
    extra_args: Sequence[str] = (),
) -> bytes:
    """Compile a figure body to a one-page PDF and return its bytes.

    Args:
        body: the figure itself, without preamble (for example a
            ``tikzpicture`` environment).
        engine: LaTeX engine to use, see :func:`find_engine`.
        timeout: seconds before the compilation is stopped.
        preamble: replaces the default preamble when given.
        extra_args: more command-line options for the engine.

    Raises:
        LatexNotFoundError: no LaTeX engine is installed.
        CompileError: LaTeX failed or timed out.
    """
    executable = find_engine(engine)
    document = build_document(body) if preamble is None else build_document(body, preamble)

    with _SEMAPHORE, tempfile.TemporaryDirectory(prefix="rockcompass-") as tmp:
        workdir = Path(tmp)
        source = workdir / "figure.tex"
        source.write_text(document, encoding="utf-8")
        attempts = 1
        if is_tectonic(executable):
            command = [executable, "--keep-logs", "--chatter", "minimal", "--untrusted",
                       *extra_args, "figure.tex"]
            environment = texsetup.tectonic_environment(executable)
            timeout = max(timeout, TECTONIC_MIN_TIMEOUT)
            if texsetup.is_bundled_tectonic(executable) and "--only-cached" not in command:
                # The shipped cache holds every file RockCompass uses: work
                # offline first, and go online only for a file it lacks.
                command.insert(-1, "--only-cached")
                attempts = 2
        else:
            command = [
                executable,
                "-interaction=nonstopmode",
                "-halt-on-error",
                "-file-line-error",
                "-no-shell-escape",
                *extra_args,
                "figure.tex",
            ]
            environment = None
        pdf = workdir / "figure.pdf"
        for attempt in range(attempts):
            if attempt:
                command.remove("--only-cached")
            try:
                result = subprocess.run(
                    command,
                    cwd=workdir,
                    capture_output=True,
                    timeout=timeout,
                    check=False,
                    env=environment,
                )
            except subprocess.TimeoutExpired as exc:
                raise CompileError(
                    f"LaTeX did not finish within {timeout:g} seconds.", source=document
                ) from exc
            if pdf.exists() and pdf.stat().st_size > 0:
                break

        log_file = workdir / "figure.log"
        log_text = log_file.read_text(encoding="utf-8", errors="replace") if log_file.exists() else ""
        if not pdf.exists() or pdf.stat().st_size == 0:
            if not log_text:
                log_text = (result.stdout + result.stderr).decode("utf-8", errors="replace")
            raise CompileError(
                f"LaTeX failed (exit code {result.returncode}) and produced no PDF.",
                log=_log_tail(log_text),
                source=document,
            )
        return pdf.read_bytes()
