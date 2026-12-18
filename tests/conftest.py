import shutil

import pytest

HAS_LATEX = bool(shutil.which("pdflatex") or shutil.which("lualatex"))
HAS_EXTERNAL_SVG = bool(shutil.which("dvisvgm") or shutil.which("pdftocairo"))

needs_latex = pytest.mark.skipif(not HAS_LATEX, reason="no LaTeX engine installed")
needs_external_svg = pytest.mark.skipif(not (HAS_LATEX and HAS_EXTERNAL_SVG),
                                        reason="neither dvisvgm nor pdftocairo is installed")


@pytest.fixture(autouse=True)
def _isolated_rockcompass_home(tmp_path_factory, monkeypatch):
    """Keep tests away from a Tectonic the developer installed with setup."""
    monkeypatch.setenv("ROCKCOMPASS_HOME", str(tmp_path_factory.mktemp("rockcompass-home")))
    from rockcompass.render import latex

    latex._default_engine.cache_clear()
    yield
    latex._default_engine.cache_clear()
