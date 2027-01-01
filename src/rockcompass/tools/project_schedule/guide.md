# `project_schedule`: project planning (PERT, MPM, Gantt, workload)

Draws the figures of a project planning or site organisation course from a
list of tasks with their predecessors and durations: the precedence table,
the table of ranks, the PERT network (activity on arrow), the MPM network
(activity on node), the Gantt chart and the workload histogram.

Every value is computed by the tool, never written in the specification:
ranks (level method), earliest and latest dates, total and free floats,
critical tasks and paths, total duration, the dummy tasks of the PERT
network and the number of workers per unit of time. They are returned as
facts.

One call draws one figure. Reuse the same `tasks` in every call so that the
figures of an exercise agree. Each figure is a statement by default (no
answers drawn) and becomes the solution with `"solution": true`.

## Specification

```json
{"figure": "pert", "tasks": [
  {"id": "A", "duration": 2},
  {"id": "B", "duration": 4, "predecessors": "A"},
  {"id": "C", "duration": 6, "predecessors": "A"},
  {"id": "D", "duration": 3, "predecessors": ["B", "C"]}
]}
```

| Field | Meaning | Default |
|---|---|---|
| `tasks` | 2 to 30 tasks (see below) | required |
| `figure` | `precedence_table`, `ranks_table`, `pert`, `mpm`, `gantt` or `workload` | `pert` |
| `duration_unit` | `days`, `weeks`, `hours` or `months` | `days` |
| `solution` | draw every answer: ranks, dates, critical path, floats, bars, histogram | `false` |
| `show` | fine control of what is drawn (see below) | |
| `calendar` | `{"start": "2027-01-25", "working_days": ["mon", ..., "fri"]}`: real dates on the Gantt chart (unit `days` only) | none |
| `gantt_schedule` | `earliest` or `latest`: the schedule drawn on the Gantt chart and used by the workload histogram | `earliest` |
| `rank_column` | precedence table: include the column of ranks | `true` |
| `decimal_sign` | `"."` or `","` | `","` in French, `"."` in English |

A task:

| Field | Meaning |
|---|---|
| `id` | short identifier: `A`, `B`... or `T1`, `T2`... (letters and digits) |
| `duration` | duration in the unit of the project, more than 0 |
| `predecessors` | the tasks that must be finished first: a list, or a string such as `"A, B"` or `"A-B"`; `"-"` or `"none"` for none |
| `workers` | number of workers (needed for `workload`) |
| `label` | optional description, 60 characters at most |

`show` (each value is `true` or `false`; `solution: true` turns the answers on):

| Key | Figure | Effect | Default |
|---|---|---|---|
| `durations` | PERT, MPM | durations on the arrows | `true` |
| `dates` | PERT, MPM | earliest and latest dates in the events or tasks | `false` |
| `critical_path` | PERT, MPM, Gantt | critical path in bold, critical bars dark | `false` |
| `floats` | Gantt | total floats as dashed lines after the bars | `false` |
| `bars` | Gantt | the bars; `false` gives a blank grid to fill in | `true` |
| `curve` | workload | the histogram; `false` gives blank axes | `true` |
| `ranks` | tables | the ranks; `false` leaves the cells empty | `false` |
| `workers` | precedence table | the column of workers | `true` |
| `labels` | precedence table, Gantt | the task descriptions | `false` |

The specification is rejected with a clear message when a task is listed
twice, a predecessor is unknown, a task is its own predecessor, the
predecessors form a cycle (the cycle is named), or a workload histogram is
asked for without workers.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Figures

- **PERT** (activity on arrow): each event is a circle with its number at
  the top, its earliest date at the bottom left and its latest date at the
  bottom right. The tool adds the dummy tasks (dashed arrows) that the
  precedences need and removes the redundant ones, then numbers the events
  from left to right.
- **MPM** (activity on node): each task is a box with its name, its earliest
  start and its latest start; the arrows carry the duration of the task they
  leave, from `Start` to `End`.
- **Gantt**: one row per task, with a time scale in units, or in real
  working days with the months when a `calendar` is given.
- **Workload**: workers per unit of time for the earliest (or latest)
  schedule, drawn as a histogram.

## Facts

| Fact | Meaning |
|---|---|
| `ranks` | tasks of each rank |
| `total_duration` | duration of the project |
| `critical_tasks`, `critical_paths` | tasks with no total float, and every critical path |
| `dates` | per task: `earliest_start`, `earliest_finish`, `latest_start`, `latest_finish`, `total_float`, `free_float` |
| `events`, `dummy_tasks` | PERT only: number of events and of dummy tasks |
| `workload`, `peak_workers` | when workers are given: workers per unit of time, and the peak |
| `start_date`, `end_date` | with a calendar: first and last working day |

## Examples

A PERT network to complete (statement); add `"solution": true` to the same
call for its solution:

```json
{"figure": "pert", "tasks": [
  {"id": "A", "duration": 2}, {"id": "B", "duration": 4, "predecessors": "A"},
  {"id": "C", "duration": 6, "predecessors": "A"}, {"id": "D", "duration": 5, "predecessors": "B"},
  {"id": "E", "duration": 3, "predecessors": "B"}, {"id": "F", "duration": 4, "predecessors": "C, D"},
  {"id": "G", "duration": 3, "predecessors": "D, E"}]}
```

A blank Gantt grid on real dates, for the student to fill in:

```json
{"figure": "gantt", "calendar": {"start": "2027-01-25"}, "show": {"bars": false, "labels": true},
 "tasks": [{"id": "A", "label": "Site setup", "duration": 2},
           {"id": "B", "label": "Earthworks", "duration": 4, "predecessors": "A"}]}
```

An MPM network in weeks with a decimal comma:

```json
{"figure": "mpm", "duration_unit": "weeks", "solution": true, "decimal_sign": ",",
 "tasks": [{"id": "T1", "duration": 2}, {"id": "T2", "duration": 3.5, "predecessors": "T1"},
           {"id": "T3", "duration": 1, "predecessors": "T1"},
           {"id": "T4", "duration": 1.5, "predecessors": "T2, T3"}]}
```

## Complete example and appearance

**Required:** `tasks`, each with its `id`, its `duration` and its `predecessors`.
Everything else has a default.

```json
{
  "tasks": [
    {"id": "A", "duration": 2, "workers": 3, "label": "Site setup"},
    {"id": "B", "duration": 4, "predecessors": ["A"], "workers": 5, "label": "Earthworks"},
    {"id": "C", "duration": 6, "predecessors": ["A"], "workers": 1, "label": "Order of steel"},
    {"id": "D", "duration": 5, "predecessors": ["B"], "workers": 6, "label": "Foundations"},
    {"id": "E", "duration": 3, "predecessors": ["B"], "workers": 4, "label": "Drainage"},
    {"id": "F", "duration": 4, "predecessors": ["C", "D"], "workers": 5, "label": "Steel frame"},
    {"id": "G", "duration": 3, "predecessors": ["D", "E"], "workers": 4, "label": "Ground slab"},
    {"id": "H", "duration": 3, "predecessors": ["F"], "workers": 3, "label": "Roofing"},
    {"id": "I", "duration": 2, "predecessors": ["G", "H"], "workers": 2, "label": "Finishes"}
  ],
  "duration_unit": "days", "figure": "gantt", "solution": true,
  "show": {
    "durations": true, "dates": true, "critical_path": true, "floats": true, "bars": true,
    "curve": true, "ranks": true, "workers": true, "labels": true
  },
  "calendar": {"start": "2027-01-25", "working_days": ["mon", "tue", "wed", "thu", "fri"]},
  "gantt_schedule": "earliest", "rank_column": true, "decimal_sign": ".",
  "style": {
    "bars": {"fill": "cyan!35", "color": "cyan!50!black"},
    "critical_path": {"fill": "red!45", "color": "red!70!black"},
    "floats": {"color": "gray", "line": "dotted"},
    "C": {"fill": "yellow!50"}, "grid": {"color": "gray!35"}, "months": {"bold": true},
    "task_names": {"size": 8}, "legend": {"size": 8}
  }
}
```

- **Direction and place:** `gantt_schedule` places the bars at the `earliest` or at the
  `latest` dates; `calendar` gives real days.
- **Show or hide:** `show` turns off the floats, the critical path, the dates or the
  names; `"E": false` hides one task, `"months": false` a header.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("project_schedule", spec)` lists
  the names of a figure.
- **Names:** `descriptions`, `bars`, `critical_path`, `grid`, `frame`, `rows`,
  `time_axis`, `tasks_title`, `days`, `months`, `tasks`, `A`, `B`, `C`, `D`, `E`, `F`,
  `G`, `H`, `I`, `task_names`, `floats`, `float_c`, `float_e`, `float_g`, `legend`.
