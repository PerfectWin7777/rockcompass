# circuit

Electrical circuits: resistors, capacitors, coils, sources, meters, switches, oscilloscope.

[All the tools](../README.md) · [Guide of `circuit`](../../../src/rockcompass/tools/circuit/guide.md)

[Ac rlc solved](#ac-rlc-solved) · [American symbols unknown](#american-symbols-unknown) · [Complete](#complete) · [Led and resistor](#led-and-resistor) · [Meters and lamps](#meters-and-lamps) · [Mixed circuit no coordinates](#mixed-circuit-no-coordinates) · [Parallel motor](#parallel-motor) · [Potentiometer divider](#potentiometer-divider) · [Rc charging](#rc-charging) · [Rlc oscilloscope](#rlc-oscilloscope) · [Series lamp](#series-lamp) · [Two meshes solved](#two-meshes-solved) · [Wheatstone bridge](#wheatstone-bridge)

## Ac rlc solved

![circuit / ac_rlc_solved](ac_rlc_solved.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "results": true,
    "frequency": 50
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3.2
      ]
    },
    {
      "id": "B",
      "coords": [
        4,
        3.2
      ]
    },
    {
      "id": "C",
      "coords": [
        8,
        3.2
      ]
    },
    {
      "id": "D",
      "coords": [
        8,
        0
      ]
    },
    {
      "id": "F",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "F",
      "to_node": "A",
      "component": "ac_generator",
      "label": "U",
      "quantity": 230
    },
    {
      "from_node": "A",
      "to_node": "B",
      "component": "resistor",
      "label": "R",
      "quantity": 100,
      "current": {
        "label": "I",
        "direction": "forward"
      },
      "voltage": {
        "label": "U_R",
        "direction": "forward"
      }
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "inductor",
      "label": "L",
      "quantity": 0.5,
      "internal_resistance": 10,
      "voltage": {
        "label": "U_L",
        "direction": "forward"
      }
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "capacitor",
      "label": "C",
      "quantity": 2e-05,
      "voltage": {
        "label": "U_C",
        "direction": "forward"
      }
    },
    {
      "from_node": "D",
      "to_node": "F",
      "component": "wire"
    }
  ],
  "special_markers": [
    {
      "at_node": "F",
      "marker_type": "ground"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "ac_generator": 1,
    "capacitor": 1,
    "inductor": 1,
    "resistor": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "sinusoidal, RMS values",
    "branches": [
      {
        "branch": "U",
        "from": "F",
        "to": "A",
        "component": "ac_generator",
        "current_A": 2.091,
        "current_phase_deg": 1.081,
        "voltage_V": 230.0,
        "voltage_phase_deg": 180.0,
        "power_supplied_W": 480.7
      },
      {
        "branch": "R",
        "from": "A",
        "to": "B",
        "component": "resistor",
        "current_A": 2.091,
        "current_phase_deg": 1.081,
        "voltage_V": 209.1,
        "voltage_phase_deg": 1.081,
        "power_received_W": 437.0
      },
      {
        "branch": "L",
        "from": "B",
        "to": "C",
        "component": "inductor",
        "current_A": 2.091,
        "current_phase_deg": 1.081,
        "voltage_V": 329.0,
        "voltage_phase_deg": 87.44,
        "power_received_W": 43.7
      },
      {
        "branch": "C",
        "from": "C",
        "to": "D",
        "component": "capacitor",
        "current_A": 2.091,
        "current_phase_deg": 1.081,
        "voltage_V": 332.7,
        "voltage_phase_deg": -88.92
      }
    ],
    "potentials_V": {
      "A": 230.0,
      "B": 21.35,
      "C": 332.7,
      "D": 0.0,
      "F": 0.0
    },
    "power_supplied_W": 480.7,
    "frequency_Hz": 50.0,
    "impedance_ohm": 110.0,
    "phase_of_voltage_over_current_deg": -1.081,
    "apparent_power_VA": 480.8,
    "reactive_power_var": -9.07,
    "power_factor": 0.9998
  }
}
```

</details>

## American symbols unknown

![circuit / american_symbols_unknown](american_symbols_unknown.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Find the resistance",
  "symbols": "american",
  "series": [
    {
      "component": "battery",
      "label": "V_S",
      "quantity": "9 V"
    },
    {
      "component": "ammeter",
      "value": "30\\,\\mathrm{mA}"
    },
    {
      "component": "resistor",
      "label": "R_1",
      "quantity": "120 Ω"
    },
    {
      "component": "resistor",
      "label": "R_2",
      "quantity": "?"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "ammeter": 1,
    "battery": 1,
    "resistor": 2
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false,
  "not_solved": "R_2 has no value"
}
```

</details>

## Complete

![circuit / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "digits": 3,
  "language": "en",
  "symbols": "european",
  "decimal_comma": false,
  "series": [
    {
      "component": "battery",
      "label": "E",
      "quantity": "12 V"
    },
    {
      "component": "resistor",
      "label": "R_1",
      "quantity": "100 Ω",
      "current": "I_1"
    },
    {
      "parallel": [
        {
          "component": "resistor",
          "label": "R_2",
          "quantity": "300 Ω",
          "current": "I_2"
        },
        {
          "series": [
            {
              "component": "resistor",
              "label": "R_3",
              "quantity": "100 Ω",
              "current": "I_3"
            },
            {
              "component": "lamp",
              "label": "L",
              "quantity": "50 Ω"
            }
          ]
        }
      ]
    }
  ],
  "style": {
    "wires": {
      "width": 0.9
    },
    "E": {
      "color": "blue!80!black"
    },
    "R_1": {
      "fill": "orange!35"
    },
    "R_2": {
      "color": "green!45!black"
    },
    "L": {
      "fill": "yellow!60"
    },
    "currents": {
      "color": "red!80!black"
    },
    "I_1": {
      "label": "I"
    },
    "values": {
      "size": 9
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "lamp": 1,
    "resistor": 3
  },
  "sources": 1,
  "independent_loops": 2,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "direct current, steady state",
    "branches": [
      {
        "branch": "E",
        "from": "A",
        "to": "B",
        "component": "battery",
        "current_A": 0.06,
        "voltage_V": -12.0,
        "power_supplied_W": 0.72
      },
      {
        "branch": "R_1",
        "from": "B",
        "to": "C",
        "component": "resistor",
        "current_A": 0.06,
        "voltage_V": 6.0,
        "power_received_W": 0.36
      },
      {
        "branch": "R_2",
        "from": "C",
        "to": "D",
        "component": "resistor",
        "current_A": 0.02,
        "voltage_V": 6.0,
        "power_received_W": 0.12
      },
      {
        "branch": "R_3",
        "from": "E",
        "to": "G",
        "component": "resistor",
        "current_A": 0.04,
        "voltage_V": 4.0,
        "power_received_W": 0.16
      },
      {
        "branch": "L",
        "from": "G",
        "to": "F",
        "component": "lamp",
        "current_A": 0.04,
        "voltage_V": 2.0,
        "power_received_W": 0.08
      }
    ],
    "potentials_V": {
      "A": 0.0,
      "B": 12.0,
      "C": 6.0,
      "D": 0.0,
      "E": 6.0,
      "F": 0.0,
      "G": 2.0
    },
    "power_supplied_W": 0.72,
    "equivalent_resistance_ohm": 200.0
  }
}
```

</details>

## Led and resistor

![circuit / led_and_resistor](led_and_resistor.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "results": true
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "B",
      "coords": [
        4,
        3
      ]
    },
    {
      "id": "C",
      "coords": [
        4,
        0
      ]
    },
    {
      "id": "D",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "D",
      "to_node": "A",
      "component": "battery",
      "label": "E",
      "quantity": 9
    },
    {
      "from_node": "A",
      "to_node": "B",
      "component": "resistor",
      "label": "R",
      "quantity": 470,
      "current": {
        "label": "I",
        "direction": "forward"
      },
      "voltage": {
        "label": "U_R",
        "direction": "forward"
      }
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "led",
      "label": "D",
      "quantity": 1.8,
      "voltage": {
        "label": "U_D",
        "direction": "forward"
      }
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "wire"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "led": 1,
    "resistor": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "direct current, steady state",
    "branches": [
      {
        "branch": "E",
        "from": "D",
        "to": "A",
        "component": "battery",
        "current_A": 0.01532,
        "voltage_V": -9.0,
        "power_supplied_W": 0.1379
      },
      {
        "branch": "R",
        "from": "A",
        "to": "B",
        "component": "resistor",
        "current_A": 0.01532,
        "voltage_V": 7.2,
        "power_received_W": 0.1103
      },
      {
        "branch": "D",
        "from": "B",
        "to": "C",
        "component": "led",
        "current_A": 0.01532,
        "voltage_V": 1.8,
        "power_received_W": 0.02757,
        "state": "conducting"
      }
    ],
    "potentials_V": {
      "A": 9.0,
      "B": 1.8,
      "C": 0.0,
      "D": 0.0
    },
    "power_supplied_W": 0.1379
  }
}
```

</details>

## Meters and lamps

![circuit / meters_and_lamps](meters_and_lamps.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "results": true
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3.4
      ]
    },
    {
      "id": "B",
      "coords": [
        3.2,
        3.4
      ]
    },
    {
      "id": "C",
      "coords": [
        5.6,
        3.4
      ]
    },
    {
      "id": "D",
      "coords": [
        10,
        3.4
      ]
    },
    {
      "id": "E",
      "coords": [
        10,
        0
      ]
    },
    {
      "id": "G",
      "coords": [
        5.6,
        0
      ]
    },
    {
      "id": "F",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "F",
      "to_node": "A",
      "component": "cell",
      "label": "E",
      "quantity": 4.5,
      "internal_resistance": 1.5
    },
    {
      "from_node": "A",
      "to_node": "B",
      "component": "switch_closed",
      "label": "K"
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "ammeter"
    },
    {
      "from_node": "C",
      "to_node": "G",
      "component": "lamp",
      "label": "L_1",
      "quantity": 30
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "wire"
    },
    {
      "from_node": "D",
      "to_node": "E",
      "component": "lamp",
      "label": "L_2",
      "quantity": 20,
      "voltage": {
        "label": "U",
        "direction": "forward"
      }
    },
    {
      "from_node": "E",
      "to_node": "G",
      "component": "wire"
    },
    {
      "from_node": "G",
      "to_node": "F",
      "component": "wire"
    }
  ],
  "junction_dots": [
    "C",
    "G"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "ammeter": 1,
    "cell": 1,
    "lamp": 2,
    "switch_closed": 1
  },
  "sources": 1,
  "independent_loops": 2,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "direct current, steady state",
    "branches": [
      {
        "branch": "E",
        "from": "F",
        "to": "A",
        "component": "cell",
        "current_A": 0.3333,
        "voltage_V": -4.0,
        "power_supplied_W": 1.333
      },
      {
        "branch": "K",
        "from": "A",
        "to": "B",
        "component": "switch_closed",
        "current_A": 0.3333,
        "voltage_V": 0.0
      },
      {
        "branch": "ammeter_1",
        "from": "B",
        "to": "C",
        "component": "ammeter",
        "current_A": 0.3333,
        "voltage_V": 0.0
      },
      {
        "branch": "L_1",
        "from": "C",
        "to": "G",
        "component": "lamp",
        "current_A": 0.1333,
        "voltage_V": 4.0,
        "power_received_W": 0.5333
      },
      {
        "branch": "L_2",
        "from": "D",
        "to": "E",
        "component": "lamp",
        "current_A": 0.2,
        "voltage_V": 4.0,
        "power_received_W": 0.8
      }
    ],
    "potentials_V": {
      "A": 4.0,
      "B": 4.0,
      "C": 4.0,
      "D": 4.0,
      "E": 0.0,
      "G": 0.0,
      "F": 0.0
    },
    "power_supplied_W": 1.333,
    "equivalent_resistance_ohm": 12.0
  }
}
```

</details>

## Mixed circuit no coordinates

![circuit / mixed_circuit_no_coordinates](mixed_circuit_no_coordinates.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "series": [
    {
      "component": "battery",
      "label": "E",
      "quantity": "12 V"
    },
    {
      "component": "resistor",
      "label": "R_1",
      "quantity": "100 Ω",
      "current": "I_1"
    },
    {
      "parallel": [
        {
          "component": "resistor",
          "label": "R_2",
          "quantity": "300 Ω",
          "current": "I_2"
        },
        {
          "series": [
            {
              "component": "resistor",
              "label": "R_3",
              "quantity": "100 Ω",
              "current": "I_3"
            },
            {
              "component": "lamp",
              "label": "L",
              "quantity": "50 Ω"
            }
          ]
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
  "components": {
    "battery": 1,
    "lamp": 1,
    "resistor": 3
  },
  "sources": 1,
  "independent_loops": 2,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "direct current, steady state",
    "branches": [
      {
        "branch": "E",
        "from": "A",
        "to": "B",
        "component": "battery",
        "current_A": 0.06,
        "voltage_V": -12.0,
        "power_supplied_W": 0.72
      },
      {
        "branch": "R_1",
        "from": "B",
        "to": "C",
        "component": "resistor",
        "current_A": 0.06,
        "voltage_V": 6.0,
        "power_received_W": 0.36
      },
      {
        "branch": "R_2",
        "from": "C",
        "to": "D",
        "component": "resistor",
        "current_A": 0.02,
        "voltage_V": 6.0,
        "power_received_W": 0.12
      },
      {
        "branch": "R_3",
        "from": "E",
        "to": "G",
        "component": "resistor",
        "current_A": 0.04,
        "voltage_V": 4.0,
        "power_received_W": 0.16
      },
      {
        "branch": "L",
        "from": "G",
        "to": "F",
        "component": "lamp",
        "current_A": 0.04,
        "voltage_V": 2.0,
        "power_received_W": 0.08
      }
    ],
    "potentials_V": {
      "A": 0.0,
      "B": 12.0,
      "C": 6.0,
      "D": 0.0,
      "E": 6.0,
      "F": 0.0,
      "G": 2.0
    },
    "power_supplied_W": 0.72,
    "equivalent_resistance_ohm": 200.0
  }
}
```

</details>

## Parallel motor

![circuit / parallel_motor](parallel_motor.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 1.1
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "N1",
      "coords": [
        3,
        3
      ]
    },
    {
      "id": "C",
      "coords": [
        6,
        3
      ]
    },
    {
      "id": "D",
      "coords": [
        6,
        0
      ]
    },
    {
      "id": "N2",
      "coords": [
        3,
        0
      ]
    },
    {
      "id": "F",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "F",
      "to_node": "A",
      "component": "battery",
      "label": "E",
      "value": "12\\,\\mathrm{V}"
    },
    {
      "from_node": "A",
      "to_node": "N1",
      "component": "switch_closed",
      "label": "K",
      "current": {
        "label": "I",
        "direction": "forward"
      }
    },
    {
      "from_node": "N1",
      "to_node": "C",
      "component": "wire"
    },
    {
      "from_node": "N1",
      "to_node": "N2",
      "component": "motor",
      "label": "M"
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "resistor",
      "label": "R",
      "value": "100\\,\\Omega",
      "voltage": {
        "label": "U_R",
        "direction": "backward"
      }
    },
    {
      "from_node": "D",
      "to_node": "N2",
      "component": "wire"
    },
    {
      "from_node": "N2",
      "to_node": "F",
      "component": "wire"
    }
  ],
  "junction_dots": [
    "N1",
    "N2"
  ],
  "node_labels": [
    {
      "node_id": "N1",
      "label": "N_1",
      "position": "above"
    },
    {
      "node_id": "N2",
      "label": "N_2",
      "position": "below"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "motor": 1,
    "resistor": 1,
    "switch_closed": 1
  },
  "sources": 1,
  "independent_loops": 2,
  "connected_parts": 1,
  "open_switch": false,
  "not_solved": "M has no value"
}
```

</details>

## Potentiometer divider

![circuit / potentiometer_divider](potentiometer_divider.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "results": true,
    "thevenin": "R"
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        4
      ]
    },
    {
      "id": "B",
      "coords": [
        3.4,
        4
      ]
    },
    {
      "id": "G",
      "coords": [
        3.4,
        0
      ]
    },
    {
      "id": "F",
      "coords": [
        0,
        0
      ]
    },
    {
      "id": "C",
      "coords": [
        5,
        2
      ]
    },
    {
      "id": "D",
      "coords": [
        7.4,
        2
      ]
    },
    {
      "id": "H",
      "coords": [
        7.4,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "F",
      "to_node": "A",
      "component": "battery",
      "label": "E",
      "quantity": 12
    },
    {
      "from_node": "A",
      "to_node": "B",
      "component": "wire"
    },
    {
      "from_node": "B",
      "to_node": "G",
      "component": "potentiometer",
      "label": "P",
      "quantity": 1000,
      "wiper": "C",
      "position": 0.5
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "wire"
    },
    {
      "from_node": "D",
      "to_node": "H",
      "component": "resistor",
      "label": "R",
      "quantity": 1000,
      "voltage": {
        "label": "U",
        "direction": "forward"
      }
    },
    {
      "from_node": "H",
      "to_node": "G",
      "component": "wire"
    },
    {
      "from_node": "G",
      "to_node": "F",
      "component": "wire"
    }
  ],
  "junction_dots": [
    "G"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "potentiometer": 1,
    "resistor": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "direct current, steady state",
    "branches": [
      {
        "branch": "E",
        "from": "F",
        "to": "A",
        "component": "battery",
        "current_A": 0.0144,
        "voltage_V": -12.0,
        "power_supplied_W": 0.1728
      },
      {
        "branch": "P",
        "from": "B",
        "to": "G",
        "component": "potentiometer",
        "current_A": 0.0144,
        "current_after_the_wiper_A": 0.0096,
        "voltage_V": 12.0
      },
      {
        "branch": "R",
        "from": "D",
        "to": "H",
        "component": "resistor",
        "current_A": 0.0048,
        "voltage_V": 4.8,
        "power_received_W": 0.02304
      }
    ],
    "potentials_V": {
      "A": 12.0,
      "B": 12.0,
      "G": 0.0,
      "F": 0.0,
      "C": 4.8,
      "D": 4.8,
      "H": 0.0
    },
    "power_supplied_W": 0.1728,
    "equivalent_resistance_ohm": 833.3,
    "thevenin": {
      "between": [
        "D",
        "H"
      ],
      "emf_V": 6.0,
      "resistance_ohm": 250.0,
      "seen_by": "R",
      "short_circuit_current_A": 0.024
    }
  }
}
```

</details>

## Rc charging

![circuit / rc_charging](rc_charging.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "nodes": [
    {
      "id": "P",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "Q",
      "coords": [
        4,
        3
      ]
    },
    {
      "id": "S",
      "coords": [
        4,
        0
      ]
    },
    {
      "id": "N",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "N",
      "to_node": "P",
      "component": "battery",
      "label": "E",
      "value": "12\\,\\mathrm{V}"
    },
    {
      "from_node": "P",
      "to_node": "Q",
      "component": "switch_open",
      "label": "K"
    },
    {
      "from_node": "Q",
      "to_node": "S",
      "component": "resistor",
      "label": "R",
      "current": {
        "label": "i",
        "direction": "forward"
      },
      "voltage": {
        "label": "u_R",
        "direction": "forward"
      }
    },
    {
      "from_node": "S",
      "to_node": "N",
      "component": "capacitor",
      "label": "C",
      "voltage": {
        "label": "u_C",
        "direction": "forward"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "capacitor": 1,
    "resistor": 1,
    "switch_open": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": true,
  "not_solved": "R has no value"
}
```

</details>

## Rlc oscilloscope

![circuit / rlc_oscilloscope](rlc_oscilloscope.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 1.0
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "B",
      "coords": [
        4,
        3
      ]
    },
    {
      "id": "C",
      "coords": [
        8,
        3
      ]
    },
    {
      "id": "D",
      "coords": [
        8,
        0
      ]
    },
    {
      "id": "M",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "A",
      "to_node": "B",
      "component": "resistor",
      "label": "R",
      "value": "50\\,\\Omega",
      "current": {
        "label": "i(t)",
        "direction": "forward"
      },
      "voltage": {
        "label": "u_R(t)",
        "direction": "forward"
      }
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "inductor",
      "label": "L",
      "value": "0.1\\,\\mathrm{H}"
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "capacitor",
      "label": "C",
      "value": "10\\,\\mu\\mathrm{F}"
    },
    {
      "from_node": "D",
      "to_node": "M",
      "component": "wire"
    },
    {
      "from_node": "M",
      "to_node": "A",
      "component": "ac_generator",
      "label": "\\text{Signal generator}"
    }
  ],
  "special_markers": [
    {
      "at_node": "M",
      "marker_type": "ground"
    },
    {
      "at_node": "A",
      "marker_type": "oscilloscope_ch1"
    },
    {
      "at_node": "B",
      "marker_type": "oscilloscope_ch2"
    }
  ],
  "node_labels": [
    {
      "node_id": "A",
      "label": "A",
      "position": "left"
    },
    {
      "node_id": "B",
      "label": "B",
      "position": "below"
    },
    {
      "node_id": "M",
      "label": "M",
      "position": "left"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "ac_generator": 1,
    "capacitor": 1,
    "inductor": 1,
    "resistor": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false,
  "not_solved": "\\text{Signal generator} has no value"
}
```

</details>

## Series lamp

![circuit / series_lamp](series_lamp.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 1.0
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "B",
      "coords": [
        4,
        3
      ]
    },
    {
      "id": "C",
      "coords": [
        4,
        0
      ]
    },
    {
      "id": "D",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "D",
      "to_node": "A",
      "component": "battery",
      "label": "E",
      "value": "6\\,\\mathrm{V}"
    },
    {
      "from_node": "A",
      "to_node": "B",
      "component": "switch_closed",
      "label": "K"
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "resistor",
      "label": "R",
      "value": "100\\,\\Omega"
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "lamp",
      "label": "L"
    }
  ],
  "node_labels": [
    {
      "node_id": "A",
      "label": "A",
      "position": "above left"
    },
    {
      "node_id": "B",
      "label": "B",
      "position": "above right"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "lamp": 1,
    "resistor": 1,
    "switch_closed": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false,
  "not_solved": "L has no value"
}
```

</details>

## Two meshes solved

![circuit / two_meshes_solved](two_meshes_solved.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "results": true
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3.2
      ]
    },
    {
      "id": "B",
      "coords": [
        4.4,
        3.2
      ]
    },
    {
      "id": "C",
      "coords": [
        9.2,
        3.2
      ]
    },
    {
      "id": "D",
      "coords": [
        9.2,
        0
      ]
    },
    {
      "id": "E",
      "coords": [
        4.4,
        0
      ]
    },
    {
      "id": "F",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "F",
      "to_node": "A",
      "component": "battery",
      "label": "E_1",
      "quantity": 12,
      "internal_resistance": 1
    },
    {
      "from_node": "A",
      "to_node": "B",
      "component": "resistor",
      "label": "R_1",
      "quantity": 100,
      "current": {
        "label": "I_1"
      }
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "resistor",
      "label": "R_2",
      "quantity": 220,
      "current": {
        "label": "I_2",
        "direction": "backward"
      }
    },
    {
      "from_node": "D",
      "to_node": "C",
      "component": "battery",
      "label": "E_2",
      "quantity": 6
    },
    {
      "from_node": "B",
      "to_node": "E",
      "component": "resistor",
      "label": "R_3",
      "quantity": 150,
      "current": {
        "label": "I_3"
      },
      "voltage": {
        "label": "U_3"
      }
    },
    {
      "from_node": "F",
      "to_node": "E"
    },
    {
      "from_node": "E",
      "to_node": "D"
    }
  ],
  "junction_dots": [
    "B",
    "E"
  ],
  "node_labels": [
    {
      "node_id": "B",
      "label": "A",
      "position": "above"
    },
    {
      "node_id": "E",
      "label": "B",
      "position": "below"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 2,
    "resistor": 3
  },
  "sources": 2,
  "independent_loops": 2,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "direct current, steady state",
    "branches": [
      {
        "branch": "E_1",
        "from": "F",
        "to": "A",
        "component": "battery",
        "current_A": 0.05031,
        "voltage_V": -11.95,
        "power_supplied_W": 0.6011
      },
      {
        "branch": "R_1",
        "from": "A",
        "to": "B",
        "component": "resistor",
        "current_A": 0.05031,
        "voltage_V": 5.031,
        "power_received_W": 0.2531
      },
      {
        "branch": "R_2",
        "from": "B",
        "to": "C",
        "component": "resistor",
        "current_A": 0.004178,
        "voltage_V": 0.9191,
        "power_received_W": 0.00384
      },
      {
        "branch": "E_2",
        "from": "D",
        "to": "C",
        "component": "battery",
        "current_A": -0.004178,
        "voltage_V": -6.0,
        "power_supplied_W": -0.02507
      },
      {
        "branch": "R_3",
        "from": "B",
        "to": "E",
        "component": "resistor",
        "current_A": 0.04613,
        "voltage_V": 6.919,
        "power_received_W": 0.3192
      }
    ],
    "potentials_V": {
      "A": 11.95,
      "B": 6.919,
      "C": 6.0,
      "D": 0.0,
      "E": 0.0,
      "F": 0.0
    },
    "power_supplied_W": 0.5761
  }
}
```

</details>

## Wheatstone bridge

![circuit / wheatstone_bridge](wheatstone_bridge.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "results": true
  },
  "nodes": [
    {
      "id": "P",
      "coords": [
        0,
        0
      ]
    },
    {
      "id": "C",
      "coords": [
        4,
        2.8
      ]
    },
    {
      "id": "Q",
      "coords": [
        8,
        0
      ]
    },
    {
      "id": "D",
      "coords": [
        4,
        -2.8
      ]
    },
    {
      "id": "M",
      "coords": [
        0,
        -4.6
      ]
    },
    {
      "id": "N",
      "coords": [
        8,
        -4.6
      ]
    }
  ],
  "branches": [
    {
      "from_node": "P",
      "to_node": "C",
      "component": "resistor",
      "label": "R_1",
      "quantity": 100
    },
    {
      "from_node": "C",
      "to_node": "Q",
      "component": "resistor",
      "label": "R_2",
      "quantity": 200
    },
    {
      "from_node": "P",
      "to_node": "D",
      "component": "resistor",
      "label": "R_3",
      "quantity": 150
    },
    {
      "from_node": "D",
      "to_node": "Q",
      "component": "thermistor",
      "label": "R_4",
      "quantity": 320
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "galvanometer",
      "current": {
        "label": "I_G",
        "direction": "forward"
      }
    },
    {
      "from_node": "N",
      "to_node": "M",
      "component": "battery",
      "label": "E",
      "quantity": 6
    },
    {
      "from_node": "M",
      "to_node": "P",
      "component": "wire"
    },
    {
      "from_node": "Q",
      "to_node": "N",
      "component": "wire"
    }
  ],
  "junction_dots": [
    "P",
    "Q",
    "C",
    "D"
  ],
  "node_labels": [
    {
      "node_id": "P",
      "label": "A",
      "position": "left"
    },
    {
      "node_id": "Q",
      "label": "B",
      "position": "right"
    },
    {
      "node_id": "C",
      "label": "C",
      "position": "above"
    },
    {
      "node_id": "D",
      "label": "D",
      "position": "below"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "galvanometer": 1,
    "resistor": 3,
    "thermistor": 1
  },
  "sources": 1,
  "independent_loops": 3,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "direct current, steady state",
    "branches": [
      {
        "branch": "R_1",
        "from": "P",
        "to": "C",
        "component": "resistor",
        "current_A": 0.01966,
        "voltage_V": 1.966,
        "power_received_W": 0.03867
      },
      {
        "branch": "R_2",
        "from": "C",
        "to": "Q",
        "component": "resistor",
        "current_A": 0.02017,
        "voltage_V": 4.034,
        "power_received_W": 0.08135
      },
      {
        "branch": "R_3",
        "from": "P",
        "to": "D",
        "component": "resistor",
        "current_A": 0.01311,
        "voltage_V": 1.966,
        "power_received_W": 0.02578
      },
      {
        "branch": "R_4",
        "from": "D",
        "to": "Q",
        "component": "thermistor",
        "current_A": 0.01261,
        "voltage_V": 4.034,
        "power_received_W": 0.05084
      },
      {
        "branch": "galvanometer_1",
        "from": "C",
        "to": "D",
        "component": "galvanometer",
        "current_A": -0.0005042,
        "voltage_V": 0.0
      },
      {
        "branch": "E",
        "from": "N",
        "to": "M",
        "component": "battery",
        "current_A": 0.03277,
        "voltage_V": -6.0,
        "power_supplied_W": 0.1966
      }
    ],
    "potentials_V": {
      "P": 6.0,
      "C": 4.034,
      "Q": 0.0,
      "D": 4.034,
      "M": 6.0,
      "N": 0.0
    },
    "power_supplied_W": 0.1966,
    "equivalent_resistance_ohm": 183.1
  }
}
```

</details>
