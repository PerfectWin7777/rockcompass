"""The + pole of a battery and the current of a source, measured on the drawn figure."""

import io

import numpy as np
import pytest
from PIL import Image

import rockcompass as rc
from rockcompass.render import typst as typst_engine

from .conftest import needs_latex

ENGINES = [
    pytest.param("latex", marks=needs_latex),
    pytest.param("typst", marks=pytest.mark.skipif(not typst_engine.available(), reason="typst is not installed")),
]
#: Where to_node lies, seen from from_node.
WAYS = {"right": (4, 0), "left": (-4, 0), "up": (0, 4), "down": (0, -4)}


def ink(engine, way, component="battery", **branch):
    """The figure as a black (True) and white array, turned so that the branch runs from left to right."""
    spec = {
        "nodes": [{"id": "A", "coords": [0, 0]}, {"id": "B", "coords": WAYS[way]}],
        "branches": [{"from_node": "A", "to_node": "B", "component": component, **branch}],
    }
    image = Image.open(io.BytesIO(rc.draw("circuit", spec, engine=engine).png(dpi=300))).convert("L")
    black = np.asarray(image) < 128
    black = np.rot90(black, {"right": 0, "down": 1, "left": 2, "up": 3}[way])
    columns = np.flatnonzero(black.any(axis=0))
    return black[:, columns[0]:columns[-1] + 1]


@pytest.mark.parametrize("engine", ENGINES)
@pytest.mark.parametrize("way", WAYS)
def test_the_long_plate_of_a_battery_is_at_to_node(engine, way):
    """The long thin plate is the + pole, the short thick one the - pole."""
    height = ink(engine, way).sum(axis=0)
    long_plate = np.flatnonzero(height > 0.8 * height.max())
    short_plate = np.flatnonzero((height > 0.4 * height.max()) & (height < 0.6 * height.max()))
    assert len(short_plate) > 2 * len(long_plate) > 0
    assert long_plate.min() > short_plate.max()


@pytest.mark.parametrize("engine", ENGINES)
@pytest.mark.parametrize("component", ["battery", "ac_generator", "resistor"])
@pytest.mark.parametrize("direction", ["forward", "backward"])
def test_a_current_arrow_goes_the_way_asked(engine, component, direction):
    """'forward' goes to to_node on a source as on a receiver, so the current leaves a battery by its + pole."""
    black = ink(engine, "right", component, current={"label": "i", "direction": direction})
    wire = np.flatnonzero(black[:, 3]).max()               # the bare wire at the left end
    under = black[wire + 1:].sum(axis=0)                   # the lower half of the arrow; its name is above
    if direction == "backward":
        under = under[::-1]
    width = len(under)
    ahead, behind = under[int(0.67 * width):], under[:int(0.33 * width)]
    arrow = np.flatnonzero(ahead)
    assert len(arrow) > 10 and not behind.any()            # on the side it goes to, and only there
    head = ahead[arrow[0]:arrow[-1] + 1]
    half = len(head) // 2
    assert head[:half].sum() > 1.5 * head[-half:].sum()    # wide at the back, a point in front


def test_the_voltage_arrow_of_a_battery_points_to_its_plus_pole():
    spec = {
        "nodes": [{"id": "A", "coords": [0, 0]}, {"id": "B", "coords": [4, 0]}],
        "branches": [{"from_node": "A", "to_node": "B", "component": "battery", "voltage": {"label": "E"}}],
    }
    assert "to[battery2, invert, v={$E$}]" in rc.draw("circuit", spec).tikz
