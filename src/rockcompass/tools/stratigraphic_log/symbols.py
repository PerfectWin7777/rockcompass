"""Lithology patterns and the glyphs of structures and fossils, as plain geometry.

Nothing here writes TikZ: every function returns primitives (dicts) that a
drawing engine turns into its own commands, so that a second engine can reuse
them. Coordinates are in cm.

Primitive kinds:

- ``line``: an open polyline (``p``: points), stroked;
- ``poly``: a closed polygon (``p``), with ``fill`` (a colour name or None) and
  ``stroke`` (bool);
- ``dot``: a filled disc (``c``: centre, ``r``: radius);
- ``ring``: a circle outline (``c``, ``r``).

Every primitive may carry ``w``, a line width in points (0.3 by default).

The patterns follow the USGS lithologic patterns (FGDC Digital Cartographic
Standard for Geologic Map Symbolization, section 37) and, for the
``french`` set, the conventions of francophone courses, both simplified so
that they stay readable at the size of a log.
"""

from __future__ import annotations

import math
import random
from typing import Dict, List, Tuple

Point = Tuple[float, float]
Prim = Dict

# Light tints of the lithologies (xcolor expressions), close to the usual colours of logs.
TINTS = {
    "claystone": "gray!22", "shale": "gray!28", "mudstone": "gray!20", "siltstone": "green!10!gray!18",
    "sandstone": "yellow!35", "conglomerate": "orange!30", "breccia": "orange!38", "arkose": "orange!22",
    "greywacke": "yellow!18!gray!18", "clay": "gray!15", "silt": "green!8!gray!12", "sand": "yellow!22",
    "gravel": "orange!18", "soil": "brown!25", "laterite": "red!30!orange!35", "till": "gray!18",
    "limestone": "cyan!18", "chalk": "cyan!5", "dolomite": "violet!18", "marl": "cyan!8!gray!18",
    "oolitic_limestone": "cyan!22", "bioclastic_limestone": "cyan!22", "reef_limestone": "cyan!30",
    "travertine": "cyan!10!yellow!12", "gypsum": "magenta!15", "anhydrite": "magenta!22", "halite": "magenta!10",
    "chert": "gray!35", "ironstone": "red!35", "phosphorite": "olive!25", "coal": "black", "lignite": "black!70",
    "black_shale": "gray!55", "tuff": "green!18", "basalt": "green!30!gray!30", "andesite": "green!25!gray!25",
    "rhyolite": "red!20", "volcanic_breccia": "green!22", "granite": "red!18", "gabbro": "green!35!black!30",
    "diorite": "red!12!gray!20", "schist": "violet!12", "gneiss": "violet!20", "quartzite": "yellow!12",
    "marble": "cyan!6", "slate": "gray!40", "basement": "violet!15", "covered": "white",
}

#: Lithologies whose pattern draws in white over a dark fill.
DARK = {"coal", "lignite", "black_shale", "gabbro"}


def _rows(y0: float, y1: float, dy: float, offset: float = 0.0):
    k = 0
    y = y0 + offset
    while y < y1 + dy:
        yield k, y
        k += 1
        y += dy


def _jit(rng: random.Random, a: float) -> float:
    return rng.uniform(-a, a)


def _dots(x0, y0, x1, y1, dx=0.2, dy=0.15, r=0.022, rng=None, jitter=0.03) -> List[Prim]:
    out = []
    for k, y in _rows(y0, y1, dy, dy / 2):
        x = x0 + (dx / 2 if k % 2 else 0) - dx
        while x < x1 + dx:
            out.append({"k": "dot", "c": (x + (_jit(rng, jitter) if rng else 0), y + (_jit(rng, jitter) if rng else 0)),
                        "r": r})
            x += dx
    return out


def _dashes(x0, y0, x1, y1, length=0.22, gap=0.12, dy=0.12, stagger=True, w=0.3) -> List[Prim]:
    out = []
    for k, y in _rows(y0, y1, dy, dy / 2):
        x = x0 - (length + gap) + ((length + gap) / 2 if stagger and k % 2 else 0)
        while x < x1:
            out.append({"k": "line", "p": [(x, y), (x + length, y)], "w": w})
            x += length + gap
    return out


def _hlines(x0, y0, x1, y1, dy=0.12, w=0.3) -> List[Prim]:
    return [{"k": "line", "p": [(x0 - 0.1, y), (x1 + 0.1, y)], "w": w} for _, y in _rows(y0, y1, dy, dy / 2)]


def _bricks(x0, y0, x1, y1, dy=0.25, length=0.5, slant=0.0, w=0.35, dashed=False) -> List[Prim]:
    out = []
    rows = list(_rows(y0, y1, dy))
    for k, y in rows:
        if dashed:
            xx = x0 - 0.2
            while xx < x1:
                out.append({"k": "line", "p": [(xx, y), (xx + 0.12, y)], "w": w})
                xx += 0.2
        else:
            out.append({"k": "line", "p": [(x0 - 0.1, y), (x1 + 0.1, y)], "w": w})
        x = x0 - length + (length / 2 if k % 2 else 0)
        while x < x1 + length:
            out.append({"k": "line", "p": [(x, y), (x + slant * dy, y + dy)], "w": w})
            x += length
    return out


def _vees(x0, y0, x1, y1, dx=0.32, dy=0.26, size=0.09, w=0.35, upside=False) -> List[Prim]:
    out = []
    for k, y in _rows(y0, y1, dy, dy / 2):
        x = x0 - dx + (dx / 2 if k % 2 else 0)
        while x < x1 + dx:
            h = -size if upside else size
            out.append({"k": "line", "p": [(x - size * 0.8, y + h / 2), (x, y - h / 2), (x + size * 0.8, y + h / 2)],
                        "w": w})
            x += dx
    return out


def _crosses(x0, y0, x1, y1, dx=0.32, dy=0.28, size=0.07, diagonal=False, w=0.35) -> List[Prim]:
    out = []
    for k, y in _rows(y0, y1, dy, dy / 2):
        x = x0 - dx + (dx / 2 if k % 2 else 0)
        while x < x1 + dx:
            if diagonal:
                out.append({"k": "line", "p": [(x - size, y - size), (x + size, y + size)], "w": w})
                out.append({"k": "line", "p": [(x - size, y + size), (x + size, y - size)], "w": w})
            else:
                out.append({"k": "line", "p": [(x - size, y), (x + size, y)], "w": w})
                out.append({"k": "line", "p": [(x, y - size), (x, y + size)], "w": w})
            x += dx
    return out


def _waves(x0, y0, x1, y1, dy=0.16, amp=0.035, period=0.3, w=0.3, broken=False) -> List[Prim]:
    out = []
    for k, y in _rows(y0, y1, dy, dy / 2):
        pts = []
        x = x0 - 0.1
        phase = 0.5 * period if k % 2 else 0
        segs = []
        while x <= x1 + 0.1:
            pts.append((x, y + amp * math.sin(2 * math.pi * (x - x0 + phase) / period)))
            x += period / 8
        if broken:
            n = len(pts)
            step = 10
            for s in range(0, n, step):
                seg = pts[s:s + step - 3]
                if len(seg) > 1:
                    segs.append(seg)
        else:
            segs = [pts]
        out.extend({"k": "line", "p": seg, "w": w} for seg in segs)
    return out


def _circles(x0, y0, x1, y1, rng, rmin=0.05, rmax=0.11, dx=0.36, dy=0.28) -> List[Prim]:
    out = []
    for k, y in _rows(y0, y1, dy, dy / 2):
        x = x0 - dx + (dx / 2 if k % 2 else 0)
        while x < x1 + dx:
            out.append({"k": "ring", "c": (x + _jit(rng, 0.06), y + _jit(rng, 0.05)), "r": rng.uniform(rmin, rmax),
                        "w": 0.4})
            x += dx
    return out


def _triangles(x0, y0, x1, y1, rng, size=0.1, dx=0.36, dy=0.28, fill=None) -> List[Prim]:
    out = []
    for k, y in _rows(y0, y1, dy, dy / 2):
        x = x0 - dx + (dx / 2 if k % 2 else 0)
        while x < x1 + dx:
            a = rng.uniform(0, 2 * math.pi)
            s = size * rng.uniform(0.7, 1.15)
            cx, cy = x + _jit(rng, 0.05), y + _jit(rng, 0.04)
            pts = [(cx + s * math.cos(a + i * 2 * math.pi / 3), cy + s * math.sin(a + i * 2 * math.pi / 3))
                   for i in range(3)]
            out.append({"k": "poly", "p": pts, "fill": fill, "stroke": True, "w": 0.4})
            x += dx
    return out


def _squares(x0, y0, x1, y1, size=0.14, dx=0.3, dy=0.26, cross=False) -> List[Prim]:
    out = []
    h = size / 2
    for k, y in _rows(y0, y1, dy, dy / 2):
        x = x0 - dx + (dx / 2 if k % 2 else 0)
        while x < x1 + dx:
            out.append({"k": "poly", "p": [(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)],
                        "fill": None, "stroke": True, "w": 0.35})
            if cross:
                out.append({"k": "line", "p": [(x - h, y - h), (x + h, y + h)], "w": 0.3})
                out.append({"k": "line", "p": [(x - h, y + h), (x + h, y - h)], "w": 0.3})
            x += dx
    return out


def _hatch(x0, y0, x1, y1, spacing=0.18, angle=45, w=0.25) -> List[Prim]:
    out = []
    t = math.tan(math.radians(angle))
    H = y1 - y0
    span = H / t if t else 0
    x = x0 - abs(span) - spacing
    while x < x1 + abs(span) + spacing:
        out.append({"k": "line", "p": [(x, y0), (x + span, y1)], "w": w})
        x += spacing
    return out


def _chevrons(x0, y0, x1, y1, dx=0.24, dy=0.2, h=0.07, w=0.35) -> List[Prim]:
    out = []
    for k, y in _rows(y0, y1, dy, dy / 2):
        x = x0 - dx + (dx / 2 if k % 2 else 0)
        while x < x1 + dx:
            out.append({"k": "line", "p": [(x - dx * 0.35, y - h / 2), (x, y + h / 2), (x + dx * 0.35, y - h / 2)],
                        "w": w})
            x += dx
    return out


def _arcs(x0, y0, x1, y1, rng, dx=0.4, dy=0.3, r=0.07) -> List[Prim]:
    out = []
    for k, y in _rows(y0, y1, dy, dy / 2):
        x = x0 - dx + (dx / 2 if k % 2 else 0)
        while x < x1 + dx:
            cx, cy = x + _jit(rng, 0.06), y + _jit(rng, 0.05)
            out.append({"k": "line", "p": [(cx + r * math.cos(t), cy + r * math.sin(t))
                                           for t in [math.pi * i / 8 for i in range(9)]], "w": 0.35})
            x += dx
    return out


def pattern(lith: str, x0: float, y0: float, x1: float, y1: float, symbols: str = "usgs",
            seed: int = 0) -> List[Prim]:
    """The pattern of a lithology over the box [x0, x1] x [y0, y1] (to be clipped by the caller)."""
    rng = random.Random(f"{lith}:{seed}")
    fr = symbols == "french"
    box = (x0, y0, x1, y1)
    if lith in ("sandstone", "sand"):
        return _dots(*box, rng=rng, r=0.022 if lith == "sandstone" else 0.018)
    if lith == "arkose":
        return _dots(*box, rng=rng) + _crosses(*box, dx=0.5, dy=0.3, size=0.035, w=0.3)
    if lith == "greywacke":
        return _dots(*box, dx=0.26, dy=0.2, rng=rng) + _dashes(*box, length=0.1, gap=0.42, dy=0.2, w=0.3)
    if lith in ("siltstone", "silt"):
        if fr:
            return _dots(*box, dx=0.13, dy=0.12, r=0.013, rng=rng, jitter=0.02)
        return (_dashes(x0, y0, x1, y1, length=0.18, gap=0.16, dy=0.24) +
                _dots(x0, y0 + 0.12, x1, y1, dx=0.17, dy=0.24, r=0.016))
    if lith in ("claystone", "clay"):
        return _hlines(*box, dy=0.11) if fr else _dashes(*box, length=0.3, gap=0.1, dy=0.12)
    if lith in ("shale", "black_shale"):
        if fr:
            return _hlines(*box, dy=0.09, w=0.3) + _dashes(*box, length=0.06, gap=0.3, dy=0.09, w=0.3)
        return _dashes(*box, length=0.16, gap=0.08, dy=0.09)
    if lith == "mudstone":
        return (_dashes(*box, length=0.24, gap=0.14, dy=0.13) +
                _dots(x0 + 0.14, y0, x1, y1, dx=0.38, dy=0.26, r=0.015))
    if lith == "limestone":
        return _bricks(*box)
    if lith == "chalk":
        return _bricks(*box, dy=0.3, length=0.6, w=0.25) + _dots(x0 + 0.15, y0 + 0.08, x1, y1, dx=0.6, dy=0.3,
                                                                 r=0.016)
    if lith == "dolomite":
        return _bricks(*box, slant=0.5)
    if lith == "marl":
        if fr:
            return _bricks(*box, dy=0.22, length=0.36, dashed=True, w=0.3)
        out = []
        for k, y in _rows(y0, y1, 0.22):
            if k % 2:
                out.extend(_dashes(x0, y + 0.04, x1, y + 0.18, length=0.16, gap=0.1, dy=0.11, w=0.3))
            else:
                out.extend(_bricks(x0, y, x1, min(y + 0.22, y1 + 0.22), dy=0.22, length=0.5, w=0.3)[:])
        return out
    if lith == "oolitic_limestone":
        return _bricks(*box) + [{"k": "ring", "c": c, "r": 0.03, "w": 0.3}
                                for c in [p["c"] for p in _dots(x0 + 0.06, y0, x1, y1, dx=0.25, dy=0.25)]]
    if lith == "bioclastic_limestone":
        return _bricks(*box) + _arcs(x0 + 0.25, y0 - 0.04, x1, y1, rng, dx=0.5, dy=0.25, r=0.06)
    if lith == "reef_limestone":
        out = _bricks(*box, dy=0.3, length=0.6, w=0.25)
        for k, y in _rows(y0, y1, 0.45, 0.2):
            x = x0 + (0.3 if k % 2 else 0)
            while x < x1 + 0.6:
                out.append({"k": "line", "p": [(x - 0.12 + 0.24 * i / 12, y + 0.1 * math.sin(math.pi * i / 12))
                                               for i in range(13)], "w": 0.5})
                x += 0.6
        return out
    if lith == "travertine":
        return _waves(*box, dy=0.18, amp=0.03, period=0.4) + _bricks(*box, dy=0.36, length=0.7, w=0.25)
    if lith in ("conglomerate", "gravel"):
        base = _circles(*box, rng)
        return base + (_dots(*box, dx=0.13, dy=0.11, r=0.012, rng=rng) if lith == "conglomerate" else [])
    if lith == "breccia":
        return _triangles(*box, rng) + _dots(*box, dx=0.13, dy=0.11, r=0.012, rng=rng)
    if lith == "till":
        return _triangles(*box, rng, size=0.08, dx=0.5) + _circles(*box, rng, rmin=0.04, rmax=0.08, dx=0.5) + \
            _dashes(*box, length=0.1, gap=0.15, dy=0.14)
    if lith == "soil":
        out = []
        for k, y in _rows(y0, y1, 0.24, 0.12):
            x = x0 + (0.15 if k % 2 else 0)
            while x < x1 + 0.3:
                out.append({"k": "line", "p": [(x - 0.05, y + 0.06), (x, y - 0.06), (x + 0.05, y + 0.06)], "w": 0.35})
                x += 0.3
        return out
    if lith == "laterite":
        return [{"k": "dot", "c": p["c"], "r": 0.04} for p in _dots(*box, dx=0.26, dy=0.2, rng=rng)] + \
            _circles(*box, rng, rmin=0.06, rmax=0.08, dx=0.5, dy=0.4)
    if lith == "gypsum":
        return _chevrons(*box) if not fr else _vees(*box, dx=0.24, dy=0.2, size=0.06, upside=True)
    if lith == "anhydrite":
        return _hatch(*box, spacing=0.2, angle=60) + _hatch(*box, spacing=0.2, angle=120)
    if lith == "halite":
        return _squares(*box, cross=fr)
    if lith == "chert":
        return _triangles(*box, rng, size=0.07, dx=0.3, dy=0.24, fill="black")
    if lith == "ironstone":
        return [{"k": "dot", "c": p["c"], "r": 0.035} for p in _dots(*box, dx=0.24, dy=0.18, rng=rng)]
    if lith == "phosphorite":
        out = []
        for p in _dots(*box, dx=0.3, dy=0.22, rng=rng):
            out.append({"k": "dot", "c": p["c"], "r": 0.03})
            out.append({"k": "ring", "c": (p["c"][0] + 0.09, p["c"][1]), "r": 0.03, "w": 0.3})
        return out
    if lith == "coal":
        return []
    if lith == "lignite":
        return _hlines(*box, dy=0.1, w=0.25)
    if lith == "tuff":
        return _vees(*box, dx=0.3, dy=0.24, size=0.06) + _dots(x0 + 0.15, y0, x1, y1, dx=0.3, dy=0.24, r=0.015)
    if lith in ("basalt", "andesite", "rhyolite"):
        out = _vees(*box)
        if lith == "andesite":
            out += _dashes(*box, length=0.06, gap=0.26, dy=0.26, w=0.3)
        if lith == "rhyolite":
            out += _waves(*box, dy=0.26, amp=0.02, period=0.5, w=0.25)
        return out
    if lith == "volcanic_breccia":
        return _vees(*box, dx=0.4, dy=0.3) + _triangles(*box, rng, size=0.08, dx=0.4, dy=0.3)
    if lith == "granite":
        return _crosses(*box)
    if lith == "gabbro":
        return _crosses(*box, diagonal=True)
    if lith == "diorite":
        return _crosses(*box, dx=0.4) + _crosses(x0 + 0.2, y0 + 0.14, x1, y1, dx=0.4, diagonal=True)
    if lith == "schist":
        return _waves(*box, dy=0.14, amp=0.03, period=0.28)
    if lith == "gneiss":
        return _waves(*box, dy=0.18, amp=0.045, period=0.5, broken=True, w=0.4) + \
            _dots(x0 + 0.1, y0, x1, y1, dx=0.5, dy=0.18, r=0.014)
    if lith == "slate":
        return _hatch(*box, spacing=0.1, angle=70, w=0.25)
    if lith == "quartzite":
        return _dots(*box, dx=0.22, dy=0.18, r=0.02, rng=rng) + _bricks(*box, dy=0.36, length=0.7, w=0.25,
                                                                         slant=0.3)
    if lith == "marble":
        return _bricks(*box, dy=0.3, length=0.45, slant=-0.4, w=0.3)
    if lith == "basement":
        return _crosses(*box, dx=0.4, dy=0.3) + _waves(x0, y0 + 0.15, x1, y1, dy=0.3, amp=0.03, period=0.4)
    if lith == "covered":
        return _hatch(*box, spacing=0.3, angle=45, w=0.2)
    return []


def secondary(lith: str, mode: str, x0: float, y0: float, x1: float, y1: float, ratio: float,
              symbols: str = "usgs", seed: int = 0) -> List[Prim]:
    """Sparse marks of a second lithology over a layer ('mixed') or its nodules and lenses."""
    rng = random.Random(f"{lith}:{mode}:{seed}")
    out: List[Prim] = []
    if mode == "mixed":
        mark = {"claystone": "dash", "shale": "dash", "mudstone": "dash", "clay": "dash", "marl": "dash",
                "black_shale": "dash", "siltstone": "dot", "silt": "dot", "sandstone": "dot", "sand": "dot",
                "conglomerate": "ring", "gravel": "ring", "breccia": "tri", "chert": "tri", "dolomite": "rhomb",
                "limestone": "brick", "chalk": "brick", "gypsum": "chev", "anhydrite": "chev", "halite": "square",
                "tuff": "vee", "coal": "bar", "lignite": "bar", "ironstone": "dot", "phosphorite": "dot"}.get(lith, "dot")
        density = 0.5 + 1.5 * ratio
        dx, dy = 0.34 / density, 0.3 / density
        for k, y in _rows(y0, y1, dy, dy / 3):
            x = x0 + (dx / 2 if k % 2 else 0) + dx / 4
            while x < x1:
                cx, cy = x + _jit(rng, 0.04), y + _jit(rng, 0.03)
                if mark == "dash":
                    out.append({"k": "line", "p": [(cx - 0.07, cy), (cx + 0.07, cy)], "w": 0.5})
                elif mark == "dot":
                    out.append({"k": "dot", "c": (cx, cy), "r": 0.028})
                elif mark == "ring":
                    out.append({"k": "ring", "c": (cx, cy), "r": 0.055, "w": 0.45})
                elif mark == "tri":
                    out.append({"k": "poly", "p": [(cx - 0.05, cy - 0.04), (cx + 0.05, cy - 0.04), (cx, cy + 0.05)],
                                "fill": "black" if lith == "chert" else None, "stroke": True, "w": 0.4})
                elif mark == "rhomb":
                    out.append({"k": "poly", "p": [(cx - 0.07, cy - 0.04), (cx + 0.03, cy - 0.04), (cx + 0.07, cy + 0.04),
                                                   (cx - 0.03, cy + 0.04)], "fill": None, "stroke": True, "w": 0.4})
                elif mark == "brick":
                    out.append({"k": "poly", "p": [(cx - 0.08, cy - 0.04), (cx + 0.08, cy - 0.04), (cx + 0.08, cy + 0.04),
                                                   (cx - 0.08, cy + 0.04)], "fill": None, "stroke": True, "w": 0.4})
                elif mark == "chev":
                    out.append({"k": "line", "p": [(cx - 0.06, cy - 0.03), (cx, cy + 0.03), (cx + 0.06, cy - 0.03)],
                                "w": 0.45})
                elif mark == "square":
                    out.append({"k": "poly", "p": [(cx - 0.04, cy - 0.04), (cx + 0.04, cy - 0.04), (cx + 0.04, cy + 0.04),
                                                   (cx - 0.04, cy + 0.04)], "fill": None, "stroke": True, "w": 0.4})
                elif mark == "vee":
                    out.append({"k": "line", "p": [(cx - 0.05, cy + 0.04), (cx, cy - 0.04), (cx + 0.05, cy + 0.04)],
                                "w": 0.45})
                elif mark == "bar":
                    out.append({"k": "poly", "p": [(cx - 0.09, cy - 0.015), (cx + 0.09, cy - 0.015),
                                                   (cx + 0.09, cy + 0.015), (cx - 0.09, cy + 0.015)],
                                "fill": "black", "stroke": False})
                x += dx
    return out


def lens_shapes(x0: float, y0: float, x1: float, y1: float, ratio: float, nodules: bool, seed: int = 0
                ) -> List[List[Point]]:
    """Outlines of lenses (or nodules) of a second lithology inside a layer."""
    rng = random.Random(f"lens:{seed}")
    H = y1 - y0
    out = []
    if nodules:
        r = min(0.12, H * 0.35)
        n_rows = max(1, int(H / 0.4))
        for i in range(n_rows):
            y = y0 + (i + 0.5) * H / n_rows
            x = x0 + 0.25 + (0.2 if i % 2 else 0)
            step = max(0.4, 0.6 - 0.4 * ratio)
            while x < x1 - 0.15:
                a, b = r * rng.uniform(1.0, 1.6), r * rng.uniform(0.6, 0.9)
                out.append([(x + a * math.cos(t), y + b * math.sin(t)) for t in [2 * math.pi * k / 18 for k in range(18)]])
                x += step + a
        return out
    h = min(0.22, H * 0.4)
    n_rows = max(1, int(H / 0.45))
    for i in range(n_rows):
        y = y0 + (i + 0.5) * H / n_rows
        x = x0 + rng.uniform(0.05, 0.4)
        while x < x1 - 0.3:
            L = rng.uniform(0.6, 1.2) * (0.6 + ratio)
            if x + L > x1:
                L = x1 - x
            if L < 0.25:
                break
            pts = [(x + L * k / 12, y + h / 2 * math.sin(math.pi * k / 12)) for k in range(13)]
            pts += [(x + L * (12 - k) / 12, y - h / 2 * math.sin(math.pi * (12 - k) / 12)) for k in range(1, 12)]
            out.append(pts)
            x += L + rng.uniform(0.3, 0.7) * (1.4 - ratio)
    return out


# --------------------------------------------------------------------------
# glyphs of structures and fossils, centred on (cx, cy), about s wide
# --------------------------------------------------------------------------

def _arc(cx, cy, r, a0, a1, n=12) -> List[Point]:
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def _sine(x0, x1, y, amp, waves, n=24, skew=0.0) -> List[Point]:
    pts = []
    for i in range(n + 1):
        t = i / n
        ph = 2 * math.pi * waves * t
        pts.append((x0 + (x1 - x0) * t + skew * amp * math.cos(ph), y + amp * math.sin(ph)))
    return pts


def glyph(name: str, cx: float, cy: float, s: float = 0.36) -> List[Prim]:
    """A small symbol of a sedimentary structure or a fossil."""
    h = s / 2
    L = lambda pts, w=0.45: {"k": "line", "p": pts, "w": w}  # noqa: E731
    P = lambda pts, fill=None, w=0.45: {"k": "poly", "p": pts, "fill": fill, "stroke": True, "w": w}  # noqa: E731
    out: List[Prim] = []
    if name == "planar_lamination":
        out = [L([(cx - h, cy + d), (cx + h, cy + d)]) for d in (-h * 0.6, 0, h * 0.6)]
    elif name == "cross_bedding":
        out = [L([(cx - h, cy - h * 0.7), (cx + h, cy - h * 0.7)]), L([(cx - h, cy + h * 0.7), (cx + h, cy + h * 0.7)])]
        out += [L([(cx - h + d, cy + h * 0.7), (cx - h + d + h * 0.6, cy - h * 0.7)]) for d in (0.0, h * 0.55, h * 1.1)]
    elif name == "trough_cross_bedding":
        out = [L(_arc(cx + dx, cy + h * 0.55 + dy, h * 0.75, 200, 340)) for dx, dy in
               ((-h * 0.35, 0), (h * 0.35, -h * 0.25), (-h * 0.1, -h * 0.55))]
    elif name in ("current_ripples", "climbing_ripples"):
        pts = []
        for k in range(3):
            x = cx - h + k * h * 2 / 3
            pts += [(x, cy), (x + h * 0.5, cy + h * 0.35), (x + h * 2 / 3, cy)]
        out = [L(pts)]
        if name == "climbing_ripples":
            out.append(L([(x + h * 0.25, y - h * 0.5) for x, y in pts]))
    elif name == "wave_ripples":
        out = [L(_sine(cx - h, cx + h, cy, h * 0.25, 2))]
    elif name == "hummocky":
        out = [L(_sine(cx - h, cx + h, cy + d, h * 0.22, 1)) for d in (-h * 0.45, 0, h * 0.45)]
    elif name == "herringbone":
        out = [L([(cx - h, cy - h * 0.5), (cx - h * 0.4, cy + h * 0.5)]), L([(cx - h * 0.4, cy - h * 0.5), (cx + h * 0.2, cy + h * 0.5)]),
               L([(cx + h * 0.2, cy + h * 0.5), (cx + h * 0.8, cy - h * 0.5)]), L([(cx - h, cy), (cx + h, cy)], 0.3)]
    elif name == "graded_bedding":
        out = [P([(cx - h * 0.7, cy - h), (cx + h * 0.7, cy - h), (cx, cy + h)])]
    elif name == "reverse_grading":
        out = [P([(cx - h * 0.7, cy + h), (cx + h * 0.7, cy + h), (cx, cy - h)])]
    elif name == "flaser":
        out = [L(_sine(cx - h, cx + h, cy - h * 0.3, h * 0.2, 1.5))] + \
              [L(_arc(cx + d, cy + h * 0.25, h * 0.3, 0, 180, 8)) for d in (-h * 0.5, h * 0.5)]
    elif name == "lenticular":
        for d in (-h * 0.55, h * 0.45):
            out.append(P(_arc(cx + d, cy - h * 0.15, h * 0.4, 0, 180, 8)))
        out.append(L([(cx - h, cy - h * 0.15), (cx + h, cy - h * 0.15)], 0.3))
    elif name == "wavy_bedding":
        out = [L(_sine(cx - h, cx + h, cy + d, h * 0.18, 1.5)) for d in (-h * 0.4, h * 0.4)]
    elif name == "convolute":
        out = [L(_sine(cx - h, cx + h, cy - h * 0.5, h * 0.1, 2)),
               L([(cx - h, cy + h * 0.1), (cx - h * 0.3, cy + h * 0.1)] + _arc(cx - h * 0.05, cy + h * 0.1, h * 0.25, 180, 450, 14)
                 + [(cx + h, cy + h * 0.35)])]
    elif name == "load_casts":
        out = [L([(cx - h, cy + h * 0.3)] + _arc(cx - h * 0.45, cy + h * 0.3, h * 0.35, 180, 360, 8)[1:]
                 + _arc(cx + h * 0.35, cy + h * 0.3, h * 0.4, 180, 360, 8)[1:] + [(cx + h, cy + h * 0.3)])]
    elif name == "flute_casts":
        out = [L([(cx - h, cy + h * 0.2), (cx - h * 0.3, cy + h * 0.2)] + _arc(cx - h * 0.1, cy + h * 0.2, h * 0.2, 180, 300, 6)
                 + [(cx + h, cy + h * 0.2)]), L([(cx - h * 0.5, cy - h * 0.4), (cx + h * 0.5, cy - h * 0.4)], 0.3)]
    elif name == "mud_cracks":
        out = [L([(cx - h, cy + h * 0.5), (cx + h, cy + h * 0.5)])]
        out += [L([(cx + d - h * 0.2, cy + h * 0.5), (cx + d, cy - h * 0.6), (cx + d + h * 0.2, cy + h * 0.5)])
                for d in (-h * 0.5, h * 0.5)]
    elif name == "rain_prints":
        out = [L(_arc(cx + d, cy, h * 0.18, 180, 360, 8)) for d in (-h * 0.6, 0, h * 0.6)] + \
              [L([(cx - h, cy), (cx + h, cy)], 0.3)]
    elif name == "bioturbation":
        out = [L(_sine(cx - h * 0.9, cx - h * 0.2, cy + h * 0.3, h * 0.15, 1.5)),
               L([(cx + h * 0.2, cy + h), (cx + h * 0.35, cy), (cx + h * 0.15, cy - h)]),
               L(_arc(cx - h * 0.4, cy - h * 0.5, h * 0.3, 180, 360, 8))]
    elif name == "burrows":
        out = [L([(cx + d, cy + h), (cx + d, cy - h * 0.6)]) for d in (-h * 0.4, h * 0.4)] + \
              [L(_arc(cx, cy - h * 0.6, h * 0.4, 180, 360, 10))]
    elif name == "rootlets":
        out = [L([(cx, cy + h), (cx, cy - h)]), L([(cx, cy + h * 0.1), (cx - h * 0.5, cy - h * 0.6)]),
               L([(cx, cy + h * 0.4), (cx + h * 0.5, cy - h * 0.3)]), L([(cx - h * 0.25, cy - h * 0.25), (cx - h * 0.2, cy - h)])]
    elif name in ("nodules", "concretions"):
        pts = [(cx + h * 0.8 * math.cos(t), cy + h * 0.45 * math.sin(t)) for t in [2 * math.pi * k / 18 for k in range(18)]]
        out = [P(pts, "black!25" if name == "nodules" else None)]
        if name == "concretions":
            out.append(P([(cx + h * 0.4 * math.cos(t), cy + h * 0.2 * math.sin(t)) for t in [2 * math.pi * k / 14 for k in range(14)]]))
    elif name == "stylolites":
        out = [L([(cx - h + i * h / 4, cy + (h * 0.35 if i % 2 else -h * 0.1)) for i in range(9)])]
    elif name == "slump":
        out = [L(_arc(cx - h * 0.2, cy, h * 0.45, 270, 90 + 360, 14)), L([(cx - h, cy - h * 0.45), (cx - h * 0.2, cy - h * 0.45)]),
               L([(cx - h * 0.2, cy + h * 0.45), (cx + h, cy + h * 0.45)])]
    elif name == "imbrication":
        for d in (-h * 0.55, 0, h * 0.55):
            pts = [(cx + d + h * 0.35 * math.cos(t) * math.cos(0.5) - h * 0.15 * math.sin(t) * math.sin(0.5),
                    cy + h * 0.35 * math.cos(t) * math.sin(0.5) + h * 0.15 * math.sin(t) * math.cos(0.5))
                   for t in [2 * math.pi * k / 14 for k in range(14)]]
            out.append(P(pts))
    elif name == "massive":
        out = [P([(cx - h * 0.8, cy - h * 0.6), (cx + h * 0.8, cy - h * 0.6), (cx + h * 0.8, cy + h * 0.6),
                  (cx - h * 0.8, cy + h * 0.6)])]
    elif name == "mud_clasts":
        out = [P([(cx + d + h * 0.3 * math.cos(t), cy + e + h * 0.13 * math.sin(t)) for t in
                  [2 * math.pi * k / 12 for k in range(12)]], "black!40") for d, e in ((-h * 0.45, h * 0.2), (h * 0.4, -h * 0.25))]
    elif name == "dish":
        out = [L(_arc(cx + d, cy + e, h * 0.35, 200, 340, 8)) for d, e in ((-h * 0.4, h * 0.3), (h * 0.4, h * 0.1), (0, -h * 0.4))]
    elif name == "fenestrae":
        out = [P([(cx + d + h * 0.22 * math.cos(t), cy + e + h * 0.1 * math.sin(t)) for t in
                  [2 * math.pi * k / 10 for k in range(10)]]) for d, e in ((-h * 0.5, h * 0.3), (h * 0.3, h * 0.35), (0, -h * 0.3))]
    elif name == "karst":
        out = [L([(cx - h, cy + h * 0.6), (cx - h * 0.4, cy + h * 0.6), (cx - h * 0.3, cy - h * 0.6), (cx + h * 0.1, cy - h * 0.6),
                  (cx + h * 0.2, cy + h * 0.6), (cx + h, cy + h * 0.6)])]
    elif name == "hardground":
        out = [L([(cx - h, cy), (cx + h, cy)], 0.9)] + [L([(cx + d, cy), (cx + d, cy - h * 0.6)]) for d in (-h * 0.5, 0, h * 0.5)]
    # ---- fossils ----
    elif name == "ammonite":
        pts = [(cx + (h * 0.95) * (t / (6 * math.pi)) * math.cos(t), cy + (h * 0.95) * (t / (6 * math.pi)) * math.sin(t))
               for t in [6 * math.pi * k / 60 for k in range(61)]]
        out = [L(pts)]
    elif name == "belemnite":
        out = [P([(cx - h, cy - h * 0.18), (cx + h * 0.4, cy - h * 0.18), (cx + h, cy), (cx + h * 0.4, cy + h * 0.18),
                  (cx - h, cy + h * 0.18)], "black!30")]
    elif name == "bivalve":
        out = [P(_arc(cx, cy - h * 0.6, h * 1.05, 30, 150, 12))]
        out += [L([(cx, cy - h * 0.6), (cx + h * 1.05 * math.cos(math.radians(a)), cy - h * 0.6 + h * 1.05 * math.sin(math.radians(a)))], 0.3)
                for a in (60, 90, 120)]
    elif name == "gastropod":
        out = [P([(cx - h * 0.5, cy - h * 0.8), (cx + h * 0.5, cy - h * 0.8), (cx, cy + h)])]
        out += [L([(cx - h * 0.5 + d * 0.5, cy - h * 0.8 + d * 1.8), (cx + h * 0.5 - d * 0.5, cy - h * 0.8 + d * 1.8 - h * 0.2)], 0.3)
                for d in (h * 0.3, h * 0.6)]
    elif name == "brachiopod":
        pts = [(cx + h * 0.8 * math.sin(t), cy - h * 0.2 + h * 0.75 * math.cos(t)) for t in [2 * math.pi * k / 20 for k in range(20)]]
        out = [P(pts), L([(cx, cy + h * 0.55), (cx, cy + h * 0.85)]), L([(cx - h * 0.8, cy - h * 0.2), (cx + h * 0.8, cy - h * 0.2)], 0.3)]
    elif name == "crinoid":
        out = [{"k": "ring", "c": (cx, cy + d), "r": h * 0.22, "w": 0.45} for d in (-h * 0.66, -h * 0.22, h * 0.22, h * 0.66)]
        out += [{"k": "dot", "c": (cx, cy + d), "r": h * 0.06} for d in (-h * 0.66, -h * 0.22, h * 0.22, h * 0.66)]
    elif name == "echinoid":
        out = [P(_arc(cx, cy - h * 0.5, h * 0.9, 0, 180, 14))]
        out += [L([(cx + h * 0.9 * math.cos(math.radians(a)) * 0.5, cy - h * 0.5),
                   (cx + h * 0.9 * math.cos(math.radians(a)), cy - h * 0.5 + h * 0.9 * math.sin(math.radians(a)))], 0.3)
                for a in (60, 90, 120)]
    elif name == "coral":
        out = [P([(cx - h * 0.25, cy - h), (cx + h * 0.15, cy - h), (cx + h * 0.6, cy + h * 0.8), (cx - h * 0.6, cy + h * 0.8)])]
        out += [L([(cx - h * 0.4, cy + d), (cx + h * 0.4, cy + d)], 0.3) for d in (-h * 0.2, h * 0.3)]
    elif name == "colonial_coral":
        out = [P(_arc(cx, cy - h * 0.7, h, 0, 180, 14))]
        out += [L([(cx + d, cy - h * 0.7), (cx + d * 1.2, cy - h * 0.7 + math.sqrt(max(h * h - (d * 1.2) ** 2, 0)) * 0.95)], 0.3)
                for d in (-h * 0.5, 0, h * 0.5)]
    elif name == "bryozoan":
        out = [L([(cx, cy - h), (cx, cy + h * 0.2)]), L([(cx, cy + h * 0.2), (cx - h * 0.6, cy + h)]),
               L([(cx, cy + h * 0.2), (cx + h * 0.6, cy + h)]), L([(cx, cy - h * 0.3), (cx + h * 0.5, cy + h * 0.1)])]
    elif name == "sponge":
        out = [P([(cx - h * 0.35, cy - h), (cx + h * 0.35, cy - h), (cx + h * 0.55, cy + h), (cx - h * 0.55, cy + h)])]
        out += [{"k": "dot", "c": (cx + dx, cy + dy), "r": 0.015} for dx, dy in ((-h * 0.15, -h * 0.4), (h * 0.15, 0), (-h * 0.1, h * 0.5))]
    elif name == "trilobite":
        pts = [(cx + h * 0.6 * math.cos(t), cy + h * 0.95 * math.sin(t)) for t in [2 * math.pi * k / 20 for k in range(20)]]
        out = [P(pts), L([(cx - h * 0.2, cy - h * 0.85), (cx - h * 0.2, cy + h * 0.5)], 0.3),
               L([(cx + h * 0.2, cy - h * 0.85), (cx + h * 0.2, cy + h * 0.5)], 0.3),
               L([(cx - h * 0.6, cy + h * 0.5), (cx + h * 0.6, cy + h * 0.5)], 0.3)]
    elif name == "graptolite":
        out = [L([(cx - h, cy - h * 0.2), (cx + h, cy + h * 0.2)])]
        out += [L([(cx - h + k * h / 2.5, cy - h * 0.2 + k * h / 12.5), (cx - h + k * h / 2.5 + h * 0.15, cy + k * h / 12.5 + h * 0.15)], 0.3)
                for k in range(5)]
    elif name in ("foraminifera", "nummulite"):
        if name == "nummulite":
            pts = [(cx + h * math.cos(t), cy + h * 0.45 * math.sin(t)) for t in [2 * math.pi * k / 20 for k in range(20)]]
            out = [P(pts), L([(cx - h, cy), (cx + h, cy)], 0.3)]
        else:
            out = [{"k": "ring", "c": (cx + d * 0.55, cy - d * 0.2), "r": abs(d) * 0.35 + h * 0.18, "w": 0.4}
                   for d in (-h * 0.6, 0.0, h * 0.7)]
    elif name == "ostracod":
        pts = [(cx + h * 0.8 * math.cos(t), cy + h * 0.45 * math.sin(t) * (1 + 0.2 * math.cos(t))) for t in
               [2 * math.pi * k / 20 for k in range(20)]]
        out = [P(pts), L([(cx - h * 0.8, cy), (cx + h * 0.8, cy)], 0.3)]
    elif name == "radiolaria":
        out = [{"k": "ring", "c": (cx, cy), "r": h * 0.45, "w": 0.45}]
        out += [L([(cx + h * 0.45 * math.cos(a), cy + h * 0.45 * math.sin(a)), (cx + h * 0.9 * math.cos(a), cy + h * 0.9 * math.sin(a))], 0.3)
                for a in [2 * math.pi * k / 8 for k in range(8)]]
    elif name in ("plant", "leaf"):
        pts = [(cx - h + 2 * h * k / 12, cy + h * 0.45 * math.sin(math.pi * k / 12)) for k in range(13)]
        pts += [(cx + h - 2 * h * k / 12, cy - h * 0.45 * math.sin(math.pi * k / 12)) for k in range(1, 12)]
        out = [P(pts), L([(cx - h * 1.1, cy), (cx + h, cy)], 0.3)]
        if name == "plant":
            out += [L([(cx + d, cy), (cx + d + h * 0.25, cy + h * 0.3)], 0.3) for d in (-h * 0.4, 0, h * 0.4)]
    elif name == "wood":
        out = [P([(cx - h, cy - h * 0.25), (cx + h, cy - h * 0.25), (cx + h, cy + h * 0.25), (cx - h, cy + h * 0.25)], "brown!40"),
               L([(cx - h * 0.8, cy), (cx + h * 0.6, cy)], 0.3)]
    elif name == "spores":
        out = [{"k": "dot", "c": (cx + dx, cy + dy), "r": h * 0.18} for dx, dy in ((-h * 0.5, 0), (h * 0.3, h * 0.35), (h * 0.35, -h * 0.4))]
    elif name == "fish":
        pts = [(cx - h * 0.6 + h * 1.2 * k / 12, cy + h * 0.4 * math.sin(math.pi * k / 12)) for k in range(13)]
        pts += [(cx + h * 0.6 - h * 1.2 * k / 12, cy - h * 0.4 * math.sin(math.pi * k / 12)) for k in range(1, 12)]
        out = [P(pts), P([(cx - h * 0.6, cy), (cx - h, cy + h * 0.35), (cx - h, cy - h * 0.35)])]
    elif name == "bone":
        out = [L([(cx - h * 0.6, cy), (cx + h * 0.6, cy)], 0.9)] + \
              [{"k": "dot", "c": (cx + sx * h * 0.7, cy + sy * h * 0.15), "r": h * 0.16} for sx in (-1, 1) for sy in (-1, 1)]
    elif name == "tooth":
        out = [P([(cx - h * 0.4, cy + h), (cx + h * 0.4, cy + h), (cx + h * 0.05, cy - h)], "black!25")]
    elif name == "shell_fragments":
        out = [L(_arc(cx + d, cy + e, h * 0.3, a, a + 120, 6)) for d, e, a in
               ((-h * 0.5, h * 0.3, 20), (h * 0.4, h * 0.2, 200), (0, -h * 0.4, 100))]
    elif name == "stromatolite":
        out = [L(_arc(cx, cy - h * 0.8, r, 0, 180, 12)) for r in (h * 0.45, h * 0.75, h * 1.0)]
    elif name == "rudist":
        out = [P([(cx - h * 0.35, cy - h), (cx + h * 0.35, cy - h), (cx + h * 0.5, cy + h * 0.6), (cx - h * 0.5, cy + h * 0.6)]),
               P(_arc(cx, cy + h * 0.6, h * 0.5, 0, 180, 8))]
    elif name == "algae":
        out = [L([(cx + d, cy - h)] + [(cx + d + h * 0.15 * math.sin(3 * k), cy - h + 2 * h * k / 8) for k in range(1, 9)])
               for d in (-h * 0.4, h * 0.1)]
    return out
