"""Make free text safe to place inside a LaTeX figure.

A label typed by a person or written by a language model must never break the
compilation. :func:`safe_text` turns any string into text that pdflatex
(``inputenc utf8`` + ``fontenc T1``) can typeset:

- LaTeX special characters are escaped (``\\ { } $ & % # _ ^ ~ < > |``);
- common symbols are translated (comparison signs, arrows, degree sign,
  superscripts, Greek letters...);
- rare accented letters fall back to their base letter, and characters with
  no glyph (emoji, ideograms, control characters) are removed;
- Arabic letters are kept: a figure that has them is drawn by an engine that
  writes Arabic (see :func:`has_arabic`);
- runs of whitespace become a single space;
- the length is bounded.

The result is meant for text mode (a table cell, a TikZ node...).
"""

import re
import unicodedata
from typing import List, Optional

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

#: Greek letters that TeX has no command for: they are drawn like a Latin letter.
_GREEK_AS_LATIN = dict(zip("ΑΒΕΖΗΙΚΜΝΟΡΤΧο", "ABEZHIKMNOPTXo"))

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
    "…": r"\ldots{}",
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

#: Arabic script: the Arabic blocks and their presentation forms.
_ARABIC = re.compile("[\u0600-\u06ff\u0750-\u077f\u0870-\u08ff\ufb50-\ufdff\ufe70-\ufeff]")
#: Joiners and direction marks that Arabic text may hold.
_BIDI_MARKS = set("\u200c\u200d\u200e\u200f\u061c")


def has_arabic(text: Optional[str]) -> bool:
    """Whether ``text`` holds Arabic letters (they need LuaLaTeX or Typst, not pdfLaTeX)."""
    return bool(text) and _ARABIC.search(text) is not None


def starts_right_to_left(text: str) -> bool:
    """Whether the first letter of ``text`` is written right to left (Unicode's first strong character)."""
    for ch in text:
        kind = unicodedata.bidirectional(ch)
        if kind in ("R", "AL"):
            return True
        if kind == "L":
            return False
    return False


def _right_to_left(text: str) -> str:
    """Mark a label that starts with Arabic: it is laid out right to left (``\\rcarabic``)."""
    return rf"\rcarabic{{{text}}}"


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
    if ch in _GREEK_AS_LATIN:
        return _GREEK_AS_LATIN[ch]
    if ch.isspace():
        return " "
    if _ARABIC.match(ch) or ch in _BIDI_MARKS:
        return ch
    # Rare accented letter: keep its base letter.
    base = "".join(c for c in unicodedata.normalize("NFKD", ch) if not unicodedata.combining(c))
    if base and all(" " <= c <= "~" for c in base):
        return "".join(_LATEX_SPECIALS.get(c, c) for c in base)
    return ""  # emoji, ideogram, control character: dropped


def safe_text(text: Optional[object], max_length: int = DEFAULT_MAX_LENGTH, fallback: str = "",
              rtl: bool = True) -> str:
    """Turn any free text into LaTeX text that always compiles.

    A text that starts with an Arabic word is marked to be laid out right to
    left (unless ``rtl`` is false, for a part of a longer label).
    """
    if text is None:
        return fallback
    raw = unicodedata.normalize("NFC", str(text))
    raw = _SPACES.sub(" ", raw).strip()
    if max_length and len(raw) > max_length:
        raw = raw[: max(0, max_length - 3)].rstrip() + "..."
    out = "".join(_convert_char(ch) for ch in raw)
    # Three dots in a row would read as a range inside a PGF list (tick labels).
    out = re.sub(r"\.{3,}", r"\\ldots{}", out)
    out = _SPACES.sub(" ", out).strip()
    if out and rtl and starts_right_to_left(raw):
        out = _right_to_left(out)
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
    if ch in _GREEK_AS_LATIN:
        return _GREEK_AS_LATIN[ch]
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
    dollars go through :func:`safe_math`, so valid math is kept and broken
    math is shown as text. When the dollars are not balanced, the
    whole string is treated as plain text, so it still compiles.
    """
    if text is None:
        return ""
    raw = str(text)
    parts = raw.split("$")
    if len(parts) % 2 == 0 or len(parts) == 1:
        return safe_text(raw, max_length=max_length)
    rtl = starts_right_to_left(raw)
    out = []
    for index, part in enumerate(parts):
        if index % 2:
            math = safe_math(part, max_length=max_length)
            out.append(f"${math}$" if math else "")
        else:
            lead = " " if part[:1].isspace() else ""
            trail = " " if part[-1:].isspace() else ""
            out.append(lead + safe_text(part, max_length=0, rtl=False) + trail if part.strip()
                       else (" " if part else ""))
    joined = "".join(out).strip()
    return _right_to_left(joined) if rtl and joined else joined


# -- math labels -------------------------------------------------------------

_MATH_COMMANDS = {
    # Greek
    "alpha", "beta", "gamma", "delta", "epsilon", "varepsilon", "zeta", "eta", "theta",
    "vartheta", "iota", "kappa", "lambda", "mu", "nu", "xi", "pi", "varpi", "rho", "varrho",
    "sigma", "varsigma", "tau", "upsilon", "phi", "varphi", "chi", "psi", "omega",
    "Gamma", "Delta", "Theta", "Lambda", "Xi", "Pi", "Sigma", "Upsilon", "Phi", "Psi", "Omega",
    # operators and relations
    "cdot", "times", "div", "pm", "mp", "ast", "star", "circ", "bullet", "oplus", "otimes",
    "leq", "le", "geq", "ge", "neq", "ne", "approx", "equiv", "sim", "simeq", "cong", "propto",
    "ll", "gg", "in", "notin", "ni", "subset", "subseteq", "supset", "supseteq", "cup", "cap",
    "setminus", "emptyset", "varnothing", "forall", "exists", "neg", "wedge", "vee", "land",
    "lor", "perp", "parallel", "angle", "measuredangle", "triangle", "prime", "infty",
    "partial", "nabla", "sum", "prod", "int", "iint", "oint", "lim", "limsup", "liminf",
    "to", "mapsto", "rightarrow", "leftarrow", "leftrightarrow", "Rightarrow", "Leftarrow",
    "Leftrightarrow", "longrightarrow", "longleftarrow", "uparrow", "downarrow", "nearrow",
    "searrow", "rightleftharpoons", "iff", "implies", "mid", "nmid", "vert", "Vert",
    "ldots", "cdots", "vdots", "ddots", "dots", "colon", "degree", "hbar", "ell", "imath", "jmath", "Re", "Im",
    "aleph", "dagger", "N", "Z", "Q", "R", "C",
    # functions
    "log", "ln", "lg", "exp", "sin", "cos", "tan", "cot", "sec", "csc", "arcsin", "arccos",
    "arctan", "sinh", "cosh", "tanh", "coth", "min", "max", "sup", "inf", "det", "dim", "ker",
    "gcd", "deg", "arg", "Pr", "mod", "bmod", "pmod",
    # delimiters and spacing
    "left", "right", "big", "Big", "bigg", "Bigg", "bigl", "bigr", "Bigl", "Bigr",
    "langle", "rangle", "lfloor", "rfloor", "lceil", "rceil", "lbrace", "rbrace",
    "quad", "qquad", "displaystyle", "textstyle", "scriptstyle", "limits", "nolimits",
}

# Commands followed by arguments: number of brace groups (or single tokens).
_MATH_ARGUMENTS = {
    "frac": 2, "dfrac": 2, "tfrac": 2, "binom": 2, "sqrt": 1,
    "vec": 1, "hat": 1, "bar": 1, "tilde": 1, "dot": 1, "ddot": 1, "check": 1, "breve": 1,
    "widehat": 1, "widetilde": 1, "overline": 1, "underline": 1, "overrightarrow": 1,
    "overleftarrow": 1, "underbrace": 1, "overbrace": 1, "boxed": 1, "cancel": 1,
    "mathrm": 1, "mathbf": 1, "mathit": 1, "mathcal": 1, "mathbb": 1, "mathsf": 1, "mathtt": 1,
    "boldsymbol": 1, "operatorname": 1, "text": 1, "textrm": 1, "textbf": 1, "textit": 1,
    "mbox": 1, "ensuremath": 1,
}
_TEXT_ARGUMENT = {"text", "textrm", "textbf", "textit", "mbox", "operatorname"}
_NOT_IN_AMSMATH = {"degree", "N", "Z", "Q", "R", "C", "cancel", "measuredangle"}
_DELIMITERS = set("()[]|./<>") | {"\\{", "\\}", "\\|", "\\langle", "\\rangle", "\\lfloor",
                                   "\\rfloor", "\\lceil", "\\rceil", "\\vert", "\\Vert",
                                   "\\uparrow", "\\downarrow", "\\lbrace", "\\rbrace"}
_MATH_ESCAPES = set(",;:!{}|%$#&_ ")
_TOKEN = re.compile(r"\\[A-Za-z]+|\\.|[{}^_]|\s+|.", re.S)


class _Invalid(Exception):
    pass


def _tokens(text: str) -> List[str]:
    return _TOKEN.findall(text)


def _check_text(tokens: List[str]) -> None:
    for token in tokens:
        if token in ("^", "_", "$", "#", "%", "&", "~") or (token.startswith("\\") and token[1:] not in _MATH_ESCAPES):
            raise _Invalid(token)


#: Accented letters that both engines print in text.
_ACCENTED = frozenset("ÀÂÄÇÉÈÊËÎÏÔÖÙÛÜŸàâäçéèêëîïôöùûüÿŒœÆæÁÍÓÚÑáíóúñßÃÕãõÅåØø")


def _group(tokens: List[str], i: int) -> int:
    """Index after the argument that starts at ``i`` (a brace group or one token)."""
    while i < len(tokens) and tokens[i].isspace():
        i += 1
    if i >= len(tokens) or tokens[i] in ("}", "^", "_", "&", "#", "%", "$"):
        raise _Invalid("missing argument")
    if tokens[i] != "{":
        if tokens[i].startswith("\\") and tokens[i][1:] in _MATH_ARGUMENTS:
            raise _Invalid("command as argument")
        return i + 1
    depth = 0
    for j in range(i, len(tokens)):
        depth += {"{": 1, "}": -1}.get(tokens[j], 0)
        if depth == 0:
            return j + 1
    raise _Invalid("unbalanced braces")


def _check_math(tokens: List[str]) -> None:
    i, depth, opened, last_script = 0, 0, 0, None
    while i < len(tokens):
        token = tokens[i]
        if token.isspace():
            i += 1
            continue
        if not token.isascii():
            raise _Invalid("accented letter in math")                  # allowed inside \\text{...} only
        if token == "{":
            depth += 1
        elif token == "}":
            depth -= 1
            if depth < 0:
                raise _Invalid("unbalanced braces")
        elif token in ("^", "_"):
            if last_script == token:
                raise _Invalid("double script")
            start = i + 1
            while start < len(tokens) and tokens[start].isspace():
                start += 1
            end = _group(tokens, i + 1)
            _check_math(tokens[start + 1:end - 1] if tokens[start] == "{" else [tokens[start]])
            last_script = token
            i = end
            continue
        elif token in ("$", "#", "%", "&") or (len(token) == 1 and ord(token) < 32):
            raise _Invalid(token)
        elif token.startswith("\\"):
            name = token[1:]
            if name in _NOT_IN_AMSMATH:
                raise _Invalid(token)
            if name in ("left", "right"):
                opened += 1 if name == "left" else -1
                j = i + 1
                while j < len(tokens) and tokens[j].isspace():
                    j += 1
                if j >= len(tokens) or tokens[j] not in _DELIMITERS:
                    raise _Invalid("delimiter")
                i = j + 1
                last_script = None
                continue
            if name in _MATH_ARGUMENTS:
                j = i + 1
                if name == "sqrt" and j < len(tokens) and tokens[j] == "[":
                    while j < len(tokens) and tokens[j] != "]":
                        if tokens[j] in ("{", "}", "$"):
                            raise _Invalid("sqrt option")
                        j += 1
                    j += 1
                for _ in range(_MATH_ARGUMENTS[name]):
                    start = j
                    while start < len(tokens) and tokens[start].isspace():
                        start += 1
                    j = _group(tokens, j)
                    inner = tokens[start + 1:j - 1] if tokens[start] == "{" else [tokens[start]]
                    (_check_text if name in _TEXT_ARGUMENT else _check_math)(inner)
                i = j
                last_script = None
                continue
            if name not in _MATH_COMMANDS and name not in _MATH_ESCAPES:
                raise _Invalid(token)
        last_script = None
        i += 1
    if depth != 0 or opened != 0:
        raise _Invalid("unbalanced")


def safe_math(text: Optional[object], max_length: int = DEFAULT_MAX_LENGTH, fallback: str = "") -> str:
    """Make a label meant for math mode safe, without its ``$`` delimiters.

    A label such as ``\\frac{x-1}{x+2}`` or ``v_0`` is kept as it is when it
    can only compile: braces and ``\\left``/``\\right`` balanced, every command
    known to LaTeX and amsmath, every command given its arguments, no stray
    ``$ # % &`` and no double superscript. Anything else (a typo, an unknown
    or dangerous command, a long or broken string) is printed as plain text
    with :func:`safe_text` inside ``\\text{...}``, so it is still shown and
    the figure always compiles.
    """
    if text is None:
        return fallback
    raw = strip_dollars(str(text))
    if not raw.strip():
        return fallback
    if has_arabic(raw):
        return _arabic_math(raw, max_length) or fallback
    candidate = re.sub(r"\.{3,}", r"\\ldots ", engine_safe(unicodedata.normalize("NFC", raw)))
    if not candidate.isascii():                                          # \mathrm has no accented letters
        candidate = re.sub(r"\\mathrm(?=\{[^{}]*[^\x00-\x7f][^{}]*\})", r"\\text", candidate)
    try:
        if (max_length and len(raw) > max_length) or not all(c.isascii() or c in _ACCENTED for c in candidate):
            raise _Invalid("length or character")
        _check_math(_tokens(candidate))
        return candidate
    except _Invalid:
        cleaned = safe_text(raw, max_length=max_length)
        return rf"\text{{{cleaned}}}" if cleaned else fallback


_ARABIC_RUN = re.compile("[\u0600-\u06ff\u0750-\u077f\u0870-\u08ff\ufb50-\ufdff\ufe70-\ufeff\u200c-\u200f]"
                         "(?:[\u0600-\u06ff\u0750-\u077f\u0870-\u08ff\ufb50-\ufdff\ufe70-\ufeff\u200c-\u200f\\s]*"
                         "[\u0600-\u06ff\u0750-\u077f\u0870-\u08ff\ufb50-\ufdff\ufe70-\ufeff\u200c-\u200f])?")


def _arabic_math(raw: str, max_length: int) -> str:
    """A math label with Arabic words: each word run becomes ``\\text{...}``, the rest stays math.

    Math is set left to right, so a label that starts with Arabic has its
    parts put in reverse order, as a right-to-left line would show them.
    """
    if max_length and len(raw) > max_length:
        raw = raw[: max(0, max_length - 3)].rstrip() + "..."
    parts: List[str] = []
    position = 0
    for run in _ARABIC_RUN.finditer(raw):
        before = raw[position:run.start()].strip()
        if before:
            parts.append(safe_math(before, max_length=0))
        parts.append(rf"\text{{{safe_text(run.group(0), max_length=0, rtl=False)}}}")
        position = run.end()
    after = raw[position:].strip()
    if after:
        parts.append(safe_math(after, max_length=0))
    parts = [p for p in parts if p]
    if starts_right_to_left(raw):
        parts.reverse()
    return "\\ ".join(parts)


def math_label(text: Optional[object], max_length: int = DEFAULT_MAX_LENGTH) -> str:
    """:func:`safe_math` between dollars, or an empty string when nothing is left to show."""
    math = safe_math(text, max_length=max_length)
    return f"${math}$" if math else ""
