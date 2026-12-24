"""Specification of the ``oscilloscope`` tool: the screen, its settings and one or two signals."""

import math
from typing import Any, Dict, List, Literal, Optional

from pydantic import Field, model_validator

from .._physics import Completion, Label, PhysicsSpec, renamed
from .._units import Measured


#: RMS value of a signal of peak 1.
RMS = {"sine": 1 / math.sqrt(2), "square": 1.0, "triangle": 1 / math.sqrt(3), "sawtooth": 1 / math.sqrt(3), "dc": 1.0,
       "rectified": 1 / math.sqrt(2), "half_rectified": 0.5}


class Channel(Measured):
    """A signal on one channel."""

    shape: Literal["sine", "square", "triangle", "sawtooth", "dc", "rectified", "half_rectified"] = "sine"
    amplitude: Optional[float] = Field(None, ge=0, description="Peak value Um, in V (the value itself for 'dc').")
    amplitude_div: Optional[float] = Field(None, ge=0, description="Or the peak value read on the screen, in divisions.")
    peak_to_peak: Optional[float] = Field(None, gt=0, description="Or the peak-to-peak value, in V.")
    rms: Optional[float] = Field(None, gt=0, description="Or the RMS value, in V.")
    volts_per_div: Optional[float] = Field(None, gt=0, description="Vertical sensitivity, in V per division; a usual "
                                                                   "one is chosen when omitted.")
    offset: float = Field(0.0, description="Mean value added to the signal, in V.")
    phase: float = Field(0.0, description="Phase in degrees; positive: the signal is ahead.")
    delay: Optional[float] = Field(None, description="Or the time shift in s; positive: the signal is late.")
    frequency: Optional[float] = Field(None, gt=0, description="Another frequency than the first channel's (Lissajous "
                                                               "figures), in Hz.")
    position: float = Field(0.0, ge=-4, le=4, description="Vertical position of its zero line, in divisions.")
    label: Optional[Label] = Field(None, description="Name of the signal, e.g. 'u_R'.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, waveform="shape", type="shape", Um="amplitude", peak="amplitude", Upp="peak_to_peak", vpp="peak_to_peak",
                       Vpp="peak_to_peak", U="rms", Ueff="rms", sensitivity="volts_per_div",
                       f="frequency", name="label")

    @model_validator(mode="after")
    def _one_size(self) -> "Channel":
        if sum(x is not None for x in (self.amplitude, self.amplitude_div, self.peak_to_peak, self.rms)) > 1:
            raise ValueError("give one of 'amplitude', 'amplitude_div', 'peak_to_peak' and 'rms'")
        if self.delay is not None and self.phase:
            raise ValueError("give 'phase' or 'delay', not both")
        if self.amplitude_div is not None and self.volts_per_div is None:
            raise ValueError("'amplitude_div' needs 'volts_per_div'")
        return self


class ScopeShow(Measured):
    trace: bool = Field(True, description="The signals; false leaves an empty screen to draw on.")
    settings: bool = Field(True, description="The sensitivities and the time base under the screen.")
    measures: bool = Field(True, description="The period, the peak and the time shift measured on the screen.")
    names: bool = True


class OscilloscopeSpec(PhysicsSpec):
    """The screen of an oscilloscope."""

    channels: List[Channel] = Field(..., min_length=1, max_length=2)
    frequency: Optional[float] = Field(None, gt=0, description="Frequency of the signals, in Hz.")
    period: Optional[float] = Field(None, gt=0, description="Or their period, in s.")
    period_div: Optional[float] = Field(None, gt=0, description="Or the period read on the screen, in divisions.")
    time_per_div: Optional[float] = Field(None, gt=0, description="Time base in s per division; a usual one is chosen "
                                                                  "when omitted.")
    mode: Literal["time", "xy"] = Field("time", description="'xy': channel 2 against channel 1 (Lissajous figure).")
    show: ScopeShow = Field(default_factory=ScopeShow)
    width: float = Field(9.0, ge=5, le=20, description="Width of the figure, in cm.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, f="frequency", time_base="time_per_div", T="period", channel="channels", signals="channels")

    @model_validator(mode="after")
    def _modes(self) -> "OscilloscopeSpec":
        if self.mode == "xy" and len(self.channels) != 2:
            raise ValueError("the 'xy' mode needs two channels")
        if self.period_div is not None and self.time_per_div is None:
            raise ValueError("'period_div' needs 'time_per_div'")
        return self

    def complete(self, found: Completion) -> None:
        """The other ways to give a frequency, a size and a shift."""
        f = self.frequency
        if self.period is not None:
            if f is not None:
                found.agree("T", 1 / f, self.period, "s")
            else:
                f = found.updates["frequency"] = 1 / self.period
        if f is None and self.period_div is not None:
            f = 1 / (self.period_div * self.time_per_div)
        channels = []
        for c in self.channels:
            changes: Dict[str, Any] = {}
            if c.peak_to_peak is not None:
                changes.update(amplitude=c.peak_to_peak / (1 if c.shape in ("rectified", "half_rectified") else 2),
                               peak_to_peak=None)
            elif c.rms is not None:
                changes.update(amplitude=c.rms / RMS[c.shape], rms=None)
            if c.delay is not None:
                g = c.frequency or f
                if g is None:
                    raise ValueError("'delay' needs the frequency of the signals")
                changes.update(phase=(-360 * g * c.delay + 180) % 360 - 180, delay=None)
            channels.append(c.model_copy(update=changes))
        found.updates["channels"] = channels
