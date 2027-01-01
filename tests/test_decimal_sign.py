"""French figures are written with decimal commas, English ones with points, in every tool that speaks both."""

import re

import pytest

import rockcompass as rc

TOOLS = rc.list_tools()


def written(tool, spec):
    """The texts of the figure, without the lengths and scales of the TikZ code."""
    tikz = re.sub(r"\\fontsize\{[^}]*\}\{[^}]*\}", "", rc.draw(tool, spec).tikz)
    nodes = re.findall(r"node[^;{]*\{(.*)\};$", tikz, re.M)
    places = (r"\([-\d. ]+[,:][-\d. ]+\)|\\scalebox\{[^}]*\}|\d+\.\d+(?:cm|mm|pt|em|ex)\b|radius=[\d.]+|\[[^]]*\]"
              r"|(?:start|end) angle=[-\d.]+|\([-\d.]+:[-\d.]+pt\)|anchor=[-\d.]+")
    return re.sub(places, "", "\n".join(nodes))


@pytest.mark.parametrize("tool", TOOLS)
@pytest.mark.parametrize("language", ["fr", "en"])
def test_numbers_follow_the_language(tool, language):
    for name, spec in rc.examples(tool).items():
        given = str(spec)                                    # the user's own texts are left alone
        spec = {**spec, "language": language}
        spec.pop("decimal_sign", None)
        text = written(tool, spec)
        wrong = r"\d+\.\d+" if language == "fr" else r"\d+\{,\}\d+"
        assert [n for n in re.findall(wrong, text) if n not in given] == [], name


@pytest.mark.parametrize("tool", ["grain_size", "stratigraphic_log", "cross_section"])
def test_the_decimal_sign_can_be_chosen(tool):
    specs = [{**spec, "language": "fr", "decimal_sign": "."} for spec in rc.examples(tool).values()]
    assert not any(re.search(r"\d\{,\}\d", written(tool, spec)) for spec in specs)
