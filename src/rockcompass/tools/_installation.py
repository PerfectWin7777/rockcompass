"""What the household electrical tools share: circuits of the standards, plan symbols, colours of the conductors.

The figures are teaching diagrams. The values below are those the sources
print for the usual circuits of a dwelling; a real installation follows the
whole text of the standard in force where it is built, and is checked by a
qualified person.
"""

import math
import re
from typing import Any, Dict, List, Literal, NamedTuple, Optional, Sequence, Tuple

from pydantic import Field, model_validator

from ..drafting.drawing import Box
from ..drafting.scales import physical
from ..style import Ready, current, label_font, part, record, restored, write_label
from ._chem import aliases
from ._physics import PhysicsSpec, Point, Sketch, factor, label_size
from ._units import Measured

Standard = Literal["NF", "BS", "none"]


class Circuit(NamedTuple):
    """A usual circuit: the rating of its breaker (A), the section of its copper (mm2) and its limit."""

    rating: float
    section: float
    points: Optional[int] = None               # sockets or light points at most
    area: Optional[float] = None               # floor area served, m2 at most
    curve: str = "C"


#: NF C 15-100, article 10.1.4.7.2, table 10-1F (as printed by Nexans, 'Tableau section et calibres'); light points: Legrand.
NF: Dict[str, Circuit] = {
    "lighting": Circuit(16, 1.5, 8), "sockets_16": Circuit(16, 1.5, 8), "sockets": Circuit(20, 2.5, 12), "kitchen_sockets": Circuit(20, 2.5, 6),
    "switched_sockets": Circuit(16, 1.5), "cooker": Circuit(32, 6), "oven": Circuit(20, 2.5), "washing_machine": Circuit(20, 2.5),
    "dishwasher": Circuit(20, 2.5), "dryer": Circuit(20, 2.5), "freezer": Circuit(20, 2.5), "water_heater": Circuit(20, 2.5),
    "shutters": Circuit(16, 1.5), "ventilation": Circuit(2, 1.5), "heating": Circuit(20, 2.5), "air_conditioning": Circuit(20, 2.5),
    "ev_socket": Circuit(20, 2.5), "ev_charger": Circuit(40, 10), "control": Circuit(2, 1.5),
}
#: BS 7671, usual circuits of a dwelling (Appendix 15 for the socket circuits; the others as listed by Sparky Facts, 'Typical circuits').
BS: Dict[str, Circuit] = {
    "lighting": Circuit(6, 1.5, None, None, "B"), "ring": Circuit(32, 2.5, None, 100, "B"), "sockets": Circuit(20, 2.5, None, 50, "B"),
    "sockets_32": Circuit(32, 4, None, 75, "B"), "kitchen_sockets": Circuit(32, 4, None, 75, "B"), "cooker": Circuit(32, 6, None, None, "B"),
    "shower": Circuit(40, 10, None, None, "B"), "water_heater": Circuit(16, 2.5, None, None, "B"), "oven": Circuit(16, 2.5, None, None, "B"),
    "washing_machine": Circuit(20, 2.5, None, None, "B"), "dishwasher": Circuit(20, 2.5, None, None, "B"), "dryer": Circuit(20, 2.5, None, None, "B"),
}
TABLES: Dict[str, Dict[str, Circuit]] = {"NF": NF, "BS": BS, "none": {}}
SOURCES = {"NF": "NF C 15-100, table 10-1F", "BS": "BS 7671, usual domestic circuits", "none": "no standard: values given by the user"}
#: At most eight breakers after one residual current device (NF C 15-100, as stated by Legrand).
PER_RCD = 8
#: Circuits counted in full for the rating of a residual current device; the others count for half (NF C 15-100, as printed by Legrand
#: and by the French ministry of education, 'Choix des DDR').
IN_FULL = ("heating", "water_heater", "ev_socket", "ev_charger")
#: Usual ratings of a residual current device, in A.
RCD_RATINGS = (40.0, 63.0, 80.0, 100.0, 125.0)
#: Circuits put after a type A device in France: cooking and washing (Hager, NF C 15-100 edition 2024).
TYPE_A = ("cooker", "washing_machine", "ev_socket", "ev_charger")

KINDS = {
    "lights": "lighting", "light": "lighting", "eclairage": "lighting", "éclairage": "lighting", "socket": "sockets", "prises": "sockets",
    "prise": "sockets", "outlets": "sockets", "power_outlets": "sockets", "hob": "cooker", "plaque": "cooker", "plaques": "cooker", "cooktop": "cooker",
    "stove": "cooker", "cuisiniere": "cooker", "cuisinière": "cooker", "four": "oven", "lave_linge": "washing_machine", "washer": "washing_machine",
    "lave_vaisselle": "dishwasher", "seche_linge": "dryer", "sèche_linge": "dryer", "tumble_dryer": "dryer", "congelateur": "freezer",
    "congélateur": "freezer", "fridge": "freezer", "chauffe_eau": "water_heater", "boiler": "water_heater", "immersion_heater": "water_heater",
    "volets": "shutters", "volets_roulants": "shutters", "vmc": "ventilation", "chauffage": "heating", "heater": "heating", "ring_final": "ring",
    "ring_main": "ring", "douche": "shower", "climatisation": "air_conditioning", "clim": "air_conditioning", "ac": "air_conditioning",
    "air_conditioner": "air_conditioning", "prises_cuisine": "kitchen_sockets", "prise_commandee": "switched_sockets", "irve": "ev_charger",
}
WORDS = {
    "lighting": "éclairage", "sockets": "prises", "kitchen sockets": "prises cuisine", "switched sockets": "prises commandées", "cooker": "plaque de cuisson",
    "oven": "four", "washing machine": "lave-linge", "dishwasher": "lave-vaisselle", "dryer": "sèche-linge", "freezer": "congélateur",
    "water heater": "chauffe-eau", "shutters": "volets roulants", "ventilation": "VMC", "heating": "chauffage", "air conditioning": "climatisation",
    "ev socket": "prise véhicule", "ev charger": "borne de recharge", "control": "commande", "ring": "prises (boucle)", "shower": "douche",
    "spare": "réserve", "main breaker": "disjoncteur de branchement", "main switch": "interrupteur général",
    "junction box": "boîte de dérivation", "impulse relay": "télérupteur", "timer": "minuterie", "phase": "phase", "neutral": "neutre",
    "earth": "terre", "switched live": "retour lampe", "traveller": "navette", "control wire": "commande", "points": "points",
    "living room": "séjour", "bedroom": "chambre", "kitchen": "cuisine", "bathroom": "salle de bains", "hall": "entrée", "legend": "légende",
    "board": "tableau", "switch": "interrupteur", "two-way switch": "va-et-vient", "double switch": "interrupteur double",
    "intermediate switch": "permutateur", "push button": "bouton-poussoir", "dimmer": "variateur", "light point": "point lumineux", "wall light":
    "applique", "socket": "prise 2P+T", "double socket": "double prise 2P+T", "distribution board": "tableau de répartition", "data socket":
    "prise RJ45", "television socket": "prise TV", "smoke detector": "détecteur de fumée", "bell": "sonnerie", "light on": "allumée",
    "light off": "éteinte",
}


def kind_of(value: Any) -> Any:
    """One spelling for a kind of circuit."""
    if not isinstance(value, str):
        return value
    key = value.strip().lower().replace("-", "_").replace(" ", "_").replace("'", "_")
    return KINDS.get(key, key)


#: Colours of the conductors: any but blue and green-and-yellow for a live wire (France), brown (United Kingdom); blue is the neutral.
COLOURS = {
    "NF": {"L": "red!80!black", "N": "blue!75!black", "PE": "green!55!black", "R": "violet!85!black", "T": "orange!90!black", "C": "brown!75!black"},
    "BS": {"L": "brown!80!black", "N": "blue!75!black", "PE": "green!55!black", "R": "brown!80!black", "T": "gray!85!black", "C": "gray!85!black"},
}
COLOURS["none"] = COLOURS["NF"]
_MONO = {"L": "", "N": "dashed", "PE": "dash dot", "R": "", "T": "", "C": "densely dotted"}


#: A part of a text in a colour of its own: the colour takes no room.
_COLOURED = re.compile(r"\\textcolor\{[^{}]*\}\{((?:[^{}]|\{[^{}]*\})*)\}")
_NETS = {"L": ("live",), "N": ("neutral",), "PE": ("earth",), "C": ("control_wires",)}


def net_names(net: str) -> Tuple[str, ...]:
    """The names of a conductor for the style: ``T1`` is one of the travellers, ``R1`` a switched live."""
    role, number = net.rstrip("0123456789"), net[len(net.rstrip("0123456789")):]
    many = {"T": "traveller", "R": "switched_live"}.get(role)
    return (many + "s", f"{many}_{number}") if many else _NETS.get(role, (net,))


def words_of(text: str) -> List[str]:
    """The words of a LaTeX text, cut at its spaces and after its hyphens; a formula or a group stays whole.

    Arabic text is a group: ``\\foreignlanguage{arabic}{...}``.
    """
    found, word, depth, math, k = [], "", 0, False, 0
    while k < len(text):
        c = text[k]
        if c == "\\" and k + 1 < len(text):
            word += text[k:k + 2]
            k += 2
            continue
        depth += (c == "{") - (c == "}")
        math ^= c == "$"
        if depth <= 0 and not math and c == " ":
            found.append(word)
            word = ""
        else:
            word += c
            if depth <= 0 and not math and c == "-":
                found.append(word)
                word = ""
        k += 1
    return [w for w in [*found, word] if w]


class HouseSpec(PhysicsSpec):
    """Fields shared by the household tools."""

    standard: Standard = Field("NF", description="Where the ratings, sections and limits come from: 'NF' (France, NF C 15-100), 'BS' "
                                                 "(United Kingdom, BS 7671) or 'none' (only the values given).")

    @model_validator(mode="before")
    @classmethod
    def _asked_names(cls, data: Any) -> Any:
        """The names people give the unknowns: ``In``, ``rating``, ``section``."""
        found = data.get("unknown") if isinstance(data, dict) else None
        if isinstance(found, (str, list)):
            names = {"In": "I_n", "rating": "I_n", "ratings": "I_n", "calibre": "I_n", "calibres": "I_n", "section": "S", "sections": "S"}
            data = {**data, "unknown": [names.get(u, u) if isinstance(u, str) else u for u in ([found] if isinstance(found, str) else found)]}
        return data

    @property
    def table(self) -> Dict[str, Circuit]:
        return TABLES[self.standard]


class HouseSketch(Sketch):
    """A sketch with the symbols of a dwelling's installation."""

    def __init__(self, spec: HouseSpec, words: Optional[Dict[str, str]] = None) -> None:
        super().__init__(spec, {**WORDS, **(words or {})})

    def wire_style(self, net: str, live: bool = False) -> str:
        """The colour of a conductor, or its dashes in black and white."""
        role = net.rstrip("0123456789")
        width = "line width=1.5pt" if live else "line width=0.9pt"
        with restored(()), part("conductors", *net_names(net), "energised" if live else ""):
            asked = current(kind="lines").get("color")
        if asked:
            return f"{asked}, {width}"
        if self.mono:
            dash = _MONO.get(role, "")
            return "black, " + width + (f", {dash}" if dash else "")
        return f"{COLOURS[self.spec.standard].get(role, 'black')}, {width}"

    def wire(self, points: Sequence[Point], net: str, live: bool = False, register: bool = True) -> None:
        """A conductor, whatever the device it goes to; a second colour is drawn in dashes over the first."""
        with restored(()), part("conductors", *net_names(net), "energised" if live else ""):
            style, look = self.wire_style(net, live), current(kind="lines")
            self.line(points, style, register=register)
            if look.get("second_color") and look.get("show") is not False:
                self.commands.plain(rf"\draw[{look['second_color']}, line width={look.get('width', 1.5 if live else 0.9):g}pt, dashed] "
                                    + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in points) + ";")

    def reference(self, p: Point, ref: str, anchor: str, shown: Sequence[str] = (), candidates: bool = False,
                  around: Optional[Tuple[float, float, float, float]] = None, within: Sequence[str] = (), font: str = "\\small",
                  options: str = "") -> bool:
        """The reference of a device, in bold; nothing for a device that the style hides (``shown``: its other names).

        ``around``: the box of the device, for a style that sends the reference to another side; ``within``: the groups
        that hold the device. Returns whether it is written.
        """
        with restored(()), part(*within, "devices", *shown, ref):
            if current().get("show") is False:
                return False
        with restored(()), part(*within, "devices", "labels", "device_references", ref):
            look = current(kind="text")
            side = look.get("label_position")
            if side and around:
                x0, y0, x1, y1 = around
                gap = physical(0.08)
                p = (x0 - gap if "left" in side else x1 + gap if "right" in side else (x0 + x1) / 2,
                     y1 + gap if "above" in side else y0 - gap if "below" in side else (y0 + y1) / 2)
            with restored(()), part("devices", "labels", "device_references", ref):
                look = {**{k: v for k, v in look.items() if k != "label"}, **{k: v for k, v in current(kind="text").items() if k == "label"}}
            text: str = rf"\textbf{{{ref}}}"
            if isinstance(look.get("label"), str) and look.get("label_bold") is not False:
                new = write_label(ref, {"label": look["label"]})
                record(ref)
                text = Ready(rf"\textbf{{{new}}}" if new and not new.startswith("$") else new)
            before = len(self.texts)
            if within and not isinstance(text, Ready):               # the name given to a circuit is not that of its breaker
                record(text)
                text = Ready("" if look.get("label") is False else text)
            if candidates and not side:
                self.place_text([(p, anchor)], text, font)
            else:
                self.put_text(p, text, anchor, font, 0.0, options)
            return len(self.texts) > before

    def pieces(self, *found: Tuple[str, Sequence[str]], joint: str = " ") -> str:
        """Several texts written on one line, each as the style asks for the element it names."""
        out = []
        for text, names in found:
            if not text:
                continue
            with part(*names):
                look = current(kind="text")
                record(text)
                new = write_label(text, {k: v for k, v in look.items() if k in ("show", "label", "write")})
                bold = text.startswith(r"\textbf{") and isinstance(look.get("label"), str) and look.get("label_bold") is not False
                text = rf"\textbf{{{new}}}" if bold and new and not new.startswith("$") else new
            color = look.get("label_color") or look.get("color")
            if text:
                out.append(rf"\textcolor{{{color}}}{{{text}}}" if color else str(text))
        return Ready(joint.join(out))

    def _box(self, p: Point, label: str, anchor: str, font: str, rotate: float) -> Box:
        return super()._box(p, _COLOURED.sub(r"\1", label), anchor, font, rotate)

    def symbol_text(self, p: Point, text: str, anchor: str = "center", font: str = "\\tiny", options: str = "") -> None:
        """A text that belongs to a symbol or a key: it takes the colour and the size of the element, not its name nor its place."""
        look = {k: v for k, v in current(kind="text").items() if k not in ("label", "write", "label_position", "label_shift", "label_angle")}
        if look.get("show") is False:
            return
        before, self._look = self._look, look
        try:
            self.put_text(p, Ready(text), anchor, label_font(font, look), 0.0, options)
        finally:
            self._look = before

    def ampere(self, x: float) -> str:
        return f"{self.n(x)}~A"

    def section(self, x: float) -> str:
        return f"${self.n(x)}\\,\\mathrm{{mm^2}}$"

    # -- plan symbols (IEC 60617): ``a`` is the way out of the wall, in degrees -----------------------
    def _arm(self, p: Point, a: float, ticks: int, r: float, size: float, way: int = 1) -> None:
        """The slanted stroke of a switch and its poles."""
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        n = (way * u[1], -way * u[0])
        q = (p[0] + size * u[0], p[1] + size * u[1])
        self.line([(p[0] + r * u[0], p[1] + r * u[1]), q], "black, line width=0.9pt")
        for k in range(ticks):
            b = (q[0] - 0.09 * k * u[0], q[1] - 0.09 * k * u[1])
            self.line([b, (b[0] + 0.13 * n[0], b[1] + 0.13 * n[1])], "black, line width=0.9pt")

    def plan_symbol(self, kind: str, p: Point, a: float = 90.0, scale: float = 1.0) -> float:
        """A symbol of an installation plan; returns the distance its label must keep."""
        scale *= factor()
        r = 0.12 * scale
        s = 0.42 * scale
        ink = "black, line width=0.9pt"

        def circle(radius: float, fill: str = "white") -> None:
            self.reserve((p[0] - radius, p[1] - radius), (p[0] + radius, p[1] + radius))
            self.raw(rf"\draw[{ink}, fill={fill}] ({p[0]:.3f},{p[1]:.3f}) circle ({radius:.3f});")

        def cross(radius: float) -> None:
            d = radius * 0.7071
            for e in (1, -1):
                self.line([(p[0] - d, p[1] - e * d), (p[0] + d, p[1] + e * d)], ink, register=False)

        def letters(text: str, w: float = 0.42, h: float = 0.3) -> None:
            w, h = w * scale, h * scale
            self.reserve((p[0] - w / 2, p[1] - h / 2), (p[0] + w / 2, p[1] + h / 2))
            self.raw(rf"\draw[{ink}, fill=white] ({p[0] - w / 2:.3f},{p[1] - h / 2:.3f}) rectangle ({p[0] + w / 2:.3f},{p[1] + h / 2:.3f});")
            self.symbol_text(p, text, options="fill=none")

        if kind in ("switch", "two_pole_switch", "dimmer"):
            self._arm(p, a - 30, 2 if kind == "two_pole_switch" else 1, r, s)
            circle(r)
            if kind == "dimmer":
                b = math.radians(a - 30)
                c = (p[0] + 0.3 * scale * math.cos(b), p[1] + 0.3 * scale * math.sin(b))
                self.line([(c[0] - 0.13, c[1] - 0.05), (c[0] + 0.13, c[1] + 0.05)], "black, line width=0.7pt", register=False)
        elif kind == "double_switch":
            self._arm(p, a - 35, 1, r, s)
            self._arm(p, a + 35, 1, r, s, -1)
            circle(r)
        elif kind == "two_way_switch":
            self._arm(p, a - 30, 1, r, s)
            self._arm(p, a + 150, 1, r, s)
            circle(r)
        elif kind == "intermediate_switch":
            for b in (a - 30, a + 150):
                self._arm(p, b, 1, r, s)
            for b in (a + 30, a - 150):
                self._arm(p, b, 1, r, s, -1)
            circle(r)
        elif kind == "push_button":
            circle(r * 1.15)
            circle(r * 0.55)
        elif kind in ("light", "wall_light"):
            if kind == "wall_light":                                  # a lead from the wall
                b = math.radians(a)
                self.line([(p[0] - 0.32 * scale * math.cos(b), p[1] - 0.32 * scale * math.sin(b)), p], ink, register=False)
            circle(0.19 * scale)
            self.texts.append(Box(p[0] - 0.19 * scale, p[1] - 0.19 * scale, p[0] + 0.19 * scale, p[1] + 0.19 * scale))      # no text over it
            cross(0.19 * scale)
            return 0.26 * scale
        elif kind in ("socket", "double_socket", "socket_20", "cooker_socket"):
            # the half circle turns its back to the wall; the bar is the earth contact
            b = math.radians(a)
            u, n = (math.cos(b), math.sin(b)), (-math.sin(b), math.cos(b))
            R = 0.17 * scale
            top = (p[0] + 0.14 * scale * u[0], p[1] + 0.14 * scale * u[1])
            c = (top[0] + R * u[0], top[1] + R * u[1])
            arc = [(c[0] + R * (math.cos(t) * n[0] - math.sin(t) * u[0]), c[1] + R * (math.cos(t) * n[1] - math.sin(t) * u[1]))
                   for t in [math.pi * i / 16 for i in range(17)]]
            self.line(arc, ink)
            self.line([(top[0] - R * n[0], top[1] - R * n[1]), (top[0] + R * n[0], top[1] + R * n[1])], ink)
            self.line([p, top], ink)
            if kind in ("double_socket", "cooker_socket"):
                far = (0.3 if kind == "double_socket" else 0.48) * scale
                self.symbol_text((p[0] + 0.24 * scale * u[0] + far * n[0], p[1] + 0.24 * scale * u[1] + far * n[1]), "2" if kind == "double_socket" else "32A", "center", "\\tiny")
            return 0.5 * scale
        elif kind == "board":
            w, h = 0.62 * scale, 0.26 * scale
            along = abs(math.cos(math.radians(a))) > 0.7
            w, h = (h, w) if along else (w, h)
            self.raw(rf"\draw[{ink}, fill=black!65] ({p[0] - w / 2:.3f},{p[1] - h / 2:.3f}) rectangle ({p[0] + w / 2:.3f},{p[1] + h / 2:.3f});")
            self.reserve((p[0] - w / 2, p[1] - h / 2), (p[0] + w / 2, p[1] + h / 2))
            return 0.3 * scale
        elif kind == "junction_box":
            circle(0.13 * scale)
        elif kind == "smoke_detector":
            letters("DF" if self.spec.language == "fr" else "SD")
        elif kind == "data_socket":
            letters("RJ45", 0.64)
        elif kind == "television_socket":
            letters("TV")
        elif kind == "bell":
            letters("BELL" if self.spec.language == "en" else "SON", 0.64)
        elif kind == "appliance":
            letters("", 0.45, 0.45)
        else:
            raise ValueError(f"no symbol for '{kind}'")
        return 0.45 * scale

    def strokes(self, p: Point, a: float, count: int) -> None:
        """The number of conductors on a line drawn once: as many strokes, or a stroke and a number above four."""
        with part("conductor_strokes"):
            self._strokes(p, a, count)

    def _strokes(self, p: Point, a: float, count: int) -> None:
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        s = (math.cos(math.radians(a + 60)), math.sin(math.radians(a + 60)))
        n = count if count <= 4 else 1
        for k in range(n):
            q = (p[0] + 0.1 * (k - (n - 1) / 2) * u[0], p[1] + 0.1 * (k - (n - 1) / 2) * u[1])
            self.line([(q[0] - 0.13 * s[0], q[1] - 0.13 * s[1]), (q[0] + 0.13 * s[0], q[1] + 0.13 * s[1])], "black, line width=0.7pt", register=False)
        if count > 4:
            self.put_text((p[0] + 0.2 * s[0], p[1] + 0.2 * s[1]), str(count), "south" if abs(u[0]) > 0.5 else "west", "\\scriptsize")

    def breaker(self, p: Point, q: Point, style: str = "black, line width=0.9pt", residual: bool = False, cross: bool = True,
                net: str = "", live: bool = False) -> None:
        """A breaker on the line from ``p`` (supply) to ``q``: an open contact with a cross; a residual current device has its oval.

        ``net``: the conductor it is on, whose leads are drawn as this conductor is.
        """
        d = math.dist(p, q)
        u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        n = (-u[1], u[0])
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        a = (m[0] - 0.24 * u[0], m[1] - 0.24 * u[1])
        b = (m[0] + 0.24 * u[0], m[1] + 0.24 * u[1])
        for lead in ([p, a], [b, q]):
            if net:
                self.wire(lead, net, live)
            else:
                self.line(lead, style)
        side = -1 if u[1] < -0.5 else 1                               # the blade opens to the left of a line going down
        tip = (a[0] + 0.02 * u[0] + side * 0.21 * n[0], a[1] + 0.02 * u[1] + side * 0.21 * n[1])
        self.line([b, tip], style)
        if cross:
            for e in (1, -1):
                self.line([(a[0] + 0.07 * (u[0] + e * n[0]), a[1] + 0.07 * (u[1] + e * n[1])),
                           (a[0] - 0.07 * (u[0] + e * n[0]), a[1] - 0.07 * (u[1] + e * n[1]))], style, register=False)
        if residual:
            c = (q[0] - 0.12 * u[0], q[1] - 0.12 * u[1])
            wide, high = (0.2, 0.07) if abs(u[1]) > 0.5 else (0.07, 0.2)
            self.raw(rf"\draw[black, line width=0.7pt] ({c[0]:.3f},{c[1]:.3f}) ellipse ({wide:.3f} and {high:.3f});")
            k = ((b[0] + tip[0]) / 2, (b[1] + tip[1]) / 2)
            e = (c[0] + side * n[0] * 0.42, c[1] + side * n[1] * 0.42)
            f = (k[0] + side * n[0] * (0.42 - abs((k[0] - b[0]) * n[0] + (k[1] - b[1]) * n[1])), k[1] + side * n[1] * (0.42 - abs(
                (k[0] - b[0]) * n[0] + (k[1] - b[1]) * n[1])))
            self.line([(c[0] + side * n[0] * (wide if abs(u[1]) > 0.5 else high), c[1] + side * n[1] * (wide if abs(u[1]) > 0.5 else high)), e, f, k],
                      "black, line width=0.6pt, densely dashed", register=False)

    def lamp(self, p: Point, r: float = 0.24, lit: Optional[bool] = None) -> float:
        """The symbol of a lamp; returns its radius."""
        r *= factor()
        fill = "white" if not lit else "black!12" if self.mono else "yellow!55"
        self.raw(rf"\draw[black, line width=0.9pt, fill={fill}] ({p[0]:.3f},{p[1]:.3f}) circle ({r:.3f});")
        d = r * 0.7071
        for e in (1, -1):
            self.line([(p[0] - d, p[1] - e * d), (p[0] + d, p[1] + e * d)], "black, line width=0.9pt", register=False)
        self.reserve((p[0] - r, p[1] - r), (p[0] + r, p[1] + r))
        return r


def spec_aliases(data: Any) -> Any:
    return aliases(data, {"norm": "standard", "norme": "standard", "country": "standard"})


def standard_of(value: Any) -> Any:
    """The names people give the standards."""
    if not isinstance(value, str):
        return value
    key = value.strip().lower().replace(" ", "").replace("-", "").replace("_", "")
    if key in ("nf", "fr", "france", "nfc15100", "c15100", "french"):
        return "NF"
    if key in ("bs", "uk", "gb", "bs7671", "british", "unitedkingdom", "england"):
        return "BS"
    if key in ("none", "no", "aucune", "iec", "cei"):
        return "none"
    return value


__all__ = ["BS", "COLOURS", "Circuit", "IN_FULL", "RCD_RATINGS", "HouseSketch", "HouseSpec", "KINDS", "Measured", "NF", "PER_RCD", "SOURCES", "TABLES", "TYPE_A", "WORDS",
           "kind_of", "label_size", "physical", "spec_aliases", "standard_of", "List", "Sequence", "Tuple"]
