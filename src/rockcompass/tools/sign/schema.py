"""Specification of the ``sign`` tool (sign tables)."""

from typing import List, Literal, Optional

import re

from pydantic import Field, field_validator, model_validator

from .._base import FigureSpec, Spec
from ...render.colors import clean_color

_LENGTH_OPTIONS = ("lgt", "espcl", "deltacl", "lw")
_COLOR_OPTIONS = ("color", "colorC", "colorL", "colorV", "colorT", "backgroundcolor")
_SWITCHES = ("nocadre", "help")


def clean_tkz_options(options):
    """Keep only tkz-tab options that \\tkzTabInit understands, with safe values."""
    if options is None:
        return None
    cleaned = []
    for option in options:
        text = str(option).strip()
        key, _, value = (part.strip() for part in text.partition("="))
        if key in _SWITCHES and not value:
            cleaned.append(key)
        elif key in _LENGTH_OPTIONS and re.fullmatch(r"\d+(\.\d+)?\s*(cm|mm|pt)?", value):
            cleaned.append(f"{key}={value.replace(' ', '')}")
        elif key in _COLOR_OPTIONS and value:
            cleaned.append(f"{key}={clean_color(value)}")
        else:
            raise ValueError(
                f"'{text[:40]}' is not a tkz-tab option: use lgt=, espcl=, deltacl=, lw= with a number, "
                "color=, colorC=, colorL=, colorV=, colorT=, backgroundcolor= with a colour, or nocadre")
    return cleaned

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


class SignSpec(FigureSpec):
    """A sign table built with tkz-tab."""

    options: Optional[List[str]] = Field(
        None, description="tkz-tab options for \\\\tkzTabInit, e.g. ['lgt=3', 'espcl=2']."
    )
    studied_function: Optional[str] = Field(
        None, description="The expression studied, in LaTeX. Not drawn; reported in the facts."
    )
    x_values: List[str] = Field(..., min_length=2, description="Column values, left to right, in LaTeX.")
    lines: List[SignLine] = Field(..., min_length=1)

    @field_validator("options")
    @classmethod
    def _check_options(cls, value: Optional[List[str]]) -> Optional[List[str]]:
        return clean_tkz_options(value)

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
