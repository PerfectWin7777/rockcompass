# beam

Beams on supports: reactions, shear force, bending moment and deflection diagrams.

[All the tools](../README.md) · [Guide of `beam`](../../../src/rockcompass/tools/beam/guide.md)

[Cantilever triangular](#cantilever-triangular) · [Complete](#complete) · [Continuous beam](#continuous-beam) · [Exercise statement](#exercise-statement) · [Fixed both ends comma](#fixed-both-ends-comma) · [Overhang couple](#overhang-couple) · [Propped cantilever](#propped-cantilever) · [Simply supported](#simply-supported)

## Cantilever triangular

![beam / cantilever_triangular](cantilever_triangular.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "length": 3,
  "supports": [
    {
      "name": "A",
      "x": 0,
      "type": "fixed"
    }
  ],
  "point_loads": [
    {
      "name": "P",
      "x": 3,
      "value": 10
    }
  ],
  "distributed_loads": [
    {
      "x_start": 0,
      "x_end": 3,
      "q_start": 0,
      "q_end": 6
    }
  ],
  "show": {
    "reactions": "values"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": false,
  "degree_of_indeterminacy": 0,
  "total_load": 19.0,
  "reactions": {
    "A": {
      "x": 0.0,
      "type": "fixed",
      "vertical": 19.0,
      "moment": 48.0
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 19.0
    },
    {
      "x": 3.0,
      "left": 10.0
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": -48.0
    },
    {
      "x": 3.0,
      "left": 0.0
    }
  ],
  "max_moment": {
    "value": -48.0,
    "x": 0.0
  },
  "max_hogging_moment": {
    "value": -48.0,
    "x": 0.0
  },
  "max_shear": 19.0,
  "max_deflection": {
    "x": 3.0,
    "EI_times_deflection": -134.55
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>

## Complete

![beam / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Simply supported beam",
  "length": 6,
  "length_unit": "m",
  "force_unit": "kN",
  "supports": [
    {
      "name": "A",
      "x": 0,
      "type": "pin"
    },
    {
      "name": "B",
      "x": 6,
      "type": "roller"
    }
  ],
  "point_loads": [
    {
      "name": "F",
      "x": 2,
      "value": 20
    }
  ],
  "distributed_loads": [
    {
      "name": "q",
      "x_start": 0,
      "x_end": 6,
      "q_start": 10,
      "q_end": 10
    }
  ],
  "show": {
    "load_values": true,
    "dimensions": true,
    "reactions": "values",
    "shear": "drawn",
    "moment": "drawn",
    "deflection": "none",
    "values": true,
    "max_moment": true
  },
  "moment_positive_down": true,
  "shear_convention": "left",
  "shear_symbol": "V",
  "decimal_sign": ".",
  "decimals": 2,
  "style": {
    "beam": {
      "fill": "gray!25"
    },
    "F": {
      "color": "red!80!black",
      "width": 2,
      "length": 1.6
    },
    "q": {
      "color": "blue!80!black",
      "fill": "blue!10",
      "label": "g"
    },
    "reactions": {
      "color": "green!50!black"
    },
    "shear": {
      "color": "orange!90!black",
      "fill": "orange!25"
    },
    "moment": {
      "color": "violet",
      "fill": "violet!15"
    },
    "M_max": {
      "bold": true
    },
    "dimensions": {
      "color": "gray"
    },
    "title": {
      "size": 13
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": false,
  "degree_of_indeterminacy": 0,
  "total_load": 80.0,
  "reactions": {
    "A": {
      "x": 0.0,
      "type": "pin",
      "vertical": 43.3333
    },
    "B": {
      "x": 6.0,
      "type": "roller",
      "vertical": 36.6667
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 43.3333
    },
    {
      "x": 2.0,
      "left": 23.3333,
      "right": 3.3333
    },
    {
      "x": 6.0,
      "left": -36.6667
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": 0.0
    },
    {
      "x": 2.0,
      "left": 66.6667,
      "right": 66.6667
    },
    {
      "x": 6.0,
      "left": 0.0
    }
  ],
  "max_moment": {
    "value": 67.2222,
    "x": 2.3333
  },
  "max_sagging_moment": {
    "value": 67.2222,
    "x": 2.3333
  },
  "max_shear": 43.3333,
  "zero_shear_at": [
    2.3333
  ],
  "max_deflection": {
    "x": 2.9149,
    "EI_times_deflection": -245.6534
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>

## Continuous beam

![beam / continuous_beam](continuous_beam.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Continuous beam over three supports",
  "length": 10,
  "supports": [
    {
      "name": "A",
      "x": 0,
      "type": "pin"
    },
    {
      "name": "B",
      "x": 5,
      "type": "roller"
    },
    {
      "name": "C",
      "x": 10,
      "type": "roller"
    }
  ],
  "point_loads": [
    {
      "name": "P",
      "x": 7.5,
      "value": 40
    }
  ],
  "distributed_loads": [
    {
      "name": "q",
      "x_start": 0,
      "x_end": 5,
      "q_start": 12
    }
  ],
  "EI": 35000,
  "show": {
    "reactions": "values",
    "deflection": "drawn"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": true,
  "degree_of_indeterminacy": 1,
  "total_load": 100.0,
  "reactions": {
    "A": {
      "x": 0.0,
      "type": "pin",
      "vertical": 22.5
    },
    "B": {
      "x": 5.0,
      "type": "roller",
      "vertical": 65.0
    },
    "C": {
      "x": 10.0,
      "type": "roller",
      "vertical": 12.5
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 22.5
    },
    {
      "x": 5.0,
      "left": -37.5,
      "right": 27.5
    },
    {
      "x": 7.5,
      "left": 27.5,
      "right": -12.5
    },
    {
      "x": 10.0,
      "left": -12.5
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": 0.0
    },
    {
      "x": 5.0,
      "left": -37.5,
      "right": -37.5
    },
    {
      "x": 7.5,
      "left": 31.25,
      "right": 31.25
    },
    {
      "x": 10.0,
      "left": 0.0
    }
  ],
  "max_moment": {
    "value": -37.5,
    "x": 5.0
  },
  "max_sagging_moment": {
    "value": 31.25,
    "x": 7.5
  },
  "max_hogging_moment": {
    "value": -37.5,
    "x": 5.0
  },
  "max_shear": 37.5,
  "zero_shear_at": [
    1.875
  ],
  "max_deflection": {
    "x": 7.7639,
    "EI_times_deflection": -46.5847,
    "value": -0.00133099,
    "unit": "m",
    "value_mm": -1.331
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>

## Exercise statement

![beam / exercise_statement](exercise_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "length": 6,
  "supports": [
    {
      "name": "A",
      "x": 0,
      "type": "pin"
    },
    {
      "name": "B",
      "x": 6,
      "type": "roller"
    }
  ],
  "point_loads": [
    {
      "name": "F",
      "x": 2,
      "value": 20
    }
  ],
  "distributed_loads": [
    {
      "name": "q",
      "x_start": 0,
      "x_end": 6,
      "q_start": 10
    }
  ],
  "show": {
    "reactions": "unknown",
    "shear": "none",
    "moment": "none"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": false,
  "degree_of_indeterminacy": 0,
  "total_load": 80.0,
  "reactions": {
    "A": {
      "x": 0.0,
      "type": "pin",
      "vertical": 43.3333
    },
    "B": {
      "x": 6.0,
      "type": "roller",
      "vertical": 36.6667
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 43.3333
    },
    {
      "x": 2.0,
      "left": 23.3333,
      "right": 3.3333
    },
    {
      "x": 6.0,
      "left": -36.6667
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": 0.0
    },
    {
      "x": 2.0,
      "left": 66.6667,
      "right": 66.6667
    },
    {
      "x": 6.0,
      "left": 0.0
    }
  ],
  "max_moment": {
    "value": 67.2222,
    "x": 2.3333
  },
  "max_sagging_moment": {
    "value": 67.2222,
    "x": 2.3333
  },
  "max_shear": 43.3333,
  "zero_shear_at": [
    2.3333
  ],
  "max_deflection": {
    "x": 2.9149,
    "EI_times_deflection": -245.6534
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>

## Fixed both ends comma

![beam / fixed_both_ends_comma](fixed_both_ends_comma.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "length": 5,
  "supports": [
    {
      "name": "A",
      "x": 0,
      "type": "fixed"
    },
    {
      "name": "B",
      "x": 5,
      "type": "fixed"
    }
  ],
  "point_loads": [
    {
      "name": "P",
      "x": 2,
      "value": 25
    }
  ],
  "show": {
    "reactions": "values"
  },
  "shear_symbol": "T",
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": true,
  "degree_of_indeterminacy": 2,
  "total_load": 25.0,
  "reactions": {
    "A": {
      "x": 0.0,
      "type": "fixed",
      "vertical": 16.2,
      "moment": 18.0
    },
    "B": {
      "x": 5.0,
      "type": "fixed",
      "vertical": 8.8,
      "moment": -12.0
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 16.2
    },
    {
      "x": 2.0,
      "left": 16.2,
      "right": -8.8
    },
    {
      "x": 5.0,
      "left": -8.8
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": -18.0
    },
    {
      "x": 2.0,
      "left": 14.4,
      "right": 14.4
    },
    {
      "x": 5.0,
      "left": -12.0
    }
  ],
  "max_moment": {
    "value": -18.0,
    "x": 0.0
  },
  "max_sagging_moment": {
    "value": 14.4,
    "x": 2.0
  },
  "max_hogging_moment": {
    "value": -18.0,
    "x": 0.0
  },
  "max_shear": 16.2,
  "max_deflection": {
    "x": 2.2727,
    "EI_times_deflection": -14.876
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>

## Overhang couple

![beam / overhang_couple](overhang_couple.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "length": 8,
  "supports": [
    {
      "name": "A",
      "x": 1,
      "type": "pin"
    },
    {
      "name": "B",
      "x": 6,
      "type": "roller"
    }
  ],
  "point_loads": [
    {
      "name": "F",
      "x": 8,
      "value": 12
    }
  ],
  "distributed_loads": [
    {
      "name": "q",
      "x_start": 1,
      "x_end": 6,
      "q_start": 8
    }
  ],
  "couples": [
    {
      "name": "C",
      "x": 3.5,
      "value": 15
    }
  ],
  "show": {
    "reactions": "values",
    "moment": "blank"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": false,
  "degree_of_indeterminacy": 0,
  "total_load": 52.0,
  "reactions": {
    "A": {
      "x": 1.0,
      "type": "pin",
      "vertical": 18.2
    },
    "B": {
      "x": 6.0,
      "type": "roller",
      "vertical": 33.8
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 0.0
    },
    {
      "x": 1.0,
      "left": 0.0,
      "right": 18.2
    },
    {
      "x": 3.5,
      "left": -1.8,
      "right": -1.8
    },
    {
      "x": 6.0,
      "left": -21.8,
      "right": 12.0
    },
    {
      "x": 8.0,
      "left": 12.0
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": 0.0
    },
    {
      "x": 1.0,
      "left": 0.0,
      "right": 0.0
    },
    {
      "x": 3.5,
      "left": 20.5,
      "right": 5.5
    },
    {
      "x": 6.0,
      "left": -24.0,
      "right": -24.0
    },
    {
      "x": 8.0,
      "left": 0.0
    }
  ],
  "max_moment": {
    "value": -24.0,
    "x": 6.0
  },
  "max_sagging_moment": {
    "value": 20.7025,
    "x": 3.275
  },
  "max_hogging_moment": {
    "value": -24.0,
    "x": 6.0
  },
  "max_shear": 21.8,
  "zero_shear_at": [
    3.275
  ],
  "max_deflection": {
    "x": 8.0,
    "EI_times_deflection": -34.9167
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>

## Propped cantilever

![beam / propped_cantilever](propped_cantilever.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Propped cantilever (statically indeterminate)",
  "length": 6,
  "supports": [
    {
      "name": "A",
      "x": 0,
      "type": "fixed"
    },
    {
      "name": "B",
      "x": 6,
      "type": "roller"
    }
  ],
  "distributed_loads": [
    {
      "name": "q",
      "x_start": 0,
      "x_end": 6,
      "q_start": 10
    }
  ],
  "EI": 20000,
  "show": {
    "reactions": "values",
    "deflection": "drawn"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": true,
  "degree_of_indeterminacy": 1,
  "total_load": 60.0,
  "reactions": {
    "A": {
      "x": 0.0,
      "type": "fixed",
      "vertical": 37.5,
      "moment": 45.0
    },
    "B": {
      "x": 6.0,
      "type": "roller",
      "vertical": 22.5
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 37.5
    },
    {
      "x": 6.0,
      "left": -22.5
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": -45.0
    },
    {
      "x": 6.0,
      "left": 0.0
    }
  ],
  "max_moment": {
    "value": -45.0,
    "x": 0.0
  },
  "max_sagging_moment": {
    "value": 25.3125,
    "x": 3.75
  },
  "max_hogging_moment": {
    "value": -45.0,
    "x": 0.0
  },
  "max_shear": 37.5,
  "zero_shear_at": [
    3.75
  ],
  "max_deflection": {
    "x": 3.4708,
    "EI_times_deflection": -70.1929,
    "value": -0.00350965,
    "unit": "m",
    "value_mm": -3.5096
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>

## Simply supported

![beam / simply_supported](simply_supported.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Simply supported beam",
  "length": 6,
  "supports": [
    {
      "name": "A",
      "x": 0,
      "type": "pin"
    },
    {
      "name": "B",
      "x": 6,
      "type": "roller"
    }
  ],
  "point_loads": [
    {
      "name": "F",
      "x": 2,
      "value": 20
    }
  ],
  "distributed_loads": [
    {
      "name": "q",
      "x_start": 0,
      "x_end": 6,
      "q_start": 10
    }
  ],
  "show": {
    "reactions": "values"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": false,
  "degree_of_indeterminacy": 0,
  "total_load": 80.0,
  "reactions": {
    "A": {
      "x": 0.0,
      "type": "pin",
      "vertical": 43.3333
    },
    "B": {
      "x": 6.0,
      "type": "roller",
      "vertical": 36.6667
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 43.3333
    },
    {
      "x": 2.0,
      "left": 23.3333,
      "right": 3.3333
    },
    {
      "x": 6.0,
      "left": -36.6667
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": 0.0
    },
    {
      "x": 2.0,
      "left": 66.6667,
      "right": 66.6667
    },
    {
      "x": 6.0,
      "left": 0.0
    }
  ],
  "max_moment": {
    "value": 67.2222,
    "x": 2.3333
  },
  "max_sagging_moment": {
    "value": 67.2222,
    "x": 2.3333
  },
  "max_shear": 43.3333,
  "zero_shear_at": [
    2.3333
  ],
  "max_deflection": {
    "x": 2.9149,
    "EI_times_deflection": -245.6534
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>
