"""Specification of the ``sign`` tool (sign tables)."""

from typing import List, Literal, Optional

from pydantic import Field, model_validator

from .._base import Spec

Sign = Literal["+", "-", "h"]
Separator = Literal["0", "z", "d", "t", ""]


class SignLine(Spec):
    """One row of the table: the sign of one factor, or of the whole expression."""

    label: str = Field(..., description="Row title in LaTeX, e.g. 'x-2' or '\\\\frac{x-1}{x+2}'.")
    height: float = Field(1.0, gt=0, description="Row height in centimetres.")
    contents: List[Sign] = Field(
        ..., description="Sign on each interval between two x values: '+', '-' or 'h' (hatched, undefined)."
    )
    separators: List[Separator] = Field(
        ...,
        description=(
            "Mark under each x value: '0' or 'z' (zero), 'd' (double bar, forbidden value), "
            "'t' (dashed line only) or '' (nothing)."
        ),
    )
    is_conclusion: bool = Field(
        False, description="This row gives the sign of the studied expression (used for the computed facts)."
    )


class SignSpec(Spec):
    """A sign table built with tkz-tab."""

    options: Optional[List[str]] = Field(
        None, description="tkz-tab options for \\\\tkzTabInit, e.g. ['lgt=3', 'espcl=2']."
    )
    studied_function: Optional[str] = Field(
        None, description="The expression studied, in LaTeX. Not drawn; reported in the facts."
    )
    x_values: List[str] = Field(..., min_length=2, description="Column values, left to right, in LaTeX.")
    lines: List[SignLine] = Field(..., min_length=1)

    @model_validator(mode="after")
    def _check_dimensions(self) -> "SignSpec":
        count = len(self.x_values)
        problems = []
        for index, line in enumerate(self.lines):
            if len(line.separators) != count:
                problems.append(
                    f"row {index} ('{line.label}') has {len(line.separators)} separators; "
                    f"it needs one under each of the {count} x values"
                )
            if len(line.contents) != count - 1:
                problems.append(
                    f"row {index} ('{line.label}') has {len(line.contents)} signs; "
                    f"it needs one per interval, so {count - 1}"
                )
        if problems:
            raise ValueError("; ".join(problems))
        return self
