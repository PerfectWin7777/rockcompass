"""Specification of the ``timing_diagram`` tool."""

from typing import Dict, List, Literal, Optional, Union

from pydantic import Field, field_validator, model_validator

from .._base import FigureSpec, Spec

WAVE_CHARS = {"0": "0", "1": "1", "l": "0", "h": "1", "L": "0", "H": "1", "x": "x", "X": "x", ".": "."}


def parse_wave(text: str) -> List[str]:
    """``"0011.0x"`` -> ``['0', '0', '1', '1', '1', '0', 'x']``; ``.`` repeats the previous value."""
    out: List[str] = []
    for ch in text:
        if ch in " _|,":
            continue
        if ch not in WAVE_CHARS:
            raise ValueError(f"wave: unknown character {ch!r} (use 0, 1, x, or . to repeat)")
        v = WAVE_CHARS[ch]
        if v == ".":
            if not out:
                raise ValueError("wave: '.' cannot come first")
            v = out[-1]
        out.append(v)
    if not out:
        raise ValueError("wave: empty")
    return out


class Signal(Spec):
    """An input: a wave of levels, one per time slot, or a clock."""

    name: str = Field(..., min_length=1, max_length=12)
    wave: Optional[str] = Field(None, max_length=200, description="One character per slot: 0, 1, x (unknown) "
                                                                  "or . (same as before), e.g. \"0011.10\".")
    clock: bool = Field(False, description="A square wave: low for half a period, then high.")
    period: int = Field(2, ge=2, le=16, description="Slots per clock period (even).")
    start: Literal[0, 1] = Field(0, description="Level of the clock in the first slot.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for a, k in (("values", "wave"), ("levels", "wave"), ("bits", "wave"), ("is_clock", "clock")):
                if a in data and k not in data:
                    data[k] = data.pop(a)
        return data

    @model_validator(mode="after")
    def _check(self):
        if self.clock:
            if self.wave is not None:
                raise ValueError(f"signal {self.name}: a clock takes a period, not a wave")
            if self.period % 2:
                raise ValueError(f"signal {self.name}: the clock period must be even")
        elif self.wave is None:
            raise ValueError(f"signal {self.name}: give a wave, or set clock to true")
        else:
            parse_wave(self.wave)
        return self


class FlipFlop(Spec):
    """A flip-flop clocked by one of the signals. Its inputs are expressions."""

    type: Literal["D", "T", "JK", "SR"] = "D"
    d: Optional[str] = Field(None, max_length=120)
    t: Optional[str] = Field(None, max_length=120)
    j: Optional[str] = Field(None, max_length=120)
    k: Optional[str] = Field(None, max_length=120)
    s: Optional[str] = Field(None, max_length=120)
    r: Optional[str] = Field(None, max_length=120)
    clock: Optional[str] = Field(None, description="Name of the clock signal; the first clock by default.")
    edge: Literal["rising", "falling"] = "rising"
    initial: Literal["0", "1", "x"] = Field("0", description="State before the first active edge.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = {(k.lower() if isinstance(k, str) and len(k) == 1 else k): v for k, v in data.items()}
            if "kind" in data and "type" not in data:
                data["type"] = data.pop("kind")
            if isinstance(data.get("type"), str):
                data["type"] = data["type"].upper().replace("-", "").replace("FLIPFLOP", "").replace(" ", "")
            if isinstance(data.get("edge"), str):
                data["edge"] = {"up": "rising", "positive": "rising", "pos": "rising", "down": "falling",
                                "negative": "falling", "neg": "falling"}.get(data["edge"], data["edge"])
            if "initial" in data and not isinstance(data["initial"], str):
                data["initial"] = str(data["initial"])
        return data

    @model_validator(mode="after")
    def _check(self):
        need = {"D": ("d",), "T": ("t",), "JK": ("j", "k"), "SR": ("s", "r")}[self.type]
        for f in ("d", "t", "j", "k", "s", "r"):
            if f in need and getattr(self, f) is None:
                raise ValueError(f"a {self.type} flip-flop needs input {f.upper()}")
            if f not in need and getattr(self, f) is not None:
                raise ValueError(f"a {self.type} flip-flop has no input {f.upper()}")
        return self

    def inputs(self) -> Dict[str, str]:
        return {f: getattr(self, f) for f in ("d", "t", "j", "k", "s", "r") if getattr(self, f) is not None}


class TimingOutput(Spec):
    """An output: a combinational expression of the signals, or a flip-flop."""

    name: str = Field(..., min_length=1, max_length=12)
    expression: Optional[str] = Field(None, max_length=200)
    flip_flop: Optional[FlipFlop] = None

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for a in ("ff", "flipflop", "latch", "bascule"):
                if a in data and "flip_flop" not in data:
                    data["flip_flop"] = data.pop(a)
            for a in ("expr", "function", "formula"):
                if a in data and "expression" not in data:
                    data["expression"] = data.pop(a)
        return data

    @model_validator(mode="after")
    def _check(self):
        if (self.expression is None) == (self.flip_flop is None):
            raise ValueError(f"output {self.name}: give either an expression or a flip_flop")
        return self


class TimingShow(Spec):
    grid: bool = Field(True, description="Dashed lines at the active clock edges (every slot without a clock).")
    edges: bool = Field(True, description="Arrows on the active edges of the clock.")
    values: bool = Field(False, description="Write 0 or 1 inside each level of the outputs.")
    time: bool = Field(False, description="Number the slots under the diagram.")


class TimingDiagramSpec(FigureSpec):
    """Signals over time, outputs computed from them."""

    title: Optional[str] = Field(None, max_length=80)
    signals: List[Signal] = Field(..., min_length=1, max_length=10)
    outputs: List[TimingOutput] = Field(default_factory=list, max_length=8)
    steps: Optional[int] = Field(None, ge=2, le=64, description="Number of time slots; by default the longest "
                                                                 "wave, or 8 clock periods.")
    statement: bool = Field(False, description="An exercise: the outputs are left blank to be drawn.")
    width: float = Field(12.0, ge=4, le=30, description="Width of the time axis, cm.")
    row_height: float = Field(1.0, ge=0.6, le=2.5)
    show: TimingShow = Field(default_factory=TimingShow)

    @model_validator(mode="before")
    @classmethod
    def _forms(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for a, k in (("inputs", "signals"), ("waves", "signals"), ("slots", "steps"), ("length", "steps"),
                         ("exercise", "statement")):
                if a in data and k not in data:
                    data[k] = data.pop(a)
            for key in ("signals", "outputs"):
                if isinstance(data.get(key), dict):
                    items = []
                    for name, value in data[key].items():
                        if isinstance(value, str):
                            value = {"wave": value} if key == "signals" else {"expression": value}
                        elif isinstance(value, dict) and key == "outputs" and "type" in value:
                            value = {"flip_flop": value}
                        items.append({"name": name, **value})
                    data[key] = items
            if isinstance(data.get("outputs"), list):
                data["outputs"] = [
                    {"name": o.get("name"), "flip_flop": {k: v for k, v in o.items() if k != "name"}}
                    if isinstance(o, dict) and "type" in o and "flip_flop" not in o else o
                    for o in data["outputs"]]
            if isinstance(data.get("clock"), (dict, str)):
                clk = data.pop("clock")
                clk = {"name": clk} if isinstance(clk, str) else dict(clk)
                clk.setdefault("name", "CLK")
                clk["clock"] = True
                data["signals"] = [clk] + list(data.get("signals", []))
        return data

    @model_validator(mode="after")
    def _check(self):
        names = [s.name for s in self.signals] + [o.name for o in self.outputs]
        dup = {n for n in names if names.count(n) > 1}
        if dup:
            raise ValueError(f"names used twice: {', '.join(sorted(dup))}")
        clocks = [s.name for s in self.signals if s.clock]
        for o in self.outputs:
            ff = o.flip_flop
            if ff is None:
                continue
            if ff.clock is None:
                if not clocks:
                    raise ValueError(f"output {o.name}: a flip-flop needs a clock signal")
                ff.clock = clocks[0]
            elif ff.clock not in [s.name for s in self.signals] + [x.name for x in self.outputs]:
                raise ValueError(f"output {o.name}: unknown clock {ff.clock!r}")
        from .engine import Simulation  # the expressions and the order of the outputs

        Simulation(self)
        return self

    def slot_count(self) -> int:
        if self.steps:
            return self.steps
        waves = [len(parse_wave(s.wave)) for s in self.signals if s.wave]
        if waves:
            return max(waves)
        return 8 * max(s.period for s in self.signals if s.clock)
