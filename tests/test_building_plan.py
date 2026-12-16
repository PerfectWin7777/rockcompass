"""Walls, areas, quantities, validation and drawing of the ``building_plan`` tool."""

import json
from pathlib import Path

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.building_plan.engine import walls
from rockcompass.tools.building_plan.schema import BuildingPlanSpec

EXAMPLES = Path(rc.__file__).parent / "tools" / "building_plan" / "examples"
HOUSE = json.loads((EXAMPLES / "two_bedroom_house.json").read_text())
FLAT = json.loads((EXAMPLES / "l_shaped_statement_comma.json").read_text())
BOX = {"rooms": [{"name": "Room", "x0": 0, "y0": 0, "x1": 4, "y1": 3}]}


def facts(spec):
    return rc.draw("building_plan", spec).facts


def test_single_room_by_hand():
    f = facts(BOX)
    assert f["rooms"]["Room"] == {"inner_dimensions_m": [3.8, 2.8], "area_m2": 10.64}
    assert f["exterior_walls_length_m"] == 14 and f["partitions_length_m"] == 0
    assert f["overall_dimensions_m"] == [4.2, 3.2]
    assert f["gross_floor_area_m2"] == pytest.approx(4.2 * 3.2)
    assert f["walls"] == {"height_m": 3.0, "gross_area_m2": 42.0, "openings_area_m2": 0.0, "net_area_m2": 42.0}


def test_house_walls_and_areas_by_hand():
    f = facts(HOUSE)
    assert f["exterior_walls_length_m"] == 31          # 2 x (8 + 7.5)
    assert f["partitions_length_m"] == 18.5            # 4 + 8 + 3.5 + 3
    assert f["gross_floor_area_m2"] == pytest.approx(8.2 * 7.7)
    assert f["rooms"]["Living room"]["area_m2"] == pytest.approx(4.825 * 3.825, abs=0.006)
    assert f["rooms"]["Shower"]["inner_dimensions_m"] == [2.83, 1.35]   # 3 - 0.075 - 0.1, 1.5 - 2 x 0.075
    total = sum(r["area_m2"] for r in f["rooms"].values())
    assert f["total_floor_area_m2"] == pytest.approx(total)


def test_house_openings_quantities_by_hand():
    f = facts(HOUSE)
    assert f["openings"] == {"door": 5, "window": 5}
    doors = (0.9 + 0.8 + 0.7 + 0.8 + 0.8) * 2.10
    windows = (1.2 + 1.0 + 0.6 + 1.2 + 1.2) * 1.20
    assert f["walls"]["openings_area_m2"] == pytest.approx(doors + windows)
    assert f["walls"]["gross_area_m2"] == pytest.approx(49.5 * 3)
    assert f["walls"]["net_area_m2"] == pytest.approx(49.5 * 3 - doors - windows)


def test_opening_heights_given_or_by_type():
    f = facts(FLAT)
    expected = 2.4 * 2.2 + (1.0 + 1.2 + 1.2) * 1.2 + 0.6 * 0.6 + (0.9 + 0.9 + 0.8 + 0.7) * 2.1
    assert f["walls"]["openings_area_m2"] == pytest.approx(expected, abs=0.006)
    assert f["openings"] == {"french_window": 1, "window": 4, "door": 4}


def test_l_shaped_outline_and_mixed_side():
    f = facts(FLAT)
    assert f["exterior_walls_length_m"] == 34          # 9 + 3 + 3 + 3.5 + 2.5 + 1.5 + 3.5 + 8
    assert f["partitions_length_m"] == 11              # 3 + 3.5 + 2.5 + 2
    # area at the axes 53.25, half a wall over 34 m, four net corners
    assert f["gross_floor_area_m2"] == pytest.approx(53.25 + 34 * 0.125 + 4 * 0.125 ** 2, abs=0.006)
    # the lounge's east side is partly exterior: the exterior thickness is taken
    assert f["rooms"]["Lounge"]["inner_dimensions_m"][0] == 5.75


def test_walls_split_into_exterior_and_partition():
    ws = walls(BuildingPlanSpec(**HOUSE))
    x5 = sorted((w.a, w.b, w.exterior) for w in ws if w.orient == "v" and w.c == 5)
    assert x5 == [(0, 4, False)]
    y0 = [(w.a, w.b, w.exterior) for w in ws if w.orient == "h" and w.c == 0]
    assert y0 == [(0, 8, True)]


def test_foundations_quantities():
    spec = {**HOUSE, "figure": "foundations", "footing_width": 0.5, "footing_depth": 0.4}
    found = facts(spec)["foundations"]
    assert found["footings_length_m"] == pytest.approx(49.5)
    assert found["concrete_m3"] == pytest.approx(49.5 * 0.5 * 0.4)
    assert "foundations" not in facts(HOUSE)


def test_aliases_are_accepted():
    spec = {"figure": "fondations", "rooms": BOX["rooms"],
            "openings": [{"room": "Room", "side": "sud", "position": 1, "width": 0.9, "type": "porte",
                          "hinge": "droite"},
                         {"room": "Room", "side": "top", "position": 1, "width": 1.0, "type": "fenetre"}]}
    s = BuildingPlanSpec(**spec)
    assert s.figure == "foundations"
    assert [(o.side, o.type, o.hinge) for o in s.openings] == [("south", "door", "right"),
                                                                ("north", "window", "left")]


@pytest.mark.parametrize("change, message", [
    ({"rooms": [{"name": "A", "x0": 0, "y0": 0, "x1": 4, "y1": 4}, {"name": "B", "x0": 3, "y0": 0, "x1": 6, "y1": 4}]},
     "overlap"),
    ({"rooms": [{"name": "A", "x0": 0, "y0": 0, "x1": 4, "y1": 4}, {"name": "A", "x0": 4, "y0": 0, "x1": 6, "y1": 4}]},
     "same name"),
    ({"rooms": [{"name": "A", "x0": 0, "y0": 0, "x1": 0.5, "y1": 4}]}, "0.80 m"),
    ({"openings": [{"room": "Hall", "side": "south", "position": 1, "width": 1}]}, "unknown room"),
    ({"openings": [{"room": "Room", "side": "south", "position": 3.5, "width": 1}]}, "must lie on the wall"),
    ({"openings": [{"room": "Room", "side": "south", "position": 0.05, "width": 1}]}, "from each corner"),
    ({"openings": [{"room": "Room", "side": "south", "position": 1, "width": 1},
                   {"room": "Room", "side": "south", "position": 1.5, "width": 1}]}, "overlap"),
    ({"interior_wall": 0.3}, "thicker"),
    ({"title": "50% off"}, "title"),
    ({"rooms": [{"name": "A&B", "x0": 0, "y0": 0, "x1": 4, "y1": 4}]}, "room name"),
    ({"colour": "red"}, "colour"),
])
def test_invalid_specs(change, message):
    with pytest.raises(SpecError, match=message):
        rc.draw("building_plan", {**BOX, **change})


def test_shared_wall_opening_seen_from_both_rooms_overlaps():
    spec = {"rooms": [{"name": "A", "x0": 0, "y0": 0, "x1": 4, "y1": 4},
                      {"name": "B", "x0": 4, "y0": 0, "x1": 8, "y1": 4}],
            "openings": [{"room": "A", "side": "east", "position": 1, "width": 0.9},
                         {"room": "B", "side": "west", "position": 1.2, "width": 0.9}]}
    with pytest.raises(SpecError, match="overlap"):
        rc.draw("building_plan", spec)


def test_drawing_contents():
    t = rc.draw("building_plan", HOUSE).tikz
    assert "Two-bedroom house" in t and "Scale 1/100" in t and "at the wall axes" in t
    assert "Living room" in t and "18.46 m$^2$" in t and "8.20" in t and "7.70" in t
    assert t.count("densely dashed") == 5            # one swing per single door
    assert r"\textbf{N}" in t


def test_double_leaves_comma_and_statement():
    t = rc.draw("building_plan", FLAT).tikz
    assert t.count("densely dashed") == 4 + 2        # four doors, a french window with two leaves
    assert "9,25" in t and "2,40" in t and "m$^2$" not in t
    bare = rc.draw("building_plan", {**BOX, "show": {"dimensions": False, "room_names": False, "areas": False,
                                                       "north": False}}).tikz
    assert "Room" not in bare and "4.20" not in bare and r"\textbf{N}" not in bare


def test_foundation_plan_drawing():
    t = rc.draw("building_plan", {**HOUSE, "figure": "foundations", "title": None}).tikz
    assert "Foundation plan" in t and r"Strip footing 0.60 $\times$ 0.30" in t
    assert "rc hidden" in t and "densely dashed" not in t      # footings shown, openings not drawn
    assert "black!25" in t


def test_examples_draw():
    for path in sorted(EXAMPLES.glob("*.json")):
        fig = rc.draw("building_plan", json.loads(path.read_text()))
        assert fig.tikz and fig.facts["rooms"]
