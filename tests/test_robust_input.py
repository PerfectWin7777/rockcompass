"""Input robustness: tolerant field names, clean colours and options, and
text that can never break the compilation."""
import copy
import re
import importlib.util
from pathlib import Path

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.render.colors import clean_color
from rockcompass.render.escape import math_label, safe_math, safe_mixed, safe_text
from rockcompass.render.options import clean_anchor, clean_style

from .conftest import needs_latex

SIGN = {
    "studied_function": "f(x) = x - 1",
    "x_values": ["-\\infty", "1", "+\\infty"],
    "lines": [{"label": "x-1", "contents": ["-", "+"], "separators": ["", "z", ""]}],
}


# --- tolerant field names -------------------------------------------------

@pytest.mark.parametrize("key", ["xValues", "XValues", "x-values", "x values", "X_VALUES", "xvalues"])
def test_spellings_of_a_field_name(key):
    spec = copy.deepcopy(SIGN)
    spec[key] = spec.pop("x_values")
    assert rc.validate("sign", spec).x_values == SIGN["x_values"]


def test_plural_singular_and_nested_names():
    spec = copy.deepcopy(SIGN)
    spec["line"] = spec.pop("lines")
    line = spec["line"][0]
    line["separator"] = line.pop("separators")
    line["isConclusion"] = True
    model = rc.validate("sign", spec)
    assert model.lines[0].separators == ["", "z", ""]
    assert model.lines[0].is_conclusion is True


def test_synonyms_and_british_spelling():
    spec = rc.examples("plot")["area_between_curves"]
    spec = copy.deepcopy(spec)
    spec["elements"][1]["label"] = {"label": "y", "position": 0.5}
    spec["elements"][2]["style"] = {"colour": "Red"}
    model = rc.validate("plot", spec)
    assert model.elements[1].label.text == "y"
    assert model.elements[1].label.pos == 0.5
    assert model.elements[2].style.color == "red"


def test_a_typo_is_still_reported_with_a_suggestion():
    spec = copy.deepcopy(SIGN)
    spec["x_valuez"] = spec.pop("x_values")
    with pytest.raises(SpecError) as caught:
        rc.validate("sign", spec)
    assert "x_values" in str(caught.value)


def test_a_name_given_twice_is_not_merged():
    spec = copy.deepcopy(SIGN)
    spec["xValues"] = ["0", "1"]
    with pytest.raises(SpecError):
        rc.validate("sign", spec)


def test_output_and_schema_keep_the_canonical_names():
    spec = copy.deepcopy(SIGN)
    spec["xValues"] = spec.pop("x_values")
    dumped = rc.validate("sign", spec).model_dump()
    assert "x_values" in dumped and "xValues" not in dumped
    assert "xValues" not in str(rc.schema("sign"))


# --- colours, TikZ options and anchors -----------------------------------

@pytest.mark.parametrize("given, expected", [
    ("Red", "red"), ("Dark Gray", "darkgray"), ("grey", "gray"), ("-red", "-red"),
    ("blue!30", "blue!30"), ("red!50!black", "red!50!black"), ("#ffffff", "white"),
    ("#fff", "white"),
])
def test_clean_color(given, expected):
    assert clean_color(given) == expected


def test_clean_color_maps_any_hex_to_a_base_mix():
    out = clean_color("#1f77b4")
    assert out.split("!")[0] in {"teal", "blue", "cyan"}


@pytest.mark.parametrize("bad", ["foo", "red}", "red!200", "red!30!30", "\\relax", "red,draw=none"])
def test_clean_color_refuses(bad):
    with pytest.raises(ValueError):
        clean_color(bad)


def test_clean_style():
    assert clean_style("dashed, ->, bend left=20, color=Red") == "dashed, ->, bend left=20, color=red"
    for bad in ["dashed] \\node {x}", "execute at begin picture={\\x}", "draw=foo"]:
        with pytest.raises(ValueError):
            clean_style(bad)


@pytest.mark.parametrize("given, expected", [
    ("above left", "above left"), ("left above", "above left"), ("top", "north"),
    ("north_west", "north west"), ("north left", "north west"), ("center", "center"),
])
def test_clean_anchor(given, expected):
    assert clean_anchor(given) == expected


def test_clean_anchor_refuses():
    with pytest.raises(ValueError):
        clean_anchor("above]{x}")


def test_sign_options_are_whitelisted():
    spec = copy.deepcopy(SIGN)
    spec["options"] = ["lgt=3", "colorC=Red"]
    rc.validate("sign", spec)
    spec["options"] = ["lgt=3}\\relax{"]
    with pytest.raises(SpecError):
        rc.validate("sign", spec)


# --- escaping ---------------------------------------------------------------

def test_safe_text_neutralises_specials():
    out = safe_text("50% & $x$ #1 {a} \\end{tikzpicture} ~ ^ _")
    assert "\\end{tikzpicture}" not in out
    # every special character is escaped: none is left without a backslash
    assert not re.search(r"(?<!\\)[%&#{}$]", out.replace("\\textbackslash{}", "").replace("{}", ""))


def test_three_dots_never_reach_pgffor():
    assert "..." not in safe_text("a... b")
    assert "..." not in safe_math("1, 2, ..., n")


def test_safe_math_falls_back_to_text_when_unbalanced():
    assert safe_math("x^2") == "x^2"
    out = safe_math("\\frac{1")
    assert out.startswith("\\text{")


def test_math_label():
    assert math_label("") == ""
    assert math_label("x_1") == "$x_1$"


def test_safe_mixed_keeps_valid_math_and_cleans_the_rest():
    out = safe_mixed("Area $x^2$ in 100% {sure}")
    assert "$x^2$" in out and "100\\%" in out


# --- hostile text through every tool --------------------------------------

def _fuzz_module():
    path = Path(__file__).resolve().parent.parent / "scripts" / "text_fuzz.py"
    spec = importlib.util.spec_from_file_location("text_fuzz", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


FUZZ = _fuzz_module()
FIRST_EXAMPLES = [(tool, next(iter(rc.examples(tool)))) for tool in sorted(rc.list_tools())]


@needs_latex
@pytest.mark.parametrize("tool, name", FIRST_EXAMPLES)
def test_hostile_text_in_every_field_compiles(tool, name):
    """The full check is scripts/text_fuzz.py; this runs its traps on the first
    example of each tool."""
    spec = rc.examples(tool)[name]
    free = []
    for path in FUZZ.strings(spec):
        for probe in FUZZ.PROBES:
            try:
                rc.validate(tool, FUZZ.setting(spec, path, FUZZ.TRAPS[probe]))
                free.append(path)
                break
            except SpecError:
                pass
    for trap in ("specials", "unicode", "math", "commands", "short"):
        mutated = spec
        for path in free:
            mutated = FUZZ.setting(mutated, path, FUZZ.TRAPS[trap])
        try:
            rc.validate(tool, mutated)
        except SpecError:
            for path in free:
                single = FUZZ.setting(spec, path, FUZZ.TRAPS[trap])
                try:
                    rc.validate(tool, single)
                except SpecError:
                    continue
                _draw(tool, single)
            continue
        _draw(tool, mutated)


def _draw(tool, spec):
    """Compile, accepting a specification error found only while drawing (a place
    name that is not on the map, for example)."""
    try:
        rc.draw(tool, spec).pdf()
    except SpecError:
        pass
