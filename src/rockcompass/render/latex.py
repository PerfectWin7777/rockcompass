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
from typing import Optional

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
        engine: ``"pdflatex"``, ``"lualatex"``, ``"tectonic"`` or a path. When omitted, the
            ``ROCKCOMPASS_LATEX`` environment variable is used, then the first
            engine of :data:`DEFAULT_ENGINES` found on the PATH.

    Raises:
        LatexNotFoundError: no engine could be found.
    """
    wanted = engine or os.environ.get("ROCKCOMPASS_LATEX")
    candidates = [wanted] if wanted else list(DEFAULT_ENGINES)
    for name in candidates:
        path = shutil.which(name)
        if path:
            return path
    raise LatexNotFoundError(
        "No LaTeX engine found (looked for: " + ", ".join(candidates) + "). "
        "Install a TeX distribution such as TeX Live or MiKTeX and make sure "
        "pdflatex is on the PATH, install Tectonic (a single program that "
        "fetches what it needs), or set ROCKCOMPASS_LATEX."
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
) -> bytes:
    """Compile a figure body to a one-page PDF and return its bytes.

    Args:
        body: the figure itself, without preamble (for example a
            ``tikzpicture`` environment).
        engine: LaTeX engine to use, see :func:`find_engine`.
        timeout: seconds before the compilation is stopped.
        preamble: replaces the default preamble when given.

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
        if is_tectonic(executable):
            command = [executable, "--keep-logs", "--chatter", "minimal", "--untrusted", "figure.tex"]
            timeout = max(timeout, TECTONIC_MIN_TIMEOUT)
        else:
            command = [
                executable,
                "-interaction=nonstopmode",
                "-halt-on-error",
                "-file-line-error",
                "-no-shell-escape",
                "figure.tex",
            ]
        try:
            result = subprocess.run(
                command,
                cwd=workdir,
                capture_output=True,
                timeout=timeout,
                check=False,
            )
        except subprocess.TimeoutExpired as exc:
            raise CompileError(
                f"LaTeX did not finish within {timeout:g} seconds.", source=document
            ) from exc

        pdf = workdir / "figure.pdf"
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
