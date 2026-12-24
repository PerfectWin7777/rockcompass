# steel_profile

Dimensioned cross-sections of IPE, HEA, HEB, UPN and angle sections, with their computed properties.

[All the tools](../README.md) · [Guide of `steel_profile`](../../../src/rockcompass/tools/steel_profile/guide.md)

[Angles](#angles) · [Catalogue extract](#catalogue-extract) · [Channel blank](#channel-blank) · [Comparison](#comparison) · [Complete](#complete) · [Hea heb](#hea-heb) · [Ipe properties](#ipe-properties)

## Angles

![steel_profile / angles](angles.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Equal-leg angles",
  "profiles": [
    "L 40x40x4",
    "L 80x80x8",
    "L 120x12"
  ],
  "show": {
    "principal_axes": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "note": "properties computed from the true outline, root radii included; within about 2 % of the published tables",
  "steel_density_kg_m3": 7850,
  "axes": "y-y is the strong (horizontal) axis, z-z the weak (vertical) axis",
  "sections": {
    "L 40×40×4": {
      "series": "L",
      "family": "equal-leg angle",
      "dimensions_mm": {
        "a": 40,
        "t": 4,
        "r1": 6
      },
      "area_cm2": 3.08,
      "mass_kg_per_m": 2.42,
      "table_mass_kg_per_m": 2.42,
      "Iy_cm4": 4.5,
      "Iz_cm4": 4.5,
      "Wel_y_cm3": 1.6,
      "Wel_z_cm3": 1.6,
      "iy_cm": 1.2,
      "iz_cm": 1.2,
      "centroid_from_back_mm": 11.2,
      "Iu_cm4": 7.1,
      "Iv_cm4": 1.9,
      "iv_cm": 0.78
    },
    "L 80×80×8": {
      "series": "L",
      "family": "equal-leg angle",
      "dimensions_mm": {
        "a": 80,
        "t": 8,
        "r1": 10
      },
      "area_cm2": 12.27,
      "mass_kg_per_m": 9.63,
      "table_mass_kg_per_m": 9.63,
      "Iy_cm4": 72.2,
      "Iz_cm4": 72.2,
      "Wel_y_cm3": 12.6,
      "Wel_z_cm3": 12.6,
      "iy_cm": 2.43,
      "iz_cm": 2.43,
      "centroid_from_back_mm": 22.5,
      "Iu_cm4": 114.5,
      "Iv_cm4": 29.9,
      "iv_cm": 1.56
    },
    "L 120×120×12": {
      "series": "L",
      "family": "equal-leg angle",
      "dimensions_mm": {
        "a": 120,
        "t": 12,
        "r1": 13
      },
      "area_cm2": 27.55,
      "mass_kg_per_m": 21.62,
      "table_mass_kg_per_m": 21.6,
      "Iy_cm4": 367.5,
      "Iz_cm4": 367.5,
      "Wel_y_cm3": 42.7,
      "Wel_z_cm3": 42.7,
      "iy_cm": 3.65,
      "iz_cm": 3.65,
      "centroid_from_back_mm": 34.0,
      "Iu_cm4": 583.5,
      "Iv_cm4": 151.6,
      "iv_cm": 2.35
    }
  }
}
```

</details>

## Catalogue extract

![steel_profile / catalogue_extract](catalogue_extract.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Sections for exercise 3",
  "profiles": [
    "IPE 200",
    "UPN 160",
    "L 60x60x6"
  ],
  "show": {
    "properties": true,
    "principal_axes": true,
    "radii": true
  },
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "note": "properties computed from the true outline, root radii included; within about 2 % of the published tables",
  "steel_density_kg_m3": 7850,
  "axes": "y-y is the strong (horizontal) axis, z-z the weak (vertical) axis",
  "sections": {
    "IPE 200": {
      "series": "IPE",
      "family": "I or H section",
      "dimensions_mm": {
        "h": 200,
        "b": 100,
        "tw": 5.6,
        "tf": 8.5,
        "r": 12
      },
      "area_cm2": 28.51,
      "mass_kg_per_m": 22.38,
      "table_mass_kg_per_m": 22.4,
      "Iy_cm4": 1945.4,
      "Iz_cm4": 142.4,
      "Wel_y_cm3": 194.5,
      "Wel_z_cm3": 28.5,
      "iy_cm": 8.26,
      "iz_cm": 2.23
    },
    "UPN 160": {
      "series": "UPN",
      "family": "channel",
      "dimensions_mm": {
        "h": 160,
        "b": 65,
        "tw": 7.5,
        "t": 10.5,
        "r1": 10.5,
        "r2": 5.5
      },
      "area_cm2": 24.37,
      "mass_kg_per_m": 19.13,
      "table_mass_kg_per_m": 18.8,
      "Iy_cm4": 941.6,
      "Iz_cm4": 87.0,
      "Wel_y_cm3": 117.7,
      "Wel_z_cm3": 18.8,
      "iy_cm": 6.22,
      "iz_cm": 1.89,
      "centroid_from_back_mm": 18.6
    },
    "L 60×60×6": {
      "series": "L",
      "family": "equal-leg angle",
      "dimensions_mm": {
        "a": 60,
        "t": 6,
        "r1": 8
      },
      "area_cm2": 6.91,
      "mass_kg_per_m": 5.42,
      "table_mass_kg_per_m": 5.42,
      "Iy_cm4": 22.8,
      "Iz_cm4": 22.8,
      "Wel_y_cm3": 5.3,
      "Wel_z_cm3": 5.3,
      "iy_cm": 1.82,
      "iz_cm": 1.82,
      "centroid_from_back_mm": 16.9,
      "Iu_cm4": 36.1,
      "Iv_cm4": 9.4,
      "iv_cm": 1.17
    }
  }
}
```

</details>

## Channel blank

![steel_profile / channel_blank](channel_blank.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Find the centroid and the second moments of area",
  "profiles": [
    "UPN 240"
  ],
  "show": {
    "dimensions": true,
    "centroid": false,
    "axes": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "note": "properties computed from the true outline, root radii included; within about 2 % of the published tables",
  "steel_density_kg_m3": 7850,
  "axes": "y-y is the strong (horizontal) axis, z-z the weak (vertical) axis",
  "sections": {
    "UPN 240": {
      "series": "UPN",
      "family": "channel",
      "dimensions_mm": {
        "h": 240,
        "b": 85,
        "tw": 9.5,
        "t": 13,
        "r1": 13,
        "r2": 6.5
      },
      "area_cm2": 42.89,
      "mass_kg_per_m": 33.67,
      "table_mass_kg_per_m": 33.2,
      "Iy_cm4": 3665.4,
      "Iz_cm4": 253.6,
      "Wel_y_cm3": 305.5,
      "Wel_z_cm3": 40.7,
      "iy_cm": 9.24,
      "iz_cm": 2.43,
      "centroid_from_back_mm": 22.7
    }
  }
}
```

</details>

## Comparison

![steel_profile / comparison](comparison.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "profiles": [
    "HEA 200",
    "IPE 300",
    "UPN 200",
    "L 50x50x5"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "note": "properties computed from the true outline, root radii included; within about 2 % of the published tables",
  "steel_density_kg_m3": 7850,
  "axes": "y-y is the strong (horizontal) axis, z-z the weak (vertical) axis",
  "sections": {
    "HEA 200": {
      "series": "HEA",
      "family": "I or H section",
      "dimensions_mm": {
        "h": 190,
        "b": 200,
        "tw": 6.5,
        "tf": 10,
        "r": 18
      },
      "area_cm2": 53.9,
      "mass_kg_per_m": 42.31,
      "table_mass_kg_per_m": 42.3,
      "Iy_cm4": 3696.2,
      "Iz_cm4": 1335.6,
      "Wel_y_cm3": 389.1,
      "Wel_z_cm3": 133.6,
      "iy_cm": 8.28,
      "iz_cm": 4.98
    },
    "IPE 300": {
      "series": "IPE",
      "family": "I or H section",
      "dimensions_mm": {
        "h": 300,
        "b": 150,
        "tw": 7.1,
        "tf": 10.7,
        "r": 15
      },
      "area_cm2": 53.86,
      "mass_kg_per_m": 42.28,
      "table_mass_kg_per_m": 42.2,
      "Iy_cm4": 8364.2,
      "Iz_cm4": 603.8,
      "Wel_y_cm3": 557.6,
      "Wel_z_cm3": 80.5,
      "iy_cm": 12.46,
      "iz_cm": 3.35
    },
    "UPN 200": {
      "series": "UPN",
      "family": "channel",
      "dimensions_mm": {
        "h": 200,
        "b": 75,
        "tw": 8.5,
        "t": 11.5,
        "r1": 11.5,
        "r2": 6
      },
      "area_cm2": 32.65,
      "mass_kg_per_m": 25.63,
      "table_mass_kg_per_m": 25.3,
      "Iy_cm4": 1946.8,
      "Iz_cm4": 151.4,
      "Wel_y_cm3": 194.7,
      "Wel_z_cm3": 27.8,
      "iy_cm": 7.72,
      "iz_cm": 2.15,
      "centroid_from_back_mm": 20.4
    },
    "L 50×50×5": {
      "series": "L",
      "family": "equal-leg angle",
      "dimensions_mm": {
        "a": 50,
        "t": 5,
        "r1": 7
      },
      "area_cm2": 4.8,
      "mass_kg_per_m": 3.77,
      "table_mass_kg_per_m": 3.77,
      "Iy_cm4": 11.0,
      "Iz_cm4": 11.0,
      "Wel_y_cm3": 3.0,
      "Wel_z_cm3": 3.0,
      "iy_cm": 1.51,
      "iz_cm": 1.51,
      "centroid_from_back_mm": 14.0,
      "Iu_cm4": 17.4,
      "Iv_cm4": 4.5,
      "iv_cm": 0.97
    }
  }
}
```

</details>

## Complete

![steel_profile / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "profiles": [
    "IPE 400"
  ],
  "title": "IPE 400 beam",
  "show": {
    "dimensions": true,
    "axes": true,
    "principal_axes": false,
    "centroid": true,
    "properties": true,
    "radii": true
  },
  "decimal_sign": ".",
  "style": {
    "IPE_400": {
      "fill": "blue!15",
      "width": 1.6
    },
    "hatching": {
      "color": "blue!60"
    },
    "axes": {
      "color": "red!80!black"
    },
    "dimensions": {
      "color": "gray!60!black"
    },
    "r": {
      "color": "orange!80!black"
    },
    "name_ipe_400": {
      "bold": true
    },
    "I_y": {
      "color": "red!80!black"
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
  "note": "properties computed from the true outline, root radii included; within about 2 % of the published tables",
  "steel_density_kg_m3": 7850,
  "axes": "y-y is the strong (horizontal) axis, z-z the weak (vertical) axis",
  "sections": {
    "IPE 400": {
      "series": "IPE",
      "family": "I or H section",
      "dimensions_mm": {
        "h": 400,
        "b": 180,
        "tw": 8.6,
        "tf": 13.5,
        "r": 21
      },
      "area_cm2": 84.55,
      "mass_kg_per_m": 66.37,
      "table_mass_kg_per_m": 66.3,
      "Iy_cm4": 23156.8,
      "Iz_cm4": 1318.0,
      "Wel_y_cm3": 1157.8,
      "Wel_z_cm3": 146.4,
      "iy_cm": 16.55,
      "iz_cm": 3.95
    }
  }
}
```

</details>

## Hea heb

![steel_profile / hea_heb](hea_heb.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Same nominal size, two series",
  "profiles": [
    "HE 300 A",
    "HE 300 B"
  ],
  "show": {
    "properties": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "note": "properties computed from the true outline, root radii included; within about 2 % of the published tables",
  "steel_density_kg_m3": 7850,
  "axes": "y-y is the strong (horizontal) axis, z-z the weak (vertical) axis",
  "sections": {
    "HEA 300": {
      "series": "HEA",
      "family": "I or H section",
      "dimensions_mm": {
        "h": 290,
        "b": 300,
        "tw": 8.5,
        "tf": 14,
        "r": 27
      },
      "area_cm2": 112.67,
      "mass_kg_per_m": 88.45,
      "table_mass_kg_per_m": 88.3,
      "Iy_cm4": 18285.2,
      "Iz_cm4": 6310.0,
      "Wel_y_cm3": 1261.0,
      "Wel_z_cm3": 420.7,
      "iy_cm": 12.74,
      "iz_cm": 7.48
    },
    "HEB 300": {
      "series": "HEB",
      "family": "I or H section",
      "dimensions_mm": {
        "h": 300,
        "b": 300,
        "tw": 11,
        "tf": 19,
        "r": 27
      },
      "area_cm2": 149.22,
      "mass_kg_per_m": 117.14,
      "table_mass_kg_per_m": 117.0,
      "Iy_cm4": 25187.3,
      "Iz_cm4": 8563.3,
      "Wel_y_cm3": 1679.2,
      "Wel_z_cm3": 570.9,
      "iy_cm": 12.99,
      "iz_cm": 7.58
    }
  }
}
```

</details>

## Ipe properties

![steel_profile / ipe_properties](ipe_properties.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "IPE 400 beam",
  "profiles": [
    "IPE 400"
  ],
  "show": {
    "properties": true,
    "radii": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "note": "properties computed from the true outline, root radii included; within about 2 % of the published tables",
  "steel_density_kg_m3": 7850,
  "axes": "y-y is the strong (horizontal) axis, z-z the weak (vertical) axis",
  "sections": {
    "IPE 400": {
      "series": "IPE",
      "family": "I or H section",
      "dimensions_mm": {
        "h": 400,
        "b": 180,
        "tw": 8.6,
        "tf": 13.5,
        "r": 21
      },
      "area_cm2": 84.55,
      "mass_kg_per_m": 66.37,
      "table_mass_kg_per_m": 66.3,
      "Iy_cm4": 23156.8,
      "Iz_cm4": 1318.0,
      "Wel_y_cm3": 1157.8,
      "Wel_z_cm3": 146.4,
      "iy_cm": 16.55,
      "iz_cm": 3.95
    }
  }
}
```

</details>
