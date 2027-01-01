"""Specification of the ``truth_table`` tool."""

from typing import Dict, List, Literal, Optional

from pydantic import Field, model_validator

from .._base import FigureSpec, Spec
from .boolean import LogicError, function_from_spec, parse, variables_of


class Output(Spec):
    """One output: an expression, or its minterms over the variables."""

    name: str = Field("F", min_length=1, max_length=12)
    expression: Optional[str] = Field(None, max_length=300, description="e.g. \"A'B + AC\", \"A xor B\", "
                                                                        "\"not (A and B)\".")
    minterms: Optional[List[int]] = Field(None, description="Rows where the output is 1, numbered from 0.")
    dont_cares: List[int] = Field(default_factory=list, description="Rows where the output does not matter (X).")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, str):
            return {"expression": data}
        if isinstance(data, dict):
            data = dict(data)
            for a, k in (("expr", "expression"), ("function", "expression"), ("formula", "expression"),
                         ("ones", "minterms"), ("m", "minterms"), ("dc", "dont_cares"), ("d", "dont_cares"),
                         ("x", "dont_cares")):
                if a in data and k not in data:
                    data[k] = data.pop(a)
        return data

    @model_validator(mode="after")
    def _check(self):
        if (self.expression is None) == (self.minterms is None):
            raise ValueError(f"output {self.name}: give either an expression or minterms")
        return self


class TruthShow(Spec):
    index: bool = Field(True, description="Number the rows (the minterm index).")
    steps: bool = Field(False, description="A column for every intermediate sub-expression of the outputs.")
    minimal: bool = Field(True, description="The simplified sum of products of each output under the table.")
    canonical: bool = Field(False, description="The canonical sum of minterms and product of maxterms.")
    pos: bool = Field(False, description="The simplified product of sums as well.")
    highlight: bool = Field(True, description="Shade the rows where the first output is 1.")


class TruthTableSpec(FigureSpec):
    """Inputs, outputs and the rows of a truth table."""

    title: Optional[str] = Field(None, max_length=80)
    variables: Optional[List[str]] = Field(None, min_length=1, max_length=6,
                                           description="Input variables, the first one as the most significant bit; "
                                                       "default: the letters of the expressions in order.")
    outputs: List[Output] = Field(..., min_length=1, max_length=6)
    columns: List[str] = Field(default_factory=list, max_length=8,
                               description="Extra columns of intermediate expressions, e.g. [\"A'\", \"AB\"].")
    values: Literal["01", "TF", "HL", "VF"] = Field("01", description="How to write the values: 0/1, F/T, L/H or "
                                                                      "F/V.")
    statement: bool = Field(False, description="An exercise: the input columns filled, the outputs left blank.")
    show: TruthShow = Field(default_factory=TruthShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for a, k in (("inputs", "variables"), ("vars", "variables"), ("functions", "outputs"),
                         ("intermediate", "columns"), ("steps_columns", "columns")):
                if a in data and k not in data:
                    data[k] = data.pop(a)
            for single in ("expression", "function", "expr", "formula"):
                if single in data and "outputs" not in data:
                    out = {"name": data.pop("name", "F"), "expression": data.pop(single)}
                    data["outputs"] = [out]
            if "minterms" in data and "outputs" not in data:
                data["outputs"] = [{"name": data.pop("name", "F"), "minterms": data.pop("minterms"),
                                    "dont_cares": data.pop("dont_cares", data.pop("dc", []))}]
            outs = data.get("outputs")
            if isinstance(outs, dict):
                data["outputs"] = [{"name": k, "expression": v} if isinstance(v, str) else dict(v, name=k)
                                   for k, v in outs.items()]
            elif isinstance(outs, str):
                data["outputs"] = [{"expression": outs}]
        return data

    @model_validator(mode="after")
    def _check(self):
        names = [o.name for o in self.outputs]
        if len(set(names)) != len(names):
            raise ValueError("two outputs have the same name")
        if self.variables is not None and len(set(self.variables)) != len(self.variables):
            raise ValueError("a variable is listed twice")
        try:
            order = self.variable_names()
            for o in self.outputs:
                function_from_spec(o.name, o.expression, o.minterms, o.dont_cares, order)
            for c in self.columns:
                missing = [v for v in variables_of(parse(c, order)) if v not in order]
                if missing:
                    raise LogicError(f"{', '.join(missing)} in column {c!r} is not among the variables")
        except LogicError as exc:
            raise ValueError(str(exc)) from None
        if len(order) > 6:
            raise ValueError(f"{len(order)} variables: a truth table takes 6 at most (64 rows)")
        return self

    def variable_names(self) -> List[str]:
        if self.variables:
            return list(self.variables)
        found: List[str] = []
        for o in self.outputs:
            if o.expression is not None:
                for v in variables_of(parse(o.expression)):
                    if v not in found:
                        found.append(v)
        if not found:
            raise LogicError("give the variables with the minterms")
        return sorted(found, key=lambda v: (v.lower(), v))

    def functions(self) -> Dict[str, object]:
        order = self.variable_names()
        return {o.name: function_from_spec(o.name, o.expression, o.minterms, o.dont_cares, order)
                for o in self.outputs}
