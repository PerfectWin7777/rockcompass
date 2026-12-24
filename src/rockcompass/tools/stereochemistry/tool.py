"""The ``stereochemistry`` tool: perspective, Fischer and Newman projections, double bonds and chairs.

Ranks and configurations come from :mod:`.engine`; this module places and draws.
"""

import itertools
import math
from typing import Any, Dict, List, Optional, Sequence, Tuple

from ...drafting.scales import physical
from ...registry import register
from ...style import current, label_font, part, wanted
from .._base import BaseTool
from .._chem import LabSketch, chem, cross
from .._physics import SMALL_TIP, TIP, Graph, factor, label_size
from . import engine as e
from . import schema as s

Point = Tuple[float, float]
WORDS = {
    "mirror": "miroir", "eclipsed": "éclipsée", "staggered": "décalée", "gauche": "décalée gauche", "anti": "décalée anti",
    "enantiomers": "énantiomères", "meso": "méso", "axial": "axial", "equatorial": "équatorial", "more stable": "plus stable",
    "same molecule": "même molécule", "achiral": "achiral", "front": "avant", "back": "arrière",
    "lactic acid": "acide lactique", "malic acid": "acide malique", "mandelic acid": "acide mandélique", "tartaric acid": "acide tartrique",
    "butan-2-ol": "butan-2-ol", "2-bromobutane": "2-bromobutane", "2-chlorobutane": "2-chlorobutane", "glyceraldehyde": "glycéraldéhyde",
    "1-phenylethanol": "1-phényléthanol", "ibuprofen": "ibuprofène", "2-aminobutane": "butan-2-amine", "aspartic acid": "acide aspartique",
    "glutamic acid": "acide glutamique", "erythrose": "érythrose", "threonine": "thréonine", "cysteine": "cystéine", "serine": "sérine",
    "phenylalanine": "phénylalanine", "methionine": "méthionine", "deoxyribose": "désoxyribose",
}
SPACE = {"up": (0.0, 1.0, 0.0), "left": (-0.943, -0.333, 0.0), "front": (0.471, -0.333, 0.816), "back": (0.471, -0.333, -0.816)}
PLACES = ("up", "left", "front", "back")
#: Where each bond goes on the paper: a direction in degrees.
PAPER = {"up": 90.0, "left": 200.0, "front": 308.0, "back": 345.0}


def unit(a: float) -> Point:
    return math.cos(math.radians(a)), math.sin(math.radians(a))


class Shape(LabSketch):
    """A sketch of a molecule: bonds in the plane, to the front and to the back, groups at their ends."""

    def __init__(self, spec: s.StereochemistrySpec, k: float) -> None:
        super().__init__(spec, WORDS)
        self.k = k

    def bond(self, a: Point, b: Point, register: bool = True, of: str = "bond", side: str = "") -> None:
        with part("bonds", side, of):
            self.line([a, b], "black, line width=0.9pt, line cap=round", register=register)

    def wedge(self, a: Point, b: Point) -> None:
        """A bond that comes to the reader."""
        with part("bonds", "wedge"):
            self._wedge(a, b)

    def _wedge(self, a: Point, b: Point) -> None:
        look = current()                                     # a wedge has no line: its width is that of its end
        n = self._across(a, b, 0.085 * self.k * factor() * max(1.0, look.get("width", 0.9) / 0.9) ** 0.5)
        self.raw(rf"\fill[black] ({a[0]:.3f},{a[1]:.3f}) -- ({b[0] + n[0]:.3f},{b[1] + n[1]:.3f}) -- ({b[0] - n[0]:.3f},{b[1] - n[1]:.3f}) -- cycle;")
        self.reserve((min(a[0], b[0]), min(a[1], b[1])), (max(a[0], b[0]), max(a[1], b[1])))

    def hashed(self, a: Point, b: Point) -> None:
        """A bond that goes behind the page."""
        with part("bonds", "hashed_bond"):
            self._hashed(a, b)

    def _hashed(self, a: Point, b: Point) -> None:
        count = current().get("count", 7)
        for i in range(1, count + 1):
            t = i / count
            p = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
            n = self._across(a, b, (0.02 + 0.075 * t) * self.k * factor())
            self.line([(p[0] + n[0], p[1] + n[1]), (p[0] - n[0], p[1] - n[1])], "black, line width=0.9pt", register=i == count)

    @staticmethod
    def _across(a: Point, b: Point, w: float) -> Point:
        d = math.dist(a, b) or 1.0
        return -(b[1] - a[1]) / d * w, (b[0] - a[0]) / d * w

    def group(self, p: Point, angle: float, g: e.Group, rank: Optional[int] = None, role: str = "black", font: str = "\\small",
              of: str = "", side: str = "") -> None:
        """A group at the end of a bond that arrives with ``angle``, its bonded atom at the bond; ``of``: a name of its place."""
        dx, dy = unit(angle)
        gap = physical(0.07)
        color = self._text_color(role)
        if dx < -0.35:
            text, anchor = f"${chem(e.left_side(g.name))}$", "east"
            q = (p[0] - gap, p[1] + dy * 0.05)
        elif dx > 0.35:
            text, anchor = f"${chem(g.name)}$", "west"
            q = (p[0] + gap, p[1] + dy * 0.05)
        else:
            text = f"${chem(g.name)}$"
            first = label_size(f"$\\mathrm{{{g.name[0]}}}$", font)[0] if g.name[0] != "(" else label_size(text, font)[0]
            anchor = "south west" if dy > 0 else "north west"
            q = (p[0] - first / 2, p[1] + (gap if dy > 0 else -gap))
        with part("atoms", "groups", side, of, f"group_{g.name}"):
            self.put_text(q, text, anchor, font, 0.0, color)
            look = current(kind="text")
        if rank is not None:
            w, h = label_size(text, label_font(font, look))
            w *= 1.08 if look.get("label_bold") else 1.0
            r = physical(0.15)
            with part("marks", "priority_badges", f"priority_{rank}"):
                scale = factor()
            if anchor == "east":
                c = (q[0] - w - r * scale - 0.04, q[1])
            elif anchor == "west":
                c = (q[0] + w + r * scale + 0.04, q[1])
            else:
                c = (q[0] + w + r * scale + 0.04, q[1] + (h / 2 if dy > 0 else -h / 2))
            self.badge(c, str(rank))

    def badge(self, c: Point, text: str) -> None:
        """A number in a circle."""
        color = self.color("path")
        with part("marks", "priority_badges", f"priority_{text}"):
            r = physical(0.15) * factor()
            self.raw(rf"\draw[{color}, thin] ({c[0]:.3f},{c[1]:.3f}) circle ({r:.3f});")
            self.put_text(c, text, "center", "\\scriptsize", 0.0, f"text={color}" if color != "black" else "")

    def turn(self, c: Point, r: float, a0: float, a1: float, role: str = "second", of: str = "rotation_arrow") -> None:
        """An arrow around a point, from ``a0`` to ``a1`` degrees."""
        n = max(8, int(abs(a1 - a0) / 6))
        pts = [(c[0] + r * unit(a0 + (a1 - a0) * i / n)[0], c[1] + r * unit(a0 + (a1 - a0) * i / n)[1]) for i in range(n + 1)]
        with part("marks", of):
            self.line(pts, f"{self.color(role)}, semithick, -{{{TIP}}}", register=False)

    def caption(self, x: float, y: float, text: str, role: str = "black", font: str = "\\small", of: Sequence[str] = ("molecule_name",)) -> float:
        """A line of text centred at ``x``; returns its bottom."""
        if text:
            with part("labels", *of):
                look = current(kind="text")
                if look.get("show") is False or look.get("label") is False:
                    self.put_text((x, y), text, "north", font)               # noted, not written
                    return y
                self.put_text((x, y), text, "north", font, 0.0, self._text_color(role))
            y -= label_size(text, label_font(font, look))[1] + physical(0.07)
        return y

    def mirror_line(self, x: float, y0: float, y1: float) -> None:
        with part("marks", "mirror"):
            self.segment((x, y0), (x, y1), f"{self.color('help')}, thin, dashed", register=False)
            with part("mirror_name"):
                self.put_text((x, y1 + physical(0.05)), self.t("mirror"), "south", "\\footnotesize", 0.0, self._text_color("help"))


def molecule_name(sk: Shape, name: Optional[str], prefix: str) -> str:
    """``(R)-lactic acid``, ``acide (R)-lactique``; the name alone without a prefix."""
    if not name:
        return ""
    word = name.replace("_", "-") if name[0].isdigit() or name.startswith("butan") else name.replace("_", " ")
    fr = sk.spec.language == "fr"
    word = WORDS.get(word, word) if fr else word
    if prefix:
        if fr and word.startswith("acide "):
            return sk.t(f"acide {prefix}-{word[6:]}")
        return sk.t(f"{prefix}-{word}")
    return sk.t(word)


# -- a carbon in perspective ---------------------------------------------------------------------

def arrange(sc: s.CenterScene) -> Tuple[List[e.Group], List[int], Optional[str]]:
    """The groups in the places up, left, front and back, their ranks, and the configuration."""
    found, name, wanted = sc.checked()
    rank = e.priorities(found)
    places = [SPACE[p] for p in PLACES]
    if wanted in ("D", "L"):
        if name in e.AMINO and name != "glycine":
            fischer = [found[0], e.read_group("NH2"), e.read_group("H"), found[1]]            # L: NH2 at the left
        elif name == "glyceraldehyde":
            fischer = [found[0], e.read_group("OH"), e.read_group("H"), found[1]]
        elif name == "lactic_acid":
            fischer = [found[0], e.read_group("OH"), e.read_group("H"), found[1]]
        else:
            raise s.SpecError("'D' and 'L' name amino acids, sugars and glyceraldehyde: give 'R' or 'S'")
        low = e.handedness((e.UP, e.LEFT, e.RIGHT, e.DOWN), e.priorities(fischer))
        wanted = low if wanted == "L" else {"R": "S", "S": "R"}[low or "R"]
    if sc.groups and (wanted or sc.show_rotation) and len(set(rank)) == 4 and rank[3] != 4:         # the last group goes to the back
        i = rank.index(4)
        found[i], found[3], rank[i], rank[3] = found[3], found[i], rank[3], rank[i]
    now = e.handedness(places, rank)
    if wanted and now is None:
        same = next(g.name for i, g in enumerate(found) if rank.count(rank[i]) > 1)
        raise s.SpecError(f"two groups are the same ({same}): this carbon is not asymmetric and has no configuration")
    if wanted and now != wanted:                                  # exchange the two groups in the plane
        found, rank = [found[1], found[0], *found[2:]], [rank[1], rank[0], *rank[2:]]
        now = wanted
    if sc.wedge == "left":                                        # seen from the other side: the drawing is reversed and two groups change places
        found, rank = [found[0], found[2], found[1], found[3]], [rank[0], rank[2], rank[1], rank[3]]
    return found, rank, now


def draw_center(spec: s.StereochemistrySpec) -> Shape:
    sc = spec.scene
    found, rank, hand = arrange(sc)
    _, name, asked = sc.checked()
    asked = asked if asked in ("D", "L") else ""
    natural = 5.2 if not sc.pair else 10.5
    k = min(1.5, max(0.75, spec.width / natural))
    sk = Shape(spec, k)
    length = 1.15 * k
    numbers = wanted("priority_badge", sc.show_priorities, "marks") and not spec.statement and len(set(rank)) == 4
    named = wanted("configuration", sc.show_configuration, "labels") and not spec.statement
    other = sc.wedge == "left"
    boxes = []

    def one(cx: float, flip: bool) -> None:
        start = len(sk.labels)
        for p, g, r in zip(PLACES, found, rank):
            a = 180.0 - PAPER[p] if flip else PAPER[p]
            u = unit(a)
            q = (cx + length * u[0], length * u[1])
            {"up": sk.bond, "left": sk.bond, "front": sk.wedge, "back": sk.hashed}[p]((cx, 0.0), q)
            sk.group(q, a, g, r if numbers else None, of=f"group_{p}")
        if wanted("rotation_arrow", sc.show_rotation, "marks") and not spec.statement and len(set(rank)) == 4 and rank[3] == 4:
            by = sorted(range(3), key=lambda i: rank[i])
            t = [(180.0 - PAPER[PLACES[i]] if flip else PAPER[PLACES[i]]) % 360 for i in by]
            way = -1 if (hand == "R") == (flip == other) else 1            # the copy in the mirror turns the other way
            a1 = t[0] + way * ((way * (t[2] - t[0])) % 360)
            sk.turn((cx, 0.0), 0.56 * length, t[0] + way * 9, a1 - way * 9)
        boxes.append([b for _, b in sk.labels[start:]])

    def edge(k_: int, side: int) -> float:
        values = [b.x1 if side > 0 else b.x0 for b in boxes[k_]] or [side * length]
        return max(values) if side > 0 else min(values)

    one(0.0, other)
    centres = [0.0]
    r_ = physical(0.4) if numbers else 0.0
    if sc.pair:
        far = edge(0, 1) + r_ + 0.45 * k
        sk.mirror_line(far, -0.95 * length, 1.25 * length)
        one(2 * far, not other)
        centres.append(2 * far)
    low = sk.bounds().y0 - physical(0.12)
    for i, cx in enumerate(centres):
        h = hand if i == 0 else {"R": "S", "S": "R"}.get(hand or "")
        shown = f"({h})" if h and named else ""
        series = "" if not shown else asked if i == 0 else {"D": "L", "L": "D"}.get(asked, "")
        if sc.label:
            text = f"{shown} {sk.t(sc.label)}".strip() if not sc.label.startswith("$") else sk.name(sc.label)
        else:
            text = molecule_name(sk, name, series or shown) or shown
        alone = shown and not name and not sc.label
        y = sk.caption(cx, low, text, "path" if alone else "black",
                       of=("configurations", "configuration") if alone else ("configurations", "molecule_name") if shown else ("molecule_name",))
        if series and not sc.label:
            sk.caption(cx, y, shown, "path", of=("configurations", "configuration"))
    return sk


def facts_center(spec: s.StereochemistrySpec) -> Dict[str, Any]:
    found, rank, hand = arrange(spec.scene)
    places = PLACES if spec.scene.wedge == "right" else ("up", "right", "front", "back")
    out: Dict[str, Any] = {"groups": {p: g.name for p, g in zip(places, found)}, "configuration": hand or "none: two groups are the same",
                           "chiral": hand is not None}
    if len(set(rank)) == 4:
        out["priorities"] = [g.name for _, g in sorted(zip(rank, found), key=lambda q: q[0])]
    if spec.scene.pair and hand:
        out["mirror_image"] = {"R": "S", "S": "R"}[hand]
        out["relation"] = "enantiomers"
    elif spec.scene.pair:
        out["relation"] = "the same molecule"
    return out


# -- Fischer ---------------------------------------------------------------------------------------

def isomers(top: e.Group, carbons: List[e.Centre], bottom: e.Group) -> List[Tuple[List[e.Centre], str]]:
    """Every stereoisomer once, enantiomers side by side, the meso forms last; each with '', 'pair' or 'meso'."""
    reads = e.read_chain(top, carbons, bottom)
    free = [i for i, c in enumerate(carbons) if not c.carbonyl and len(set(reads[i].rank)) > 2 and c.left != c.right]
    if len(free) > 4:
        raise s.SpecError(f"{len(free)} asymmetric carbons give {2 ** len(free)} isomers: four carbons at most are drawn")
    seen: List[List[e.Centre]] = []
    pairs: List[Tuple[List[e.Centre], str]] = []
    meso: List[Tuple[List[e.Centre], str]] = []
    for flips in itertools.product((False, True), repeat=len(free)):
        now = [e.Centre(c.right, c.left, c.carbonyl) if i in free and flips[free.index(i)] else c for i, c in enumerate(carbons)]
        if now in seen or top == bottom and e.turned(now) in seen:
            continue
        other = s.mirror(now)
        if top == bottom and e.turned(now) == other:
            seen.append(now)
            meso.append((now, "meso"))
        else:
            seen += [now, other]
            pairs += [(now, "pair"), (other, "pair")]
    return pairs + meso


def descriptor(reads: Sequence[e.Read], first: int) -> str:
    """``(2R,3S)``, or ``(R)`` for one asymmetric carbon."""
    found = [(first + i, r.label) for i, r in enumerate(reads) if r.label]
    if not found:
        return ""
    return f"({found[0][1]})" if len(found) == 1 else "(" + ",".join(f"{n}{h}" for n, h in found) + ")"


def draw_fischer(spec: s.StereochemistrySpec) -> Shape:
    sc, st = spec.scene, spec.statement
    top, carbons, bottom, name = sc.checked()
    items: List[Tuple[List[e.Centre], str]] = [(carbons, "")]
    if sc.all_isomers:
        items = isomers(top, carbons, bottom)
    elif sc.pair:
        items = [(carbons, "pair"), (s.mirror(carbons), "pair")]
    side = max([label_size(f"${chem(g.name)}$")[0] for c in carbons for g in (c.left, c.right) if g] + [0.4])
    hands = max([label_size(f"${chem(g.name)}$")[0] for c in carbons for g in (c.left, c.right) if g] if len(items) > 1 else
                [label_size(f"${chem(c.right.name)}$")[0] for c in carbons if c.right] + [0.3])
    show = wanted("configuration", sc.show_configuration, "labels") and not st
    numbered = wanted("atom_number", sc.show_numbers, "marks")
    ringed = wanted("series_ring", sc.show_series, "marks")
    cell = 2 * (0.62 + side) + (0.75 if show else 0.0) + (0.45 if numbered else 0.0)
    k = min(1.25, max(0.8, spec.width / max(len(items) * (cell + 0.5), 4.2))) if len(items) <= 4 else 0.85
    per_row = max(2 if len(items) > 1 else 1, min(len(items), int((spec.width + 0.4) // (cell + 0.35))))
    if len(items) > per_row > 1 and per_row % 2:
        per_row -= 1
    sk = Shape(spec, k)
    step, arm = 0.78 * k, 0.62 * k
    base = 0.0
    index = 0
    while index < len(items):
        row = items[index:index + per_row]
        lows, spots = [], []
        x = 0.0
        for (chain, kind) in row:
            reads = e.read_chain(top, chain, bottom)
            cx = x + side + arm
            n = len(chain)
            y0 = base - (n - 1) * step
            sk.bond((cx, base + 0.62 * step + 0.06), (cx, y0 - 0.62 * step - 0.06), of="chain")
            sk.group((cx, base + 0.62 * step + 0.06), 90, top, of="group_top")
            sk.group((cx, y0 - 0.62 * step - 0.06), 270, bottom, of="group_bottom")
            for i, c in enumerate(chain):
                y = base - i * step
                with part(f"carbon_{sc.first_number + i}"):
                    if c.carbonyl:
                        w, h = label_size("$\\mathrm{C}$")
                        sk.raw(rf"\fill[white] ({cx - w / 2:.3f},{y - h / 2 - 0.02:.3f}) rectangle ({cx + w / 2:.3f},{y + h / 2 + 0.02:.3f});")
                        with part("atoms", "carbon"):
                            sk.put_text((cx, y), "$\\mathrm{C}$", "center", "\\small", 0.0, "fill=white, inner sep=1pt")
                        for d in (-0.035, 0.035):
                            sk.bond((cx + w / 2 + 0.05, y + d * k), (cx + arm, y + d * k), register=False, of="double_bond")
                        sk.group((cx + arm, y), 0, e.read_group("O") if "O" in e.GROUPS else e.Group("O"))
                        continue
                    sk.bond((cx - arm, y), (cx + arm, y), of="side_bond")
                    sk.group((cx - arm, y), 180, c.left, of="group_left")
                    sk.group((cx + arm, y), 0, c.right, of="group_right")
                    if show and reads[i].label:
                        with part("labels", "configurations", "configuration"):
                            sk.put_text((cx + arm + hands + physical(0.25), y), f"${reads[i].label}$", "west", "\\small", 0.0, sk._text_color("path"))
                    if numbered:
                        with part("marks", "atom_number"):
                            sk.put_text((cx - 0.07, y + 0.05), str(sc.first_number + i), "south east", "\\scriptsize", 0.0, sk._text_color("second"))
            if ringed and not st:
                last = e.series_carbon(chain)
                if last is not None:
                    right = chain[last].left.name == "H"
                    g = chain[last].right if right else chain[last].left
                    w = label_size(f"${chem(g.name)}$")[0]
                    c = cx + (1 if right else -1) * (arm + 0.07 + w / 2)
                    with part("marks", "series_ring"):
                        sk.raw(rf"\draw[{sk.color('second')}, semithick] ({c:.3f},{base - last * step:.3f}) ellipse ({w / 2 + 0.13:.3f} and 0.24);")
            spots.append(cx)
            lows.append((reads, chain, kind))
            x = cx + arm + side + (0.55 if show else 0.0) + 0.7 * k
        low = base - (len(carbons) - 1) * step - 0.62 * step - 0.06 - label_size("$\\mathrm{CH_2OH}$")[1] - physical(0.2)
        end = low
        for cx, (reads, chain, kind) in zip(spots, lows):
            code = descriptor(reads, sc.first_number) if show and (len(items) > 1 or not name) else ""
            shown = name if len(items) == 1 or not sc.all_isomers else None
            series = e.carbohydrate_series(chain) if shown and not st and (top != bottom or any(c.carbonyl for c in chain)) else None
            if sc.label:
                text = sk.name(sc.label) if "$" in sc.label else sk.t(sc.label)
            elif shown == "tartaric_acid":
                text = molecule_name(sk, shown, "" if st else f"{sk.t('meso')}" if e.is_meso(top, chain, bottom) else descriptor(reads, sc.first_number))
                code = ""
            else:
                text = molecule_name(sk, shown, series or "")
            y = sk.caption(cx, low, text)
            y = sk.caption(cx, y, code, "path", of=("configurations", "configuration"))
            if kind == "meso" and not st:
                y = sk.caption(cx, y, sk.t("meso"), "second", of=("meso",))
            end = min(end, y)
        for i in range(0, len(row) - 1, 2):
            if row[i][1] == row[i + 1][1] == "pair":
                m = (spots[i] + spots[i + 1]) / 2 + (0.27 if show else 0.0)
                sk.mirror_line(m, base - (len(carbons) - 1) * step - 0.5 * step, base + 0.75 * step)
        index += per_row
        base = end - (1.1 + 0.35) * k - 0.4
    return sk


def facts_fischer(spec: s.StereochemistrySpec) -> Dict[str, Any]:
    sc = spec.scene
    top, carbons, bottom, name = sc.checked()
    reads = e.read_chain(top, carbons, bottom)
    out: Dict[str, Any] = {}
    if name:
        out["molecule"] = name.replace("_", " ")
    out["configuration"] = descriptor(reads, sc.first_number) or "no asymmetric carbon"
    if top != bottom or not e.is_meso(top, carbons, bottom):
        series = e.carbohydrate_series(carbons)
        if series and any(r.label for r in reads):
            out["series"] = series
    out["meso"] = e.is_meso(top, carbons, bottom)
    out["asymmetric_carbons"] = sum(1 for r in reads if r.label in ("R", "S"))
    if sc.all_isomers:
        found = isomers(top, carbons, bottom)
        out["stereoisomers"] = [{"configuration": descriptor(e.read_chain(top, c, bottom), sc.first_number), "meso": kind == "meso"} for c, kind in found]
        out["count"] = len(found)
    elif sc.pair:
        other = s.mirror(carbons)
        same = top == bottom and e.turned(carbons) == other or not any(r.label for r in reads)
        out["mirror_image"] = descriptor(e.read_chain(top, other, bottom), sc.first_number)
        out["relation"] = "the same molecule" if same else "enantiomers"
    return out


# -- Newman ------------------------------------------------------------------------------------------

def conformation(angle: float, front: Sequence[e.Group], back: Sequence[e.Group]) -> str:
    """The name of a conformation; gauche and anti when one group of each carbon is not a hydrogen."""
    a = abs((angle + 180) % 360 - 180)
    if a % 120 < 1:
        return "eclipsed"
    if abs(a % 120 - 60) > 1:
        return ""
    single = all(sum(g.name != "H" for g in groups) == 1 and groups[0].name != "H" for groups in (front, back))
    return ("gauche" if abs(a - 60) < 1 else "anti") if single else "staggered"


def newman(sk: Shape, c: Point, r: float, front: Sequence[e.Group], back: Sequence[e.Group], angle: float, text: bool = True) -> None:
    """The projection: the front carbon is the centre, the back one the circle."""
    reach = 1.75 * r
    near = min(abs((angle % 120 + 60) % 120 - 60), 60)
    shift = (11.0 if angle % 120 <= 60 else -11.0) if near < 8 else 0.0        # the back bonds beside the front ones
    with part("circle"):
        sk.raw(rf"\draw[black, line width=0.9pt] ({c[0]:.3f},{c[1]:.3f}) circle ({r:.3f});")
    sk.reserve((c[0] - r * 0.75, c[1] - r * 0.75), (c[0] + r * 0.75, c[1] + r * 0.75))
    backs: List[Tuple[List[Tuple[Point, str]], str, str, str]] = []
    for groups, first, start in ((front, 90.0, 0.0), (back, 90.0 - angle - shift, r)):
        for i, g in enumerate(groups):
            a = (first - 120 * i) % 360
            u = unit(a)
            far = reach
            p = (c[0] + start * u[0], c[1] + start * u[1])
            q = (c[0] + far * u[0], c[1] + far * u[1])
            at = "front" if groups is front else "back"
            sk.bond(p, q, of=f"{at}_bond", side=at)
            main = g.name != "H"
            role = ("path" if groups is front else "second") if main else "black"
            if text and groups is back and shift:                # beside the front group: turned a little, or further out
                word = f"${chem(g.name)}$"
                w, h = label_size(word)
                spots = []
                side = math.copysign(1.0, shift)
                t = (side * u[1], -side * u[0])                  # along the circle, away from the front bond
                off = physical(0.06) + abs(t[0]) * w / 2 + abs(t[1]) * h / 2
                for out in (0.0, 0.1, 0.2, -0.12, 0.3):
                    for more in (0.0, 0.1):
                        spots.append(((q[0] + t[0] * (off + more) + u[0] * out, q[1] + t[1] * (off + more) + u[1] * out), "center"))
                backs.append((spots, word, role, g.name))
            elif text:
                sk.group(q, a, g, role=role, of=f"{at}_group", side=at)
            elif main:
                with part("atoms", "groups", at, f"{at}_group", f"group_{g.name}"):
                    sk.raw(rf"\fill[{sk.color(role)}] ({q[0]:.3f},{q[1]:.3f}) circle ({0.085 * factor():.3f});")
    for spots, word, role, name in backs:
        with part("atoms", "groups", "back", "back_group", f"group_{name}"):
            sk.place_text(spots, word, "\\small", options=sk._text_color(role))


def draw_newman(spec: s.StereochemistrySpec) -> Shape:
    sc, st = spec.scene, spec.statement
    front, back = sc.checked()
    widest = max(label_size(f"${chem(g.name)}$")[0] for g in (*front, *back))
    r = 0.62
    cell = 2 * (1.75 * r + widest) + 0.5
    per_row = max(1, min(len(sc.angles), int((spec.width + 0.5) // (0.8 * cell))))
    k = min(1.4, max(0.8, spec.width / (per_row * cell)))
    sk = Shape(spec, k)
    r *= k
    angled = wanted("angle", sc.show_angle, "marks")
    base = 0.0
    for i in range(0, len(sc.angles), per_row):
        row = sc.angles[i:i + per_row]
        for j, angle in enumerate(row):
            c = (j * cell * k, base)
            newman(sk, c, r, front, back, angle)
            if angled and angle % 360:
                a = -((angle + 180) % 360 - 180)
                sk.turn(c, 1.32 * r, 90.0, 90.0 + a, "third", of="angle")
                m = unit(90.0 + a / 2)
                text = r"$\theta$" if spec.qualitative else "$\\theta = \\,?$" if st or spec.asks(r"\theta") else f"${sk.n(abs(a))}^\\circ$"
                with part("marks", "angle"):
                    sk.place_text([((c[0] + f * r * m[0], c[1] + f * r * m[1]), "center") for f in (1.62, 1.9, 2.3)], text, "\\footnotesize",
                                  options=sk._text_color("third"))
        low = sk.bounds().y0 - physical(0.12)
        if wanted("conformation_name", sc.show_names, "labels") and not st:
            for j, angle in enumerate(row):
                word = conformation(angle, front, back)
                sk.caption(j * cell * k, low, sk.t(word) if word else "", of=("conformation_name", word))
        base = sk.bounds().y0 - 1.75 * r - 0.95 * k
    return sk


def facts_newman(spec: s.StereochemistrySpec) -> Dict[str, Any]:
    front, back = spec.scene.checked()
    rows = []
    for angle in spec.scene.angles:
        row: Dict[str, Any] = {"angle_deg": angle, "conformation": conformation(angle, front, back) or "between two"}
        if angle % 60 == 0:
            x = e.strain([g.name for g in front], [g.name for g in back], int(angle // 60) % 6)
            if x is not None:
                row["strain_kJ_per_mol"] = round(x, 2)
        rows.append(row)
    return {"front": [g.name for g in front], "back": [g.name for g in back], "conformations": rows}


# -- energy of the conformations --------------------------------------------------------------------------

def levels(sc: s.RotationScene) -> List[float]:
    """The energies at 0, 60... 300 degrees, above the most stable conformation."""
    if sc.energies:
        found = list(sc.energies)
    else:
        front, back = sc.checked()
        values = [e.strain([g.name for g in front], [g.name for g in back], t) for t in range(6)]
        if any(v is None for v in values):
            raise s.SpecError("the energies are known for H and CH3 groups only: give the six 'energies' in kJ/mol, at 0, 60, 120, 180, 240 and "
                              "300 degrees")
        found = [float(v) for v in values if v is not None]
    low = min(found)
    return [v - low for v in found]


def draw_rotation(spec: s.StereochemistrySpec) -> Shape:
    sc, st = spec.scene, spec.statement
    front, back = sc.checked()
    es = levels(sc)
    sk = Shape(spec, 1.0)
    numbers = not spec.qualitative
    w, h = spec.width - 1.7, 0.42 * (spec.width - 1.7)
    top = max(es) * 1.12
    g = Graph(sk, (0.0, 0.0), (w, h), (0.0, 360.0), (0.0, top), r"$\theta$" + (r" ($^\circ$)" if numbers else ""), "$E$" + (r" ($\mathrm{kJ/mol}$)" if numbers
              else ""), None, 5, sc.grid and numbers, False, numbers)
    for t in range(0, 361, 60):
        with part(family=("ticks",)):
            sk.segment((g.x(t), -0.06), (g.x(t), 0.06), "thin", register=False)
        if sc.grid and numbers and t:
            with part("grid"):
                sk.segment((g.x(t), 0.0), (g.x(t), h), f"{'black!18' if sk.mono else 'gray!30'}, very thin", register=False)
        if t:
            with part("tick_labels"):
                sk.put_text((g.x(t), -0.1), str(t), "north", "\\footnotesize")
    pts = []
    ends = es + [es[0]]
    for i in range(6):
        a, b = ends[i], ends[i + 1]
        for j in range(20):
            pts.append((60 * (i + j / 20), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * j / 20)))
    pts.append((360.0, ends[6]))
    if not (st and "curve" in spec.unknown):
        with part("curves", "curve"):
            g.curve(pts, sk.series(0))
            sk.named_curve([g.at(*p) for p in pts], sk.series(0))
        with part("extremes"):
            if current().get("marker"):                      # a point on each maximum and minimum
                for i in range(7):
                    cross(sk, g.at(60 * i, ends[i]), style=f"{sk.series(0)}, semithick")
    if wanted("projections", sc.show_projections):
        r = min(0.33, w / 6 / 4.6)
        y = h + 0.75 + 1.9 * r
        for i in range(7):
            x = g.x(60 * i)
            with part("projections"):
                newman(sk, (x, y), r, front, back, 60.0 * i, text=False)
            with part("projection_links"):
                sk.segment((x, h * ends[i] / top + 0.08), (x, y - 1.9 * r), f"{sk.color('help')}, very thin, densely dotted", register=False)
        mains = [(q.name, role) for q, role in ((front[0], "path"), (back[0], "second")) if q.name != "H"]
        if mains:
            x = 0.0
            yk = y + 1.9 * r + 0.3
            for text, role in mains:
                word = f"${chem(text)}$ ({sk.t('front' if role == 'path' else 'back')})"
                with part("atoms", "groups", "front_group" if role == "path" else "back_group", f"group_{text}"):
                    sk.raw(rf"\fill[{sk.color(role)}] ({x:.3f},{yk:.3f}) circle ({0.085 * factor():.3f});")
                with part("legend"):
                    sk.put_text((x + 0.17, yk), word, "west", "\\footnotesize")
                x += 0.6 + label_size(word, "\\footnotesize")[0]
    if not st and numbers:
        with part("extremes", "extreme_values"):
            for i in range(1, 6):
                if ends[i] > 0:
                    high = ends[i] > max(ends[i - 1], ends[i + 1])
                    p = g.at(60 * i, ends[i])
                    sk.place_text([((p[0] + 0.12, p[1] + (0.1 if high else -0.1)), "south west" if high else "north west"),
                                   ((p[0], p[1] + (0.12 if high else -0.12)), "south" if high else "north")], f"${sk.n(ends[i])}$", "\\footnotesize")
            if ends[0] > 0:
                p = g.at(0, ends[0])
                sk.place_text([((p[0] + 0.15, p[1] + 0.05), "south west")], f"${sk.n(ends[0])}$", "\\footnotesize")
    return sk


def facts_rotation(spec: s.StereochemistrySpec) -> Dict[str, Any]:
    front, back = spec.scene.checked()
    es = levels(spec.scene)
    out: Dict[str, Any] = {"energies_kJ_per_mol": {str(60 * i): round(v, 2) for i, v in enumerate(es)},
                           "conformations": {str(60 * i): conformation(60 * i, front, back) for i in range(6)},
                           "barrier_kJ_per_mol": round(max(es), 2)}
    if not spec.scene.energies:
        out["source"] = "strain of eclipsed and gauche groups: H/H 4.0, H/CH3 6.0, CH3/CH3 11.0, gauche CH3/CH3 3.8 kJ/mol (OpenStax, Organic Chemistry)"
    return out


# -- double bonds ------------------------------------------------------------------------------------------

def alkene(sc: s.AlkeneScene, wanted: Optional[str]) -> Tuple[List[e.Group], List[e.Group], List[int], List[int], Optional[str]]:
    a, b, ra, rb = sc.checked()
    if ra[0] == ra[1] or rb[0] == rb[1]:
        return a, b, ra, rb, None
    now = "Z" if (ra[0] < ra[1]) == (rb[0] < rb[1]) else "E"
    if wanted and now != wanted:
        b, rb, now = b[::-1], rb[::-1], wanted
    return a, b, ra, rb, now


def draw_alkene(spec: s.StereochemistrySpec) -> Shape:
    sc, st = spec.scene, spec.statement
    first = sc.configuration or ("Z" if sc.pair else None)
    forms = [alkene(sc, first)]
    if sc.pair:
        forms.append(alkene(sc, "E" if forms[0][4] == "Z" else "Z"))
    ranked = wanted("priority_badge", sc.show_priorities, "marks")
    widest = max(label_size(f"${chem(g.name)}$")[0] for g in (*forms[0][0], *forms[0][1])) + (0.4 if ranked else 0.0)
    natural = 2 * widest + 1.0 + 1.15 + 0.3
    k = min(1.4, max(0.8, spec.width / (len(forms) * (natural + 0.7))))
    sk = Shape(spec, k)
    half, length = 0.5 * k, 0.95 * k
    centres = []
    for i, (a, b, ra, rb, hand) in enumerate(forms):
        cx = i * (natural + 0.7) * k
        w, h = label_size("$\\mathrm{C}$")
        for sign, groups, rank in ((-1, a, ra), (1, b, rb)):
            x = cx + sign * half
            for j, (g, r) in enumerate(zip(groups, rank)):
                ang = (120 if j == 0 else 240) if sign < 0 else (60 if j == 0 else 300)
                u = unit(ang)
                sk.bond((x + 0.3 * w * u[0] + 0.1 * u[0], 0.21 * u[1] / 0.87), (x + length * u[0], length * u[1]))
                sk.group((x + length * u[0], length * u[1]), 180 if sign < 0 else 0, g, r if ranked and not st and hand else None, of=f"group_{j + 1 + (2 if sign > 0 else 0)}")
            with part("atoms", "carbon"):
                sk.put_text((x, 0.0), "$\\mathrm{C}$", "center", "\\small")
        for d in (-0.05, 0.05):
            sk.bond((cx - half + w / 2 + 0.05, d * k), (cx + half - w / 2 - 0.05, d * k), register=False, of="double_bond")
        centres.append((cx, hand))
    low = sk.bounds().y0 - physical(0.12)
    for cx, hand in centres:
        code = f"({hand})" if hand and wanted("configuration", sc.show_configuration, "labels") and not st else ""
        name = sk.t(sc.label) if sc.label else ""
        sk.caption(cx, low, f"{code}-{name}" if code and name else code or name, "black" if name else "path",
                   of=("configurations", "molecule_name") if code and name else ("molecule_name",) if name else ("configurations", "configuration"))
    return sk


def facts_alkene(spec: s.StereochemistrySpec) -> Dict[str, Any]:
    sc = spec.scene
    a, b, ra, rb, hand = alkene(sc, sc.configuration or ("Z" if sc.pair else None))
    out: Dict[str, Any] = {"left": [g.name for g in a], "right": [g.name for g in b],
                           "configuration": hand or "none: a carbon has two identical groups"}
    if hand:
        out["first_on_each_carbon"] = [a[ra.index(1)].name, b[rb.index(1)].name]
    return out


# -- chairs --------------------------------------------------------------------------------------------------

def chair_points(flipped: bool) -> List[Tuple[Tuple[float, float, float], Tuple[float, float, float], Tuple[float, float, float]]]:
    """For each carbon: its place, and the directions of its axial and equatorial bonds."""
    out = []
    for i in range(6):
        a = math.radians(-60 * i + (-12 if flipped else 12))
        up = 1.0 if (i % 2 == 0) != flipped else -1.0
        out.append(((math.cos(a), math.sin(a), 0.177 * up), (0.0, 0.0, up), (0.943 * math.cos(a), 0.943 * math.sin(a), -0.333 * up)))
    return out


def flat(p: Tuple[float, float, float], k: float) -> Point:
    """The view: the ring seen a little from above."""
    tilt = math.radians(20)
    return 1.5 * k * p[0], 1.5 * k * (p[1] * math.sin(tilt) + p[2] * math.cos(tilt))


def in_chair(q: s.RingGroup, flipped: bool) -> Tuple[bool, bool]:
    """Whether the group is axial in this chair, and whether it is up."""
    axial_up = (q.position % 2 == 1)                              # in the first chair, the axial bond of carbon 1 is up
    if q.place in ("axial", "equatorial"):
        up = axial_up if q.place == "axial" else not axial_up
    else:
        up = q.place == "up"
    return up == (axial_up != flipped), up


def numbered(sk: Shape, spots: Sequence[Tuple[Point, str]], text: str) -> None:
    with part("marks", "atom_number"):
        sk.place_text(spots, text, "\\scriptsize")


def draw_chair(spec: s.StereochemistrySpec) -> Shape:
    sc, st = spec.scene, spec.statement
    chairs = [False, True] if sc.flip else [False]
    k = min(1.35, max(0.7, spec.width / (len(chairs) * 5.2 + (len(chairs) - 1) * 1.0)))
    sk = Shape(spec, k)
    lows = []
    for n, flipped in enumerate(chairs):
        reach_left = 2.3 * k + max([label_size(f"${chem(s.group(q.group).name)}$")[0] for q in sc.substituents if q.position in (3, 4, 5)] or [0.0])
        if n:                                                    # the arrows, then the other chair
            edge = sk.bounds().x1 + 0.2 * k
            with part("marks", "equilibrium_arrows"):
                sk.arrow((edge, 0.05), (edge + 1.0 * k, 0.05), "semithick", SMALL_TIP)
                sk.arrow((edge + 1.0 * k, -0.07), (edge, -0.07), "semithick", SMALL_TIP)
            cx = edge + 1.2 * k + reach_left
        else:
            cx = 0.0
        pts = chair_points(flipped)
        ring = [(cx + flat(p, k)[0], flat(p, k)[1]) for p, _, _ in pts]
        with part("bonds", "ring"):
            sk.line(ring, "black, line width=1pt, line join=round", closed=True)
        groups = {q.position: q for q in sc.substituents}

        def attach(i: int, axial: bool, g: Optional[e.Group], role: str, tag: str = "") -> None:
            p, ax, eq = pts[i]
            v = ax if axial else eq
            size = 0.62 if axial else 0.5
            end = (p[0] + size * v[0], p[1] + size * v[1], p[2] + size * v[2])
            q = (cx + flat(end, k)[0], flat(end, k)[1])
            style = f"{sk.color(role)}, line width=0.9pt" + (", dashed" if sk.mono and tag == "e" else "")
            kind = "axial" if axial else "equatorial"
            with part("bonds", kind, f"{kind}_bond"):
                sk.line([ring[i], q], style)
            ang = math.degrees(math.atan2(q[1] - ring[i][1], q[0] - ring[i][0]))
            if g:
                sk.group(q, ang, g, role=role if g.name != "H" else "black", of=f"{kind}_group", side=kind)
            elif tag:
                with part("labels", kind, f"{kind}_labels"):
                    sk.place_text([((q[0] + 0.12 * unit(ang)[0], q[1] + 0.12 * unit(ang)[1]), "center")], tag, "\\footnotesize", options=sk._text_color(role))

        if not groups:
            for i in range(6):
                attach(i, True, None, "path", "a")
                attach(i, False, None, "second", "e")
        for i, q in groups.items():
            axial, _ = in_chair(q, flipped)
            attach(i - 1, axial, s.group(q.group), "path" if axial else "second")
            if wanted("hydrogens", sc.show_hydrogens):
                with part("hydrogens"):
                    attach(i - 1, not axial, e.read_group("H"), "black")
        if wanted("atom_number", sc.show_numbers, "marks"):
            for i, p in enumerate(ring):
                d = physical(0.2)
                spots = [((p[0] + f * d * unit(t)[0], p[1] + f * d * unit(t)[1]), "center") for f in (0.95, 1.2) for t in range(0, 360, 20)]
                inside = sorted(spots, key=lambda q: math.dist(q[0], (cx, 0.0)))
                sk.later(lambda w=str(i + 1), c=inside: numbered(sk, c, w))
        lows.append((cx, flipped))
    low = sk.bounds().y0 - physical(0.12)
    if wanted("conformation_name", sc.show_names, "labels") and not st:
        if not sc.substituents:
            text = f"a: {sk.t('axial')}\\quad e: {sk.t('equatorial')}"
            sk.caption((lows[0][0] + lows[-1][0]) / 2, low, text, of=("conformation_name",))
        else:
            counts = [sum(in_chair(q, f)[0] for q in sc.substituents) for _, f in lows]
            for (cx, f), count in zip(lows, counts):
                if len(sc.substituents) == 1:
                    text = sk.t("axial" if count else "equatorial")
                else:
                    text = ", ".join(f"{q.position}: " + sk.t("axial" if in_chair(q, f)[0] else "equatorial") for q in sc.substituents)
                y = sk.caption(cx, low, text, of=("conformation_name",))
                if len(lows) == 2 and count == min(counts) and counts[0] != counts[1] and (_same_groups(sc) or count == 0):
                    sk.caption(cx, y, f"({sk.t('more stable')})", of=("stable_note",))
    return sk


def _same_groups(sc: s.ChairScene) -> bool:
    return len({s.group(q.group).name for q in sc.substituents}) == 1


def facts_chair(spec: s.StereochemistrySpec) -> Dict[str, Any]:
    sc = spec.scene
    out: Dict[str, Any] = {}
    rows = []
    for q in sc.substituents:
        axial, up = in_chair(q, False)
        rows.append({"position": q.position, "group": s.group(q.group).name, "side": "up" if up else "down",
                     "first_chair": "axial" if axial else "equatorial", "other_chair": "equatorial" if axial else "axial"})
    if rows:
        out["substituents"] = rows
    if len(rows) == 2:
        out["relation"] = "cis" if rows[0]["side"] == rows[1]["side"] else "trans"
    n = sum(r["first_chair"] == "axial" for r in rows)
    m = len(rows) - n
    if rows and (_same_groups(sc) or 0 in (n, m)):
        out["more_stable"] = "both the same" if n == m else "first chair" if n < m else "other chair"
        out["reason"] = "the chair with fewer axial groups: an axial group touches the axial hydrogens of the same side"
    return out


DRAW = {"center": draw_center, "fischer": draw_fischer, "newman": draw_newman, "rotation": draw_rotation, "alkene": draw_alkene, "chair": draw_chair}
FACTS = {"center": facts_center, "fischer": facts_fischer, "newman": facts_newman, "rotation": facts_rotation, "alkene": facts_alkene,
         "chair": facts_chair}


@register
class StereochemistryTool(BaseTool):
    name = "stereochemistry"
    reads_tikz = True
    aliases = ("stereo", "cram", "fischer_projection", "newman_projection", "enantiomers", "chair_conformation", "stereoisomers")
    domain = "chemistry"
    layout_strategy = "width"
    layout_clear_labels = True
    layout_width_field = "width"
    summary = ("Molecules in space: an asymmetric carbon with wedges and its mirror image, Fischer projections of sugars and amino acids, Newman "
               "projections, the energy of a rotation, Z and E isomers, cyclohexane chairs. R, S, Z and E are computed from the groups.")
    spec_model = s.StereochemistrySpec

    def to_tikz(self, spec: s.StereochemistrySpec) -> str:
        return DRAW[spec.scene.type](spec).done()

    def facts(self, spec: s.StereochemistrySpec) -> Dict[str, Any]:
        return FACTS[spec.scene.type](spec)
