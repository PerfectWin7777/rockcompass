"""TikZ drawing of a molecule laid out by :mod:`.layout`.

Three ways to write a structure:

- ``skeletal``: carbon atoms are corners and ends of lines; other atoms are
  written with their hydrogens (``OH``, ``NH2``);
- ``condensed``: every carbon and heteroatom is written with its hydrogens
  (``CH3``, ``CH2``, ``OH``), bonds between them are drawn;
- ``developed``: every hydrogen is drawn as an atom with its own bond.

Bonds stop at the edge of atom labels. Double bonds in rings put their second
line inside the ring; other double bonds are centred, or offset toward the
substituents when both ends are bare carbons.
"""

import math
from dataclasses import dataclass
from typing import Dict, List, Optional, Set, Tuple

from .layout import Layout, Point
from .smiles import Atom, Bond, Molecule

# approximate glyph widths in cm at 10 pt (Latin Modern)
_UPPER = 0.25
_LOWER = 0.17
_HALF_HEIGHT = 0.17
_PAD = 0.045


def _n(x: float) -> str:
    text = f"{float(x):.3f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


def with_explicit_hydrogens(mol: Molecule) -> Molecule:
    """A copy of ``mol`` where every hydrogen is an atom of its own."""
    atoms = [Atom(index=a.index, element=a.element, aromatic=a.aromatic, charge=a.charge, hydrogens=0,
                  bracket=a.bracket, isotope=a.isotope) for a in mol.atoms]
    bonds = [Bond(a=b.a, b=b.b, order=b.order, aromatic=b.aromatic) for b in mol.bonds]
    for a in mol.atoms:
        for _ in range(a.hydrogens):
            h = Atom(index=len(atoms), element="H")
            atoms.append(h)
            bonds.append(Bond(a=a.index, b=h.index, order=1))
    return Molecule(atoms=atoms, bonds=bonds, smiles=mol.smiles)


def _charge_text(charge: int) -> str:
    if charge == 0:
        return ""
    sign = "+" if charge > 0 else "-"
    size = abs(charge)
    return f"{size if size > 1 else ''}{sign}"


def _sub(count: int) -> str:
    return "" if count <= 1 else f"$_{{{count}}}$"


@dataclass
class Label:
    element: str          # text of the element node (with isotope)
    width: float          # half width of the element node, cm
    hydrogens: int
    h_side: str           # "right" or "left"
    charge: str


class _Named:
    """Lines of TikZ, each kept with the names of what it draws."""

    def __init__(self) -> None:
        self.items: List[Tuple[Tuple[str, ...], str]] = []
        self.names: Tuple[str, ...] = ()

    def append(self, line: str) -> None:
        self.items.append((self.names, line))


class MoleculeDrawing:
    def __init__(self, mol: Molecule, layout: Layout, display: str, bond_length: float,
                 aromatic: str = "kekule", prefix: str = "a"):
        self.mol = mol
        self.layout = layout
        self.display = display
        self.L = bond_length
        self.aromatic = aromatic
        self.prefix = prefix
        self.labels: Dict[int, Label] = {}
        self._make_labels()
        self.circles = self._aromatic_circles() if aromatic == "circle" else []
        self.circle_bonds: Set[Tuple[int, int]] = set()
        for ring in self.circles:
            for i, a in enumerate(ring):
                b = ring[(i + 1) % len(ring)]
                self.circle_bonds.add((min(a, b), max(a, b)))

    # ------------------------------------------------------------ labels
    def p(self, i: int) -> Point:
        x, y = self.layout.pos[i]
        return (x * self.L, y * self.L)

    def _needs_label(self, atom: Atom) -> bool:
        if self.display in ("condensed", "developed"):
            return True
        if atom.element != "C":
            return True
        if atom.charge or atom.isotope:
            return True
        heavy = [j for j, _ in self.mol.neighbors(atom.index) if self.mol.atoms[j].element != "H"]
        return not heavy

    def _make_labels(self) -> None:
        for atom in self.mol.atoms:
            if atom.index not in self.layout.pos or not self._needs_label(atom):
                continue
            el = atom.element
            text = (f"$^{{{atom.isotope}}}$" if atom.isotope else "") + el
            width = sum(_UPPER if c.isupper() else _LOWER for c in el) / 2 + _PAD
            if atom.isotope:
                width += 0.06 * len(str(atom.isotope))
            # bonds' mean direction decides where the hydrogens go
            vx = 0.0
            for j, _ in self.mol.neighbors(atom.index):
                if j in self.layout.pos:
                    vx += self.layout.pos[j][0] - self.layout.pos[atom.index][0]
            side = "left" if vx > 0.25 else "right"
            self.labels[atom.index] = Label(text, width, atom.hydrogens, side, _charge_text(atom.charge))

    def _extent(self, label: "Label") -> Tuple[float, float]:
        """Left and right reach (cm) of a label from the atom's centre."""
        tail = 0.0
        if label.hydrogens:
            tail = _UPPER + (0.13 if label.hydrogens > 1 else 0)
        charge = 0.14 if label.charge else 0.0
        if label.h_side == "right":
            return label.width, label.width + tail + charge
        return label.width + tail, label.width + charge

    def _cut(self, i: int, toward: Point) -> float:
        """Distance (cm) from atom i's centre to the edge of its label along the bond."""
        label = self.labels.get(i)
        if label is None:
            return 0.0
        px, py = self.p(i)
        dx, dy = toward[0] - px, toward[1] - py
        length = math.hypot(dx, dy) or 1
        ux, uy = dx / length, dy / length
        left, right = self._extent(label)
        candidates = []
        if ux > 1e-6:
            candidates.append(right / ux)
        elif ux < -1e-6:
            candidates.append(left / -ux)
        if abs(uy) > 1e-6:
            candidates.append(_HALF_HEIGHT / abs(uy))
        return min(candidates) if candidates else 0.0

    def _ends(self, a: int, b: int) -> Tuple[Point, Point]:
        pa, pb = self.p(a), self.p(b)
        dx, dy = pb[0] - pa[0], pb[1] - pa[1]
        length = math.hypot(dx, dy) or 1
        ux, uy = dx / length, dy / length
        ca, cb = self._cut(a, pb), self._cut(b, pa)
        return (pa[0] + ux * ca, pa[1] + uy * ca), (pb[0] - ux * cb, pb[1] - uy * cb)

    # ------------------------------------------------------------ rings
    def _aromatic_circles(self) -> List[List[int]]:
        out = []
        for ring in self.layout.rings:
            atoms = [self.mol.atoms[a] for a in ring]
            if len(ring) not in (5, 6, 7) or not all(a.aromatic for a in atoms):
                continue
            exo_double = False
            for a in ring:
                for j, bd in self.mol.neighbors(a):
                    if j not in ring and bd.order == 2 and not self.mol.atoms[j].aromatic:
                        exo_double = True
            if not exo_double:
                out.append(ring)
        return out

    def _ring_side(self, a: int, b: int) -> Optional[Point]:
        """Centre (cm) of the ring that should hold the inner line of bond a-b."""
        best = None
        for ring in self.layout.rings:
            n = len(ring)
            if not any({ring[i], ring[(i + 1) % n]} == {a, b} for i in range(n)):
                continue
            doubles = sum(1 for i in range(n) if (self.mol.bond(ring[i], ring[(i + 1) % n]) or Bond(0, 0, 1)).order == 2)
            score = (doubles, n == 6)
            center = (sum(self.p(k)[0] for k in ring) / n, sum(self.p(k)[1] for k in ring) / n)
            if best is None or score > best[0]:
                best = (score, center)
        return best[1] if best else None

    def _neighbour_side(self, a: int, b: int) -> int:
        """+1 if the substituents of bond a-b lie to its left, -1 to its right, 0 if balanced."""
        pa, pb = self.p(a), self.p(b)
        dx, dy = pb[0] - pa[0], pb[1] - pa[1]
        total = 0.0
        for k in (a, b):
            for j, _ in self.mol.neighbors(k):
                if j in (a, b) or j not in self.layout.pos:
                    continue
                q = self.p(j)
                total += dx * (q[1] - pa[1]) - dy * (q[0] - pa[0])
        if abs(total) < 1e-6:
            return 0
        return 1 if total > 0 else -1

    # ------------------------------------------------------------ TikZ
    def tikz(self, shift: Point = (0.0, 0.0), indent: str = "  ") -> List[Tuple[Tuple[str, ...], str]]:
        """The lines of the drawing, each with the names of the bond or atom it draws."""
        sx, sy = shift
        lines = _Named()
        q = lambda pt: f"({_n(pt[0] + sx)},{_n(pt[1] + sy)})"
        style = "line width=0.6pt, line cap=round"
        for bd in self.mol.bonds:
            if bd.a not in self.layout.pos:
                continue
            a, b = bd.a, bd.b
            s, e = self._ends(a, b)
            dx, dy = e[0] - s[0], e[1] - s[1]
            length = math.hypot(dx, dy) or 1
            nx, ny = -dy / length, dx / length
            key = (min(a, b), max(a, b))
            order = 1 if key in self.circle_bonds else bd.order
            lines.names = ("bonds", {1: "single_bonds", 2: "double_bonds", 3: "triple_bonds"}.get(order, "bonds"),
                           "bond_" + "_".join(sorted((self.mol.atoms[a].element, self.mol.atoms[b].element))),
                           f"bond_{self.mol.bonds.index(bd) + 1}")
            if order == 1:
                lines.append(f"{indent}\\draw[{style}] {q(s)} -- {q(e)};")
            elif order == 3:
                g = 0.07
                lines.append(f"{indent}\\draw[{style}] {q(s)} -- {q(e)};")
                for sign in (1, -1):
                    o = (nx * g * sign, ny * g * sign)
                    lines.append(f"{indent}\\draw[{style}] {q((s[0] + o[0], s[1] + o[1]))} -- {q((e[0] + o[0], e[1] + o[1]))};")
            else:
                center = self._ring_side(a, b) if key in self.layout.ring_bonds else None
                labelled = a in self.labels or b in self.labels
                if center is None and not labelled:
                    side = self._neighbour_side(a, b)
                    if side:
                        mid = ((s[0] + e[0]) / 2, (s[1] + e[1]) / 2)
                        center = (mid[0] + nx * side, mid[1] + ny * side)
                if center is not None:
                    mid = ((s[0] + e[0]) / 2, (s[1] + e[1]) / 2)
                    sign = 1 if (center[0] - mid[0]) * nx + (center[1] - mid[1]) * ny > 0 else -1
                    g = 0.11 * min(1.0, self.L / 0.8) + 0.02
                    trim_s = 0.0 if a in self.labels else 0.16 * length
                    trim_e = 0.0 if b in self.labels else 0.16 * length
                    ux, uy = dx / length, dy / length
                    s2 = (s[0] + ux * trim_s + nx * g * sign, s[1] + uy * trim_s + ny * g * sign)
                    e2 = (e[0] - ux * trim_e + nx * g * sign, e[1] - uy * trim_e + ny * g * sign)
                    lines.append(f"{indent}\\draw[{style}] {q(s)} -- {q(e)};")
                    lines.append(f"{indent}\\draw[{style}] {q(s2)} -- {q(e2)};")
                else:
                    g = 0.05
                    for sign in (1, -1):
                        o = (nx * g * sign, ny * g * sign)
                        lines.append(f"{indent}\\draw[{style}] {q((s[0] + o[0], s[1] + o[1]))} -- {q((e[0] + o[0], e[1] + o[1]))};")
        lines.names = ("bonds", "aromatic_circles")
        for ring in self.circles:
            n = len(ring)
            cx = sum(self.p(k)[0] for k in ring) / n
            cy = sum(self.p(k)[1] for k in ring) / n
            apothem = self.L / (2 * math.tan(math.pi / n))
            lines.append(f"{indent}\\draw[line width=0.6pt] {q((cx, cy))} circle ({_n(apothem * 0.62)});")
        for i, label in self.labels.items():
            name = f"{self.prefix}{i}"
            lines.names = ("atoms", self.mol.atoms[i].element, f"atom_{i + 1}")
            lines.append(f"{indent}\\node[inner sep=0pt, outer sep=0pt] ({name}) at {q(self.p(i))} {{\\strut {label.element}}};")
            tail = ""
            if label.hydrogens:
                tail = f"H{_sub(label.hydrogens)}"
            bonded = any(j in self.layout.pos for j, _ in self.mol.neighbors(i))
            if not tail and label.charge and bonded:
                angle = self._free_angle(i)
                r = 0.24
                cx, cy = self.p(i)
                spot = (cx + r * math.cos(math.radians(angle)), cy + r * 0.85 * math.sin(math.radians(angle)))
                lines.append(f"{indent}\\node[inner sep=0pt, font=\\scriptsize] at {q(spot)} {{${label.charge}$}};")
            elif label.h_side == "right":
                if label.charge and label.hydrogens > 1:
                    text = f"H$_{{{label.hydrogens}}}^{{{label.charge}}}$"
                else:
                    text = tail + (f"$^{{{label.charge}}}$" if label.charge else "")
                lines.append(f"{indent}\\node[inner sep=0pt, outer sep=0pt, anchor=base west] at ({name}.base east) {{{text}}};")
            else:
                lines.append(f"{indent}\\node[inner sep=0pt, outer sep=0pt, anchor=base east] at ({name}.base west) {{{tail}}};")
                if label.charge:
                    lines.append(f"{indent}\\node[inner sep=0pt, outer sep=0pt, anchor=base west] at ({name}.base east) {{$^{{{label.charge}}}$}};")
        return lines.items

    def _free_angle(self, i: int) -> float:
        """Direction (degrees) of the widest gap between the bonds of atom i, upper right first."""
        px, py = self.p(i)
        angles = sorted(math.degrees(math.atan2(self.p(j)[1] - py, self.p(j)[0] - px)) % 360
                        for j, _ in self.mol.neighbors(i) if j in self.layout.pos)
        if not angles:
            return 45.0
        best = None
        for k, a in enumerate(angles):
            b = angles[(k + 1) % len(angles)] + (360 if k == len(angles) - 1 else 0)
            gap = b - a
            for cand in (45.0, 135.0, 315.0, 225.0, 90.0, 0.0, 180.0, 270.0):
                c = cand if cand >= a else cand + 360
                if a + 25 <= c <= b - 25:
                    score = (min(c - a, b - c, 60.0), -[45.0, 135.0, 315.0, 225.0, 90.0, 0.0, 180.0, 270.0].index(cand))
                    if best is None or score > best[0]:
                        best = (score, c % 360)
            if best is None and gap > 0:
                mid = (a + gap / 2) % 360
                best = ((gap / 2, -9), mid)
        return best[1] if best else 45.0

    def bounds(self) -> Tuple[float, float, float, float]:
        """Bounding box in cm, labels included (estimated)."""
        xs, ys = [], []
        for i in self.layout.pos:
            x, y = self.p(i)
            label = self.labels.get(i)
            left = right = h = 0.0
            if label:
                left, right = self._extent(label)
                h = _HALF_HEIGHT
            xs += [x - left, x + right]
            ys += [y - h, y + h]
        return min(xs), min(ys), max(xs), max(ys)
