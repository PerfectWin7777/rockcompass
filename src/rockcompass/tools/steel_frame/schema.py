"""Specification of the ``steel_frame`` tool.

A roof truss on two supports, or a portal frame (two columns and a truss or
solid-web rafters), described by its geometry in metres. The engine places
the joints and the members, computes their lengths, slopes and masses, and
for a truss under joint loads the reactions and the member forces by the
method of joints.
"""

from typing import List, Literal, Optional

from pydantic import Field, field_validator, model_validator

from .._base import Spec
from ..steel_profile.catalog import parse

_STRUCTURE_ALIASES = {"roof_truss": "truss", "lattice": "truss", "lattice_girder": "truss",
                      "portal": "portal_frame", "frame": "portal_frame", "portal_truss": "portal_frame"}
_SHAPE_ALIASES = {"triangular": "pitched", "duopitch": "pitched", "gable": "pitched",
                  "flat": "parallel", "parallel_chords": "parallel", "parallel_chord": "parallel"}
_TRUSS_ALIASES = {"n": "pratt", "n_truss": "pratt", "solid_web": "none", "rafters": "none", "no_truss": "none"}
_BAD = "\\{}%#&~$"


def _key(value) -> str:
    return str(value or "").strip().lower().replace(" ", "_").replace("-", "_")


class FrameProfiles(Spec):
    """Section of each family of members: 'HEA 200', 'IPE 240', 'L 50x50x5'. Masses are computed for
    the sections of the catalogue; any other name is only written on the drawing."""
    columns: Optional[str] = None
    rafters: Optional[str] = Field(None, description="Solid-web rafters (portal frame without a truss).")
    top_chord: Optional[str] = Field(None, description="Top chord (rafters of a pitched truss).")
    bottom_chord: Optional[str] = Field(None, description="Bottom chord (tie).")
    verticals: Optional[str] = None
    diagonals: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _clean(cls, value):
        if value in (None, ""):
            return None
        text = str(value).strip()
        p = parse(text)
        if p:
            return p.designation
        if any(ch in text for ch in _BAD) or len(text) > 24:
            raise ValueError("a section name has at most 24 characters and none of \\ { } % # & ~ $")
        return text


class JointLoad(Spec):
    node: int = Field(..., ge=1, description="Joint number, as drawn with show.node_numbers.")
    fx: float = Field(0.0, ge=-1e5, le=1e5, description="Horizontal component (kN), positive to the right.")
    fy: float = Field(0.0, ge=-1e5, le=1e5, description="Vertical component (kN), positive upwards: "
                                                         "a weight is negative.")


class FrameShow(Spec):
    dimensions: bool = Field(True, description="Span, panels, height, rise and slope.")
    profiles: bool = Field(True, description="Section names written on the drawing.")
    node_numbers: bool = Field(False, description="Joint numbers 1, 2, ... (method of joints).")
    member_labels: bool = Field(False, description="Member marks b1, b2, ...")
    loads: bool = Field(True, description="Joint loads with their values.")
    reactions: Literal["values", "unknown", "none"] = Field(
        "values", description="Support reactions of a loaded truss: with their values (the solution), named "
        "V_A, H_A, V_B without a value (to be computed, for a statement), or not drawn.")
    forces: bool = Field(False, description="Member forces written along the members (+ tension, - compression).")


class SteelFrameSpec(Spec):
    structure: Literal["truss", "portal_frame"] = Field("truss", description="A truss on a pin and a roller, "
                                                                             "or a portal frame.")
    title: Optional[str] = Field(None, max_length=80)
    span: float = Field(..., gt=1, le=80, description="Span (m) between the supports or the column axes.")
    shape: Literal["pitched", "parallel"] = Field("pitched", description="Two slopes meeting at the ridge, or "
                                                                         "parallel chords.")
    truss: Literal["pratt", "howe", "warren", "none"] = Field(
        "pratt", description="Web pattern; 'none' gives a portal frame with solid-web rafters.")
    panels: int = Field(6, ge=2, le=16, description="Number of panels (even for a pitched truss).")
    slope: Optional[float] = Field(None, gt=0, le=45, description="Roof slope in degrees (default 15).")
    rise: Optional[float] = Field(None, gt=0, le=20, description="Height of the ridge above the eaves (m), "
                                                                "instead of the slope.")
    depth: float = Field(1.2, gt=0.1, le=10, description="Depth of a parallel-chord truss (m).")
    column_height: float = Field(5.0, gt=1, le=30, description="Portal frame: column height to the eaves (m).")
    base: Literal["pinned", "fixed"] = Field("pinned", description="Portal frame: column bases.")
    profiles: FrameProfiles = Field(default_factory=FrameProfiles)
    loads: List[JointLoad] = Field(default_factory=list, max_length=40,
                                   description="Truss only: loads at joints (kN).")
    panel_point_load: Optional[float] = Field(
        None, gt=0, le=1e4, description="Truss only: a downward load (kN) at every top-chord joint, half of it "
                                        "at the two end joints, as purlins carry a roof.")
    show: FrameShow = Field(default_factory=FrameShow)
    decimal_sign: Literal[".", ","] = Field(".", description="Decimal sign of the numbers on the figure.")

    @field_validator("structure", mode="before")
    @classmethod
    def _structure(cls, value):
        return _STRUCTURE_ALIASES.get(_key(value), _key(value))

    @field_validator("shape", mode="before")
    @classmethod
    def _shape(cls, value):
        return _SHAPE_ALIASES.get(_key(value), _key(value))

    @field_validator("truss", mode="before")
    @classmethod
    def _truss(cls, value):
        return _TRUSS_ALIASES.get(_key(value), _key(value))

    @field_validator("title")
    @classmethod
    def _title(cls, value):
        if value is not None and any(ch in value for ch in _BAD):
            raise ValueError("the title cannot contain \\ { } % # & ~ $")
        return value

    @model_validator(mode="after")
    def _check(self):
        if self.slope is not None and self.rise is not None:
            raise ValueError("give either 'slope' or 'rise', not both")
        if self.truss == "none" and (self.structure != "portal_frame" or self.shape != "pitched"):
            raise ValueError("truss 'none' (solid-web rafters) is only for a pitched portal frame")
        if self.shape == "pitched" and self.truss != "none" and self.panels % 2:
            raise ValueError("a pitched truss needs an even number of panels, so that the ridge is a joint")
        if self.truss == "warren" and self.shape != "parallel":
            raise ValueError("a Warren truss has parallel chords; for a pitched truss use 'pratt' or 'howe'")
        if self.shape == "parallel" and (self.slope is not None or self.rise is not None):
            raise ValueError("'slope' and 'rise' are for a pitched shape; a parallel-chord truss uses 'depth'")
        if (self.loads or self.panel_point_load) and self.structure != "truss":
            raise ValueError("loads are only for a truss on two supports (structure 'truss'); the member forces "
                             "of a portal frame are not computed")
        if self.show.forces and not (self.loads or self.panel_point_load):
            raise ValueError("'show.forces' needs loads: give 'loads' or 'panel_point_load'")
        cols = self.profiles.columns
        if self.structure == "truss" and (cols or self.profiles.rafters):
            raise ValueError("a truss alone has no columns or rafters; use structure 'portal_frame'")
        if self.truss == "none" and any((self.profiles.top_chord, self.profiles.bottom_chord,
                                         self.profiles.verticals, self.profiles.diagonals)):
            raise ValueError("a portal frame with solid-web rafters has no chords or web members: "
                             "give 'columns' and 'rafters'")
        if self.truss != "none" and self.profiles.rafters:
            raise ValueError("'rafters' are for truss 'none'; the sloping members of a truss are its 'top_chord'")
        return self
