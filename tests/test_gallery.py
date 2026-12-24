"""The gallery: one page per tool, up to date with the examples, none too long for GitHub."""

import re
import sys
from pathlib import Path

import pytest

import rockcompass as rc

ROOT = Path(__file__).resolve().parent.parent
GALLERY = ROOT / "docs" / "gallery"
sys.path.insert(0, str(ROOT / "scripts"))
import build_gallery  # noqa: E402

#: GitHub stops displaying a README after 500 KiB
LIMIT = 500 * 1024


def test_the_table_of_the_gallery_is_up_to_date():
    assert (GALLERY / "README.md").read_text(encoding="utf-8") == build_gallery.index()


@pytest.mark.parametrize("tool", rc.list_tools())
def test_each_tool_has_its_page(tool):
    """If this fails: python scripts/build_gallery.py --tool <tool>."""
    text = (GALLERY / tool / "README.md").read_text(encoding="utf-8")
    facts = {name: None for name in rc.examples(tool)}
    top, _, _ = build_gallery.page(tool, facts).partition("\n## ")
    assert text.startswith(top + "\n## ")
    assert re.findall(r"^!\[.*?\]\((\w+)\.png\)$", text, re.M) == list(facts)
    assert len(text.encode("utf-8")) < LIMIT


def test_links_of_the_readmes_reach_a_page_and_a_figure():
    pages = {p: p.read_text(encoding="utf-8") for p in [ROOT / "README.md", *GALLERY.glob("**/README.md")]}
    for path, text in pages.items():
        assert len(text.encode("utf-8")) < LIMIT
        body = re.sub(r"```.*?```", "", text, flags=re.S)
        for link in re.findall(r"\]\(([^)\s]+)\)", body) + re.findall(r'(?:href|src)="([^"]+)"', body):
            if re.match(r"[a-z]+:", link) or link.startswith("#"):
                continue
            file, _, place = link.partition("#")
            target = (path.parent / file).resolve()
            assert target.exists(), f"{path}: {link}"
            if place and target in pages and target != ROOT / "README.md":
                headings = {re.sub(r"[^\w -]", "", h).strip().lower().replace(" ", "-")
                            for h in re.findall(r"^#+ (.+)$", pages[target], re.M)}
                assert place in headings, f"{path}: {link}"
