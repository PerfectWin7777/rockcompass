"""Computations of the ``oscilloscope`` tool."""

import math
from typing import Any, Dict

from ...errors import SpecError
from .._physics import require, sig

#: Mean and RMS values of a signal of peak 1.
MEAN = {"sine": 0.0, "square": 0.0, "triangle": 0.0, "sawtooth": 0.0, "dc": 1.0, "rectified": 2 / math.pi,
        "half_rectified": 1 / math.pi}
RMS = {"sine": 1 / math.sqrt(2), "square": 1.0, "triangle": 1 / math.sqrt(3), "sawtooth": 1 / math.sqrt(3), "dc": 1.0,
       "rectified": 1 / math.sqrt(2), "half_rectified": 0.5}


def usual(x: float) -> float:
    """The smallest setting of the 1, 2, 5 series that is at least ``x``."""
    power = 10.0 ** math.floor(math.log10(x))
    for m in (1, 2, 5, 10):
        if m * power >= x * 0.999999:
            return m * power
    return 10 * power


def wave(shape: str, turns: float) -> float:
    """A signal of peak 1 at a phase counted in turns; every shape rises through zero at 0."""
    t = turns % 1.0
    if shape == "sine":
        return math.sin(2 * math.pi * t)
    if shape == "square":
        return 1.0 if t < 0.5 else -1.0
    if shape == "triangle":
        return 4 * t if t < 0.25 else 2 - 4 * t if t < 0.75 else 4 * t - 4
    if shape == "sawtooth":
        return 2 * t if t < 0.5 else 2 * t - 2
    if shape == "dc":
        return 1.0
    x = math.sin(2 * math.pi * t)
    return abs(x) if shape == "rectified" else max(x, 0.0)


def screen(spec: Any) -> Dict[str, Any]:
    f, base = spec.frequency, spec.time_per_div
    if spec.period_div is not None:
        found = 1 / (spec.period_div * base)
        if f is not None and abs(found / f - 1) > 0.02:
            raise SpecError(f"The data disagree: a period of {spec.period_div:g} divisions is {1 / found:.4g} s, "
                            f"not {1 / f:.4g} s")
        f = found
    moving = [c for c in spec.channels if c.shape != "dc"]
    if moving:
        require(spec.qualitative, frequency=f)
    f = f or 100.0
    base = base or usual(2.2 / f / 10)
    channels = []
    for k, c in enumerate(spec.channels, 1):
        peak = c.amplitude if c.amplitude is not None else c.amplitude_div * c.volts_per_div if c.amplitude_div is not None \
            else None
        require(spec.qualitative, **{f"channels[{k}].amplitude": peak})
        peak = peak if peak is not None else 3.0 if k == 1 else 2.0
        volts = c.volts_per_div or usual(max(abs(c.offset) + peak, 1e-12) / (3.6 - min(abs(c.position), 2.5)))
        channels.append({"spec": c, "peak": peak, "volts": volts, "f": c.frequency or f})
    facts: Dict[str, Any] = {"mode": spec.mode, "formulas": {
        "period": "T = divisions x time base", "peak": "Um = divisions x sensitivity", "rms": "U = Um / sqrt(2) for a sine",
        "phase": "phi = 360 dt / T"}}
    if not spec.qualitative:
        facts["time_per_div_s"] = sig(base)
        rows = []
        for k, c in enumerate(channels, 1):
            shape, offset = c["spec"].shape, c["spec"].offset
            row = {"channel": k, "shape": shape, "volts_per_div": sig(c["volts"]), "peak_V": sig(c["peak"]),
                   "peak_div": sig(c["peak"] / c["volts"])}
            mean = MEAN[shape] * c["peak"] + offset
            square = (RMS[shape] * c["peak"]) ** 2 + 2 * offset * MEAN[shape] * c["peak"] + offset ** 2
            row.update(mean_V=sig(mean), rms_V=sig(math.sqrt(square)))
            if shape != "dc":
                period = 1 / c["f"] / (2 if shape == "rectified" else 1)
                row.update(peak_to_peak_V=sig((1 if "rectified" in shape else 2) * c["peak"]), period_s=sig(period),
                           period_div=sig(period / base), frequency_Hz=sig(1 / period))
                if period / base > 10:
                    row["note"] = "less than one period fits on the screen: take a larger time_per_div"
            if (c["peak"] + abs(offset)) / c["volts"] + abs(c["spec"].position) > 4.001:
                row["note"] = "the signal leaves the screen: take a larger volts_per_div"
            rows.append(row)
        facts["channels"] = rows
    if len(channels) == 2 and channels[0]["f"] == channels[1]["f"] and all(c["spec"].shape != "dc" for c in channels):
        shift = (channels[0]["spec"].phase - channels[1]["spec"].phase + 180) % 360 - 180
        if shift == -180:
            shift = 180.0
        facts["phase_of_1_over_2_deg"] = sig(shift) if shift else 0.0
        if not spec.qualitative:
            facts["time_shift_s"] = sig(abs(shift) / 360 / f)
            facts["time_shift_div"] = sig(abs(shift) / 360 / f / base)
    else:
        shift = None
    if spec.mode == "xy":
        ratio = channels[1]["f"] / channels[0]["f"]
        facts["frequency_ratio_2_over_1"] = sig(ratio)
        if shift is not None:
            facts["lissajous"] = "a straight line" if abs(math.sin(math.radians(shift))) < 1e-9 else "an ellipse"
    return {"f": f, "base": base, "channels": channels, "shift": shift, "facts": facts}
