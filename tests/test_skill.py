"""The agent skill folder."""

import re
from pathlib import Path

import pytest

import rockcompass as rc
from rockcompass.cli import main
from rockcompass.skill import skill_files, write_skill

REPO_SKILL = Path(__file__).resolve().parents[1] / "skills" / "rockcompass"


def test_skill_has_frontmatter_and_every_tool():
    files = skill_files()
    head = files["SKILL.md"].split("---")[1]
    assert re.search(r"^name: rockcompass$", head, re.M)
    description = re.search(r"^description: (.+)$", head, re.M).group(1)
    assert 50 < len(description) <= 1024
    for tool in rc.list_tools():
        assert f"references/{tool}.md" in files
        assert f"`{tool}`" in files["SKILL.md"]
        for name in rc.examples(tool):
            assert f"examples/{tool}/{name}.json" in files


def test_repository_copy_is_up_to_date():
    """skills/rockcompass must match the package: run `rockcompass skill skills/rockcompass`."""
    expected = skill_files()
    on_disk = {p.relative_to(REPO_SKILL).as_posix(): p.read_text(encoding="utf-8")
               for p in REPO_SKILL.rglob("*") if p.is_file()}
    assert sorted(on_disk) == sorted(expected)
    for rel, text in expected.items():
        assert on_disk[rel] == text, rel


def test_write_skill_replaces_an_old_skill_and_refuses_other_folders(tmp_path):
    folder = tmp_path / "skill"
    write_skill(folder)
    (folder / "references" / "old_tool.md").write_text("old")
    write_skill(folder)
    assert not (folder / "references" / "old_tool.md").exists()
    other = tmp_path / "other"
    other.mkdir()
    (other / "notes.txt").write_text("mine")
    with pytest.raises(rc.RockCompassError):
        write_skill(other)
    assert (other / "notes.txt").read_text() == "mine"


def test_cli_skill(tmp_path, capsys):
    assert main(["skill", str(tmp_path / "s")]) == 0
    assert (tmp_path / "s" / "SKILL.md").exists()
    assert "Wrote the RockCompass skill" in capsys.readouterr().out
