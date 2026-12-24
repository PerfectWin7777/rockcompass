"""Specification of the ``oscilloscope`` tool: the screen, its settings and one or two signals."""

from typing import Any, List, Literal, Optional

from pydantic import Field, model_validator

from .._base import Spec
from .._physics import Label, PhysicsSpec, renamed


class Channel(Spec):
    """A signal on one channel."""

    shape: Literal["sine", "square", "triangle", "sawtooth", "dc", "rectified", "half_rectified"] = "sine"
    amplitude: Optional[float] = Field(None, ge=0, description="Peak value Um, in V (the value itself for 'dc').")
    amplitude_div: Optional[float] = Field(None, ge=0, description="Or the peak value read on the screen, in divisions.")
    volts_per_div: Optional[float] = Field(None, gt=0, description="Vertical sensitivity, in V per division; a usual "
                                                                   "one is chosen when omitted.")
    offset: float = Field(0.0, description="Mean value added to the signal, in V.")
    phase: float = Field(0.0, description="Phase in degrees; positive: the signal is ahead.")
    frequency: Optional[float] = Field(None, gt=0, description="Another frequency than the first channel's (Lissajous "
                                                               "figures), in Hz.")
    position: float = Field(0.0, ge=-4, le=4, description="Vertical position of its zero line, in divisions.")
    label: Optional[Label] = Field(None, description="Name of the signal, e.g. 'u_R'.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, waveform="shape", type="shape", Um="amplitude", peak="amplitude", sensitivity="volts_per_div",
                       f="frequency", name="label")

    @model_validator(mode="after")
    def _one_size(self) -> "Channel":
        if self.amplitude is not None and self.amplitude_div is not None:
            raise ValueError("give 'amplitude' (volts) or 'amplitude_div' (divisions), not both")
        if self.amplitude_div is not None and self.volts_per_div is None:
            raise ValueError("'amplitude_div' needs 'volts_per_div'")
        return self


class ScopeShow(Spec):
    settings: bool = Field(True, description="The sensitivities and the time base under the screen.")
    measures: bool = Field(True, description="The period, the peak and the time shift measured on the screen.")
    names: bool = True


class OscilloscopeSpec(PhysicsSpec):
    """The screen of an oscilloscope."""

    channels: List[Channel] = Field(..., min_length=1, max_length=2)
    frequency: Optional[float] = Field(None, gt=0, description="Frequency of the signals, in Hz.")
    period_div: Optional[float] = Field(None, gt=0, description="Or the period read on the screen, in divisions.")
    time_per_div: Optional[float] = Field(None, gt=0, description="Time base in s per division; a usual one is chosen "
                                                                  "when omitted.")
    mode: Literal["time", "xy"] = Field("time", description="'xy': channel 2 against channel 1 (Lissajous figure).")
    show: ScopeShow = Field(default_factory=ScopeShow)
    width: float = Field(9.0, ge=5, le=20, description="Width of the figure, in cm.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return renamed(data, f="frequency", time_base="time_per_div", channel="channels", signals="channels")

    @model_validator(mode="after")
    def _modes(self) -> "OscilloscopeSpec":
        if self.mode == "xy" and len(self.channels) != 2:
            raise ValueError("the 'xy' mode needs two channels")
        if self.period_div is not None and self.time_per_div is None:
            raise ValueError("'period_div' needs 'time_per_div'")
        return self
