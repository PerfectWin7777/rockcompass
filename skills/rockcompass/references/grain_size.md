# `grain_size`: particle-size curves, the plasticity chart and soil classes

Draws the particle-size distribution curve of one to six soil or sediment
samples on a semi-logarithmic chart, from a sieve analysis (masses retained
or percentages passing) and hydrometer points. It reads D10, D30 and D60 on
the curve and computes everything the data allow:

- the sieve table (retained, % retained, cumulative % retained, % passing),
  the mass lost during sieving and the washed mass;
- Dmax, the percentiles D5 to D95, the uniformity coefficient Cu = D60/D10
  and the curvature coefficient Cc = D30²/(D10·D60), the grading
  (well graded, poorly graded, uniform, gap graded), the Trask sorting and
  Hazen's permeability estimate when it applies;
- the gravel, sand, silt and clay fractions in the chosen standard and in
  the two others;
- Folk and Ward graphic parameters (mean, sorting, skewness, kurtosis with
  their verbal classes) and the method of moments, in phi units;
- with the Atterberg limits: the plasticity index, the position against the
  A-line and the U-line, the zone of the Casagrande chart, the activity (with
  the 2 µm fraction), the consistency and liquidity indices (with the water
  content);
- the soil classes: USCS (ASTM D2487) with its group name, AASHTO (M 145)
  with the group index, and the French GTR (NF P 11-300) classes A, B, C and
  D, using the VBS when it is given.

When an input is missing, the class is not guessed: the facts list the
candidate classes and say what is missing.

The Casagrande chart is drawn beside the curve as soon as a sample has
limits; with limits and no sieves, only the chart is drawn.

With `"statement": true` the figure becomes an exercise: the sieve table
shows the masses with empty percentage columns, the chart is blank, and the
facts give the answers.

## Specification

```json
{"title": "Sandy soil",
 "samples": [{"name": "S1", "total_mass": 2000,
   "sieves": [[20, 0], [10, 85], [5, 210], [2, 330], [1, 280], [0.5, 300],
              [0.25, 260], [0.125, 180], [0.08, 95]],
   "pan": 255, "liquid_limit": 32, "plastic_limit": 21}],
 "show": {"table": true}}
```

| Field | Meaning | Default |
|---|---|---|
| `samples` | 1 to 6 samples (see below) | none |
| `standard` | size classes of the band over the chart and of the fractions: `afnor` (NF EN ISO 14688: gravel 2 mm, sand 63 µm, clay 2 µm), `astm` (gravel 4.75 mm, sand 75 µm, fines below) or `wentworth` (sedimentology, phi classes) | `afnor` |
| `classification` | classes to compute: any of `uscs`, `aashto`, `gtr` | `uscs`, `gtr` |
| `folk_ward` | Folk and Ward and the moments in the facts and the results box | on in the facts; in the box with `wentworth` |
| `direction` | sizes `increasing` to the right, or `decreasing` (older American charts) | `increasing` |
| `x_range` | sizes shown, in mm, e.g. `[0.001, 100]` | from the data |
| `width`, `height` | size of the chart in cm | 15, 8 |
| `language` | `en` or `fr` for the labels, the results box and the chart zones (LCPC names Ap, At, Lp, Lt in French) | `en` |
| `decimal_sign` | `.` or `,` for the numbers written | a comma in French, a point in English |
| `statement` | an exercise | `false` |
| `blank` | what a statement leaves blank: `curve`, `points`, `d_values`, `results`, `table` (its percentage columns), `plasticity` | `curve`, `d_values`, `results`, `table`, `plasticity` |
| `show` | `points`, `d_values`, `fractions` (class band), `results`, `table`, `plasticity_chart`, `histogram` (% retained per interval), `sieve_numbers` (ASTM numbers over the chart), `grid` | all but `table`, `histogram`, `sieve_numbers`; the chart when limits are given |
| `title` | title | none |

### A sample

| Field | Meaning |
|---|---|
| `name`, `color` | label and color of the curve |
| `sieves` | the sieves in any order: `[size, retained]`, or `{"size": 2, "retained": 330}`, or `{"size": 2, "passing": 68.7}`; a size is in mm or an ASTM name such as `"No. 200"`, `"#40"` or `"3/4 in"` |
| `passing` | shortcut: `[[size, percent passing], ...]` |
| `pan` | mass in the pan, under the finest sieve |
| `total_mass` | dry mass before sieving; percentages are taken on it (else on the sum of the masses), and a loss above 1 % is reported |
| `washed_mass` | dry mass after washing on the finest sieve |
| `hydrometer` | sedimentation points `[[diameter mm, percent finer], ...]`, drawn as hollow marks |
| `liquid_limit`, `plastic_limit`, `plasticity_index` | Atterberg limits in %; PI is computed as LL − PL |
| `non_plastic` | the fines are non-plastic (NP) |
| `vbs` | methylene blue value, used by the GTR |
| `organic` | organic fines (O instead of C or M in the USCS) |
| `water_content` | natural water content, for the consistency index |

Masses and percentages cannot be mixed in one sample. The 80 µm sieve stands
in for the 75 µm one (and back) when the other is missing, as is usual
practice; the facts say so.

## Notes

- The curve is a monotone cubic through the points in log(size), so the
  D values never fall outside two neighbouring sieves.
- D10, Cu and Cc are left undefined when the curve does not reach 10 %
  passing: add a finer sieve or a hydrometer test.
- A fraction that the curve does not cover is split at the finest sieve
  ("sand down to 0.08 mm", "finer than 0.08 mm") rather than guessed.
- The class limits of the GTR and of the USCS follow NF P 11-300 and
  ASTM D2487; for an official report, check the edition in force.

## Complete example and appearance

**Required:** `samples`, each with its `sieves` (masses retained, or percentages) or its
hydrometer points. Everything else has a default.

```json
{
  "title": "Sandy soil: sieve analysis by masses",
  "samples": [
    {
      "liquid_limit": 32, "plastic_limit": 21, "plasticity_index": 11, "name": "S1",
      "sieves": [
        {"size": 20, "retained": 0},
        {"size": 10, "retained": 85},
        {"size": 5, "retained": 210},
        {"size": 2, "retained": 330},
        {"size": 1, "retained": 280},
        {"size": 0.5, "retained": 300},
        {"size": 0.25, "retained": 260},
        {"size": 0.125, "retained": 180},
        {"size": 0.08, "retained": 95}
      ],
      "pan": 255, "total_mass": 2000
    }
  ],
  "standard": "afnor", "classification": ["uscs", "gtr"], "direction": "increasing",
  "width": 15, "height": 8, "language": "en", "statement": false,
  "show": {
    "points": true, "d_values": true, "fractions": true, "results": true, "table": true,
    "histogram": true, "sieve_numbers": false, "grid": true
  },
  "style": {
    "S_1": {"color": "blue!80!black", "width": 1.8},
    "S1_points": {"fill": "white", "color": "blue!80!black"},
    "d_values": {"color": "red!80!black"},
    "fractions": {"fill": "yellow!20"},
    "S1_bars": {"fill": "teal!40"}, "minor_grid": false, "grid": {"color": "gray!40"},
    "headers": {"bold": true},
    "title": {"size": 13, "bold": true}
  }
}
```

- **Direction and place:** `direction` runs the sizes `increasing` or `decreasing` to
  the right, `standard` chooses the limits of the fractions.
- **Show or hide:** `show` turns off the points, the D values, the fractions, the table,
  the histogram or the results; `"D_30": false` hides one of them.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("grain_size", spec)` lists the
  names of a figure.
- **Names:** `plasticity_chart`, `grid`, `minor_grid`, `fractions`, `cobbles`,
  `coarse_gravel`, `medium_gravel`, `fine_gravel`, `coarse_sand`, `medium_sand`,
  `fine_sand`, `silt`, `fraction_limits`, `sieve_numbers`, `curves`, `soils`, `S_1`,
  `points`, `S1_points`, `d_values`, `D_30`, `D_60`, `histogram`, `frame`, `axis`,
  `ticks`, `tick_labels`, `retained_axis`, `size_axis`, `passing_axis`, `legend`,
  `legend_s1`, `bars`, `S1_bars`, `frequency_axis`, `cl_ml_band`, `a_line`, `u_line`,
  `ll_50`, `zones`, `CL`, `CH`, `ML`, `MH`, `cl_ml`, `ll_axis`, `pi_axis`,
  `chart_title`, `title`, `results`, `results_s1`, `table`, `table_s1`, `headers`,
  `rules`, `cells`, `total_row`.
