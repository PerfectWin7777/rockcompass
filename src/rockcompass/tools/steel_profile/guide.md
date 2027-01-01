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

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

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

## Complete example and appearance

**Required:** `profiles`, one name or several (`IPE 400`, `HEA 200`, `UPN 120`,
`L 80x80x8`). Everything else has a default.

```json
{
  "profiles": ["IPE 400"], "title": "IPE 400 beam",
  "show": {
    "dimensions": true, "axes": true, "principal_axes": false, "centroid": true,
    "properties": true, "radii": true
  },
  "decimal_sign": ".",
  "style": {
    "IPE_400": {"fill": "blue!15", "width": 1.6},
    "hatching": {"color": "blue!60"},
    "axes": {"color": "red!80!black"},
    "dimensions": {"color": "gray!60!black"},
    "r": {"color": "orange!80!black"},
    "name_ipe_400": {"bold": true},
    "I_y": {"color": "red!80!black"},
    "title": {"size": 12}
  }
}
```

- **Direction and place:** the section stands on its strong axis; several profiles are
  drawn side by side.
- **Show or hide:** `show` turns off the dimensions, the axes, the centroid, the
  properties or the radii; `"dimension_2": false`, `"z": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("steel_profile", spec)` lists the
  names of a figure.
- **Names:** `hatching`, `sections`, `IPE_400`, `center_lines`, `axes`, `y`, `z`,
  `principal_axes`, `dimensions`, `dimension_1`, `dimension_2`, `radii`, `labels`,
  `leaders`, `r`, `centroid`, `names`, `name_ipe_400`, `properties`, `A`, `m`, `I_y`,
  `I_z`, `title`, `scale`...
