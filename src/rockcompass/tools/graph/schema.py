"""Specification of the ``graph`` tool (graph theory drawings)."""

from collections import Counter
from typing import List, Literal, Optional

from pydantic import Field, field_validator, model_validator

from .._base import FigureSpec, Spec
from ...render.options import clean_style


class Node(Spec):
    """One vertex of the graph, placed at explicit coordinates."""

    id: str = Field(..., min_length=1, description="Unique identifier used by edges, e.g. 'a'.")
    label: str = Field(..., description="Text shown inside the vertex, e.g. 'a' or 'A_1'.")
    x: float = Field(..., description="Horizontal position, in centimetres.")
    y: float = Field(..., description="Vertical position, in centimetres.")


class Edge(Spec):
    """One edge between two vertices."""

    source: str = Field(..., description="Id of the start vertex.")
    target: str = Field(..., description="Id of the end vertex.")
    weight: Optional[str] = Field(None, description="Weight or label shown on the edge, e.g. '8'.")
    directed: bool = Field(True, description="Draw an arrow from source to target.")
    style_options: Optional[str] = Field(
        None, description="Extra TikZ options for this edge, e.g. 'bend left=15', 'dashed', 'red'."
    )

    @field_validator("style_options")
    @classmethod
    def _check_style(cls, value: Optional[str]) -> Optional[str]:
        return clean_style(value)


class GraphSpec(FigureSpec):
    """A graph: vertices with positions, and the edges between them."""

    style: Literal["Normal", "Art", "Shade"] = Field(
        "Normal", description="Vertex style: plain circles, coloured spheres or shaded spheres."
    )
    nodes: List[Node] = Field(..., min_length=1)
    edges: List[Edge] = Field(default_factory=list)

    @model_validator(mode="after")
    def _check_integrity(self) -> "GraphSpec":
        counts = Counter(node.id for node in self.nodes)
        duplicates = sorted(node_id for node_id, count in counts.items() if count > 1)
        if duplicates:
            raise ValueError(f"Duplicate vertex id(s): {', '.join(duplicates)}. Ids must be unique.")
        for index, edge in enumerate(self.edges, start=1):
            for end in ("source", "target"):
                value = getattr(edge, end)
                if value not in counts:
                    raise ValueError(f"Edge {index}: {end} '{value}' is not the id of a vertex.")
        return self
