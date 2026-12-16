"""Projections, place lookup, markers, statements and validation of the ``school_map`` tool."""

import json
import math
from pathlib import Path

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.school_map.engine import (DATA, base_map, equal_earth, great_circle_km, laea, load_map, norm,
                                                 point_in_ring, polylabel, resolve)
from rockcompass.tools.school_map.schema import MapPlace, SchoolMapSpec

EXAMPLES = Path(rc.__file__).parent / "tools" / "school_map" / "examples"


def example(name):
    return json.loads((EXAMPLES / f"{name}.json").read_text())


def place(base, text, **extra):
    return resolve(base_map(base, {"world": 16.0, "africa": 13.0, "cameroon": 11.0}[base]),
                   MapPlace(place=text, **extra))


# -- projections and distances --------------------------------------------------
def test_equal_earth_known_values():
    assert equal_earth(0, 0) == pytest.approx((0, 0))
    x, _ = equal_earth(180, 0)
    assert x == pytest.approx(2 * math.sqrt(3) * math.pi / (3 * 1.340264))   # 2.7066
    _, y = equal_earth(0, 90)
    assert y == pytest.approx(1.3173627, abs=1e-6)
    assert equal_earth(-30, -20) == pytest.approx(tuple(-v for v in equal_earth(30, 20)))


def test_lambert_azimuthal_keeps_distances_from_the_centre():
    project = laea(12.0, 7.0)
    assert project(12.0, 7.0) == pytest.approx((0, 0))
    x, y = project(12.0, 17.0)                                     # 10 degrees north of the centre
    assert x == pytest.approx(0, abs=1e-12)
    assert y == pytest.approx(2 * math.sin(math.radians(5)))      # chord 2 sin(c/2)


def test_great_circle_distances():
    assert great_circle_km((0, 0), (0, 1)) == pytest.approx(111.19, abs=0.01)
    assert great_circle_km((0, 0), (180, 0)) == pytest.approx(math.pi * 6371, rel=1e-9)
    yaounde, douala = (11.515, 3.869), (9.708, 4.062)
    assert great_circle_km(yaounde, douala) == pytest.approx(202, abs=1)


def test_scale_bar_matches_the_ground_distance():
    base = base_map("cameroon", 11.0)
    yaounde = place("cameroon", "Yaounde")
    douala = place("cameroon", "Douala")
    cm = math.dist(yaounde.anchor, douala.anchor)
    assert cm * base.km_per_cm == pytest.approx(great_circle_km(yaounde.lonlat, douala.lonlat), rel=0.01)
    f = rc.draw("school_map", {"map": "cameroon"}).facts
    assert f["km_per_cm"] == pytest.approx(base.km_per_cm, abs=0.05)
    assert f["scale"].startswith("1:") and "km" in rc.draw("school_map", {"map": "cameroon"}).tikz


# -- geometry ----------------------------------------------------------------------
def test_pole_of_inaccessibility():
    square = [(0, 0), (4, 0), (4, 4), (0, 4), (0, 0)]
    (x, y), d = polylabel(square, precision=0.001)
    assert (x, y) == pytest.approx((2, 2), abs=0.01) and d == pytest.approx(2, abs=0.01)
    # L shape: the best point sits in the corner, at equal distance r from the two outer sides and from the
    # inner corner (2, 2), so r = (2 - r) * sqrt(2), r = 2 sqrt(2) / (1 + sqrt(2)) = 1.1716
    ell = [(0, 0), (6, 0), (6, 2), (2, 2), (2, 6), (0, 6), (0, 0)]
    (x, y), d = polylabel(ell, precision=0.001)
    r = 2 * math.sqrt(2) / (1 + math.sqrt(2))
    assert point_in_ring((x, y), ell) and d == pytest.approx(r, abs=0.005) and (x, y) == pytest.approx((r, r), abs=0.01)


# -- data and lookup ------------------------------------------------------------------
def test_built_in_data():
    assert len(load_map("africa")["countries"]) == 54
    regions = load_map("cameroon")["regions"]
    assert sorted(r["id"] for r in regions) == ["CM-AD", "CM-CE", "CM-EN", "CM-ES", "CM-LT", "CM-NO", "CM-NW",
                                                "CM-OU", "CM-SU", "CM-SW"]
    assert len(load_map("world")["countries"]) > 170
    assert sum(p.stat().st_size for p in DATA.glob("*.json")) < 450_000       # the package stays small
    assert all("Natural Earth" in load_map(name)["source"] for name in ("world", "africa", "cameroon", "places"))


def test_names_are_normalised():
    assert norm("Extr\u00eame-Nord") == "extremenord"
    assert norm("R\u00e9gion du Sud") == "sud"
    assert norm("Lake Chad") == "chad"
    assert norm("C\u00f4te d'Ivoire") == "cotedivoire"


@pytest.mark.parametrize("text, region", [
    ("Far North", "CM-EN"), ("Extr\u00eame-Nord", "CM-EN"), ("Adamaoua", "CM-AD"), ("Adamawa", "CM-AD"),
    ("Sud-Ouest", "CM-SW"), ("Northwest", "CM-NW"), ("Littoral", "CM-LT"), ("CM-CE", "CM-CE"), ("Ouest", "CM-OU"),
])
def test_cameroon_regions(text, region):
    found = place("cameroon", text)
    assert found.kind == "region" and found.area.id == region


@pytest.mark.parametrize("text, code", [
    ("Cameroon", "CMR"), ("Cameroun", "CMR"), ("CMR", "CMR"), ("RDC", "COD"), ("DRC", "COD"),
    ("Ivory Coast", "CIV"), ("C\u00f4te d'Ivoire", "CIV"), ("Afrique du Sud", "ZAF"), ("Tchad", "TCD"),
])
def test_african_countries(text, code):
    assert place("africa", text).area.id == code


def test_shared_names():
    assert place("africa", "Niger").kind == "country"
    assert place("africa", "Niger River").kind == "river"
    assert place("africa", "Niger", kind="river").kind == "river"
    assert place("africa", "Chad").kind == "country"
    assert place("africa", "Lake Chad").kind == "lake"
    assert place("africa", "Lake Victoria").name == "Lake Victoria"
    assert place("africa", "Niger River").name == "Niger River"
    assert place("world", "China").area.id == "CHN"
    assert place("world", "Brasilia").kind == "city"


def test_unknown_place_lists_the_map():
    with pytest.raises(SpecError, match="unknown place 'Atlantis'.*Rivers:"):
        rc.draw("school_map", {"map": "africa", "markers": ["Atlantis"]})
    with pytest.raises(SpecError, match="unknown country or region"):
        rc.draw("school_map", {"map": "africa", "highlight": ["Lake Chad"]})
    with pytest.raises(SpecError, match="outside the cameroon map"):
        rc.draw("school_map", {"map": "cameroon", "cities": ["Paris"]})
    with pytest.raises(SpecError, match="is not a city"):
        rc.draw("school_map", {"map": "cameroon", "cities": ["Littoral"]})


# -- markers ------------------------------------------------------------------------------
def test_region_markers_sit_inside_their_region():
    fig = rc.draw("school_map", example("cameroon_regions_solution"))
    from rockcompass.tools.school_map.tool import _Map
    m = _Map(SchoolMapSpec(**example("cameroon_regions_solution")))
    assert len(m.markers) == 10
    for marker in m.markers:
        assert not marker.leader
        ring = max(marker.place.area.rings, key=len)
        assert point_in_ring(marker.at, ring)
    assert [x["name"] for x in fig.facts["markers"]][:3] == ["Far North", "North", "Adamawa"]


def test_small_places_get_a_leader_line():
    from rockcompass.tools.school_map.tool import _Map
    m = _Map(SchoolMapSpec(map="africa", markers=["Algeria", "Rwanda", "Nile River", "Lake Chad"]))
    leaders = {mk.place.name: mk.leader for mk in m.markers}
    assert leaders == {"Algeria": False, "Rwanda": True, "Nile": True, "Lake Chad": True}
    for mk in m.markers:
        if mk.leader:
            assert math.dist(mk.at, mk.place.anchor) >= 0.7
    labels = [mk.at for mk in m.markers]
    assert min(math.dist(a, b) for i, a in enumerate(labels) for b in labels[i + 1:]) > 0.45


def test_statement_and_solution():
    statement = rc.draw("school_map", example("cameroon_regions_statement"))
    solution = rc.draw("school_map", example("cameroon_regions_solution"))
    assert statement.tikz.count(r"\rule{2.6cm}") == 10
    assert "Adamawa" not in statement.tikz and "Adamawa" in solution.tikz
    assert statement.facts["markers"] == solution.facts["markers"]   # the facts always hold the answers


def test_letters_and_numbers():
    f = rc.draw("school_map", example("africa_rivers_lakes")).facts
    assert [m["label"] for m in f["markers"]] == list("ABCDEFGHI")
    assert [m["kind"] for m in f["markers"]].count("river") == 6
    f = rc.draw("school_map", example("africa_countries_solution")).facts
    assert [m["label"] for m in f["markers"]][-1] == "12"


def test_highlight_and_cities():
    fig = rc.draw("school_map", {"map": "world", "highlight": [{"place": "Cameroon", "color": "green"}, "France"],
                                 "cities": ["Paris", "Yaound\u00e9"]})
    assert "green!40" in fig.tikz and "orange!55" in fig.tikz
    assert fig.facts["highlighted"] == ["Cameroon", "France"]
    assert fig.facts["distances_km"][0]["km"] == pytest.approx(5000, abs=150)    # Paris to Yaounde
    many = rc.draw("school_map", example("world_capitals")).facts
    assert len(many["cities"]) == 10 and "distances_km" not in many


def test_point_by_coordinates():
    f = rc.draw("school_map", {"map": "cameroon", "markers": [{"lon": 9.17, "lat": 4.22, "name": "Mount Cameroon"}]})
    assert f.facts["markers"] == [{"label": "1", "name": "Mount Cameroon", "kind": "point"}]


# -- options ----------------------------------------------------------------------------------
def test_defaults_per_map():
    assert SchoolMapSpec(map="world").width == 16 and SchoolMapSpec(map="cameroon").width == 11
    world = rc.draw("school_map", {"map": "world"}).tikz
    assert "km}" not in world and "{N}" not in world
    africa = rc.draw("school_map", {"map": "africa"}).tikz
    assert "km}" in africa and "{N}" in africa
    assert "Natural Earth" in world


def test_options_change_the_drawing():
    plain = rc.draw("school_map", {"map": "cameroon"}).tikz
    no_borders = rc.draw("school_map", {"map": "cameroon", "show": {"borders": False}}).tikz
    assert no_borders.count("line width=0.35pt") == 0 < plain.count("line width=0.35pt")
    named = rc.draw("school_map", {"map": "cameroon", "show": {"place_names": True}}).tikz
    assert all(name in named for name in ("Far North", "Littoral", "Adamawa", "Southwest"))
    rivers = rc.draw("school_map", {"map": "cameroon", "show": {"rivers": True}}).tikz
    assert rivers.count("cyan!55!black") > plain.count("cyan!55!black")
    grid = rc.draw("school_map", {"map": "cameroon", "show": {"graticule": True}}).tikz
    assert r"12\textdegree{}N" in grid and r"10\textdegree{}E" in grid
    blank = rc.draw("school_map", {"map": "cameroon", "style": "blank"}).tikz
    assert "cyan!9" not in blank and "yellow!7" not in blank


def test_hevra_map_names():
    s = SchoolMapSpec(map="cameroun_muet")
    assert s.map == "cameroon" and s.show.borders is False
    assert SchoolMapSpec(map="afrique_physique").show.rivers is True
    assert SchoolMapSpec(map="monde_pays").map == "world"


@pytest.mark.parametrize("data, message", [
    ({"map": "europe"}, "map"),
    ({"map": "africa", "markers": [{"lon": 10}]}, "both lon and lat"),
    ({"map": "africa", "markers": [{"lon": 10, "lat": 5}]}, "needs a name"),
    ({"map": "africa", "markers": [{"place": "Chad", "lon": 10, "lat": 5}]}, "not both"),
    ({"map": "africa", "highlight": [{"lon": 10, "lat": 5, "name": "x"}]}, "not points"),
    ({"map": "africa", "highlight": [{"place": "Chad", "color": "gold"}]}, "unknown colour"),
    ({"map": "world", "show": {"scale_bar": True}}, "no single scale"),
    ({"map": "africa", "width": 30}, "width"),
    ({"map": "africa", "markers": ["Chad"], "colour": "red"}, "colour"),
])
def test_validation(data, message):
    with pytest.raises(SpecError, match=message):
        rc.draw("school_map", data)
