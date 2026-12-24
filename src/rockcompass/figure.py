"""The Figure object returned by :func:`rockcompass.draw`."""

from pathlib import Path
from typing import TYPE_CHECKING, Any, Callable, Dict, List, Optional, Union

from .errors import LatexNotFoundError, OutputFormatError
from .render.latex import compile_pdf
from .render.colors import with_definitions
from .render.escape import has_arabic
from .render.preamble import PREAMBLE, build_document
from .render.raster import pdf_to_png
from .render.vector import pdf_to_svg

if TYPE_CHECKING:  # pragma: no cover
    from .layout import Layout
    from .scene import Scene


class Figure:
    """A figure: its source, the specification it came from, and its renderings.

    Nothing is compiled until an output is asked for. The PDF is compiled once
    and reused for every later export.

    Attributes:
        tool: name of the tool that drew the figure.
        spec: the validated specification.
        tikz: the LaTeX body of the figure (without preamble).
        facts: values computed from the specification by the tool.
        engine: ``"typst"`` for the Typst engine; otherwise the LaTeX engine
            (``None`` for the default one).
        scene: the engine-neutral scene, for tools that describe their
            figures as scenes (``None`` otherwise).
    """

    def __init__(
        self,
        tool: str,
        spec: Any,
        tikz: str,
        facts: Optional[Dict[str, Any]] = None,
        engine: Optional[str] = None,
        scene: Union["Scene", Callable[[], Optional["Scene"]], None] = None,
        font_size: Optional[float] = None,
        layout_scale: float = 1.0,
    ) -> None:
        self.tool = tool
        self.spec = spec
        self.tikz = with_definitions(tikz)
        self.facts = dict(facts or {})
        self.engine = engine
        self._scene = scene
        #: Size of the normal text in pt (``None``: 10 pt, the default).
        self.font_size = font_size
        #: Scale applied to the picture's coordinates (not to its text or lines) to meet a print width.
        self.layout_scale = layout_scale
        #: The :class:`~rockcompass.Layout` the figure was drawn with, if any.
        self.layout: Optional["Layout"] = None
        self._drawing_scales: List[float] = []
        #: The :class:`~rockcompass.style.Style` the figure was drawn with, if any.
        self.style: Any = None
        self._styling: Any = None
        #: The figure has Arabic labels: its LaTeX needs LuaLaTeX (babel, Amiri); Typst writes them as they are.
        self.arabic = has_arabic(tikz)
        self._pdf: Optional[bytes] = None
        #: Why this figure, asked of Typst, needs LaTeX (for the error when no LaTeX is installed).
        self._latex_reason: Optional[str] = None
        self._typ: Optional[str] = None
        if self.uses_typst and (scene is None or callable(scene)):
            raise ValueError("A figure drawn by the Typst engine needs its scene.")

    @property
    def scene(self) -> Optional["Scene"]:
        """The engine-neutral scene (built on first use when the tool reads it from its TikZ)."""
        if callable(self._scene):
            self._scene = self._scene()
        return self._scene

    @scene.setter
    def scene(self, value: Optional["Scene"]) -> None:
        self._scene = value

    @property
    def uses_typst(self) -> bool:
        """Whether the figure is rendered by the Typst engine."""
        return (self.engine or "").lower() == "typst"

    def elements(self) -> List[Any]:
        """The elements that a ``"style"`` can name: their name, their groups, the texts they write.

        ``drawn`` is false for one that the figure leaves out, which
        ``{"style": {name: true}}`` draws.
        """
        return list(self._styling.elements.values()) if self._styling is not None else []

    # -- sources ---------------------------------------------------------
    def _preamble(self) -> Optional[str]:
        """The LaTeX preamble with the layout's font size and scale, or ``None`` for the default one."""
        from .layout import latex_preamble

        preamble = latex_preamble(PREAMBLE, self.font_size, self.layout_scale, arabic=self.arabic)
        return None if preamble is PREAMBLE else preamble

    def latex(self) -> str:
        """A complete, standalone LaTeX document for the figure."""
        preamble = self._preamble()
        return build_document(self.tikz) if preamble is None else build_document(self.tikz, preamble)

    def typ(self) -> str:
        """A complete, standalone Typst document for the figure.

        Available for tools that describe their figures as scenes, whatever
        engine the figure was drawn with.
        """
        if self.scene is None:
            raise OutputFormatError(
                f"The tool '{self.tool}' has no Typst version yet: draw it with the LaTeX engine."
            )
        if self._typ is None:
            if self.font_size is None and self.layout_scale == 1.0:
                self._typ = self.scene.typst()
            else:
                from .scene.typst import write_typst_document

                self._typ = write_typst_document(self.scene, scale=self.layout_scale, font_size=self.font_size)
        return self._typ

    # -- renderings ------------------------------------------------------
    def pdf(self) -> bytes:
        """The figure as a one-page PDF, cropped to the drawing."""
        if self._pdf is None:
            if self.uses_typst:
                from .render.typst import compile_typst

                self._pdf = compile_typst(self.typ(), "pdf")
            else:
                try:
                    self._pdf = compile_pdf(self.tikz, engine=self.engine, preamble=self._preamble())
                except LatexNotFoundError as exc:
                    if self._latex_reason:
                        raise LatexNotFoundError(self._latex_reason) from exc
                    raise
        return self._pdf

    def png(self, dpi: int = 300, padding: int = 0, transparent: bool = False) -> bytes:
        """The figure as PNG bytes.

        Args:
            dpi: resolution (the longest side is capped at 4000 pixels).
            padding: pixels of white margin kept around the drawing.
            transparent: make the white background transparent.

        A figure laid out to a print width keeps its whole page, margin
        included, so that the image is exactly that wide at ``dpi``.
        """
        printed = self.layout is not None and getattr(self.layout, "print_width", None) is not None
        return pdf_to_png(self.pdf(), dpi=dpi, padding=padding, transparent=transparent, crop=not printed)

    def svg(self, converter: str = "auto") -> str:
        """The figure as SVG text.

        Args:
            converter: ``"auto"`` (default: Typst's own SVG for a Typst figure;
                for a LaTeX figure, the built-in pure Python converter, with
                dvisvgm or pdftocairo as a fallback if it fails and one is
                installed), ``"builtin"``, ``"dvisvgm"``, ``"pdftocairo"`` or
                ``"external"`` (either external one), which convert the PDF.
        """
        if self.uses_typst and converter in ("auto", "typst"):
            from .render.typst import compile_typst

            return compile_typst(self.typ(), "svg").decode("utf-8")
        return pdf_to_svg(self.pdf(), converter=converter)

    def with_layout(
        self,
        layout: Any = None,
        *,
        print_width: Union[str, float, None] = None,
        font_size: Union[str, float, None] = None,
    ) -> "Figure":
        """The same figure drawn again with a print layout (see :class:`~rockcompass.Layout`).

        Settings not given keep the values of this figure's own layout.
        """
        from .api import draw

        engine = self.engine
        return draw(self.tool, self.spec, engine=engine if engine is not None else "latex", layout=layout,
                    print_width=print_width, font_size=font_size, profile=self.layout)

    def save(
        self,
        path: Union[str, Path],
        dpi: int = 300,
        svg_converter: str = "auto",
        *,
        layout: Any = None,
        print_width: Union[str, float, None] = None,
        font_size: Union[str, float, None] = None,
        **png_options: Any,
    ) -> Path:
        """Write the figure to a file whose extension picks the format.

        Supported extensions: ``.pdf``, ``.png``, ``.svg``, ``.jpg`` (or
        ``.jpeg``), ``.webp``, ``.tex`` (full document) and ``.tikz`` (figure
        body only). ``svg_converter`` is passed to :meth:`svg`. ``layout``,
        ``print_width`` and ``font_size`` draw the figure again for print
        first (see :meth:`with_layout`).
        """
        if layout is not None or print_width is not None or font_size is not None:
            figure = self.with_layout(layout, print_width=print_width, font_size=font_size)
            return figure.save(path, dpi=dpi, svg_converter=svg_converter, **png_options)
        target = Path(path)
        suffix = target.suffix.lower()
        target.parent.mkdir(parents=True, exist_ok=True)
        if suffix == ".pdf":
            target.write_bytes(self.pdf())
        elif suffix == ".png":
            target.write_bytes(self.png(dpi=dpi, **png_options))
        elif suffix in (".jpg", ".jpeg", ".webp"):
            target.write_bytes(self._bitmap("JPEG" if suffix != ".webp" else "WEBP", dpi))
        elif suffix == ".svg":
            target.write_text(self.svg(converter=svg_converter), encoding="utf-8")
        elif suffix == ".tex":
            target.write_text(self.latex(), encoding="utf-8")
        elif suffix == ".tikz":
            preamble = self._preamble()
            head = ""
            if preamble is not None:
                extra = preamble[len(PREAMBLE):].rstrip("\n").splitlines()
                head = ("% RockCompass print layout: add these lines to your preamble\n"
                        + "\n".join("% " + line for line in extra) + "\n")
            target.write_text(head + self.tikz + "\n", encoding="utf-8")
        elif suffix == ".typ":
            target.write_text(self.typ(), encoding="utf-8")
        else:
            raise OutputFormatError(
                f"Unsupported extension '{target.suffix or '(none)'}'. "
                "Use .pdf, .png, .svg, .jpg, .webp, .tex, .tikz or .typ."
            )
        return target

    def _bitmap(self, kind: str, dpi: int) -> bytes:
        """The PNG rendering converted to JPEG or WebP, on a white background."""
        import io

        from PIL import Image

        image = Image.open(io.BytesIO(self.png(dpi=dpi))).convert("RGB")
        out = io.BytesIO()
        image.save(out, format=kind, quality=92)
        return out.getvalue()

    # -- notebooks -------------------------------------------------------
    def _repr_png_(self) -> bytes:
        return self.png(dpi=150)

    def __repr__(self) -> str:
        engine = ", engine='typst'" if self.uses_typst else ""
        return f"<Figure tool={self.tool!r}{engine} facts={self.facts!r}>"
