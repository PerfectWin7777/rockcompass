"""Specification of the ``mechanical_drawing`` tool.

A machined part is described by its features, never by lines: a block, a disc
or a stepped shaft, then drilled holes, counterbores, a central bore, a circle
of holes, pockets, slots, bosses, grooves and keyways. The engine builds the
solid, computes the orthographic views (first-angle projection) with their
hidden edges, the section A-A, the volume and the mass. Units: mm.

Axes: x to the right, y to the back, z up; the origin is the front left corner
of the underside. A disc lies flat with its centre at x = y = radius; a shaft
lies along x with its axis at y = z = the largest radius.
"""

import math
from typing import List, Literal, Optional

from pydantic import Field, field_validator, model_validator

from .._base import Spec

DENSITY = {"steel": 7850, "S235": 7850, "C35": 7850, "cast_iron": 7200, "aluminium": 2700, "brass": 8500,
           "bronze": 8800, "plastic": 1200}
MAX_FEATURES = 20
VIEWS = ("front", "top", "left", "right", "bottom", "iso")

_BASE_ALIASES = {"prism": "block", "prisme": "block", "plate": "block", "box": "block", "rectangular": "block",
                 "disque": "disc", "disk": "disc", "flange": "disc", "cylinder": "disc",
                 "arbre": "shaft", "stepped_shaft": "shaft", "axle": "shaft"}
_FEATURE_ALIASES = {
    "percage": "hole", "drilled_hole": "hole", "drill": "hole", "trou": "hole",
    "lamage": "counterbore", "spot_face": "counterbore", "spotface": "counterbore",
    "alesage": "bore", "central_bore": "bore", "center_bore": "bore",
    "percages_circulaires": "hole_circle", "bolt_circle": "hole_circle", "pcd": "hole_circle",
    "circular_pattern": "hole_circle",
    "poche": "pocket", "rainure": "slot", "groove_across": "slot", "bossage": "boss", "pad": "boss",
    "gorge": "groove", "undercut": "groove", "rainure_clavette": "keyway", "key_slot": "keyway",
}
_MATERIAL_ALIASES = {"acier": "steel", "fonte": "cast_iron", "cast iron": "cast_iron", "aluminum": "aluminium",
                     "laiton": "brass", "plastique": "plastic", "s235": "S235", "c35": "C35"}
_VIEW_ALIASES = {"face": "front", "dessus": "top", "plan": "top", "gauche": "left", "droite": "right",
                 "dessous": "bottom", "isometric": "iso", "perspective": "iso", "front_view": "front",
                 "top_view": "top", "left_view": "left", "right_view": "right", "bottom_view": "bottom"}
_BAD = "\\{}%#&~$"


def _key(value) -> str:
    return str(value or "").strip().lower().replace(" ", "_").replace("-", "_")


class ShaftSegment(Spec):
    length: float = Field(..., gt=0.5, le=2000, description="Length of the step (mm).")
    diameter: float = Field(..., gt=1, le=1000, description="Diameter of the step (mm).")


class Base(Spec):
    type: Literal["block", "disc", "shaft"] = Field(..., description="block (rectangular), disc (lying flat) or "
                                                                    "shaft (stepped, along x).")
    length: Optional[float] = Field(None, gt=1, le=2000, description="Block: length along x.")
    width: Optional[float] = Field(None, gt=1, le=2000, description="Block: width along y (depth).")
    height: Optional[float] = Field(None, gt=0.5, le=2000, description="Block: height along z.")
    diameter: Optional[float] = Field(None, gt=2, le=2000, description="Disc: diameter.")
    thickness: Optional[float] = Field(None, gt=0.5, le=1000, description="Disc: thickness.")
    segments: List[ShaftSegment] = Field(default_factory=list, max_length=12,
                                         description="Shaft: steps from left to right.")
    chamfer: float = Field(0, ge=0, le=20, description="Shaft: 45 degree chamfer at both ends (mm).")

    @field_validator("type", mode="before")
    @classmethod
    def _type(cls, value):
        return _BASE_ALIASES.get(_key(value), _key(value))

    @model_validator(mode="after")
    def _check(self):
        if self.type == "block" and not (self.length and self.width and self.height):
            raise ValueError("a block needs length, width and height")
        if self.type == "disc" and not (self.diameter and self.thickness):
            raise ValueError("a disc needs diameter and thickness")
        if self.type == "shaft":
            if not self.segments:
                raise ValueError("a shaft needs 1 to 12 segments")
            end = min(self.segments[0].diameter, self.segments[-1].diameter)
            if self.chamfer and (self.chamfer >= end / 4 or self.chamfer >= min(self.segments[0].length,
                                                                                self.segments[-1].length) / 2):
                raise ValueError("the chamfer is too large for the end steps of the shaft")
        return self

    @property
    def extent(self):
        """Overall size (length, width, height) in mm."""
        if self.type == "block":
            return self.length, self.width, self.height
        if self.type == "disc":
            return self.diameter, self.diameter, self.thickness
        d = max(s.diameter for s in self.segments)
        return sum(s.length for s in self.segments), d, d


class Feature(Spec):
    type: Literal["hole", "counterbore", "bore", "hole_circle", "pocket", "slot", "boss", "groove", "keyway"] = Field(
        ..., description="hole (drilled, through or blind), counterbore (flat-bottomed recess), bore (central "
                         "through hole), hole_circle (holes on a pitch circle), pocket, slot (across the whole "
                         "width), boss (raised pad on top), groove (round a shaft), keyway (on top of a shaft).")
    x: Optional[float] = Field(None, ge=-1000, le=3000, description="x of the centre (slot and groove: of the axis).")
    y: Optional[float] = Field(None, ge=-1000, le=3000, description="y of the centre.")
    diameter: Optional[float] = Field(None, gt=0.5, le=1000)
    depth: Optional[float] = Field(None, gt=0, le=1000, description="Depth; a hole without depth goes through.")
    count: Optional[int] = Field(None, ge=2, le=24, description="Hole circle: number of holes.")
    pitch_diameter: Optional[float] = Field(None, gt=1, le=2000, description="Hole circle: diameter of the "
                                                                             "pitch circle.")
    start_angle: float = Field(0, ge=-360, le=360, description="Hole circle: angle of the first hole (degrees).")
    length: Optional[float] = Field(None, gt=0.5, le=2000)
    width: Optional[float] = Field(None, gt=0.5, le=2000)
    height: Optional[float] = Field(None, gt=0.5, le=2000)
    counterbore_diameter: Optional[float] = Field(None, gt=0.5, le=1000,
                                                  description="Hole or hole circle: counterbore on every hole.")
    counterbore_depth: Optional[float] = Field(None, gt=0, le=1000, description="Depth of that counterbore.")

    @field_validator("type", mode="before")
    @classmethod
    def _type(cls, value):
        return _FEATURE_ALIASES.get(_key(value), _key(value))


NEEDS = {"hole": ("x", "y", "diameter"), "counterbore": ("x", "y", "diameter", "depth"), "bore": ("diameter",),
         "hole_circle": ("count", "diameter", "pitch_diameter"), "pocket": ("x", "y", "length", "width", "depth"),
         "slot": ("x", "width", "depth"), "boss": ("x", "y", "length", "width", "height"),
         "groove": ("x", "width", "depth"), "keyway": ("x", "length", "width", "depth")}
ON = {"hole": ("block", "disc"), "counterbore": ("block", "disc"), "bore": ("block", "disc"),
      "hole_circle": ("block", "disc"), "pocket": ("block", "disc"), "slot": ("block",), "boss": ("block",),
      "groove": ("shaft",), "keyway": ("shaft",)}


class MechShow(Spec):
    hidden_edges: bool = Field(True, description="Hidden edges as dashed lines.")
    dimensions: bool = Field(True, description="Functional dimensions taken from the parameters.")
    axes: bool = Field(True, description="Axes and centre lines of the holes.")
    title_block: bool = Field(True, description="Title block: name, material, scale, mass.")
    mass: bool = Field(True, description="Mass in the title block; false leaves it for the student.")


class MechanicalDrawingSpec(Spec):
    name: str = Field("Part", max_length=40, description="Name of the part (title block).")
    material: Literal["steel", "S235", "C35", "cast_iron", "aluminium", "brass", "bronze", "plastic"] = "steel"
    base: Base
    features: List[Feature] = Field(default_factory=list, max_length=MAX_FEATURES)
    views: List[Literal["front", "top", "left", "right", "bottom", "iso"]] = Field(
        default_factory=lambda: ["front", "top", "left"],
        description="Views in first-angle projection: top under the front view, left view on its right.")
    blank_views: List[Literal["front", "top", "left", "right", "bottom", "iso"]] = Field(
        default_factory=list, description="Views laid out as empty frames for the student to complete.")
    section: bool = Field(False, description="The front view becomes the section A-A by the middle plane, "
                                             "marked on the top view.")
    show: MechShow = Field(default_factory=MechShow)
    decimal_sign: Literal[".", ","] = Field(".", description="Decimal sign of the numbers on the figure.")

    @field_validator("material", mode="before")
    @classmethod
    def _material(cls, value):
        key = str(value or "").strip()
        return _MATERIAL_ALIASES.get(key.lower(), key.lower() if key.lower() in DENSITY else key)

    @field_validator("views", "blank_views", mode="before")
    @classmethod
    def _views(cls, value):
        if not isinstance(value, list):
            return value
        return [_VIEW_ALIASES.get(_key(v), _key(v)) for v in value]

    @field_validator("name")
    @classmethod
    def _name(cls, value):
        if any(ch in value for ch in _BAD):
            raise ValueError("the name cannot contain \\ { } % # & ~ $")
        return value.strip() or "Part"

    @field_validator("views")
    @classmethod
    def _unique_views(cls, value):
        out = []
        for view in value:
            if view not in out:
                out.append(view)
        if "front" not in out:
            out.insert(0, "front")
        return out

    def segment_at(self, x: float) -> Optional[ShaftSegment]:
        pos = 0.0
        for s in self.base.segments:
            if pos - 1e-9 <= x <= pos + s.length + 1e-9:
                return s
            pos += s.length
        return None

    def segment_range(self, x: float):
        pos = 0.0
        for s in self.base.segments:
            if pos - 1e-9 <= x <= pos + s.length + 1e-9:
                return pos, pos + s.length
            pos += s.length
        return None

    @model_validator(mode="after")
    def _check(self):
        b = self.base
        L, W, H = b.extent
        shaft = b.type == "shaft"
        for view in self.blank_views:
            if view not in self.views:
                raise ValueError(f"the blank view {view} is not among the views")
        if self.section and shaft:
            raise ValueError("a solid shaft is not sectioned lengthwise (drawing rule): set section to false; "
                             "the keyway shows on the top view")
        if self.section and "front" in self.blank_views:
            raise ValueError("the front view cannot be both the section and a blank view")
        if b.type == "block":
            def inside(x, y, r):
                return r - 1e-9 <= x <= L - r + 1e-9 and r - 1e-9 <= y <= W - r + 1e-9
        else:
            R = L / 2

            def inside(x, y, r):
                return math.hypot(x - R, y - R) + r <= R + 1e-9
        bosses = [f for f in self.features if f.type == "boss"]

        def under_boss(x, y, r):
            return any(abs(x - f.x) < f.length / 2 + r and abs(y - f.y) < f.width / 2 + r for f in bosses)

        top = H
        for i, f in enumerate(self.features, 1):
            where = f"feature {i} ({f.type})"
            if b.type not in ON[f.type]:
                raise ValueError(f"{where}: goes on a {' or a '.join(ON[f.type])}, not on a {b.type}")
            missing = [k for k in NEEDS[f.type] if getattr(f, k) is None]
            if missing:
                raise ValueError(f"{where}: missing {', '.join(missing)}")
            if (f.counterbore_diameter is None) != (f.counterbore_depth is None):
                raise ValueError(f"{where}: a counterbore needs counterbore_diameter and counterbore_depth")
            if f.counterbore_diameter is not None:
                if f.type not in ("hole", "hole_circle"):
                    raise ValueError(f"{where}: counterbore_diameter goes on a hole or a hole circle")
                if f.counterbore_diameter <= f.diameter:
                    raise ValueError(f"{where}: the counterbore must be wider than the hole")
                if f.counterbore_depth >= (f.depth or top):
                    raise ValueError(f"{where}: the counterbore is deeper than the hole")
            if f.type in ("hole", "counterbore"):
                r = max(f.diameter, f.counterbore_diameter or 0) / 2
                if not inside(f.x, f.y, r):
                    raise ValueError(f"{where}: the hole of diameter {f.diameter:g} at ({f.x:g}, {f.y:g}) leaves "
                                     f"the part")
                if f.depth is not None and f.depth >= top:
                    raise ValueError(f"{where}: depth {f.depth:g} is not less than the thickness {top:g}; leave "
                                     f"the depth out for a through hole")
                if under_boss(f.x, f.y, r):
                    raise ValueError(f"{where}: a hole cannot start under a boss")
            if f.type == "bore":
                if f.diameter >= min(L, W) - 2:
                    raise ValueError(f"{where}: the bore is too large for the part")
                if under_boss(L / 2, W / 2, f.diameter / 2):
                    raise ValueError(f"{where}: a bore cannot start under a boss")
            if f.type == "hole_circle":
                r = max(f.diameter, f.counterbore_diameter or 0) / 2
                if f.pitch_diameter / 2 + r > min(L, W) / 2:
                    raise ValueError(f"{where}: the circle of holes leaves the part")
                if 2 * math.pi * f.pitch_diameter / 2 / f.count <= 2 * r:
                    raise ValueError(f"{where}: the holes overlap on the pitch circle")
                if any(under_boss(L / 2 + f.pitch_diameter / 2 * math.cos(a), W / 2 + f.pitch_diameter / 2
                                  * math.sin(a), r)
                       for a in (math.radians(f.start_angle + 360 * k / f.count) for k in range(f.count))):
                    raise ValueError(f"{where}: a hole cannot start under a boss")
            if f.type in ("pocket", "boss"):
                corners = [(f.x + sx * f.length / 2, f.y + sy * f.width / 2) for sx in (-1, 1) for sy in (-1, 1)]
                if not all(inside(x, y, 0) for x, y in corners):
                    raise ValueError(f"{where}: leaves the part")
            if f.type in ("pocket", "slot") and f.depth >= top:
                raise ValueError(f"{where}: deeper than the part")
            if f.type == "slot":
                if not (f.width / 2 <= f.x <= L - f.width / 2):
                    raise ValueError(f"{where}: leaves the part")
                if bosses:
                    raise ValueError(f"{where}: a slot and a boss cannot go on the same block")
            if f.type == "pocket" and under_boss(f.x, f.y, max(f.length, f.width) / 2):
                raise ValueError(f"{where}: a pocket cannot be under a boss")
            if f.type in ("groove", "keyway"):
                seg = self.segment_at(f.x)
                if seg is None or not (0 < f.x < L):
                    raise ValueError(f"{where}: x = {f.x:g} is off the shaft (length {L:g})")
                half = (f.width if f.type == "groove" else f.length) / 2
                a, c = self.segment_range(f.x)
                lo, hi = a + (b.chamfer if a == 0 else 0), c - (b.chamfer if abs(c - L) < 1e-9 else 0)
                if f.x - half < lo - 1e-9 or f.x + half > hi + 1e-9:
                    raise ValueError(f"{where}: does not fit on its step of the shaft (x from {a:g} to {c:g})")
                if f.depth >= seg.diameter / 4 if f.type == "groove" else f.depth >= seg.diameter / 2:
                    raise ValueError(f"{where}: too deep for the step of diameter {seg.diameter:g}")
                if f.type == "keyway" and f.width >= seg.diameter * 0.8:
                    raise ValueError(f"{where}: too wide for the step of diameter {seg.diameter:g}")
        grooves = sorted((f for f in self.features if f.type == "groove"), key=lambda g: g.x)
        for g, h in zip(grooves, grooves[1:]):
            if g.x + g.width / 2 >= h.x - h.width / 2:
                raise ValueError("two grooves overlap")
        for k in (f for f in self.features if f.type == "keyway"):
            for g in grooves:
                if abs(g.x - k.x) < (g.width + k.length) / 2:
                    raise ValueError("a keyway and a groove overlap")
        return self
