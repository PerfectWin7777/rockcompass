"""Standard drawing scales (ISO 5455) and the choice of a scale that fits the page."""

import re
from contextlib import contextmanager
from contextvars import ContextVar
from typing import Iterator, List, Optional, Tuple

#: (numerator, denominator): 2:1 enlarges, 1:20 reduces.
STANDARD_SCALES = [(5, 1), (2, 1), (1, 1), (1, 2), (1, 5), (1, 10), (1, 20), (1, 25), (1, 50), (1, 100),
                   (1, 200), (1, 500)]

UNIT_IN_CM = {"mm": 0.1, "cm": 1.0, "m": 100.0}


def scale_label(scale: Tuple[int, int]) -> str:
    """``1:20``."""
    return f"{scale[0]}:{scale[1]}"


def scale_fraction(scale: Tuple[int, int]) -> str:
    """``1/20``."""
    return f"{scale[0]}/{scale[1]}"


#: How many standard scales below its own choice :func:`choose_scale` goes, set while a
#: figure is fitted to a print width (see :mod:`rockcompass.layout`): 1:5 with one step is 1:10.
_SCALE_STEPS: ContextVar[int] = ContextVar("rockcompass_scale_steps", default=0)
#: The scales chosen while a figure is drawn, when someone listens (see :func:`capped_scales`).
_CHOSEN: ContextVar[Optional[List[float]]] = ContextVar("rockcompass_chosen_scales", default=None)


#: Scale applied to the picture's coordinates by a print layout (text and lines keep their size).
_PICTURE_SCALE: ContextVar[float] = ContextVar("rockcompass_picture_scale", default=1.0)
#: Normal text size of the figure being drawn, in pt.
_FONT_SIZE: ContextVar[float] = ContextVar("rockcompass_font_size", default=10.0)
#: Whether a print layout asks a drawing to put its views under each other.
_STACKED: ContextVar[bool] = ContextVar("rockcompass_stacked_views", default=False)


@contextmanager
def layout_context(scale: float = 1.0, font_size: Optional[float] = None, stacked: bool = False) -> Iterator[None]:
    """Let a tool know, while it draws, the picture scale, font size and view arrangement of a print layout."""
    scale_token = _PICTURE_SCALE.set(scale)
    font_token = _FONT_SIZE.set(10.0 if font_size is None else float(font_size))
    stacked_token = _STACKED.set(bool(stacked))
    try:
        yield
    finally:
        _PICTURE_SCALE.reset(scale_token)
        _FONT_SIZE.reset(font_token)
        _STACKED.reset(stacked_token)


def stacked_views() -> bool:
    """Whether the views of a drawing go under each other (a narrow print width), not side by side."""
    return _STACKED.get()


def picture_scale() -> float:
    """The scale a print layout applies to the picture's coordinates (1 without a layout)."""
    return _PICTURE_SCALE.get()


def text_factor() -> float:
    """How much bigger a text is, in picture units, than at 10 pt and scale 1.

    A tool that leaves room for its labels multiplies its text sizes by this,
    since the text keeps its physical size while the coordinates are scaled.
    """
    return _FONT_SIZE.get() / 10.0 / _PICTURE_SCALE.get()


_EXPLICIT = re.compile(r"\\fontsize\{([\d.]+)\}")


def explicit_size(font: str) -> Optional[float]:
    """The size in pt that a ``font=`` value sets with ``\\fontsize``, for a normal text of 10 pt; ``None`` without one."""
    match = _EXPLICIT.search(font)
    return None if match is None else float(match.group(1)) * 10.0 / _FONT_SIZE.get()


def physical(length_cm: float) -> float:
    """A length meant on paper (a gap beside a label), in picture units."""
    return length_cm / _PICTURE_SCALE.get()


@contextmanager
def capped_scales(steps: Optional[int]) -> Iterator[List[float]]:
    """Inside the block, :func:`choose_scale` takes the standard scale ``steps`` below its own choice.

    Every view of a drawing goes down the same number of steps, so a detail
    drawn at 1:5 beside a view at 1:50 becomes 1:10 beside 1:100. Yields the
    list of the ratios it returns, so that the caller learns the scales used.
    """
    chosen: List[float] = []
    cap_token = _SCALE_STEPS.set(steps or 0)
    chosen_token = _CHOSEN.set(chosen)
    try:
        yield chosen
    finally:
        _SCALE_STEPS.reset(cap_token)
        _CHOSEN.reset(chosen_token)


def choose_scale(width: float, height: float, unit: str = "mm",
                 max_width_cm: float = 15.0, max_height_cm: float = 12.0) -> Tuple[int, int]:
    """The largest standard scale at which an object of ``width`` x ``height`` (in ``unit``) fits the area."""
    real_w, real_h = width * UNIT_IN_CM[unit], height * UNIT_IN_CM[unit]
    index = len(STANDARD_SCALES) - 1
    for i, (num, den) in enumerate(STANDARD_SCALES):
        k = num / den
        if real_w * k <= max_width_cm + 1e-9 and real_h * k <= max_height_cm + 1e-9:
            index = i
            break
    chosen = STANDARD_SCALES[min(index + _SCALE_STEPS.get(), len(STANDARD_SCALES) - 1)]
    record = _CHOSEN.get()
    if record is not None:
        record.append(chosen[0] / chosen[1])
    return chosen


def paper_factor(scale: Tuple[int, int], unit: str = "mm") -> float:
    """Paper centimetres per model unit."""
    return UNIT_IN_CM[unit] * scale[0] / scale[1]
