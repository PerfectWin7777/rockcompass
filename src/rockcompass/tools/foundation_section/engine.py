"""Geometry and quantities of a wall foundation section (no drawing here).

Coordinates are in centimetres, x across the wall (0 on its axis), y upwards
from the bottom of the trench. The quantities are exact: areas of the
cross-section times the wall length, the backfill being what is left of the
trench under the natural ground once the concrete and the wall are in.
"""

import math
from dataclasses import dataclass
from typing import Dict, List, Sequence, Tuple

from .schema import FoundationSectionSpec

Point = Tuple[float, float]

BLOCKS_PER_M2 = 12.5          # 20 x 40 cm face blocks with their joints
WALL_NAMES = {"blocks": "block wall", "bricks": "brick wall", "rubble": "rubble stone wall",
              "concrete": "concrete wall"}


@dataclass(frozen=True)
class Levels:
    """Heights (cm) above the bottom of the trench."""
    bottom: float
    lean_top: float
    footing_top: float      # top of the rectangular part
    sloped_top: float       # where the wall starts
    wall_top: float
    ring_beam_top: float
    ground: float           # natural ground level


def levels(spec: FoundationSectionSpec) -> Levels:
    y1 = spec.lean_thickness
    y2 = y1 + spec.footing_height
    y3 = y2 + spec.sloped_top_height
    y4 = y3 + spec.wall_height
    return Levels(0.0, y1, y2, y3, y4, y4 + spec.ring_beam_height, y3 + spec.ground_above_footing)


def widths(spec: FoundationSectionSpec) -> Dict[str, float]:
    lean = spec.footing_width + 2 * spec.lean_overhang
    return {"wall": spec.wall_thickness, "footing": spec.footing_width, "lean": lean,
            "trench": lean + 2 * spec.trench_overwidth}


def outlines(spec: FoundationSectionSpec) -> Dict[str, List[Point]]:
    """The parts of the section as polygons (cm), counterclockwise."""
    lv, w = levels(spec), widths(spec)
    t, f, l, tr = w["wall"] / 2, w["footing"] / 2, w["lean"] / 2, w["trench"] / 2
    parts: Dict[str, List[Point]] = {}
    if spec.lean_thickness > 0:
        parts["lean"] = [(-l, 0.0), (l, 0.0), (l, lv.lean_top), (-l, lv.lean_top)]
    parts["footing"] = [(-f, lv.lean_top), (f, lv.lean_top), (f, lv.footing_top), (-f, lv.footing_top)]
    if spec.sloped_top_height > 0:
        parts["sloped_top"] = [(-f, lv.footing_top), (f, lv.footing_top), (t, lv.sloped_top), (-t, lv.sloped_top)]
    parts["wall"] = [(-t, lv.sloped_top), (t, lv.sloped_top), (t, lv.wall_top), (-t, lv.wall_top)]
    if spec.ring_beam_height > 0:
        parts["ring_beam"] = [(-t, lv.wall_top), (t, lv.wall_top), (t, lv.ring_beam_top), (-t, lv.ring_beam_top)]
    parts["trench"] = [(-tr, 0.0), (tr, 0.0), (tr, lv.ground), (-tr, lv.ground)]
    return parts


def area(pts: Sequence[Point]) -> float:
    return abs(0.5 * sum(pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1] for i in range(len(pts))))


def clip_below(pts: Sequence[Point], y: float) -> List[Point]:
    """The part of a convex polygon under the line at height ``y`` (Sutherland-Hodgman)."""
    out: List[Point] = []
    for i, p in enumerate(pts):
        q = pts[(i + 1) % len(pts)]
        p_in, q_in = p[1] <= y + 1e-12, q[1] <= y + 1e-12
        if p_in:
            out.append(p)
        if p_in != q_in:
            t = (y - p[1]) / (q[1] - p[1])
            out.append((p[0] + t * (q[0] - p[0]), y))
    return out


def quantities(spec: FoundationSectionSpec) -> Dict[str, object]:
    """Quantities for the whole wall length, in m, m2, m3, kg and units."""
    lv, w, parts = levels(spec), widths(spec), outlines(spec)
    length = spec.wall_length
    cm2 = 1e-4                                       # cm2 -> m2
    a = {name: area(poly) * cm2 for name, poly in parts.items()}
    buried = sum(area(clip_below(parts[n], lv.ground)) for n in parts if n != "trench") * cm2
    backfill = max(0.0, a["trench"] - buried)
    reinforced = a["footing"] + a.get("sloped_top", 0.0) + a.get("ring_beam", 0.0)
    if spec.wall_material == "concrete":
        reinforced += a["wall"]
    volumes = {
        "excavation": a["trench"] * length,
        "lean_concrete": a.get("lean", 0.0) * length,
        "footing": a["footing"] * length,
        "sloped_top": a.get("sloped_top", 0.0) * length,
        "ring_beam": a.get("ring_beam", 0.0) * length,
    }
    if spec.wall_material == "concrete":
        volumes["concrete_wall"] = a["wall"] * length
    volumes["reinforced_concrete_total"] = reinforced * length
    volumes["backfill"] = backfill * length
    volumes["surplus_spoil"] = (a["trench"] - backfill) * length
    q: Dict[str, object] = {
        "trench_width_m": w["trench"] / 100,
        "trench_depth_m": lv.ground / 100,
        "volumes_m3": {k: round(v, 4) for k, v in volumes.items()},
    }
    if spec.wall_material != "concrete":
        masonry = spec.wall_height / 100 * length
        q["masonry_area_m2"] = round(masonry, 4)
        per_m2 = spec.units_per_m2 or (BLOCKS_PER_M2 if spec.wall_material == "blocks" else None)
        if per_m2:
            q["units_per_m2"] = per_m2
            q["masonry_units"] = math.ceil(masonry * per_m2 - 1e-9)
    if spec.slab:
        q["slab_m3_per_m"] = round(spec.slab.thickness * spec.slab.width * cm2, 4)
        q["hardcore_m3_per_m"] = round(spec.slab.hardcore * spec.slab.width * cm2, 4)
    cement = volumes["reinforced_concrete_total"] * spec.cement_reinforced + volumes["lean_concrete"] * spec.cement_lean
    q["cement_kg"] = round(cement, 2)
    q["cement_bags"] = math.ceil(cement / spec.cement_bag - 1e-9)
    return q


def part_names(spec: FoundationSectionSpec) -> List[Tuple[str, str]]:
    """(key, name) of every part shown, in the order of the numbers ①, ②, ..."""
    lv = levels(spec)
    names = []
    if spec.lean_thickness > 0:
        names.append(("lean", "lean concrete"))
    names.append(("footing", "footing"))
    if spec.sloped_top_height > 0:
        names.append(("sloped_top", "sloped top"))
    names.append(("wall", WALL_NAMES[spec.wall_material]))
    if spec.ring_beam_height > 0:
        names.append(("ring_beam", "ring beam"))
    if lv.ground > lv.footing_top + 1e-9 and widths(spec)["trench"] > spec.wall_thickness:
        names.append(("backfill", "backfill"))
    if spec.slab:
        if spec.slab.hardcore > 0:
            names.append(("hardcore", "hardcore"))
        names.append(("slab", "slab on grade"))
    return names


def facts(spec: FoundationSectionSpec) -> Dict[str, object]:
    q = quantities(spec)
    out: Dict[str, object] = {"units": {"sizes": "cm", "lengths": "m", "areas": "m2", "volumes": "m3",
                                        "cement": "kg"},
                              "wall_length_m": spec.wall_length}
    out.update(q)
    if spec.labels == "numbers":
        out["part_numbers"] = {str(i): name for i, (_, name) in enumerate(part_names(spec), 1)}
    note = ("Volumes for the whole wall length. Reinforced concrete = footing + sloped top + ring beam"
            + (" + concrete wall" if spec.wall_material == "concrete" else "")
            + f", at {spec.cement_reinforced:g} kg of cement per m3; blinding at {spec.cement_lean:g} kg/m3. "
              "Backfill = trench under the natural ground minus what the concrete and the wall fill. "
              "No bulking or wastage factor is applied.")
    out["note"] = note
    return out
