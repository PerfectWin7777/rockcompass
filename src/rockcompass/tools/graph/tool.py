"""The ``graph`` tool: graph theory drawings with tkz-graph."""

import math
import re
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


def _beside(spec: GraphSpec, edge: Edge) -> str:
    """Where to write a weight that would hide its edge: on it as usual (``""``), or on the side with more room."""
    keys = {item.partition("=")[0].strip() for item in (edge.style_options or "").split(",")}
    weight = math_label(edge.weight)
    if not weight or edge.source == edge.target or keys.intersection((*_LABEL_KEYS, *_LOOPS, "pos")):
        return ""
    at = {node.id: (node.x, node.y) for node in spec.nodes}
    (x0, y0), (x1, y1) = at[edge.source], at[edge.target]
    length = math.hypot(x1 - x0, y1 - y0)
    if length < 1e-6:
        return ""
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    radius = _points({"Normal": "20pt", "Shade": "24pt", "Art": "12pt"}[spec.style]) * 2.54 / 72.27 / 2
    letters = len(re.sub(r"\\[A-Za-z]+|[{}$\s^_]", "x", weight)) - 2 if weight.startswith("$") else len(weight)
    wide, high = 0.23 + 0.18 * max(1, letters), 0.47
    hidden = min(wide / max(abs(ux), 1e-6), high / max(abs(uy), 1e-6))
    if length - 2 * radius - hidden >= 0.6:                        # enough of the edge is seen, with its arrow
        return ""

    def room(side: float) -> float:
        """How far the other vertices and edges are from the weight written on this side."""
        px, py = (x0 + x1) / 2 - side * uy * 0.32, (y0 + y1) / 2 + side * ux * 0.32
        best = min((math.hypot(px - x, py - y) - radius for n, (x, y) in at.items() if n not in (edge.source, edge.target)),
                   default=9.0)
        for other in spec.edges:
            if other is edge or {other.source, other.target} == {edge.source, edge.target}:
                continue
            (ax, ay), (bx, by) = at[other.source], at[other.target]
            d2 = (bx - ax) ** 2 + (by - ay) ** 2 or 1e-9
            t = min(1.0, max(0.0, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / d2))
            best = min(best, math.hypot(px - ax - t * (bx - ax), py - ay - t * (by - ay)))
        return best

    bent = 0.3 if "bend left" in keys else -0.3 if "bend right" in keys else 0.0        # outside the bend
    side = 1.0 if room(1.0) + bent >= room(-1.0) - bent else -1.0
    return f"anchor={round(math.degrees(math.atan2(-side * ux, side * uy))) % 360}"            # the corner nearest to the edge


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
                self._edge(scene, spec.style, edge, Ref(names[edge.source], ""), Ref(names[edge.target], ""), _beside(spec, edge))
        return scene

    @staticmethod
    def _edge(scene: Scene, style: str, edge: Edge, source: Ref, target: Ref, beside: str = "") -> None:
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
        if beside:
            label = [f"text=black, inner sep=2pt, {beside}"]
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
                beside = _beside(spec, edge)
                if beside:
                    options.append(f"labelstyle={{fill=none, inner sep=2pt, {beside}}}")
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
