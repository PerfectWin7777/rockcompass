"""The language of a figure: the words that the tools write themselves, and the decimal sign.

A tool writes ``word("Scale")`` where it used to write ``"Scale"``, and ``decimal("2.5")`` for a number. Both follow
the specification being drawn (its ``language`` and ``decimal_sign``), set by :func:`locale_context` around the
drawing. The user's own texts are never touched, and facts stay in English with decimal points.
"""

import re
from contextlib import contextmanager
from contextvars import ContextVar
from typing import Any, Dict, Iterator

from ._french import FRENCH, SENTENCES

CATALOGUES: Dict[str, Dict[str, str]] = {"fr": FRENCH}

_LANGUAGE: ContextVar[str] = ContextVar("rockcompass_language", default="en")
_SIGN: ContextVar[str] = ContextVar("rockcompass_decimal_sign", default=".")


@contextmanager
def locale_context(spec: Any) -> Iterator[None]:
    """Draw with the language and the decimal sign of a validated specification."""
    language = getattr(spec, "language", None) or "en"
    sign = getattr(spec, "decimal_sign", None) or ("," if language == "fr" else ".")
    tokens = _LANGUAGE.set(language), _SIGN.set(sign)
    try:
        yield
    finally:
        _LANGUAGE.reset(tokens[0])
        _SIGN.reset(tokens[1])


def language() -> str:
    return _LANGUAGE.get()


def word(text: str) -> str:
    """A word or a phrase of the tool, in the language of the figure (unchanged when the catalogue lacks it)."""
    return CATALOGUES.get(_LANGUAGE.get(), {}).get(text, text)


def comma() -> bool:
    """Whether the figure is written with decimal commas."""
    return _SIGN.get() == ","


def decimal(text: str) -> str:
    """A number already written with a point, with the decimal sign of the figure.

    The comma is ``{,}``, right in text and in math.
    """
    return text.replace(".", "{,}") if comma() else text


def colon() -> str:
    """The colon after a label: French puts a space before it."""
    return "~:" if _LANGUAGE.get() == "fr" else ":"


def sentence(text: str) -> str:
    """A whole sentence built by a tool around names (``I-1 is an affected female``), in the language of the figure."""
    if _LANGUAGE.get() == "fr":
        for pattern, french in SENTENCES:
            found = re.fullmatch(pattern, text)
            if found:
                return found.expand(french)
    return word(text)


def both(text: str) -> str:
    """Two traits joined by the tool (``red and white``): only the word between them is translated."""
    return text.replace(" and ", f" {word('and')} ") if _LANGUAGE.get() != "en" else text


def thousands() -> str:
    """What separates thousands in a LaTeX number: a comma, or a thin space when the comma is the decimal sign."""
    return r"\," if comma() else "{,}"


def pgf_numbers() -> str:
    """The PGFPlots option that prints the numbers of the axes with the decimal sign of the figure ("" in English)."""
    return r"/pgf/number format/.cd, use comma, 1000 sep={\,}, /tikz/.cd" if comma() else ""


def date_words(day: int, month: str) -> str:
    """``14 July``, ``14 juillet``, ``1er juillet``: the day and the (English) name of the month."""
    if _LANGUAGE.get() == "fr":
        return f"{'1er' if day == 1 else day} {word(month).lower()}"
    return f"{day} {month}"
