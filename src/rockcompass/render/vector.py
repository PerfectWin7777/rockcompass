"""Convert a PDF figure to SVG.

Two converters are supported, tried in this order: ``dvisvgm`` (ships with TeX
Live and MiKTeX; turns glyphs into paths, so the SVG looks the same everywhere)
and ``pdftocairo`` (from Poppler).
"""

import shutil
import subprocess
import tempfile
from pathlib import Path

from ..errors import RockCompassError


def pdf_to_svg(pdf: bytes, timeout: float = 60) -> str:
    """Return the SVG text of the first page of a PDF.

    Raises:
        RockCompassError: neither dvisvgm nor pdftocairo is installed, or the
            conversion failed.
    """
    with tempfile.TemporaryDirectory(prefix="rockcompass-svg-") as tmp:
        workdir = Path(tmp)
        (workdir / "figure.pdf").write_bytes(pdf)
        attempts = []
        if shutil.which("dvisvgm"):
            attempts.append(["dvisvgm", "--pdf", "--no-fonts", "--exact-bbox",
                             "--output=figure.svg", "figure.pdf"])
        if shutil.which("pdftocairo"):
            attempts.append(["pdftocairo", "-svg", "-f", "1", "-l", "1", "figure.pdf", "figure.svg"])
        if not attempts:
            raise RockCompassError(
                "SVG export needs dvisvgm (part of TeX Live and MiKTeX) or pdftocairo (Poppler)."
            )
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
