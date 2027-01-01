"""The ``steel_profile`` tool: dimensioned cross-sections of standard rolled steel sections.

The outline is the true catalogue section with its radii, hatched as steel;
the properties written on the figure and returned as facts are integrated over
that outline.
"""

import math
from typing import Any, Dict, Optional, Tuple

from ...drafting import Drawing, NumberFormat, choose_scale, paper_factor, pt, scale_fraction
from ...registry import register
from ...style import part, symbol_name, wanted
from ...render.escape import safe_text
from ...words import word
from .._base import BaseTool
from .catalog import FAMILY_NAMES, Profile, parse
from .schema import SteelProfileSpec

GAP = 2.4            # paper cm between two sections
PAGE_WIDTH = 15.0
PAGE_HEIGHT = 6.5


class _Sheet:
    def __init__(self, spec: SteelProfileSpec):
        self.spec = spec
        self.d = Drawing()
        self.nf = NumberFormat(spec.sign)

    def mm(self, value: float) -> str:
        return self.nf.num(value, 1)

    def val(self, value: float) -> str:
        return self.nf.fixed(value, 1, math_mode=True)

    def section(self, p: Profile, k: float, ox: float, own_scale: Optional[Tuple[int, int]],
                name_y: float) -> float:
        """Draw one section with the lower left corner of its bounding box at (ox, 0); return the width used."""
        d, show = self.d, self.spec.show
        pts = [(ox + x * k, y * k) for x, y in p.outline]
        with part("sections", p.designation.replace(" ", "_")):
            d.hatch(pts, "steel", spacing=0.09)
            d.polygon(pts, "rc thick")
        props = p.properties()
        W, H = p.width * k, p.height * k
        xg, yg = ox + props["xg_mm"] * k, props["yg_mm"] * k
        if wanted("axes", show.axes):
            with part("axes"):
                d.axis((ox - 0.3, yg), (ox + W + 0.3, yg), 0.1)
                d.axis((xg, -0.1), (xg, H + 0.3), 0.05)
                d.put_text((ox + W + 0.45, yg), "$y$", "west", r"\footnotesize")
                d.put_text((xg, H + 0.45), "$z$", "south", r"\footnotesize")
        if wanted("principal_axes", show.principal_axes, "axes") and p.family == "L":
            with part("principal_axes"):
                self.principal_axes(p, props, (xg, yg), W)
        if wanted("dimensions", show.dimensions):
            self.dimensions(p, k, ox, W, H)
        if wanted("centroid", show.centroid) and p.family in ("U", "L"):
            # Distance from the back of the web (or of the vertical leg) to the centroid G.
            with part("centroid"):
                d.dot((xg, yg), 0.035)
            name = "e_y" if p.family == "U" else "e"
            with part("centroid"):
                d.dimension((ox, 0), (xg, 0), -1.05 if show.dimensions else -0.55,
                            rf"${name} = {self.val(props['xg_mm'])}$")
        width = max(W, 2.6 if show.properties else 2.2)
        y = name_y
        with part("names", f"name_{p.designation.replace(' ', '_')}"):
            d.put_text((ox + W / 2, y), rf"\textbf{{{safe_text(p.designation, 40)}}}", "north", r"\small")
        y -= 0.5
        if own_scale:
            with part("scale"):
                d.put_text((ox + W / 2, y), f"({word('scale')} {scale_fraction(own_scale)})", "north", r"\footnotesize")
            y -= 0.42
        if wanted("properties", show.properties):
            u = r"\,"
            lines = [rf"$A = {self.val(props['A_mm2'] / 100)}{u}\mathrm{{cm^2}}$",
                     rf"$m = {self.val(props['mass_kg_m'])}{u}\mathrm{{kg/m}}$",
                     rf"$I_y = {self.val(props['Iy_mm4'] / 1e4)}{u}\mathrm{{cm^4}}$",
                     rf"$I_z = {self.val(props['Iz_mm4'] / 1e4)}{u}\mathrm{{cm^4}}$",
                     rf"$W_{{el,y}} = {self.val(props['Wel_y_mm3'] / 1e3)}{u}\mathrm{{cm^3}}$"]
            with part("properties"):
                for line in lines:
                    d.put_text((ox + W / 2, y), line, "north", r"\footnotesize")
                    y -= 0.4
        return width

    def dimensions(self, p: Profile, k: float, ox: float, W: float, H: float) -> None:
        d, dims, show = self.d, p.dims, self.spec.show
        if p.family in ("I", "U"):
            d.dimension((ox, 0), (ox + W, 0), -0.55, self.mm(dims["b"]))
            d.dimension((ox, H), (ox, 0), -0.55, self.mm(dims["h"]))
            tf = dims.get("tf", dims.get("t"))
            if p.family == "I":
                d.dimension((ox + W, H), (ox + W, H - tf * k), 0.35, self.mm(tf))
                web_x = ox + (dims["b"] - dims["tw"]) / 2 * k
            else:   # channel: mean flange thickness measured at mid-width of the flange
                x_t = ox + (dims["tw"] + (dims["b"] - dims["tw"]) / 2) * k
                d.dimension((x_t, H), (x_t, H - tf * k), 0.0, self.mm(tf), extension_lines=False)
                web_x = ox
            d.dimension((web_x, H * 0.3), (web_x + dims["tw"] * k, H * 0.3), 0, self.mm(dims["tw"]))
            if wanted("radii", show.radii):
                r = dims.get("r", dims.get("r1"))
                if p.family == "I":
                    corner = (web_x + dims["tw"] * k, H - tf * k)
                    target = self.radius_point(corner, r * k, (1, -1))
                    toward = (target[0] + 0.9, target[1] - 0.7)
                else:
                    # bottom flange, since the top one carries the thickness
                    corner = (ox + dims["tw"] * k, tf * k)
                    target = self.radius_point(corner, r * k, (1, 1))
                    toward = (ox + W + 0.3, 0.2 * H)
                self.radius(target, toward, "r" if p.family == "I" else "r_1", r)
        else:
            a, t = dims["a"], dims["t"]
            d.dimension((ox, 0), (ox + W, 0), -0.55, self.mm(a))
            d.dimension((ox, H), (ox, 0), -0.55, self.mm(a))
            d.dimension((ox + W, 0), (ox + W, t * k), -0.35, self.mm(t))
            if wanted("radii", show.radii):
                target = self.radius_point((ox + t * k, t * k), dims["r1"] * k, (1, 1))
                self.radius(target, (ox + 0.55 * W, t * k + 0.25), "r_1", dims["r1"], fixed=True)   # above the horizontal leg

    @staticmethod
    def radius_point(corner: Tuple[float, float], r: float, direction: Tuple[int, int]) -> Tuple[float, float]:
        """Middle of the root fillet at an inner corner; its centre is at (r, r) from the corner."""
        c = (corner[0] + direction[0] * r, corner[1] + direction[1] * r)
        return (c[0] - direction[0] * r / math.sqrt(2), c[1] - direction[1] * r / math.sqrt(2))

    def radius(self, target: Tuple[float, float], toward: Tuple[float, float], name: str, value: float,
               fixed: bool = False) -> None:
        label = rf"${name} = {self.nf.num(value, 1, math_mode=True)}$"
        with part("radii", symbol_name(label)):
            if not fixed:
                self.d.leader(target, label, toward)
                return
            # Inside a section the hatching would push the label away: it stays where it was put.
            self.d.raw(rf"\draw[rc thin, {{Circle[length=0.8mm]}}-] {pt(target)} -- {pt(toward)};")
            self.d.put_text(toward, label, "west", r"\footnotesize")

    def principal_axes(self, p: Profile, props: Dict[str, float], g: Tuple[float, float], W: float) -> None:
        """u-u along the line of symmetry of an equal angle, v-v across it."""
        L = W * 0.75
        for angle, name in ((45.0, "u"), (-45.0, "v")):
            a = math.radians(angle)
            u = (math.cos(a), math.sin(a))
            forward = L if angle > 0 else min(L, (g[1] + 0.2) * math.sqrt(2))   # v stops just under the section
            p0 = (g[0] - u[0] * L * 0.55, g[1] - u[1] * L * 0.55)
            p1 = (g[0] + u[0] * forward, g[1] + u[1] * forward)
            self.d.segment(p0, p1, "rc axis", register=False)
            self.d.put_text((p1[0] + 0.08, p1[1] + (0.08 if angle > 0 else 0.0)), f"${name}$",
                            "south west" if angle > 0 else "west", r"\footnotesize")


@register
class SteelProfileTool(BaseTool):
    name = "steel_profile"
    reads_tikz = True
    aliases = ("steel_section", "rolled_section", "ipe", "hea", "heb", "upn")
    domain = "engineering"
    layout_strategy = "drafting"
    summary = "Dimensioned cross-sections of IPE, HEA, HEB, UPN and angle sections, with their computed properties."
    spec_model = SteelProfileSpec

    def to_tikz(self, spec: SteelProfileSpec) -> str:
        sheet = _Sheet(spec)
        profiles = [parse(name) for name in spec.profiles]
        max_h = max(p.height for p in profiles)
        total_w = sum(p.width for p in profiles)
        # One scale for every section, so that the sizes compare at a glance.
        budget_w = PAGE_WIDTH - GAP * (len(profiles) - 1)
        scale = choose_scale(total_w, max_h, "mm", max(budget_w, 4.0), PAGE_HEIGHT)
        k = paper_factor(scale, "mm")
        x = 0.0
        has_e = spec.show.centroid and any(p.family in ("U", "L") for p in profiles)
        name_y = -1.7 if has_e and spec.show.dimensions else -1.25
        for p in profiles:
            own = None
            if p.height * k < 1.6:   # far smaller than the others: its own scale, written under it
                own = choose_scale(p.width, p.height, "mm", 3.0, 3.0)
            width = sheet.section(p, paper_factor(own, "mm") if own else k, x, own, name_y)
            x += width + GAP
        if spec.title:
            title = safe_text(spec.title, 80)
        else:
            title = word("Cross-sections, dimensions in mm" if spec.show.dimensions else "Cross-sections")
        center = (x - GAP) / 2
        top = max_h * k + 1.0
        with part("title"):
            sheet.d.put_text((center, top + 0.45), rf"\textbf{{{title}}}", "south", r"\small")
        with part("scale"):
            sheet.d.put_text((center, top), f"{word('Scale')} {scale_fraction(scale)}", "south", r"\footnotesize")
        return sheet.d.to_tikz()

    def facts(self, spec: SteelProfileSpec) -> Dict[str, Any]:
        out: Dict[str, Any] = {
            "note": ("properties computed from the true outline, root radii included; "
                     "within about 2 % of the published tables"),
            "steel_density_kg_m3": 7850,
            "axes": "y-y is the strong (horizontal) axis, z-z the weak (vertical) axis",
            "sections": {},
        }
        for name in spec.profiles:
            p = parse(name)
            q = p.properties()
            entry: Dict[str, Any] = {
                "series": p.series,
                "family": FAMILY_NAMES[p.family],
                "dimensions_mm": p.dims,
                "area_cm2": round(q["A_mm2"] / 100, 2),
                "mass_kg_per_m": round(q["mass_kg_m"], 2),
                "table_mass_kg_per_m": p.ref_mass,
                "Iy_cm4": round(q["Iy_mm4"] / 1e4, 1),
                "Iz_cm4": round(q["Iz_mm4"] / 1e4, 1),
                "Wel_y_cm3": round(q["Wel_y_mm3"] / 1e3, 1),
                "Wel_z_cm3": round(q["Wel_z_mm3"] / 1e3, 1),
                "iy_cm": round(q["iy_mm"] / 10, 2),
                "iz_cm": round(q["iz_mm"] / 10, 2),
            }
            if p.family in ("U", "L"):
                entry["centroid_from_back_mm"] = round(q["xg_mm"], 1)
            if p.family == "L":
                entry["Iu_cm4"] = round(q["Iu_mm4"] / 1e4, 1)
                entry["Iv_cm4"] = round(q["Iv_mm4"] / 1e4, 1)
                entry["iv_cm"] = round(q["iv_mm"] / 10, 2)
            out["sections"][p.designation] = entry
        return out
