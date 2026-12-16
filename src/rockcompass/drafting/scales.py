"""Standard drawing scales (ISO 5455) and the choice of a scale that fits the page."""

from typing import Tuple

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


def choose_scale(width: float, height: float, unit: str = "mm",
                 max_width_cm: float = 15.0, max_height_cm: float = 12.0) -> Tuple[int, int]:
    """The largest standard scale at which an object of ``width`` x ``height`` (in ``unit``) fits the area."""
    real_w, real_h = width * UNIT_IN_CM[unit], height * UNIT_IN_CM[unit]
    for num, den in STANDARD_SCALES:
        k = num / den
        if real_w * k <= max_width_cm + 1e-9 and real_h * k <= max_height_cm + 1e-9:
            return num, den
    return STANDARD_SCALES[-1]


def paper_factor(scale: Tuple[int, int], unit: str = "mm") -> float:
    """Paper centimetres per model unit."""
    return UNIT_IN_CM[unit] * scale[0] / scale[1]
