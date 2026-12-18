"""Colour names that LaTeX understands, whatever the user writes.

TikZ and PGFPlots take ``xcolor`` expressions such as ``blue``,
``red!70!black`` or ``teal!30``. A colour written any other way (``Dark
Blue``, ``grey``, ``#1f77b4``, a typo, LaTeX code) would stop the compilation.
:func:`clean_color` turns what it can into a valid expression and refuses the
rest with a clear message, so a colour field never reaches LaTeX unchecked.
"""

import re
from typing import Dict, Optional, Tuple

# The colours that xcolor always defines, with their RGB values.
BASE_COLORS: Dict[str, Tuple[float, float, float]] = {
    "red": (1, 0, 0), "green": (0, 1, 0), "blue": (0, 0, 1),
    "cyan": (0, 1, 1), "magenta": (1, 0, 1), "yellow": (1, 1, 0),
    "black": (0, 0, 0), "white": (1, 1, 1), "gray": (0.5, 0.5, 0.5),
    "darkgray": (0.25, 0.25, 0.25), "lightgray": (0.75, 0.75, 0.75),
    "brown": (0.75, 0.5, 0.25), "lime": (0.75, 1, 0), "olive": (0.5, 0.5, 0),
    "orange": (1, 0.5, 0), "pink": (1, 0.75, 0.75), "purple": (0.75, 0, 0.25),
    "teal": (0, 0.5, 0.5), "violet": (0.5, 0, 0.5),
}

# Common names that are not xcolor names, as the nearest expression.
SYNONYMS = {
    "grey": "gray", "darkgrey": "darkgray", "lightgrey": "lightgray",
    "navy": "blue!50!black", "navyblue": "blue!50!black", "darkblue": "blue!60!black",
    "lightblue": "blue!30", "skyblue": "cyan!50", "turquoise": "cyan!70!blue",
    "darkred": "red!60!black", "lightred": "red!35", "maroon": "red!50!black",
    "crimson": "red!85!black", "darkgreen": "green!45!black", "lightgreen": "green!35",
    "forestgreen": "green!50!black", "gold": "yellow!80!orange", "beige": "brown!15",
    "tan": "brown!50", "salmon": "red!45", "indigo": "blue!60!violet",
    "darkorange": "orange!85!black", "fuchsia": "magenta", "aqua": "cyan",
    "silver": "lightgray", "khaki": "olive!35", "coral": "orange!60!red",
}

_NUMBER = r"\d{1,3}(?:\.\d+)?"
_EXPRESSION = re.compile(rf"^-?([a-z]+)((?:!{_NUMBER}![a-z]+)*)(!{_NUMBER})?$")
_HEX = re.compile(r"^#?([0-9a-f]{6}|[0-9a-f]{3})$")


def _shades():
    for name, rgb in BASE_COLORS.items():
        for percent in range(100, 9, -10):
            mixed = tuple(percent / 100 * c + (1 - percent / 100) for c in rgb)
            yield (name if percent == 100 else f"{name}!{percent}"), mixed
        for percent in range(30, 100, 10):
            yield f"{name}!{percent}!black", tuple(percent / 100 * c for c in rgb)


_SHADES = list(_shades())


def nearest_color(rgb: Tuple[float, float, float]) -> str:
    """The xcolor expression closest to an RGB colour (components 0 to 1)."""
    return min(_SHADES, key=lambda item: sum((a - b) ** 2 for a, b in zip(item[1], rgb)))[0]


def _valid(expression: str) -> bool:
    match = _EXPRESSION.match(expression)
    if not match:
        return False
    names = [match.group(1)] + re.findall(r"![\d.]+!([a-z]+)", match.group(2) or "")
    numbers = re.findall(r"!([\d.]+)", expression)
    return all(n in BASE_COLORS for n in names) and all(float(x) <= 100 for x in numbers)


def clean_color(value: Optional[str]) -> Optional[str]:
    """A valid xcolor expression for ``value``, or a ``ValueError`` that says why.

    Case, spaces, hyphens and underscores are ignored (``Dark Gray`` is
    ``darkgray``), a few common names are mapped (``grey``, ``navy``,
    ``gold``...) and a hex code such as ``#1f77b4`` becomes the nearest shade
    of an xcolor colour.
    """
    if value is None:
        return None
    raw = str(value).strip().lower()
    sign = "-" if raw.startswith("-") else ""
    raw = raw[len(sign):]
    text = re.sub(r"\s+", "", raw) if "!" in raw else re.sub(r"[\s_\-]+", "", raw)
    text = SYNONYMS.get(text, text)
    hex_code = _HEX.match(text)
    if hex_code:
        digits = hex_code.group(1)
        if len(digits) == 3:
            digits = "".join(c * 2 for c in digits)
        return nearest_color(tuple(int(digits[i:i + 2], 16) / 255 for i in (0, 2, 4)))
    if _valid(text):
        return sign + text
    raise ValueError(
        f"'{str(value)[:40]}' is not a colour: use an xcolor name ("
        + ", ".join(BASE_COLORS) + "), a mix such as 'red!70!black' or 'blue!30', "
        "or a hex code such as '#1f77b4'")
