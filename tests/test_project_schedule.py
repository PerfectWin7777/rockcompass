"""Scheduling, networks and drawing of the ``project_schedule`` tool, checked against hand calculations."""

import json
from pathlib import Path

import pytest

import rockcompass as rc
from rockcompass.errors import SpecError
from rockcompass.tools.project_schedule.schema import parse_predecessors

EXAMPLES = Path(rc.__file__).parent / "tools" / "project_schedule" / "examples"


def example(name):
    return json.loads((EXAMPLES / f"{name}.json").read_text())


SITE = example("site_pert_statement")["tasks"]


def draw(**spec):
    spec.setdefault("tasks", SITE)
    return rc.draw("project_schedule", spec)


def test_site_dates_by_hand():
    f = draw().facts
    assert f["total_duration"] == 20
    expected = {  # earliest start, latest start, total float, free float
        "A": (0, 0, 0, 0), "B": (2, 2, 0, 0), "C": (2, 5, 3, 3), "D": (6, 6, 0, 0), "E": (6, 12, 6, 2),
        "F": (11, 11, 0, 0), "G": (11, 15, 4, 4), "H": (15, 15, 0, 0), "I": (18, 18, 0, 0),
    }
    for task, (es, ls, tf, ff) in expected.items():
        d = f["dates"][task]
        assert (d["earliest_start"], d["latest_start"], d["total_float"], d["free_float"]) == (es, ls, tf, ff), task
        assert d["latest_finish"] - d["latest_start"] == d["earliest_finish"] - d["earliest_start"]
    assert f["critical_tasks"] == ["A", "B", "D", "F", "H", "I"]
    assert f["critical_paths"] == [["A", "B", "D", "F", "H", "I"]]


def test_ranks_by_hand():
    assert draw().facts["ranks"] == {"1": ["A"], "2": ["B", "C"], "3": ["D", "E"], "4": ["F", "G"], "5": ["H"],
                                     "6": ["I"]}


def test_two_critical_paths():
    f = draw(tasks=[{"id": "A", "duration": 3}, {"id": "B", "duration": 3},
                    {"id": "C", "duration": 1, "predecessors": "A, B"}]).facts
    assert f["total_duration"] == 4
    assert sorted(f["critical_paths"]) == [["A", "C"], ["B", "C"]]


def test_pert_events_and_dummies():
    f = draw(figure="pert").facts
    assert f["events"] == 9
    assert f["dummy_tasks"] == 2           # D -> F beside C, and D -> G beside E


@pytest.mark.parametrize("tasks, events, dummies", [
    # two tasks with the same start and end: one dummy keeps them apart
    ([{"id": "A", "duration": 2}, {"id": "B", "duration": 3},
      {"id": "C", "duration": 1, "predecessors": "A, B"}], 4, 1),
    # the classic case: C after A, D after A and B
    ([{"id": "A", "duration": 2}, {"id": "B", "duration": 3},
      {"id": "C", "duration": 1, "predecessors": "A"}, {"id": "D", "duration": 1, "predecessors": "A, B"}], 4, 1),
    # a plain chain needs none
    ([{"id": "A", "duration": 2}, {"id": "B", "duration": 3, "predecessors": "A"}], 3, 0),
])
def test_pert_dummies(tasks, events, dummies):
    f = draw(tasks=tasks, figure="pert").facts
    assert (f["events"], f["dummy_tasks"]) == (events, dummies)


def test_pert_statement_and_solution():
    statement = draw(figure="pert").tikz
    solution = draw(figure="pert", solution=True).tikz
    assert "line width=1.6pt" not in statement and "line width=1.6pt" in solution
    assert "earliest date" not in statement and "earliest date" in solution
    assert "dashed" in statement                                    # dummy tasks are always drawn
    assert "A\\,(2)" in statement
    assert "A\\,(2)" not in draw(figure="pert", show={"durations": False}).tikz


def test_workload_by_hand():
    f = draw(figure="workload", solution=True).facts
    assert f["workload"] == [3, 3, 6, 6, 6, 6, 11, 11, 10, 6, 6, 9, 9, 9, 5, 3, 3, 3, 2, 2]
    assert f["peak_workers"] == 11
    latest = draw(figure="workload", gantt_schedule="latest").facts["workload"]
    assert len(latest) == 20 and sum(latest) == sum(f["workload"])     # same work, moved in time
    assert latest[5:8] == [6, 7, 7]                                      # B with C, then C with D


def test_workload_needs_workers():
    tasks = [{"id": "A", "duration": 2}, {"id": "B", "duration": 1, "predecessors": "A"}]
    with pytest.raises(SpecError, match="workers"):
        draw(tasks=tasks, figure="workload")


def test_calendar_skips_weekends():
    f = draw(figure="gantt", calendar={"start": "2027-01-25"}).facts
    assert (f["start_date"], f["end_date"]) == ("2027-01-25", "2027-02-19")   # 20 working days, Monday to Friday
    six = draw(figure="gantt", calendar={"start": "2027-01-25", "working_days": "lun mar mer jeu ven sam"}).facts
    assert six["end_date"] == "2027-02-16"
    tikz = draw(figure="gantt", calendar={"start": "2027-01-25"}).tikz
    assert "January 2027" in tikz and "February 2027" in tikz


def test_gantt_statement_and_solution():
    blank = draw(figure="gantt", show={"bars": False}).tikz
    solution = draw(figure="gantt", solution=True).tikz
    assert "black!80" not in blank and "gray!45" not in blank and "Days" in blank
    assert solution.count(r"\fill[black!80] (") == 7                     # six critical tasks and the legend
    assert "total float" in solution and solution.count("dashed, line width=0.6pt") == 3
    latest = draw(figure="gantt", solution=True, gantt_schedule="latest").tikz
    assert "total float" not in latest


def test_tables():
    statement = draw(figure="precedence_table").tikz
    assert "C, D" in statement and "--" in statement and r"\textbf{Workers}" in statement
    assert "\n2 & B" not in statement
    solution = draw(figure="precedence_table", solution=True, show={"labels": True}).tikz
    assert "2 & B & Earthworks & A & 4 & 5" in solution
    assert "Rank" not in draw(figure="precedence_table", rank_column=False).tikz
    ranks = draw(figure="ranks_table").tikz
    assert r"\rule" in ranks and r"6\textsuperscript{th}" in ranks
    assert "B, C" in draw(figure="ranks_table", solution=True).tikz


def test_mpm_comma_and_start_end():
    tikz = rc.draw("project_schedule", example("house_mpm_weeks_comma")).tikz
    assert "Start" in tikz and "End" in tikz
    assert "{3,5}" in tikz and "{9,5}" in tikz
    assert "{3.5}" not in tikz


def test_unsafe_labels_compile_safely():
    tasks = [{"id": "A", "duration": 1, "label": "50% & $cost_1 #2"}, {"id": "B", "duration": 1, "predecessors": "A"}]
    tikz = draw(tasks=tasks, figure="gantt", show={"labels": True}).tikz
    assert "50\\%" in tikz and "\\&" in tikz and "\\#" in tikz


@pytest.mark.parametrize("value, expected", [
    ("A-B", ["A", "B"]), ("A, B", ["A", "B"]), (["A", "B"], ["A", "B"]), ("A;B", ["A", "B"]),
    ("-", []), ("none", []), ("n\u00e9ant", []), ("T1 T2", ["T1", "T2"]),
])
def test_predecessors_parsing(value, expected):
    assert parse_predecessors(value) == expected


def test_aliases():
    spec = rc.draw("project_schedule", {"tasks": SITE, "figure": "aoa", "duration_unit": "jours"})
    assert spec.facts["unit"] == "days" and "events" in spec.facts
    g = draw(figure="gantt_chart", gantt_schedule="au_plus_tard", show={"margins": True})
    assert "Tasks" in g.tikz
    assert rc.draw("gantt", {"tasks": SITE}).facts["total_duration"] == 20


@pytest.mark.parametrize("spec, message", [
    ({"tasks": [{"id": "A", "duration": 1}, {"id": "A", "duration": 2}]}, "duplicate"),
    ({"tasks": [{"id": "A", "duration": 1}, {"id": "B", "duration": 2, "predecessors": "Z"}]}, "unknown predecessors"),
    ({"tasks": [{"id": "A", "duration": 1}, {"id": "B", "duration": 2, "predecessors": "B"}]}, "B"),
    ({"tasks": [{"id": "A", "duration": 1, "predecessors": "C"}, {"id": "B", "duration": 2, "predecessors": "A"},
                {"id": "C", "duration": 1, "predecessors": "B"}]}, "cycle"),
    ({"tasks": [{"id": f"T{i}", "duration": 1} for i in range(31)]}, "tasks"),
    ({"tasks": [{"id": "A", "duration": 0}, {"id": "B", "duration": 1}]}, "greater than 0"),
    ({"tasks": [{"id": "A", "duration": 1}]}, "at least 2"),
    ({"tasks": SITE, "calendar": {"start": "2027-01-25", "working_days": []}}, "day"),
    ({"tasks": SITE, "calendar": {"start": "2027-01-25", "working_days": ["mon", "funday"]}}, "fun"),
    ({"tasks": SITE, "figure": "bubble"}, "figure"),
    ({"tasks": SITE, "colour": "red"}, "colour"),
])
def test_validation(spec, message):
    with pytest.raises(SpecError, match=message):
        rc.draw("project_schedule", spec)


def test_examples_render():
    names = rc.examples("project_schedule")
    assert len(names) >= 8
    for name in names:
        fig = rc.draw("project_schedule", example(name))
        assert fig.tikz.strip() and fig.facts["total_duration"] > 0
