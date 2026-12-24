"""The style of a figure: every element has a name, can be hidden, recoloured, resized and renamed, in both engines."""

import json
import re

import pytest

import rockcompass as rc
from rockcompass.style import THEMES, Style, symbol_name

from .conftest import needs_latex

RAILS = {"scene": {"type": "rails", "current": 5, "field": 0.2, "length": 20, "mass": 0.02, "direction": "out",
                   "current_direction": "up", "distance": 10}}
BEAM = {"scene": {"type": "deflection", "particle": "electron", "accelerating_voltage": 1000, "voltage": 80, "gap": 2,
                  "length": 6, "screen_distance": 15}}
FIGURES = [("laplace_force", RAILS), ("charged_particle", BEAM)]


def tikz(tool, spec, **style):
    return rc.draw(tool, dict(spec, style=style), engine="latex").tikz


def names(tool, spec):
    return {e.name: e for e in rc.elements(tool, spec)}


# -- colours, widths, what is shown -----------------------------------------------------------

def test_a_colour_goes_to_the_arrow_and_to_its_name():
    out = tikz("laplace_force", RAILS, force="blue")
    arrow = next(line for line in out.splitlines() if "Latex[" in line)
    name = next(line for line in out.splitlines() if r"\vec{F}" in line)
    assert "draw=blue" in arrow and "text=blue" in name


def test_the_name_can_have_its_own_colour():
    out = tikz("laplace_force", RAILS, force={"color": "blue", "label_color": "red"})
    assert "text=red" in next(line for line in out.splitlines() if r"\vec{F}" in line)


def test_colors_is_a_short_form():
    a = rc.draw("laplace_force", dict(RAILS, colors={"force": "blue"}), engine="latex").tikz
    assert a == tikz("laplace_force", RAILS, force={"color": "blue"}) == tikz("laplace_force", RAILS, force="blue")


def test_colors_and_style_add_up():
    spec = dict(RAILS, colors={"force": "blue"}, style={"force": {"width": 3}})
    assert "draw=blue, line width=3pt" in rc.draw("laplace_force", spec, engine="latex").tikz


def test_width_line_head_and_length():
    out = tikz("laplace_force", RAILS, force={"width": "very thick", "line": "dashed", "head": 2, "length": 3})
    arrow = next(line for line in out.splitlines() if "Latex[" in line)
    assert "line width=1.2pt" in arrow and "dashed" in arrow and "length=5.2mm" in arrow
    x0, x1 = (float(v) for v in re.findall(r"\((-?[\d.]+),", arrow))
    assert x1 - x0 == pytest.approx(3, abs=1e-6)


def test_hidden_elements_leave_the_figure():
    out = tikz("laplace_force", RAILS, generator=False, force=False, field_symbols=False)
    assert "$E$" not in out and r"\vec{F}" not in out and "circle (0.022)" not in out


def test_true_draws_what_is_off_by_default():
    assert "$y$" not in tikz("charged_particle", BEAM)
    assert "$y$" in tikz("charged_particle", BEAM, axes=True)
    assert "$-$" in tikz("charged_particle", BEAM, gun=True)


def test_the_most_precise_name_wins():
    out = tikz("laplace_force", RAILS, all="black", vectors="green", F="red")
    assert "draw=red" in next(line for line in out.splitlines() if "Latex[" in line)
    out = tikz("laplace_force", RAILS, text=False, x=True)
    assert "$x = 10" in out and "$L" not in out


def test_an_area_keeps_its_lightness():
    out = tikz("laplace_force", RAILS, background="red")
    assert re.search(r"\\fill\[teal!7, fill=red!7\]", out)
    out = tikz("laplace_force", RAILS, rod={"fill": "yellow"})
    assert "fill=yellow" in out


def test_a_black_outline_stays_around_a_coloured_area():
    out = tikz("charged_particle", BEAM, particle="green")
    ball = next(line for line in out.splitlines() if "circle (0.13)" in line)
    assert "fill=green" in ball and "draw=green" not in ball


# -- texts ----------------------------------------------------------------------------------------

@pytest.mark.parametrize("tool, spec", FIGURES)
@pytest.mark.parametrize("engine", ["latex", "typst"])
def test_a_mute_figure_has_no_text(tool, spec, engine):
    figure = rc.draw(tool, dict(spec, style={"text": False}, results=True), engine="latex")
    assert "node" not in figure.tikz
    if engine == "typst":
        pytest.importorskip("typst")
        assert "mi(" not in rc.draw(tool, dict(spec, style={"text": False}), engine="typst").typ().split("#set page")[-1]


def test_symbol_value_or_blank():
    assert "{$x$}" in tikz("laplace_force", RAILS, x={"write": "symbol"})
    assert r"{$10\,\mathrm{cm}$}" in tikz("laplace_force", RAILS, x={"write": "value"})
    assert r"{$x = \ldots" in tikz("laplace_force", RAILS, x={"write": "blank"})
    out = tikz("laplace_force", RAILS, values=False)
    assert "{$x$}" in out and "{$L$}" in out and r"\mathrm{cm}" not in out


def test_labels_are_renamed_and_keep_their_value():
    assert r"$\vec{F}_e$" in tikz("laplace_force", RAILS, force={"label": "F_e"})
    assert r"$\ell = 20\,\mathrm{cm}$" in tikz("laplace_force", RAILS, L={"label": r"\ell"})
    assert "{Fluorescent screen}" in tikz("charged_particle", BEAM, screen_name={"label": "Fluorescent screen"})


def test_a_label_is_never_code():
    out = tikz("charged_particle", BEAM, screen_name={"label": r"\input{/etc/passwd}"}, S={"label": r"\write18{ls}"})
    assert r"\input" not in out and r"\write18" not in out


def test_size_and_weight_of_texts():
    out = tikz("laplace_force", RAILS, text={"size": 14}, F={"bold": True})
    assert out.count(r"\fontsize{14}{16.8}\selectfont") == out.count(r"\node[")
    assert r"\boldsymbol{\vec{F}}" in out


def test_a_text_goes_where_it_is_told():
    def place(**style):
        line = next(line for line in tikz("laplace_force", RAILS, **style).splitlines() if r"\vec{F}" in line)
        return line, [float(v) for v in re.search(r"at \((-?[\d.]+),(-?[\d.]+)\)", line).groups()]

    above, (x0, y0) = place()
    below, (x1, y1) = place(force={"position": "below"})
    assert "anchor=south" in above and "anchor=north" in below and y1 < y0
    _, (x2, y2) = place(force={"shift": [5, -2]})
    assert x2 - x0 == pytest.approx(0.5) and y2 - y0 == pytest.approx(-0.2)


def test_the_other_texts_keep_out_of_a_moved_one():
    plain = tikz("charged_particle", BEAM)
    where = re.search(r"at \((-?[\d.]+),(-?[\d.]+)\) \{\$y_S", plain).groups()
    s = re.search(r"at \((-?[\d.]+),(-?[\d.]+)\) \{\$S\$", plain).groups()
    shift = [10 * (float(where[0]) + 0.5 - float(s[0])), 10 * (float(where[1]) - float(s[1]))]
    moved = tikz("charged_particle", BEAM, S={"shift": shift})
    assert re.search(r"at \((-?[\d.]+),(-?[\d.]+)\) \{\$y_S", moved).groups() != where


def test_results_chosen_and_ordered():
    out = rc.draw("laplace_force", dict(RAILS, results=True, style={"results": ["a", "F"]}), engine="latex").tikz
    line = next(line for line in out.splitlines() if "$a = " in line)
    assert line.index("$a = ") < line.index("$F = ") and "$v = " not in line


# -- themes and calls -------------------------------------------------------------------------------

def test_a_theme_is_for_every_figure(tmp_path):
    file = tmp_path / "book.json"
    file.write_text(json.dumps({"force": "blue", "electric_field": "gray", "text": {"font": "sans"}}))
    for tool, spec in FIGURES:                                   # a rail has no electric field: no complaint
        assert "draw=blue" in rc.draw(tool, spec, engine="latex", theme=str(file)).tikz
    out = rc.draw("laplace_force", dict(RAILS, style={"force": "red"}), engine="latex", theme=str(file)).tikz
    assert "draw=red" in out and "draw=blue" not in out and "\\sffamily" in out


@pytest.mark.parametrize("theme", sorted(THEMES))
def test_built_in_themes(theme):
    assert rc.draw("laplace_force", dict(RAILS, theme=theme), engine="latex").tikz != rc.draw(
        "laplace_force", RAILS, engine="latex").tikz


def test_a_specification_cannot_read_a_file():
    with pytest.raises(rc.SpecError, match="no theme"):
        rc.draw("laplace_force", dict(RAILS, theme="/etc/passwd"))


def test_the_call_wins_over_the_specification():
    out = rc.draw("laplace_force", dict(RAILS, style={"force": "red"}), engine="latex", style={"force": "blue"}).tikz
    assert "draw=blue" in out and "draw=red" not in out


def test_a_json_text():
    out = rc.draw("laplace_force", json.dumps(dict(RAILS, style={"force": "blue"})), engine="latex").tikz
    assert "draw=blue" in out


# -- mistakes ------------------------------------------------------------------------------------------

def test_an_unknown_element_is_refused_with_the_names():
    with pytest.raises(rc.SpecError) as error:
        rc.draw("laplace_force", dict(RAILS, style={"forse": "blue"}))
    assert "forse: did you mean 'force'" in str(error.value) and "generator" in str(error.value)


@pytest.mark.parametrize("look, message", [
    ({"colr": "blue"}, "did you mean 'color'"), ({"color": "blurple"}, "is not a colour"),
    ({"width": "fat"}, "a line width is"), ({"width": 400}, "from 0.05 to 10"), ({"line": "wavy"}, "solid"),
    ({"position": "somewhere"}, "above")])
def test_a_wrong_setting_is_explained(look, message):
    with pytest.raises(rc.SpecError, match=re.escape(message)):
        rc.draw("laplace_force", dict(RAILS, style={"force": look}))


def test_the_names_of_the_solution_serve_the_exercise():
    style = {"force": "blue", "F": {"width": 2}, "trajectory": "red"}
    rc.draw("charged_particle", dict(BEAM, statement=True, style=style), engine="latex")


# -- names ----------------------------------------------------------------------------------------------

@pytest.mark.parametrize("text, name", [
    (r"$\vec{F}_{1}$", "F_1"), ("F1", "F_1"), (r"$d = 2\,\mathrm{cm}$", "d"), (r"$\alpha = 3^\circ$", "alpha"),
    (r"$y_S = 1$", "y_S"), ("$O'$", "O'"), (r"$\Delta t = 2$", "Delta_t"), (r"$\left|e\right| = 2$", "e")])
def test_symbol_names(text, name):
    assert symbol_name(text) == name


def test_words_are_read_with_tolerance():
    a = tikz("laplace_force", RAILS, **{"Field Symbols": False})
    assert a == tikz("laplace_force", RAILS, field_symbol=False) == tikz("laplace_force", RAILS, field_symbols=False)


def test_the_list_of_elements():
    found = names("charged_particle", BEAM)
    assert {"particle", "field_lines", "screen", "tangent", "F", "v_0", "d", "L", "D", "Y", "y_S", "S", "axes", "gun"} <= {
        *found, *(g for e in found.values() for g in e.groups)}
    assert "vectors" in found["F"].groups and not found["axes"].drawn


# -- the direction of things: the physics is computed again --------------------------------------------------

def test_the_deviation_chooses_the_plates():
    up = rc.draw("charged_particle", {"scene": dict(BEAM["scene"], deviation="up")}, engine="latex")
    down = rc.draw("charged_particle", {"scene": dict(BEAM["scene"], deviation="down")}, engine="latex")
    proton = rc.draw("charged_particle", {"scene": dict(BEAM["scene"], particle="proton", deviation="down")}, engine="latex")
    assert up.spec.scene.positive_plate == "top" and down.spec.scene.positive_plate == "bottom"
    assert proton.spec.scene.positive_plate == "top"
    assert up.facts["screen_deflection"] == down.facts["screen_deflection"]
    with pytest.raises(rc.SpecError, match="goes down when the bottom plate"):
        rc.validate("charged_particle", {"scene": dict(BEAM["scene"], deviation="down", positive_plate="top")})


def test_a_particle_from_the_right_is_the_mirror_image():
    left = rc.draw("charged_particle", BEAM, engine="latex")
    right = rc.draw("charged_particle", {"scene": dict(BEAM["scene"], enters_from="right")}, engine="latex")
    assert left.facts == right.facts

    def ball(figure):
        line = next(line for line in figure.tikz.splitlines() if "circle (0.13)" in line)
        return float(re.search(r"\((-?[\d.]+),", line).group(1))

    assert ball(left) < 1 < 10 < ball(right)


@pytest.mark.parametrize("orientation, generator", [("horizontal", "left"), ("horizontal", "right"), ("vertical", "bottom"),
                                                    ("vertical", "top")])
@pytest.mark.parametrize("field", ["out", "in"])
@pytest.mark.parametrize("k", [0, 1])
def test_force_on_the_rod(orientation, generator, field, k):
    """F = I L x B on the page, whatever the way the figure is turned; the battery sends the current that way."""
    way = (("left", "right") if orientation == "horizontal" else ("up", "down"))[k]
    scene = {k: v for k, v in RAILS["scene"].items() if k not in ("current_direction", "direction")}
    figure = rc.draw("laplace_force", {"scene": dict(scene, orientation=orientation, generator_side=generator,
                                                     direction=field, force_direction=way)}, engine="latex")
    unit = {"up": (0, 1), "down": (0, -1), "left": (-1, 0), "right": (1, 0)}
    i, b = unit[figure.spec.scene.current_direction], 1 if field == "out" else -1
    assert (i[1] * b, -i[0] * b) == unit[way]
    assert figure.facts["force_direction"] == way

    def arrow(tip):
        line = next(line for line in figure.tikz.splitlines() if tip in line)
        (x0, y0), (x1, y1) = [tuple(map(float, p)) for p in re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", line)][:2]
        return (round(x1 - x0, 6), round(y1 - y0, 6))

    force, current = arrow("Latex["), arrow("Stealth[length=2.4mm")
    assert force[0] * unit[way][0] + force[1] * unit[way][1] > 1.6
    assert current[0] * i[0] + current[1] * i[1] > 0.5


def test_the_senses_cannot_contradict_each_other():
    with pytest.raises(rc.SpecError, match="leave current_direction out"):
        rc.validate("laplace_force", {"scene": dict(RAILS["scene"], force_direction="left")})
    with pytest.raises(rc.SpecError, match="vertical rails"):
        rc.validate("laplace_force", {"scene": dict(RAILS["scene"], orientation="vertical")})


# -- both engines draw every setting ----------------------------------------------------------------------------

EVERYTHING = {"force": {"color": "blue", "width": 2, "line": "dashed", "head": 1.5, "opacity": 0.5, "label": "F_e",
                        "bold": True, "italic": True, "size": 1.2, "position": "below", "shift": [1, 1]},
              "text": {"size": 11, "font": "sans", "color": "red!60!black"}, "dimensions": {"color": "teal", "line": "dotted"},
              "background": {"fill": "yellow!20"}, "values": {"write": "blank"}, "current": {"heads": "both"}}


@needs_latex
def test_every_setting_compiles_with_latex():
    assert rc.draw("laplace_force", dict(RAILS, style=EVERYTHING), engine="latex").pdf().startswith(b"%PDF")


def test_every_setting_compiles_with_typst():
    pytest.importorskip("typst")
    assert rc.draw("laplace_force", dict(RAILS, style=EVERYTHING), engine="typst").pdf().startswith(b"%PDF")


def test_an_empty_style_changes_nothing():
    for tool, spec in FIGURES:
        assert rc.draw(tool, dict(spec, style={}), engine="latex").tikz == rc.draw(tool, spec, engine="latex").tikz
    assert not Style.from_any({})


# -- a colour given by its code is that colour --------------------------------------------------------------------

@pytest.mark.parametrize("engine", [pytest.param("latex", marks=needs_latex), "typst"])
def test_a_colour_code_is_kept_exactly(engine):
    if engine == "typst":
        pytest.importorskip("typst")
    from io import BytesIO

    from PIL import Image

    spec = dict(RAILS, style={"rod": {"fill": "#0055cc"}, "background": {"fill": "#fa7"}})
    image = Image.open(BytesIO(rc.draw("laplace_force", spec, engine=engine).png(dpi=150))).convert("RGB")
    colors = {color for count, color in image.getcolors(1 << 24) if count > 300}
    assert (0, 85, 204) in colors and (255, 170, 119) in colors


def test_a_colour_code_is_defined_once_in_the_source():
    figure = rc.draw("laplace_force", dict(RAILS, colors={"force": "#0055CC", "F": "#05c!50"}), engine="latex")
    assert figure.tikz.count(r"\definecolor{rcx0055cc}{HTML}{0055CC}") == 1 and "rcx0055cc!50" in figure.tikz
    assert "definecolor" not in rc.draw("laplace_force", RAILS, engine="latex").tikz


def test_text_says_what_to_write_or_the_words():
    a = tikz("laplace_force", RAILS, x={"text": "symbol"})
    assert a == tikz("laplace_force", RAILS, x={"write": "symbol"}) and "{$x$}" in a
    assert r"{$d = 10\,\mathrm{cm}$}" in tikz("laplace_force", RAILS, x={"text": "d"})


def test_results_are_named_as_they_are_written():
    spec = {"scene": {"type": "acid_base", "analyte": {"species": "CH3COOH", "concentration": 0.1, "volume": 10},
                      "titrant": {"species": "NaOH", "concentration": 0.1}}, "results": True}
    out = rc.draw("titration", dict(spec, style={"results": ["pH_E", "V_E"]}), engine="latex").tikz
    line = next(line for line in reversed(out.splitlines()) if r"\quad" in line)
    assert 0 < line.index("pH") < line.index("V_E")


def test_a_result_that_does_not_exist_is_refused():
    with pytest.raises(rc.SpecError, match="do not hold W. They are: F, a, v"):
        rc.draw("laplace_force", dict(RAILS, results=True, style={"results": ["F", "W"]}))


def test_an_area_without_fill_is_not_drawn():
    figure = rc.draw("laplace_force", dict(RAILS, style={"background": {"fill": "none"}}), engine="latex")
    assert "rectangle" not in next((line for line in figure.tikz.splitlines() if line.lstrip().startswith(r"\fill[teal")), "")
    from rockcompass.scene import Scene
    from rockcompass.style import part, styling

    with styling(Style.from_any({"zone": {"fill": "none"}})):
        scene = Scene()
        with part("zone"):
            scene.rect((0, 0), (1, 1), "red!12", "fill")
    assert not scene.items


def test_a_chemical_formula_renamed_stays_upright():
    from rockcompass.style import write_label

    assert write_label(r"$\mathrm{CH_3COOH}$", {"label": "AH"}) == r"$\mathrm{AH}$"
    assert write_label("$F$", {"label": "AH"}) == "$AH$"


def test_a_name_that_exists_in_the_singular_and_in_the_plural():
    """``bond`` is the plain bond when the figure also has ``bonds``; alone, one spelling stands for both."""
    spec = {"scene": {"type": "center", "molecule": "lactic acid"}}
    count = lambda style: rc.draw("stereochemistry", {**spec, "style": style}, engine="latex").tikz.count("magenta")   # noqa: E731
    assert 0 < count({"bond": "magenta"}) < count({"bonds": "magenta"})
    beam = rc.examples("beam")["simply_supported"]
    assert rc.draw("beam", {**beam, "style": {"support": "magenta"}}, engine="latex").tikz == \
        rc.draw("beam", {**beam, "style": {"supports": "magenta"}}, engine="latex").tikz


@pytest.mark.parametrize("written, meant", [("top left", "above left"), ("left above", "above left"), ("under", "below"),
                                            ("bottom-right", "below right"), ("top", "above")])
def test_sides_said_in_other_words(written, meant):
    spec = rc.examples("laplace_force")["rod_on_rails"]
    draw = lambda side: rc.draw("laplace_force", {**spec, "style": {"F": {"position": side}}}, engine="latex").tikz   # noqa: E731
    assert draw(written) == draw(meant)


@pytest.mark.parametrize("text, name", [(r"$\dfrac{1}{t}$", "1/t"), (r"$\ln k$", "ln_k"), (r"$\mathrm{Zn \rightarrow Zn^{2+}}$", "Zn->Zn^2+")])
def test_names_that_can_be_read(text, name):
    assert symbol_name(text) == name


def test_a_filled_shape_takes_both_its_fill_and_its_outline():
    spec = {**rc.examples("pedigree")["albinism_genotypes"], "style": {"affected": {"fill": "black"}, "c_1": {"color": "red"}}}
    assert re.search(r"fill=black!85, draw=black.*draw=red, fill=black", rc.draw("pedigree", spec, engine="latex").tikz)
