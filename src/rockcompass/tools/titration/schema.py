"""Specification of the ``titration`` tool: pH, conductivity and potential of a mixture during a titration.

One ``scene``, chosen by its ``type``: ``acid_base``, ``conductivity`` and ``redox``.
"""

from typing import Annotated, Any, Dict, List, Literal, Optional, Tuple, Union

from pydantic import Field, field_validator, model_validator

from ...errors import SpecError
from .._base import Spec
from .._chem import LabPart, Indicator, LabSpec, Solution, aliases, points_field
from .._physics import flatten
from .._redox import Couple, _key, custom_couple, find_couple

Points = List[Tuple[float, float]]


class CurveShow(Spec):
    equivalence: bool = Field(True, description="The equivalence point and its coordinates.")
    values: bool = Field(True, description="The coordinates written beside the axes, not only their symbols.")
    tangents: bool = Field(False, description="The construction of E by the method of parallel tangents.")
    half_equivalence: bool = Field(False, description="The point where pH = pKa, for a weak acid or base.")
    derivative: bool = Field(False, description="The curve of dpH/dV under the titration curve.")
    points: bool = Field(True, description="The measured points.")
    curve: bool = Field(True, description="The curve; false for empty axes, or for the measured points alone.")
    grid: bool = Field(True, description="Graph paper lines.")
    species: bool = Field(False, description="The species that dominates in each part of the curve.")


class _Titration(LabPart):
    units = {"equivalence_volume": "mL", "water": "mL", "volume_max": "mL", "x_step": "mL"}

    analyte: Union[Solution, List[Solution], None] = Field(None, description=(
        "The solution titrated, in the beaker: {\"species\", \"concentration\", \"volume\"}. A list for a mixture of "
        "solutes (each with its own concentration, the volume given once)."))
    titrant: Optional[Solution] = Field(None, description="The solution in the burette: {\"species\", \"concentration\"}.")
    equivalence_volume: Optional[float] = Field(None, gt=0, description=(
        "Volume read at the equivalence, in mL: the missing concentration (or volume) is computed from it."))
    water: float = Field(0.0, ge=0, description="Water added to the beaker before the titration, in mL.")
    measurements: Points = Field(default_factory=list, max_length=200, description=(
        "Measured points [volume in mL, value]. Without concentrations the curve goes through them and E is found on it."))
    volume_max: Optional[float] = Field(None, gt=0, description="End of the volume axis, in mL.")
    y_range: Optional[Tuple[float, float]] = Field(None, description="Range of the vertical axis.")
    x_step: Optional[float] = Field(None, gt=0, description="Graduations of the horizontal axis every so many units (mL); chosen when omitted.")
    y_step: Optional[float] = Field(None, gt=0, description="Graduations of the vertical axis every so many units: 1 for a line at each pH.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data: Any) -> Any:
        return aliases(data, {"V_E": "equivalence_volume", "VE": "equivalence_volume", "Veq": "equivalence_volume",
                              "points": "measurements", "data": "measurements", "water_added": "water",
                              "V_max": "volume_max", "v_max": "volume_max", "beaker": "analyte",
                              "burette": "titrant", "titrand": "analyte", "ph_range": "y_range", "volume_step": "x_step", "ph_step": "y_step"})

    @field_validator("measurements", mode="before")
    @classmethod
    def _lists(cls, value: Any) -> Any:
        return points_field(value)

    @property
    def solutes(self) -> List[Solution]:
        return [] if self.analyte is None else self.analyte if isinstance(self.analyte, list) else [self.analyte]

    @model_validator(mode="after")
    def _enough(self) -> "_Titration":
        if not self.measurements and (self.analyte is None or self.titrant is None):
            raise ValueError("give the 'analyte' and the 'titrant', or the 'measurements'")
        if self.measurements:
            self.measurements = sorted(self.measurements)
            if len({v for v, _ in self.measurements}) != len(self.measurements):
                raise ValueError("two measurements have the same volume")
            if len(self.measurements) < 4:
                raise ValueError("a titration curve needs at least four measurements")
        if self.y_range and self.y_range[0] >= self.y_range[1]:
            raise ValueError("a range goes from its smaller to its larger value")
        return self


class AcidBaseScene(_Titration):
    """The pH against the volume added."""

    type: Literal["acid_base"] = "acid_base"
    others: List[Solution] = Field(default_factory=list, max_length=4, description=(
        "More curves: the same titration with another analyte. What an item leaves out (its volume, its "
        "concentration) is that of 'analyte'."))
    indicators: List[Indicator] = Field(default_factory=list, max_length=4, description=(
        "Colour change zones: 'phenolphthalein', 'bromothymol_blue', 'methyl_orange'..., or {\"name\", \"low\", "
        "\"high\", \"acid_color\", \"base_color\"}."))
    pKw: float = Field(14.0, ge=11, le=16, description="pKw of water; 14 at 25 degrees C.")
    show: CurveShow = Field(default_factory=CurveShow)

    @field_validator("indicators", mode="before")
    @classmethod
    def _one(cls, value: Any) -> Any:
        return value if isinstance(value, list) or value is None else [value]


class ConductivityScene(_Titration):
    """The conductivity against the volume added: two lines that meet at the equivalence."""

    type: Literal["conductivity"] = "conductivity"
    quantity: Literal["conductivity", "conductance"] = Field("conductivity", description=(
        "What the measured points are: a conductivity (mS/cm) or a conductance (mS)."))
    corrected: bool = Field(False, description="Conductivity multiplied by (V0 + V) / V0, to cancel the dilution.")
    molar_conductivities: Dict[str, float] = Field(default_factory=dict, max_length=20, description=(
        "Molar conductivity of ions the table does not hold, in mS m2/mol: {\"Li^+\": 3.87}."))
    pKs: Optional[float] = Field(None, gt=0, description="Precipitation: pKs of the solid, when it is not in the table.")
    show: CurveShow = Field(default_factory=lambda: CurveShow(tangents=True))


class RedoxSolution(LabPart):
    """An oxidant or a reductant in solution."""

    units = {"concentration": "mol/L", "volume": "mL", "E0": "V"}

    species: str = Field(..., max_length=60, description=(
        "The ion or molecule dissolved: 'Fe^2+', 'MnO4^-', 'Ce^4+', 'I2', 'S2O3^2-', 'Cr2O7^2-', 'H2O2'... Its couple and "
        "its standard potential are known."))
    pair: Optional[str] = Field(None, max_length=60, description="Its couple 'Ox/Red', when the tool does not know it.")
    E0: Optional[float] = Field(None, description="Standard potential of the couple, in V; replaces the table's.")
    n: Optional[int] = Field(None, ge=1, le=12, description="Electrons of the half-equation, for a couple of your own.")
    concentration: Optional[float] = Field(None, gt=0, le=20, description="In mol/L.")
    volume: Optional[float] = Field(None, gt=0, description="In mL.")
    label: Optional[str] = Field(None, max_length=60)

    @model_validator(mode="before")
    @classmethod
    def _forms(cls, data: Any) -> Any:
        if isinstance(data, str):
            return {"species": data}
        return aliases(data, {"C": "concentration", "c": "concentration", "V": "volume", "v": "volume",
                              "formula": "species", "name": "species", "couple": "pair", "e0": "E0",
                              "volume_mL": "volume"})

    @model_validator(mode="after")
    def _known(self) -> "RedoxSolution":
        try:
            self.couple("red")
        except SpecError as exc:
            raise ValueError(str(exc)) from None
        return self

    def couple(self, role: str) -> Tuple[Couple, str]:
        """The couple and which of its two forms is dissolved; ``role`` is tried first for a form of two couples."""
        name = _key(self.species)
        if self.pair and self.E0 is not None:
            c = custom_couple(self.pair, self.E0, self.n or 1)
        elif self.pair:
            c = find_couple(self.pair)
        else:
            try:
                c = find_couple(name, role)
            except SpecError:
                c = find_couple(name)
            if self.E0 is not None:
                c = c._replace(e0=self.E0)
        if name not in (c.ox, c.red):
            raise SpecError(f"'{self.species}' is not a form of the couple {c.name}")
        if c.metal or c.red == "H2O":
            raise SpecError(f"the couple {c.name} has a form that is not dissolved: a potentiometric titration needs two "
                            "dissolved forms")
        return c, "ox" if name == c.ox else "red"


class RedoxScene(_Titration):
    """The potential of a platinum electrode against the volume added."""

    type: Literal["redox"] = "redox"
    analyte: Optional[RedoxSolution] = Field(None, description="The oxidant or the reductant titrated, in the beaker.")
    titrant: Optional[RedoxSolution] = Field(None, description="The solution in the burette.")
    pH: float = Field(0.0, ge=0, le=14, description="pH of the beaker, for the couples that use H+.")
    reference: Optional[Literal["SHE", "SCE", "Ag/AgCl"]] = Field(None, description=(
        "Reference electrode of the potentials drawn; the hydrogen electrode (SHE) when omitted."))
    show: CurveShow = Field(default_factory=CurveShow)


Scene = Annotated[Union[AcidBaseScene, ConductivityScene, RedoxScene], Field(discriminator="type")]

_KINDS = {"ph": "acid_base", "acid": "acid_base", "ph_metric": "acid_base", "ph_titration": "acid_base",
          "phmetric": "acid_base", "conductometric": "conductivity", "conductimetric": "conductivity",
          "conductimetry": "conductivity", "conductance": "conductivity", "potentiometric": "redox",
          "potentiometry": "redox", "oxidation_reduction": "redox"}


def _guess(data: Dict[str, Any]) -> Optional[str]:
    return "acid_base" if any(k in data for k in ("analyte", "titrant", "measurements", "points", "titrand")) else None


class TitrationSpec(LabSpec):
    """A titration curve."""

    scene: Scene

    @model_validator(mode="before")
    @classmethod
    def _flat(cls, data: Any) -> Any:
        data = flatten(cls, data, _KINDS, _guess)
        scene = data.get("scene") if isinstance(data, dict) and data.get("qualitative") else None
        if isinstance(scene, dict) and not scene.get("measurements"):          # only the shape: usual values, never written
            scene = dict(scene)
            for name, usual in (("analyte", {"concentration": 0.1, "volume": 20.0}), ("titrant", {"concentration": 0.1})):
                part = scene.get(name)
                if isinstance(part, str):
                    part = {"species": part}
                if isinstance(part, dict) and not {"concentration", "volume", "C", "c", "V", "v"} & set(part):
                    scene[name] = {**part, **usual}
            data = {**data, "scene": scene}
        return data

    @classmethod
    def asked_as(cls, path: Tuple[str, ...]) -> str:
        """The value of a solution keeps its solution: C_A or C_B is known once the titration is read."""
        name = super().asked_as(path)
        who = {"analyte": "analyte", "beaker": "analyte", "titrand": "analyte", "titrant": "titrant", "burette": "titrant"}
        if name in ("C", "V") and len(path) > 1 and path[-2] in who:
            return f"{who[path[-2]]}.{name}"
        return name
