"""The ``school_map`` tool: outline maps for geography lessons, drawn with TikZ."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Sequence, Tuple

from ...registry import register
from ...style import Ink, Parts, part, wanted
from ...render.escape import safe_text
from ...words import colon, word
from .._base import BaseTool
from .engine import (MARKER_R, Marker, Resolved, base_map, facts, graticule_step, nice_scale, place_markers,
                     point_in_ring, polylabel, ring_area, resolve)
from .schema import COLORS, SchoolMapSpec

_STYLES = {
    # sea, land, context land, context border, lake fill, lake border, river
    "color": ("cyan!9", "yellow!7", "gray!18", "gray!55", "cyan!30", "cyan!50!black", "cyan!55!black"),
    "blank": ("white", "white", "gray!10", "gray!55", "white", "blue!50!black", "blue!55!black"),
}


BREAK = "\\\\"   # a TeX line break


def _tex(text: str, n: int = 60) -> str:
    return safe_text(text, max_length=n)


def _path(points: Sequence, close: bool = True) -> str:
    body = " -- ".join(f"({x:.2f},{y:.2f})" for x, y in points)
    return body + (" -- cycle" if close else "")


class _Map:
    def __init__(self, spec: SchoolMapSpec) -> None:
        self.spec = spec
        self.base = base_map(spec.map, spec.width)
        base = self.base
        self.highlights: List[Resolved] = [resolve(base, h, "area") for h in spec.highlight]
        places = [resolve(base, m) for m in spec.markers]
        self.markers: List[Marker] = place_markers(base, places, spec.marker_style)
        self.cities: List[Resolved] = []
        for c in spec.cities:
            r = resolve(base, c)
            if r.kind not in ("city", "point"):
                raise_city(c.place)
            self.cities.append(r)
        self.city_labels = self._layout_cities()
        show = spec.show
        self.lakes = show.rivers if show.lakes is None else show.lakes
        regional = spec.map != "world"
        self.north = regional if show.north_arrow is None else show.north_arrow
        self.scale = regional if show.scale_bar is None else show.scale_bar
        if self.scale and base.km_per_cm is None:
            from ...errors import SpecError
            raise SpecError("the world map has no single scale: leave scale_bar off")

    # -- drawing ---------------------------------------------------------
    def draw(self) -> str:
        spec, base, show = self.spec, self.base, self.spec.show
        sea, land, ctx, ctx_border, lake, lake_border, river = _STYLES[spec.style]
        W, H = base.width, base.height
        out: List[str] = Parts([
            r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily, line join=round, line cap=round]",
            r"\tikzset{rc marker/.style={circle, draw=black, fill=white, line width=0.7pt, inner sep=0pt,"
            rf" minimum size={2 * MARKER_R:.2f}cm, font=\scriptsize\bfseries\sffamily}},"
            r" rc halo/.style={fill=white, fill opacity=0.75, text opacity=1, inner sep=1pt, rounded corners=1pt}}",
        ])
        frame = self._frame()
        with part("sea"):
            out.append(rf"\fill[{sea}] {_path(frame)};")
        out.append(r"\begin{scope}")
        out.append(rf"\clip {_path(frame)};")
        # Neighbouring land
        for area in base.context:
            for ring in area.rings:
                with part("context", area.name):
                    out.append(rf"\filldraw[fill={ctx}, draw={ctx_border}, line width=0.3pt] {_path(ring)};")
        # Coast line: a thick stroke whose inner half the land fill then covers
        for area in base.areas:
            for ring in area.rings:
                with part("coast"):
                    out.append(rf"\draw[line width=1.3pt, black!85] {_path(ring)};")
        fills = {h.area.id: COLORS[h.color or "orange"] for h in self.highlights if h.area is not None}
        for area in base.areas:
            for ring in area.rings:
                with part("areas", *(["highlights"] if area.id in fills else ["land"]), area.name):
                    out.append(rf"\fill[{fills.get(area.id, land)}] {_path(ring)};")
        for area in base.context:
            if area.id in fills:
                for ring in area.rings:
                    with part("areas", "highlights", area.name):
                        out.append(rf"\filldraw[fill={fills[area.id]}, draw={ctx_border}, line width=0.3pt] {_path(ring)};")
        if wanted("borders", show.borders):
            for area in base.areas:
                for ring in area.rings:
                    with part("borders", f"border_{area.name}"):
                        out.append(rf"\draw[line width=0.35pt, black!75] {_path(ring)};")
        # Waters
        marked_rivers = {m.place.river for m in self.markers if m.place.river}
        marked_lakes = {m.place.lake for m in self.markers if m.place.lake}
        for name, lines in base.rivers:
            if wanted("rivers", show.rivers) or name in marked_rivers:
                width = 0.8 if name in marked_rivers else 0.55
                for line in lines:
                    with part("rivers", name):
                        out.append(rf"\draw[{river}, line width={width}pt] {_path(line, close=False)};")
        for name, rings in base.lakes:
            if wanted("lakes", self.lakes) or name in marked_lakes:
                for ring in rings:
                    with part("lakes", name):
                        out.append(rf"\filldraw[fill={lake}, draw={lake_border}, line width=0.3pt] {_path(ring)};")
        if wanted("graticule", show.graticule):
            with part("graticule"):
                out += self._graticule()
        if wanted("place_names", show.place_names):
            with part("place_names"):
                out += self._place_names()
        out.append(r"\end{scope}")
        with part("frame"):
            out.append(rf"\draw[line width=0.8pt] {_path(frame)};")
        if wanted("graticule", show.graticule):
            with part("graticule", "graticule_labels"):
                out += self._graticule_labels()
        # Cities
        for city, (anchor, px, py, _box) in zip(self.cities, self.city_labels):
            with part("cities", *(["capitals"] if self._is_capital(city) else []), city.name):
                x, y = city.anchor
                shape = "rectangle, minimum size=4pt" if self._is_capital(city) else "circle, minimum size=3.6pt"
                out.append(rf"\node[{shape}, fill=black, inner sep=0pt] at ({x:.2f},{y:.2f}) {{}};")
                with part("city_names"):
                    out.append(rf"\node[rc halo, anchor={anchor}, font=\scriptsize\sffamily] at ({px:.2f},{py:.2f}) "
                               rf"{{{_tex(city.name, 40)}}};")
        # Markers
        for m in self.markers:
            with part("markers", f"marker_{m.label}"):
                ax, ay = m.place.anchor
                mx, my = m.at
                if m.leader:
                    with part("leaders"):
                        out.append(rf"\draw[line width=0.6pt] ({ax:.2f},{ay:.2f}) -- ({mx:.2f},{my:.2f});")
                        out.append(rf"\fill ({ax:.2f},{ay:.2f}) circle (1.6pt);")
                out.append(rf"\node[rc marker] at ({mx:.2f},{my:.2f}) {{{m.label}}};")
        if wanted("north_arrow", self.north):
            with part("north_arrow"):
                out += self._north_arrow(W, H)
        if wanted("scale_bar", self.scale):
            with part("scale_bar"):
                out += self._scale_bar()
        if spec.title:
            with part("title"):
                out.append(rf"\node[anchor=south, font=\large\bfseries\sffamily] at ({W / 2:.2f},{H + 0.25:.2f}) "
                           rf"{{{_tex(spec.title, 90)}}};")
        y = -0.65 if show.graticule else -0.25
        with part("source"):
            out.append(rf"\node[anchor=north east, font=\tiny\sffamily, text=gray] at ({W:.2f},{y:.2f}) "
                       "{" + word("Outlines") + colon() + " Natural Earth};")
        if wanted("legend", show.legend):
            with part("legend"):
                out += self._legend(y - 0.45)
        out.append(r"\end{tikzpicture}")
        return "\n".join(out)

    def _layout_cities(self) -> List:
        """Side of each city name (east, west, above or below), away from the markers. Boxes are (x0, y0, x1, y1)."""
        busy = [(m.at[0] - MARKER_R, m.at[1] - MARKER_R, m.at[0] + MARKER_R, m.at[1] + MARKER_R)
                for m in self.markers]
        busy += [(c.anchor[0] - 0.06, c.anchor[1] - 0.06, c.anchor[0] + 0.06, c.anchor[1] + 0.06) for c in self.cities]
        out = []
        for city in self.cities:
            x, y = city.anchor
            w, h = 0.13 * len(city.name) + 0.1, 0.3
            options = [("west", x + 0.08, y, (x + 0.08, y - h / 2, x + 0.08 + w, y + h / 2)),
                       ("east", x - 0.08, y, (x - 0.08 - w, y - h / 2, x - 0.08, y + h / 2)),
                       ("south", x, y + 0.08, (x - w / 2, y + 0.08, x + w / 2, y + 0.08 + h)),
                       ("north", x, y - 0.08, (x - w / 2, y - 0.08 - h, x + w / 2, y - 0.08))]

            def clash(option):
                box = option[3]
                hits = sum(1 for b in busy if _overlap(box, b))
                outside = box[0] < 0 or box[2] > self.base.width or box[1] < 0 or box[3] > self.base.height
                return hits + (2 if outside else 0)

            best = min(options, key=lambda o: (clash(o), options.index(o)))
            out.append(best)
            busy.append(best[3])
        return out

    def _frame(self) -> List:
        base = self.base
        if base.name != "world":
            return [(0, 0), (base.width, 0), (base.width, base.height), (0, base.height)]
        p = base.project
        left = [p(-180, lat) for lat in range(-60, 86, 5)]
        top = [p(lon, 85) for lon in range(-180, 181, 10)]
        right = [p(180, lat) for lat in range(85, -61, -5)]
        bottom = [p(lon, -60) for lon in range(180, -181, -10)]
        return left + top + right + bottom

    def _is_capital(self, city: Resolved) -> bool:
        from .engine import gazetteer, norm
        rec = gazetteer().get(norm(city.name))
        return bool(rec and rec.get("capital"))

    def _graticule(self) -> List[str]:
        base = self.base
        step = graticule_step(base)
        (w, e), (s, n) = self._grat_range()
        out = []
        style = r"gray!60, line width=0.25pt, dash pattern=on 1.5pt off 1.5pt"
        lon = math.ceil(w / step) * step
        while lon <= e:
            pts = [base.project(lon, s + (n - s) * k / 40) for k in range(41)]
            out.append(rf"\draw[{style}] {_path(pts, close=False)};")
            lon += step
        lat = math.ceil(s / step) * step
        while lat <= n:
            pts = [base.project(w + (e - w) * k / 60, lat) for k in range(61)]
            out.append(rf"\draw[{style}{', gray!80, line width=0.4pt' if lat == 0 else ''}] {_path(pts, close=False)};")
            lat += step
        return out

    def _grat_range(self):
        (w, e), (s, n) = self.base.lon_range, self.base.lat_range
        if self.base.name == "world":
            return (w, e), (s, n)
        return (w - 8, e + 8), (s - 4, n + 4)

    def _graticule_labels(self) -> List[str]:
        base = self.base
        step = graticule_step(base)
        (w, e), (s, n) = self._grat_range()
        out = []

        def deg(v: float, pos: str, neg: str) -> str:
            v = int(round(v))
            return rf"{abs(v)}\textdegree{{}}{'' if v == 0 else (pos if v > 0 else neg)}"

        lat = math.ceil(s / step) * step
        while lat <= n:
            # where the parallel meets the left edge of the frame
            x, y = self._edge_point(lat=lat)
            if y is not None:
                out.append(rf"\node[anchor=east, font=\tiny\sffamily, text=gray!80!black] at ({x - 0.05:.2f},{y:.2f}) "
                           rf"{{{deg(lat, 'N', 'S')}}};")
            lat += step
        lon = math.ceil(w / step) * step
        while lon <= e:
            x, y = self._edge_point(lon=lon)
            if x is not None:
                out.append(rf"\node[anchor=north, font=\tiny\sffamily, text=gray!80!black] at ({x:.2f},{y - 0.05:.2f}) "
                           rf"{{{deg(lon, 'E', 'W')}}};")
            lon += step
        return out

    def _edge_point(self, lat=None, lon=None):
        """Where a parallel meets the left edge, or a meridian the bottom edge, of the frame."""
        base = self.base
        (w, e), (s, n) = self._grat_range()
        if base.name == "world":
            return base.project(-180, lat) if lat is not None else base.project(lon, -60)
        if lat is not None:
            pts = [base.project(w + (e - w) * k / 200, lat) for k in range(201)]
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                if x1 <= 0 <= x2 and 0 <= y1 <= base.height:
                    t = (0 - x1) / (x2 - x1) if x2 != x1 else 0
                    return 0.0, y1 + t * (y2 - y1)
            return None, None
        pts = [base.project(lon, s + (n - s) * k / 200) for k in range(201)]
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if y1 <= 0 <= y2 and 0 <= x1 <= base.width:
                t = (0 - y1) / (y2 - y1) if y2 != y1 else 0
                return x1 + t * (x2 - x1), 0.0
        return None, None

    def _place_names(self) -> List[str]:
        out = Parts()
        base = self.base
        small = base.name == "world"
        for area in base.areas:
            ring = max(area.rings, key=ring_area)
            (x, y), room = polylabel(ring, precision=0.05)
            name = area.name
            per_char = 0.075 if small else 0.1
            if len(name) * per_char > 2.4 * room and " " in name:
                name = name.replace(" ", r"\\", 1)
            longest = max(len(part) for part in name.split(r"\\"))
            if longest * per_char > 2.6 * room:
                if room < 0.12:
                    continue
                name = area.id
            longest = max(len(part) for part in name.split(r"\\"))
            lines = name.count(r"\\") + 1
            w, h = longest * per_char, 0.3 * lines
            busy = [b for (_a, _x, _y, b) in self.city_labels]
            busy += [(m.at[0] - MARKER_R, m.at[1] - MARKER_R, m.at[0] + MARKER_R, m.at[1] + MARKER_R)
                     for m in self.markers]
            busy += [(c.anchor[0] - 0.08, c.anchor[1] - 0.08, c.anchor[0] + 0.08, c.anchor[1] + 0.08)
                     for c in self.cities]
            for dy in (0, -0.4, 0.4, -0.8, 0.8, -1.2, 1.2):
                box = (x - w / 2, y + dy - h / 2, x + w / 2, y + dy + h / 2)
                if point_in_ring((x, y + dy), ring) and not any(_overlap(box, b) for b in busy):
                    y += dy
                    break
            font = r"\tiny" if small else r"\scriptsize"
            body = BREAK.join(_tex(part, 40) for part in name.split(BREAK))
            with part(f"name_{area.name}"):
                out.append(rf"\node[align=center, font={font}\sffamily, inner sep=0pt] at ({x:.2f},{y:.2f}) "
                           rf"{{{body}}};")
        return out

    def _north_arrow(self, W: float, H: float) -> List[str]:
        x, y = W - 0.7, H - 1.45
        return [
            rf"\fill[white, opacity=0.8] ({x - 0.45:.2f},{y - 0.2:.2f}) rectangle ({x + 0.45:.2f},{y + 1.3:.2f});",
            Ink(rf"\filldraw[fill=black, line width=0.5pt] ({x:.2f},{y + 0.95:.2f}) -- ({x - 0.22:.2f},{y + 0.05:.2f}) "
                rf"-- ({x:.2f},{y + 0.25:.2f}) -- cycle;"),
            rf"\filldraw[fill=white, line width=0.5pt] ({x:.2f},{y + 0.95:.2f}) -- ({x + 0.22:.2f},{y + 0.05:.2f}) "
            rf"-- ({x:.2f},{y + 0.25:.2f}) -- cycle;",
            rf"\node[font=\small\bfseries\sffamily] at ({x:.2f},{y + 1.12:.2f}) {{N}};",
        ]

    def _scale_bar(self) -> List[str]:
        km, length = nice_scale(self.base.km_per_cm, max_cm=min(4.0, self.base.width / 4))
        x, y = 0.45, 0.45
        half = length / 2
        num = lambda v: f"{v:,.0f}".replace(",", r"\,")  # noqa: E731
        return [
            rf"\fill[white, opacity=0.85] ({x - 0.25:.2f},{y - 0.2:.2f}) rectangle ({x + length + 0.75:.2f},{y + 0.55:.2f});",
            Ink(rf"\filldraw[fill=black, line width=0.5pt] ({x:.2f},{y:.2f}) rectangle ({x + half:.2f},{y + 0.12:.2f});"),
            rf"\filldraw[fill=white, line width=0.5pt] ({x + half:.2f},{y:.2f}) rectangle ({x + length:.2f},{y + 0.12:.2f});",
            rf"\node[anchor=south, font=\tiny\sffamily, inner sep=1.5pt] at ({x:.2f},{y + 0.12:.2f}) {{0}};",
            rf"\node[anchor=south, font=\tiny\sffamily, inner sep=1.5pt] at ({x + half:.2f},{y + 0.12:.2f}) {{{num(km / 2)}}};",
            rf"\node[anchor=south west, font=\tiny\sffamily, inner sep=1.5pt] at ({x + length - 0.08:.2f},{y + 0.12:.2f}) "
            rf"{{{num(km)} km}};",
        ]

    def _legend(self, top: float) -> List[str]:
        out: List[str] = Parts()
        spec, W = self.spec, self.base.width
        rows: List[Tuple[str, str, str]] = []
        for m in self.markers:
            text = r"\rule{2.6cm}{0.4pt}" if spec.statement else _tex(m.place.name, 40)
            rows.append((rf"\node[rc marker] at (#x,#y) {{{m.label}}};", text, f"marker_{m.label}"))
        named = [h for h in self.highlights if spec.highlight[self.highlights.index(h)].name]
        colours = {h.color or "orange" for h in self.highlights}
        if self.highlights and (named or len(colours) > 1):
            for h in self.highlights:
                rows.append((rf"\filldraw[fill={COLORS[h.color or 'orange']}, line width=0.3pt] (#x-0.22,#y-0.15) "
                             r"rectangle (#x+0.22,#y+0.15);", _tex(h.name, 40), h.name))
        if not rows:
            return out
        longest = max(len(text) if not text.startswith("\\rule") else 14 for _s, text, _n in rows)
        cols = max(1, min(4, int(W // (0.17 * longest + 1.0))))
        col_w = W / cols
        per_col = math.ceil(len(rows) / cols)
        for k, (symbol, text, name) in enumerate(rows):
            c, r = divmod(k, per_col)
            x, y = c * col_w + MARKER_R, top - MARKER_R - r * 0.62
            with part(name):
                out.append(symbol.replace("#x", f"{x:.2f}").replace("#y", f"{y:.2f}"))
                out.append(rf"\node[anchor=west, font=\small\sffamily, inner sep=1pt] at ({x + MARKER_R + 0.12:.2f},"
                           rf"{y:.2f}) {{{text}}};")
        return out


def _overlap(a, b) -> bool:
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def raise_city(name) -> None:
    from ...errors import SpecError
    raise SpecError(f"'{name}' is not a city: give a city of the built-in list, or lon, lat and name")


@register
class SchoolMapTool(BaseTool):
    name = "school_map"
    reads_tikz = True
    aliases = ("map", "outline_map", "blank_map", "geography_map", "carte", "carte_scolaire", "carte_muette")
    domain = "humanities"
    summary = ("Outline maps of the world, Africa and Cameroon (regions) from Natural Earth: places to locate, "
               "highlighted countries, rivers, lakes, cities, graticule, north arrow and scale bar.")
    spec_model = SchoolMapSpec

    def to_tikz(self, spec: SchoolMapSpec) -> str:
        return _Map(spec).draw()

    def facts(self, spec: SchoolMapSpec) -> Dict[str, Any]:
        m = _Map(spec)
        return facts(spec, m.base, m.highlights, m.markers, m.cities)
