"""The ``table`` tool: tables of values and data tables (booktabs or full grid)."""

import re
from typing import Any, Dict, List, Optional

from ...registry import register
from ...style import ruled, table_cell
from ...render.escape import safe_mixed, safe_text, strip_dollars
from .._base import BaseTool
from .schema import TableSpec


def _cell(text: str) -> str:
    stripped = text.strip()
    cell = safe_mixed(stripped, max_length=0) if "$" in stripped else safe_text(stripped, max_length=0)
    # After "\\", LaTeX reads a leading "[" as an optional spacing argument: guard it.
    return "{}" + cell if cell.startswith("[") else cell


def _number(text: str) -> Optional[float]:
    cleaned = strip_dollars(text).replace(",", ".").replace(" ", "")
    try:
        return float(cleaned)
    except ValueError:
        return None


@register
class TableTool(BaseTool):
    name = "table"
    reads_tikz = True
    aliases = ("generic_table",)
    domain = "general"
    layout_strategy = "text"
    summary = "Tables of values and data tables, with rules or a full grid."
    spec_model = TableSpec

    def _alignments(self, spec: TableSpec) -> str:
        width = len(spec.rows[0].cells)
        aligns = "c" * width
        if spec.table_config and spec.table_config.column_alignments:
            aligns = re.sub(r"[^lcr]", "", spec.table_config.column_alignments)
        if spec.style == "classic_grid":
            return "|" + "|".join(aligns) + "|"
        return aligns

    def to_tikz(self, spec: TableSpec) -> str:
        grid = spec.style == "classic_grid"
        lines: List[str] = [r"\begin{table}[H]", r"\centering"]
        if spec.table_config and spec.table_config.title:
            title = table_cell(safe_text(spec.table_config.title, max_length=0), "title", hide=True)
            if title:
                lines.append(f"\\caption*{{{title}}}")
        start = len(lines)
        lines.append(f"\\begin{{tabular}}{{{self._alignments(spec)}}}")
        lines.append(r"\hline" if grid else r"\toprule")
        for index, row in enumerate(spec.rows):
            place = ("header",) if row.type == "header" else ("footer",) if row.type == "footer" else ("cells",)
            cells = [_cell(cell) for cell in row.cells]
            if row.type == "header" and spec.bold_header:
                cells = [f"\\textbf{{{cell}}}" if not cell.startswith("$") else cell for cell in cells]
            names = [f"{chr(65 + k)}{index + 1}" if k < 26 else "" for k in range(len(cells))]       # B3, as in a sheet
            cells = [table_cell(cell, *place, f"row_{index + 1}", f"column_{k}", names[k - 1])
                     for k, cell in enumerate(cells, 1)]
            last = index == len(spec.rows) - 1
            next_is_footer = not last and spec.rows[index + 1].type == "footer"
            lines.append(" & ".join(cells) + r" \\")
            if grid:
                if not last:
                    lines.append(r"\hline")
            elif not last and (row.type == "header" or next_is_footer):
                lines.append(r"\midrule")
        lines.append(r"\hline" if grid else r"\bottomrule")
        lines.append(r"\end{tabular}")
        lines[start:] = [ruled("\n".join(lines[start:]))]
        lines.append(r"\end{table}")
        return "\n".join(lines)

    def facts(self, spec: TableSpec) -> Dict[str, Any]:
        width = len(spec.rows[0].cells)
        data = [row.cells for row in spec.rows if row.type == "data_row"]
        header = next((row.cells for row in spec.rows if row.type == "header"), None)
        numeric: Dict[str, Dict[str, float]] = {}
        for column in range(width):
            values = [_number(cells[column]) for cells in data]
            if data and all(value is not None for value in values):
                name = header[column].strip() if header else str(column)
                total = sum(values)
                numeric[name] = {"sum": total, "mean": total / len(values),
                                 "min": min(values), "max": max(values)}
        return {
            "columns": width,
            "header_rows": sum(row.type == "header" for row in spec.rows),
            "data_rows": len(data),
            "footer_rows": sum(row.type == "footer" for row in spec.rows),
            "numeric_columns": numeric,
        }
