"""The public Python API."""

import os
import warnings
from typing import Any, Callable, Dict, List, Mapping, Optional, Set, Union

from pydantic import BaseModel

from .errors import LatexNotFoundError, RockCompassError, RockCompassWarning, SpecError, TypstNotFoundError
from .render.escape import has_arabic
from .render.latex import find_engine
from .drafting.scales import capped_scales, layout_context
from .figure import Figure
from .layout import Layout, fit, resolve, split_spec
from .registry import all_tools, get_tool
from .style import Element, Style, Styling, drawn, split_style, undrawn_names, unknown_message, unknown_names
from .scene import Scene
from .scene.reader import TikzReadError, from_tikz
from .words import locale_context

SpecInput = Union[Mapping[str, Any], str, BaseModel]
LayoutInput = Union[Layout, Mapping[str, Any], str, None]
StyleInput = Union[Style, Mapping[str, Any], str, None]


ENGINE_VARIABLE = "ROCKCOMPASS_ENGINE"


def latex_available() -> bool:
    """Whether a LaTeX engine can be found (``ROCKCOMPASS_LATEX`` set counts as asking for LaTeX)."""
    if os.environ.get("ROCKCOMPASS_LATEX"):
        return True
    try:
        find_engine()
        return True
    except LatexNotFoundError:
        return False


def typst_available() -> bool:
    from .render.typst import available

    return available()


def resolve_engine(engine: Optional[str] = None) -> Optional[str]:
    """The engine to use: the argument, else ``ROCKCOMPASS_ENGINE``, else LaTeX (or Typst
    when it is installed and no LaTeX engine is).

    Returns ``"typst"`` for the Typst engine, or the LaTeX engine's name
    (``None`` meaning the default LaTeX engine). ``"latex"`` asks for the
    default LaTeX engine.
    """
    wanted = engine if engine is not None else os.environ.get(ENGINE_VARIABLE, "")
    wanted = (wanted or "").strip()
    if not wanted:
        # LaTeX by default; Typst when it is installed and no LaTeX engine is
        return "typst" if not latex_available() and typst_available() else None
    if wanted.lower() == "latex":
        return None
    if wanted.lower() == "typst":
        return "typst"
    return wanted


def draw(
    tool: str,
    spec: SpecInput,
    engine: Optional[str] = None,
    layout: LayoutInput = None,
    *,
    print_width: Union[str, float, None] = None,
    font_size: Union[str, float, None] = None,
    profile: LayoutInput = None,
    style: StyleInput = None,
    theme: StyleInput = None,
) -> Figure:
    """Validate a specification and return the figure it describes.

    Args:
        tool: tool name or alias, for example ``"circuit"`` or ``"variation"``.
        spec: the specification, as a dict, a JSON string or a pydantic model.
            It may hold a ``"layout"`` object (see :class:`~rockcompass.Layout`).
        engine: ``"typst"`` for the Typst engine (needs
            ``pip install "rockcompass-core[typst]"``), ``"latex"`` for the default
            LaTeX engine, or a LaTeX engine by name (``"pdflatex"``,
            ``"lualatex"``...). When omitted, the ``ROCKCOMPASS_ENGINE``
            environment variable decides; else LaTeX is the default, or Typst
            when it is installed and no LaTeX engine is. A tool that
            has no Typst version yet is drawn with LaTeX, with a warning.
        layout: print layout, as a :class:`~rockcompass.Layout`, a dict, a
            JSON text or the path of a JSON file: ``print_width`` (width of
            the exported file) and ``font_size`` (size of the normal text).
            Only the geometry follows the width; text, lines and arrow tips
            keep their size.
        print_width, font_size: the same two settings, given directly. They
            win over ``layout``.
        profile: a layout used for the settings that neither the call nor the
            specification give (a book's profile, for instance).
        style: how the elements of the figure look, by name (see
            :mod:`rockcompass.style`): ``{"force": "blue", "text": {"size": 9}}``.
            It wins over the ``"style"`` of the specification.
        theme: a style kept for many figures, as a dict, the path of a JSON
            file or a built-in name (``"mono"``, ``"mute"``, ``"symbols"``,
            ``"blanks"``). The styles above win over it, and the names that a
            figure does not have are ignored.

    Raises:
        ToolNotFoundError: the tool does not exist.
        SpecError: the specification (or the layout) is invalid; the message
            lists every problem.

    Example:
        >>> import rockcompass as rc
        >>> fig = rc.draw("sign", {"x_values": ["-\\\\infty", "2", "+\\\\infty"],
        ...     "lines": [{"label": "x-2", "contents": ["-", "+"], "separators": ["", "z", ""]}]})
        >>> fig.save("sign.png")  # doctest: +SKIP
        >>> rc.draw("sign", spec, print_width="80mm", font_size=9)  # doctest: +SKIP
    """
    figure_tool = get_tool(tool)
    spec, spec_layout = split_spec(spec)
    spec, spec_style = split_style(figure_tool, spec)
    look = Style.from_any(style).over(spec_style).over(Style.from_any(theme, strict=False))
    direct = {name: value for name, value in (("print_width", print_width), ("font_size", font_size))
              if value is not None}
    call = Layout.from_any(layout)
    if direct:
        call = Layout.from_any(direct).over(call)
    chosen_layout = resolve(call, spec_layout, Layout.from_any(profile))
    validated = figure_tool.validate(spec)
    chosen = resolve_engine(engine)
    if chosen_layout is None:
        return _checked(_build(figure_tool, validated, chosen, style=look))

    def build(model: Any, scale: float = 1.0, scale_cap: Optional[int] = None, stacked: bool = False) -> Figure:
        return _build(figure_tool, model, chosen, font_size=chosen_layout.font_size, scale=scale,
                      scale_cap=scale_cap, stacked=stacked, style=look)

    figure = fit(figure_tool, validated, chosen_layout, build)
    figure.layout = chosen_layout
    return _checked(figure)


def _checked(figure: Figure) -> Figure:
    """The figure, once every name of its style is known to be one of its elements."""
    style = figure.style
    if style is None or not style.asked:
        return figure
    known = figure._styling.known()
    if unknown_names(style, known):
        known |= _other_names(figure.tool, figure.spec)
        bad = unknown_names(style, known)
        if bad:
            raise SpecError(unknown_message(figure.tool, bad, known))
    if not getattr(figure.spec, "statement", False):
        for name in undrawn_names(style, figure._styling):
            warnings.warn(f"The style gives a look to '{name}', which this figure does not draw: "
                          f'add "show": true to it.', RockCompassWarning, stacklevel=3)
    return figure


def _other_names(tool: str, spec: Any) -> Set[str]:
    """The names of the figure without its style (which may hide a group), and as an exercise or as its solution."""
    figure_tool = get_tool(tool)
    write = figure_tool.to_tikz if figure_tool.own_tikz() else figure_tool.to_scene
    fields = type(spec).model_fields
    others = [spec]
    if "statement" in fields:
        others.append(spec.model_copy(update={"statement": not spec.statement}))
    full = {"statement": False, "qualitative": False, "results": True}
    others.append(spec.model_copy(update={k: v for k, v in full.items() if k in fields and type(getattr(spec, k)) is bool}))
    names: Set[str] = {"title"} | ({"results"} if "results" in fields else set())
    for other in others:
        try:
            names |= drawn(lambda other=other: write(other))[1].known()
        except RockCompassError:
            pass
    return names


def elements(tool: str, spec: SpecInput) -> List[Element]:
    """The elements of a figure that a ``"style"`` can name, with their groups and the texts they write."""
    return draw(tool, spec, engine="latex").elements()


def _build(
    figure_tool: Any,
    validated: Any,
    chosen: Optional[str],
    font_size: Optional[float] = None,
    scale: float = 1.0,
    scale_cap: Optional[int] = None,
    stacked: bool = False,
    style: Optional[Style] = None,
) -> Figure:
    """Draw a validated specification with one engine, font size, picture scale and drawing scale cap."""
    with capped_scales(scale_cap) as drawing_scales, layout_context(scale, font_size, stacked), locale_context(validated):
        own_tikz = figure_tool.own_tikz()
        tikz, active = None, Styling(style)
        if own_tikz or not figure_tool.has_scene():
            tikz, active = drawn(lambda: figure_tool.to_tikz(validated), style)
        scene: Any = None
        wanted_typst = chosen == "typst"
        reason = "the tool has no Typst version"
        if figure_tool.reads_tikz:
            scene = _tikz_scene(tikz)
            if chosen == "typst":
                try:
                    scene = scene(strict=True)
                except TikzReadError as exc:
                    warnings.warn(
                        f"The tool '{figure_tool.name}' drew TikZ that the Typst engine cannot read yet "
                        f"({exc}): it is drawn with LaTeX.",
                        RockCompassWarning,
                        stacklevel=3,
                    )
                    chosen, scene, reason = None, _tikz_scene(tikz), str(exc)
        elif figure_tool.has_scene():
            try:
                scene, active = drawn(lambda: figure_tool.to_scene(validated), style)
                if tikz is not None and (active.style.looks or active.style.lists):      # both engines draw the looks asked for
                    tikz = scene.tikz()
            except TikzReadError as exc:
                if chosen == "typst":
                    warnings.warn(
                        f"The tool '{figure_tool.name}' cannot draw this figure with Typst ({exc}): "
                        "it is drawn with LaTeX.",
                        RockCompassWarning,
                        stacklevel=3,
                    )
                chosen, scene, reason = None, None, str(exc)
    if chosen == "typst" and scene is None:
        warnings.warn(
            f"The tool '{figure_tool.name}' has no Typst version yet: it is drawn with LaTeX.",
            RockCompassWarning,
            stacklevel=3,
        )
        chosen = None
    source = tikz if tikz is not None else (scene.tikz() if scene is not None and not callable(scene) else "")
    if chosen != "typst" and has_arabic(source):
        chosen, scene = _arabic_engine(figure_tool, chosen, tikz, scene)
    if chosen == "typst":
        from .render.typst import available

        if not available():
            raise TypstNotFoundError('The Typst engine needs the typst package: pip install "rockcompass-core[typst]"')
    figure = Figure(
        tool=figure_tool.name,
        spec=validated,
        tikz=tikz if tikz is not None else scene.tikz(),
        facts=figure_tool.facts(validated),
        engine=chosen,
        scene=scene,
        font_size=font_size,
        layout_scale=scale,
    )
    figure._drawing_scales = list(drawing_scales)
    figure.style, figure._styling = style, active
    if wanted_typst and chosen is None:
        figure._latex_reason = (
            f"This '{figure_tool.name}' figure can only be drawn with LaTeX ({reason}), and no LaTeX "
            "engine is installed. Install one with `pip install rockcompass` (Tectonic included) or "
            "`rockcompass setup --install`.")
    return figure


def _arabic_engine(figure_tool: Any, chosen: Optional[str], tikz: Optional[str], scene: Any) -> Any:
    """The engine for a figure with Arabic labels, which pdfLaTeX and Tectonic cannot write.

    Typst when it is installed and the tool has a Typst version, else LuaLaTeX.
    """
    import shutil

    from .render.typst import available

    if chosen is not None and "lualatex" in chosen.lower():
        return chosen, scene
    if chosen is not None:
        raise LatexNotFoundError(
            f"The figure has Arabic labels, which {chosen} cannot write. Draw it with engine='typst' "
            '(pip install "rockcompass-core[typst]") or engine=\'lualatex\'.')
    if available():
        built = scene
        if callable(built):
            try:
                built = built(strict=True)
            except TikzReadError:
                built = None
        if built is not None:
            warnings.warn(f"The '{figure_tool.name}' figure has Arabic labels: it is drawn with Typst.",
                          RockCompassWarning, stacklevel=4)
            return "typst", built
    if shutil.which("lualatex"):
        warnings.warn(f"The '{figure_tool.name}' figure has Arabic labels: it is drawn with LuaLaTeX.",
                      RockCompassWarning, stacklevel=4)
        return "lualatex", scene
    raise LatexNotFoundError(
        "The figure has Arabic labels, which pdfLaTeX and Tectonic cannot write. Install the Typst engine "
        '(pip install "rockcompass-core[typst]") or LuaLaTeX (part of TeX Live and MiKTeX).')


def _tikz_scene(tikz: str) -> Callable[..., Any]:
    """The scene read from a tool's TikZ, built when first needed (``None`` if it cannot be read)."""

    def build(strict: bool = False) -> Optional[Scene]:
        try:
            return from_tikz(tikz)
        except TikzReadError:
            if strict:
                raise
            return None

    return build


def validate(tool: str, spec: SpecInput) -> BaseModel:
    """Check a specification without drawing it. Returns the validated model.

    A ``"layout"`` or a ``"style"`` in the specification is checked too (the
    names of a style are checked by :func:`draw`, which knows the elements).
    """
    spec, _ = split_spec(spec)
    figure_tool = get_tool(tool)
    spec, _ = split_style(figure_tool, spec)
    return figure_tool.validate(spec)


def guide(tool: str) -> str:
    """The guide of a tool (Markdown)."""
    return get_tool(tool).guide()


def schema(tool: str) -> Dict[str, Any]:
    """The JSON Schema of a tool's specification."""
    return get_tool(tool).json_schema()


def examples(tool: str) -> Dict[str, Dict[str, Any]]:
    """The example specifications shipped with a tool, by name."""
    return get_tool(tool).examples()


def describe_tools() -> List[Dict[str, Any]]:
    """Name, aliases, domain and summary of every tool."""
    return [
        {
            "name": t.name,
            "aliases": list(t.aliases),
            "domain": t.domain,
            "summary": t.summary,
            "examples": t.example_names(),
        }
        for t in all_tools()
    ]
