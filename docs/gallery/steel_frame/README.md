# steel_frame

Roof trusses and portal frames: geometry, lengths, masses and member forces by the method of joints.

[All the tools](../README.md) · [Guide of `steel_frame`](../../../src/rockcompass/tools/steel_frame/guide.md)

[Complete](#complete) · [Howe statement](#howe-statement) · [Portal frame rafters](#portal-frame-rafters) · [Portal frame truss](#portal-frame-truss) · [Pratt girder comma](#pratt-girder-comma) · [Roof truss forces](#roof-truss-forces) · [Warren method of joints](#warren-method-of-joints)

## Complete

![steel_frame / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "structure": "truss",
  "span": 12,
  "shape": "pitched",
  "truss": "pratt",
  "panels": 6,
  "slope": 25,
  "profiles": {
    "top_chord": "L 70×70×7",
    "bottom_chord": "L 60×60×6",
    "verticals": "L 40×40×4",
    "diagonals": "L 50×50×5"
  },
  "panel_point_load": 10,
  "show": {
    "dimensions": true,
    "profiles": true,
    "node_numbers": true,
    "member_labels": false,
    "loads": true,
    "reactions": "values",
    "forces": true
  },
  "decimal_sign": ".",
  "style": {
    "top_chord": {
      "color": "blue!80!black",
      "width": 2.4
    },
    "bottom_chord": {
      "color": "red!80!black",
      "width": 2.4
    },
    "verticals": {
      "color": "gray!60!black"
    },
    "diagonals": {
      "color": "orange!80!black",
      "width": 1.4
    },
    "loads": {
      "color": "green!45!black"
    },
    "nodes": {
      "fill": "white"
    },
    "member_forces": {
      "size": 7
    },
    "node_numbers": {
      "bold": true
    },
    "V_A": {
      "color": "violet"
    },
    "V_B": {
      "color": "violet"
    },
    "dimensions": {
      "color": "gray"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": "m, kN, kg",
  "structure": "truss",
  "span_m": 12.0,
  "rise_m": 2.798,
  "slope_deg": 25.0,
  "number_of_joints": 12,
  "number_of_members": 21,
  "members": {
    "bottom chord": {
      "count": 6,
      "lengths_m": [
        2.0
      ],
      "total_length_m": 12.0,
      "section": "L 60×60×6",
      "mass_kg": 65.1
    },
    "top chord": {
      "count": 6,
      "lengths_m": [
        2.207
      ],
      "total_length_m": 13.241,
      "section": "L 70×70×7",
      "mass_kg": 97.7
    },
    "verticals": {
      "count": 5,
      "lengths_m": [
        0.933,
        1.865,
        2.798
      ],
      "total_length_m": 8.394,
      "section": "L 40×40×4",
      "mass_kg": 20.3
    },
    "diagonals": {
      "count": 4,
      "lengths_m": [
        2.735,
        3.439
      ],
      "total_length_m": 12.348,
      "section": "L 50×50×5",
      "mass_kg": 46.6
    }
  },
  "total_mass_kg": 229.6,
  "determinacy": {
    "members_m": 21,
    "joints_j": 12,
    "reactions_r": 3,
    "m_plus_r_equals_2j": true,
    "verdict": "statically determinate"
  },
  "supports": {
    "joint 1": "pin",
    "joint 12": "roller"
  },
  "sign_convention": "member forces in kN, positive in tension, negative in compression",
  "joint_loads_kN": {
    "joint 1": {
      "Fx": 0.0,
      "Fy": -5.0
    },
    "joint 3": {
      "Fx": 0.0,
      "Fy": -10.0
    },
    "joint 5": {
      "Fx": 0.0,
      "Fy": -10.0
    },
    "joint 7": {
      "Fx": 0.0,
      "Fy": -10.0
    },
    "joint 9": {
      "Fx": 0.0,
      "Fy": -10.0
    },
    "joint 11": {
      "Fx": 0.0,
      "Fy": -10.0
    },
    "joint 12": {
      "Fx": 0.0,
      "Fy": -5.0
    }
  },
  "total_load_kN": {
    "Fx": 0.0,
    "Fy": -60.0
  },
  "reactions_kN": {
    "joint 1 (pin)": {
      "Rx": 0.0,
      "Ry": 30.0
    },
    "joint 12 (roller)": {
      "Ry": 30.0
    }
  },
  "member_forces_kN": {
    "b1 (1-2)": 53.613,
    "b2 (2-4)": 42.89,
    "b3 (4-6)": 32.168,
    "b4 (6-8)": 32.168,
    "b5 (8-10)": 42.89,
    "b6 (10-12)": 53.613,
    "b7 (1-3)": -59.155,
    "b8 (3-5)": -59.155,
    "b9 (5-7)": -47.324,
    "b10 (7-9)": -47.324,
    "b11 (9-11)": -59.155,
    "b12 (11-12)": -59.155,
    "b13 (2-3)": -10.0,
    "b14 (4-5)": -15.0,
    "b15 (6-7)": 0.0,
    "b16 (8-9)": -15.0,
    "b17 (10-11)": -10.0,
    "b18 (2-5)": 14.662,
    "b19 (4-7)": 18.438,
    "b20 (7-8)": 18.438,
    "b21 (9-10)": 14.662
  },
  "max_tension_kN": {
    "member": "b1 (1-2)",
    "force": 53.613
  },
  "max_compression_kN": {
    "member": "b8 (3-5)",
    "force": -59.155
  },
  "zero_force_members": [
    "b15 (6-7)"
  ]
}
```

</details>

## Howe statement

![steel_frame / howe_statement](howe_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Howe truss: find the forces in the members",
  "span": 16,
  "truss": "howe",
  "panels": 8,
  "rise": 4,
  "panel_point_load": 12,
  "show": {
    "node_numbers": true,
    "member_labels": true,
    "dimensions": true,
    "reactions": "unknown"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": "m, kN, kg",
  "structure": "truss",
  "span_m": 16.0,
  "rise_m": 4.0,
  "slope_deg": 26.57,
  "number_of_joints": 16,
  "number_of_members": 29,
  "members": {
    "bottom chord": {
      "count": 8,
      "lengths_m": [
        2.0
      ],
      "total_length_m": 16.0
    },
    "top chord": {
      "count": 8,
      "lengths_m": [
        2.236
      ],
      "total_length_m": 17.889
    },
    "verticals": {
      "count": 7,
      "lengths_m": [
        1.0,
        2.0,
        3.0,
        4.0
      ],
      "total_length_m": 16.0
    },
    "diagonals": {
      "count": 6,
      "lengths_m": [
        2.236,
        2.828,
        3.606
      ],
      "total_length_m": 17.34
    }
  },
  "determinacy": {
    "members_m": 29,
    "joints_j": 16,
    "reactions_r": 3,
    "m_plus_r_equals_2j": true,
    "verdict": "statically determinate"
  },
  "supports": {
    "joint 1": "pin",
    "joint 16": "roller"
  },
  "sign_convention": "member forces in kN, positive in tension, negative in compression",
  "joint_loads_kN": {
    "joint 1": {
      "Fx": 0.0,
      "Fy": -6.0
    },
    "joint 3": {
      "Fx": 0.0,
      "Fy": -12.0
    },
    "joint 5": {
      "Fx": 0.0,
      "Fy": -12.0
    },
    "joint 7": {
      "Fx": 0.0,
      "Fy": -12.0
    },
    "joint 9": {
      "Fx": 0.0,
      "Fy": -12.0
    },
    "joint 11": {
      "Fx": 0.0,
      "Fy": -12.0
    },
    "joint 13": {
      "Fx": 0.0,
      "Fy": -12.0
    },
    "joint 15": {
      "Fx": 0.0,
      "Fy": -12.0
    },
    "joint 16": {
      "Fx": 0.0,
      "Fy": -6.0
    }
  },
  "total_load_kN": {
    "Fx": 0.0,
    "Fy": -96.0
  },
  "reactions_kN": {
    "joint 1 (pin)": {
      "Rx": 0.0,
      "Ry": 48.0
    },
    "joint 16 (roller)": {
      "Ry": 48.0
    }
  },
  "member_forces_kN": {
    "b1 (1-2)": 84.0,
    "b2 (2-4)": 84.0,
    "b3 (4-6)": 72.0,
    "b4 (6-8)": 60.0,
    "b5 (8-10)": 60.0,
    "b6 (10-12)": 72.0,
    "b7 (12-14)": 84.0,
    "b8 (14-16)": 84.0,
    "b9 (1-3)": -93.915,
    "b10 (3-5)": -80.498,
    "b11 (5-7)": -67.082,
    "b12 (7-9)": -53.666,
    "b13 (9-11)": -53.666,
    "b14 (11-13)": -67.082,
    "b15 (13-15)": -80.498,
    "b16 (15-16)": -93.915,
    "b17 (2-3)": 0.0,
    "b18 (4-5)": 6.0,
    "b19 (6-7)": 12.0,
    "b20 (8-9)": 36.0,
    "b21 (10-11)": 12.0,
    "b22 (12-13)": 6.0,
    "b23 (14-15)": 0.0,
    "b24 (3-4)": -13.416,
    "b25 (5-6)": -16.971,
    "b26 (7-8)": -21.633,
    "b27 (8-11)": -21.633,
    "b28 (10-13)": -16.971,
    "b29 (12-15)": -13.416
  },
  "max_tension_kN": {
    "member": "b1 (1-2)",
    "force": 84.0
  },
  "max_compression_kN": {
    "member": "b9 (1-3)",
    "force": -93.915
  },
  "zero_force_members": [
    "b17 (2-3)",
    "b23 (14-15)"
  ]
}
```

</details>

## Portal frame rafters

![steel_frame / portal_frame_rafters](portal_frame_rafters.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "structure": "portal_frame",
  "truss": "none",
  "span": 20,
  "slope": 8,
  "column_height": 7,
  "profiles": {
    "columns": "HEA 300",
    "rafters": "IPE 360"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": "m, kN, kg",
  "structure": "portal_frame",
  "span_m": 20.0,
  "rise_m": 1.405,
  "slope_deg": 8.0,
  "column_height_m": 7.0,
  "ridge_height_m": 8.405,
  "column_bases": "pinned",
  "number_of_joints": 5,
  "number_of_members": 4,
  "members": {
    "rafters": {
      "count": 2,
      "lengths_m": [
        10.098
      ],
      "total_length_m": 20.197,
      "section": "IPE 360",
      "mass_kg": 1154.1
    },
    "columns": {
      "count": 2,
      "lengths_m": [
        7.0
      ],
      "total_length_m": 14.0,
      "section": "HEA 300",
      "mass_kg": 1238.3
    }
  },
  "total_mass_kg": 2392.4
}
```

</details>

## Portal frame truss

![steel_frame / portal_frame_truss](portal_frame_truss.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "structure": "portal_frame",
  "title": "Warehouse portal frame, cross-section",
  "span": 15,
  "panels": 6,
  "slope": 12,
  "column_height": 6,
  "base": "fixed",
  "profiles": {
    "columns": "HEA 240",
    "top_chord": "L 80x80x8",
    "bottom_chord": "L 70x70x7",
    "verticals": "L 50x50x5",
    "diagonals": "L 50x50x5"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": "m, kN, kg",
  "structure": "portal_frame",
  "span_m": 15.0,
  "rise_m": 1.594,
  "slope_deg": 12.0,
  "column_height_m": 6.0,
  "ridge_height_m": 7.594,
  "column_bases": "fixed",
  "number_of_joints": 14,
  "number_of_members": 23,
  "members": {
    "bottom chord": {
      "count": 6,
      "lengths_m": [
        2.5
      ],
      "total_length_m": 15.0,
      "section": "L 70×70×7",
      "mass_kg": 110.7
    },
    "top chord": {
      "count": 6,
      "lengths_m": [
        2.556
      ],
      "total_length_m": 15.335,
      "section": "L 80×80×8",
      "mass_kg": 147.7
    },
    "verticals": {
      "count": 5,
      "lengths_m": [
        0.531,
        1.063,
        1.594
      ],
      "total_length_m": 4.783,
      "section": "L 50×50×5",
      "mass_kg": 18.0
    },
    "diagonals": {
      "count": 4,
      "lengths_m": [
        2.717,
        2.965
      ],
      "total_length_m": 11.363,
      "section": "L 50×50×5",
      "mass_kg": 42.9
    },
    "columns": {
      "count": 2,
      "lengths_m": [
        6.0
      ],
      "total_length_m": 12.0,
      "section": "HEA 240",
      "mass_kg": 724.6
    }
  },
  "total_mass_kg": 1043.9
}
```

</details>

## Pratt girder comma

![steel_frame / pratt_girder_comma](pratt_girder_comma.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "span": 18,
  "shape": "parallel",
  "truss": "pratt",
  "panels": 6,
  "depth": 2.0,
  "panel_point_load": 25,
  "profiles": {
    "top_chord": "HEA 160",
    "bottom_chord": "HEA 140",
    "verticals": "L 80x80x8",
    "diagonals": "L 90x90x9"
  },
  "show": {
    "forces": true
  },
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": "m, kN, kg",
  "structure": "truss",
  "span_m": 18.0,
  "depth_m": 2.0,
  "number_of_joints": 14,
  "number_of_members": 25,
  "members": {
    "bottom chord": {
      "count": 6,
      "lengths_m": [
        3.0
      ],
      "total_length_m": 18.0,
      "section": "HEA 140",
      "mass_kg": 444.3
    },
    "top chord": {
      "count": 6,
      "lengths_m": [
        3.0
      ],
      "total_length_m": 18.0,
      "section": "HEA 160",
      "mass_kg": 548.5
    },
    "verticals": {
      "count": 7,
      "lengths_m": [
        2.0
      ],
      "total_length_m": 14.0,
      "section": "L 80×80×8",
      "mass_kg": 134.8
    },
    "diagonals": {
      "count": 6,
      "lengths_m": [
        3.606
      ],
      "total_length_m": 21.633,
      "section": "L 90×90×9",
      "mass_kg": 263.6
    }
  },
  "total_mass_kg": 1391.3,
  "determinacy": {
    "members_m": 25,
    "joints_j": 14,
    "reactions_r": 3,
    "m_plus_r_equals_2j": true,
    "verdict": "statically determinate"
  },
  "supports": {
    "joint 1": "pin",
    "joint 13": "roller"
  },
  "sign_convention": "member forces in kN, positive in tension, negative in compression",
  "joint_loads_kN": {
    "joint 2": {
      "Fx": 0.0,
      "Fy": -12.5
    },
    "joint 4": {
      "Fx": 0.0,
      "Fy": -25.0
    },
    "joint 6": {
      "Fx": 0.0,
      "Fy": -25.0
    },
    "joint 8": {
      "Fx": 0.0,
      "Fy": -25.0
    },
    "joint 10": {
      "Fx": 0.0,
      "Fy": -25.0
    },
    "joint 12": {
      "Fx": 0.0,
      "Fy": -25.0
    },
    "joint 14": {
      "Fx": 0.0,
      "Fy": -12.5
    }
  },
  "total_load_kN": {
    "Fx": 0.0,
    "Fy": -150.0
  },
  "reactions_kN": {
    "joint 1 (pin)": {
      "Rx": 0.0,
      "Ry": 75.0
    },
    "joint 13 (roller)": {
      "Ry": 75.0
    }
  },
  "member_forces_kN": {
    "b1 (1-3)": 0.0,
    "b2 (3-5)": 93.75,
    "b3 (5-7)": 150.0,
    "b4 (7-9)": 150.0,
    "b5 (9-11)": 93.75,
    "b6 (11-13)": 0.0,
    "b7 (2-4)": -93.75,
    "b8 (4-6)": -150.0,
    "b9 (6-8)": -168.75,
    "b10 (8-10)": -168.75,
    "b11 (10-12)": -150.0,
    "b12 (12-14)": -93.75,
    "b13 (1-2)": -75.0,
    "b14 (3-4)": -62.5,
    "b15 (5-6)": -37.5,
    "b16 (7-8)": -25.0,
    "b17 (9-10)": -37.5,
    "b18 (11-12)": -62.5,
    "b19 (13-14)": -75.0,
    "b20 (2-3)": 112.673,
    "b21 (4-5)": 67.604,
    "b22 (6-7)": 22.535,
    "b23 (7-10)": 22.535,
    "b24 (9-12)": 67.604,
    "b25 (11-14)": 112.673
  },
  "max_tension_kN": {
    "member": "b3 (5-7)",
    "force": 150.0
  },
  "max_compression_kN": {
    "member": "b9 (6-8)",
    "force": -168.75
  },
  "zero_force_members": [
    "b1 (1-3)",
    "b6 (11-13)"
  ]
}
```

</details>

## Roof truss forces

![steel_frame / roof_truss_forces](roof_truss_forces.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "span": 12,
  "panels": 6,
  "slope": 25,
  "panel_point_load": 10,
  "profiles": {
    "top_chord": "L 70x70x7",
    "bottom_chord": "L 60x60x6",
    "verticals": "L 40x40x4",
    "diagonals": "L 50x50x5"
  },
  "show": {
    "node_numbers": true,
    "forces": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": "m, kN, kg",
  "structure": "truss",
  "span_m": 12.0,
  "rise_m": 2.798,
  "slope_deg": 25.0,
  "number_of_joints": 12,
  "number_of_members": 21,
  "members": {
    "bottom chord": {
      "count": 6,
      "lengths_m": [
        2.0
      ],
      "total_length_m": 12.0,
      "section": "L 60×60×6",
      "mass_kg": 65.1
    },
    "top chord": {
      "count": 6,
      "lengths_m": [
        2.207
      ],
      "total_length_m": 13.241,
      "section": "L 70×70×7",
      "mass_kg": 97.7
    },
    "verticals": {
      "count": 5,
      "lengths_m": [
        0.933,
        1.865,
        2.798
      ],
      "total_length_m": 8.394,
      "section": "L 40×40×4",
      "mass_kg": 20.3
    },
    "diagonals": {
      "count": 4,
      "lengths_m": [
        2.735,
        3.439
      ],
      "total_length_m": 12.348,
      "section": "L 50×50×5",
      "mass_kg": 46.6
    }
  },
  "total_mass_kg": 229.6,
  "determinacy": {
    "members_m": 21,
    "joints_j": 12,
    "reactions_r": 3,
    "m_plus_r_equals_2j": true,
    "verdict": "statically determinate"
  },
  "supports": {
    "joint 1": "pin",
    "joint 12": "roller"
  },
  "sign_convention": "member forces in kN, positive in tension, negative in compression",
  "joint_loads_kN": {
    "joint 1": {
      "Fx": 0.0,
      "Fy": -5.0
    },
    "joint 3": {
      "Fx": 0.0,
      "Fy": -10.0
    },
    "joint 5": {
      "Fx": 0.0,
      "Fy": -10.0
    },
    "joint 7": {
      "Fx": 0.0,
      "Fy": -10.0
    },
    "joint 9": {
      "Fx": 0.0,
      "Fy": -10.0
    },
    "joint 11": {
      "Fx": 0.0,
      "Fy": -10.0
    },
    "joint 12": {
      "Fx": 0.0,
      "Fy": -5.0
    }
  },
  "total_load_kN": {
    "Fx": 0.0,
    "Fy": -60.0
  },
  "reactions_kN": {
    "joint 1 (pin)": {
      "Rx": 0.0,
      "Ry": 30.0
    },
    "joint 12 (roller)": {
      "Ry": 30.0
    }
  },
  "member_forces_kN": {
    "b1 (1-2)": 53.613,
    "b2 (2-4)": 42.89,
    "b3 (4-6)": 32.168,
    "b4 (6-8)": 32.168,
    "b5 (8-10)": 42.89,
    "b6 (10-12)": 53.613,
    "b7 (1-3)": -59.155,
    "b8 (3-5)": -59.155,
    "b9 (5-7)": -47.324,
    "b10 (7-9)": -47.324,
    "b11 (9-11)": -59.155,
    "b12 (11-12)": -59.155,
    "b13 (2-3)": -10.0,
    "b14 (4-5)": -15.0,
    "b15 (6-7)": 0.0,
    "b16 (8-9)": -15.0,
    "b17 (10-11)": -10.0,
    "b18 (2-5)": 14.662,
    "b19 (4-7)": 18.438,
    "b20 (7-8)": 18.438,
    "b21 (9-10)": 14.662
  },
  "max_tension_kN": {
    "member": "b1 (1-2)",
    "force": 53.613
  },
  "max_compression_kN": {
    "member": "b8 (3-5)",
    "force": -59.155
  },
  "zero_force_members": [
    "b15 (6-7)"
  ]
}
```

</details>

## Warren method of joints

![steel_frame / warren_method_of_joints](warren_method_of_joints.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "span": 10,
  "shape": "parallel",
  "truss": "warren",
  "panels": 5,
  "depth": 1.2,
  "loads": [
    {
      "node": 4,
      "fy": -20
    },
    {
      "node": 6,
      "fx": 5,
      "fy": -10
    }
  ],
  "show": {
    "node_numbers": true,
    "member_labels": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": "m, kN, kg",
  "structure": "truss",
  "span_m": 10.0,
  "depth_m": 1.2,
  "number_of_joints": 11,
  "number_of_members": 19,
  "members": {
    "bottom chord": {
      "count": 5,
      "lengths_m": [
        2.0
      ],
      "total_length_m": 10.0
    },
    "top chord": {
      "count": 4,
      "lengths_m": [
        2.0
      ],
      "total_length_m": 8.0
    },
    "diagonals": {
      "count": 10,
      "lengths_m": [
        1.562
      ],
      "total_length_m": 15.62
    }
  },
  "determinacy": {
    "members_m": 19,
    "joints_j": 11,
    "reactions_r": 3,
    "m_plus_r_equals_2j": true,
    "verdict": "statically determinate"
  },
  "supports": {
    "joint 1": "pin",
    "joint 11": "roller"
  },
  "sign_convention": "member forces in kN, positive in tension, negative in compression",
  "joint_loads_kN": {
    "joint 4": {
      "Fx": 0.0,
      "Fy": -20.0
    },
    "joint 6": {
      "Fx": 5.0,
      "Fy": -10.0
    }
  },
  "total_load_kN": {
    "Fx": 5.0,
    "Fy": -30.0
  },
  "reactions_kN": {
    "joint 1 (pin)": {
      "Rx": -5.0,
      "Ry": 18.4
    },
    "joint 11 (roller)": {
      "Ry": 11.6
    }
  },
  "member_forces_kN": {
    "b1 (1-3)": 20.333,
    "b2 (3-5)": 51.0,
    "b3 (5-7)": 48.333,
    "b4 (7-9)": 29.0,
    "b5 (9-11)": 9.667,
    "b6 (2-4)": -30.667,
    "b7 (4-6)": -44.667,
    "b8 (6-8)": -38.667,
    "b9 (8-10)": -19.333,
    "b10 (1-2)": -23.951,
    "b11 (2-3)": 23.951,
    "b12 (3-4)": -23.951,
    "b13 (4-5)": -2.083,
    "b14 (5-6)": 2.083,
    "b15 (6-7)": -15.1,
    "b16 (7-8)": 15.1,
    "b17 (8-9)": -15.1,
    "b18 (9-10)": 15.1,
    "b19 (10-11)": -15.1
  },
  "max_tension_kN": {
    "member": "b2 (3-5)",
    "force": 51.0
  },
  "max_compression_kN": {
    "member": "b7 (4-6)",
    "force": -44.667
  },
  "zero_force_members": []
}
```

</details>
