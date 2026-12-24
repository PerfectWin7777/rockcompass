"""The neutral scene: what a figure draws, written once for every engine.

A tool computes its geometry in Python and records it in a :class:`Scene`:
paths, nodes (text placed at a point), scopes and tables. The scene is then
written out by a translator, :mod:`rockcompass.scene.tikz` for LaTeX or
:mod:`rockcompass.scene.typst` for Typst, so a tool never writes TikZ or
Typst itself.

Styles are written as TikZ-like option lists (``"blue!60, line width=1pt,
dashed"``), the vocabulary every RockCompass tool already uses. The TikZ
translator copies them; the Typst translator reads them through a closed list
of known options (:mod:`rockcompass.scene.options`), so an option that only
TikZ knows is reported instead of reaching Typst unchecked.

Text is LaTeX text that the tool has already made safe (``safe_text``,
``safe_math``, ``math_label``). The TikZ translator copies it; the Typst
translator reads it with a small LaTeX reader that turns every piece of text
into a Typst string literal and every formula into a ``mitex`` call, so no
text can run Typst code.
"""

from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Iterator, List, Optional, Sequence, Tuple, Union

from ..style import styled_item

Point = Tuple[float, float]


# -- paths -------------------------------------------------------------------------

class P:
    """A path, built step by step: ``P().move(a).line(b).line(c).close()``.

    Coordinates are in the units of the picture (centimetres unless the
    picture options say otherwise), y pointing up.
    """

    __slots__ = ("ops",)

    def __init__(self) -> None:
        self.ops: List[tuple] = []

    # building ------------------------------------------------------------------
    def move(self, p: Sequence[float]) -> "P":
        self.ops.append(("move", _pt(p)))
        return self

    def line(self, p: Sequence[float]) -> "P":
        self.ops.append(("line", _pt(p)))
        return self

    def curve(self, c1: Sequence[float], c2: Sequence[float], p: Sequence[float]) -> "P":
        """A cubic Bézier segment from the current point."""
        self.ops.append(("curve", _pt(c1), _pt(c2), _pt(p)))
        return self

    def arc(self, start: float, end: float, radius: float, yradius: Optional[float] = None) -> "P":
        """A circular (or elliptic) arc from the current point, angles in degrees, as TikZ ``arc``."""
        self.ops.append(("arc", float(start), float(end), float(radius),
                         None if yradius is None else float(yradius)))
        return self

    def close(self) -> "P":
        self.ops.append(("close",))
        return self

    def circle(self, c: Sequence[float], r: float) -> "P":
        self.ops.append(("circle", _pt(c), float(r)))
        return self

    def ellipse(self, c: Sequence[float], rx: float, ry: float) -> "P":
        self.ops.append(("ellipse", _pt(c), float(rx), float(ry)))
        return self

    def rect(self, a: Sequence[float], b: Sequence[float]) -> "P":
        self.ops.append(("rect", _pt(a), _pt(b)))
        return self

    # helpers ------------------------------------------------------------------
    @classmethod
    def poly(cls, points: Sequence[Sequence[float]], closed: bool = False) -> "P":
        """A polyline through ``points`` (closed with ``-- cycle`` when asked)."""
        path = cls()
        for i, p in enumerate(points):
            (path.line if i else path.move)(p)
        if closed and len(points) > 1:
            path.close()
        return path

    def polyline(self, points: Sequence[Sequence[float]], closed: bool = False) -> "P":
        """Add a separate polyline (a new sub-path) to this path."""
        for i, p in enumerate(points):
            (self.line if i else self.move)(p)
        if closed and len(points) > 1:
            self.close()
        return self

    def __bool__(self) -> bool:
        return bool(self.ops)

    def __repr__(self) -> str:
        return f"P({self.ops!r})"


def _pt(p: Sequence[float]) -> Point:
    return (float(p[0]), float(p[1]))


PathLike = Union[P, Sequence[Sequence[float]]]


def as_path(path: PathLike, closed: bool = False) -> P:
    return path if isinstance(path, P) else P.poly(path, closed)


# -- items ------------------------------------------------------------------------

@dataclass
class Path:
    """A path drawn, filled or only counted in the bounding box.

    ``command`` is ``draw``, ``fill``, ``filldraw``, ``path`` (nothing drawn,
    as TikZ ``\\path``) or ``clip``.
    """

    path: P
    options: str = ""
    command: str = "draw"
    #: The colour that the style puts under a hatching: added just before the path.
    under: Optional["Path"] = field(default=None, compare=False, repr=False)


@dataclass
class Ref:
    """A point on a named node: its ``anchor``, moved by ``xshift`` and ``yshift`` (TikZ lengths).

    ``x`` or ``y`` (picture units) then replaces that coordinate of the point,
    as TikZ's ``(x,0 |- name.anchor)`` does. The name may also be that of a
    scope with ``local bounding box=<name>``: the box around its nodes.
    """

    node: str
    anchor: str = "center"
    xshift: str = ""
    yshift: str = ""
    x: Optional[float] = None
    y: Optional[float] = None
    #: Another point whose height replaces this point's: TikZ's ``(name.anchor |- other)``.
    y_of: Optional["Ref"] = None


@dataclass
class Between:
    """A point on the line through two node points ``a`` and ``b`` (:class:`Ref`):
    the fraction ``t`` of the way from a to b, or where that line crosses the
    vertical at ``x`` (picture units), as TikZ's ``intersection cs`` finds it."""

    a: Ref
    b: Ref
    x: Optional[float] = None
    t: Optional[float] = None


@dataclass
class Link:
    """A straight line through ``points``, each a point or a :class:`Ref`.

    A Ref whose anchor is ``""`` stands for the node itself: the line stops at
    its border, as TikZ's ``(a) -- (b)`` does. Its point is found once the
    engine knows the node's size, so a link may join nodes sized by their text.
    """

    points: List[Union[Point, Ref]]
    options: str = ""
    command: str = "draw"
    #: A curve between the two ends instead of a line, as TikZ's ``to`` draws it:
    #: ``bend`` turns it left (degrees, negative: right) of the straight line;
    #: ``out`` and ``into`` give the angles it leaves and arrives at instead.
    bend: Optional[float] = None
    out: Optional[float] = None
    into: Optional[float] = None
    looseness: float = 1.0
    min_distance: float = 0.0   # the least distance (pt) of a control point from its end
    #: Text along the link: (position from 0 to 1, content, node options).
    labels: List[tuple] = field(default_factory=list)

    @property
    def curved(self) -> bool:
        return self.bend is not None or self.out is not None or self.into is not None


@dataclass
class Node:
    """Text (or a table, or a small picture) placed at a point or on another node.

    ``name`` lets a later node be placed relative to this one (see :class:`Ref`).
    """

    at: Union[Point, Ref, Between]
    content: "Content"
    options: str = ""
    name: Optional[str] = None


@dataclass
class Matrix:
    """TikZ's ``\\matrix``: nodes in rows and columns, placed by their size.

    A column is as wide as its widest cell and the next one starts
    ``column_sep`` after it; rows likewise with ``row_sep``. ``None`` leaves a
    cell empty. ``cell_options`` apply to every cell (TikZ's ``nodes={...}``).
    """

    rows: List[List[Optional["Node"]]]
    column_sep: str = "0pt"
    row_sep: str = "0pt"
    cell_options: str = ""
    options: str = ""
    at: Point = (0.0, 0.0)
    name: Optional[str] = None


@dataclass
class Scope:
    """A group of items sharing options (a shift, a scale, a style...)."""

    options: str = ""
    items: List[object] = field(default_factory=list)


@dataclass
class Cell:
    """A table cell: ``span`` columns wide, with its own column spec when it spans or overrides."""

    content: "Content" = ""
    span: int = 1
    spec: Optional[str] = None


@dataclass
class Table:
    """A ``tabular``: rows of cells, with ``rule`` rows for horizontal lines.

    ``columns`` is a column spec in the tabular vocabulary that both engines
    read: ``l c r | p{3cm} @{} @{\\hspace{4pt}}``. A row is a list of cells
    (strings or :class:`Cell`) or one of the strings ``"hline"``,
    ``"toprule"``, ``"midrule"``, ``"bottomrule"``.
    """

    columns: str
    rows: List[Union[List[Union[str, Cell]], str]] = field(default_factory=list)
    arraystretch: float = 1.0
    tabcolsep: Optional[str] = None
    valign: str = ""
    #: Colour and width (pt) of the lines, vertical ones included; the ones of LaTeX when omitted.
    rule_color: Optional[str] = None
    rule_width: Optional[float] = None

    def add(self, *cells: Union[str, Cell]) -> None:
        self.rows.append(list(cells))

    def rule(self, kind: str = "hline") -> None:
        self.rows.append(kind)


#: What a node or a cell may hold: LaTeX text, a table, a small picture, or a list of those.
Content = Union[str, Table, "Scene", List[object]]


# -- the scene ----------------------------------------------------------------------

class Scene:
    """A figure (a ``tikzpicture``) as a list of items.

    Args:
        options: picture options, for example ``"x=1cm, y=1cm, font=\\sffamily"``.
        baseline: for a picture placed inside text (a legend sample), the
            height (in picture units, or a length such as ``-0.6ex``) put on the
            text baseline, as TikZ ``baseline=``.
    """

    def __init__(self, options: str = "", baseline: Optional[str] = None) -> None:
        self.options = options
        self.baseline = baseline
        self.items: List[object] = []
        #: ``(name, options)``: styles defined with ``\\tikzset{name/.style={options}}``.
        self.styles: List[Tuple[str, str]] = []
        #: ``(name, expression)``: colours defined with ``\\colorlet``.
        self.colors: List[Tuple[str, str]] = []
        #: LaTeX text written before the picture, in the same document (a title line...).
        self.before: List["Content"] = []
        self.after: List["Content"] = []
        self._stack: List[List[object]] = [self.items]

    # -- definitions ------------------------------------------------------------
    def style(self, name: str, options: str) -> None:
        """Define a named style, used later as an option (``rc thick``)."""
        self.styles.append((name, options))

    def color(self, name: str, expression: str) -> None:
        """Define a colour name from an xcolor expression (``\\colorlet``)."""
        self.colors.append((name, expression))

    # -- items ------------------------------------------------------------------------
    def add(self, item: object) -> object:
        if not isinstance(item, Scope):
            item = styled_item(item)
            if item is None:
                return None
            if getattr(item, "under", None) is not None:
                self._stack[-1].append(item.under)
        self._stack[-1].append(item)
        return item

    def draw(self, path: PathLike, options: str = "", closed: bool = False) -> None:
        if path:
            self.add(Path(as_path(path, closed), options, "draw"))

    def fill(self, path: PathLike, options: str = "", closed: bool = True) -> None:
        if path:
            self.add(Path(as_path(path, closed), options, "fill"))

    def filldraw(self, path: PathLike, options: str = "", closed: bool = True) -> None:
        if path:
            self.add(Path(as_path(path, closed), options, "filldraw"))

    def path(self, path: PathLike, options: str = "") -> None:
        """A path that draws nothing but enlarges the bounding box (or carries options)."""
        if path:
            self.add(Path(as_path(path), options, "path"))

    def clip(self, path: PathLike, options: str = "") -> None:
        """Clip the rest of the current scope to this path."""
        self.add(Path(as_path(path, True), options, "clip"))

    def node(self, at: Union[Sequence[float], Ref, Between], content: "Content", options: str = "",
             name: Optional[str] = None) -> None:
        self.add(Node(at if isinstance(at, (Ref, Between)) else _pt(at), content, options, name))

    def link(self, points: Sequence[Union[Sequence[float], Ref]], options: str = "", **curve) -> None:
        """A line through points and nodes (see :class:`Link`); ``curve`` takes Link's
        ``bend``, ``out``, ``into``, ``looseness`` and ``labels``."""
        if len(points) >= 2:
            self.add(Link([p if isinstance(p, Ref) else _pt(p) for p in points], options, **curve))

    def line(self, points: Sequence[Sequence[float]], options: str = "", closed: bool = False) -> None:
        if len(points) >= 2:
            self.add(Path(P.poly(points, closed), options, "draw"))

    def circle(self, c: Sequence[float], r: float, options: str = "", command: str = "draw") -> None:
        self.add(Path(P().circle(c, r), options, command))

    def rect(self, a: Sequence[float], b: Sequence[float], options: str = "", command: str = "draw") -> None:
        self.add(Path(P().rect(a, b), options, command))

    @contextmanager
    def scope(self, options: str = "") -> Iterator[Scope]:
        """Items added inside the ``with`` block share ``options`` (and a clip, if one is set)."""
        scope = Scope(options)
        self.add(scope)
        self._stack.append(scope.items)
        try:
            yield scope
        finally:
            self._stack.pop()

    # -- outputs ----------------------------------------------------------------------
    def tikz(self) -> str:
        """The picture as LaTeX (a ``tikzpicture`` environment)."""
        from .tikz import write_tikz

        return write_tikz(self)

    def typst(self) -> str:
        """The picture as a complete Typst document."""
        from .typst import write_typst_document

        return write_typst_document(self)

    def __repr__(self) -> str:
        return f"<Scene items={len(self.items)}>"
