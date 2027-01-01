"""Specification of the ``logic_diagram`` tool."""

from typing import List, Literal, Optional

from pydantic import Field, model_validator

from .._base import FigureSpec, Spec
from ..truth_table.boolean import LogicError, function_from_spec, parse, variables_of
from ..truth_table.schema import Output


class LogicShow(Spec):
    labels: bool = Field(False, description="Write the expression on the output of every inner gate.")
    result: bool = Field(True, description="Write the full expression at each output.")
    rails: bool = Field(True, description="Input rails with their complements; false gives a terminal per input.")


class LogicDiagramSpec(FigureSpec):
    """The expressions of the outputs and how to draw their gates."""

    title: Optional[str] = Field(None, max_length=80)
    variables: Optional[List[str]] = Field(None, min_length=1, max_length=8)
    outputs: List[Output] = Field(..., min_length=1, max_length=4)
    simplify: bool = Field(False, description="Draw the simplified sum of products instead of the expression "
                                              "as written (minterms are always simplified).")
    gates: Literal["any", "nand", "nor"] = Field("any", description="'nand' or 'nor' draws the simplified "
                                                                    "function with NAND or NOR gates only.")
    style: Literal["american", "european", "ieee"] = Field(
        "american", description="Gate symbols: 'american' (ANSI distinctive shapes), 'european' (IEC rectangles "
                                "with &, >=1, =1) or 'ieee' (IEEE 91 shapes).")
    statement: bool = Field(False, description="An exercise: the gates drawn, the labels of the outputs left as "
                                               "question marks.")
    show: LogicShow = Field(default_factory=LogicShow)

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict):
            data = dict(data)
            for a, k in (("inputs", "variables"), ("functions", "outputs"), ("symbols", "style"),
                         ("standard", "style")):
                if a in data and k not in data:
                    data[k] = data.pop(a)
            for single in ("expression", "function", "expr", "formula"):
                if single in data and "outputs" not in data:
                    data["outputs"] = [{"name": data.pop("name", "F"), "expression": data.pop(single)}]
            if "minterms" in data and "outputs" not in data:
                data["outputs"] = [{"name": data.pop("name", "F"), "minterms": data.pop("minterms"),
                                    "dont_cares": data.pop("dont_cares", [])}]
            outs = data.get("outputs")
            if isinstance(outs, dict):
                data["outputs"] = [{"name": k, "expression": v} if isinstance(v, str) else dict(v, name=k)
                                   for k, v in outs.items()]
            elif isinstance(outs, str):
                data["outputs"] = [{"expression": outs}]
            st = data.get("style")
            if isinstance(st, str):
                data["style"] = {"ansi": "american", "us": "american", "iec": "european", "din": "european",
                                 "ieee91": "ieee"}.get(st.lower(), st.lower())
        return data

    @model_validator(mode="after")
    def _check(self):
        names = [o.name for o in self.outputs]
        if len(set(names)) != len(names):
            raise ValueError("two outputs have the same name")
        try:
            order = self.variable_names()
            for o in self.outputs:
                function_from_spec(o.name, o.expression, o.minterms, o.dont_cares, order)
        except LogicError as exc:
            raise ValueError(str(exc)) from None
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
