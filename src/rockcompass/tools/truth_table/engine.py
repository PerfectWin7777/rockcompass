"""Rows, columns and facts of a truth table (no drawing here)."""

from __future__ import annotations

from typing import Any, Dict, List, Tuple

from .boolean import OPS, Node, evaluate, parse, rows, to_text
from .schema import TruthTableSpec


def subexpressions(node: Node, acc: List[Node]) -> List[Node]:
    """Inner nodes from the innermost out, each once, NOT of a bare variable included."""
    if node[0] == "not":
        subexpressions(node[1], acc)
    elif node[0] in OPS:
        for c in node[1]:
            subexpressions(c, acc)
    else:
        return acc
    if node not in acc:
        acc.append(node)
    return acc


def columns(spec: TruthTableSpec) -> List[Tuple[str, Node]]:
    """The extra columns: listed ones, then the steps of each output when asked."""
    order = spec.variable_names()
    out: List[Tuple[str, Node]] = [(c, parse(c, order)) for c in spec.columns]
    if spec.show.steps:
        funcs = spec.functions()
        for o in spec.outputs:
            node = funcs[o.name].node
            if node is None:
                continue
            for sub in subexpressions(node, [])[:-1]:
                if all(sub != n for _t, n in out):
                    out.append((to_text(sub), sub))
    return out


def table(spec: TruthTableSpec) -> List[Dict[str, Any]]:
    order = spec.variable_names()
    funcs = spec.functions()
    extra = columns(spec)
    out = []
    for k, env in enumerate(rows(order)):
        row: Dict[str, Any] = {"index": k, "inputs": [env[v] for v in order]}
        row["columns"] = [evaluate(n, env) for _t, n in extra]
        row["outputs"] = [funcs[o.name].value(k) for o in spec.outputs]
        out.append(row)
    return out


def facts(spec: TruthTableSpec) -> Dict[str, Any]:
    funcs = spec.functions()
    order = spec.variable_names()
    res: Dict[str, Any] = {"variables": order, "rows": 2 ** len(order), "outputs": {}}
    for o in spec.outputs:
        f = funcs[o.name].facts()
        f.pop("variables")
        res["outputs"][o.name] = f
    return res
