"""Make free text safe to place inside a LaTeX figure.

A label typed by a person or written by a language model must never break the
compilation. :func:`safe_text` turns any string into text that pdflatex
(``inputenc utf8`` + ``fontenc T1``) can typeset:

- LaTeX special characters are escaped (``\\ { } $ & % # _ ^ ~ < > |``);
- common symbols are translated (comparison signs, arrows, degree sign,
  superscripts, Greek letters...);
- rare accented letters fall back to their base letter, and characters with
  no glyph (emoji, ideograms, control characters) are removed;
- runs of whitespace become a single space;
- the length is bounded.

The result is meant for text mode (a table cell, a TikZ node...).
"""

import re
import unicodedata
from typing import Optional

DEFAULT_MAX_LENGTH = 120

_LATEX_SPECIALS = {
    "\\": r"\textbackslash{}",
    "{": r"\{",
    "}": r"\}",
    "$": r"\$",
    "&": r"\&",
    "%": r"\%",
    "#": r"\#",
    "_": r"\_",
    "^": r"\^{}",
    "~": r"\~{}",
    "<": r"\textless{}",
    ">": r"\textgreater{}",
    "|": r"\textbar{}",
}

_GREEK = {
    "α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta",
    "ε": "varepsilon", "ζ": "zeta", "η": "eta", "θ": "theta",
    "ι": "iota", "κ": "kappa", "λ": "lambda", "μ": "mu",
    "ν": "nu", "ξ": "xi", "π": "pi", "ρ": "rho",
    "σ": "sigma", "ς": "sigma", "τ": "tau", "υ": "upsilon",
    "φ": "varphi", "χ": "chi", "ψ": "psi", "ω": "omega",
    "Γ": "Gamma", "Δ": "Delta", "Θ": "Theta", "Λ": "Lambda",
    "Ξ": "Xi", "Π": "Pi", "Σ": "Sigma", "Υ": "Upsilon",
    "Φ": "Phi", "Ψ": "Psi", "Ω": "Omega",
}

_SYMBOLS = {
    "≥": r"\ensuremath{\geq}", "≤": r"\ensuremath{\leq}",
    "≠": r"\ensuremath{\neq}", "≈": r"\ensuremath{\approx}",
    "±": r"\ensuremath{\pm}", "×": r"\ensuremath{\times}",
    "÷": r"\ensuremath{\div}", "→": r"\ensuremath{\rightarrow}",
    "←": r"\ensuremath{\leftarrow}", "↔": r"\ensuremath{\leftrightarrow}",
    "⇒": r"\ensuremath{\Rightarrow}", "⇔": r"\ensuremath{\Leftrightarrow}",
    "∞": r"\ensuremath{\infty}", "√": r"\ensuremath{\sqrt{}}",
    "∑": r"\ensuremath{\sum}",
    "°": r"\ensuremath{^{\circ}}", "º": r"\ensuremath{^{\circ}}",
    "²": r"\ensuremath{^{2}}", "³": r"\ensuremath{^{3}}", "¹": r"\ensuremath{^{1}}",
    "µ": r"\ensuremath{\mu}", "·": r"\ensuremath{\cdot}", "•": r"\ensuremath{\bullet}",
    "⌀": "Ø", "∅": "Ø",
    "½": "1/2", "¼": "1/4", "¾": "3/4",
    "€": "EUR", "£": "GBP",
    "‘": "'", "’": "'", "“": "``", "”": "''",
    "«": r"\guillemotleft{}", "»": r"\guillemotright{}",
    "–": "--", "—": "---", "‐": "-", "‑": "-", "−": "-",
    "…": "...",
    "œ": r"\oe{}", "Œ": r"\OE{}",
}

# Accented letters covered by the T1 font encoding are kept as they are.
_T1_LETTERS = set(
    "àâäáãåæçèéêëìíîï"
    "ñòóôöõøùúûüýÿ"
    "ÀÂÄÁÃÅÆÇÈÉÊËÌÍÎÏ"
    "ÑÒÓÔÖÕØÙÚÛÜÝßÐðÞþ"
)

_SPACES = re.compile(r"\s+")


def _convert_char(ch: str) -> str:
    if ch in _LATEX_SPECIALS:
        return _LATEX_SPECIALS[ch]
    if " " <= ch <= "~":  # printable ASCII
        return ch
    if ch in _T1_LETTERS:
        return ch
    if ch in _SYMBOLS:
        return _SYMBOLS[ch]
    if ch in _GREEK:
        return rf"\ensuremath{{\{_GREEK[ch]}}}"
    if ch.isspace():
        return " "
    # Rare accented letter: keep its base letter.
    base = "".join(c for c in unicodedata.normalize("NFKD", ch) if not unicodedata.combining(c))
    if base and all(" " <= c <= "~" for c in base):
        return "".join(_LATEX_SPECIALS.get(c, c) for c in base)
    return ""  # emoji, ideogram, control character: dropped


def safe_text(text: Optional[object], max_length: int = DEFAULT_MAX_LENGTH, fallback: str = "") -> str:
    """Turn any free text into LaTeX text that always compiles."""
    if text is None:
        return fallback
    raw = unicodedata.normalize("NFC", str(text))
    raw = _SPACES.sub(" ", raw).strip()
    if max_length and len(raw) > max_length:
        raw = raw[: max(0, max_length - 3)].rstrip() + "..."
    out = "".join(_convert_char(ch) for ch in raw)
    out = _SPACES.sub(" ", out).strip()
    return out or fallback


# Letters that every engine prints the same way: under pdfLaTeX through
# ``inputenc``, and under LuaLaTeX, XeLaTeX and Tectonic because their Unicode
# code point is also their slot in the T1 font (Latin-1 matches T1 there).
_RAW_SAFE = set(chr(code) for code in range(0xC0, 0x100)) - set("\u00d7\u00df\u00f7\u00ff")

_ACCENTS = {
    "\u0300": "`", "\u0301": "'", "\u0302": "^", "\u0303": "~", "\u0304": "=",
    "\u0306": "u", "\u0307": ".", "\u0308": '"', "\u030a": "r", "\u030b": "H",
    "\u030c": "v", "\u0327": "c", "\u0328": "k",
}

_LETTERS = {
    "\u00df": r"\ss{}", "\u0141": r"\L{}", "\u0142": r"\l{}", "\u0131": r"\i{}",
    "\u0110": r"\DJ{}", "\u0111": r"\dj{}", "\u014a": r"\NG{}", "\u014b": r"\ng{}",
}


def _engine_safe_char(ch: str) -> str:
    if ch in _RAW_SAFE:
        return ch
    if ch in _LETTERS:
        return _LETTERS[ch]
    if ch in _SYMBOLS:
        return _SYMBOLS[ch]
    if ch in _GREEK:
        return rf"\ensuremath{{\{_GREEK[ch]}}}"
    if ch == "\u00a0":
        return "~"
    decomposed = unicodedata.normalize("NFD", ch)
    base, marks = decomposed[:1], decomposed[1:]
    if base.isascii() and base.isalpha() and marks and all(m in _ACCENTS for m in marks):
        out = base if base not in "ij" or marks[0] in "\u0327\u0328" else "\\" + base
        for mark in marks:
            out = "\\" + _ACCENTS[mark] + "{" + out + "}"
        return out
    return ch  # left to the engine


def engine_safe(source: str) -> str:
    """Write the non-ASCII characters of LaTeX source as LaTeX commands.

    pdfLaTeX reads UTF-8 through ``inputenc``, but LuaLaTeX, XeLaTeX and
    Tectonic ignore it: with the T1 font encoding they print a character from
    the font slot that has its code point, so ``\u00d7`` comes out as ``\u0152`` and
    ``\u00b0`` as an accented capital. Writing these characters as commands makes
    every engine draw the same figure. Accented Latin-1 letters are kept, since
    they print correctly everywhere.
    """
    if source.isascii():
        return source
    text = unicodedata.normalize("NFC", source)
    return "".join(ch if ch.isascii() else _engine_safe_char(ch) for ch in text)


def safe_identifier(text: Optional[object], max_length: int = 6) -> str:
    """A short identifier made only of ASCII letters and digits."""
    if text is None:
        return ""
    raw = unicodedata.normalize("NFKD", str(text))
    kept = "".join(c for c in raw if c.isascii() and c.isalnum())
    return kept[:max_length]


def strip_dollars(text: Optional[str]) -> str:
    """Remove the ``$`` delimiters that often surround a math label."""
    if not text:
        return ""
    value = text.strip()
    while value.startswith("$"):
        value = value[1:].strip()
    while value.endswith("$"):
        value = value[:-1].strip()
    return value


def safe_mixed(text: Optional[object], max_length: int = DEFAULT_MAX_LENGTH) -> str:
    """Text that may hold math between dollars, such as ``"Mass $m$ (kg)"``.

    The parts outside dollars go through :func:`safe_text`; the parts between
    dollars are kept as LaTeX math. When the dollars are not balanced, the
    whole string is treated as plain text, so it still compiles.
    """
    if text is None:
        return ""
    raw = str(text)
    parts = raw.split("$")
    if len(parts) % 2 == 0 or len(parts) == 1:
        return safe_text(raw, max_length=max_length)
    out = []
    for index, part in enumerate(parts):
        if index % 2:
            out.append(f"${part}$" if part.strip() else "")
        else:
            lead = " " if part[:1].isspace() else ""
            trail = " " if part[-1:].isspace() else ""
            out.append(lead + safe_text(part, max_length=0) + trail if part.strip() else (" " if part else ""))
    return "".join(out).strip()
