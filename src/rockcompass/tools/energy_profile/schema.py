"""Specification of the ``energy_profile`` tool: reaction profiles, enthalpy levels and cycles.

One ``scene``, chosen by its ``type``: ``profile`` and ``cycle``.
"""

from typing import Annotated, Any, Dict, List, Literal, Optional, Union

from pydantic import Field, field_validator, model_validator

from .._base import Spec
from .._chem import LabPart, LabSpec, aliases
from .._physics import flatten

Text = Annotated[str, Field(max_length=80)]


class Step(LabPart):
    """One elementary step: a barrier, then the species it leads to."""

    units = {"activation_energy": "kJ/mol", "transition": "kJ/mol", "energy": "kJ/mol"}

    activation_energy: Optional[float] = Field(None, gt=0, le=5000, description="Barrier from the species before it, in kJ/mol.")
    transition: Optional[float] = Field(None, description="Or the energy of the transition state, on the same scale as 'reactants'.")
    energy: Optional[float] = Field(None, description="Energy of the intermediate after this step; the last step ends on the "
                                                      "products.")
    label: Optional[Text] = Field(None, description="Name of the intermediate.")
    state: Optional[Text] = Field(None, description="Name of the transition state, e.g. 'TS1' or '[A...B]'.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        if isinstance(data, (int, float)):
            return {"activation_energy": data}
        return aliases(data, {"Ea": "activation_energy", "ts": "transition", "intermediate": "energy"})


class Path(LabPart):
    """Another path between the same reactants and products."""

    units = {"activation_energy": "kJ/mol"}

    activation_energy: Optional[float] = Field(None, gt=0, le=5000)
    steps: List[Step] = Field(default_factory=list, max_length=4)
    label: Optional[Text] = None

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        if isinstance(data, (int, float)):
            return {"activation_energy": data}
        return aliases(data, {"Ea": "activation_energy"})


class ProfileShow(Spec):
    activation_energy: bool = Field(True, description="The arrow Ea of the forward reaction.")
    reverse: bool = Field(False, description="The arrow of the reverse activation energy.")
    enthalpy: bool = Field(True, description="The arrow of the reaction enthalpy.")
    transition_state: bool = Field(True, description="The names of the transition states.")


class ProfileScene(LabPart):
    """The energy along a reaction."""

    units = {"enthalpy": "kJ/mol", "activation_energy": "kJ/mol", "reverse_activation_energy": "kJ/mol", "y_step": "kJ/mol", "reactants_energy": "kJ/mol"}

    type: Literal["profile"] = "profile"
    reactants: Text = Field("", description="What is written on the first level: '2 HI', 'A + B'.")
    products: Text = Field("", description="What is written on the last level.")
    enthalpy: Optional[float] = Field(None, ge=-5000, le=5000, description="Reaction enthalpy (or energy) in kJ/mol: negative when heat "
                                                                          "is released.")
    activation_energy: Optional[float] = Field(None, gt=0, le=5000, description="In kJ/mol.")
    reverse_activation_energy: Optional[float] = Field(None, gt=0, le=5000, description="In kJ/mol: with one of the two others, the "
                                                                                       "third is computed.")
    steps: List[Step] = Field(default_factory=list, max_length=4, description="Several steps instead of one barrier.")
    catalysed: Optional[Path] = Field(None, description="The path with a catalyst: its activation energy, or its steps.")
    exothermic: Optional[bool] = Field(None, description="A drawing without values: which way the levels go.")
    quantity: Literal["energy", "enthalpy", "gibbs", "potential"] = Field("energy", description="What the vertical axis is.")
    y_step: Optional[float] = Field(None, gt=0, description="Values on the energy axis, every so many kJ/mol; none when omitted.")
    reactants_energy: float = Field(0.0, ge=-5000, le=5000, description="With 'y_step': where the reactants stand on that axis, in kJ/mol.")
    show: ProfileShow = Field(default_factory=ProfileShow)

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        return aliases(data, {"Ea": "activation_energy", "delta_H": "enthalpy", "dH": "enthalpy", "deltaH": "enthalpy",
                              "delta_E": "enthalpy", "delta_U": "enthalpy", "Ea_reverse": "reverse_activation_energy",
                              "catalyst": "catalysed", "catalyzed": "catalysed", "reactant": "reactants", "product": "products"})

    @field_validator("reactants", "products", mode="before")
    @classmethod
    def _join(cls, value: Any) -> Any:
        return " + ".join(map(str, value)) if isinstance(value, list) else value


class Leg(Spec):
    """One arrow of a cycle, from the level before it to the next one."""

    enthalpy: Optional[float] = Field(None, description="In kJ/mol; left out in one arrow of the cycle at most: it is computed.")
    symbol: Optional[Text] = Field(None, description="Its symbol: 'E_i', '\\Delta_f H'.")
    label: Optional[Text] = Field(None, description="What happens: 'sublimation', 'ionisation'.")
    to: Optional[Text] = Field(None, description="What the level it reaches holds: 'Na(g) + 1/2 Cl2(g)'.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        if isinstance(data, (int, float)):
            return {"enthalpy": data}
        return aliases(data, {"delta_H": "enthalpy", "dH": "enthalpy", "value": "enthalpy", "species": "to", "level": "to",
                              "name": "label"})


class CycleScene(Spec):
    """Two ways from one state to another: Hess's law, a Born-Haber cycle, bond energies."""

    type: Literal["cycle"] = "cycle"
    start: Text = Field(..., description="What the first level holds: 'Na(s) + 1/2 Cl2(g)'.")
    end: Text = Field("", description="What the last level holds: 'NaCl(s)'.")
    path: List[Leg] = Field(..., min_length=1, max_length=8, description="The long way, step by step.")
    direct: Leg = Field(..., description="The short way, from the first level to the last one.")
    unit: Literal["kJ/mol", "kJ", "kcal/mol", "eV"] = "kJ/mol"
    to_scale: bool = Field(True, description="Levels at heights in proportion to their enthalpies; false spaces them evenly.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        return aliases(data, {"steps": "path", "from": "start", "indirect": "path", "reactants": "start", "products": "end",
                              "overall": "direct"})

    @model_validator(mode="after")
    def _one_unknown(self) -> "CycleScene":
        missing = [leg for leg in [*self.path, self.direct] if leg.enthalpy is None]
        if len(missing) > 1:
            raise ValueError(f"{len(missing)} enthalpies are missing: a cycle gives one of them, the others are data")
        return self


Scene = Annotated[Union[ProfileScene, CycleScene], Field(discriminator="type")]
_KINDS = {"reaction_profile": "profile", "energy_profile": "profile", "barrier": "profile", "hess": "cycle", "born_haber": "cycle",
          "hess_cycle": "cycle", "born_haber_cycle": "cycle", "enthalpy_diagram": "cycle", "levels": "cycle"}


def _guess(data: Dict[str, Any]) -> Optional[str]:
    if "direct" in data or "path" in data:
        return "cycle"
    return "profile"


class EnergyProfileSpec(LabSpec):
    """Energies of a reaction."""

    scene: Scene

    @model_validator(mode="before")
    @classmethod
    def _flat(cls, data: Any) -> Any:
        return flatten(cls, data, _KINDS, _guess)
