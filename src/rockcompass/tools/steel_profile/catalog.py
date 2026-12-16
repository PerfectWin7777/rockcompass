"""Catalogue of common hot-rolled steel sections, and their properties computed from the geometry.

Dimensions in mm follow Euronorm 19-57 and 53-62 (IPE, HEA, HEB), DIN 1026-1
(UPN) and EN 10056-1 (equal angles). The cross-section is drawn with its root
and toe radii, and the area, mass per metre, centroid, second moments of area,
elastic section moduli and radii of gyration are integrated over that outline.
The table masses (``ref_mass``) are kept only as a check: the computed values
agree with the published tables within about 2 %.
"""

import math
import re
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

Point = Tuple[float, float]
STEEL_DENSITY = 7850.0     # kg/m3

# I and H sections: h, b, tw, tf, r (mm), table mass (kg/m)
IPE = {80: (80, 46, 3.8, 5.2, 5, 6.0), 100: (100, 55, 4.1, 5.7, 7, 8.1), 120: (120, 64, 4.4, 6.3, 7, 10.4),
       140: (140, 73, 4.7, 6.9, 7, 12.9), 160: (160, 82, 5.0, 7.4, 9, 15.8), 180: (180, 91, 5.3, 8.0, 9, 18.8),
       200: (200, 100, 5.6, 8.5, 12, 22.4), 220: (220, 110, 5.9, 9.2, 12, 26.2),
       240: (240, 120, 6.2, 9.8, 15, 30.7), 270: (270, 135, 6.6, 10.2, 15, 36.1),
       300: (300, 150, 7.1, 10.7, 15, 42.2), 330: (330, 160, 7.5, 11.5, 18, 49.1),
       360: (360, 170, 8.0, 12.7, 18, 57.1), 400: (400, 180, 8.6, 13.5, 21, 66.3),
       450: (450, 190, 9.4, 14.6, 21, 77.6), 500: (500, 200, 10.2, 16.0, 21, 90.7),
       550: (550, 210, 11.1, 17.2, 24, 106.0), 600: (600, 220, 12.0, 19.0, 24, 122.0)}
HEA = {100: (96, 100, 5, 8, 12, 16.7), 120: (114, 120, 5, 8, 12, 19.9), 140: (133, 140, 5.5, 8.5, 12, 24.7),
       160: (152, 160, 6, 9, 15, 30.4), 180: (171, 180, 6, 9.5, 15, 35.5), 200: (190, 200, 6.5, 10, 18, 42.3),
       220: (210, 220, 7, 11, 18, 50.5), 240: (230, 240, 7.5, 12, 21, 60.3), 260: (250, 260, 7.5, 12.5, 24, 68.2),
       280: (270, 280, 8, 13, 24, 76.4), 300: (290, 300, 8.5, 14, 27, 88.3), 320: (310, 300, 9, 15.5, 27, 97.6),
       340: (330, 300, 9.5, 16.5, 27, 105.0), 360: (350, 300, 10, 17.5, 27, 112.0),
       400: (390, 300, 11, 19, 27, 125.0), 450: (440, 300, 11.5, 21, 27, 140.0), 500: (490, 300, 12, 23, 27, 155.0)}
HEB = {100: (100, 100, 6, 10, 12, 20.4), 120: (120, 120, 6.5, 11, 12, 26.7), 140: (140, 140, 7, 12, 12, 33.7),
       160: (160, 160, 8, 13, 15, 42.6), 180: (180, 180, 8.5, 14, 15, 51.2), 200: (200, 200, 9, 15, 18, 61.3),
       220: (220, 220, 9.5, 16, 18, 71.5), 240: (240, 240, 10, 17, 21, 83.2), 260: (260, 260, 10, 17.5, 24, 93.0),
       280: (280, 280, 10.5, 18, 24, 103.0), 300: (300, 300, 11, 19, 27, 117.0)}
# UPN channels: h, b, tw, t (mean flange thickness), r1, r2, table mass; inner flange faces slope at 8 %
UPN = {80: (80, 45, 6, 8, 8, 4, 8.64), 100: (100, 50, 6, 8.5, 8.5, 4.5, 10.6), 120: (120, 55, 7, 9, 9, 4.5, 13.4),
       140: (140, 60, 7, 10, 10, 5, 16.0), 160: (160, 65, 7.5, 10.5, 10.5, 5.5, 18.8),
       180: (180, 70, 8, 11, 11, 5.5, 22.0), 200: (200, 75, 8.5, 11.5, 11.5, 6, 25.3),
       220: (220, 80, 9, 12.5, 12.5, 6.5, 29.4), 240: (240, 85, 9.5, 13, 13, 6.5, 33.2),
       260: (260, 90, 10, 14, 14, 7, 37.9), 280: (280, 95, 10, 15, 15, 7.5, 41.8),
       300: (300, 100, 10, 16, 16, 8, 46.2)}
# Equal-leg angles: (a, t) -> r1, table mass
ANGLES = {(20, 3): (3.5, 0.882), (25, 3): (3.5, 1.12), (30, 3): (5, 1.36), (35, 4): (5, 2.09), (40, 4): (6, 2.42),
          (40, 5): (6, 2.97), (45, 5): (7, 3.38), (50, 5): (7, 3.77), (50, 6): (7, 4.47), (60, 6): (8, 5.42),
          (60, 8): (8, 7.09), (70, 7): (9, 7.38), (80, 8): (10, 9.63), (90, 9): (11, 12.2), (100, 10): (12, 15.0),
          (120, 12): (13, 21.6)}

FAMILY_NAMES = {"I": "I or H section", "U": "channel", "L": "equal-leg angle"}


@dataclass
class Profile:
    designation: str
    series: str                      # IPE, HEA, HEB, UPN, L
    family: str                      # I, U, L
    dims: Dict[str, float]           # mm
    outline: List[Point]             # outline in mm, origin at the lower left corner of the bounding box
    ref_mass: float

    @property
    def width(self) -> float:
        return max(x for x, _ in self.outline)

    @property
    def height(self) -> float:
        return max(y for _, y in self.outline)

    def properties(self) -> Dict[str, float]:
        """Section properties integrated over the outline (Green's theorem)."""
        pts = self.outline
        A = Sx = Sy = Ixx = Iyy = Ixy = 0.0
        for i in range(len(pts)):
            x0, y0 = pts[i - 1]
            x1, y1 = pts[i]
            cross = x0 * y1 - x1 * y0
            A += cross / 2
            Sx += (x0 + x1) * cross / 6
            Sy += (y0 + y1) * cross / 6
            Ixx += (y0 * y0 + y0 * y1 + y1 * y1) * cross / 12
            Iyy += (x0 * x0 + x0 * x1 + x1 * x1) * cross / 12
            Ixy += (x0 * y1 + 2 * x0 * y0 + 2 * x1 * y1 + x1 * y0) * cross / 24
        if A < 0:
            A, Sx, Sy, Ixx, Iyy, Ixy = -A, -Sx, -Sy, -Ixx, -Iyy, -Ixy
        xg, yg = Sx / A, Sy / A
        Iy = Ixx - A * yg * yg                 # strong axis y-y (horizontal), Eurocode notation
        Iz = Iyy - A * xg * xg                 # weak axis z-z (vertical)
        Iyz = Ixy - A * xg * yg
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        v_y = max(max(ys) - yg, yg - min(ys))
        v_z = max(max(xs) - xg, xg - min(xs))
        out = {
            "A_mm2": A, "xg_mm": xg, "yg_mm": yg, "Iy_mm4": Iy, "Iz_mm4": Iz, "Iyz_mm4": Iyz,
            "Wel_y_mm3": Iy / v_y, "Wel_z_mm3": Iz / v_z,
            "iy_mm": math.sqrt(Iy / A), "iz_mm": math.sqrt(Iz / A),
            "mass_kg_m": A * 1e-6 * STEEL_DENSITY,
        }
        if self.family == "L":
            # Principal axes u-u (strong, along the symmetry line) and v-v (weak) of an equal-leg angle.
            mean, half = (Iy + Iz) / 2, math.hypot((Iy - Iz) / 2, Iyz)
            out["Iu_mm4"], out["Iv_mm4"] = mean + half, mean - half
            out["iv_mm"] = math.sqrt((mean - half) / A)
        return out


# ----------------------------------------------------------------------------- geometry
def _fillet(prev: Point, corner: Point, nxt: Point, r: float, steps: int = 8) -> List[Point]:
    """Replace ``corner`` by an arc of radius r tangent to both sides."""
    if r <= 0:
        return [corner]
    ux, uy = prev[0] - corner[0], prev[1] - corner[1]
    vx, vy = nxt[0] - corner[0], nxt[1] - corner[1]
    lu, lv = math.hypot(ux, uy), math.hypot(vx, vy)
    ux, uy, vx, vy = ux / lu, uy / lu, vx / lv, vy / lv
    theta = math.acos(max(-1.0, min(1.0, ux * vx + uy * vy)))
    if theta < 1e-6 or abs(theta - math.pi) < 1e-6:
        return [corner]
    d = r / math.tan(theta / 2)
    p1 = (corner[0] + ux * d, corner[1] + uy * d)
    p2 = (corner[0] + vx * d, corner[1] + vy * d)
    bx, by = ux + vx, uy + vy
    lb = math.hypot(bx, by)
    h = r / math.sin(theta / 2)
    c = (corner[0] + bx / lb * h, corner[1] + by / lb * h)
    a1 = math.atan2(p1[1] - c[1], p1[0] - c[0])
    a2 = math.atan2(p2[1] - c[1], p2[0] - c[0])
    da = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
    return [(c[0] + r * math.cos(a1 + da * i / steps), c[1] + r * math.sin(a1 + da * i / steps))
            for i in range(steps + 1)]


def rounded(corners: List[Tuple[Point, float]]) -> List[Point]:
    out: List[Point] = []
    n = len(corners)
    for i, (p, r) in enumerate(corners):
        out += _fillet(corners[i - 1][0], p, corners[(i + 1) % n][0], r)
    return out


def i_outline(h, b, tw, tf, r) -> List[Point]:
    xl, xr = (b - tw) / 2, (b + tw) / 2
    return rounded([((0, 0), 0), ((b, 0), 0), ((b, tf), 0), ((xr, tf), r), ((xr, h - tf), r), ((b, h - tf), 0),
                    ((b, h), 0), ((0, h), 0), ((0, h - tf), 0), ((xl, h - tf), r), ((xl, tf), r), ((0, tf), 0)])


def u_outline(h, b, tw, t, r1, r2, slope=0.08) -> List[Point]:
    """UPN: inner flange faces slope at 8 %, thickness t measured at mid-width of the flange."""
    xm = tw + (b - tw) / 2

    def inner_y(x, bottom=True):
        y = t - slope * (x - xm)         # the flange gets thinner toward its tip
        return y if bottom else h - y
    return rounded([((0, 0), 0), ((b, 0), 0), ((b, inner_y(b)), r2), ((tw, inner_y(tw)), r1),
                    ((tw, inner_y(tw, False)), r1), ((b, inner_y(b, False)), r2), ((b, h), 0), ((0, h), 0)])


def l_outline(a, t, r1) -> List[Point]:
    r2 = r1 / 2
    return rounded([((0, 0), 0), ((a, 0), 0), ((a, t), r2), ((t, t), r1), ((t, a), r2), ((0, a), 0)])


# ----------------------------------------------------------------------------- designations
_DESIGNATION = re.compile(
    r"^\s*(?:(?P<fam>IPE|HEA|HEB|UPN|UPE|UAP)\s*(?P<size>\d{2,3})"
    r"|HE\s*(?P<hesize>\d{2,3})\s*(?P<heser>[AB])"
    r"|(?:L|ANGLE)\s*(?P<a>\d{2,3})\s*[xX×*]\s*(?P<a2>\d{1,3})(?:\s*[xX×*]\s*(?P<t>\d{1,2}))?)\s*$",
    re.IGNORECASE)


def parse(designation: str) -> Optional[Profile]:
    """``IPE 300``, ``HEA 200``, ``HE 200 B``, ``UPN 160``, ``L 50x50x5`` or ``L 50x5``; None if unknown."""
    m = _DESIGNATION.match(str(designation or ""))
    if not m:
        return None
    if m.group("hesize"):
        fam, size = "HE" + m.group("heser").upper(), int(m.group("hesize"))
    elif m.group("fam"):
        fam, size = m.group("fam").upper(), int(m.group("size"))
    else:
        a = int(m.group("a"))
        t = int(m.group("t")) if m.group("t") else int(m.group("a2"))
        if m.group("t") and int(m.group("a2")) != a:
            return None                       # unequal-leg angles are not in the catalogue yet
        if (a, t) not in ANGLES:
            return None
        r1, mass = ANGLES[(a, t)]
        return Profile(f"L {a}×{a}×{t}", "L", "L", {"a": a, "t": t, "r1": r1}, l_outline(a, t, r1), mass)
    table = {"IPE": IPE, "HEA": HEA, "HEB": HEB, "UPN": UPN}.get(fam)
    if not table or size not in table:
        return None
    if fam == "UPN":
        h, b, tw, t, r1, r2, mass = table[size]
        return Profile(f"UPN {size}", "UPN", "U", {"h": h, "b": b, "tw": tw, "t": t, "r1": r1, "r2": r2},
                       u_outline(h, b, tw, t, r1, r2), mass)
    h, b, tw, tf, r, mass = table[size]
    return Profile(f"{fam} {size}", fam, "I", {"h": h, "b": b, "tw": tw, "tf": tf, "r": r},
                   i_outline(h, b, tw, tf, r), mass)


def available() -> Dict[str, List[str]]:
    return {"IPE": [str(k) for k in IPE], "HEA": [str(k) for k in HEA], "HEB": [str(k) for k in HEB],
            "UPN": [str(k) for k in UPN], "L": [f"{a}x{a}x{t}" for a, t in ANGLES]}
