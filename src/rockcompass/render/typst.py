"""Compile a Typst document to PDF, PNG or SVG with typst-py.

Everything the document needs ships with RockCompass: the ``rc.typ``
drawing layer and the Typst packages it uses (under ``typst_assets/packages``,
read through Typst's package path, never downloaded) and the fonts
(Latin Modern at every design size LaTeX uses, plus Typst's own New Computer
Modern Math). System
fonts are left out, so a figure looks the same on every machine.
"""

import os
import tempfile
from pathlib import Path
from typing import List, Optional, Tuple

from ..errors import TypstCompileError, TypstNotFoundError

ASSETS = Path(__file__).resolve().parent.parent / "typst_assets"
PACKAGES = ASSETS / "packages"
FONTS = ASSETS / "fonts"

_HOW_TO_INSTALL = 'Install it with: pip install "rockcompass-core[typst]"'


def available() -> bool:
    try:
        import typst  # noqa: F401
    except ImportError:
        return False
    return True


#: The typst-py versions RockCompass is tested with (the typst extra asks for them).
TESTED = ">=0.15.2, <0.16"


def tested_version(found: str) -> bool:
    """Whether ``found`` (a typst-py version) is one RockCompass is tested with."""
    import re

    parts = [int(p) for p in re.findall(r"\d+", found)[:3]] + [0, 0, 0]
    return (0, 15, 2) <= tuple(parts[:3]) < (0, 16, 0)


def version() -> Optional[str]:
    try:
        from importlib.metadata import version as _version

        return _version("typst")
    except Exception:
        return None


def _module():
    try:
        import typst
    except ImportError as error:
        raise TypstNotFoundError(f"The Typst engine needs the typst package. {_HOW_TO_INSTALL}") from error
    return typst


def compile_typst(source: str, fmt: str = "pdf", ppi: float = 144.0) -> bytes:
    """Compile ``source`` and return the PDF, PNG or SVG bytes (first page)."""
    typst = _module()
    fonts = typst.Fonts(include_system_fonts=False, include_embedded_fonts=True, font_paths=[str(FONTS)])
    with tempfile.TemporaryDirectory(prefix="rockcompass-typst-") as folder:
        main = os.path.join(folder, "figure.typ")
        with open(main, "w", encoding="utf-8") as handle:
            handle.write(source)
        try:
            compiler = typst.Compiler(main, root=folder, font_paths=fonts, package_path=str(PACKAGES))
            if fmt == "png":
                data = compiler.compile(format="png", ppi=ppi)
            else:
                data = compiler.compile(format=fmt)
        except Exception as error:  # typst-py raises its own error types
            raise TypstCompileError(f"Typst could not compile the figure: {error}", source=source) from error
    if isinstance(data, list):
        data = data[0]
    return data


def warnings(source: str) -> List[str]:
    """Typst's warnings for ``source`` (an unknown font, a missing glyph...)."""
    typst = _module()
    fonts = typst.Fonts(include_system_fonts=False, include_embedded_fonts=True, font_paths=[str(FONTS)])
    with tempfile.TemporaryDirectory(prefix="rockcompass-typst-") as folder:
        main = os.path.join(folder, "figure.typ")
        with open(main, "w", encoding="utf-8") as handle:
            handle.write(source)
        compiler = typst.Compiler(main, root=folder, font_paths=fonts, package_path=str(PACKAGES))
        _, found = compiler.compile_with_warnings(format="pdf")
    return [str(w) for w in found]


def package_files() -> Tuple[Path, Path]:
    return PACKAGES, FONTS
