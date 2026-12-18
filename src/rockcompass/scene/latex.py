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
from typing import List, Optional, Set, Tuple

from .options import FONT_SIZES, Font, length, mix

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
    return BASELINE_SKIPS.get(round(size, 2), 1.2 * size)


def pt(value: float) -> str:
    """A length in TeX points written in Typst points."""
    v = value * TEX_PT
    text = f"{v:.4f}".rstrip("0").rstrip(".")
    return (text if text not in ("", "-0") else "0") + "pt"


def string(text: str) -> str:
    """A Typst string literal."""
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'


def rgb(color: Tuple[float, float, float]) -> str:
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
    for name in re.findall(r"\\([A-Za-z]+)", text):
        _switch(font, name)
    return font


def _switch(font: Font, name: str) -> bool:
    if name in FONT_SIZES:
        font.size = FONT_SIZES[name]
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
                if name in _SWITCHES:
                    new = replace(font)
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
                out.append(self._math_markup(body))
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

    def _math_markup(self, body: str) -> str:
        body = body.strip()
        if not body:
            return ""
        # In TeX math a bare * is the centred asterisk \ast; mitex would set a text one.
        body = re.sub(r"(?<!\\)\*", r"\\ast ", body)
        return f"#mi({string(body)})"

    def _command(self, name: str, font: Font, spaced: bool) -> Optional[str]:  # noqa: C901
        """Markup for one command; a leading NUL marks plain text to add to the buffer."""
        if name in _ACCENTS:
            arg = self._group()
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
        if name in ("ensuremath", "(", "["):
            body = self._group() if name == "ensuremath" else self._math("\\)" if name == "(" else "\\]")
            return self._math_markup(body)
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
            inner = self._sub(body, new)
            args = font_args(new, font)
            if args:
                inner = f"#text({', '.join(args)})[{inner}]"
            if name == "textsc":
                inner = f"#smallcaps[{inner}]"
            elif name in ("underline", "uline"):
                inner = f"#underline[{inner}]"
            elif name == "textsuperscript":
                inner = f"#super[{inner}]"
            elif name == "textsubscript":
                inner = f"#sub[{inner}]"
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
        self.unknown.add("\\" + name)
        return None

    def _read_length(self) -> str:
        self._skip_spaces()
        match = re.match(r"[-+]?\d*\.?\d+\s*[a-z]{2}", self.text[self.i:])
        if not match:
            return "0pt"
        self.i += match.end()
        return match.group(0)


def to_markup(text: str, font: Optional[Font] = None) -> Tuple[str, Set[str]]:
    """Typst markup for LaTeX ``text``, and the commands that were not understood."""
    reader = Reader(text, font)
    markup = reader.read()
    return markup, reader.unknown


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
