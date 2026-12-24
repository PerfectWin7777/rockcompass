"""The ``distribution_board`` tool: the single-line diagram of a board, or its front."""

import math
from typing import Any, Dict, List, Optional, Tuple

from ...registry import register
from .._base import BaseTool
from .._chem import exact_digits
from .._installation import PER_RCD, SOURCES, TYPE_A, HouseSketch, label_size, physical, words_of
from .._physics import quantity
from .._turn import turn
from .schema import BoardCircuit, DistributionBoardSpec, Group

INK = "black, line width=0.9pt"


def title_of(sk: HouseSketch, c: BoardCircuit) -> str:
    """The name of a circuit: the user's, or the word for its kind."""
    return sk.t(c.name) if c.name else sk.t((c.kind or "").replace("_", " "))


def wrap(text: str, width: float, font: str, rows: int = 3) -> List[str]:
    """A text on several lines, cut between words."""
    lines: List[str] = []
    for word in words_of(text):
        joint = "" if lines and lines[-1].endswith("-") else " "
        if lines and label_size(lines[-1] + joint + word, font)[0] <= width:
            lines[-1] += joint + word
        else:
            lines.append(word)
    return lines if len(lines) <= rows else lines[:rows - 1] + [" ".join(lines[rows - 1:]).replace("- ", "-")]


class Board:
    """One figure being drawn."""

    def __init__(self, spec: DistributionBoardSpec) -> None:
        self.spec = spec
        self.sk = HouseSketch(spec)
        self.groups = spec.shared()
        self.main_mA = spec.main_sensitivity or (500.0 if spec.standard == "NF" else None)

    def written(self, c: BoardCircuit, number: int) -> Tuple[str, str]:
        """The rating and the section, a question mark for an unknown (``Q3``: its rating, ``S3``: its section)."""
        spec, sk = self.spec, self.sk
        row = spec.resolve(c)
        hidden = {u.replace("_", "").replace("{", "").replace("}", "") for u in spec.unknown}
        asked = "I_n" in spec.unknown or "In" in hidden or f"Q{number}" in hidden or c.rating is None and "rating" in hidden
        rating = "" if spec.qualitative else "?~A" if asked else sk.ampere(row.rating)
        section = "" if spec.qualitative or not spec.show_sections or not row.section else \
            "$?\\,\\mathrm{mm^2}$" if "S" in hidden or f"S{number}" in hidden else sk.section(row.section)
        return rating, section

    # -- the diagram --------------------------------------------------------------------------------
    def single_line(self) -> None:
        spec, sk = self.spec, self.sk
        count = sum(len(g.circuits) for g in self.groups)
        gap = 0.45
        pitch = min(1.9, max(0.92, (spec.width - 0.6 - gap * (len(self.groups) - 1)) / count))
        font = "\\scriptsize"
        # places
        x = 0.0
        columns: List[Tuple[Group, List[float]]] = []
        for g in self.groups:
            xs = [x + pitch * (i + 0.5) for i in range(len(g.circuits))]
            columns.append((g, xs))
            here = pitch * len(g.circuits)
            after = len(self.groups[len(columns)].circuits) * pitch / 2 if len(columns) < len(self.groups) else 0.0
            room = max(0.0, 2.9 - gap - here / 2 - after) if after and not spec.qualitative else 0.0      # for the rating of the device
            x += here + gap + room
        total = x - gap
        ybus, yrcd, yrow, yb, yend = 0.0, -1.35, -1.35, -2.75, -3.35
        centre = total / 2
        # the supply and the main breaker
        top = 0.0
        if spec.main_rating:
            sk.breaker((centre, 1.5), (centre, 0.0), residual=bool(self.main_mA))
            sk.line([(centre, 1.9), (centre, 1.5)], INK)
            sk.strokes((centre, 1.7), 90.0, 2)
            word = "main switch" if spec.standard == "BS" else "main breaker"
            rows = [rf"\textbf{{Q0}} {sk.t(word)}"]
            if not spec.qualitative:
                rows.append(sk.ampere(spec.main_rating) + (f", {sk.n(self.main_mA)}~mA" if self.main_mA else ""))
            for i, row in enumerate(rows):
                sk.put_text((centre + 0.35, 1.05 - i * physical(0.4)), row, "west", "\\small")
            top = 1.9
        else:
            sk.line([(centre, 0.8), (centre, 0.0)], INK)
        del top
        feet = [sum(xs) / len(xs) for _, xs in columns]
        ends = [min(feet + [centre]), max(feet + [centre])]
        if ends[1] - ends[0] > 1e-6:
            sk.line([(ends[0], ybus), (ends[1], ybus)], "black, line width=1.6pt")
        number = 0
        for k, ((g, xs), foot) in enumerate(zip(columns, feet), 1):
            sk.breaker((foot, ybus), (foot, yrcd + 0.1), residual=True, cross=False)
            sk.line([(foot, yrcd + 0.1), (foot, yrow)], INK)
            rows = [rf"\textbf{{F{k}}}" + (f" {sk.t(g.name)}" if g.name else "")]
            if not spec.qualitative:
                hidden = {f"F{k}", "F"} & {str(u).replace("_", "") for u in spec.unknown}
                rows += [f"{'?~A' if hidden else sk.ampere(spec.rcd(g))}, type {g.type}", f"{sk.n(g.sensitivity)}~mA"]
            for i, row in enumerate(rows):
                sk.put_text((foot + 0.3, -0.36 - i * physical(0.33)), row, "west", font)
            if len(xs) > 1:
                sk.line([(xs[0], yrow), (xs[-1], yrow)], "black, line width=1.6pt")
            for c, cx in zip(g.circuits, xs):
                number += 1
                sk.breaker((cx, yrow), (cx, yb))
                sk.line([(cx, yb), (cx, yend)], INK)
                rating, section = self.written(c, number)
                beside = pitch > 1.05
                if spec.show_numbers:
                    sk.put_text((cx + 0.12, -1.62), rf"\textbf{{Q{number}}}", "west", font)
                if rating:
                    sk.put_text((cx + 0.12, -2.14 if beside else -2.5), rating, "west", font)
                sk.strokes((cx, -2.95), 90.0, 3 if c.kind != "spare" else 2)
                y = yend - 0.08
                if section:
                    sk.put_text((cx, y), section, "north", font)
                y -= physical(0.34) if spec.show_sections and not spec.qualitative else 0
                name = title_of(sk, c)
                if name:
                    if label_size(name, font)[0] <= pitch - 0.08 or max(label_size(w, font)[0] for w in words_of(name)) <= pitch - 0.08:
                        for row in wrap(name, pitch - 0.2, font):
                            sk.put_text((cx, y), row, "north", font)
                            y -= physical(0.3)
                    else:                                             # a long word: written upwards
                        w = label_size(name, font)[0]
                        sk.put_text((cx, y - w / 2 - 0.05), name, "center", font, 90.0)
                        y -= w + 0.12
                if c.points and spec.show_points:
                    sk.put_text((cx, y - 0.02), f"$\\times {c.points}$", "north", font)

    # -- the front --------------------------------------------------------------------------------------
    def panel(self) -> None:
        spec, sk = self.spec, self.sk
        font = "\\tiny"
        rows: List[List[Tuple[str, int, Any, int]]] = []
        number = 0
        head: List[Tuple[str, int, Any, int]] = [("main", 2, None, 0)] if spec.main_rating else []
        for k, g in enumerate(self.groups, 1):
            row = list(head) if k == 1 else []
            used = sum(m[1] for m in row)
            row.append(("rcd", 2, g, k))
            used += 2
            for c in g.circuits:
                number += 1
                if used + 1 > spec.modules_per_row:
                    rows.append(row)
                    row, used = [], 0
                row.append(("breaker", 1, c, number))
                used += 1
            rows.append(row)
        w = min(1.35, max(0.9, (spec.width - 0.8) / spec.modules_per_row))
        h, pitch = 1.75, 3.35
        for j, row in enumerate(rows):
            y = -j * pitch
            wide = spec.modules_per_row * w
            sk.raw(rf"\fill[black!12] (0,{y + 0.62:.3f}) rectangle ({wide:.3f},{y + 0.98:.3f});")
            sk.raw(rf"\draw[black!45, thin] (0,{y + 0.62:.3f}) rectangle ({wide:.3f},{y + 0.98:.3f});")
            x = 0.0
            for what, size, item, n in row:
                a, b = x + 0.03, x + size * w - 0.03
                m = (a + b) / 2
                sk.raw(rf"\draw[{INK}, fill=white, rounded corners=1pt] ({a:.3f},{y:.3f}) rectangle ({b:.3f},{y + h:.3f});")
                sk.reserve((a, y), (b, y + h))
                if what == "breaker":
                    rating, section = self.written(item, n)
                    code = spec.resolve(item).curve
                    text = rating.replace("~A", "").strip() if rating else ""
                    sk.put_text((m, y + 1.42), rf"\textbf{{Q{n}}}", "center", font, 0.0, "fill=none")
                    if text:
                        sk.put_text((m, y + 1.13), f"{code}{text}", "center", "\\scriptsize", 0.0, "fill=none")
                    under = [section] if section else []
                    under += wrap(title_of(sk, item), size * w - 0.2, font, 4)
                    if item.points and spec.show_points:
                        under.append(f"$\\times {item.points}$")
                else:
                    code = "Q0" if what == "main" else f"F{n}"
                    sk.put_text((m, y + 1.42), rf"\textbf{{{code}}}", "center", font, 0.0, "fill=none")
                    if not spec.qualitative:
                        amps = spec.main_rating if what == "main" else spec.rcd(item)
                        mA = self.main_mA if what == "main" else item.sensitivity
                        lines = [sk.ampere(amps)] + ([f"{sk.n(mA)}~mA"] if mA else []) + ([f"type {item.type}"] if what == "rcd" else [])
                        for i, text in enumerate(lines):
                            sk.put_text((m, y + 1.16 - 0.24 * i), text, "center", font, 0.0, "fill=none")
                    under = wrap(sk.t("main switch" if spec.standard == "BS" else "main breaker"), size * w - 0.5, font, 3) if what == "main" else \
                        [sk.t(item.name)] if item.name else []
                lever = 0.17
                sk.raw(rf"\draw[black, thin, fill=black!70] ({m - lever / 2:.3f},{y + 0.22:.3f}) rectangle ({m + lever / 2:.3f},{y + 0.52:.3f});")
                for i, text in enumerate(under):
                    sk.put_text((m, y - 0.08 - i * physical(0.25)), text, "north", font)
                x += size * w
        low = -(len(rows) - 1) * pitch - 1.35
        sk.raw(rf"\draw[black, line width=1.1pt, rounded corners=3pt] (-0.25,{low:.3f}) rectangle ({spec.modules_per_row * w + 0.25:.3f},{h + 0.3:.3f});")
        sk.reserve((-0.25, low), (spec.modules_per_row * w + 0.25, h + 0.3))

    def draw(self) -> HouseSketch:
        spec, sk = self.spec, self.sk
        self.panel() if spec.view == "panel" else self.single_line()
        if spec.direction == "up":
            turn(sk, "up")
        powers = [(c, i) for i, c in enumerate((c for g in self.groups for c in g.circuits), 1) if c.power]
        if powers and not spec.qualitative:
            sk.data(f"$U = {sk.q(spec.voltage, 'V')}$", *[f"$P_{{{i}}} = {quantity(c.power, 'W', exact_digits(c.power, spec.digits), spec.comma)}$" for c, i in powers])
            for c, i in powers:
                sk.result(f"I_{{{i}}}", c.power / spec.voltage, "A")
        return sk


def facts(spec: DistributionBoardSpec) -> Dict[str, Any]:
    board = Board(spec)
    rows: List[Dict[str, Any]] = []
    remarks: List[str] = []
    source = SOURCES[spec.standard]
    n = 0
    for k, g in enumerate(board.groups, 1):
        if len(g.circuits) > PER_RCD and spec.standard == "NF":
            remarks.append(f"F{k}: {len(g.circuits)} breakers after one residual current device; {PER_RCD} at most in NF C 15-100")
        if spec.standard == "NF" and spec.rcd(g) < spec.needed(g) - 1e-9:
            remarks.append(f"F{k}: {spec.rcd(g):g} A is too low; {spec.needed(g):g} A at least, from the main breaker or the breakers after it"
                           + (": share the circuits between more devices" if not g.rating else ""))
        if g.sensitivity > 30 and spec.standard != "none":
            remarks.append(f"F{k}: {g.sensitivity:g} mA; 30 mA is the sensitivity that protects people")
        for c in g.circuits:
            n += 1
            r = spec.resolve(c)
            row: Dict[str, Any] = {"breaker": f"Q{n}", "after": f"F{k}", "circuit": c.name or (c.kind or "").replace("_", " "), "rating_A": r.rating or None,
                                   "section_mm2": r.section or None}
            table = spec.table.get(c.kind or "")
            if c.points:
                row["points"] = c.points
            if table:
                if table.points and c.points and c.points > table.points:
                    remarks.append(f"Q{n}: {c.points} points; {table.points} at most on this circuit ({source})")
                if c.rating and c.rating > table.rating:
                    remarks.append(f"Q{n}: {c.rating:g} A; {table.rating:g} A at most for this circuit ({source})")
                if c.section and c.section < table.section:
                    remarks.append(f"Q{n}: {c.section:g} mm2; {table.section:g} mm2 at least for this circuit ({source})")
            if spec.standard == "NF" and c.kind in TYPE_A and g.type == "AC":
                remarks.append(f"Q{n}: cooking and washing circuits go after a type A device in France, not a type AC")
            if c.power:
                current = c.power / spec.voltage
                row["power_W"], row["current_A"] = c.power, round(current, 3)
                if r.rating and current > r.rating:
                    remarks.append(f"Q{n}: {current:.3g} A is above the rating of the breaker, {r.rating:g} A")
            rows.append({a: b for a, b in row.items() if b is not None})
    out: Dict[str, Any] = {"standard": source, "main_A": spec.main_rating, "circuits": rows,
                           "residual_current_devices": [{"ref": f"F{k}", "rating_A": spec.rcd(g), "needed_A": round(spec.needed(g), 1), "type": g.type, "sensitivity_mA": g.sensitivity,
                                                         "breakers": len(g.circuits)} for k, g in enumerate(board.groups, 1)]}
    used = sum(c.power or 0 for g in board.groups for c in g.circuits)
    if used:
        out["total_power_W"] = used
        out["total_current_A"] = round(used / spec.voltage, 3)
    if spec.view == "panel":
        out["modules"] = (2 if spec.main_rating else 0) + 2 * len(board.groups) + n
    if remarks:
        out["remarks"] = remarks
    out["note"] = "teaching diagram: not a document of conformity"
    return out


@register
class DistributionBoardTool(BaseTool):
    name = "distribution_board"
    reads_tikz = True
    aliases = ("consumer_unit", "electrical_panel", "breaker_panel", "fuse_box", "tableau_electrique", "schema_unifilaire", "one_line_diagram")
    domain = "engineering"
    layout_strategy = "width"
    layout_clear_labels = True
    layout_width_field = "width"
    summary = ("Distribution board of a dwelling: main breaker, residual current devices, breakers, cable sections and circuits, as a single-line diagram "
               "or seen from the front. Ratings and sections come from the usual circuits of the standard chosen, or from the user.")
    spec_model = DistributionBoardSpec

    def to_tikz(self, spec: DistributionBoardSpec) -> str:
        return Board(spec).draw().done()

    def facts(self, spec: DistributionBoardSpec) -> Dict[str, Any]:
        return facts(spec)


__all__ = ["Board", "DistributionBoardTool", "Optional", "math"]
