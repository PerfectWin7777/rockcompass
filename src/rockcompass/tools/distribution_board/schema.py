"""Specification of the ``distribution_board`` tool: the breakers of a dwelling and the circuits they protect."""

from typing import Annotated, Any, List, Literal, Optional

from pydantic import Field, field_validator, model_validator

from ...errors import SpecError
from .._chem import LabPart, aliases
from .._installation import IN_FULL, PER_RCD, RCD_RATINGS, SOURCES, TYPE_A, Circuit, HouseSpec, kind_of, standard_of

Text = Annotated[str, Field(max_length=40)]


class BoardCircuit(LabPart):
    """One breaker and the circuit it protects."""

    units = {"rating": "A"}

    kind: Optional[str] = Field(None, max_length=40, description=(
        "lighting, sockets, kitchen_sockets, switched_sockets, cooker, oven, washing_machine, dishwasher, dryer, freezer, water_heater, shutters, "
        "ventilation, heating, ring, shower, spare...: it gives the rating, the section and the name."))
    name: Optional[Text] = Field(None, description="What is written: 'Bedroom lights'.")
    rating: Optional[float] = Field(None, gt=0, le=125, description="In A; the standard's when omitted.")
    section: Optional[float] = Field(None, gt=0, le=50, description="Copper, in mm2; the standard's when omitted.")
    points: Optional[int] = Field(None, ge=1, le=60, description="Lights or sockets on the circuit.")
    power: Optional[float] = Field(None, gt=0, le=60000, description="Power used, in W: the current is computed and compared with the rating.")
    curve: Optional[Literal["B", "C", "D"]] = None

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        if isinstance(data, str):
            return {"kind": data}
        data = aliases(data, {"type": "kind", "label": "name", "breaker": "rating", "In": "rating", "amperage": "rating", "cable": "section",
                              "P": "power", "outlets": "points", "count": "points", "lights": "points"})
        if isinstance(data, dict):
            for key, unit in (("power", {"kw": 1000.0, "w": 1.0}), ("section", {"mm2": 1.0, "mm²": 1.0})):
                value = data.get(key)
                if isinstance(value, str):
                    text = value.lower().replace(" ", "").replace(",", ".")
                    for name, size in unit.items():
                        if text.endswith(name):
                            text = text[:-len(name)]
                            break
                    else:
                        size = 1.0
                    try:
                        data[key] = float(text) * size
                    except ValueError:
                        raise ValueError(f"{key}: '{value}' is not a number with its unit") from None
        return data

    @field_validator("kind", mode="before")
    @classmethod
    def _kind(cls, value: Any) -> Any:
        return kind_of(value)


class Group(LabPart):
    """A residual current device and the breakers after it."""

    units = {"rating": "A"}

    circuits: List[BoardCircuit] = Field(..., min_length=1, max_length=12)
    rating: Optional[float] = Field(None, gt=0, le=125, description="Rating of the residual current device, in A; computed when omitted.")
    type: Literal["A", "AC", "F", "B"] = Field("AC", description="Its type.")
    sensitivity: float = Field(30.0, gt=0, le=1000, description="In mA.")
    name: Optional[Text] = None

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        data = aliases(data, {"breakers": "circuits", "rcd_type": "type", "rcd": "type", "In": "rating", "Idn": "sensitivity"})
        if isinstance(data, dict) and isinstance(data.get("type"), dict):
            inner = data.pop("type")
            data = {**inner, **data}
        if isinstance(data, dict) and isinstance(data.get("sensitivity"), str):
            data["sensitivity"] = float(data["sensitivity"].lower().replace("ma", "").replace(",", ".").strip())
        return data


class DistributionBoardSpec(HouseSpec):
    """The board of a dwelling."""

    units_of = {"main_rating": "A", "main_sensitivity": "mA", "voltage": "V"}

    groups: List[Group] = Field(default_factory=list, max_length=6, description="The residual current devices, each with its circuits.")
    circuits: List[BoardCircuit] = Field(default_factory=list, max_length=40, description=(
        "Or the circuits alone: the tool shares them between residual current devices, cooking and washing after a type A."))
    main_rating: Optional[float] = Field(45.0, gt=0, le=250, description="Main breaker or switch, in A; null for none.")
    main_sensitivity: Optional[float] = Field(None, gt=0, le=1000, description="Residual current of the main breaker, in mA; 500 with the French "
                                                                                "standard when omitted.")
    view: Literal["single_line", "panel"] = Field("single_line", description="single_line: the diagram; panel: the front of the board, row by row.")
    direction: Literal["down", "up"] = Field("down", description="Diagram: the supply at the top and the circuits below, or the supply at the bottom.")
    voltage: float = Field(230.0, gt=0, le=1000)
    modules_per_row: int = Field(13, ge=8, le=24, description="Panel: width of a row, in modules of 18 mm.")
    show_sections: bool = True
    show_points: bool = Field(True, description="The number of lights or sockets under each circuit.")
    show_numbers: bool = Field(True, description="Q1, Q2... beside the breakers.")
    width: float = Field(17.0, ge=7, le=40, description="Width of the figure, in cm.")

    @model_validator(mode="before")
    @classmethod
    def _names(cls, data: Any) -> Any:
        data = aliases(data, {"rcds": "groups", "rows": "groups", "main": "main_rating", "main_breaker": "main_rating", "norm": "standard", "norme":
                              "standard", "scene": "groups"})
        if isinstance(data, dict):
            if "standard" in data:
                data["standard"] = standard_of(data["standard"])
            if isinstance(data.get("main_rating"), dict):
                inner = aliases(data["main_rating"], {"In": "rating", "Idn": "sensitivity"})
                data["main_rating"] = inner.get("rating", 45)
                if "sensitivity" in inner:
                    data.setdefault("main_sensitivity", inner["sensitivity"])
            names = {"unifilaire": "single_line", "diagram": "single_line", "tableau": "panel", "front": "panel", "face": "panel", "board": "panel"}
            if isinstance(data.get("view"), str):
                key = data["view"].strip().lower().replace("-", "_").replace(" ", "_")
                data["view"] = names.get(key, key)
        return data

    @model_validator(mode="after")
    def _enough(self) -> "DistributionBoardSpec":
        if self.direction == "up" and self.view == "panel":
            raise ValueError("direction 'up' is for the 'single_line' view")
        if not self.groups and not self.circuits:
            raise ValueError("give the 'circuits' (['lighting', 'sockets', 'cooker'...]), or the 'groups' of circuits after each residual current device")
        if self.groups and self.circuits:
            raise ValueError("give the 'groups' or the 'circuits', not both")
        try:
            for g in self.shared():
                for c in g.circuits:
                    self.resolve(c)
        except SpecError as exc:
            raise ValueError(str(exc)) from None
        return self

    def shared(self) -> List[Group]:
        """The groups given, or the circuits shared between type A and type AC devices, eight at most after each."""
        if self.groups:
            return self.groups
        special = [c for c in self.circuits if c.kind in TYPE_A]
        rest = [c for c in self.circuits if c.kind not in TYPE_A]
        if self.standard == "BS":                                    # type A everywhere
            special, rest = [], list(self.circuits)
        need = max(2 if len(self.circuits) > 1 else 1, -(-len(self.circuits) // PER_RCD))
        out = [[] for _ in range(need)]                              # type: List[List[BoardCircuit]]
        kinds = ["AC"] * need if self.standard != "BS" else ["A"] * need
        if special:
            out[0], kinds[0] = list(special[:PER_RCD]), "A"
            rest = special[PER_RCD:] + rest
        for c in rest:
            k = min(range(need), key=lambda i: (len(out[i]) >= PER_RCD, len(out[i]), i))
            out[k].append(c)
        made = [(cs, t) for cs, t in zip(out, kinds) if cs]
        return [Group(circuits=cs, type=t) for cs, t in made]        # type: ignore[arg-type]

    def needed(self, g: Group) -> float:
        """The least rating of a residual current device: that of the main breaker, or the sum of the breakers after it if it is smaller.

        In France half of the rating of a circuit counts, but heating, hot water and vehicles count in full."""
        half = 0.5 if self.standard == "NF" else 1.0
        total = sum((1.0 if c.kind in IN_FULL else half) * self.resolve(c).rating for c in g.circuits)
        return min(total, self.main_rating) if self.main_rating else total

    def rcd(self, g: Group) -> float:
        """The rating given, or the first usual one that is enough."""
        if g.rating:
            return g.rating
        need = self.needed(g)
        return next((r for r in RCD_RATINGS if r >= need - 1e-9), RCD_RATINGS[-1])

    def resolve(self, c: BoardCircuit) -> Circuit:
        """The rating, the section and the limits of a circuit."""
        row = self.table.get(c.kind or "")
        rating, section = c.rating or (row.rating if row else None), c.section or (row.section if row else None)
        if c.kind == "spare" and rating is None:
            rating = 16.0
        if rating is None and not self.qualitative:
            raise SpecError(f"the circuit '{c.name or c.kind or '?'}' is not one of the usual circuits of {SOURCES[self.standard]}: give its 'rating' (A)" +
                            ("" if section or c.kind == "spare" else " and its 'section' (mm2)"))
        return Circuit(rating or 0.0, section or 0.0, row.points if row else None, row.area if row else None, c.curve or (row.curve if row else "C"))
