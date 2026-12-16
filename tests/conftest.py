import shutil

import pytest

HAS_LATEX = bool(shutil.which("pdflatex") or shutil.which("lualatex"))
HAS_SVG = bool(shutil.which("dvisvgm") or shutil.which("pdftocairo"))

needs_latex = pytest.mark.skipif(not HAS_LATEX, reason="no LaTeX engine installed")
needs_svg = pytest.mark.skipif(not (HAS_LATEX and HAS_SVG), reason="no SVG converter installed")
