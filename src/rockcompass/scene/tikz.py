"""Write a scene as TikZ (the LaTeX engine)."""

from typing import List

from .model import Between, Cell, Link, Matrix, Node, P, Path, Ref, Scene, Scope, Table


def num(value: float) -> str:
    """A compact coordinate: three decimals at most, no trailing zeros."""
    if abs(value) < 5e-4:
        return "0"
    return f"{value:.3f}".rstrip("0").rstrip(".")


def point(p) -> str:
    return f"({num(p[0])},{num(p[1])})"


def path_text(path: P) -> str:
    out: List[str] = []
    for op in path.ops:
        kind = op[0]
        if kind == "move":
            out.append(point(op[1]))
        elif kind == "line":
            out.append("-- " + point(op[1]))
        elif kind == "curve":
            out.append(f".. controls {point(op[1])} and {point(op[2])} .. {point(op[3])}")
        elif kind == "arc":
            _, start, end, r, ry = op
            radius = f"radius={num(r)}" if ry is None else f"x radius={num(r)}, y radius={num(ry)}"
            out.append(f"arc[start angle={num(start)}, end angle={num(end)}, {radius}]")
        elif kind == "close":
            out.append("-- cycle")
        elif kind == "circle":
            out.append(f"{point(op[1])} circle ({num(op[2])})")
        elif kind == "ellipse":
            out.append(f"{point(op[1])} ellipse ({num(op[2])} and {num(op[3])})")
        elif kind == "rect":
            out.append(f"{point(op[1])} rectangle {point(op[2])}")
        else:  # pragma: no cover - P only builds the kinds above
            raise ValueError(kind)
    return " ".join(out)


def _at(at) -> str:
    if isinstance(at, Between):
        a, b = _at(at.a)[1:-1], _at(at.b)[1:-1]
        if at.t is not None:
            return f"($({a})!{num(at.t)}!({b})$)"
        x = num(at.x)
        return f"(intersection cs: first line={{({a})--({b})}}, second line={{({x},0)--({x},1)}})"
    if isinstance(at, Ref):
        shifts = ", ".join(f"{k}={v}" for k, v in (("xshift", at.xshift), ("yshift", at.yshift)) if v)
        anchor = f".{at.anchor}" if at.anchor else ""
        target = f"{'[' + shifts + ']' if shifts else ''}{at.node}{anchor}"
        if at.x is not None and at.y is not None:
            return point((at.x, at.y))
        if at.x is not None:
            return f"({num(at.x)},0 |- {target})"
        if at.y is not None:
            return f"({target} |- 0,{num(at.y)})"
        if at.y_of is not None:
            return f"({target} |- {_at(at.y_of)[1:-1]})"
        return f"({target})"
    return point(at)


def _link_text(link: Link) -> str:
    labels = " ".join(rf"node{_opts(f'pos={num(pos)}' + (', ' + options if options else ''))} {{{content_text(text)}}}"
                      for pos, text, options in link.labels)
    if link.curved or link.labels:
        if len(link.points) != 2:
            raise ValueError("a curved or labelled link has two ends")
        keys = []
        if link.bend is not None:
            keys.append(f"bend {'left' if link.bend >= 0 else 'right'}={num(abs(link.bend))}")
        if link.out is not None:
            keys.append(f"out={num(link.out)}")
        if link.into is not None:
            keys.append(f"in={num(link.into)}")
        if link.curved and link.looseness != 1.0:
            keys.append(f"looseness={num(link.looseness)}")
        if link.curved and link.min_distance:
            keys.append(f"min distance={num(link.min_distance)}pt")
        to = f"to{_opts(', '.join(keys))}"
        middle = f" {labels}" if labels else ""
        return rf"\draw{_opts(link.options)} {_at(link.points[0])} {to}{middle} {_at(link.points[1])};"
    points = " -- ".join(_at(p) for p in link.points)
    return rf"\draw{_opts(link.options)} {points};"


def _opts(options: str) -> str:
    return f"[{options}]" if options else ""


def content_text(content) -> str:
    """Node or cell content as LaTeX."""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, Table):
        return table_text(content)
    if isinstance(content, Scene):
        return inline_picture(content)
    if isinstance(content, (list, tuple)):
        return "".join(content_text(part) for part in content)
    raise TypeError(f"cannot write {type(content).__name__} as node content")


def table_text(table: Table) -> str:
    lines = []
    valign = f"[{table.valign}]" if table.valign else ""
    lines.append(rf"\begin{{tabular}}{valign}{{{table.columns}}}")
    for row in table.rows:
        if isinstance(row, str):
            lines.append("\\noalign{\\" + row + "}" if row.startswith("vspace") else "\\" + row)
            continue
        cells = []
        for cell in row:
            if isinstance(cell, Cell):
                text = content_text(cell.content)
                if cell.span != 1 or cell.spec:
                    text = rf"\multicolumn{{{cell.span}}}{{{cell.spec or 'l'}}}{{{text}}}"
                cells.append(text)
            else:
                cells.append(content_text(cell))
        lines.append(" & ".join(cells) + r" \\")
    lines.append(r"\end{tabular}")
    body = "\n".join(lines)
    prefix = ""
    if table.arraystretch != 1.0:
        prefix += rf"\renewcommand{{\arraystretch}}{{{table.arraystretch:g}}}"
    if table.tabcolsep:
        prefix += rf"\setlength{{\tabcolsep}}{{{table.tabcolsep}}}"
    if table.rule_color:
        prefix += rf"\arrayrulecolor{{{table.rule_color}}}"
    if table.rule_width:
        prefix += "".join(rf"\setlength{{\{name}}}{{{k * table.rule_width:g}pt}}" for name, k in (
            ("arrayrulewidth", 1), ("lightrulewidth", 1), ("heavyrulewidth", 1.6)))
    return prefix + body


def inline_picture(scene: Scene) -> str:
    options = scene.options
    if scene.baseline is not None:
        options = f"baseline={scene.baseline}" + (", " + options if options else "")
    if "every node/" not in options and any(isinstance(item, (Node, Scope)) for item in scene.items):
        # a node takes the anchor of the node its picture stands in, unless told otherwise
        options = (options + ", " if options else "") + "every node/.append style={anchor=center}"
    body = " ".join(_items(scene.items))
    return rf"\tikz{_opts(options)}{{{body}}}"


def _items(items) -> List[str]:
    out: List[str] = []
    for item in items:
        if isinstance(item, Path):
            command = {"draw": r"\draw", "fill": r"\fill", "filldraw": r"\filldraw",
                       "path": r"\path", "clip": r"\clip"}[item.command]
            out.append(f"{command}{_opts(item.options)} {path_text(item.path)};")
        elif isinstance(item, Link):
            out.append(_link_text(item))
        elif isinstance(item, Node):
            name = f" ({item.name})" if item.name else ""
            out.append(rf"\node{_opts(item.options)}{name} at {_at(item.at)} {{{content_text(item.content)}}};")
        elif isinstance(item, Matrix):
            out.append(_matrix_text(item))
        elif isinstance(item, Scope):
            out.append(rf"\begin{{scope}}{_opts(item.options)}")
            out.extend(_items(item.items))
            out.append(r"\end{scope}")
        else:
            raise TypeError(f"unknown scene item {type(item).__name__}")
    return out


def _matrix_text(matrix: Matrix) -> str:
    options = f"column sep={matrix.column_sep}, row sep={matrix.row_sep}"
    if matrix.cell_options:
        options += f", nodes={{{matrix.cell_options}}}"
    if matrix.options:
        options += ", " + matrix.options
    name = f" ({matrix.name})" if matrix.name else ""
    lines = [rf"\matrix[{options}]{name} at {_at(matrix.at)} {{"]
    for row in matrix.rows:
        cells = []
        for cell in row:
            if cell is None:
                cells.append("")
                continue
            cell_name = f" ({cell.name})" if cell.name else ""
            cells.append(rf"\node{_opts(cell.options)}{cell_name} {{{content_text(cell.content)}}};")
        lines.append(" &\n".join(cells) + r" \\")
    lines.append("};")
    return "\n".join(lines)


def write_tikz(scene: Scene) -> str:
    """The scene as a ``tikzpicture`` environment, with its colours and styles before it."""
    out: List[str] = []
    for part in scene.before:
        out.append(content_text(part))
    for name, expression in scene.colors:
        out.append(rf"\colorlet{{{name}}}{{{expression}}}")
    if scene.styles:
        out.append(r"\tikzset{" + ",\n  ".join(f"{name}/.style={{{options}}}" for name, options in scene.styles) + "}")
    options = scene.options
    if scene.baseline is not None:
        options = f"baseline={scene.baseline}" + (", " + options if options else "")
    out.append(rf"\begin{{tikzpicture}}{_opts(options)}")
    out.extend(_items(scene.items))
    out.append(r"\end{tikzpicture}")
    for part in scene.after:
        out.append(content_text(part))
    return "\n".join(out)
