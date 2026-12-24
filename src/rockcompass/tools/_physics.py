"""What the electricity and magnetism tools share: units, numbers, words and a sketching kernel.

:class:`Sketch` is the drafting kernel (:class:`rockcompass.drafting.Drawing`)
with what a physics figure needs: vectors with their names, uniform fields
drawn as dots and crosses, arrows along a path, angles, small graphs. All
coordinates are paper centimetres; a tool converts its model with a
:class:`View`. Texts are placed where they touch no other text; one that has
to cross a line gets an opaque background, so it stays readable.
"""

import math
import re
from typing import Annotated, Any, Callable, Dict, List, Literal, Optional, Sequence, Set, Tuple, Union

import numpy as np
from pydantic import Field, PrivateAttr, field_validator, model_validator

from ..drafting import Drawing, pt, tikz
from ..drafting.drawing import _ANCHORS, Box
from ..drafting.scales import physical, text_factor
from ..errors import SpecError
from ..render.escape import safe_math, safe_mixed, safe_text
from ..style import (Ready, current, current_group, ground_color, ink, ordered, part, restored, stack, symbol_name, text_names,
                     wanted, write_label)
from ._base import BaseTool
from ._units import Measured, asked

Point = Tuple[float, float]

# -- constants (SI) -------------------------------------------------------------------
E_CHARGE = 1.602176634e-19
K_COULOMB = 8.9875517923e9
EPS_0 = 8.8541878128e-12
MU_0 = 1.25663706212e-6
U_MASS = 1.66053906660e-27
C_LIGHT = 299792458.0
LENGTH = {"m": 1.0, "dm": 0.1, "cm": 0.01, "mm": 0.001, "um": 1e-6, "nm": 1e-9}


# -- numbers ---------------------------------------------------------------------------

def sig(x: Optional[float], digits: int = 4) -> Optional[float]:
    """Rounded to a number of significant digits (for the facts)."""
    if x is None:
        return None
    x = float(x)
    if x == 0 or not math.isfinite(x):
        return x
    out = float(f"{x:.{max(0, digits - 1)}e}")
    return out + 0.0


def number(x: Optional[float], digits: int = 3, comma: bool = False) -> str:
    """A number for math mode: ``2.5``, ``1.6 \\times 10^{-19}``."""
    if x is None:
        return "?"
    x = float(x)
    if not math.isfinite(x):
        return "\\infty" if x > 0 else "-\\infty"
    if abs(x) < 1e-300:
        return "0"
    x = float(f"{x:.{digits - 1}e}")
    ex = math.floor(math.log10(abs(x)) + 1e-12)
    if -3 <= ex <= 3:
        text = f"{x:.{max(0, digits - 1 - ex)}f}"
        if "." in text:
            text = text.rstrip("0").rstrip(".")
    else:
        mant = f"{x / 10.0 ** ex:.{digits - 1}f}".rstrip("0").rstrip(".")
        power = f"10^{{{ex}}}"
        text = power if mant == "1" else "-" + power if mant == "-1" else f"{mant} \\times {power}"
    return text.replace(".", "{,}") if comma else text


_PREFIXES = ((1e9, "G"), (1e6, "M"), (1e3, "k"), (1.0, ""), (1e-3, "m"), (1e-6, "\\mu "), (1e-9, "n"), (1e-12, "p"))
#: Units written with a prefix (mA, kV...); the others take a power of ten.
PREFIXED = {"V", "A", "\\Omega", "F", "H", "s", "Hz", "W", "J", "C", "T", "N", "Wb", "VA", "var", "eV"}
_NO_LARGE = {"s", "T", "C", "F", "H", "Wb"}


def prefix_for(x: float, unit: str) -> Tuple[float, str]:
    """The factor and the prefix that write ``x`` with one to three digits before the point."""
    if unit not in PREFIXED or x == 0 or not math.isfinite(x):
        return 1.0, ""
    for factor, name in _PREFIXES:
        if abs(x) >= factor * 0.99995:
            if factor > 1 and unit in _NO_LARGE:
                continue
            return factor, name
    return (1e-12, "p") if abs(x) >= 1e-14 else (1.0, "")


def unit_text(unit: str, prefix: str = "") -> str:
    """A unit in upright letters: ``\\mathrm{mA}``, ``\\mu\\mathrm{F}``."""
    if unit == "deg":
        return "^\\circ"
    sign = ""
    if prefix.startswith("\\mu"):
        sign, prefix = "\\mu", ""
    if unit == "\\Omega":
        body = (f"\\mathrm{{{prefix}}}" if prefix else "") + "\\Omega"
    else:
        body = f"\\mathrm{{{prefix}{unit}}}"
    return sign + body


def quantity(x: Optional[float], unit: str, digits: int = 3, comma: bool = False) -> str:
    """A value with its unit, in math mode: ``2.5\\,\\mathrm{mA}``."""
    if x is None:
        return "?"
    if unit == "deg":
        return f"{number(x, digits, comma)}^\\circ"
    x = float(f"{x:.{digits - 1}e}") if math.isfinite(x) else x
    factor, prefix = prefix_for(x, unit)
    text = number(x / factor, digits, comma)
    return f"{text}\\,{unit_text(unit, prefix)}" if unit else text


def nice_step(span: float, count: int = 5) -> float:
    """A step of 1, 2, 2.5 or 5 times a power of ten that cuts ``span`` in about ``count``."""
    raw = max(span, 1e-300) / max(count, 1)
    power = 10.0 ** math.floor(math.log10(raw))
    for m in (1.0, 2.0, 2.5, 5.0, 10.0):
        if raw <= m * power * 1.0001:
            return m * power
    return 10 * power


# -- the specification every tool of the family shares ---------------------------------

class MissingData(SpecError):
    """A value that the figure needs is not given."""


#: The usual symbol of a field given as "?".
SYMBOLS = {
    "voltage": "U", "accelerating_voltage": "U", "gap": "d", "length": "L", "field": "B", "current": "I", "mass": "m",
    "charge": "q", "speed": "v", "angle": "\\alpha", "resistance": "R", "capacitance": "C", "inductance": "L", "emf": "E",
    "radius": "R", "frequency": "f", "electric_field": "E", "thickness": "e", "density": "n", "distance": "d",
    "hall_voltage": "U_H", "primary_turns": "N_1", "secondary_turns": "N_2", "primary_voltage": "U_1",
    "secondary_voltage": "U_2", "secondary_current": "I_2", "turns": "N", "time_constant": "\\tau", "period": "T",
    "initial_voltage": "U_0", "coil_resistance": "r", "screen_distance": "D", "area": "S", "deviation": "\\theta",
    "power": "P", "power_factor": "\\cos\\varphi", "impedance": "Z", "amplitude": "U_m", "force": "F", "moment": "p",
    "coil_field": "B", "line_voltage": "U", "phase_voltage": "V", "separation": "d", "strip_width": "\\ell",
}


class PhysicsSpec(Measured):
    """Fields shared by the electricity and magnetism tools."""

    title: Optional[str] = Field(None, max_length=120, description="Title above the figure.")
    statement: bool = Field(False, description="Draw only the setup and the data, for an exercise.")
    qualitative: bool = Field(False, description="Symbols instead of numbers.")
    results: bool = Field(False, description="Write the main computed values under the figure.")
    width: float = Field(13.0, ge=5, le=30, description="Width of the figure, in cm.")
    digits: int = Field(3, ge=2, le=6, description="Significant digits of the values written.")
    language: Literal["en", "fr"] = Field("en", description="Language of the words written by the tool.")
    decimal_sign: Optional[Literal[".", ","]] = Field(
        None, description="Decimal sign; a comma in French and a point in English when omitted.")
    monochrome: bool = Field(False, description="Black and grey only, for photocopies.")
    grid: Optional[bool] = Field(None, description="Grid lines on the graphs, to read or to plot values.")
    unknown: List[Annotated[str, Field(max_length=40)]] = Field(
        default_factory=list, max_length=12, description="Symbols whose value the reader has to find: ['d'] writes "
                                                         "'d = ?' instead of the value. Giving '?' as a value does it too.")
    labels: Dict[str, Union[Annotated[str, Field(max_length=60)], None]] = Field(
        default_factory=dict, max_length=20, description="Other names for the symbols written by the tool: {'B': 'B_0', "
                                                         "'E_1': 'E_A'}. null hides a label.")

    _partial: bool = PrivateAttr(False)
    #: What :meth:`Completion` found: values computed from the others, and values given that no field draws.
    _derived: List[Tuple[str, float, str]] = PrivateAttr(default_factory=list)
    _given: List[Tuple[str, float, str]] = PrivateAttr(default_factory=list)

    @model_validator(mode="before")
    @classmethod
    def _asked(cls, data: Any) -> Any:
        """The fields given as "?" are the unknowns of the exercise."""
        if not isinstance(data, dict):
            return data
        names = [SYMBOLS.get(name, name) for name in asked(data)]
        if names:
            given = data.get("unknown") or []
            data = dict(data, unknown=[*([given] if isinstance(given, str) else given), *names])
        elif isinstance(data.get("unknown"), str):
            data = dict(data, unknown=[data["unknown"]])
        return data

    @field_validator("labels", mode="before")
    @classmethod
    def _hidden(cls, value: Any) -> Any:
        return {k: None if v is False or v == "" else v for k, v in value.items()} if isinstance(value, dict) else value

    @property
    def symbolic(self) -> bool:
        """Symbols alone: a qualitative figure, but not an exercise drawn with a part of its data."""
        return self.qualitative and not self._partial

    @property
    def comma(self) -> bool:
        return (self.decimal_sign or ("," if self.language == "fr" else ".")) == ","


_GREEK = {"alpha", "beta", "gamma", "delta", "epsilon", "theta", "lambda", "mu", "nu", "rho", "sigma", "tau", "phi",
          "varphi", "omega", "Delta", "Phi", "Omega", "ell"}
_ATOM = re.compile(r"\\(?:mathrm|text|textbf)\{[^{}]*\}"
                   r"|(\\vec\{((?:[^{}]|\{[^{}]*\})*)\}|\\[a-zA-Z]+|[A-Za-z])"
                   r"(_\{(?:[^{}]|\{[^{}]*\})*\}|_\\[a-zA-Z]+|_[A-Za-z0-9])?('*)")


def canonical(name: str, pretty: bool = False) -> str:
    """One spelling for a symbol: ``$\\vec{F}_{1}$``, ``F_1`` and ``F1`` are the same."""
    s = re.sub(r"\\vec\{((?:[^{}]|\{[^{}]*\})*)\}|\\vec\s*", lambda m: m[1] or "", name.strip().strip("$").strip())
    s = re.sub(r"\\(?:mathrm|text)\{([^{}]*)\}", r"\1", s)
    m = re.fullmatch(r"(\\?)([A-Za-z]+?)_?(\d+)", s)
    if m and (len(m[2]) == 1 or m[2] in _GREEK):
        s = f"{m[1]}{m[2]}_{m[3]}"
    s = re.sub(r"(?<![\\A-Za-z])(" + "|".join(sorted(_GREEK, key=len, reverse=True)) + r")(?![A-Za-z])", r"\\\1", s)
    if pretty:
        return re.sub(r"_([A-Za-z0-9]{2,})", r"_{\1}", s)
    return re.sub(r"[{}\s]", "", s)


def renamed_symbols(text: str, names: Dict[str, Optional[str]]) -> str:
    """``text`` with each symbol of ``names`` (canonical) written its new way in the formulas, all at once."""

    def atom(m: "re.Match[str]") -> str:
        new = names.get(canonical(m[0])) if m[1] else None
        if not new:
            return m[0]
        if m[2] is None or "\\vec" in new:
            return new
        head = re.match(r"(\\[a-zA-Z]+|.)(.*)", new, re.S)            # the arrow stays, over the letter
        return f"\\vec{{{head[1]}}}{head[2]}" if head else new

    pieces = text.split("$")
    for i in range(1, len(pieces), 2):
        before = pieces[i]
        pieces[i] = _ATOM.sub(atom, before)
        for key, new in names.items():
            if new and pieces[i] == before and "\\" in key[1:]:                  # several symbols: L\\omega
                pattern = r"\s*".join(re.escape(t) for t in re.findall(r"\\[a-zA-Z]+|.", key))
                pieces[i] = re.sub(pattern + r"(?![a-zA-Z_])", lambda _, new=new: new, before)
    return "$".join(pieces)


def renamed(data: Any, **names: str) -> Any:
    """The usual symbols of a quantity read as its field: ``renamed(data, B="field")``."""
    if isinstance(data, dict):
        data = dict(data)
        for alias, field in names.items():
            if alias in data and field not in data:
                data[field] = data.pop(alias)
    return data


def flatten(model: Any, data: Any, kinds: dict, guess: Any = None) -> Any:
    """Put the fields of a scene given at the top level into ``scene``; read the other names of a scene type."""
    if not isinstance(data, dict):
        return data
    data = dict(data)
    own = {k for k in model.model_fields if k != "scene"}
    if "scene" not in data:
        kind = data.pop("type", None) or (guess(data) if guess else None)
        if kind is None:
            return data
        scene = {k: data.pop(k) for k in list(data) if k not in own}
        scene["type"] = kind
        data["scene"] = scene
    scene = data["scene"]
    if isinstance(scene, dict):
        scene = dict(scene)
        kind = scene.get("type")
        if kind is None and guess:
            kind = guess(scene)
        if isinstance(kind, str):
            key = kind.strip().lower().replace(" ", "_").replace("-", "_")
            scene["type"] = kinds.get(key, key)
        # a field of the scene written beside it
        for key in [k for k in data if isinstance(k, str) and k not in own and k != "scene" and k != "type"
                    and k not in ("caption", "decimalSign") and k not in scene]:
            scene[key] = data.pop(key)
        data["scene"] = scene
    return data


def require(qualitative: bool, **values: Any) -> None:
    """Refuse a figure with numbers when some of its data are missing."""
    missing = [name for name, value in values.items() if value is None]
    if missing and not qualitative:
        raise MissingData(f"Missing data: {', '.join(missing)}. Give the value(s); or set 'statement' to true to draw "
                          "the exercise with the data it has, or 'qualitative' to true to write symbols only.")


# -- particles ------------------------------------------------------------------------------

Label = Annotated[str, Field(max_length=40)]

#: Named particles: charge in units of e, mass in kg, name written on the figure.
PARTICLES = {
    "electron": (-1, 9.1093837015e-31, "e^-"),
    "positron": (1, 9.1093837015e-31, "e^+"),
    "proton": (1, 1.67262192369e-27, "p"),
    "antiproton": (-1, 1.67262192369e-27, "\\bar{p}"),
    "deuteron": (1, 3.3435837724e-27, "d"),
    "alpha": (2, 6.6446573357e-27, "\\alpha"),
}


class Particle(Measured):
    """A charged particle: a named one, or a charge and a mass."""

    name: Optional[Literal["electron", "positron", "proton", "antiproton", "deuteron", "alpha"]] = Field(
        None, description="A named particle; its charge and mass are known. Give 'label' to name another one.")
    charge: Optional[float] = Field(None, description="Signed charge in coulombs, for another particle.")
    charge_number: Optional[int] = Field(None, ge=-100, le=100, description="Or the charge in units of e: 1 for Na+, "
                                                                            "-2 for SO4 2-.")
    mass: Optional[float] = Field(None, gt=0, description="Mass in kg.")
    mass_u: Optional[float] = Field(None, gt=0, description="Or the mass in atomic mass units (u).")
    label: Optional[Label] = Field(None, description="Name on the figure, e.g. '^{39}K^+'.")

    @model_validator(mode="before")
    @classmethod
    def _forms(cls, data: Any) -> Any:
        if isinstance(data, str):
            return {"name": data.strip().lower()}
        if isinstance(data, dict):
            data = dict(data)
            for alias, field in (("q", "charge"), ("m", "mass"), ("z", "charge_number"), ("A", "mass_u")):
                if alias in data and field not in data:
                    data[field] = data.pop(alias)
            name = data.get("name")
            if isinstance(name, str):
                known = name.strip().lower()
                if known in PARTICLES:
                    data["name"] = known
                elif any(data.get(k) is not None for k in ("mass", "mass_u")):       # another particle, named by the user
                    data.setdefault("label", data.pop("name"))
        return data

    @model_validator(mode="after")
    def _complete(self) -> "Particle":
        if self.name is None:
            if self.charge is None and self.charge_number is None:
                raise ValueError("a particle needs a name ('electron', 'proton', 'alpha'...) or a charge")
            if self.mass is None and self.mass_u is None:
                raise ValueError("a particle needs a name or a mass ('mass' in kg or 'mass_u' in u)")
        if self.charge == 0 or self.charge_number == 0:
            raise ValueError("the particle must be charged")
        return self

    @property
    def q(self) -> float:
        if self.charge is not None:
            return self.charge
        number = self.charge_number if self.charge_number is not None else PARTICLES[self.name or "proton"][0]
        return number * E_CHARGE

    @property
    def m(self) -> float:
        if self.mass is not None:
            return self.mass
        if self.mass_u is not None:
            return self.mass_u * U_MASS
        return PARTICLES[self.name or "proton"][1]

    @property
    def symbol(self) -> str:
        if self.label:
            return self.label
        return PARTICLES[self.name][2] if self.name else "q"


# -- text size --------------------------------------------------------------------------

_CHAR = {" ": 0.33, "i": 0.29, "l": 0.29, "j": 0.33, "t": 0.38, "f": 0.38, "r": 0.41, "s": 0.41, "m": 0.85, "w": 0.73,
         ".": 0.28, ",": 0.28, ":": 0.28, ";": 0.28, "'": 0.28, "!": 0.28, "|": 0.28, "(": 0.39, ")": 0.39,
         "[": 0.28, "]": 0.28, "/": 0.5, "=": 1.34, "+": 1.0, "-": 0.95, "<": 1.34, ">": 1.34, "~": 0.33,
         "M": 0.95, "W": 1.02, "I": 0.42, "J": 0.55, "%": 0.83, "&": 0.78}
_WIDE = {"times": 1.2, "cdot": 0.72, "approx": 1.34, "simeq": 1.34, "neq": 1.34, "leq": 1.34, "geq": 1.34, "ll": 1.5,
         "gg": 1.5, "to": 1.5, "rightarrow": 1.5, "Rightarrow": 1.5, "infty": 1.0, "quad": 1.0, "qquad": 2.0,
         "wedge": 1.1, "pm": 1.2, "circ": 0.5, "ldots": 1.2, "dfrac": 0, "frac": 0, "sqrt": 0.85, "Omega": 0.72,
         "Phi": 0.72, "Delta": 0.83, "omega": 0.65, "varphi": 0.65, "phi": 0.6, "mu": 0.6, "cos": 1.6, "sin": 1.5,
         "tan": 1.6, "ln": 1.0, "exp": 1.6, "max": 1.9, "parallel": 0.9}
_FONTS = {"\\tiny": 5.0, "\\scriptsize": 7.0, "\\footnotesize": 8.0, "\\small": 9.0, "\\normalsize": 10.0,
          "\\large": 12.0, "\\Large": 14.4}
_NOTHING = {"mathrm", "text", "textbf", "textit", "vec", "mathbf", "left", "right", "displaystyle", "bfseries", "bar",
            "hat", "overrightarrow", "mathit", "boldsymbol", "underline", "overline"}


def _measure(text: str, i: int, stop: Optional[str], math_mode: bool) -> Tuple[float, float, float, int]:
    """Width (em), height above and depth below the line (em) of a LaTeX fragment."""
    width, up, down = 0.0, 0.7, 0.1
    n = len(text)

    def argument(j: int) -> Tuple[float, float, float, int]:
        while j < n and text[j] == " ":
            j += 1
        if j < n and text[j] == "{":
            return _measure(text, j + 1, "}", math_mode)
        if j < n and text[j] == "\\":
            m = re.match(r"\\([a-zA-Z]+|.)", text[j:])
            w, u, d, _ = _measure(m.group(0), 0, None, math_mode)
            return w, u, d, j + len(m.group(0))
        w, u, d, _ = _measure(text[j:j + 1], 0, None, math_mode)
        return w, u, d, j + 1

    while i < n:
        ch = text[i]
        if stop and ch == stop:
            return width, up, down, i + 1
        if ch == "$":
            math_mode = not math_mode
            i += 1
        elif ch == "{":
            w, u, d, i = _measure(text, i + 1, "}", math_mode)
            width, up, down = width + w, max(up, u), max(down, d)
        elif ch in "^_" and math_mode:
            w, u, d, i = argument(i + 1)
            width += 0.7 * w + 0.05
            if ch == "^":
                up = max(up, 0.42 + 0.7 * u)
            else:
                down = max(down, 0.18 + 0.7 * d)
        elif ch == "\\":
            m = re.match(r"\\([a-zA-Z]+|.)", text[i:])
            if not m:
                i += 1
                continue
            name = m.group(1)
            i += len(m.group(0))
            if name in ("frac", "dfrac", "tfrac"):
                w1, u1, d1, i = argument(i)
                w2, u2, d2, i = argument(i)
                k = 0.7 if name != "dfrac" else 1.0
                width += k * max(w1, w2) + 0.24
                up, down = max(up, 0.35 + k * (u1 + d1)), max(down, k * (u2 + d2) - 0.05)
            elif name in _NOTHING:
                if name in ("vec", "overrightarrow"):
                    up = max(up, 0.95)
            elif name in (",", ":", ";", "!", " "):
                width += {",": 0.17, ":": 0.22, ";": 0.28, "!": -0.17, " ": 0.33}[name]
            elif name[0].isalpha():
                width += _WIDE.get(name, 0.6)
            else:
                width += 0.5
            while i < n and text[i] == " " and name[0].isalpha():
                i += 1
        else:
            if not (math_mode and ch == " "):
                w = _CHAR.get(ch, 0.5)
                if ch.isupper() and ch not in _CHAR:
                    w = 0.75
                if not math_mode and ch in "=+<>-":
                    w = 0.6
                width += w * (1.04 if math_mode and ch.isalpha() else 1.0)
            i += 1
    return width, up, down, i


def label_size(text: str, font: str = "\\small") -> Tuple[float, float]:
    """Size (cm) of a LaTeX label, measured with the widths of the Latin Modern letters."""
    size = _FONTS.get(font.replace("\\bfseries", "").strip() or "\\normalsize", 9.0)
    lines = text.split("\\\\")
    widths, total = [], 0.0
    for line in lines:
        w, up, down, _ = _measure(line, 0, None, False)
        if "textbf" in line or "bfseries" in font:
            w *= 1.12
        widths.append(w)
        total += max(1.2, up + down) if len(lines) > 1 else up + down
    em = size / 72.27 * 2.54 * text_factor()
    return max(widths) * em + 0.07, total * em + 0.07


# -- colours ----------------------------------------------------------------------------

ROLES = {
    "E": "orange!80!red", "B": "teal!75!black", "force": "violet!85!black", "velocity": "blue!75!black",
    "current": "red!75!black", "weight": "brown!75!black", "path": "red!75!black", "plus": "red!70!black",
    "minus": "blue!65!black", "help": "gray!75!black", "line": "blue!60!black", "equi": "red!65!black",
    "metal": "gray!35", "zone": "teal!7", "black": "black", "voltage": "blue!75!black", "power": "orange!75!black",
    "north": "red!60", "south": "blue!45", "second": "blue!70!black", "third": "green!45!black",
    "fourth": "orange!80!black", "core": "gray!30", "wire": "black", "fill": "blue!10",
}
_MONO = {"metal": "black!25", "zone": "black!4", "help": "black!60", "north": "black!55", "south": "black!12",
         "core": "black!20", "fill": "black!8", "line": "black!75", "equi": "black!75"}
#: Dashes that tell the curves of a black and white figure apart.
SERIES = ("path", "second", "third", "fourth")
_MONO_DASH = {"path": "", "second": "dashed", "third": "densely dotted", "fourth": "dash dot"}

#: The names of the families of lines and symbols, by role: "the magnetic field in green" colours all of it.
FAMILIES = {"E": "electric_field", "B": "magnetic_field", "force": "force", "velocity": "velocity", "current": "current",
            "weight": "weight", "path": "path", "plus": "positive", "minus": "negative", "help": "guides",
            "line": "field_lines", "equi": "equipotentials", "voltage": "voltage", "power": "power", "wire": "wires",
            "second": "second", "third": "third", "fourth": "fourth", "north": "north", "south": "south"}


def factor() -> float:
    """The size factor that the style gives to the symbol being drawn (a size of 4 and more is a text's, in pt)."""
    size = current().get("size", 1.0)
    return size if size < 4 else 1.0


TIP = "Stealth[length=2.2mm, width=1.6mm]"
SMALL_TIP = "Stealth[length=1.7mm, width=1.3mm]"


def contour(V: np.ndarray, xs: np.ndarray, ys: np.ndarray, level: float) -> List[List[Point]]:
    """Level curves of a grid (marching squares), joined into polylines."""
    A = V - level
    A = np.where(A == 0, 1e-12 * (np.abs(V).max() or 1.0), A)
    s_ = np.sign(A)
    cells = np.argwhere((s_[:-1, :-1] != s_[:-1, 1:]) | (s_[:-1, :-1] != s_[1:, :-1]) | (s_[:-1, :-1] != s_[1:, 1:])
                        | (s_[:-1, 1:] != s_[1:, :-1]))
    ends: Dict[Tuple[str, int, int], List[Tuple[str, int, int]]] = {}

    def spot(key: Tuple[str, int, int]) -> Point:
        kind, j, i = key
        if kind == "h":
            a, b = A[j, i], A[j, i + 1]
            return (xs[i] + a / (a - b) * (xs[i + 1] - xs[i]), ys[j])
        a, b = A[j, i], A[j + 1, i]
        return (xs[i], ys[j] + a / (a - b) * (ys[j + 1] - ys[j]))

    for j, i in cells:
        keys = []
        if s_[j, i] != s_[j, i + 1]:
            keys.append(("h", j, i))
        if s_[j, i + 1] != s_[j + 1, i + 1]:
            keys.append(("v", j, i + 1))
        if s_[j + 1, i] != s_[j + 1, i + 1]:
            keys.append(("h", j + 1, i))
        if s_[j, i] != s_[j + 1, i]:
            keys.append(("v", j, i))
        if len(keys) == 4:      # a saddle: the value in the middle tells which corners are joined
            if (A[j:j + 2, i:i + 2].mean() > 0) == (s_[j, i] > 0):
                pairs = [(keys[0], keys[1]), (keys[2], keys[3])]
            else:
                pairs = [(keys[0], keys[3]), (keys[1], keys[2])]
        else:
            pairs = [(keys[0], keys[1])] if len(keys) == 2 else []
        for a, b in pairs:
            ends.setdefault(a, []).append(b)
            ends.setdefault(b, []).append(a)
    lines = []
    todo = set(ends)
    for start in sorted(ends, key=lambda k: len(ends[k])):   # open curves first, from their ends
        if start not in todo:
            continue
        chain = [start]
        todo.discard(start)
        while True:
            following = [k for k in ends[chain[-1]] if k in todo]
            if not following:
                break
            chain.append(following[0])
            todo.discard(following[0])
        if len(chain) > 2 and chain[0] in ends[chain[-1]]:
            chain.append(chain[0])
        if len(chain) > 2:
            lines.append([tuple(float(v) for v in spot(k)) for k in chain])
    return lines


class View:
    """A model's coordinates on the paper: a scale and an origin."""

    def __init__(self, k: float, origin: Point = (0.0, 0.0)) -> None:
        self.k, self.origin = k, origin

    def __call__(self, x: float, y: float) -> Point:
        return (self.origin[0] + self.k * x, self.origin[1] + self.k * y)

    def all(self, points: Sequence[Sequence[float]]) -> List[Point]:
        return [self(p[0], p[1]) for p in points]


def unit_vector(dx: float, dy: float) -> Point:
    n = math.hypot(dx, dy)
    return (dx / n, dy / n) if n > 0 else (0.0, 0.0)


def clip_line(points: Sequence[Point], low: Point, high: Point) -> List[List[Point]]:
    """The parts of a polyline inside a rectangle, cut at its border."""
    runs: List[List[Point]] = []
    run: List[Point] = []
    last: Optional[Tuple[Point, bool]] = None

    def inside(q: Point) -> bool:
        return low[0] <= q[0] <= high[0] and low[1] <= q[1] <= high[1]

    # a segment whose two ends are outside may still go through: give it a point inside
    full: List[Point] = []
    for p in points:
        if full and not inside(p) and not inside(full[-1]):
            a, (dx, dy), t0, t1 = full[-1], (p[0] - full[-1][0], p[1] - full[-1][1]), 0.0, 1.0
            for c, d in ((0, dx), (1, dy)):
                if abs(d) < 1e-300:
                    if not low[c] <= a[c] <= high[c]:
                        t1 = -1.0
                    continue
                u, v = sorted(((low[c] - a[c]) / d, (high[c] - a[c]) / d))
                t0, t1 = max(t0, u), min(t1, v)
            if t1 - t0 > 1e-9:
                m = (t0 + t1) / 2
                full.append((a[0] + m * dx, a[1] + m * dy))
        full.append((p[0], p[1]))
    for p in full:
        here = low[0] <= p[0] <= high[0] and low[1] <= p[1] <= high[1]
        if last is not None and here != last[1]:
            a, b = (p, last[0]) if here else (last[0], p)      # a inside, b outside
            t = 1.0
            for c in (0, 1):
                if b[c] < low[c]:
                    t = min(t, (low[c] - a[c]) / (b[c] - a[c]))
                elif b[c] > high[c]:
                    t = min(t, (high[c] - a[c]) / (b[c] - a[c]))
            edge = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
            if here:
                run = [edge]
            else:
                runs.append(run + [edge])
                run = []
        if here:
            run.append((float(p[0]), float(p[1])))
        last = (p, here)
    runs.append(run)
    return [r for r in runs if len(r) > 1]


def simplify(points: Sequence[Point], tolerance: float = 0.004) -> List[Point]:
    """A polyline without the points that change nothing (Douglas-Peucker, in centimetres)."""
    pts = [(float(p[0]), float(p[1])) for p in points]
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        if b - a < 2:
            continue
        (x0, y0), (x1, y1) = pts[a], pts[b]
        dx, dy = x1 - x0, y1 - y0
        n = math.hypot(dx, dy)
        far, index = -1.0, a
        for i in range(a + 1, b):
            px, py = pts[i][0] - x0, pts[i][1] - y0
            d = abs(px * dy - py * dx) / n if n > 1e-12 else math.hypot(px, py)
            if d > far:
                far, index = d, i
        if far > tolerance or b - a > 90:
            keep[index if far > tolerance else (a + b) // 2] = True
            middle = index if far > tolerance else (a + b) // 2
            stack += [(a, middle), (middle, b)]
    return [p for p, k in zip(pts, keep) if k]


class Sketch(Drawing):
    """The drafting kernel with the vocabulary of electricity and magnetism."""

    def __init__(self, spec: PhysicsSpec, words: Optional[Dict[str, str]] = None) -> None:
        super().__init__()
        self.spec = spec
        self.words = words or {}
        self.mono = spec.monochrome
        self.tints: List[Tuple[Box, str]] = []
        self._fields: List[Tuple[Callable[[float, float], bool], Box, bool, float]] = []
        self._later: List[Callable[[], None]] = []
        self.results: List[str] = []
        self.extra: List[str] = []
        self._dressed: Set[str] = set()
        self._unknown = {canonical(name) for name in spec.unknown}
        self._repeated = {canonical(name) for name, _, _ in spec._derived} if spec.results and not spec.statement else set()
        if not spec.symbolic:
            for name, x, unit in spec._derived:
                if spec.statement:
                    self._unknown.add(canonical(name))
                else:
                    self.results.append(self._written(name, x, unit))
            self.given(*[self._written(*row) for row in spec._given])
        self._names: Dict[str, Optional[str]] = {canonical(k): v and safe_math(v.strip("$")) for k, v in spec.labels.items()}
        self.extent: List[Box] = []
        self.labels: List[Tuple[str, Box]] = []
        self.crossed: List[str] = []

    def result(self, symbol: str, x: Optional[float], unit: str) -> None:
        """A computed value, written under the figure when the specification asks for the results."""
        if x is not None:
            self.results.append(f"${symbol} = {self.q(x, unit)}$")

    def join(self, a: Point, b: Point, gap: float) -> None:
        """A dashed line between two symbols of radius ``gap``, which it does not run over."""
        u = unit_vector(b[0] - a[0], b[1] - a[1])
        if math.dist(a, b) > 2 * gap:
            self.stroke((a[0] + gap * u[0], a[1] + gap * u[1]), (b[0] - gap * u[0], b[1] - gap * u[1]), "help", "thin", "dashed")

    def explain(self, symbol: str, formula: str) -> None:
        """The formula of a value of the results: ``B = mu_0 N I / L = 1.26 mT``."""
        start = f"${symbol} = "
        self.results = [f"{start}{formula} = {t[len(start):]}" if t.startswith(start) else t for t in self.results]

    def _written(self, symbol: str, x: float, unit: str) -> str:
        if unit in LENGTH or unit == "cm2":
            name = "\\mu\\mathrm{m}" if unit == "um" else f"\\mathrm{{{unit}}}" if unit != "cm2" else "\\mathrm{cm^2}"
            return f"${symbol} = {self.n(x)}\\,{name}$"
        if unit == "kg":
            x, unit = (x * 1000, "g") if 1e-6 <= x < 1 else (x, "kg")
            return f"${symbol} = {self.n(x)}\\,\\mathrm{{{unit}}}$"
        return f"${symbol} = {self.q(x, unit)}$"

    def _rows(self, items: Sequence[str], width: float) -> List[str]:
        """Texts side by side, on as many lines as the width of the figure asks for."""
        rows: List[List[str]] = [[]]
        for text in items:
            if rows[-1] and sum(label_size(t)[0] + 0.6 for t in rows[-1] + [text]) > width:
                rows.append([])
            rows[-1].append(text)
        return ["\\quad ".join(row) for row in rows]

    def data(self, *items: str) -> None:
        """The data of the exercise, above the figure."""
        if self.spec.symbolic:
            return
        with part("data"):
            self._data([t for t in map(self.dress, ordered("data", [t for t in items if t])) if t])

    def _data(self, items: Sequence[str]) -> None:
        texts = [t for t in map(self.item, items) if t]
        if not texts:
            return
        box = self.bounds()
        y = box.y1 + 0.2
        for line in reversed(self._rows(texts, max(box.x1 - box.x0, 0.62 * self.spec.width))):
            self._dressed.add(line)
            self.write(((box.x0 + box.x1) / 2, y), line, "south")
            y += label_size(line)[1] + physical(0.1)

    @staticmethod
    def item(text: str) -> str:
        """One of the texts written side by side on a line, with its own name, label and colour."""
        with part(*text_names(text)):
            look = current(kind="text")
            group = current_group()
            if look.get("write") == "symbol" and " = " in text:            # a symbol alone says nothing here
                return ""
            out = write_label(text, look)
            color = look.get("label_color") or look.get("color")
            if out and color and color != (group.get("label_color") or group.get("color")):
                out = rf"\textcolor{{{color}}}{{{out}}}"
        return str(out)

    def given(self, *texts: str) -> None:
        """Data that no part of the figure shows: written above it at the end, when they are not there already.

        Whatever enters a computation must be readable on the figure, in the
        exercise as in its solution.
        """
        self.extra += [t for t in texts if t and t not in self.extra]

    def _write_given(self) -> None:
        shown = [part for text, _ in self.labels for part in text.split("\\quad ")]
        for name in self.spec.unknown:                     # an unknown that no part of the figure names
            key = canonical(name)
            if not any(re.fullmatch(r"\$.* = \\,\?\$", part) and canonical(part[1:-1].split(" = ")[0]) == key
                       for part in shown + self.extra):
                self.extra.append(f"${self._math(name)} = \\,?$")
        drawn = " ".join(text for text, _ in self.labels)
        self.data(*[t for t in self.extra if t.strip("$") not in drawn])
        self.extra = []

    def _write_results(self) -> None:
        if not self.results or not self.spec.results or self.spec.statement or self.spec.symbolic:
            return
        with part("results"):
            self._result_rows([t for t in (self.item(self.dress(t, solved=True)) for t in ordered("results", self.results)) if t])

    def _result_rows(self, items: Sequence[str]) -> None:
        if not items:
            return
        box = self.bounds()
        y = box.y0 - physical(0.25)
        for line in self._rows(items, max(box.x1 - box.x0, 0.62 * self.spec.width)):
            self._dressed.add(line)
            self.put_text(((box.x0 + box.x1) / 2, y), line, "north", "\\small")
            y -= label_size(line)[1] + physical(0.12)

    # -- words, numbers, colours --------------------------------------------------------
    def t(self, word: str) -> str:
        """The word in the figure's language, safe for LaTeX."""
        return safe_text(self.words.get(word, word) if self.spec.language == "fr" else word)

    def q(self, x: Optional[float], unit: str) -> str:
        return quantity(x, unit, self.spec.digits, self.spec.comma)

    def n(self, x: Optional[float], digits: Optional[int] = None) -> str:
        return number(x, digits or self.spec.digits, self.spec.comma)

    def val(self, symbol: str, x: Optional[float], unit: str) -> str:
        """``$R = 4\\,\\mathrm{cm}$``, or ``$R$`` in a qualitative figure or without a value."""
        if x is None or self.spec.symbolic:
            return f"${symbol}$"
        return f"${symbol} = {self.q(x, unit)}$"

    def name(self, label: Optional[str], default: str = "") -> str:
        """A user's label as math (or as text when it holds ``$``)."""
        if label is None:
            return f"${default}$" if default else ""
        if "$" in label:
            return safe_mixed(label)
        body = safe_math(label)
        return f"${body}$" if body else ""

    def color(self, role: str) -> str:
        if self.mono:
            return _MONO.get(role, "black")
        return ROLES.get(role, role)

    def series(self, index: int, width: str = "very thick") -> str:
        """The line style of the n-th curve: a colour, or a dash pattern in black and white."""
        role = SERIES[index % len(SERIES)]
        if self.mono:
            dash = _MONO_DASH[role]
            return f"black, {width}" + (f", {dash}" if dash else "")
        return f"{ROLES[role]}, {width}"

    # -- the names chosen by the user ---------------------------------------------------
    @staticmethod
    def _math(name: str) -> str:
        """A symbol given by the user, as math."""
        return safe_math(canonical(name, pretty=True))

    def dress(self, text: str, solved: bool = False) -> str:
        """A text of the tool with the user's names, and "?" for the unknowns of an exercise."""
        if not text or "$" not in text or not (self._names or self._unknown or self._repeated) or text in self._dressed:
            return text
        parts = []
        for part in text.split("\\quad "):
            body = part[1:-1] if len(part) > 1 and part[0] == part[-1] == "$" and part.count("$") == 2 else ""
            name = canonical(body.split(" = ")[0]) if body else ""
            if name and name in self._unknown and not solved and "\\vec" not in body:
                part = f"${body.split(' = ')[0]} = \\,?$"
            if name and name in self._names and self._names[name] is None:
                continue
            if name and name in self._repeated and "\\quad " in text and not solved:      # a result, not a datum
                continue
            parts.append(renamed_symbols(part, self._names) if self._names else part)
        out = "\\quad ".join(parts)
        self._dressed.add(out)
        return out

    def place_text(self, candidates: Sequence[Tuple], label: str, font: str = "\\footnotesize", rotate: float = 0.0,
                   options: str = "", raw: bool = True) -> Tuple[Point, str]:
        with part(*text_names(label)):
            label = self.dress(label)
            if not label:
                return candidates[0][0], candidates[0][1]
            return super().place_text(candidates, label, font, rotate, options, raw)

    # -- texts --------------------------------------------------------------------------
    def _box(self, p: Point, label: str, anchor: str, font: str, rotate: float) -> Box:
        w, h = label_size(label, font)
        ax, ay = _ANCHORS.get(anchor, (0.5, 0.5))
        if abs(abs(rotate) - 90) < 1:
            w, h = h, w
            ax, ay = (1 - ay, ax) if rotate > 0 else (ay, 1 - ax)
        elif abs(rotate) > 1:
            a = math.radians(rotate)
            c, s = abs(math.cos(a)), abs(math.sin(a))
            cx = p[0] + (0.5 - ax) * w * math.cos(a) - (0.5 - ay) * h * math.sin(a)
            cy = p[1] + (0.5 - ax) * w * math.sin(a) + (0.5 - ay) * h * math.cos(a)
            w, h = w * c + h * s, w * s + h * c
            return Box(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
        return Box(p[0] - ax * w, p[1] - ay * h, p[0] + (1 - ax) * w, p[1] + (1 - ay) * h)

    def _ground(self, box: Box) -> str:
        x, y = (box.x0 + box.x1) / 2, (box.y0 + box.y1) / 2
        for tint, color in reversed(self.tints):
            if tint.x0 <= x <= tint.x1 and tint.y0 <= y <= tint.y1:
                return color
        return "white"

    def put_text(self, p: Point, text: str, anchor: str = "center", font: str = "\\small", rotate: float = 0.0,
                 options: str = "") -> None:
        if not isinstance(text, Ready):
            text = self.dress(text)
        if not text:
            return
        if self._look is None:
            super().put_text(p, text, anchor, font, rotate, options)
            return
        box = self._box(p, text, anchor, font, rotate)
        inner = box.grow(-0.02)
        from ..drafting.drawing import _segment_hits_box

        if "fill=" not in options and any(_segment_hits_box(a, b, inner) for a, b in self.segments):
            options = (options + ", " if options else "") + f"fill={self._ground(box)}"
        if "fill=" not in options or "none" not in options:
            self.labels.append((text, inner))
        super().put_text(p, text, anchor, font, rotate, options)

    def write(self, p: Point, text: str, anchor: str = "center", role: str = "black", font: str = "\\small",
              rotate: float = 0.0) -> None:
        """A text at a fixed place."""
        self.put_text(p, text, anchor, font, rotate, self._text_color(role))

    def _text_color(self, role: str) -> str:
        color = self.color(role)
        return "" if color == "black" else f"text={color}"

    def tag(self, p: Point, text: str, prefer: str = "above", role: str = "black", font: str = "\\small",
            distance: float = 0.1, extra: Sequence[Tuple[Point, str]] = ()) -> None:
        """The name of a point: around it, starting with ``prefer``, where it touches nothing."""
        if not text:
            return
        candidates: List[Tuple[Point, str]] = []
        d0 = physical(distance)
        sides = {"above": (0, 1, "south"), "below": (0, -1, "north"), "right": (1, 0, "west"), "left": (-1, 0, "east"),
                 "above right": (0.75, 0.75, "south west"), "above left": (-0.75, 0.75, "south east"),
                 "below right": (0.75, -0.75, "north west"), "below left": (-0.75, -0.75, "north east")}
        order = [prefer] + [k for k in sides if k != prefer]
        for k in (1.0, 2.6, 4.5):
            for name in order:
                dx, dy, anchor = sides[name]
                candidates.append(((p[0] + dx * d0 * k, p[1] + dy * d0 * k), anchor))
            if k == 1.0:
                candidates += list(extra)
        self.place_text(candidates, text, font, options=self._text_color(role))

    # -- lines --------------------------------------------------------------------------
    def tint(self, a: Point, b: Point, role: str = "zone") -> None:
        """A tinted rectangle (a field region)."""
        color = self.color(role)
        with part(family=("background",)):
            look = current(kind="fills")
            self.raw(rf"\fill[{color}] {pt(a)} rectangle {pt(b)};")
        if look:
            color = "white" if look.get("show") is False else ground_color(color, look)
        self.tints.append((Box(min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])), color))

    def path(self, points: Sequence[Point], role: str = "path", width: str = "very thick", style: str = "",
             closed: bool = False, register: bool = True) -> None:
        pts = simplify(points)
        options = ", ".join(p for p in (self.color(role), width, style) if p)
        with part(family=(FAMILIES.get(role, ""),)):
            self.line(pts, options, closed=closed, register=register)

    def stroke(self, a: Point, b: Point, role: str = "black", width: str = "thick", style: str = "",
               register: bool = True) -> None:
        self.path([a, b], role, width, style, register=register)

    def flow(self, points: Sequence[Point], role: str = "path", at: float = 0.5, tip: str = TIP) -> None:
        """An arrow head on a polyline, ``at`` a fraction of its length, pointing forward."""
        pts = [tuple(p) for p in points]
        lengths = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
        total = sum(lengths)
        if total < 1e-6:
            return
        goal, run = at * total, 0.0
        for a, b, length in zip(pts, pts[1:], lengths):
            if run + length >= goal and length > 1e-9:
                f = (goal - run) / length
                p = (a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1]))
                u = unit_vector(b[0] - a[0], b[1] - a[1])
                # the head's middle sits at the point
                end = (p[0] + u[0] * 0.1, p[1] + u[1] * 0.1)
                start = (p[0] - u[0] * 0.13, p[1] - u[1] * 0.13)
                with part(family=(FAMILIES.get(role, ""), "arrows")):
                    self.raw(rf"\draw[-{{{tip}}}, {self.color(role)}] {pt(start)} -- {pt(end)};")
                return
            run += length

    def vector(self, at: Point, direction: Point, length: float, label: str = "", role: str = "force",
               side: str = "", width: str = "very thick", centered: bool = False) -> Point:
        """A vector ``length`` cm long from ``at``, with its name beside the tip. Returns the tip."""
        u = unit_vector(*direction)
        if u == (0.0, 0.0):
            return at
        with part(symbol_name(label), family=("vectors", FAMILIES.get(role, ""))):
            return self._vector(at, u, current().get("length", length), label, role, side, width, centered)

    def _vector(self, at: Point, u: Point, length: float, label: str, role: str, side: str, width: str,
                centered: bool) -> Point:
        if centered:
            at = (at[0] - u[0] * length / 2, at[1] - u[1] * length / 2)
        tip = (at[0] + u[0] * length, at[1] + u[1] * length)
        self.raw(rf"\draw[-{{Latex[length=2.6mm, width=2mm]}}, {width}, {self.color(role)}] {pt(at)} -- {pt(tip)};")
        self._register([at, tip])
        self._register([at, tip])            # twice: a text on a vector is worse than on a thin line
        if label:
            self.name_vector(at, tip, label, role, side)
        return tip

    def name_vector(self, a: Point, b: Point, label: str, role: str = "force", side: str = "") -> None:
        """A vector's name: beside its tip or its middle, on the ``side`` asked for when it is free."""
        u = unit_vector(b[0] - a[0], b[1] - a[1])
        g = physical(0.1)
        found: List[Tuple[Point, str]] = []
        for f in (0.85, 0.5, 0.25):
            p = (a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1]))
            for s in (1, -1):
                n = (-u[1] * s, u[0] * s)
                found.append(((p[0] + n[0] * g, p[1] + n[1] * g), toward(n)))
        beyond = ((b[0] + u[0] * g, b[1] + u[1] * g), toward(u))
        found.insert(2, beyond)
        if side:
            wanted = {"above": "south", "below": "north", "left": "east", "right": "west"}.get(side)
            if side == "tip":
                found.remove(beyond)
                found.insert(0, beyond)
            else:
                found.sort(key=lambda item: 0 if wanted in item[1] else 1)
        self.place_text(found, label, "\\small", options=self._text_color(role))

    def symbol(self, p: Point, out: bool, role: str = "B", r: float = 0.1, width: str = "semithick",
               register: bool = True) -> None:
        """A dot in a circle (towards the reader) or a cross in a circle (away)."""
        with part(family=("symbols", FAMILIES.get(role, ""))):
            self._symbol(p, out, self.color(role), r * factor(), width, register)

    def _symbol(self, p: Point, out: bool, c: str, r: float, width: str, register: bool) -> None:
        self.raw(rf"\draw[{c}, {width}, fill=white] {pt(p)} circle ({tikz(r)});")
        if out:
            with ink():
                self.raw(rf"\fill[{c}] {pt(p)} circle ({tikz(0.32 * r)});")
        else:
            s = 0.7071 * r
            self.raw(rf"\draw[{c}, {width}] {pt((p[0] - s, p[1] - s))} -- {pt((p[0] + s, p[1] + s))} "
                     rf"{pt((p[0] - s, p[1] + s))} -- {pt((p[0] + s, p[1] - s))};")
        if register:
            self.texts.append(Box(p[0] - r, p[1] - r, p[0] + r, p[1] + r))

    def point(self, p: Point, r: float = 0.055, role: str = "black") -> None:
        with part(family=("points",)):
            r *= factor()
            self.raw(rf"\fill[{self.color(role)}] {pt(p)} circle ({tikz(r)});")
            self._register([(p[0] - r, p[1]), (p[0] + r, p[1])])

    def charge(self, p: Point, positive: bool, r: float = 0.17) -> None:
        """A charged ball with its sign."""
        with part(family=("charges", "positive" if positive else "negative")):
            self._charge(p, positive, r * factor())

    def _charge(self, p: Point, positive: bool, r: float) -> None:
        c = self.color("plus" if positive else "minus")
        if self.mono:
            c = "black!65" if positive else "black!35"
        self.raw(rf"\filldraw[fill={c}, draw=black, thin] {pt(p)} circle ({tikz(r)});")
        s = 0.55 * r
        self.raw(rf"\draw[white, line width=1pt] {pt((p[0] - s, p[1]))} -- {pt((p[0] + s, p[1]))};")
        if positive:
            self.raw(rf"\draw[white, line width=1pt] {pt((p[0], p[1] - s))} -- {pt((p[0], p[1] + s))};")
        self.texts.append(Box(p[0] - r, p[1] - r, p[0] + r, p[1] + r))

    def angle(self, c: Point, a0: float, a1: float, r: float, label: str = "", role: str = "black",
              arrow: bool = False, first: Sequence[Tuple[Point, str]] = ()) -> None:
        """The arc of an angle from ``a0`` to ``a1`` (degrees) and its name (``first``: the places to try before others)."""
        if abs(a1 - a0) < 0.3:
            return
        with part(symbol_name(label), family=("angles",)):
            self._angle(c, a0, a1, r * factor(), label, role, arrow, first)

    def _angle(self, c: Point, a0: float, a1: float, r: float, label: str, role: str, arrow: bool,
               first: Sequence[Tuple[Point, str]]) -> None:
        self.arc(c, r, a0, a1, f"{self.color(role)}, semithick", arrow=arrow)
        if label:
            mid = math.radians((a0 + a1) / 2)
            u = (math.cos(mid), math.sin(mid))
            g = physical(0.07)
            found = [((c[0] + u[0] * (r + k), c[1] + u[1] * (r + k)), toward(u)) for k in (g, 3 * g, 6 * g)]
            for f in (0.85, 0.15):
                b = math.radians(a0 + f * (a1 - a0))
                w = (math.cos(b), math.sin(b))
                found.append(((c[0] + w[0] * (r + g), c[1] + w[1] * (r + g)), toward(w)))
            # a narrow angle: its name goes outside, beside one of its sides
            turn = 1 if a1 > a0 else -1
            for end, way in ((a1, turn), (a0, -turn)):
                b = math.radians(end)
                w, n = (math.cos(b), math.sin(b)), (-math.sin(b) * way, math.cos(b) * way)
                for k in (1.0, 1.5, 0.7):
                    found.append(((c[0] + w[0] * r * k + n[0] * 1.4 * g, c[1] + w[1] * r * k + n[1] * 1.4 * g), toward(n)))
            found = [*first, *found]
            self.place_text(found, label, "\\small", options=self._text_color(role))

    def measure(self, a: Point, b: Point, label: str, side: str = "", at: Sequence[float] = ()) -> None:
        """A dimension line from a to b. The name of a vertical one is written level, on the ``side`` asked
        for (``at``: the heights to try first, as shares of its length)."""
        with part(symbol_name(label), family=("dimensions",)):
            self._measure_line(a, b, label, side, at)

    def _measure_line(self, a: Point, b: Point, label: str, side: str, at: Sequence[float]) -> None:
        if abs(b[1] - a[1]) < 1e-9 * max(1.0, abs(b[0] - a[0])):
            self._level_measure(a, b, label)
            return
        if abs(b[0] - a[0]) > 0.02 * abs(b[1] - a[1]):
            self.dimension(a, b, 0.0, label, font="\\small", extension_lines=False)
            return
        lo, hi = sorted((a[1], b[1]))
        x, height = a[0], hi - lo
        if height < 0.55:              # too short for its own arrows: they point at it from outside
            for y, way in ((lo, -1), (hi, 1)):
                self.arrow((x, y + way * 0.4), (x, y), "rc thin", "Stealth[length=1.9mm,width=0.75mm]")
            self.segment((x, lo), (x, hi), "rc thin")
        else:
            self.raw(rf"\draw[rc dim] {pt((x, lo))} -- {pt((x, hi))};")
            self._register([(x, lo), (x, hi)])
        if not label:
            return
        g = physical(0.09)
        found = []
        for f in (*at, 0.5, 0.72, 0.28, 0.9, 0.1):
            y = lo + f * height
            pair = [((x - g, y), "east"), ((x + g, y), "west")]
            found += pair[::-1] if side == "right" else pair
        found += [((x, hi + g), "south"), ((x + g, hi + g), "south east"), ((x, lo - g), "north"),
                  ((x + g, lo - g), "north east")]
        self.place_text(found, label, "\\small")

    def _level_measure(self, a: Point, b: Point, label: str) -> None:
        """A horizontal dimension line: its name above it, or clear of its ends when it is too short."""
        x0, x1 = sorted((a[0], b[0]))
        y, length = a[1], x1 - x0
        if length < 0.55:
            for x, way in ((x0, -1), (x1, 1)):
                self.arrow((x + way * 0.4, y), (x, y), "rc thin", "Stealth[length=1.9mm,width=0.75mm]")
            self.segment((x0, y), (x1, y), "rc thin")
        else:
            self.raw(rf"\draw[rc dim] {pt((x0, y))} -- {pt((x1, y))};")
            self._register([(x0, y), (x1, y)])
        if not label:
            return
        m, w = (x0 + x1) / 2, label_size(label)[0]
        found = [((m, y + 0.04), "south")]
        if length > w + 0.4:
            found += [((m + t * (length - w) / 2, y + 0.04), "south") for t in (0.6, -0.6)]
        found.append(((m, y - 0.06), "north"))
        end = 0.45 if length < 0.55 else physical(0.1)
        found += [((m, y - 0.22), "north"), ((x1 + end, y), "west"), ((x0 - end, y), "east"), ((m, y + 0.24), "south")]
        self.place_text(found, label, "\\small")

    # -- fields -------------------------------------------------------------------------
    def field(self, a: Point, b: Point, out: bool, spacing: float = 0.85,
              inside: Optional[Callable[[float, float], bool]] = None) -> None:
        """A uniform field across the page: dots (out) or crosses (in) over a rectangle.

        The symbols are written last, where they touch neither a line nor a text.
        """
        box = Box(min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))
        with part("field_symbols", family=("magnetic_field",)):
            look = current()
            if look.get("spacing"):
                spacing = look["spacing"]
            self._fields.append((inside or (lambda x, y: True), box, out, spacing, stack()))

    def _draw_fields(self) -> None:
        for inside, box, out, spacing, names in self._fields:
            with restored(names):
                self._draw_field(inside, box, out, spacing)

    def _draw_field(self, inside: Callable[[float, float], bool], box: Box, out: bool, spacing: float) -> None:
        from ..drafting.drawing import _segment_hits_box

        nx = max(1, int(round((box.x1 - box.x0) / spacing)))
        ny = max(1, int(round((box.y1 - box.y0) / spacing)))
        while nx * ny > 260:
            nx, ny = max(1, int(nx * 0.85)), max(1, int(ny * 0.85))
        sx, sy, r = (box.x1 - box.x0) / nx, (box.y1 - box.y0) / ny, 0.065 * factor()
        color = self.color("B")
        strokes, dots = [], []
        for i in range(nx):
            for j in range(ny):
                x, y = box.x0 + (i + 0.5) * sx, box.y0 + (j + 0.5) * sy
                if not inside(x, y):
                    continue
                area = Box(x - r - 0.05, y - r - 0.05, x + r + 0.05, y + r + 0.05)
                if any(area.overlap(t) > 0 for t in self.texts):
                    continue
                if any(_segment_hits_box(p, q, area) for p, q in self.segments):
                    continue
                if out:
                    strokes.append(f"{pt((x, y))} circle ({tikz(r)})")
                    dots.append(f"{pt((x, y))} circle (0.022)")
                else:
                    s = 0.8 * r
                    strokes.append(f"{pt((x - s, y - s))} -- {pt((x + s, y + s))} "
                                   f"{pt((x - s, y + s))} -- {pt((x + s, y - s))}")
        for k in range(0, len(strokes), 40):
            self.raw(rf"\draw[{color}, thin] " + " ".join(strokes[k:k + 40]) + ";")
        for k in range(0, len(dots), 40):
            with ink():                                       # the way of the field, whatever the colour of its rings
                self.raw(rf"\fill[{color}] " + " ".join(dots[k:k + 40]) + ";")

    # -- objects ------------------------------------------------------------------------
    def plate(self, a: Point, b: Point, positive: Optional[bool], side: int, thickness: float = 0.12,
              wired: bool = False) -> None:
        """A charged plate from a to b; its thickness and its signs lie on the ``side`` (left of a -> b: 1).

        ``wired``: a wire reaches its middle, which is kept free of signs.
        """
        with part("plates", "positive_plate" if positive else "negative_plate" if positive is not None else ""):
            self._plate(a, b, positive, side, thickness, wired)

    def _plate(self, a: Point, b: Point, positive: Optional[bool], side: int, thickness: float, wired: bool) -> None:
        u = unit_vector(b[0] - a[0], b[1] - a[1])
        n = (-u[1] * side, u[0] * side)
        c = (b[0] + n[0] * thickness, b[1] + n[1] * thickness)
        d = (a[0] + n[0] * thickness, a[1] + n[1] * thickness)
        self.raw(rf"\filldraw[fill={self.color('metal')}, draw=black, thin] "
                 + " -- ".join(pt(p) for p in (a, b, c, d)) + " -- cycle;")
        self._register([a, b, c, d], closed=True)
        if positive is None:
            return
        with part("signs"):
            self._signs(a, b, u, n, positive, thickness, wired)

    def _signs(self, a: Point, b: Point, u: Point, n: Point, positive: bool, thickness: float, wired: bool) -> None:
        length = math.hypot(b[0] - a[0], b[1] - a[1])
        count = int(current().get("count", max(2, int(length / 0.75))))
        if wired and count % 2:
            count += 1
        s = 0.07 * factor()
        role = self.color("plus" if positive else "minus")
        off = thickness + 0.14
        for i in range(count):
            t = (i + 0.5) / count * length
            p = (a[0] + u[0] * t + n[0] * off, a[1] + u[1] * t + n[1] * off)
            self.raw(rf"\draw[{role}, line width=0.8pt] {pt((p[0] - s, p[1]))} -- {pt((p[0] + s, p[1]))}"
                     + (rf" {pt((p[0], p[1] - s))} -- {pt((p[0], p[1] + s))}" if positive else "") + ";")
            self.texts.append(Box(p[0] - s, p[1] - s, p[0] + s, p[1] + s))

    def magnet(self, center: Point, angle: float, length: float, width: float,
               names: Tuple[str, str] = ("N", "S")) -> None:
        """A bar magnet; ``angle`` is the direction of its north pole (degrees)."""
        with part(family=("magnet",)):
            self._magnet(center, angle, length, width, names)

    def _magnet(self, center: Point, angle: float, length: float, width: float, names: Tuple[str, str]) -> None:
        a = math.radians(angle)
        u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))

        def at(s: float, w: float) -> Point:
            return (center[0] + u[0] * s + n[0] * w, center[1] + u[1] * s + n[1] * w)

        for s0, s1, role, name in ((0.0, length / 2, "north", names[0]), (-length / 2, 0.0, "south", names[1])):
            pts = [at(s0, -width / 2), at(s1, -width / 2), at(s1, width / 2), at(s0, width / 2)]
            with part("north_pole" if role == "north" else "south_pole"):
                self.raw(rf"\filldraw[fill={self.color(role)}, draw=black, thin] "
                         + " -- ".join(pt(p) for p in pts) + " -- cycle;")
                self._register(pts, closed=True)
                if name:
                    self.put_text(at((s0 + s1) / 2, 0), rf"\textbf{{{name}}}", "center", "\\small", 0.0,
                                  "fill=none" + (", text=white" if self.mono and role == "north" else ""))

    def needle(self, center: Point, angle: float, length: float = 0.55, width: float = 0.13) -> None:
        """A compass needle pointing to ``angle`` (degrees), its north half dark."""
        with part(family=("needles",)):
            self._needle(center, angle, length * factor(), width * factor())

    def _needle(self, center: Point, angle: float, length: float, width: float) -> None:
        a = math.radians(angle)
        u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
        side1 = (center[0] + n[0] * width / 2, center[1] + n[1] * width / 2)
        side2 = (center[0] - n[0] * width / 2, center[1] - n[1] * width / 2)
        for sign, role in ((1, "north"), (-1, "south")):
            tip = (center[0] + sign * u[0] * length / 2, center[1] + sign * u[1] * length / 2)
            with ink():                                    # its two halves stay different on a coloured compass
                self.raw(rf"\filldraw[fill={self.color(role)}, draw=black, very thin] {pt(tip)} -- {pt(side1)} -- "
                         rf"{pt(side2)} -- cycle;")
        r = length / 2
        self.texts.append(Box(center[0] - r * abs(u[0]) - 0.05, center[1] - r * abs(u[1]) - 0.05,
                              center[0] + r * abs(u[0]) + 0.05, center[1] + r * abs(u[1]) + 0.05))

    def element(self, kind: str, a: Point, b: Point, label: str = "", side: str = "", role: str = "black") -> None:
        """A small circuit element on the wire a -> b (its first end is a battery's positive plate)."""
        name = kind.split(":")[0]
        outer = stack()
        named = symbol_name(label) if label.startswith("$") and name != "wire" else ""
        with part("components", {"battery": "generator", "source": "generator"}.get(name, name) if name != "wire" else "wires", named):
            self._element(kind, a, b, label, side, role, outer)

    def _element(self, kind: str, a: Point, b: Point, label: str, side: str, role: str, outer: Sequence[str]) -> None:
        length = math.hypot(b[0] - a[0], b[1] - a[1])
        u = unit_vector(b[0] - a[0], b[1] - a[1])
        n = (-u[1], u[0])
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)

        def at(s: float, w: float = 0.0) -> Point:
            return (m[0] + u[0] * s + n[0] * w, m[1] + u[1] * s + n[1] * w)

        half, high = {"battery": (0.07, 0.3), "resistor": (0.45, 0.16), "meter": (0.26, 0.26), "source": (0.26, 0.26),
                      "switch": (0.35, 0.22), "lamp": (0.26, 0.26), "capacitor": (0.07, 0.3),
                      "inductor": (0.6, 0.16), "wire": (0.0, 0.0)}[kind.split(":")[0]]
        half = min(half, 0.45 * length)
        c = self.color(role)
        with restored(outer if half else stack()), part("wires"):
            if half:
                self.stroke(a, at(-half), role)
                self.stroke(at(half), b, role)
            else:
                self.stroke(a, b, role)
        name, _, letter = kind.partition(":")
        if name == "battery":
            self.stroke(at(-half, 0.3), at(-half, -0.3), role)
            self.stroke(at(half, 0.15), at(half, -0.15), role, "line width=2.2pt")
        elif name == "capacitor":
            for s in (-half, half):
                self.stroke(at(s, 0.3), at(s, -0.3), role, "very thick")
        elif name == "resistor":
            self.raw(rf"\draw[{c}, thick, fill=white] " + " -- ".join(
                pt(p) for p in (at(-half, high), at(half, high), at(half, -high), at(-half, -high))) + " -- cycle;")
            self._register([at(-half, high), at(half, high), at(half, -high), at(-half, -high)], closed=True)
        elif name == "inductor":
            loops, r = 4, half / 4
            sign = 1
            text = pt(at(-half))
            a0 = math.degrees(math.atan2(u[1], u[0]))
            for _ in range(loops):
                text += (f" arc[start angle={tikz(a0 + 180)}, end angle={tikz(a0 + 180 - 180 * sign)}, "
                         f"radius={tikz(r)}]")
            self.raw(rf"\draw[{c}, thick] {text};")
            self._register([at(-half, r), at(half, r)])
        elif name in ("meter", "source", "lamp"):
            self.raw(rf"\draw[{c}, thick, fill=white] {pt(m)} circle (0.26);")
            if name == "lamp":
                d = 0.26 * 0.7071
                self.raw(rf"\draw[{c}, thick] {pt((m[0] - d, m[1] - d))} -- {pt((m[0] + d, m[1] + d))} "
                         rf"{pt((m[0] - d, m[1] + d))} -- {pt((m[0] + d, m[1] - d))};")
            elif name == "source":
                self.raw(rf"\draw[{c}, thick] {pt((m[0] - 0.16, m[1]))} .. controls {pt((m[0] - 0.08, m[1] + 0.17))} "
                         rf"and {pt((m[0] - 0.03, m[1] + 0.1))} .. {pt(m)} .. controls {pt((m[0] + 0.03, m[1] - 0.1))} "
                         rf"and {pt((m[0] + 0.08, m[1] - 0.17))} .. {pt((m[0] + 0.16, m[1]))};")
            self.texts.append(Box(m[0] - 0.26, m[1] - 0.26, m[0] + 0.26, m[1] + 0.26))
            if letter:
                self.texts.pop()
                self.put_text(m, f"${letter}$" if "\\" in letter else f"\\textrm{{{letter}}}", "center", "\\small", 0.0,
                              "fill=none")
                self.texts.append(Box(m[0] - 0.26, m[1] - 0.26, m[0] + 0.26, m[1] + 0.26))
        elif name == "switch":
            self.stroke(at(-half), at(half * 0.8, 0.24) if letter != "closed" else at(half), role)
            for s in (-half, half):
                self.point(at(s), 0.045, role)
        if label:
            g = high + physical(0.08)
            found = [((m[0] + n[0] * g * s, m[1] + n[1] * g * s), toward((n[0] * s, n[1] * s))) for s in (1, -1)]
            wanted = {"above": "south", "below": "north", "left": "east", "right": "west"}.get(side)
            if wanted:
                found.sort(key=lambda item: 0 if wanted in item[1] else 1)
            self.place_text(found, label, "\\small", options=self._text_color(role))

    # -- output -------------------------------------------------------------------------
    def bounds(self) -> Box:
        xs = [p[0] for s in self.segments for p in s] + [v for b in self.texts for v in (b.x0, b.x1)]
        ys = [p[1] for s in self.segments for p in s] + [v for b in self.texts for v in (b.y0, b.y1)]
        boxes = [b for b, _ in self.tints] + self.extent
        xs += [v for b in boxes for v in (b.x0, b.x1)]
        ys += [v for b in boxes for v in (b.y0, b.y1)]
        if not xs:
            return Box(0, 0, 1, 1)
        return Box(min(xs), min(ys), max(xs), max(ys))

    def reserve(self, a: Point, b: Point) -> None:
        """Count a rectangle (a frame) in the bounds of the figure."""
        self.extent.append(Box(min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])))

    def later(self, action: Callable[[], None]) -> None:
        """Write something once every line is drawn (a tick label that must avoid the curves)."""
        names = stack()

        def run() -> None:
            with restored(names):
                action()

        self._later.append(run)

    def done(self) -> str:
        for action in self._later:
            action()
        self._later = []
        self._draw_fields()
        self._fields = []
        self._write_given()
        self._write_results()
        from ..drafting.drawing import _segment_hits_box

        #: the labels a line runs through, for the tests
        self.crossed = [t for t, box in self.labels if any(_segment_hits_box(a, b, box) for a, b in self.segments)]
        if self.spec.title:
            box = self.bounds()
            with part("title"):
                self.put_text(((box.x0 + box.x1) / 2, box.y1 + physical(0.18)),
                              rf"\textbf{{{safe_mixed(self.spec.title, 120)}}}", "south", "\\normalsize")
        return self.to_tikz()


def mirrored(name: str) -> str:
    """A side of the page or an anchor, for the same figure seen in a mirror: left for right, east for west."""
    swap = {"left": "right", "right": "left", "east": "west", "west": "east"}
    return " ".join(swap.get(word, word) for word in name.split(" "))


def toward(u: Point) -> str:
    """The anchor of a text written on the ``u`` side of a point."""
    a = math.degrees(math.atan2(u[1], u[0])) % 360
    names = ("west", "south west", "south", "south east", "east", "north east", "north", "north west")
    return names[int((a + 22.5) // 45) % 8]


# -- small graphs --------------------------------------------------------------------------

class Graph:
    """Axes, ticks and curves in a rectangle of the paper."""

    def __init__(self, sketch: Sketch, origin: Point, size: Tuple[float, float], x_range: Tuple[float, float],
                 y_range: Tuple[float, float], x_name: str = "", y_name: str = "", x_ticks: Optional[int] = 5,
                 y_ticks: Optional[int] = 4, grid: bool = False, x_labels: bool = True, y_labels: bool = True) -> None:
        self.s, self.origin, self.size = sketch, origin, size
        grid = grid if sketch.spec.grid is None else sketch.spec.grid
        lo, hi = y_range
        if hi - lo < 1e-300:
            hi, lo = hi + 1.0, lo - 1.0
        self.xr, self.yr = x_range, (lo, hi)
        self.names = (x_name, y_name)
        self.counts = (x_ticks, y_ticks)
        self.show = (x_labels, y_labels)
        self.grid = grid
        if sketch.spec.grid and not y_ticks:                # an empty graph to fill in: lines without values
            for k in range(1, 6):
                y = origin[1] + size[1] * k / 6
                sketch.segment((origin[0], y), (origin[0] + size[0], y), "gray!40, very thin", register=False)
        self.axes()

    def x(self, v: float) -> float:
        return self.origin[0] + (v - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.size[0]

    def y(self, v: float) -> float:
        return self.origin[1] + (v - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.size[1]

    def at(self, x: float, y: float) -> Point:
        return (self.x(x), self.y(y))

    def ticks(self, axis: int) -> List[float]:
        lo, hi = self.xr if axis == 0 else self.yr
        count = self.counts[axis]
        if not count:
            return []
        step = nice_step(hi - lo, count)
        first = math.ceil(lo / step - 1e-9)
        return [k * step for k in range(first, int(math.floor(hi / step + 1e-9)) + 1)]

    def axes(self) -> None:
        s, (x0, x1), (y0, y1) = self.s, self.xr, self.yr
        ox = min(max(0.0, x0), x1)
        oy = min(max(0.0, y0), y1)
        with part("grid"):
            self._grid_lines((x0, x1), (y0, y1))
        right = (self.x(x1) + 0.3, self.y(oy))
        top = (self.x(ox), self.y(y1) + 0.3)
        with part(family=("axes",)):
            s.arrow((self.x(x0), self.y(oy)), right, "semithick", TIP)
            s.arrow((self.x(ox), self.y(y0)), top, "semithick", TIP)
        for axis in (0, 1):
            for v in self.ticks(axis):
                p = self.at(v, oy) if axis == 0 else self.at(ox, v)
                d = (0, 0.06) if axis == 0 else (0.06, 0)
                with part(family=("ticks",)):
                    s.segment((p[0] - d[0], p[1] - d[1]), (p[0] + d[0], p[1] + d[1]), "thin", register=False)
        if self.names[0]:
            with part("x_axis_name", family=("axis_names",)):
                s.place_text([((right[0] + 0.06, right[1]), "west"), ((right[0] + 0.02, right[1] - 0.1), "north"),
                              ((right[0], right[1] + 0.1), "south")], self.names[0], "\\small")
        if self.names[1]:
            with part("y_axis_name", family=("axis_names",)):
                s.place_text([((top[0] + 0.12, top[1] - 0.05), "west"), ((top[0], top[1] + 0.05), "south"),
                              ((top[0] - 0.12, top[1] - 0.05), "east")], self.names[1], "\\small")
        s.later(self._tick_labels)
        self._cross = (ox, oy)

    def _grid_lines(self, xr: Tuple[float, float], yr: Tuple[float, float]) -> None:
        if not wanted("grid", self.grid):
            return
        s, (x0, x1), (y0, y1) = self.s, xr, yr
        light = "black!18" if s.mono else "gray!30"
        for v in self.ticks(0):
            s.segment(self.at(v, y0), self.at(v, y1), f"{light}, very thin", register=False)
        for v in self.ticks(1):
            s.segment(self.at(x0, v), self.at(x1, v), f"{light}, very thin", register=False)

    def _tick_labels(self) -> None:
        with part("ticks", "tick_labels"):
            self._write_ticks()

    def _write_ticks(self) -> None:
        s = self.s
        ox, oy = self._cross
        font = "\\footnotesize"
        for axis in (0, 1):
            if not self.show[axis]:
                continue
            values = self.ticks(axis)
            if len(values) > 1:
                step = values[1] - values[0]
                digits = max(0, -math.floor(math.log10(step) + 1e-9))
                if abs(step * 10 ** digits - round(step * 10 ** digits)) > 1e-6:
                    digits += 1
            else:
                digits = 1
            widest = max([label_size(f"${v:.{digits}f}$", font)[0] for v in values] or [0])
            skip = 1
            if axis == 0 and len(values) > 1:
                gap = abs(self.x(values[1]) - self.x(values[0]))
                skip = max(1, math.ceil((widest + 0.12) / max(gap, 1e-6)))
            for k, v in enumerate(values):
                inner = (axis == 0 and oy > self.yr[0] + 1e-12) or (axis == 1 and ox > self.xr[0] + 1e-12)
                if abs(v) < 1e-12 and (inner or axis == 1 and self.yr[0] >= 0 and self.show[0]):
                    if axis == 0 or inner:
                        continue
                if round(v / (values[1] - values[0])) % skip if len(values) > 1 else 0:
                    continue
                text = f"{v:.{digits}f}".replace(".", "{,}") if s.spec.comma else f"{v:.{digits}f}"
                if float(f"{v:.{digits}f}") == 0:
                    text = "0"
                p = self.at(v, oy) if axis == 0 else self.at(ox, v)
                g = physical(0.1)
                if axis == 0:
                    found = [((p[0], p[1] - g), "north"), ((p[0], p[1] + g), "south")]
                else:
                    found = [((p[0] - g, p[1]), "east"), ((p[0] + g, p[1]), "west")]
                costs = [(s.cost(s._box(q, f"${text}$", a, font, 0.0)), i) for i, (q, a) in enumerate(found)]
                cost, i = min(costs)
                if cost < 1000:
                    s.put_text(found[i][0], f"${text}$", found[i][1], font)

    def curve(self, f: Any, style: str = "", samples: int = 400, span: Optional[Tuple[float, float]] = None) -> None:
        """A curve: a function of x or a list of points, cut at the frame."""
        lo, hi = span or self.xr
        if callable(f):
            points = [(lo + (hi - lo) * i / samples, f(lo + (hi - lo) * i / samples)) for i in range(samples + 1)]
        else:
            points = list(f)
        margin = 0.02 * (self.yr[1] - self.yr[0])
        run: List[Point] = []
        for px, py in points:
            if math.isfinite(py) and self.yr[0] - margin <= py <= self.yr[1] + margin \
                    and self.xr[0] - 1e-9 * abs(self.xr[1] - self.xr[0]) <= px <= self.xr[1] * (1 + 1e-9) + 1e-300:
                run.append(self.at(px, py))
            else:
                self._run(run, style)
                run = []
        self._run(run, style)

    def _run(self, run: List[Point], style: str) -> None:
        if len(run) > 1:
            with part(family=("curves",)):
                self.s.line(simplify(run), style or self.s.series(0))

    def guide(self, a: Point, b: Point) -> None:
        """A thin dashed construction line between two points of the graph."""
        with part(family=("guides",)):
            self.s.segment(self.at(*a), self.at(*b), f"{self.s.color('help')}, thin, dashed", register=False)


def axis_name(sk: Sketch, symbol: str, unit: str, prefix: str) -> str:
    if sk.spec.qualitative or not unit:
        return f"${symbol}$"
    return f"${symbol}$ (${unit_text(unit, prefix)}$)"


def signal_graph(sk: Sketch, origin: Point, size: Tuple[float, float], x_span: Tuple[float, float],
                 low: float, high: float, x: Tuple[str, str] = ("t", "s"), y: Tuple[str, str] = ("e", "V"),
                 x_ticks: int = 6, y_ticks: int = 4, grid: bool = False) -> Tuple[Graph, float, float]:
    """Axes for a signal, in the units that suit its size. Returns the graph and the two scale factors:
    a point (t, e) in SI units is drawn at (t / fx, e / fy)."""
    fx, px = prefix_for(max(abs(x_span[0]), abs(x_span[1])), x[1])
    top = max(abs(low), abs(high))
    fy, py = prefix_for(top, y[1])
    low, high = min(0.0, low), max(0.0, high)
    if high - low < 1e-300:
        high = 1.0
    pad = 0.12 * (high - low)
    show = not sk.spec.qualitative
    g = Graph(sk, origin, size, (x_span[0] / fx, x_span[1] / fx),
              ((low - pad if low < 0 else 0.0) / fy, (high + pad if high > 0 else 0.0) / fy),
              axis_name(sk, x[0], x[1], px), axis_name(sk, y[0], y[1], py), x_ticks, y_ticks, grid, show, show)
    return g, fx, fy


class Completion:
    """The data of a scene completed from one another before it is drawn.

    A scene with a ``complete`` method receives one: ``derive`` sets a field
    computed from the others (an unknown of the exercise, a result of the
    solution), ``give`` keeps a datum that no field of the drawing holds, so
    that it is written all the same.
    """

    def __init__(self, spec: Any) -> None:
        self.asked = {canonical(name) for name in spec.unknown}
        self.qualitative = spec.qualitative
        self.updates: Dict[str, Any] = {}
        self.derived: List[Tuple[str, float, str]] = []
        self.given: List[Tuple[str, float, str]] = []

    def derive(self, field: str, value: Any, symbol: str, shown: float, unit: str) -> None:
        """``field`` takes ``value``; the figure writes ``symbol = shown unit``."""
        self.updates[field] = value
        self.derived.append((symbol, shown, unit))

    def give(self, symbol: str, value: Optional[float], unit: str) -> None:
        if value is not None:
            self.given.append((symbol, value, unit))

    @staticmethod
    def agree(what: str, found: float, given: float, unit: str = "") -> None:
        if abs(found - given) > 0.02 * abs(given):
            raise SpecError(f"The data disagree: the others give {what} = {found:.4g} {unit}, not {given:.4g} {unit}. "
                            "Leave one of them out and it will be computed.")


class PhysicsTool(BaseTool):
    """A tool of the family: ``figure`` draws, ``values`` computes.

    An exercise may lack data: what is given is written, the rest stays a
    symbol, and the figure takes the proportions of a qualitative one.
    """

    def figure(self, spec: Any) -> str:
        raise NotImplementedError

    def values(self, spec: Any) -> Dict[str, Any]:
        raise NotImplementedError

    @staticmethod
    def _part(spec: Any) -> Any:
        part = spec.model_copy(update={"qualitative": True, "statement": True})
        part._partial = True
        return part

    @staticmethod
    def completed(spec: Any) -> Any:
        """The specification with the values that follow from the others."""
        scene = getattr(spec, "scene", spec)
        if not hasattr(scene, "complete") or spec.qualitative:
            return spec
        found = Completion(spec)
        scene.complete(found)
        if not (found.updates or found.given):
            return spec
        if scene is spec:
            out = spec.model_copy(update=found.updates)
        else:
            out = spec.model_copy(update={"scene": scene.model_copy(update=found.updates)})
        out._derived, out._given = found.derived, found.given
        return out

    def to_tikz(self, spec: Any) -> str:
        spec = self.completed(spec)
        try:
            return self.figure(spec)
        except MissingData:
            if not (spec.statement or spec.unknown) or spec.qualitative:
                raise
            return self.figure(self._part(spec))

    def facts(self, spec: Any) -> Dict[str, Any]:
        spec = self.completed(spec)
        try:
            out = self.values(spec)
            if spec._derived:
                out = dict(out, computed_from_the_others={
                    canonical(name).replace("\\", ""): {"value": sig(x), "unit": unit.replace("\\Omega", "ohm")}
                    for name, x, unit in spec._derived})
            return out
        except MissingData as error:
            if not (spec.statement or spec.unknown) or spec.qualitative:
                raise
            return {"note": f"Drawn as an exercise. {str(error).split('. ')[0]}."}
