"""Specification of the ``steel_profile`` tool.

You give only the designations of the sections ("IPE 300", "HEA 200",
"UPN 160", "L 50x50x5"). Their dimensions come from the standard catalogue,
and their properties (area, mass per metre, second moments of area, section
moduli, radii of gyration) are computed from the true outline, root radii
included.
"""

from typing import List, Literal, Optional

from pydantic import Field, field_validator

from .._base import Spec
from .catalog import available, parse

MAX_PROFILES = 4


class SteelShow(Spec):
    dimensions: bool = Field(True, description="Dimensions h, b and the thicknesses, in mm.")
    axes: bool = Field(True, description="Centroidal axes y-y and z-z.")
    principal_axes: bool = Field(False, description="Principal axes u-u and v-v of an angle (angles only).")
    centroid: bool = Field(True, description="Distance from the back of a channel or an angle to its centroid.")
    properties: bool = Field(False, description="A, mass, Iy, Iz and Wel,y written under each section.")
    radii: bool = Field(False, description="Add the radii r (and r1, r2) to the dimensions.")


class SteelProfileSpec(Spec):
    profiles: List[str] = Field(..., min_length=1, max_length=MAX_PROFILES,
                                description="Designations: 'IPE 300', 'HEA 200', 'HEB 160', 'UPN 200', 'L 50x50x5'.")
    title: Optional[str] = Field(None, max_length=80)
    show: SteelShow = Field(default_factory=SteelShow)
    decimal_sign: Literal[".", ","] = Field(".", description="Decimal sign of the numbers on the figure.")

    @field_validator("title")
    @classmethod
    def _title(cls, value):
        if value is not None and any(ch in value for ch in "\\{}%#&~$"):
            raise ValueError("the title cannot contain \\ { } % # & ~ $")
        return value

    @field_validator("profiles")
    @classmethod
    def _known(cls, values):
        out = []
        for value in values:
            p = parse(value)
            if p is None:
                cat = available()
                raise ValueError(
                    f"section '{value}' is not in the catalogue. Available: IPE {', '.join(cat['IPE'])}; "
                    f"HEA {', '.join(cat['HEA'])}; HEB {', '.join(cat['HEB'])}; UPN {', '.join(cat['UPN'])}; "
                    f"equal angles L {', '.join(cat['L'])}")
            out.append(p.designation)
        return out
