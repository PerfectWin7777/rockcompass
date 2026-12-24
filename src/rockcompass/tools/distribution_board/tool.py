"""The ``distribution_board`` tool: the single-line diagram of a board, or its front."""

import math
from typing import Any, Dict, List, Optional, Tuple

from ...registry import register
from ...style import Ready, current, ink, label_font, part, record, restored, text_names, write_label
from .._base import BaseTool
from .._chem import exact_digits
from .._installation import PER_RCD, SOURCES, TYPE_A, HouseSketch, label_size, physical, words_of
from .._physics import Point, quantity
from .._turn import facing, turn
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

    def gone(self, *names: str) -> bool:
        """Whether the style hides this device."""
        with part("devices", *names):
            return current().get("show") is False

    def text(self, p: Point, text: str, anchor: str, font: str, name: str, options: str = "") -> None:
        """A text of a circuit: the name that the style gives to the circuit does not replace it."""
        with restored(()), part("labels", name, *text_names(text)):
            own = write_label(text, {k: v for k, v in current(kind="text").items() if k in ("show", "label", "write")})
        with part("labels", name):
            record(text)
            if own and current(kind="text").get("label") is not False:
                self.sk.put_text(p, Ready(own), anchor, font, 0.0, options)

    def bold(self, ref: str) -> Tuple[str, Tuple[str, ...]]:
        return rf"\textbf{{{ref}}}", ("labels", "device_references", ref)

    def main_texts(self) -> List[Tuple[str, Tuple[str, ...]]]:
        """The rating and the sensitivity of the main breaker."""
        return [(self.sk.ampere(self.spec.main_rating or 0), ("ratings", "main_rating")),
                (f"{self.sk.n(self.main_mA)}~mA" if self.main_mA else "", ("sensitivities", "main_sensitivity"))]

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
        if spec.main_rating and not self.gone("main_breaker", "Q0"):
            with part("devices", "main_breaker", "Q0"):
                sk.breaker((centre, 1.5), (centre, 0.0), residual=bool(self.main_mA))
            with part("conductors", "supply"):
                sk.line([(centre, 1.9), (centre, 1.5)], INK)
            sk.strokes((centre, 1.7), 90.0, 2)
            word = "main switch" if spec.standard == "BS" else "main breaker"
            rows = [(sk.pieces(self.bold("Q0"), (sk.t(word), ("labels", "main_name"))), ("device_references", "main_name", "Q0"))]
            if not spec.qualitative:
                rows.append((sk.pieces(*self.main_texts(), joint=", "), ("ratings", "main_rating")))
            for i, (row, names) in enumerate([q for q in rows if q[0]]):
                with part("devices", "main_breaker", "Q0", "labels", *names):
                    sk.put_text((centre + 0.35, 1.05 - i * physical(0.4)), row, "west", "\\small")
            top = 1.9
        else:
            with part("conductors", "supply"):
                sk.line([(centre, 0.8), (centre, 0.0)], INK)
        del top
        feet = [sum(xs) / len(xs) for _, xs in columns]
        ends = [min(feet + [centre]), max(feet + [centre])]
        if ends[1] - ends[0] > 1e-6:
            with part("conductors", "busbar"):
                sk.line([(ends[0], ybus), (ends[1], ybus)], "black, line width=1.6pt")
        number = 0
        for k, ((g, xs), foot) in enumerate(zip(columns, feet), 1):
            with part("devices", "rcd", f"F{k}"):
                sk.breaker((foot, ybus), (foot, yrcd + 0.1), residual=True, cross=False)
                sk.line([(foot, yrcd + 0.1), (foot, yrow)], INK)
            rows = [(sk.pieces(self.bold(f"F{k}"), (sk.t(g.name) if g.name else "", ("labels", "rcd_names"))), ("device_references", f"F{k}"))]
            if not spec.qualitative:
                hidden = {f"F{k}", "F"} & {str(u).replace("_", "") for u in spec.unknown}
                rows += [(sk.pieces(("?~A" if hidden else sk.ampere(spec.rcd(g)), ("ratings", "rcd_rating")), (f"type {g.type}", ("rcd_types",)), joint=", "),
                          ("ratings", "rcd_rating")), (sk.pieces((f"{sk.n(g.sensitivity)}~mA", ("sensitivities",))), ("sensitivities",))]
            if self.gone("rcd", f"F{k}"):
                rows = []
            for i, (row, names) in enumerate([q for q in rows if q[0]]):
                with part("devices", "rcd", f"F{k}", "labels", *names):
                    sk.put_text((foot + 0.3, -0.36 - i * physical(0.33)), row, "west", font)
            if len(xs) > 1:
                with part("conductors", "busbar"):
                    sk.line([(xs[0], yrow), (xs[-1], yrow)], "black, line width=1.6pt")
            for c, cx in zip(g.circuits, xs):
                number += 1
                with part("circuits", c.kind or "", f"circuit_{number}"):
                    self.circuit(c, number, cx, pitch)

    def circuit(self, c: BoardCircuit, number: int, cx: float, pitch: float) -> None:
        """A breaker of the diagram and what it feeds."""
        spec, sk = self.spec, self.sk
        font, yrow, yb, yend = "\\scriptsize", -1.35, -2.75, -3.35
        within = ("circuits", c.kind or "", f"circuit_{number}")
        with part("devices", "breakers", f"Q{number}"):
            sk.breaker((cx, yrow), (cx, yb))
        with part("conductors", "circuit_wires"):
            sk.line([(cx, yb), (cx, yend)], INK)
        rating, section = self.written(c, number)
        if spec.show_numbers:
            sk.reference((cx + 0.12, -1.62), f"Q{number}", "west", ("breakers",), within=within, font=font)
        if rating:
            self.text((cx + 0.12, -2.14 if pitch > 1.05 else -2.5), rating, "west", font, "ratings")
        sk.strokes((cx, -2.95), 90.0, 3 if c.kind != "spare" else 2)
        y = yend - 0.08
        if section:
            self.text((cx, y), section, "north", font, "sections")
        with part("labels", "sections"):
            kept = current(kind="text").get("label") is not False and current(kind="text").get("show") is not False
        y -= physical(0.34) if spec.show_sections and not spec.qualitative and kept else 0
        with part("labels", "circuit_names"):
            look = current(kind="text")
            name, shown = title_of(sk, c), label_font(font, look)
            written = write_label(name, {k: v for k, v in look.items() if k in ("show", "label", "write")})
            if name and not written:
                sk.put_text((cx, y), name, "north", font)              # noted, not written
            name = written
            if name:
                level = look.get("label_angle", 0.0) == 0 and (
                    label_size(name, shown)[0] <= pitch - 0.08 or max(label_size(w, shown)[0] for w in words_of(name)) <= pitch - 0.08)
                if level:
                    for row in wrap(name, pitch - 0.2, shown):
                        sk.put_text((cx, y), Ready(row) if isinstance(name, Ready) else row, "north", font)
                        y -= physical(0.3) * max(1.0, label_size("$X$", shown)[1] / label_size("$X$", font)[1])
                else:                                             # a long word: written upwards
                    w = label_size(name, shown)[0]
                    sk.put_text((cx, y - w / 2 - 0.05), name, "center", font, 90.0)
                    y -= w + 0.12
        if c.points and spec.show_points:
            self.text((cx, y - 0.02), f"$\\times {c.points}$", "north", font, "point_counts")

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
            with part("panel", "rails"):
                sk.raw(rf"\fill[black!12] (0,{y + 0.62:.3f}) rectangle ({wide:.3f},{y + 0.98:.3f});")
                sk.raw(rf"\draw[black!45, thin] (0,{y + 0.62:.3f}) rectangle ({wide:.3f},{y + 0.98:.3f});")
            x = 0.0
            for what, size, item, n in row:
                names = ("devices", "main_breaker", "Q0") if what == "main" else ("devices", "rcd", f"F{n}") if what == "rcd" else \
                    ("circuits", item.kind or "", f"circuit_{n}", "devices", "breakers", f"Q{n}")
                with part(*names):
                    self.module(what, item, n, x, y, size * w, h)
                x += size * w
        low = -(len(rows) - 1) * pitch - 1.35
        with part("panel", "enclosure"):
            sk.raw(rf"\draw[black, line width=1.1pt, rounded corners=3pt] (-0.25,{low:.3f}) rectangle ({spec.modules_per_row * w + 0.25:.3f},{h + 0.3:.3f});")
        sk.reserve((-0.25, low), (spec.modules_per_row * w + 0.25, h + 0.3))

    def module(self, what: str, item: Any, n: int, x: float, y: float, wide: float, h: float) -> None:
        """A device on its rail, seen from the front."""
        spec, sk = self.spec, self.sk
        font = "\\tiny"
        a, b = x + 0.03, x + wide - 0.03
        m = (a + b) / 2
        with part("modules"):
            sk.raw(rf"\draw[{INK}, fill=white, rounded corners=1pt] ({a:.3f},{y:.3f}) rectangle ({b:.3f},{y + h:.3f});")
        sk.reserve((a, y), (b, y + h))
        kind = {"main": "main_breaker", "rcd": "rcd", "breaker": "breakers"}[what]
        ref = "Q0" if what == "main" else f"F{n}" if what == "rcd" else f"Q{n}"
        within = ("circuits", item.kind or "", f"circuit_{n}") if what == "breaker" else ()
        sk.reference((m, y + 1.42), ref, "center", (kind,), within=within, font=font, options="fill=none")
        under: List[Tuple[str, str]] = []
        if what == "breaker":
            rating, section = self.written(item, n)
            text = rating.replace("~A", "").strip() if rating else ""
            if text:
                with restored(()), part(*within):
                    self.text((m, y + 1.13), f"{spec.resolve(item).curve}{text}", "center", "\\scriptsize", "ratings", "fill=none")
            under = [(section, "sections")] if section else []
            under += self.rows(title_of(sk, item), "circuit_names", wide - 0.2, 4, within)
            if item.points and spec.show_points:
                under.append((f"$\\times {item.points}$", "point_counts"))
        else:
            if not spec.qualitative:
                mA = self.main_mA if what == "main" else item.sensitivity
                lines = [(sk.ampere(spec.main_rating if what == "main" else spec.rcd(item)), "ratings")] + ([(f"{sk.n(mA)}~mA", "sensitivities")] if mA else []) \
                    + ([(f"type {item.type}", "rcd_types")] if what == "rcd" else [])
                for i, (text, name) in enumerate(lines):
                    with restored(()), part("devices", kind, ref, "labels", name):
                        sk.put_text((m, y + 1.16 - 0.24 * i), text, "center", font, 0.0, "fill=none")
            if what == "main":
                under = self.rows(sk.t("main switch" if spec.standard == "BS" else "main breaker"), "main_name", wide - 0.5, 3)
            elif item.name:
                under = [(sk.t(item.name), "rcd_names")]
        lever = 0.17
        with part("levers"), ink("levers"):
            sk.raw(rf"\draw[black, thin, fill=black!70] ({m - lever / 2:.3f},{y + 0.22:.3f}) rectangle ({m + lever / 2:.3f},{y + 0.52:.3f});")
        i = 0
        for text, name in under:
            with restored(()), part(*(within or ("devices", kind))):
                if name in ("circuit_names", "main_name"):
                    with part("labels", name):
                        sk.put_text((m, y - 0.08 - i * physical(0.25)), text, "north", font)
                else:
                    self.text((m, y - 0.08 - i * physical(0.25)), text, "north", font, name)
            with restored(()), part(*(within or ("devices", kind)), "labels", name):
                i += current(kind="text").get("show") is not False and current(kind="text").get("label") is not False

    def rows(self, text: str, name: str, width: float, count: int, within: Tuple[str, ...] = ()) -> List[Tuple[str, str]]:
        """A name written under a device, on several lines."""
        with restored(()), part(*within, "labels", name):
            look = current(kind="text")
            written = write_label(text, {k: v for k, v in look.items() if k in ("show", "label", "write")})
            if text and not written:
                return [(text, name)]
            return [(Ready(q) if isinstance(written, Ready) else q, name) for q in wrap(written, width, label_font("\\tiny", look), count)]

    def draw(self) -> HouseSketch:
        spec, sk = self.spec, self.sk
        with facing("up" if spec.direction == "up" else ""):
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
