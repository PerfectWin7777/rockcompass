"""Specification of the ``chemistry`` tool.

A figure is one ``scene``, chosen by its ``type``:

* ``molecules``: one or more structures drawn from SMILES (laid out and drawn
  by RockCompass, skeletal, condensed or developed), from a formula, or from
  raw chemfig code;
* ``equation``: a chemical equation typeset with mhchem, checked for atoms and
  charge, and balanced on request;
* ``reaction``: a reaction scheme whose reactants and products are structures,
  with arrows carrying the conditions.

SMILES are read, laid out and checked in Python, so the facts (formula, molar
mass, rings, functional groups, balance) always match the drawing.
"""

import re
from typing import Annotated, List, Literal, Optional, Union

from pydantic import Field, PrivateAttr, field_validator, model_validator

from .._base import FigureSpec, Spec
from .formula import FormulaError, parse_equation, parse_species
from .layout import LayoutError
from .smiles import SmilesError, parse_smiles

Display = Literal["skeletal", "condensed", "developed"]
Style = Literal["zigzag", "straight"]

_CHEMFIG_COMMANDS = {
    "lewis", "Lewis", "charge", "Charge", "chembelow", "chemabove", "chemleft", "chemright", "printatom",
    "mcfplus", "mcfminus", "chemsign", "textbf", "textit", "scriptstyle", "small", "footnotesize", "ldots",
    "cdot", "bullet", "oplus", "ominus", "delta", "Delta", "alpha", "beta", "mathrm", "chemfig", "chemname",
    "mcfcringle", "setchemfig",
}


def check_chemfig(code: str) -> str:
    depth = 0
    for ch in code:
        depth += {"{": 1, "}": -1}.get(ch, 0)
        if depth < 0:
            raise ValueError("unbalanced braces in the chemfig code")
    if depth:
        raise ValueError("unbalanced braces in the chemfig code")
    for name in re.findall(r"\\([A-Za-z@]+)", code):
        if name not in _CHEMFIG_COMMANDS:
            raise ValueError(f"the command \\{name} is not allowed in chemfig code")
    if re.search(r"\\[^A-Za-z@]", code) or "%" in code or "#" in code:
        raise ValueError("chemfig code cannot contain '%', '#' or a backslash before a non-letter")
    return code


_TEXT = re.compile(r"^[^\\{}%#&~]*$")


def check_text(value: Optional[str]) -> Optional[str]:
    if value is not None and not _TEXT.match(value):
        raise ValueError("text cannot contain \\ { } % # & ~")
    return value


class ChemistryConfig(Spec):
    display: Display = Field("skeletal", description="How structures from SMILES are written: 'skeletal' (carbon "
                             "atoms are corners), 'condensed' (CH3-CH2-OH) or 'developed' (every H drawn).")
    style: Optional[Style] = Field(None, description="Chain shape: 'zigzag' (120 degrees) or 'straight' (horizontal "
                                   "main chain, perpendicular branches). Default: zigzag for skeletal, straight "
                                   "for condensed and developed.")
    aromatic: Literal["kekule", "circle"] = Field("kekule", description="Aromatic rings with alternating double "
                                                  "bonds, or with a circle.")
    bond_length: Optional[float] = Field(None, gt=0.3, le=3, description="Bond length in cm. Default: 0.8 "
                                         "(skeletal), 1.2 (condensed), 0.9 (developed).")
    columns: int = Field(4, ge=1, le=8, description="Molecules per row in a 'molecules' scene.")
    show_formula: bool = Field(False, description="Write the molecular formula under each structure.")

    @property
    def chain_style(self) -> str:
        if self.style:
            return self.style
        return "zigzag" if self.display == "skeletal" else "straight"

    @property
    def length(self) -> float:
        if self.bond_length:
            return self.bond_length
        return {"skeletal": 0.8, "condensed": 1.2, "developed": 0.9}[self.display]


class Structure(Spec):
    smiles: Optional[str] = Field(None, max_length=400, description="SMILES of the species, e.g. 'CCO', "
                                  "'c1ccccc1O', '[NH4+]'. Laid out and drawn by RockCompass.")
    formula: Optional[str] = Field(None, max_length=80, description="A formula written as text with mhchem, e.g. "
                                   "'H2O', 'SO4^2-', 'Fe^3+', 'CuSO4.5H2O'.")
    chemfig: Optional[str] = Field(None, max_length=1500, description="Raw chemfig code (without \\chemfig{...}), "
                                   "drawn as written. No facts are computed for it.")
    label: Optional[str] = Field(None, max_length=80, description="Name written under the structure; math between "
                                 "dollars.")
    coefficient: Optional[Union[int, str]] = Field(None, description="Stoichiometric coefficient written before the "
                                                   "species in a reaction, e.g. 2 or '1/2'.")
    display: Optional[Display] = Field(None, description="Overrides config.display for this structure.")
    style: Optional[Style] = Field(None, description="Overrides config.style for this structure.")
    rotate: float = Field(0.0, ge=-360, le=360, description="Turns the structure, in degrees, counterclockwise.")
    flip: bool = Field(False, description="Mirrors the structure left to right.")

    _mol = PrivateAttr(None)
    _species = PrivateAttr(None)

    _label = field_validator("label")(classmethod(lambda cls, v: check_text(v)))

    @field_validator("coefficient")
    @classmethod
    def _coef(cls, v):
        if v is None:
            return v
        text = str(v).strip()
        if not re.match(r"^(\d+|\d+/\d+|\d+\.\d+)$", text) or float(eval_fraction(text)) <= 0:
            raise ValueError("a coefficient is a positive number such as 2, '1/2' or '1.5'")
        return text

    @field_validator("chemfig")
    @classmethod
    def _chemfig(cls, v):
        return v if v is None else check_chemfig(v)

    @model_validator(mode="after")
    def _read(self):
        given = [k for k in ("smiles", "formula", "chemfig") if getattr(self, k)]
        if len(given) != 1:
            raise ValueError("give exactly one of 'smiles', 'formula' or 'chemfig'")
        if self.smiles:
            try:
                self._mol = parse_smiles(self.smiles)
            except SmilesError as exc:
                raise ValueError(f"SMILES '{self.smiles}': {exc}") from None
        if self.formula:
            try:
                self._species = parse_species(self.formula)
            except FormulaError as exc:
                raise ValueError(f"formula '{self.formula}': {exc}") from None
        return self


def eval_fraction(text: str) -> float:
    if "/" in text:
        a, b = text.split("/")
        return int(a) / int(b) if int(b) else 0.0
    return float(text)


class MoleculesScene(Spec):
    type: Literal["molecules"]
    molecules: List[Structure] = Field(..., min_length=1, max_length=24)


class EquationScene(Spec):
    type: Literal["equation"]
    equation: str = Field(..., max_length=400, description="The equation in mhchem style: species separated by "
                          "' + ', an arrow with a space on each side ('->', '<=>', '<->', '<-', '='), optional "
                          "conditions in brackets after the arrow ('->[heat]', '->[H2SO4][reflux]').")
    balance: bool = Field(False, description="Compute the smallest whole coefficients and write them.")
    show_states: bool = Field(True, description="Keep the state symbols (aq), (s), (l), (g) written in the equation.")
    size: Literal["normal", "large", "Large", "huge"] = Field("Large", description="Text size of the equation.")

    _equation = PrivateAttr(None)
    _coefficients = PrivateAttr(None)

    @field_validator("equation")
    @classmethod
    def _text(cls, v):
        if re.search(r"[\\{}%#&~$]", v):
            raise ValueError("the equation cannot contain \\ { } % # & ~ $; write formulas as text, e.g. 'SO4^2-'")
        return v

    @model_validator(mode="after")
    def _read(self):
        from .formula import balance as solve
        try:
            self._equation = parse_equation(self.equation)
        except FormulaError as exc:
            raise ValueError(str(exc)) from None
        if self.balance:
            try:
                self._coefficients = solve(self._equation)
            except FormulaError as exc:
                raise ValueError(str(exc)) from None
        return self


class Arrow(Spec):
    kind: Literal["->", "<=>", "<->", "<-", "=>"] = Field("->", description="'->' reaction, '<=>' equilibrium, "
                                                         "'<->' resonance, '<-' reverse, '=>' retrosynthesis.")
    above: Optional[str] = Field(None, max_length=60, description="Text above the arrow (reagent, catalyst); a "
                                 "formula such as 'H2SO4' is set as a formula.")
    below: Optional[str] = Field(None, max_length=60, description="Text below the arrow (heat, solvent, time).")
    length: float = Field(1.8, ge=0.6, le=6, description="Length of the arrow in cm.")

    _above = field_validator("above")(classmethod(lambda cls, v: check_text(v)))
    _below = field_validator("below")(classmethod(lambda cls, v: check_text(v)))


class ReactionScene(Spec):
    type: Literal["reaction"]
    stages: List[List[Structure]] = Field(..., min_length=2, max_length=6, description="Groups of species, left "
                                          "to right; species of one group are joined by '+'.")
    arrows: Optional[List[Arrow]] = Field(None, description="One arrow between each pair of stages; plain '->' "
                                          "arrows when omitted.")
    check_balance: bool = Field(True, description="Report whether atoms and charge balance between the first and "
                                "last stages (when every species has a SMILES or a formula).")

    @model_validator(mode="after")
    def _arrows(self):
        if any(not stage for stage in self.stages):
            raise ValueError("every stage needs at least one species")
        if self.arrows is None:
            self.arrows = [Arrow() for _ in range(len(self.stages) - 1)]
        if len(self.arrows) != len(self.stages) - 1:
            raise ValueError(f"{len(self.stages)} stages need {len(self.stages) - 1} arrow(s), "
                             f"not {len(self.arrows)}")
        return self


Scene = Annotated[Union[MoleculesScene, EquationScene, ReactionScene], Field(discriminator="type")]


class ChemistrySpec(FigureSpec):
    config: ChemistryConfig = Field(default_factory=ChemistryConfig)
    scene: Scene

    _built = PrivateAttr(None)

    @model_validator(mode="after")
    def _layout(self):
        """Lay out every SMILES now, so an impossible ring system is reported as a spec error."""
        from .tool import build_structures
        try:
            build_structures(self)
        except LayoutError as exc:
            raise ValueError(str(exc)) from None
        return self
