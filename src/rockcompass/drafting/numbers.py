"""Numbers written on technical drawings: no useless zeros, a chosen decimal sign."""

import math
from typing import Sequence


class NumberFormat:
    """Writes numbers with a decimal point (``2.5``) or a decimal comma (``2,5``).

    In LaTeX math mode a comma is followed by a space, so it is written ``{,}``
    there; use ``math=True`` for numbers placed between ``$...$``.
    """

    def __init__(self, decimal_sign: str = ".") -> None:
        if decimal_sign not in (".", ","):
            raise ValueError("decimal_sign must be '.' or ','")
        self.sign = decimal_sign

    def _sign(self, text: str, math_mode: bool) -> str:
        if self.sign == ".":
            return text
        return text.replace(".", "{,}" if math_mode else ",")

    def num(self, value: float, decimals: int = 2, math_mode: bool = False) -> str:
        """``3``, ``2.5``, ``-36.67``: at most ``decimals`` decimals, trailing zeros removed."""
        if value is None or not math.isfinite(value):
            return "?"
        if abs(value) < 0.5 * 10 ** (-decimals):
            return "0"
        if abs(value - round(value)) < 1e-9:
            return str(int(round(value)))
        text = f"{value:.{decimals}f}".rstrip("0").rstrip(".")
        return self._sign(text, math_mode)

    def fixed(self, value: float, decimals: int = 2, math_mode: bool = False) -> str:
        """Fixed decimals, as on building drawings: ``2.00``, ``4.80``."""
        return self._sign(f"{value:.{decimals}f}", math_mode)


def signed(text: str, spec) -> str:
    """A number already written with a point, with the decimal sign of a figure.

    ``decimal_sign`` when the specification gives one, else a comma in French
    and a point in English. The comma is ``{,}``, right in text and in math.
    """
    sign = getattr(spec, "decimal_sign", None) or ("," if getattr(spec, "language", "en") == "fr" else ".")
    return text.replace(".", "{,}") if sign == "," else text


def tikz(value: float) -> str:
    """A compact TikZ coordinate (paper centimetres)."""
    if abs(value) < 1e-9:
        return "0"
    return f"{value:.3f}".rstrip("0").rstrip(".")


def pt(p: Sequence[float]) -> str:
    """A TikZ point ``(x,y)``."""
    return f"({tikz(p[0])},{tikz(p[1])})"
