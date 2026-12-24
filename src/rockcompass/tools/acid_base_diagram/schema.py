"""Specification of the ``acid_base_diagram`` tool: predominance, distribution and pKa scales.

One ``scene``, chosen by its ``type``: ``predominance``, ``distribution`` and ``pka_scale``.
"""

from typing import Annotated, Any, Dict, List, Literal, Optional, Tuple, Union

from pydantic import Field, field_validator, model_validator

from ...errors import SpecError
from .._base import Spec
from .._chem import LabPart, FAMILIES, Indicator, LabSpec, aliases, formula_key, known_formula, substance, _conjugate_base
from .._physics import flatten


class AcidBase(LabPart):
    """An acid with its conjugate base or bases."""

    units = {"pKa": ""}

    species: Optional[str] = Field(None, max_length=60, description=(
        "Any of its forms, or its name: 'CH3COOH', 'NH3', 'phosphoric acid', 'glycine'... The other forms and the pKa are "
        "known."))
    forms: List[str] = Field(default_factory=list, max_length=6, description=(
        "The forms, the most acidic first, for an acid the tool does not know: ['HIn', 'In^-']."))
    pKa: Union[float, List[float], None] = Field(None, description="pKa, or a list for a polyacid; replaces the table's.")
    label: Optional[str] = Field(None, max_length=60, description="Name written beside the diagram.")

    @model_validator(mode="before")
    @classmethod
    def _read(cls, data: Any) -> Any:
        if isinstance(data, str):
            data = {"forms": [p.strip() for p in data.split("/")]} if "/" in data else {"species": data}
        data = aliases(data, {"name": "species", "acid": "species", "formula": "species", "pka": "pKa", "couple": "forms"})
        if isinstance(data, dict) and isinstance(data.get("forms"), str):
            data["forms"] = [p.strip() for p in data["forms"].split("/")]
        return data

    @model_validator(mode="after")
    def _known(self) -> "AcidBase":
        try:
            self.family()
        except SpecError as exc:
            raise ValueError(str(exc)) from None
        return self

    def family(self) -> Tuple[Tuple[str, ...], Tuple[float, ...]]:
        """The forms and the pKa between them."""
        given = None if self.pKa is None else tuple(sorted(self.pKa if isinstance(self.pKa, list) else [self.pKa]))
        if self.forms:
            forms = tuple(known_formula(f) for f in self.forms)
            if given is None:
                known = next((fam for fam in FAMILIES.values() if set(forms) <= set(fam.forms)), None)
                if known is None:
                    raise SpecError(f"give the 'pKa' of {' / '.join(self.forms)}")
                first = min(known.forms.index(f) for f in forms)
                return known.forms[first:first + len(forms)], known.pka[first:first + len(forms) - 1]
            if len(given) != len(forms) - 1:
                raise SpecError(f"{len(forms)} forms need {len(forms) - 1} pKa, not {len(given)}")
            return forms, given
        if self.species is None:
            raise SpecError("give a 'species', or its 'forms' and its 'pKa'")
        try:
            sub = substance(self.species)
        except SpecError:
            if given is None or len(given) != 1:
                raise SpecError(f"'{self.species}' is not in the table: give its 'forms' (most acidic first) and its 'pKa'") from None
            name = formula_key(self.species)
            if name == "B":
                return ("BH^+", "B"), given
            return (name, _conjugate_base(name)), given
        if not sub.forms:
            raise SpecError(f"{sub.formula} is strong: it has one form in water and no predominance diagram")
        if given is not None and len(given) != len(sub.pka):
            raise SpecError(f"{sub.formula} has {len(sub.pka)} pKa; {len(given)} given")
        return sub.forms, given or sub.pka


def _several(value: Any) -> Any:
    return value if isinstance(value, list) or value is None else [value]


class PredominanceScene(LabPart):
    """Which form dominates at each pH, on a pH axis."""

    units = {"pH": ""}

    type: Literal["predominance"] = "predominance"
    acids: List[AcidBase] = Field(..., min_length=1, max_length=6, description="One diagram for each, one under the other.")
    pH: List[float] = Field(default_factory=list, max_length=4, description="pH of a solution, marked across the diagrams.")
    transition: bool = Field(False, description="Hatch the zone pKa - 1 to pKa + 1, where neither form is negligible.")
    indicators: List[Indicator] = Field(default_factory=list, max_length=3, description="Colours of an indicator, as "
                                                                                          "one more row.")
    ph_range: Tuple[float, float] = Field((0.0, 14.0), description="Ends of the pH axis.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        return aliases(data, {"acid": "acids", "couples": "acids", "couple": "acids", "species": "acids", "ph": "pH"})

    @field_validator("acids", "pH", "indicators", mode="before")
    @classmethod
    def _list(cls, value: Any) -> Any:
        return _several(value)


class DistributionScene(LabPart):
    """Percentage of each form against the pH."""

    units = {"pH": ""}

    type: Literal["distribution"] = "distribution"
    acid: AcidBase
    pH: List[float] = Field(default_factory=list, max_length=3, description="pH where the percentages are read.")
    crossings: bool = Field(True, description="The points where two curves cross, at pH = pKa.")
    curves: Optional[List[str]] = Field(None, description="Forms drawn; all when omitted.")
    grid: bool = True
    ph_range: Tuple[float, float] = (0.0, 14.0)
    x_step: Optional[float] = Field(None, gt=0, description="Graduations of the horizontal axis every so many units of pH; chosen when omitted.")
    y_step: Optional[float] = Field(None, gt=0, description="Graduations of the vertical axis every so many units of %.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        return aliases(data, {"acids": "acid", "couple": "acid", "species": "acid", "ph": "pH", "ph_step": "x_step"})

    @field_validator("pH", mode="before")
    @classmethod
    def _list(cls, value: Any) -> Any:
        return _several(value)

    @field_validator("acid", mode="before")
    @classmethod
    def _one(cls, value: Any) -> Any:
        return value[0] if isinstance(value, list) and len(value) == 1 else value


class PkaScaleScene(Spec):
    """Couples ranked on a pKa axis, acids on one side and bases on the other."""

    type: Literal["pka_scale"] = "pka_scale"
    couples: List[AcidBase] = Field(..., min_length=1, max_length=12)
    acid: Optional[str] = Field(None, max_length=60, description="Acid of a reaction: with 'base', the gamma rule is "
                                                                 "drawn and the constant K is computed.")
    base: Optional[str] = Field(None, max_length=60)
    water: bool = Field(True, description="The couples of water, at 0 and 14.")
    direction: Literal["up", "down"] = Field("up", description="The way the axis goes: the large pKa at the top, or at the bottom.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        return aliases(data, {"acids": "couples", "species": "couples"})

    @field_validator("couples", mode="before")
    @classmethod
    def _list(cls, value: Any) -> Any:
        return _several(value)

    @model_validator(mode="after")
    def _pair(self) -> "PkaScaleScene":
        if (self.acid is None) != (self.base is None):
            raise ValueError("a reaction needs both its 'acid' and its 'base'")
        return self


Scene = Annotated[Union[PredominanceScene, DistributionScene, PkaScaleScene], Field(discriminator="type")]
_KINDS = {"domains": "predominance", "predominance_diagram": "predominance", "species_distribution": "distribution",
          "speciation": "distribution", "fractions": "distribution", "scale": "pka_scale", "pka": "pka_scale",
          "gamma": "pka_scale"}


def _guess(data: Dict[str, Any]) -> Optional[str]:
    return "pka_scale" if "couples" in data else "predominance" if set(data) & {"acids", "acid", "species"} else None


class AcidBaseDiagramSpec(LabSpec):
    """Acid-base equilibria on a pH or a pKa axis."""

    scene: Scene

    @model_validator(mode="before")
    @classmethod
    def _flat(cls, data: Any) -> Any:
        data = flatten(cls, data, _KINDS, _guess)
        scene = data.get("scene") if isinstance(data, dict) and data.get("qualitative") else None
        if isinstance(scene, dict):                                            # forms without a pKa: spread on the axis, never written
            scene = dict(scene)
            for name in ("acids", "acid", "couples"):
                found = scene.get(name)
                if found is not None:
                    rows = [_placed(a) for a in (found if isinstance(found, list) else [found])]
                    scene[name] = rows if isinstance(found, list) else rows[0]
            data = {**data, "scene": scene}
        return data


def _placed(acid: Any) -> Any:
    """An acid of the user's, with pKa at even places when it has none."""
    try:
        AcidBase.model_validate(acid)
        return acid
    except ValueError:
        pass
    if isinstance(acid, str):
        acid = {"forms": [p.strip() for p in acid.split("/")]} if "/" in acid else {"species": acid}
    if isinstance(acid, dict) and not {"pKa", "pka"} & set(acid):
        forms = acid.get("forms") or acid.get("couple") or ["", ""]
        n = len(forms.split("/") if isinstance(forms, str) else forms)
        return {**acid, "pKa": [14.0 * (k + 1) / n for k in range(n - 1)]}
    return acid
