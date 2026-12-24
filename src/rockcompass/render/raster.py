"""Render a PDF figure to a PNG image, cropped to its content."""

import contextlib
import io
import threading
from typing import Any, Iterator, Tuple

import numpy as np
import pypdfium2 as pdfium
from PIL import Image

from ..errors import CompileError

#: A figure page larger than this (40 cm) means the drawing is wrong:
#: rendering it would need gigabytes of memory.
MAX_PAGE_SIDE_PT = 1134.0

#: Longest side of a rendered image, in pixels.
MAX_RENDER_SIDE_PX = 4000


def check_page_size(width_pt: float, height_pt: float) -> None:
    """Reject absurdly large pages before anything is rendered.

    Raises:
        CompileError: the page is larger than 40 cm on one side.
    """
    if max(width_pt, height_pt) > MAX_PAGE_SIDE_PT:
        raise CompileError(
            f"The figure is {width_pt / 72 * 2.54:.0f} cm x {height_pt / 72 * 2.54:.0f} cm: "
            "its coordinates or units are inconsistent. Redraw it at the scale of a "
            "page (less than 15 cm on each side)."
        )


def crop_to_content(
    image: Image.Image,
    background: Tuple[int, int, int] = (255, 255, 255),
    threshold: int = 10,
    padding: int = 0,
) -> Image.Image:
    """Remove the uniform margins around a figure.

    Args:
        image: the rendered page.
        background: colour of the margins.
        threshold: how far (0-255) a pixel may be from the background and still
            count as background.
        padding: pixels of margin kept around the content.
    """
    rgb = np.asarray(image.convert("RGB"), dtype=np.int16)
    distance = np.abs(rgb - np.array(background, dtype=np.int16)).max(axis=2)
    rows = np.where(distance.max(axis=1) > threshold)[0]
    cols = np.where(distance.max(axis=0) > threshold)[0]
    if rows.size == 0 or cols.size == 0:
        return image
    top = max(int(rows[0]) - padding, 0)
    bottom = min(int(rows[-1]) + 1 + padding, image.height)
    left = max(int(cols[0]) - padding, 0)
    right = min(int(cols[-1]) + 1 + padding, image.width)
    return image.crop((left, top, right, bottom))


#: pdfium is not made for several threads: whoever opens a document holds this lock.
PDFIUM_LOCK = threading.RLock()


@contextlib.contextmanager
def open_pdf(pdf: bytes) -> Iterator[Any]:
    """A PDF opened by pdfium, by one thread at a time."""
    with PDFIUM_LOCK:
        document = pdfium.PdfDocument(pdf)
        try:
            yield document
        finally:
            document.close()


def pdf_to_png(
    pdf: bytes,
    dpi: int = 300,
    padding: int = 0,
    threshold: int = 10,
    transparent: bool = False,
    crop: bool = True,
) -> bytes:
    """Render the first page of a PDF to PNG bytes.

    Args:
        pdf: the PDF produced by :func:`rockcompass.render.compile_pdf`.
        dpi: resolution. The longest side never exceeds 4000 pixels.
        padding: pixels of white margin kept around the figure.
        threshold: tolerance used to find the margins.
        transparent: make the white background transparent.
        crop: cut the white margins off (``False`` keeps the whole page, as for
            a figure laid out to a print width: the image is that wide).
    """
    with open_pdf(pdf) as document:
        page = document[0]
        width_pt, height_pt = page.get_size()
        check_page_size(width_pt, height_pt)
        scale = min(dpi / 72, MAX_RENDER_SIDE_PX / max(width_pt, height_pt, 1.0))
        image = page.render(scale=scale).to_pil().convert("RGB")
        page.close()

    if crop:
        image = crop_to_content(image, threshold=threshold, padding=padding)
    if transparent:
        rgba = image.convert("RGBA")
        data = np.asarray(rgba).copy()
        white = (data[:, :, :3] >= 250).all(axis=2)
        data[white, 3] = 0
        image = Image.fromarray(data, "RGBA")

    buffer = io.BytesIO()
    image.save(buffer, format="PNG", dpi=(dpi, dpi))
    return buffer.getvalue()
