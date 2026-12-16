"""Totals, dry months and Koppen-Geiger types of the ``climate_chart`` tool."""

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.climate_chart.engine import koppen, runs

PARIS_T = [5.0, 5.6, 8.8, 11.5, 15.2, 18.3, 20.5, 20.3, 16.9, 13.0, 8.3, 5.5]
PARIS_P = [51, 41, 48, 52, 63, 50, 62, 53, 48, 62, 51, 58]
MARSEILLE_T = [7.3, 8.3, 11.1, 13.9, 17.8, 21.7, 24.6, 24.2, 20.6, 16.5, 11.3, 8.1]
MARSEILLE_P = [53, 32, 33, 55, 41, 23, 8, 26, 63, 79, 63, 50]
DOUALA_T = [27.0, 27.4, 27.2, 26.9, 26.6, 25.7, 24.6, 24.6, 25.2, 25.6, 26.3, 26.8]
DOUALA_P = [51, 77, 191, 233, 326, 416, 695, 712, 597, 423, 140, 56]


def facts(**data):
    return rc.draw("climate_chart", data).facts


def test_totals_and_extremes():
    f = facts(temperature=PARIS_T, precipitation=PARIS_P)
    assert f["mean_temperature"] == pytest.approx(12.4, abs=0.05)
    assert f["annual_precipitation"] == 639
    assert f["annual_range"] == pytest.approx(15.5)
    assert f["warmest_month"] == "July" and f["coldest_month"] == "January"
    assert f["wettest_month"] == "May" and f["driest_month"] == "February"


def test_dry_months_follow_p_below_2t():
    f = facts(temperature=MARSEILLE_T, precipitation=MARSEILLE_P)
    assert f["dry_months"] == ["June", "July", "August"]
    assert f["dry_seasons"] == [["June", "August"]]
    assert facts(temperature=PARIS_T, precipitation=PARIS_P)["dry_month_count"] == 0


def test_ratio_changes_the_dry_months():
    f = facts(temperature=MARSEILLE_T, precipitation=MARSEILLE_P, ratio=3)
    assert "May" in f["dry_months"] and "June" in f["dry_months"]


def test_dry_season_wraps_round_the_year():
    assert runs([0, 1, 10, 11]) == [[10, 11, 0, 1]]
    assert runs([3, 4, 7]) == [[3, 4], [7]]
    assert runs(list(range(12))) == [list(range(12))]
    assert runs([]) == []
    f = facts(temperature=[26.4, 28.9, 31.9, 32.9, 30.6, 27.8, 26.3, 25.9, 26.3, 27.4, 27.6, 26.4],
              precipitation=[0, 0, 3, 30, 110, 155, 190, 240, 190, 60, 2, 0])
    assert f["dry_seasons"] == [["November", "April"]]


@pytest.mark.parametrize("T,P,lat,code", [
    (PARIS_T, PARIS_P, 48.8, "Cfb"),
    (MARSEILLE_T, MARSEILLE_P, 43.3, "Csa"),
    (DOUALA_T, DOUALA_P, 4.0, "Am"),
    ([24.4, 25.0, 24.7, 24.4, 24.0, 23.2, 22.3, 22.4, 22.9, 23.0, 23.8, 24.1],
     [16, 46, 136, 176, 200, 152, 63, 87, 215, 293, 122, 23], 3.9, "Aw"),
    ([26.5] * 12, [250, 240, 300, 280, 250, 180, 170, 160, 220, 260, 240, 260], 1.3, "Af"),
    ([14.0, 15.2, 17.5, 21.3, 24.8, 27.4, 28.0, 28.0, 26.3, 23.9, 19.4, 15.6],
     [5, 4, 4, 1, 0, 0, 0, 0, 0, 1, 3, 6], 30.1, "BWh"),
    ([25.3, 27.9, 31.4, 33.4, 31.6, 28.6, 26.6, 25.8, 26.5, 27.6, 26.9, 25.3],
     [0, 0, 3, 22, 66, 117, 193, 250, 140, 33, 1, 0], 10.6, "BSh"),
    ([-6.2, -5.9, -0.7, 6.9, 13.4, 17.2, 19.2, 17.0, 11.3, 5.4, -0.4, -4.4],
     [53, 44, 39, 37, 61, 78, 84, 78, 66, 71, 55, 52], 55.8, "Dfb"),
    ([23.0, 22.9, 21.7, 19.1, 16.3, 13.9, 13.0, 14.1, 16.4, 18.5, 20.3, 22.0],
     [101, 118, 130, 127, 123, 130, 98, 80, 69, 77, 84, 77], -33.9, "Cfa"),
    ([-38.6, -35.5, -22.0, -7.5, 5.7, 15.5, 18.7, 14.8, 6.3, -7.8, -27.0, -36.4],
     [4, 3, 3, 7, 16, 36, 43, 39, 22, 15, 12, 9], 62.0, "Dwd"),
    ([-28.0, -28.5, -25.0, -16.0, -5.0, 1.5, 4.5, 3.0, -3.0, -12.0, -21.0, -25.0],
     [15, 15, 18, 15, 12, 14, 22, 25, 25, 25, 18, 15], 70.0, "ET"),
    ([-30.0] * 6 + [-20.0] * 6, [5] * 12, -80.0, "EF"),
])
def test_koppen_types(T, P, lat, code):
    f = facts(temperature=T, precipitation=P, latitude=lat)
    assert f["koppen"] == code
    assert f["koppen_name"]


def test_hemisphere_from_latitude_and_by_default():
    assert facts(temperature=PARIS_T, precipitation=PARIS_P)["hemisphere"] == "north"
    assert facts(temperature=PARIS_T, precipitation=PARIS_P, latitude=-10)["hemisphere"] == "south"
    assert facts(temperature=PARIS_T, precipitation=PARIS_P, hemisphere="south")["hemisphere"] == "south"
    southern = [23.0, 22.9, 21.7, 19.1, 16.3, 13.9, 13.0, 14.1, 16.4, 18.5, 20.3, 22.0]
    assert facts(temperature=southern, precipitation=PARIS_P)["hemisphere"] == "south"


def test_summer_rain_raises_the_arid_threshold():
    # 500 mm all in summer is semi-arid at 25 degrees C, the same rain all in winter is not
    T = [25.0] * 12
    summer = [0, 0, 0, 0, 50, 100, 150, 150, 50, 0, 0, 0]
    winter = [100, 100, 50, 0, 0, 0, 0, 0, 0, 0, 100, 150]
    assert koppen(T, summer, "north").startswith("B")
    assert not koppen(T, winter, "north").startswith("B")


def test_drawing_has_bars_curve_and_summary():
    tikz = rc.draw("climate_chart", {"station": "Paris", "temperature": PARIS_T, "precipitation": PARIS_P}).tikz
    assert "rectangle" in tikz and "Precipitation P (mm)" in tikz
    assert r"K\"oppen Cfb" in tikz
    assert "639" in tikz


def test_line_style_fills_dry_and_wet_areas():
    tikz = rc.draw("climate_chart", {"temperature": MARSEILLE_T, "precipitation": MARSEILLE_P,
                                     "precipitation_style": "line"}).tikz
    assert r"\fill[orange!25]" in tikz and r"\fill[blue!10]" in tikz


def test_compression_above_100_mm():
    tikz = rc.draw("climate_chart", {"temperature": DOUALA_T, "precipitation": DOUALA_P}).tikz
    assert "reduced 10 times" in tikz
    plain = rc.draw("climate_chart", {"temperature": DOUALA_T, "precipitation": DOUALA_P, "compress": "none"}).tikz
    assert "reduced 10 times" not in plain
    paris = rc.draw("climate_chart", {"temperature": PARIS_T, "precipitation": PARIS_P}).tikz
    assert "reduced 10 times" not in paris


def test_start_month_rotates_the_axis():
    tikz = rc.draw("climate_chart", {"temperature": PARIS_T, "precipitation": PARIS_P, "start_month": 7,
                                     "month_labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug",
                                                      "Sep", "Oct", "Nov", "Dec"]}).tikz
    assert tikz.index("{Jul}") < tikz.index("{Jan}")


def test_statement_has_axes_and_table_but_no_data():
    tikz = rc.draw("climate_chart", {"temperature": PARIS_T, "precipitation": PARIS_P, "statement": True}).tikz
    assert "tabular" in tikz and "Precipitation P (mm)" in tikz
    assert "circle (1.7pt)" not in tikz and "Koppen" not in tikz and r"K\"oppen" not in tikz


def test_negative_temperatures_and_min_max_band():
    T = [-6.2, -5.9, -0.7, 6.9, 13.4, 17.2, 19.2, 17.0, 11.3, 5.4, -0.4, -4.4]
    tikz = rc.draw("climate_chart", {"temperature": T, "precipitation": [50] * 12,
                                     "t_min": [t - 4 for t in T], "t_max": [t + 4 for t in T]}).tikz
    assert "{-10}" in tikz and "T min" in tikz


def test_aliases_and_month_objects():
    f = facts(T=PARIS_T, rainfall=PARIS_P, city="Paris")
    assert f["station"] == "Paris"
    f2 = facts(months=[{"T": t, "P": p} for t, p in zip(PARIS_T, PARIS_P)])
    assert f2["annual_precipitation"] == 639
    assert rc.draw("climatogram", {"T": PARIS_T, "P": PARIS_P}).facts["koppen"] == "Cfb"
    assert rc.draw("diagramme_ombrothermique", {"T": PARIS_T, "P": PARIS_P}).facts["koppen"] == "Cfb"


@pytest.mark.parametrize("bad", [
    {"temperature": PARIS_T[:11], "precipitation": PARIS_P},
    {"temperature": PARIS_T, "precipitation": PARIS_P[:-1] + [-3]},
    {"temperature": PARIS_T[:-1] + [80], "precipitation": PARIS_P},
    {"temperature": PARIS_T, "precipitation": PARIS_P, "t_min": [10] * 12, "t_max": [5] * 12},
    {"temperature": PARIS_T, "precipitation": PARIS_P, "ratio": 0},
    {"temperature": PARIS_T, "precipitation": PARIS_P, "start_month": 13},
    {"temperature": PARIS_T, "precipitation": PARIS_P, "colour": "red"},
])
def test_validation(bad):
    with pytest.raises(SpecError):
        rc.draw("climate_chart", bad)
