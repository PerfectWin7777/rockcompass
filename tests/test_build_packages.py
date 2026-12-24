"""What goes to PyPI: README links that work away from the repository, summaries PyPI accepts."""

import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("build_packages", ROOT / "scripts" / "build_packages.py")
build_packages = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build_packages)


def test_pypi_readme_has_only_absolute_links():
    text = build_packages.pypi_readme((ROOT / "README.md").read_text(encoding="utf-8"), "abc123")
    links = re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:src|href)="([^"]+)"', text)
    assert links
    assert all(re.match(r"(https?|mailto):", link) for link in links), [l for l in links if not l.startswith("http")]


def test_pypi_readme_points_each_kind_of_link_to_the_right_place():
    text = "![logo](docs/assets/rockcompass_logo.svg) [gallery](docs/gallery) [tools](#the-tools) [MIT](LICENSE) [site](https://example.org)"
    out = build_packages.pypi_readme(text, "v1")
    assert "https://raw.githubusercontent.com/PerfectWin7777/rockcompass/v1/docs/assets/rockcompass_logo.svg" in out
    assert "https://github.com/PerfectWin7777/rockcompass/tree/v1/docs/gallery" in out
    assert "https://github.com/PerfectWin7777/rockcompass/blob/v1/README.md#the-tools" in out
    assert "https://github.com/PerfectWin7777/rockcompass/blob/v1/LICENSE" in out
    assert "(https://example.org)" in out


def test_package_summaries_fit_pypi_limit():
    # PyPI refuses an upload whose one-line summary is longer than 512 characters.
    for path in (ROOT / "pyproject.toml", ROOT / "packaging" / "rockcompass" / "pyproject.toml.in"):
        match = re.search(r'^description = "(.*)"$', path.read_text(encoding="utf-8"), re.M)
        assert match, path
        assert len(match.group(1)) <= 512, path
    assert len(build_packages.TEX_SUMMARY) <= 512


def test_rockcompass_brings_typst_where_its_wheels_exist():
    wanted = build_packages.typst_requirements()
    assert set(wanted) == {"typst", "pyclipper"}
    assert build_packages.TYPST_MARKER == build_packages.TEX_MARKER
    # pyclipper has no musllinux wheel: a plain install must never build it on Linux
    assert "linux" not in build_packages.CLIPPER_MARKER
    template = (ROOT / "packaging" / "rockcompass" / "pyproject.toml.in").read_text(encoding="utf-8")
    assert '"@TYPST@; @TYPST_MARKER@"' in template and '"@PYCLIPPER@; @CLIPPER_MARKER@"' in template


def test_the_shipped_latex_files_cover_every_style():
    """rockcompass-tex is filled from documents that use every font a style can ask for."""
    import importlib.util

    path = Path(__file__).parent.parent / "scripts" / "tex_bundle.py"
    module_spec = importlib.util.spec_from_file_location("tex_bundle", path)
    tex_bundle = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(tex_bundle)
    text = tex_bundle.EXTRA_DOCUMENTS["styles"]
    for command in (r"\sffamily", r"\ttfamily", r"\bfseries\itshape", r"\boldsymbol", r"\fontsize{4}", r"\fontsize{25}"):
        assert command in text
