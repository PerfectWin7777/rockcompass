"""TikZ options that a user may pass through, checked one by one.

A free option string goes straight into ``[...]`` of a TikZ command, so a
stray bracket, brace or command would break the figure. :func:`clean_style`
keeps the options that are known to be safe and refuses the others with a
message that lists what is accepted.
"""

import re
from typing import Optional

from .colors import BASE_COLORS, clean_color

_NUMBER = r"-?\d+(?:\.\d+)?"
_LENGTH = rf"{_NUMBER}\s*(?:pt|mm|cm|em|ex)?"
_PLAIN = {
    "dashed", "dotted", "densely dashed", "densely dotted", "loosely dashed", "loosely dotted",
    "dash dot", "solid", "thin", "very thin", "ultra thin", "semithick", "thick", "very thick",
    "ultra thick", "bend left", "bend right", "loop", "loop above", "loop below", "loop left",
    "loop right", "->", "<-", "<->", "-", "-stealth", "stealth-", "-latex", "latex-",
    "-Stealth", "Stealth-", "-Latex", "Latex-", "->>", "rounded corners", "sharp corners",
    "above", "below", "left", "right", "above left", "above right", "below left", "below right",
    "near start", "near end", "midway", "sloped", "swap", "auto",
}
_VALUED = {
    "bend left": _NUMBER, "bend right": _NUMBER, "out": _NUMBER, "in": _NUMBER,
    "looseness": _NUMBER, "line width": _LENGTH, "opacity": _NUMBER, "draw opacity": _NUMBER,
    "fill opacity": _NUMBER, "pos": _NUMBER, "inner sep": _LENGTH, "outer sep": _LENGTH,
    "shorten >": _LENGTH, "shorten <": _LENGTH, "xshift": _LENGTH, "yshift": _LENGTH,
    "rounded corners": _LENGTH, "min distance": _LENGTH, "distance": _LENGTH,
}
_COLOR_KEYS = {"color", "draw", "fill", "text"}


def _clean_item(item: str) -> str:
    text = re.sub(r"\s+", " ", item.strip())
    if not text:
        return ""
    if text in _PLAIN:
        return text
    key, sep, value = (part.strip() for part in text.partition("="))
    if sep and key in _VALUED and re.fullmatch(_VALUED[key], value):
        return f"{key}={value.replace(' ', '')}"
    if sep and key in _COLOR_KEYS and value:
        return "draw=none" if key == "draw" and value == "none" else f"{key}={clean_color(value)}"
    if not sep:
        try:
            colour = clean_color(text)
        except ValueError:
            colour = None
        if colour and (colour.lstrip("-").split("!")[0] in BASE_COLORS):
            return colour
    raise ValueError(
        f"'{text[:40]}' is not an option this field accepts: use line styles (dashed, dotted, thick...), "
        "bend left=20, bend right, loop above, out=, in=, looseness=, line width=1pt, arrows (->, <->), "
        "or a colour (red, draw=blue!60, fill=gray!20)")


def clean_style(text: Optional[str]) -> Optional[str]:
    """A TikZ option list where every option is known; ``ValueError`` otherwise."""
    if text is None:
        return None
    items = [_clean_item(part) for part in str(text).split(",")]
    return ", ".join(item for item in items if item) or None


_VERTICAL = {"north": "north", "south": "south", "above": "above", "below": "below",
             "top": "north", "bottom": "south", "up": "above", "down": "below"}
_HORIZONTAL = {"east": "east", "west": "west", "left": "left", "right": "right"}


def clean_anchor(value: Optional[str]) -> Optional[str]:
    """A side or anchor such as ``above``, ``north east`` or ``below left``.

    ``top``/``bottom`` and words joined by ``-`` or ``_`` are accepted; anything
    else is refused, since the value goes into a TikZ option.
    """
    if value is None:
        return None
    words = re.sub(r"[\s_\-]+", " ", str(value).strip().lower()).split()
    if words in (["center"], ["centre"], ["middle"]):
        return "center"
    if len(words) == 1 and (words[0] in _VERTICAL or words[0] in _HORIZONTAL):
        return _VERTICAL.get(words[0]) or _HORIZONTAL[words[0]]
    if len(words) == 2:
        first, second = words if words[0] in _VERTICAL else words[::-1]
        if first in _VERTICAL and second in _HORIZONTAL:
            vertical, horizontal = _VERTICAL[first], _HORIZONTAL[second]
            compass = vertical in ("north", "south")
            if compass != (horizontal in ("east", "west")):  # 'north left' -> 'north west'
                horizontal = {"left": "west", "right": "east", "east": "right", "west": "left"}[horizontal] \
                    if compass else horizontal
                vertical = vertical if compass else vertical
                if not compass:
                    horizontal = {"east": "right", "west": "left"}.get(horizontal, horizontal)
            return f"{vertical} {horizontal}"
    raise ValueError(f"'{str(value)[:40]}' is not a position: use above, below, left, right, "
                     "above left, north east, center...")
