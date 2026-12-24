"""Laboratory glassware drawn in section, in paper centimetres: beakers, flasks, burettes, condensers, stands."""

import math
from typing import Dict, List, Optional, Sequence, Tuple

from ..drafting.drawing import Box
from ..style import current, ground_color, part
from ._chem import LabSketch
from ._physics import factor

Point = Tuple[float, float]
GLASS = "black!75, line width=0.9pt, line cap=round, line join=round"

#: Colours of the usual solutions, by the ion or molecule that gives them.
LIQUIDS = {"Cu^2+": "blue!22", "Fe^3+": "orange!28", "Fe^2+": "green!14", "MnO4^-": "violet!38", "Mn^2+": "red!5", "Cr2O7^2-": "orange!45",
           "Cr^3+": "green!25", "Ni^2+": "green!28", "I2": "brown!45", "Co^2+": "red!22", "Br2": "orange!50", "CuSO4": "blue!22",
           "CuCl2": "blue!18", "KMnO4": "violet!38", "K2Cr2O7": "orange!45", "NiSO4": "green!28", "FeCl3": "orange!28"}
WATER = "cyan!9"
METALS = {"Cu": "orange!65!brown", "Zn": "gray!45", "Ag": "gray!22", "Fe": "gray!65", "Pb": "gray!75", "C": "black!75", "Pt": "gray!30",
          "Al": "gray!28", "Ni": "gray!40", "Sn": "gray!35", "Mg": "gray!25", "Au": "yellow!75!orange"}
_COLORS = {"colorless": WATER, "colourless": WATER, "blue": "blue!25", "red": "red!30", "pink": "magenta!22", "yellow": "yellow!45",
           "green": "green!25", "orange": "orange!35", "violet": "violet!32", "purple": "violet!32", "brown": "brown!40", "black": "black!60",
           "white": "white"}


class Bench(LabSketch):
    """A sketch that knows glassware."""

    def liquid(self, name: Optional[str], default: str = WATER) -> str:
        """The tint of a liquid: a colour word, or the solute that colours it."""
        if self.mono:
            return "black!9" if name in (None, "colourless") else "black!16"
        if name is None:
            return default
        return _COLORS.get(name.strip().lower()) or LIQUIDS.get(name) or default

    def metal_color(self, symbol: str) -> str:
        if self.mono:
            return {"C": "black!75", "Cu": "black!45", "Pb": "black!55", "Fe": "black!50"}.get(symbol, "black!22")
        return METALS.get(symbol, "gray!40")

    def fill(self, points: Sequence[Point], color: str) -> None:
        look = current(kind="fills")
        if color == "white":                                 # colourless, unless the style gives it a colour
            color = look.get("fill", look.get("color", color))
        if color not in ("white", "none"):
            self.raw(rf"\fill[{color}] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in points) + " -- cycle;")

    def glass(self, points: Sequence[Point], closed: bool = False, register: bool = True) -> None:
        self.line(list(points), GLASS, closed=closed, register=register)

    def ground(self, box: Box, color: str) -> None:
        """A coloured area behind the texts written there."""
        look = current(kind="fills")
        self.tints.append((box, "white" if look.get("show") is False else ground_color(color, look)))

    # -- vessels ------------------------------------------------------------------------
    def beaker(self, x: float, y: float, w: float, h: float, level: float, color: str, wall: bool = True,
               names: Tuple[str, str] = ("", "")) -> None:
        """A beaker centred on ``x``, its bottom at ``y``; ``level`` is the height of the liquid.

        ``names``: those of the vessel and of its liquid, for the style.
        """
        a, b = x - w / 2, x + w / 2
        if level > 0:
            with part("contents", "solutions", names[1]):
                self.fill([(a, y), (b, y), (b, y + level), (a, y + level)], color)
                self.ground(Box(a, y, b, y + level), color)
                with part("surfaces"):
                    self.line([(a, y + level), (b, y + level)], "black!55, thin", register=False)
        if wall:
            with part("glassware", "beakers", names[0]):
                self.glass([(a - 0.16, y + h + 0.05), (a, y + h - 0.1), (a, y), (b, y), (b, y + h - 0.1), (b + 0.08, y + h + 0.02)])


    def electrode(self, x: float, y0: float, y1: float, symbol: str, w: float = 0.42, name: str = "") -> None:
        """A plate, or a rod of graphite."""
        color = self.metal_color(symbol)
        with part("electrodes", name):
            self.raw(rf"\filldraw[fill={color}, draw=black, thin] ({x - w / 2:.3f},{y0:.3f}) rectangle ({x + w / 2:.3f},{y1:.3f});")
            self._register([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y1), (x - w / 2, y1)], closed=True)

    def bubbles(self, x: float, y0: float, y1: float, spread: float = 0.16, side: int = 1, name: str = "") -> None:
        """Gas leaving an electrode."""
        with part("contents", "bubbles", name):
            self._bubbles(x, y0, y1, spread, side)

    def _bubbles(self, x: float, y0: float, y1: float, spread: float, side: int) -> None:
        count = current().get("count", max(5, int((y1 - y0) / 0.2)))
        for k in range(count):
            t = (k + 0.5) / count
            dx = side * (0.06 + spread * abs(math.sin(2.4 * k + 0.6)))
            r = (0.035 + 0.022 * ((k * 7) % 5) / 4) * factor()
            self.raw(rf"\draw[black!70, very thin, fill=white] ({x + dx:.3f},{y0 + t * (y1 - y0):.3f}) circle ({r:.3f});")


def spread(items: List[float], gap: float) -> List[float]:
    """Heights moved apart so that two neighbours are ``gap`` apart at least (order kept)."""
    order = sorted(range(len(items)), key=lambda i: items[i])
    ys = [items[i] for i in order]
    for _ in range(400):
        moved = False
        for i in range(len(ys) - 1):
            d = ys[i + 1] - ys[i]
            if d < gap - 1e-6:
                ys[i] -= (gap - d) / 2
                ys[i + 1] += (gap - d) / 2
                moved = True
        if not moved:
            break
    out: Dict[int, float] = dict(zip(order, ys))
    return [out[i] for i in range(len(items))]
