"""Computations of the ``stereonet`` tool: vectors, projections, intersections, statistics, contours.

Axes: x points east, y north, z up. A line of trend t and plunge p is the unit
vector (cos p sin t, cos p cos t, -sin p). Every element is plotted in the
lower hemisphere: a vector that points up is replaced by its opposite, which
is the same line. The upper hemisphere view is the lower one rotated by 180
degrees.

Projections of a lower-hemisphere unit vector (x, y, z), for a net of radius 1:

- Schmidt (equal-area, Lambert): (x, y) / sqrt(1 - z)
- Wulff (equal-angle, stereographic): (x, y) / (1 - z)
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np

from .schema import PALETTE, StereonetSpec

Vec = np.ndarray


# -- vectors -------------------------------------------------------------------
def line_vector(trend: float, plunge: float) -> Vec:
    t, p = math.radians(trend), math.radians(plunge)
    return np.array([math.cos(p) * math.sin(t), math.cos(p) * math.cos(t), -math.sin(p)])


def pole_of_plane(dip_direction: float, dip: float) -> Tuple[float, float]:
    """Trend and plunge of the pole (normal) of a plane."""
    return (dip_direction + 180.0) % 360.0, 90.0 - dip


def plane_of_pole(trend: float, plunge: float) -> Tuple[float, float]:
    """Dip direction and dip of the plane whose pole is the given line."""
    return (trend + 180.0) % 360.0, 90.0 - plunge


def plane_normal(dip_direction: float, dip: float) -> Vec:
    return line_vector(*pole_of_plane(dip_direction, dip))


def lower(v: Vec) -> Vec:
    v = np.asarray(v, dtype=float)
    n = np.linalg.norm(v)
    if n < 1e-12:
        raise ValueError("null vector")
    v = v / n
    return -v if v[2] > 0 else v


def trend_plunge(v: Vec) -> Tuple[float, float]:
    """Trend and plunge of the line carried by a vector (either sense)."""
    v = lower(v)
    plunge = math.degrees(math.asin(max(-1.0, min(1.0, -v[2]))))
    if plunge > 90 - 1e-9:
        return 0.0, 90.0
    trend = round(math.degrees(math.atan2(v[0], v[1])) % 360.0, 9) % 360.0
    if abs(v[2]) < 1e-9 and trend >= 180.0:
        trend -= 180.0  # a horizontal line: report the end between 0 and 180
    return trend, plunge


def angle_between_lines(a: Vec, b: Vec) -> float:
    """Acute angle in degrees between two lines."""
    c = abs(float(np.dot(a, b)) / (np.linalg.norm(a) * np.linalg.norm(b)))
    return math.degrees(math.acos(min(1.0, c)))


def intersection(dd1: float, dip1: float, dd2: float, dip2: float) -> Optional[Vec]:
    """The line common to two planes, or None when they are parallel."""
    v = np.cross(plane_normal(dd1, dip1), plane_normal(dd2, dip2))
    if np.linalg.norm(v) < 1e-9:
        return None
    return lower(v)


# -- projection -----------------------------------------------------------------
def project(v: Vec, net: str, hemisphere: str = "lower") -> Tuple[float, float]:
    """Position of a line on a net of radius 1."""
    x, y, z = lower(v)
    d = math.sqrt(max(0.0, 1.0 - z)) if net == "schmidt" else (1.0 - z)
    X, Y = x / d, y / d
    return (-X, -Y) if hemisphere == "upper" else (X, Y)


def unproject(X: np.ndarray, Y: np.ndarray, net: str, hemisphere: str = "lower") -> np.ndarray:
    """Unit vectors (lower hemisphere) of points of the net; points outside are taken on the primitive."""
    X = np.asarray(X, dtype=float)
    Y = np.asarray(Y, dtype=float)
    if hemisphere == "upper":
        X, Y = -X, -Y
    rho = np.hypot(X, Y)
    scale = np.where(rho > 1.0, 1.0 / np.maximum(rho, 1e-12), 1.0)
    X, Y = X * scale, Y * scale
    rho2 = np.minimum(X * X + Y * Y, 1.0)
    if net == "schmidt":
        z = rho2 - 1.0
        f = np.sqrt(np.maximum(0.0, 2.0 - rho2))
    else:
        z = -(1.0 - rho2) / (1.0 + rho2)
        f = 2.0 / (1.0 + rho2)
    return np.stack([X * f, Y * f, z], axis=-1)


def projected_radius(plunge: float, net: str) -> float:
    """Distance from the centre of a line of given plunge, on a net of radius 1."""
    theta = math.radians(90.0 - plunge)
    return math.sqrt(2.0) * math.sin(theta / 2) if net == "schmidt" else math.tan(theta / 2)


def great_circle(dip_direction: float, dip: float, net: str, hemisphere: str, step: float = 2.0
                 ) -> List[Tuple[float, float]]:
    """Points of the trace of a plane, from one end of its strike line to the other."""
    s = line_vector((dip_direction - 90.0) % 360.0, 0.0)
    d = line_vector(dip_direction, dip)
    n = int(round(180.0 / step))
    pts = []
    for i in range(n + 1):
        phi = math.radians(180.0 * i / n)
        v = math.cos(phi) * s + math.sin(phi) * d
        if v[2] > 1e-12:
            v = -v
        x, y, z = v
        dd = math.sqrt(max(0.0, 1.0 - z)) if net == "schmidt" else (1.0 - z)
        X, Y = x / dd, y / dd
        pts.append((-X, -Y) if hemisphere == "upper" else (X, Y))
    return pts


def small_circle(axis: Vec, half_angle: float, net: str, hemisphere: str, step: float = 3.0
                 ) -> List[List[Tuple[float, float]]]:
    """Runs of points of a cone around an axis; the cone is cut where it crosses the primitive."""
    a = np.asarray(axis, dtype=float) / np.linalg.norm(axis)
    helper = np.array([0.0, 0.0, 1.0]) if abs(a[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    b = np.cross(a, helper)
    b /= np.linalg.norm(b)
    c = np.cross(a, b)
    alpha = math.radians(half_angle)
    runs: List[List[Tuple[float, float]]] = []
    current: List[Tuple[float, float]] = []
    side = None
    n = int(round(360.0 / step))
    for i in range(n + 1):
        psi = math.radians(360.0 * i / n)
        v = math.cos(alpha) * a + math.sin(alpha) * (math.cos(psi) * b + math.sin(psi) * c)
        up = v[2] > 0
        if side is not None and up != side:
            if len(current) > 1:
                runs.append(current)
            current = []
        side = up
        current.append(project(v, net, hemisphere))
    if len(current) > 1:
        runs.append(current)
    if len(runs) > 1 and runs[0][0] == runs[-1][-1] or (len(runs) > 1 and
                                                         _close(runs[0][0], runs[-1][-1])):
        runs[0] = runs[-1][:-1] + runs[0]
        runs.pop()
    return runs


def _close(p, q, tol=1e-9):
    return abs(p[0] - q[0]) < tol and abs(p[1] - q[1]) < tol


def net_grid(net: str, step: int) -> List[Tuple[List[Tuple[float, float]], bool]]:
    """Great circles through the N-S axis and small circles around it, every ``step`` degrees.

    Each curve comes with a flag that is true for the lines every 10 degrees.
    """
    curves = []
    north = np.array([0.0, 1.0, 0.0])
    east, down = np.array([1.0, 0.0, 0.0]), np.array([0.0, 0.0, -1.0])
    sample = 2.0 if step >= 5 else 3.0
    for dip in range(step, 90, step):
        for dd in (90.0, 270.0):
            curves.append((great_circle(dd, float(dip), net, "lower", sample), dip % 10 == 0))
    for alpha in range(step, 180, step):
        if alpha == 90:
            continue
        a = math.radians(alpha)
        n = int(round(180.0 / sample))
        pts = []
        for i in range(n + 1):
            psi = math.pi * i / n
            v = math.cos(a) * north + math.sin(a) * (math.cos(psi) * east + math.sin(psi) * down)
            pts.append(project(v, net))
        curves.append((pts, alpha % 10 == 0))
    return curves


# -- statistics -------------------------------------------------------------------
@dataclass
class DatasetStats:
    n: int
    vectors: np.ndarray
    eigenvalues: Tuple[float, float, float]
    eigenvectors: Tuple[Vec, Vec, Vec]
    mean: Vec
    resultant: float
    kappa: Optional[float]
    alpha95: Optional[float]
    shape: Optional[float]
    strength: Optional[float]


def dataset_vectors(values: Sequence[dict], kind: str) -> np.ndarray:
    if kind == "lines":
        return np.array([line_vector(v["trend"], v["plunge"]) for v in values])
    return np.array([plane_normal(v["dip_direction"], v["dip"]) for v in values])


def symmetric_eigen(T: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """Eigenvalues (decreasing) and eigenvectors (columns) of a symmetric 3x3 matrix."""
    w, V = np.linalg.eigh(T)
    order = np.argsort(w)[::-1]
    return w[order], V[:, order]


def dataset_stats(values: Sequence[dict], kind: str) -> DatasetStats:
    vecs = dataset_vectors(values, kind)
    n = len(vecs)
    T = vecs.T @ vecs / n
    w, V = symmetric_eigen(T)
    e1 = lower(V[:, 0])
    signs = np.where(vecs @ e1 >= 0, 1.0, -1.0)
    s = (vecs * signs[:, None]).sum(axis=0)
    R = float(np.linalg.norm(s))
    mean = lower(s) if R > 1e-12 else e1
    kappa = alpha95 = None
    if n >= 2 and n - R > 1e-12:
        kappa = (n - 1) / (n - R)
        arg = 1 - (n - R) / R * ((1 / 0.05) ** (1 / (n - 1)) - 1)
        alpha95 = math.degrees(math.acos(max(-1.0, min(1.0, arg))))
    elif n >= 2:
        kappa, alpha95 = math.inf, 0.0
    lam = [max(float(x), 1e-12) for x in w]
    shape = strength = None
    if lam[1] / lam[2] > 1 + 1e-9:
        shape = math.log(lam[0] / lam[1]) / math.log(lam[1] / lam[2])
    strength = math.log(lam[0] / lam[2])
    return DatasetStats(n=n, vectors=vecs, eigenvalues=(float(w[0]), float(w[1]), float(w[2])),
                        eigenvectors=(lower(V[:, 0]), lower(V[:, 1]), lower(V[:, 2])), mean=mean,
                        resultant=R, kappa=kappa, alpha95=alpha95, shape=shape, strength=strength)


# -- density contours -------------------------------------------------------------
def kamb_k(n: int) -> float:
    """Concentration of the exponential Kamb weighting for n data (Vollmer, 1995)."""
    return 2.0 * (1.0 + n / 9.0)


def density_grid(vectors: np.ndarray, net: str, hemisphere: str, cells: int = 80
                 ) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Density in multiples of a uniform distribution on a square grid over the net (radius 1).

    Every datum is an axis: the weight of a datum seen from a node is
    exp(k(|cos a| - 1)), a being the angle between them. A uniform
    distribution gives 1 everywhere, so the density also reads as the
    percentage of the data per 1 % of the area of the net.
    """
    xs = np.linspace(-1.02, 1.02, cells + 1)
    X, Y = np.meshgrid(xs, xs)
    U = unproject(X, Y, net, hemisphere)
    n = len(vectors)
    k = kamb_k(n)
    cos = np.abs(U.reshape(-1, 3) @ vectors.T)
    w = np.exp(k * (cos - 1.0)).sum(axis=1)
    expected = n * (1.0 - math.exp(-k)) / k
    D = (w / expected).reshape(X.shape)
    return X, Y, D


def auto_levels(dmax: float) -> List[float]:
    """Round contour levels below the maximum density: two to six of them when possible."""
    for step in (1, 2, 3, 4, 5, 10, 20, 50, 100):
        count = int(math.floor((dmax - 1e-9) / step))
        if count <= 6:
            if count >= 3:
                return [float(step * i) for i in range(1, count + 1)]
            break
    for step in (0.5, 0.25):
        count = int(math.floor((dmax - 1e-9) / step))
        if count >= 2:
            return [step * i for i in range(1, min(count, 6) + 1)]
    return [round(dmax / 2, 2)] if dmax > 0 else []


def marching_squares(X: np.ndarray, Y: np.ndarray, D: np.ndarray, level: float
                     ) -> List[List[Tuple[float, float]]]:
    """Polylines of the contour ``D = level``."""
    ny, nx = D.shape
    # a level that falls exactly on nodes would give segments of null length
    level = level + 1e-9 * (1.0 + abs(level))
    segs: List[Tuple[Tuple[float, float], Tuple[float, float]]] = []

    def interp(i0, j0, i1, j1):
        a, b = D[i0, j0], D[i1, j1]
        t = 0.5 if abs(b - a) < 1e-15 else (level - a) / (b - a)
        return (float(X[i0, j0] + t * (X[i1, j1] - X[i0, j0])), float(Y[i0, j0] + t * (Y[i1, j1] - Y[i0, j0])))

    above = D >= level
    for i in range(ny - 1):
        for j in range(nx - 1):
            c = (int(above[i, j]) | int(above[i, j + 1]) << 1 | int(above[i + 1, j + 1]) << 2
                 | int(above[i + 1, j]) << 3)
            if c in (0, 15):
                continue
            e = {
                "b": lambda: interp(i, j, i, j + 1), "r": lambda: interp(i, j + 1, i + 1, j + 1),
                "t": lambda: interp(i + 1, j, i + 1, j + 1), "l": lambda: interp(i, j, i + 1, j),
            }
            if c in (5, 10):
                centre = (D[i, j] + D[i, j + 1] + D[i + 1, j] + D[i + 1, j + 1]) / 4 >= level
                pairs = {5: (("l", "t"), ("b", "r")) if not centre else (("l", "b"), ("t", "r")),
                         10: (("b", "l"), ("r", "t")) if not centre else (("b", "r"), ("l", "t"))}[c]
            else:
                table = {1: ("l", "b"), 2: ("b", "r"), 3: ("l", "r"), 4: ("r", "t"), 6: ("b", "t"),
                         7: ("l", "t"), 8: ("t", "l"), 9: ("t", "b"), 11: ("t", "r"), 12: ("r", "l"),
                         13: ("r", "b"), 14: ("b", "l")}
                pairs = (table[c],)
            for a, b in pairs:
                segs.append((e[a](), e[b]()))
    return chain(segs)


def chain(segs) -> List[List[Tuple[float, float]]]:
    def key(p):
        return (round(p[0], 7), round(p[1], 7))

    ends: Dict[Tuple[float, float], List[int]] = {}
    segs = [(a, b) for a, b in segs if key(a) != key(b)]
    for idx, (a, b) in enumerate(segs):
        ends.setdefault(key(a), []).append(idx)
        ends.setdefault(key(b), []).append(idx)
    used = [False] * len(segs)
    lines = []
    for start in range(len(segs)):
        if used[start]:
            continue
        used[start] = True
        line = [segs[start][0], segs[start][1]]
        for forward in (True, False):
            while True:
                tip = line[-1] if forward else line[0]
                nxt = None
                for idx in ends.get(key(tip), []):
                    if not used[idx]:
                        nxt = idx
                        break
                if nxt is None:
                    break
                used[nxt] = True
                a, b = segs[nxt]
                other = b if key(a) == key(tip) else a
                if forward:
                    line.append(other)
                else:
                    line.insert(0, other)
        lines.append(line)
    return lines


# -- the figure as data -------------------------------------------------------------
def fmt_az(a: float) -> str:
    return f"{int(round(a)) % 360:03d}"


def fmt_dip(d: float) -> str:
    return f"{int(round(d)):02d}"


def fmt_plane(dd: float, dip: float, notation: str) -> str:
    if notation == "strike/dip":
        return f"{fmt_az((dd - 90) % 360)}/{fmt_dip(dip)}"
    return f"{fmt_az(dd)}/{fmt_dip(dip)}"


def fmt_line(trend: float, plunge: float) -> str:
    return f"{fmt_az(trend)}/{fmt_dip(plunge)}"


@dataclass
class Intersection:
    name: str
    a: str
    b: str
    trend: Optional[float]
    plunge: Optional[float]
    angle: float


@dataclass
class Layout:
    planes: List[dict] = field(default_factory=list)
    intersections: List[Intersection] = field(default_factory=list)
    stats: List[Optional[DatasetStats]] = field(default_factory=list)


def plane_labels(spec: StereonetSpec) -> List[str]:
    return [p.label or f"P{i + 1}" for i, p in enumerate(spec.planes)]


def line_labels(spec: StereonetSpec) -> List[str]:
    return [ln.label or f"L{i + 1}" for i, ln in enumerate(spec.lines)]


def compute(spec: StereonetSpec) -> Layout:
    lay = Layout()
    names = plane_labels(spec)
    index = {name: i for i, name in enumerate(names)}
    pairs: List[Tuple[int, int]] = []
    if spec.intersections is True:
        pairs = [(i, j) for i in range(len(names)) for j in range(i + 1, len(names))]
    elif isinstance(spec.intersections, list):
        pairs = [(index[a], index[b]) for a, b in spec.intersections]
    for k, (i, j) in enumerate(pairs):
        p, q = spec.planes[i], spec.planes[j]
        v = intersection(p.dip_direction, p.dip, q.dip_direction, q.dip)
        angle = angle_between_lines(plane_normal(p.dip_direction, p.dip), plane_normal(q.dip_direction, q.dip))
        if v is None:
            lay.intersections.append(Intersection(f"I{k + 1}", names[i], names[j], None, None, angle))
        else:
            t, pl = trend_plunge(v)
            lay.intersections.append(Intersection(f"I{k + 1}", names[i], names[j], t, pl, angle))
    for d in spec.datasets:
        lay.stats.append(dataset_stats(d.values, d.kind))
    return lay


def _r(x: Optional[float], nd: int = 1):
    if x is None:
        return None
    if isinstance(x, float) and math.isinf(x):
        return None
    return round(float(x), nd)


def facts(spec: StereonetSpec) -> Dict[str, object]:
    lay = compute(spec)
    out: Dict[str, object] = {
        "net": "Schmidt (equal-area)" if spec.net == "schmidt" else "Wulff (equal-angle)",
        "hemisphere": spec.hemisphere,
        "notation": spec.notation,
    }
    names = plane_labels(spec)
    if spec.planes:
        rows = []
        for name, p in zip(names, spec.planes):
            pt, pp = pole_of_plane(p.dip_direction, p.dip)
            rows.append({"label": name, "dip_direction": _r(p.dip_direction), "dip": _r(p.dip),
                         "strike_rhr": _r((p.dip_direction - 90) % 360), "pole_trend": _r(pt),
                         "pole_plunge": _r(pp)})
        out["planes"] = rows
    if spec.lines:
        out["lines"] = [{"label": name, "trend": _r(ln.trend), "plunge": _r(ln.plunge)}
                        for name, ln in zip(line_labels(spec), spec.lines)]
    if lay.intersections:
        out["intersections"] = [
            {"name": it.name, "planes": [it.a, it.b], "trend": _r(it.trend), "plunge": _r(it.plunge),
             "angle_between_planes": _r(it.angle), "parallel": it.trend is None}
            for it in lay.intersections]
    sets = []
    for i, (d, st) in enumerate(zip(spec.datasets, lay.stats)):
        item: Dict[str, object] = {"label": d.label or f"Set {i + 1}", "kind": d.kind, "n": st.n}
        mt, mp = trend_plunge(st.mean)
        if d.kind == "planes":
            dd, dip = plane_of_pole(mt, mp)
            item["mean_pole"] = {"trend": _r(mt), "plunge": _r(mp)}
            item["mean_plane"] = {"dip_direction": _r(dd), "dip": _r(dip)}
        else:
            item["mean_line"] = {"trend": _r(mt), "plunge": _r(mp)}
        item["resultant_length"] = _r(st.resultant, 3)
        item["fisher_kappa"] = _r(st.kappa, 2)
        item["alpha95"] = _r(st.alpha95, 1)
        item["eigenvalues"] = [_r(x, 3) for x in st.eigenvalues]
        item["shape_K"] = _r(st.shape, 2)
        g_t, g_p = trend_plunge(st.eigenvectors[2])
        gd, gdip = plane_of_pole(g_t, g_p)
        item["girdle_plane"] = {"dip_direction": _r(gd), "dip": _r(gdip)}
        item["girdle_axis"] = {"trend": _r(g_t), "plunge": _r(g_p)}
        if d.contours:
            X, Y, D = density_grid(st.vectors, spec.net, spec.hemisphere)
            inside = np.hypot(X, Y) <= 1.0
            Dm = np.where(inside, D, -1)
            idx = np.unravel_index(int(np.argmax(Dm)), D.shape)
            mx_t, mx_p = trend_plunge(unproject(X[idx], Y[idx], spec.net, spec.hemisphere))
            levels = d.levels or auto_levels(float(Dm.max()))
            item["contours"] = {"method": "exponential Kamb (Vollmer 1995)", "k": _r(kamb_k(st.n), 2),
                                "unit": "multiples of a uniform distribution (% per 1 % area)",
                                "levels": levels, "max_density": _r(float(Dm.max()), 2),
                                "max_at": {"trend": _r(mx_t), "plunge": _r(mx_p)}}
        sets.append(item)
    if sets:
        out["datasets"] = sets
    return out
