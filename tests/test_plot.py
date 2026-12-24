"""Expressions, validation and facts of the ``plot`` tool."""

import pytest

import rockcompass as rc
from rockcompass.tools.plot import expression as ex


def facts(spec):
    return rc.draw("plot", spec).facts


def test_expressions_become_pgfmath():
    assert ex.to_pgf(ex.parse("x^2 - 3x + 1")) == "((x)^(2)) - 3*x + 1"
    assert ex.to_pgf(ex.parse("1/(x - 2)")) == "(1/(x - 2))"
    assert "rad(atan(x))" in ex.to_pgf(ex.parse("arctan(x)"))


def test_only_x_is_allowed():
    with pytest.raises(rc.SpecError, match="only the variable x"):
        rc.draw("plot", {"config": {"x_range": [0, 1]}, "elements": [{"type": "function", "expression": "x + y"}]})


def test_errors_are_reported_together():
    spec = {
        "config": {"x_range": [3, 1]},
        "elements": [
            {"type": "function", "expression": "x^"},
            {"type": "asymptote", "orientation": "oblique", "position": 2},
        ],
    }
    with pytest.raises(rc.SpecError) as error:
        rc.draw("plot", spec)
    message = str(error.value)
    assert "smaller to a larger" in message
    assert "cannot read the expression" in message
    assert "oblique asymptote needs 'expression'" in message


def test_no_tangent_where_not_differentiable():
    spec = {"config": {"x_range": [-2, 2]}, "elements": [{"type": "tangent", "expression": "abs(x)", "at_x": 0}]}
    with pytest.raises(rc.SpecError, match="no tangent"):
        rc.draw("plot", spec)


def test_rational_function_facts():
    result = facts({
        "config": {"x_range": [-4, 6], "y_range": [-8, 12]},
        "elements": [{"type": "function", "expression": "(x^2 + 1)/(x - 1)"}],
    })
    curve = result["functions"][0]
    assert curve["singularities"] == [1.0]
    assert curve["local_minima"][0]["x_exact"] == "1 + \\sqrt{2}"
    assert curve["local_maxima"][0]["x"] == pytest.approx(-0.4142, abs=1e-4)
    assert curve["zeros"] == []
    assert curve["y_intercept"] == -1.0


def test_curve_is_split_at_singularities():
    figure = rc.draw("plot", {"config": {"x_range": [-3, 3]}, "elements": [{"type": "function", "expression": "1/x"}]})
    assert figure.tikz.count("\\addplot") == 2
    assert figure.facts["functions"][0]["singularities"] == [0.0]


def test_tangent_and_area_facts():
    result = facts({
        "config": {"x_range": [-1, 4]},
        "elements": [
            {"type": "area", "expression": "x^2 - 2x + 3", "domain": [0, 2]},
            {"type": "tangent", "expression": "x^2 - 2x + 3", "at_x": 2.5},
        ],
    })
    assert result["tangents"][0]["equation"] == "y = 3 x - \\frac{13}{4}"
    assert result["tangents"][0]["point"] == [2.5, 4.25]
    area = result["areas"][0]
    assert area["integral_exact"] == "\\frac{14}{3}"
    assert area["area"] == pytest.approx(14 / 3, abs=1e-3)


def test_area_between_two_curves():
    result = facts({
        "config": {"x_range": [0, 1]},
        "elements": [{"type": "area", "expression": "sqrt(x)", "lower_expression": "x^2", "domain": [0, 1]}],
    })
    assert result["areas"][0]["area"] == pytest.approx(1 / 3, abs=1e-3)


def test_zeros_of_trigonometric_function_are_exact():
    result = facts({"config": {"x_range": [-4, 4]}, "elements": [{"type": "function", "expression": "sin(x)"}]})
    exact = [zero["exact"] for zero in result["functions"][0]["zeros"]]
    assert exact == ["- \\pi", "0", "\\pi"]


def test_y_range_is_computed_when_missing():
    result = facts({"config": {"x_range": [-2, 2]}, "elements": [{"type": "function", "expression": "x^2"}]})
    low, high = result["y_range"]
    assert low <= 0 and high >= 4


@pytest.mark.parametrize("expression, moved", [("cos(x)", False), ("sin(x)", True)])
def test_explicit_ticks(expression, moved):
    """The labels asked for, on the axis, or beside a curve that runs through their place (sin x is zero at pi)."""
    figure = rc.draw("plot", {
        "config": {"x_range": [0, 7], "x_ticks": [[3.14159, "\\pi"], [6.28319, "2\\pi"]]},
        "elements": [{"type": "function", "expression": expression}],
    })
    assert ("xticklabels={{$\\pi$},{$2\\pi$}}" in figure.tikz) != moved
    assert "$\\pi$" in figure.tikz and "$2\\pi$" in figure.tikz
