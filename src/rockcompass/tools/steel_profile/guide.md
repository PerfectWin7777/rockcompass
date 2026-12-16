# `steel_profile`: dimensioned cross-sections of standard steel sections

Draws the true cross-sections of hot-rolled steel sections, hatched as steel,
with their dimensions, their centroidal axes and, on request, their computed
properties. You give only the designations: the dimensions come from the
standard catalogue (Euronorm 19-57 and 53-62, DIN 1026-1, EN 10056-1), and
the area, mass per metre, second moments of area, elastic section moduli and
radii of gyration are integrated over the real outline, root radii included.
They agree with the published tables within about 2 % and come back as facts,
so a statement and its solution quote the same values.

All the sections of a figure are drawn at one scale, so that their sizes
compare at a glance. A section much smaller than the others gets its own
scale, written under its name.

## Specification

```json
{
  "profiles": ["HEA 200", "IPE 300", "UPN 200", "L 50x50x5"],
  "show": {"properties": false}
}
```

| Field | Meaning |
|---|---|
| `profiles` | 1 to 4 designations (see the catalogue below) |
| `title` | optional title; by default "Cross-sections, dimensions in mm" |
| `show` | what the figure shows (table below) |
| `decimal_sign` | `"."` (default) or `","` |

| `show` field | Default | Meaning |
|---|---|---|
| `dimensions` | `true` | h, b, the web and flange thicknesses (or a and t for an angle), in mm |
| `axes` | `true` | centroidal axes y-y (strong) and z-z (weak) |
| `centroid` | `true` | distance e from the back of a channel or an angle to its centroid |
| `principal_axes` | `false` | principal axes u-u and v-v of an angle |
| `radii` | `false` | the root radius r (r1 for channels and angles) |
| `properties` | `false` | A, mass, Iy, Iz and Wel,y written under each section |

## Catalogue

| Series | Designations |
|---|---|
| IPE | `IPE 80` to `IPE 600` |
| HEA | `HEA 100` to `HEA 500` (also written `HE 200 A`) |
| HEB | `HEB 100` to `HEB 300` (also written `HE 200 B`) |
| UPN | `UPN 80` to `UPN 300` (inner flange faces at 8 %) |
| Equal angles | `L 20x20x3` to `L 120x120x12`, also written `L 50x5` |

A designation outside the catalogue is refused with the list of the available
ones. Unequal-leg angles are not in the catalogue yet.

## Typical figures

- Compare sections: two to four designations, default `show`.
- An extract of a catalogue or a solution: `"properties": true`, with
  `"radii": true` and `"principal_axes": true` for angles.
- A statement ("find the centroid and Iy"): `"centroid": false` and
  `"axes": false`, and the dimensions only.

## Facts

```json
{
  "note": "properties computed from the true outline, root radii included; ...",
  "steel_density_kg_m3": 7850,
  "axes": "y-y is the strong (horizontal) axis, z-z the weak (vertical) axis",
  "sections": {
    "IPE 300": {"series": "IPE", "family": "I or H section",
                "dimensions_mm": {"h": 300, "b": 150, "tw": 7.1, "tf": 10.7, "r": 15},
                "area_cm2": 53.86, "mass_kg_per_m": 42.28, "table_mass_kg_per_m": 42.2,
                "Iy_cm4": 8364.2, "Iz_cm4": 603.8, "Wel_y_cm3": 557.6, "Wel_z_cm3": 80.5,
                "iy_cm": 12.46, "iz_cm": 3.35},
    "L 50×50×5": {"...": "...", "centroid_from_back_mm": 14.0,
                  "Iu_cm4": 17.4, "Iv_cm4": 4.5, "iv_cm": 0.97}
  }
}
```

The keys of `sections` are the normalised designations (`L 50×50×5` with a
multiplication sign). Channels and angles also give `centroid_from_back_mm`;
angles give their principal values `Iu_cm4`, `Iv_cm4` and `iv_cm`.

## Rules

- Never write a property by hand: quote the facts.
- One figure holds at most four sections; draw two figures for more.

## Examples

`comparison`, `catalogue_extract` (decimal comma, radii, principal axes),
`ipe_properties`, `hea_heb`, `angles` and `channel_blank` (a statement).
