"""Quantities written as people write them: ``"400 V"``, ``"1,5 mT"``, ``"10 cm"``, ``"2 × 10^-15 kg"``.

A text is read as a number and a unit; the unit is reduced to the base units,
compared with the one the field is in, and converted. A unit of another kind
(a radius in amperes) is refused with a message that says what was expected.
"""

import math
import re
from contextvars import ContextVar
from typing import Any, ClassVar, Dict, List, Mapping, Optional, Tuple, Union

from pydantic import model_validator

from ._base import Spec

# kg, m, s, A, turn, division of a screen
Dims = Tuple[int, int, int, int, int, int]
_0: Dims = (0, 0, 0, 0, 0, 0)

_UNITS: Dict[str, Tuple[float, Dims]] = {
    "g": (1e-3, (1, 0, 0, 0, 0, 0)), "u": (1.66053906660e-27, (1, 0, 0, 0, 0, 0)),
    "m": (1.0, (0, 1, 0, 0, 0, 0)), "s": (1.0, (0, 0, 1, 0, 0, 0)), "min": (60.0, (0, 0, 1, 0, 0, 0)),
    "h": (3600.0, (0, 0, 1, 0, 0, 0)), "A": (1.0, (0, 0, 0, 1, 0, 0)), "Hz": (1.0, (0, 0, -1, 0, 0, 0)),
    "N": (1.0, (1, 1, -2, 0, 0, 0)), "J": (1.0, (1, 2, -2, 0, 0, 0)), "eV": (1.602176634e-19, (1, 2, -2, 0, 0, 0)),
    "W": (1.0, (1, 2, -3, 0, 0, 0)), "VA": (1.0, (1, 2, -3, 0, 0, 0)), "var": (1.0, (1, 2, -3, 0, 0, 0)),
    "C": (1.0, (0, 0, 1, 1, 0, 0)), "V": (1.0, (1, 2, -3, -1, 0, 0)), "ohm": (1.0, (1, 2, -3, -2, 0, 0)),
    "S": (1.0, (-1, -2, 3, 2, 0, 0)), "F": (1.0, (-1, -2, 4, 2, 0, 0)), "H": (1.0, (1, 2, -2, -2, 0, 0)),
    "T": (1.0, (1, 0, -2, -1, 0, 0)), "G": (1e-4, (1, 0, -2, -1, 0, 0)), "Wb": (1.0, (1, 2, -2, -1, 0, 0)),
    "deg": (math.pi / 180, _0), "rad": (1.0, _0), "%": (0.01, _0),
    "turn": (1.0, (0, 0, 0, 0, 1, 0)), "rpm": (1 / 60, (0, 0, -1, 0, 1, 0)), "div": (1.0, (0, 0, 0, 0, 0, 1)),
}
_PREFIX = {"f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "m": 1e-3, "c": 1e-2, "d": 0.1, "k": 1e3, "K": 1e3, "M": 1e6,
           "G": 1e9, "T": 1e12}
_NO_PREFIX = {"min", "h", "deg", "%", "turn", "rpm", "div", "u", "G"}
_WORDS = {
    "volt": "V", "volts": "V", "ampere": "A", "amperes": "A", "ampère": "A", "ampères": "A", "amp": "A", "amps": "A",
    "ohms": "ohm", "farad": "F", "farads": "F", "henry": "H", "henrys": "H", "henries": "H", "tesla": "T", "teslas": "T",
    "gauss": "G", "hertz": "Hz", "watt": "W", "watts": "W", "metre": "m", "metres": "m", "meter": "m", "meters": "m",
    "mètre": "m", "mètres": "m", "sec": "s", "second": "s", "seconds": "s", "seconde": "s", "secondes": "s",
    "newton": "N", "newtons": "N", "coulomb": "C", "coulombs": "C", "weber": "Wb", "webers": "Wb", "degree": "deg",
    "degrees": "deg", "degré": "deg", "degrés": "deg", "degre": "deg", "degres": "deg", "radian": "rad", "radians": "rad",
    "turns": "turn", "tour": "turn", "tours": "turn", "tr": "turn", "rev": "turn", "spire": "turn", "spires": "turn",
    "division": "div", "divisions": "div", "joule": "J", "joules": "J", "divs": "div", "VAr": "var", "VAR": "var",
}
_SUPERSCRIPTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+")
_NUMBER = re.compile(
    r"((?:[+-]?(?=10\s*(?:\^|\*\*)))|[+-]?(?:\d{1,3}(?: \d{3})+|\d+)?(?:[.,]\d+)?)"                         # 10 000 or 1,5 (or nothing: 10^4)
    r"(?:[eE]([+-]?\d+)|\s*(?:[x*.]\s*|(?=10\s*(?:\^|\*\*)))10\s*(?:\^|\*\*)\s*[({]?\s*([+-]?\d+)\s*[)}]?)?")


def _plain(text: str) -> str:
    """The text without LaTeX, with one spelling for each symbol."""
    s = text.strip().strip("$").replace("{,}", ",")
    s = re.sub(r"\\(?:mathrm|text|textrm|rm|mathbf|unit|si|SI)\b", "", s)
    s = re.sub(r"\\(?:mu|micro|textmu)\b\s*", "u", s)
    s = re.sub(r"\\(?:Omega|ohm|varOmega)\b", "ohm", s)
    s = re.sub(r"\\(?:times|cdot)\b", "x", s)
    s = re.sub(r"\^?\s*\\circ\b", "deg", s.replace("{\\circ}", "\\circ"))
    s = re.sub(r"\\[,;:! ]|~|[\u00a0\u202f\u2009]", " ", s).replace("\\%", "%")
    s = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+", lambda m: "^" + m[0].translate(_SUPERSCRIPTS), s)
    for old, new in (("\u2212", "-"), ("\u2013", "-"), ("×", "x"), ("·", "."), ("⋅", "."), ("\u03a9", "ohm"),
                     ("\u2126", "ohm"), ("µ", "u"), ("\u03bc", "u"), ("°", "deg"), ("Ohm", "ohm"), ("OHM", "ohm")):
        s = s.replace(old, new)
    return s.replace("{", "").replace("}", "").strip()


def _term(name: str) -> Optional[Tuple[float, Dims]]:
    name = _WORDS.get(name, name)
    if name in _UNITS:
        return _UNITS[name]
    prefix, rest = name[:1], _WORDS.get(name[1:], name[1:])
    if prefix in _PREFIX and rest in _UNITS and rest not in _NO_PREFIX:
        factor, dims = _UNITS[rest]
        return factor * _PREFIX[prefix], dims
    return None


def read_unit(text: str) -> Optional[Tuple[float, Dims]]:
    """A unit such as ``kV/cm``, ``m^-3``, ``N.m/rad`` or ``cm2``: its size and its dimensions."""
    s = _plain(text).replace("**", "^").replace(" per ", "/").replace(" par ", "/").strip()
    s = re.sub(r"\btr/mn\b", "tr/min", s)
    if not s:
        return 1.0, _0
    factor, dims, sign = 1.0, list(_0), 1
    for k, part in enumerate(s.split("/")):
        if k:
            sign = -1
        elif not part.strip():
            continue
        for word in re.split(r"[.*x\s]+", part.strip()):
            m = re.fullmatch(r"([^\W\d_]+|%)\^?([+-]?\d+)?", word)
            found = _term(m[1]) if m else None
            if found is None:
                return None
            n = sign * int(m[2] or 1)
            factor *= found[0] ** n
            dims = [a + n * b for a, b in zip(dims, found[1])]
    return factor, tuple(dims)          # type: ignore[return-value]


def read_number(text: str) -> Optional[Tuple[float, str]]:
    """The number a text starts with, and what follows it."""
    s = _plain(text)
    m = _NUMBER.match(s)
    if not m or not (m[1].strip("+- ") or m[3]):
        return None
    digits = m[1].replace(" ", "")
    if re.fullmatch(r"[+-]?[1-9]\d{0,2},\d{3}", digits):
        raise ValueError(f"'{text}' is ambiguous: the comma may be a decimal sign or separate the thousands. Write "
                         f"{digits.replace(',', '')} or {digits.replace(',', '.')}")
    value = float((digits if digits.strip("+-") else digits + "1").replace(",", "."))
    if m[2] or m[3]:
        value = float(f"{value!r}e{int(m[2] or m[3])}") if "e" not in repr(value) else value * 10.0 ** int(m[2] or m[3])
    return value, s[m.end():].strip()


def convert(text: str, unit: str, name: str) -> float:
    """The number of a field in ``unit``, from a text with or without its own unit."""
    found = read_number(text)
    if found is None:
        raise ValueError(f"{name}: '{text}' is not a number")
    value, tail = found
    if not tail:
        return value
    given, wanted = read_unit(tail), read_unit(unit)
    assert wanted is not None
    if given is None:
        raise ValueError(f"{name}: the unit of '{text}' is not known; give the number in {unit or 'plain form'}")
    ignored = 5 if unit.endswith("/div") or unit == "div" else 4 if not unit else None      # V or V/div, 100 or 100 turns
    if any(a != b for k, (a, b) in enumerate(zip(given[1], wanted[1])) if k != ignored):
        raise ValueError(f"{name}: '{text}' does not have the right unit; " +
                         (f"a value in {unit} is expected" if unit else "a plain number is expected"))
    return float(f"{value * given[0] / wanted[0]:.12g}")


#: The unit of the fields of the electricity and magnetism tools ("length": the length unit of the scene).
FIELDS: Dict[str, str] = {
    **dict.fromkeys(("voltage", "accelerating_voltage", "amplitude", "coil_voltage", "emf", "hall_voltage",
                     "initial_voltage", "line_voltage", "offset", "peak_voltage", "phase_voltage", "potential_levels",
                     "primary_voltage", "secondary_voltage", "threshold", "voltage_range", "rms", "peak_to_peak",
                     "back_emf"), "V"),
    **dict.fromkeys(("current", "current_1", "current_2", "current_range", "primary_current", "secondary_current",
                     "short_circuit_current"), "A"),
    **dict.fromkeys(("resistance", "coil_resistance", "discharge_resistance", "impedance", "other_resistances", "load",
                     "internal_resistance"), "ohm"),
    **dict.fromkeys(("field", "earth_field", "coil_field", "arm_field"), "T"),
    **dict.fromkeys(("gap", "length", "screen_distance", "strip_width", "radius", "separation", "distance", "height",
                     "coil_width", "band_top", "band_height", "loop_height", "loop_width", "thickness", "width_of_plate",
                     "at", "x_range", "y_range", "position", "region"), "length"),
    **dict.fromkeys(("mass", "arm_mass"), "kg"),
    **dict.fromkeys(("angle", "phase", "deviation", "initial_angle"), "deg"),
    **dict.fromkeys(("duration", "time_constant", "period", "delay", "time_range"), "s"),
    **dict.fromkeys(("frequency", "f_range", "resonance_frequency"), "Hz"),
    **dict.fromkeys(("friction", "pulling_force", "force"), "N"),
    **dict.fromkeys(("speed", "speeds"), "m/s"),
    **dict.fromkeys(("charge", "q"), "C"),
    **dict.fromkeys(("volts_per_div",), "V/div"),
    "time_per_div": "s/div", "amplitude_div": "div", "period_div": "div", "electric_field": "V/m", "area": "cm2",
    "capacitance": "F", "inductance": "H", "power": "W", "apparent_power": "VA", "reactive_power": "var",
    "flux_change": "Wb", "flux": "Wb", "speed_rpm": "rpm", "density": "m^-3", "moment": "C m", "g": "N/kg",
    "torsion_constant": "N m/rad", "mass_u": "u", "energy": "J",
}

#: The length unit of the scene being read, for the objects inside it.
_LENGTH: ContextVar[str] = ContextVar("rockcompass_length_unit", default="cm")


class Measured(Spec):
    """A specification whose numbers may be texts with their unit."""

    #: Units of the fields that differ from :data:`FIELDS`; a tuple gives one unit to each number of a pair.
    units_of: ClassVar[Dict[str, Union[str, Tuple[str, ...]]]] = {}

    @classmethod
    def units_for(cls, data: Mapping) -> Dict[str, Union[str, Tuple[str, ...]]]:
        """:attr:`units_of`, for a model whose units are fields of the specification."""
        return cls.units_of

    @model_validator(mode="before")
    @classmethod
    def _read_units(cls, data: Any) -> Any:
        if not isinstance(data, Mapping):
            return data
        own = cls.model_fields.get("length_unit")
        if own is not None:
            unit = data.get("length_unit", own.default)
            _LENGTH.set(unit if isinstance(unit, str) and read_unit(unit) else "cm")
        out = dict(data)
        for name, value in data.items():
            info = cls.model_fields.get(name)
            if info is None or not _has_text(value) or not _numeric(info.annotation):
                continue
            unit = cls.units_for(data).get(name, FIELDS.get(name, ""))
            if name == "area" and "area_unit" in cls.model_fields:
                unit = str(data.get("area_unit") or cls.model_fields["area_unit"].default)
            out[name] = _read(value, unit, name)
        return out


def _numeric(annotation: Any) -> bool:
    if annotation in (float, int):
        return True
    args = [a for a in (getattr(annotation, "__args__", ()) or ()) if a is not type(None)]
    return bool(args) and all(_numeric(a) for a in args if a is not Ellipsis)


def _has_text(value: Any) -> bool:
    return isinstance(value, str) or isinstance(value, (list, tuple)) and any(_has_text(v) for v in value)


def _read(value: Any, unit: Union[str, Tuple[str, ...]], name: str) -> Any:
    if isinstance(value, (list, tuple)):
        if isinstance(unit, tuple) and not any(isinstance(v, (list, tuple)) for v in value):
            return [_read(v, u, name) for v, u in zip(value, unit)] + list(value[len(unit):])
        return [_read(v, unit, name) for v in value]
    if isinstance(value, str):
        if isinstance(unit, tuple):
            return value
        if value.strip() in ("?", "??", "unknown", "inconnu", "inconnue"):
            return None
        return convert(value, _LENGTH.get() if unit == "length" else unit, name)
    return value


def asked(data: Any) -> List[str]:
    """The fields given as ``"?"`` in a specification, at any depth."""
    found: List[str] = []
    if isinstance(data, Mapping):
        for key, value in data.items():
            if isinstance(value, str) and value.strip() in ("?", "??", "unknown", "inconnu", "inconnue"):
                found.append(str(key))
            else:
                found += asked(value)
    elif isinstance(data, (list, tuple)):
        for value in data:
            found += asked(value)
    return found
