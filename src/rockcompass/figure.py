"""The Figure object returned by :func:`rockcompass.draw`."""

from pathlib import Path
from typing import Any, Dict, Optional, Union

from .errors import OutputFormatError
from .render.latex import compile_pdf
from .render.preamble import build_document
from .render.raster import pdf_to_png
from .render.vector import pdf_to_svg


class Figure:
    """A figure: its LaTeX source, the specification it came from, and its renderings.

    Nothing is compiled until an output is asked for. The PDF is compiled once
    and reused for every later export.

    Attributes:
        tool: name of the tool that drew the figure.
        spec: the validated specification.
        tikz: the LaTeX body of the figure (without preamble).
        facts: values computed from the specification by the tool.
    """

    def __init__(
        self,
        tool: str,
        spec: Any,
        tikz: str,
        facts: Optional[Dict[str, Any]] = None,
        engine: Optional[str] = None,
    ) -> None:
        self.tool = tool
        self.spec = spec
        self.tikz = tikz
        self.facts = dict(facts or {})
        self.engine = engine
        self._pdf: Optional[bytes] = None

    # -- sources ---------------------------------------------------------
    def latex(self) -> str:
        """A complete, standalone LaTeX document for the figure."""
        return build_document(self.tikz)

    # -- renderings ------------------------------------------------------
    def pdf(self) -> bytes:
        """The figure as a one-page PDF, cropped to the drawing."""
        if self._pdf is None:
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
            converter: ``"auto"`` (default: the built-in pure Python converter,
                with dvisvgm or pdftocairo as a fallback if it fails and one is
                installed), ``"builtin"``, ``"dvisvgm"``, ``"pdftocairo"`` or
                ``"external"`` (either external one).
        """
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
        else:
            raise OutputFormatError(
                f"Unsupported extension '{target.suffix or '(none)'}'. "
                "Use .pdf, .png, .svg, .jpg, .webp, .tex or .tikz."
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
        return f"<Figure tool={self.tool!r} facts={self.facts!r}>"
