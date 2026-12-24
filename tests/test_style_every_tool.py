"""The look of every tool: each drawn element has a name, and that name hides and recolours it in both engines."""

import warnings

import pytest

import rockcompass as rc
from rockcompass import style as st
from rockcompass.registry import get_tool
from rockcompass.render import typst as typst_engine

TOOLS = rc.list_tools()
COLOR = "#12AB34"
#: How many elements of a figure are tried one by one.
SAMPLE = 14


def _examples(tool):
    """Two examples of a tool: the complete one, or the first, and another one."""
    examples = rc.examples(tool)
    names = sorted(examples, key=lambda n: (n != "complete", "statement" in n, n))
    return [(n, {k: v for k, v in examples[n].items() if k != "style" or isinstance(v, str)}) for n in names[:2]]


#: Tools whose elements are being named: they leave this list one by one.
NOT_YET = {"distribution_board", "electrical_plan", "electrochemical_cell", "reaction_kinetics", "stereochemistry", "wiring_diagram"}


def _draw(tool, spec, engine=None, **style):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return rc.draw(tool, spec, engine=engine, style=style or None)


CASES = [pytest.param(t, spec, id=f"{t}-{name}") for t in TOOLS for name, spec in _examples(t)]
FIRST = [pytest.param(t, _examples(t)[0][1], id=t) for t in TOOLS if t not in NOT_YET]


@pytest.mark.parametrize("tool, spec", [pytest.param(t, s, id=f"{t}-{n}") for t in TOOLS if t not in NOT_YET
                                        for n, s in rc.examples(t).items()])
def test_every_element_has_a_name(tool, spec, monkeypatch):
    unnamed = []
    record = st.Styling.record

    def spy(self, text=""):
        if not [n for n in self.stack if n not in st.GENERAL]:
            unnamed.append(text or "a shape")
        record(self, text)

    monkeypatch.setattr(st.Styling, "record", spy)
    _draw(tool, {k: v for k, v in spec.items() if k != "style" or isinstance(v, str)}, engine="latex")
    assert not unnamed, f"drawn without a name: {sorted(set(unnamed))[:8]}"


@pytest.mark.parametrize("tool, spec", CASES)
def test_the_names_change_nothing(tool, spec):
    figure_tool = get_tool(tool)
    model = figure_tool.validate(spec)
    write = figure_tool.to_tikz if figure_tool.own_tikz() else (lambda m: figure_tool.to_scene(m).tikz())
    with st.no_styling():
        plain = write(model)
    assert plain == st.drawn(lambda: write(figure_tool.validate(spec)))[0]


def _sample(tool, spec):
    names = [e.name for e in _draw(tool, spec, engine="latex").elements() if e.drawn]
    step = max(1, len(names) // SAMPLE)
    return names[::step]


def _source(tool, spec, engine, **style):
    figure = _draw(tool, spec, engine=engine, **style)
    return figure.typ if engine == "typst" else figure.tikz


@pytest.mark.parametrize("engine", ["latex", "typst"])
@pytest.mark.parametrize("tool, spec", FIRST)
def test_each_element_is_hidden_and_recoloured(tool, spec, engine):
    if engine == "typst" and not typst_engine.available():
        pytest.skip("needs the typst package")
    size = SAMPLE if engine == "latex" else SAMPLE // 3
    names = [e.name for e in _draw(tool, spec, engine="latex").elements() if e.drawn]
    base = _source(tool, spec, engine, all={"opacity": 1})
    same = [(name, look) for name in names[::max(1, len(names) // size)] for look in (False, {"color": COLOR})
            if _source(tool, spec, engine, all={"opacity": 1}, **{name: look}) == base]
    assert not same, f"these looks change nothing: {same}"


@pytest.mark.parametrize("tool, spec", FIRST)
def test_the_whole_figure_can_be_hidden(tool, spec):
    figure = _draw(tool, spec, engine="latex", all=False)
    left = list(_visible(figure))
    assert not left, left[:5]


def _visible(figure):
    scene = figure.scene() if callable(figure.scene) else figure.scene
    if scene is None:
        return
    stack = [scene]
    while stack:
        items = getattr(stack.pop(), "items", [])
        for item in items:
            content = getattr(item, "content", None)
            if isinstance(content, str) and content.startswith("\\phantom{"):
                continue
            if hasattr(item, "items"):
                stack.append(item)
            elif getattr(item, "command", "") in ("draw", "fill", "filldraw") and "opacity=0" not in item.options:
                yield item
            elif isinstance(content, str) and content.strip() and "opacity=0" not in item.options.replace(" ", ""):
                yield item
