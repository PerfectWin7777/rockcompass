"""2D coordinates for a molecule read from SMILES.

Bond length is 1. Rings are regular polygons; fused rings share an edge, spiro
rings share an atom. Chains follow a 120-degree zigzag (``zigzag`` style) or run
straight with perpendicular branches (``straight`` style, the school way of
writing developed and condensed formulas). Atoms with a triple bond, or two
double bonds, are linear. After the first pass, branches are mirrored across
their bond when that removes overlaps.
"""

import math
from typing import Dict, List, Optional, Sequence, Set, Tuple

from .smiles import Molecule, ring_closures

Point = Tuple[float, float]


class LayoutError(ValueError):
    pass


def _dir(angle: float) -> Point:
    r = math.radians(angle)
    return (math.cos(r), math.sin(r))


def _angle(v: Point) -> float:
    return math.degrees(math.atan2(v[1], v[0]))


def _sub(a: Point, b: Point) -> Point:
    return (a[0] - b[0], a[1] - b[1])


def _add(a: Point, b: Point) -> Point:
    return (a[0] + b[0], a[1] + b[1])


def _dist(a: Point, b: Point) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def _regular(n: int, center: Point, start_angle: float, step_sign: int) -> List[Point]:
    radius = 1 / (2 * math.sin(math.pi / n))
    step = 360 / n * step_sign
    return [(center[0] + radius * math.cos(math.radians(start_angle + k * step)),
             center[1] + radius * math.sin(math.radians(start_angle + k * step))) for k in range(n)]


class RingSystem:
    """Rings that share atoms, laid out together in local coordinates."""

    def __init__(self, rings: List[List[int]]):
        self.rings = rings
        self.atoms: Set[int] = set(a for r in rings for a in r)
        self.local: Dict[int, Point] = {}
        self.centers: List[Point] = []
        self._build()

    def _build(self) -> None:
        rings = sorted(self.rings, key=lambda r: -sum(len(set(r) & set(o)) >= 2 for o in self.rings))
        first = rings[0]
        n = len(first)
        for a, p in zip(first, _regular(n, (0.0, 0.0), 90, -1)):
            self.local[a] = p
        self.centers = [(0.0, 0.0)]
        self.ordered = [first]
        self.first_ring = first
        pending = [r for r in rings[1:]]
        while pending:
            progress = False
            for ring in list(pending):
                shared = [a for a in ring if a in self.local]
                if not shared:
                    continue
                if len(shared) == 1:
                    self._place_spiro(ring, shared[0])
                elif self._shares_edge(ring, shared):
                    self._place_fused(ring, shared)
                else:
                    raise LayoutError("bridged ring systems (rings that share more than one bond) cannot be laid out; "
                                      "draw this molecule with the 'chemfig' field instead")
                pending.remove(ring)
                progress = True
            if not progress:  # pragma: no cover - rings of one system always touch
                raise LayoutError("could not lay out the ring system")
        if len(self.centers) > 1:
            self._level()

    def _level(self) -> None:
        """Turn a fused system so its long axis is horizontal (in 30-degree steps)."""
        pts = list(self.local.values())
        mx = sum(p[0] for p in pts) / len(pts)
        my = sum(p[1] for p in pts) / len(pts)
        sxx = sum((p[0] - mx) ** 2 for p in pts)
        syy = sum((p[1] - my) ** 2 for p in pts)
        sxy = sum((p[0] - mx) * (p[1] - my) for p in pts)
        if abs(sxx - syy) < 1e-6 and abs(sxy) < 1e-6:
            return
        axis = 0.5 * math.degrees(math.atan2(2 * sxy, sxx - syy))
        rot = -round(axis / 30) * 30
        if rot % 360 == 0:
            return
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        turn = lambda p: (p[0] * c - p[1] * s, p[0] * s + p[1] * c)
        self.local = {a: turn(p) for a, p in self.local.items()}
        self.centers = [turn(p) for p in self.centers]

    @staticmethod
    def _shares_edge(ring: List[int], shared: List[int]) -> bool:
        n = len(ring)
        return any(ring[i] in shared and ring[(i + 1) % n] in shared for i in range(n))

    def _owner_center(self, atoms: Sequence[int]) -> Point:
        for ring, center in zip(self.ordered, self.centers):
            if all(a in ring for a in atoms):
                return center
        return self.centers[0]

    def _place_fused(self, ring: List[int], shared: List[int]) -> None:
        n = len(ring)
        edges = [(ring[i], ring[(i + 1) % n]) for i in range(n) if ring[i] in shared and ring[(i + 1) % n] in shared]
        u, v = edges[0]
        pu, pv = self.local[u], self.local[v]
        old = self._owner_center([u, v])
        mid = ((pu[0] + pv[0]) / 2, (pu[1] + pv[1]) / 2)
        normal = (-(pv[1] - pu[1]), pv[0] - pu[0])
        if (old[0] - mid[0]) * normal[0] + (old[1] - mid[1]) * normal[1] > 0:
            normal = (-normal[0], -normal[1])
        apothem = 1 / (2 * math.tan(math.pi / n))
        center = (mid[0] + normal[0] * apothem, mid[1] + normal[1] * apothem)
        iu = ring.index(u)
        # walk from v away from u
        forward = ring[(iu + 1) % n] == v
        order = [ring[(iu + k) % n] for k in range(n)] if forward else [ring[(iu - k) % n] for k in range(n)]
        a_u = _angle(_sub(pu, center))
        a_v = _angle(_sub(pv, center))
        step = (a_v - a_u + 180) % 360 - 180
        for k, atom in enumerate(order):
            p = (center[0] + math.cos(math.radians(a_u + k * step)) / (2 * math.sin(math.pi / n)),
                 center[1] + math.sin(math.radians(a_u + k * step)) / (2 * math.sin(math.pi / n)))
            if atom in self.local:
                if _dist(p, self.local[atom]) > 0.05:
                    raise LayoutError("this ring system cannot be drawn with regular rings; "
                                      "draw this molecule with the 'chemfig' field instead")
            else:
                self.local[atom] = p
        self.centers.append(center)
        self.ordered.append(ring)

    def _place_spiro(self, ring: List[int], atom: int) -> None:
        n = len(ring)
        p = self.local[atom]
        old = self._owner_center([atom])
        out = _sub(p, old)
        length = math.hypot(*out)
        out = (out[0] / length, out[1] / length)
        radius = 1 / (2 * math.sin(math.pi / n))
        center = (p[0] + out[0] * radius, p[1] + out[1] * radius)
        i = ring.index(atom)
        a0 = _angle(_sub(p, center))
        for k in range(n):
            other = ring[(i + k) % n]
            q = (center[0] + radius * math.cos(math.radians(a0 + k * 360 / n)),
                 center[1] + radius * math.sin(math.radians(a0 + k * 360 / n)))
            if other in self.local and _dist(q, self.local[other]) > 0.05:
                raise LayoutError("this ring system cannot be laid out; use the 'chemfig' field instead")
            self.local.setdefault(other, q)
        self.centers.append(center)
        self.ordered.append(ring)

    def outward(self, atom: int) -> float:
        """Direction (degrees) pointing out of the system at ``atom``."""
        p = self.local[atom]
        vx = vy = 0.0
        for ring, c in zip(self.ordered, self.centers):
            if atom in ring:
                d = _sub(p, c)
                length = math.hypot(*d) or 1
                vx += d[0] / length
                vy += d[1] / length
        if abs(vx) + abs(vy) < 1e-9:
            return 90.0
        return _angle((vx, vy))

    def ring_angle(self, atom: int) -> float:
        """Sum of the inner angles at ``atom`` (degrees), to share the free space."""
        total = 0.0
        for ring in self.ordered:
            if atom in ring:
                total += 180 - 360 / len(ring)
        return total


class Layout:
    """Coordinates of every atom of one molecule (a single connected species)."""

    def __init__(self, mol: Molecule, atoms: Sequence[int], style: str = "zigzag", flip: bool = False):
        self.mol = mol
        self.atoms = list(atoms)
        self.style = style
        self.pos: Dict[int, Point] = {}
        self.rings = [r for r in ring_closures(mol) if r[0] in set(self.atoms)]
        self.systems = self._systems()
        self.system_of: Dict[int, RingSystem] = {a: s for s in self.systems for a in s.atoms}
        self.ring_bonds: Set[Tuple[int, int]] = set()
        for r in self.rings:
            for i, a in enumerate(r):
                b = r[(i + 1) % len(r)]
                self.ring_bonds.add((min(a, b), max(a, b)))
        self.placed_systems: Set[int] = set()
        self._run()
        if flip:
            self._mirror_all()
        self._untangle()
        self._normalize()

    # ---------------------------------------------------------- structure
    def _systems(self) -> List[RingSystem]:
        groups: List[List[List[int]]] = []
        for ring in self.rings:
            merged = [g for g in groups if any(set(ring) & set(r) for r in g)]
            new = [ring]
            for g in merged:
                new.extend(g)
                groups.remove(g)
            groups.append(new)
        return [RingSystem(g) for g in groups]

    def is_linear(self, i: int) -> bool:
        orders = [bd.order for _, bd in self.mol.neighbors(i)]
        return 3 in orders or orders.count(2) >= 2

    def _subtree_size(self, start: int, parent: int) -> int:
        seen = {parent, start}
        stack = [start]
        while stack:
            k = stack.pop()
            for j, _ in self.mol.neighbors(k):
                if j not in seen:
                    seen.add(j)
                    stack.append(j)
        return len(seen) - 1

    def _side(self, start: int, parent: int) -> Set[int]:
        seen = {parent, start}
        stack = [start]
        while stack:
            k = stack.pop()
            for j, _ in self.mol.neighbors(k):
                if j not in seen:
                    seen.add(j)
                    stack.append(j)
        seen.discard(parent)
        return seen

    def _farthest(self, start: int) -> int:
        dist = {start: 0}
        queue = [start]
        while queue:
            i = queue.pop(0)
            for j, _ in self.mol.neighbors(i):
                if j not in dist:
                    dist[j] = dist[i] + 1
                    queue.append(j)
        heavy = [a for a in dist if self.mol.atoms[a].element != "H"] or list(dist)
        return max(heavy, key=lambda a: (dist[a], -a))

    # ---------------------------------------------------------- placement
    def _run(self) -> None:
        if len(self.atoms) == 1:
            self.pos[self.atoms[0]] = (0.0, 0.0)
            return
        if self.systems:
            system = max(self.systems, key=lambda s: (len(s.rings), len(s.atoms)))
            self._place_system(system, None, None, None)
            return
        start = self._farthest(self._farthest(self.atoms[0]))
        self.pos[start] = (0.0, 0.0)
        kids = [j for j, _ in self.mol.neighbors(start)]
        if self.style == "straight" or self.is_linear(start) or self.is_linear(kids[0]):
            first = 0.0
        else:
            first = 30.0
        if len(kids) == 1:
            dirs = [first]
        elif len(kids) == 2 and self.is_linear(start):
            dirs = [0.0, 180.0]
        elif self.style == "straight":
            dirs = [0.0, 90.0, -90.0, 180.0][:len(kids)] if len(kids) <= 4 else [k * 360 / len(kids) for k in range(len(kids))]
        elif len(kids) == 2:
            dirs = [first, first + 120]
        else:
            dirs = [first + k * 360 / len(kids) for k in range(len(kids))]
        kids.sort(key=lambda j: -self._subtree_size(j, start))
        for j, d in zip(kids, dirs):
            self._place_atom(j, start, d, 1)

    def _place_system(self, system: RingSystem, entry: Optional[int], parent: Optional[int], direction: Optional[float]) -> None:
        self.placed_systems.add(id(system))
        if entry is None:
            options = [((1.0, 0.0, 0.0, 1.0), (0.0, 0.0), (0.0, 0.0))]
        else:
            exo = [j for j, _ in self.mol.neighbors(entry) if j not in system.atoms]
            axis = self._slots(system, entry, len(exo))[0]
            rot = math.radians(direction + 180 - axis)
            cr, sr = math.cos(rot), math.sin(rot)
            c2, s2 = math.cos(math.radians(2 * axis)), math.sin(math.radians(2 * axis))
            plain = (cr, -sr, sr, cr)
            # mirror across the axis, then rotate
            mirrored = (cr * c2 - sr * s2, cr * s2 + sr * c2, sr * c2 + cr * s2, sr * s2 - cr * c2)
            options = [(plain, system.local[entry], self.pos[entry]), (mirrored, system.local[entry], self.pos[entry])]
        best = None
        for matrix, origin, anchor in options:
            coords = {a: self._apply(matrix, _sub(p, origin), anchor) for a, p in system.local.items()}
            score = self._clash(coords)
            if best is None or score < best[0] - 1e-9:
                best = (score, coords, matrix)
        _, coords, matrix = best
        self.pos.update(coords)
        for a in sorted(system.atoms):
            exo = [j for j, _ in self.mol.neighbors(a) if j not in system.atoms]
            if not exo:
                continue
            slots = [_angle(self._apply(matrix, _dir(s), (0.0, 0.0))) for s in self._slots(system, a, len(exo))]
            if a == entry:
                exo = [j for j in exo if j != parent]
                slots = slots[1:]
            exo.sort(key=lambda j: -self._subtree_size(j, a))
            for j, d in zip(exo, slots):
                if j in self.pos:
                    continue
                self.pos[j] = _add(self.pos[a], _dir(d))
                self._after_place(j, a, d, 1)

    @staticmethod
    def _apply(m: Tuple[float, float, float, float], v: Point, shift: Point) -> Point:
        return (m[0] * v[0] + m[1] * v[1] + shift[0], m[2] * v[0] + m[3] * v[1] + shift[1])

    def _slots(self, system: RingSystem, atom: int, count: int) -> List[float]:
        out = system.outward(atom)
        if count <= 1:
            return [out]
        free = 360 - system.ring_angle(atom)
        spread = min(free / (count + 1), 75)
        first = out - spread * (count - 1) / 2
        return [first + k * spread for k in range(count)]

    def _place_atom(self, atom: int, parent: int, direction: float, turn: int) -> None:
        self.pos[atom] = _add(self.pos[parent], _dir(direction))
        self._after_place(atom, parent, direction, turn)

    def _after_place(self, atom: int, parent: int, direction: float, turn: int) -> None:
        system = self.system_of.get(atom)
        if system is not None and id(system) not in self.placed_systems:
            self._place_system(system, atom, parent, direction)
            return
        kids = [j for j, _ in self.mol.neighbors(atom) if j != parent and j not in self.pos]
        if not kids:
            return
        kids.sort(key=lambda j: (-self._subtree_size(j, atom), self.mol.bond(atom, j).order > 1 and
                                 self._subtree_size(j, atom) == 1))
        dirs, turns = self._child_dirs(atom, direction, turn, len(kids))
        for j, d, t in zip(kids, dirs, turns):
            if j in self.pos:
                continue
            self._place_atom(j, atom, d, t)

    def _child_dirs(self, atom: int, direction: float, turn: int, count: int) -> Tuple[List[float], List[int]]:
        if self.is_linear(atom) and count == 1:
            return [direction], [turn]
        if self.style == "straight":
            if count == 1:
                return [direction], [turn]
            if count == 2 and all(self.mol.atoms[j].element == "H" and len(self.mol.neighbors(j)) == 1
                                  for j, _ in self.mol.neighbors(atom) if j not in self.pos):
                return [direction + 90, direction - 90], [1, -1]
            if count == 2:
                return [direction, direction + 90 * turn], [-turn, turn]
            if count == 3:
                return [direction, direction + 90, direction - 90], [turn, 1, -1]
        else:
            if count == 1:
                return [direction - 60 * turn], [-turn]
            if count == 2:
                return [direction - 60 * turn, direction + 60 * turn], [-turn, turn]
            if count == 3:
                return [direction, direction + 90, direction - 90], [turn, 1, -1]
        step = 360 / (count + 1)
        return [direction + 180 + step * (k + 1) for k in range(count)], [1] * count

    # ---------------------------------------------------------- clean up
    def _clash(self, extra: Optional[Dict[int, Point]] = None) -> float:
        pos = dict(self.pos)
        if extra:
            pos.update(extra)
        keys = list(pos)
        bonded = {(min(bd.a, bd.b), max(bd.a, bd.b)) for bd in self.mol.bonds}
        score = 0.0
        for i in range(len(keys)):
            for j in range(i + 1, len(keys)):
                a, b = keys[i], keys[j]
                if (min(a, b), max(a, b)) in bonded:
                    continue
                d = _dist(pos[a], pos[b])
                if d < 0.95:
                    score += (0.95 - d) ** 2 + (1.0 if d < 0.3 else 0.0)
        return score

    def _mirror_all(self) -> None:
        for a, p in self.pos.items():
            self.pos[a] = (p[0], -p[1])

    def _untangle(self) -> None:
        if self._clash() == 0:
            return
        for _ in range(3):
            improved = False
            for bd in self.mol.bonds:
                key = (min(bd.a, bd.b), max(bd.a, bd.b))
                if key in self.ring_bonds or bd.a not in self.pos:
                    continue
                for root, other in ((bd.a, bd.b), (bd.b, bd.a)):
                    side = self._side(other, root)
                    if len(side) <= 1 or len(side) > len(self.pos) / 2 + 1:
                        continue
                    before = self._clash()
                    if before == 0:
                        return
                    p, q = self.pos[root], self.pos[other]
                    ang = math.atan2(q[1] - p[1], q[0] - p[0])
                    c, s = math.cos(2 * ang), math.sin(2 * ang)
                    trial = {}
                    for a in side:
                        x, y = _sub(self.pos[a], p)
                        trial[a] = (p[0] + x * c + y * s, p[1] + x * s - y * c)
                    if self._clash(trial) < before - 1e-6:
                        self.pos.update(trial)
                        improved = True
            if not improved:
                break

    def _normalize(self) -> None:
        xs = [p[0] for p in self.pos.values()]
        ys = [p[1] for p in self.pos.values()]
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        for a, p in self.pos.items():
            self.pos[a] = (round(p[0] - cx, 6) + 0.0, round(p[1] - cy, 6) + 0.0)

    def overlaps(self) -> int:
        """Pairs of unbonded atoms drawn closer than half a bond."""
        keys = list(self.pos)
        bonded = {(min(bd.a, bd.b), max(bd.a, bd.b)) for bd in self.mol.bonds}
        count = 0
        for i in range(len(keys)):
            for j in range(i + 1, len(keys)):
                a, b = keys[i], keys[j]
                if (min(a, b), max(a, b)) not in bonded and _dist(self.pos[a], self.pos[b]) < 0.5:
                    count += 1
        return count

    def bounds(self) -> Tuple[float, float, float, float]:
        xs = [p[0] for p in self.pos.values()]
        ys = [p[1] for p in self.pos.values()]
        return min(xs), min(ys), max(xs), max(ys)
