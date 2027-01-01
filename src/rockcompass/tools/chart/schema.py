"""Specification of the ``chart`` tool (statistical charts and periodic signals)."""

from typing import Annotated, List, Literal, Optional, Tuple, Union

from pydantic import Field, model_validator

from .._base import Color, FigureSpec, Spec

Mark = Literal["*", "o", "x", "+", "square*", "diamond*", "triangle*", "none"]
LineStyle = Literal["solid", "dashed", "dotted", "dashdotted"]

#: Colours used, in turn, by series and slices that give none. All are valid xcolor names.
DEFAULT_PALETTE = (
    "blue!70!black", "red!75!black", "green!55!black", "orange!90!black",
    "violet", "teal", "brown", "magenta!70!black", "cyan!60!black", "olive", "gray",
)


class ChartConfig(Spec):
    """The frame of the chart: size, axes, grid, legend."""

    title: Optional[str] = Field(None, description="Title above the chart (math between dollars).")
    x_label: Optional[str] = Field(None, description="Label of the horizontal axis (math between dollars).")
    y_label: Optional[str] = Field(None, description="Label of the vertical axis (math between dollars).")
    x_range: Optional[Tuple[float, float]] = Field(None, description="Visible x interval; computed from the data when omitted.")
    y_range: Optional[Tuple[float, float]] = Field(None, description="Visible y interval; computed from the data when omitted.")
    x_step: Optional[float] = Field(None, gt=0, description="Distance between x ticks.")
    y_step: Optional[float] = Field(None, gt=0, description="Distance between y ticks.")
    width: float = Field(11, gt=0, le=40, description="Width in centimetres.")
    height: float = Field(7, gt=0, le=40, description="Height in centimetres.")
    grid: bool = Field(True, description="Light grid behind the data.")
    legend: bool = Field(True, description="Show the legend when series have names.")
    legend_position: Optional[Literal["north east", "north west", "south east", "south west", "outer north east",
                                      "below"]] = Field(None, description=(
        "Place of the legend. When omitted: the first corner where it hides no data, or else outside the frame."))
    palette: Optional[List[Color]] = Field(None, min_length=1, description="Colours used in turn by series without a colour.")
    decimals: int = Field(2, ge=0, le=6, description="Decimals of the numbers written on the chart.")

    @model_validator(mode="after")
    def _ranges(self) -> "ChartConfig":
        for name in ("x_range", "y_range"):
            value = getattr(self, name)
            if value is not None and not value[0] < value[1]:
                raise ValueError(f"{name} [{value[0]:g}, {value[1]:g}] must go from a smaller to a larger number")
        return self


# ------------------------------------------------------------------ bar chart
class BarSeries(Spec):
    name: Optional[str] = Field(None, description="Legend entry.")
    values: List[float] = Field(..., min_length=1, description="One value per category.")
    color: Optional[Color] = None


class BarChart(Spec):
    """Bars for categories: one series, grouped series, or stacked series."""

    type: Literal["bar"] = "bar"
    categories: List[str] = Field(..., min_length=1)
    series: List[BarSeries] = Field(..., min_length=1)
    stacked: bool = False
    horizontal: bool = Field(False, description="Horizontal bars, useful for long category names.")
    bar_width: float = Field(0.7, gt=0, le=1, description="Width of a bar, or of a group of bars, as a fraction of the space of a category.")
    value_labels: bool = Field(True, description="Write each value at the end of its bar.")

    @model_validator(mode="after")
    def _lengths(self) -> "BarChart":
        problems = [
            f"series {i} ({s.name or 'unnamed'}) has {len(s.values)} values for {len(self.categories)} categories"
            for i, s in enumerate(self.series) if len(s.values) != len(self.categories)
        ]
        if problems:
            raise ValueError("; ".join(problems))
        if self.stacked and any(v < 0 for s in self.series for v in s.values):
            raise ValueError("stacked bars need values that are zero or more")
        return self


# ----------------------------------------------------------------- stem chart
class StemSeries(Spec):
    name: Optional[str] = None
    values: List[float] = Field(..., min_length=1, description="One value (count, frequency) per x value.")
    color: Optional[Color] = None
    mark: Mark = "*"


class StemChart(Spec):
    """A stem plot (bar diagram with thin lines) for a discrete quantitative variable."""

    type: Literal["stem"] = "stem"
    x: List[float] = Field(..., min_length=1, description="The values taken by the variable.")
    series: List[StemSeries] = Field(..., min_length=1)
    value_labels: bool = True

    @model_validator(mode="after")
    def _lengths(self) -> "StemChart":
        problems = [
            f"series {i} ({s.name or 'unnamed'}) has {len(s.values)} values for {len(self.x)} x values"
            for i, s in enumerate(self.series) if len(s.values) != len(self.x)
        ]
        if problems:
            raise ValueError("; ".join(problems))
        if len(set(self.x)) != len(self.x):
            raise ValueError("the x values must all be different")
        return self


# ------------------------------------------------------------------ histogram
class HistogramClass(Spec):
    lower: float
    upper: float
    count: float = Field(..., ge=0, description="Count (or relative frequency) of the class [lower, upper).")

    @model_validator(mode="after")
    def _bounds(self) -> "HistogramClass":
        if not self.upper > self.lower:
            raise ValueError(f"the class [{self.lower:g}, {self.upper:g}) must have upper > lower")
        return self


class Histogram(Spec):
    """A histogram of grouped data. With classes of different widths the height is a density."""

    type: Literal["histogram"] = "histogram"
    classes: List[HistogramClass] = Field(..., min_length=1)
    heights: Literal["auto", "count", "density"] = Field(
        "auto",
        description="'count': height = count (classes of equal width only). 'density': height = count / width, "
        "so areas are proportional to counts. 'auto': density when the widths differ.",
    )
    color: Color = "blue!45"
    value_labels: bool = Field(True, description="Write the count of each class above its bar.")
    polygon: bool = Field(False, description="Also draw the frequency polygon through the tops of the bars.")

    @model_validator(mode="after")
    def _contiguous(self) -> "Histogram":
        ordered = sorted(self.classes, key=lambda c: c.lower)
        for a, b in zip(ordered, ordered[1:]):
            if abs(a.upper - b.lower) > 1e-9:
                raise ValueError(
                    f"the classes [{a.lower:g}, {a.upper:g}) and [{b.lower:g}, {b.upper:g}) are not contiguous: "
                    "the classes of a histogram must follow each other with no gap and no overlap"
                )
        if self.heights == "count":
            widths = {round(c.upper - c.lower, 9) for c in self.classes}
            if len(widths) > 1:
                raise ValueError("heights 'count' needs classes of equal width; use 'density' or 'auto'")
        return self


# ----------------------------------------------------------------- line chart
class LineSeries(Spec):
    name: Optional[str] = None
    points: List[Tuple[float, float]] = Field(..., min_length=1)
    color: Optional[Color] = None
    mark: Mark = "*"
    line: LineStyle = "solid"
    smooth: bool = False


class LineChart(Spec):
    """Points joined by lines: a time series, a cumulative frequency polygon..."""

    type: Literal["line"] = "line"
    series: List[LineSeries] = Field(..., min_length=1)


# --------------------------------------------------------------- scatter plot
class Regression(Spec):
    """The least-squares line y = a x + b, computed from every point of every series."""

    show: bool = True
    color: Color = "red!80!black"
    mean_point: bool = Field(True, description="Mark the mean point G(x̄, ȳ).")
    mean_point_label: str = "G"
    equation_in_legend: bool = True


class ScatterSeries(Spec):
    name: Optional[str] = None
    points: List[Tuple[float, float]] = Field(..., min_length=1)
    color: Optional[Color] = None
    mark: Mark = "*"


class ScatterPlot(Spec):
    """A scatter plot, with an optional regression line."""

    type: Literal["scatter"] = "scatter"
    series: List[ScatterSeries] = Field(..., min_length=1)
    regression: Optional[Regression] = None

    @model_validator(mode="after")
    def _regression(self) -> "ScatterPlot":
        if self.regression and self.regression.show:
            xs = [p[0] for s in self.series for p in s.points]
            if len(xs) < 2:
                raise ValueError("a regression line needs at least 2 points")
            if max(xs) - min(xs) < 1e-12:
                raise ValueError("a regression line needs points with different x values")
        return self


# ------------------------------------------------------------------- box plot
class FiveNumbers(Spec):
    minimum: float
    q1: float
    median: float
    q3: float
    maximum: float

    @model_validator(mode="after")
    def _order(self) -> "FiveNumbers":
        values = [self.minimum, self.q1, self.median, self.q3, self.maximum]
        if values != sorted(values):
            raise ValueError("the summary must satisfy minimum <= q1 <= median <= q3 <= maximum")
        return self


class BoxSeries(Spec):
    name: Optional[str] = None
    values: Optional[List[float]] = Field(None, min_length=1, description="Raw data; the quartiles are computed.")
    summary: Optional[FiveNumbers] = Field(None, description="The five-number summary, when it is given instead of the data.")
    color: Optional[Color] = None

    @model_validator(mode="after")
    def _one_source(self) -> "BoxSeries":
        if (self.values is None) == (self.summary is None):
            raise ValueError("give either 'values' (raw data) or 'summary' (five numbers), not both")
        return self


class BoxPlot(Spec):
    """Box plots (box-and-whisker diagrams) of one or more series."""

    type: Literal["boxplot"] = "boxplot"
    series: List[BoxSeries] = Field(..., min_length=1)
    horizontal: bool = True
    quartiles: Literal["tukey", "rank", "linear"] = Field(
        "tukey",
        description="'tukey': medians of the lower and upper halves. 'rank': Q1 is the first value with at least 25% "
        "of the data at or below it (the rule taught in French schools). 'linear': linear interpolation (spreadsheets, numpy).",
    )
    outliers: bool = Field(False, description="Whiskers stop at 1.5 IQR from the box; points beyond are drawn apart.")
    show_mean: bool = Field(False, description="Mark the mean with a cross.")
    value_labels: bool = Field(False, description="Write the five numbers along the axis.")


# ------------------------------------------------------------------ pie chart
class PieSlice(Spec):
    label: str
    value: float = Field(..., gt=0)
    color: Optional[Color] = None


class PieChart(Spec):
    """A pie chart, or a ring (donut)."""

    type: Literal["pie"] = "pie"
    slices: List[PieSlice] = Field(..., min_length=1)
    percentages: bool = Field(True, description="Write the percentage of each slice.")
    values: bool = Field(False, description="Write the value of each slice.")
    angles: bool = Field(False, description="Write the angle of each slice in degrees.")
    donut: bool = False
    start_angle: float = Field(90, description="Direction where the first slice starts, in degrees; slices go clockwise.")
    radius: float = Field(3, gt=0, le=10, description="Radius in centimetres.")


# ------------------------------------------------------------ periodic signals
class Signal(Spec):
    name: Optional[str] = Field(None, description="Legend entry and name used by phase_shift, e.g. 'u(t)'.")
    waveform: Literal["sine", "cosine", "square", "triangle", "sawtooth"] = "sine"
    amplitude: float = Field(..., gt=0)
    period: Optional[float] = Field(None, gt=0, description="Period in seconds (or give 'frequency').")
    frequency: Optional[float] = Field(None, gt=0, description="Frequency in hertz (or give 'period').")
    phase: float = Field(0, description="Phase at the origin, in radians.")
    offset: float = Field(0, description="Constant added to the signal (DC component).")
    damping: Optional[float] = Field(None, gt=0, description="Time constant tau of a decay exp(-t/tau), for sine and cosine.")
    envelope: bool = Field(False, description="Draw the envelopes ±A exp(-t/tau) of a damped signal.")
    color: Optional[Color] = None
    line: LineStyle = "solid"

    @model_validator(mode="after")
    def _period(self) -> "Signal":
        if (self.period is None) == (self.frequency is None):
            raise ValueError("give either 'period' (seconds) or 'frequency' (hertz), not both")
        if self.damping is not None and self.waveform not in ("sine", "cosine"):
            raise ValueError("'damping' only applies to sine and cosine signals")
        if self.envelope and self.damping is None:
            raise ValueError("'envelope' needs 'damping'")
        return self

    @property
    def T(self) -> float:
        return self.period if self.period is not None else 1 / self.frequency


class PhaseShift(Spec):
    """Show the time shift between two signals of the same period."""

    between: Tuple[str, str] = Field(..., description="Names of the reference signal and of the compared one.")


class PeriodicChart(Spec):
    """Periodic signals against time: sine, square, triangle, damped oscillations."""

    type: Literal["periodic"] = "periodic"
    signals: List[Signal] = Field(..., min_length=1)
    periods: float = Field(2, gt=0, le=50, description="Number of periods of the longest signal shown (when no x_range).")
    time_unit: Literal["auto", "s", "ms", "us"] = Field("auto", description="Unit of the time axis; 'auto' picks it from the period.")
    amplitude_lines: bool = Field(False, description="Dotted lines at the maximum and minimum of each signal.")
    period_mark: bool = Field(False, description="Show one period T of the first signal with a double arrow.")
    phase_shift: Optional[PhaseShift] = None

    @model_validator(mode="after")
    def _phase(self) -> "PeriodicChart":
        if self.phase_shift:
            names = [s.name for s in self.signals]
            missing = [n for n in self.phase_shift.between if n not in names]
            if missing:
                raise ValueError(f"phase_shift names {missing}, but the signals are named {names}")
            a, b = (self.signals[names.index(n)] for n in self.phase_shift.between)
            if abs(a.T - b.T) > 1e-9 * max(a.T, b.T):
                raise ValueError("phase_shift needs two signals with the same period")
        return self


Chart = Annotated[
    Union[BarChart, StemChart, Histogram, LineChart, ScatterPlot, BoxPlot, PieChart, PeriodicChart],
    Field(discriminator="type"),
]


class ChartSpec(FigureSpec):
    """A chart: its frame (config) and its data (chart)."""

    config: ChartConfig = Field(default_factory=ChartConfig)
    chart: Chart
