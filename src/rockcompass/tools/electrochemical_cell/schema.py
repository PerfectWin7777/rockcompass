"""Specification of the ``electrochemical_cell`` tool: cells, electrolysis and the scale of potentials.

One ``scene``, chosen by its ``type``: ``galvanic``, ``electrolysis`` and ``potential_scale``.
"""

from typing import Annotated, Any, Dict, List, Literal, Optional, Tuple, Union

from pydantic import Field, field_validator, model_validator

from ...errors import SpecError
from .._base import Spec
from .._chem import LabPart, LabSpec, aliases
from .._physics import flatten
from .._redox import Couple, custom_couple, find_couple


class HalfCell(LabPart):
    """An electrode in its solution."""

    units = {"concentration": "mol/L", "reduced_concentration": "mol/L", "pH": "", "pressure": "bar", "E0": "V"}

    couple: str = Field(..., max_length=60, description="A metal ('Zn', 'copper') or a couple 'Ox/Red': 'Cu^2+/Cu', "
                                                        "'Fe^3+/Fe^2+', 'H+/H2'.")
    concentration: float = Field(1.0, gt=0, le=20, description="Of the oxidised form, in mol/L.")
    reduced_concentration: float = Field(1.0, gt=0, le=20, description="Of the reduced form when it is dissolved, in mol/L.")
    pH: float = Field(0.0, ge=0, le=14, description="For the couples that use H+.")
    pressure: float = Field(1.0, gt=0, le=200, description="Of the gas, in bar.")
    E0: Optional[float] = Field(None, description="Standard potential in V; replaces the table's.")
    n: Optional[int] = Field(None, ge=1, le=12, description="Electrons, for a couple the tool does not know.")
    electrode: Optional[str] = Field(None, max_length=20, description="The conductor, when it is not the metal of the couple: "
                                                                      "'Pt' (default) or 'C'.")
    solution: Optional[str] = Field(None, max_length=40, description="What is written in the beaker: 'ZnSO4'.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        if isinstance(data, str):
            return {"couple": data}
        return aliases(data, {"metal": "couple", "C": "concentration", "c": "concentration", "ion_concentration": "concentration",
                              "ph": "pH", "species": "couple", "electrolyte": "solution"})

    @model_validator(mode="after")
    def _known(self) -> "HalfCell":
        try:
            self.pair()
        except SpecError as exc:
            raise ValueError(str(exc)) from None
        return self

    def pair(self) -> Couple:
        c = custom_couple(self.couple, self.E0, self.n or 1) if self.E0 is not None else find_couple(self.couple)
        return c._replace(n=self.n) if self.n and self.E0 is not None else c


class CellShow(Spec):
    electrons: bool = Field(True, description="The way of the electrons in the wire.")
    current: bool = Field(True, description="The way of the current I.")
    ions: bool = Field(True, description="The ions of the solutions, and those that cross the bridge.")
    polarity: bool = Field(True, description="The + and - signs.")
    names: bool = Field(True, description="The words anode and cathode.")
    equations: bool = Field(True, description="The half-equations under the electrodes.")
    notation: bool = Field(True, description="The notation of the cell: Zn | Zn2+ || Cu2+ | Cu.")
    potentials: bool = Field(True, description="The standard potentials used.")


class GalvanicScene(LabPart):
    """A cell that gives a current."""

    units = {"current": "A", "duration": "s", "emf": "V"}

    type: Literal["galvanic"] = "galvanic"
    left: HalfCell
    right: HalfCell
    separator: Literal["bridge", "porous"] = Field("bridge", description="A salt bridge between two beakers, or a porous wall in "
                                                                          "one tank.")
    bridge: str = Field("KNO3", max_length=30, description="Salt of the bridge: 'KNO3', 'KCl', 'NH4NO3', 'Na2SO4'.")
    load: Literal["voltmeter", "resistor", "lamp", "motor", "ammeter"] = Field("voltmeter", description="What the wire holds.")
    current: Optional[float] = Field(None, gt=0, description="Current supplied, in A: with 'duration', the masses are computed.")
    duration: Optional[float] = Field(None, gt=0, description="In s.")
    emf: Optional[float] = Field(None, gt=0, description="Voltage measured without current, in V: the concentration left out is computed from it.")
    show: CellShow = Field(default_factory=CellShow)

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        data = aliases(data, {"E": "emf", "voltage": "emf", "fem": "emf", "I": "current", "t": "duration", "time": "duration", "salt_bridge": "bridge"})
        if isinstance(data, dict):
            cells = data.pop("half_cells", None) or data.pop("electrodes", None)
            if isinstance(cells, list) and len(cells) == 2:
                data.setdefault("left", cells[0])
                data.setdefault("right", cells[1])
            for side, other in (("left", "anode"), ("right", "cathode")):
                if side not in data and other in data:
                    data[side] = data.pop(other)
        return data


class ElectrolysisScene(LabPart):
    """A generator that forces a reaction."""

    units = {"current": "A", "duration": "s", "molar_volume": "L/mol"}

    type: Literal["electrolysis"] = "electrolysis"
    electrolyte: str = Field(..., max_length=40, description="What is dissolved (or molten): 'CuSO4', 'NaCl', 'H2SO4', 'CuCl2'...")
    molten: bool = Field(False, description="The pure salt, melted: no water takes part.")
    electrodes: List[str] = Field(default_factory=lambda: ["C"], min_length=1, max_length=2, description=(
        "Material of the electrodes, anode first when they differ: 'C', 'Pt', 'Cu', 'Ag'... A copper, silver, zinc, nickel "
        "or iron anode dissolves."))
    anode: Optional[str] = Field(None, max_length=60, description="Couple oxidised, when it is not the usual one: 'O2/H2O'.")
    cathode: Optional[str] = Field(None, max_length=60, description="Couple reduced, when it is not the usual one.")
    vessel: Literal["beaker", "tubes"] = Field("beaker", description="A beaker, or an electrolyser with two tubes that collect the "
                                                                     "gases.")
    current: Optional[float] = Field(None, gt=0, description="In A.")
    duration: Optional[float] = Field(None, gt=0, description="In s; with 'current', the masses and the gas volumes are computed.")
    molar_volume: float = Field(24.0, gt=0, le=100, description="Molar volume of the gases, in L/mol.")
    show: CellShow = Field(default_factory=CellShow)

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        return aliases(data, {"I": "current", "t": "duration", "time": "duration", "solution": "electrolyte", "salt": "electrolyte",
                              "electrode": "electrodes", "Vm": "molar_volume"})

    @field_validator("electrodes", mode="before")
    @classmethod
    def _list(cls, value: Any) -> Any:
        return [value] if isinstance(value, str) else value


class PotentialScaleScene(Spec):
    """Couples ranked by their standard potential."""

    type: Literal["potential_scale"] = "potential_scale"
    couples: List[Union[str, HalfCell]] = Field(..., min_length=1, max_length=14)
    oxidant: Optional[str] = Field(None, max_length=60, description="With 'reductant', the gamma rule is drawn and the constant "
                                                                    "is computed.")
    reductant: Optional[str] = Field(None, max_length=60)
    direction: Literal["up", "down"] = Field("up", description="The way the axis goes: the strong oxidants at the top, or at the bottom.")

    @model_validator(mode="after")
    def _pair(self) -> "PotentialScaleScene":
        if (self.oxidant is None) != (self.reductant is None):
            raise ValueError("a reaction needs both its 'oxidant' and its 'reductant'")
        try:
            self.pairs()
        except SpecError as exc:
            raise ValueError(str(exc)) from None
        return self

    def pairs(self) -> List[Couple]:
        return [find_couple(c) if isinstance(c, str) else c.pair() for c in self.couples]


Scene = Annotated[Union[GalvanicScene, ElectrolysisScene, PotentialScaleScene], Field(discriminator="type")]
_KINDS = {"cell": "galvanic", "battery": "galvanic", "voltaic": "galvanic", "daniell": "galvanic", "pile": "galvanic",
          "electrolyser": "electrolysis", "electrolytic": "electrolysis", "scale": "potential_scale", "gamma": "potential_scale",
          "potentials": "potential_scale"}


def _guess(data: Dict[str, Any]) -> Optional[str]:
    if "couples" in data:
        return "potential_scale"
    return "electrolysis" if "electrolyte" in data and "left" not in data else "galvanic" if set(data) & {
        "left", "half_cells", "electrodes", "anode"} else None


class ElectrochemicalCellSpec(LabSpec):
    """Cells and electrolysis."""

    scene: Scene

    @model_validator(mode="before")
    @classmethod
    def _flat(cls, data: Any) -> Any:
        return flatten(cls, data, _KINDS, _guess)

    @classmethod
    def asked_as(cls, path: Tuple[str, ...]) -> str:
        """The concentration of a half-cell keeps its side: its name is known once the couple is read."""
        sides = {"left": "left", "anode": "left", "right": "right", "cathode": "right", "0": "left", "1": "right"}
        if path[-1] in ("concentration", "C", "c", "ion_concentration") and len(path) > 1 and path[-2] in sides:
            return sides[path[-2]] + ".concentration"
        return super().asked_as(path)
