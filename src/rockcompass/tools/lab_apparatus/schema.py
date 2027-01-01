"""Specification of the ``lab_apparatus`` tool: the assemblies of a chemistry laboratory, in section."""

from typing import Annotated, Any, Dict, List, Literal, Optional, Union

from pydantic import Field, model_validator

from .._chem import LabPart, LabSpec, aliases
from .._physics import flatten

Text = Annotated[str, Field(max_length=60)]
Tint = Annotated[str, Field(max_length=20, description="A colour word (blue, pink, yellow, green, orange, violet, brown, colourless) or the "
                                                       "solute that colours the liquid: 'CuSO4', 'KMnO4'.")]


class _Setup(LabPart):
    units = {"volume_added": "mL", "temperature": "degC", "volume": "mL", "stock": "mol/L", "concentration": "mol/L", "pipette": "mL"}

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        return aliases(data, {"analyte": "beaker", "titrant": "burette", "erlenmeyer": "flask_content", "content": "contents",
                              "liquid": "contents", "mixture": "contents", "reaction_mixture": "contents", "color": "contents_color",
                              "colour": "contents_color"})


class TitrationSetup(_Setup):
    """A burette over a beaker or a conical flask."""

    type: Literal["titration"] = "titration"
    burette: Text = Field("", description="What the burette holds: 'NaOH, 0.10 mol/L'. A formula is set as a formula.")
    beaker: Text = Field("", description="What is titrated.")
    burette_color: Optional[Tint] = None
    beaker_color: Optional[Tint] = None
    vessel: Literal["beaker", "conical_flask"] = "beaker"
    probe: Literal["pH", "conductivity", "potential", "none"] = Field("pH", description="The electrode and its meter; 'none' for a "
                                                                                          "titration with an indicator.")
    reading: Optional[Text] = Field(None, description="What the meter shows: '4.76'.")
    volume_added: Optional[float] = Field(None, ge=0, le=25, description="Volume already poured, in mL: it sets the level in the burette "
                                                                         "(25 mL, zero at the top).")
    stirrer: bool = Field(True, description="The magnetic stirrer and its bar.")


class RefluxSetup(_Setup):
    """Heating under reflux."""

    type: Literal["reflux"] = "reflux"
    contents: Text = Field("", description="What the flask holds.")
    contents_color: Optional[Tint] = None
    heating: Literal["mantle", "water_bath"] = "mantle"
    guard: bool = Field(False, description="A drying tube on top of the condenser.")


class DistillationSetup(_Setup):
    """Simple or fractional distillation; steam distillation with water and plants in the flask."""

    type: Literal["distillation"] = "distillation"
    column: bool = Field(True, description="A Vigreux column: fractional distillation. false for a simple one.")
    contents: Text = Field("", description="What the flask holds.")
    distillate: Text = Field("", description="What is collected.")
    contents_color: Optional[Tint] = None
    distillate_color: Optional[Tint] = None
    temperature: Optional[float] = Field(None, ge=-50, le=400, description="Read at the head of the column, in degrees C.")
    layers: bool = Field(False, description="Two layers in the receiver: an essential oil over water.")


class FiltrationSetup(_Setup):
    """A funnel with its filter paper."""

    type: Literal["filtration"] = "filtration"
    contents: Text = Field("", description="The solid kept by the paper.")
    filtrate: Text = ""
    filtrate_color: Optional[Tint] = None
    contents_color: Optional[Tint] = None


class VacuumFiltrationSetup(_Setup):
    """A Buchner funnel on a flask under vacuum."""

    type: Literal["vacuum_filtration"] = "vacuum_filtration"
    contents: Text = Field("", description="The solid kept by the paper.")
    filtrate: Text = ""
    filtrate_color: Optional[Tint] = None
    contents_color: Optional[Tint] = None
    trap: bool = Field(True, description="A safety flask before the pump.")


class Layer(LabPart):
    units = {"density": "g/mL"}

    name: Text
    density: Optional[float] = Field(None, gt=0, le=25, description="In g/mL: the denser liquid is drawn at the bottom.")
    color: Optional[Tint] = None

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        return {"name": data} if isinstance(data, str) else aliases(data, {"label": "name", "d": "density", "colour": "color"})


class SeparatingFunnelSetup(_Setup):
    """Two liquids that do not mix, in a separating funnel."""

    type: Literal["separating_funnel"] = "separating_funnel"
    layers: List[Layer] = Field(..., min_length=2, max_length=2, description="The two liquids, the upper one first unless their densities "
                                                                             "are given.")


class GasCollectionSetup(_Setup):
    """A gas made in a flask and collected over water."""

    type: Literal["gas_collection"] = "gas_collection"
    contents: Text = Field("", description="What the flask holds: 'Zn + HCl'.")
    contents_color: Optional[Tint] = None
    funnel: Text = Field("", description="What the dropping funnel holds; no funnel when it is empty.")
    gas: Text = Field("", description="The gas collected: 'H2'.")
    volume: Optional[float] = Field(None, ge=0, le=100, description="Gas in the graduated cylinder (100 mL), in mL.")


class DilutionSetup(_Setup):
    """The steps of a dilution: pipette, flask, water, mark."""

    type: Literal["dilution"] = "dilution"
    species: Text = ""
    stock: Optional[float] = Field(None, gt=0, description="Concentration of the stock solution, in mol/L.")
    concentration: Optional[float] = Field(None, gt=0, description="Concentration wanted, in mol/L.")
    volume: Optional[float] = Field(None, gt=0, description="Volume of the flask, in mL.")
    pipette: Optional[float] = Field(None, gt=0, description="Volume taken, in mL. Of the four values, three give the fourth.")
    contents_color: Optional[Tint] = None

    @model_validator(mode="before")
    @classmethod
    def _symbols(cls, data: Any) -> Any:
        return aliases(data, {"C0": "stock", "C1": "concentration", "V1": "volume", "V0": "pipette", "initial_concentration": "stock",
                              "final_concentration": "concentration", "final_volume": "volume", "solute": "species"})


class CalorimeterSetup(_Setup):
    """A calorimeter: insulated vessel, water, thermometer, stirrer, and the body put in the water."""

    type: Literal["calorimeter"] = "calorimeter"
    contents: Text = Field("", description="The liquid: 'water, 200 g'. Named 'water' when omitted.")
    contents_color: Optional[Tint] = None
    body: Text = Field("", description="The solid in the liquid: 'copper block, 100 g'. None when omitted.")
    temperature: Optional[float] = Field(None, ge=-50, le=150, description="Read on the thermometer, in degrees C.")
    stirrer: bool = Field(True, description="The stirrer through the lid.")
    resistor: bool = Field(False, description="A heating resistor in the liquid, with its two terminals.")

    @model_validator(mode="before")
    @classmethod
    def _body_names(cls, data: Any) -> Any:
        return aliases(data, {"object": "body", "solid": "body", "metal": "body", "block": "body", "sample": "body",
                              "water": "contents", "heater": "resistor", "heating_resistor": "resistor"})


Scene = Annotated[Union[TitrationSetup, RefluxSetup, DistillationSetup, FiltrationSetup, VacuumFiltrationSetup, SeparatingFunnelSetup,
                        GasCollectionSetup, DilutionSetup, CalorimeterSetup], Field(discriminator="type")]
_KINDS = {"titration_setup": "titration", "reflux_heating": "reflux", "heating_under_reflux": "reflux", "chauffage_a_reflux": "reflux",
          "fractional_distillation": "distillation", "simple_distillation": "distillation", "steam_distillation": "distillation",
          "hydrodistillation": "distillation", "buchner": "vacuum_filtration", "decantation": "separating_funnel", "extraction":
          "separating_funnel", "liquid_liquid_extraction": "separating_funnel", "gas": "gas_collection", "dosage": "titration",
          "calorimetry": "calorimeter", "calorimetre": "calorimeter", "calorimètre": "calorimeter", "dewar": "calorimeter"}


def _guess(data: Dict[str, Any]) -> Optional[str]:
    return "titration" if "burette" in data else "separating_funnel" if "layers" in data else None


class LabApparatusSpec(LabSpec):
    """An assembly of glassware."""

    scene: Scene
    parts: Literal["names", "numbers", "none"] = Field("names", description=(
        "The parts named, numbered (for the pupils to name; the key is in the facts, and under the figure with 'results') or not "
        "labelled."))
    mirror: bool = Field(False, description="The assembly drawn the other way round: the stand on the other side. Texts stay readable.")
    width: float = Field(12.0, ge=5, le=30, description="Width of the figure, in cm.")

    @model_validator(mode="before")
    @classmethod
    def _flat(cls, data: Any) -> Any:
        if isinstance(data, dict):
            if data.get("labels") in ("names", "numbers", "none"):
                data = dict(data, parts=data["labels"])
                del data["labels"]
            kind = data.get("scene", data).get("type") if isinstance(data.get("scene", data), dict) else None
            data = flatten(cls, data, _KINDS, _guess)
            if isinstance(kind, str) and kind.replace(" ", "_").replace("-", "_").lower() == "simple_distillation":
                data["scene"].setdefault("column", False)
        return data
