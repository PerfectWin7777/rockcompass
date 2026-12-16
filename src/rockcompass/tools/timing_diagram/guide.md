# `timing_diagram`: timing diagrams (chronograms)

Draws the timing diagram of logic signals over time: inputs given as waves
or as a clock, and outputs computed from them, either combinational
(an expression of the signals) or sequential (a D, T, JK or SR flip-flop
triggered on the rising or falling edge of a clock). The active clock edges
are marked with arrows and dashed lines, unknown levels are hatched, and for
an exercise the outputs are left blank to be drawn.

## Specification

```json
{"title": "3-bit counter with T flip-flops", "clock": {"name": "CLK"}, "steps": 18,
 "outputs": [{"name": "Q0", "type": "T", "t": "1"},
             {"name": "Q1", "type": "T", "t": "Q0"},
             {"name": "Q2", "type": "T", "t": "Q0.Q1"}]}
```

Time is divided into slots of equal width. A wave gives one level per slot.

| Field | Meaning | Default |
|---|---|---|
| `signals` | input signals, a list or a dict `{"A": "0011"}` (aliases `inputs`, `waves`) | required |
| `signals[].name` | name of the signal | required |
| `signals[].wave` | one character per slot: `0`, `1`, `x` (unknown) or `.` (same as before); spaces and `\|` are ignored | |
| `signals[].clock` | `true` for a clock: a square wave low for half a period, then high | `false` |
| `signals[].period` | slots per clock period, even | 2 |
| `signals[].start` | level of the clock in the first slot | 0 |
| `clock` | shortcut for a clock signal put first: `"CLK"` or `{"name": "CLK", "period": 4}` | none |
| `outputs` | outputs, a list or a dict `{"S": "A xor B"}` | `[]` |
| `outputs[].expression` | a combinational output, in the syntax of `truth_table` | |
| `outputs[].flip_flop` | a flip-flop (aliases `ff`, `flipflop`); its fields may also sit in the output itself | |
| `flip_flop.type` | `"D"`, `"T"`, `"JK"` or `"SR"` | `"D"` |
| `flip_flop.d`, `t`, `j`, `k`, `s`, `r` | its inputs, as expressions of the signals and outputs | required by type |
| `flip_flop.clock` | the clock: an input signal, or a flip-flop listed before (ripple counters) | the first clock |
| `flip_flop.edge` | `"rising"` or `"falling"` | `"rising"` |
| `flip_flop.initial` | state before the first active edge: `"0"`, `"1"` or `"x"` | `"0"` |
| `steps` | number of slots | the longest wave, or 8 clock periods |
| `statement` | an exercise: the outputs left blank (a flip-flop keeps its known initial state up to the first edge) | `false` |
| `title` | title above the diagram | none |
| `width` | width of the time axis in cm | 12 |
| `row_height` | height of a row in cm | 1.0 |
| `show.grid` | dashed lines at the active clock edges, or at every slot without a clock | `true` |
| `show.edges` | arrows on the active edges of the clock | `true` |
| `show.values` | write 0 or 1 inside each level of the outputs | `false` |
| `show.time` | number the slots under the diagram | `false` |

A wave shorter than `steps` keeps its last level. A flip-flop samples its
inputs just before the active edge, so a signal that changes on the edge is
read at its old level. A combinational output can use the signals, the
flip-flops and the outputs listed before it. A level depending on an unknown
`x` is unknown unless every way of filling it gives the same result. An SR
flip-flop with S = R = 1 on an edge goes to `x`.

## What is computed

`facts` gives every wave as a string of levels, the rising and falling edges
of the first clock, each combinational expression, and for each flip-flop
its inputs and its states after each active edge. With several flip-flops
the sequence of states is read as a binary number, the last output listed
being the most significant bit.

## Examples

A half adder on two waves, with the levels and the slot numbers written:

```json
{"signals": {"A": "0011001101", "B": "0101010111"},
 "outputs": {"S": "A xor B", "C": "A.B"}, "show": {"values": true, "time": true}}
```

A JK flip-flop on the falling edge:

```json
{"clock": "H", "signals": {"J": "1111000011111111", "K": "0000111111110000"},
 "outputs": {"Q": {"type": "JK", "j": "J", "k": "K", "edge": "falling"}}}
```

A ripple counter: the second flip-flop is clocked by the first.

```json
{"clock": {"name": "CLK"}, "steps": 18,
 "outputs": [{"name": "Q1", "type": "D", "d": "Q1'"},
             {"name": "Q2", "type": "D", "d": "Q2'", "clock": "Q1", "edge": "falling"}]}
```

An exercise: draw Q for a D flip-flop starting at 0.

```json
{"title": "Exercise: draw Q", "clock": {"name": "CLK", "period": 4},
 "signals": {"D": "0001111100000111111100"},
 "outputs": [{"name": "Q", "flip_flop": {"type": "D", "d": "D"}}], "statement": true}
```
