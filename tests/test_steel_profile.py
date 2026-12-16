"""Catalogue, computed properties, drawing options and validation of the ``steel_profile`` tool."""

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.steel_profile.catalog import ANGLES, HEA, HEB, IPE, UPN, parse


def facts(spec):
    return rc.draw("steel_profile", spec).facts


@pytest.mark.parametrize("table,prefix", [(IPE, "IPE"), (HEA, "HEA"), (HEB, "HEB"), (UPN, "UPN")])
def test_computed_mass_matches_the_tables(table, prefix):
    for size in table:
        p = parse(f"{prefix} {size}")
        assert p.properties()["mass_kg_m"] == pytest.approx(p.ref_mass, rel=0.03), p.designation


def test_angles_match_the_tables():
    for a, t in ANGLES:
        p = parse(f"L {a}x{a}x{t}")
        assert p.properties()["mass_kg_m"] == pytest.approx(p.ref_mass, rel=0.03), p.designation


@pytest.mark.parametrize("name,A,Iy,Iz,Wy", [
    ("IPE 300", 53.8, 8356, 603.8, 557),
    ("HEA 200", 53.8, 3692, 1336, 389),
    ("HEB 200", 78.1, 5696, 2003, 570),
    ("UPN 200", 32.2, 1910, 148, 191),
])
def test_published_section_properties(name, A, Iy, Iz, Wy):
    s = facts({"profiles": [name]})["sections"][name]
    assert s["area_cm2"] == pytest.approx(A, rel=0.02)
    assert s["Iy_cm4"] == pytest.approx(Iy, rel=0.025)
    assert s["Iz_cm4"] == pytest.approx(Iz, rel=0.03)
    assert s["Wel_y_cm3"] == pytest.approx(Wy, rel=0.025)


def test_channel_centroid_and_angle_principal_axes():
    f = facts({"profiles": ["UPN 200", "L 50x50x5"]})["sections"]
    assert f["UPN 200"]["centroid_from_back_mm"] == pytest.approx(20.1, abs=0.5)
    angle = f["L 50×50×5"]
    assert angle["centroid_from_back_mm"] == pytest.approx(14.0, abs=0.2)
    assert angle["Iy_cm4"] == pytest.approx(angle["Iz_cm4"])
    assert angle["Iu_cm4"] == pytest.approx(17.4, rel=0.02)
    assert angle["Iv_cm4"] == pytest.approx(4.54, rel=0.03)
    q = parse("L 50x5").properties()
    assert q["Iu_mm4"] + q["Iv_mm4"] == pytest.approx(q["Iy_mm4"] + q["Iz_mm4"], rel=1e-9)


def test_i_sections_are_symmetric():
    q = parse("IPE 300").properties()
    assert q["xg_mm"] == pytest.approx(75) and q["yg_mm"] == pytest.approx(150)
    assert abs(q["Iyz_mm4"]) < 1e-3 * q["Iy_mm4"]


@pytest.mark.parametrize("text,expected", [
    ("ipe300", "IPE 300"), ("HE 200 A", "HEA 200"), ("he200b", "HEB 200"),
    ("L 50x5", "L 50×50×5"), ("L 50*50*5", "L 50×50×5"), ("angle 60x60x6", "L 60×60×6"),
])
def test_designations_are_normalised(text, expected):
    assert parse(text).designation == expected


@pytest.mark.parametrize("bad", ["IPE 310", "HEB 400", "L 50x30x5", "W 12x26", "", "L 55x5"])
def test_unknown_sections_are_refused(bad):
    with pytest.raises(SpecError, match="catalogue|profiles"):
        rc.draw("steel_profile", {"profiles": [bad]})


def test_limits_and_unknown_fields():
    with pytest.raises(SpecError):
        rc.draw("steel_profile", {"profiles": ["IPE 100"] * 5})
    with pytest.raises(SpecError):
        rc.draw("steel_profile", {"profiles": []})
    with pytest.raises(SpecError):
        rc.draw("steel_profile", {"profiles": ["IPE 100"], "colour": "red"})
    with pytest.raises(SpecError):
        rc.draw("steel_profile", {"profiles": ["IPE 100"], "title": "50% off"})


def test_drawing_options():
    plain = rc.draw("steel_profile", {"profiles": ["IPE 300"]}).tikz
    assert "Cross-sections, dimensions in mm" in plain and "Scale 1/" in plain
    assert "{300}" in plain and "{150}" in plain and "I_y" not in plain
    full = rc.draw("steel_profile", {"profiles": ["IPE 300"],
                                      "show": {"properties": True, "radii": True}}).tikz
    assert "I_y" in full and "W_{el,y}" in full and "r = 15" in full
    blank = rc.draw("steel_profile", {"profiles": ["UPN 200"],
                                       "show": {"dimensions": False, "axes": False, "centroid": False}}).tikz
    assert "{200}" not in blank and "$y$" not in blank and "e_y" not in blank
    assert "Cross-sections}" in blank


def test_angle_principal_axes_and_decimal_comma():
    t = rc.draw("steel_profile", {"profiles": ["L 60x60x6"], "decimal_sign": ",",
                                   "show": {"principal_axes": True, "properties": True}}).tikz
    assert "$u$" in t and "$v$" in t
    assert "{,}" in t and "e = 16{,}9" in t


def test_small_section_gets_its_own_scale():
    t = rc.draw("steel_profile", {"profiles": ["HEA 500", "L 20x20x3"]}).tikz
    assert "(scale 1/" in t


def test_aliases():
    assert rc.draw("steel_section", {"profiles": ["IPE 80"]}).facts["sections"]["IPE 80"]["series"] == "IPE"
