"""Engine-neutral description of a figure.

A tool builds a :class:`Scene` (paths, nodes, scopes and tables with TikZ-style
options) once; the scene is then written as TikZ for the LaTeX engine or as
Typst for the Typst engine.
"""

from .model import Between, Cell, Link, Matrix, Node, P, Path, Ref, Scene, Scope, Table, as_path

__all__ = ["Between", "Cell", "Link", "Matrix", "Node", "P", "Path", "Ref", "Scene", "Scope", "Table", "as_path"]
