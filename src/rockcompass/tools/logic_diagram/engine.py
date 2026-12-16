"""The gate network of each output: which gates, their inputs and their levels (no drawing here)."""

from __future__ import annotations

from collections import Counter
from typing import Any, Dict, List, Optional, Tuple

from ..truth_table.boolean import OPS, Node, cube_literals, function_from_spec, parse, to_text
from .schema import LogicDiagramSpec

Literal_ = Tuple[str, int]  # (variable, 1 for plain or 0 for complemented); ("1"/"0", -1) for a constant


class Gate:
    def __init__(self, kind: str, inputs: List[object], node: Optional[Node] = None) -> None:
        self.kind = kind  # and, or, xor, nand, nor, xnor, not
        self.inputs = inputs  # Gate or literal
        self.node = node
        self.level = 1 + max([i.level for i in inputs if isinstance(i, Gate)] + [0])
        self.y = 0.0
        self.x = 0.0
        self.id = ""


def literal_of(node: Node) -> Optional[Literal_]:
    if node[0] == "var":
        return (node[1], 1)
    if node[0] == "not" and node[1][0] == "var":
        return (node[1][1], 0)
    if node[0] == "const":
        return (str(node[1]), -1)
    return None


def from_node(node: Node) -> object:
    lit = literal_of(node)
    if lit is not None:
        return lit
    if node[0] == "not":
        inner = node[1]
        if inner[0] in ("and", "or", "xor"):  # NOT of an AND drawn as one NAND gate, and so on
            return Gate({"and": "nand", "or": "nor", "xor": "xnor"}[inner[0]], [from_node(c) for c in inner[1]],
                        node)
        return Gate("not", [from_node(inner)], node)
    return Gate(node[0], [from_node(c) for c in node[1]], node)


def two_level(cubes, names, gates: str):
    """NAND-NAND from a sum of products, or NOR-NOR from a product of sums."""
    inner = "nand" if gates == "nand" else "nor"
    firsts: List[object] = []
    for c in cubes:
        lits = cube_literals(c, names)
        if gates == "nor":
            lits = [(v, 1 - b) for v, b in lits]  # (A + B') is NOR of A, B' then inverted
        if len(lits) == 1:
            v, b = lits[0]
            firsts.append((v, 1 - b))  # a single literal enters the last gate inverted
        elif not lits:
            firsts.append(("1" if gates == "nand" else "0", -1))
        else:
            firsts.append(Gate(inner, [(v, b) for v, b in lits]))
    if len(firsts) == 1 and isinstance(firsts[0], Gate):
        return Gate(inner, [firsts[0]])
    return Gate(inner, firsts)


def networks(spec: LogicDiagramSpec) -> List[Tuple[str, object, str]]:
    """(output name, root gate or literal, expression drawn) for each output."""
    order = spec.variable_names()
    out = []
    for o in spec.outputs:
        f = function_from_spec(o.name, o.expression, o.minterms, o.dont_cares, order)
        if spec.gates in ("nand", "nor"):
            cubes = f.sop() if spec.gates == "nand" else f.pos_cover()
            root = two_level(cubes, order, spec.gates)
            expr = f.facts()["minimal_sop" if spec.gates == "nand" else "minimal_pos"]
        elif spec.simplify or o.expression is None:
            expr = f.facts()["minimal_sop"]
            root = from_node(parse(expr, order))
        else:
            expr = to_text(parse(o.expression, order))
            root = from_node(parse(o.expression, order))
        out.append((o.name, root, expr))
    return out


def all_gates(root: object, acc: Optional[List[Gate]] = None) -> List[Gate]:
    acc = [] if acc is None else acc
    if isinstance(root, Gate):
        for i in root.inputs:
            all_gates(i, acc)
        acc.append(root)
    return acc


def needs_inverters(spec: LogicDiagramSpec) -> List[str]:
    """Variables whose complement is needed as an input."""
    need: List[str] = []
    for _n, root, _e in networks(spec):
        for g in all_gates(root) or []:
            for i in g.inputs:
                if isinstance(i, tuple) and i[1] == 0 and i[0] not in need:
                    need.append(i[0])
        if isinstance(root, tuple) and root[1] == 0 and root[0] not in need:
            need.append(root[0])
    return need


def facts(spec: LogicDiagramSpec) -> Dict[str, Any]:
    nets = networks(spec)
    count: Counter = Counter()
    depth = 0
    total_inputs = 0
    for _n, root, _e in nets:
        for g in all_gates(root):
            count[g.kind] += 1
            total_inputs += len(g.inputs)
            depth = max(depth, g.level)
    inv = needs_inverters(spec)
    if inv:
        count["nand" if spec.gates == "nand" else "nor" if spec.gates == "nor" else "not"] += len(inv)
    return {
        "variables": spec.variable_names(),
        "outputs": {n: e for n, _r, e in nets},
        "gates": dict(sorted(count.items())),
        "gate_count": sum(count.values()),
        "gate_inputs": total_inputs,
        "inverted_inputs": inv,
        "levels": depth + (1 if inv else 0),
    }
