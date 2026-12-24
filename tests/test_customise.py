"""The page of docs/customise: its figures are drawn, their changes change something, and its text is up to date."""

import importlib.util
import json
import re
from pathlib import Path

import pytest

import rockcompass as rc
from rockcompass.render import typst as typst_engine

ROOT = Path(__file__).resolve().parent.parent


def _builder():
    found = importlib.util.spec_from_file_location("build_customise", ROOT / "scripts" / "build_customise.py")
    module = importlib.util.module_from_spec(found)
    found.loader.exec_module(module)
    return module


BUILD = _builder()
FIGURES = list(BUILD.figures())


@pytest.mark.parametrize("figure", FIGURES, ids=lambda f: f["id"])
def test_each_request_changes_the_figure(figure):
    before = rc.draw(figure["tool"], BUILD.start(figure), engine="latex").tikz
    seen = {before}
    for variant in figure["variants"]:
        drawn = rc.draw(figure["tool"], BUILD.changed(figure, variant), engine="latex").tikz
        assert drawn not in seen, variant["ask"]
        seen.add(drawn)
        if typst_engine.available():
            assert rc.draw(figure["tool"], BUILD.changed(figure, variant), engine="typst").svg().lstrip().startswith("<")


def test_the_page_and_the_readme_are_up_to_date():
    """Run ``python scripts/build_customise.py`` after a change in figures.json."""
    page = (ROOT / "docs" / "customise" / "README.md").read_text(encoding="utf-8")
    assert page == BUILD.page()
    assert BUILD.README.read_text(encoding="utf-8") == BUILD.readme()
    assert len(page.encode()) < 500_000                                             # GitHub cuts a longer page


def test_every_image_is_there_and_light():
    folder = ROOT / "docs" / "customise" / "images"
    names = {name for name, _, _ in BUILD.pictures()}
    assert names == {p.stem for p in folder.glob("*.png")}
    assert max(p.stat().st_size for p in folder.glob("*.png")) < 120_000


def test_the_json_of_the_page_draws_its_images():
    page = (ROOT / "docs" / "customise" / "README.md").read_text(encoding="utf-8")
    blocks = [json.loads(b) for b in re.findall(r"```json\n(.*?)```", page, re.S)]
    assert blocks == [json.loads(json.dumps(spec)) for _, _, spec in BUILD.pictures()]


def test_links_of_the_page_lead_somewhere():
    page = (ROOT / "docs" / "customise" / "README.md").read_text(encoding="utf-8")
    here = {BUILD.anchor(t) for t in re.findall(r"^#{2,3} (.+)$", page, re.M)}
    assert set(re.findall(r"\]\(#([^)]+)\)", page)) <= here
    home = {BUILD.anchor(t) for t in re.findall(r"^#{2,3} (.+)$", BUILD.README.read_text(encoding="utf-8"), re.M)}
    assert set(re.findall(r"README\.md#([^)]+)\)", page)) <= home


def test_there_are_figures_left_for_the_students_in_every_subject():
    for subject in BUILD.load():
        assert any(v.get("student") for f in subject["figures"] for v in f["variants"]), subject["subject"]
    assert sum(1 for f in FIGURES for v in f["variants"] if v.get("home")) == 6
