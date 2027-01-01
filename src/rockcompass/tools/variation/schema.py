"""Specification of the ``variation`` tool (variation tables)."""

from typing import Any, Dict, List, Literal, Optional, Tuple

from pydantic import Field, field_validator, model_validator

from .._base import FigureSpec, Spec
from ..sign.schema import clean_tkz_options

PointType = Literal["start", "end", "min", "max", "discontinuity", "forbidden_start", "forbidden_end"]


class VariationPoint(Spec):
    """The value of the function under one x value."""

    type: PointType = Field(
        ...,
        description=(
            "'start' (first column), 'end' (last column), 'min' or 'max' (local extremum), "
            "'discontinuity' (vertical asymptote inside the table), 'forbidden_start' (the domain "
            "starts on a forbidden value), 'forbidden_end' (the domain stops before a hatched gap)."
        ),
    )
    y: Optional[str] = Field(None, description="Value or limit, in LaTeX. Omitted for 'discontinuity'.")
    y_left: Optional[str] = Field(None, description="Left-hand limit, for 'discontinuity' only.")
    y_right: Optional[str] = Field(None, description="Right-hand limit, for 'discontinuity' only.")

    @model_validator(mode="after")
    def _check_fields(self) -> "VariationPoint":
        if self.type == "discontinuity":
            if self.y is not None:
                raise ValueError("a 'discontinuity' point takes 'y_left' and 'y_right', not 'y'")
            if self.y_left is None or self.y_right is None:
                raise ValueError("a 'discontinuity' point needs both 'y_left' and 'y_right'")
        else:
            if self.y is None:
                raise ValueError(f"a '{self.type}' point needs 'y'")
            if self.y_left is not None or self.y_right is not None:
                raise ValueError(f"a '{self.type}' point takes 'y' only, not 'y_left' or 'y_right'")
        return self


class VariationLine(Spec):
    """A row of the table: the sign of the derivative, or the variations of the function."""

    type: Literal["sign", "variation"]
    contents: Optional[List[Literal["+", "-", "h"]]] = Field(
        None, description="Sign row: sign of the derivative on each interval ('h' hatches it)."
    )
    separators: Optional[List[Literal["0", "z", "d", "t", ""]]] = Field(
        None, description="Sign row: mark under each x value ('0' zero, 'd' double bar, '' nothing)."
    )
    points: Optional[List[VariationPoint]] = Field(None, description="Variation row: one point per x value.")


class IntermediateValue(Spec):
    """A point written on an arrow, such as an inflection point or a solution of f(x) = k."""

    on_interval: Tuple[str, str] = Field(..., description="The two x values the arrow joins.")
    position: float = Field(..., description="Where on the arrow, strictly between 0 and 1.")
    point_x: str
    point_y: str

    @field_validator("position")
    @classmethod
    def _check_position(cls, value: float) -> float:
        if not 0.0 < value < 1.0:
            raise ValueError("'position' must be strictly between 0 and 1")
        return value


class VariationSpec(FigureSpec):
    """A variation table built with tkz-tab."""

    options: Optional[List[str]] = Field(None, description="tkz-tab options for \\\\tkzTabInit.")
    intermediate_values: Optional[List[IntermediateValue]] = None
    labels: Dict[str, float] = Field(
        ...,
        description="Row titles (LaTeX) and heights in cm, e.g. {'x': 1, \"f'(x)\": 1, 'f(x)': 2.5}.",
    )
    x_values: List[str] = Field(..., min_length=2)
    lines: List[VariationLine] = Field(..., min_length=1)

    @field_validator("options")
    @classmethod
    def _check_options(cls, value: Optional[List[str]]) -> Optional[List[str]]:
        return clean_tkz_options(value)

    @model_validator(mode="before")
    @classmethod
    def _repair(cls, data: Any) -> Any:
        """Fix the most common slips before validation.

        - separators given only for the inner x values are padded at both ends;
        - separators of the wrong length are rebuilt from the point types;
        - '0' becomes 'z' (tkz-tab's zero), and every discontinuity gets a 'd'.
        """
        if not isinstance(data, dict):
            return data
        lines = data.get("lines") or []
        x_values = data.get("x_values") or []
        sign = next((line for line in lines if isinstance(line, dict) and line.get("type") == "sign"), None)
        variation = next(
            (line for line in lines if isinstance(line, dict) and line.get("type") == "variation"), None
        )
        if not sign or not variation or not x_values:
            return data
        separators = list(sign.get("separators") or [])
        points = [p for p in (variation.get("points") or []) if isinstance(p, dict)]
        count = len(x_values)

        if len(separators) == count - 2 and points:
            left = "d" if points[0].get("type") == "forbidden_start" else ""
            right = "d" if points[-1].get("type") == "forbidden_end" else ""
            separators = [left] + separators + [right]
        if len(separators) != count and len(points) == count:
            separators = [
                "d" if p.get("type") in ("discontinuity", "forbidden_start", "forbidden_end")
                else "z" if p.get("type") in ("min", "max") else ""
                for p in points
            ]
        for index, mark in enumerate(separators):
            if mark == "0":
                separators[index] = "z"
            if index < len(points):
                kind = points[index].get("type")
                if kind == "discontinuity":
                    separators[index] = "d"
                elif kind in ("min", "max") and separators[index] == "d":
                    separators[index] = "z"
        sign["separators"] = separators
        return data

    @model_validator(mode="after")
    def _check_coherence(self) -> "VariationSpec":
        count = len(self.x_values)
        signs = [line for line in self.lines if line.type == "sign"]
        variations = [line for line in self.lines if line.type == "variation"]
        if len(variations) != 1:
            raise ValueError("the table needs exactly one row of type 'variation'")
        if len(signs) > 1:
            raise ValueError("the table takes at most one row of type 'sign'")
        if len(self.labels) != len(self.lines) + 1:
            raise ValueError(
                f"'labels' has {len(self.labels)} entries; it needs one for the x row and one per row "
                f"in 'lines', so {len(self.lines) + 1}"
            )
        variation = variations[0]
        if not variation.points or len(variation.points) != count:
            raise ValueError(
                f"the variation row has {len(variation.points or [])} points; it needs one per x value, so {count}"
            )
        if signs:
            sign = signs[0]
            if not sign.contents or len(sign.contents) != count - 1:
                raise ValueError(
                    f"the sign row has {len(sign.contents or [])} signs; it needs one per interval, so {count - 1}"
                )
            if not sign.separators or len(sign.separators) != count:
                raise ValueError(
                    f"the sign row has {len(sign.separators or [])} separators; it needs one under each x value, "
                    f"so {count}"
                )
            for index, point in enumerate(variation.points):
                if 0 < index < count - 1:
                    before, after = sign.contents[index - 1], sign.contents[index]
                    if point.type == "min" and (before, after) != ("-", "+"):
                        raise ValueError(
                            f"x = {self.x_values[index]} is a 'min', so the derivative must go from '-' to '+' "
                            f"there, not from '{before}' to '{after}'"
                        )
                    if point.type == "max" and (before, after) != ("+", "-"):
                        raise ValueError(
                            f"x = {self.x_values[index]} is a 'max', so the derivative must go from '+' to '-' "
                            f"there, not from '{before}' to '{after}'"
                        )
        known = set(self.x_values)
        for value in self.intermediate_values or []:
            missing = [x for x in value.on_interval if x not in known]
            if missing:
                raise ValueError(f"intermediate value: {', '.join(missing)} is not one of the x values")
        return self
