"""Heights, groups, checks and figures of a stratigraphic log (no drawing here).

Everything that does not depend on the drawing engine lives here: the height
of every boundary, the vertical scale (with a minimum drawn thickness for thin
beds), the widths given by the grain sizes, the grouping of the margin
columns, the colours of the chronostratigraphic units after the
International Chronostratigraphic Chart, and the figures of the section
(thickness by lithology, sand to shale ratio, graded beds, sedimentation
rates when ages are given).
"""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .schema import CARBONATE_GRAINS, GRAINS, LITHOLOGIES, norm

# Colours of the International Chronostratigraphic Chart (RGB), by normalised name.
ICS = {
    "quaternary": (249, 249, 127), "holocene": (254, 242, 224), "pleistocene": (255, 242, 174),
    "neogene": (255, 230, 25), "pliocene": (255, 255, 153), "miocene": (255, 255, 0),
    "paleogene": (253, 154, 82), "oligocene": (254, 192, 122), "eocene": (253, 180, 108),
    "paleocene": (253, 167, 95), "tertiary": (253, 192, 82), "cenozoic": (242, 249, 29),
    "cretaceous": (127, 198, 78), "upper_cretaceous": (166, 216, 74), "lower_cretaceous": (140, 205, 87),
    "jurassic": (52, 178, 201), "upper_jurassic": (179, 227, 238), "middle_jurassic": (128, 207, 216),
    "lower_jurassic": (66, 174, 208), "triassic": (129, 43, 146), "upper_triassic": (189, 140, 195),
    "middle_triassic": (177, 104, 177), "lower_triassic": (152, 57, 153), "mesozoic": (103, 197, 202),
    "permian": (240, 64, 40), "carboniferous": (103, 165, 153), "pennsylvanian": (153, 194, 181),
    "mississippian": (103, 143, 102), "devonian": (203, 140, 55), "silurian": (179, 225, 182),
    "ordovician": (0, 146, 112), "cambrian": (127, 160, 86), "paleozoic": (153, 192, 141),
    "precambrian": (247, 67, 112), "proterozoic": (247, 53, 99), "neoproterozoic": (254, 179, 66),
    "mesoproterozoic": (253, 180, 98), "paleoproterozoic": (247, 67, 112), "archean": (240, 4, 127),
}
_WORDS = {
    "quaternaire": "quaternary", "neogene": "neogene", "paleogene": "paleogene", "tertiaire": "tertiary",
    "cenozoique": "cenozoic", "cretace": "cretaceous", "jurassique": "jurassic", "trias": "triassic",
    "triasique": "triassic", "mesozoique": "mesozoic", "permien": "permian", "carbonifere": "carboniferous",
    "devonien": "devonian", "silurien": "silurian", "ordovicien": "ordovician", "cambrien": "cambrian",
    "paleozoique": "paleozoic", "precambrien": "precambrian", "proterozoique": "proterozoic",
    "archeen": "archean", "late": "upper", "early": "lower", "superieur": "upper", "inferieur": "lower",
    "moyen": "middle", "sup": "upper", "inf": "lower", "lias": "lower_jurassic", "dogger": "middle_jurassic",
    "malm": "upper_jurassic",
}


def ics_color(name: Optional[str]) -> Optional[Tuple[int, int, int]]:
    """The chart colour of a unit name such as 'Upper Cretaceous' or 'Cretace superieur', if known."""
    if not name:
        return None
    words = [_WORDS.get(w, w) for w in norm(name).split("_") if w]
    words = [w for part in words for w in part.split("_")]
    position = [w for w in words if w in ("upper", "middle", "lower")]
    rest = [w for w in words if w not in ("upper", "middle", "lower")]
    for w in rest:
        if position and f"{position[0]}_{w}" in ICS:
            return ICS[f"{position[0]}_{w}"]
    for w in rest:
        if w in ICS:
            return ICS[w]
    return None


def width_fraction(index: float) -> float:
    """Width of the column, as a fraction of the widest, for a grain index from 0 (clay) to 10 (boulder)."""
    return 0.3 + 0.07 * max(0.0, min(10.0, index))


def nice_step(span: float, target: int = 8) -> float:
    if span <= 0:
        return 1.0
    raw = span / target
    mag = 10 ** math.floor(math.log10(raw))
    for k in (1, 2, 2.5, 5, 10):
        if raw <= k * mag:
            return k * mag
    return 10 * mag


def pack(items: Sequence[Tuple[float, float]], lo: float, hi: float, gap: float = 0.06) -> List[float]:
    """Centres of labels of given heights, as near their targets as possible without overlap, within [lo, hi].

    ``items`` are (target centre, height) pairs, any order; the result keeps that order.
    """
    order = sorted(range(len(items)), key=lambda i: items[i][0])
    ys = [0.0] * len(items)
    prev_top = lo - gap
    for i in order:
        t, h = items[i]
        y = max(t, prev_top + gap + h / 2)
        ys[i] = y
        prev_top = y + h / 2
    nxt_bottom = hi + gap
    for i in reversed(order):
        h = items[i][1]
        if ys[i] + h / 2 > nxt_bottom - gap:
            ys[i] = nxt_bottom - gap - h / 2
        nxt_bottom = ys[i] - h / 2
    return ys


class Bed:
    """A layer with its heights in the unit of the log and on the drawing."""

    def __init__(self, index: int, layer, base: float) -> None:
        self.index = index            # 1-based, from the base
        self.layer = layer
        self.base = base
        self.top = base + layer.thickness
        self.y0 = 0.0
        self.y1 = 0.0

    @property
    def thickness(self) -> float:
        return self.layer.thickness

    def grain_index(self, top: bool = False, scale: str = "auto") -> float:
        if scale == "none":
            return 10.0
        lay = self.layer
        name = lay.grain_top if top and lay.grain_top else lay.grain
        if name is not None:
            return float(GRAINS[name])
        return float(LITHOLOGIES[lay.lithology][0])

    def graded(self) -> Optional[str]:
        lay = self.layer
        if lay.grain and lay.grain_top and GRAINS[lay.grain] != GRAINS[lay.grain_top]:
            return "fining upward" if GRAINS[lay.grain_top] < GRAINS[lay.grain] else "coarsening upward"
        return None


class Section:
    """The beds and hiatuses of a log with their heights, and the checks that the input is consistent."""

    def __init__(self, spec) -> None:
        self.spec = spec
        self.beds: List[Bed] = []
        self.hiatuses: List[Tuple[float, Any, int]] = []   # (height, layer, index of the bed above)
        h = 0.0
        for layer in spec.layers:
            if layer.hiatus:
                self.hiatuses.append((h, layer, len(self.beds)))
                continue
            bed = Bed(len(self.beds) + 1, layer, h)
            self.beds.append(bed)
            h = bed.top
        self.total = h
        self._check_ages()
        self._check_positions()

    # -- checks -----------------------------------------------------------
    def _check_ages(self) -> None:
        seq: List[Tuple[float, str]] = []
        n = 0
        for layer in self.spec.layers:
            if not layer.hiatus:
                n += 1
            where = f"layer {n}" if not layer.hiatus else f"the hiatus above layer {n}"
            if layer.age_base is not None:
                seq.append((layer.age_base, f"base of {where}"))
            if layer.age_top is not None:
                seq.append((layer.age_top, f"top of {where}"))
        for (a, wa), (b, wb) in zip(seq, seq[1:]):
            if b > a + 1e-9:
                raise ValueError(f"the ages grow upward: {wb} is {b} Ma, older than the {wa} ({a} Ma); younger "
                                 "rocks lie above older ones (give the layers from the base, or set order "
                                 "'top_down')")

    def _check_positions(self) -> None:
        T = self.total
        for c in self.spec.curves:
            for h, _ in c.points:
                if not -1e-9 <= h <= T + 1e-9:
                    raise ValueError(f"curve '{c.name}': height {h} is outside the log (0 to {T:g})")
        for t in self.spec.trends:
            if t.base < -1e-9 or t.top > T + 1e-9:
                raise ValueError(f"trend from {t.base:g} to {t.top:g} is outside the log (0 to {T:g})")
        for m in self.spec.marks:
            if not -1e-9 <= m.height <= T + 1e-9:
                raise ValueError(f"mark at {m.height:g} is outside the log (0 to {T:g})")

    # -- vertical scale ----------------------------------------------------
    def layout(self) -> float:
        """Set the drawn heights of the beds (cm) and return the scale in cm per unit."""
        spec = self.spec
        m = spec.min_thickness
        if spec.scale:
            s = spec.scale
        else:
            target = spec.height
            s = target / self.total
            for _ in range(60):
                fixed = sum(m for b in self.beds if b.thickness * s < m)
                free = sum(b.thickness for b in self.beds if b.thickness * s >= m)
                if free <= 0:
                    break
                s_new = max((target - fixed) / free, 1e-6)
                if abs(s_new - s) < 1e-9:
                    break
                s = s_new
        y = 0.0
        for b in self.beds:
            b.y0 = y
            y += max(b.thickness * s, m)
            b.y1 = y
        self.scale = s
        self.drawn_height = y
        return s

    def y(self, h: float) -> float:
        """Drawn height (cm) of a height of the section."""
        for b in self.beds:
            if h <= b.top + 1e-12:
                f = 0.0 if b.thickness == 0 else (h - b.base) / b.thickness
                return b.y0 + max(0.0, min(1.0, f)) * (b.y1 - b.y0)
        return self.beds[-1].y1

    def label(self, h: float) -> float:
        """The value written on the scale for a height of the section."""
        if self.spec.axis == "depth":
            return self.spec.origin + (self.total - h)
        return self.spec.origin + h

    def exaggerated(self) -> List[int]:
        return [b.index for b in self.beds if b.thickness * self.scale < self.spec.min_thickness - 1e-9]

    # -- groups -----------------------------------------------------------
    def groups(self, key: str) -> List[Tuple[float, float, str]]:
        """Runs of neighbouring beds with the same value of a field: (base, top, value)."""
        out: List[Tuple[float, float, str]] = []
        for b in self.beds:
            v = getattr(b.layer, key)
            if v is None:
                continue
            if out and out[-1][2] == v and abs(out[-1][1] - b.base) < 1e-9:
                out[-1] = (out[-1][0], b.top, v)
            else:
                out.append((b.base, b.top, v))
        return out

    def uses_carbonate_grain(self) -> bool:
        return any(b.layer.grain in CARBONATE_GRAINS or b.layer.grain_top in CARBONATE_GRAINS for b in self.beds)


# --------------------------------------------------------------------------
# figures of the section
# --------------------------------------------------------------------------

SAND_OR_COARSER = {"sandstone", "sand", "conglomerate", "breccia", "arkose", "greywacke", "gravel"}
FINE_CLASTIC = {"claystone", "shale", "mudstone", "siltstone", "clay", "silt", "black_shale"}


def _r(v: float, n: int = 3) -> float:
    return round(v + 0.0, n)


def facts(spec) -> Dict[str, Any]:
    sec = Section(spec)
    sec.layout()
    T = sec.total
    unit = spec.unit
    by_lith: Dict[str, float] = {}
    for b in sec.beds:
        lay = b.layer
        if lay.secondary and lay.mix in ("mixed", "interbedded"):
            r = lay.ratio if lay.ratio is not None else (0.5 if lay.mix == "interbedded" else 0.3)
            by_lith[lay.lithology] = by_lith.get(lay.lithology, 0) + b.thickness * (1 - r)
            by_lith[lay.secondary] = by_lith.get(lay.secondary, 0) + b.thickness * r
        else:
            by_lith[lay.lithology] = by_lith.get(lay.lithology, 0) + b.thickness
    exposed = T - by_lith.get("covered", 0.0)
    lith = {k: {"thickness": _r(v), "percent_of_section": _r(100 * v / T, 1)}
            for k, v in sorted(by_lith.items(), key=lambda kv: -kv[1])}
    sand = sum(v for k, v in by_lith.items() if k in SAND_OR_COARSER)
    fine = sum(v for k, v in by_lith.items() if k in FINE_CLASTIC)
    beds = []
    for b in sec.beds:
        lay = b.layer
        row: Dict[str, Any] = {"bed": b.index, "base": _r(sec.label(b.base)), "top": _r(sec.label(b.top)),
                               "thickness": _r(b.thickness), "lithology": lay.lithology}
        if lay.secondary:
            row["secondary"] = f"{lay.secondary} ({lay.mix})"
        if lay.grain:
            row["grain"] = lay.grain + (f" to {lay.grain_top}" if lay.grain_top else "")
        if b.graded():
            row["grading"] = b.graded()
        if lay.base_contact:
            row["base_contact"] = lay.base_contact
        if lay.name:
            row["name"] = lay.name
        beds.append(row)
    out: Dict[str, Any] = {
        "total_thickness": _r(T), "unit": unit, "beds": len(sec.beds),
        "scale": f"{sec.y(T) / T:.3g} cm per {unit} on average" if not spec.scale else f"{spec.scale:g} cm per {unit}",
        "scale_label": "depth" if spec.axis == "depth" else "height",
        "base_value": _r(sec.label(0.0)), "top_value": _r(sec.label(T)),
        "lithologies": lith, "layers": beds,
    }
    if exposed < T:
        out["covered_thickness"] = _r(T - exposed)
        out["exposed_percent"] = _r(100 * exposed / T, 1)
    if sand + fine > 0:
        out["sand_percent_of_clastics"] = _r(100 * sand / (sand + fine), 1)
        if fine > 0:
            out["sand_to_shale_ratio"] = _r(sand / fine)
    carb = sum(v for k, v in by_lith.items() if LITHOLOGIES[k][1] == "carbonate")
    if carb:
        out["carbonate_percent"] = _r(100 * carb / T, 1)
    contacts = [{"height": _r(sec.label(b.base)), "contact": b.layer.base_contact, "above_bed": b.index - 1}
                for b in sec.beds if b.layer.base_contact in ("erosional", "unconformity", "fault")]
    if contacts:
        out["surfaces"] = contacts
    if sec.hiatuses:
        out["hiatuses"] = []
        for h, lay, above in sec.hiatuses:
            item: Dict[str, Any] = {"height": _r(sec.label(h)), "between_beds": [above, above + 1]}
            if lay.label:
                item["label"] = lay.label
            if lay.age_base is not None and lay.age_top is not None:
                item["missing_time_myr"] = _r(lay.age_base - lay.age_top)
            out["hiatuses"].append(item)
    graded = [{"bed": b.index, "trend": b.graded()} for b in sec.beds if b.graded()]
    if graded:
        out["graded_beds"] = graded
    seqs = _sequences(sec)
    if seqs:
        out["grain_size_sequences"] = seqs
    for key in ("system", "series", "stage", "formation", "member", "facies", "environment"):
        g = sec.groups(key)
        if g:
            out[{"series": "series", "facies": "facies"}.get(key, key + "s")] = [
                {"name": v, "base": _r(sec.label(a)), "top": _r(sec.label(c)), "thickness": _r(c - a)}
                for a, c, v in g]
    rates = _rates(sec)
    if rates:
        out["sedimentation_rates"] = rates
    ex = sec.exaggerated()
    if ex:
        out["beds_drawn_thicker_than_scale"] = ex
    if spec.marks:
        out["marks"] = [{"height": _r(sec.label(m.height)), "kind": m.kind, "label": m.label} for m in spec.marks]
    return out


def _sequences(sec: Section) -> List[Dict[str, Any]]:
    """Runs of three or more beds whose grain size falls (fining) or rises (coarsening) upward."""
    seq = []
    beds = [b for b in sec.beds if b.layer.lithology != "covered"]
    i = 0
    while i < len(beds) - 2:
        g = [beds[i].grain_index(), beds[i + 1].grain_index()]
        if g[1] == g[0]:
            i += 1
            continue
        sign = 1 if g[1] > g[0] else -1
        j = i + 1
        while j + 1 < len(beds):
            d = beds[j + 1].grain_index() - beds[j].grain_index()
            if d * sign > 0 and abs(beds[j + 1].base - beds[j].top) < 1e-9:
                j += 1
            else:
                break
        if j - i >= 2:
            seq.append({"beds": [beds[i].index, beds[j].index],
                        "base": _r(sec.label(beds[i].base)), "top": _r(sec.label(beds[j].top)),
                        "trend": "coarsening upward" if sign > 0 else "fining upward"})
            i = j
        else:
            i += 1
    return seq


def _rates(sec: Section) -> List[Dict[str, Any]]:
    """Sedimentation rates between successive dated levels (thickness / time), in units per Myr."""
    pts: List[Tuple[float, float]] = []
    for b in sec.beds:
        if b.layer.age_base is not None:
            pts.append((b.base, b.layer.age_base))
        if b.layer.age_top is not None:
            pts.append((b.top, b.layer.age_top))
    hiatus_at = {round(h, 9) for h, _, _ in sec.hiatuses}
    out = []
    for (h0, a0), (h1, a1) in zip(pts, pts[1:]):
        if h1 - h0 <= 1e-9 or a0 - a1 <= 1e-9:
            continue
        across = any(h0 + 1e-9 < h < h1 - 1e-9 for h in hiatus_at)
        out.append({"from": _r(sec.label(h0)), "to": _r(sec.label(h1)), "thickness": _r(h1 - h0),
                    "duration_myr": _r(a0 - a1), "rate_per_myr": _r((h1 - h0) / (a0 - a1)),
                    "rate_unit": f"{sec.spec.unit}/Myr", **({"includes_hiatus": True} if across else {})})
    return out
