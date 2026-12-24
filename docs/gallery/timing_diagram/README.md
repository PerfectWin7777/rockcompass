# timing_diagram

Timing diagrams of logic signals: inputs and clocks as waves, outputs computed from gates or D, T, JK and SR flip-flops on rising or falling edges, blank outputs for exercises

[All the tools](../README.md) · [Guide of `timing_diagram`](../../../src/rockcompass/tools/timing_diagram/guide.md)

[Complete](#complete) · [Counter t flip flops](#counter-t-flip-flops) · [D flip flop](#d-flip-flop) · [Gates half adder](#gates-half-adder) · [Jk falling edge](#jk-falling-edge) · [Ripple divider](#ripple-divider) · [Timing statement](#timing-statement)

## Complete

![timing_diagram / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "D flip-flop on the rising edge",
  "signals": [
    {
      "name": "CLK",
      "clock": true,
      "period": 4,
      "start": 0
    },
    {
      "name": "D",
      "wave": "0001111100011111000011",
      "period": 2,
      "start": 0
    }
  ],
  "outputs": [
    {
      "name": "Q",
      "flip_flop": {
        "type": "D",
        "d": "D",
        "clock": "CLK",
        "edge": "rising",
        "initial": "x"
      }
    }
  ],
  "statement": false,
  "width": 12,
  "row_height": 1,
  "show": {
    "grid": true,
    "edges": true,
    "values": false,
    "time": false
  },
  "style": {
    "CLK": {
      "color": "gray!60!black",
      "width": 1.4
    },
    "D": {
      "color": "blue!80!black",
      "width": 1.8
    },
    "Q": {
      "color": "red!80!black",
      "width": 1.8,
      "label": "Q_1"
    },
    "active_edges": {
      "color": "green!50!black",
      "line": "dashed"
    },
    "unknown_state": {
      "fill": "yellow!40"
    },
    "signal_names": {
      "bold": true
    },
    "grid": {
      "color": "gray!30"
    },
    "title": {
      "size": 12
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "steps": 22,
  "waves": {
    "CLK": "0011001100110011001100",
    "D": "0001111100011111000011",
    "Q": "xx00001111000011110000"
  },
  "clock": {
    "name": "CLK",
    "period_slots": 4,
    "rising_edges": [
      2,
      6,
      10,
      14,
      18
    ],
    "falling_edges": [
      4,
      8,
      12,
      16,
      20
    ]
  },
  "flip_flops": {
    "Q": {
      "type": "D",
      "clock": "CLK",
      "edge": "rising",
      "inputs": {
        "D": "D"
      },
      "states_after_edges": "01010"
    }
  }
}
```

</details>

## Counter t flip flops

![timing_diagram / counter_t_flip_flops](counter_t_flip_flops.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "3-bit counter with T flip-flops",
  "clock": {
    "name": "CLK"
  },
  "outputs": [
    {
      "name": "Q0",
      "type": "T",
      "t": "1"
    },
    {
      "name": "Q1",
      "type": "T",
      "t": "Q0"
    },
    {
      "name": "Q2",
      "type": "T",
      "t": "Q0.Q1"
    }
  ],
  "steps": 18
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "steps": 18,
  "waves": {
    "CLK": "010101010101010101",
    "Q0": "011001100110011001",
    "Q1": "000111100001111000",
    "Q2": "000000011111111000"
  },
  "clock": {
    "name": "CLK",
    "period_slots": 2,
    "rising_edges": [
      1,
      3,
      5,
      7,
      9,
      11,
      13,
      15,
      17
    ],
    "falling_edges": [
      2,
      4,
      6,
      8,
      10,
      12,
      14,
      16
    ]
  },
  "flip_flops": {
    "Q0": {
      "type": "T",
      "clock": "CLK",
      "edge": "rising",
      "inputs": {
        "T": "1"
      },
      "states_after_edges": "101010101"
    },
    "Q1": {
      "type": "T",
      "clock": "CLK",
      "edge": "rising",
      "inputs": {
        "T": "Q0"
      },
      "states_after_edges": "011001100"
    },
    "Q2": {
      "type": "T",
      "clock": "CLK",
      "edge": "rising",
      "inputs": {
        "T": "Q0.Q1"
      },
      "states_after_edges": "000111100"
    }
  },
  "state_sequence": {
    "bits_msb_first": [
      "Q2",
      "Q1",
      "Q0"
    ],
    "values": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      0,
      1
    ]
  }
}
```

</details>

## D flip flop

![timing_diagram / d_flip_flop](d_flip_flop.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "D flip-flop on the rising edge",
  "clock": {
    "name": "CLK",
    "period": 4
  },
  "signals": {
    "D": "0001111100011111000011"
  },
  "outputs": [
    {
      "name": "Q",
      "flip_flop": {
        "type": "D",
        "d": "D",
        "initial": "x"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "steps": 22,
  "waves": {
    "CLK": "0011001100110011001100",
    "D": "0001111100011111000011",
    "Q": "xx00001111000011110000"
  },
  "clock": {
    "name": "CLK",
    "period_slots": 4,
    "rising_edges": [
      2,
      6,
      10,
      14,
      18
    ],
    "falling_edges": [
      4,
      8,
      12,
      16,
      20
    ]
  },
  "flip_flops": {
    "Q": {
      "type": "D",
      "clock": "CLK",
      "edge": "rising",
      "inputs": {
        "D": "D"
      },
      "states_after_edges": "01010"
    }
  }
}
```

</details>

## Gates half adder

![timing_diagram / gates_half_adder](gates_half_adder.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Half adder: sum and carry",
  "signals": {
    "A": "0011001101",
    "B": "0101010111"
  },
  "outputs": {
    "S": "A xor B",
    "C": "A.B"
  },
  "show": {
    "values": true,
    "time": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "steps": 10,
  "waves": {
    "A": "0011001101",
    "B": "0101010111",
    "S": "0110011010",
    "C": "0001000101"
  },
  "expressions": {
    "S": "A xor B",
    "C": "A.B"
  }
}
```

</details>

## Jk falling edge

![timing_diagram / jk_falling_edge](jk_falling_edge.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "JK flip-flop on the falling edge",
  "clock": "H",
  "signals": {
    "J": "1111000011111111",
    "K": "0000111111110000"
  },
  "outputs": {
    "Q": {
      "type": "JK",
      "j": "J",
      "k": "K",
      "edge": "falling"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "steps": 16,
  "waves": {
    "H": "0101010101010101",
    "J": "1111000011111111",
    "K": "0000111111110000",
    "Q": "0011110000110011"
  },
  "clock": {
    "name": "H",
    "period_slots": 2,
    "rising_edges": [
      1,
      3,
      5,
      7,
      9,
      11,
      13,
      15
    ],
    "falling_edges": [
      2,
      4,
      6,
      8,
      10,
      12,
      14
    ]
  },
  "flip_flops": {
    "Q": {
      "type": "JK",
      "clock": "H",
      "edge": "falling",
      "inputs": {
        "J": "J",
        "K": "K"
      },
      "states_after_edges": "1100101"
    }
  }
}
```

</details>

## Ripple divider

![timing_diagram / ripple_divider](ripple_divider.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Ripple counter: dividing the clock by 2 and by 4",
  "clock": {
    "name": "CLK"
  },
  "outputs": [
    {
      "name": "Q1",
      "type": "D",
      "d": "Q1'"
    },
    {
      "name": "Q2",
      "type": "D",
      "d": "Q2'",
      "clock": "Q1",
      "edge": "falling"
    }
  ],
  "steps": 18
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "steps": 18,
  "waves": {
    "CLK": "010101010101010101",
    "Q1": "011001100110011001",
    "Q2": "000111100001111000"
  },
  "clock": {
    "name": "CLK",
    "period_slots": 2,
    "rising_edges": [
      1,
      3,
      5,
      7,
      9,
      11,
      13,
      15,
      17
    ],
    "falling_edges": [
      2,
      4,
      6,
      8,
      10,
      12,
      14,
      16
    ]
  },
  "flip_flops": {
    "Q1": {
      "type": "D",
      "clock": "CLK",
      "edge": "rising",
      "inputs": {
        "D": "Q1'"
      },
      "states_after_edges": "101010101"
    },
    "Q2": {
      "type": "D",
      "clock": "Q1",
      "edge": "falling",
      "inputs": {
        "D": "Q2'"
      },
      "states_after_edges": "1010"
    }
  },
  "state_sequence": {
    "bits_msb_first": [
      "Q2",
      "Q1"
    ],
    "values": [
      0,
      1,
      2,
      3,
      0,
      1,
      2,
      3,
      0,
      1
    ]
  }
}
```

</details>

## Timing statement

![timing_diagram / timing_statement](timing_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: draw Q, the D flip-flop starting at 0",
  "clock": {
    "name": "CLK",
    "period": 4
  },
  "signals": {
    "D": "0001111100000111111100"
  },
  "outputs": [
    {
      "name": "Q",
      "flip_flop": {
        "type": "D",
        "d": "D"
      }
    }
  ],
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "steps": 22,
  "waves": {
    "CLK": "0011001100110011001100",
    "D": "0001111100000111111100",
    "Q": "0000001111000011111111"
  },
  "clock": {
    "name": "CLK",
    "period_slots": 4,
    "rising_edges": [
      2,
      6,
      10,
      14,
      18
    ],
    "falling_edges": [
      4,
      8,
      12,
      16,
      20
    ]
  },
  "flip_flops": {
    "Q": {
      "type": "D",
      "clock": "CLK",
      "edge": "rising",
      "inputs": {
        "D": "D"
      },
      "states_after_edges": "01011"
    }
  }
}
```

</details>
