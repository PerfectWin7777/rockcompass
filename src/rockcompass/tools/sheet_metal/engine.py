"""Flat patterns (developments) of sheet metal parts, computed on the mean diameter; no drawing here.

- cylinder: a rectangle pi Dm x H;
- oblique cylinder: h(phi) = h0 + R (1 - cos phi) tan(alpha), over a length pi Dm;
- frustum of a right cone: slant height g = sqrt(H^2 + (R - r)^2), development radii
  Rg = g R / (R - r) and rg = Rg - g, sector angle theta = 360 R / Rg;
- branch on a main pipe (perpendicular axes that meet): h(phi) = H - sqrt(Rc^2 - (r cos phi)^2);
- segmented elbow of n elements: cut angle beta = A / (2 (n - 1)), half-element
  h(phi) = (Rc - r cos phi) tan(beta), phi = 0 at the inside of the bend;
- bent part: L = sum of the flat portions + sum of (pi alpha / 180) (Ri + k e).
"""

import math
from typing import Any, Dict, List, Tuple

from .schema import SheetMetalSpec


def angles(n: int) -> List[float]:
    """Angles of the generatrices 0..n (phi = 0 for generatrix 0)."""
    return [2 * math.pi * i / n for i in range(n + 1)]


def generatrix_label(i: int, n: int) -> str:
    """Symmetric numbering of the generatrices: 0 1 2 ... n/2 ... 2 1 0."""
    return str(i if i <= n // 2 else n - i)


def generatrix_heights(spec: SheetMetalSpec) -> List[float]:
    """Lengths of the generatrices 0..n of a cylindrical part."""
    n = spec.generatrices
    if spec.part == "cylinder":
        return [spec.height] * (n + 1)
    r = spec.mean(spec.diameter) / 2
    if spec.part == "oblique_cylinder":
        t = math.tan(math.radians(spec.cut_angle))
        return [spec.min_height + r * (1 - math.cos(a)) * t for a in angles(n)]
    if spec.part == "branch":
        rc = spec.mean(spec.main_diameter) / 2
        # generatrix 0 is the left outline of the elevation (x = -r); the main pipe is seen end on
        return [spec.height - math.sqrt(max(rc * rc - (r * math.cos(a)) ** 2, 0.0)) for a in angles(n)]
    if spec.part == "elbow":
        beta = math.radians(cut_angle(spec))
        return [(spec.bend_radius - r * math.cos(a)) * math.tan(beta) for a in angles(n)]
    raise ValueError(spec.part)


def cut_angle(spec: SheetMetalSpec) -> float:
    """Elbow: angle (degrees) of each cut plane with the cross-section."""
    return spec.bend_angle / (2 * (spec.elements - 1))


def cone(spec: SheetMetalSpec) -> Dict[str, float]:
    R, r = spec.mean(spec.large_diameter) / 2, spec.mean(spec.small_diameter) / 2
    g = math.hypot(spec.height, R - r)
    Rg = g * R / (R - r)
    return {"R": R, "r": r, "g": g, "Rg": Rg, "rg": Rg - g, "theta": 360 * R / Rg}


def bent_part(spec: SheetMetalSpec) -> Dict[str, Any]:
    e, ri, k = spec.thickness, spec.inner_radius, spec.neutral_factor
    arcs = [math.pi * abs(a) / 180 * (ri + k * e) for a in spec.bend_angles]
    return {"arcs": arcs, "length": sum(spec.straight_lengths) + sum(arcs), "neutral_radius": ri + k * e}


def bent_profile(spec: SheetMetalSpec) -> Tuple[List[Tuple[float, float]], List[int]]:
    """Mid-line of a bent part (mm): flats and arcs at mid-thickness; also the index where each flat starts."""
    rn = spec.inner_radius + spec.thickness / 2
    pts = [(0.0, 0.0)]
    starts = []
    heading = 0.0
    for i, length in enumerate(spec.straight_lengths):
        starts.append(len(pts) - 1)
        x, y = pts[-1]
        pts.append((x + length * math.cos(heading), y + length * math.sin(heading)))
        if i < len(spec.bend_angles):
            a = math.radians(spec.bend_angles[i])
            side = 1 if a > 0 else -1
            cx = pts[-1][0] - side * rn * math.sin(heading)
            cy = pts[-1][1] + side * rn * math.cos(heading)
            start = math.atan2(pts[-1][1] - cy, pts[-1][0] - cx)
            for s in range(1, 11):
                ang = start + a * s / 10
                pts.append((cx + rn * math.cos(ang), cy + rn * math.sin(ang)))
            heading += a
    return pts, starts


def _r(value: float) -> float:
    return round(value, 1) + 0.0


def facts(spec: SheetMetalSpec) -> Dict[str, Any]:
    out: Dict[str, Any] = {"part": spec.part, "unit": "mm", "thickness_mm": spec.thickness}
    if spec.part == "frustum":
        c = cone(spec)
        out.update({"mean_diameters_mm": [_r(2 * c["R"]), _r(2 * c["r"])],
                    "slant_height_g_mm": _r(c["g"]),
                    "development_outer_radius_R_mm": _r(c["Rg"]),
                    "development_inner_radius_r_mm": _r(c["rg"]),
                    "sector_angle_theta_deg": round(c["theta"], 2)})
    elif spec.part == "bent_part":
        b = bent_part(spec)
        out.update({"developed_length_mm": _r(b["length"]), "neutral_radius_mm": _r(b["neutral_radius"]),
                    "bend_allowances_mm": [_r(a) for a in b["arcs"]],
                    "flat_lengths_mm": list(spec.straight_lengths),
                    "blank_mm": [_r(b["length"]), spec.width]})
    else:
        dm = spec.mean(spec.diameter)
        hs = generatrix_heights(spec)
        n = spec.generatrices
        out.update({"mean_diameter_mm": _r(dm), "developed_length_mm": _r(math.pi * dm),
                    "generatrix_lengths_mm": {str(i): _r(h) for i, h in enumerate(hs[: n // 2 + 1])}})
        if spec.part == "cylinder":
            out["blank_mm"] = [_r(math.pi * dm), spec.height]
        if spec.part == "elbow":
            out.update({"cut_angle_beta_deg": round(cut_angle(spec), 2), "elements": spec.elements,
                        "half_elements": 2, "full_elements": spec.elements - 2,
                        "note": "generatrix lengths of a half-element; a full element is twice these lengths"})
        if spec.part == "branch":
            out["main_mean_diameter_mm"] = _r(spec.mean(spec.main_diameter))
    return out
