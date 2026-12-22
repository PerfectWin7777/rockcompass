"""Standard drawing scales (ISO 5455) and the choice of a scale that fits the page."""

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


#: Largest scale (as a ratio, 1:20 -> 0.05) that :func:`choose_scale` may return, set while a
#: figure is fitted to a print width (see :mod:`rockcompass.layout`).
_SCALE_CAP: ContextVar[Optional[float]] = ContextVar("rockcompass_scale_cap", default=None)
#: The scales chosen while a figure is drawn, when someone listens (see :func:`capped_scales`).
_CHOSEN: ContextVar[Optional[List[float]]] = ContextVar("rockcompass_chosen_scales", default=None)


@contextmanager
def capped_scales(cap: Optional[float]) -> Iterator[List[float]]:
    """Inside the block, :func:`choose_scale` returns no scale above ``cap`` (a ratio).

    Yields the list of the ratios it returns, so that the caller learns the
    scale a drawing was made at.
    """
    chosen: List[float] = []
    cap_token = _SCALE_CAP.set(cap)
    chosen_token = _CHOSEN.set(chosen)
    try:
        yield chosen
    finally:
        _SCALE_CAP.reset(cap_token)
        _CHOSEN.reset(chosen_token)


def choose_scale(width: float, height: float, unit: str = "mm",
                 max_width_cm: float = 15.0, max_height_cm: float = 12.0) -> Tuple[int, int]:
    """The largest standard scale at which an object of ``width`` x ``height`` (in ``unit``) fits the area."""
    real_w, real_h = width * UNIT_IN_CM[unit], height * UNIT_IN_CM[unit]
    cap = _SCALE_CAP.get()
    chosen = STANDARD_SCALES[-1]
    for num, den in STANDARD_SCALES:
        k = num / den
        if cap is not None and k > cap + 1e-12:
            continue
        if real_w * k <= max_width_cm + 1e-9 and real_h * k <= max_height_cm + 1e-9:
            chosen = (num, den)
            break
    record = _CHOSEN.get()
    if record is not None:
        record.append(chosen[0] / chosen[1])
    return chosen


def paper_factor(scale: Tuple[int, int], unit: str = "mm") -> float:
    """Paper centimetres per model unit."""
    return UNIT_IN_CM[unit] * scale[0] / scale[1]
