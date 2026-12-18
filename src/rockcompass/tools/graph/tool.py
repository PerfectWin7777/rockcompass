"""The ``graph`` tool: graph theory drawings with tkz-graph."""

from typing import Any, Dict, List

from ...registry import register
from ...render.escape import math_label
from .._base import BaseTool
from .schema import GraphSpec


def _number(text: str):
    try:
        return float(text.replace(",", "."))
    except (AttributeError, ValueError):
        return None


@register
class GraphTool(BaseTool):
    name = "graph"
    aliases = ("graph_drawing",)
    domain = "mathematics"
    summary = "Graphs (vertices and edges), directed or not, weighted or not."
    spec_model = GraphSpec

    def to_tikz(self, spec: GraphSpec) -> str:
        lines: List[str] = [
            r"\begin{tikzpicture}",
            f"  \\GraphInit[vstyle={spec.style}]",
            r"  \SetGraphUnit{1}",
        ]
        # Vertices get internal names: an id may hold characters TikZ reads as syntax.
        names = {node.id: f"v{index}" for index, node in enumerate(spec.nodes)}
        for node in spec.nodes:
            label = math_label(node.label)
            lines.append(f"  \\Vertex[x={node.x:g}, y={node.y:g}, L={{{label}}}]{{{names[node.id]}}}")
        for edge in spec.edges:
            options = []
            if math_label(edge.weight):
                options.append(f"label={{{math_label(edge.weight)}}}")
            style = []
            if edge.directed:
                style.append("->")
            if edge.style_options:
                style.append(edge.style_options)
            if style:
                options.append(f"style={{{','.join(style)}}}")
            option_text = f"[{','.join(options)}]" if options else ""
            lines.append(f"  \\Edge{option_text}({names[edge.source]})({names[edge.target]})")
        lines.append(r"\end{tikzpicture}")
        return "\n".join(lines)

    def facts(self, spec: GraphSpec) -> Dict[str, Any]:
        directed = any(edge.directed for edge in spec.edges)
        degree = {node.id: 0 for node in spec.nodes}
        out_degree = {node.id: 0 for node in spec.nodes}
        in_degree = {node.id: 0 for node in spec.nodes}
        for edge in spec.edges:
            degree[edge.source] += 1
            degree[edge.target] += 1
            out_degree[edge.source] += 1
            in_degree[edge.target] += 1
        facts: Dict[str, Any] = {
            "vertices": len(spec.nodes),
            "edges": len(spec.edges),
            "directed": directed,
            "degree": degree,
        }
        if directed:
            facts["out_degree"] = out_degree
            facts["in_degree"] = in_degree
        weights = [_number(edge.weight) for edge in spec.edges if edge.weight is not None]
        if weights and all(w is not None for w in weights) and len(weights) == len(spec.edges):
            facts["total_weight"] = sum(weights)
        return facts
