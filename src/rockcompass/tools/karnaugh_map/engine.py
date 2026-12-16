"""Layout of a Karnaugh map in Gray code and the cells of each group (no drawing here)."""

from __future__ import annotations

from typing import Any, Dict, List, Tuple

from ..truth_table.boolean import Cube, Function, covers, cube_literals, pos_text, sop_text
from .schema import KarnaughSpec


def gray(bits: int) -> List[int]:
    return [i ^ (i >> 1) for i in range(2 ** bits)]


class Map:
    def __init__(self, spec: KarnaughSpec) -> None:
        self.spec = spec
        self.f: Function = spec.function()
        self.names = self.f.names
        n = len(self.names)
        self.nr = spec.row_variables if spec.row_variables is not None else n // 2
        self.nc = n - self.nr
        self.rg, self.cg = gray(self.nr), gray(self.nc)

    def minterm(self, r: int, c: int) -> int:
        return (self.rg[r] << self.nc) | self.cg[c]

    def cover(self) -> List[Cube]:
        return self.f.sop() if self.spec.form == "sop" else self.f.pos_cover()

    def cells(self, cube: Cube) -> List[Tuple[int, int]]:
        return [(r, c) for r in range(len(self.rg)) for c in range(len(self.cg)) if covers(cube, self.minterm(r, c))]

    @staticmethod
    def runs(pos: List[int], size: int) -> List[Tuple[int, int]]:
        """Contiguous runs (first, last) of positions on a ring of the given size, cut at the edge."""
        s = sorted(set(pos))
        out: List[Tuple[int, int]] = []
        for p in s:
            if out and p == out[-1][1] + 1:
                out[-1] = (out[-1][0], p)
            else:
                out.append((p, p))
        return out

    def rectangles(self, cube: Cube) -> List[Tuple[int, int, int, int, bool, bool, bool, bool]]:
        """(r0, r1, c0, c1, open top, open bottom, open left, open right) for each piece of a group."""
        cells = self.cells(cube)
        rows = sorted({r for r, _c in cells})
        cols = sorted({c for _r, c in cells})
        R, C = len(self.rg), len(self.cg)
        rr, cc = self.runs(rows, R), self.runs(cols, C)
        wrap_r = len(rr) > 1
        wrap_c = len(cc) > 1
        out = []
        for r0, r1 in rr:
            for c0, c1 in cc:
                out.append((r0, r1, c0, c1, wrap_r and r0 == 0, wrap_r and r1 == R - 1,
                            wrap_c and c0 == 0, wrap_c and c1 == C - 1))
        return out

    def term(self, cube: Cube) -> str:
        if self.spec.form == "sop":
            return sop_text([cube], self.names)
        return pos_text([cube], self.names)


def facts(spec: KarnaughSpec) -> Dict[str, Any]:
    m = Map(spec)
    out: Dict[str, Any] = dict(m.f.facts())
    out["form"] = spec.form
    out["rows"] = m.names[:m.nr]
    out["columns"] = m.names[m.nr:]
    out["groups"] = [{"term": m.term(c), "cells": sorted(m.minterm(r, k) for r, k in m.cells(c)),
                      "size": len(m.cells(c)), "literals": len(cube_literals(c, m.names))} for c in m.cover()]
    out["result"] = out["minimal_sop"] if spec.form == "sop" else out["minimal_pos"]
    return out
