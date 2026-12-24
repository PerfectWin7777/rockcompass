"""The ``stratigraphic_log`` tool: sedimentary logs and stratigraphic columns, drawn with TikZ."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Sequence, Tuple

from ...drafting.numbers import signed
from ...drafting.scales import text_factor
from ...registry import register
from ...style import Ink, Parts, current, ink as marks, part, wanted
from ...render.escape import safe_text
from .._base import BaseTool
from .engine import Section, facts, ics_color, nice_step, pack, width_fraction
from .schema import CARBONATE_ROW, CLASTIC_ROW, LITHOLOGIES, StratigraphicLogSpec
from .symbols import TINTS, glyph, lens_shapes, pattern, secondary

# ----------------------------------------------------------------------------
# words of the figure
# ----------------------------------------------------------------------------

HEADERS = {
    "en": {"system": "System", "series": "Series", "stage": "Stage", "formation": "Formation", "member": "Member",
           "ages": "Age (Ma)", "marks": "Samples", "height": "Height", "depth": "Depth", "names": "Bed",
           "lithology": "Lithology", "trends": "Trends", "structures": "Structures", "facies": "Facies",
           "environment": "Environment", "description": "Description", "grain": "Grain size",
           "mud": "mud", "sand": "sand", "gravel": "gravel", "legend": "Legend", "covered": "covered",
           "hiatus": "Hiatus", "unconformity": "Unconformity", "erosional": "Erosional surface",
           "gradational": "Gradational contact", "fault": "Fault", "uncertain": "Uncertain contact",
           "sample": "Sample", "photo": "Photograph", "fossil_bed": "Fossil bed", "key_bed": "Key bed",
           "note": "Note", "missing": "Myr missing", "carbonate": "Dunham"},
    "fr": {"system": r"Syst\`eme", "series": r"S\'erie", "stage": r"\'Etage", "formation": "Formation",
           "member": "Membre", "ages": r"\^Age (Ma)", "marks": r"\'Echantillons", "height": "Hauteur",
           "depth": "Profondeur", "names": "Banc", "lithology": "Lithologie", "trends": "Tendances",
           "structures": "Structures", "facies": r"Faci\`es", "environment": "Milieu",
           "description": "Description", "grain": r"Granulom\'etrie", "mud": "argile-silt", "sand": "sable",
           "gravel": "graviers", "legend": r"L\'egende", "covered": r"non affleurant", "hiatus": "Lacune",
           "unconformity": "Discordance", "erosional": r"Surface d'\'erosion", "gradational": "Passage progressif",
           "fault": "Faille", "uncertain": "Contact incertain", "sample": r"\'Echantillon", "photo": "Photographie",
           "fossil_bed": r"Niveau fossilif\`ere", "key_bed": r"Niveau rep\`ere", "note": "Note",
           "missing": "Ma manquants", "carbonate": "Dunham"},
}

FRENCH_NAMES = {
    "claystone": "Argilite", "shale": "Argile feuillet\\'ee (shale)", "mudstone": "Mudstone (p\\'elite)",
    "siltstone": "Siltite", "sandstone": "Gr\\`es", "conglomerate": "Conglom\\'erat", "breccia": "Br\\`eche",
    "arkose": "Arkose", "greywacke": "Grauwacke", "clay": "Argile", "silt": "Silt (limon)", "sand": "Sable",
    "gravel": "Graviers", "soil": "Sol", "laterite": "Lat\\'erite", "till": "Moraine (till)",
    "limestone": "Calcaire", "chalk": "Craie", "dolomite": "Dolomie", "marl": "Marne",
    "oolitic_limestone": "Calcaire oolithique", "bioclastic_limestone": "Calcaire bioclastique",
    "reef_limestone": "Calcaire r\\'ecifal", "travertine": "Travertin", "gypsum": "Gypse", "anhydrite": "Anhydrite",
    "halite": "Sel gemme (halite)", "chert": "Silex (chert)", "ironstone": "Minerai de fer",
    "phosphorite": "Phosphate", "coal": "Charbon", "lignite": "Lignite", "black_shale": "Argile noire",
    "tuff": "Tuf volcanique", "basalt": "Basalte", "andesite": "And\\'esite", "rhyolite": "Rhyolite",
    "volcanic_breccia": "Br\\`eche volcanique", "granite": "Granite", "gabbro": "Gabbro", "diorite": "Diorite",
    "schist": "Micaschiste", "gneiss": "Gneiss", "quartzite": "Quartzite", "marble": "Marbre", "slate": "Ardoise",
    "basement": "Socle cristallin", "covered": "Non affleurant",
    "planar_lamination": "Laminations planes", "cross_bedding": "Stratifications obliques",
    "trough_cross_bedding": "Stratifications en auges", "current_ripples": "Rides de courant",
    "wave_ripples": "Rides de vagues", "climbing_ripples": "Rides chevauchantes", "hummocky": "Hummocky (HCS)",
    "herringbone": "Stratifications en ar\\^ete de poisson", "graded_bedding": "Granoclassement normal",
    "reverse_grading": "Granoclassement inverse", "flaser": "Litage flaser", "lenticular": "Litage lenticulaire",
    "wavy_bedding": "Litage ondul\\'e", "convolute": "Laminations convolut\\'ees", "load_casts": "Figures de charge",
    "flute_casts": "Flute casts", "mud_cracks": "Fentes de dessiccation", "rain_prints": "Gouttes de pluie",
    "bioturbation": "Bioturbation", "burrows": "Terriers", "rootlets": "Traces de racines", "nodules": "Nodules",
    "concretions": "Concr\\'etions", "stylolites": "Stylolithes", "slump": "Slump", "imbrication": "Imbrication",
    "massive": "Massif", "mud_clasts": "Galets mous", "dish": "Structures en assiette", "fenestrae": "Fenestrae",
    "karst": "Karst", "hardground": "Surface durcie (hardground)",
    "ammonite": "Ammonites", "belemnite": "B\\'elemnites", "bivalve": "Bivalves", "gastropod": "Gast\\'eropodes",
    "brachiopod": "Brachiopodes", "crinoid": "Crino\\\"\\i des", "echinoid": "Oursins", "coral": "Coraux solitaires",
    "colonial_coral": "Coraux coloniaux", "bryozoan": "Bryozoaires", "sponge": "\\'Eponges",
    "trilobite": "Trilobites", "graptolite": "Graptolites", "foraminifera": "Foraminif\\`eres",
    "nummulite": "Nummulites", "ostracod": "Ostracodes", "radiolaria": "Radiolaires", "plant": "V\\'eg\\'etaux",
    "leaf": "Feuilles", "wood": "Bois", "spores": "Spores et pollens", "fish": "Poissons", "bone": "Os",
    "tooth": "Dents", "shell_fragments": "D\\'ebris coquilliers", "stromatolite": "Stromatolithes",
    "rudist": "Rudistes", "algae": "Algues",
}

ENGLISH_NAMES = {"hummocky": "Hummocky cross-stratification", "graded_bedding": "Normal grading",
                 "mud_clasts": "Mud clasts", "dish": "Dish structures", "spores": "Spores and pollen",
                 "shell_fragments": "Shell fragments", "covered": "Covered (no exposure)",
                 "black_shale": "Black shale", "basement": "Crystalline basement"}

TREND_FILL = {"fining": "black!12", "coarsening": "black!12", "transgressive": "blue!30", "deepening": "blue!30",
              "regressive": "red!30", "shallowing": "red!30", "thinning": "green!25", "thickening": "green!25"}
NARROW_UP = {"fining", "transgressive", "deepening", "thinning"}


def name_of(key: str, lang: str) -> str:
    if lang == "fr" and key in FRENCH_NAMES:
        return FRENCH_NAMES[key]
    return ENGLISH_NAMES.get(key, key.replace("_", " ").capitalize())


def _f(v: float) -> str:
    s = f"{v:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def _p(pt: Tuple[float, float]) -> str:
    return f"({_f(pt[0])},{_f(pt[1])})"


def _num(v: float) -> str:
    if abs(v - round(v)) < 1e-9:
        return str(int(round(v)))
    return f"{v:.2f}".rstrip("0").rstrip(".")


def render(prims: Sequence[Dict], color: str = "black", dx: float = 0.0, dy: float = 0.0) -> List[str]:
    """TikZ commands for geometry primitives, grouped into few paths."""
    out: List[str] = []
    lines: Dict[float, List[str]] = {}
    dots: Dict[float, List[str]] = {}
    rings: Dict[float, List[str]] = {}

    def P(pt):
        return _p((pt[0] + dx, pt[1] + dy))

    for pr in prims:
        k = pr["k"]
        if k == "line":
            lines.setdefault(pr.get("w", 0.3), []).append(" -- ".join(P(q) for q in pr["p"]))
        elif k == "dot":
            dots.setdefault(0, []).append(f"{P(pr['c'])} circle ({_f(pr['r'])})")
        elif k == "ring":
            rings.setdefault(pr.get("w", 0.3), []).append(f"{P(pr['c'])} circle ({_f(pr['r'])})")
        elif k == "poly":
            path = " -- ".join(P(q) for q in pr["p"]) + " -- cycle"
            opts = [f"line width={_f(pr.get('w', 0.3))}pt"]
            if pr.get("fill"):
                fill = color if pr["fill"] == "black" else pr["fill"]
                opts.append(f"fill={fill}")
            cmd = r"\filldraw" if pr.get("fill") and pr.get("stroke", True) else (
                r"\fill" if pr.get("fill") else r"\draw")
            if cmd == r"\fill":
                opts = opts[1:]
            out.append(rf"{cmd}[{', '.join(opts)}, draw={color}] {path};")
    for w, segs in lines.items():
        for i in range(0, len(segs), 60):
            out.append(rf"\draw[{color}, line width={_f(w)}pt, line cap=round] " + " ".join(segs[i:i + 60]) + ";")
    for _, segs in dots.items():
        for i in range(0, len(segs), 80):
            out.append(rf"\fill[{color}] " + " ".join(segs[i:i + 80]) + ";")
    for w, segs in rings.items():
        for i in range(0, len(segs), 80):
            out.append(rf"\draw[{color}, line width={_f(w)}pt] " + " ".join(segs[i:i + 80]) + ";")
    return out


def texture(prims: Sequence[Dict], color: str = "black") -> List[str]:
    """The pattern of a rock: marks on its bed, which a ``fill`` for the rock leaves as they are."""
    return [Ink(command) for command in render(prims, color)]


def ground(tint: str, path: str) -> List[str]:
    """The colour under a pattern; white is left out unless the style colours the rock."""
    return [rf"\fill[{tint}] {path};"] if tint != "white" or "fill" in current() else []


def _rgb(c: Tuple[int, int, int], lighten: float = 0.0) -> str:
    r, g, b = (int(round(v + (255 - v) * lighten)) for v in c)
    return f"{{rgb,255:red,{r};green,{g};blue,{b}}}"


def trend_lanes(trends) -> List[int]:
    """Lane of each trend, so that trends sharing heights stand side by side."""
    lanes: List[int] = []
    for i, t in enumerate(trends):
        lo, hi = sorted((t.base, t.top))
        taken = {lanes[j] for j, o in enumerate(trends[:i])
                 if lo < max(o.base, o.top) - 1e-9 and min(o.base, o.top) < hi - 1e-9}
        lanes.append(next(k for k in range(len(trends) + 1) if k not in taken))
    return lanes


def _crowded(labels: Sequence[Tuple[float, str]]) -> bool:
    """Whether labels written side by side at these x (cm) would touch (\\tiny, about 0.1 cm a character)."""
    k = text_factor()
    for (xa, a), (xb, b) in zip(labels, labels[1:]):
        if xb - xa < (len(a) + len(b)) / 2 * 0.1 * k + 0.05 * k:
            return True
    return False


def _text_width(layers, key: str, minimum: float) -> float:
    """Column width that fits the longest word of a text column."""
    words = [w for lay in layers for w in str(getattr(lay, key) or "").split()]
    longest = max((len(w) for w in words), default=0)
    return min(3.0, max(minimum, 0.13 * longest + 0.3))


def lay_names(bed, i: int) -> Tuple[str, str]:
    """The two names of a bed: its rock, and its own name or number from the base."""
    return bed.layer.lithology, bed.layer.name or f"layer_{i + 1}"


class _Log:
    def __init__(self, spec: StratigraphicLogSpec) -> None:
        self.spec = spec
        self.sec = Section(spec)
        self.sec.layout()
        self.lang = spec.language
        self.words = HEADERS[spec.language]
        self.blank = spec.blanks()
        self.H = self.sec.drawn_height
        self.W = spec.column_width
        self.cols: List[Tuple[str, float, float, Any]] = []   # (kind, x0, width, data)
        self.out: List[str] = Parts()

    # -- geometry ----------------------------------------------------------
    def num(self, v: float) -> str:
        return signed(_num(v), self.spec)

    def grain_scale(self) -> str:
        if "grain" in self.blank:
            return "none"
        return self.spec.grain_scale

    def widths(self, bed) -> Tuple[float, float]:
        gs = self.grain_scale()
        lay = bed.layer
        if gs == "none":
            return self.W, self.W
        b = width_fraction(bed.grain_index(False, gs)) * self.W
        t = width_fraction(bed.grain_index(True, gs)) * self.W
        return b, t

    def contact(self, i: int) -> str:
        """Kind of the contact at the base of bed i (0-based); the base of the log is 'base'."""
        if i == 0:
            return "base"
        bed = self.sec.beds[i]
        if any(above == i for _, _, above in self.sec.hiatuses):
            return bed.layer.base_contact if bed.layer.base_contact in ("unconformity", "fault") else "unconformity"
        return bed.layer.base_contact or "sharp"

    def curve(self, i: int, x0: float, x1: float) -> List[Tuple[float, float]]:
        """Points of the boundary at the base of bed i, from x0 to x1."""
        y = self.sec.beds[i].y0 if i < len(self.sec.beds) else self.H
        kind = self.contact(i) if i < len(self.sec.beds) else "top"
        if "limits" in self.blank and kind not in ("base", "top"):
            kind = "sharp"
        if kind in ("erosional", "unconformity") and x1 > x0:
            below = self.sec.beds[i - 1].y1 - self.sec.beds[i - 1].y0
            above = self.sec.beds[i].y1 - self.sec.beds[i].y0
            amp = min(0.07 if kind == "erosional" else 0.06, 0.35 * min(below, above))
            period = 0.9 if kind == "erosional" else 0.4
            n = max(2, int((x1 - x0) / 0.05))
            pts = []
            for k in range(n + 1):
                x = x0 + (x1 - x0) * k / n
                if kind == "erosional":
                    v = math.sin(2 * math.pi * x / period) + 0.45 * math.sin(2 * math.pi * x / (period * 0.37) + 1)
                    v = v / 1.45
                else:
                    v = math.sin(2 * math.pi * x / period)
                pts.append((x, y + amp * v))
            return pts
        return [(x0, y), (x1, y)]

    def polygon(self, i: int) -> List[Tuple[float, float]]:
        bed = self.sec.beds[i]
        wb, wt = self.widths(bed)
        bottom = self.curve(i, 0.0, wb)
        top = self.curve(i + 1, 0.0, wt) if i + 1 < len(self.sec.beds) else [(0.0, self.H), (wt, self.H)]
        return bottom + list(reversed(top))

    # -- columns -----------------------------------------------------------
    def plan(self) -> None:
        spec, show, sec = self.spec, self.spec.show, self.sec
        x = 0.0

        def add(kind, width, data=None):
            nonlocal x
            self.cols.append((kind, x, width, data))
            x += width

        ages = [lay for lay in spec.layers if lay.age_base is not None or lay.age_top is not None]
        if ages and wanted("ages", show.ages) and wanted("chronostratigraphy", show.chronostratigraphy):
            add("ages", 0.9)
        if wanted("chronostratigraphy", show.chronostratigraphy):
            for key in ("system", "series", "stage"):
                if sec.groups(key) or any(getattr(lay, key) for lay in spec.layers):
                    add(key, 0.75)
        if wanted("lithostratigraphy", show.lithostratigraphy):
            for key in ("formation", "member"):
                if sec.groups(key):
                    add(key, 0.75)
        if spec.marks:
            longest = max((len(m.label or "") for m in spec.marks), default=0)
            add("marks", max(1.1, 0.55 + 0.095 * min(longest, 20)))
        if wanted("axis", show.axis):
            add("axis", 1.0)
        if wanted("names", show.names) and any(b.layer.name for b in sec.beds):
            longest = max(len(b.layer.name or "") for b in sec.beds)
            add("names", max(0.6, 0.2 + 0.1 * min(longest, 8)))
        add("lithology", self.W + 0.3)
        if spec.trends:
            self.trend_lanes = trend_lanes(spec.trends)
            add("trends", 0.25 + 0.55 * (max(self.trend_lanes, default=0) + 1))
        nsym = max((len(b.layer.structures) + len(b.layer.fossils) for b in sec.beds), default=0)
        if wanted("structures", show.structures) and nsym:
            add("structures", max(1.0, 0.42 * min(nsym, 4) + 0.2))
        for c in spec.curves:
            add("curve", spec.curve_width, c)
        if wanted("facies", show.facies) and sec.groups("facies"):
            add("facies", _text_width(spec.layers, "facies", 1.1))
        if wanted("environment", show.environment) and sec.groups("environment"):
            add("environment", _text_width(spec.layers, "environment", 2.2))
        if wanted("description", show.description) and (any(b.layer.description or b.layer.color for b in sec.beds) or sec.hiatuses
                                 or show.thickness):
            add("description", spec.description_width)
        self.total_width = x

    def col(self, kind: str):
        for c in self.cols:
            if c[0] == kind:
                return c
        return None

    # -- drawing -----------------------------------------------------------
    def draw(self) -> str:
        self.plan()
        out = self.out
        out.append(r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily]")
        for kind, x0, w, data in self.cols:
            if kind in ("system", "series", "stage", "formation", "member", "facies", "environment"):
                self.text_column(kind, x0, w)
            elif kind == "ages":
                self.ages(x0, w)
            elif kind == "marks":
                self.marks(x0, w)
            elif kind == "axis":
                self.axis(x0, w)
            elif kind == "names":
                self.names(x0, w)
            elif kind == "lithology":
                self.column(x0)
            elif kind == "trends":
                self.trends(x0, w)
            elif kind == "structures":
                self.structures(x0, w)
            elif kind == "curve":
                self.curve_column(x0, w, data)
            elif kind == "description":
                self.description(x0, w)
        self.hiatus_lines()
        top = self.headers()
        self.title(top)
        bottom = self.grain_axis()
        if wanted("legend", self.spec.show.legend) and "legend" not in self.blank:
            self.legend(bottom - 0.35)
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)

    # lithology column
    def column(self, x0: float) -> None:
        spec, out, sec = self.spec, self.out, self.sec
        blank_lith = "lithology" in self.blank
        out.append(rf"\begin{{scope}}[shift={{({_f(x0)},0)}}]")
        for i, bed in enumerate(sec.beds):
            lay = bed.layer
            rock, name = lay_names(bed, i)
            poly = self.polygon(i)
            path = " -- ".join(_p(q) for q in poly) + " -- cycle"
            if blank_lith:
                with part("layers", rock, name):
                    pass
                continue
            xs = [q[0] for q in poly]
            ys = [q[1] for q in poly]
            box = (min(xs), min(ys), max(xs), max(ys))
            tint = TINTS.get(lay.lithology, "white") if spec.colors else "white"
            if lay.lithology == "coal":
                tint = "black"
            ink = "white" if lay.lithology in ("coal", "lignite") else "black"
            seed = bed.index
            with part("layers"):
                with part(rock, name):
                    out.append(rf"\begin{{scope}}\clip {path};")
                    out.extend(ground(tint, rf"{_p((box[0], box[1]))} rectangle {_p((box[2], box[3]))}"))
                    if not (lay.secondary and lay.mix == "interbedded"):
                        out.extend(texture(pattern(lay.lithology, *box, symbols=spec.symbols, seed=seed), ink))
                # the second rock is in this layer, but it is not the first one: it takes the style of the
                # layer and its own, never the one of the rock around it
                if lay.secondary and lay.mix == "interbedded":
                    self.interbeds(bed, box, seed, name)
                elif lay.secondary:
                    r = lay.ratio if lay.ratio is not None else 0.3
                    if lay.mix == "mixed":
                        with part(name, lay.secondary):
                            out.extend(texture(secondary(lay.secondary, "mixed", *box, ratio=r, symbols=spec.symbols,
                                                         seed=seed), ink))
                    else:
                        for shape in lens_shapes(box[0], box[1], box[2], box[3], r, lay.mix == "nodules", seed):
                            with part(name, lay.secondary), marks(lay.secondary):   # not the colour of the bed around
                                sp = " -- ".join(_p(q) for q in shape) + " -- cycle"
                                st = TINTS.get(lay.secondary, "white") if spec.colors else "white"
                                out.append(rf"\begin{{scope}}\clip {sp};\fill[{st if st != 'white' else 'white'}] "
                                           rf"{_p((box[0], box[1]))} rectangle {_p((box[2], box[3]))};")
                                sx = [q[0] for q in shape]
                                sy = [q[1] for q in shape]
                                out.extend(texture(pattern(lay.secondary, min(sx), min(sy), max(sx), max(sy),
                                                           symbols=spec.symbols, seed=seed + 7), "black"))
                                out.append(r"\end{scope}")
                                out.append(Ink(rf"\draw[line width=0.4pt] {sp};"))
                out.append(r"\end{scope}")
        self.outline()
        out.append(r"\end{scope}")

    def interbeds(self, bed, box, seed: int, name: str) -> None:
        spec, out = self.spec, self.out
        lay = bed.layer
        r = lay.ratio if lay.ratio is not None else 0.5
        h = bed.y1 - bed.y0
        n = lay.beds or max(2, min(20, int(round(h / 0.35))))
        n = max(2, n)
        unit = h / n
        with part(lay.lithology, name):
            coloured = "fill" in current() or (spec.colors and TINTS.get(lay.lithology, "white") != "white")
        y = bed.y0
        for k in range(n):
            # each pair: primary then secondary
            y_mid = y + unit * (1 - r)
            y_top = y + unit
            for lith, a, b in ((lay.lithology, y, y_mid), (lay.secondary, y_mid, y_top)):
                with part(*((lith, name) if lith == lay.lithology else (name, lith))):
                    if b - a <= 1e-6:
                        continue
                    t = TINTS.get(lith, "white") if spec.colors else "white"
                    if lith == "coal":
                        t = "black"
                    out.append(rf"\begin{{scope}}\clip {_p((box[0], a))} rectangle {_p((box[2], b))};")
                    # a white rock hides the colour asked for the other one, which lies under the whole bed
                    out.extend(ground(t, rf"{_p((box[0], a))} rectangle {_p((box[2], b))}")
                               or ([rf"\fill[white] {_p((box[0], a))} rectangle {_p((box[2], b))};"]
                                   if coloured else []))
                    out.extend(texture(pattern(lith, box[0], a, box[2], b, symbols=spec.symbols, seed=seed + k),
                                       "white" if lith in ("coal", "lignite") else "black"))
                    out.append(r"\end{scope}")
            with part(name, "bed_lines"):
                out.append(rf"\draw[line width=0.25pt] {_p((box[0], y_mid))} -- {_p((box[2], y_mid))};")
                if k:
                    out.append(rf"\draw[line width=0.25pt] {_p((box[0], y))} -- {_p((box[2], y))};")
            y = y_top

    def outline(self) -> None:
        out, sec = self.out, self.sec
        lw = "line width=0.6pt"
        with part("outline"):
            out.append(rf"\draw[{lw}] (0,0) -- (0,{_f(self.H)});")
        n = len(sec.beds)
        for i, bed in enumerate(sec.beds):
            with part("outline"):
                wb, wt = self.widths(bed)
                out.append(rf"\draw[{lw}] {_p((wb, bed.y0))} -- {_p((wt, bed.y1))};")
        for i in range(n + 1):
            below = self.widths(sec.beds[i - 1])[1] if i > 0 else 0.0
            above = self.widths(sec.beds[i])[0] if i < n else 0.0
            lo, hi = min(below, above), max(below, above)
            if i == 0:
                with part("outline"):
                    out.append(rf"\draw[{lw}] (0,0) -- {_p((above, 0))};")
                    continue
            if i == n:
                with part("outline"):
                    out.append(rf"\draw[{lw}] {_p((0, self.H))} -- {_p((below, self.H))};")
                    continue
            kind = self.contact(i)
            if "limits" in self.blank:
                if hi - lo > 1e-6:
                    with part("outline"):
                        y = sec.beds[i].y0
                        out.append(rf"\draw[{lw}] {_p((lo, y))} -- {_p((hi, y))};")
                continue
            pts = self.curve(i, 0.0, hi)
            ylo = pts[0][1]
            for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
                if xa - 1e-12 <= lo <= xb + 1e-12:
                    ylo = ya + (yb - ya) * ((lo - xa) / (xb - xa) if xb > xa else 0.0)
                    break
            inner = [q for q in pts if q[0] < lo - 1e-9] + [(lo, ylo)]
            outer = [(lo, ylo)] + [q for q in pts if q[0] > lo + 1e-9]
            style = {"sharp": lw, "gradational": "line width=0.5pt, dashed", "erosional": "line width=0.8pt",
                     "unconformity": "line width=1.1pt", "fault": "line width=1pt, red!70!black",
                     "uncertain": "line width=0.5pt, densely dotted"}[kind]
            with part(("contacts", kind)[0], kind):
                if len(inner) > 1:
                    out.append(rf"\draw[{style}] " + " -- ".join(_p(q) for q in inner) + ";")
            with part("outline"):
                if len(outer) > 1 and hi - lo > 1e-6:
                    out.append(rf"\draw[{lw}] " + " -- ".join(_p(q) for q in outer) + ";")
            y = sec.beds[i].y0
            with part("contacts", "fault", "fault_arrows"):
                if kind == "fault":
                    for xx, s in ((hi * 0.3, 1), (hi * 0.7, -1)):
                        out.append(rf"\draw[red!70!black, line width=0.6pt, -{{Stealth[length=1.2mm, harpoon]}}] "
                                   rf"{_p((xx - s * 0.15, y + s * 0.08))} -- {_p((xx + s * 0.15, y + s * 0.08))};")
            with part("contacts", "uncertain"):
                if kind == "uncertain":
                    out.append(rf"\node[font=\scriptsize, fill=white, inner sep=0.5pt] at {_p((hi + 0.12, y))} {{?}};")

    def hiatus_lines(self) -> None:
        """A wavy line across the margin columns at each hiatus and unconformity."""
        lith = self.col("lithology")
        if not lith:
            return
        left = [c for c in self.cols if c[0] in ("system", "series", "stage", "formation", "member")]
        if not left:
            return
        x0 = left[0][1]
        x1 = left[-1][1] + left[-1][2]
        for i, bed in enumerate(self.sec.beds):
            if i and self.contact(i) == "unconformity" and "limits" not in self.blank:
                with part("contacts", "unconformity"):
                    y = bed.y0
                    n = max(2, int((x1 - x0) / 0.05))
                    pts = [(x0 + (x1 - x0) * k / n, y + 0.05 * math.sin(2 * math.pi * (x0 + (x1 - x0) * k / n) / 0.4))
                           for k in range(n + 1)]
                    self.out.append(r"\draw[line width=1.1pt] " + " -- ".join(_p(q) for q in pts) + ";")

    # margin columns
    def frame(self, x0: float, w: float) -> None:
        with part("frame"):
            self.out.append(rf"\draw[line width=0.4pt] {_p((x0, 0))} rectangle {_p((x0 + w, self.H))};")

    def text_column(self, kind: str, x0: float, w: float) -> None:
        out, sec = self.out, self.sec
        groups = sec.groups(kind)
        blanked = (kind in ("system", "series", "stage") and "chronostratigraphy" in self.blank) or (
            kind in ("formation", "member") and "lithostratigraphy" in self.blank) or kind in self.blank
        rotated = w < 1.0
        for a, b, v in groups:
            y0, y1 = sec.y(a), sec.y(b)
            if kind in ("system", "series", "stage") and not blanked:
                color = self.chrono_color(kind, a, b, v)
                with part(kind, v):
                    if color:
                        out.append(rf"\fill[fill={color}] {_p((x0, y0))} rectangle {_p((x0 + w, y1))};")
            with part("frame"):
                out.append(rf"\draw[line width=0.4pt] {_p((x0, y0))} -- {_p((x0 + w, y0))} {_p((x0, y1))} -- "
                           rf"{_p((x0 + w, y1))};")
            if blanked:
                continue
            text = safe_text(v, 60)
            h = y1 - y0
            with part(kind, v):
                if rotated:
                    length = 0.14 * len(v) + 0.1
                    if h < 0.25:
                        continue
                    scale = min(1.0, (h - 0.08) / length)
                    node = rf"\scalebox{{{_f(max(scale, 0.35))}}}{{{text}}}"
                    out.append(rf"\node[rotate=90, font=\scriptsize, inner sep=0] at {_p((x0 + w / 2, (y0 + y1) / 2))} "
                               rf"{{{node}}};")
                else:
                    lines = max(1, math.ceil(len(v) * 0.13 / max(w - 0.15, 0.3)))
                    font = r"\scriptsize" if lines * 0.3 < h else r"\tiny"
                    if lines * 0.22 > h + 0.1:
                        continue
                    out.append(rf"\node[font={font}, align=center, text width={_f(w - 0.15)}cm, inner sep=0] at "
                               rf"{_p((x0 + w / 2, (y0 + y1) / 2))} {{{text}}};")
        self.frame(x0, w)

    def chrono_color(self, kind: str, a: float, b: float, v: str) -> Optional[str]:
        c = ics_color(v)
        if c:
            return _rgb(c, 0.1 if kind == "stage" else 0.0)
        bed = next((bb for bb in self.sec.beds if bb.base >= a - 1e-9), None)
        if bed is None:
            return None
        for key in ("series", "system"):
            parent = getattr(bed.layer, key)
            c = ics_color(parent)
            if c and key != kind:
                return _rgb(c, 0.45)
        return None

    def ages(self, x0: float, w: float) -> None:
        out, sec = self.out, self.sec
        items = []
        for bed in sec.beds:
            lay = bed.layer
            if lay.age_base is not None:
                items.append((bed.y0, lay.age_base))
            if lay.age_top is not None:
                items.append((bed.y1, lay.age_top))
        for h, lay, _ in sec.hiatuses:
            y = sec.y(h)
            for v in (lay.age_base, lay.age_top):
                if v is not None:
                    items.append((y, v))
        seen = set()
        uniq = []
        for y, v in items:
            key = (round(y, 3), round(v, 4))
            if key not in seen:
                seen.add(key)
                uniq.append((y, v))
        ys = pack([(y, 0.26) for y, _ in uniq], 0.13, self.H - 0.13, 0.02)
        for (y, v), yy in zip(uniq, ys):
            with part("ages", f"age_{_num(v)}"):
                out.append(rf"\draw[line width=0.3pt] {_p((x0 + w - 0.12, y))} -- {_p((x0 + w, y))};")
                if abs(yy - y) > 0.02:
                    out.append(rf"\draw[black!50, line width=0.25pt] {_p((x0 + w - 0.12, y))} -- {_p((x0 + w - 0.2, yy))};")
                out.append(rf"\node[anchor=east, font=\tiny, inner sep=1pt] at {_p((x0 + w - 0.18, yy))} {{{self.num(v)}}};")

    def marks(self, x0: float, w: float) -> None:
        out, sec = self.out, self.sec
        xa = x0 + w - 0.12
        ys = pack([(sec.y(m.height), 0.24) for m in self.spec.marks], 0.0, self.H, 0.02)
        for m, yy in zip(self.spec.marks, ys):
            with part("marks", m.kind, *([m.label] if m.label else [])):
                y = sec.y(m.height)
                out.append(rf"\draw[black!60, line width=0.25pt] {_p((xa - 0.28, yy))} -- {_p((xa - 0.18, y))} -- "
                           rf"{_p((x0 + w, y))};")
                sym = {
                    "sample": rf"\fill {_p((xa, y))} -- ++(-0.16,0.08) -- ++(0,-0.16) -- cycle;",
                    "photo": rf"\draw[line width=0.4pt] {_p((xa - 0.17, y - 0.06))} rectangle {_p((xa, y + 0.06))}; "
                             rf"\draw[line width=0.4pt] {_p((xa - 0.085, y))} circle (0.035);",
                    "fault": rf"\draw[red!70!black, line width=0.6pt] {_p((xa - 0.18, y - 0.08))} -- {_p((xa, y + 0.08))};",
                    "fossil_bed": rf"\node[star, star points=5, fill=black, inner sep=0, minimum size=0.16cm] at "
                                  rf"{_p((xa - 0.08, y))} {{}};",
                    "key_bed": rf"\fill {_p((xa, y))} -- ++(-0.18,0.07) -- ++(0.05,-0.07) -- ++(-0.05,-0.07) -- cycle;",
                    "note": rf"\draw[line width=0.4pt] {_p((xa - 0.08, y))} circle (0.06);",
                }[m.kind]
                out.append(sym)
                if m.label:
                    out.append(rf"\node[anchor=east, font=\tiny, inner sep=1pt] at {_p((xa - 0.28, yy))} "
                               rf"{{{safe_text(m.label, 20)}}};")

    def axis(self, x0: float, w: float) -> None:
        out, sec, spec = self.out, self.sec, self.spec
        xa = x0 + w - 0.05
        with part("axis"):
            out.append(rf"\draw[line width=0.5pt] {_p((xa, 0))} -- {_p((xa, self.H))};")
        T = sec.total
        lo, hi = sorted((sec.label(0.0), sec.label(T)))
        step = nice_step(hi - lo, max(3, int(self.H / 1.3)))
        v = math.ceil(lo / step - 1e-9) * step
        ticks = []
        while v <= hi + 1e-9:
            h = (v - spec.origin) if spec.axis == "height" else T - (v - spec.origin)
            ticks.append((v, h))
            v += step
        for v, h in ticks:
            with part("axis", "tick_labels"):
                y = sec.y(h)
                out.append(rf"\draw[line width=0.4pt] {_p((xa, y))} -- {_p((xa - 0.12, y))} "
                           rf"node[left, font=\scriptsize, inner sep=1.5pt] {{{self.num(v)}}};")
        # minor ticks
        v = math.ceil(lo / (step / 2) - 1e-9) * (step / 2)
        while v <= hi + 1e-9:
            with part("axis", "ticks"):
                h = (v - spec.origin) if spec.axis == "height" else T - (v - spec.origin)
                out.append(rf"\draw[line width=0.3pt] {_p((xa, sec.y(h)))} -- {_p((xa - 0.06, sec.y(h)))};")
                v += step / 2

    def names(self, x0: float, w: float) -> None:
        out, sec = self.out, self.sec
        for bed in sec.beds:
            if bed.layer.name and bed.y1 - bed.y0 > 0.16:
                with part("names"):
                    out.append(rf"\node[font=\tiny, inner sep=0] at {_p((x0 + w / 2, (bed.y0 + bed.y1) / 2))} "
                               rf"{{{safe_text(bed.layer.name, 8)}}};")
            with part("frame"):
                out.append(rf"\draw[line width=0.3pt] {_p((x0, bed.y1))} -- {_p((x0 + w, bed.y1))};")
        self.frame(x0, w)

    def trends(self, x0: float, w: float) -> None:
        out, sec = self.out, self.sec
        if "trends" in self.blank:
            self.frame(x0, w)
            return
        lanes = max(self.trend_lanes, default=0) + 1
        lane_w = (w - 0.25) / lanes
        for t, lane in zip(self.spec.trends, self.trend_lanes):
            with part("trends", t.kind, *([t.label] if t.label else [])):
                y0, y1 = sec.y(t.base), sec.y(t.top)
                cx = x0 + 0.125 + lane_w * (lane + 0.5)
                half = 0.55 * 0.38
                if t.kind in NARROW_UP:
                    pts = [(cx - half, y0), (cx + half, y0), (cx, y1)]
                else:
                    pts = [(cx, y0), (cx + half, y1), (cx - half, y1)]
                out.append(rf"\filldraw[fill={TREND_FILL[t.kind]}, line width=0.4pt] " + " -- ".join(_p(q) for q in pts)
                           + " -- cycle;")
                if t.label and y1 - y0 > 0.5:
                    out.append(rf"\node[rotate=90, font=\tiny] at {_p((cx, (y0 + y1) / 2))} {{{safe_text(t.label, 30)}}};")
        self.frame(x0, w)

    def structures(self, x0: float, w: float) -> None:
        out, sec = self.out, self.sec
        if "structures" not in self.blank:
            for bed in sec.beds:
                items = bed.layer.structures + bed.layer.fossils
                if not items:
                    continue
                h = bed.y1 - bed.y0
                per_row = 4
                rows = math.ceil(len(items) / per_row)
                s = max(0.16, min(0.34, h / rows * 0.85))
                for k, name in enumerate(items):
                    with part("structures", name):
                        r, c = divmod(k, per_row)
                        n_in_row = min(per_row, len(items) - r * per_row)
                        cx = x0 + w / 2 + (c - (n_in_row - 1) / 2) * (s + 0.07)
                        cy = (bed.y0 + bed.y1) / 2 + ((rows - 1) / 2 - r) * (s + 0.05)
                        out.extend(render(glyph(name, cx, cy, s)))
        self.frame(x0, w)

    def curve_column(self, x0: float, w: float, c) -> None:
        out, sec = self.out, self.sec
        self.frame(x0, w)
        if "curves" in self.blank:
            return
        vals = [v for _, v in c.points]
        lo, hi = c.range if c.range else (min(vals), max(vals))
        if hi - lo < 1e-12:
            lo, hi = lo - 1, hi + 1
        if not c.range:
            st = nice_step(hi - lo, 4)
            lo, hi = math.floor(lo / st) * st, math.ceil(hi / st) * st
        st = nice_step(hi - lo, 4)
        pad = 0.15

        def X(v):
            f = (v - lo) / (hi - lo)
            if c.reverse:
                f = 1 - f
            return x0 + pad + f * (w - 2 * pad)

        values = []
        v = math.ceil(lo / st - 1e-9) * st
        while v <= hi + 1e-9:
            values.append(v)
            v += st
        # a narrow column (a log fitted to a print width): every other value is written
        every = 1
        while every < len(values) and _crowded([(X(v), _num(v)) for v in values[::every]]):
            every += 1
        for i, v in enumerate(values):
            with part("grid"):
                out.append(rf"\draw[black!15, line width=0.3pt] {_p((X(v), 0))} -- {_p((X(v), self.H))};")
            if i % every == 0:
                with part("tick_labels"):
                    out.append(rf"\node[font=\tiny, anchor=north] at {_p((X(v), -0.02))} {{{self.num(v)}}};")
        pts = sorted(c.points)
        path = [(X(max(lo, min(hi, val))), sec.y(h)) for h, val in pts]
        with part("curves", c.name):
            if c.style == "bars":
                for (xx, yy) in path:
                    out.append(rf"\draw[blue!60!black, line width=1.2pt] {_p((X(lo) if not c.reverse else X(hi), yy))} "
                               rf"-- {_p((xx, yy))};")
                return
        if c.fill:
            base = x0 + pad if not c.reverse else x0 + w - pad
            with part("curves", c.name, f"{c.name}_area"):
                out.append(rf"\fill[green!25] {_p((base, path[0][1]))} -- " + " -- ".join(_p(q) for q in path)
                           + rf" -- {_p((base, path[-1][1]))} -- cycle;")
        with part("curves", c.name):
            if c.style in ("line", "line_points"):
                out.append(r"\draw[blue!60!black, line width=0.7pt] " + " -- ".join(_p(q) for q in path) + ";")
            if c.style in ("points", "line_points"):
                out.append(r"\fill[blue!60!black] " + " ".join(f"{_p(q)} circle (0.04)" for q in path) + ";")

    def description(self, x0: float, w: float) -> None:
        out, sec, spec = self.out, self.sec, self.spec
        self.frame(x0, w)
        with part("frame"):
            for bed in sec.beds:
                out.append(rf"\draw[black!25, line width=0.25pt] {_p((x0, bed.y1))} -- {_p((x0 + 0.15, bed.y1))};")
        if "description" in self.blank:
            with part("frame"):
                for bed in sec.beds[:-1]:
                    out.append(rf"\draw[black!35, line width=0.3pt] {_p((x0, bed.y1))} -- {_p((x0 + w, bed.y1))};")
            return
        items = []
        for bed in sec.beds:
            lay = bed.layer
            parts = []
            if lay.description:
                parts.append(safe_text(lay.description, 300))
            if lay.color and wanted("rock_color", spec.show.color):
                parts.append(r"\textit{" + safe_text(lay.color, 40) + "}")
            if wanted("thickness", spec.show.thickness):
                parts.append(f"({self.num(bed.thickness)} {spec.unit})")
            if lay.lithology == "covered" and not lay.description:
                parts.insert(0, r"\textit{" + self.words["covered"] + "}")
            if not parts:
                continue
            items.append(((bed.y0 + bed.y1) / 2, " ".join(parts), lay_names(bed, bed.index)[1]))
        for h, lay, _ in sec.hiatuses:
            text = r"\textbf{" + self.words["hiatus"] + "}"
            if lay.label:
                text += ": " + safe_text(lay.label, 80)
            if lay.age_base is not None and lay.age_top is not None:
                text += f" ({self.num(lay.age_base - lay.age_top)} {self.words['missing']})"
            items.append((sec.y(h), text, "hiatus"))
        if not items:
            return
        tw = w - 0.2
        per_line = max(8, int(tw / 0.125))
        heights = []
        for _, text, _ in items:
            plain = len(text.replace(r"\textit{", "").replace(r"\textbf{", ""))
            heights.append(math.ceil(plain / per_line) * 0.29 + 0.04)
        ys = pack([(y, hh) for (y, _, _), hh in zip(items, heights)], 0.0, self.H, 0.04)
        for (y, text, hiatus), yy, hh in zip(items, ys, heights):
            with part("leaders"):
                if abs(yy - y) > 0.08:
                    out.append(rf"\draw[black!45, line width=0.3pt] {_p((x0, y))} -- {_p((x0 + 0.08, y))} -- "
                               rf"{_p((x0 + 0.1, yy))};")
            with part("description", f"description_{hiatus}" if hiatus != "hiatus" else hiatus):
                out.append(rf"\node[anchor=west, font=\scriptsize, text width={_f(tw - 0.05)}cm, align=left, inner sep=0, "
                           rf"text depth=0pt] at {_p((x0 + 0.15, yy))} {{{text}}};")

    # headers, title, axis, legend
    def headers(self) -> float:
        out = self.out
        spec = self.spec
        if not wanted("headers", spec.show.headers):
            return self.H + 0.1
        rotated = any(w < 1.2 for k, _, w, _ in self.cols if k not in ("lithology",))
        hb = 1.9 if rotated else 0.7
        y0, y1 = self.H, self.H + hb
        for kind, x0, w, data in self.cols:
            if kind == "curve":
                label = safe_text(data.name, 30) + (f" ({safe_text(data.unit, 20)})" if data.unit else "")
            elif kind == "axis":
                label = self.words["depth" if spec.axis == "depth" else "height"] + f" ({spec.unit})"
            else:
                label = self.words[kind]
            with part("headers", "frame"):
                out.append(rf"\draw[line width=0.4pt] {_p((x0, y0))} rectangle {_p((x0 + w, y1))};")
            fit = min(1.0, (w - 0.12) / max(0.2, 0.17 * text_factor() * len(label)))
            with part("headers", f"header_{data.name if kind == 'curve' else kind}"):
                if (w < 1.2 or fit < 0.75) and hb > 1:
                    out.append(rf"\node[rotate=90, font=\scriptsize\bfseries, anchor=west, inner sep=0] at "
                               rf"{_p((x0 + w / 2, y0 + 0.12))} {{\scalebox{{{_f(min(1, (hb - 0.25) / max(0.2, 0.19 * text_factor() * len(label))))}}}{{{label}}}}};")
                else:
                    out.append(rf"\node[font=\scriptsize\bfseries, align=center] at "
                               rf"{_p((x0 + w / 2, (y0 + y1) / 2))} {{\scalebox{{{_f(fit)}}}{{{label}}}}};")
        return y1

    def title(self, y: float) -> None:
        spec = self.spec
        cx = self.total_width / 2
        y += 0.2
        if spec.location:
            with part("location"):
                self.out.append(rf"\node[anchor=south, font=\footnotesize, text=black!70] at {_p((cx, y))} "
                                rf"{{{safe_text(spec.location, 80)}}};")
            y += 0.45
        if spec.title:
            with part("title"):
                self.out.append(rf"\node[anchor=south, font=\bfseries] at {_p((cx, y))} {{{safe_text(spec.title, 80)}}};")

    def grain_axis(self) -> float:
        lith = self.col("lithology")
        gs = self.grain_scale()
        bottom = -0.25
        for kind, x0, w, data in self.cols:
            if kind == "curve":
                bottom = min(bottom, -0.35)
        if not lith or gs == "none" or not wanted("grain_axis", self.spec.show.grain_axis):
            return bottom
        out = self.out
        x0 = lith[1]
        rows = []
        if gs in ("auto", "clastic", "both"):
            rows.append("clastic")
        if gs in ("carbonate", "both") or (gs == "auto" and self.sec.uses_carbonate_grain()):
            rows.append("carbonate")
        y = 0.0
        for k in range(11):
            with part("grain_axis", "ticks"):
                x = x0 + width_fraction(k) * self.W
                out.append(rf"\draw[black!35, line width=0.3pt] {_p((x, 0))} -- {_p((x, -0.08))};")
        for row in rows:
            labels = list(enumerate(CLASTIC_ROW)) if row == "clastic" else list(CARBONATE_ROW.items())
            # a narrow column (a log fitted to a print width): the labels stand upright
            # (capitals such as M and W are about twice as wide as the letters of the clastic codes)
            wide = 2 if row == "carbonate" else 1
            upright = _crowded([(x0 + width_fraction(k) * self.W, lab * wide) for k, lab in labels])
            place = "rotate=90, anchor=east" if upright else "anchor=north"
            depth = (0.06 * max(len(lab) for _, lab in labels) + 0.2) * text_factor() if upright else 0.3
            # too narrow even upright: every other code
            every = 2 if upright and 0.07 * self.W < 0.21 * text_factor() else 1
            if row == "clastic":
                for k, lab in labels[::every]:
                    x = x0 + width_fraction(k) * self.W
                    with part("grain_axis", "clastic_scale"):
                        out.append(rf"\node[font=\tiny, inner sep=0, {place}] at {_p((x, y - 0.12))} {{{lab}}};")
                y -= depth
            else:
                for k, lab in labels[::every]:
                    x = x0 + width_fraction(k) * self.W
                    with part("grain_axis", "carbonate_scale"):
                        out.append(rf"\node[font=\tiny, inner sep=0, {place}, text=cyan!50!black] at "
                                   rf"{_p((x, y - 0.12))} {{{lab}}};")
                first_x = x0 + width_fraction(2) * self.W
                word = self.words['carbonate']
                # the row's name stands left of its first letter, outside the column if there is no room
                name_x = first_x - 0.15
                if _crowded([(name_x - len(word) * 0.05 * text_factor(), word), (first_x, labels[0][1] * 2)]):
                    name_x = min(name_x, x0 - 0.05)
                with part("grain_axis", "carbonate_scale"):
                    out.append(rf"\node[font=\tiny, anchor=north east, inner sep=0, text=cyan!50!black] at "
                               rf"{_p((name_x, y - 0.12))} {{{word}}};")
                y -= depth
        if "clastic" in rows:
            groups = [(x0 + width_fraction(a) * self.W, x0 + width_fraction(b) * self.W, self.words[lab])
                      for lab, a, b in (("mud", 0, 1), ("sand", 2, 6), ("gravel", 7, 10))]
            # a narrow column: the group names stand upright under their brackets
            with part("grain_axis", "grain_groups"):
                upright = _crowded([((xa + xb) / 2, word) for xa, xb, word in groups])
            place = "rotate=90, anchor=east" if upright else "anchor=north"
            for xa, xb, word in groups:
                out.append(rf"\draw[black!50, line width=0.3pt] {_p((xa, y - 0.05))} -- {_p((xa, y - 0.1))} -- "
                           rf"{_p((xb, y - 0.1))} -- {_p((xb, y - 0.05))};")
                out.append(rf"\node[font=\tiny, {place}, inner sep=1pt] at {_p(((xa + xb) / 2, y - 0.1))} {{{word}}};")
            y -= (0.1 * max(len(w) for _, _, w in groups) + 0.25) * text_factor() if upright else 0.35
        with part("grain_axis", "grain_title"):
            out.append(rf"\node[font=\scriptsize\bfseries, anchor=north] at {_p((x0 + self.W / 2 + 0.15, y - 0.05))} "
                       rf"{{{self.words['grain']}}};")
        return min(bottom, y - 0.45)

    def legend(self, top: float) -> None:
        spec, sec, out = self.spec, self.sec, self.out
        liths: List[str] = []
        structs: List[str] = []
        contacts: List[str] = []
        for i, bed in enumerate(sec.beds):
            lay = bed.layer
            for l in (lay.lithology, lay.secondary):
                if l and l not in liths:
                    liths.append(l)
            for s in lay.structures + lay.fossils:
                if s not in structs:
                    structs.append(s)
            if i:
                c = self.contact(i)
                if c not in ("sharp", "base") and c not in contacts:
                    contacts.append(c)
        if "structures" in self.blank:
            structs = []
        if "limits" in self.blank:
            contacts = []
        if "lithology" in self.blank:
            liths = []
        kinds = []
        for m in spec.marks:
            if m.kind not in kinds:
                kinds.append(m.kind)
        entries = [("lith", l) for l in liths] + [("glyph", s) for s in structs] + \
                  [("contact", c) for c in contacts] + [("mark", k) for k in kinds]
        if not entries:
            return
        width = max(self.total_width, 9.0)
        cell = 3.3
        per_row = max(1, int(width // cell))
        with part("legend", "legend_title"):
            out.append(rf"\node[font=\scriptsize\bfseries, anchor=north west] at {_p((0, top))} {{{self.words['legend']}}};")
        y = top - 0.45
        for k, (kind, key) in enumerate(entries):
            with part("legend", key):
                r, c = divmod(k, per_row)
                x = c * cell
                yy = y - r * 0.55
                bx0, by0, bx1, by1 = x, yy - 0.4, x + 0.7, yy
                if kind == "lith":
                    tint = TINTS.get(key, "white") if spec.colors else "white"
                    if key == "coal":
                        tint = "black"
                    out.append(rf"\begin{{scope}}\clip {_p((bx0, by0))} rectangle {_p((bx1, by1))};")
                    out.extend(ground(tint, rf"{_p((bx0, by0))} rectangle {_p((bx1, by1))}"))
                    out.extend(texture(pattern(key, bx0, by0, bx1, by1, symbols=spec.symbols, seed=1),
                                       "white" if key in ("coal", "lignite") else "black"))
                    out.append(r"\end{scope}")
                    out.append(Ink(rf"\draw[line width=0.4pt] {_p((bx0, by0))} rectangle {_p((bx1, by1))};"))
                    label = name_of(key, self.lang)
                elif kind == "glyph":
                    out.extend(render(glyph(key, (bx0 + bx1) / 2, (by0 + by1) / 2, 0.34)))
                    label = name_of(key, self.lang)
                elif kind == "contact":
                    ym = (by0 + by1) / 2
                    if key in ("erosional", "unconformity"):
                        pts = [(bx0 + 0.7 * t / 14, ym + 0.05 * math.sin(2 * math.pi * t / 14 * (1.6 if key == "erosional" else 2.5)))
                               for t in range(15)]
                        out.append(rf"\draw[line width={'0.8' if key == 'erosional' else '1.1'}pt] "
                                   + " -- ".join(_p(q) for q in pts) + ";")
                    else:
                        style = {"gradational": "dashed, line width=0.5pt", "fault": "red!70!black, line width=1pt",
                                 "uncertain": "densely dotted, line width=0.5pt"}[key]
                        out.append(rf"\draw[{style}] {_p((bx0, ym))} -- {_p((bx1, ym))};")
                    label = self.words[key]
                else:
                    ym = (by0 + by1) / 2
                    xa = bx0 + 0.45
                    sym = {
                        "sample": rf"\fill {_p((xa, ym))} -- ++(-0.16,0.08) -- ++(0,-0.16) -- cycle;",
                        "photo": rf"\draw {_p((xa - 0.17, ym - 0.06))} rectangle {_p((xa, ym + 0.06))};",
                        "fault": rf"\draw[red!70!black, line width=0.6pt] {_p((xa - 0.18, ym - 0.08))} -- "
                                 rf"{_p((xa, ym + 0.08))};",
                        "fossil_bed": rf"\node[star, star points=5, fill=black, inner sep=0, minimum size=0.16cm] at "
                                      rf"{_p((xa - 0.08, ym))} {{}};",
                        "key_bed": rf"\fill {_p((xa, ym))} -- ++(-0.18,0.07) -- ++(0.05,-0.07) -- ++(-0.05,-0.07) -- cycle;",
                        "note": rf"\draw {_p((xa - 0.08, ym))} circle (0.06);",
                    }[key]
                    out.append(sym)
                    label = self.words[key]
                out.append(rf"\node[anchor=west, font=\scriptsize, align=flush left, text width={_f(cell - 0.95)}cm, inner sep=0] at "
                           rf"{_p((bx1 + 0.12, (by0 + by1) / 2))} {{{label}}};")


@register
class StratigraphicLogTool(BaseTool):
    name = "stratigraphic_log"
    reads_tikz = True
    aliases = ("strat_log", "sedimentary_log", "stratigraphic_column", "lithostratigraphic_log", "litholog",
               "well_log", "log_stratigraphique", "colonne_stratigraphique", "log_sedimentologique")
    domain = "geology"
    layout_strategy = "width"
    layout_width_field = ("column_width", "description_width", "curve_width")
    summary = ("Sedimentary logs and stratigraphic columns: layers from the base with lithology patterns (USGS or "
               "francophone), grain-size widths, contacts, structures, fossils, the time scale and units in the "
               "margin, curves, trends and an automatic legend")
    spec_model = StratigraphicLogSpec

    def to_tikz(self, spec: Any) -> str:
        return _Log(self.validate(spec)).draw()

    def facts(self, spec: Any) -> Dict[str, Any]:
        return facts(self.validate(spec))
