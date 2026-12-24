"""Specification of the ``stereochemistry`` tool: the shape of molecules around a carbon, a bond or a ring.

One ``scene``, chosen by its ``type``: ``center`` (perspective, with wedges), ``fischer``, ``newman``,
``rotation`` (energy of the conformations), ``alkene`` (Z and E) and ``chair`` (cyclohexane).
"""

from typing import Annotated, Any, Dict, List, Literal, Optional, Tuple, Union

from pydantic import Field, field_validator, model_validator

from ...errors import SpecError
from .._base import Spec
from .._chem import LabSpec, aliases
from .._physics import flatten
from . import engine as e

Text = Annotated[str, Field(max_length=60)]


class GroupSpec(Spec):
    """A substituent the tool does not know, or one with its own priority."""

    name: Text
    smiles: Optional[str] = Field(None, max_length=120, description="Its SMILES, the bonded atom first: 'CC(=O)O' for CH2COOH.")
    priority: Optional[int] = Field(None, ge=1, le=4, description="Its rank, instead of the one computed.")

    def group(self) -> e.Group:
        return e.read_group(self.name, self.smiles, self.priority)


Substituent = Annotated[Union[Text, GroupSpec], Field(description="'CH3', 'OH', 'COOH', 'C6H5'... or {\"name\", \"smiles\", \"priority\"}.")]


def group(value: Any) -> e.Group:
    return e.read_group(value) if isinstance(value, str) else value.group()


def _check(self: Any) -> Any:
    try:
        self.checked()
    except SpecError as exc:
        raise ValueError(str(exc)) from None
    return self


class CenterScene(Spec):
    """A tetrahedral carbon in perspective: two bonds in the plane, one to the front, one to the back."""

    type: Literal["center"] = "center"
    molecule: Optional[Text] = Field(None, description="A known molecule instead of 'groups': 'lactic acid', 'butan-2-ol', '2-bromobutane', "
                                                       "'glyceraldehyde', or an amino acid ('L-alanine').")
    groups: List[Substituent] = Field(default_factory=list, max_length=4, description=(
        "The four groups. With 'configuration' the tool finds their places; without it they are drawn in this order: up, left, front, back."))
    configuration: Optional[Literal["R", "S", "D", "L"]] = Field(None, description="The configuration wanted (D or L for an amino acid).")
    pair: bool = Field(False, description="The molecule and its mirror image, with the mirror between them.")
    show_priorities: bool = Field(False, description="The ranks 1 to 4 of the groups.")
    show_rotation: bool = Field(False, description="The arrow that turns from 1 to 3, when the last group is at the back.")
    show_configuration: bool = Field(True, description="(R) or (S) under the drawing.")
    label: Optional[Text] = Field(None, description="Name written under the drawing.")
    wedge: Literal["right", "left"] = Field("right", description="The side of the bonds that leave the page (the solid wedge and the hashed "
                                                                 "bond). The configuration stays the same.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        data = aliases(data, {"wedge_side": "wedge", "enantiomers": "pair", "mirror": "pair", "priorities": "show_priorities", "rotation": "show_rotation",
                              "substituents": "groups", "config": "configuration", "name": "molecule"})
        if isinstance(data, dict):
            places = data.get("groups") if isinstance(data.get("groups"), dict) else data
            if isinstance(places, dict) and {"up", "left", "front", "back"} <= set(places):
                chosen = [places[k] for k in ("up", "left", "front", "back")]
                data = {k: v for k, v in data.items() if k not in ("up", "left", "front", "back")}
                data["groups"] = chosen
        return data

    @model_validator(mode="after")
    def _known(self) -> "CenterScene":
        return _check(self)

    def checked(self) -> Tuple[List[e.Group], Optional[str], Optional[str]]:
        """The four groups in the places up, left, front and back; the molecule and the configuration asked for."""
        name, given = e.plain_name(self.molecule) if self.molecule else (None, None)
        wanted = self.configuration or given
        if self.groups:
            if len(self.groups) != 4:
                raise SpecError(f"a tetrahedral carbon has four groups; {len(self.groups)} given (write 'H' for a hydrogen)")
            found = [group(g) for g in self.groups]
        elif name in e.AMINO:
            found = [e.read_group(g) for g in ("COOH", e.AMINO[name], "NH2", "H")]
        elif name in e.MOLECULES:
            found = [e.read_group(g) for g in e.MOLECULES[name]]
        elif name is None:
            raise SpecError("give the four 'groups' of the carbon, or a 'molecule'")
        else:
            raise SpecError(f"'{self.molecule}' is not in the table: give its four 'groups' ('H', 'OH', 'CH3', 'COOH'...)")
        return found, name, wanted


class ChainCarbon(Spec):
    """A carbon of a Fischer projection, with its two horizontal groups."""

    left: Substituent = "H"
    right: Substituent = "H"
    carbonyl: bool = Field(False, description="A C=O in the chain, as in fructose.")


class FischerScene(Spec):
    """The Fischer projection of a chain, its most oxidised end at the top."""

    type: Literal["fischer"] = "fischer"
    molecule: Optional[Text] = Field(None, description="A known molecule instead of the groups: 'D-glucose', 'L-alanine', 'tartaric acid', "
                                                       "'L-threonine', 'D-glyceraldehyde'...")
    top: Optional[Substituent] = None
    bottom: Optional[Substituent] = None
    centers: List[ChainCarbon] = Field(default_factory=list, max_length=8, description=(
        "The carbons of the chain between the two ends, top to bottom: [{\"left\": \"H\", \"right\": \"OH\"}, ...]."))
    pair: bool = Field(False, description="The molecule and its mirror image.")
    all_isomers: bool = Field(False, description="Every stereoisomer of the chain (four asymmetric carbons at most), the enantiomers side "
                                                 "by side and the meso forms named.")
    show_configuration: bool = Field(True, description="R or S beside each asymmetric carbon.")
    show_numbers: bool = Field(False, description="The number of each carbon.")
    show_series: bool = Field(False, description="Circle the group that makes the molecule D or L.")
    first_number: int = Field(2, ge=1, le=20, description="Number of the first carbon under the top group.")
    label: Optional[Text] = None

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        data = aliases(data, {"centres": "centers", "carbons": "centers", "enantiomers": "pair", "mirror": "pair", "name": "molecule",
                              "stereoisomers": "all_isomers", "isomers": "all_isomers", "numbers": "show_numbers", "series": "show_series"})
        if isinstance(data, dict) and isinstance(data.get("centers"), list):
            data["centers"] = [{"left": c[0], "right": c[1]} if isinstance(c, (list, tuple)) and len(c) == 2 else c for c in data["centers"]]
        return data

    @model_validator(mode="after")
    def _known(self) -> "FischerScene":
        return _check(self)

    def checked(self) -> Tuple[e.Group, List[e.Centre], e.Group, Optional[str]]:
        """The top, the carbons and the bottom, with the name of a known molecule."""
        if self.centers:
            if self.top is None or self.bottom is None:
                raise SpecError("give the 'top' and the 'bottom' groups of the chain")
            carbons = [e.Centre(None, None, True) if c.carbonyl else e.Centre(group(c.left), group(c.right)) for c in self.centers]
            e.read_chain(group(self.top), carbons, group(self.bottom))
            return group(self.top), carbons, group(self.bottom), None
        if self.molecule is None:
            raise SpecError("give a 'molecule', or the 'top', the 'centers' and the 'bottom' of the chain")
        name, series = e.plain_name(self.molecule)
        g = e.read_group
        if name in e.SUGARS:
            top, sides = e.SUGARS[name]
            carbons = [e.Centre(g("H"), g("H")) if x == "-" else e.Centre(g("H"), g("OH")) if x == "R" else e.Centre(g("OH"), g("H")) for x in sides]
            if top == "CO":
                carbons = [e.Centre(None, None, True), *carbons]
            ends = (g("CH2OH" if top == "CO" else top), g("CH2OH"))
            if series == "L":
                carbons = mirror(carbons)
        elif name in e.AMINO:
            ends, carbons = (g("COOH"), g(e.AMINO[name])), [e.Centre(g("NH2"), g("H"))]
            if series == "D":
                carbons = mirror(carbons)
        elif name == "threonine":
            ends, carbons = (g("COOH"), g("CH3")), [e.Centre(g("NH2"), g("H")), e.Centre(g("H"), g("OH"))]
            if series == "D":
                carbons = mirror(carbons)
        elif name in ("tartaric_acid", "meso_tartaric_acid"):
            ends, carbons = (g("COOH"), g("COOH")), [e.Centre(g("H"), g("OH")), e.Centre(g("OH"), g("H"))]
            if name.startswith("meso"):
                carbons = [carbons[0], carbons[0]]
            elif series == "D":
                carbons = mirror(carbons)
            name = "tartaric_acid"
        elif name == "lactic_acid":
            ends, carbons = (g("COOH"), g("CH3")), [e.Centre(g("OH"), g("H"))]
            if series in ("D", "R"):
                carbons = mirror(carbons)
        else:
            raise SpecError(f"'{self.molecule}' is not in the table: give the 'top', the 'centers' and the 'bottom' of the chain")
        return ends[0], carbons, ends[1], name


def mirror(carbons: List[e.Centre]) -> List[e.Centre]:
    return [e.Centre(c.right, c.left, c.carbonyl) for c in carbons]


#: The three groups of the front and of the back carbon.
_CONFORMERS: Dict[str, Tuple[Tuple[str, ...], Tuple[str, ...]]] = {
    "ethane": (("H", "H", "H"), ("H", "H", "H")), "propane": (("CH3", "H", "H"), ("H", "H", "H")),
    "butane": (("CH3", "H", "H"), ("CH3", "H", "H")), "2_methylbutane": (("CH3", "H", "H"), ("CH3", "CH3", "H")),
    "2,3_dimethylbutane": (("CH3", "CH3", "H"), ("CH3", "CH3", "H")), "1,2_dichloroethane": (("Cl", "H", "H"), ("Cl", "H", "H")),
    "ethylene_glycol": (("OH", "H", "H"), ("OH", "H", "H")),
}
_FAMILY = {"n_butane": "butane", "ethane_1,2_diol": "ethylene_glycol", "1,2_dibromoethane": "", "isopentane": "2_methylbutane"}


def _conformer(name: str) -> Tuple[Tuple[str, ...], Tuple[str, ...]]:
    key = name.strip().lower().replace("-", "_").replace(" ", "_")
    key = _FAMILY.get(key, key)
    if key not in _CONFORMERS:
        raise SpecError(f"'{name}' is not in the table: give the three groups of the 'front' and of the 'back' carbon")
    return _CONFORMERS[key]


class _Bond(Spec):
    molecule: Optional[Text] = Field(None, description="'ethane', 'propane', 'butane', '2-methylbutane', '1,2-dichloroethane', instead of the groups.")
    front: List[Substituent] = Field(default_factory=list, max_length=3, description="The three groups of the front carbon, clockwise.")
    back: List[Substituent] = Field(default_factory=list, max_length=3, description="The three groups of the back carbon, clockwise.")

    @model_validator(mode="after")
    def _known(self) -> "_Bond":
        return _check(self)

    def checked(self) -> Tuple[List[e.Group], List[e.Group]]:
        if self.front or self.back:
            if len(self.front) != 3 or len(self.back) != 3:
                raise SpecError("each carbon of the bond has three more groups: give three in 'front' and three in 'back' ('H' included)")
            return [group(g) for g in self.front], [group(g) for g in self.back]
        if self.molecule is None:
            raise SpecError("give a 'molecule' ('butane'), or the three groups of the 'front' and of the 'back' carbon")
        a, b = _conformer(self.molecule)
        return [e.read_group(g) for g in a], [e.read_group(g) for g in b]


class NewmanScene(_Bond):
    """One conformation or several, seen along the bond."""

    type: Literal["newman"] = "newman"
    angles: List[float] = Field(default_factory=lambda: [60.0], min_length=1, max_length=7, description=(
        "Angle between the first group of the front and the first group of the back, in degrees: 0 eclipsed, 60 gauche, 180 anti. One "
        "drawing for each."))
    show_names: bool = Field(True, description="'staggered', 'eclipsed', 'gauche', 'anti' under each drawing.")
    show_angle: bool = Field(False, description="The arc of the dihedral angle.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        data = aliases(data, {"angle": "angles", "dihedral": "angles", "conformations": "angles", "conformation": "angles", "names": "show_names"})
        if isinstance(data, dict) and "angles" in data:
            words = {"eclipsed": 0.0, "syn": 0.0, "gauche": 60.0, "staggered": 60.0, "anti": 180.0, "eclipsee": 0.0, "éclipsée": 0.0, "decalee": 60.0,
                     "décalée": 60.0}
            value = data["angles"] if isinstance(data["angles"], list) else [data["angles"]]
            data["angles"] = [words.get(v.strip().lower(), v) if isinstance(v, str) else v for v in value]
        return data


class RotationScene(_Bond):
    """The energy of the conformations against the angle."""

    type: Literal["rotation"] = "rotation"
    energies: List[float] = Field(default_factory=list, max_length=6, description=(
        "Energies in kJ/mol at 0, 60, 120, 180, 240 and 300 degrees, when the groups are not H and CH3; known otherwise."))
    show_projections: bool = Field(True, description="The Newman projection over each extremum.")
    grid: bool = True

    @field_validator("energies")
    @classmethod
    def _six(cls, value: List[float]) -> List[float]:
        if value and len(value) != 6:
            raise ValueError("six energies are needed: at 0, 60, 120, 180, 240 and 300 degrees")
        return value


class AlkeneScene(Spec):
    """A double bond and its four groups."""

    type: Literal["alkene"] = "alkene"
    left: List[Substituent] = Field(..., min_length=2, max_length=2, description="The two groups of the left carbon, the upper one first.")
    right: List[Substituent] = Field(..., min_length=2, max_length=2, description="The two groups of the right carbon, the upper one first.")
    configuration: Optional[Literal["Z", "E"]] = Field(None, description="The isomer wanted: the groups are placed for it.")
    pair: bool = Field(False, description="Both isomers.")
    show_priorities: bool = False
    show_configuration: bool = True
    label: Optional[Text] = Field(None, description="Name of the molecule without its descriptor: 'but-2-ene'.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        data = aliases(data, {"priorities": "show_priorities", "both": "pair", "isomers": "pair", "name": "label", "molecule": "label"})
        if isinstance(data, dict) and "left" not in data and isinstance(data.get("label"), str):
            known = {"but_2_ene": ("CH3", "H", "CH3", "H"), "2_butene": ("CH3", "H", "CH3", "H"), "but2ene": ("CH3", "H", "CH3", "H"),
                     "pent_2_ene": ("CH3", "H", "C2H5", "H"), "1,2_dichloroethene": ("Cl", "H", "Cl", "H"),
                     "butenedioic_acid": ("COOH", "H", "COOH", "H")}
            key = data["label"].strip().lower().replace("-", "_").replace(" ", "_").replace("è", "e")
            if key in known:
                a, b, c, d = known[key]
                data.update(left=[a, b], right=[c, d])
        return data

    @model_validator(mode="after")
    def _known(self) -> "AlkeneScene":
        return _check(self)

    def checked(self) -> Tuple[List[e.Group], List[e.Group], List[int], List[int]]:
        a, b = [group(g) for g in self.left], [group(g) for g in self.right]
        ra, rb = (e.priorities(x) if any(g.rank for g in x) else e.ranks([e.group_tree(g) for g in x]) for x in (a, b))
        if (self.configuration or self.pair) and (ra[0] == ra[1] or rb[0] == rb[1]):
            raise SpecError("a carbon of the double bond has two identical groups: there is no Z and no E isomer")
        return a, b, ra, rb


class RingGroup(Spec):
    """A substituent of the ring."""

    position: int = Field(..., ge=1, le=6)
    group: Substituent
    place: Literal["up", "down", "axial", "equatorial"] = Field("equatorial", description="Side of the ring, or place in the first chair.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        return aliases(data, {"carbon": "position", "name": "group", "side": "place", "substituent": "group", "at": "position"})


class ChairScene(Spec):
    """Cyclohexane as a chair, and its other chair."""

    type: Literal["chair"] = "chair"
    substituents: List[RingGroup] = Field(default_factory=list, max_length=6, description="Without any, the axial and equatorial bonds are shown.")
    flip: bool = Field(False, description="The two chairs, with the equilibrium between them.")
    show_hydrogens: bool = Field(False, description="The other bond of each carbon that has a substituent, with its H.")
    show_numbers: bool = Field(False, description="The numbers of the carbons.")
    show_names: bool = Field(True, description="'axial' or 'equatorial', and the more stable chair when it can be told.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        return aliases(data, {"groups": "substituents", "ring_flip": "flip", "both": "flip", "numbers": "show_numbers", "hydrogens": "show_hydrogens"})

    @model_validator(mode="after")
    def _once(self) -> "ChairScene":
        seen = [q.position for q in self.substituents]
        if len(set(seen)) != len(seen):
            raise ValueError("two substituents have the same 'position'")
        for q in self.substituents:
            group(q.group)
        return self


Scene = Annotated[Union[CenterScene, FischerScene, NewmanScene, RotationScene, AlkeneScene, ChairScene], Field(discriminator="type")]
_KINDS = {"centre": "center", "cram": "center", "perspective": "center", "wedge": "center", "tetrahedral": "center", "enantiomers": "center",
          "stereocenter": "center", "chiral_center": "center", "asymmetric_carbon": "center", "fischer_projection": "fischer", "sugar": "fischer",
          "newman_projection": "newman", "conformation": "newman", "conformations": "newman", "conformational_analysis": "rotation",
          "energy": "rotation", "z_e": "alkene", "ze": "alkene", "e_z": "alkene", "double_bond": "alkene", "cyclohexane": "chair",
          "chair_conformation": "chair"}


def _guess(data: Dict[str, Any]) -> Optional[str]:
    if "centers" in data or "centres" in data:
        return "fischer"
    if "front" in data and "groups" not in data and "up" not in data:
        return "newman"
    if "substituents" in data and isinstance(data["substituents"], list) and data["substituents"] and isinstance(data["substituents"][0], dict) \
            and "position" in data["substituents"][0]:
        return "chair"
    if "groups" in data or "up" in data:
        return "center"
    if isinstance(data.get("molecule"), str):
        name = e.plain_name(data["molecule"])[0]
        return "fischer" if name in e.SUGARS or name in ("tartaric_acid", "threonine") else "center" if name in e.AMINO or name in e.MOLECULES else None
    return None


class StereochemistrySpec(LabSpec):
    """The shape of a molecule."""

    scene: Scene
    width: float = Field(12.0, ge=4, le=30, description="Width available, in cm; a small molecule takes less.")

    @model_validator(mode="before")
    @classmethod
    def _flat(cls, data: Any) -> Any:
        return flatten(cls, data, _KINDS, _guess)
