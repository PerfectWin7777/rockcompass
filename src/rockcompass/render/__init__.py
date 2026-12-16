"""Rendering backends: LaTeX to PDF, then PDF to PNG or SVG."""

from .escape import safe_identifier, safe_text
from .latex import compile_pdf, find_engine
from .preamble import PREAMBLE, build_document
from .raster import pdf_to_png
from .vector import pdf_to_svg

__all__ = [
    "PREAMBLE",
    "build_document",
    "compile_pdf",
    "find_engine",
    "pdf_to_png",
    "pdf_to_svg",
    "safe_identifier",
    "safe_text",
]
