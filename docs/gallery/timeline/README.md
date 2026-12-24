# timeline

History timelines: periods as coloured bands and dated events placed to scale, labels kept apart, years before the common era, and numbered blanks for statements.

[All the tools](../README.md) · [Guide of `timeline`](../../../src/rockcompass/tools/timeline/guide.md)

[African independence name events](#african-independence-name-events) · [Ancient rome bc](#ancient-rome-bc) · [Ancient rome statement](#ancient-rome-statement) · [Cold war dates](#cold-war-dates) · [Complete](#complete) · [French revolution days](#french-revolution-days) · [Great periods bce ce](#great-periods-bce-ce)

## African independence name events

![timeline / african_independence_name_events](african_independence_name_events.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Independence in Africa",
  "start": 1950,
  "end": 1970,
  "step": 2,
  "events": [
    {
      "date": "1957-03-06",
      "title": "Independence of Ghana"
    },
    {
      "date": "1958-10-02",
      "title": "Independence of Guinea"
    },
    {
      "date": "1960-01-01",
      "title": "Independence of Cameroon"
    },
    {
      "date": "1960-10-01",
      "title": "Independence of Nigeria"
    },
    {
      "date": "1962-07-05",
      "title": "Independence of Algeria"
    },
    {
      "date": "1963-05-25",
      "title": "Organisation of African Unity"
    },
    {
      "date": "1963-12-12",
      "title": "Independence of Kenya"
    }
  ],
  "show": {
    "event_titles": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axis": {
    "start": "1950",
    "end": "1970",
    "step_years": 2,
    "cm_per_year": 0.8
  },
  "events": [
    {
      "number": 1,
      "title": "Independence of Ghana",
      "date": "6 March 1957",
      "year": 1957.1767
    },
    {
      "number": 2,
      "title": "Independence of Guinea",
      "date": "2 October 1958",
      "year": 1958.7521
    },
    {
      "number": 3,
      "title": "Independence of Cameroon",
      "date": "1 January 1960",
      "year": 1960.0014
    },
    {
      "number": 4,
      "title": "Independence of Nigeria",
      "date": "1 October 1960",
      "year": 1960.75
    },
    {
      "number": 5,
      "title": "Independence of Algeria",
      "date": "5 July 1962",
      "year": 1962.5082
    },
    {
      "number": 6,
      "title": "Organisation of African Unity",
      "date": "25 May 1963",
      "year": 1963.3959
    },
    {
      "number": 7,
      "title": "Independence of Kenya",
      "date": "12 December 1963",
      "year": 1963.9466
    }
  ],
  "periods": [],
  "years_between_events": [
    {
      "from": 1,
      "to": 2,
      "years": 1
    },
    {
      "from": 2,
      "to": 3,
      "years": 2
    },
    {
      "from": 3,
      "to": 4,
      "years": 0
    },
    {
      "from": 4,
      "to": 5,
      "years": 2
    },
    {
      "from": 5,
      "to": 6,
      "years": 1
    },
    {
      "from": 6,
      "to": 7,
      "years": 0
    }
  ]
}
```

</details>

## Ancient rome bc

![timeline / ancient_rome_bc](ancient_rome_bc.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Ancient Rome",
  "start": -800,
  "end": 600,
  "periods": [
    {
      "name": "Kingdom",
      "start": -753,
      "end": -509,
      "color": "brown"
    },
    {
      "name": "Republic",
      "start": -509,
      "end": -27,
      "color": "blue"
    },
    {
      "name": "Empire",
      "start": -27,
      "end": 476,
      "color": "purple"
    }
  ],
  "events": [
    {
      "year": -753,
      "title": "Founding of Rome",
      "subtitle": "according to legend"
    },
    {
      "year": -509,
      "title": "Last king expelled"
    },
    {
      "year": -264,
      "title": "First Punic War begins"
    },
    {
      "year": -44,
      "title": "Caesar assassinated"
    },
    {
      "year": -27,
      "title": "Augustus, first emperor"
    },
    {
      "year": 313,
      "title": "Edict of Milan"
    },
    {
      "year": 476,
      "title": "Fall of the Western Empire"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axis": {
    "start": "800 BC",
    "end": "600",
    "step_years": 200,
    "cm_per_year": 0.01143
  },
  "events": [
    {
      "number": 1,
      "title": "Founding of Rome",
      "date": "753 BC",
      "year": -753.0
    },
    {
      "number": 2,
      "title": "Last king expelled",
      "date": "509 BC",
      "year": -509.0
    },
    {
      "number": 3,
      "title": "First Punic War begins",
      "date": "264 BC",
      "year": -264.0
    },
    {
      "number": 4,
      "title": "Caesar assassinated",
      "date": "44 BC",
      "year": -44.0
    },
    {
      "number": 5,
      "title": "Augustus, first emperor",
      "date": "27 BC",
      "year": -27.0
    },
    {
      "number": 6,
      "title": "Edict of Milan",
      "date": "313",
      "year": 313.0
    },
    {
      "number": 7,
      "title": "Fall of the Western Empire",
      "date": "476",
      "year": 476.0
    }
  ],
  "periods": [
    {
      "number": 1,
      "name": "Kingdom",
      "start": "753 BC",
      "end": "509 BC",
      "duration_years": 244.0
    },
    {
      "number": 2,
      "name": "Republic",
      "start": "509 BC",
      "end": "27 BC",
      "duration_years": 482.0
    },
    {
      "number": 3,
      "name": "Empire",
      "start": "27 BC",
      "end": "476",
      "duration_years": 502.0
    }
  ],
  "years_between_events": [
    {
      "from": 1,
      "to": 2,
      "years": 244.0
    },
    {
      "from": 2,
      "to": 3,
      "years": 245.0
    },
    {
      "from": 3,
      "to": 4,
      "years": 220.0
    },
    {
      "from": 4,
      "to": 5,
      "years": 17.0
    },
    {
      "from": 5,
      "to": 6,
      "years": 339.0
    },
    {
      "from": 6,
      "to": 7,
      "years": 163.0
    }
  ]
}
```

</details>

## Ancient rome statement

![timeline / ancient_rome_statement](ancient_rome_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Ancient Rome",
  "start": -800,
  "end": 600,
  "periods": [
    {
      "name": "Kingdom",
      "start": -753,
      "end": -509,
      "color": "brown"
    },
    {
      "name": "Republic",
      "start": -509,
      "end": -27,
      "color": "blue"
    },
    {
      "name": "Empire",
      "start": -27,
      "end": 476,
      "color": "purple"
    }
  ],
  "events": [
    {
      "year": -753,
      "title": "Founding of Rome",
      "subtitle": "according to legend"
    },
    {
      "year": -509,
      "title": "Last king expelled"
    },
    {
      "year": -264,
      "title": "First Punic War begins"
    },
    {
      "year": -44,
      "title": "Caesar assassinated"
    },
    {
      "year": -27,
      "title": "Augustus, first emperor"
    },
    {
      "year": 313,
      "title": "Edict of Milan"
    },
    {
      "year": 476,
      "title": "Fall of the Western Empire"
    }
  ],
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axis": {
    "start": "800 BC",
    "end": "600",
    "step_years": 200,
    "cm_per_year": 0.01143
  },
  "events": [
    {
      "number": 1,
      "title": "Founding of Rome",
      "date": "753 BC",
      "year": -753.0
    },
    {
      "number": 2,
      "title": "Last king expelled",
      "date": "509 BC",
      "year": -509.0
    },
    {
      "number": 3,
      "title": "First Punic War begins",
      "date": "264 BC",
      "year": -264.0
    },
    {
      "number": 4,
      "title": "Caesar assassinated",
      "date": "44 BC",
      "year": -44.0
    },
    {
      "number": 5,
      "title": "Augustus, first emperor",
      "date": "27 BC",
      "year": -27.0
    },
    {
      "number": 6,
      "title": "Edict of Milan",
      "date": "313",
      "year": 313.0
    },
    {
      "number": 7,
      "title": "Fall of the Western Empire",
      "date": "476",
      "year": 476.0
    }
  ],
  "periods": [
    {
      "number": 1,
      "name": "Kingdom",
      "start": "753 BC",
      "end": "509 BC",
      "duration_years": 244.0
    },
    {
      "number": 2,
      "name": "Republic",
      "start": "509 BC",
      "end": "27 BC",
      "duration_years": 482.0
    },
    {
      "number": 3,
      "name": "Empire",
      "start": "27 BC",
      "end": "476",
      "duration_years": 502.0
    }
  ],
  "years_between_events": [
    {
      "from": 1,
      "to": 2,
      "years": 244.0
    },
    {
      "from": 2,
      "to": 3,
      "years": 245.0
    },
    {
      "from": 3,
      "to": 4,
      "years": 220.0
    },
    {
      "from": 4,
      "to": 5,
      "years": 17.0
    },
    {
      "from": 5,
      "to": 6,
      "years": 339.0
    },
    {
      "from": 6,
      "to": 7,
      "years": 163.0
    }
  ]
}
```

</details>

## Cold war dates

![timeline / cold_war_dates](cold_war_dates.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "The world from 1935 to 1965",
  "start": 1935,
  "end": 1965,
  "periods": [
    {
      "name": "Second World War",
      "start": 1939,
      "end": 1945
    },
    {
      "name": "Cold War",
      "start": 1947,
      "end": 1991
    },
    {
      "name": "Korean War",
      "start": 1950,
      "end": 1953
    }
  ],
  "events": [
    {
      "date": "1939-09-01",
      "title": "Germany invades Poland"
    },
    {
      "date": "1941-12-07",
      "title": "Pearl Harbor"
    },
    {
      "date": "1945-05-08",
      "title": "Surrender of Germany"
    },
    {
      "date": "1945-06-26",
      "title": "Charter of the United Nations",
      "subtitle": "San Francisco"
    },
    {
      "year": 1948,
      "title": "Berlin blockade"
    },
    {
      "year": 1949,
      "title": "NATO founded"
    },
    {
      "year": 1955,
      "title": "Warsaw Pact"
    },
    {
      "year": 1957,
      "title": "Sputnik 1"
    },
    {
      "date": "1961-08-13",
      "title": "Berlin Wall built"
    },
    {
      "date": "1962-10",
      "title": "Cuban missile crisis"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axis": {
    "start": "1935",
    "end": "1965",
    "step_years": 5,
    "cm_per_year": 0.53333
  },
  "events": [
    {
      "number": 1,
      "title": "Germany invades Poland",
      "date": "1 September 1939",
      "year": 1939.6671
    },
    {
      "number": 2,
      "title": "Pearl Harbor",
      "date": "7 December 1941",
      "year": 1941.9329
    },
    {
      "number": 3,
      "title": "Surrender of Germany",
      "date": "8 May 1945",
      "year": 1945.3493
    },
    {
      "number": 4,
      "title": "Charter of the United Nations",
      "date": "26 June 1945",
      "year": 1945.4836
    },
    {
      "number": 5,
      "title": "Berlin blockade",
      "date": "1948",
      "year": 1948.0
    },
    {
      "number": 6,
      "title": "NATO founded",
      "date": "1949",
      "year": 1949.0
    },
    {
      "number": 7,
      "title": "Warsaw Pact",
      "date": "1955",
      "year": 1955.0
    },
    {
      "number": 8,
      "title": "Sputnik 1",
      "date": "1957",
      "year": 1957.0
    },
    {
      "number": 9,
      "title": "Berlin Wall built",
      "date": "13 August 1961",
      "year": 1961.6151
    },
    {
      "number": 10,
      "title": "Cuban missile crisis",
      "date": "October 1962",
      "year": 1962.7917
    }
  ],
  "periods": [
    {
      "number": 1,
      "name": "Second World War",
      "start": "1939",
      "end": "1945",
      "duration_years": 6.0
    },
    {
      "number": 2,
      "name": "Cold War",
      "start": "1947",
      "end": "1991",
      "duration_years": 44.0
    },
    {
      "number": 3,
      "name": "Korean War",
      "start": "1950",
      "end": "1953",
      "duration_years": 3.0
    }
  ],
  "years_between_events": [
    {
      "from": 1,
      "to": 2,
      "years": 2
    },
    {
      "from": 2,
      "to": 3,
      "years": 4
    },
    {
      "from": 3,
      "to": 4,
      "years": 0
    },
    {
      "from": 4,
      "to": 5,
      "years": 3.0
    },
    {
      "from": 5,
      "to": 6,
      "years": 1.0
    },
    {
      "from": 6,
      "to": 7,
      "years": 6.0
    },
    {
      "from": 7,
      "to": 8,
      "years": 2.0
    },
    {
      "from": 8,
      "to": 9,
      "years": 4.0
    },
    {
      "from": 9,
      "to": 10,
      "years": 1
    }
  ]
}
```

</details>

## Complete

![timeline / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Ancient Rome",
  "start": -800,
  "end": 600,
  "periods": [
    {
      "name": "Kingdom",
      "start": -753,
      "end": -509,
      "color": "brown"
    },
    {
      "name": "Republic",
      "start": -509,
      "end": -27,
      "color": "blue"
    },
    {
      "name": "Empire",
      "start": -27,
      "end": 476,
      "color": "purple"
    }
  ],
  "events": [
    {
      "year": -753,
      "title": "Founding of Rome",
      "subtitle": "according to legend",
      "position": "auto"
    },
    {
      "year": -509,
      "title": "Last king expelled"
    },
    {
      "year": -264,
      "title": "First Punic War begins"
    },
    {
      "year": -44,
      "title": "Caesar assassinated"
    },
    {
      "year": -27,
      "title": "Augustus, first emperor"
    },
    {
      "year": 313,
      "title": "Edict of Milan"
    },
    {
      "year": 476,
      "title": "Fall of the Western Empire"
    }
  ],
  "era": "bc_ad",
  "statement": false,
  "show": {
    "event_titles": true,
    "event_years": true,
    "period_names": true,
    "period_years": true,
    "graduations": true
  },
  "width": 16,
  "style": {
    "kingdom": {
      "fill": "brown!35"
    },
    "republic": {
      "fill": "blue!25"
    },
    "empire": {
      "fill": "violet!30"
    },
    "period_labels": {
      "bold": true,
      "color": "black"
    },
    "events": {
      "color": "gray!50!black"
    },
    "event_4": {
      "color": "red!80!black"
    },
    "event_years": {
      "bold": true
    },
    "stems": {
      "line": "dotted"
    },
    "time_arrow": {
      "width": 1.6
    },
    "title": {
      "size": 14,
      "bold": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axis": {
    "start": "800 BC",
    "end": "600",
    "step_years": 200,
    "cm_per_year": 0.01143
  },
  "events": [
    {
      "number": 1,
      "title": "Founding of Rome",
      "date": "753 BC",
      "year": -753.0
    },
    {
      "number": 2,
      "title": "Last king expelled",
      "date": "509 BC",
      "year": -509.0
    },
    {
      "number": 3,
      "title": "First Punic War begins",
      "date": "264 BC",
      "year": -264.0
    },
    {
      "number": 4,
      "title": "Caesar assassinated",
      "date": "44 BC",
      "year": -44.0
    },
    {
      "number": 5,
      "title": "Augustus, first emperor",
      "date": "27 BC",
      "year": -27.0
    },
    {
      "number": 6,
      "title": "Edict of Milan",
      "date": "313",
      "year": 313.0
    },
    {
      "number": 7,
      "title": "Fall of the Western Empire",
      "date": "476",
      "year": 476.0
    }
  ],
  "periods": [
    {
      "number": 1,
      "name": "Kingdom",
      "start": "753 BC",
      "end": "509 BC",
      "duration_years": 244.0
    },
    {
      "number": 2,
      "name": "Republic",
      "start": "509 BC",
      "end": "27 BC",
      "duration_years": 482.0
    },
    {
      "number": 3,
      "name": "Empire",
      "start": "27 BC",
      "end": "476",
      "duration_years": 502.0
    }
  ],
  "years_between_events": [
    {
      "from": 1,
      "to": 2,
      "years": 244.0
    },
    {
      "from": 2,
      "to": 3,
      "years": 245.0
    },
    {
      "from": 3,
      "to": 4,
      "years": 220.0
    },
    {
      "from": 4,
      "to": 5,
      "years": 17.0
    },
    {
      "from": 5,
      "to": 6,
      "years": 339.0
    },
    {
      "from": 6,
      "to": 7,
      "years": 163.0
    }
  ]
}
```

</details>

## French revolution days

![timeline / french_revolution_days](french_revolution_days.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "From the Revolution to the Empire",
  "start": 1788,
  "end": 1816,
  "periods": [
    {
      "name": "Constitutional monarchy",
      "start": 1789,
      "end": 1792
    },
    {
      "name": "First Republic",
      "start": 1792,
      "end": 1804
    },
    {
      "name": "First Empire",
      "start": 1804,
      "end": 1815
    }
  ],
  "events": [
    {
      "date": "1789-07-14",
      "title": "Storming of the Bastille"
    },
    {
      "date": "1789-08-26",
      "title": "Declaration of the Rights of Man"
    },
    {
      "date": "1793-01-21",
      "title": "Execution of Louis XVI"
    },
    {
      "date": "1799-11-09",
      "title": "Coup of 18 Brumaire"
    },
    {
      "date": "1804-12-02",
      "title": "Coronation of Napoleon"
    },
    {
      "date": "1815-06-18",
      "title": "Battle of Waterloo"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axis": {
    "start": "1788",
    "end": "1816",
    "step_years": 5,
    "cm_per_year": 0.57143
  },
  "events": [
    {
      "number": 1,
      "title": "Storming of the Bastille",
      "date": "14 July 1789",
      "year": 1789.5329
    },
    {
      "number": 2,
      "title": "Declaration of the Rights of Man",
      "date": "26 August 1789",
      "year": 1789.6507
    },
    {
      "number": 3,
      "title": "Execution of Louis XVI",
      "date": "21 January 1793",
      "year": 1793.0562
    },
    {
      "number": 4,
      "title": "Coup of 18 Brumaire",
      "date": "9 November 1799",
      "year": 1799.8562
    },
    {
      "number": 5,
      "title": "Coronation of Napoleon",
      "date": "2 December 1804",
      "year": 1804.9194
    },
    {
      "number": 6,
      "title": "Battle of Waterloo",
      "date": "18 June 1815",
      "year": 1815.4616
    }
  ],
  "periods": [
    {
      "number": 1,
      "name": "Constitutional monarchy",
      "start": "1789",
      "end": "1792",
      "duration_years": 3.0
    },
    {
      "number": 2,
      "name": "First Republic",
      "start": "1792",
      "end": "1804",
      "duration_years": 12.0
    },
    {
      "number": 3,
      "name": "First Empire",
      "start": "1804",
      "end": "1815",
      "duration_years": 11.0
    }
  ],
  "years_between_events": [
    {
      "from": 1,
      "to": 2,
      "years": 0
    },
    {
      "from": 2,
      "to": 3,
      "years": 4
    },
    {
      "from": 3,
      "to": 4,
      "years": 6
    },
    {
      "from": 4,
      "to": 5,
      "years": 5
    },
    {
      "from": 5,
      "to": 6,
      "years": 11
    }
  ]
}
```

</details>

## Great periods bce ce

![timeline / great_periods_bce_ce](great_periods_bce_ce.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "The great periods of history",
  "start": -10000,
  "end": 2025,
  "era": "bce_ce",
  "periods": [
    {
      "name": "Neolithic",
      "start": -10000,
      "end": -3300,
      "color": "olive"
    },
    {
      "name": "Antiquity",
      "start": -3300,
      "end": 476,
      "color": "brown"
    },
    {
      "name": "Middle Ages",
      "start": 476,
      "end": 1492,
      "color": "blue"
    },
    {
      "name": "Early modern period",
      "start": 1492,
      "end": 1789,
      "color": "teal"
    },
    {
      "name": "Modern period",
      "start": 1789,
      "end": 2025,
      "color": "purple"
    }
  ],
  "events": [
    {
      "year": -9500,
      "title": "First farming"
    },
    {
      "year": -3300,
      "title": "Invention of writing"
    },
    {
      "year": 476,
      "title": "Fall of Rome"
    },
    {
      "year": 1492,
      "title": "Columbus reaches America"
    },
    {
      "year": 1789,
      "title": "French Revolution"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axis": {
    "start": "10000 BCE",
    "end": "2025",
    "step_years": 2000,
    "cm_per_year": 0.00133
  },
  "events": [
    {
      "number": 1,
      "title": "First farming",
      "date": "9500 BCE",
      "year": -9500.0
    },
    {
      "number": 2,
      "title": "Invention of writing",
      "date": "3300 BCE",
      "year": -3300.0
    },
    {
      "number": 3,
      "title": "Fall of Rome",
      "date": "476",
      "year": 476.0
    },
    {
      "number": 4,
      "title": "Columbus reaches America",
      "date": "1492",
      "year": 1492.0
    },
    {
      "number": 5,
      "title": "French Revolution",
      "date": "1789",
      "year": 1789.0
    }
  ],
  "periods": [
    {
      "number": 1,
      "name": "Neolithic",
      "start": "10000 BCE",
      "end": "3300 BCE",
      "duration_years": 6700.0
    },
    {
      "number": 2,
      "name": "Antiquity",
      "start": "3300 BCE",
      "end": "476",
      "duration_years": 3775.0
    },
    {
      "number": 3,
      "name": "Middle Ages",
      "start": "476",
      "end": "1492",
      "duration_years": 1016.0
    },
    {
      "number": 4,
      "name": "Early modern period",
      "start": "1492",
      "end": "1789",
      "duration_years": 297.0
    },
    {
      "number": 5,
      "name": "Modern period",
      "start": "1789",
      "end": "2025",
      "duration_years": 236.0
    }
  ],
  "years_between_events": [
    {
      "from": 1,
      "to": 2,
      "years": 6200.0
    },
    {
      "from": 2,
      "to": 3,
      "years": 3775.0
    },
    {
      "from": 3,
      "to": 4,
      "years": 1016.0
    },
    {
      "from": 4,
      "to": 5,
      "years": 297.0
    }
  ]
}
```

</details>
