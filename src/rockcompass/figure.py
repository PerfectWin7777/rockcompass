"""The Figure object returned by :func:`rockcompass.draw`."""

from pathlib import Path
from typing import TYPE_CHECKING, Any, Callable, Dict, Optional, Union

from .errors import OutputFormatError
from .render.latex import compile_pdf
from .render.preamble import build_document
from .render.raster import pdf_to_png
from .render.vector import pdf_to_svg

if TYPE_CHECKING:  # pragma: no cover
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
    ) -> None:
        self.tool = tool
        self.spec = spec
        self.tikz = tikz
        self.facts = dict(facts or {})
        self.engine = engine
        self._scene = scene
        self._pdf: Optional[bytes] = None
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

    # -- sources ---------------------------------------------------------
    def latex(self) -> str:
        """A complete, standalone LaTeX document for the figure."""
        return build_document(self.tikz)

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
            self._typ = self.scene.typst()
        return self._typ

    # -- renderings ------------------------------------------------------
    def pdf(self) -> bytes:
        """The figure as a one-page PDF, cropped to the drawing."""
        if self._pdf is None:
            if self.uses_typst:
                from .render.typst import compile_typst

                self._pdf = compile_typst(self.typ(), "pdf")
            else:
                self._pdf = compile_pdf(self.tikz, engine=self.engine)
        return self._pdf

    def png(self, dpi: int = 300, padding: int = 0, transparent: bool = False) -> bytes:
        """The figure as PNG bytes.

        Args:
            dpi: resolution (the longest side is capped at 4000 pixels).
            padding: pixels of white margin kept around the drawing.
            transparent: make the white background transparent.
        """
        return pdf_to_png(self.pdf(), dpi=dpi, padding=padding, transparent=transparent)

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

    def save(
        self, path: Union[str, Path], dpi: int = 300, svg_converter: str = "auto", **png_options: Any
    ) -> Path:
        """Write the figure to a file whose extension picks the format.

        Supported extensions: ``.pdf``, ``.png``, ``.svg``, ``.jpg`` (or
        ``.jpeg``), ``.webp``, ``.tex`` (full document) and ``.tikz`` (figure
        body only). ``svg_converter`` is passed to :meth:`svg`.
        """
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
            target.write_text(self.tikz + "\n", encoding="utf-8")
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
