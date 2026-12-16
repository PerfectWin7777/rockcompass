"""Classes, circular statistics, scales and statements of the ``rose_diagram`` tool."""

import math

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.rose_diagram.engine import classes, nice_step, radius_of, scale_max
from rockcompass.tools.rose_diagram.schema import RoseSpec


def spec(**data):
    return RoseSpec.model_validate(data)


def facts(**data):
    return rc.draw("rose_diagram", data).facts


def test_axial_classes():
    res = classes(spec(values=[5, 15, 185, 195, 30, "N40E", 179.9, 180]))
    counts = [c.count for c in res.classes]
    assert len(counts) == 18
    assert counts[0] == 3  # 5, 185 and 180 (that is 0)
    assert counts[1] == 2  # 15 and 195
    assert counts[3] == 1 and counts[4] == 1 and counts[17] == 1
    assert sum(c.percent for c in res.classes) == pytest.approx(100)


def test_oriented_classes():
    res = classes(spec(values=[5, 185, 350, 359.9], axial=False, bin_width=30))
    assert len(res.classes) == 12
    assert [c.count for c in res.classes][0] == 1 and res.classes[6].count == 1 and res.classes[11].count == 2


def test_weights():
    f = facts(values=[30, 32, 120], weights=[2.0, 1.0, 0.5], bin_width=10)
    c = {cl["from"]: cl for cl in f["classes"]}
    assert c[30]["count"] == 3 and c[120]["count"] == 0.5
    assert c[30]["percent"] == pytest.approx(100 * 3 / 3.5, abs=0.01)
    assert f["total_weight"] == 3.5


def test_modal_and_mean():
    f = facts(values=[32, 35, 38, 33, 120, 125])
    assert f["modal_class"] == ["030-040"]
    assert f["n"] == 6


def test_axial_mean_wraps_around_north():
    f = facts(values=[175, 5, 178, 2])
    assert min(f["mean_direction"], 180 - f["mean_direction"]) < 1e-6
    assert f["mean_resultant_length"] == pytest.approx((math.cos(math.radians(10)) + math.cos(math.radians(4)))
                                                       / 2, abs=1e-3)


def test_oriented_mean_wraps_around_north():
    f = facts(values=[350, 10], axial=False)
    assert f["mean_direction"] in (0.0, 360.0)
    assert f["mean_resultant_length"] == pytest.approx(math.cos(math.radians(10)), abs=1e-3)


def test_identical_and_opposed_directions():
    assert facts(values=[40, 40, 40])["mean_resultant_length"] == 1
    f = facts(values=[0, 90], axial=True)
    assert f["mean_resultant_length"] == 0 and f["mean_direction"] is None
    # for axes, 040 and 220 are the same direction
    assert facts(values=[40, 220])["mean_resultant_length"] == 1


def test_scale():
    assert nice_step(34.7) == 10
    assert nice_step(3) == 1
    assert nice_step(0.9) == 0.25
    outer, circles = scale_max(spec(values=[30] * 3 + [120], unit="count"), classes(spec(values=[30] * 3 + [120])))
    assert outer >= 3 and circles[-1] == outer
    assert radius_of(25, 100, 4, "area") == pytest.approx(2)
    assert radius_of(25, 100, 4, "linear") == pytest.approx(1)


def test_drawing():
    fig = rc.draw("rose_diagram", {"values": [30, 32, 35, 120], "title": "Joints", "show": {"values": True}})
    t = fig.tikz
    assert t.count("arc[") == 4  # two classes, each drawn twice for axes
    assert "Joints" in t and "030--040" in t and r"\%" in t
    t = rc.draw("rose_diagram", {"values": [30, 32, 35, 120], "axial": False}).tikz
    assert t.count("arc[") == 2 and "Stealth" in t


def test_statement():
    data = {"values": [30, 32, 35, 120, 125], "label": "Joint strikes"}
    statement = rc.draw("rose_diagram", dict(data, statement=True))
    assert "arc[" not in statement.tikz
    assert r"\rule{1.6cm}" in statement.tikz and "030, 032, 035, 120, 125" in statement.tikz
    assert statement.facts == rc.draw("rose_diagram", data).facts


def test_validation():
    with pytest.raises(SpecError, match="weights"):
        rc.draw("rose_diagram", {"values": [30, 40], "weights": [1]})
    with pytest.raises(SpecError):
        rc.draw("rose_diagram", {"values": ["E30N"]})
    with pytest.raises(SpecError):
        rc.draw("rose_diagram", {"values": [30], "bin_width": 7})
    with pytest.raises(SpecError):
        rc.draw("rose_diagram", {"values": []})


def test_aliases():
    f = rc.draw("fracture_rose", {"strikes": ["N30E", "N35E"], "class_width": 20, "bidirectional": True,
                                  "scale": "equal_area", "unit": "counts"}).facts
    assert f["bin_width"] == 20 and f["modal_class"] == ["020-040"]
