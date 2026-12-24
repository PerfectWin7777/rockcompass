"""What a figure must keep legible: marks inside a filled shape, names beside lines and not on them."""

import math
import re

import pytest

import rockcompass as rc
from rockcompass.drafting.drawing import text_size


def tikz(tool, example="complete", spec=None, **style):
    spec = dict(spec or rc.examples(tool)[example])
    spec["style"] = {**spec.get("style", {}), **style}
    return rc.draw(tool, spec, engine="latex").tikz


def lines(out, *patterns):
    return [line for line in out.splitlines() if all(p in line for p in patterns)]


def at(line):
    x, y = re.search(r"at \((-?[\d.]+),(-?[\d.]+)\)", line).groups()
    return float(x), float(y)


# -- a colour inside a shape does not swallow what is drawn in it ------------------------------------

def test_the_direction_of_a_current_shows_in_a_coloured_wire():
    out = tikz("magnetic_field", wires={"fill": "magenta"})
    assert len(lines(out, "fill=magenta", "circle")) == 2
    dots = lines(out, r"\fill[", "circle (0.054)")
    assert len(dots) == 2 and not any("magenta" in line for line in dots)


def test_a_current_going_away_keeps_its_cross():
    spec = rc.examples("magnetic_field")["opposite_wires_field"]
    marks = lambda out: len(lines(out, r"\draw[", "--"))   # noqa: E731
    assert marks(tikz("magnetic_field", spec=spec, wires={"fill": "magenta"})) == marks(tikz("magnetic_field", spec=spec))


@pytest.mark.parametrize("tool, element", [("climate_chart", "frame"), ("stereonet", "outer_circle"),
                                           ("rose_diagram", "outer_circle"), ("school_map", "frame")])
def test_the_ground_of_a_frame_goes_under_the_figure(tool, element):
    out = tikz(tool, **{element: {"fill": "magenta"}})
    drawing = [line for line in out.splitlines() if re.match(r"\s*\\(draw|fill|filldraw|node|path)\b", line)]
    assert "magenta" in drawing[0] and not any("fill=magenta" in line for line in drawing[1:])


@pytest.mark.parametrize("tool, element", [("wiring_diagram", "X_1"), ("building_section", "ring_beam"),
                                           ("lab_apparatus", "heating_mantle")])
def test_no_mark_is_painted_in_the_colour_of_its_shape(tool, element):
    """A solid mark (``\\fill``) smaller than its shape keeps a colour of its own when the shape is filled."""
    seen = 0
    for name, spec in rc.examples(tool).items():
        names = {e.name for e in rc.elements(tool, spec)}
        if element not in names:
            continue
        before = tikz(tool, name)
        after = tikz(tool, name, **{element: {"fill": "magenta"}})
        seen += 1
        small = re.compile(r"\\fill\[([^\]]*)\].*circle \((?:0\.0\d+)\)")
        assert len(small.findall(before)) == len(small.findall(after))
        assert not any("magenta" in found for found in small.findall(after)), (tool, name)
    assert seen


# -- names beside lines ------------------------------------------------------------------------------

def test_a_weight_leaves_a_short_edge_whole():
    weight = lines(tikz("graph"), "{$5$}")[0]
    assert "anchor=" in weight and "fill=white" not in weight


def test_the_middle_of_a_side_is_named_beside_the_side():
    out = tikz("geometry2d")
    for name in ("$I$", "$J$"):
        node = lines(out, r"\node", "{" + name + "}")[0]
        assert not re.search(r"anchor=(south|north|east|west)\b", node)       # turned away from the side


def test_a_graduation_moves_off_the_curve():
    out = tikz("plot")
    x, y = at(next(line for line in lines(out, r"\node", "{$-2$}") if "anchor=north" in line))
    w, h = text_size("$-2$", r"\small")
    curve = max(lines(out, "controls"), key=len)
    ends = [tuple(map(float, p)) for p in re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", curve)]
    assert len(ends) > 50
    assert not any(x - w / 2 < a < x + w / 2 and y - 0.25 < b < y for a, b in ends)


def test_the_ground_level_stands_clear_of_the_depth_dimension():
    for name, spec in rc.examples("foundation_section").items():
        for line in lines(tikz("foundation_section", name), r"\node", "{NGL}"):
            x, y = at(line)
            w, h = text_size("NGL")
            x0 = x - w if "east" in line else x
            for other in lines(tikz("foundation_section", name), r"\draw", "rc dim"):
                points = [tuple(map(float, p)) for p in re.findall(r"\((-?[\d.]+),\s*(-?[\d.]+)\)", other)]
                for a, b in zip(points, points[1:]):
                    if abs(a[0] - b[0]) < 1e-6 and x0 < a[0] < x0 + w:
                        assert max(a[1], b[1]) < y or min(a[1], b[1]) > y + h, name


@pytest.mark.parametrize("tool", ["stratigraphic_log", "cross_section", "pedigree"])
def test_legends_are_neither_justified_nor_hyphenated(tool):
    assert all("align=flush left" in line for line in lines(tikz(tool), r"\node", "text width", "anchor=west"))


def test_the_apex_of_a_development_is_not_on_its_angle():
    out = tikz("sheet_metal")
    x, y = at(lines(out, r"\node", "{S}")[0])
    top = y + text_size("S")[1]
    arcs = [float(r) for r in re.findall(r"radius=([\d.]+)", "\n".join(lines(out, r"\draw", "rc thin", "arc")))]
    assert all(r > top - y for r in arcs)


# -- points of a triangle, leaders of a plate -----------------------------------------------------------

def test_the_names_of_the_points_avoid_the_numbers_of_the_fields():
    spec = {k: v for k, v in rc.examples("ternary")["qapf_granitoids"].items()}
    spec["points"] = [{k: v for k, v in p.items() if k != "position"} for p in spec["points"]]
    out = tikz("ternary", spec=spec)
    names = [line for line in lines(out, r"\node", r"\bfseries") if re.search(r"\{[GTMDSN]\d\}", line)]
    numbers = [at(line) for line in lines(out, r"\node", r"\scriptsize", "text=black!80")]
    assert len(names) == 8 and len(numbers) > 20
    first = next(line for line in names if "{G1}" in line)
    x, y = at(first)
    w = text_size("G1", r"\scriptsize")[0]
    x0 = x - w if "east" in first else x
    assert not any(x0 - 0.05 < nx < x0 + w + 0.05 and abs(ny - y) < 0.2 for nx, ny in numbers)


def test_a_place_asked_for_is_kept():
    spec = {"template": "qapf_plutonic", "points": [{"label": "G1", "values": [34, 38, 28, 0], "position": "above right"}]}
    assert "anchor=south west" in lines(tikz("ternary", spec=spec), "{G1}", r"\node[")[0]


def test_the_leader_of_a_bore_goes_between_the_holes():
    spec = rc.examples("mechanical_drawing")["flange_section"]
    out = tikz("mechanical_drawing", "flange_section")
    holes = [tuple(map(float, m)) for m in re.findall(r"\((-?[\d.]+),\s*(-?[\d.]+)\) circle", out)]
    ends = [at(line) for line in lines(out, r"\node", "bore") + lines(out, r"\node", " holes ")]
    assert len(ends) == 2 and spec
    for end in ends:
        leader = next(line for line in lines(out, r"\draw", "--") if f"{end[0]:g}," in line and f",{end[1]:g})" in line.replace(" ", ""))
        a, b = [tuple(map(float, p)) for p in re.findall(r"\((-?[\d.]+),\s*(-?[\d.]+)\)", leader)][:2]
        dx, dy = b[0] - a[0], b[1] - a[1]
        near = 0
        for x, y in holes:
            t = max(0.0, min(1.0, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy)))
            near += math.hypot(x - a[0] - t * dx, y - a[1] - t * dy) < 0.15
        assert near <= 1


# -- the same colour in both engines -------------------------------------------------------------------

def test_a_transparent_cyan_keeps_the_shade_that_latex_gives_it():
    from rockcompass.scene.options import mix
    from rockcompass.scene.typst import Writer

    write = lambda alpha: Writer._color(None, mix("cyan!20"), alpha)   # noqa: E731
    assert write(1.0) == "cmyk(20%, 0%, 0%, 0%)"
    assert write(0.6) == "rgb(cmyk(20%, 0%, 0%, 0%)).transparentize(40%)"


# -- a colour goes under the pattern that says what a thing is made of --------------------------------

def _marks(out):
    """The marks of a pattern: dots and strokes, without the grounds."""
    return [line.strip() for line in out.splitlines()
            if re.search(r"\\fill(\[[^\]]*\])? .*circle \(0?\.0\d+\)|\\draw\[[^\]]*(line width=0\.\d+pt|rc thin)[^\]]*\] .*--", line)]


@pytest.mark.parametrize("tool, example, element", [
    ("stratigraphic_log", "complete", "sandstone"), ("stratigraphic_log", "complete", "conglomerate"),
    ("cross_section", "complete", "sandstone"), ("cross_section", "complete", "limestone"),
    ("foundation_section", "complete", "footing"), ("steel_profile", "complete", "all"),
    ("laplace_force", "barlow_wheel", "field_symbols"), ("induction", "loop_statement_french", "field_symbols")])
def test_a_coloured_thing_keeps_its_pattern(tool, example, element):
    spec = {k: v for k, v in rc.examples(tool)[example].items() if k != "style"}
    before = _marks(tikz(tool, spec=spec))
    after = _marks(tikz(tool, spec=spec, **{element: {"fill": "magenta"}}))
    dots = [line for line in before if line.startswith(r"\fill")]
    assert before and len(after) >= len(before)
    assert [line for line in after if line in dots] == dots                 # as they were


def test_the_legend_shows_the_pattern_of_a_coloured_rock():
    for tool in ("stratigraphic_log", "cross_section"):
        out = tikz(tool, spec={k: v for k, v in rc.examples(tool)["complete"].items() if k != "style"},
                   sandstone={"fill": "magenta"})
        legend = out[out.index("Legend"):]
        swatch = legend[legend.index("magenta"):]
        assert swatch.index(r"\fill[black") < swatch.index("Sandstone") and "magenta" not in swatch[8:swatch.index("Sandstone")]


def test_a_rock_without_colours_takes_the_one_asked_for():
    spec = {k: v for k, v in rc.examples("stratigraphic_log")["complete"].items() if k != "style"}
    assert "magenta" in tikz("stratigraphic_log", spec={**spec, "colors": False}, sandstone={"fill": "magenta"})


@pytest.mark.parametrize("tool, example, element, pattern", [
    ("building_section", "complete", "slab", "pattern=dots"),
    ("building_section", "timber_floor_insulated", "insulation", "pattern=north east lines"),
    ("timing_diagram", "complete", "unknown_state", "pattern=north east lines"),
    ("sign", "hatched_domain", "sign_2", "pattern=north west lines")])
def test_a_hatching_stays_over_the_colour(tool, example, element, pattern):
    out = tikz(tool, example, **{element: {"fill": "magenta"}})
    assert out.index("magenta") < out.index(pattern) and "magenta" not in out[out.rindex(pattern):]     # nor over it
    gone = tikz(tool, example, **{element: {"fill": "none"}})
    assert gone.count(pattern) < out.count(pattern)


def test_the_colour_of_a_contact_does_not_cover_the_pluton():
    out = tikz("cross_section", "unconformity_pluton_dyke", contacts={"fill": "magenta"})
    assert "magenta" not in out


def test_a_lens_does_not_take_the_colour_of_its_bed():
    out = tikz("stratigraphic_log", "fluvial_fining_upward", mudstone={"fill": "magenta"})
    lens = lines(out, r"\fill[black]", "rectangle")
    assert lens and "magenta" in out
    own = tikz("stratigraphic_log", "fluvial_fining_upward", mudstone={"fill": "magenta"}, coal={"fill": "cyan"})
    assert len(lines(own, "cyan", "rectangle")) >= len(lens)


def _mixture(mix, colors=True, **style):
    """A layer of limestone and marl, and the commands of its column, without the legend."""
    out = tikz("stratigraphic_log", spec={"layers": [
        {"thickness": 5, "lithology": "sandstone"},
        {"thickness": 10, "lithology": "limestone", "secondary": "marl", "mix": mix, "name": "Platform"}],
        "colors": colors, "show": {"legend": False}}, **style)
    return [line.strip() for line in out.splitlines()]


def _grounds(out):
    """The colours under the patterns, from the bottom to the top."""
    return [m.group(1).split("fill=")[-1] for line in out for m in re.finditer(r"\\fill\[([^\]]*)\][^;]*rectangle", line)]


@pytest.mark.parametrize("mix", ["interbedded", "lenses", "nodules"])
def test_the_colour_of_a_rock_stays_out_of_the_one_mixed_with_it(mix):
    before = _grounds(_mixture(mix))
    main, second = before[1], before[-1]
    assert main != second
    after = _grounds(_mixture(mix, limestone={"fill": "magenta"}))
    assert after == ["magenta" if color == main else color for color in before]
    after = _grounds(_mixture(mix, marl={"fill": "cyan"}))
    assert after == ["cyan" if color == second else color for color in before]
    after = _grounds(_mixture(mix, limestone={"fill": "magenta"}, marl={"fill": "cyan"}))
    assert after == [{main: "magenta", second: "cyan"}.get(color, color) for color in before]


def test_the_name_of_a_layer_colours_all_its_beds():
    assert set(_grounds(_mixture("interbedded", Platform={"fill": "magenta"}))[1:]) == {"magenta"}
    both = _grounds(_mixture("interbedded", Platform={"fill": "magenta"}, marl={"fill": "cyan"}))
    assert both[1:] == ["magenta"] + ["magenta", "cyan"] * (len(both[2:]) // 2)


def test_a_white_rock_hides_the_colour_of_the_one_mixed_with_it():
    grounds = _grounds(_mixture("interbedded", colors=False, limestone={"fill": "magenta"}))
    assert grounds == ["magenta"] + ["magenta", "white"] * (len(grounds) // 2)


@pytest.mark.parametrize("mix", ["mixed", "interbedded", "lenses", "nodules"])
def test_the_symbols_of_two_mixed_rocks_are_apart(mix):
    marks = len(_marks("\n".join(_mixture(mix))))
    kept = {rock: len(_marks("\n".join(_mixture(mix, **{rock: False})))) for rock in ("limestone", "marl")}
    neither = len(_marks("\n".join(_mixture(mix, limestone=False, marl=False))))
    assert all(neither < n < marks for n in kept.values())                  # the one left is all there
    assert sum(kept.values()) == marks + neither
    for rock in kept:
        red = [line for line in _marks("\n".join(_mixture(mix, **{rock: {"color": "red"}}))) if "red" in line]
        assert len(red) == marks - kept[rock]


def test_the_symbols_of_a_rock_follow_its_style_in_a_section():
    for example, rock in (("complete", "sandstone"), ("unconformity_pluton_dyke", "granite")):
        spec = {k: v for k, v in rc.examples("cross_section")[example].items() if k != "style"}
        before = _marks(tikz("cross_section", spec=spec))
        hidden = _marks(tikz("cross_section", spec=spec, **{rock: False}))
        red = tikz("cross_section", spec=spec, **{rock: {"color": "red"}})
        assert len(hidden) < len(before) and len(_marks(red)) == len(before)
        section = red[:red.index("Legend")]
        assert sum("red" in line for line in _marks(section)) == len(before) - len(hidden) - \
            sum("red" in line for line in _marks(red[red.index("Legend"):]))
