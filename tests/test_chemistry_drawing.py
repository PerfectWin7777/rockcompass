"""Drawing of the chemistry and household electricity tools: both engines, variants, widths, labels, nothing hidden."""

import copy
import re

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.registry import get_tool
from rockcompass.tools import _physics

from .requests_chemistry import REQUESTS
from .test_electricity import changed, numbers, without_drawing
from .test_requests import squeezed

CHEMISTRY = ("titration", "acid_base_diagram", "reaction_kinetics", "energy_profile", "electrochemical_cell", "lab_apparatus", "stereochemistry")
HOUSE = ("wiring_diagram", "distribution_board", "electrical_plan")
CASES = [(t, n) for t in CHEMISTRY + HOUSE for n in rc.examples(t)]


def tikz(tool, spec):
    return get_tool(tool).to_tikz(rc.validate(tool, spec))


# ------------------------------------------------------------------ what people ask for

@pytest.mark.parametrize("request_", REQUESTS, ids=[f"{r.tool}-{r.text[:40]}" for r in REQUESTS])
def test_request(request_):
    if request_.error:
        with pytest.raises(SpecError) as caught:
            tikz(request_.tool, request_.spec)
        assert request_.error in str(caught.value)
        return
    source = squeezed(tikz(request_.tool, request_.spec))
    assert [t for t in request_.has if squeezed(t) not in source] == []
    assert [t for t in request_.hasnt if squeezed(t) in source] == []


def test_every_tool_has_at_least_ten_requests():
    for tool in CHEMISTRY + HOUSE:
        assert sum(r.tool == tool for r in REQUESTS) >= 10


# ------------------------------------------------------------------ variants

@pytest.mark.parametrize("tool,name", CASES)
def test_variants_draw_in_typst(tool, name):
    """Every example as a statement, without numbers, in black and white, in the other language."""
    pytest.importorskip("typst")
    spec = rc.examples(tool)[name]
    for change in ({"statement": True}, {"qualitative": True}, {"monochrome": True, "results": True},
                   {"language": "en" if spec.get("language") == "fr" else "fr", "title": "Été n° 1"}):
        figure = rc.draw(tool, {**copy.deepcopy(spec), **change}, engine="typst")
        assert figure.pdf().startswith(b"%PDF")


@pytest.mark.parametrize("tool,name", CASES)
def test_black_and_white_has_no_colour(tool, name):
    spec = {**copy.deepcopy(rc.examples(tool)[name]), "monochrome": True}
    spec.pop("style", None)                                                      # a colour asked for by name is kept
    source = rc.draw(tool, spec).tikz
    drawn = [line for line in source.splitlines() if not line.lstrip().startswith("rc ") and "tikzset" not in line]
    plain = re.sub(r"\{\$?[^{}]*\$?\};", "", "\n".join(drawn))                    # the words of the figure may name a colour
    assert not re.findall(r"\b(?:red|blue|green|teal|orange|violet|brown|yellow)!", plain)


@pytest.mark.parametrize("tool,name", CASES)
def test_eighty_millimetres(tool, name):
    pytest.importorskip("typst")
    figure = rc.draw(tool, rc.examples(tool)[name], engine="typst", print_width=80, font_size=9)
    figure.pdf()
    layout = figure.facts["layout"]
    assert layout["width_mm"] < 80.6 or layout["min_width_mm"] > 80      # or the figure says how wide it has to be
    assert not layout.get("crossed_labels") and not layout.get("overlaps")


# ------------------------------------------------------------------ the figure the other way round

def other_ways():
    """Each figure that can be turned, with the field that turns it."""
    for tool, name in CASES:
        spec = rc.examples(tool)[name]
        kind = (spec.get("scene") if isinstance(spec.get("scene"), dict) else {}).get("type", "")
        if tool == "lab_apparatus":
            yield tool, name, {"mirror": True}
        if tool == "wiring_diagram":
            yield tool, name, {"mirror": True}
            if spec.get("view") == "developed":
                yield tool, name, {"orientation": "vertical"}
                yield tool, name, {"orientation": "vertical", "mirror": True}
        if tool == "distribution_board" and spec.get("view") != "panel":
            yield tool, name, {"direction": "up"}
        if kind in ("pka_scale", "potential_scale"):
            yield tool, name, {"scene": {**spec["scene"], "direction": "down"}}


WAYS = [pytest.param(*case, id="-".join([case[0], case[1], *(k if k != "scene" else "down" for k in case[2])])) for case in other_ways()]


def words(source):
    """What is written on a figure, line by line."""
    return sorted(re.findall(r"^\\node\[.*?\] at \([^)]*\) (.*);$", source, re.M))


@pytest.mark.parametrize("tool,name,way", WAYS)
def test_a_figure_can_go_the_other_way(tool, name, way, monkeypatch):
    seen = {}
    done = _physics.Sketch.done

    def record(self):
        source = done(self)
        seen.update(crossed=self.crossed, texts=self.texts, box=self.bounds())
        return source

    monkeypatch.setattr(_physics.Sketch, "done", record)
    example = rc.examples(tool)[name]
    before, after = tikz(tool, copy.deepcopy(example)), tikz(tool, {**copy.deepcopy(example), **way})
    assert before != after
    assert words(before) == words(after)                                 # the same texts, none turned over or lost
    assert not re.search(r"[xy]?scale\s*=\s*-", after)
    assert seen["crossed"] == []
    boxes = [t.grow(-0.03) for t in seen["texts"]]
    assert [(a, b) for i, a in enumerate(boxes) for b in boxes[i + 1:] if a.x0 < b.x1 and b.x0 < a.x1 and a.y0 < b.y1 and b.y0 < a.y1] == []


@pytest.mark.parametrize("tool,name,way", WAYS)
def test_the_other_way_at_eighty_millimetres(tool, name, way):
    pytest.importorskip("typst")
    figure = rc.draw(tool, {**rc.examples(tool)[name], **way}, engine="typst", print_width=80, font_size=9)
    figure.pdf()
    layout = figure.facts["layout"]
    assert layout["width_mm"] < 80.6 or layout["min_width_mm"] > 80
    assert not layout.get("crossed_labels") and not layout.get("overlaps")


def test_turning_twice_gives_the_figure_back():
    from rockcompass.tools._turn import turned

    source = tikz("lab_apparatus", rc.examples("lab_apparatus")["reflux_french"])
    for way in ("mirror", "up", "quarter"):
        again = turned(turned(source, way), way)
        assert [re.sub(r"-?\d+\.?\d*", lambda m: f"{float(m.group()):.2f}", line) for line in again.split("\n") if "node" not in line] == \
            [re.sub(r"-?\d+\.?\d*", lambda m: f"{float(m.group()):.2f}", line) for line in source.split("\n") if "node" not in line]


# ------------------------------------------------------------------ labels

#: Labels at the end of their own line: axial and equatorial bonds, the carbon of a Fischer projection.
ON_A_LINE = {"stereochemistry": r"^(a|e|\$\\mathrm\{C\}\$)$"}


@pytest.mark.parametrize("tool,name", CASES)
def test_no_line_runs_through_a_label(tool, name, monkeypatch):
    crossed = []
    done = _physics.Sketch.done

    def record(self):
        source = done(self)
        crossed[:] = self.crossed
        return source

    monkeypatch.setattr(_physics.Sketch, "done", record)
    tikz(tool, copy.deepcopy(rc.examples(tool)[name]))
    allowed = ON_A_LINE.get(tool)
    assert [c for c in crossed if not (allowed and re.search(allowed, c))] == []


# ------------------------------------------------------------------ nothing hidden

@pytest.mark.parametrize("solved", [False, True], ids=["exercise", "solution"])
@pytest.mark.parametrize("tool,name", CASES)
def test_no_value_of_the_computation_is_missing_from_the_figure(tool, name, solved):
    """A datum that changes the results changes what the figure says, in the exercise as in its solution."""
    spec = copy.deepcopy(rc.examples(tool)[name])
    spec.update(statement=not solved, results=solved)
    t = get_tool(tool)

    def look(s):
        valid = rc.validate(tool, s)
        source = t.to_tikz(valid)
        return without_drawing(t.facts(valid)), source

    facts_, source = look(spec)
    hidden = []
    for path, value in numbers(spec):
        if path[-1] in ("width", "digits", "modules_per_row"):
            continue
        for factor in (1.13, 0.87):
            other = value * factor if isinstance(value, float) else value + (1 if factor > 1 else -1)
            try:
                new_facts, new_source = look(changed(spec, path, other))
            except (SpecError, ValueError):
                continue
            if new_facts != facts_ and new_source == source:
                hidden.append(".".join(map(str, path)))
            break
    assert hidden == []


@pytest.mark.parametrize("hostile", ["%", "$\\input{x}$", "\\input{x}", "}{", "é # &"])
@pytest.mark.parametrize("tool,place", [
    ("titration", lambda x: {"analyte": {"species": "HCl", "C": 0.1, "V": 10, "label": x}, "titrant": {"species": "NaOH", "C": 0.1}}),
    ("energy_profile", lambda x: {"type": "profile", "reactants": x, "activation_energy": 50, "enthalpy": -10}),
    ("lab_apparatus", lambda x: {"type": "reflux", "contents": x}),
    ("distribution_board", lambda x: {"circuits": [{"kind": "lighting", "name": x}]}),
    ("electrical_plan", lambda x: {"rooms": [{"name": "A", "x0": 0, "y0": 0, "x1": 4, "y1": 3}], "devices": [{"kind": "light", "room": "A", "ref": x[:12]}]}),
])
def test_a_text_cannot_break_the_figure(tool, place, hostile):
    pytest.importorskip("typst")
    try:
        figure = rc.draw(tool, place(hostile), engine="typst")
    except SpecError:
        return
    assert "\\input{" not in rc.draw(tool, place(hostile), engine="latex").tikz
    assert figure.pdf().startswith(b"%PDF")


def texts(value, path=()):
    """Paths of the texts of a specification."""
    if isinstance(value, dict):
        for k, v in value.items():
            yield from texts(v, path + (k,))
    elif isinstance(value, list):
        for k, v in enumerate(value):
            yield from texts(v, path + (k,))
    elif isinstance(value, str):
        yield path


@pytest.mark.parametrize("tool,name", CASES)
def test_no_text_of_a_specification_reaches_latex_as_a_command(tool, name):
    for path in texts(rc.examples(tool)[name]):
        for hostile in ("\\input{x}", "$\\input{x}$"):
            try:
                source = tikz(tool, changed(rc.examples(tool)[name], path, hostile))
            except SpecError:
                continue
            assert "\\input{" not in source, path


@pytest.mark.parametrize("symbol", ["a$b$", "$n$ and $x^2$", "$\\frac{1$", "50 % # &"])
def test_a_symbol_with_dollars_stays_one_formula(symbol):
    """The symbols of these two tools are written inside a longer formula."""
    for tool, spec in (("reaction_kinetics", {"type": "progress", "measurements": [[0, 1], [1, 0.6], [2, 0.3]], "symbol": symbol}),
                       ("energy_profile", {"type": "cycle", "start": "A", "end": "B", "direct": {"symbol": symbol}, "path": [
                           {"enthalpy": 10, "symbol": symbol}, {"enthalpy": -30}]})):
        for line in tikz(tool, spec).splitlines():
            assert line.replace("\\$", "").count("$") % 2 == 0 and "$$" not in line
            for formula in re.findall(r"\$([^$]*)\$", re.sub(r"\\[${}]", "", line)):
                assert formula.count("{") == formula.count("}")


# ------------------------------------------------------------------ several options together

@pytest.mark.parametrize("indicator", ["phenolphthalein", "methyl_orange", "bromocresol_green", "bromothymol_blue"])
def test_the_species_stand_clear_of_the_names_of_the_indicators(indicator, monkeypatch):
    boxes = []
    done = _physics.Sketch.done

    def record(self):
        source = done(self)
        boxes[:] = self.texts + self.extent
        return source

    monkeypatch.setattr(_physics.Sketch, "done", record)
    source = tikz("titration", {"type": "acid_base", "analyte": {"species": "CH3COOH", "concentration": 0.1, "volume": 10},
                                "titrant": {"species": "NaOH", "concentration": 0.1}, "indicators": [indicator], "show": {"species": True}})
    left = min(float(x) for x in re.findall(r"\\filldraw\[fill=(?:red|blue)!10, draw=black, thin\] \(([\d.]+),", source))
    names = [b for b in boxes if b.y0 > 0.1 and b.x0 > 5 and b.x1 > left - 2.5 and b.x0 < left - 0.2]
    assert names and all(b.x1 < left for b in names)


def switched_on(model):
    """Every yes-or-no option of a specification set to yes, except those that change the subject."""
    subject = {"statement", "qualitative", "monochrome", "legend", "opens_inside", "mirror", "corrected", "molten", "flip", "all_isomers", "column"}
    for name in type(model).model_fields:
        value = getattr(model, name)
        if hasattr(type(value), "model_fields"):
            switched_on(value)
        elif isinstance(value, bool) and name not in subject:
            object.__setattr__(model, name, True)
    return model


@pytest.mark.parametrize("width", [None, 9], ids=["usual", "narrow"])
@pytest.mark.parametrize("tool,name", CASES)
def test_all_the_options_together(tool, name, width, monkeypatch):
    seen = {}
    done = _physics.Sketch.done

    def record(self):
        source = done(self)
        seen.update(crossed=self.crossed, boxes=[(text, box.grow(-0.04)) for text, box in self.labels])
        return source

    monkeypatch.setattr(_physics.Sketch, "done", record)
    spec = copy.deepcopy(rc.examples(tool)[name])
    if width:
        spec["width"] = width
    get_tool(tool).to_tikz(switched_on(rc.validate(tool, spec)))
    boxes = seen["boxes"]
    assert [(a, b) for i, (a, p) in enumerate(boxes) for b, q in boxes[i + 1:]
            if p.x0 < q.x1 and q.x0 < p.x1 and p.y0 < q.y1 and q.y0 < p.y1] == []
    if width is None:
        allowed = ON_A_LINE.get(tool, r"^\$0\$$")                      # the zero of an axis touches the dashed line of the equivalence
        assert [c for c in seen["crossed"] if not re.search(allowed, c)] == []
