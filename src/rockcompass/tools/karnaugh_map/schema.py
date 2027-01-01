"""Specification of the ``karnaugh_map`` tool."""

from typing import List, Literal, Optional

from pydantic import Field, model_validator

from .._base import FigureSpec, Spec
from ..truth_table.boolean import Function, LogicError, function_from_spec, parse, variables_of


class KarnaughShow(Spec):
    values: bool = Field(True, description="Write the 0, 1 and X in the cells.")
    zeros: bool = Field(True, description="Write the zeros too (false leaves those cells empty).")
    groups: bool = Field(True, description="Circle the groups of the simplified expression.")
    result: bool = Field(True, description="The simplified expression under the map, coloured like its groups.")
    indices: bool = Field(False, description="The number of each cell (its minterm) in a corner.")


class KarnaughSpec(FigureSpec):
    """A function of 2 to 4 variables and how to simplify it."""

    title: Optional[str] = Field(None, max_length=80)
    name: str = Field("F", min_length=1, max_length=12, description="Name of the function.")
    variables: Optional[List[str]] = Field(None, min_length=2, max_length=4,
                                           description="2 to 4 variables, the first as the most significant bit.")
    expression: Optional[str] = Field(None, max_length=300)
    minterms: Optional[List[int]] = Field(None, description="Cells where the function is 1.")
    dont_cares: List[int] = Field(default_factory=list, description="Cells that do not matter (X).")
    form: Literal["sop", "pos"] = Field("sop", description="'sop' groups the ones (sum of products), 'pos' the "
                                                           "zeros (product of sums).")
    row_variables: Optional[int] = Field(None, ge=1, le=2, description="How many variables go down the side; "
                                                                       "default half, rounded down.")
    statement: bool = Field(False, description="An exercise: the empty map with its labels, to fill and simplify.")
    cell: float = Field(1.1, ge=0.6, le=2.0, description="Size of a cell in cm.")
    show: KarnaughShow = Field(default_factory=KarnaughShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for a, k in (("inputs", "variables"), ("expr", "expression"), ("function", "expression"),
                         ("ones", "minterms"), ("m", "minterms"), ("dc", "dont_cares"), ("d", "dont_cares"),
                         ("x", "dont_cares"), ("output", "name")):
                if a in data and k not in data:
                    data[k] = data.pop(a)
        return data

    @model_validator(mode="after")
    def _check(self):
        if (self.expression is None) == (self.minterms is None):
            raise ValueError("give either an expression or minterms")
        try:
            f = self.function()
        except LogicError as exc:
            raise ValueError(str(exc)) from None
        if not 2 <= len(f.names) <= 4:
            raise ValueError(f"{len(f.names)} variables: a Karnaugh map takes 2 to 4")
        if self.row_variables is not None and self.row_variables >= len(f.names):
            raise ValueError("row_variables must leave at least one variable for the columns")
        return self

    def function(self) -> Function:
        names = self.variables
        if names is None and self.expression is not None:
            names = sorted(variables_of(parse(self.expression)), key=lambda v: (v.lower(), v))
        return function_from_spec(self.name, self.expression, self.minterms, self.dont_cares, names)
