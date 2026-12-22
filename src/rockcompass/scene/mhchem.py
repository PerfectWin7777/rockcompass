"""mhchem's ``\\ce`` for Typst: formulas, charges and reaction arrows set as mhchem sets them.

LaTeX keeps mhchem; this module only writes the Typst side, so the two match.
The numbers are TeX's own for Computer Modern: a formula's letters are upright
roman at the text size, its counts are subscripts at the script size lowered by
the math font's ``sub1``, its charges superscripts raised to sit on a capital
letter, and the arrows are amsmath-style extensible arrows with their labels
placed as TeX places the limits of a big operator.
"""

import re
from dataclasses import replace
from typing import List, Optional, Tuple

from .options import Font

#: cmsy's quad (em) by design size: math spacing (mu) is a quad / 18.
_CMSY_QUAD = {5: 1.472241, 6: 1.277771, 7: 1.170641, 8: 1.062515, 9: 1.027771}
#: cmsy's sup_drop (em) by design size.
_CMSY_SUPDROP = {5: 0.494446, 6: 0.412033, 7: 0.353171, 8: 0.395834, 9: 0.351856}

#: cmr's quad (em) by design size: the em of a formula's text font.
_CMR_QUAD = {5: 1.361133, 6: 1.222209, 7: 1.138894, 8: 1.062515, 9: 1.027771, 10: 1.0, 12: 0.9791565,
             17: 0.917237}

#: Arrow spellings, longest first, and mhchem's names for them.
ARROWS = (("<=>>", "equilibriumRight"), ("<<=>", "equilibriumLeft"), ("<-->", "yieldsLeftRight"),
          ("<=>", "equilibrium"), ("<->", "mesomerism"), ("->", "yields"), ("<-", "yieldsLeft"))

#: A cap-height of Computer Modern roman (em): the height mhchem gives a formula's nucleus.
_CAP = 0.683332
#: Glue around ``+`` and ``=`` (em of the text font).
_PLUS_GLUE = 0.215277
_EQUAL_GLUE = 0.258334
#: Glue each side of a superscript minus (em of the script font).
_MINUS_GLUE = 0.129167
_SCRIPTSPACE = 0.5


def _quad(size: float) -> float:
    design = round(size)
    if design in _CMSY_QUAD and abs(design - size) < 0.01:
        return _CMSY_QUAD[design] * size
    return size


def em(size: float) -> float:
    """The quad of the roman font LaTeX uses at ``size``."""
    design = max((d for d in _CMR_QUAD if d <= size + 0.01), default=5)
    return _CMR_QUAD[design] * size


def mu(size: float) -> float:
    """TeX's math unit at a math size."""
    return _quad(size) / 18.0


def _supdrop(size: float) -> float:
    design = round(size)
    if design in _CMSY_SUPDROP and abs(design - size) < 0.01:
        return _CMSY_SUPDROP[design] * size
    return 0.386108 * size


def _sub1(size: float) -> float:
    return 0.15 * size if size >= 9.99 else 1.0


def _pt(value: float) -> str:
    text = f"{value:.4f}".rstrip("0").rstrip(".")
    return (text if text not in ("-0", "") else "0") + "pt"


def _string(text: str) -> str:
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


class Ce:
    """Writes one ``\\ce{...}`` argument as Typst markup."""

    def __init__(self, reader, font: Font):
        from .latex import _script_size, font_args

        self.reader = reader
        self.font = replace(font, family="serif", bold=False, italic=False, smallcaps=False)
        self.base = font
        self.size = font.size
        self.script = _script_size(font.size)
        self._font_args = font_args

    # -- pieces --------------------------------------------------------------------
    def _text(self, text: str, size: Optional[float] = None) -> str:
        font = self.font if size is None else replace(self.font, size=size)
        body = "#" + _string(text)
        args = self._font_args(font, self.base)
        return f"#text({', '.join(args)})[{body}]" if args else body

    def _script(self, body: str, shift: float) -> str:
        """``body`` (markup at the script size) lowered by ``shift`` (raised if negative)."""
        return f"#box(baseline: {_pt(shift)})[{body}]#h({_pt(_SCRIPTSPACE)})"

    def _subscript(self, digits: str) -> str:
        return self._script(self._text(digits, self.script), _sub1(self.size))

    def _charge(self, charge: str) -> str:
        parts = []
        for ch in charge:
            if ch == "-":
                glue = f"#h({_pt(_MINUS_GLUE * self.script)})"
                parts.append(glue + self._text("\u2013", self.script) + glue)
            else:
                parts.append(self._text(ch, self.script))
        shift = max(_CAP * self.size - _supdrop(self.script), 0.362892 * self.size)
        return self._script("".join(parts), -shift)

    def _space(self, amount: float) -> str:
        return f"#h({_pt(amount)})"

    # -- a formula -----------------------------------------------------------------
    def species(self, token: str) -> str:
        out: List[str] = []
        letters: List[str] = []

        def flush() -> None:
            if letters:
                out.append(self._text("".join(letters)))
                letters.clear()

        i = 0
        n = len(token)
        while i < n:
            ch = token[i]
            if ch.isdigit() and i > 0:
                j = i
                while j < n and (token[j].isdigit() or token[j] == "."):
                    j += 1
                flush()
                out.append(self._subscript(token[i:j]))
                i = j
                continue
            if ch == "^":
                j = i + 1
                if j < n and token[j] == "{":
                    k = token.find("}", j)
                    k = n if k < 0 else k
                    charge, i = token[j + 1:k], k + 1
                else:
                    k = j
                    while k < n and token[k].isdigit():
                        k += 1
                    while k < n and token[k] in "+-":
                        k += 1
                    charge, i = token[j:k], k
                flush()
                out.append(self._charge(charge))
                continue
            if ch == "_" and i + 1 < n:
                j = i + 1
                if token[j] == "{":
                    k = token.find("}", j)
                    k = n if k < 0 else k
                    digits, i = token[j + 1:k], k + 1
                else:
                    digits, i = token[j], j + 1
                flush()
                out.append(self._subscript(digits))
                continue
            if ch in "+-" and i == n - 1 and i > 0:
                flush()
                out.append(self._charge(ch))
                i += 1
                continue
            if ch in "*\u00b7\u2022":
                flush()
                thin = 3 * mu(self.size)
                out.append(self._space(thin) + f"#text(font: \"New Computer Modern Math\", size: {_pt(self.size)})[⋅]"
                           + self._space(thin))
                i += 1
                j = i
                while j < n and token[j].isdigit():
                    j += 1
                if j > i:
                    out.append(self._text(token[i:j]) + self._space(3 * mu(self.size)))
                    i = j
                continue
            letters.append(ch)
            i += 1
        flush()
        return "".join(out)

    def coefficient(self, text: str) -> str:
        if "/" in text:
            num, den = text.split("/", 1)
            return (f"#rc-ce-frac([{self._text(num, self.script)}], [{self._text(den, self.script)}], "
                    f"size: {_pt(self.size)})")
        return self._text(text)

    # -- arrows --------------------------------------------------------------------
    def _label(self, raw: Optional[str]) -> str:
        if raw is None or not raw.strip():
            return "none"
        raw = raw.strip()
        script = replace(self.base, size=self.script)
        if raw.startswith("{") and raw.endswith("}"):
            body = self.reader._sub(raw[1:-1], script)
        else:
            body = Ce(self.reader, script).write(raw)
        args = self._font_args(script, self.base)
        if args:
            body = f"#text({', '.join(args)})[{body}]"
        return f"[{body}]"

    def arrow(self, name: str, above: Optional[str], below: Optional[str]) -> str:
        ex = 0.430555 * self.size
        return (f"#rc-ce-arrow({_string(name)}, {self._label(above)}, {self._label(below)}, "
                f"size: {_pt(self.size)}, em: {_pt(em(self.size))}, ex: {_pt(ex)}, mu: {_pt(mu(self.script))}, "
                f"thick: {_pt(5 * mu(self.size))})")

    # -- the whole argument ----------------------------------------------------------
    def write(self, text: str) -> str:
        out: List[str] = []
        for kind, value in _tokens(text):
            if kind == "space":
                continue
            if kind == "arrow":
                name, above, below = value
                out.append(self.arrow(name, above, below))
            elif kind == "plus":
                glue = self._space(_PLUS_GLUE * self.size)
                out.append(glue + self._text("+") + glue)
            elif kind == "equal":
                glue = self._space(_EQUAL_GLUE * self.size)
                out.append(glue + self._text("=") + glue)
            elif kind == "coef":
                out.append(self.coefficient(value) + self._space(3 * mu(self.size)))
            else:
                out.append(self.species(value))
        return "".join(out)


def _bracket(text: str, i: int) -> Tuple[Optional[str], int]:
    """The ``[...]`` group at ``i`` (braces nest), or ``None``."""
    if i >= len(text) or text[i] != "[":
        return None, i
    depth = 0
    j = i + 1
    while j < len(text):
        ch = text[j]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        elif ch == "]" and depth == 0:
            return text[i + 1:j], j + 1
        j += 1
    return text[i + 1:], len(text)


_COEF = re.compile(r"(\d+/\d+|\d+(?:\.\d+)?)(?=[A-Z(\[]|$)")


def _tokens(text: str):
    i = 0
    n = len(text)
    while i < n:
        if text[i].isspace():
            while i < n and text[i].isspace():
                i += 1
            yield "space", None
            continue
        for spelling, name in ARROWS:
            if text.startswith(spelling, i):
                i += len(spelling)
                above, i = _bracket(text, i)
                below, i = _bracket(text, i) if above is not None else (None, i)
                yield "arrow", (name, above, below)
                break
        else:
            j = i
            depth = 0
            while j < n and (depth > 0 or not text[j].isspace()):
                if text[j] == "{":
                    depth += 1
                elif text[j] == "}":
                    depth -= 1
                j += 1
            word = text[i:j]
            i = j
            if word == "+":
                yield "plus", None
            elif word == "=":
                yield "equal", None
            else:
                match = _COEF.match(word)
                if match and (match.end() < len(word) or re.fullmatch(r"\d+/\d+|\d+", word)):
                    yield "coef", match.group(1)
                    rest = word[match.end():]
                    if rest:
                        yield "species", rest
                else:
                    yield "species", word


def ce_markup(text: str, font: Font, reader) -> str:
    """Typst markup for the argument of ``\\ce`` set in ``font``."""
    return Ce(reader, font).write(text)
