"""Parts and values of the ``building_section`` tool (no drawing here).

:func:`parts` gives the numbered parts of each section, in the order of their
numbers; the drawing places a mark on each of them. :func:`facts` gives the
values a solution needs: the floor designation and depth, the rise of a screed
to falls, the length and pitch of a rafter.
"""

import math
from typing import Dict, List, Tuple

from .schema import BuildingSectionSpec

LAYER_NAMES = {"screed_to_falls": "screed to falls", "vapour_barrier": "vapour barrier",
               "insulation": "thermal insulation", "waterproofing": "waterproofing membrane"}


def protection_name(spec: BuildingSectionSpec) -> str:
    return "protection (gravel)" if spec.protection == "gravel" else "protection (paving slabs)"


def has_upstand(spec: BuildingSectionSpec) -> bool:
    return spec.parapet and spec.upstand and "waterproofing" in spec.roof_layers


def parts(spec: BuildingSectionSpec) -> List[Tuple[str, str]]:
    """(key, name) of every part, in the order of their numbers 1, 2, 3..."""
    k = spec.kind
    out: List[Tuple[str, str]] = []
    if k == "rib_and_block_floor":
        out.append(("topping", "concrete topping"))
        if spec.show_mesh:
            out.append(("mesh", "welded mesh"))
        out += [("blocks", "hollow block"), ("joist", "precast joist")]
        if spec.show_wall:
            out += [("ring_beam", "ring beam"), ("wall", "load-bearing wall")]
    elif k == "solid_slab_floor":
        if spec.floor_finish == "tiles":
            out += [("tiles", "floor tiles"), ("screed", "mortar bed")]
        elif spec.floor_finish == "screed":
            out.append(("screed", "screed"))
        out += [("slab", "reinforced concrete slab"), ("bars", "bottom reinforcement")]
        if spec.show_wall:
            out.append(("wall", "load-bearing wall"))
    elif k == "timber_floor":
        out += [("boards", "floorboards"), ("batten", "batten")]
        if spec.batten_insulation:
            out.append(("insulation", "insulation"))
        out.append(("base", "base (slab or screed)"))
    elif k == "flat_roof":
        out.append(("slab", "roof slab"))
        for layer in spec.roof_layers:
            out.append((layer, protection_name(spec) if layer == "protection" else LAYER_NAMES[layer]))
        if spec.parapet:
            if has_upstand(spec):
                out.append(("upstand", "waterproofing upstand"))
            out.append(("parapet", "parapet"))
        out.append(("wall", "wall"))
    else:
        out += [("tie_beam", "tie beam"), ("rafter", "principal rafter"), ("king_post", "king post")]
        if spec.truss == "king_post_and_struts":
            out.append(("strut", "strut"))
        if spec.purlins_per_side:
            out.append(("purlin", "purlin"))
        if spec.ridge_purlin:
            out.append(("ridge_purlin", "ridge purlin"))
        if spec.walls:
            out.append(("wall", "supporting wall"))
    return out


def screed(spec: BuildingSectionSpec) -> Dict[str, float]:
    """Screed to falls: rise over the roof length and thicknesses (cm)."""
    fall = spec.slope_percent / 100 * spec.roof_length * 100
    return {"fall_cm": round(fall, 2), "thickness_low_cm": spec.min_thickness,
            "thickness_high_cm": round(spec.min_thickness + fall, 2),
            "mean_thickness_cm": round(spec.min_thickness + fall / 2, 2)}


def truss_geometry(spec: BuildingSectionSpec) -> Dict[str, float]:
    half = spec.span / 2
    return {"rafter_length_m": round(math.hypot(half, spec.rise), 3),
            "pitch_deg": round(math.degrees(math.atan2(spec.rise, half)), 1),
            "slope_percent": round(spec.rise / half * 100, 1)}


def facts(spec: BuildingSectionSpec) -> Dict[str, object]:
    out: Dict[str, object] = {"section": spec.kind}
    if spec.labels != "none":
        out["part_numbers"] = {str(i): name for i, (_, name) in enumerate(parts(spec), 1)}
    k = spec.kind
    if k == "rib_and_block_floor":
        out.update({"designation": f"{spec.block_height:g}+{spec.topping:g}",
                    "total_depth_cm": round(spec.block_height + spec.topping, 2),
                    "joist_spacing_cm": spec.joist_spacing,
                    "joists_per_metre": round(100 / spec.joist_spacing, 2),
                    "topping_concrete_m3_per_m2": round(spec.topping / 100, 4)})
    elif k == "solid_slab_floor":
        out.update({"slab_thickness_cm": spec.slab_thickness,
                    "concrete_m3_per_m2": round(spec.slab_thickness / 100, 4)})
    elif k == "timber_floor":
        out.update({"total_depth_cm": round(spec.batten_height + spec.board_thickness, 2),
                    "batten_spacing_cm": spec.batten_spacing,
                    "battens_per_metre": round(100 / spec.batten_spacing, 2)})
    elif k == "flat_roof":
        out.update({"layers_bottom_to_top": ["roof slab"] + [protection_name(spec) if layer == "protection"
                                                                  else LAYER_NAMES[layer] for layer in spec.roof_layers],
                    "roof": "accessible" if spec.protection == "paving" else "non-accessible",
                    "slope_percent": spec.slope_percent})
        if "screed_to_falls" in spec.roof_layers:
            out["screed_to_falls"] = dict(screed(spec), length_along_fall_m=spec.roof_length)
        if has_upstand(spec):
            out["upstand"] = "at least 15 cm above the protection (usual rule)"
    else:
        out.update({"span_m": spec.span, "rise_m": spec.rise, **truss_geometry(spec),
                    "purlins": 2 * spec.purlins_per_side + (1 if spec.ridge_purlin else 0)})
    return out
