"""Convert a PDF figure to SVG.

The default converter is built in (``rockcompass.render.pdf_svg``, pure
Python): it needs no external program and turns glyphs into paths, so the SVG
looks the same everywhere. ``dvisvgm`` (ships with TeX Live and MiKTeX) and
``pdftocairo`` (from Poppler) can be picked instead, and are used as a
fallback when the built-in converter fails on a PDF.
"""

import shutil
import subprocess
import tempfile
import warnings
from pathlib import Path
from typing import List

from ..errors import RockCompassError

CONVERTERS = ("auto", "builtin", "dvisvgm", "pdftocairo", "external")
EXTERNAL_CONVERTERS = ("dvisvgm", "pdftocairo")


def external_converters() -> List[str]:
    """The external SVG converters found on the PATH."""
    return [name for name in EXTERNAL_CONVERTERS if shutil.which(name)]


def pdf_to_svg(pdf: bytes, timeout: float = 60, converter: str = "auto") -> str:
    """Return the SVG text of the first page of a PDF.

    Args:
        pdf: the PDF bytes.
        timeout: seconds allowed to an external converter.
        converter: ``"auto"`` (default: the built-in converter, then dvisvgm
            or pdftocairo if it fails and one is installed), ``"builtin"``
            (pure Python only), ``"dvisvgm"``, ``"pdftocairo"`` or
            ``"external"`` (dvisvgm, then pdftocairo).

    Raises:
        RockCompassError: the converter is unknown, not installed, or failed.
    """
    if converter == "auto":
        try:
            return pdf_to_svg(pdf, timeout=timeout, converter="builtin")
        except RockCompassError as exc:
            if not external_converters():
                raise
            warnings.warn(f"{exc} Falling back to {external_converters()[0]}.", RuntimeWarning, stacklevel=2)
            return pdf_to_svg(pdf, timeout=timeout, converter="external")
    if converter == "builtin":
        from . import pdf_svg

        try:
            return pdf_svg.convert(pdf)
        except Exception as exc:  # pragma: no cover - reported to the caller
            raise RockCompassError(f"SVG conversion failed: {exc}") from exc
    if converter not in ("dvisvgm", "pdftocairo", "external"):
        raise RockCompassError(
            f"Unknown SVG converter {converter!r}: use one of {', '.join(CONVERTERS)}."
        )
    with tempfile.TemporaryDirectory(prefix="rockcompass-svg-") as tmp:
        workdir = Path(tmp)
        (workdir / "figure.pdf").write_bytes(pdf)
        attempts = []
        if converter in ("dvisvgm", "external") and shutil.which("dvisvgm"):
            attempts.append(["dvisvgm", "--pdf", "--no-fonts", "--exact-bbox",
                             "--output=figure.svg", "figure.pdf"])
        if converter in ("pdftocairo", "external") and shutil.which("pdftocairo"):
            attempts.append(["pdftocairo", "-svg", "-f", "1", "-l", "1", "figure.pdf", "figure.svg"])
        if not attempts:
            wanted = "dvisvgm or pdftocairo" if converter == "external" else converter
            raise RockCompassError(f"SVG converter {wanted} is not installed.")
        errors = []
        for command in attempts:
            target = workdir / "figure.svg"
            if target.exists():
                target.unlink()
            result = subprocess.run(command, cwd=workdir, capture_output=True, timeout=timeout, check=False)
            if target.exists() and target.stat().st_size > 0:
                return target.read_text(encoding="utf-8")
            errors.append(f"{command[0]}: {result.stderr.decode('utf-8', errors='replace').strip()[-300:]}")
        raise RockCompassError("SVG conversion failed.\n" + "\n".join(errors))
