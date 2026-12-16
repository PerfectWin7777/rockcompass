"""Specification of the ``project_schedule`` tool (project planning: PERT, MPM, Gantt, workload).

The specification describes only the project: tasks, predecessors, durations,
workers and an optional calendar, and the figure to draw. Ranks, dummy tasks,
earliest and latest dates, floats, the critical path, the layout of the
network and the workload are all computed by the engine.
"""

import re
from datetime import date
from typing import Dict, List, Literal, Optional

from pydantic import Field, field_validator, model_validator

from ...render.escape import safe_identifier
from .._base import Spec

MAX_TASKS = 30
WEEKDAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]

_NO_PREDECESSOR = {"", "-", "–", "—", "none", "nil", "/", "start", "neant", "n\u00e9ant", "aucun",
                   "aucune", "debut", "d\u00e9but"}
_DAY_ALIASES = {"lun": "mon", "mar": "tue", "mer": "wed", "jeu": "thu", "ven": "fri", "sam": "sat", "dim": "sun"}
_UNIT_ALIASES = {"jours": "days", "day": "days", "jour": "days", "semaines": "weeks", "week": "weeks",
                 "semaine": "weeks", "heures": "hours", "hour": "hours", "heure": "hours", "mois": "months",
                 "month": "months"}
_FIGURE_ALIASES = {"antecedents_table": "precedence_table", "tableau_anteriorites": "precedence_table",
                   "predecessors_table": "precedence_table", "dependency_table": "precedence_table",
                   "rank_table": "ranks_table", "tableau_rangs": "ranks_table", "levels_table": "ranks_table",
                   "aoa": "pert", "activity_on_arrow": "pert", "pert_network": "pert",
                   "aon": "mpm", "activity_on_node": "mpm", "precedence_diagram": "mpm",
                   "gantt_chart": "gantt", "bar_chart": "gantt", "planning": "gantt",
                   "workload_chart": "workload", "resource_histogram": "workload", "manpower": "workload",
                   "effectifs": "workload"}
_SCHEDULE_ALIASES = {"au_plus_tot": "earliest", "early": "earliest", "au_plus_tard": "latest", "late": "latest"}


def _key(value) -> str:
    return str(value or "").strip().lower().replace(" ", "_").replace("-", "_")


def parse_predecessors(value) -> List[str]:
    """Accepts ['A', 'B'], 'A-B', 'I - B', 'C, D', 'none', '-' and returns ['A', 'B']."""
    if value is None:
        return []
    items = value if isinstance(value, list) else re.split(r"[,;/+\s–—-]+", str(value))
    out: List[str] = []
    for item in items:
        token = str(item).strip()
        if token.lower() in _NO_PREDECESSOR:
            continue
        for part in re.split(r"[,;/+\s–—]+|(?<=\w)-(?=\w)", token):
            part = part.strip()
            if not part or part.lower() in _NO_PREDECESSOR:
                continue
            part = safe_identifier(part)
            if part and part not in out:
                out.append(part)
    return out


class ScheduleTask(Spec):
    """A task of the project: its identifier is enough (A, B... or T1, T2...); the label is optional."""

    id: str = Field(..., description="Short identifier: 'A', 'B'... or 'T1', 'T2'...")
    duration: float = Field(..., gt=0, le=10000, description="Duration in the unit of the project.")
    predecessors: List[str] = Field(default_factory=list, description="Tasks that must be finished first: "
                                                                      "['A', 'C'], empty for none.")
    workers: Optional[int] = Field(None, ge=0, le=10000, description="Number of workers on the task.")
    label: Optional[str] = Field(None, max_length=60, description="Optional description, e.g. 'Trench "
                                                                  "excavation'.")

    @field_validator("id", mode="before")
    @classmethod
    def _clean_id(cls, value) -> str:
        cleaned = safe_identifier(value)
        if not cleaned:
            raise ValueError("a task identifier needs at least one ASCII letter or digit, e.g. 'A' or 'T12'")
        return cleaned

    @field_validator("label", mode="before")
    @classmethod
    def _label_as_text(cls, value):
        return None if value is None else str(value)

    @field_validator("predecessors", mode="before")
    @classmethod
    def _clean_predecessors(cls, value):
        return parse_predecessors(value)

    @field_validator("duration")
    @classmethod
    def _round_duration(cls, value: float) -> float:
        return int(value) if float(value).is_integer() else round(float(value), 2)


class ScheduleCalendar(Spec):
    """Calendar of the project: puts the Gantt chart on real dates (unit: days)."""

    start: date = Field(..., description="First day of the work (YYYY-MM-DD).")
    working_days: List[str] = Field(default_factory=lambda: ["mon", "tue", "wed", "thu", "fri"],
                                    description="Working days among mon, tue, wed, thu, fri, sat, sun.")

    @field_validator("working_days", mode="before")
    @classmethod
    def _clean_days(cls, value):
        if isinstance(value, str):
            value = re.split(r"[^\w]+", value)
        days = []
        for d in [v for v in value or [] if str(v).strip()]:
            k = _key(d)[:3]
            days.append(_DAY_ALIASES.get(k, k))
        unknown = [d for d in days if d not in WEEKDAYS]
        if unknown:
            raise ValueError(f"unknown working days: {', '.join(unknown)} (use mon, tue, wed, thu, fri, sat, sun)")
        days = [d for d in WEEKDAYS if d in days]
        if not days:
            raise ValueError("at least one working day is needed")
        return days


class ScheduleShow(Spec):
    """What is drawn: each element can be left out, for a statement or a solution."""

    durations: bool = Field(True, description="PERT and MPM: durations on the arrows.")
    dates: bool = Field(False, description="PERT and MPM: earliest and latest dates.")
    critical_path: bool = Field(False, description="Highlight the critical path (bold arrows, dark bars).")
    floats: bool = Field(False, description="Gantt: total floats as dashed lines.")
    bars: bool = Field(True, description="Gantt: draw the bars (false: a blank grid to fill in).")
    curve: bool = Field(True, description="Workload: draw the histogram (false: blank axes to fill in).")
    ranks: bool = Field(False, description="Tables: fill in the ranks (false: empty cells).")
    workers: bool = Field(True, description="Precedence table: column of workers.")
    labels: bool = Field(False, description="Precedence table and Gantt: task descriptions.")

    @model_validator(mode="before")
    @classmethod
    def _aliases(cls, data):
        if isinstance(data, dict) and "margins" in data and "floats" not in data:
            data = dict(data)
            data["floats"] = data.pop("margins")
        return data


FigureType = Literal["precedence_table", "ranks_table", "pert", "mpm", "gantt", "workload"]


class ProjectScheduleSpec(Spec):
    """One project, one figure per call: precedence table, ranks table, PERT network, MPM network, Gantt
    chart or workload histogram. Reuse the same tasks in every call so that the figures agree."""

    tasks: List[ScheduleTask] = Field(..., min_length=2, description="The tasks of the project.")
    duration_unit: Literal["days", "weeks", "hours", "months"] = "days"
    figure: FigureType = Field("pert", description="The figure to draw.")
    solution: bool = Field(False, description="Shortcut for the solution: ranks, dates, critical path and floats "
                                              "are all shown.")
    show: ScheduleShow = Field(default_factory=ScheduleShow)
    calendar: Optional[ScheduleCalendar] = Field(None, description="Real dates for the Gantt chart (days only).")
    gantt_schedule: Literal["earliest", "latest"] = Field("earliest", description="Gantt chart and workload: "
                                                                                 "tasks at their earliest or "
                                                                                 "latest start.")
    rank_column: bool = Field(True, description="Precedence table: include the column of ranks.")
    decimal_sign: Literal[".", ","] = Field(".", description="Decimal sign of the numbers on the figure.")

    @field_validator("duration_unit", mode="before")
    @classmethod
    def _unit(cls, value):
        k = _key(value)
        return _UNIT_ALIASES.get(k, k)

    @field_validator("figure", mode="before")
    @classmethod
    def _figure(cls, value):
        k = _key(value)
        return _FIGURE_ALIASES.get(k, k)

    @field_validator("gantt_schedule", mode="before")
    @classmethod
    def _schedule(cls, value):
        k = _key(value)
        return _SCHEDULE_ALIASES.get(k, k)

    @model_validator(mode="after")
    def _check_project(self):
        ids = [t.id for t in self.tasks]
        if len(ids) > MAX_TASKS:
            raise ValueError(f"too many tasks ({len(ids)}): {MAX_TASKS} at most, so that the figure stays "
                             "readable")
        duplicates = sorted({i for i in ids if ids.count(i) > 1})
        if duplicates:
            raise ValueError(f"duplicate task identifiers: {', '.join(duplicates)}")
        known = set(ids)
        for task in self.tasks:
            if task.id in task.predecessors:
                raise ValueError(f"task {task.id} cannot be its own predecessor")
            unknown = [p for p in task.predecessors if p not in known]
            if unknown:
                raise ValueError(f"task {task.id} has unknown predecessors: {', '.join(unknown)}")
        cycle = find_cycle({t.id: t.predecessors for t in self.tasks})
        if cycle:
            raise ValueError(f"the predecessors form a cycle: {' -> '.join(cycle)}")
        if self.figure == "workload" and all(t.workers is None for t in self.tasks):
            raise ValueError("the workload histogram needs the workers of each task")
        if self.calendar and self.duration_unit != "days":
            raise ValueError("a calendar needs durations in days")
        if self.solution:
            self.show = self.show.model_copy(update={"ranks": True, "dates": True, "critical_path": True,
                                                     "floats": True, "bars": True, "curve": True})
        return self


def find_cycle(preds: Dict[str, List[str]]) -> Optional[List[str]]:
    state: Dict[str, int] = {}
    stack: List[str] = []

    def visit(node: str) -> Optional[List[str]]:
        state[node] = 1
        stack.append(node)
        for p in preds.get(node, []):
            if state.get(p) == 1:
                return stack[stack.index(p):] + [p]
            if state.get(p) is None:
                found = visit(p)
                if found:
                    return found
        stack.pop()
        state[node] = 2
        return None

    for node in preds:
        if node not in state:
            found = visit(node)
            if found:
                return found
    return None
