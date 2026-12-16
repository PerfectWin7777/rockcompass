"""Parse mathematical expressions of ``x`` and print them for PGFPlots.

Expressions are written the way people type them: ``x^2 - 3x + 1``,
``2sin(x)``, ``ln(x)/x``, ``e^(-x)``, ``sqrt(x+1)``, ``abs(x)``. They are parsed
with SymPy, so the plot, the tangents, the areas and the computed facts all
come from the same mathematical object.
"""

import math
from functools import lru_cache
from typing import List, Optional, Tuple

import numpy as np
import sympy
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)
from sympy.printing.str import StrPrinter

X = sympy.Symbol("x", real=True)

_TRANSFORMS = standard_transformations + (implicit_multiplication_application, convert_xor)
_NAMES = {
    "x": X,
    "e": sympy.E,
    "E": sympy.E,
    "pi": sympy.pi,
    "ln": sympy.log,
    "log": sympy.log,
    "exp": sympy.exp,
    "sqrt": sympy.sqrt,
    "abs": sympy.Abs,
    "sin": sympy.sin,
    "cos": sympy.cos,
    "tan": sympy.tan,
    "arcsin": sympy.asin,
    "arccos": sympy.acos,
    "arctan": sympy.atan,
    "asin": sympy.asin,
    "acos": sympy.acos,
    "atan": sympy.atan,
    "sinh": sympy.sinh,
    "cosh": sympy.cosh,
    "tanh": sympy.tanh,
}


@lru_cache(maxsize=256)
def parse(text: str) -> sympy.Expr:
    """Parse an expression of ``x``.

    Raises:
        ValueError: the text is not a valid expression, or uses another variable.
    """
    source = str(text).strip()
    if not source:
        raise ValueError("the expression is empty")
    source = source.replace("**", "^").replace("−", "-").replace("\\", "")
    try:
        expr = parse_expr(source, local_dict=dict(_NAMES), transformations=_TRANSFORMS, evaluate=True)
    except Exception as error:  # SymPy raises many kinds of errors on bad input
        raise ValueError(f"cannot read the expression '{text}' ({type(error).__name__})") from None
    if not isinstance(expr, sympy.Expr):
        raise ValueError(f"'{text}' is not a mathematical expression")
    other = sorted(str(symbol) for symbol in expr.free_symbols if symbol != X)
    if other:
        raise ValueError(f"the expression '{text}' uses {', '.join(other)}; only the variable x is allowed")
    return expr


class _PgfPrinter(StrPrinter):
    """Print a SymPy expression in the syntax of the pgfmath parser."""

    def _print_Pow(self, expr, rational=False):
        base, exponent = expr.as_base_exp()
        if exponent == sympy.Rational(1, 2):
            return f"sqrt({self._print(base)})"
        if exponent == -1:
            return f"(1/({self._print(base)}))"
        if base == sympy.E:
            return f"exp({self._print(exponent)})"
        # pgfmath applies a unary minus before ^, so every power is wrapped.
        return f"(({self._print(base)})^({self._print(exponent)}))"

    def _print_Exp1(self, expr):
        return "exp(1)"

    def _print_Pi(self, expr):
        return "pi"

    def _print_log(self, expr):
        return f"ln({self._print(expr.args[0])})"

    def _print_Abs(self, expr):
        return f"abs({self._print(expr.args[0])})"

    def _print_exp(self, expr):
        return f"exp({self._print(expr.args[0])})"

    def _print_Float(self, expr):
        return f"{float(expr):.10g}"

    def _print_Rational(self, expr):
        return f"({expr.p}/{expr.q})"

    def _print_asin(self, expr):
        return f"rad(asin({self._print(expr.args[0])}))"

    def _print_acos(self, expr):
        return f"rad(acos({self._print(expr.args[0])}))"

    def _print_atan(self, expr):
        return f"rad(atan({self._print(expr.args[0])}))"


def to_pgf(expr: sympy.Expr) -> str:
    """The expression in PGFPlots syntax (trigonometry in radians)."""
    return _PgfPrinter().doprint(expr)


def to_latex(expr: sympy.Expr) -> str:
    """The expression typeset in LaTeX, e.g. ``\\frac{1}{x - 2}``."""
    return sympy.latex(expr, ln_notation=True, order="lex")


def numeric(expr: sympy.Expr):
    """A NumPy function of x; non-real results become NaN."""
    function = sympy.lambdify(X, expr, modules=["numpy"])

    def evaluate(values):
        with np.errstate(all="ignore"):
            result = function(np.asarray(values, dtype=float))
            result = np.asarray(result, dtype=complex) * np.ones_like(np.asarray(values, dtype=float))
        out = result.real.copy()
        out[np.abs(result.imag) > 1e-9] = np.nan
        out[~np.isfinite(out)] = np.nan
        return out

    return evaluate


def round_number(value: float, digits: int = 4) -> float:
    rounded = round(float(value), digits)
    return 0.0 if rounded == 0 else rounded


def singularities(expr: sympy.Expr, interval: Tuple[float, float]) -> List[float]:
    """Real points of the open interval where the expression is not finite."""
    a, b = interval
    points: List[float] = []
    try:
        found = sympy.singularities(expr, X, sympy.Interval.open(a, b))
        if isinstance(found, sympy.FiniteSet):
            points = [float(p) for p in found if p.is_real]
    except Exception:
        points = []
    if not points:
        # Denominators that vanish: catches tan, 1/ln(x) and friends.
        _, denominator = sympy.fraction(sympy.together(expr))
        if denominator.has(X):
            try:
                zeros = sympy.solveset(denominator, X, sympy.Interval.open(a, b))
                if isinstance(zeros, sympy.FiniteSet):
                    points = [float(p) for p in zeros if p.is_real]
            except Exception:
                pass
    return sorted(set(round(p, 12) for p in points))


def exact_or_none(value) -> Optional[str]:
    """LaTeX of an exact SymPy number when it is not a plain float."""
    if isinstance(value, sympy.Float):
        return None
    try:
        text = sympy.latex(sympy.nsimplify(value))
    except Exception:
        return None
    return text


def zeros(expr: sympy.Expr, interval: Tuple[float, float]) -> List[dict]:
    """Zeros in the closed interval, exact when SymPy finds them, numeric otherwise."""
    a, b = interval
    found: List[dict] = []
    try:
        solutions = sympy.solveset(expr, X, sympy.Interval(a, b))
    except Exception:
        solutions = None
    if isinstance(solutions, sympy.FiniteSet) and len(solutions) <= 20:
        for value in sorted(solutions, key=lambda v: float(v)):
            if value.is_real:
                item = {"x": round_number(float(value))}
                exact = sympy.latex(value)
                if len(exact) <= 40 and not value.is_Float:
                    item["exact"] = exact
                found.append(item)
        return found
    # Numeric fallback: sign changes on a fine grid, refined by bisection.
    evaluate = numeric(expr)
    grid = np.linspace(a, b, 4001)
    values = evaluate(grid)
    for i in range(len(grid) - 1):
        left, right = values[i], values[i + 1]
        if np.isnan(left) or np.isnan(right):
            continue
        if left == 0:
            found.append({"x": round_number(grid[i])})
        elif left * right < 0:
            lo, hi = grid[i], grid[i + 1]
            for _ in range(60):
                mid = (lo + hi) / 2
                value = evaluate([mid])[0]
                if np.isnan(value):
                    break
                if (value < 0) == (left < 0):
                    lo = mid
                else:
                    hi = mid
            # A sign change across a pole is not a zero.
            if abs(evaluate([(lo + hi) / 2])[0]) < 1e-6:
                found.append({"x": round_number((lo + hi) / 2)})
    return found


def finite(value: float) -> bool:
    return value is not None and math.isfinite(value)
