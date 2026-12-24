# optics

Geometrical optics: thin lenses and lens systems with their characteristic rays and images, plane and spherical mirrors, refraction at a boundary and prisms, with images, magnifications and angles computed.

[All the tools](../README.md) · [Guide of `optics`](../../../src/rockcompass/tools/optics/guide.md)

[Astronomical telescope](#astronomical-telescope) · [Complete](#complete) · [Concave mirror](#concave-mirror) · [Converging real image](#converging-real-image) · [Convex mirror](#convex-mirror) · [Diverging lens](#diverging-lens) · [Exercise blank](#exercise-blank) · [Magnifier](#magnifier) · [Microscope](#microscope) · [Plane mirror](#plane-mirror) · [Prism](#prism) · [Prism dispersion](#prism-dispersion) · [Refraction air water](#refraction-air-water) · [Total internal reflection](#total-internal-reflection)

## Astronomical telescope

![optics / astronomical_telescope](astronomical_telescope.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "lenses",
    "lenses": [
      {
        "id": "obj",
        "kind": "converging",
        "focal_length": 8,
        "label": "L_1",
        "center_label": "O_1",
        "focus_labels": [
          "F_1",
          "F_1'"
        ]
      },
      {
        "id": "ocu",
        "kind": "converging",
        "focal_length": 2,
        "at": 10,
        "label": "L_2",
        "center_label": "O_2",
        "focus_labels": [
          "F_2",
          "F_2'"
        ]
      }
    ],
    "source_at_infinity": {
      "angle": 8
    }
  },
  "config": {
    "y_scale": 2.5
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "lenses",
  "unit": "cm",
  "lenses": {
    "obj": {
      "kind": "converging",
      "focal_length": 8.0,
      "O": 0.0,
      "F": -8.0,
      "F'": 8.0,
      "object": {
        "at_infinity": true,
        "angle_deg": 8.0
      },
      "image": {
        "position": 8.0,
        "height": -1.124327,
        "OA'": 8.0,
        "real": true
      },
      "vergence_dioptres": 12.5
    },
    "ocu": {
      "kind": "converging",
      "focal_length": 2.0,
      "O": 10.0,
      "F": 8.0,
      "F'": 12.0,
      "object": {
        "position": 8.0,
        "height": -1.124327,
        "OA": -2.0,
        "real": true
      },
      "image": {
        "at_infinity": true,
        "angle_deg": -29.343098
      },
      "vergence_dioptres": 50.0
    }
  },
  "system": {
    "final_image": {
      "at_infinity": true,
      "angle_deg": -29.343098
    },
    "afocal": true,
    "angular_magnification": -4.0
  }
}
```

</details>

## Complete

![optics / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "width": 14,
    "y_scale": 1,
    "unit": "cm",
    "grid": false,
    "decimals": 2
  },
  "scene": {
    "type": "lenses",
    "lenses": [
      {
        "id": "L",
        "kind": "converging",
        "focal_length": 3,
        "at": 0,
        "label": "L",
        "center_label": "O",
        "focus_labels": [
          "F",
          "F'"
        ],
        "show_foci": true,
        "show_double_foci": true
      }
    ],
    "object": {
      "at": -7,
      "height": 2,
      "labels": [
        "A",
        "B"
      ]
    },
    "object_color": "blue",
    "rays": {
      "parallel": true,
      "center": true,
      "focus": true,
      "arrows": true,
      "construction_points": false,
      "colors": [
        "red",
        "orange!90!black",
        "teal"
      ]
    },
    "images": {
      "show": true,
      "projection_lines": false,
      "color": "green!50!black"
    },
    "exercise_mode": false,
    "axis_label": "\\Delta"
  },
  "style": {
    "L": {
      "color": "cyan!50!black",
      "width": 1.8
    },
    "object": {
      "color": "blue!80!black",
      "width": 2.2
    },
    "image": {
      "color": "green!50!black",
      "width": 2.2
    },
    "parallel_ray": {
      "color": "red!80!black",
      "width": 1.2
    },
    "center_ray": {
      "color": "orange!90!black",
      "width": 1.2
    },
    "focus_ray": {
      "color": "violet",
      "width": 1.2,
      "line": "dashed"
    },
    "foci": {
      "size": 1.3
    },
    "double_foci": false,
    "axis": {
      "color": "gray"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "lenses",
  "unit": "cm",
  "lenses": {
    "L": {
      "kind": "converging",
      "focal_length": 3.0,
      "O": 0.0,
      "F": -3.0,
      "F'": 3.0,
      "object": {
        "position": -7.0,
        "height": 2.0,
        "OA": -7.0,
        "real": true
      },
      "image": {
        "position": 5.25,
        "height": -1.5,
        "OA'": 5.25,
        "real": true
      },
      "vergence_dioptres": 33.333333,
      "magnification": -0.75
    }
  }
}
```

</details>

## Concave mirror

![optics / concave_mirror](concave_mirror.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "mirror",
    "kind": "concave",
    "focal_length": 2.5,
    "object": {
      "at": -7,
      "height": 1.5
    },
    "rays": [
      "parallel",
      "focus",
      "vertex"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "mirror",
  "unit": "cm",
  "kind": "concave",
  "S": 0.0,
  "object": {
    "position": -7.0,
    "height": 1.5,
    "SA": -7.0
  },
  "focal_length": 2.5,
  "F": -2.5,
  "C": -5.0,
  "radius": 5.0,
  "image": {
    "position": -3.888889,
    "height": -0.833333,
    "SA'": -3.888889,
    "real": true,
    "magnification": -0.555556
  }
}
```

</details>

## Converging real image

![optics / converging_real_image](converging_real_image.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "lenses",
    "lenses": [
      {
        "id": "L",
        "kind": "converging",
        "focal_length": 3,
        "label": "L",
        "show_double_foci": true
      }
    ],
    "object": {
      "at": -7,
      "height": 2
    },
    "rays": {
      "focus": true
    },
    "axis_label": "\\Delta"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "lenses",
  "unit": "cm",
  "lenses": {
    "L": {
      "kind": "converging",
      "focal_length": 3.0,
      "O": 0.0,
      "F": -3.0,
      "F'": 3.0,
      "object": {
        "position": -7.0,
        "height": 2.0,
        "OA": -7.0,
        "real": true
      },
      "image": {
        "position": 5.25,
        "height": -1.5,
        "OA'": 5.25,
        "real": true
      },
      "vergence_dioptres": 33.333333,
      "magnification": -0.75
    }
  }
}
```

</details>

## Convex mirror

![optics / convex_mirror](convex_mirror.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "mirror",
    "kind": "convex",
    "focal_length": 3,
    "object": {
      "at": -5,
      "height": 2
    },
    "rays": [
      "parallel",
      "vertex"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "mirror",
  "unit": "cm",
  "kind": "convex",
  "S": 0.0,
  "object": {
    "position": -5.0,
    "height": 2.0,
    "SA": -5.0
  },
  "focal_length": -3.0,
  "F": 3.0,
  "C": 6.0,
  "radius": -6.0,
  "image": {
    "position": 1.875,
    "height": 0.75,
    "SA'": 1.875,
    "real": false,
    "magnification": 0.375
  }
}
```

</details>

## Diverging lens

![optics / diverging_lens](diverging_lens.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "lenses",
    "lenses": [
      {
        "id": "L",
        "kind": "diverging",
        "focal_length": 3
      }
    ],
    "object": {
      "at": -6,
      "height": 2
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "lenses",
  "unit": "cm",
  "lenses": {
    "L": {
      "kind": "diverging",
      "focal_length": -3.0,
      "O": 0.0,
      "F": 3.0,
      "F'": -3.0,
      "object": {
        "position": -6.0,
        "height": 2.0,
        "OA": -6.0,
        "real": true
      },
      "image": {
        "position": -2.0,
        "height": 0.666667,
        "OA'": -2.0,
        "real": false
      },
      "vergence_dioptres": -33.333333,
      "magnification": 0.333333
    }
  }
}
```

</details>

## Exercise blank

![optics / exercise_blank](exercise_blank.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "grid": true
  },
  "scene": {
    "type": "lenses",
    "lenses": [
      {
        "id": "L",
        "kind": "converging",
        "focal_length": 2
      }
    ],
    "object": {
      "at": -5,
      "height": 1.5
    },
    "exercise_mode": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "lenses",
  "unit": "cm",
  "lenses": {
    "L": {
      "kind": "converging",
      "focal_length": 2.0,
      "O": 0.0,
      "F": -2.0,
      "F'": 2.0,
      "object": {
        "position": -5.0,
        "height": 1.5,
        "OA": -5.0,
        "real": true
      },
      "image": {
        "position": 3.333333,
        "height": -1.0,
        "OA'": 3.333333,
        "real": true
      },
      "vergence_dioptres": 50.0,
      "magnification": -0.666667
    }
  }
}
```

</details>

## Magnifier

![optics / magnifier](magnifier.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "lenses",
    "lenses": [
      {
        "id": "L",
        "kind": "converging",
        "focal_length": 4
      }
    ],
    "object": {
      "at": -2.5,
      "height": 1.2
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "lenses",
  "unit": "cm",
  "lenses": {
    "L": {
      "kind": "converging",
      "focal_length": 4.0,
      "O": 0.0,
      "F": -4.0,
      "F'": 4.0,
      "object": {
        "position": -2.5,
        "height": 1.2,
        "OA": -2.5,
        "real": true
      },
      "image": {
        "position": -6.666667,
        "height": 3.2,
        "OA'": -6.666667,
        "real": false
      },
      "vergence_dioptres": 25.0,
      "magnification": 2.666667
    }
  }
}
```

</details>

## Microscope

![optics / microscope](microscope.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "y_scale": 1.4
  },
  "scene": {
    "type": "lenses",
    "lenses": [
      {
        "id": "obj",
        "kind": "converging",
        "focal_length": 2,
        "label": "L_1",
        "center_label": "O_1",
        "focus_labels": [
          "F_1",
          "F_1'"
        ]
      },
      {
        "id": "ocu",
        "kind": "converging",
        "focal_length": 4,
        "at": 14,
        "label": "L_2",
        "center_label": "O_2",
        "focus_labels": [
          "F_2",
          "F_2'"
        ]
      }
    ],
    "object": {
      "at": -2.5,
      "height": 0.6
    },
    "images": {
      "labels": [
        [
          "A_1",
          "B_1"
        ],
        [
          "A'",
          "B'"
        ]
      ]
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "lenses",
  "unit": "cm",
  "lenses": {
    "obj": {
      "kind": "converging",
      "focal_length": 2.0,
      "O": 0.0,
      "F": -2.0,
      "F'": 2.0,
      "object": {
        "position": -2.5,
        "height": 0.6,
        "OA": -2.5,
        "real": true
      },
      "image": {
        "position": 10.0,
        "height": -2.4,
        "OA'": 10.0,
        "real": true
      },
      "vergence_dioptres": 50.0,
      "magnification": -4.0
    },
    "ocu": {
      "kind": "converging",
      "focal_length": 4.0,
      "O": 14.0,
      "F": 10.0,
      "F'": 18.0,
      "object": {
        "position": 10.0,
        "height": -2.4,
        "OA": -4.0,
        "real": true
      },
      "image": {
        "at_infinity": true,
        "angle_deg": -30.963757
      },
      "vergence_dioptres": 25.0
    }
  },
  "system": {
    "final_image": {
      "at_infinity": true,
      "angle_deg": -30.963757
    }
  }
}
```

</details>

## Plane mirror

![optics / plane_mirror](plane_mirror.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "mirror",
    "kind": "plane",
    "object": {
      "at": -4,
      "height": 2
    },
    "rays": [
      "parallel",
      "vertex"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "mirror",
  "unit": "cm",
  "kind": "plane",
  "S": 0.0,
  "object": {
    "position": -4.0,
    "height": 2.0,
    "SA": -4.0
  },
  "image": {
    "position": 4.0,
    "height": 2.0,
    "SA'": 4.0,
    "real": false,
    "magnification": 1.0
  }
}
```

</details>

## Prism

![optics / prism](prism.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "prism",
    "apex_angle": 60,
    "index": 1.5,
    "incidence": 50
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "prism",
  "apex_angle_deg": 60.0,
  "incidence_deg": 50.0,
  "index": 1.5,
  "refraction_first_face_deg": 30.710221,
  "incidence_second_face_deg": 29.289779,
  "emergence_deg": 47.209315,
  "deviation_deg": 37.209315,
  "critical_angle_deg": 41.810315,
  "minimum_deviation_deg": 37.180756,
  "incidence_for_minimum_deviation_deg": 48.590378
}
```

</details>

## Prism dispersion

![optics / prism_dispersion](prism_dispersion.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "prism",
    "apex_angle": 60,
    "incidence": 50,
    "show_angles": false,
    "show_normals": false,
    "rays": [
      {
        "index": 1.47,
        "color": "red",
        "label": "red"
      },
      {
        "index": 1.52,
        "color": "green!60!black"
      },
      {
        "index": 1.58,
        "color": "violet",
        "label": "violet"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "prism",
  "apex_angle_deg": 60.0,
  "incidence_deg": 50.0,
  "rays": [
    {
      "index": 1.47,
      "refraction_first_face_deg": 31.40732,
      "incidence_second_face_deg": 28.59268,
      "emergence_deg": 44.709468,
      "deviation_deg": 34.709468,
      "critical_angle_deg": 42.86491,
      "minimum_deviation_deg": 34.614432,
      "incidence_for_minimum_deviation_deg": 47.307216
    },
    {
      "index": 1.52,
      "refraction_first_face_deg": 30.263441,
      "incidence_second_face_deg": 29.736559,
      "emergence_deg": 48.932791,
      "deviation_deg": 38.932791,
      "critical_angle_deg": 41.13951,
      "minimum_deviation_deg": 38.928396,
      "incidence_for_minimum_deviation_deg": 49.464198
    },
    {
      "index": 1.58,
      "refraction_first_face_deg": 29.001876,
      "incidence_second_face_deg": 30.998124,
      "emergence_deg": 54.460582,
      "deviation_deg": 44.460582,
      "critical_angle_deg": 39.265248,
      "minimum_deviation_deg": 44.371023,
      "incidence_for_minimum_deviation_deg": 52.185511
    }
  ],
  "angular_dispersion_deg": 9.751114
}
```

</details>

## Refraction air water

![optics / refraction_air_water](refraction_air_water.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "refraction",
    "first": {
      "index": 1.0,
      "label": "air"
    },
    "second": {
      "index": 1.33,
      "label": "water",
      "fill": "blue!8"
    },
    "incidence": 45,
    "show_reflected": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "refraction",
  "n1": 1.0,
  "n2": 1.33,
  "incidence_deg": 45.0,
  "reflection_deg": 45.0,
  "total_internal_reflection": false,
  "refraction_deg": 32.117631,
  "deviation_deg": 12.882369
}
```

</details>

## Total internal reflection

![optics / total_internal_reflection](total_internal_reflection.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "refraction",
    "first": {
      "index": 1.5,
      "label": "glass",
      "fill": "cyan!10"
    },
    "second": {
      "index": 1.0,
      "label": "air"
    },
    "incidence": 55,
    "angle_labels": [
      "i",
      ""
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "refraction",
  "n1": 1.5,
  "n2": 1.0,
  "incidence_deg": 55.0,
  "reflection_deg": 55.0,
  "critical_angle_deg": 41.810315,
  "total_internal_reflection": true
}
```

</details>
