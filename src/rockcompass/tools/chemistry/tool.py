"""TikZ translation of the ``chemistry`` tool."""

import math
from fractions import Fraction
from typing import Any, Dict, List, Optional, Tuple

from ...registry import register
from ...render.escape import safe_mixed
from ...style import table_cell
from .._base import BaseTool
from . import schema as s
from .draw import MoleculeDrawing, with_explicit_hydrogens
from .formula import FormulaError, Term, balance_report, parse_species
from .functional import molecule_facts
from .layout import Layout
from .smiles import ring_closures

GAP = 0.45  # cm between the separate species of one SMILES


def _n(x: float) -> str:
    text = f"{float(x):.3f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


class Built:
    """A structure ready to draw: TikZ lines for SMILES, facts for everything."""

    def __init__(self, item: s.Structure, config: s.ChemistryConfig, key: str):
        self.item = item
        self.key = key
        self.lines: List[Tuple[Tuple[str, ...], str]] = []
        self.facts: Dict[str, Any] = {}
        self.overlaps = 0
        if item.label:
            self.facts["label"] = item.label
        if item.smiles:
            self._smiles(config)
        elif item.formula:
            sp = item._species
            self.facts.update({"formula": sp.hill or sp.text, "molar_mass": round(sp.molar_mass, 3),
                               "charge": sp.charge})
        else:
            self.facts["source"] = "chemfig"

    def _smiles(self, config: s.ChemistryConfig) -> None:
        item = self.item
        mol = item._mol
        display = item.display or config.display
        style = item.style or (config.style if config.style else ("zigzag" if display == "skeletal" else "straight"))
        length = config.bond_length or {"skeletal": 0.8, "condensed": 1.2, "developed": 0.9}[display]
        rings = ring_closures(mol)
        self.facts["smiles"] = item.smiles
        self.facts.update(molecule_facts(mol, list(range(len(mol.atoms))), rings))
        draw_mol = with_explicit_hydrogens(mol) if display == "developed" else mol
        x = 0.0
        for c, comp in enumerate(draw_mol.components()):
            layout = Layout(draw_mol, comp, style)
            if item.rotate or item.flip:
                _transform(layout, item.rotate, item.flip)
            self.overlaps += layout.overlaps()
            drawing = MoleculeDrawing(draw_mol, layout, display, length, config.aromatic, prefix=f"{self.key}c{c}a")
            x0, y0, x1, y1 = drawing.bounds()
            self.lines += drawing.tikz((x - x0, -(y0 + y1) / 2), indent="    ")
            x += x1 - x0 + GAP
        if self.overlaps:
            self.facts["layout_warning"] = (f"{self.overlaps} pair(s) of atoms are drawn too close; try 'rotate', "
                                            "'flip', another 'style', or the 'chemfig' field")

    def names(self) -> Tuple[str, ...]:
        """The names of the molecule: its label, its formula."""
        formula = self.item.formula or self.facts.get("formula")
        return ("molecules", *(str(n) for n in (formula, self.item.label) if n))

    def content(self) -> str:
        item = self.item
        if item.smiles:
            body = "\n".join(line for _, line in self.lines)
            # The atoms' nodes are centred on their atoms: they must not take the anchor of the
            # node the picture sits in (anchor=west in a reaction scheme).
            return ("\\begin{tikzpicture}[baseline=(current bounding box.center), "
                    "every node/.append style={anchor=center}]\n"
                    f"{body}\n  \\end{{tikzpicture}}")
        if item.formula:
            return f"\\ce{{{mhchem(item.formula)}}}"
        return f"\\chemfig{{{item.chemfig}}}"

    def caption(self, config: s.ChemistryConfig) -> str:
        parts = []
        if config.show_formula and "formula" in self.facts and self.item.smiles:
            parts.append(f"\\ce{{{self.facts['formula']}}}")
        if self.item.label:
            parts.append(safe_mixed(self.item.label))
        return "\\\\[0.5mm]".join("\\small " + p for p in parts)


def _transform(layout: Layout, rotate: float, flip: bool) -> None:
    c, sn = math.cos(math.radians(rotate)), math.sin(math.radians(rotate))
    for a, (x, y) in list(layout.pos.items()):
        if flip:
            x = -x
        layout.pos[a] = (x * c - y * sn, x * sn + y * c)


def mhchem(text: str) -> str:
    return text.replace("·", "*").replace("•", "*").strip()


def condition(text: Optional[str]) -> str:
    """Arrow text: a formula goes through mhchem, anything else is text."""
    if not text:
        return ""
    raw = text.strip()
    if "$" in raw:
        return safe_mixed(raw)
    return ", ".join(_condition_part(part.strip()) for part in raw.split(","))


def _condition_part(raw: str) -> str:
    if raw and " " not in raw and raw[0].isupper():
        try:
            sp = parse_species(raw)
            if sp.counts:
                return f"\\ce{{{mhchem(raw)}}}"
        except FormulaError:
            pass
    return safe_mixed(raw)


def build_structures(spec: s.ChemistrySpec) -> Dict[str, Built]:
    if spec._built is not None:
        return spec._built
    built = {}
    scene = spec.scene
    if isinstance(scene, s.MoleculesScene):
        for k, item in enumerate(scene.molecules):
            built[f"m{k}"] = Built(item, spec.config, f"m{k}")
    elif isinstance(scene, s.ReactionScene):
        for i, stage in enumerate(scene.stages):
            for k, item in enumerate(stage):
                built[f"s{i}x{k}"] = Built(item, spec.config, f"s{i}x{k}")
    spec._built = built
    return built


# ---------------------------------------------------------------- scenes
def _molecules(spec: s.ChemistrySpec) -> Tuple[str, Dict[str, Any]]:
    built = build_structures(spec)
    cols = spec.config.columns
    items = list(built.values())
    lines = ["\\begin{tikzpicture}"]
    rows = math.ceil(len(items) / cols)
    lines.append("  \\matrix[column sep=9mm, row sep=7mm, nodes={anchor=center}] {")
    for r in range(rows):
        cells = []
        for c in range(cols):
            k = r * cols + c
            if k >= len(items):
                break
            b = items[k]
            cap = b.caption(spec.config)
            text = b.content() + (f"\\\\[1.5mm]{cap}" if cap else "")
            cells.append(f"    \\node[align=center, inner sep=1pt] ({b.key}) {{{text}}};")
        lines.append(" &\n".join(cells) + " \\\\")
    lines.append("  };")
    lines.append("\\end{tikzpicture}")
    facts: Dict[str, Any] = {"scene": "molecules", "molecules": [b.facts for b in items]}
    return "\n".join(lines), facts


def _equation(spec: s.ChemistrySpec) -> Tuple[str, Dict[str, Any]]:
    text, facts = equation_text(spec)
    body = f"\\begin{{tikzpicture}}\n  \\node[inner sep=1pt] {{{text}}};\n\\end{{tikzpicture}}"
    return body, facts


def equation_text(spec: s.ChemistrySpec, styled: bool = False) -> Tuple[str, Dict[str, Any]]:
    """The equation's text (mhchem) and its facts (``styled``: each species with its own look)."""
    scene = spec.scene
    eq = scene._equation
    coefs = scene._coefficients
    terms = eq.terms
    if coefs:
        for t, c in zip(terms, coefs):
            t.coefficient = Fraction(c)
    parts = []
    for side in (eq.left, eq.right):
        texts = []
        for t in side:
            raw = t.species.text + (f"({t.species.state})" if t.species.state and scene.show_states else "")
            coef = "" if t.coefficient is None or t.coefficient == 1 else _frac(t.coefficient) + " "
            texts.append(coef + mhchem(raw))
        parts.append(" + ".join(texts))
    arrow = eq.arrow
    if eq.above or eq.below:
        arrow += f"[{{{condition(eq.above)}}}]"
        if eq.below:
            arrow += f"[{{{condition(eq.below)}}}]"
    size = "" if scene.size == "normal" else f"\\{scene.size} "
    text = f"{size}\\ce{{{parts[0]} {arrow} {parts[1]}}}"
    if styled:
        text = _styled_equation(eq, scene.show_states, arrow, size) or text
    report = balance_report(eq)
    species = []
    for t in terms:
        entry: Dict[str, Any] = {"species": t.species.text, "charge": t.species.charge}
        if t.species.counts:
            entry["formula"] = t.species.hill
            entry["molar_mass"] = round(t.species.molar_mass, 3)
        if t.species.state:
            entry["state"] = t.species.state
        entry["coefficient"] = _num(t.coef)
        species.append(entry)
    facts: Dict[str, Any] = {"scene": "equation", "species": species, **report}
    if coefs:
        facts["coefficients"] = coefs
    facts["mass"] = {"reactants": round(sum(float(t.coef) * t.species.molar_mass for t in eq.left), 3),
                     "products": round(sum(float(t.coef) * t.species.molar_mass for t in eq.right), 3)}
    return text, facts


def _styled_equation(eq: Any, states: bool, arrow: str, size: str) -> str:
    """The equation written piece by piece when the style says something of a species, a coefficient or the arrow."""
    changed = False

    def piece(text: str, *names: str) -> str:
        nonlocal changed
        new = table_cell(text, "equation", *names)
        changed = changed or new != text
        return new

    sides = []
    for group, side in (("reactants", eq.left), ("products", eq.right)):
        texts = []
        for t in side:
            raw = t.species.text + (f"({t.species.state})" if t.species.state and states else "")
            names = (group, "species", t.species.text)
            coef = "" if t.coefficient is None or t.coefficient == 1 else \
                piece(_amount(t.coefficient), group, t.species.text, "coefficients") + "\\,"
            texts.append(coef + piece(f"\\ce{{{mhchem(raw)}}}", *names))
        sides.append((" " + piece("$+$", "plus") + " ").join(texts))
    middle = piece(f"\\ce{{{arrow}}}", "arrow")
    return f"{size}{sides[0]} {middle} {sides[1]}" if changed else ""


def _amount(x: Fraction) -> str:
    return str(x.numerator) if x.denominator == 1 else f"\\ce{{{_frac(x)}}}"


def _frac(x: Fraction) -> str:
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def _num(x: Fraction) -> Any:
    return int(x) if x.denominator == 1 else float(x)


def _arrow(kind: str, start: str, end: str) -> List[str]:
    w = "line width=0.6pt"
    if kind == "->":
        return [f"  \\draw[{w}, -{{Latex[length=2.4mm, width=1.8mm]}}] {start} -- {end};"]
    if kind == "<-":
        return [f"  \\draw[{w}, {{Latex[length=2.4mm, width=1.8mm]}}-] {start} -- {end};"]
    if kind == "<->":
        return [f"  \\draw[{w}, {{Latex[length=2.4mm, width=1.8mm]}}-{{Latex[length=2.4mm, width=1.8mm]}}] "
                f"{start} -- {end};"]
    if kind == "=>":
        return [f"  \\draw[line width=0.5pt, double, double distance=2.2pt, -{{Implies}}] {start} -- {end};"]
    return [f"  \\draw[{w}, -{{Straight Barb[left, length=2.2mm]}}] ($ {start} + (0,0.07) $) -- ($ {end} + (0,0.07) $);",
            f"  \\draw[{w}, -{{Straight Barb[left, length=2.2mm]}}] ($ {end} + (0,-0.07) $) -- ($ {start} + (0,-0.07) $);"]


def _reaction(spec: s.ChemistrySpec) -> Tuple[str, Dict[str, Any]]:
    scene = spec.scene
    built = build_structures(spec)
    lines = ["\\begin{tikzpicture}"]
    prev: Optional[str] = None
    names: List[Tuple[str, Built]] = []
    k_node = 0

    def place(text: str, name: str, gap: float) -> None:
        nonlocal prev
        at = "(0,0)" if prev is None else f"($({prev}.east)+({_n(gap)},0)$)"
        lines.append(f"  \\node[anchor=west, inner sep=1pt] ({name}) at {at} {{{text}}};")
        prev = name

    for i, stage in enumerate(scene.stages):
        for k, item in enumerate(stage):
            b = built[f"s{i}x{k}"]
            if k > 0:
                k_node += 1
                place("$+$", f"plus{k_node}", 0.25)
            if item.coefficient:
                k_node += 1
                place(f"${item.coefficient}$" if "/" not in item.coefficient else
                      f"$\\frac{{{item.coefficient.split('/')[0]}}}{{{item.coefficient.split('/')[1]}}}$",
                      f"coef{k_node}", 0.25)
                place(b.content(), b.key, 0.08)
            else:
                place(b.content(), b.key, 0.25)
            names.append((b.key, b))
        if i < len(scene.arrows):
            arrow = scene.arrows[i]
            start = f"($({prev}.east)+(0.3,0)$)"
            lines.append(f"  \\coordinate (arw{i}s) at {start};")
            lines.append(f"  \\coordinate (arw{i}e) at ($(arw{i}s)+({_n(arrow.length)},0)$);")
            lines += _arrow(arrow.kind, f"(arw{i}s)", f"(arw{i}e)")
            off = "5pt" if arrow.kind == "<=>" else "2pt"
            if arrow.above:
                lines.append(f"  \\node[above={off}, inner sep=1pt, font=\\small] at ($(arw{i}s)!0.5!(arw{i}e)$) "
                             f"{{{condition(arrow.above)}}};")
            if arrow.below:
                lines.append(f"  \\node[below={off}, inner sep=1pt, font=\\small] at ($(arw{i}s)!0.5!(arw{i}e)$) "
                             f"{{{condition(arrow.below)}}};")
            lines.append(f"  \\coordinate (arw{i}x) at ($(arw{i}e)+(0.05,0)$);")
            prev = f"arw{i}x"
    captions = [(key, b.caption(spec.config)) for key, b in names if b.caption(spec.config)]
    if captions:
        lines.append("  \\coordinate (low) at (current bounding box.south);")
        for key, cap in captions:
            lines.append(f"  \\node[anchor=north, font=\\small, align=center] at ({key}.south |- low) {{{cap}}};")
    lines.append("\\end{tikzpicture}")

    facts: Dict[str, Any] = {"scene": "reaction",
                             "stages": [[built[f"s{i}x{k}"].facts for k in range(len(st))]
                                        for i, st in enumerate(scene.stages)],
                             "arrows": [a.kind for a in scene.arrows]}
    if scene.check_balance:
        facts.update(_reaction_balance(scene, built))
    return "\n".join(lines), facts


def _reaction_balance(scene: s.ReactionScene, built: Dict[str, Built]) -> Dict[str, Any]:
    def side(i: int) -> Optional[List[Term]]:
        terms = []
        for k, item in enumerate(scene.stages[i]):
            b = built[f"s{i}x{k}"]
            if "atoms" in b.facts:
                counts = dict(b.facts["atoms"])
                charge = b.facts["charge"]
            elif item.formula:
                counts, charge = dict(item._species.counts), item._species.charge
            else:
                return None
            from .formula import Species
            coef = Fraction(item.coefficient) if item.coefficient else None
            terms.append(Term(coefficient=coef, species=Species(text="", counts=counts, charge=charge)))
        return terms

    left, right = side(0), side(len(scene.stages) - 1)
    if left is None or right is None:
        return {}
    from .formula import Equation
    report = balance_report(Equation(left=left, right=right, arrow="->"))
    return {"balance": report}


@register
class ChemistryTool(BaseTool):
    name = "chemistry"
    aliases = ("chem", "molecule", "molecules", "chemical_equation", "reaction_scheme")
    domain = "chemistry"
    layout_min_scale = 0.8
    summary = ("Chemistry: molecules drawn from SMILES (skeletal, condensed or developed formulas, laid out by "
               "RockCompass), chemical equations checked and balanced, and reaction schemes with conditions, "
               "with formulas, molar masses and functional groups computed.")
    spec_model = s.ChemistrySpec

    def _build(self, spec: s.ChemistrySpec) -> Tuple[str, Dict[str, Any]]:
        scene = spec.scene
        if isinstance(scene, s.MoleculesScene):
            return _molecules(spec)
        if isinstance(scene, s.EquationScene):
            return _equation(spec)
        return _reaction(spec)

    def to_tikz(self, spec: s.ChemistrySpec) -> str:
        return self._build(spec)[0]

    def to_scene(self, spec: s.ChemistrySpec):
        from .scene import to_scene

        return to_scene(spec)

    def facts(self, spec: s.ChemistrySpec) -> Dict[str, Any]:
        return self._build(spec)[1]
