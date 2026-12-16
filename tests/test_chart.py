"""Statistics, validation and facts of the ``chart`` tool."""

import math

import pytest

import rockcompass as rc
from rockcompass.render.escape import safe_mixed
from rockcompass.tools.chart import stats
from rockcompass.tools.chart.schema import Signal


def draw(chart, **config):
    return rc.draw("chart", {"config": config, "chart": chart})


# ----------------------------------------------------------------- statistics
DATA = [1, 3, 4, 7, 8, 9, 12, 15]


def test_quartile_methods():
    assert stats.quartiles(DATA, "tukey") == (3.5, 7.5, 10.5)
    assert stats.quartiles(DATA, "rank") == (3, 7.5, 9)
    q1, med, q3 = stats.quartiles(DATA, "linear")
    assert (q1, med, q3) == pytest.approx((3.75, 7.5, 9.75))


def test_quartiles_odd_count():
    assert stats.quartiles([2, 4, 6, 8, 10], "tukey") == (3, 6, 9)
    assert stats.quartiles([2, 4, 6, 8, 10], "rank") == (4, 6, 8)


def test_weighted_median():
    assert stats.weighted_median([1, 2, 3], [1, 1, 1]) == 2
    assert stats.weighted_median([1, 2, 3, 4], [1, 1, 1, 1]) == 2.5
    assert stats.weighted_median([0, 1, 2], [5, 2, 1]) == 0


def test_regression_exact_line():
    fit = stats.regression([(0, 1), (1, 3), (2, 5), (3, 7)])
    assert fit.slope == pytest.approx(2)
    assert fit.intercept == pytest.approx(1)
    assert fit.r == pytest.approx(1)


def test_time_shift_quarter_period():
    u = Signal(amplitude=10, frequency=50)
    i = Signal(amplitude=6, frequency=50, phase=-math.pi / 4)
    delta, shift = stats.time_shift(u, i)
    assert delta == pytest.approx(math.pi / 4)
    assert shift == pytest.approx(0.0025)


def test_square_polyline_has_vertical_jumps():
    s = Signal(waveform="square", amplitude=2, period=1)
    points = stats.polyline(s, 0, 2)
    jumps = [(a, b) for a, b in zip(points, points[1:]) if a[0] == b[0]]
    assert [a[0] for a, _ in jumps] == [0.5, 1.0, 1.5]
    assert points[0] == (0, 2) and points[-1] == (2, -2)
    assert all(abs(abs(a[1] - b[1]) - 4) < 1e-9 for a, b in jumps)


# ----------------------------------------------------------------- bars
def test_bar_facts_and_totals():
    fig = draw({"type": "bar", "categories": ["A", "B"],
                "series": [{"name": "x", "values": [1, 3]}, {"name": "y", "values": [2, 2]}]})
    assert fig.facts["series"][0]["total"] == 4
    assert fig.facts["category_totals"] == {"A": 3, "B": 5}
    assert "\\begin{axis}" in fig.tikz


def test_bar_wrong_length_is_refused():
    with pytest.raises(rc.SpecError, match="3 values for 2 categories"):
        draw({"type": "bar", "categories": ["A", "B"], "series": [{"values": [1, 2, 3]}]})


def test_stacked_bars_refuse_negative_values():
    with pytest.raises(rc.SpecError, match="zero or more"):
        draw({"type": "bar", "categories": ["A"], "series": [{"values": [-1]}], "stacked": True})


def test_stem_facts():
    fig = draw({"type": "stem", "x": [0, 1, 2], "series": [{"values": [2, 1, 1]}]})
    s = fig.facts["series"][0]
    assert s["total"] == 4
    assert s["mean"] == pytest.approx(0.75)
    assert s["median"] == pytest.approx(0.5)
    assert s["mode"] == 0


# ----------------------------------------------------------------- histogram
def test_histogram_unequal_classes_use_density():
    fig = draw({"type": "histogram", "classes": [
        {"lower": 0, "upper": 10, "count": 20}, {"lower": 10, "upper": 30, "count": 20}]})
    assert fig.facts["heights"] == "density"
    assert [c["height"] for c in fig.facts["classes"]] == [2, 1]
    assert fig.facts["modal_class"] == [0, 10]
    assert fig.facts["mean"] == pytest.approx(12.5)


def test_histogram_count_needs_equal_widths():
    with pytest.raises(rc.SpecError):
        draw({"type": "histogram", "heights": "count", "classes": [
            {"lower": 0, "upper": 10, "count": 2}, {"lower": 10, "upper": 30, "count": 2}]})


def test_histogram_classes_must_be_contiguous():
    with pytest.raises(rc.SpecError):
        draw({"type": "histogram", "classes": [
            {"lower": 0, "upper": 10, "count": 2}, {"lower": 12, "upper": 20, "count": 2}]})


# ----------------------------------------------------------------- scatter and box
def test_scatter_regression_facts():
    fig = draw({"type": "scatter", "series": [{"points": [[0, 1], [1, 3], [2, 5]]}], "regression": {}})
    reg = fig.facts["regression"]
    assert reg["slope"] == pytest.approx(2)
    assert reg["equation"] == "y = 2x + 1"
    assert reg["mean_point"] == [1, 3]


def test_regression_needs_distinct_x():
    with pytest.raises(rc.SpecError):
        draw({"type": "scatter", "series": [{"points": [[1, 1], [1, 3]]}], "regression": {}})


def test_boxplot_outliers():
    fig = draw({"type": "boxplot", "series": [{"values": [10, 11, 12, 13, 14, 40]}], "outliers": True})
    box = fig.facts["series"][0]
    assert box["outliers"] == [40]
    assert box["whiskers"] == [10, 14]


def test_boxplot_needs_one_source():
    with pytest.raises(rc.SpecError, match="not both"):
        draw({"type": "boxplot", "series": [{"values": [1, 2],
              "summary": {"minimum": 1, "q1": 1, "median": 1.5, "q3": 2, "maximum": 2}}]})


# ----------------------------------------------------------------- pie
def test_pie_percentages_and_angles():
    fig = draw({"type": "pie", "slices": [{"label": "a", "value": 1}, {"label": "b", "value": 3}]})
    assert [s["percentage"] for s in fig.facts["slices"]] == [25, 75]
    assert [s["angle"] for s in fig.facts["slices"]] == [90, 270]


def test_pie_labels_do_not_overlap():
    slices = [{"label": f"s{i}", "value": v} for i, v in enumerate([80, 2, 2, 2, 2, 2])]
    fig = draw({"type": "pie", "slices": slices})
    ys = {}
    for line in fig.tikz.splitlines():
        if "\\node[anchor=" in line and "font=\\small, inner sep=2pt" in line:
            x, y = line.split(" at (")[1].split(")")[0].split(",")
            ys.setdefault(float(x) > 0, []).append(float(y))
    for column in ys.values():
        column.sort()
        assert all(b - a >= 0.4 for a, b in zip(column, column[1:]))


# ----------------------------------------------------------------- periodic
def test_periodic_facts():
    fig = draw({"type": "periodic", "signals": [
        {"name": "u", "amplitude": 10, "frequency": 50},
        {"name": "i", "amplitude": 6, "frequency": 50, "phase": -math.pi / 2}],
        "phase_shift": {"between": ["u", "i"]}})
    u = fig.facts["signals"][0]
    assert u["period"] == pytest.approx(0.02)
    assert u["rms"] == pytest.approx(10 / math.sqrt(2))
    assert fig.facts["time_unit"] == "ms"
    assert fig.facts["phase_shift"]["phase_difference_deg"] == pytest.approx(90)
    assert fig.facts["phase_shift"]["lagging"] == "i"


def test_signal_needs_period_or_frequency():
    with pytest.raises(rc.SpecError):
        draw({"type": "periodic", "signals": [{"amplitude": 1}]})
    with pytest.raises(rc.SpecError):
        draw({"type": "periodic", "signals": [{"amplitude": 1, "period": 1, "frequency": 1}]})


def test_phase_shift_checks_names_and_periods():
    with pytest.raises(rc.SpecError):
        draw({"type": "periodic", "signals": [{"name": "u", "amplitude": 1, "period": 1}],
              "phase_shift": {"between": ["u", "v"]}})
    with pytest.raises(rc.SpecError):
        draw({"type": "periodic", "signals": [
            {"name": "u", "amplitude": 1, "period": 1}, {"name": "v", "amplitude": 1, "period": 2}],
            "phase_shift": {"between": ["u", "v"]}})


def test_damping_only_for_sine_and_cosine():
    with pytest.raises(rc.SpecError):
        draw({"type": "periodic", "signals": [{"waveform": "square", "amplitude": 1, "period": 1, "damping": 2}]})


# ----------------------------------------------------------------- text
def test_safe_mixed_keeps_math_and_escapes_text():
    assert safe_mixed("Mass $m$ (kg)") == "Mass $m$ (kg)"
    assert safe_mixed("cost $5") == "cost \\$5"
    assert safe_mixed("50% & more") == "50\\% \\& more"


def test_unknown_field_is_refused():
    with pytest.raises(rc.SpecError):
        draw({"type": "pie", "slices": [{"label": "a", "value": 1}], "colour": "red"})
