"""Positions, years, label layout, statements and validation of the ``timeline`` tool."""

import json
from itertools import combinations
from pathlib import Path

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.timeline.engine import choose_step, event_year, layout, year_text, years_between
from rockcompass.tools.timeline.schema import TimelineSpec

EXAMPLES = Path(rc.__file__).parent / "tools" / "timeline" / "examples"


def example(name):
    return json.loads((EXAMPLES / f"{name}.json").read_text())


def spec(**data):
    return TimelineSpec(**data)


def test_positions_to_scale():
    s = spec(start=1900, end=2000, events=[{"year": 1925, "title": "a"}, {"year": 2000, "title": "b"}])
    lay = layout(s)
    assert lay.scale == pytest.approx(0.16)                       # 16 cm for 100 years
    assert sorted(b.x for b in lay.events) == pytest.approx([4.0, 16.0])
    assert lay.step == 10 and lay.ticks[0] == 1900 and lay.ticks[-1] == 2000


def test_exact_dates():
    s = spec(start=1944, end=1946, events=[{"date": "1945-05-08", "title": "a"}, {"date": "1945-01", "title": "b"},
                                            {"year": "1945", "title": "c"}])
    years = [event_year(e) for e in s.events]
    assert years[0] == pytest.approx(1945 + (128 - 0.5) / 365)   # 8 May is the 128th day
    assert years[1] == pytest.approx(1945 + 0.5 / 12)
    assert years[2] == 1945
    f = rc.draw("timeline", s.model_dump()).facts
    assert [e["date"] for e in f["events"]] == ["1945", "January 1945", "8 May 1945"]


@pytest.mark.parametrize("span, step", [(30, 5), (100, 10), (1400, 200), (12025, 2000), (20, 2), (8, 1)])
def test_round_steps(span, step):
    assert choose_step(span, 16) == step


def test_years_before_the_common_era():
    assert year_text(-753, "bc_ad") == "753 BC"
    assert year_text(-753, "bce_ce") == "753 BCE"
    assert year_text(-753, "signed") == "-753"
    assert year_text(476, "bc_ad") == "476"
    assert years_between(-1, 1, "bc_ad") == 1                     # no year 0
    assert years_between(-1, 1, "signed") == 2
    f = rc.draw("timeline", example("ancient_rome_bc")).facts
    empire = f["periods"][2]
    assert (empire["start"], empire["end"], empire["duration_years"]) == ("27 BC", "476", 502)
    assert f["years_between_events"][0] == {"from": 1, "to": 2, "years": 244}
    assert "753 BC" in rc.draw("timeline", example("ancient_rome_bc")).tikz
    assert "$-$500" in rc.draw("timeline", {"start": -500, "end": 0, "era": "signed",
                                            "events": [{"year": -400, "title": "x"}]}).tikz


def _labels_clear(s: TimelineSpec):
    lay = layout(s)
    for a, b in combinations(lay.events, 2):
        if a.side == b.side and a.tier == b.tier:
            assert a.x + a.width / 2 <= b.x - b.width / 2 or b.x + b.width / 2 <= a.x - a.width / 2
    crossings = 0
    for a in lay.events:
        for b in lay.events:
            if a is not b and a.side == b.side and b.tier < a.tier and abs(a.x - b.x) < b.width / 2:
                crossings += 1
    return crossings


@pytest.mark.parametrize("name", ["cold_war_dates", "ancient_rome_bc", "french_revolution_days",
                                  "great_periods_bce_ce"])
def test_labels_never_overlap(name):
    assert _labels_clear(TimelineSpec(**example(name))) == 0


def test_crowded_labels_still_apart():
    events = [{"year": 1960 + i * 0.3, "title": f"Event number {i}"} for i in range(12)]
    s = spec(start=1955, end=1970, events=events)
    _labels_clear(s)                                              # same-tier overlaps are never allowed
    assert len({(b.side, b.tier) for b in layout(s).events}) >= 6


def test_overlapping_periods_go_on_two_rows():
    s = spec(start=1930, end=2000, periods=[{"name": "Second World War", "start": 1939, "end": 1945},
                                            {"name": "Cold War", "start": 1947, "end": 1991},
                                            {"name": "Korean War", "start": 1950, "end": 1953}])
    rows = {s.periods[b.index].name: b.row for b in layout(s).periods}
    assert rows == {"Second World War": 0, "Cold War": 0, "Korean War": 1}


def test_clipped_period_has_an_arrow():
    data = example("cold_war_dates")
    lay = layout(TimelineSpec(**data))
    cold = next(b for b in lay.periods if data["periods"][b.index]["name"] == "Cold War")
    assert cold.clipped_right and not cold.clipped_left and cold.x1 == pytest.approx(16)


def test_narrow_periods_go_to_the_legend():
    tikz = rc.draw("timeline", example("great_periods_bce_ce")).tikz
    assert "Early modern period (1492--1789)" in tikz and r"\textbf{4} Early modern" in tikz


def test_statement_and_solution():
    solution = rc.draw("timeline", example("ancient_rome_bc"))
    statement = rc.draw("timeline", example("ancient_rome_statement"))
    assert "Caesar assassinated" in solution.tikz and "Caesar assassinated" not in statement.tikz
    assert "Republic" not in statement.tikz and r"\textbf{(4)}" in statement.tikz
    assert "44 BC" not in statement.tikz
    assert statement.facts["events"] == solution.facts["events"]          # the answers stay in the facts
    names = rc.draw("timeline", example("african_independence_name_events")).tikz
    assert "6 March 1957" in names and "Ghana" not in names
    bare = rc.draw("timeline", dict(example("ancient_rome_bc"), show={"graduations": False})).tikz
    assert "800 BC" not in bare


def test_unsafe_text_is_escaped():
    tikz = rc.draw("timeline", {"start": 1900, "end": 1910, "title": "Costs & 100% #1",
                                "events": [{"year": 1905, "title": "a_b {c} $d$"}]}).tikz
    assert r"\&" in tikz and r"100\%" in tikz and r"\#1" in tikz and r"a\_b" in tikz


def test_aliases():
    f = rc.draw("historical_timeline", {"start_year": 1935, "end_year": 1965, "step_years": 10,
                                         "periods": [{"name": "War", "start_year": 1939, "end_year": 1945,
                                                      "color": "bleu"}],
                                         "events": [{"year": 1945, "label": "End", "position": "top"}]}).facts
    assert f["axis"]["step_years"] == 10
    assert rc.get_tool("frise") is rc.get_tool("timeline")


@pytest.mark.parametrize("data, message", [
    ({"start": 1950, "end": 1940, "events": [{"year": 1945, "title": "a"}]}, "before it starts"),
    ({"start": 1940, "end": 1950, "events": [{"year": 1960, "title": "a"}]}, "outside the axis"),
    ({"start": 1940, "end": 1950, "periods": [{"name": "p", "start": 1960, "end": 1970}]}, "outside the axis"),
    ({"start": 1940, "end": 1950, "periods": [{"name": "p", "start": 1946, "end": 1944}]}, "ends"),
    ({"start": 1940, "end": 1950, "events": [{"date": "1945-02-30", "title": "a"}]}, "does not exist"),
    ({"start": 1940, "end": 1950, "events": [{"date": "1945-13", "title": "a"}]}, "month"),
    ({"start": 1940, "end": 1950, "events": [{"date": "May 1945", "title": "a"}]}, "YYYY"),
    ({"start": 1940, "end": 1950, "events": [{"title": "a"}]}, "either a year or a date"),
    ({"start": 1940, "end": 1950, "events": [{"year": 1945, "date": "1945", "title": "a"}]}, "either"),
    ({"start": 1940, "end": 1950}, "at least one event"),
    ({"start": 1940, "end": 1950, "events": [{"year": 1945, "title": "a", "color": "pink"}]}, "colour"),
    ({"start": 1940, "end": 1950, "events": [{"year": 1945 + i / 10, "title": "a"} for i in range(25)]},
     "too many events"),
    ({"start": 1000, "end": 2000, "step": 10, "events": [{"year": 1945, "title": "a"}]}, "graduations"),
    ({"start": 1940, "end": 1950, "events": [{"year": 1945, "title": "a"}], "zoom": 2}, "zoom"),
])
def test_validation(data, message):
    with pytest.raises(SpecError, match=message):
        rc.draw("timeline", data)


def test_examples_render():
    names = rc.examples("timeline")
    assert len(names) >= 6
    for name in names:
        fig = rc.draw("timeline", example(name))
        assert fig.tikz.strip() and fig.facts["axis"]["step_years"] > 0
