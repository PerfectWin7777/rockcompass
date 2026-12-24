# project_schedule

Project planning: precedence and ranks tables, PERT and MPM networks, Gantt charts and workload histograms, with dates, floats and the critical path computed.

[All the tools](../README.md) · [Guide of `project_schedule`](../../../src/rockcompass/tools/project_schedule/guide.md)

[Complete](#complete) · [House mpm weeks comma](#house-mpm-weeks-comma) · [Site gantt blank calendar](#site-gantt-blank-calendar) · [Site gantt solution](#site-gantt-solution) · [Site pert solution](#site-pert-solution) · [Site pert statement](#site-pert-statement) · [Site precedence table](#site-precedence-table) · [Site ranks solution](#site-ranks-solution) · [Site workload latest](#site-workload-latest)

## Complete

![project_schedule / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "duration": 2,
      "workers": 3,
      "label": "Site setup"
    },
    {
      "id": "B",
      "duration": 4,
      "predecessors": [
        "A"
      ],
      "workers": 5,
      "label": "Earthworks"
    },
    {
      "id": "C",
      "duration": 6,
      "predecessors": [
        "A"
      ],
      "workers": 1,
      "label": "Order of steel"
    },
    {
      "id": "D",
      "duration": 5,
      "predecessors": [
        "B"
      ],
      "workers": 6,
      "label": "Foundations"
    },
    {
      "id": "E",
      "duration": 3,
      "predecessors": [
        "B"
      ],
      "workers": 4,
      "label": "Drainage"
    },
    {
      "id": "F",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5,
      "label": "Steel frame"
    },
    {
      "id": "G",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4,
      "label": "Ground slab"
    },
    {
      "id": "H",
      "duration": 3,
      "predecessors": [
        "F"
      ],
      "workers": 3,
      "label": "Roofing"
    },
    {
      "id": "I",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2,
      "label": "Finishes"
    }
  ],
  "duration_unit": "days",
  "figure": "gantt",
  "solution": true,
  "show": {
    "durations": true,
    "dates": true,
    "critical_path": true,
    "floats": true,
    "bars": true,
    "curve": true,
    "ranks": true,
    "workers": true,
    "labels": true
  },
  "calendar": {
    "start": "2027-01-25",
    "working_days": [
      "mon",
      "tue",
      "wed",
      "thu",
      "fri"
    ]
  },
  "gantt_schedule": "earliest",
  "rank_column": true,
  "decimal_sign": ".",
  "style": {
    "bars": {
      "fill": "cyan!35",
      "color": "cyan!50!black"
    },
    "critical_path": {
      "fill": "red!45",
      "color": "red!70!black"
    },
    "floats": {
      "color": "gray",
      "line": "dotted"
    },
    "C": {
      "fill": "yellow!50"
    },
    "grid": {
      "color": "gray!35"
    },
    "months": {
      "bold": true
    },
    "task_names": {
      "size": 8
    },
    "legend": {
      "size": 8
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "workload": [
    3,
    3,
    6,
    6,
    6,
    6,
    11,
    11,
    10,
    6,
    6,
    9,
    9,
    9,
    5,
    3,
    3,
    3,
    2,
    2
  ],
  "peak_workers": 11,
  "start_date": "2027-01-25",
  "end_date": "2027-02-19"
}
```

</details>

## House mpm weeks comma

![project_schedule / house_mpm_weeks_comma](house_mpm_weeks_comma.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "T1",
      "label": "Foundations",
      "duration": 2
    },
    {
      "id": "T2",
      "label": "Walls",
      "duration": 3.5,
      "predecessors": "T1"
    },
    {
      "id": "T3",
      "label": "Networks in the slab",
      "duration": 1,
      "predecessors": "T1"
    },
    {
      "id": "T4",
      "label": "Roof",
      "duration": 2,
      "predecessors": "T2"
    },
    {
      "id": "T5",
      "label": "Plumbing",
      "duration": 1.5,
      "predecessors": [
        "T2",
        "T3"
      ]
    },
    {
      "id": "T6",
      "label": "Electricity",
      "duration": 1.5,
      "predecessors": "T2"
    },
    {
      "id": "T7",
      "label": "Plastering",
      "duration": 2,
      "predecessors": [
        "T4",
        "T5",
        "T6"
      ]
    },
    {
      "id": "T8",
      "label": "Painting",
      "duration": 1.5,
      "predecessors": "T7"
    }
  ],
  "figure": "mpm",
  "duration_unit": "weeks",
  "solution": true,
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "T1"
    ],
    "2": [
      "T2",
      "T3"
    ],
    "3": [
      "T4",
      "T5",
      "T6"
    ],
    "4": [
      "T7"
    ],
    "5": [
      "T8"
    ]
  },
  "total_duration": 11,
  "critical_tasks": [
    "T1",
    "T2",
    "T4",
    "T7",
    "T8"
  ],
  "critical_paths": [
    [
      "T1",
      "T2",
      "T4",
      "T7",
      "T8"
    ]
  ],
  "dates": {
    "T1": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "T2": {
      "earliest_start": 2,
      "earliest_finish": 5.5,
      "latest_start": 2,
      "latest_finish": 5.5,
      "total_float": 0,
      "free_float": 0
    },
    "T3": {
      "earliest_start": 2,
      "earliest_finish": 3,
      "latest_start": 5,
      "latest_finish": 6,
      "total_float": 3,
      "free_float": 2.5
    },
    "T4": {
      "earliest_start": 5.5,
      "earliest_finish": 7.5,
      "latest_start": 5.5,
      "latest_finish": 7.5,
      "total_float": 0,
      "free_float": 0
    },
    "T5": {
      "earliest_start": 5.5,
      "earliest_finish": 7,
      "latest_start": 6,
      "latest_finish": 7.5,
      "total_float": 0.5,
      "free_float": 0.5
    },
    "T6": {
      "earliest_start": 5.5,
      "earliest_finish": 7,
      "latest_start": 6,
      "latest_finish": 7.5,
      "total_float": 0.5,
      "free_float": 0.5
    },
    "T7": {
      "earliest_start": 7.5,
      "earliest_finish": 9.5,
      "latest_start": 7.5,
      "latest_finish": 9.5,
      "total_float": 0,
      "free_float": 0
    },
    "T8": {
      "earliest_start": 9.5,
      "earliest_finish": 11,
      "latest_start": 9.5,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "weeks"
}
```

</details>

## Site gantt blank calendar

![project_schedule / site_gantt_blank_calendar](site_gantt_blank_calendar.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "label": "Site setup",
      "duration": 2,
      "workers": 3
    },
    {
      "id": "B",
      "label": "Earthworks",
      "duration": 4,
      "predecessors": "A",
      "workers": 5
    },
    {
      "id": "C",
      "label": "Order of steel",
      "duration": 6,
      "predecessors": "A",
      "workers": 1
    },
    {
      "id": "D",
      "label": "Foundations",
      "duration": 5,
      "predecessors": "B",
      "workers": 6
    },
    {
      "id": "E",
      "label": "Drainage",
      "duration": 3,
      "predecessors": "B",
      "workers": 4
    },
    {
      "id": "F",
      "label": "Steel frame",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5
    },
    {
      "id": "G",
      "label": "Ground slab",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4
    },
    {
      "id": "H",
      "label": "Roofing",
      "duration": 3,
      "predecessors": "F",
      "workers": 3
    },
    {
      "id": "I",
      "label": "Finishes",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2
    }
  ],
  "figure": "gantt",
  "calendar": {
    "start": "2027-01-25"
  },
  "show": {
    "bars": false,
    "labels": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "workload": [
    3,
    3,
    6,
    6,
    6,
    6,
    11,
    11,
    10,
    6,
    6,
    9,
    9,
    9,
    5,
    3,
    3,
    3,
    2,
    2
  ],
  "peak_workers": 11,
  "start_date": "2027-01-25",
  "end_date": "2027-02-19"
}
```

</details>

## Site gantt solution

![project_schedule / site_gantt_solution](site_gantt_solution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "label": "Site setup",
      "duration": 2,
      "workers": 3
    },
    {
      "id": "B",
      "label": "Earthworks",
      "duration": 4,
      "predecessors": "A",
      "workers": 5
    },
    {
      "id": "C",
      "label": "Order of steel",
      "duration": 6,
      "predecessors": "A",
      "workers": 1
    },
    {
      "id": "D",
      "label": "Foundations",
      "duration": 5,
      "predecessors": "B",
      "workers": 6
    },
    {
      "id": "E",
      "label": "Drainage",
      "duration": 3,
      "predecessors": "B",
      "workers": 4
    },
    {
      "id": "F",
      "label": "Steel frame",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5
    },
    {
      "id": "G",
      "label": "Ground slab",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4
    },
    {
      "id": "H",
      "label": "Roofing",
      "duration": 3,
      "predecessors": "F",
      "workers": 3
    },
    {
      "id": "I",
      "label": "Finishes",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2
    }
  ],
  "figure": "gantt",
  "calendar": {
    "start": "2027-01-25"
  },
  "solution": true,
  "show": {
    "labels": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "workload": [
    3,
    3,
    6,
    6,
    6,
    6,
    11,
    11,
    10,
    6,
    6,
    9,
    9,
    9,
    5,
    3,
    3,
    3,
    2,
    2
  ],
  "peak_workers": 11,
  "start_date": "2027-01-25",
  "end_date": "2027-02-19"
}
```

</details>

## Site pert solution

![project_schedule / site_pert_solution](site_pert_solution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "label": "Site setup",
      "duration": 2,
      "workers": 3
    },
    {
      "id": "B",
      "label": "Earthworks",
      "duration": 4,
      "predecessors": "A",
      "workers": 5
    },
    {
      "id": "C",
      "label": "Order of steel",
      "duration": 6,
      "predecessors": "A",
      "workers": 1
    },
    {
      "id": "D",
      "label": "Foundations",
      "duration": 5,
      "predecessors": "B",
      "workers": 6
    },
    {
      "id": "E",
      "label": "Drainage",
      "duration": 3,
      "predecessors": "B",
      "workers": 4
    },
    {
      "id": "F",
      "label": "Steel frame",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5
    },
    {
      "id": "G",
      "label": "Ground slab",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4
    },
    {
      "id": "H",
      "label": "Roofing",
      "duration": 3,
      "predecessors": "F",
      "workers": 3
    },
    {
      "id": "I",
      "label": "Finishes",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2
    }
  ],
  "figure": "pert",
  "solution": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "events": 9,
  "dummy_tasks": 2,
  "workload": [
    3,
    3,
    6,
    6,
    6,
    6,
    11,
    11,
    10,
    6,
    6,
    9,
    9,
    9,
    5,
    3,
    3,
    3,
    2,
    2
  ],
  "peak_workers": 11
}
```

</details>

## Site pert statement

![project_schedule / site_pert_statement](site_pert_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "label": "Site setup",
      "duration": 2,
      "workers": 3
    },
    {
      "id": "B",
      "label": "Earthworks",
      "duration": 4,
      "predecessors": "A",
      "workers": 5
    },
    {
      "id": "C",
      "label": "Order of steel",
      "duration": 6,
      "predecessors": "A",
      "workers": 1
    },
    {
      "id": "D",
      "label": "Foundations",
      "duration": 5,
      "predecessors": "B",
      "workers": 6
    },
    {
      "id": "E",
      "label": "Drainage",
      "duration": 3,
      "predecessors": "B",
      "workers": 4
    },
    {
      "id": "F",
      "label": "Steel frame",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5
    },
    {
      "id": "G",
      "label": "Ground slab",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4
    },
    {
      "id": "H",
      "label": "Roofing",
      "duration": 3,
      "predecessors": "F",
      "workers": 3
    },
    {
      "id": "I",
      "label": "Finishes",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2
    }
  ],
  "figure": "pert"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "events": 9,
  "dummy_tasks": 2,
  "workload": [
    3,
    3,
    6,
    6,
    6,
    6,
    11,
    11,
    10,
    6,
    6,
    9,
    9,
    9,
    5,
    3,
    3,
    3,
    2,
    2
  ],
  "peak_workers": 11
}
```

</details>

## Site precedence table

![project_schedule / site_precedence_table](site_precedence_table.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "label": "Site setup",
      "duration": 2,
      "workers": 3
    },
    {
      "id": "B",
      "label": "Earthworks",
      "duration": 4,
      "predecessors": "A",
      "workers": 5
    },
    {
      "id": "C",
      "label": "Order of steel",
      "duration": 6,
      "predecessors": "A",
      "workers": 1
    },
    {
      "id": "D",
      "label": "Foundations",
      "duration": 5,
      "predecessors": "B",
      "workers": 6
    },
    {
      "id": "E",
      "label": "Drainage",
      "duration": 3,
      "predecessors": "B",
      "workers": 4
    },
    {
      "id": "F",
      "label": "Steel frame",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5
    },
    {
      "id": "G",
      "label": "Ground slab",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4
    },
    {
      "id": "H",
      "label": "Roofing",
      "duration": 3,
      "predecessors": "F",
      "workers": 3
    },
    {
      "id": "I",
      "label": "Finishes",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2
    }
  ],
  "figure": "precedence_table",
  "show": {
    "labels": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "workload": [
    3,
    3,
    6,
    6,
    6,
    6,
    11,
    11,
    10,
    6,
    6,
    9,
    9,
    9,
    5,
    3,
    3,
    3,
    2,
    2
  ],
  "peak_workers": 11
}
```

</details>

## Site ranks solution

![project_schedule / site_ranks_solution](site_ranks_solution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "label": "Site setup",
      "duration": 2,
      "workers": 3
    },
    {
      "id": "B",
      "label": "Earthworks",
      "duration": 4,
      "predecessors": "A",
      "workers": 5
    },
    {
      "id": "C",
      "label": "Order of steel",
      "duration": 6,
      "predecessors": "A",
      "workers": 1
    },
    {
      "id": "D",
      "label": "Foundations",
      "duration": 5,
      "predecessors": "B",
      "workers": 6
    },
    {
      "id": "E",
      "label": "Drainage",
      "duration": 3,
      "predecessors": "B",
      "workers": 4
    },
    {
      "id": "F",
      "label": "Steel frame",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5
    },
    {
      "id": "G",
      "label": "Ground slab",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4
    },
    {
      "id": "H",
      "label": "Roofing",
      "duration": 3,
      "predecessors": "F",
      "workers": 3
    },
    {
      "id": "I",
      "label": "Finishes",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2
    }
  ],
  "figure": "ranks_table",
  "solution": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "workload": [
    3,
    3,
    6,
    6,
    6,
    6,
    11,
    11,
    10,
    6,
    6,
    9,
    9,
    9,
    5,
    3,
    3,
    3,
    2,
    2
  ],
  "peak_workers": 11
}
```

</details>

## Site workload latest

![project_schedule / site_workload_latest](site_workload_latest.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "label": "Site setup",
      "duration": 2,
      "workers": 3
    },
    {
      "id": "B",
      "label": "Earthworks",
      "duration": 4,
      "predecessors": "A",
      "workers": 5
    },
    {
      "id": "C",
      "label": "Order of steel",
      "duration": 6,
      "predecessors": "A",
      "workers": 1
    },
    {
      "id": "D",
      "label": "Foundations",
      "duration": 5,
      "predecessors": "B",
      "workers": 6
    },
    {
      "id": "E",
      "label": "Drainage",
      "duration": 3,
      "predecessors": "B",
      "workers": 4
    },
    {
      "id": "F",
      "label": "Steel frame",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5
    },
    {
      "id": "G",
      "label": "Ground slab",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4
    },
    {
      "id": "H",
      "label": "Roofing",
      "duration": 3,
      "predecessors": "F",
      "workers": 3
    },
    {
      "id": "I",
      "label": "Finishes",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2
    }
  ],
  "figure": "workload",
  "gantt_schedule": "latest",
  "solution": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "workload": [
    3,
    3,
    5,
    5,
    5,
    6,
    7,
    7,
    7,
    7,
    7,
    5,
    9,
    9,
    9,
    7,
    7,
    7,
    2,
    2
  ],
  "peak_workers": 9
}
```

</details>
