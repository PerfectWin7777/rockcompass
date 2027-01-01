"""Specification of the ``table`` tool (tables of values and data tables)."""

import re
from typing import List, Literal, Optional

from pydantic import Field, model_validator

from .._base import FigureSpec, Spec


class TableConfig(Spec):
    """Layout options of the table."""

    column_alignments: Optional[str] = Field(
        None, description="One letter per column: 'l' (left), 'c' (centre) or 'r' (right), e.g. 'lcc'."
    )
    title: Optional[str] = Field(None, description="Caption printed above the table.")


class TableRow(Spec):
    """One row of the table."""

    type: Literal["header", "data_row", "footer"] = Field(
        "data_row", description="'header' rows are bold, 'footer' rows are separated by a rule."
    )
    cells: List[str] = Field(..., min_length=1, description="Cell texts. A cell starting with '$' is LaTeX math.")


class TableSpec(FigureSpec):
    """A table of values or data."""

    style: Literal["modern", "classic_grid"] = Field(
        "modern", description="'modern' uses horizontal rules only; 'classic_grid' draws every cell border."
    )
    bold_header: bool = Field(True, description="Typeset header cells in bold.")
    table_config: Optional[TableConfig] = None
    rows: List[TableRow] = Field(..., min_length=1)

    @model_validator(mode="after")
    def _check_columns(self) -> "TableSpec":
        width = len(self.rows[0].cells)
        for index, row in enumerate(self.rows, start=1):
            if len(row.cells) != width:
                raise ValueError(
                    f"The first row has {width} cells but row {index} ({row.type}) has {len(row.cells)}. "
                    "Every row needs the same number of cells."
                )
        if self.table_config and self.table_config.column_alignments:
            count = len(re.findall(r"[lcr]", self.table_config.column_alignments))
            if count != width:
                raise ValueError(
                    f"The table has {width} columns but 'column_alignments' gives {count} alignments."
                )
        return self
