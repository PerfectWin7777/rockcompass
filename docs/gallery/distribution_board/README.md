# distribution_board

Distribution board of a dwelling: main breaker, residual current devices, breakers, cable sections and circuits, as a single-line diagram or seen from the front. Ratings and sections come from the usual circuits of the standard chosen, or from the user.

[All the tools](../README.md) · [Guide of `distribution_board`](../../../src/rockcompass/tools/distribution_board/guide.md)

[Complete](#complete) · [Flat french](#flat-french) · [Flat panel french](#flat-panel-french) · [Small board with powers](#small-board-with-powers) · [Statement french](#statement-french) · [Uk consumer unit](#uk-consumer-unit)

## Complete

![distribution_board / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "The board of a small flat",
  "view": "single_line",
  "direction": "down",
  "standard": "NF",
  "main_rating": 45,
  "main_sensitivity": 500,
  "voltage": "230 V",
  "groups": [
    {
      "name": "kitchen",
      "rating": 63,
      "type": "A",
      "sensitivity": 30,
      "circuits": [
        {
          "kind": "cooker",
          "rating": 32,
          "section": 6
        },
        {
          "kind": "washing_machine",
          "rating": 20,
          "section": 2.5
        },
        {
          "kind": "sockets",
          "points": 8,
          "rating": 20,
          "section": 2.5
        }
      ]
    },
    {
      "name": "rooms",
      "rating": 63,
      "type": "AC",
      "sensitivity": 30,
      "circuits": [
        {
          "kind": "lighting",
          "points": 8,
          "rating": 16,
          "section": 1.5
        },
        {
          "kind": "water_heater",
          "rating": 20,
          "section": 2.5,
          "power": "2200 W"
        }
      ]
    }
  ],
  "show_numbers": true,
  "show_sections": true,
  "show_points": true,
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 16,
  "language": "en",
  "style": {
    "busbar": {
      "width": 2.6,
      "color": "orange!80!black"
    },
    "supply": {
      "width": 1.4
    },
    "main_name": {
      "label": "main breaker"
    },
    "rcd": {
      "color": "blue!70!black"
    },
    "breakers": {
      "width": 1.1
    },
    "cooker": {
      "color": "red!75!black"
    },
    "lighting": {
      "color": "teal"
    },
    "circuit_wires": {
      "width": 1.2
    },
    "conductor_strokes": {
      "show": true,
      "size": 1
    },
    "ratings": {
      "bold": true
    },
    "sections": {
      "color": "gray!80!black"
    },
    "circuit_names": {
      "size": 8,
      "italic": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "NF C 15-100, table 10-1F",
  "main_A": 45.0,
  "circuits": [
    {
      "breaker": "Q1",
      "after": "F1",
      "circuit": "cooker",
      "rating_A": 32.0,
      "section_mm2": 6.0
    },
    {
      "breaker": "Q2",
      "after": "F1",
      "circuit": "washing machine",
      "rating_A": 20.0,
      "section_mm2": 2.5
    },
    {
      "breaker": "Q3",
      "after": "F1",
      "circuit": "sockets",
      "rating_A": 20.0,
      "section_mm2": 2.5,
      "points": 8
    },
    {
      "breaker": "Q4",
      "after": "F2",
      "circuit": "lighting",
      "rating_A": 16.0,
      "section_mm2": 1.5,
      "points": 8
    },
    {
      "breaker": "Q5",
      "after": "F2",
      "circuit": "water heater",
      "rating_A": 20.0,
      "section_mm2": 2.5,
      "power_W": 2200.0,
      "current_A": 9.565
    }
  ],
  "residual_current_devices": [
    {
      "ref": "F1",
      "rating_A": 63.0,
      "needed_A": 36.0,
      "type": "A",
      "sensitivity_mA": 30.0,
      "breakers": 3
    },
    {
      "ref": "F2",
      "rating_A": 63.0,
      "needed_A": 28.0,
      "type": "AC",
      "sensitivity_mA": 30.0,
      "breakers": 2
    }
  ],
  "total_power_W": 2200.0,
  "total_current_A": 9.565,
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Flat french

![distribution_board / flat_french](flat_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "circuits": [
    {
      "kind": "cooker"
    },
    {
      "kind": "washing_machine"
    },
    {
      "kind": "lighting",
      "points": 8
    },
    {
      "kind": "lighting",
      "points": 6,
      "name": "éclairage chambres"
    },
    {
      "kind": "sockets",
      "points": 8
    },
    {
      "kind": "sockets",
      "points": 7,
      "name": "prises chambres"
    },
    {
      "kind": "kitchen_sockets",
      "points": 6
    },
    {
      "kind": "dishwasher"
    },
    {
      "kind": "oven"
    },
    {
      "kind": "water_heater"
    },
    {
      "kind": "ventilation"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "NF C 15-100, table 10-1F",
  "main_A": 45.0,
  "circuits": [
    {
      "breaker": "Q1",
      "after": "F1",
      "circuit": "cooker",
      "rating_A": 32,
      "section_mm2": 6
    },
    {
      "breaker": "Q2",
      "after": "F1",
      "circuit": "washing machine",
      "rating_A": 20,
      "section_mm2": 2.5
    },
    {
      "breaker": "Q3",
      "after": "F1",
      "circuit": "sockets",
      "rating_A": 20,
      "section_mm2": 2.5,
      "points": 8
    },
    {
      "breaker": "Q4",
      "after": "F1",
      "circuit": "kitchen sockets",
      "rating_A": 20,
      "section_mm2": 2.5,
      "points": 6
    },
    {
      "breaker": "Q5",
      "after": "F1",
      "circuit": "oven",
      "rating_A": 20,
      "section_mm2": 2.5
    },
    {
      "breaker": "Q6",
      "after": "F1",
      "circuit": "ventilation",
      "rating_A": 2,
      "section_mm2": 1.5
    },
    {
      "breaker": "Q7",
      "after": "F2",
      "circuit": "lighting",
      "rating_A": 16,
      "section_mm2": 1.5,
      "points": 8
    },
    {
      "breaker": "Q8",
      "after": "F2",
      "circuit": "éclairage chambres",
      "rating_A": 16,
      "section_mm2": 1.5,
      "points": 6
    },
    {
      "breaker": "Q9",
      "after": "F2",
      "circuit": "prises chambres",
      "rating_A": 20,
      "section_mm2": 2.5,
      "points": 7
    },
    {
      "breaker": "Q10",
      "after": "F2",
      "circuit": "dishwasher",
      "rating_A": 20,
      "section_mm2": 2.5
    },
    {
      "breaker": "Q11",
      "after": "F2",
      "circuit": "water heater",
      "rating_A": 20,
      "section_mm2": 2.5
    }
  ],
  "residual_current_devices": [
    {
      "ref": "F1",
      "rating_A": 63.0,
      "needed_A": 45.0,
      "type": "A",
      "sensitivity_mA": 30.0,
      "breakers": 6
    },
    {
      "ref": "F2",
      "rating_A": 63.0,
      "needed_A": 45.0,
      "type": "AC",
      "sensitivity_mA": 30.0,
      "breakers": 5
    }
  ],
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Flat panel french

![distribution_board / flat_panel_french](flat_panel_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "view": "panel",
  "circuits": [
    "cooker",
    "washing_machine",
    "lighting",
    "lighting",
    "sockets",
    "sockets",
    "kitchen_sockets",
    "dishwasher",
    "oven",
    "water_heater",
    "ventilation"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "NF C 15-100, table 10-1F",
  "main_A": 45.0,
  "circuits": [
    {
      "breaker": "Q1",
      "after": "F1",
      "circuit": "cooker",
      "rating_A": 32,
      "section_mm2": 6
    },
    {
      "breaker": "Q2",
      "after": "F1",
      "circuit": "washing machine",
      "rating_A": 20,
      "section_mm2": 2.5
    },
    {
      "breaker": "Q3",
      "after": "F1",
      "circuit": "sockets",
      "rating_A": 20,
      "section_mm2": 2.5
    },
    {
      "breaker": "Q4",
      "after": "F1",
      "circuit": "kitchen sockets",
      "rating_A": 20,
      "section_mm2": 2.5
    },
    {
      "breaker": "Q5",
      "after": "F1",
      "circuit": "oven",
      "rating_A": 20,
      "section_mm2": 2.5
    },
    {
      "breaker": "Q6",
      "after": "F1",
      "circuit": "ventilation",
      "rating_A": 2,
      "section_mm2": 1.5
    },
    {
      "breaker": "Q7",
      "after": "F2",
      "circuit": "lighting",
      "rating_A": 16,
      "section_mm2": 1.5
    },
    {
      "breaker": "Q8",
      "after": "F2",
      "circuit": "lighting",
      "rating_A": 16,
      "section_mm2": 1.5
    },
    {
      "breaker": "Q9",
      "after": "F2",
      "circuit": "sockets",
      "rating_A": 20,
      "section_mm2": 2.5
    },
    {
      "breaker": "Q10",
      "after": "F2",
      "circuit": "dishwasher",
      "rating_A": 20,
      "section_mm2": 2.5
    },
    {
      "breaker": "Q11",
      "after": "F2",
      "circuit": "water heater",
      "rating_A": 20,
      "section_mm2": 2.5
    }
  ],
  "residual_current_devices": [
    {
      "ref": "F1",
      "rating_A": 63.0,
      "needed_A": 45.0,
      "type": "A",
      "sensitivity_mA": 30.0,
      "breakers": 6
    },
    {
      "ref": "F2",
      "rating_A": 63.0,
      "needed_A": 45.0,
      "type": "AC",
      "sensitivity_mA": 30.0,
      "breakers": 5
    }
  ],
  "modules": 17,
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Small board with powers

![distribution_board / small_board_with_powers](small_board_with_powers.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "width": 12,
  "results": true,
  "groups": [
    {
      "type": "A",
      "circuits": [
        {
          "kind": "oven",
          "power": 3000
        },
        {
          "kind": "water_heater",
          "power": 2200
        },
        {
          "kind": "lighting",
          "power": 480,
          "points": 8
        }
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "NF C 15-100, table 10-1F",
  "main_A": 45.0,
  "circuits": [
    {
      "breaker": "Q1",
      "after": "F1",
      "circuit": "oven",
      "rating_A": 20,
      "section_mm2": 2.5,
      "power_W": 3000.0,
      "current_A": 13.043
    },
    {
      "breaker": "Q2",
      "after": "F1",
      "circuit": "water heater",
      "rating_A": 20,
      "section_mm2": 2.5,
      "power_W": 2200.0,
      "current_A": 9.565
    },
    {
      "breaker": "Q3",
      "after": "F1",
      "circuit": "lighting",
      "rating_A": 16,
      "section_mm2": 1.5,
      "points": 8,
      "power_W": 480.0,
      "current_A": 2.087
    }
  ],
  "residual_current_devices": [
    {
      "ref": "F1",
      "rating_A": 40.0,
      "needed_A": 38.0,
      "type": "A",
      "sensitivity_mA": 30.0,
      "breakers": 3
    }
  ],
  "total_power_W": 5680.0,
  "total_current_A": 24.696,
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Statement french

![distribution_board / statement_french](statement_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "statement": true,
  "width": 12,
  "unknown": [
    "In",
    "S"
  ],
  "groups": [
    {
      "type": "A",
      "circuits": [
        "cooker",
        "washing_machine"
      ]
    },
    {
      "type": "AC",
      "circuits": [
        "lighting",
        "sockets",
        "water_heater"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "NF C 15-100, table 10-1F",
  "main_A": 45.0,
  "circuits": [
    {
      "breaker": "Q1",
      "after": "F1",
      "circuit": "cooker",
      "rating_A": 32,
      "section_mm2": 6
    },
    {
      "breaker": "Q2",
      "after": "F1",
      "circuit": "washing machine",
      "rating_A": 20,
      "section_mm2": 2.5
    },
    {
      "breaker": "Q3",
      "after": "F2",
      "circuit": "lighting",
      "rating_A": 16,
      "section_mm2": 1.5
    },
    {
      "breaker": "Q4",
      "after": "F2",
      "circuit": "sockets",
      "rating_A": 20,
      "section_mm2": 2.5
    },
    {
      "breaker": "Q5",
      "after": "F2",
      "circuit": "water heater",
      "rating_A": 20,
      "section_mm2": 2.5
    }
  ],
  "residual_current_devices": [
    {
      "ref": "F1",
      "rating_A": 40.0,
      "needed_A": 26.0,
      "type": "A",
      "sensitivity_mA": 30.0,
      "breakers": 2
    },
    {
      "ref": "F2",
      "rating_A": 40.0,
      "needed_A": 38.0,
      "type": "AC",
      "sensitivity_mA": 30.0,
      "breakers": 3
    }
  ],
  "note": "teaching diagram: not a document of conformity"
}
```

</details>

## Uk consumer unit

![distribution_board / uk_consumer_unit](uk_consumer_unit.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "standard": "BS",
  "main_rating": 100,
  "groups": [
    {
      "rating": 63,
      "type": "A",
      "circuits": [
        {
          "kind": "ring",
          "name": "Sockets downstairs"
        },
        {
          "kind": "lighting",
          "name": "Lights upstairs"
        },
        "cooker"
      ]
    },
    {
      "rating": 63,
      "type": "A",
      "circuits": [
        {
          "kind": "ring",
          "name": "Sockets upstairs"
        },
        {
          "kind": "lighting",
          "name": "Lights downstairs"
        },
        "shower"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "BS 7671, usual domestic circuits",
  "main_A": 100.0,
  "circuits": [
    {
      "breaker": "Q1",
      "after": "F1",
      "circuit": "Sockets downstairs",
      "rating_A": 32,
      "section_mm2": 2.5
    },
    {
      "breaker": "Q2",
      "after": "F1",
      "circuit": "Lights upstairs",
      "rating_A": 6,
      "section_mm2": 1.5
    },
    {
      "breaker": "Q3",
      "after": "F1",
      "circuit": "cooker",
      "rating_A": 32,
      "section_mm2": 6
    },
    {
      "breaker": "Q4",
      "after": "F2",
      "circuit": "Sockets upstairs",
      "rating_A": 32,
      "section_mm2": 2.5
    },
    {
      "breaker": "Q5",
      "after": "F2",
      "circuit": "Lights downstairs",
      "rating_A": 6,
      "section_mm2": 1.5
    },
    {
      "breaker": "Q6",
      "after": "F2",
      "circuit": "shower",
      "rating_A": 40,
      "section_mm2": 10
    }
  ],
  "residual_current_devices": [
    {
      "ref": "F1",
      "rating_A": 63.0,
      "needed_A": 70.0,
      "type": "A",
      "sensitivity_mA": 30.0,
      "breakers": 3
    },
    {
      "ref": "F2",
      "rating_A": 63.0,
      "needed_A": 78.0,
      "type": "A",
      "sensitivity_mA": 30.0,
      "breakers": 3
    }
  ],
  "note": "teaching diagram: not a document of conformity"
}
```

</details>
