"""Turn the LaTeX text of a label into Typst markup.

The tools write labels in a small part of LaTeX: escaped special characters
(what :func:`rockcompass.render.escape.safe_text` produces), ``$...$`` and
``\\ensuremath`` math, font commands (``\\textbf``, ``\\footnotesize``,
``\\sffamily``...), colours, spaces, accents and line breaks. This module
reads exactly that.

Every piece of text becomes a Typst string literal (``#"..."``), so nothing a
person typed can be read as Typst code. Math goes to mitex (``#mi("...")``),
also as a string literal. A command this reader does not know keeps its
argument as text and is recorded in ``unknown``.
"""

import re
import unicodedata
from dataclasses import replace
from typing import Dict, List, Optional, Set, Tuple

from .options import FONT_SIZES, CMYKColor, Font, length, mix, size_ratio

# TeX points to Typst points (Typst's pt is the PostScript point).
TEX_PT = 72.0 / 72.27

#: \baselineskip of each LaTeX size at 10pt.
BASELINE_SKIPS = {5.0: 6.0, 7.0: 8.0, 8.0: 9.5, 9.0: 11.0, 10.0: 12.0, 12.0: 14.0, 14.4: 18.0,
                  17.28: 22.0, 20.74: 25.0, 24.88: 30.0}

#: Latin Modern design sizes, as lmodern's T1 font definitions pick them: (upper bound, design).
_SANS = ((8.5, 8), (9.5, 9), (11, 10), (15.5, 12), (1e9, 17))
_MONO = ((8.5, 8), (9.5, 9), (11, 10), (1e9, 12))
_ROMAN = ((5.5, 5), (6.5, 6), (7.5, 7), (8.5, 8), (9.5, 9), (11, 10), (15.5, 12), (1e9, 17))
_ROMAN_BOLD = ((5.5, 5), (6.5, 6), (7.5, 7), (8.5, 8), (9.5, 9), (11, 10), (1e9, 12))
_ROMAN_ITALIC = ((7.5, 7), (8.5, 8), (9.5, 9), (11, 10), (1e9, 12))


def _design(size: float, table) -> int:
    for bound, design in table:
        if size < bound:
            return design
    return table[-1][1]


# Italic corrections (thousandths of an em) of Latin Modern's italic and slanted
# text fonts, read from their T1 TFM files: \textit, \textsl and \emph end with
# \/, which adds the last letter's correction unless a comma or full stop follows.
_ITALIC_CORRECTION: Dict[Tuple[str, bool], Dict[str, int]] = {
    ('serif', False): {'a': 42,
     'b': 26,
     'c': 38,
     'd': 77,
     'e': 36,
     'f': 173,
     'g': 56,
     'h': 52,
     'i': 79,
     'j': 79,
     'k': 70,
     'l': 79,
     'm': 52,
     'n': 52,
     'o': 26,
     'p': 26,
     'q': 65,
     'r': 96,
     's': 38,
     't': 69,
     'u': 52,
     'v': 60,
     'w': 60,
     'x': 82,
     'y': 58,
     'z': 82,
     'B': 58,
     'C': 124,
     'D': 48,
     'E': 92,
     'F': 106,
     'G': 65,
     'H': 137,
     'I': 143,
     'J': 124,
     'K': 118,
     'L': 25,
     'M': 133,
     'N': 137,
     'O': 50,
     'P': 79,
     'Q': 50,
     'R': 21,
     'S': 98,
     'T': 118,
     'U': 137,
     'V': 153,
     'W': 153,
     'X': 109,
     'Y': 158,
     'Z': 118,
     '0': 135,
     '1': 135,
     '2': 135,
     '3': 135,
     '4': 135,
     '5': 135,
     '6': 135,
     '7': 135,
     '8': 135,
     '9': 135,
     '(': 135,
     ')': 1,
     '[': 167,
     ']': 81,
     '?': 67,
     '!': 96,
     "'": 94},
    ('serif', True): {'a': 52,
     'b': 32,
     'c': 32,
     'd': 72,
     'e': 32,
     'f': 166,
     'g': 59,
     'h': 62,
     'i': 77,
     'j': 77,
     'k': 62,
     'l': 72,
     'm': 62,
     'n': 62,
     'o': 32,
     'p': 32,
     'q': 69,
     'r': 88,
     's': 27,
     't': 62,
     'u': 62,
     'v': 50,
     'w': 50,
     'x': 72,
     'y': 62,
     'z': 77,
     'B': 42,
     'C': 110,
     'D': 37,
     'E': 77,
     'F': 91,
     'G': 40,
     'H': 135,
     'I': 141,
     'J': 108,
     'K': 105,
     'L': 17,
     'M': 135,
     'N': 135,
     'O': 37,
     'P': 65,
     'Q': 37,
     'R': 18,
     'S': 81,
     'T': 103,
     'U': 135,
     'V': 141,
     'W': 141,
     'X': 89,
     'Y': 147,
     'Z': 105,
     '0': 132,
     '1': 132,
     '2': 132,
     '3': 132,
     '4': 132,
     '5': 132,
     '6': 132,
     '7': 132,
     '8': 132,
     '9': 132,
     '(': 121,
     '[': 157,
     ']': 63,
     '?': 50,
     '!': 72,
     "'": 88},
    ('sans', False): {'a': 22,
     'b': 45,
     'c': 83,
     'd': 93,
     'e': 54,
     'f': 217,
     'g': 99,
     'h': 16,
     'i': 91,
     'j': 84,
     'k': 81,
     'l': 93,
     'm': 16,
     'n': 16,
     'o': 50,
     'p': 45,
     'q': 43,
     'r': 111,
     's': 79,
     't': 77,
     'u': 40,
     'v': 107,
     'w': 107,
     'x': 104,
     'y': 107,
     'z': 87,
     'B': 58,
     'C': 107,
     'D': 53,
     'E': 118,
     'F': 131,
     'G': 90,
     'H': 81,
     'I': 81,
     'J': 91,
     'K': 118,
     'M': 75,
     'N': 79,
     'O': 54,
     'P': 79,
     'Q': 54,
     'R': 81,
     'S': 79,
     'T': 137,
     'U': 81,
     'V': 161,
     'W': 160,
     'X': 118,
     'Y': 172,
     'Z': 118,
     '0': 111,
     '1': 111,
     '2': 111,
     '3': 111,
     '4': 111,
     '5': 111,
     '6': 111,
     '7': 111,
     '8': 111,
     '9': 111,
     '(': 131,
     ')': 22,
     '[': 164,
     ']': 83,
     '?': 91,
     '!': 58,
     "'": 77},
    ('sans', True): {'a': 49,
     'b': 49,
     'c': 80,
     'd': 106,
     'e': 58,
     'f': 217,
     'g': 99,
     'h': 42,
     'i': 109,
     'j': 102,
     'k': 73,
     'l': 106,
     'm': 42,
     'n': 42,
     'o': 54,
     'p': 51,
     'q': 58,
     'r': 108,
     's': 75,
     't': 70,
     'u': 56,
     'v': 93,
     'w': 93,
     'x': 78,
     'y': 93,
     'z': 80,
     'B': 49,
     'C': 99,
     'D': 51,
     'E': 106,
     'F': 120,
     'G': 80,
     'H': 75,
     'I': 75,
     'J': 75,
     'K': 104,
     'M': 75,
     'N': 75,
     'O': 54,
     'P': 75,
     'Q': 54,
     'R': 78,
     'S': 68,
     'T': 125,
     'U': 75,
     'V': 142,
     'W': 146,
     'X': 88,
     'Y': 146,
     'Z': 106,
     '0': 116,
     '1': 116,
     '2': 116,
     '3': 116,
     '4': 116,
     '5': 116,
     '6': 116,
     '7': 116,
     '8': 116,
     '9': 116,
     '(': 123,
     ')': 13,
     '[': 156,
     ']': 91,
     '?': 88,
     '!': 56,
     "'": 85},
}


# \sf@size of LaTeX's size10.clo: the size of a script set in text of a given size.
_SCRIPT_SIZES = ((5.0, 5.0), (6.0, 5.0), (7.0, 5.0), (8.0, 6.0), (9.0, 6.0), (10.0, 7.0), (12.0, 8.0),
                 (14.4, 10.0), (17.28, 12.0), (20.74, 14.4), (24.88, 20.74))
# Superscript and subscript shifts of the math symbol font (cmsy10: sup1 and sub1), in em.
_SUP_SHIFT = 0.412892
_SUB_SHIFT = 0.15


def _script_size(size: float) -> float:
    """The script size LaTeX uses for text of ``size`` points."""
    k = size_ratio()
    if k != 1.0:
        # sizes of a layout's font: LaTeX's math sizes where fontmath.ltx declares them, else 0.7
        for text, script in _SCRIPT_SIZES:
            if abs(text - size) < 0.01:
                return script
        return 0.7 * size
    best = min(_SCRIPT_SIZES, key=lambda pair: abs(pair[0] - size))
    return best[1] * size / best[0]


def family_name(font: Font) -> str:
    """The bundled font family LaTeX's ``lmodern`` would use for ``font``.

    Each Latin Modern design size is its own family (see scripts/build_fonts.py):
    8 pt sans text is set in the 8 pt design, as LaTeX does, not in a scaled 10 pt.
    """
    size = font.size
    if font.family == "sans":
        return "RC Sans 10" if font.bold else f"RC Sans {_design(size, _SANS)}"
    if font.family == "mono":
        return "RC Mono 10" if font.bold or font.italic else f"RC Mono {_design(size, _MONO)}"
    if font.smallcaps and not font.bold and not font.italic:
        return "RC Roman Caps 10"
    if font.bold and font.italic:
        return "RC Roman 10"
    if font.italic:
        return f"RC Roman {_design(size, _ROMAN_ITALIC)}"
    if font.bold:
        return f"RC Roman {_design(size, _ROMAN_BOLD)}"
    return f"RC Roman {_design(size, _ROMAN)}"


def baseline_skip(size: float) -> float:
    k = size_ratio()
    return BASELINE_SKIPS.get(round(size / k, 2), 1.2 * size / k) * k


def pt(value: float) -> str:
    """A length in TeX points written in Typst points."""
    v = value * TEX_PT
    text = f"{v:.4f}".rstrip("0").rstrip(".")
    return (text if text not in ("", "-0") else "0") + "pt"


def string(text: str) -> str:
    """A Typst string literal."""
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'


def rgb(color: Tuple[float, float, float]) -> str:
    if isinstance(color, CMYKColor):   # xcolor keeps it in CMYK: so does the PDF
        return "cmyk({}, {}, {}, {})".format(*(f"{round(c * 100, 3):g}%" for c in color.cmyk))
    return "rgb({}, {}, {})".format(*(f"{round(c * 100, 3):g}%" for c in color))


_CHARS = {
    "{": "{", "}": "}", "$": "$", "&": "&", "%": "%", "#": "#", "_": "_", " ": " ",
    "textbackslash": "\\", "textless": "<", "textgreater": ">", "textbar": "|",
    "ldots": "…", "dots": "…", "textellipsis": "…", "guillemotleft": "«", "guillemotright": "»",
    "oe": "œ", "OE": "Œ", "ae": "æ", "AE": "Æ", "o": "ø", "O": "Ø", "ss": "ß", "i": "ı", "j": "ȷ",
    "aa": "å", "AA": "Å", "l": "ł", "L": "Ł", "textdegree": "°", "textmu": "µ", "texttimes": "×",
    "textendash": "–", "textemdash": "—", "S": "§", "P": "¶", "copyright": "©", "pounds": "£",
    "textregistered": "®", "textperiodcentered": "·", "textbullet": "•", "euro": "€", "texteuro": "€",
    "textasciitilde": "~", "textasciicircum": "^", "textunderscore": "_", "textquotedbl": '"',
    "textquoteleft": "‘", "textquoteright": "’", "textquotedblleft": "“", "textquotedblright": "”",
    "textminus": "−", "textpm": "±", "textonehalf": "½", "textperthousand": "‰", "dag": "†",
    "ddag": "‡", "textdollar": "$", "slash": "/", "LaTeX": "LaTeX", "TeX": "TeX", "-": "",
    "/": "", "@": "",
}

_ACCENTS = {"'": "\u0301", "`": "\u0300", "^": "\u0302", '"': "\u0308", "~": "\u0303", "=": "\u0304",
            ".": "\u0307", "u": "\u0306", "v": "\u030c", "H": "\u030b", "c": "\u0327", "k": "\u0328",
            "r": "\u030a", "d": "\u0323", "b": "\u0331"}

#: Spaces in em (TeX's \, is 3/18 em, and so on).
_SPACES_EM = {",": 3 / 18, "thinspace": 3 / 18, ":": 4 / 18, ">": 4 / 18, "medspace": 4 / 18, ";": 5 / 18,
              "thickspace": 5 / 18, "!": -3 / 18, "negthinspace": -3 / 18, "quad": 1.0, "qquad": 2.0,
              "enspace": 0.5, "enskip": 0.5}

_SWITCHES = {"bfseries", "mdseries", "itshape", "slshape", "upshape", "scshape", "sffamily", "rmfamily",
             "ttfamily", "normalfont", "em", "bf", "it", "sf", "tt", "rm", "sc", "sl"} | set(FONT_SIZES)

_WRAPPERS = {"textbf", "textit", "emph", "textsl", "textsf", "texttt", "textrm", "textsc", "textup",
             "textmd", "textnormal", "underline", "textsuperscript", "textsubscript", "mbox", "hbox",
             "makebox", "text", "fbox", "uline", "textnormal"}

_IGNORED = {"centering", "raggedright", "raggedleft", "protect", "relax", "noindent", "null", "empty",
            "nobreak", "leavevmode", "unskip", "ignorespaces", "selectfont", "smash", "phantom", "hphantom",
            "vphantom", "displaystyle", "boldmath", "unboldmath", "noexpand", "xspace"}


def font_switches(text: str, font: Font) -> Font:
    """Apply the switches of a ``font=`` option (``\\footnotesize\\bfseries``)."""
    font = replace(font)
    for name, size in re.findall(r"\\([A-Za-z]+)(?:\{([\d.]+)\}\{[\d.]+\})?", text):
        if name == "fontsize" and size:
            font.size = float(size)
        else:
            _switch(font, name)
    return font


def _switch(font: Font, name: str) -> bool:
    if name in FONT_SIZES:
        font.size = FONT_SIZES[name] * size_ratio()
    elif name in ("bfseries", "bf"):
        font.bold = True
    elif name == "mdseries":
        font.bold = False
    elif name in ("itshape", "slshape", "it", "sl"):
        font.italic, font.upright = True, False
    elif name == "em":
        font.italic = not font.italic
    elif name == "upshape":
        font.italic, font.smallcaps = False, False
    elif name in ("scshape", "sc"):
        font.smallcaps = True
    elif name in ("sffamily", "sf"):
        font.family = "sans"
    elif name in ("rmfamily", "rm"):
        font.family = "serif"
    elif name in ("ttfamily", "tt"):
        font.family = "mono"
    elif name == "normalfont":
        font.family, font.bold, font.italic, font.smallcaps = "serif", False, False, False
    else:
        return False
    return True


def font_args(font: Font, base: Optional[Font] = None) -> List[str]:
    """The ``text()`` arguments that turn ``base`` into ``font``."""
    base = base or Font()
    args = []
    if family_name(font) != family_name(base):
        args.append(f"font: {string(family_name(font))}")
    if font.size != base.size:
        args.append(f"size: {pt(font.size)}")
    if font.bold != base.bold:
        args.append('weight: "bold"' if font.bold else 'weight: "regular"')
    if font.italic != base.italic:
        args.append('style: "italic"' if font.italic else 'style: "normal"')
    return args


class Reader:
    """Reads LaTeX text into Typst markup."""

    def __init__(self, text: str, font: Optional[Font] = None):
        self.text = text or ""
        self.i = 0
        self.font = font or Font()
        self.unknown: Set[str] = set()

    # -- tokens ---------------------------------------------------------------------
    def _italic_correction(self, body: str, font: Font) -> str:
        """The kern LaTeX's ``\\/`` adds after an italic group (none before ``,`` or ``.``)."""
        if self._peek() in (",", "."):
            return ""
        last = body.rstrip()[-1:] if body.rstrip() else ""
        family = font.family if font.family in ("serif", "sans") else None
        if family is None or not last:
            return ""
        value = _ITALIC_CORRECTION[(family, font.bold)].get(last, 0)
        return f"#h({value / 1000:.3f}em)" if value else ""

    def _peek(self) -> str:
        return self.text[self.i] if self.i < len(self.text) else ""

    def _skip_spaces(self) -> None:
        while self.i < len(self.text) and self.text[self.i] in " \t\n":
            self.i += 1

    def _group(self) -> str:
        """The raw text of the next argument (a {group} or one token)."""
        self._skip_spaces()
        if self._peek() == "{":
            depth, start = 0, self.i
            while self.i < len(self.text):
                ch = self.text[self.i]
                if ch == "\\":
                    self.i += 2
                    continue
                if ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                    if depth == 0:
                        self.i += 1
                        return self.text[start + 1:self.i - 1]
                self.i += 1
            return self.text[start + 1:]
        if self._peek() == "\\":
            start = self.i
            self.i += 1
            if self._peek().isalpha():
                while self._peek().isalpha():
                    self.i += 1
            else:
                self.i += 1
            return self.text[start:self.i]
        ch = self._peek()
        self.i += 1 if ch else 0
        return ch

    def _optional(self) -> Optional[str]:
        save = self.i
        self._skip_spaces()
        if self._peek() != "[":
            self.i = save
            return None
        depth, start = 0, self.i
        while self.i < len(self.text):
            ch = self.text[self.i]
            if ch == "[":
                depth += 1
            elif ch == "]":
                depth -= 1
                if depth == 0:
                    self.i += 1
                    return self.text[start + 1:self.i - 1]
            self.i += 1
        return self.text[start + 1:]

    def _math(self, closing: str) -> str:
        start = self.i
        while self.i < len(self.text):
            if self.text[self.i] == "\\":
                if self.text.startswith(closing, self.i):
                    break
                self.i += 2
                continue
            if self.text.startswith(closing, self.i):
                break
            self.i += 1
        body = self.text[start:self.i]
        self.i += len(closing)
        return body

    # -- reading ------------------------------------------------------------------------
    def read(self) -> str:
        return self._read_until(None, self.font)

    def _sub(self, text: str, font: Font) -> str:
        sub = Reader(text, font)
        out = sub.read()
        self.unknown |= sub.unknown
        return out

    def _read_until(self, stop: Optional[str], font: Font) -> str:  # noqa: C901
        out: List[str] = []
        buf: List[str] = []

        def flush() -> None:
            if buf:
                out.append("#" + string("".join(buf)))
                buf.clear()

        while self.i < len(self.text):
            ch = self.text[self.i]
            if stop and ch == stop:
                self.i += 1
                break
            if ch == "\\":
                self.i += 1
                nxt = self._peek()
                if nxt == "\\":                        # \\ line break
                    self.i += 1
                    self._optional()
                    flush()
                    out.append("#linebreak()")
                    continue
                if nxt.isalpha():
                    start = self.i
                    while self._peek().isalpha():
                        self.i += 1
                    name = self.text[start:self.i]
                    if self._peek() == "*":
                        self.i += 1
                    if self._peek() in " \t\n":
                        self._skip_spaces()
                        spaced = True
                    else:
                        spaced = False
                else:
                    name = nxt
                    self.i += 1
                    spaced = False
                # Switches change the font for the rest of the group.
                size = re.match(r"\{([\d.]+)\}\{[\d.]+\}", self.text[self.i:]) if name == "fontsize" else None
                if name in _SWITCHES or size:
                    new = replace(font)
                    if size:
                        new.size = float(size[1])
                        self.i += size.end()
                    else:
                        _switch(new, name)
                    flush()
                    rest = self._read_until(stop, new)
                    args = font_args(new, font)
                    body = f"#text({', '.join(args)})[{rest}]" if args else rest
                    if new.smallcaps and not font.smallcaps:
                        body = f"#smallcaps[{body}]"
                    out.append(body)
                    return "".join(out)
                if name == "color":
                    color = self._group()
                    flush()
                    rest = self._read_until(stop, font)
                    out.append(f"#text(fill: {rgb(mix(color))})[{rest}]")
                    return "".join(out)
                text = self._command(name, font, spaced)
                if text is None:
                    continue
                if text.startswith("\x00"):
                    buf.append(text[1:])
                else:
                    flush()
                    out.append(text)
                continue
            if ch == "{":
                self.i += 1
                flush()
                out.append(self._read_until("}", font))
                continue
            if ch == "}":
                self.i += 1
                continue
            if ch == "$":
                display = self.text.startswith("$$", self.i)
                self.i += 2 if display else 1
                body = self._math("$$" if display else "$")
                flush()
                out.append(self._math_markup(body, font))
                continue
            if ch == "~":
                self.i += 1
                buf.append("\u00a0")
                continue
            if ch in " \t\n":
                self._skip_spaces()
                buf.append(" ")
                continue
            if ch == "-" and self.text.startswith("---", self.i):
                self.i += 3
                buf.append("—")
                continue
            if ch == "-" and self.text.startswith("--", self.i):
                self.i += 2
                buf.append("–")
                continue
            if ch == "`" and self.text.startswith("``", self.i):
                self.i += 2
                buf.append("“")
                continue
            if ch == "'" and self.text.startswith("''", self.i):
                self.i += 2
                buf.append("”")
                continue
            if ch == "`":
                self.i += 1
                buf.append("‘")
                continue
            if ch == "'":
                self.i += 1
                buf.append("’")
                continue
            if ch == "&":
                self.i += 1
                buf.append(" ")
                continue
            self.i += 1
            buf.append(ch)
        flush()
        return "".join(out)

    def _math_markup(self, body: str, font: Optional[Font] = None) -> str:
        body = body.strip()
        if not body:
            return ""
        # In TeX math a bare * is the centred asterisk \ast; mitex would set a text one.
        body = re.sub(r"(?<!\\)\*", r"\\ast ", body)
        # a decimal comma, {,} in TeX: mitex would drop the braces and set it with a space after it
        body = re.sub(r"(?<=\d)\{,\}(?=\d)", r"\\mathord{,}", body)
        # an Arabic label in math is text (mitex does not know RockCompass's \rcarabic)
        body = body.replace("\\rcarabic{", "\\text{")
        # Text inside math (\text{...}) with escapes of its own is set by this reader, not mitex.
        body, texts = self._hoist_texts(body, font or self.font)
        # \ensuremath inside math is the math itself
        body = re.sub(r"\\ensuremath(?![a-zA-Z])", "", body)
        # \char47 (a slash kept from a separator) is the character itself
        body = re.sub(r"\\char\s*(\"[0-9A-Fa-f]+|'[0-7]+|`\\?.|\d+) ?", _char_math, body)
        # A prime next to a subscript (F_1', F'_1) is TeX's superscript \prime, stacked above the
        # subscript; mitex would set it beside the subscript.
        body = _PRIMES_BY_SUB.sub(_stacked_primes, body)
        if texts:
            return f"#rc-mi({string(body)}, ({', '.join(texts)},))"
        sub = re.fullmatch(r"_(?:\{\s*(\d+)\s*\}|(\d))", body)
        if sub and font is not None:
            # A number as a subscript alone (H$_{2}$): TeX sets it in roman at the script size,
            # lowered by its sub1 and followed by \scriptspace; Typst's math would lower it more.
            digits = sub.group(1) or sub.group(2)
            small = replace(font, size=_script_size(font.size), bold=False, italic=False)
            args = font_args(small, font)
            shift = 0.15 * font.size if font.size >= 9.99 else 1.0
            return (f"#box(baseline: {pt(shift)})[#text({', '.join(args)})[#{string(digits)}]]"
                    f"#h({pt(0.5)})")
        if body[0] in "_^" and "_" in body and "^" in body:
            # Scripts with no nucleus: TeX attaches both to an empty one, stacked.
            body = "{}" + body
        if body in ("+", "-", "\\pm", "\\mp"):
            # TeX gives the sign its font height and depth; Typst would give it its ink only.
            return f"#mi({string(body)})#box(width: 0pt, height: 0.666667em, baseline: 0.083333em)"
        return f"#mi({string(body)})"

    def _hoist_texts(self, body: str, font: Font) -> Tuple[str, List[str]]:
        """``\\text{...}`` groups whose text mitex would misread (escaped specials, math, accents)
        replaced by ``\\text{RCPHn}``, with the markup of each, set by this reader."""
        out: List[str] = []
        texts: List[str] = []
        i = 0
        pattern = re.compile(r"\\(text|textrm|mbox|textcolor)\s*\{")
        while True:
            match = pattern.search(body, i)
            if not match:
                out.append(body[i:])
                return "".join(out), texts
            j = match.end()
            k = _group_end(body, j)
            inner = body[j:k - 1] if body[k - 1:k] == "}" and k > j else body[j:k]
            out.append(body[i:match.start()])
            if match.group(1) == "textcolor" and body[k:k + 1] == "{":      # a part of the formula in its own colour
                end = _group_end(body, k + 1)
                out.append(f"\\text{{RCPH{len(texts)}}}")
                texts.append(f"[#text(fill: {rgb(mix(inner))})[{self._math_markup(body[k + 1:end - 1], font)}]]")
                i = end
                continue
            if re.search(r"[\\$`%~^{}#&]", inner):
                out.append(f"\\text{{RCPH{len(texts)}}}")
                texts.append(f"[{self._sub(inner, font)}]")
            else:
                out.append(body[match.start():k])
            i = k

    def _command(self, name: str, font: Font, spaced: bool) -> Optional[str]:  # noqa: C901
        """Markup for one command; a leading NUL marks plain text to add to the buffer."""
        if name in _ACCENTS:
            arg = self._group()
            if not arg.strip():
                # \^{} \~{}: the accent alone, as a spacing character
                return "\x00" + _SPACING_ACCENTS.get(name, "")
            base = self._sub(arg, font)
            literal = re.fullmatch(r'#"(.*)"', base)
            letter = literal.group(1) if literal else arg.replace("\\i", "i").replace("\\j", "j")
            if letter and not letter.startswith("#"):
                return "\x00" + unicodedata.normalize("NFC", letter[0] + _ACCENTS[name] + letter[1:])
            return base
        if name in _CHARS:
            if name in ("^", "~") or name.startswith("text") or name in ("ldots", "dots"):
                pass
            text = _CHARS[name]
            if name in ("{", "}", "$", "&", "%", "#", "_", " "):
                return "\x00" + text
            # Commands such as \textbackslash{} take an empty group.
            if self._peek() == "{" and self.text.startswith("{}", self.i):
                self.i += 2
            elif spaced:
                pass
            return "\x00" + text
        if name in _SPACES_EM:
            return f"#h({_SPACES_EM[name]:.4f}em)"
        if name in ("hspace", "kern", "hskip"):
            amount = self._group() if name == "hspace" else self._read_length()
            if "fill" in amount:
                return "#h(1fr)"
            return f"#h({pt(length(amount, font.size))})"
        if name in ("hfill", "hfil", "hss"):
            return "#h(1fr)"
        if name in ("vspace", "vskip", "smallskip", "medskip", "bigskip"):
            if name == "vspace":
                amount = length(self._group(), font.size)
            elif name == "vskip":
                amount = length(self._read_length(), font.size)
            else:
                amount = {"smallskip": 3.0, "medskip": 6.0, "bigskip": 12.0}[name]
            return f"#v({pt(amount)})"
        if name in ("newline", "linebreak", "par", "cr"):
            return "#linebreak()"
        if name == "strut":
            skip = baseline_skip(font.size)
            return f"#box(width: 0pt, height: {pt(skip)}, baseline: {pt(0.3 * skip)})"
        if name == "rule":
            raise_by = self._optional()
            width, height = self._group(), self._group()
            lift = length(raise_by, font.size) if raise_by else 0.0
            h = length(height, font.size)
            return (f"#box(width: {pt(length(width, font.size))}, height: {pt(h)}, "
                    f"baseline: {pt(-lift)}, fill: rc-current-color())")
        if name == "ce":
            from .mhchem import ce_markup

            return ce_markup(self._group(), font, self)
        if name in ("ensuremath", "(", "["):
            body = self._group() if name == "ensuremath" else self._math("\\)" if name == "(" else "\\]")
            return self._math_markup(body, font)
        if name == "scalebox":
            sx = float(self._group())
            sy_text = self._optional()
            sy = float(sy_text) if sy_text else sx
            body = self._sub(self._group(), font)
            return f"#rc-scalebox({sx:g}, {sy:g})[{body}]"
        if name == "shortstack":
            where = {"l": "left", "r": "right"}.get((self._optional() or "c").strip(), "center")
            lines = ", ".join(f"[{self._sub(line, font)}]" for line in split_lines(self._group()))
            return f"#rc-shortstack(({lines},), align: {string(where)})"
        if name == "textcolor":
            color, body = self._group(), self._group()
            return f"#text(fill: {rgb(mix(color))})[{self._sub(body, font)}]"
        if name == "colorbox":
            color, body = self._group(), self._group()
            return f"#box(fill: {rgb(mix(color))}, inset: {pt(3)})[{self._sub(body, font)}]"
        if name in _WRAPPERS:
            if name in ("makebox", "fbox", "framebox"):
                self._optional()
                self._optional()
            body = self._group()
            new = replace(font)
            if name == "textbf":
                new.bold = True
            elif name in ("textit", "textsl"):
                new.italic = True
            elif name == "emph":
                new.italic = not font.italic
            elif name == "textsf":
                new.family = "sans"
            elif name == "texttt":
                new.family = "mono"
            elif name == "textrm":
                new.family = "serif"
            elif name == "textup":
                new.italic = False
            elif name == "textmd":
                new.bold = False
            elif name == "textnormal":
                new.family, new.bold, new.italic = "serif", False, False
            elif name == "textsc":
                new.smallcaps = True
            elif name in ("textsuperscript", "textsubscript"):
                new.size = _script_size(font.size)
            inner = self._sub(body, new)
            args = font_args(new, font)
            if args:
                inner = f"#text({', '.join(args)})[{inner}]"
            if name in ("textit", "textsl", "emph") and new.italic:
                inner += self._italic_correction(body, new)
            if name == "textsc":
                inner = f"#smallcaps[{inner}]"
            elif name in ("underline", "uline"):
                inner = f"#underline[{inner}]"
            elif name in ("textsuperscript", "textsubscript"):
                # LaTeX sets the text as a math script: raised by the superscript
                # shift (lowered by the subscript one), \scriptspace after it.
                shift = font.size * (_SUP_SHIFT if name == "textsuperscript" else -_SUB_SHIFT)
                inner = f"#box(baseline: {pt(-shift)})[{inner}]#h({pt(0.5)})"
            elif name in ("mbox", "hbox", "makebox"):
                inner = f"#box[{inner}]"
            elif name == "fbox":
                inner = f"#box(stroke: {pt(0.4)}, inset: {pt(3)})[{inner}]"
            return inner
        if name in _IGNORED:
            if name in ("phantom", "hphantom", "vphantom"):
                return f"#hide[{self._sub(self._group(), font)}]"
            if name == "smash":
                return f"#box(height: 0pt)[{self._sub(self._group(), font)}]"
            return None
        if name == "rcarabic":   # a label that starts with Arabic: laid out right to left
            return f"#text(dir: rtl)[{self._sub(self._group(), font)}]"
        self.unknown.add("\\" + name)
        return None

    def _read_length(self) -> str:
        self._skip_spaces()
        match = re.match(r"[-+]?\d*\.?\d+\s*[a-z]{2}", self.text[self.i:])
        if not match:
            return "0pt"
        self.i += match.end()
        return match.group(0)


_SPACING_ACCENTS = {"^": "\u02c6", "~": "\u02dc", "'": "\u00b4", "`": "`", '"': "\u00a8", "=": "\u00af",
                    ".": "\u02d9", "u": "\u02d8", "v": "\u02c7", "H": "\u02dd", "c": "\u00b8"}


def _group_end(text: str, j: int) -> int:
    """The index just after the ``}`` that closes a group whose content starts at ``j``."""
    level, k = 1, j
    while k < len(text) and level:
        if text[k] == "\\":
            k += 2
            continue
        level += {"{": 1, "}": -1}.get(text[k], 0)
        k += 1
    return k


_SUB = r"_(?:\{[^{}]*\}|\\[A-Za-z]+|[^\s{}\\'^_])"
#: Primes after a subscript (``_1'``, ``_{12}''``) or before one (``'_1``), with no superscript.
_PRIMES_BY_SUB = re.compile(rf"(?P<sub>{_SUB})(?P<after>'+)(?!\s*\^)|(?P<before>'+)(?P<sub2>{_SUB})(?!\s*\^)")


def _stacked_primes(match: "re.Match[str]") -> str:
    sub = match.group("sub") or match.group("sub2")
    primes = match.group("after") or match.group("before")
    return sub + "^{" + "\\prime" * len(primes) + "}"


def _char_math(match) -> str:
    code = match.group(1)
    if code.startswith('"'):
        ch = chr(int(code[1:], 16))
    elif code.startswith("'"):
        ch = chr(int(code[1:], 8))
    elif code.startswith("`"):
        ch = code[-1]
    else:
        ch = chr(int(code))
    return {"\\": "\\backslash ", "{": "\\{", "}": "\\}", "$": "\\$", "#": "\\#", "%": "\\%", "&": "\\&",
            "_": "\\_", "^": "\\hat{}", "~": "\\sim "}.get(ch, ch)


def to_markup(text: str, font: Optional[Font] = None) -> Tuple[str, Set[str]]:
    """Typst markup for LaTeX ``text``, and the commands that were not understood."""
    reader = Reader(text, font)
    markup = reader.read()
    return markup, reader.unknown


def line_skips(text: str) -> List[str]:
    """The extra space of each ``\\\\[len]`` line break outside groups (``""`` where none is given)."""
    skips, depth, i = [], 0, 0
    while i < len(text):
        ch = text[i]
        if ch == "\\":
            if depth == 0 and text.startswith("\\\\", i):
                i += 2
                extra = ""
                if i < len(text) and text[i] == "[":
                    close = text.find("]", i)
                    if close > 0:
                        extra, i = text[i + 1:close].strip(), close + 1
                skips.append(extra)
                continue
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        i += 1
    return skips


def split_lines(text: str) -> List[str]:
    """Split LaTeX text at the ``\\\\`` that stand outside any group."""
    lines, depth, start, i = [], 0, 0, 0
    while i < len(text):
        ch = text[i]
        if ch == "\\":
            if depth == 0 and text.startswith("\\\\", i):
                lines.append(text[start:i])
                i += 2
                # \\[2pt]
                if i < len(text) and text[i] == "[":
                    close = text.find("]", i)
                    i = close + 1 if close > 0 else i
                start = i
                continue
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        i += 1
    lines.append(text[start:])
    return lines
