# Change anything

Every figure below starts from a plain request, then changes the way a teacher would ask for it: a colour, a name,
a direction, less text, or a blank left for the students. Under each image, what was written to get it, and the
whole JSON to copy.

- The look of a figure is its `style`: the names of its elements, and how they look. `rockcompass elements TOOL
  SPEC.json` lists the names of a figure; [the README](../../README.md#style-the-look-of-every-element) gives every setting.
- What changes the exercise itself, such as the way a force points, is a field of the tool, and the figure is
  computed again.

- **Forces and fields:** [A rod on two rails, pushed by a magnetic field](#a-rod-on-two-rails-pushed-by-a-magnetic-field), [An electron between two charged plates](#an-electron-between-two-charged-plates), [A block at rest on an inclined plane](#a-block-at-rest-on-an-inclined-plane), [The field of a positive and a negative charge](#the-field-of-a-positive-and-a-negative-charge)
- **Electricity:** [A circuit with two branches](#a-circuit-with-two-branches), [Two signals on an oscilloscope](#two-signals-on-an-oscilloscope), [One lamp, two switches](#one-lamp-two-switches), [The lights and sockets of two rooms](#the-lights-and-sockets-of-two-rooms)
- **Building:** [The plan of a house](#the-plan-of-a-house), [A beam with its shear force and bending moment](#a-beam-with-its-shear-force-and-bending-moment)
- **Chemistry:** [Ethanoic acid titrated with sodium hydroxide](#ethanoic-acid-titrated-with-sodium-hydroxide), [A Daniell cell](#a-daniell-cell), [Heating under reflux](#heating-under-reflux), [A reaction with and without a catalyst](#a-reaction-with-and-without-a-catalyst)
- **Mathematics:** [A pyramid with a square base](#a-pyramid-with-a-square-base), [A function, its extrema and a tangent](#a-function-its-extrema-and-a-tangent), [A triangle and its circumcircle](#a-triangle-and-its-circumcircle)
- **Geography and geology:** [The population pyramid of Cameroon](#the-population-pyramid-of-cameroon), [The cities and rivers of Cameroon](#the-cities-and-rivers-of-cameroon), [A graben between two faults](#a-graben-between-two-faults)
- **Biology and computing:** [Albinism in a family](#albinism-in-a-family), [The majority of three votes](#the-majority-of-three-votes)

## Forces and fields

### A rod on two rails, pushed by a magnetic field

Tool: [`laplace_force`](../../README.md#laplace_force-the-force-of-a-magnetic-field-on-a-current).

<p align="center"><img src="images/laplace_rails.png" alt="A rod on two rails, pushed by a magnetic field" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: laplace_force -->
```json
{
  "scene": {
    "type": "rails",
    "current": 5,
    "field": 0.2,
    "length": 20,
    "mass": 0.02,
    "direction": "out",
    "current_direction": "up",
    "distance": 10
  }
}
```

</details>

*"The force to the left, in blue: find the current that gives it."*

<p align="center"><img src="images/laplace_rails_1.png" alt="The force to the left, in blue: find the current that gives it." width="560"></p>

Fields: `scene > current_direction` taken away, `scene > force_direction`: `"left"`, `scene > rod_position`: `"far"`.

Style: `{"force": "blue"}`

<details>
<summary>Full JSON</summary>

<!-- tool: laplace_force -->
```json
{
  "scene": {
    "type": "rails",
    "current": 5,
    "field": 0.2,
    "length": 20,
    "mass": 0.02,
    "direction": "out",
    "distance": 10,
    "force_direction": "left",
    "rod_position": "far"
  },
  "style": {"force": "blue"}
}
```

</details>

*"Stand the rails upright, with the generator at the top and the force downwards."*

<p align="center"><img src="images/laplace_rails_2.png" alt="Stand the rails upright, with the generator at the top and the force downwards." width="560"></p>

Fields: `scene > current_direction` taken away, `scene > orientation`: `"vertical"`, `scene > generator_side`: `"top"`, `scene > force_direction`: `"down"`.

Style: `{"background": false, "rails": {"width": 3}, "field_symbols": "black"}`

<details>
<summary>Full JSON</summary>

<!-- tool: laplace_force -->
```json
{
  "scene": {
    "type": "rails",
    "current": 5,
    "field": 0.2,
    "length": 20,
    "mass": 0.02,
    "direction": "out",
    "distance": 10,
    "orientation": "vertical",
    "generator_side": "top",
    "force_direction": "down"
  },
  "style": {"background": false, "rails": {"width": 3}, "field_symbols": "black"}
}
```

</details>

*"Choose every colour and size, and call the force F_L."*

<p align="center"><img src="images/laplace_rails_3.png" alt="Choose every colour and size, and call the force F_L." width="560"></p>

Style: `{"force": {"color": "red", "width": 3, "head": 1.6, "length": 2.8, "label": "F_L", "size": 14}, "rod": {"fill": "orange!70"}, "current": "green!50!black", "magnetic_field": "blue", "background": {"fill": "yellow!15"}, "dimensions": "gray"}`

<details>
<summary>Full JSON</summary>

<!-- tool: laplace_force -->
```json
{
  "scene": {
    "type": "rails",
    "current": 5,
    "field": 0.2,
    "length": 20,
    "mass": 0.02,
    "direction": "out",
    "current_direction": "up",
    "distance": 10
  },
  "style": {
    "force": {
      "color": "red",
      "width": 3,
      "head": 1.6,
      "length": 2.8,
      "label": "F_L",
      "size": 14
    },
    "rod": {"fill": "orange!70"},
    "current": "green!50!black",
    "magnetic_field": "blue",
    "background": {"fill": "yellow!15"},
    "dimensions": "gray"
  }
}
```

</details>

*"Move and rename the texts."*

<p align="center"><img src="images/laplace_rails_4.png" alt="Move and rename the texts." width="560"></p>

Style: `{"F": {"position": "below", "label": "F = ?"}, "B": {"label": "uniform B", "shift": [-30, -9]}, "I": {"position": "below"}, "L": {"label": "\\ell", "color": "red"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: laplace_force -->
```json
{
  "scene": {
    "type": "rails",
    "current": 5,
    "field": 0.2,
    "length": 20,
    "mass": 0.02,
    "direction": "out",
    "current_direction": "up",
    "distance": 10
  },
  "style": {
    "F": {"position": "below", "label": "F = ?"},
    "B": {"label": "uniform B", "shift": [-30, -9]},
    "I": {"position": "below"},
    "L": {"label": "\\ell", "color": "red"}
  }
}
```

</details>

*"The symbols without their values, in 13 pt."*

<p align="center"><img src="images/laplace_rails_5.png" alt="The symbols without their values, in 13 pt." width="560"></p>

Style: `{"values": false, "text": {"size": 13}}`

<details>
<summary>Full JSON</summary>

<!-- tool: laplace_force -->
```json
{
  "scene": {
    "type": "rails",
    "current": 5,
    "field": 0.2,
    "length": 20,
    "mass": 0.02,
    "direction": "out",
    "current_direction": "up",
    "distance": 10
  },
  "style": {"values": false, "text": {"size": 13}}
}
```

</details>

*"No text at all."*

<p align="center"><img src="images/laplace_rails_6.png" alt="No text at all." width="560"></p>

Style: `{"text": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: laplace_force -->
```json
{
  "scene": {
    "type": "rails",
    "current": 5,
    "field": 0.2,
    "length": 20,
    "mass": 0.02,
    "direction": "out",
    "current_direction": "up",
    "distance": 10
  },
  "style": {"text": false}
}
```

</details>

**For the students.** *"Leave dotted lines for the values."*

<p align="center"><img src="images/laplace_rails_7.png" alt="Leave dotted lines for the values." width="560"></p>

Style: `{"values": {"write": "blank"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: laplace_force -->
```json
{
  "scene": {
    "type": "rails",
    "current": 5,
    "field": 0.2,
    "length": 20,
    "mass": 0.02,
    "direction": "out",
    "current_direction": "up",
    "distance": 10
  },
  "style": {"values": {"write": "blank"}}
}
```

</details>

**For the students.** *"Hide the force, the current and the generator: the students place them."*

<p align="center"><img src="images/laplace_rails_8.png" alt="Hide the force, the current and the generator: the students place them." width="560"></p>

Style: `{"force": false, "current": false, "final_position": false, "x": false, "generator": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: laplace_force -->
```json
{
  "scene": {
    "type": "rails",
    "current": 5,
    "field": 0.2,
    "length": 20,
    "mass": 0.02,
    "direction": "out",
    "current_direction": "up",
    "distance": 10
  },
  "style": {
    "force": false,
    "current": false,
    "final_position": false,
    "x": false,
    "generator": false
  }
}
```

</details>

### An electron between two charged plates

Tool: [`charged_particle`](../../README.md#charged_particle-motion-of-a-charged-particle-in-electric-and-magnetic-fields).

<p align="center"><img src="images/electron_deflection.png" alt="An electron between two charged plates" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: charged_particle -->
```json
{
  "scene": {
    "type": "deflection",
    "particle": "electron",
    "accelerating_voltage": 1000,
    "voltage": 80,
    "gap": 2,
    "length": 6,
    "screen_distance": 15
  }
}
```

</details>

*"The electron goes down: the plates change sign."*

<p align="center"><img src="images/electron_deflection_1.png" alt="The electron goes down: the plates change sign." width="560"></p>

Fields: `scene > deviation`: `"down"`.

Style: `{"trajectory": "blue"}`

<details>
<summary>Full JSON</summary>

<!-- tool: charged_particle -->
```json
{
  "scene": {
    "type": "deflection",
    "particle": "electron",
    "accelerating_voltage": 1000,
    "voltage": 80,
    "gap": 2,
    "length": 6,
    "screen_distance": 15,
    "deviation": "down"
  },
  "style": {"trajectory": "blue"}
}
```

</details>

*"It comes in from the right, out of its gun."*

<p align="center"><img src="images/electron_deflection_2.png" alt="It comes in from the right, out of its gun." width="560"></p>

Fields: `scene > enters_from`: `"right"`, `scene > gun`: `true`.

<details>
<summary>Full JSON</summary>

<!-- tool: charged_particle -->
```json
{
  "scene": {
    "type": "deflection",
    "particle": "electron",
    "accelerating_voltage": 1000,
    "voltage": 80,
    "gap": 2,
    "length": 6,
    "screen_distance": 15,
    "enters_from": "right",
    "gun": true
  }
}
```

</details>

*"A proton instead, with other colours."*

<p align="center"><img src="images/electron_deflection_3.png" alt="A proton instead, with other colours." width="560"></p>

Fields: `scene > particle`: `"proton"`, `scene > deviation`: `"up"`.

Style: `{"particle": {"color": "orange", "size": 1.6}, "trajectory": {"color": "green!60!black", "width": 2.4}, "electric_field": "gray", "plates": {"fill": "blue!30"}, "force": {"color": "red", "length": 0.7, "width": 2}, "screen": "brown"}`

<details>
<summary>Full JSON</summary>

<!-- tool: charged_particle -->
```json
{
  "scene": {
    "type": "deflection",
    "particle": "proton",
    "accelerating_voltage": 1000,
    "voltage": 80,
    "gap": 2,
    "length": 6,
    "screen_distance": 15,
    "deviation": "up"
  },
  "style": {
    "particle": {"color": "orange", "size": 1.6},
    "trajectory": {"color": "green!60!black", "width": 2.4},
    "electric_field": "gray",
    "plates": {"fill": "blue!30"},
    "force": {"color": "red", "length": 0.7, "width": 2},
    "screen": "brown"
  }
}
```

</details>

*"Show the axes, and rename the voltage and the screen."*

<p align="center"><img src="images/electron_deflection_4.png" alt="Show the axes, and rename the voltage and the screen." width="560"></p>

Style: `{"axes": true, "U": {"label": "U_{AB}", "shift": [0, 2]}, "screen_name": {"label": "fluorescent screen", "position": "right", "shift": [2, -4]}, "v_0": {"position": "below"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: charged_particle -->
```json
{
  "scene": {
    "type": "deflection",
    "particle": "electron",
    "accelerating_voltage": 1000,
    "voltage": 80,
    "gap": 2,
    "length": 6,
    "screen_distance": 15
  },
  "style": {
    "axes": true,
    "U": {"label": "U_{AB}", "shift": [0, 2]},
    "screen_name": {"label": "fluorescent screen", "position": "right", "shift": [2, -4]},
    "v_0": {"position": "below"}
  }
}
```

</details>

*"Black and white, with a dashed path, for the photocopier."*

<p align="center"><img src="images/electron_deflection_5.png" alt="Black and white, with a dashed path, for the photocopier." width="560"></p>

Fields: `theme`: `"mono"`.

Style: `{"trajectory": {"line": "dashed", "width": 1.6}, "field_lines": {"count": 5, "width": 0.3}, "text": {"font": "sans"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: charged_particle -->
```json
{
  "scene": {
    "type": "deflection",
    "particle": "electron",
    "accelerating_voltage": 1000,
    "voltage": 80,
    "gap": 2,
    "length": 6,
    "screen_distance": 15
  },
  "theme": "mono",
  "style": {
    "trajectory": {"line": "dashed", "width": 1.6},
    "field_lines": {"count": 5, "width": 0.3},
    "text": {"font": "sans"}
  }
}
```

</details>

*"The symbols without their values."*

<p align="center"><img src="images/electron_deflection_6.png" alt="The symbols without their values." width="560"></p>

Style: `{"values": false, "text": {"size": 12}}`

<details>
<summary>Full JSON</summary>

<!-- tool: charged_particle -->
```json
{
  "scene": {
    "type": "deflection",
    "particle": "electron",
    "accelerating_voltage": 1000,
    "voltage": 80,
    "gap": 2,
    "length": 6,
    "screen_distance": 15
  },
  "style": {"values": false, "text": {"size": 12}}
}
```

</details>

**For the students.** *"Only the plates, the particle and its path."*

<p align="center"><img src="images/electron_deflection_7.png" alt="Only the plates, the particle and its path." width="560"></p>

Style: `{"electric_field": false, "exit_angle": false, "exit_deflection": false, "dimensions": false, "extension_lines": false, "speed_data": false, "S": false, "force": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: charged_particle -->
```json
{
  "scene": {
    "type": "deflection",
    "particle": "electron",
    "accelerating_voltage": 1000,
    "voltage": 80,
    "gap": 2,
    "length": 6,
    "screen_distance": 15
  },
  "style": {
    "electric_field": false,
    "exit_angle": false,
    "exit_deflection": false,
    "dimensions": false,
    "extension_lines": false,
    "speed_data": false,
    "S": false,
    "force": false
  }
}
```

</details>

### A block at rest on an inclined plane

Tool: [`mechanics`](../../README.md#mechanics-mechanics-diagrams).

<p align="center"><img src="images/inclined_plane.png" alt="A block at rest on an inclined plane" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: mechanics -->
```json
{
  "steps": [
    {
      "type": "incline",
      "id": "plane",
      "foot": [0, 0],
      "angle": 25,
      "length": 7,
      "angle_label": "\\alpha"
    },
    {
      "type": "block",
      "id": "S",
      "on": "plane",
      "position": 3.6,
      "width": 1.6,
      "height": 1,
      "label": "S",
      "mass": 3
    },
    {
      "type": "axes",
      "id": "frame",
      "origin": "S",
      "labels": ["x", "y"],
      "length": 2.2,
      "both_ways": true
    },
    {
      "type": "vector",
      "id": "W",
      "on": "S",
      "direction": "down",
      "value": 29.43,
      "label": "\\vec{P}"
    },
    {
      "type": "components",
      "vector": "W",
      "axes": "frame",
      "labels": ["\\vec{P}_x", "\\vec{P}_y"]
    },
    {
      "type": "vector",
      "id": "N",
      "on": "S",
      "at": "contact",
      "direction": "normal",
      "value": 26.67,
      "label": "\\vec{R}_n"
    },
    {
      "type": "vector",
      "id": "f",
      "on": "S",
      "at": "contact",
      "direction": "up_slope",
      "value": 8,
      "label": "\\vec{f}"
    },
    {"type": "center_of_mass", "on": "S"}
  ]
}
```

</details>

*"The weight in blue, the reaction in green, the friction in red."*

<p align="center"><img src="images/inclined_plane_1.png" alt="The weight in blue, the reaction in green, the friction in red." width="560"></p>

Style: `{"P": "blue", "R_n": "green!50!black", "f": "red"}`

<details>
<summary>Full JSON</summary>

<!-- tool: mechanics -->
```json
{
  "steps": [
    {
      "type": "incline",
      "id": "plane",
      "foot": [0, 0],
      "angle": 25,
      "length": 7,
      "angle_label": "\\alpha"
    },
    {
      "type": "block",
      "id": "S",
      "on": "plane",
      "position": 3.6,
      "width": 1.6,
      "height": 1,
      "label": "S",
      "mass": 3
    },
    {
      "type": "axes",
      "id": "frame",
      "origin": "S",
      "labels": ["x", "y"],
      "length": 2.2,
      "both_ways": true
    },
    {
      "type": "vector",
      "id": "W",
      "on": "S",
      "direction": "down",
      "value": 29.43,
      "label": "\\vec{P}"
    },
    {
      "type": "components",
      "vector": "W",
      "axes": "frame",
      "labels": ["\\vec{P}_x", "\\vec{P}_y"]
    },
    {
      "type": "vector",
      "id": "N",
      "on": "S",
      "at": "contact",
      "direction": "normal",
      "value": 26.67,
      "label": "\\vec{R}_n"
    },
    {
      "type": "vector",
      "id": "f",
      "on": "S",
      "at": "contact",
      "direction": "up_slope",
      "value": 8,
      "label": "\\vec{f}"
    },
    {"type": "center_of_mass", "on": "S"}
  ],
  "style": {"P": "blue", "R_n": "green!50!black", "f": "red"}
}
```

</details>

*"The plane slopes the other way."*

<p align="center"><img src="images/inclined_plane_2.png" alt="The plane slopes the other way." width="560"></p>

Fields: `steps > 0 > rises`: `"left"`.

Style: `{"plane": {"fill": "brown!20"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: mechanics -->
```json
{
  "steps": [
    {
      "type": "incline",
      "id": "plane",
      "foot": [0, 0],
      "angle": 25,
      "length": 7,
      "angle_label": "\\alpha",
      "rises": "left"
    },
    {
      "type": "block",
      "id": "S",
      "on": "plane",
      "position": 3.6,
      "width": 1.6,
      "height": 1,
      "label": "S",
      "mass": 3
    },
    {
      "type": "axes",
      "id": "frame",
      "origin": "S",
      "labels": ["x", "y"],
      "length": 2.2,
      "both_ways": true
    },
    {
      "type": "vector",
      "id": "W",
      "on": "S",
      "direction": "down",
      "value": 29.43,
      "label": "\\vec{P}"
    },
    {
      "type": "components",
      "vector": "W",
      "axes": "frame",
      "labels": ["\\vec{P}_x", "\\vec{P}_y"]
    },
    {
      "type": "vector",
      "id": "N",
      "on": "S",
      "at": "contact",
      "direction": "normal",
      "value": 26.67,
      "label": "\\vec{R}_n"
    },
    {
      "type": "vector",
      "id": "f",
      "on": "S",
      "at": "contact",
      "direction": "up_slope",
      "value": 8,
      "label": "\\vec{f}"
    },
    {"type": "center_of_mass", "on": "S"}
  ],
  "style": {"plane": {"fill": "brown!20"}}
}
```

</details>

*"Without the components of the weight and without the axes."*

<p align="center"><img src="images/inclined_plane_3.png" alt="Without the components of the weight and without the axes." width="560"></p>

Style: `{"components": false, "construction_lines": false, "axes": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: mechanics -->
```json
{
  "steps": [
    {
      "type": "incline",
      "id": "plane",
      "foot": [0, 0],
      "angle": 25,
      "length": 7,
      "angle_label": "\\alpha"
    },
    {
      "type": "block",
      "id": "S",
      "on": "plane",
      "position": 3.6,
      "width": 1.6,
      "height": 1,
      "label": "S",
      "mass": 3
    },
    {
      "type": "axes",
      "id": "frame",
      "origin": "S",
      "labels": ["x", "y"],
      "length": 2.2,
      "both_ways": true
    },
    {
      "type": "vector",
      "id": "W",
      "on": "S",
      "direction": "down",
      "value": 29.43,
      "label": "\\vec{P}"
    },
    {
      "type": "components",
      "vector": "W",
      "axes": "frame",
      "labels": ["\\vec{P}_x", "\\vec{P}_y"]
    },
    {
      "type": "vector",
      "id": "N",
      "on": "S",
      "at": "contact",
      "direction": "normal",
      "value": 26.67,
      "label": "\\vec{R}_n"
    },
    {
      "type": "vector",
      "id": "f",
      "on": "S",
      "at": "contact",
      "direction": "up_slope",
      "value": 8,
      "label": "\\vec{f}"
    },
    {"type": "center_of_mass", "on": "S"}
  ],
  "style": {"components": false, "construction_lines": false, "axes": false}
}
```

</details>

**For the students.** *"Only the plane and the block: the students draw the forces."*

<p align="center"><img src="images/inclined_plane_4.png" alt="Only the plane and the block: the students draw the forces." width="560"></p>

Style: `{"vectors": false, "components": false, "construction_lines": false, "axes": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: mechanics -->
```json
{
  "steps": [
    {
      "type": "incline",
      "id": "plane",
      "foot": [0, 0],
      "angle": 25,
      "length": 7,
      "angle_label": "\\alpha"
    },
    {
      "type": "block",
      "id": "S",
      "on": "plane",
      "position": 3.6,
      "width": 1.6,
      "height": 1,
      "label": "S",
      "mass": 3
    },
    {
      "type": "axes",
      "id": "frame",
      "origin": "S",
      "labels": ["x", "y"],
      "length": 2.2,
      "both_ways": true
    },
    {
      "type": "vector",
      "id": "W",
      "on": "S",
      "direction": "down",
      "value": 29.43,
      "label": "\\vec{P}"
    },
    {
      "type": "components",
      "vector": "W",
      "axes": "frame",
      "labels": ["\\vec{P}_x", "\\vec{P}_y"]
    },
    {
      "type": "vector",
      "id": "N",
      "on": "S",
      "at": "contact",
      "direction": "normal",
      "value": 26.67,
      "label": "\\vec{R}_n"
    },
    {
      "type": "vector",
      "id": "f",
      "on": "S",
      "at": "contact",
      "direction": "up_slope",
      "value": 8,
      "label": "\\vec{f}"
    },
    {"type": "center_of_mass", "on": "S"}
  ],
  "style": {"vectors": false, "components": false, "construction_lines": false, "axes": false}
}
```

</details>

### The field of a positive and a negative charge

Tool: [`electric_field`](../../README.md#electric_field-electric-fields-with-their-lines-computed).

<p align="center"><img src="images/two_charges.png" alt="The field of a positive and a negative charge" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: electric_field -->
```json
{
  "title": "Field of a positive and a negative charge",
  "scene": {
    "type": "charges",
    "charges": [{"q": 2e-09, "at": [-3, 0]}, {"q": -2e-09, "at": [3, 0]}],
    "show": {"equipotentials": true, "forces": false}
  }
}
```

</details>

*"Field lines in red, equipotentials in dashed blue."*

<p align="center"><img src="images/two_charges_1.png" alt="Field lines in red, equipotentials in dashed blue." width="560"></p>

Style: `{"field_lines": "red", "equipotentials": {"color": "blue", "line": "dashed"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: electric_field -->
```json
{
  "title": "Field of a positive and a negative charge",
  "scene": {
    "type": "charges",
    "charges": [{"q": 2e-09, "at": [-3, 0]}, {"q": -2e-09, "at": [3, 0]}],
    "show": {"equipotentials": true, "forces": false}
  },
  "style": {"field_lines": "red", "equipotentials": {"color": "blue", "line": "dashed"}}
}
```

</details>

*"Half as many field lines, and no equipotentials."*

<p align="center"><img src="images/two_charges_2.png" alt="Half as many field lines, and no equipotentials." width="560"></p>

Style: `{"field_lines": {"count": 8}, "equipotentials": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: electric_field -->
```json
{
  "title": "Field of a positive and a negative charge",
  "scene": {
    "type": "charges",
    "charges": [{"q": 2e-09, "at": [-3, 0]}, {"q": -2e-09, "at": [3, 0]}],
    "show": {"equipotentials": true, "forces": false}
  },
  "style": {"field_lines": {"count": 8}, "equipotentials": false}
}
```

</details>

**For the students.** *"Only the charges and the frame: the students sketch the lines."*

<p align="center"><img src="images/two_charges_3.png" alt="Only the charges and the frame: the students sketch the lines." width="560"></p>

Style: `{"field_lines": false, "equipotentials": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: electric_field -->
```json
{
  "title": "Field of a positive and a negative charge",
  "scene": {
    "type": "charges",
    "charges": [{"q": 2e-09, "at": [-3, 0]}, {"q": -2e-09, "at": [3, 0]}],
    "show": {"equipotentials": true, "forces": false}
  },
  "style": {"field_lines": false, "equipotentials": false}
}
```

</details>

## Electricity

### A circuit with two branches

Tool: [`circuit`](../../README.md#circuit-electrical-circuits-drawn-and-solved).

<p align="center"><img src="images/mixed_circuit.png" alt="A circuit with two branches" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: circuit -->
```json
{
  "results": true,
  "series": [
    {"component": "battery", "label": "E", "quantity": "12 V"},
    {"component": "resistor", "label": "R_1", "quantity": "100 Ω", "current": "I_1"},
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
            {"component": "lamp", "label": "L", "quantity": "50 Ω"}
          ]
        }
      ]
    }
  ]
}
```

</details>

*"The currents in red and a little larger, the lamp in yellow."*

<p align="center"><img src="images/mixed_circuit_1.png" alt="The currents in red and a little larger, the lamp in yellow." width="560"></p>

Style: `{"currents": {"color": "red", "label_size": 12}, "lamp": {"fill": "yellow!70"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: circuit -->
```json
{
  "results": true,
  "series": [
    {"component": "battery", "label": "E", "quantity": "12 V"},
    {"component": "resistor", "label": "R_1", "quantity": "100 Ω", "current": "I_1"},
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
            {"component": "lamp", "label": "L", "quantity": "50 Ω"}
          ]
        }
      ]
    }
  ],
  "style": {"currents": {"color": "red", "label_size": 12}, "lamp": {"fill": "yellow!70"}}
}
```

</details>

*"Call the third resistor R_x."*

<p align="center"><img src="images/mixed_circuit_2.png" alt="Call the third resistor R_x." width="560"></p>

Style: `{"R_3": {"label": "R_x", "color": "blue"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: circuit -->
```json
{
  "results": true,
  "series": [
    {"component": "battery", "label": "E", "quantity": "12 V"},
    {"component": "resistor", "label": "R_1", "quantity": "100 Ω", "current": "I_1"},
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
            {"component": "lamp", "label": "L", "quantity": "50 Ω"}
          ]
        }
      ]
    }
  ],
  "style": {"R_3": {"label": "R_x", "color": "blue"}}
}
```

</details>

**For the students.** *"Do not give the currents: they are the question."*

<p align="center"><img src="images/mixed_circuit_3.png" alt="Do not give the currents: they are the question." width="560"></p>

Style: `{"results": false, "values": {"write": "symbol"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: circuit -->
```json
{
  "results": true,
  "series": [
    {"component": "battery", "label": "E", "quantity": "12 V"},
    {"component": "resistor", "label": "R_1", "quantity": "100 Ω", "current": "I_1"},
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
            {"component": "lamp", "label": "L", "quantity": "50 Ω"}
          ]
        }
      ]
    }
  ],
  "style": {"results": false, "values": {"write": "symbol"}}
}
```

</details>

### Two signals on an oscilloscope

Tool: [`oscilloscope`](../../README.md#oscilloscope-the-screen-of-an-oscilloscope).

<p align="center"><img src="images/oscilloscope.png" alt="Two signals on an oscilloscope" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: oscilloscope -->
```json
{
  "results": true,
  "frequency": 250,
  "time_per_div": 0.0005,
  "channels": [
    {"amplitude": 6, "volts_per_div": 2, "label": "u"},
    {"amplitude": 4, "volts_per_div": 2, "phase": -45, "label": "u_C"}
  ]
}
```

</details>

*"A green screen, like the old oscilloscopes."*

<p align="center"><img src="images/oscilloscope_1.png" alt="A green screen, like the old oscilloscopes." width="560"></p>

Style: `{"screen": {"fill": "green!15"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: oscilloscope -->
```json
{
  "results": true,
  "frequency": 250,
  "time_per_div": 0.0005,
  "channels": [
    {"amplitude": 6, "volts_per_div": 2, "label": "u"},
    {"amplitude": 4, "volts_per_div": 2, "phase": -45, "label": "u_C"}
  ],
  "style": {"screen": {"fill": "green!15"}}
}
```

</details>

*"Channel 2 off."*

<p align="center"><img src="images/oscilloscope_2.png" alt="Channel 2 off." width="560"></p>

Style: `{"signal_2": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: oscilloscope -->
```json
{
  "results": true,
  "frequency": 250,
  "time_per_div": 0.0005,
  "channels": [
    {"amplitude": 6, "volts_per_div": 2, "label": "u"},
    {"amplitude": 4, "volts_per_div": 2, "phase": -45, "label": "u_C"}
  ],
  "style": {"signal_2": false}
}
```

</details>

**For the students.** *"Keep the settings, hide what must be read."*

<p align="center"><img src="images/oscilloscope_3.png" alt="Keep the settings, hide what must be read." width="560"></p>

Style: `{"results": false, "measures": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: oscilloscope -->
```json
{
  "results": true,
  "frequency": 250,
  "time_per_div": 0.0005,
  "channels": [
    {"amplitude": 6, "volts_per_div": 2, "label": "u"},
    {"amplitude": 4, "volts_per_div": 2, "phase": -45, "label": "u_C"}
  ],
  "style": {"results": false, "measures": false}
}
```

</details>

### One lamp, two switches

Tool: [`wiring_diagram`](../../README.md#wiring_diagram-circuits-of-a-dwelling).

<p align="center"><img src="images/two_way_switching.png" alt="One lamp, two switches" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: wiring_diagram -->
```json
{
  "circuit": "two_way",
  "language": "en"
}
```

</details>

*"Brown live, light blue neutral, one orange traveller and one violet."*

<p align="center"><img src="images/two_way_switching_1.png" alt="Brown live, light blue neutral, one orange traveller and one violet." width="560"></p>

Style: `{"live": "brown", "neutral": "cyan", "traveller_1": "orange", "traveller_2": "violet"}`

<details>
<summary>Full JSON</summary>

<!-- tool: wiring_diagram -->
```json
{
  "circuit": "two_way",
  "language": "en",
  "style": {"live": "brown", "neutral": "cyan", "traveller_1": "orange", "traveller_2": "violet"}
}
```

</details>

*"Lamp on, in orange, and switches called A and B."*

<p align="center"><img src="images/two_way_switching_2.png" alt="Lamp on, in orange, and switches called A and B." width="560"></p>

Fields: `state`: `[0, 0]`.

Style: `{"lit_lamp": {"fill": "orange"}, "S1": {"label": "A"}, "S2": {"label": "B"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: wiring_diagram -->
```json
{
  "circuit": "two_way",
  "language": "en",
  "state": [0, 0],
  "style": {"lit_lamp": {"fill": "orange"}, "S1": {"label": "A"}, "S2": {"label": "B"}}
}
```

</details>

**For the students.** *"The devices without a wire: the students connect them."*

<p align="center"><img src="images/two_way_switching_3.png" alt="The devices without a wire: the students connect them." width="560"></p>

Style: `{"conductors": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: wiring_diagram -->
```json
{
  "circuit": "two_way",
  "language": "en",
  "style": {"conductors": false}
}
```

</details>

### The lights and sockets of two rooms

Tool: [`electrical_plan`](../../README.md#electrical_plan-the-installation-on-the-plan).

<p align="center"><img src="images/bedroom_wiring.png" alt="The lights and sockets of two rooms" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: electrical_plan -->
```json
{
  "rooms": [
    {"name": "Bedroom", "x0": 0, "y0": 0, "x1": 4, "y1": 3.5, "lights": 1, "sockets": 3},
    {"name": "Hall", "x0": 4, "y0": 0, "x1": 6.5, "y1": 3.5, "lights": 1}
  ],
  "openings": [
    {
      "room": "Bedroom",
      "side": "east",
      "position": 1.2,
      "width": 0.8,
      "type": "door",
      "hinge": "left",
      "opens_inside": true
    },
    {"room": "Bedroom", "side": "west", "position": 1.4, "width": 1.2, "type": "window"},
    {"room": "Hall", "side": "south", "position": 0.8, "width": 0.9, "type": "door"}
  ],
  "devices": [{"kind": "socket", "room": "Hall", "side": "north", "position": 1.2, "circuit": "2"}],
  "language": "en"
}
```

</details>

*"Black walls, sockets in green, lamps and links in red."*

<p align="center"><img src="images/bedroom_wiring_1.png" alt="Black walls, sockets in green, lamps and links in red." width="560"></p>

Style: `{"walls": {"fill": "black"}, "sockets": "green!50!black", "lights": {"color": "red!75!black", "size": 1.4}, "links": {"color": "red!75!black", "line": "solid"}, "dimensions": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: electrical_plan -->
```json
{
  "rooms": [
    {"name": "Bedroom", "x0": 0, "y0": 0, "x1": 4, "y1": 3.5, "lights": 1, "sockets": 3},
    {"name": "Hall", "x0": 4, "y0": 0, "x1": 6.5, "y1": 3.5, "lights": 1}
  ],
  "openings": [
    {
      "room": "Bedroom",
      "side": "east",
      "position": 1.2,
      "width": 0.8,
      "type": "door",
      "hinge": "left",
      "opens_inside": true
    },
    {"room": "Bedroom", "side": "west", "position": 1.4, "width": 1.2, "type": "window"},
    {"room": "Hall", "side": "south", "position": 0.8, "width": 0.9, "type": "door"}
  ],
  "devices": [{"kind": "socket", "room": "Hall", "side": "north", "position": 1.2, "circuit": "2"}],
  "language": "en",
  "style": {
    "walls": {"fill": "black"},
    "sockets": "green!50!black",
    "lights": {"color": "red!75!black", "size": 1.4},
    "links": {"color": "red!75!black", "line": "solid"},
    "dimensions": false
  }
}
```

</details>

**For the students.** *"An empty plan: the students place the devices."*

<p align="center"><img src="images/bedroom_wiring_2.png" alt="An empty plan: the students place the devices." width="560"></p>

Style: `{"devices": false, "links": false, "device_references": false, "legend": false, "dimensions": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: electrical_plan -->
```json
{
  "rooms": [
    {"name": "Bedroom", "x0": 0, "y0": 0, "x1": 4, "y1": 3.5, "lights": 1, "sockets": 3},
    {"name": "Hall", "x0": 4, "y0": 0, "x1": 6.5, "y1": 3.5, "lights": 1}
  ],
  "openings": [
    {
      "room": "Bedroom",
      "side": "east",
      "position": 1.2,
      "width": 0.8,
      "type": "door",
      "hinge": "left",
      "opens_inside": true
    },
    {"room": "Bedroom", "side": "west", "position": 1.4, "width": 1.2, "type": "window"},
    {"room": "Hall", "side": "south", "position": 0.8, "width": 0.9, "type": "door"}
  ],
  "devices": [{"kind": "socket", "room": "Hall", "side": "north", "position": 1.2, "circuit": "2"}],
  "language": "en",
  "style": {
    "devices": false,
    "links": false,
    "device_references": false,
    "legend": false,
    "dimensions": false
  }
}
```

</details>

## Building

### The plan of a house

Tool: [`building_plan`](../../README.md#building_plan-floor-plans-and-foundation-plans-with-their-quantities).

<p align="center"><img src="images/house_plan.png" alt="The plan of a house" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: building_plan -->
```json
{
  "title": "Two-bedroom house",
  "rooms": [
    {"name": "Living room", "x0": 0, "y0": 0, "x1": 5, "y1": 4},
    {"name": "Kitchen", "x0": 5, "y0": 0, "x1": 8, "y1": 2.5},
    {"name": "Shower", "x0": 5, "y0": 2.5, "x1": 8, "y1": 4},
    {"name": "Bedroom 1", "x0": 0, "y0": 4, "x1": 4, "y1": 7.5},
    {"name": "Bedroom 2", "x0": 4, "y0": 4, "x1": 8, "y1": 7.5}
  ],
  "openings": [
    {
      "room": "Living room",
      "side": "south",
      "position": 1.8,
      "width": 0.9,
      "type": "door"
    },
    {
      "room": "Living room",
      "side": "west",
      "position": 1.2,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Living room",
      "side": "east",
      "position": 1.0,
      "width": 0.8,
      "type": "door",
      "opens_inside": false
    },
    {
      "room": "Kitchen",
      "side": "south",
      "position": 1.0,
      "width": 1.0,
      "type": "window"
    },
    {"room": "Shower", "side": "east", "position": 0.4, "width": 0.6, "type": "window"},
    {
      "room": "Shower",
      "side": "south",
      "position": 0.3,
      "width": 0.7,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom 1",
      "side": "south",
      "position": 2.6,
      "width": 0.8,
      "type": "door"
    },
    {
      "room": "Bedroom 1",
      "side": "north",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Bedroom 2",
      "side": "south",
      "position": 0.3,
      "width": 0.8,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom 2",
      "side": "north",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    }
  ]
}
```

</details>

*"A different colour for each bedroom."*

<p align="center"><img src="images/house_plan_1.png" alt="A different colour for each bedroom." width="560"></p>

Style: `{"bedroom_1": {"fill": "cyan!20"}, "bedroom_2": {"fill": "yellow!30"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: building_plan -->
```json
{
  "title": "Two-bedroom house",
  "rooms": [
    {"name": "Living room", "x0": 0, "y0": 0, "x1": 5, "y1": 4},
    {"name": "Kitchen", "x0": 5, "y0": 0, "x1": 8, "y1": 2.5},
    {"name": "Shower", "x0": 5, "y0": 2.5, "x1": 8, "y1": 4},
    {"name": "Bedroom 1", "x0": 0, "y0": 4, "x1": 4, "y1": 7.5},
    {"name": "Bedroom 2", "x0": 4, "y0": 4, "x1": 8, "y1": 7.5}
  ],
  "openings": [
    {
      "room": "Living room",
      "side": "south",
      "position": 1.8,
      "width": 0.9,
      "type": "door"
    },
    {
      "room": "Living room",
      "side": "west",
      "position": 1.2,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Living room",
      "side": "east",
      "position": 1.0,
      "width": 0.8,
      "type": "door",
      "opens_inside": false
    },
    {
      "room": "Kitchen",
      "side": "south",
      "position": 1.0,
      "width": 1.0,
      "type": "window"
    },
    {"room": "Shower", "side": "east", "position": 0.4, "width": 0.6, "type": "window"},
    {
      "room": "Shower",
      "side": "south",
      "position": 0.3,
      "width": 0.7,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom 1",
      "side": "south",
      "position": 2.6,
      "width": 0.8,
      "type": "door"
    },
    {
      "room": "Bedroom 1",
      "side": "north",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Bedroom 2",
      "side": "south",
      "position": 0.3,
      "width": 0.8,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom 2",
      "side": "north",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    }
  ],
  "style": {"bedroom_1": {"fill": "cyan!20"}, "bedroom_2": {"fill": "yellow!30"}}
}
```

</details>

*"Black outside walls, light partitions, brown doors."*

<p align="center"><img src="images/house_plan_2.png" alt="Black outside walls, light partitions, brown doors." width="560"></p>

Style: `{"exterior_walls": {"fill": "black"}, "interior_walls": {"fill": "gray!40"}, "doors": "brown"}`

<details>
<summary>Full JSON</summary>

<!-- tool: building_plan -->
```json
{
  "title": "Two-bedroom house",
  "rooms": [
    {"name": "Living room", "x0": 0, "y0": 0, "x1": 5, "y1": 4},
    {"name": "Kitchen", "x0": 5, "y0": 0, "x1": 8, "y1": 2.5},
    {"name": "Shower", "x0": 5, "y0": 2.5, "x1": 8, "y1": 4},
    {"name": "Bedroom 1", "x0": 0, "y0": 4, "x1": 4, "y1": 7.5},
    {"name": "Bedroom 2", "x0": 4, "y0": 4, "x1": 8, "y1": 7.5}
  ],
  "openings": [
    {
      "room": "Living room",
      "side": "south",
      "position": 1.8,
      "width": 0.9,
      "type": "door"
    },
    {
      "room": "Living room",
      "side": "west",
      "position": 1.2,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Living room",
      "side": "east",
      "position": 1.0,
      "width": 0.8,
      "type": "door",
      "opens_inside": false
    },
    {
      "room": "Kitchen",
      "side": "south",
      "position": 1.0,
      "width": 1.0,
      "type": "window"
    },
    {"room": "Shower", "side": "east", "position": 0.4, "width": 0.6, "type": "window"},
    {
      "room": "Shower",
      "side": "south",
      "position": 0.3,
      "width": 0.7,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom 1",
      "side": "south",
      "position": 2.6,
      "width": 0.8,
      "type": "door"
    },
    {
      "room": "Bedroom 1",
      "side": "north",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Bedroom 2",
      "side": "south",
      "position": 0.3,
      "width": 0.8,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom 2",
      "side": "north",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    }
  ],
  "style": {
    "exterior_walls": {"fill": "black"},
    "interior_walls": {"fill": "gray!40"},
    "doors": "brown"
  }
}
```

</details>

**For the students.** *"Do not write the areas: the students work them out."*

<p align="center"><img src="images/house_plan_3.png" alt="Do not write the areas: the students work them out." width="560"></p>

Style: `{"areas": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: building_plan -->
```json
{
  "title": "Two-bedroom house",
  "rooms": [
    {"name": "Living room", "x0": 0, "y0": 0, "x1": 5, "y1": 4},
    {"name": "Kitchen", "x0": 5, "y0": 0, "x1": 8, "y1": 2.5},
    {"name": "Shower", "x0": 5, "y0": 2.5, "x1": 8, "y1": 4},
    {"name": "Bedroom 1", "x0": 0, "y0": 4, "x1": 4, "y1": 7.5},
    {"name": "Bedroom 2", "x0": 4, "y0": 4, "x1": 8, "y1": 7.5}
  ],
  "openings": [
    {
      "room": "Living room",
      "side": "south",
      "position": 1.8,
      "width": 0.9,
      "type": "door"
    },
    {
      "room": "Living room",
      "side": "west",
      "position": 1.2,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Living room",
      "side": "east",
      "position": 1.0,
      "width": 0.8,
      "type": "door",
      "opens_inside": false
    },
    {
      "room": "Kitchen",
      "side": "south",
      "position": 1.0,
      "width": 1.0,
      "type": "window"
    },
    {"room": "Shower", "side": "east", "position": 0.4, "width": 0.6, "type": "window"},
    {
      "room": "Shower",
      "side": "south",
      "position": 0.3,
      "width": 0.7,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom 1",
      "side": "south",
      "position": 2.6,
      "width": 0.8,
      "type": "door"
    },
    {
      "room": "Bedroom 1",
      "side": "north",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Bedroom 2",
      "side": "south",
      "position": 0.3,
      "width": 0.8,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom 2",
      "side": "north",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    }
  ],
  "style": {"areas": false}
}
```

</details>

### A beam with its shear force and bending moment

Tool: [`beam`](../../README.md#beam-beams-reactions-shear-force-and-bending-moment).

<p align="center"><img src="images/simple_beam.png" alt="A beam with its shear force and bending moment" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: beam -->
```json
{
  "title": "Simply supported beam",
  "length": 6,
  "supports": [{"name": "A", "x": 0, "type": "pin"}, {"name": "B", "x": 6, "type": "roller"}],
  "point_loads": [{"name": "F", "x": 2, "value": 20}],
  "distributed_loads": [{"name": "q", "x_start": 0, "x_end": 6, "q_start": 10}],
  "show": {"reactions": "values"}
}
```

</details>

*"Fill the shear force in yellow and the moment in light green."*

<p align="center"><img src="images/simple_beam_1.png" alt="Fill the shear force in yellow and the moment in light green." width="560"></p>

Style: `{"shear": {"fill": "yellow!40"}, "moment": {"fill": "green!20"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: beam -->
```json
{
  "title": "Simply supported beam",
  "length": 6,
  "supports": [{"name": "A", "x": 0, "type": "pin"}, {"name": "B", "x": 6, "type": "roller"}],
  "point_loads": [{"name": "F", "x": 2, "value": 20}],
  "distributed_loads": [{"name": "q", "x_start": 0, "x_end": 6, "q_start": 10}],
  "show": {"reactions": "values"},
  "style": {"shear": {"fill": "yellow!40"}, "moment": {"fill": "green!20"}}
}
```

</details>

*"The distributed load in blue, the point load in red, acting upwards."*

<p align="center"><img src="images/simple_beam_2.png" alt="The distributed load in blue, the point load in red, acting upwards." width="560"></p>

Fields: `point_loads > 0 > value`: `-20`.

Style: `{"q": "blue", "F": "red"}`

<details>
<summary>Full JSON</summary>

<!-- tool: beam -->
```json
{
  "title": "Simply supported beam",
  "length": 6,
  "supports": [{"name": "A", "x": 0, "type": "pin"}, {"name": "B", "x": 6, "type": "roller"}],
  "point_loads": [{"name": "F", "x": 2, "value": -20}],
  "distributed_loads": [{"name": "q", "x_start": 0, "x_end": 6, "q_start": 10}],
  "show": {"reactions": "values"},
  "style": {"q": "blue", "F": "red"}
}
```

</details>

**For the students.** *"Only the beam and its loads: the diagrams are the question."*

<p align="center"><img src="images/simple_beam_3.png" alt="Only the beam and its loads: the diagrams are the question." width="560"></p>

Style: `{"diagrams": false, "reactions": {"write": "symbol"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: beam -->
```json
{
  "title": "Simply supported beam",
  "length": 6,
  "supports": [{"name": "A", "x": 0, "type": "pin"}, {"name": "B", "x": 6, "type": "roller"}],
  "point_loads": [{"name": "F", "x": 2, "value": 20}],
  "distributed_loads": [{"name": "q", "x_start": 0, "x_end": 6, "q_start": 10}],
  "show": {"reactions": "values"},
  "style": {"diagrams": false, "reactions": {"write": "symbol"}}
}
```

</details>

## Chemistry

### Ethanoic acid titrated with sodium hydroxide

Tool: [`titration`](../../README.md#titration-titration-curves).

<p align="center"><img src="images/weak_acid_titration.png" alt="Ethanoic acid titrated with sodium hydroxide" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: titration -->
```json
{
  "scene": {
    "type": "acid_base",
    "analyte": {"species": "CH3COOH", "concentration": 0.1, "volume": 10},
    "titrant": {"species": "NaOH", "concentration": 0.1},
    "indicators": ["phenolphthalein"],
    "show": {"tangents": true, "half_equivalence": true}
  },
  "results": true
}
```

</details>

*"A thick purple curve, black tangents, and V_eq instead of V_E."*

<p align="center"><img src="images/weak_acid_titration_1.png" alt="A thick purple curve, black tangents, and V_eq instead of V_E." width="560"></p>

Style: `{"curve": {"color": "purple!80!black", "width": 2.8}, "tangents": {"color": "black", "line": "solid"}, "V_E": {"label": "V_{eq}", "color": "purple!80!black"}, "equivalence_point": {"color": "purple!80!black", "marker": "square", "size": 1.4}}`

<details>
<summary>Full JSON</summary>

<!-- tool: titration -->
```json
{
  "scene": {
    "type": "acid_base",
    "analyte": {"species": "CH3COOH", "concentration": 0.1, "volume": 10},
    "titrant": {"species": "NaOH", "concentration": 0.1},
    "indicators": ["phenolphthalein"],
    "show": {"tangents": true, "half_equivalence": true}
  },
  "results": true,
  "style": {
    "curve": {"color": "purple!80!black", "width": 2.8},
    "tangents": {"color": "black", "line": "solid"},
    "V_E": {"label": "V_{eq}", "color": "purple!80!black"},
    "equivalence_point": {"color": "purple!80!black", "marker": "square", "size": 1.4}
  }
}
```

</details>

*"Larger text for the projector, and no grid."*

<p align="center"><img src="images/weak_acid_titration_2.png" alt="Larger text for the projector, and no grid." width="560"></p>

Style: `{"text": {"size": 13}, "grid": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: titration -->
```json
{
  "scene": {
    "type": "acid_base",
    "analyte": {"species": "CH3COOH", "concentration": 0.1, "volume": 10},
    "titrant": {"species": "NaOH", "concentration": 0.1},
    "indicators": ["phenolphthalein"],
    "show": {"tangents": true, "half_equivalence": true}
  },
  "results": true,
  "style": {"text": {"size": 13}, "grid": false}
}
```

</details>

**For the students.** *"Only the curve: the students find the equivalence."*

<p align="center"><img src="images/weak_acid_titration_3.png" alt="Only the curve: the students find the equivalence." width="560"></p>

Style: `{"tangents": false, "middle_parallel": false, "perpendicular": false, "contact_points": false, "equivalence_point": false, "equivalence_guides": false, "half_equivalence_point": false, "half_equivalence_guides": false, "V_E": false, "pH_E": false, "results": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: titration -->
```json
{
  "scene": {
    "type": "acid_base",
    "analyte": {"species": "CH3COOH", "concentration": 0.1, "volume": 10},
    "titrant": {"species": "NaOH", "concentration": 0.1},
    "indicators": ["phenolphthalein"],
    "show": {"tangents": true, "half_equivalence": true}
  },
  "results": true,
  "style": {
    "tangents": false,
    "middle_parallel": false,
    "perpendicular": false,
    "contact_points": false,
    "equivalence_point": false,
    "equivalence_guides": false,
    "half_equivalence_point": false,
    "half_equivalence_guides": false,
    "V_E": false,
    "pH_E": false,
    "results": false
  }
}
```

</details>

### A Daniell cell

Tool: [`electrochemical_cell`](../../README.md#electrochemical_cell-cells-electrolysis-and-potential-scales).

<p align="center"><img src="images/daniell_cell.png" alt="A Daniell cell" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: electrochemical_cell -->
```json
{
  "scene": {
    "type": "galvanic",
    "left": {"couple": "Zn2+/Zn", "concentration": 0.1, "solution": "ZnSO4"},
    "right": {"couple": "Cu2+/Cu", "concentration": 1, "solution": "CuSO4"}
  },
  "results": true
}
```

</details>

*"Other colours for the solutions and the metals, named in words."*

<p align="center"><img src="images/daniell_cell_1.png" alt="Other colours for the solutions and the metals, named in words." width="560"></p>

Style: `{"solution_left": {"fill": "green!8"}, "solution_right": {"fill": "cyan!45"}, "electrode_left": {"fill": "gray!80!blue", "label": "zinc plate"}, "electrode_right": {"fill": "orange!60!brown", "label": "copper plate"}, "electron_arrows": {"color": "green!50!black", "width": 2}}`

<details>
<summary>Full JSON</summary>

<!-- tool: electrochemical_cell -->
```json
{
  "scene": {
    "type": "galvanic",
    "left": {"couple": "Zn2+/Zn", "concentration": 0.1, "solution": "ZnSO4"},
    "right": {"couple": "Cu2+/Cu", "concentration": 1, "solution": "CuSO4"}
  },
  "results": true,
  "style": {
    "solution_left": {"fill": "green!8"},
    "solution_right": {"fill": "cyan!45"},
    "electrode_left": {"fill": "gray!80!blue", "label": "zinc plate"},
    "electrode_right": {"fill": "orange!60!brown", "label": "copper plate"},
    "electron_arrows": {"color": "green!50!black", "width": 2}
  }
}
```

</details>

**For the students.** *"No arrow, no sign, no equation: the students complete it."*

<p align="center"><img src="images/daniell_cell_2.png" alt="No arrow, no sign, no equation: the students complete it." width="560"></p>

Style: `{"electron_arrows": false, "current_arrows": false, "bridge_ion_arrows": false, "bridge_ion_labels": false, "notation": false, "equation": false, "signs": false, "role_names": false, "half_equations": false, "potentials": false, "ions": false, "results": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: electrochemical_cell -->
```json
{
  "scene": {
    "type": "galvanic",
    "left": {"couple": "Zn2+/Zn", "concentration": 0.1, "solution": "ZnSO4"},
    "right": {"couple": "Cu2+/Cu", "concentration": 1, "solution": "CuSO4"}
  },
  "results": true,
  "style": {
    "electron_arrows": false,
    "current_arrows": false,
    "bridge_ion_arrows": false,
    "bridge_ion_labels": false,
    "notation": false,
    "equation": false,
    "signs": false,
    "role_names": false,
    "half_equations": false,
    "potentials": false,
    "ions": false,
    "results": false
  }
}
```

</details>

### Heating under reflux

Tool: [`lab_apparatus`](../../README.md#lab_apparatus-laboratory-setups).

<p align="center"><img src="images/reflux.png" alt="Heating under reflux" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: lab_apparatus -->
```json
{
  "scene": {"type": "reflux", "contents": "CH3COOH + C2H5OH"}
}
```

</details>

*"The stand on the right, in brown, a pink mixture and bold names."*

<p align="center"><img src="images/reflux_1.png" alt="The stand on the right, in brown, a pink mixture and bold names." width="560"></p>

Fields: `mirror`: `true`.

Style: `{"solution": {"fill": "magenta!30"}, "stand": {"fill": "brown!70!black"}, "clamp": {"fill": "brown!70!black"}, "cooling_water": {"fill": "cyan!35"}, "part_names": {"bold": true}}`

<details>
<summary>Full JSON</summary>

<!-- tool: lab_apparatus -->
```json
{
  "scene": {"type": "reflux", "contents": "CH3COOH + C2H5OH"},
  "mirror": true,
  "style": {
    "solution": {"fill": "magenta!30"},
    "stand": {"fill": "brown!70!black"},
    "clamp": {"fill": "brown!70!black"},
    "cooling_water": {"fill": "cyan!35"},
    "part_names": {"bold": true}
  }
}
```

</details>

**For the students.** *"Keep the leaders, remove the names: the students write them."*

<p align="center"><img src="images/reflux_2.png" alt="Keep the leaders, remove the names: the students write them." width="560"></p>

Style: `{"part_names": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: lab_apparatus -->
```json
{
  "scene": {"type": "reflux", "contents": "CH3COOH + C2H5OH"},
  "style": {"part_names": false}
}
```

</details>

### A reaction with and without a catalyst

Tool: [`energy_profile`](../../README.md#energy_profile-energy-profiles-and-enthalpy-cycles).

<p align="center"><img src="images/energy_profile.png" alt="A reaction with and without a catalyst" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: energy_profile -->
```json
{
  "scene": {
    "type": "profile",
    "activation_energy": 75,
    "enthalpy": -196,
    "catalysed": {"activation_energy": 23}
  }
}
```

</details>

*"The catalysed path in solid green."*

<p align="center"><img src="images/energy_profile_1.png" alt="The catalysed path in solid green." width="560"></p>

Style: `{"catalysed_curve": {"color": "green!50!black", "line": "solid", "width": 2}}`

<details>
<summary>Full JSON</summary>

<!-- tool: energy_profile -->
```json
{
  "scene": {
    "type": "profile",
    "activation_energy": 75,
    "enthalpy": -196,
    "catalysed": {"activation_energy": 23}
  },
  "style": {"catalysed_curve": {"color": "green!50!black", "line": "solid", "width": 2}}
}
```

</details>

**For the students.** *"Keep the arrows, write the symbols alone."*

<p align="center"><img src="images/energy_profile_2.png" alt="Keep the arrows, write the symbols alone." width="560"></p>

Style: `{"arrows": {"write": "symbol"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: energy_profile -->
```json
{
  "scene": {
    "type": "profile",
    "activation_energy": 75,
    "enthalpy": -196,
    "catalysed": {"activation_energy": 23}
  },
  "style": {"arrows": {"write": "symbol"}}
}
```

</details>

## Mathematics

### A pyramid with a square base

Tool: [`geometry3d`](../../README.md#geometry3d-space-geometry-with-real-hidden-lines).

<p align="center"><img src="images/square_pyramid.png" alt="A pyramid with a square base" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: geometry3d -->
```json
{
  "steps": [
    {"type": "point", "id": "A", "at": [0, 0, 0]},
    {"type": "point", "id": "B", "at": [4, 0, 0]},
    {"type": "point", "id": "C", "at": [4, 4, 0]},
    {"type": "point", "id": "D", "at": [0, 4, 0]},
    {"type": "pyramid", "id": "P", "base": ["A", "B", "C", "D"], "apex": "S", "height": 5},
    {
      "type": "projection",
      "id": "H",
      "point": "S",
      "onto": ["A", "B", "C"],
      "label_position": "below"
    },
    {"type": "segment", "points": ["S", "H"]},
    {"type": "segment", "points": ["A", "C"]},
    {"type": "segment", "points": ["B", "D"]},
    {"type": "right_angle", "at": "H", "between": ["S", "B"]},
    {"type": "measure", "name": "SA", "distance": ["S", "A"]},
    {"type": "measure", "name": "angle_SA_base", "angle": ["S", "A", "A", "B", "C"]}
  ]
}
```

</details>

*"Colour the pyramid in light blue, and its height in red."*

<p align="center"><img src="images/square_pyramid_1.png" alt="Colour the pyramid in light blue, and its height in red." width="560"></p>

Style: `{"P": {"fill": "cyan!30"}, "SH": {"color": "red", "width": 1.4}}`

<details>
<summary>Full JSON</summary>

<!-- tool: geometry3d -->
```json
{
  "steps": [
    {"type": "point", "id": "A", "at": [0, 0, 0]},
    {"type": "point", "id": "B", "at": [4, 0, 0]},
    {"type": "point", "id": "C", "at": [4, 4, 0]},
    {"type": "point", "id": "D", "at": [0, 4, 0]},
    {"type": "pyramid", "id": "P", "base": ["A", "B", "C", "D"], "apex": "S", "height": 5},
    {
      "type": "projection",
      "id": "H",
      "point": "S",
      "onto": ["A", "B", "C"],
      "label_position": "below"
    },
    {"type": "segment", "points": ["S", "H"]},
    {"type": "segment", "points": ["A", "C"]},
    {"type": "segment", "points": ["B", "D"]},
    {"type": "right_angle", "at": "H", "between": ["S", "B"]},
    {"type": "measure", "name": "SA", "distance": ["S", "A"]},
    {"type": "measure", "name": "angle_SA_base", "angle": ["S", "A", "A", "B", "C"]}
  ],
  "style": {"P": {"fill": "cyan!30"}, "SH": {"color": "red", "width": 1.4}}
}
```

</details>

*"Hidden edges in dotted grey, and the apex called T."*

<p align="center"><img src="images/square_pyramid_2.png" alt="Hidden edges in dotted grey, and the apex called T." width="560"></p>

Style: `{"hidden_edges": {"color": "gray", "line": "dotted"}, "S": {"label": "T"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: geometry3d -->
```json
{
  "steps": [
    {"type": "point", "id": "A", "at": [0, 0, 0]},
    {"type": "point", "id": "B", "at": [4, 0, 0]},
    {"type": "point", "id": "C", "at": [4, 4, 0]},
    {"type": "point", "id": "D", "at": [0, 4, 0]},
    {"type": "pyramid", "id": "P", "base": ["A", "B", "C", "D"], "apex": "S", "height": 5},
    {
      "type": "projection",
      "id": "H",
      "point": "S",
      "onto": ["A", "B", "C"],
      "label_position": "below"
    },
    {"type": "segment", "points": ["S", "H"]},
    {"type": "segment", "points": ["A", "C"]},
    {"type": "segment", "points": ["B", "D"]},
    {"type": "right_angle", "at": "H", "between": ["S", "B"]},
    {"type": "measure", "name": "SA", "distance": ["S", "A"]},
    {"type": "measure", "name": "angle_SA_base", "angle": ["S", "A", "A", "B", "C"]}
  ],
  "style": {"hidden_edges": {"color": "gray", "line": "dotted"}, "S": {"label": "T"}}
}
```

</details>

*"Another point of view."*

<p align="center"><img src="images/square_pyramid_3.png" alt="Another point of view." width="560"></p>

Fields: `config > view`: `{"projection": "cavalier", "angle": 60}`.

Style: `{"edges": {"width": 1.2}}`

<details>
<summary>Full JSON</summary>

<!-- tool: geometry3d -->
```json
{
  "steps": [
    {"type": "point", "id": "A", "at": [0, 0, 0]},
    {"type": "point", "id": "B", "at": [4, 0, 0]},
    {"type": "point", "id": "C", "at": [4, 4, 0]},
    {"type": "point", "id": "D", "at": [0, 4, 0]},
    {"type": "pyramid", "id": "P", "base": ["A", "B", "C", "D"], "apex": "S", "height": 5},
    {
      "type": "projection",
      "id": "H",
      "point": "S",
      "onto": ["A", "B", "C"],
      "label_position": "below"
    },
    {"type": "segment", "points": ["S", "H"]},
    {"type": "segment", "points": ["A", "C"]},
    {"type": "segment", "points": ["B", "D"]},
    {"type": "right_angle", "at": "H", "between": ["S", "B"]},
    {"type": "measure", "name": "SA", "distance": ["S", "A"]},
    {"type": "measure", "name": "angle_SA_base", "angle": ["S", "A", "A", "B", "C"]}
  ],
  "config": {"view": {"projection": "cavalier", "angle": 60}},
  "style": {"edges": {"width": 1.2}}
}
```

</details>

### A function, its extrema and a tangent

Tool: [`plot`](../../README.md#plot-graphs-of-functions).

<p align="center"><img src="images/cubic_function.png" alt="A function, its extrema and a tangent" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: plot -->
```json
{
  "config": {
    "title": "$f(x) = x^3 - 3x + 1$",
    "x_range": [-2.5, 2.5],
    "y_range": [-3, 5],
    "x_step": 1,
    "y_step": 1
  },
  "elements": [
    {
      "type": "function",
      "expression": "x^3 - 3x + 1",
      "label": {"text": "\\mathcal{C}_f", "pos": 0.92, "anchor": "right"}
    },
    {
      "type": "points",
      "coordinates": [[-1, 3]],
      "labels": ["M(-1, 3)"],
      "label_anchor": "above left",
      "projections": true,
      "style": {"color": "red"}
    },
    {
      "type": "points",
      "coordinates": [[1, -1]],
      "labels": ["m(1, -1)"],
      "label_anchor": "below right",
      "projections": true,
      "style": {"color": "red"}
    },
    {
      "type": "tangent",
      "expression": "x^3 - 3x + 1",
      "at_x": 0,
      "domain": [-1.2, 1.4],
      "style": {"color": "teal", "line": "dashed"},
      "label": {"text": "T_0", "pos": 1.0, "anchor": "right"}
    }
  ]
}
```

</details>

*"The curve in red, called (C), with larger green points."*

<p align="center"><img src="images/cubic_function_1.png" alt="The curve in red, called (C), with larger green points." width="560"></p>

Style: `{"C_f": {"color": "red", "label": "(C)"}, "points": {"color": "green!50!black", "size": 1.6}}`

<details>
<summary>Full JSON</summary>

<!-- tool: plot -->
```json
{
  "config": {
    "title": "$f(x) = x^3 - 3x + 1$",
    "x_range": [-2.5, 2.5],
    "y_range": [-3, 5],
    "x_step": 1,
    "y_step": 1
  },
  "elements": [
    {
      "type": "function",
      "expression": "x^3 - 3x + 1",
      "label": {"text": "\\mathcal{C}_f", "pos": 0.92, "anchor": "right"}
    },
    {
      "type": "points",
      "coordinates": [[-1, 3]],
      "labels": ["M(-1, 3)"],
      "label_anchor": "above left",
      "projections": true,
      "style": {"color": "red"}
    },
    {
      "type": "points",
      "coordinates": [[1, -1]],
      "labels": ["m(1, -1)"],
      "label_anchor": "below right",
      "projections": true,
      "style": {"color": "red"}
    },
    {
      "type": "tangent",
      "expression": "x^3 - 3x + 1",
      "at_x": 0,
      "domain": [-1.2, 1.4],
      "style": {"color": "teal", "line": "dashed"},
      "label": {"text": "T_0", "pos": 1.0, "anchor": "right"}
    }
  ],
  "style": {
    "C_f": {"color": "red", "label": "(C)"},
    "points": {"color": "green!50!black", "size": 1.6}
  }
}
```

</details>

*"Without the tangent and without the dotted lines."*

<p align="center"><img src="images/cubic_function_2.png" alt="Without the tangent and without the dotted lines." width="560"></p>

Style: `{"tangent_1": false, "projections": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: plot -->
```json
{
  "config": {
    "title": "$f(x) = x^3 - 3x + 1$",
    "x_range": [-2.5, 2.5],
    "y_range": [-3, 5],
    "x_step": 1,
    "y_step": 1
  },
  "elements": [
    {
      "type": "function",
      "expression": "x^3 - 3x + 1",
      "label": {"text": "\\mathcal{C}_f", "pos": 0.92, "anchor": "right"}
    },
    {
      "type": "points",
      "coordinates": [[-1, 3]],
      "labels": ["M(-1, 3)"],
      "label_anchor": "above left",
      "projections": true,
      "style": {"color": "red"}
    },
    {
      "type": "points",
      "coordinates": [[1, -1]],
      "labels": ["m(1, -1)"],
      "label_anchor": "below right",
      "projections": true,
      "style": {"color": "red"}
    },
    {
      "type": "tangent",
      "expression": "x^3 - 3x + 1",
      "at_x": 0,
      "domain": [-1.2, 1.4],
      "style": {"color": "teal", "line": "dashed"},
      "label": {"text": "T_0", "pos": 1.0, "anchor": "right"}
    }
  ],
  "style": {"tangent_1": false, "projections": false}
}
```

</details>

**For the students.** *"No numbers on the axes, no coordinates: the students read them."*

<p align="center"><img src="images/cubic_function_3.png" alt="No numbers on the axes, no coordinates: the students read them." width="560"></p>

Style: `{"tick_labels": false, "points": false, "projections": false, "title": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: plot -->
```json
{
  "config": {
    "title": "$f(x) = x^3 - 3x + 1$",
    "x_range": [-2.5, 2.5],
    "y_range": [-3, 5],
    "x_step": 1,
    "y_step": 1
  },
  "elements": [
    {
      "type": "function",
      "expression": "x^3 - 3x + 1",
      "label": {"text": "\\mathcal{C}_f", "pos": 0.92, "anchor": "right"}
    },
    {
      "type": "points",
      "coordinates": [[-1, 3]],
      "labels": ["M(-1, 3)"],
      "label_anchor": "above left",
      "projections": true,
      "style": {"color": "red"}
    },
    {
      "type": "points",
      "coordinates": [[1, -1]],
      "labels": ["m(1, -1)"],
      "label_anchor": "below right",
      "projections": true,
      "style": {"color": "red"}
    },
    {
      "type": "tangent",
      "expression": "x^3 - 3x + 1",
      "at_x": 0,
      "domain": [-1.2, 1.4],
      "style": {"color": "teal", "line": "dashed"},
      "label": {"text": "T_0", "pos": 1.0, "anchor": "right"}
    }
  ],
  "style": {"tick_labels": false, "points": false, "projections": false, "title": false}
}
```

</details>

### A triangle and its circumcircle

Tool: [`geometry2d`](../../README.md#geometry2d-plane-geometry-by-construction).

<p align="center"><img src="images/circumcircle.png" alt="A triangle and its circumcircle" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: geometry2d -->
```json
{
  "steps": [
    {"type": "point", "id": "A", "at": [0, 0]},
    {"type": "point", "id": "B", "at": [6, 0]},
    {"type": "point", "id": "C", "at": [1.6, 4]},
    {"type": "perpendicular_bisector", "id": "m1", "of": ["A", "B"]},
    {"type": "perpendicular_bisector", "id": "m2", "of": ["B", "C"]},
    {"type": "intersection", "ids": ["O"], "of": ["m1", "m2"]},
    {"type": "circumcircle", "id": "c", "triangle": ["A", "B", "C"]},
    {"type": "midpoint", "id": "I", "of": ["A", "B"]},
    {"type": "midpoint", "id": "J", "of": ["B", "C"]},
    {
      "type": "draw_circles",
      "circles": ["c"],
      "labels": {"c": "\\mathcal{C}"},
      "style": {"color": "blue"}
    },
    {
      "type": "draw_lines",
      "lines": ["m1", "m2"],
      "style": {"color": "gray", "line": "dashed", "thickness": "thin"}
    },
    {
      "type": "draw_polygon",
      "vertices": ["A", "B", "C"],
      "style": {"thickness": "thick", "fill": "blue!10", "opacity": 0.6}
    },
    {"type": "mark_right_angle", "angle": ["B", "I", "O"]},
    {"type": "mark_right_angle", "angle": ["C", "J", "O"]},
    {"type": "mark_equal", "segments": [["A", "I"], ["I", "B"]], "ticks": 1},
    {"type": "mark_equal", "segments": [["B", "J"], ["J", "C"]], "ticks": 2},
    {
      "type": "draw_segments",
      "segments": [["O", "A"]],
      "style": {"color": "red", "line": "dashed"}
    },
    {
      "type": "label_segment",
      "segment": ["O", "A"],
      "text": "R",
      "side": "right",
      "color": "red"
    },
    {"type": "draw_points", "points": ["A", "B", "C", "O", "I", "J"]}
  ]
}
```

</details>

*"A thick red circle, perpendicular bisectors in dotted blue."*

<p align="center"><img src="images/circumcircle_1.png" alt="A thick red circle, perpendicular bisectors in dotted blue." width="560"></p>

Style: `{"c": {"color": "red", "width": 1.6}, "m_1": {"color": "blue", "line": "dotted", "width": 1}, "m_2": {"color": "blue", "line": "dotted", "width": 1}}`

<details>
<summary>Full JSON</summary>

<!-- tool: geometry2d -->
```json
{
  "steps": [
    {"type": "point", "id": "A", "at": [0, 0]},
    {"type": "point", "id": "B", "at": [6, 0]},
    {"type": "point", "id": "C", "at": [1.6, 4]},
    {"type": "perpendicular_bisector", "id": "m1", "of": ["A", "B"]},
    {"type": "perpendicular_bisector", "id": "m2", "of": ["B", "C"]},
    {"type": "intersection", "ids": ["O"], "of": ["m1", "m2"]},
    {"type": "circumcircle", "id": "c", "triangle": ["A", "B", "C"]},
    {"type": "midpoint", "id": "I", "of": ["A", "B"]},
    {"type": "midpoint", "id": "J", "of": ["B", "C"]},
    {
      "type": "draw_circles",
      "circles": ["c"],
      "labels": {"c": "\\mathcal{C}"},
      "style": {"color": "blue"}
    },
    {
      "type": "draw_lines",
      "lines": ["m1", "m2"],
      "style": {"color": "gray", "line": "dashed", "thickness": "thin"}
    },
    {
      "type": "draw_polygon",
      "vertices": ["A", "B", "C"],
      "style": {"thickness": "thick", "fill": "blue!10", "opacity": 0.6}
    },
    {"type": "mark_right_angle", "angle": ["B", "I", "O"]},
    {"type": "mark_right_angle", "angle": ["C", "J", "O"]},
    {"type": "mark_equal", "segments": [["A", "I"], ["I", "B"]], "ticks": 1},
    {"type": "mark_equal", "segments": [["B", "J"], ["J", "C"]], "ticks": 2},
    {
      "type": "draw_segments",
      "segments": [["O", "A"]],
      "style": {"color": "red", "line": "dashed"}
    },
    {
      "type": "label_segment",
      "segment": ["O", "A"],
      "text": "R",
      "side": "right",
      "color": "red"
    },
    {"type": "draw_points", "points": ["A", "B", "C", "O", "I", "J"]}
  ],
  "style": {
    "c": {"color": "red", "width": 1.6},
    "m_1": {"color": "blue", "line": "dotted", "width": 1},
    "m_2": {"color": "blue", "line": "dotted", "width": 1}
  }
}
```

</details>

**For the students.** *"Only the triangle: the students draw the circle."*

<p align="center"><img src="images/circumcircle_2.png" alt="Only the triangle: the students draw the circle." width="560"></p>

Style: `{"c": false, "m_1": false, "m_2": false, "equal_marks": false, "right_angles": false, "O": false, "OA": false, "I": false, "J": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: geometry2d -->
```json
{
  "steps": [
    {"type": "point", "id": "A", "at": [0, 0]},
    {"type": "point", "id": "B", "at": [6, 0]},
    {"type": "point", "id": "C", "at": [1.6, 4]},
    {"type": "perpendicular_bisector", "id": "m1", "of": ["A", "B"]},
    {"type": "perpendicular_bisector", "id": "m2", "of": ["B", "C"]},
    {"type": "intersection", "ids": ["O"], "of": ["m1", "m2"]},
    {"type": "circumcircle", "id": "c", "triangle": ["A", "B", "C"]},
    {"type": "midpoint", "id": "I", "of": ["A", "B"]},
    {"type": "midpoint", "id": "J", "of": ["B", "C"]},
    {
      "type": "draw_circles",
      "circles": ["c"],
      "labels": {"c": "\\mathcal{C}"},
      "style": {"color": "blue"}
    },
    {
      "type": "draw_lines",
      "lines": ["m1", "m2"],
      "style": {"color": "gray", "line": "dashed", "thickness": "thin"}
    },
    {
      "type": "draw_polygon",
      "vertices": ["A", "B", "C"],
      "style": {"thickness": "thick", "fill": "blue!10", "opacity": 0.6}
    },
    {"type": "mark_right_angle", "angle": ["B", "I", "O"]},
    {"type": "mark_right_angle", "angle": ["C", "J", "O"]},
    {"type": "mark_equal", "segments": [["A", "I"], ["I", "B"]], "ticks": 1},
    {"type": "mark_equal", "segments": [["B", "J"], ["J", "C"]], "ticks": 2},
    {
      "type": "draw_segments",
      "segments": [["O", "A"]],
      "style": {"color": "red", "line": "dashed"}
    },
    {
      "type": "label_segment",
      "segment": ["O", "A"],
      "text": "R",
      "side": "right",
      "color": "red"
    },
    {"type": "draw_points", "points": ["A", "B", "C", "O", "I", "J"]}
  ],
  "style": {
    "c": false,
    "m_1": false,
    "m_2": false,
    "equal_marks": false,
    "right_angles": false,
    "O": false,
    "OA": false,
    "I": false,
    "J": false
  }
}
```

</details>

## Geography and geology

### The population pyramid of Cameroon

Tool: [`age_pyramid`](../../README.md#age_pyramid-population-pyramids).

<p align="center"><img src="images/population_pyramid.png" alt="The population pyramid of Cameroon" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: age_pyramid -->
```json
{
  "title": "Population pyramid of Cameroon",
  "subtitle": "around 2020, approximate values",
  "unit": "percent",
  "male": [7.9, 7.0, 6.3, 5.6, 4.8, 4.0, 3.4, 2.9, 2.3, 1.8, 1.4, 1.1, 0.8, 0.6, 0.4, 0.25, 0.2],
  "female": [7.7, 6.9, 6.2, 5.5, 4.8, 4.1, 3.5, 2.9, 2.3, 1.8, 1.5, 1.2, 0.9, 0.7, 0.5, 0.3, 0.3]
}
```

</details>

*"Bring out the 20-24 age group in red."*

<p align="center"><img src="images/population_pyramid_1.png" alt="Bring out the 20-24 age group in red." width="560"></p>

Style: `{"age_20_24": {"fill": "red!60", "color": "red!70!black"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: age_pyramid -->
```json
{
  "title": "Population pyramid of Cameroon",
  "subtitle": "around 2020, approximate values",
  "unit": "percent",
  "male": [7.9, 7.0, 6.3, 5.6, 4.8, 4.0, 3.4, 2.9, 2.3, 1.8, 1.4, 1.1, 0.8, 0.6, 0.4, 0.25, 0.2],
  "female": [7.7, 6.9, 6.2, 5.5, 4.8, 4.1, 3.5, 2.9, 2.3, 1.8, 1.5, 1.2, 0.9, 0.7, 0.5, 0.3, 0.3],
  "style": {"age_20_24": {"fill": "red!60", "color": "red!70!black"}}
}
```

</details>

*"Men in green, women in violet, with the percentages."*

<p align="center"><img src="images/population_pyramid_2.png" alt="Men in green, women in violet, with the percentages." width="560"></p>

Style: `{"male": "green!50!black", "female": "violet", "values": true}`

<details>
<summary>Full JSON</summary>

<!-- tool: age_pyramid -->
```json
{
  "title": "Population pyramid of Cameroon",
  "subtitle": "around 2020, approximate values",
  "unit": "percent",
  "male": [7.9, 7.0, 6.3, 5.6, 4.8, 4.0, 3.4, 2.9, 2.3, 1.8, 1.4, 1.1, 0.8, 0.6, 0.4, 0.25, 0.2],
  "female": [7.7, 6.9, 6.2, 5.5, 4.8, 4.1, 3.5, 2.9, 2.3, 1.8, 1.5, 1.2, 0.9, 0.7, 0.5, 0.3, 0.3],
  "style": {"male": "green!50!black", "female": "violet", "values": true}
}
```

</details>

**For the students.** *"White bars to colour in, without the summary."*

<p align="center"><img src="images/population_pyramid_3.png" alt="White bars to colour in, without the summary." width="560"></p>

Style: `{"bars": {"fill": "white", "color": "black"}, "summary": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: age_pyramid -->
```json
{
  "title": "Population pyramid of Cameroon",
  "subtitle": "around 2020, approximate values",
  "unit": "percent",
  "male": [7.9, 7.0, 6.3, 5.6, 4.8, 4.0, 3.4, 2.9, 2.3, 1.8, 1.4, 1.1, 0.8, 0.6, 0.4, 0.25, 0.2],
  "female": [7.7, 6.9, 6.2, 5.5, 4.8, 4.1, 3.5, 2.9, 2.3, 1.8, 1.5, 1.2, 0.9, 0.7, 0.5, 0.3, 0.3],
  "style": {"bars": {"fill": "white", "color": "black"}, "summary": false}
}
```

</details>

### The cities and rivers of Cameroon

Tool: [`school_map`](../../README.md#school_map-outline-maps-for-geography).

<p align="center"><img src="images/cameroon_map.png" alt="The cities and rivers of Cameroon" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: school_map -->
```json
{
  "map": "cameroon",
  "title": "Main cities and rivers of Cameroon",
  "style": "blank",
  "cities": [
    "Yaoundé",
    "Douala",
    "Garoua",
    "Maroua",
    "Bamenda",
    "Bafoussam",
    "Ngaoundéré",
    "Bertoua",
    "Ebolowa",
    "Buea",
    "Kribi"
  ],
  "show": {"borders": false, "rivers": true, "lakes": true, "graticule": true}
}
```

</details>

*"The sea in blue, the land in yellow, Douala in red and larger."*

<p align="center"><img src="images/cameroon_map_1.png" alt="The sea in blue, the land in yellow, Douala in red and larger." width="560"></p>

Style: `{"preset": "color", "sea": {"fill": "cyan!30"}, "land": {"fill": "yellow!20"}, "douala": {"fill": "red", "size": 2}}`

<details>
<summary>Full JSON</summary>

<!-- tool: school_map -->
```json
{
  "map": "cameroon",
  "title": "Main cities and rivers of Cameroon",
  "style": {
    "preset": "color",
    "sea": {"fill": "cyan!30"},
    "land": {"fill": "yellow!20"},
    "douala": {"fill": "red", "size": 2}
  },
  "cities": [
    "Yaoundé",
    "Douala",
    "Garoua",
    "Maroua",
    "Bamenda",
    "Bafoussam",
    "Ngaoundéré",
    "Bertoua",
    "Ebolowa",
    "Buea",
    "Kribi"
  ],
  "show": {"borders": false, "rivers": true, "lakes": true, "graticule": true}
}
```

</details>

**For the students.** *"The cities without their names."*

<p align="center"><img src="images/cameroon_map_2.png" alt="The cities without their names." width="560"></p>

Style: `{"city_names": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: school_map -->
```json
{
  "map": "cameroon",
  "title": "Main cities and rivers of Cameroon",
  "style": {"preset": "blank", "city_names": false},
  "cities": [
    "Yaoundé",
    "Douala",
    "Garoua",
    "Maroua",
    "Bamenda",
    "Bafoussam",
    "Ngaoundéré",
    "Bertoua",
    "Ebolowa",
    "Buea",
    "Kribi"
  ],
  "show": {"borders": false, "rivers": true, "lakes": true, "graticule": true}
}
```

</details>

### A graben between two faults

Tool: [`cross_section`](../../README.md#cross_section-topographic-profiles-and-geological-cross-sections).

<p align="center"><img src="images/graben.png" alt="A graben between two faults" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: cross_section -->
```json
{
  "title": "A graben between two normal faults",
  "distance_unit": "m",
  "azimuth": 90,
  "profile": [
    [0, 520],
    [400, 530],
    [800, 545],
    [1200, 520],
    [1600, 470],
    [2000, 450],
    [2400, 455],
    [2800, 490],
    [3200, 540],
    [3600, 560],
    [4000, 555]
  ],
  "units": [
    {"name": "B", "lithology": "granite", "label": "Granite basement"},
    {"name": "S", "lithology": "sandstone", "label": "Sandstones", "thickness": 120},
    {"name": "C", "lithology": "claystone", "label": "Claystones", "thickness": 90},
    {"name": "L", "lithology": "limestone", "label": "Limestones", "thickness": 100},
    {"name": "Q", "lithology": "sand", "label": "Alluvium"}
  ],
  "contacts": [
    {"x": 300, "base_of": "L", "dip": 6, "dip_direction": 90},
    {"x": 3500, "base_of": "L", "dip": 6, "dip_direction": 90}
  ],
  "faults": [
    {
      "x": 1150,
      "dip": 65,
      "dip_direction": 90,
      "kind": "normal",
      "throw": 150,
      "label": "F1"
    },
    {
      "x": 2900,
      "dip": 65,
      "dip_direction": 270,
      "kind": "normal",
      "throw": 150,
      "label": "F2"
    }
  ],
  "wells": [{"x": 2000, "label": "Borehole S1"}]
}
```

</details>

*"The ground in green, thick red faults, light blue limestones."*

<p align="center"><img src="images/graben_1.png" alt="The ground in green, thick red faults, light blue limestones." width="560"></p>

Style: `{"topography": {"color": "green!50!black", "width": 2}, "faults": {"color": "red", "width": 2}, "limestone": {"fill": "cyan!25"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: cross_section -->
```json
{
  "title": "A graben between two normal faults",
  "distance_unit": "m",
  "azimuth": 90,
  "profile": [
    [0, 520],
    [400, 530],
    [800, 545],
    [1200, 520],
    [1600, 470],
    [2000, 450],
    [2400, 455],
    [2800, 490],
    [3200, 540],
    [3600, 560],
    [4000, 555]
  ],
  "units": [
    {"name": "B", "lithology": "granite", "label": "Granite basement"},
    {"name": "S", "lithology": "sandstone", "label": "Sandstones", "thickness": 120},
    {"name": "C", "lithology": "claystone", "label": "Claystones", "thickness": 90},
    {"name": "L", "lithology": "limestone", "label": "Limestones", "thickness": 100},
    {"name": "Q", "lithology": "sand", "label": "Alluvium"}
  ],
  "contacts": [
    {"x": 300, "base_of": "L", "dip": 6, "dip_direction": 90},
    {"x": 3500, "base_of": "L", "dip": 6, "dip_direction": 90}
  ],
  "faults": [
    {
      "x": 1150,
      "dip": 65,
      "dip_direction": 90,
      "kind": "normal",
      "throw": 150,
      "label": "F1"
    },
    {
      "x": 2900,
      "dip": 65,
      "dip_direction": 270,
      "kind": "normal",
      "throw": 150,
      "label": "F2"
    }
  ],
  "wells": [{"x": 2000, "label": "Borehole S1"}],
  "style": {
    "topography": {"color": "green!50!black", "width": 2},
    "faults": {"color": "red", "width": 2},
    "limestone": {"fill": "cyan!25"}
  }
}
```

</details>

**For the students.** *"White layers without letters or key: the students colour them."*

<p align="center"><img src="images/graben_2.png" alt="White layers without letters or key: the students colour them." width="560"></p>

Style: `{"units": {"fill": "white"}, "labels": false, "legend": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: cross_section -->
```json
{
  "title": "A graben between two normal faults",
  "distance_unit": "m",
  "azimuth": 90,
  "profile": [
    [0, 520],
    [400, 530],
    [800, 545],
    [1200, 520],
    [1600, 470],
    [2000, 450],
    [2400, 455],
    [2800, 490],
    [3200, 540],
    [3600, 560],
    [4000, 555]
  ],
  "units": [
    {"name": "B", "lithology": "granite", "label": "Granite basement"},
    {"name": "S", "lithology": "sandstone", "label": "Sandstones", "thickness": 120},
    {"name": "C", "lithology": "claystone", "label": "Claystones", "thickness": 90},
    {"name": "L", "lithology": "limestone", "label": "Limestones", "thickness": 100},
    {"name": "Q", "lithology": "sand", "label": "Alluvium"}
  ],
  "contacts": [
    {"x": 300, "base_of": "L", "dip": 6, "dip_direction": 90},
    {"x": 3500, "base_of": "L", "dip": 6, "dip_direction": 90}
  ],
  "faults": [
    {
      "x": 1150,
      "dip": 65,
      "dip_direction": 90,
      "kind": "normal",
      "throw": 150,
      "label": "F1"
    },
    {
      "x": 2900,
      "dip": 65,
      "dip_direction": 270,
      "kind": "normal",
      "throw": 150,
      "label": "F2"
    }
  ],
  "wells": [{"x": 2000, "label": "Borehole S1"}],
  "style": {"units": {"fill": "white"}, "labels": false, "legend": false}
}
```

</details>

## Biology and computing

### Albinism in a family

Tool: [`pedigree`](../../README.md#pedigree-family-trees-with-the-analysis-of-the-mode-of-inheritance).

<p align="center"><img src="images/albinism.png" alt="Albinism in a family" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: pedigree -->
```json
{
  "title": "Albinism: genotypes deduced for an autosomal recessive trait",
  "trait": "albinism",
  "inheritance": "autosomal_recessive",
  "individuals": [
    {"id": "g1", "sex": "male"},
    {"id": "g2", "sex": "female"},
    {"id": "a", "sex": "male", "father": "g1", "mother": "g2"},
    {"id": "w", "sex": "female"},
    {"id": "b", "sex": "female", "father": "g1", "mother": "g2"},
    {"id": "h", "sex": "male"},
    {"id": "e", "sex": "male", "father": "g1", "mother": "g2"},
    {
      "id": "c1",
      "sex": "male",
      "father": "a",
      "mother": "w",
      "affected": true,
      "proband": true
    },
    {"id": "c2", "sex": "female", "father": "a", "mother": "w"},
    {"id": "c3", "sex": "female", "father": "a", "mother": "w", "affected": true},
    {"id": "c4", "sex": "male", "father": "h", "mother": "b"},
    {"id": "c5", "sex": "female", "father": "h", "mother": "b"}
  ]
}
```

</details>

*"Affected people in black, and the proband circled in red."*

<p align="center"><img src="images/albinism_1.png" alt="Affected people in black, and the proband circled in red." width="560"></p>

Style: `{"affected": {"fill": "black"}, "c_1": {"color": "red", "width": 2}}`

<details>
<summary>Full JSON</summary>

<!-- tool: pedigree -->
```json
{
  "title": "Albinism: genotypes deduced for an autosomal recessive trait",
  "trait": "albinism",
  "inheritance": "autosomal_recessive",
  "individuals": [
    {"id": "g1", "sex": "male"},
    {"id": "g2", "sex": "female"},
    {"id": "a", "sex": "male", "father": "g1", "mother": "g2"},
    {"id": "w", "sex": "female"},
    {"id": "b", "sex": "female", "father": "g1", "mother": "g2"},
    {"id": "h", "sex": "male"},
    {"id": "e", "sex": "male", "father": "g1", "mother": "g2"},
    {
      "id": "c1",
      "sex": "male",
      "father": "a",
      "mother": "w",
      "affected": true,
      "proband": true
    },
    {"id": "c2", "sex": "female", "father": "a", "mother": "w"},
    {"id": "c3", "sex": "female", "father": "a", "mother": "w", "affected": true},
    {"id": "c4", "sex": "male", "father": "h", "mother": "b"},
    {"id": "c5", "sex": "female", "father": "h", "mother": "b"}
  ],
  "style": {"affected": {"fill": "black"}, "c_1": {"color": "red", "width": 2}}
}
```

</details>

**For the students.** *"Neither the genotypes nor the mode of inheritance: the students deduce them."*

<p align="center"><img src="images/albinism_2.png" alt="Neither the genotypes nor the mode of inheritance: the students deduce them." width="560"></p>

Fields: `title`: `"Albinism in a family"`.

Style: `{"genotypes": false, "mode": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: pedigree -->
```json
{
  "title": "Albinism in a family",
  "trait": "albinism",
  "inheritance": "autosomal_recessive",
  "individuals": [
    {"id": "g1", "sex": "male"},
    {"id": "g2", "sex": "female"},
    {"id": "a", "sex": "male", "father": "g1", "mother": "g2"},
    {"id": "w", "sex": "female"},
    {"id": "b", "sex": "female", "father": "g1", "mother": "g2"},
    {"id": "h", "sex": "male"},
    {"id": "e", "sex": "male", "father": "g1", "mother": "g2"},
    {
      "id": "c1",
      "sex": "male",
      "father": "a",
      "mother": "w",
      "affected": true,
      "proband": true
    },
    {"id": "c2", "sex": "female", "father": "a", "mother": "w"},
    {"id": "c3", "sex": "female", "father": "a", "mother": "w", "affected": true},
    {"id": "c4", "sex": "male", "father": "h", "mother": "b"},
    {"id": "c5", "sex": "female", "father": "h", "mother": "b"}
  ],
  "style": {"genotypes": false, "mode": false}
}
```

</details>

### The majority of three votes

Tool: [`truth_table`](../../README.md#truth_table-truth-tables).

<p align="center"><img src="images/majority_vote.png" alt="The majority of three votes" width="560"></p>

<details>
<summary>Full JSON</summary>

<!-- tool: truth_table -->
```json
{
  "title": "Majority of three voters",
  "variables": ["A", "B", "C"],
  "outputs": [{"name": "M", "expression": "AB + AC + BC"}],
  "show": {"steps": true}
}
```

</details>

*"Grey header, inputs in blue, true rows in green."*

<p align="center"><img src="images/majority_vote_1.png" alt="Grey header, inputs in blue, true rows in green." width="560"></p>

Style: `{"header": {"fill": "gray!30"}, "inputs": "blue", "highlight": {"show": true, "fill": "green!30"}}`

<details>
<summary>Full JSON</summary>

<!-- tool: truth_table -->
```json
{
  "title": "Majority of three voters",
  "variables": ["A", "B", "C"],
  "outputs": [{"name": "M", "expression": "AB + AC + BC"}],
  "show": {"steps": true},
  "style": {
    "header": {"fill": "gray!30"},
    "inputs": "blue",
    "highlight": {"show": true, "fill": "green!30"}
  }
}
```

</details>

**For the students.** *"An empty column M, and no expression."*

<p align="center"><img src="images/majority_vote_2.png" alt="An empty column M, and no expression." width="560"></p>

Style: `{"column_m": false, "results": false, "highlight": false}`

<details>
<summary>Full JSON</summary>

<!-- tool: truth_table -->
```json
{
  "title": "Majority of three voters",
  "variables": ["A", "B", "C"],
  "outputs": [{"name": "M", "expression": "AB + AC + BC"}],
  "show": {"steps": true},
  "style": {"column_m": false, "results": false, "highlight": false}
}
```

</details>
