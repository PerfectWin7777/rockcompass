"""The ``graph`` tool: graph theory drawings with tkz-graph."""

from typing import Any, Dict, List

from ...registry import register
from ...render.escape import math_label
from ...scene import Ref, Scene
from ...style import part
from .._base import BaseTool
from .schema import Edge, GraphSpec

#: tkz-graph's vertex and edge styles (\GraphInit[vstyle=...]), as TikZ options.
_VERTEX = {
    "Normal": "circle, draw, minimum size=18pt, line width=0.5pt, color=black, outer sep=0.25pt, "
              "fill=white, text=black",
    "Shade": "circle, draw, ball color=orange, color=black, text=black, inner sep=2pt, outer sep=0pt, "
             "minimum size=24pt, line width=0.5pt",
    "Art": "circle, ball color=orange, color=black, inner sep=2pt, outer sep=0pt, minimum size=12pt, "
           "line width=0.5pt",
}
_EDGE = {
    "Normal": "line width=0.8pt, black",
    "Shade": "line width=0.8pt, black, double=orange, double distance=1pt",
    "Art": "line width=0.8pt, orange",
}
#: TikZ's loops: where they leave and come back (out, in), and where their text sits.
_LOOPS = {"loop": (45, 135, None), "loop above": (105, 75, "above"), "loop below": (285, 255, "below"),
          "loop left": (195, 165, "left"), "loop right": (15, -15, "right")}
#: Options of an edge that place its weight rather than draw the edge.
_LABEL_KEYS = ("sloped", "auto", "swap", "above", "below", "left", "right", "above left",
               "above right", "below left", "below right", "near start", "near end", "midway")


def _points(length: str) -> float:
    """A TikZ length in points (pt, mm, cm, em taken at 10 pt)."""
    value = length.strip()
    for unit, factor in (("pt", 1.0), ("mm", 72.27 / 25.4), ("cm", 72.27 / 2.54), ("em", 10.0), ("ex", 4.3)):
        if value.endswith(unit):
            return float(value[: -len(unit)]) * factor
    return float(value)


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

    def to_scene(self, spec: GraphSpec) -> Scene:
        """The graph for Typst, drawn as tkz-graph draws it for LaTeX."""
        scene = Scene()
        names = {node.id: f"v{index}" for index, node in enumerate(spec.nodes)}
        for node in spec.nodes:
            # tkz-graph's Art style shows no labels (NoLabel).
            label = "" if spec.style == "Art" else math_label(node.label)
            with part("vertices", node.id, *([node.label] if node.label else [])):
                scene.node((node.x, node.y), label, f"outer sep=0pt, {_VERTEX[spec.style]}", names[node.id])
        for edge in spec.edges:
            with part("edges", f"edge_{edge.source}_{edge.target}"):
                self._edge(scene, spec.style, edge, Ref(names[edge.source], ""), Ref(names[edge.target], ""))
        return scene

    @staticmethod
    def _edge(scene: Scene, style: str, edge: Edge, source: Ref, target: Ref) -> None:
        """One \\Edge: \\draw[local style, user style, EdgeStyle] (a) to node{weight} (b)."""
        draw, label = ["color=black, line width=0.8pt"], ["fill=white, text=black"]
        curve: Dict[str, Any] = {}
        position = 0.5
        if edge.directed:
            draw.append("->")
        for item in (part.strip() for part in (edge.style_options or "").split(",")):
            key, _, value = (part.strip() for part in item.partition("="))
            if not item:
                continue
            if key in ("bend left", "bend right"):
                angle = float(value) if value else 30.0
                curve["bend"] = angle if key == "bend left" else -angle
            elif key in ("out", "in"):
                curve["out" if key == "out" else "into"] = float(value)
            elif key == "looseness":
                curve["looseness"] = float(value)
            elif key in _LOOPS:
                # TikZ's loop: looseness 8, min distance 5mm, and "every loop" (->, shorten >=1pt).
                curve["out"], curve["into"], side = _LOOPS[key]
                curve["looseness"] = 8.0
                curve["min_distance"] = 5.0 * 72.27 / 25.4
                draw.append("->, shorten >=1pt")
                if side:
                    label.append(side)
            elif key in ("min distance", "distance"):
                curve["min_distance"] = _points(value)
            elif key == "pos":
                position = float(value)
            elif key in ("near start", "near end", "midway"):
                position = {"near start": 0.25, "near end": 0.75, "midway": 0.5}[key]
            elif key in _LABEL_KEYS:
                label.append(item)
            else:
                draw.append(item)
        draw.append(_EDGE[style])
        weight = math_label(edge.weight)
        labels = [(position, weight, ", ".join(label))] if weight else []
        scene.link([source, target], ", ".join(draw), labels=labels, **curve)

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
