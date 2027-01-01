"""The ``lab_apparatus`` tool: titration, reflux, distillation, filtration, separation, gas collection, dilution."""

import math
import re
from functools import wraps
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

from ...drafting.drawing import Box
from ...drafting.scales import physical
from ...errors import SpecError
from ...registry import register
from ...style import Ready, current, ink, label_font, part, write_label
from .._base import BaseTool
from .._chem import chem, formula_key, known_formula
from .._glassware import GLASS, Bench, spread
from .._physics import factor, label_size, sig
from .._turn import facing, turn
from ..chemistry.formula import FormulaError, parse_species
from . import schema as s

Point = Tuple[float, float]
STEEL = "gray!55"
WORDS = {
    "burette": "burette graduée", "beaker": "bécher", "conical flask": "erlenmeyer", "magnetic stirrer": "agitateur magnétique",
    "stirring bar": "barreau aimanté", "pH electrode": "sonde de pH-mètre", "pH meter": "pH-mètre", "conductivity cell": "cellule conductimétrique",
    "conductivity meter": "conductimètre", "platinum and reference electrodes": "électrodes de platine et de référence",
    "millivoltmeter": "millivoltmètre", "stand": "potence", "clamp": "pince", "stopcock": "robinet", "round-bottom flask": "ballon",
    "heating mantle": "chauffe-ballon", "reflux condenser": "réfrigérant à boules", "water in": "arrivée d'eau", "water out": "sortie d'eau",
    "boiling chips": "pierre ponce", "lab jack": "support élévateur", "reaction mixture": "mélange réactionnel", "drying tube": "garde à chlorure de calcium",
    "water bath": "bain-marie", "hot plate": "plaque chauffante", "Vigreux column": "colonne de Vigreux", "thermometer": "thermomètre",
    "condenser": "réfrigérant à eau", "receiver": "erlenmeyer de recueil", "distillate": "distillat", "mixture": "mélange", "adapter": "allonge coudée",
    "glass rod": "agitateur en verre", "funnel": "entonnoir", "filter paper": "papier filtre", "residue": "résidu solide", "filtrate": "filtrat",
    "Büchner funnel": "entonnoir Büchner", "rubber cone": "cône en caoutchouc", "vacuum flask": "fiole à vide", "safety flask": "flacon de garde",
    "to the vacuum pump": "vers la trompe à vide", "separating funnel": "ampoule à décanter", "stopper": "bouchon", "ring": "anneau",
    "upper layer": "phase supérieure", "lower layer": "phase inférieure", "delivery tube": "tube à dégagement", "water trough": "cuve à eau",
    "graduated cylinder": "éprouvette graduée", "gas": "gaz", "dropping funnel": "ampoule de coulée", "water": "eau",
    "essential oil": "huile essentielle", "take": "prélever", "pour into the flask": "verser dans la fiole", "add water, shake": "ajouter de l'eau, agiter",
    "fill to the mark, mix": "compléter au trait de jauge, homogénéiser", "mark": "trait de jauge", "volumetric pipette": "pipette jaugée",
    "calorimeter": "calorimètre", "inner vessel": "vase intérieur", "lid": "couvercle", "stirrer": "agitateur",
    "heating resistor": "résistance chauffante",
    "volumetric flask": "fiole jaugée", "stock solution": "solution mère",
}

#: The elements of the assemblies, by group: the names a style gives them.
ELEMENTS = {
    "glassware": "burette beaker conical_flask round_bottom_flask condenser column funnel separating_funnel dropping_funnel vacuum_flask "
                 "safety_flask cylinder volumetric_flask pipette receiver adapter delivery_tube trough drying_tube "
                 "calorimeter inner_vessel",
    "support": "stand clamp ring lab_jack",
    "heating": "heating_mantle hot_plate water_bath magnetic_stirrer",
    "small_parts": "head stopcock stopper stirring_bar boiling_chips thermometer glass_rod filter_paper rubber_cone electrode cable meter hose mark "
                   "pipette_bulb wash_bottle lid stirrer heating_resistor",
    "contents": "solution solution_burette solution_beaker solution_funnel solution_diluted distillate filtrate residue layer_upper layer_lower oil "
                "gas water cooling_water bubbles drops solid surfaces",
    "arrows": "water_in_arrow water_out_arrow pump_arrow pour_arrow",
    "graduations": "graduation_values",
}
GROUP = {name: group for group, names in ELEMENTS.items() for name in names.split()}
#: The element that a word of a figure names, when it is not that word itself.
CALLED = {
    "pH electrode": "electrode", "pH meter": "meter", "conductivity cell": "electrode", "conductivity meter": "meter",
    "platinum and reference electrodes": "electrode", "millivoltmeter": "meter", "round-bottom flask": "round_bottom_flask",
    "reflux condenser": "condenser", "water in": "water_in_arrow", "water out": "water_out_arrow", "reaction mixture": "solution",
    "mixture": "solution", "Vigreux column": "column", "Büchner funnel": "funnel", "to the vacuum pump": "pump_arrow",
    "upper layer": "layer_upper", "lower layer": "layer_lower", "water trough": "trough", "graduated cylinder": "cylinder",
    "essential oil": "oil",
}


def names_of(element: str) -> Tuple[str, ...]:
    """The names that an element answers to, its group first."""
    return (GROUP[element], element) if element in GROUP else (element,)


def named(draw: Callable[..., None]) -> Callable[..., None]:
    """A drawing method that takes ``of``, the element of the figure that it draws."""

    @wraps(draw)
    def inner(self: "Apparatus", *args: Any, of: str = "", **options: Any) -> None:
        if of:
            with part(*names_of(of)):
                draw(self, *args, **options)
        else:
            draw(self, *args, **options)

    return inner


class Apparatus(Bench):
    """Glassware in natural centimetres, drawn at a scale; the names of the parts go in two columns."""

    def __init__(self, spec: s.LabApparatusSpec, k: float) -> None:
        super().__init__(spec, WORDS)
        self.k = k
        self.pieces: List[Tuple[str, Point, str, bool, str]] = []

    # -- drawing in natural units ----------------------------------------------------------
    def P(self, x: float, y: float) -> Point:
        return (x * self.k, y * self.k)

    def pts(self, points: Sequence[Point]) -> List[Point]:
        return [self.P(x, y) for x, y in points]

    @named
    def wall(self, points: Sequence[Point], closed: bool = False, style: str = GLASS) -> None:
        self.line(self.pts(points), style, closed=closed)

    @named
    def area(self, points: Sequence[Point], color: str, note: bool = True) -> None:
        pts = self.pts(points)
        self.fill(pts, color)
        if note and color != "white":
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            self.ground(Box(min(xs), min(ys), max(xs), max(ys)), color)

    @named
    def solid(self, points: Sequence[Point], color: str, line: str = "black, thin") -> None:
        pts = self.pts(points)
        self.raw(rf"\filldraw[fill={color}, draw={line}] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + " -- cycle;")
        self._register(pts, closed=True)

    @named
    def block(self, x0: float, y0: float, x1: float, y1: float, color: str) -> None:
        self.solid([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color)

    @named
    def ball(self, x: float, y: float, r: float, color: str = "black", line: str = "") -> None:
        p = self.P(x, y)
        r *= factor()
        self.raw(rf"\{'filldraw' if line else 'fill'}[{f'fill={color}, draw={line}' if line else color}] ({p[0]:.3f},{p[1]:.3f}) circle ({r * self.k:.3f});")

    def lumen(self, points: Sequence[Point]) -> None:
        """The inside of a tube that passes in front of something: white, whatever the colour of its walls."""
        if current(kind="fills").get("show") is not False:
            self.commands.plain(r"\fill[white!99!black] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in self.pts(points)) + " -- cycle;")

    @named
    def level(self, x0: float, x1: float, y: float) -> None:
        self.line(self.pts([(x0, y), (x1, y)]), "black!55, thin", register=False)

    def tone(self, gray: str, mono: str) -> str:
        return mono if self.mono else gray

    def name_part(self, word: str, x: float, y: float, side: str, text: str = "", of: str = "") -> None:
        """A part to name: its word, a point on it, the column its name goes to; ``text`` is written instead of the word."""
        element = of or CALLED.get(word, word.replace(" ", "_"))
        self.pieces.append((text or self.t(word), self.P(x, y), side, not text, element))

    def gone(self, element: str) -> bool:
        """Whether the style hides an element, and what it holds with it."""
        with part(*names_of(element)):
            return current().get("show") is False

    # -- parts ---------------------------------------------------------------------------
    def stand(self, x: float, y0: float, y1: float, toward: int = 1) -> None:
        c = self.tone("gray!60", "black!45")
        self.block(x - 0.35 if toward > 0 else x - 1.9, y0 - 0.16, x + 1.9 if toward > 0 else x + 0.35, y0, c, of="stand")
        self.block(x - 0.055, y0, x + 0.055, y1, c, of="stand")

    def clamp(self, x0: float, x1: float, y: float, of: str = "clamp") -> None:
        c = self.tone("gray!70", "black!55")
        self.block(min(x0, x1) - (0.12 if x0 < x1 else 0), y - 0.05, max(x0, x1) + (0.12 if x0 > x1 else 0), y + 0.05, c, of=of)
        self.block(x0 - 0.12, y - 0.12, x0 + 0.12, y + 0.12, c, of=of)

    def tube_burette(self, x: float, y0: float, y1: float, poured: float, color: str) -> None:
        """A burette from its tip ``y0`` to its top ``y1``; ``poured`` between 0 and 1."""
        if self.gone("burette"):
            return
        r = 0.15
        a, b = y0 + 1.0, y1 - 0.35                       # the graduated part: 25 mL at a, 0 at b
        lv = b - poured * (b - a)
        self.area([(x - r, y0 + 0.8), (x + r, y0 + 0.8), (x + r, lv), (x - r, lv)], color, of="solution_burette")
        self.level(x - r, x + r, lv, of="solution_burette")
        self.wall([(x - r, y1), (x - r, y0 + 0.75), (x - 0.05, y0 + 0.6), (x - 0.05, y0 + 0.08), (x - 0.02, y0)], of="burette")
        self.wall([(x + r, y1), (x + r, y0 + 0.75), (x + 0.05, y0 + 0.6), (x + 0.05, y0 + 0.08), (x + 0.02, y0)], of="burette")
        for i in range(26):
            y = b - i * (b - a) / 25
            long = 0.16 if i % 5 == 0 else 0.08
            with part("graduations"):
                self.line(self.pts([(x + r, y), (x + r - long, y)]), "black!70, very thin", register=False)
        if self.k > 0.75:
            for i in range(0, 26, 5):
                y = b - i * (b - a) / 25
                with part(*names_of("graduation_values")):
                    self.put_text(self.P(x + r + 0.05, y), f"${i}$", "west", "\\tiny")
        c = self.tone("blue!45", "black!50")
        self.block(x - 0.09, y0 + 0.36, x + 0.09, y0 + 0.52, c, of="stopcock")
        self.block(x + 0.09, y0 + 0.4, x + 0.36, y0 + 0.48, c, of="stopcock")

    def cone(self, x: float, y: float, w: float, h: float, lv: float, color: str, neck: float = 0.55, second: Optional[Tuple[float, str, str]] = None,
             names: Tuple[str, str] = ("conical_flask", "solution")) -> None:
        """A conical flask; ``second``: the height, colour and name of a liquid above the first; ``names``: the flask and its liquid."""
        if self.gone(names[0]):
            return
        shoulder = y + h * 0.78
        half = lambda q: neck / 2 + (w - neck) / 2 * max(0.0, min(1.0, (shoulder - q) / (shoulder - y)))  # noqa: E731
        top = y + lv
        self.area([(x - w / 2, y), (x + w / 2, y), (x + half(top), top), (x - half(top), top)], color, of=names[1])
        if second:
            t2 = top + second[0]
            self.area([(x - half(top), top), (x + half(top), top), (x + half(t2), t2), (x - half(t2), t2)], second[1], of=second[2])
            self.level(x - half(t2), x + half(t2), t2, of=second[2])
        self.level(x - half(top), x + half(top), top, of=names[1])
        self.wall([(x - neck / 2 - 0.08, y + h), (x - neck / 2, y + h - 0.08), (x - neck / 2, shoulder), (x - w / 2, y), (x + w / 2, y),
                   (x + neck / 2, shoulder), (x + neck / 2, y + h - 0.08), (x + neck / 2 + 0.08, y + h)], of=names[0])

    def cup(self, x: float, y: float, w: float, h: float, lv: float, color: str, names: Tuple[str, str] = ("beaker", "solution_beaker")) -> None:
        if self.gone(names[0]):
            return
        a, b = x - w / 2, x + w / 2
        self.area([(a, y), (b, y), (b, y + lv), (a, y + lv)], color, of=names[1])
        self.level(a, b, y + lv, of=names[1])
        self.wall([(a - 0.13, y + h + 0.04), (a, y + h - 0.08), (a, y), (b, y), (b, y + h - 0.08), (b + 0.05, y + h)], of=names[0])

    def round_flask(self, x: float, y: float, r: float, neck: float, lv: float, color: str, arm: float = 0.0) -> None:
        """A round-bottom flask: centre, radius, length of the neck, height of the liquid above the bottom."""
        if self.gone("round_bottom_flask"):
            return
        n = 0.24
        a0 = math.asin(n / r)
        top = y - r + lv
        a1 = math.asin(max(-1.0, min(1.0, (top - y) / r)))
        arc = [(x + r * math.cos(t), y + r * math.sin(t)) for t in [math.pi - a1 + (2 * a1 + math.pi) * i / 40 for i in range(41)]]
        self.area(arc, color, of="solution")
        self.level(x - r * math.cos(a1), x + r * math.cos(a1), top, of="solution")
        body = [(x + r * math.sin(a0 + (2 * math.pi - 2 * a0) * i / 60), y + r * math.cos(a0 + (2 * math.pi - 2 * a0) * i / 60)) for i in range(61)]
        yn = y + r * math.cos(a0)
        self.wall([(x + n, yn + neck)] + [(x + n, yn)] + body[1:-1] + [(x - n, yn), (x - n, yn + neck)], of="round_bottom_flask")

    def mantle(self, x: float, y: float, r: float) -> None:
        """A heating mantle around the lower half of a flask."""
        c = self.tone("gray!30", "black!18")
        out = r + 0.42
        pts = [(x - out, y - 0.05), (x - out, y - out), (x + out, y - out), (x + out, y - 0.05), (x + r + 0.05, y - 0.05)]
        pts += [(x + (r + 0.05) * math.cos(t), y - 0.05 + (r + 0.05) * math.sin(t)) for t in [-math.pi * i / 24 for i in range(1, 24)]]
        pts += [(x - r - 0.05, y - 0.05)]
        self.solid(pts, c, of="heating_mantle")
        with ink():
            self.ball(x + out - 0.3, y - out + 0.22, 0.09, "black!70", of="heating_mantle")
        for i in range(1, 8):                           # the heating wire
            t = -math.pi * i / 8
            with ink():
                self.ball(x + (r + 0.17) * math.cos(t), y - 0.05 + (r + 0.17) * math.sin(t), 0.045, self.tone("red!70!black", "black!75"), of="heating_mantle")

    def jack(self, x: float, y0: float, y1: float, w: float = 1.9) -> None:
        c = self.tone("gray!55", "black!35")
        self.block(x - w / 2, y0, x + w / 2, y0 + 0.12, c, of="lab_jack")
        self.block(x - w / 2, y1 - 0.12, x + w / 2, y1, c, of="lab_jack")
        for sign in (1, -1):
            with part(*names_of("lab_jack")):
                self.line(self.pts([(x - sign * w * 0.42, y0 + 0.12), (x + sign * w * 0.42, y1 - 0.12)]), "black!65, line width=1.6pt")

    def hot_plate(self, x: float, y0: float, y1: float, w: float = 2.7, of: str = "magnetic_stirrer") -> None:
        with part(*names_of(of)):
            self._hot_plate(x, y0, y1, w)

    def _hot_plate(self, x: float, y0: float, y1: float, w: float) -> None:
        self.block(x - w / 2, y0, x + w / 2, y1 - 0.12, self.tone("gray!22", "black!10"))
        self.block(x - w / 2 + 0.12, y1 - 0.12, x + w / 2 - 0.12, y1, self.tone("gray!65", "black!50"))
        for d in (-0.32, 0.32):
            self.ball(x + d * w, (y0 + y1 - 0.12) / 2, 0.12, "white", "black, thin")
            p, q = self.P(x + d * w, (y0 + y1 - 0.12) / 2), self.P(x + d * w + 0.07, (y0 + y1 - 0.12) / 2 + 0.07)
            self.line([p, q], "black, thin", register=False)

    def bar(self, x: float, y: float) -> None:
        self.solid([(x - 0.28, y + 0.03), (x - 0.24, y), (x + 0.24, y), (x + 0.28, y + 0.03), (x + 0.28, y + 0.11), (x + 0.24, y + 0.14),
                    (x - 0.24, y + 0.14), (x - 0.28, y + 0.11)], "white" if self.mono else "white", "black, thin", of="stirring_bar")

    def chips(self, x: float, y: float) -> None:
        for dx, dy in ((-0.2, 0.06), (0.02, 0.02), (0.22, 0.08)):
            q = [(x + dx + 0.06 * math.cos(t), y + dy + 0.05 * math.sin(t)) for t in (0.3, 1.5, 2.9, 4.1, 5.3)]
            self.solid(q, "black!45", "black!80, very thin", of="boiling_chips")

    @named
    def arrow_in(self, a: Point, b: Point, role: str = "second") -> None:
        p, q = self.P(*a), self.P(*b)
        self.raw(rf"\draw[{self.color(role)}, semithick, -{{Stealth[length=1.9mm,width=1.4mm]}}] ({p[0]:.3f},{p[1]:.3f}) -- ({q[0]:.3f},{q[1]:.3f});")
        self._register([p, q])

    @named
    def hose(self, points: Sequence[Point], width: float = 0.16) -> None:
        """A tube: two parallel walls around a broken line, rounded at the corners."""
        pts = _rounded(points, 0.22)
        left, right = [], []
        for i, p in enumerate(pts):
            a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
            d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
            n = (-(b[1] - a[1]) / d * width / 2, (b[0] - a[0]) / d * width / 2)
            left.append((p[0] + n[0], p[1] + n[1]))
            right.append((p[0] - n[0], p[1] - n[1]))
        self.lumen(left + right[::-1])
        self.wall(left)
        self.wall(right)

    # -- the names of the parts --------------------------------------------------------------
    def finish(self) -> Dict[int, str]:
        """Write the names in two columns, each joined to its part. Returns the numbers and their names."""
        mode = self.spec.parts
        key: Dict[int, str] = {}
        if mode == "none":
            return key
        box = self.bounds()
        pieces = []
        for word, p, side, plain, element in self.pieces:
            if self.gone(element):
                continue
            with part(*names_of(element)[:-1], "labels", "part_names", element):
                look = dict(current(kind="text"))
            side = look["label_position"] if look.get("label_position") in ("left", "right") else side
            pieces.append((word, p, side, plain, element, look))
        labels = []
        for word, p, side, plain, element, look in sorted(pieces, key=lambda q: (q[2] != "left", -q[1][1])):
            number = ""
            if mode == "numbers" and plain:
                word = write_label(word, look)
                if not word:
                    continue
                key[len(key) + 1] = word
                number, word = str(len(key)), rf"\textbf{{{len(key)}}}"
            labels.append((word, p, side, element, number, look.get("label_shift", (0.0, 0.0))))
        line = label_size("$X_0$", "\\small")[1]
        gap = physical(0.42) * max([1.0] + [label_size("$X_0$", label_font("\\small", q[5]))[1] / line for q in pieces])
        for side in ("left", "right"):
            mine = [q for q in labels if q[2] == side]
            if not mine:
                continue
            x = box.x0 - physical(0.35) if side == "left" else box.x1 + physical(0.35)
            ys = spread([q[1][1] for q in mine], gap)
            for (word, p, _, element, number, shift), y in zip(mine, ys):
                way = -1 if side == "left" else 1
                anchor = "east" if side == "left" else "west"
                if number:
                    with part("labels", "part_numbers", f"part_number_{number}"):
                        written = self._number((x + way * physical(0.06), y), word, anchor)
                else:
                    with part(*names_of(element)[:-1], "labels", "part_names", element):
                        before = len(self.texts)
                        self.put_text((x + way * physical(0.06), y), word, anchor, "\\small")
                        written = len(self.texts) > before
                with part("leaders"):
                    if written or current().get("show"):
                        end = (x + physical(shift[0] / 10), y + physical(shift[1] / 10)) if not number else (x, y)
                        self.line([end, p], "black!55, very thin", register=False)
                        with part("leader_dots"):
                            self.raw(rf"\fill[black!70] ({p[0]:.3f},{p[1]:.3f}) circle ({0.028 * factor():.3f});")
        return key

    def _number(self, p: Point, word: str, anchor: str) -> bool:
        """The number of a part, in a circle or a square when the style asks for a marker."""
        look = current(kind="text")
        shape = {"circle": "circle", "square": "rectangle"}.get(look.get("marker", ""))
        if look.get("show") is False or look.get("label") is False:
            return False
        if shape is None:
            self.put_text(p, word, anchor, "\\small")
            return True
        w, h = label_size(word)
        r = 0.5 * math.hypot(w, h) + physical(0.03) if shape == "circle" else 0.5 * max(w, h) + physical(0.05)
        c = (p[0] + (r if anchor == "west" else -r) - (physical(0.06) if anchor == "west" else -physical(0.06)), p[1])
        body = f"circle ({r:.3f})" if shape == "circle" else f"+(-{r:.3f},-{r:.3f}) rectangle +({r:.3f},{r:.3f})"
        with part("part_number_frames"):
            self.raw(rf"\draw[black, thin, fill=white] ({c[0]:.3f},{c[1]:.3f}) {body};")
        self._register([(c[0] - r, c[1] - r), (c[0] + r, c[1] + r)])
        self.put_text(c, word, "center", "\\small", 0.0, "fill=none")
        return True


def _rounded(points: Sequence[Point], r: float) -> List[Point]:
    out: List[Point] = [tuple(points[0])]        # type: ignore[list-item]
    for a, b, c in zip(points, points[1:], points[2:]):
        la, lc = math.dist(a, b), math.dist(b, c)
        q = min(r, la / 2, lc / 2)
        p0 = (b[0] + (a[0] - b[0]) * q / la, b[1] + (a[1] - b[1]) * q / la)
        p1 = (b[0] + (c[0] - b[0]) * q / lc, b[1] + (c[1] - b[1]) * q / lc)
        for i in range(9):
            t = i / 8
            out.append(((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * b[0] + t * t * p1[0], (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * b[1] + t * t * p1[1]))
    out.append(tuple(points[-1]))                # type: ignore[arg-type]
    return out


def content(sk: Apparatus, text: str) -> str:
    """A content as written: formulas as formulas, words as words."""
    if "$" in text:
        from ...render.escape import safe_mixed

        return safe_mixed(text)
    out = []
    for piece in re.split(r"(\s\+\s|,\s*|\s*\(|\)|\s+)", text):
        bare = piece.strip()
        if not bare:
            out.append(" " if piece else "")
            continue
        ok = False
        if re.fullmatch(r"[A-Z(\[][A-Za-z0-9()\[\]^+.-]*", bare) and (re.search(r"\d|[+^-]", bare) or len(re.findall("[A-Z]", bare)) > 1):
            try:
                parse_species(formula_key(bare))
                ok = True
            except (FormulaError, ValueError):
                ok = False
        out.append(f"${chem(bare)}$" if ok else sk.t(bare) if bare and piece == bare else
                   (" " if piece[:1].isspace() else "") + sk.t(bare) + (" " if piece[-1:].isspace() else ""))
    return "".join(out).strip()


def tint(sk: Apparatus, given: Optional[str], text: str, default: str) -> str:
    """The colour of a liquid: the one given, or the one its solute has."""
    if given:
        return sk.liquid(given)
    from .._glassware import LIQUIDS

    for word in re.findall(r"[A-Z][A-Za-z0-9^+-]*", text):
        if word in LIQUIDS or known_formula(word) in LIQUIDS:
            return sk.liquid(word if word in LIQUIDS else known_formula(word))
    return "black!9" if sk.mono else default


Draw = Callable[[Apparatus, Any], None]


def titration(sk: Apparatus, sc: s.TitrationSetup) -> None:
    x, base = 3.2, 0.0
    y = 0.0
    if sc.stirrer:
        sk.hot_plate(x, 0.0, 0.85)
        y = 0.85
    liquid = tint(sk, sc.beaker_color, sc.beaker, "cyan!10")
    cone = sc.vessel == "conical_flask"
    if cone:
        sk.cone(x, y, 1.9, 2.1, 0.75, liquid, names=("conical_flask", "solution_beaker"))
        rim = y + 2.1
    else:
        sk.cup(x, y, 2.1, 1.9, 1.15, liquid)
        rim = y + 1.9
    if sc.stirrer:
        sk.bar(x - 0.15, y + 0.05)
    bx = x - (0.0 if cone or sc.probe == "none" else 0.4)
    top = rim + 5.2
    sk.stand(bx - 1.9, 0.0, top - 0.4)
    poured = (sc.volume_added or 0.0) / 25
    sk.clamp(bx - 1.9, bx - 0.15, rim + 3.4)
    sk.tube_burette(bx, rim + 0.05 if not cone else rim + 0.02, top, poured, tint(sk, sc.burette_color, sc.burette, "cyan!14"))
    sk.name_part("burette", bx - 0.15, rim + 4.2, "left")
    if sc.burette:
        sk.name_part("", bx, rim + 2.0, "left", content(sk, sc.burette), of="solution_burette")
    sk.name_part("stopcock", bx + 0.3, rim + 0.49, "left" if sc.probe != "none" else "right")
    sk.name_part("stand", bx - 1.9, rim + 1.4, "left")
    sk.name_part("clamp", bx - 1.0, rim + 3.4, "left")
    if sc.probe != "none":
        p = x + 0.55
        yb = y + 0.42
        mx = x + 2.9
        cable = [(p, rim + 1.35), (p, rim + 1.75), (mx, rim + 1.75), (mx, 2.0)]
        with part(*names_of("cable")):
            sk.line(sk.pts(_rounded(cable, 0.35)), "black!80, line width=1.3pt")
        double = sc.probe == "potential"
        for d in ((-0.13, 0.13) if double else (0.0,)):
            with part(*names_of("electrode")):
                sk.block(p + d - 0.09, yb + 0.25, p + d + 0.09, rim + 1.1, sk.tone("cyan!20", "black!6"))
                sk.block(p + d - 0.11, rim + 1.1, p + d + 0.11, rim + 1.35, sk.tone("black!75", "black!75"))
                if sc.probe == "pH":
                    sk.ball(p, yb + 0.19, 0.12, sk.tone("cyan!30", "black!12"), "black, thin")
                elif sc.probe == "conductivity":
                    for q in (-0.05, 0.05):
                        sk.line(sk.pts([(p + q, yb), (p + q, yb + 0.26)]), "black, line width=1.2pt", register=False)
                else:
                    sk.line(sk.pts([(p + d, yb), (p + d, yb + 0.26)]), "black, line width=1.2pt", register=False)
        shown = sk.t((sc.reading or {"pH": "pH", "conductivity": "mS/cm", "potential": "mV"}[sc.probe]).replace(".", "," if sk.spec.comma else "."))
        across, high = label_size(shown)
        screen = max(0.58, (across / 2 + 0.06) / sk.k)               # the screen holds its reading, however small the drawing
        tall = max(0.325, (high / 2 + 0.03) / sk.k)
        body = screen + 0.17
        sk.block(mx - body, 0.0, mx + body, 2.0, sk.tone("gray!18", "black!7"), of="meter")
        sk.block(mx - screen, 1.425 - tall, mx + screen, 1.425 + tall, sk.tone("green!14", "white"), of="meter")
        if not sk.gone("meter"):
            with part("labels", "meter_reading"):
                sk.put_text(sk.P(mx, 1.42), shown, "center", "\\small", 0.0, "fill=none")
        for q in (-0.35, 0.0, 0.35):
            sk.ball(mx + q, 0.5, 0.1, "white", "black, thin", of="meter")
        a, b = {"pH": ("pH electrode", "pH meter"), "conductivity": ("conductivity cell", "conductivity meter"),
                "potential": ("platinum and reference electrodes", "millivoltmeter")}[sc.probe]
        sk.name_part(a, p + (0.13 if double else 0.0) + 0.09, rim + 0.7, "right")
        sk.name_part(b, mx + body, 0.8, "right")
    side = "left"
    sk.name_part("conical flask" if cone else "beaker", x - (0.75 if cone else 1.05), y + (0.6 if cone else 1.5), side)
    if sc.beaker:
        sk.name_part("", x - 0.5, y + 0.45, "left", content(sk, sc.beaker), of="solution_beaker")
    if sc.stirrer:
        metre = sc.probe and not cone                        # its leader would run through the meter
        sk.name_part("stirring bar", x + (-0.13 if metre else 0.13), y + 0.12, "left" if metre else "right")
        sk.name_part("magnetic stirrer", x - 1.35, 0.35, "left")
    _ = base


def reflux(sk: Apparatus, sc: s.RefluxSetup) -> None:
    x, r = 3.0, 1.0
    bath = sc.heating == "water_bath"
    yc = 3.05
    sk.jack(x, 0.0, 1.55) if not bath else sk.hot_plate(x, 0.0, 0.95, of="hot_plate")
    if bath:
        sk.cup(x, 0.95, 3.0, 2.3, 1.75, "black!5" if sk.mono else "cyan!14", ("water_bath", "water"))
        yc = 2.45
    color = tint(sk, sc.contents_color, sc.contents, "yellow!30")
    sk.round_flask(x, yc, r, 0.95, 0.95, color)
    if not bath:
        sk.mantle(x, yc, r)
    sk.chips(x, yc - r + 0.06)
    # the condenser: a jacket around an inner tube with bulbs
    y0 = yc + r + 0.75
    y1 = y0 + 4.3
    j = 0.42
    water = "black!7" if sk.mono else "cyan!14"
    sk.area([(x - j, y0 + 0.45), (x + j, y0 + 0.45), (x + j, y1 - 0.45), (x - j, y1 - 0.45)], water, of="cooling_water")
    left, right = [(x - 0.17, y0 - 0.25), (x - 0.13, y0 + 0.4)], [(x + 0.17, y0 - 0.25), (x + 0.13, y0 + 0.4)]
    n = 5
    a, b = y0 + 0.55, y1 - 0.55
    for i in range(n * 12 + 1):
        t = i / (n * 12)
        w = 0.09 + 0.19 * abs(math.sin(math.pi * n * t))
        left.append((x - w, a + (b - a) * t))
        right.append((x + w, a + (b - a) * t))
    left += [(x - 0.13, y1 - 0.4), (x - 0.13, y1 + 0.25)]
    right += [(x + 0.13, y1 - 0.4), (x + 0.13, y1 + 0.25)]
    with part(*names_of("condenser")):
        sk.lumen(left + right[::-1])
    sk.wall(left, of="condenser")
    sk.wall(right, of="condenser")
    sk.wall([(x - 0.13, y0 + 0.3), (x - j, y0 + 0.5), (x - j, y1 - 0.5), (x - 0.13, y1 - 0.3)], of="condenser")
    sk.wall([(x + 0.13, y0 + 0.3), (x + j, y0 + 0.5), (x + j, y1 - 0.5), (x + 0.13, y1 - 0.3)], of="condenser")
    for side, yy, word in ((1, y0 + 0.8, "water in"), (-1, y1 - 0.8, "water out")):
        for d in (-0.08, 0.08):
            sk.wall([(x + side * j, yy + d), (x + side * (j + 0.45), yy + d)], of="condenser")
        ends = ((x + side * (j + 1.25), yy), (x + side * (j + 0.55), yy))
        sk.arrow_in(*(ends if word == "water in" else ends[::-1]), of=CALLED[word])
        sk.name_part(word, x + side * (j + 1.25), yy, "right" if side > 0 else "left")
    if sc.guard:
        sk.block(x - 0.2, y1 + 0.25, x + 0.2, y1 + 0.4, sk.tone("brown!50", "black!40"), of="drying_tube")
        sk.area([(x - 0.18, y1 + 0.5), (x + 0.18, y1 + 0.5), (x + 0.18, y1 + 1.1), (x - 0.18, y1 + 1.1)], "black!12", of="drying_tube")
        sk.wall([(x - 0.18, y1 + 1.3), (x - 0.18, y1 + 0.4), (x + 0.18, y1 + 0.4), (x + 0.18, y1 + 1.3)], of="drying_tube")
        sk.name_part("drying tube", x + 0.18, y1 + 0.85, "right")
    sx = x - 2.1
    sk.stand(sx, 0.0, y1 - 0.2, -1 if bath else -1)
    sk.clamp(sx, x - 0.24, yc + r + 0.45)
    sk.clamp(sx, x - j, y0 + 2.0)
    sk.name_part("reflux condenser", x + j, y0 + 2.6, "right")
    sk.name_part("round-bottom flask", x + r * 0.75, yc + r * 0.66, "right")
    sk.name_part("reaction mixture", x + 0.45, yc - 0.3, "right", content(sk, sc.contents) if sc.contents else "")
    sk.name_part("boiling chips", x + 0.2, yc - r + 0.12, "right")
    if bath:
        sk.name_part("water bath", x + 1.5, 2.0, "right")
        sk.name_part("hot plate", x + 1.35, 0.4, "right")
    else:
        sk.name_part("heating mantle", x + r + 0.42, yc - 1.0, "right")
        sk.name_part("lab jack", x + 0.9, 1.49, "right")
    sk.name_part("stand", sx, 3.4 if not bath else 2.4, "left")
    sk.name_part("clamp", sx + 0.9, y0 + 2.0, "left")


def distillation(sk: Apparatus, sc: s.DistillationSetup) -> None:
    x, r, yc = 2.6, 1.0, 3.0
    sk.jack(x, 0.0, 1.5)
    color = tint(sk, sc.contents_color, sc.contents, "yellow!30")
    sk.round_flask(x, yc, r, 0.55, 0.95, color)
    sk.mantle(x, yc, r)
    sk.chips(x, yc - r + 0.06)
    y = yc + r + 0.5
    if sc.column:
        top = y + 3.0
        w = 0.24
        for side in (-1, 1):
            pts = [(x + side * w, y - 0.05)]
            for i in range(7):
                q = y + 0.35 + i * 0.38
                pts += [(x + side * w, q), (x + side * 0.06, q - 0.12), (x + side * w, q + 0.12)]
            pts.append((x + side * w, top))
            sk.wall(pts, of="column")
        sk.name_part("Vigreux column", x - w, y + 1.6, "left")
    else:
        top = y + 0.35
        for side in (-1, 1):
            sk.wall([(x + side * 0.24, y - 0.05), (x + side * 0.24, top)], of="head")
    # the head, its thermometer, the sloping condenser
    slope = math.radians(-28)
    u, v = (math.cos(slope), math.sin(slope)), (-math.sin(slope), math.cos(slope))
    hx, hy = x + 0.24, top + 0.55

    def along(t: float, off: float) -> Point:
        return (hx + u[0] * t + v[0] * off, hy + u[1] * t + v[1] * off)

    sk.wall([(x - 0.24, top), (x - 0.24, top + 1.15), (x - 0.12, top + 1.25)], of="head")
    sk.wall([(x + 0.12, top + 1.25), (x + 0.24, top + 1.15), (x + 0.24, top + 0.68), along(0.55, 0.12)], of="head")
    sk.wall([(x + 0.24, top), (x + 0.24, top + 0.42), along(0.55, -0.12)], of="head")
    a, b, j = 0.75, 4.35, 0.34
    water = "black!7" if sk.mono else "cyan!14"
    sk.area([along(a, -j), along(b, -j), along(b, j), along(a, j)], water, note=False, of="cooling_water")
    with part(*names_of("condenser")):
        sk.lumen([along(0.5, -0.12), along(b + 0.6, -0.12), along(b + 0.6, 0.12), along(0.5, 0.12)])
    for side in (-1, 1):
        sk.wall([along(0.5, side * 0.12), along(b + 0.5, side * 0.12)], of="condenser")
        sk.wall([along(a - 0.15, side * 0.12), along(a, side * j), along(b, side * j), along(b + 0.15, side * 0.12)], of="condenser")
    # water enters at the bottom of the slope and leaves at its top
    for t, side, word in ((b - 0.45, -1, "water in"), (a + 0.45, 1, "water out")):
        p, q = along(t, side * j), along(t, side * (j + 0.42))
        d = (u[0] * 0.08, u[1] * 0.08)
        for z in (-1, 1):
            sk.wall([(p[0] + z * d[0], p[1] + z * d[1]), (q[0] + z * d[0], q[1] + z * d[1])], of="condenser")
        m0, m1 = along(t, side * (j + 1.1)), along(t, side * (j + 0.5))
        sk.arrow_in(*((m0, m1) if word == "water in" else (m1, m0)), of=CALLED[word])
        sk.name_part(word, m0[0], m0[1], "right" if word == "water out" else "left" if False else "right")
    # adapter and receiver
    e0, e1 = along(b + 0.5, 0.0), along(b + 0.95, 0.0)
    rx = e1[0] + 0.12
    ry = max(0.0, e1[1] - 3.0)
    sk.wall([along(b + 0.4, 0.17), along(b + 0.9, 0.17), (rx + 0.12, e1[1] - 0.35), (rx + 0.1, e1[1] - 0.95)], of="adapter")
    sk.wall([along(b + 0.4, -0.17), along(b + 0.8, -0.17), (rx - 0.12, e1[1] - 0.45), (rx - 0.1, e1[1] - 0.95)], of="adapter")
    dist = tint(sk, sc.distillate_color, sc.distillate, "cyan!16")
    oil = (0.18, "black!22" if sk.mono else (dist if sc.distillate_color else "yellow!55"), "oil")
    sk.cone(rx, ry, 1.7, 2.0, 0.55, "cyan!16" if sc.layers and not sk.mono else dist, second=oil if sc.layers else None,
            names=("receiver", "water" if sc.layers else "distillate"))
    if ry > 0.6:
        sk.jack(rx, 0.0, ry, 1.5)
    # the thermometer
    tx = x
    sk.block(tx - 0.045, top + 0.5, tx + 0.045, top + 2.9, "white", of="thermometer")
    sk.ball(tx, top + 0.45, 0.085, sk.tone("red!75!black", "black!70"), of="thermometer")
    high = top + 0.8 + 1.6 * ((sc.temperature if sc.temperature is not None else 60) + 10) / 260
    with part(*names_of("thermometer")):
        sk.line(sk.pts([(tx, top + 0.45), (tx, min(high, top + 2.75))]), f"{sk.tone('red!75!black', 'black!70')}, line width=1.2pt", register=False)
    sk.block(x - 0.14, top + 1.2, x + 0.14, top + 1.4, sk.tone("brown!50", "black!40"), of="stopper")
    if sc.temperature is not None:
        with part("labels", "temperature"):
            sk.place_text([((sk.P(tx + 0.15, top + 2.4)), "west")], sk.put(r"\theta", sc.temperature, r"^\circ\mathrm{C}"), "\\small")
    sx = x - 2.0
    sk.stand(sx, 0.0, yc + r + 2.4, -1)
    sk.clamp(sx, x - 0.24, yc + r + 0.32)
    sk.name_part("thermometer", tx - 0.045, top + 2.0, "left")
    sk.name_part("condenser", *along(2.4, j), "right")
    sk.name_part("round-bottom flask", x - r * 0.7, yc + r * 0.7, "left")
    sk.name_part("mixture", x - 0.4, yc - 0.3, "left", content(sk, sc.contents) if sc.contents else "")
    sk.name_part("boiling chips", x - 0.2, yc - r + 0.12, "left")
    sk.name_part("heating mantle", x - r - 0.42, yc - 1.2, "left")
    sk.name_part("lab jack", x - 0.9, 1.44, "left")
    sk.name_part("adapter", rx + 0.11, e1[1] - 0.6, "right")
    sk.name_part("receiver", rx + 0.45, ry + 1.0, "right")
    if sc.layers:
        sk.name_part("essential oil", rx + 0.35, ry + 0.64, "right", content(sk, sc.distillate) if sc.distillate else "")
        sk.name_part("water", rx + 0.5, ry + 0.25, "right")
    else:
        sk.name_part("distillate", rx + 0.5, ry + 0.25, "right", content(sk, sc.distillate) if sc.distillate else "")
    _ = e0


def filtration(sk: Apparatus, sc: s.FiltrationSetup) -> None:
    x = 3.0
    color = tint(sk, sc.filtrate_color, sc.filtrate, "cyan!14")
    sk.cone(x, 0.0, 2.3, 2.6, 0.75, color, names=("conical_flask", "filtrate"))
    y = 2.6
    paper = "black!5" if sk.mono else "yellow!12"
    top = y + 1.9
    sk.area([(x - 1.0, top - 0.25), (x, y + 0.62), (x + 1.0, top - 0.25)], paper, of="filter_paper")
    solid = tint(sk, sc.contents_color, sc.contents, "brown!40") if not sk.mono else "black!30"
    sk.area([(x - 0.42, y + 1.05), (x, y + 0.66), (x + 0.42, y + 1.05), (x + 0.2, y + 1.12), (x - 0.2, y + 1.1)], solid, of="residue")
    liquid = "black!9" if sk.mono else color
    sk.area([(x - 0.42, y + 1.05), (x - 0.75, y + 1.4), (x + 0.75, y + 1.4), (x + 0.42, y + 1.05), (x + 0.2, y + 1.12), (x - 0.2, y + 1.1)], liquid, note=False, of="solution")
    sk.level(x - 0.74, x + 0.74, y + 1.4, of="solution")
    with part(*names_of("filter_paper")):
        sk.line(sk.pts([(x - 1.0, top - 0.25), (x, y + 0.62), (x + 1.0, top - 0.25)]), "black!60, semithick, dashed")
    for side in (-1, 1):
        sk.wall([(x + side * 1.3, top), (x + side * 0.11, y + 0.5), (x + side * 0.1, y - 0.75), (x + side * 0.02, y - 0.95)][:4], of="funnel")
    for q in (1.25, 1.55):
        sk.ball(x, q, 0.045, sk.tone("cyan!60!black", "black!60"), of="drops")
    # the rod that guides the liquid
    sk.solid([(x - 0.28, y + 1.18), (x - 0.18, y + 1.22), (x + 1.5, y + 4.2), (x + 1.4, y + 4.25)], "white", of="glass_rod")
    sk.name_part("glass rod", x + 1.0, y + 3.35, "right")
    sk.name_part("funnel", x - 1.05, top - 0.38, "left")
    sk.name_part("filter paper", x + 0.8, y + 1.45, "right")
    sk.name_part("residue", x + 0.1, y + 0.9, "right", content(sk, sc.contents) if sc.contents else "")
    sk.name_part("conical flask", x - 0.7, 1.0, "left")
    sk.name_part("filtrate", x + 0.5, 0.4, "right", content(sk, sc.filtrate) if sc.filtrate else "")
    sk.stand(x - 2.3, 0.0, y + 3.6, -1)
    sk.clamp(x - 2.3, x - 0.9, y + 1.25, "ring")
    sk.name_part("stand", x - 2.3, y + 2.6, "left")
    sk.name_part("ring", x - 1.6, y + 1.25, "left")


def vacuum_filtration(sk: Apparatus, sc: s.VacuumFiltrationSetup) -> None:
    x = 2.6
    color = tint(sk, sc.filtrate_color, sc.filtrate, "cyan!14")
    sk.cone(x, 0.0, 2.6, 3.0, 0.85, color, neck=0.8, names=("vacuum_flask", "filtrate"))
    rubber = sk.tone("gray!75", "black!60")
    sk.solid([(x - 0.5, 3.18), (x + 0.5, 3.18), (x + 0.3, 2.7), (x - 0.3, 2.7)], rubber, of="rubber_cone")
    # the funnel
    y = 3.18
    for side in (-1, 1):
        sk.wall([(x + side * 0.16, y - 0.75), (x + side * 0.16, y + 0.15), (x + side * 0.95, y + 0.75), (x + side * 0.95, y + 1.75)], of="funnel")
    solid = tint(sk, sc.contents_color, sc.contents, "brown!40") if not sk.mono else "black!30"
    sk.area([(x - 0.93, y + 0.87), (x + 0.93, y + 0.87), (x + 0.93, y + 1.12), (x + 0.3, y + 1.2), (x - 0.4, y + 1.16), (x - 0.93, y + 1.1)], solid, of="residue")
    with part(*names_of("funnel")):
        sk.line(sk.pts([(x - 0.95, y + 0.75), (x + 0.95, y + 0.75)]), "black, thick, densely dotted")
    with part(*names_of("filter_paper")):
        sk.line(sk.pts([(x - 0.9, y + 0.83), (x + 0.9, y + 0.83)]), "black!65, very thick", register=False)
    for q in (1.35, 1.75, 2.1):
        sk.ball(x, q, 0.045, sk.tone("cyan!60!black", "black!60"), of="drops")
    # the side arm and the safety flask
    arm = 2.45
    if sc.trap:
        gx = x + 4.0
        sk.wall([(gx - 0.8, 1.9), (gx - 0.8, 0.0), (gx + 0.8, 0.0), (gx + 0.8, 1.9), (gx + 0.32, 2.35), (gx + 0.32, 2.6)], of="safety_flask")
        sk.wall([(gx - 0.8, 1.9), (gx - 0.32, 2.35), (gx - 0.32, 2.6)], of="safety_flask")
        sk.block(gx - 0.42, 2.5, gx + 0.42, 2.8, rubber, of="stopper")
        sk.hose([(x + 0.42, arm), (x + 1.5, arm), (x + 1.5, 3.5), (gx - 0.15, 3.5), (gx - 0.15, 0.6)], of="hose")
        sk.hose([(gx + 0.17, 1.9), (gx + 0.17, 3.2), (gx + 1.6, 3.2)], of="hose")
        end = (gx + 1.6, 3.2)
        sk.name_part("safety flask", gx + 0.8, 1.0, "right")
    else:
        sk.hose([(x + 0.42, arm), (x + 2.6, arm)], of="hose")
        end = (x + 2.6, arm)
    sk.arrow_in((end[0] + 0.1, end[1]), (end[0] + 0.8, end[1]), of="pump_arrow")
    sk.name_part("to the vacuum pump", end[0] + 0.8, end[1], "right")
    sk.name_part("Büchner funnel", x - 0.95, y + 1.4, "left")
    sk.name_part("filter paper", x - 0.8, y + 0.83, "left")
    sk.name_part("rubber cone", x - 0.42, 3.0, "left")
    sk.name_part("vacuum flask", x - 0.85, 1.3, "left")
    sk.name_part("filtrate", x - 0.6, 0.4, "left", content(sk, sc.filtrate) if sc.filtrate else "")
    sk.name_part("residue", x + 0.6, y + 1.0, "right", content(sk, sc.contents) if sc.contents else "")


def funnel_layers(sc: s.SeparatingFunnelSetup) -> List[s.Layer]:
    """The upper liquid, then the lower one."""
    a, b = sc.layers
    if a.density is not None and b.density is not None:
        if abs(a.density - b.density) < 1e-9:
            raise SpecError("two liquids of the same density do not settle in two layers")
        return sorted(sc.layers, key=lambda q: q.density or 0)
    return [a, b]


def separating_funnel(sk: Apparatus, sc: s.SeparatingFunnelSetup) -> None:
    x = 3.1
    upper, lower = funnel_layers(sc)
    sk.cup(x, 0.0, 1.9, 1.7, 0.0, "white")
    y0, y1 = 3.0, 6.3                              # the bulb
    half = lambda t: 0.1 + 0.95 * math.sin(math.pi * min(1.0, t ** 0.62)) ** 0.8 if 0 < t < 1 else 0.1  # noqa: E731
    prof = [(half(i / 60), y0 + (y1 - y0) * i / 60) for i in range(61)]
    cut, top = 0.42, 0.72
    greys = ("black!8", "black!24")
    for layer, lo, hi, default, k, name in ((lower, 0.0, cut, "cyan!22", 1, "layer_lower"), (upper, cut, top, "yellow!42", 0, "layer_upper")):
        a, b = y0 + (y1 - y0) * lo, y0 + (y1 - y0) * hi
        row = [(half(lo), a)] + [(w, y) for w, y in prof if a + 1e-9 < y < b - 1e-9] + [(half(hi), b)]
        color = greys[k] if sk.mono else tint(sk, layer.color, layer.name, default)
        sk.area([(x + w, y) for w, y in row] + [(x - w, y) for w, y in row[::-1]], color, of=name)
        w, y = row[-1]
        sk.level(x - w, x + w, y, of=name)
    low = greys[1] if sk.mono else tint(sk, lower.color, lower.name, "cyan!22")
    with part(*names_of("layer_lower")):
        sk.fill(sk.pts([(x - 0.09, y0 - 0.35), (x + 0.09, y0 - 0.35), (x + 0.1, y0 + 0.02), (x - 0.1, y0 + 0.02)]), low)
    for side in (-1, 1):
        sk.wall([(x + side * 0.24, y1 + 0.45), (x + side * 0.24, y1 + 0.1)] + [(x + side * w, y) for w, y in prof[58:0:-1]]
                + [(x + side * 0.09, y0), (x + side * 0.09, y0 - 1.35)], of="separating_funnel")
    c = sk.tone("blue!45", "black!50")
    sk.block(x - 0.16, y0 - 0.62, x + 0.16, y0 - 0.38, c, of="stopcock")
    sk.block(x + 0.16, y0 - 0.55, x + 0.55, y0 - 0.45, c, of="stopcock")
    sk.block(x - 0.28, y1 + 0.4, x + 0.28, y1 + 0.62, sk.tone("gray!45", "black!30"), of="stopper")
    sx = x - 2.1
    sk.stand(sx, 0.0, y1 + 0.6, -1)
    ring = y0 + 0.62
    w = half(0.62 / (y1 - y0))
    sk.clamp(sx, x - w, ring, "ring")
    sk.block(x + w, ring - 0.05, x + w + 0.15, ring + 0.05, sk.tone("gray!70", "black!55"), of="ring")
    sk.name_part("stopper", x + 0.28, y1 + 0.5, "right")
    sk.name_part("separating funnel", x + half(0.85), y0 + 0.85 * (y1 - y0), "right")

    def words(layer: s.Layer) -> str:
        text = content(sk, layer.name)
        if layer.density is not None and not sk.spec.qualitative:
            text += f" (${sk.n(layer.density)}\\,\\mathrm{{g/mL}}$)"
        return text

    hidden = sk.spec.statement
    sk.name_part("upper layer", x + 0.6, y0 + 0.57 * (y1 - y0), "right", "" if hidden else words(upper))
    sk.name_part("lower layer", x + 0.4, y0 + 0.24 * (y1 - y0), "right", "" if hidden else words(lower))
    sk.name_part("stopcock", x + 0.5, y0 - 0.5, "right")
    sk.name_part("beaker", x + 0.95, 1.0, "right")
    sk.name_part("stand", sx, 2.0, "left")
    sk.name_part("ring", sx + 0.8, ring, "left")


def gas_collection(sk: Apparatus, sc: s.GasCollectionSetup) -> None:
    x = 2.2
    color = tint(sk, sc.contents_color, sc.contents, "cyan!12")
    sk.cone(x, 0.0, 2.2, 2.7, 0.7, color, neck=0.9)
    for i, (a, b, turn) in enumerate(((-0.72, 0.09, 8), (-0.42, 0.1, -14), (-0.12, 0.08, 20), (0.2, 0.1, -6), (0.5, 0.08, 15), (0.76, 0.1, -10),
                                      (-0.55, 0.24, 25), (0.05, 0.24, -20), (0.38, 0.23, 5))):       # the pieces of the solid
        c_, s_ = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        sk.solid([(x + a + u * c_ - v * s_, b + u * s_ + v * c_) for u, v in ((-0.13, -0.05), (0.12, -0.06), (0.14, 0.04), (-0.1, 0.06))],
                 sk.tone("gray!55", "black!45"), of="solid")
    for a, b, r in ((-0.6, 0.42, 0.04), (-0.35, 0.33, 0.03), (-0.28, 0.58, 0.045), (0.02, 0.4, 0.035), (0.14, 0.62, 0.04), (0.42, 0.37, 0.03),
                    (0.36, 0.55, 0.045), (0.62, 0.45, 0.035), (-0.48, 0.63, 0.03)):
        sk.ball(x + a, b, r, "white", "black!70, very thin", of="bubbles")
    rubber = sk.tone("gray!75", "black!60")
    sk.solid([(x - 0.53, 2.85), (x + 0.53, 2.85), (x + 0.4, 2.5), (x - 0.4, 2.5)], rubber, of="stopper")
    exit_x = x + (0.22 if sc.funnel else 0.0)
    bx = x + 4.6
    water = "black!7" if sk.mono else "cyan!14"
    sk.area([(bx - 1.9, 0.0), (bx + 1.7, 0.0), (bx + 1.7, 1.45), (bx - 1.9, 1.45)], water, of="water")
    sk.level(bx - 1.9, bx + 1.7, 1.45, of="water")
    sk.wall([(bx - 1.9, 1.95), (bx - 1.9, 0.0), (bx + 1.7, 0.0), (bx + 1.7, 1.95)], of="trough")
    # the cylinder, upside down
    cx, w, c0, c1 = bx + 0.35, 0.42, 0.62, 5.3
    share = (sc.volume if sc.volume is not None else 40.0) / 100
    scale0 = c1 - 0.1
    lv = scale0 - share * 3.9
    sk.area([(cx - w, c0), (cx + w, c0), (cx + w, lv), (cx - w, lv)], water, of="water")
    sk.level(cx - w, cx + w, lv, of="water")
    sk.wall([(cx - w - 0.08, c0), (cx - w, c0 + 0.1), (cx - w, c1), (cx + w, c1), (cx + w, c0 + 0.1), (cx + w + 0.08, c0)], of="cylinder")
    sk.block(cx - 0.6, c1, cx + 0.6, c1 + 0.12, sk.tone("cyan!20", "black!10"), of="cylinder")
    for i in range(0, 11):
        y = scale0 - i * 0.39
        with part("graduations"):
            sk.line(sk.pts([(cx + w, y), (cx + w - (0.22 if i % 5 == 0 else 0.12), y)]), "black!70, very thin", register=False)
        if i % 5 == 0 and i and sk.k > 0.7:
            with part(*names_of("graduation_values")):
                sk.put_text(sk.P(cx + w + 0.06, y), f"${10 * i}$", "west", "\\tiny")
    sk.hose([(exit_x, 2.2), (exit_x, 3.6), (bx - 1.25, 3.6), (bx - 1.25, 0.3), (cx - 0.05, 0.3), (cx - 0.05, 0.72)], 0.15, of="delivery_tube")
    for i in range(7):
        sk.ball(cx - 0.05 + 0.1 * math.sin(2.2 * i), 0.95 + i * max(0.1, (lv - 1.1) / 7), 0.05, "white", "black!70, very thin", of="bubbles")
    if sc.funnel:
        fx = x - 0.22
        top = 5.3
        sk.area([(fx - 0.35, 4.15), (fx + 0.35, 4.15), (fx + 0.35, 4.9), (fx - 0.35, 4.9)], tint(sk, None, sc.funnel, "cyan!16"), of="solution_funnel")
        sk.level(fx - 0.35, fx + 0.35, 4.9, of="solution_funnel")
        for side in (-1, 1):
            sk.wall([(fx + side * 0.35, top), (fx + side * 0.35, 4.1), (fx + side * 0.07, 3.85), (fx + side * 0.07, 2.1)], of="dropping_funnel")
        c = sk.tone("blue!45", "black!50")
        sk.block(fx - 0.12, 3.5, fx + 0.12, 3.68, c, of="stopcock")
        sk.block(fx - 0.42, 3.55, fx - 0.12, 3.63, c, of="stopcock")
        sk.name_part("dropping funnel", fx - 0.35, 5.1, "left")
        sk.name_part("", fx - 0.2, 4.5, "left", content(sk, sc.funnel), of="solution_funnel")
        sk.name_part("stopcock", fx - 0.35, 3.59, "left")
    sk.name_part("stopper", x - 0.45, 2.7, "left")
    sk.name_part("conical flask", x - 0.75, 1.1, "left")
    sk.name_part("reaction mixture", x - 0.6, 0.35, "left", content(sk, sc.contents) if sc.contents else "")
    sk.name_part("delivery tube", bx - 1.17, 2.9, "right" if False else "left")
    sk.name_part("graduated cylinder", cx + w, 2.4, "right")
    gas = content(sk, sc.gas) if sc.gas else ""
    if sc.volume is not None and not sk.spec.qualitative and gas:
        gas += f" ({sk.put('V', sc.volume, sk.spec.millilitre)})"
    sk.name_part("gas", cx + 0.15, scale0 - max(0.2, share * 3.9 * 0.5), "right", gas)
    sk.name_part("water trough", bx + 1.7, 1.75, "right")
    sk.name_part("water", bx + 1.2, 0.7, "right")


def dilution_values(sc: s.DilutionSetup) -> Dict[str, Any]:
    names = ["stock", "concentration", "volume", "pipette"]
    v = {n: getattr(sc, n) for n in names}
    missing = [n for n in names if v[n] is None]
    if len(missing) > 1:
        return {**v, "computed": None, "missing": missing}
    if missing:
        n = missing[0]
        v[n] = {"stock": lambda: v["concentration"] * v["volume"] / v["pipette"], "concentration": lambda: v["stock"] * v["pipette"] / v["volume"],
                "volume": lambda: v["stock"] * v["pipette"] / v["concentration"], "pipette": lambda: v["concentration"] * v["volume"] / v["stock"]}[n]()
    elif abs(v["stock"] * v["pipette"] - v["concentration"] * v["volume"]) > 0.01 * v["concentration"] * v["volume"]:
        raise SpecError("The data disagree: C0 V0 is not C1 V1. Give three of 'stock', 'concentration', 'volume' and 'pipette'.")
    if v["concentration"] >= v["stock"]:
        raise SpecError("a dilution lowers the concentration: 'concentration' must be below 'stock'")
    return {**v, "computed": missing[0] if missing else None, "missing": []}


def dilution(sk: Apparatus, sc: s.DilutionSetup) -> None:
    v = dilution_values(sc)
    strong = tint(sk, sc.contents_color, sc.species, "cyan!30") if not sk.mono else "black!30"
    pale = strong
    if not sk.mono:
        base, _, lev = strong.partition("!")
        pale = f"{base}!{max(6, int((lev.split('!')[0] or '30')) // 3)}" if lev and "!" not in lev else strong
    else:
        pale = "black!9"

    def flask(x: float, fill: float, color: str, liquid: str) -> None:
        """A volumetric flask; ``fill`` 1 is the mark."""
        r, n, top, mark = 0.95, 0.15, 4.3, 3.45
        yc = 0.92
        a0 = math.asin(n / r)
        body = [(x + r * math.sin(t), yc + r * math.cos(t)) for t in [a0 + (2.55 - a0) * i / 24 for i in range(25)]]
        floor = body[-1][1]
        shape = [(x + n, top)] + body + [(2 * x - p, q) for p, q in body[::-1]] + [(x - n, top)]
        if fill > 0:
            lv = floor + (yc + 0.9 * r - floor) * fill if fill < 1 else mark
            pts = [(x + n, lv)] + body if fill >= 1 else [p for p in body if p[1] <= lv]
            if fill < 1:
                w = math.sqrt(max(r * r - (lv - yc) ** 2, 0))
                pts = [(x + w, lv)] + pts
            sk.area(pts + [(2 * x - p, q) for p, q in pts[::-1]], color, note=False, of=liquid)
            sk.level(2 * x - pts[0][0], pts[0][0], lv, of=liquid)
        sk.wall(shape, of="volumetric_flask")
        with part(*names_of("mark")):
            sk.line(sk.pts([(x - n - 0.07, mark), (x + n + 0.07, mark)]), f"{sk.color('path')}, semithick", register=False)

    def pipette(x: float, y: float, full: bool) -> None:
        for side in (-1, 1):
            sk.wall([(x + side * 0.02, y), (x + side * 0.06, y + 0.5), (x + side * 0.06, y + 1.1), (x + side * 0.2, y + 1.3), (x + side * 0.2, y + 2.1),
                     (x + side * 0.06, y + 2.3), (x + side * 0.06, y + 3.3)], of="pipette")
        if full:
            with part(*names_of("solution")):
                sk.fill(sk.pts([(x - 0.05, y + 0.45), (x + 0.05, y + 0.45), (x + 0.05, y + 1.1), (x + 0.19, y + 1.3), (x + 0.19, y + 2.1), (x + 0.05, y + 2.3),
                                (x + 0.05, y + 2.7), (x - 0.05, y + 2.7), (x - 0.05, y + 2.3), (x - 0.19, y + 2.1), (x - 0.19, y + 1.3), (x - 0.05, y + 1.1)]), strong)
        sk.solid([(x - 0.12, y + 3.3), (x + 0.12, y + 3.3), (x + 0.22, y + 3.75), (x, y + 4.0), (x - 0.22, y + 3.75)], sk.tone("orange!55", "black!35"), of="pipette_bulb")

    step = 3.5
    sk.cup(1.0, 0.0, 1.7, 1.5, 0.95, strong, ("beaker", "solution"))
    pipette(1.15, 0.35, True)
    flask(1.0 + step, 0.0, strong, "solution")
    pipette(1.0 + step, 1.9, True)
    flask(1.0 + 2 * step, 0.72, pale, "solution_diluted")
    flask(1.0 + 3 * step, 1.0, pale, "solution_diluted")
    # a wash bottle pours water in the third step
    wx = 1.0 + 2 * step
    with part(*names_of("wash_bottle")):
        sk.line(sk.pts(_rounded([(wx - 0.02, 4.4), (wx - 0.02, 4.75), (wx - 0.9, 4.75)], 0.25)), "black!75, line width=1.6pt")
    sk.arrow_in((wx - 0.75, 5.05), (wx - 0.1, 5.05), of="pour_arrow")
    with part(*names_of("pour_arrow")):
        sk.place_text([(sk.P(wx - 0.42, 5.12), "south")], sk.t("water"), "\\footnotesize")
    words = ["take", "pour into the flask", "add water, shake", "fill to the mark, mix"]
    spec = sk.spec
    for i, word in enumerate(words):
        x = 1.0 + i * step
        text = sk.t(word)
        if i == 0:
            text = f"{sk.t('take')} {sk.put('V_0', v['pipette'], spec.millilitre) if not (spec.statement and v['computed'] == 'pipette') else '$V_0$'}"
        with part("labels", "step_texts", f"step_{i + 1}"):
            text = write_label(text, {k: v for k, v in current(kind="text").items() if k in ("show", "label", "write")})
        if not text:
            continue
        lines = [rf"\textbf{{{i + 1}.}} {text}"]
        width = 3.2 * sk.k
        if label_size(lines[0])[0] > width:
            parts = re.findall(r"\$[^$]*\$|[^ $]+", text)         # a formula stays in one piece
            lines, row = [], rf"\textbf{{{i + 1}.}}"
            for q in parts:
                if label_size(row + " " + q)[0] > width:
                    lines.append(row)
                    row = q
                else:
                    row += " " + q
            lines.append(row)
        y = -physical(0.25)
        for row in lines:
            with part("labels", "step_texts", f"step_{i + 1}"):
                sk.put_text((sk.P(x, 0)[0], y), Ready(row), "north", "\\small")
            y -= label_size(row)[1] + physical(0.06)
    if spec.parts != "none":
        with part(*names_of("mark"), "labels", "part_names", "mark"):
            sk.place_text([(sk.P(1.0 + 3 * step + 0.3, 3.45), "west")], sk.t("mark"), "\\footnotesize")
    items = [f"${chem(sc.species)}$" if sc.species else ""]
    symbols = {"stock": ("C_0", spec.molar), "concentration": ("C_1", spec.molar), "volume": ("V_1", spec.millilitre), "pipette": ("V_0", spec.millilitre)}
    for n, (symbol, unit) in symbols.items():
        if v[n] is None:
            continue
        if n == v["computed"]:
            sk.answer(symbol, v[n], unit)
            if spec.statement:
                items.append(f"${symbol} = \\,?$")
        else:
            items.append(sk.put(symbol, v[n], unit))
    sk.data(*items)


def calorimeter(sk: Apparatus, sc: s.CalorimeterSetup) -> None:
    c, high, floor, lv = 2.6, 3.7, 0.75, 2.75
    wool = sk.tone("gray!30", "black!15")
    sk.solid([(0.3, high), (0.3, 0.0), (4.9, 0.0), (4.9, high), (4.55, high), (4.55, 0.35), (0.65, 0.35), (0.65, high)], wool, of="calorimeter")
    if not sk.gone("inner_vessel"):
        sk.area([(0.95, floor), (4.25, floor), (4.25, lv), (0.95, lv)], tint(sk, sc.contents_color, sc.contents, "cyan!14"), of="solution")
        sk.level(0.95, 4.25, lv, of="solution")
        sk.wall([(0.95, high), (0.95, floor), (4.25, floor), (4.25, high)], of="inner_vessel")
        for q in (1.5, 3.7):                                                              # the blocks that carry it
            sk.block(q - 0.15, 0.35, q + 0.15, floor, sk.tone("gray!60", "black!40"), of="inner_vessel")
    sk.block(0.15, high, 5.05, high + 0.25, sk.tone("gray!55", "black!35"), of="lid")
    if sc.body:
        sk.block(c - 0.45, floor, c + 0.45, floor + 0.75, sk.tone("orange!55!brown", "black!45"), of="solid")
        sk.name_part("", c + 0.3, floor + 0.3, "right", content(sk, sc.body), of="solid")
    tx = 1.5
    sk.block(tx - 0.07, floor + 0.55, tx + 0.07, high + 2.6, "white", of="thermometer")
    sk.ball(tx, floor + 0.5, 0.12, sk.tone("red!75!black", "black!70"), of="thermometer")
    with part(*names_of("thermometer")):
        sk.line(sk.pts([(tx, floor + 0.5), (tx, high + 1.3)]), sk.tone("red!75!black", "black!70") + ", line width=1pt", register=False)
        for i in range(9):
            y = high + 0.5 + 0.22 * i
            sk.line(sk.pts([(tx + 0.07, y), (tx - (0.0 if i % 4 else 0.04), y)]), "black!70, very thin", register=False)
    told = "" if sc.temperature is None else f"{sk.t('thermometer')} (${sc.temperature:g}".replace(".", "{,}" if sk.spec.comma else ".") + r"\,^\circ\mathrm{C}$)"
    sk.name_part("thermometer", tx - 0.07, high + 1.9, "left", told)
    if sc.stirrer:
        x = 3.75
        sk.wall([(x, high + 1.7), (x, floor + 0.25)], style="black!75, line width=1.5pt", of="stirrer")
        sk.wall([(x - 0.35, floor + 0.25), (x + 0.35, floor + 0.25)], style="black!75, line width=2.2pt", of="stirrer")
        sk.ball(x, high + 1.75, 0.13, sk.tone("black!75", "black!75"), of="stirrer")
        sk.name_part("stirrer", x, high + 1.2, "right")
    if sc.resistor:
        a, b, y = 2.15, 3.05, floor + 1.15
        zig = [(a, high + 0.9), (a, y)] + [(a + (b - a) * i / 8, y + (0.13 if i % 2 else -0.13)) for i in range(1, 8)] + [(b, y), (b, high + 0.9)]
        sk.wall(zig, style=sk.tone("red!70!black", "black!80") + ", line width=1.1pt", of="heating_resistor")
        for q in (a, b):
            sk.ball(q, high + 0.95, 0.07, "white", "black, thin", of="heating_resistor")
        sk.name_part("heating resistor", b, high + 0.65, "right")
    sk.name_part("lid", 0.3, high + 0.12, "left")
    sk.name_part("calorimeter", 0.45, 1.9, "left")
    sk.name_part("inner vessel", 4.25, high - 0.4, "right")
    sk.name_part("water", 3.9 if not sc.body else 1.2, 2.2, "right" if not sc.body else "left", content(sk, sc.contents) if sc.contents else "", of="solution")


DRAW: Dict[str, Tuple[Draw, float, float]] = {     # drawing, natural width of the glassware, room for the names (cm)
    "titration": (titration, 6.2, 5.6), "reflux": (reflux, 4.8, 5.8), "distillation": (distillation, 9.0, 6.0), "filtration": (filtration, 5.0, 5.0),
    "vacuum_filtration": (vacuum_filtration, 8.5, 5.6), "separating_funnel": (separating_funnel, 4.6, 5.4),
    "gas_collection": (gas_collection, 7.7, 5.6), "dilution": (dilution, 12.6, 0.0),
    "calorimeter": (calorimeter, 5.2, 5.8),
}


@register
class LabApparatusTool(BaseTool):
    name = "lab_apparatus"
    reads_tikz = True
    aliases = ("laboratory_setup", "lab_setup", "glassware", "titration_setup", "reflux_setup", "distillation", "montage")
    domain = "chemistry"
    layout_strategy = "width"
    layout_clear_labels = True
    layout_width_field = "width"
    summary = ("Laboratory assemblies in section, their parts named or numbered: titration with a burette and a meter, heating under "
               "reflux, simple and fractional distillation, filtration, separating funnel, collection of a gas, steps of a dilution, calorimeter.")
    spec_model = s.LabApparatusSpec

    def draw_apparatus(self, spec: s.LabApparatusSpec) -> Tuple[Apparatus, Dict[int, str]]:
        draw, natural, names = DRAW[spec.scene.type]
        from ...drafting.scales import text_factor

        room = names * text_factor() if spec.parts == "names" else 1.2 * text_factor() if spec.parts == "numbers" and names else 0.0
        k = min(1.5, max(0.42, (spec.width - room) / natural))
        sk = Apparatus(spec, k)
        with facing("mirror" if spec.mirror else ""):
            draw(sk, spec.scene)
            key = sk.finish()
        if spec.mirror:
            turn(sk, "mirror")
        if key and spec.results and not spec.statement:
            sk.results = [rf"\textbf{{{n}}}~{word}" for n, word in key.items()] + sk.results
        return sk, key

    def to_tikz(self, spec: s.LabApparatusSpec) -> str:
        return self.draw_apparatus(spec)[0].done()

    def facts(self, spec: s.LabApparatusSpec) -> Dict[str, Any]:
        sc = spec.scene
        out: Dict[str, Any] = {"assembly": sc.type}
        sk, key = self.draw_apparatus(spec)
        if key:
            back = {sk.t(w): w for w in WORDS}
            out["key"] = {str(n): back.get(word, word) if spec.language == "en" else WORDS.get(back.get(word, ""), word) for n, word in key.items()}
        if sc.type == "separating_funnel":
            upper, lower = funnel_layers(sc)
            out["upper_layer"], out["lower_layer"] = upper.name, lower.name
        if sc.type == "dilution":
            v = dilution_values(sc)
            out.update({f"{n}_{'mL' if n in ('volume', 'pipette') else 'mol_L'}": sig(v[n]) for n in ("stock", "concentration", "volume", "pipette")
                        if v[n] is not None})
            if v["computed"]:
                out["computed"] = v["computed"]
            if not v["missing"]:
                out["dilution_factor"] = sig(v["stock"] / v["concentration"])
        return out
