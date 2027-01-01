<h1 align="center"><img src="docs/assets/rockcompass_icon.png" width="44" align="center" alt="RockCompass icon"> RockCompass</h1>

<p align="center">
  <img src="docs/assets/rockcompass_logo.svg" width="560" alt="RockCompass logo">
</p>

<p align="center">
  <b>Exact scientific figures from validated JSON.</b><br>
  57 drawing tools for mathematics, physics, chemistry, biology, geology, geography,
  civil and mechanical engineering, electronics and history, drawn with LaTeX or
  Typst into PNG, PDF and SVG, with the values behind every figure.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="MIT License"></a>
  <img src="https://img.shields.io/badge/Python-3.9+-green.svg" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/output-PNG%20%7C%20PDF%20%7C%20SVG%20%7C%20TikZ-1e8bff.svg" alt="PNG, PDF, SVG and TikZ output">
  <a href="https://github.com/PerfectWin7777/rockcompass/actions/workflows/ci.yml"><img src="https://github.com/PerfectWin7777/rockcompass/actions/workflows/ci.yml/badge.svg?branch=dev" alt="CI"></a>
</p>

<p align="center">
  <a href="#how-it-works">How it works</a> ·
  <a href="#change-anything">Change anything</a> ·
  <a href="#gallery">Gallery</a> ·
  <a href="#latex-or-typst">LaTeX or Typst</a> ·
  <a href="#contents">Contents</a> ·
  <a href="#installation">Installation</a> ·
  <a href="#from-a-sentence-to-a-figure">From a sentence to a figure</a> ·
  <a href="#the-tools">Tools</a>
</p>

---

RockCompass turns a short JSON description of a figure into a publication-quality
drawing. You say *what* the figure shows: the forces on a block, the function to plot,
the loads on a beam, the SMILES of a molecule, the composition of a rock. RockCompass
checks that the description is coherent, computes the geometry and the physics, writes
the figure for LaTeX or for Typst, compiles it and crops the result.

It is made for teachers who prepare exercises and exams, for authors of scientific
documents, and for AI assistants, which should describe a figure rather than draw it
pixel by pixel.

- **Validated, not guessed.** Every specification is checked before anything is drawn,
  and every problem is listed at once, with the closest correct name for a typo.
- **Exact by construction.** Coordinates are computed in Python: a rope leaves a pulley
  along its true tangent, an image sits where the lens formula puts it, a curve stops at
  its asymptote, the hidden edges of a solid are found by projection.
- **Facts, not only pictures.** Each figure comes with the values computed from it:
  support reactions and bending moments, zeros and extrema, molar masses and balanced
  equations, rock names from a QAPF diagram, soil classes, critical paths, and more.
- **Two engines, one figure.** LaTeX by default, or [Typst](https://typst.app), which
  needs no TeX at all and draws a figure in a few hundredths of a second. Both draw the
  same figure from the same JSON: [see them side by side](#latex-or-typst).
- **Real LaTeX.** The body of every figure is plain TikZ that you can paste into your
  own document.
- **One command to install.** `pip install rockcompass` brings both engines: its own LaTeX
  engine with every package already downloaded, and Typst. `pip install
  "rockcompass-core[typst]"` brings Typst alone. No TeX distribution to install, no network
  needed for the first figure.
- **No language model inside.** RockCompass is a library and a command-line tool. AI
  assistants use it through its MCP server or its agent skill.

## How it works

<p align="center">
  <img src="docs/assets/pipeline.svg" alt="How RockCompass makes a figure: a request becomes a JSON specification, which is validated, computed, written as TikZ or Typst, compiled by LaTeX or Typst into figure files, and returned with the facts" width="900">
</p>

1. **A request.** You, or an AI assistant, decide what the figure must show.
2. **A JSON specification** describes it with the fields of one tool (`beam`, `plot`,
   `ternary`, ...). An assistant writes it for you from a sentence.
3. **Validation.** The specification is checked against the tool's model. A refused
   specification comes back with every problem listed.
4. **Computation.** Python works out the coordinates and the values: reactions, curves,
   intersections, images, classifications.
5. **Translation.** The figure is described once, as a scene, and written as TikZ
   (with PGFPlots, CircuiTikZ, tkz-tab, chemfig...) for LaTeX, or as Typst.
6. **The engine** compiles it: LaTeX with shell escape off and a time limit, or Typst,
   which runs inside Python with no access to the shell.
7. **Figure files:** a PDF cropped to the drawing, then PNG, JPG, WebP or SVG.
8. **Facts:** the computed values, returned as JSON with the figure.

Steps 2 to 5 and 8 need no engine, so validation, facts and the TikZ source work on
any machine. See [From a sentence to a figure](#from-a-sentence-to-a-figure) for eight
requests followed through every step.

<!-- change-anything: start -->
## Change anything

Ask for what you want to see: each element of each figure has a name, and takes a colour, a size, another text,
or goes away. On the left the figure as it comes, on the right after the request.

**"The weight in blue, the reaction in green, the friction in red."**

<p align="center">
  <img src="docs/customise/images/inclined_plane.png" alt="A block at rest on an inclined plane, as it comes" width="48%">
  <img src="docs/customise/images/inclined_plane_1.png" alt="The weight in blue, the reaction in green, the friction in red." width="48%">
</p>

Style: `{"P": "blue", "R_n": "green!50!black", "f": "red"}`

**"The currents in red and a little larger, the lamp in yellow."**

<p align="center">
  <img src="docs/customise/images/mixed_circuit.png" alt="A circuit with two branches, as it comes" width="48%">
  <img src="docs/customise/images/mixed_circuit_1.png" alt="The currents in red and a little larger, the lamp in yellow." width="48%">
</p>

Style: `{"currents": {"color": "red", "label_size": 12}, "lamp": {"fill": "yellow!70"}}`

**"A different colour for each bedroom."**

<p align="center">
  <img src="docs/customise/images/house_plan.png" alt="The plan of a house, as it comes" width="48%">
  <img src="docs/customise/images/house_plan_1.png" alt="A different colour for each bedroom." width="48%">
</p>

Style: `{"bedroom_1": {"fill": "cyan!20"}, "bedroom_2": {"fill": "yellow!30"}}`

**"A thick purple curve, black tangents, and V_eq instead of V_E."**

<p align="center">
  <img src="docs/customise/images/weak_acid_titration.png" alt="Ethanoic acid titrated with sodium hydroxide, as it comes" width="48%">
  <img src="docs/customise/images/weak_acid_titration_1.png" alt="A thick purple curve, black tangents, and V_eq instead of V_E." width="48%">
</p>

Style: `{"curve": {"color": "violet", "width": 2.8}, "tangents": {"color": "black", "line": "solid"}, "V_E": {"label": "V_{eq}", "color": "violet"}, "equivalence_point": {"color": "violet", "marker": "square", "size": 1.4}}`

**"Colour the pyramid in light blue, and its height in red."**

<p align="center">
  <img src="docs/customise/images/square_pyramid.png" alt="A pyramid with a square base, as it comes" width="48%">
  <img src="docs/customise/images/square_pyramid_1.png" alt="Colour the pyramid in light blue, and its height in red." width="48%">
</p>

Style: `{"P": {"fill": "cyan!30"}, "SH": {"color": "red", "width": 1.4}}`

**"Bring out the 20-24 age group in red."**

<p align="center">
  <img src="docs/customise/images/population_pyramid.png" alt="The population pyramid of Cameroon, as it comes" width="48%">
  <img src="docs/customise/images/population_pyramid_1.png" alt="Bring out the 20-24 age group in red." width="48%">
</p>

Style: `{"age_20_24": {"fill": "red!60", "color": "red!70!black"}}`

**[See the 89 figures of this kind, by subject](docs/customise/README.md)**, each with its JSON to copy:
forces the other way, figures without any text, blanks for the students, black and white for the photocopier.
All the settings are in [Style](#style-the-look-of-every-element).
<!-- change-anything: end -->

## Gallery

Every image here was drawn by RockCompass from one of the 503 JSON examples that ship
with it. Click an image to see its JSON and the facts computed from it.

<table>
<tr><td align="center" width="33%"><a href="docs/gallery/mechanics/README.md#complete"><img src="docs/gallery/mechanics/complete.png" alt="mechanics: inclined plane, forces and components" height="160"></a><br><sub><code>mechanics</code> · inclined plane, forces and components</sub></td><td align="center" width="33%"><a href="docs/gallery/optics/README.md#complete"><img src="docs/gallery/optics/complete.png" alt="optics: image by a converging lens" height="160"></a><br><sub><code>optics</code> · image by a converging lens</sub></td><td align="center" width="33%"><a href="docs/gallery/geometry3d/README.md#complete"><img src="docs/gallery/geometry3d/complete.png" alt="geometry3d: pyramid and its height" height="160"></a><br><sub><code>geometry3d</code> · pyramid and its height</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/circuit/README.md#complete"><img src="docs/gallery/circuit/complete.png" alt="circuit: currents of a circuit, solved" height="160"></a><br><sub><code>circuit</code> · currents of a circuit, solved</sub></td><td align="center" width="33%"><a href="docs/gallery/chemistry/README.md#complete"><img src="docs/gallery/chemistry/complete.png" alt="chemistry: esterification" height="160"></a><br><sub><code>chemistry</code> · esterification</sub></td><td align="center" width="33%"><a href="docs/gallery/plot/README.md#complete"><img src="docs/gallery/plot/complete.png" alt="plot: curve, tangent, readings" height="160"></a><br><sub><code>plot</code> · curve, tangent, readings</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/steel_frame/README.md#complete"><img src="docs/gallery/steel_frame/complete.png" alt="steel_frame: roof truss with its forces" height="160"></a><br><sub><code>steel_frame</code> · roof truss with its forces</sub></td><td align="center" width="33%"><a href="docs/gallery/building_plan/README.md#complete"><img src="docs/gallery/building_plan/complete.png" alt="building_plan: floor plan" height="160"></a><br><sub><code>building_plan</code> · floor plan</sub></td><td align="center" width="33%"><a href="docs/gallery/mechanical_drawing/README.md#complete"><img src="docs/gallery/mechanical_drawing/complete.png" alt="mechanical_drawing: flange, view and section" height="160"></a><br><sub><code>mechanical_drawing</code> · flange, view and section</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/cross_section/README.md#complete"><img src="docs/gallery/cross_section/complete.png" alt="cross_section: geological section of a graben" height="160"></a><br><sub><code>cross_section</code> · geological section of a graben</sub></td><td align="center" width="33%"><a href="docs/gallery/stereonet/README.md#complete"><img src="docs/gallery/stereonet/complete.png" alt="stereonet: bedding and faults" height="160"></a><br><sub><code>stereonet</code> · bedding and faults</sub></td><td align="center" width="33%"><a href="docs/gallery/school_map/README.md#complete"><img src="docs/gallery/school_map/complete.png" alt="school_map: cities and rivers of Cameroon" height="160"></a><br><sub><code>school_map</code> · cities and rivers of Cameroon</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/grain_size/README.md#complete"><img src="docs/gallery/grain_size/complete.png" alt="grain_size: sieve analysis, plasticity chart, USCS and GTR" height="160"></a><br><sub><code>grain_size</code> · sieve analysis, plasticity chart, USCS and GTR</sub></td><td align="center" width="33%"><a href="docs/gallery/pedigree/README.md#complete"><img src="docs/gallery/pedigree/complete.png" alt="pedigree: genotypes in a family" height="160"></a><br><sub><code>pedigree</code> · genotypes in a family</sub></td><td align="center" width="33%"><a href="docs/gallery/project_schedule/README.md#complete"><img src="docs/gallery/project_schedule/complete.png" alt="project_schedule: Gantt chart on real dates" height="160"></a><br><sub><code>project_schedule</code> · Gantt chart on real dates</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/electric_field/README.md#complete"><img src="docs/gallery/electric_field/complete.png" alt="electric_field: field lines and equipotentials" height="160"></a><br><sub><code>electric_field</code> · field lines and equipotentials</sub></td><td align="center" width="33%"><a href="docs/gallery/charged_particle/README.md#complete"><img src="docs/gallery/charged_particle/complete.png" alt="charged_particle: electron between two plates" height="160"></a><br><sub><code>charged_particle</code> · electron between two plates</sub></td><td align="center" width="33%"><a href="docs/gallery/magnetic_field/README.md#complete"><img src="docs/gallery/magnetic_field/complete.png" alt="magnetic_field: field of two wires, their forces" height="160"></a><br><sub><code>magnetic_field</code> · field of two wires, their forces</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/laplace_force/README.md#complete"><img src="docs/gallery/laplace_force/complete.png" alt="laplace_force: rod on rails" height="160"></a><br><sub><code>laplace_force</code> · rod on rails</sub></td><td align="center" width="33%"><a href="docs/gallery/induction/README.md#complete"><img src="docs/gallery/induction/complete.png" alt="induction: rod moving in a field" height="160"></a><br><sub><code>induction</code> · rod moving in a field</sub></td><td align="center" width="33%"><a href="docs/gallery/beam/README.md#complete"><img src="docs/gallery/beam/complete.png" alt="beam: shear force and bending moment" height="160"></a><br><sub><code>beam</code> · shear force and bending moment</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/transient/README.md#complete"><img src="docs/gallery/transient/complete.png" alt="transient: charge of a capacitor" height="160"></a><br><sub><code>transient</code> · charge of a capacitor</sub></td><td align="center" width="33%"><a href="docs/gallery/ac_circuit/README.md#complete"><img src="docs/gallery/ac_circuit/complete.png" alt="ac_circuit: phasors of an RLC circuit" height="160"></a><br><sub><code>ac_circuit</code> · phasors of an RLC circuit</sub></td><td align="center" width="33%"><a href="docs/gallery/oscilloscope/README.md#complete"><img src="docs/gallery/oscilloscope/complete.png" alt="oscilloscope: two channels and their shift" height="160"></a><br><sub><code>oscilloscope</code> · two channels and their shift</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/titration/README.md#complete"><img src="docs/gallery/titration/complete.png" alt="titration: pH curve, tangents, indicator" height="160"></a><br><sub><code>titration</code> · pH curve, tangents, indicator</sub></td><td align="center" width="33%"><a href="docs/gallery/acid_base_diagram/README.md#complete"><img src="docs/gallery/acid_base_diagram/complete.png" alt="acid_base_diagram: distribution of the species" height="160"></a><br><sub><code>acid_base_diagram</code> · distribution of the species</sub></td><td align="center" width="33%"><a href="docs/gallery/reaction_kinetics/README.md#complete"><img src="docs/gallery/reaction_kinetics/complete.png" alt="reaction_kinetics: rates and half-life" height="160"></a><br><sub><code>reaction_kinetics</code> · rates and half-life</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/energy_profile/README.md#complete"><img src="docs/gallery/energy_profile/complete.png" alt="energy_profile: with and without a catalyst" height="160"></a><br><sub><code>energy_profile</code> · with and without a catalyst</sub></td><td align="center" width="33%"><a href="docs/gallery/electrochemical_cell/README.md#complete"><img src="docs/gallery/electrochemical_cell/complete.png" alt="electrochemical_cell: Daniell cell and its emf" height="160"></a><br><sub><code>electrochemical_cell</code> · Daniell cell and its emf</sub></td><td align="center" width="33%"><a href="docs/gallery/lab_apparatus/README.md#complete"><img src="docs/gallery/lab_apparatus/complete.png" alt="lab_apparatus: heating under reflux" height="160"></a><br><sub><code>lab_apparatus</code> · heating under reflux</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/stereochemistry/README.md#complete"><img src="docs/gallery/stereochemistry/complete.png" alt="stereochemistry: two enantiomers, R and S" height="160"></a><br><sub><code>stereochemistry</code> · two enantiomers, R and S</sub></td><td align="center" width="33%"><a href="docs/gallery/wiring_diagram/README.md#complete"><img src="docs/gallery/wiring_diagram/complete.png" alt="wiring_diagram: two-way switching, lamp on" height="160"></a><br><sub><code>wiring_diagram</code> · two-way switching, lamp on</sub></td><td align="center" width="33%"><a href="docs/gallery/electrical_plan/README.md#complete"><img src="docs/gallery/electrical_plan/complete.png" alt="electrical_plan: electrical plan of two rooms" height="160"></a><br><sub><code>electrical_plan</code> · electrical plan of two rooms</sub></td></tr>
<tr><td align="center" width="33%"><a href="docs/gallery/age_pyramid/README.md#complete"><img src="docs/gallery/age_pyramid/complete.png" alt="age_pyramid: population pyramid" height="160"></a><br><sub><code>age_pyramid</code> · population pyramid</sub></td><td align="center" width="33%"><a href="docs/gallery/timeline/README.md#complete"><img src="docs/gallery/timeline/complete.png" alt="timeline: periods and dates" height="160"></a><br><sub><code>timeline</code> · periods and dates</sub></td><td align="center" width="33%"><a href="docs/gallery/ternary/README.md#complete"><img src="docs/gallery/ternary/complete.png" alt="ternary: granitoids on the QAPF diagram" height="160"></a><br><sub><code>ternary</code> · granitoids on the QAPF diagram</sub></td></tr>
</table>

The [full gallery](docs/gallery/README.md) has a page for each tool: its examples, their JSON
and their facts, 503 in all, with the PNG and SVG files beside them.

## LaTeX or Typst

Every figure can be drawn by two engines: LaTeX, the default, and
[Typst](https://typst.app). Each tool describes its figure once, as a scene that
RockCompass writes as TikZ for LaTeX and as Typst for Typst. What LaTeX packages draw
(PGFPlots axes, tkz-tab tables, CircuiTikZ symbols, mhchem formulas) is drawn for Typst by
RockCompass's own code, measured against them. The figures below come from the same JSON.
The first eight are picked across the tools; the last ones are the examples where the two
engines differ the most, so the largest gaps are shown, not hidden.

<!-- engines:start -->
<table>
<tr><th>Example</th><th>LaTeX (pdfLaTeX)</th><th>Typst</th></tr>
<tr><td><code>plot</code><br>complete<br><sub>difference 1.87 %, ink 0.01 %</sub></td><td><img src="docs/assets/engines/plot--complete-latex.png" width="380" alt="plot complete drawn with LaTeX"></td><td><img src="docs/assets/engines/plot--complete-typst.png" width="380" alt="plot complete drawn with Typst"></td></tr>
<tr><td><code>mechanics</code><br>complete<br><sub>difference 0.0 %, ink 0.02 %</sub></td><td><img src="docs/assets/engines/mechanics--complete-latex.png" width="380" alt="mechanics complete drawn with LaTeX"></td><td><img src="docs/assets/engines/mechanics--complete-typst.png" width="380" alt="mechanics complete drawn with Typst"></td></tr>
<tr><td><code>chemistry</code><br>complete<br><sub>difference 0.04 %, ink 0.0 %</sub></td><td><img src="docs/assets/engines/chemistry--complete-latex.png" width="380" alt="chemistry complete drawn with LaTeX"></td><td><img src="docs/assets/engines/chemistry--complete-typst.png" width="380" alt="chemistry complete drawn with Typst"></td></tr>
<tr><td><code>circuit</code><br>complete<br><sub>difference 0.52 %, ink 0.03 %</sub></td><td><img src="docs/assets/engines/circuit--complete-latex.png" width="380" alt="circuit complete drawn with LaTeX"></td><td><img src="docs/assets/engines/circuit--complete-typst.png" width="380" alt="circuit complete drawn with Typst"></td></tr>
<tr><td><code>geometry3d</code><br>complete<br><sub>difference 0.0 %, ink 0.0 %</sub></td><td><img src="docs/assets/engines/geometry3d--complete-latex.png" width="380" alt="geometry3d complete drawn with LaTeX"></td><td><img src="docs/assets/engines/geometry3d--complete-typst.png" width="380" alt="geometry3d complete drawn with Typst"></td></tr>
<tr><td><code>steel_frame</code><br>complete<br><sub>difference 0.0 %, ink 0.0 %</sub></td><td><img src="docs/assets/engines/steel_frame--complete-latex.png" width="380" alt="steel_frame complete drawn with LaTeX"></td><td><img src="docs/assets/engines/steel_frame--complete-typst.png" width="380" alt="steel_frame complete drawn with Typst"></td></tr>
<tr><td><code>variation</code><br>complete<br><sub>difference 0.32 %, ink 0.19 %</sub></td><td><img src="docs/assets/engines/variation--complete-latex.png" width="380" alt="variation complete drawn with LaTeX"></td><td><img src="docs/assets/engines/variation--complete-typst.png" width="380" alt="variation complete drawn with Typst"></td></tr>
<tr><td><code>cross_section</code><br>complete<br><sub>difference 0.76 %, ink 0.51 %</sub></td><td><img src="docs/assets/engines/cross_section--complete-latex.png" width="380" alt="cross_section complete drawn with LaTeX"></td><td><img src="docs/assets/engines/cross_section--complete-typst.png" width="380" alt="cross_section complete drawn with Typst"></td></tr>
<tr><td><code>truth_table</code><br>complete<br><sub>difference 18.7 %, ink 12.19 %</sub><br><sub><b>among the largest gaps</b></sub></td><td><img src="docs/assets/engines/truth_table--complete-latex.png" width="380" alt="truth_table complete drawn with LaTeX"></td><td><img src="docs/assets/engines/truth_table--complete-typst.png" width="380" alt="truth_table complete drawn with Typst"></td></tr>
<tr><td><code>titration</code><br>iron permanganate<br><sub>difference 10.84 %, ink 6.15 %</sub><br><sub><b>among the largest gaps</b></sub></td><td><img src="docs/assets/engines/titration--iron_permanganate-latex.png" width="380" alt="titration iron_permanganate drawn with LaTeX"></td><td><img src="docs/assets/engines/titration--iron_permanganate-typst.png" width="380" alt="titration iron_permanganate drawn with Typst"></td></tr>
</table>

Over the 501 examples both engines draw, the Typst figure differs from the pdfLaTeX one by a median of 0.11 % (247 examples under 0.1 %, 350 under 1 %), and by 18.7 % at worst (`truth_table/complete`). The ink only one engine draws is 0.02 % at the median and 12.19 % at worst (`truth_table/complete`).

| Measure | LaTeX: pdfLaTeX | LaTeX: Tectonic | Typst |
| --- | --- | --- | --- |
| Time to make one PDF (median) | 1.20 s | 3.08 s | 0.06 s |
| Time for every example (502 with pdfLaTeX, 490 with Tectonic, 501 with Typst) | 655 s | 1586 s | 38 s |
| PDF file (median) | 72.6 kB | not measured | 16.3 kB |
| SVG file (median) | 34.2 kB | not measured | 65.8 kB |
| PNG at 200 dpi file (median) | 49.7 kB | not measured | 49.7 kB |

| Install | Engines | Download |
| --- | --- | --- |
| `pip install rockcompass` | LaTeX (Tectonic and its packages) and Typst | 108.1 MB |
| `pip install "rockcompass-core[typst]"` | Typst | 83.5 MB |
| `pip install rockcompass-core` | LaTeX from your own TeX distribution | 48.4 MB |

Measured by `python scripts/build_engine_comparison.py` on Linux x86_64 (Intel(R) Xeon(R) Processor @ 2.10GHz, 4 cores, 4 figures drawn at once), RockCompass 0.3.0, Python 3.13.18, pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian), Tectonic 0.17.0, typst-py 0.15.2. The difference is the share of the LaTeX figure's ink where the two pictures, rendered at 150 dpi, blurred and aligned, clearly differ; the ink score counts lines that only one engine draws. Tectonic reads the LaTeX files that ship with `pip install rockcompass`, so it downloads nothing. Downloads are every wheel pip fetches on Linux x86_64 with Python 3.13.18, measured by `python scripts/measure_install.py downloads`.
<!-- engines:end -->

Where the two engines differ:

- **Speed.** Typst makes a figure more than ten times faster than pdfLaTeX, which matters
  for a server, an AI assistant or a whole book of figures.
- **Download.** The `typst` package is larger than the LaTeX files of `rockcompass-tex`, so
  a Typst-only install still downloads most of what the full install does.
- **Small text in formulas.** Under about 7 pt, LaTeX sets math with fonts drawn for that
  size and keeps subscripts at 5 pt, while Typst scales its 10 pt math font down: a
  `\tiny` label such as `D_{60}` comes out narrower in Typst, with a smaller subscript.
  This is the difference behind the ink scores of the grain-size curves.
- **Line breaks.** A long paragraph (the summary under a grain-size curve) may break its
  lines at another word: Typst's line breaking is close to TeX's, not the same.
- **What only LaTeX draws.** A molecule given as chemfig code is drawn by chemfig, in
  LaTeX only. With both engines installed it falls back to LaTeX with a
  `RockCompassWarning`; with Typst alone it raises an error that says LaTeX is needed.
- **Arabic.** Typst writes Arabic labels itself; with LaTeX they need LuaLaTeX (see
  [Arabic labels](#arabic-labels)).
- **Sources.** `figure.tikz` and the `.tex` and `.tikz` files are LaTeX whichever engine
  drew the figure; `figure.typ()` and `.typ` files give the Typst source.

Take LaTeX to paste the TikZ into a LaTeX document or to draw chemfig code; take Typst for
speed, or on a machine without TeX. To install either or both, see
[Which command to use](#which-command-to-use); to switch, see
[Choosing the engine](#choosing-the-engine).

## Contents

- [How it works](#how-it-works), [Change anything](#change-anything) and the [Gallery](#gallery)
- [LaTeX or Typst](#latex-or-typst): figures drawn by both engines, side by side, and the measurements
- [Quick start](#quick-start)
- [From a sentence to a figure](#from-a-sentence-to-a-figure): six requests followed
  from the sentence to the JSON, the LaTeX and the figure
- [Installation](#installation)
  - [Which command to use](#which-command-to-use)
  - [What `pip install rockcompass` brings](#what-pip-install-rockcompass-brings)
  - [Checking the installation: `rockcompass doctor`](#checking-the-installation-rockcompass-doctor)
  - [Adding or completing LaTeX: `rockcompass setup`](#adding-or-completing-latex-rockcompass-setup)
  - [SVG export](#svg-export)
  - [Choosing the engine](#choosing-the-engine)
  - [Folders and uninstalling](#folders-and-uninstalling)
- [Python API](#python-api): [the `Figure` object](#the-figure-object),
  [errors](#errors), [safety limits](#safety-limits)
- [Command line](#command-line)
- [Use it from an AI assistant](#use-it-from-an-ai-assistant):
  [MCP server](#mcp-server), [agent skill](#agent-skill)
- [The tools](#the-tools): the 57 tools, each with its JSON
- [Examples and tests](#examples-and-tests)
- [Writing your own tool](#writing-your-own-tool)
- [Roadmap](#roadmap)
- [Development](#development)
- [License](#license)

## Quick start

```bash
pip install rockcompass                  # both engines; "rockcompass-core[typst]" for Typst alone
```

```python
import rockcompass as rc

figure = rc.draw("variation", {
    "labels": {"x": 1, "f'(x)": 1, "f(x)": 2.5},
    "x_values": ["-\\infty", "1", "2", "3", "+\\infty"],
    "lines": [
        {"type": "sign", "contents": ["+", "-", "-", "+"], "separators": ["", "z", "d", "z", ""]},
        {"type": "variation", "points": [
            {"type": "start", "y": "-\\infty"},
            {"type": "max", "y": "1"},
            {"type": "discontinuity", "y_left": "-\\infty", "y_right": "+\\infty"},
            {"type": "min", "y": "5"},
            {"type": "end", "y": "+\\infty"},
        ]},
    ],
    "style": {                   # optional: without it, the table is black and white
        "rising": {"color": "green!50!black", "width": 1.6},
        "falling": {"color": "red!80!black", "width": 1.6},
        "plus": {"color": "green!50!black", "bold": True},
        "minus": {"color": "red!80!black", "bold": True},
        "function_values": {"color": "blue!80!black"},
        "double_bars": {"width": 1.2}, "row_titles": {"size": 11}, "frame": {"width": 0.8},
    },
})

figure.save("variation.png")     # also .pdf, .svg, .jpg, .webp, .tex, .tikz
print(figure.facts["extrema"])
# [{'type': 'local maximum', 'x': '1', 'value': '1'}, {'type': 'local minimum', 'x': '3', 'value': '5'}]
```

<p align="center"><img src="docs/gallery/variation/complete.png" alt="Variation table with a vertical asymptote, rises in green and falls in red" width="520"></p>

The same figure from the command line:

```bash
rockcompass example variation complete > spec.json
rockcompass draw variation spec.json -o variation.png --facts
```

## From a sentence to a figure

RockCompass does not read sentences itself. The step from a sentence to the JSON
specification is made by you, or by an AI assistant connected through the
[MCP server](#mcp-server) or the [agent skill](#agent-skill): the assistant reads the
tool's guide, writes the specification, and RockCompass validates it, draws the figure
and returns the facts. The eight requests below are followed through every step. The `style` at the
end of each specification sets its colours, and can say anything about the look of an element: leave
it out and the same figure comes plain, almost all in black and white, as for a photocopied handout.

### 1. A beam for a mechanics exercise

**The request**

> Draw a 6 m simply supported beam, pinned at A and on a roller at B, with a 20 kN load
> 2 m from A and a uniform load of 10 kN/m along its whole length. Show the reactions,
> the shear force and the bending moment.

**The JSON specification** for the `beam` tool

<!-- tool: beam -->
```json
{
  "title": "Simply supported beam",
  "length": 6,
  "supports": [
    {"name": "A", "x": 0, "type": "pin"},
    {"name": "B", "x": 6, "type": "roller"}
  ],
  "point_loads": [{"name": "F", "x": 2, "value": 20}],
  "distributed_loads": [{"name": "q", "x_start": 0, "x_end": 6, "q_start": 10}],
  "show": {"reactions": "values"},
  "style": {
    "beam": {"fill": "gray!25"},
    "F": {"color": "red!80!black", "width": 1.6},
    "q": {"color": "blue!80!black", "fill": "blue!10"},
    "reactions": {"color": "green!50!black"},
    "shear": {"color": "orange!90!black", "fill": "orange!25"},
    "moment": {"color": "violet", "fill": "violet!15"},
    "dimensions": "gray"
  }
}
```

<details>
<summary><b>The LaTeX</b> it becomes (first lines of the TikZ)</summary>

```latex
\fill[black!8, fill=gray!25] (0,-0.09) rectangle (12,0.09);
\draw[rc thick, fill=gray!25] (0,-0.09) -- (12,-0.09) -- (12,0.09) -- (0,0.09) -- cycle;
\draw[rc medium] (0,-0.09) -- (-0.277,-0.51) -- (0.277,-0.51) -- cycle;
\node[anchor=east, font=\small, inner sep=1pt] at (-0.45,-0.3) {\textbf{A}};
\draw[rc medium] (11.849,-0.506) circle (0.08);
\draw[rc medium] (12.151,-0.506) circle (0.08);
\node[anchor=east, font=\small, inner sep=1pt] at (11.55,-0.3) {\textbf{B}};
\draw[line width=1pt, -{Stealth[length=2.6mm,width=1.6mm]}, draw=red!80!black, line width=1.6pt] (4,2.34) -- (4,0.1);
\node[anchor=south, font=\footnotesize, inner sep=1pt, text=red!80!black] at (4,2.39) {$F = 20$ kN};
\draw[rc thin, draw=blue!80!black] (0,0.09) -- (0,0.99) -- (12,0.99) -- (12,0.09);
% ... the rest of the load, the reactions, the dimension lines and the two diagrams
```

</details>

**The figure**

<p align="center"><img src="docs/assets/readme/beam.png" alt="Simply supported beam with a point load, a uniform load and its reactions" width="620"></p>

**The facts**, computed from the specification: the reactions are 43.33 kN at A and
36.67 kN at B for a total load of 80 kN, the shear force is zero at x = 2.33 m, where
the bending moment reaches its maximum of 67.22 kN·m, and the beam is statically
determinate. The shear force and bending moment diagrams are drawn under the beam; for
an exercise, `"blank"` in `show` leaves their axes empty for the student, and
`"unknown"` names the reactions without their values.

### 2. A function to study

**The request**

> Plot f(x) = (x² + 1)/(x − 1) from −4 to 6 with its asymptotes.

**The JSON specification** for the `plot` tool

<!-- tool: plot -->
```json
{
  "config": {"x_range": [-4, 6], "y_range": [-8, 12], "x_step": 1, "y_step": 2},
  "elements": [
    {"type": "function", "expression": "(x^2 + 1)/(x - 1)",
     "label": {"text": "\\mathcal{C}_f", "pos": 0.9, "anchor": "above left"}},
    {"type": "asymptote", "orientation": "vertical", "position": 1,
     "label": {"text": "x = 1", "pos": 0.04, "anchor": "right"}},
    {"type": "asymptote", "orientation": "oblique", "expression": "x + 1",
     "label": {"text": "y = x + 1", "pos": 0.97, "anchor": "below right"}}
  ],
  "style": {
    "C_f": {"color": "blue!80!black", "width": 1.8},
    "asymptotes": {"color": "red!80!black"},
    "grid": {"color": "gray!25"}
  }
}
```

<details>
<summary><b>The LaTeX</b> it becomes (end of the drawing)</summary>

```latex
% ... the axes, the grid and the two branches of the curve
\node[above left, blue, text=blue!80!black] at (7.608,4.301) {$\mathcal{C}_f$};
\draw[red, semithick, dashed, draw=red!80!black] (4.209,0) -- (4.209,5.918);
\node[right, red, text=red!80!black] at (4.209,0.237) {$x = 1$};
\begin{scope}
\clip (0,0) rectangle (8.418,5.918);
\draw[red, semithick, dashed, draw=red!80!black] (0,1.48) -- (8.418,4.439);
\end{scope}
\node[below right, red, text=red!80!black] at (6.861,3.891) {$y = x + 1$};
\node[anchor=west] at (8.418,2.292) {$x$};
\node[anchor=south] at (3.292,5.918) {$y$};
\end{tikzpicture}
```

</details>

The curve is cut at x = 1 on its own: RockCompass found the pole and drew the two
branches separately, so no vertical line joins them.

**The figure**

<p align="center"><img src="docs/assets/readme/plot.png" alt="Graph of (x^2+1)/(x-1) with its vertical and oblique asymptotes" width="520"></p>

**The facts**: the derivative, no zero, a local maximum at x = 1 − √2 (y ≈ −0.83), a
local minimum at x = 1 + √2 (y ≈ 4.83), a singularity at x = 1, the y-intercept −1 and
the asymptotes x = 1 and y = x + 1. Exact values come from SymPy, so they can be
checked against the student's answer.

### 3. A chemical equation

**The request**

> Write the esterification of ethanoic acid by ethanol, with sulfuric acid and heat,
> as an equilibrium with the structures drawn.

**The JSON specification** for the `chemistry` tool, with each molecule given by its
SMILES

<!-- tool: chemistry -->
```json
{
  "scene": {
    "type": "reaction",
    "stages": [
      [{"smiles": "CC(=O)O", "label": "ethanoic acid"}, {"smiles": "CCO", "label": "ethanol"}],
      [{"smiles": "CC(=O)OCC", "label": "ethyl ethanoate"}, {"formula": "H2O", "label": "water"}]
    ],
    "arrows": [{"kind": "<=>", "above": "H2SO4", "below": "heat"}]
  },
  "style": {
    "O": {"color": "red!80!black"},
    "ethanoic_acid": {"color": "blue!70!black"},
    "ethanol": {"color": "green!45!black"},
    "arrow_1": {"color": "gray!50!black", "width": 1.2},
    "conditions": {"color": "violet"},
    "name_ethyl_ethanoate": {"bold": true}
  }
}
```

<details>
<summary><b>The LaTeX</b> it becomes (the equilibrium arrow and the labels)</summary>

```latex
\draw[line width=0.6pt, -{Straight Barb[left, length=2.2mm]}, draw=gray!50!black, line width=1.2pt] ([xshift=0.3cm, yshift=0.07cm]s0x1.east) -- ([xshift=2.1cm, yshift=0.07cm]s0x1.east);
\draw[line width=0.6pt, -{Straight Barb[left, length=2.2mm]}, draw=gray!50!black, line width=1.2pt] ([xshift=2.1cm, yshift=-0.07cm]s0x1.east) -- ([xshift=0.3cm, yshift=-0.07cm]s0x1.east);
\node[above=5pt, inner sep=1pt, font=\small, text=violet] at ([xshift=1.2cm]s0x1.east) {\ce{H2SO4}};
\node[below=5pt, inner sep=1pt, font=\small, text=violet] at ([xshift=1.2cm]s0x1.east) {heat};
\node[anchor=north, font=\small, align=center] at (s0x0.south |- low.center) {\small ethanoic acid};
\node[anchor=north, font=\small, align=center] at (s0x1.south |- low.center) {\small ethanol};
\node[anchor=north, align=center, font=\small\bfseries] at (s1x0.south |- low.center) {\small ethyl ethanoate};
\node[anchor=north, font=\small, align=center] at (s1x1.south |- low.center) {\small water};
```

</details>

**The figure**

<p align="center"><img src="docs/assets/readme/chemistry.png" alt="Esterification of ethanoic acid by ethanol" width="620"></p>

**The facts**: the formula, molar mass and functional group of every species (C2H4O2,
60.05 g/mol, carboxylic acid; C2H6O, 46.07 g/mol, alcohol; C4H8O2, 88.11 g/mol, ester),
and the balance of the equation: 4 C, 10 H and 3 O on each side, so it is balanced.

### 4. Naming rocks on a QAPF diagram

**The request**

> Plot these eight granitoid samples on the QAPF diagram for plutonic rocks and name
> each one.

**The JSON specification** for the `ternary` tool, with the modal proportions of each
sample

<!-- tool: ternary -->
```json
{
  "title": "Modal compositions of a granitoid suite",
  "template": "qapf_plutonic",
  "points": [
    {"label": "G1", "Q": 34, "A": 38, "P": 28},
    {"label": "G2", "Q": 28, "A": 22, "P": 50},
    {"label": "G3", "Q": 24, "A": 9, "P": 67, "position": "above left"},
    {"label": "T1", "Q": 26, "A": 2, "P": 72},
    {"label": "M1", "Q": 12, "A": 40, "P": 48},
    {"label": "D1", "Q": 3, "A": 6, "P": 91, "position": "above left"},
    {"label": "S1", "Q": 2, "A": 78, "P": 20},
    {"label": "N1", "A": 55, "P": 10, "F": 35}
  ],
  "color": "red",
  "style": {
    "monzogranite": {"fill": "red!25"},
    "granodiorite": {"fill": "orange!45"},
    "tonalite": {"fill": "yellow!50"},
    "points": {"color": "blue!80!black", "size": 1.4},
    "frame": {"width": 1.6}
  }
}
```

The LaTeX is a TikZ drawing of the two triangles with each field filled, its boundaries
taken from the IUGS classification (Le Maitre, 2002).

**The figure**

<p align="center"><img src="docs/assets/readme/ternary.png" alt="QAPF diagram with eight samples named" width="560"></p>

**The facts** name every sample from the field it falls in: G1 is a monzogranite, G2
and G3 are granodiorites, T1 is a tonalite, M1 a quartz monzonite, D1 falls in the
diorite, gabbro and anorthosite field, S1 is a syenite, and N1, which holds
feldspathoids, falls in the lower triangle as a foid monzosyenite. Each point also comes with
its normalised composition and its P / (A + P) ratio.

### 5. A frame that crosses a magnetic field

**The request**

> A rectangular frame, 4 cm wide and 5 cm high, of resistance 0.05 Ω, crosses at 0.2 m/s a
> region 12 cm wide where a field of 0.4 T points into the page. Show the current as it goes
> in and out, and draw the flux, the emf and the current against time.

**The JSON specification** for the `induction` tool

<!-- tool: induction -->
```json
{
  "scene": {
    "type": "moving_loop",
    "field": 0.4,
    "loop_width": 4,
    "loop_height": 5,
    "region": 12,
    "speed": 0.2,
    "resistance": 0.05,
    "direction": "in"
  },
  "results": true,
  "style": {
    "loops": {"color": "orange!80!black", "width": 2},
    "i": {"color": "red!80!black"},
    "F": {"color": "blue", "width": 1.6},
    "v": {"color": "green!50!black"},
    "curve_phi": {"color": "teal", "width": 1.4},
    "curve_e": {"color": "violet", "width": 1.4},
    "curve_i": {"color": "red!80!black", "width": 1.4}
  }
}
```

<details>
<summary><b>The LaTeX</b> it becomes (first lines of the TikZ)</summary>

```latex
\fill[teal!7] (0,-0.45) rectangle (6.321,3.084);
\draw[teal!75!black, thin, dashed] (0,-0.45) -- (0,3.084);
\draw[teal!75!black, thin, dashed] (6.321,-0.45) -- (6.321,3.084);
\draw[line width=1.3pt, black, draw=orange!80!black, line width=2pt] (-1.054,0) rectangle (1.054,2.634);
% ... the frame inside and leaving, the current, the forces and the three graphs
```

</details>

**The figure**

<p align="center"><img src="docs/assets/readme/induction.png" alt="Frame entering, inside and leaving a magnetic field, with its flux, emf and current" width="620"></p>

**The facts**: the flux reaches 0.8 mWb, the emf is 4 mV and the current 80 mA while the
frame goes in (counterclockwise, for 0.2 s) and while it goes out (clockwise, from 0.6 s to
0.8 s), nothing flows while it is wholly inside, and the force that holds it back is 1.6 mN.
With `"statement": true` the same specification draws the exercise: the frame, its data and
empty axes.

### 6. A circuit with two batteries

**The request**

> A 12 V battery of internal resistance 1 Ω in series with 100 Ω, a 6 V battery in series with
> 220 Ω, both across a 150 Ω resistor. Draw the circuit and find the three currents.

**The JSON specification** for the `circuit` tool

<!-- tool: circuit -->
```json
{
  "config": {"results": true},
  "nodes": [
    {"id": "A", "coords": [0, 3.2]}, {"id": "B", "coords": [4.4, 3.2]},
    {"id": "C", "coords": [9.2, 3.2]}, {"id": "D", "coords": [9.2, 0]},
    {"id": "E", "coords": [4.4, 0]}, {"id": "F", "coords": [0, 0]}
  ],
  "branches": [
    {"from_node": "F", "to_node": "A", "component": "battery", "label": "E_1",
     "quantity": 12, "internal_resistance": 1},
    {"from_node": "A", "to_node": "B", "component": "resistor", "label": "R_1",
     "quantity": 100, "current": {"label": "I_1"}},
    {"from_node": "B", "to_node": "C", "component": "resistor", "label": "R_2",
     "quantity": 220, "current": {"label": "I_2", "direction": "backward"}},
    {"from_node": "D", "to_node": "C", "component": "battery", "label": "E_2", "quantity": 6},
    {"from_node": "B", "to_node": "E", "component": "resistor", "label": "R_3",
     "quantity": 150, "current": {"label": "I_3"}, "voltage": {"label": "U_3"}},
    {"from_node": "F", "to_node": "E"}, {"from_node": "E", "to_node": "D"}
  ],
  "junction_dots": ["B", "E"],
  "node_labels": [
    {"node_id": "B", "label": "A", "position": "above"},
    {"node_id": "E", "label": "B", "position": "below"}
  ],
  "style": {
    "E_1": {"color": "blue!80!black"},
    "E_2": {"color": "blue!80!black"},
    "R_1": {"fill": "orange!35"},
    "R_2": {"fill": "orange!35"},
    "R_3": {"fill": "green!25"},
    "currents": {"color": "red!80!black"},
    "U_3": {"color": "violet"}
  }
}
```

<details>
<summary><b>The LaTeX</b> it becomes (first lines of the TikZ)</summary>

```latex
\draw (0,0) -- (0,1.39) (0,1.81) -- (0,3.2);
\draw[line width=0.4pt, draw=blue!80!black] (0,1.531) -- (0,1.39) (0,1.669) -- (0,1.81);
\draw[line width=0.8pt, draw=blue!80!black] (-0.42,1.669) -- (0.42,1.669);
\draw[line width=2.4pt, draw=blue!80!black] (-0.21,1.531) -- (0.21,1.531);
\node[anchor=mid east, inner sep=1.6146pt, outer sep=0pt, text height=8.4pt, text depth=3.6pt, text=blue!80!black] at (-0.462,1.6) {$E_1 = 12\,\mathrm{V},\;r_1 = 1\,\Omega$};
\draw (0,3.2) -- (1.64,3.2) (2.76,3.2) -- (4.4,3.2);
\draw[line width=0.8pt, fill=orange!35] (1.64,3.41) -- (2.76,3.41) -- (2.76,2.99) -- (1.64,2.99) -- cycle;
% ... the second mesh, the arrows and the line of results
```

</details>

**The figure**

<p align="center"><img src="docs/assets/readme/circuit.png" alt="Circuit with two batteries and three resistors, with its three currents computed" width="620"></p>

**The facts**: I₁ = 50.3 mA leaves the 12 V battery and I₃ = 46.1 mA goes down through the
150 Ω resistor. I₂ comes out negative, -4.18 mA: the current goes into the 6 V battery, which
is being charged. The voltage between A and B is 6.92 V, and the facts give the voltage, the
current and the power of every branch.

### 7. A titration to exploit

**The request**

> Draw the pH curve of 10 mL of ethanoic acid at 0.1 mol/L titrated with soda at 0.1 mol/L,
> with the method of parallel tangents and the point where pH = pKa.

**The JSON specification** for the `titration` tool

<!-- tool: titration -->
```json
{
  "results": true,
  "scene": {
    "type": "acid_base",
    "analyte": {"species": "CH3COOH", "concentration": 0.1, "volume": 10},
    "titrant": {"species": "NaOH", "concentration": 0.1},
    "show": {"tangents": true, "half_equivalence": true}
  },
  "style": {
    "curve": {"color": "blue!70!black", "width": 1.8},
    "tangents": {"color": "orange!90!black", "line": "dashed"},
    "equivalence_point": {"color": "red!80!black", "size": 1.3},
    "V_E": {"color": "red!80!black"},
    "grid": {"color": "gray!30"}
  }
}
```

<details>
<summary><b>The LaTeX</b> it becomes (the axes, then the tangents)</summary>

```latex
\node[anchor=west, font=\small, inner sep=1pt] at (11.06,0) {$V_B$ ($\mathrm{mL}$)};
\node[anchor=west, font=\small, inner sep=1pt] at (0.12,7.954) {$\mathrm{pH}$};
\draw[blue!70!black, semithick, draw=orange!90!black, dashed] (2.41,2.061) -- (7.094,4.169);
\draw[blue!70!black, semithick, draw=orange!90!black, dashed] (3.515,5.36) -- (8.199,7.468);
\draw[blue!70!black, semithick, dashed, draw=orange!90!black, dashed] (3.008,3.731) -- (7.692,5.839);
% ... the curve, the grid, the equivalence and the data
```

</details>

**The figure**

<p align="center"><img src="docs/assets/readme/titration.png" alt="pH curve of ethanoic acid with its parallel tangents, the equivalence and the half-equivalence" width="560"></p>

**The facts**: the initial pH is 2.88, the equivalence is at 10 mL and pH 8.73, and the pH is
4.76, the pKa, at 5 mL. The tangents cross the curve at 10.0 mL and pH 8.69: the construction and
the computation agree. `"statement": true` keeps the data and the curve, and leaves the rest to
the student.

### 8. A lamp switched from two places

**The request**

> Draw the wiring of a lamp controlled by two two-way switches, British colours, with the
> switches in the position where the lamp is on.

**The JSON specification** for the `wiring_diagram` tool

<!-- tool: wiring_diagram -->
```json
{
  "circuit": "two_way",
  "state": [1, 1],
  "standard": "BS",
  "style": {
    "live": "brown",
    "neutral": "blue!75!black",
    "earth": {"color": "green!60!black", "second_color": "yellow"},
    "travellers": "orange!90!black",
    "switched_live": "violet",
    "lit_lamp": {"fill": "yellow!70"},
    "energised": {"width": 2},
    "ratings": "red!80!black"
  }
}
```

<details>
<summary><b>The LaTeX</b> it becomes (one switch and the lamp)</summary>

```latex
\draw[black!55, line width=0.6pt, dashed] (3.805,-3.790) rectangle (6.050,-2.670);
\draw[black, line width=1.6pt] (4.928,-3.52) -- (5.646,-3.12);
\node[anchor=north, font=\small, inner sep=1pt] at (4.928,-3.87) {\textbf{S1}};
\draw[black, line width=0.9pt, fill=yellow!55, fill=yellow!70] (11.205,-3.290) circle (0.240);
% ... the second switch, the conductors and their names
```

</details>

**The figure**

<p align="center"><img src="docs/assets/readme/wiring_diagram.png" alt="Two-way switching with its travellers, the live path thicker and the lamp on" width="620"></p>

**The facts**: three conductors reach each switch, the breaker is 6 A with 1.5 mm² conductors, and
the truth table says that the lamp is on when both switches are in the same position. It is a
teaching diagram, not a document of conformity.

## Installation

RockCompass needs Python 3.9 or newer. Its Python dependencies are `pydantic`,
`pypdfium2`, `pypdf`, `fonttools`, `numpy`, `pillow` and `sympy` (used by `plot` to study
functions).

### Which command to use

| You want | Command | What you get |
| --- | --- | --- |
| Both engines, in one command (recommended) | `pip install rockcompass` | The library, a LaTeX engine ([Tectonic](https://tectonic-typesetting.github.io/)) with every LaTeX package RockCompass uses, already downloaded, and the Typst engine. LaTeX is the default engine; Typst is one option away (see [Choosing the engine](#choosing-the-engine)). The first figure needs no other program and no network. |
| Typst only, no LaTeX at all | `pip install "rockcompass-core[typst]"` | The library and the Typst engine, with its fonts and packages inside. Typst is then the default engine. Only a molecule given as chemfig code cannot be drawn. |
| LaTeX only, with your TeX Live, MacTeX, TinyTeX or MiKTeX | `pip install rockcompass-core` | The library only. It uses your `pdflatex` or `lualatex`; `rockcompass setup --install` adds the LaTeX packages your distribution lacks. |
| LaTeX only, with no TeX distribution | `pip install rockcompass-core`, then `rockcompass setup --install` | The library, then Tectonic downloaded from its official release (checked against its SHA-256) and the LaTeX packages (about 50 MB) fetched once. |
| Only the TikZ source, validation and facts | `pip install rockcompass-core` | Everything except compiling: no engine is needed for these. |
| An AI assistant through MCP | add `mcp` to the extras: `pip install "rockcompass[mcp]"`, `"rockcompass-core[mcp,typst]"`... | The same, plus the MCP server. Python 3.10 or newer. See [Use it from an AI assistant](#use-it-from-an-ai-assistant). |
| The development version | `pip install "rockcompass-core[typst] @ git+https://github.com/PerfectWin7777/rockcompass.git@dev"` | The library from the `dev` branch with Typst; add LaTeX with `rockcompass setup --install`. |
| To work on RockCompass | `git clone` then `pip install -e ".[test,mcp,typst]"` | An editable install with the test dependencies. See [Development](#development). |

The import name is always `rockcompass`, and every package installs the same
`rockcompass` command. Never install `rockcompass-tex` by hand: `pip install rockcompass`
pulls in the right one for your system. What each install downloads is measured in
[LaTeX or Typst](#latex-or-typst). Upgrading keeps what you have: `pip install -U rockcompass`
or `pip install -U rockcompass-core` goes on drawing with the LaTeX or Typst you already use.

An engine can be added later to any install:

```bash
pip install "rockcompass-core[typst]"   # add Typst
pip install rockcompass                 # add both: Tectonic with its packages, and Typst
rockcompass setup --install             # or add LaTeX by downloading Tectonic
```

### What `pip install rockcompass` brings

`rockcompass` itself holds no code. It installs:

- `rockcompass-core`, the library and the `rockcompass` command;
- `rockcompass-tex`, one package for each system, with the Tectonic program (MIT
  licence) and the LaTeX files RockCompass uses, taken from the TeX Live bundle that
  Tectonic reads;
- `typst` (Apache-2.0), the Typst compiler as a Python package: nothing else to install;
- on Windows and macOS, `pyclipper` (MIT), which cuts pattern fills to curved clips under
  Typst. On Linux it comes with `pip install "rockcompass[typst]"`: it has no package for
  every Linux, and pip would have to build it there. Without it, those patterns (in
  geological cross-sections) are drawn as nested tilings, which Chrome's PDF viewer and
  the PNG export place wrongly; `rockcompass doctor` says so.

`rockcompass-tex` and `typst` exist for Windows (x64), macOS (Intel and Apple silicon) and
Linux (x86-64 and ARM64). On any other system `pip install rockcompass` installs the
library alone, and `rockcompass setup --install` adds LaTeX.

All 258 examples of version 0.2.0 compile with these files and the network cut, on the
five systems, and every release is installed and tested that way before it is
published. If a figure ever needs a LaTeX file that
is not in the package, Tectonic downloads it once and keeps it.

### Checking the installation: `rockcompass doctor`

```bash
rockcompass doctor
```

`doctor` shows the LaTeX engines found (`pdflatex`, `lualatex`, the Tectonic of
`rockcompass-tex`, a Tectonic installed by `setup` or on the PATH) and which one
RockCompass uses, the LaTeX packages missing from a TeX distribution, the output
formats available, the Typst engine, the engine used by default and whether the MCP
server is installed. It exits with status 1 when neither engine can render a figure.

### Adding or completing LaTeX: `rockcompass setup`

```bash
rockcompass setup                    # say what is missing and what --install would do
rockcompass setup --install          # do it
rockcompass setup --install --with tectonic   # install Tectonic even next to a TeX distribution
rockcompass setup --install --with tex        # complete the TeX distribution instead
```

What `--install` does depends on what is already there:

| Found | `rockcompass setup --install` |
| --- | --- |
| nothing (for example after `pip install rockcompass-core`) | downloads Tectonic from its official release, checks it against its known SHA-256, puts it in the RockCompass data folder, then downloads the LaTeX packages RockCompass uses (about 50 MB) |
| TeX Live, MacTeX or TinyTeX with packages missing | installs the missing packages with `tlmgr`, finding each one from the missing file |
| MiKTeX with packages missing | lets MiKTeX install the missing packages |
| a TeX Live installed by the system (`apt`, `dnf`, `pacman`) | prints the command that installs the missing packages, or installs Tectonic if you prefer |
| everything needed | nothing |

To install a TeX distribution yourself instead:

| System | Command |
| --- | --- |
| Debian, Ubuntu | `sudo apt install texlive-latex-extra texlive-pictures texlive-science texlive-plain-generic lmodern` |
| Fedora | `sudo dnf install texlive-scheme-medium texlive-tkz-tab texlive-circuitikz texlive-chemfig` |
| macOS | install [MacTeX](https://www.tug.org/mactex/) |
| Windows | install [MiKTeX](https://miktex.org/) (missing packages are installed on first use) or TeX Live |

### SVG export

Typst writes the SVG of a Typst figure itself. For a LaTeX figure, the SVG is made from
the compiled PDF by a converter built into RockCompass, in pure Python (pypdf reads the
PDF, fontTools reads the embedded fonts). It needs no external program, so
`pip install rockcompass` gives SVG on every system. Letters become outlines,
so the SVG looks the same everywhere without the fonts; hatching is written as real
lines clipped by the hatched shape, so it stays editable in Illustrator or Inkscape;
gradients, clipping and transparency are kept.

On the 258 examples of version 0.2.0, the SVG and the PDF drawn side by side differ by less than 1 %
of the inked pixels for every example, with pdfLaTeX, LuaLaTeX, dvipdfmx and Tectonic.
`scripts/svg_bench.py` runs this check, and the `svg` job of the CI runs it with pdfLaTeX
and with Tectonic.

If the built-in converter ever fails on a PDF, RockCompass warns and falls back to
`dvisvgm` (TeX Live, MiKTeX) or `pdftocairo` (Poppler) when one is installed;
`rockcompass doctor` shows which ones it found. Either can also be picked directly:

```python
figure = rc.draw("sign", rc.examples("sign")["hatched_domain"])
svg_text = figure.svg(converter="dvisvgm")   # "auto" (default), "builtin", "pdftocairo", "external"
figure.save("sign.svg", svg_converter="builtin")
```

```bash
rockcompass draw sign spec.json -o sign.svg --svg-converter dvisvgm
```

### Choosing the engine

The engine of a figure is chosen in this order:

1. the `engine=` argument in Python, or `--engine` on the command line;
2. the `ROCKCOMPASS_ENGINE` environment variable (it also sets the engine of the MCP server);
3. LaTeX when a LaTeX engine is found, else Typst when it is installed.

Both take `typst`, `latex` (the LaTeX engine found as below), or a LaTeX engine by name:
`pdflatex`, `lualatex`, `tectonic` or the path of a program.

```python
import rockcompass as rc

figure = rc.draw("plot", rc.examples("plot")["tangent_and_area"], engine="typst")
figure.save("plot.pdf")
source = figure.typ()                   # the Typst source of the figure
```

```bash
rockcompass draw plot spec.json -o plot.svg --engine typst
export ROCKCOMPASS_ENGINE=typst         # Typst for every figure (Windows: set ROCKCOMPASS_ENGINE=typst)
export ROCKCOMPASS_ENGINE=latex         # back to LaTeX
export ROCKCOMPASS_LATEX=lualatex       # which LaTeX engine
```

`rockcompass doctor` shows both engines and the one used by default.

**The LaTeX engine** is the `engine=` argument, then the `ROCKCOMPASS_LATEX` environment
variable, then `pdflatex` or `lualatex` from a TeX distribution, then Tectonic: the one
installed by `pip install rockcompass`, the one installed by `rockcompass setup --install`,
then one on the PATH. A TeX distribution that lacks some of the packages RockCompass needs
is passed over when RockCompass has its own Tectonic. pdfLaTeX, LuaLaTeX and Tectonic draw
every example the same way: `scripts/engine_bench.py` compiles each example
with two engines and compares the pages, and the CI runs it for Tectonic and LuaLaTeX
against pdfLaTeX. Non-ASCII characters (the multiplication sign of a steel angle, the
degree sign of a roof slope) are written as LaTeX commands, so every engine prints them.

**The Typst engine** comes with `pip install rockcompass` and with
`pip install "rockcompass-core[typst]"`: the `typst` Python package (Apache-2.0), which
holds the compiler, and `pyclipper` (MIT). The drawing layer `rc.typ` (MIT, RockCompass's
own), the Typst packages it uses (MIT or Apache-2.0), the Latin Modern fonts (GUST Font
License) and Amiri (SIL Open Font License) ship inside RockCompass: nothing is downloaded
when a figure is drawn and the fonts of the machine are not used, so a figure looks the same
everywhere. With Typst, SVG comes straight from Typst.

### Folders and uninstalling

| Folder | What it holds | Changed by |
| --- | --- | --- |
| `%LOCALAPPDATA%\rockcompass` (Windows), `~/Library/Application Support/rockcompass` (macOS), `~/.local/share/rockcompass` (Linux) | what `rockcompass setup --install` installed | `ROCKCOMPASS_HOME` |
| the same folder on Windows, `~/Library/Caches/rockcompass` (macOS), `~/.cache/rockcompass` (Linux) | a copy of the LaTeX files of `rockcompass-tex`, made only when Python was installed for all users and its folder cannot be written | `ROCKCOMPASS_TEX_CACHE` |
| `~/rockcompass-figures` | the figures saved by the MCP server | `ROCKCOMPASS_OUTPUT_DIR` |

To remove RockCompass:

```bash
pip uninstall rockcompass rockcompass-core rockcompass-tex typst pyclipper
```

then delete the folders above if they exist.

## Python API

| Function | What it does |
| --- | --- |
| `rc.draw(tool, spec, engine=None, layout=None, print_width=None, font_size=None, profile=None)` | Validate `spec` and return a `Figure`. Nothing is compiled yet, unless a `print_width` asks for one (see [Print layout](#print-layout-width-and-font-size)). |
| `rc.Layout(print_width=..., font_size=...)`, `rc.Layout.load(path)` | A print layout, or one read from a JSON profile. |
| `rc.validate(tool, spec)` | Validate `spec` and return the Pydantic model, or raise `SpecError`. |
| `rc.guide(tool)` | The tool's guide in Markdown: fields, rules, facts and examples. |
| `rc.schema(tool)` | The JSON Schema of the tool's specification. |
| `rc.examples(tool)` | The example specifications shipped with the tool, as `{name: dict}`. |
| `rc.describe_tools()` | Name, aliases, domain and summary of every tool. |
| `rc.list_tools()` | Names of the registered tools. |
| `rc.get_tool(name)` | The tool object for a name or an alias. |
| `rc.register` | Class decorator that adds a tool to the registry. |
| `rc.__version__` | The installed version. |

`spec` may be a `dict`, a JSON string or an already validated model.

### The `Figure` object

| Member | What it is |
| --- | --- |
| `figure.tool` | Name of the tool that drew it. |
| `figure.spec` | The validated specification (a Pydantic model). |
| `figure.tikz` | The LaTeX body of the figure, ready to paste into your document (whichever engine draws it). |
| `figure.uses_typst` | `True` when Typst draws the figure. |
| `figure.facts` | Values computed from the specification (see each tool below). |
| `figure.latex()` | A complete standalone LaTeX document. |
| `figure.typ()` | The Typst source of the figure (when Typst drew it). |
| `figure.pdf()` | PDF bytes, cropped to the drawing. Compiled once, then cached. |
| `figure.png(dpi=300, padding=0, transparent=False)` | PNG bytes. The longest side is capped at 4000 pixels. |
| `figure.svg(converter="auto")` | SVG text: Typst's own SVG for a Typst figure; for a LaTeX figure, the built-in converter, or `"dvisvgm"`, `"pdftocairo"` or `"external"` (either). |
| `figure.with_layout(layout=None, print_width=None, font_size=None)` | The same figure drawn again for print (see [Print layout](#print-layout-width-and-font-size)). |
| `figure.save(path, dpi=300, layout=None, print_width=None, font_size=None, **png_options)` | Write a file; a layout given here draws the figure again for print first. The extension picks the format: `.png`, `.pdf`, `.svg`, `.jpg`, `.webp`, `.tex` (full document), `.tikz` (body only) or `.typ` (Typst source, when Typst drew it); any other extension raises `OutputFormatError`. Returns the path. |

In Jupyter a `Figure` displays itself as an image.

### Print layout: width and font size

A figure is drawn at its natural size: real centimetres, 10 pt text. To drop it
into a book column at 100 %, give the space it goes into:

```python
import rockcompass as rc

spec = rc.examples("sign")["rational_function"]
fig = rc.draw("sign", spec, print_width="80mm", font_size=9)
fig.save("sign-column.pdf")
print(fig.facts["layout"])   # {'print_width_mm': 80.0, 'width_mm': 80.04, 'scale': 0.81, ...}
```

| Setting | Meaning |
| --- | --- |
| `print_width` | Width of the exported file, its 1 mm margin included: `"80mm"`, `"8cm"`, `"3.15in"`, `"226pt"` (TeX points), `"226bp"` (PostScript points) or a number of mm. |
| `font_size` | Size of the figure's normal text in pt (5 to 20), to match the document's body or caption type. `\small`, `\footnotesize`... keep their ratio to it. |
| `fit` | `"shrink"` (default) only reduces a figure wider than `print_width`; `"exact"` also enlarges a narrower one. |
| `allow_overlap` | Reach `print_width` even when labels start to overlap (default: no). |

Only the geometry follows the width: text, line widths, arrow tips and markers
keep their physical size, so a figure reduced for a two-column page stays as
legible as the full-width one. RockCompass finds the width by measuring the PDF
(a few compilations, with LaTeX or Typst), the way each tool allows:

- most tools scale their coordinates;
- `plot`, `chart`, `grain_size`, `climate_chart`, `age_pyramid`, `optics`, `timeline`, `timing_diagram`,
  `cross_section`, `stereonet`, `rose_diagram`, `ac_circuit`, `transient`,
  `oscilloscope`, `dipole_characteristic`, `electric_field`, `charged_particle`, `magnetic_field`,
  `laplace_force`, `induction`, `titration`, `acid_base_diagram`,
  `reaction_kinetics`, `energy_profile`, `electrochemical_cell`, `lab_apparatus`, `stereochemistry`,
  `wiring_diagram`, `distribution_board` and `electrical_plan` are laid out again at the
  new width, so axes and ticks are placed for it;
- technical drawings (`building_plan`, `foundation_section`, `mechanical_drawing`,
  `reinforced_concrete`, `sheet_metal`, `steel_frame`, `steel_profile`) take the largest standard
  scale (1:1, 1:2, 1:5...) that fits, so the "Scale 1/x" they print stays true;
- `table`, `truth_table` and `karnaugh_map` are as wide as their text: only `font_size` applies.

RockCompass never makes a figure illegible to meet a width. When labels that were
apart would start to overlap, or symbols (resistors, gates, bonds) would get too small,
it stops at the narrowest readable width, warns (`RockCompassWarning`) and reports it in
`fig.facts["layout"]["min_width_mm"]`. A smaller `font_size` usually gets it narrower.

The layout can come from three places; for each setting the first one given wins:

1. the call (`print_width=`, `font_size=`, `layout=`; `--print-width`, `--font-size` on the
   command line; the `draw_figure` arguments of the MCP server);
2. the specification, under the reserved key `"layout"`, the same for every tool:
   `{"layout": {"print_width": "80mm", "font_size": 9}, ...}`;
3. a profile: `profile=rc.Layout.load("book.json")`, or `--layout book.json`, so that every
   figure of a book shares one setting.

With no layout the output is exactly the same as before. The `.tex` file of a fitted figure
holds the font sizes and the scale in its preamble; a `.tikz` file (the picture only) lists the
lines to add to your own preamble.

### Errors

All errors derive from `rockcompass.RockCompassError`.

| Exception | Raised when |
| --- | --- |
| `ToolNotFoundError` (also a `KeyError`) | The tool name or alias is unknown. The message lists the available tools. |
| `SpecError` (also a `ValueError`) | The specification is invalid. The message lists every problem with its location. |
| `LatexNotFoundError` (also a `FileNotFoundError`) | No LaTeX engine was found for a figure drawn with LaTeX. The message says how to install one, or how to use Typst when it is installed. |
| `TypstNotFoundError` (also an `ImportError`) | Typst was asked for but is not installed (`pip install "rockcompass-core[typst]"`). |
| `OutputFormatError` (also a `ValueError`) | `save` was given an extension it cannot write. |
| `CompileError` (also a `RuntimeError`) | LaTeX failed. `error.log` holds the relevant lines of the log and `error.source` the document. Its subclass `TypstCompileError` is raised when Typst fails. |

```python
try:
    rc.draw("sign", {"x_values": ["0", "1", "2"], "lines": [{"label": "x", "contents": ["+"], "separators": ["", ""]}]})
except rc.SpecError as error:
    print(error)
# Invalid specification for the 'sign' tool (1 problem(s)):
# - (root): row 0 ('x') has 2 separators; it needs one under each of the 3 x values; row 0 ('x') has 1 signs; it needs one per interval, so 2
```

### Safety limits

LaTeX runs in a temporary folder with `-no-shell-escape`, `-halt-on-error` and a
60 second timeout, and at most a few compilations run at the same time. Typst runs inside
Python: it has no shell and reads only the figure's folder and the fonts and packages that
ship with RockCompass. A page larger
than 1134 pt (40 cm) is refused before rasterisation, and PNG output is capped at
4000 pixels on its longest side.

### Any text is safe

No text given to a tool can break the compilation. Plain text is escaped, so `%`, `&`,
`#`, `_`, braces, a lone `$` or backslash and Unicode symbols like `≥` or `α` print as
they are. Text meant as math (`x^2`, `\\frac{1}{2}`) is kept as math when it is balanced
and safe, and printed as plain text otherwise. Colours, TikZ options and anchors are
read against a list of what they may be, and everything else is a specification error,
never raw LaTeX. Identifiers such as point or node names may hold any character: the
LaTeX names are made internally. [`scripts/text_fuzz.py`](scripts/text_fuzz.py) puts
hostile text (LaTeX specials, unclosed braces, stray commands, accents, emoji,
ideograms, very long strings) in every text field of every example of every tool and
compiles the result; the CI runs it with pdfLaTeX, LuaLaTeX and Tectonic.

### Arabic labels

Labels may be written in Arabic, alone or next to English and math:
`"title": "مساحة بين منحنيين"`, `"label": "الدالة y = \\sqrt{x}"`. Nothing else to set:

- a label that starts with an Arabic word is laid out right to left, with its math in place;
- the figure is drawn by an engine that writes Arabic: Typst when it is installed and the tool
  has a Typst version, else LuaLaTeX, with a `RockCompassWarning` saying which. pdfLaTeX and
  Tectonic cannot write Arabic: asking for them gives a clear error;
- the letters come from [Amiri](https://www.amirifont.org) (SIL Open Font License), shipped
  with RockCompass, slightly enlarged to match Latin Modern; `font_size` applies to them too.

Digits stay 0 to 9 and the axes keep their direction: a figure entirely in the Arabic
convention (axes to the left, Eastern Arabic digits) is not drawn yet.

### Field names

Each field has one name, the one in the schema and in the output (`x_values`,
`is_conclusion`). The same name in another usual spelling is accepted: `xValues`,
`x-values`, `X Values`, the plural or singular (`label` for `labels`), British
spellings (`colour`, `centre`, `grey`) and a few plain synonyms (`text` and `label`,
`position` and `pos`, `coordinates` and `coords`, `caption` and `title`). A name is only
renamed when it fits exactly one field that was not given, so nothing is merged or
guessed; anything else is reported as unknown, with the closest correct name.

Colours are the xcolor base names and their mixes (`red`, `blue!30`, `red!50!black`).
Case, spaces and common names are forgiven (`Dark Gray`, `grey`, `navy`), and a hex code
(`#1f77b4`) is drawn exactly, with both engines.

## Command line

```text
rockcompass list [-l] [--json]
rockcompass draw TOOL SPEC [-o/--output OUTPUT] [--dpi DPI] [--engine ENGINE] [--transparent] [--facts]
                 [--print-width LENGTH] [--font-size SIZE] [--fit {shrink,exact}] [--allow-overlap] [--layout FILE]
rockcompass validate TOOL SPEC
rockcompass tikz TOOL SPEC [--full]
rockcompass guide TOOL
rockcompass schema TOOL
rockcompass example TOOL [NAME]
rockcompass doctor
rockcompass setup [--install] [--with {tectonic,tex}]
rockcompass mcp
rockcompass skill [FOLDER]
rockcompass --version
```

| Command | What it does |
| --- | --- |
| `list` | List the tools with their domains and summaries; `-l` adds their other names, `--json` gives machine-readable output. |
| `draw` | Render a specification. `-o`/`--output` picks the file and its format (`.png`, `.pdf`, `.svg`, `.jpg`, `.webp`, `.tex`, `.tikz`; default `TOOL.png`); `--dpi` sets the PNG resolution (default 300); `--transparent` removes the white background; `--engine` picks `typst`, `latex`, `pdflatex`, `lualatex` or `tectonic` (see [Choosing the engine](#choosing-the-engine)); `--facts` also prints the computed facts as JSON on standard output (the `Saved` line then goes to standard error); `--print-width`, `--font-size`, `--fit`, `--allow-overlap` and `--layout` lay the figure out for print (see [Print layout](#print-layout-width-and-font-size)). |
| `validate` | Check a specification without rendering it. Exits with status 1 and lists the problems if it is invalid. |
| `tikz` | Print the LaTeX body of the figure; `--full` prints a complete standalone document. |
| `guide` | Print the guide of a tool. |
| `schema` | Print the JSON Schema of a tool's specification. |
| `example` | Without `NAME`, list the tool's examples; with it, print that example as JSON. |
| `doctor` | Show the LaTeX found, the missing LaTeX packages, the Typst engine, the engine used by default, the output formats and whether the MCP server is installed. Exits with status 1 when neither engine can render a figure. |
| `setup` | Say what LaTeX is missing; with `--install`, install it (see [Adding or completing LaTeX](#adding-or-completing-latex-rockcompass-setup)). |
| `mcp` | Run the MCP server on standard input and output (see [Use it from an AI assistant](#use-it-from-an-ai-assistant)). |
| `skill` | Write the agent skill to `FOLDER` (default `./rockcompass-skill`). |

`SPEC` is a JSON file, `-` to read standard input, or the JSON text itself:

```bash
rockcompass example sign rational_function | rockcompass draw sign - -o sign.svg
rockcompass draw truth_table '{"variables": ["A", "B"], "outputs": {"S": "A.B"}}' -o and.png
```

A misspelt tool or field name is reported with the closest correct one
(`Unknown tool 'grain_sise'. Did you mean 'grain_size'?`), and a tool name
written without its underscores (`grainsize`) is accepted.

`python -m rockcompass` works the same way. Any RockCompass error is printed as
`error: ...` and the command exits with status 1.

## Use it from an AI assistant

RockCompass calls no language model and needs no API key. An assistant you
already use writes the JSON specification; RockCompass validates it, renders
it and returns the facts. There are two ways to connect them.

### MCP server

Any client that speaks the [Model Context Protocol](https://modelcontextprotocol.io)
(desktop chat apps, IDEs, coding agents) can call RockCompass directly.

```bash
pip install "rockcompass[mcp]"     # Python 3.10+; "rockcompass-core[mcp,typst]" for Typst only
rockcompass doctor                 # rendering needs LaTeX or Typst on the same machine
```

Add the server to your client. Most clients take this JSON in their MCP settings:

```json
{
  "mcpServers": {
    "rockcompass": {
      "command": "rockcompass",
      "args": ["mcp"]
    }
  }
}
```

To draw with Typst when LaTeX is installed too, add `"env": {"ROCKCOMPASS_ENGINE": "typst"}`
next to `"args"`. Command-line agents usually take it in one line, of the form
`<agent> mcp add rockcompass -- rockcompass mcp`. `rockcompass-mcp` starts the
server too.

The server offers seven tools:

| Tool | What it does | Needs an engine |
| --- | --- | --- |
| `list_figure_tools` | The drawing tools, with their domains, summaries and examples. | No |
| `get_guide` | The full guide of one tool: every field, the rules, the facts, an example. | No |
| `get_examples` | Ready-made specifications of one tool. | No |
| `get_schema` | The JSON Schema of one tool's specification. | No |
| `validate_figure` | Check a specification and return the facts. | No |
| `list_elements` | The elements of a figure that its `style` can name, with their groups. | No |
| `get_latex` | The TikZ source, or a complete standalone document. | No |
| `draw_figure` | Render to PNG, PDF, SVG, TEX or TikZ: returns a preview image, the facts and the path of the saved file. | Yes |

Rendered files are saved in `~/rockcompass-figures`, or in the folder named by
the `ROCKCOMPASS_OUTPUT_DIR` environment variable. A refused specification comes
back as an error that lists every problem, so the assistant can fix it and call
again. With neither engine, `draw_figure` returns the LaTeX source and the facts
instead of an image, with the reason and both ways to install one.

### Agent skill

Assistants that load skills (a folder with a `SKILL.md` that tells them when and
how to use a tool) can use RockCompass through its command line:

```bash
pip install rockcompass
rockcompass skill <skills-folder>/rockcompass     # the skills folder your assistant reads
```

The folder holds `SKILL.md` (when to use RockCompass, the workflow, the rules
and the list of tools), `references/<tool>.md` (the guide of every tool) and
`examples/<tool>/` (the example specifications). It is written from the
installed package, so run the command again after an upgrade. A copy of the
current skill is kept in [`skills/rockcompass/`](skills/rockcompass/SKILL.md).

## The tools

Each tool lives in its own folder under [`src/rockcompass/tools/`](src/rockcompass/tools) with
its specification model, its translator, its guide and its examples. Tool names are case
insensitive, `-` and `_` are interchangeable, and each tool also answers to an alias.

| Tool | Alias | Domain | Draws | Guide |
| --- | --- | --- | --- | --- |
| `mechanics` | `physics_mechanics`, `free_body_diagram` | physics | Inclines, blocks, pulleys and ropes, springs, beams and supports, forces, projectiles, orbits | [guide](src/rockcompass/tools/mechanics/guide.md) |
| `plot` | `plot_function` | mathematics | Graphs of functions: curves, asymptotes, tangents, areas, points | [guide](src/rockcompass/tools/plot/guide.md) |
| `geometry2d` | `geometry`, `plane_geometry` | mathematics | Plane geometry by construction: points, lines, circles, triangles, transformations | [guide](src/rockcompass/tools/geometry2d/guide.md) |
| `chart` | `statistic_chart` | statistics | Bar, stem, histogram, line, scatter, box and pie charts, periodic signals | [guide](src/rockcompass/tools/chart/guide.md) |
| `variation` | `variation_table` | mathematics | Variation tables: derivative sign, arrows, extrema, asymptotes, forbidden values | [guide](src/rockcompass/tools/variation/guide.md) |
| `sign` | `sign_table` | mathematics | Sign tables: the sign of each factor and of the whole expression | [guide](src/rockcompass/tools/sign/guide.md) |
| `graph` | `graph_drawing` | mathematics | Graphs, directed or not, weighted or not | [guide](src/rockcompass/tools/graph/guide.md) |
| `circuit` | `electrical_circuit` | physics | Electrical circuits with 27 components, solved by Kirchhoff's laws in direct and alternating current | [guide](src/rockcompass/tools/circuit/guide.md) |
| `ac_circuit` | `alternating_current`, `phasor_diagram`, `fresnel_diagram`, `rlc_resonance`, `power_triangle`, `three_phase` | physics | Phasors of RLC circuits, triangle of impedances, u(t) and i(t), instantaneous power, resonance, powers and their correction, three-phase systems | [guide](src/rockcompass/tools/ac_circuit/guide.md) |
| `transient` | `rc_circuit`, `rl_circuit`, `rlc_circuit`, `capacitor_charge`, `electrical_oscillations` | physics | Charge and discharge of a capacitor, current in a coil, damped and undamped oscillations of an RLC circuit, energies | [guide](src/rockcompass/tools/transient/guide.md) |
| `oscilloscope` | `scope`, `oscillogram`, `oscillograph`, `lissajous` | physics | The screen of an oscilloscope: sine, square, triangle, sawtooth and rectified signals, settings, readings, Lissajous figures | [guide](src/rockcompass/tools/oscilloscope/guide.md) |
| `dipole_characteristic` | `characteristic`, `iv_curve`, `current_voltage_characteristic`, `operating_point`, `load_line` | physics | Current-voltage curves of resistors, generators, motors, diodes, LEDs, Zener diodes and lamps, measured points, operating points | [guide](src/rockcompass/tools/dipole_characteristic/guide.md) |
| `electric_field` | `electrostatics`, `point_charges`, `coulomb`, `field_lines_of_charges`, `plane_capacitor` | physics | Point charges with computed field lines and equipotentials, the field at a point, Coulomb forces, plane capacitors, charged pendulums, dipoles | [guide](src/rockcompass/tools/electric_field/guide.md) |
| `charged_particle` | `lorentz_force`, `particle_in_field`, `mass_spectrometer`, `electron_deflection`, `cyclotron`, `hall_effect` | physics | Electric and magnetic deflection up to a screen, circles in a magnetic field, mass spectrograph, velocity selector, cyclotron, Hall effect | [guide](src/rockcompass/tools/charged_particle/guide.md) |
| `magnetic_field` | `magnetostatics`, `solenoid`, `bar_magnet`, `magnetic_field_lines`, `biot_savart` | physics | Field lines of wires, loops, Helmholtz coils, solenoids, bar and horseshoe magnets, compass needles, a compass in a coil | [guide](src/rockcompass/tools/magnetic_field/guide.md) |
| `laplace_force` | `electromagnetic_force`, `force_on_a_current`, `barlow_wheel`, `cotton_balance`, `motor_effect` | physics | Rods on horizontal or inclined rails, hanging and pivoted rods, Barlow's wheel, couple on a coil, moving coil meter, Cotton's balance, parallel conductors | [guide](src/rockcompass/tools/laplace_force/guide.md) |
| `induction` | `electromagnetic_induction`, `lenz_law`, `alternator`, `transformer`, `faraday` | physics | Rod on rails, magnet and coil (Lenz), frame that crosses a field, alternator, coil in a changing field, self-induction, transformer | [guide](src/rockcompass/tools/induction/guide.md) |
| `beam` | `beam_diagram`, `shear_moment`, `bending_moment` | engineering | Beams on supports: reactions, shear force, bending moment and deflection, determinate or not | [guide](src/rockcompass/tools/beam/guide.md) |
| `steel_frame` | `truss`, `roof_truss`, `portal_frame`, `steel_truss`, `lattice_girder` | engineering | Roof trusses, lattice girders and portal frames: lengths, masses, reactions and member forces | [guide](src/rockcompass/tools/steel_frame/guide.md) |
| `steel_profile` | `steel_section`, `rolled_section`, `ipe`, `hea`, `heb`, `upn` | engineering | Dimensioned IPE, HEA, HEB, UPN and angle sections with their computed properties | [guide](src/rockcompass/tools/steel_profile/guide.md) |
| `building_plan` | `floor_plan`, `house_plan`, `foundation_plan`, `plan_view` | engineering | Floor plans and foundation plans from rooms and openings, with floor areas and quantities | [guide](src/rockcompass/tools/building_plan/guide.md) |
| `wiring_diagram` | `house_wiring`, `lighting_circuit`, `two_way_switching`, `va_et_vient`, `socket_circuit`, `domestic_wiring`, `electrical_installation` | engineering | Circuits of a dwelling (single, double and two-way switching, intermediate switches, impulse relay, sockets): every conductor, single line or principle | [guide](src/rockcompass/tools/wiring_diagram/guide.md) |
| `distribution_board` | `consumer_unit`, `electrical_panel`, `breaker_panel`, `fuse_box`, `tableau_electrique`, `schema_unifilaire`, `one_line_diagram` | engineering | The board of a dwelling: residual current devices, breakers, ratings and sections, as a single-line diagram or from the front | [guide](src/rockcompass/tools/distribution_board/guide.md) |
| `electrical_plan` | `house_electrical_plan`, `architectural_wiring_plan`, `installation_plan`, `plan_electrique`, `lighting_plan`, `socket_plan` | engineering | Lights, switches, sockets and board on the plan of the rooms, with links, legend and counts | [guide](src/rockcompass/tools/electrical_plan/guide.md) |
| `sheet_metal` | `development`, `flat_pattern`, `sheet_metal_development`, `plate_work` | engineering | Developments of shells, oblique cuts, frustums, branch pipes, segmented elbows and bent parts | [guide](src/rockcompass/tools/sheet_metal/guide.md) |
| `mechanical_drawing` | `machine_part`, `part_drawing`, `technical_drawing`, `orthographic_views`, `engineering_drawing` | engineering | Machined parts from their features: first-angle views with hidden edges, section A-A, isometric view, dimensions and mass | [guide](src/rockcompass/tools/mechanical_drawing/guide.md) |
| `project_schedule` | `schedule`, `pert`, `gantt`, `mpm`, `critical_path`, `project_planning`, `planning` | engineering | Precedence and ranks tables, PERT and MPM networks, Gantt charts and workload histograms, with dates, floats and the critical path | [guide](src/rockcompass/tools/project_schedule/guide.md) |
| `building_section` | `construction_section`, `floor_section`, `roof_section`, `construction_detail` | engineering | Schematic sections of floors, flat roofs and timber trusses, with numbered parts to name | [guide](src/rockcompass/tools/building_section/guide.md) |
| `foundation_section` | `wall_foundation`, `strip_footing`, `footing_section`, `quantity_surveying` | engineering | Wall foundation sections (blinding, footing, wall, ring beam, trench, backfill, slab) with their bill of quantities | [guide](src/rockcompass/tools/foundation_section/guide.md) |
| `reinforced_concrete` | `concrete`, `rc_detailing`, `rebar`, `reinforcement` | engineering | Reinforcement drawings of beams, columns and footings: sections, elevations, footing plans, with steel areas | [guide](src/rockcompass/tools/reinforced_concrete/guide.md) |
| `school_map` | `map`, `outline_map`, `blank_map`, `geography_map`, `carte`, `carte_scolaire`, `carte_muette` | humanities | Outline maps of the world, Africa and the regions of Cameroon: places to locate, highlights, rivers, lakes, cities, scale bar | [guide](src/rockcompass/tools/school_map/guide.md) |
| `stereonet` | `stereogram`, `stereographic_projection`, `schmidt_net`, `wulff_net`, `equal_area_net`, `pole_figure` | geology | Schmidt and Wulff nets: planes, poles, lines, intersections, Fisher mean, girdle and fold axis, density contours | [guide](src/rockcompass/tools/stereonet/guide.md) |
| `rose_diagram` | `rose`, `fracture_rose`, `rose_of_directions`, `direction_rose`, `joint_rose`, `rosette` | geology | Rose diagrams of fractures, lineations or currents: classes, modal class, mean direction | [guide](src/rockcompass/tools/rose_diagram/guide.md) |
| `ternary` | `ternary_diagram`, `triangular_diagram`, `qapf`, `qapf_diagram`, `streckeisen`, `soil_texture_triangle`, `diagramme_ternaire` | geology | Ternary diagrams: QAPF (plutonic, volcanic), Folk sandstones, Shepard sediments, USDA soil texture or any three components, each point named | [guide](src/rockcompass/tools/ternary/guide.md) |
| `stratigraphic_log` | `strat_log`, `sedimentary_log`, `stratigraphic_column`, `lithostratigraphic_log`, `litholog`, `well_log`, `log_stratigraphique`, `colonne_stratigraphique`, `log_sedimentologique` | geology | Sedimentary logs and stratigraphic columns: grain-size widths, USGS or francophone patterns, contacts, hiatuses, chronostratigraphy, structures, fossils, curves, facies and legend | [guide](src/rockcompass/tools/stratigraphic_log/guide.md) |
| `cross_section` | `topographic_profile`, `geological_cross_section`, `geological_section`, `geologic_cross_section`, `topo_profile`, `elevation_profile`, `coupe_geologique`, `profil_topographique` | geology | Topographic profiles and geological cross-sections built as far as the inputs allow: profile points or a DEM, contacts and dips, faults, unconformities, intrusions and wells, or a whole section read from a vector geological map | [guide](src/rockcompass/tools/cross_section/guide.md) |
| `grain_size` | `particle_size`, `grain_size_distribution`, `sieve_analysis`, `granulometry`, `gradation_curve`, `casagrande`, `plasticity_chart`, `uscs`, `granulometrie`, `courbe_granulometrique`, `abaque_de_casagrande` | geology | Particle-size curves from sieves (masses or percentages) and hydrometer points: D10, D30, D60, Cu, Cc, fractions, Folk and Ward, the Casagrande chart and the USCS, AASHTO and GTR soil classes | [guide](src/rockcompass/tools/grain_size/guide.md) |
| `punnett_square` | `punnett`, `genetic_cross`, `monohybrid_cross`, `dihybrid_cross`, `echiquier_de_croisement` | biology | Punnett squares for one to three genes: gametes, offspring coloured by phenotype, genotypic and phenotypic ratios, with dominance, codominance, multiple alleles and X-linked genes | [guide](src/rockcompass/tools/punnett_square/guide.md) |
| `pedigree` | `family_tree`, `pedigree_chart`, `pedigree_analysis`, `arbre_genealogique` | biology | Pedigrees: generations laid out and numbered, the modes of inheritance that can or cannot explain the tree, and the genotypes deduced for a chosen mode | [guide](src/rockcompass/tools/pedigree/guide.md) |
| `climate_chart` | `climatogram`, `climate_diagram`, `ombrothermic_diagram`, `walter_lieth`, `climatogramme` | geography | Climate diagrams on axes scaled P = 2T: precipitation and temperature by month, dry months, annual totals and the Koppen-Geiger type | [guide](src/rockcompass/tools/climate_chart/guide.md) |
| `age_pyramid` | `population_pyramid`, `age_sex_pyramid`, `pyramide_des_ages` | geography | Population pyramids by age and sex with the shares under 15 and over 65, dependency ratios, median age, sex ratio and a comparison outline | [guide](src/rockcompass/tools/age_pyramid/guide.md) |
| `truth_table` | `boolean_table`, `logic_table`, `table_de_verite`, `truthtable` | computing | Truth tables of Boolean expressions or minterms, with intermediate columns, don't-cares, the canonical forms and the simplified sum of products and product of sums | [guide](src/rockcompass/tools/truth_table/guide.md) |
| `karnaugh_map` | `karnaugh`, `kmap`, `k_map`, `veitch_diagram`, `tableau_de_karnaugh` | computing | Karnaugh maps of 2 to 4 variables in Gray code, the groups of a minimal sum of products or product of sums circled in colour, wrapping round the edges | [guide](src/rockcompass/tools/karnaugh_map/guide.md) |
| `logic_diagram` | `logic_gates`, `logic_circuit`, `gate_diagram`, `logigramme` | computing | Logic gate diagrams with input rails and their complements, in ANSI, IEC or IEEE symbols, as written, simplified, or with NAND or NOR gates only | [guide](src/rockcompass/tools/logic_diagram/guide.md) |
| `timing_diagram` | `chronogram`, `chronogramme`, `timing_chart`, `waveform` | computing | Timing diagrams: waves and clocks, outputs from gates or D, T, JK and SR flip-flops on rising or falling edges, counters, blank outputs for exercises | [guide](src/rockcompass/tools/timing_diagram/guide.md) |
| `timeline` | `historical_timeline`, `chronology`, `time_line`, `frise`, `frise_chronologique` | humanities | History timelines: periods as bands, dated events to scale, labels kept apart, numbered statements | [guide](src/rockcompass/tools/timeline/guide.md) |
| `table` | `generic_table` | general | Tables of values and data tables | [guide](src/rockcompass/tools/table/guide.md) |
| `optics` | `geometrical_optics`, `optics_bench`, `lens_diagram` | physics | Lenses and systems of lenses, mirrors, refraction and total internal reflection, prisms | [guide](src/rockcompass/tools/optics/guide.md) |
| `geometry3d` | `geometry_3d`, `space_geometry`, `solid_geometry` | mathematics | Solids with computed hidden lines, points on them, plane sections, vectors, axes | [guide](src/rockcompass/tools/geometry3d/guide.md) |
| `chemistry` | `chem`, `molecule`, `chemical_equation`, `reaction_scheme` | chemistry | Molecules from SMILES (skeletal, condensed, developed), balanced equations, reaction schemes | [guide](src/rockcompass/tools/chemistry/guide.md) |
| `titration` | `titration_curve`, `ph_curve`, `acid_base_titration`, `conductometric_titration`, `potentiometric_titration`, `dosage`, `neutralization_curve` | chemistry | pH, conductivity and potential curves computed from the charge balance or drawn through measured points: equivalence, tangents, derivative, half-equivalence, indicators | [guide](src/rockcompass/tools/titration/guide.md) |
| `acid_base_diagram` | `predominance_diagram`, `species_distribution`, `speciation_diagram`, `pka_scale`, `ph_scale` | chemistry | Predominance diagrams, distribution curves in per cent, pKa scales with the gamma rule | [guide](src/rockcompass/tools/acid_base_diagram/guide.md) |
| `reaction_kinetics` | `kinetics`, `rate_curve`, `chemical_kinetics`, `concentration_time`, `arrhenius_plot`, `maxwell_boltzmann` | chemistry | Concentration against time with half-lives and tangents, the lines of orders 0, 1 and 2, Arrhenius lines, energies of the molecules | [guide](src/rockcompass/tools/reaction_kinetics/guide.md) |
| `energy_profile` | `reaction_profile`, `enthalpy_diagram`, `born_haber_cycle`, `hess_cycle`, `activation_energy_diagram` | chemistry | Energy profiles with and without a catalyst, several steps, enthalpy cycles (Hess, bond energies, Born-Haber) | [guide](src/rockcompass/tools/energy_profile/guide.md) |
| `electrochemical_cell` | `galvanic_cell`, `voltaic_cell`, `daniell_cell`, `electrolysis`, `electrolytic_cell`, `redox_scale`, `potential_scale` | chemistry | Galvanic cells with their emf, electrolysis with its masses and gases, scales of standard potentials | [guide](src/rockcompass/tools/electrochemical_cell/guide.md) |
| `lab_apparatus` | `laboratory_setup`, `lab_setup`, `glassware`, `titration_setup`, `reflux_setup`, `distillation`, `montage` | chemistry | Titration, reflux, distillation, filtrations, separating funnel, gas over water, dilution: parts named, numbered or bare | [guide](src/rockcompass/tools/lab_apparatus/guide.md) |
| `stereochemistry` | `stereo`, `cram`, `fischer_projection`, `newman_projection`, `enantiomers`, `chair_conformation`, `stereoisomers` | chemistry | Wedges and mirror images, Fischer and Newman projections, energy of a rotation, Z and E isomers, chairs, with R, S, Z and E computed | [guide](src/rockcompass/tools/stereochemistry/guide.md) |

### Style: the look of every element

Every figure takes a `style`: its keys name the elements of the figure, its values say how they look.

<!-- tool-of: laplace_force -->
```json
{
  "scene": {
    "type": "rails", "current": 5, "field": 0.2, "length": 20, "distance": 10, "force_direction": "left"
  },
  "style": {
    "force": {"color": "blue", "width": 2, "length": 2.5, "position": "below"},
    "rod": {"fill": "orange!50"},
    "current": "green!50!black",
    "generator": false,
    "x": {"label": "d", "write": "symbol"},
    "vectors": {"head": 1.3},
    "text": {"size": 11}
  }
}
```

- **Names:** a word (`rod`, `screen`, `trajectory`) or the symbol written on the figure (`F`, `v_0`, `y_S`).
  `rockcompass elements TOOL SPEC.json` (or `rc.elements(tool, spec)`) lists those of a figure; a name that does not exist
  is refused, with the closest ones.
- **Groups:** `all`, `lines`, `fills`, `text` and `values` in every figure, then `vectors`, `dimensions`, `points`,
  `angles`, `axes`, `ticks`, `grid`, `curves`, `title`, `data`, `results`... The most precise name wins.
- **Short forms:** `"force": "blue"` is its colour, `"force": false` hides it, `"axes": true` draws what is off by default,
  `"colors": {"force": "blue", "rod": "gray"}` only sets colours, `"results": ["a", "F"]` chooses and orders the results.

| Setting | Values | What it does |
| --- | --- | --- |
| `show` | `true`, `false` | Draws or hides the element; the texts around it move into the room it leaves. |
| `color`, `fill` | a colour, `none` | Colour of its lines and of its name; inside of its closed shapes, under their hatching. |
| `width`, `line` | pt or `thin`, `thick`...; `solid`, `dashed`, `dotted`, `dash_dot` | Its lines. |
| `opacity` | 0 to 1 | How much it covers. |
| `size` | factor, or pt for a text | A particle twice as large, a 12 pt title. |
| `head`, `heads` | factor; `none`, `start`, `end`, `both` | Its arrow heads. |
| `length` | cm | Length of a vector. |
| `count`, `spacing` | number; cm | How many field lines or signs; how far apart the symbols of a field. |
| `label` | text, `false` | Another name (`"F_e"`, `"fluorescent screen"`), or none. |
| `write` | `both`, `symbol`, `value`, `blank` | `d = 2 cm`, `d`, `2 cm`, or `d = .....` to fill in. |
| `position`, `shift`, `rotate` | `above`, `below right`...; `[x, y]` in mm; degrees | Where its name goes; the others keep out of it. |
| `label_color`, `label_size`, `bold`, `italic`, `font` | | How its name is written. |

A style kept for a whole book goes in a file: `rc.draw(tool, spec, theme="book.json")`, or `--theme book.json`. Four are
built in: `mono`, `mute` (no text), `symbols` (no values) and `blanks` (dotted lines to fill in). A tool with a field
`monochrome` turns its own colours to greys and keeps the ones that the style asks for. A style never touches
the physics: which way a force points is a field of the tool, and everything is computed again from it.

### `mechanics`: mechanics diagrams

<p align="center">
  <img src="docs/gallery/mechanics/complete.png" alt="Block at rest on an incline, with each force in its own colour" height="280">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "config": {"scale": 1, "g": 9.81, "force_unit": "N", "length_unit": "m", "decimals": 2},
  "steps": [
    {
      "type": "incline", "id": "plane", "foot": [0, 0], "angle": 25, "length": 7,
      "angle_label": "\\alpha"
    },
    {
      "type": "block", "id": "S", "on": "plane", "position": 3.6, "width": 1.6, "height": 1,
      "label": "S", "mass": 3
    },
    {
      "type": "axes", "id": "frame", "origin": "S", "labels": ["x", "y"], "length": 2.2,
      "both_ways": true
    },
    {"type": "vector", "id": "W", "on": "S", "direction": "down", "value": 29.43, "label": "\\vec{P}"},
    {"type": "components", "vector": "W", "axes": "frame", "labels": ["\\vec{P}_x", "\\vec{P}_y"]},
    {
      "type": "vector", "id": "N", "on": "S", "at": "contact", "direction": "normal",
      "value": 26.67, "label": "\\vec{R}_n"
    },
    {
      "type": "vector", "id": "f", "on": "S", "at": "contact", "direction": "up_slope",
      "value": 8, "label": "\\vec{f}"
    },
    {"type": "center_of_mass", "on": "S"}
  ],
  "style": {
    "P": {"color": "blue!80!black", "width": 2, "label": "\\vec{W}"},
    "R_n": {"color": "green!50!black", "width": 2},
    "f": {"color": "red!80!black", "width": 2},
    "components": {"color": "blue!50", "line": "dashed"},
    "construction_lines": {"line": "dotted"},
    "plane": {"fill": "brown!15"},
    "S": {"fill": "orange!30", "label": false},
    "axes": {"color": "gray"}, "alpha": {"label_size": 12}
  }
}
```

</details>

**Required:** `steps`: the supports, the bodies, then the forces. Everything else has a default.

- **Direction and place:** `rises` tilts an incline to the left or to the right, `direction` sends a force `up`,
  `down`, `left`, `normal`, `up_slope` or along an angle.
- **Show or hide:** `"components": false`, `"axes": false` or `"f": false` hides one element; `"vectors": false`
  leaves the bare drawing.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `incline`, `plane`, `angle`, `alpha`, `right_angle`, `block`, `S`, `axes`, `frame`, `x`, `y`, `vectors`,
  `force`, `W`, `P`, `components`, `construction_lines`, `P_x`, `P_y`, `N`, `R_n`, `f`, `center_of_mass`, `G`.
- The figure is built step by step from named objects: `ground`, `ceiling`, `wall`,
  `incline`, `point`, `fluid`; bodies `block`, `ball`, `pulley`, `pivot`; connectors
  `rope`, `spring`, `rod`; statics `beam`, `support` (`fixed`, `pin`, `roller`), `load`
  (distributed), `moment`, `dimension`; marks `vector`, `components`, `axes`, `angle`,
  `center_of_mass`, `trajectory`, `text`; and whole scenes `projectile` and `orbit`.
- A rope is wound round each pulley along the true common tangents; a pulley `top_of` an
  incline keeps the rope parallel to the slope. A block `on` an incline follows the slope.
- Vectors take an angle or a direction such as `normal`, `up_slope`, `down_slope` or
  `toward` a rope (a tension); with a `value`, all forces are drawn to one scale. A force on
  a beam presses on the beam. Support reactions can be drawn from the computed statics.
- **Checked:** ids defined before use and only once, objects of the right kind, a block
  placed by `at` or `on`, a position on the slope, `normal` and `up_slope` only on blocks
  that have them, ropes that really end at the body, a projectile that leaves the ground.
- **Facts:** `inclines` (height, base), `ropes` (wrap angle on each pulley), `springs`
  (extension, force, state), `vectors` (components, along and normal to the slope),
  `bodies` (weight, resultant, balanced or not, acceleration, submerged fraction),
  `beams` (reactions and moment of each support, or "statically indeterminate"),
  `projectiles` (time of flight, range, maximum height, impact speed, equation), `orbits`
  (speed, period, field).

### `plot`: graphs of functions

<p align="center">
  <img src="docs/gallery/plot/complete.png" alt="Study of a cubic function: its curve, its extrema and a tangent" height="280">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "config": {
    "title": "$f(x) = x^3 - 3x + 1$", "x_label": "$x$", "y_label": "$y$",
    "x_range": [-2.5, 2.5], "y_range": [-3, 5], "axes": "middle", "grid": "major", "x_step": 1,
    "y_step": 1, "width": 10, "equal_axes": false, "legend": false,
    "legend_position": "north east"
  },
  "elements": [
    {
      "type": "function", "expression": "x^3 - 3x + 1",
      "label": {"text": "\\mathcal{C}_f", "pos": 0.92, "anchor": "right"}
    },
    {
      "type": "points",
      "coordinates": [[-1, 3]],
      "labels": ["M(-1, 3)"], "label_anchor": "above left", "projections": true,
      "style": {"color": "red"}
    },
    {
      "type": "points",
      "coordinates": [[1, -1]],
      "labels": ["m(1, -1)"], "label_anchor": "below right", "projections": true,
      "style": {"color": "red"}
    },
    {
      "type": "tangent", "expression": "x^3 - 3x + 1", "at_x": 0, "domain": [-1.2, 1.4],
      "style": {"color": "teal", "line": "dashed"},
      "label": {"text": "T_0", "pos": 1.0, "anchor": "right"}
    }
  ],
  "style": {
    "C_f": {"color": "blue!80!black", "width": 1.8, "label": "y = f(x)"},
    "T_0": {"color": "orange!90!black", "line": "dashed"},
    "points": {"color": "red!80!black", "size": 1.3},
    "projections": {"color": "gray", "line": "dotted"},
    "grid": {"color": "gray!25"}, "axis": {"width": 1}, "title": {"size": 13}
  }
}
```

</details>

**Required:** `elements`, with a `type` and an `expression` for a function. Everything else has a default.

- **Direction and place:** `x_range` and `y_range` frame the figure, `axes` puts them in the middle, on the left or in
  a box; `anchor` moves a name.
- **Show or hide:** `"projections": false`, `"grid": false`, `"tick_labels": false` or `"T_0": false` hides one
  element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `grid`, `axis`, `ticks`, `x_axis`, `y_axis`, `tick_labels`, `curves`, `curve_1`, `C_f`, `points`,
  `points_1`, `points_2`, `projections`, `tangents`, `tangent_1`, `T_0`, `tangent_point`, `axis_labels`, `x_label`,
  `x`, `y_label`, `y`, `title`.
- Elements: `function`, `asymptote` (vertical, horizontal, oblique), `tangent`, `area`
  (under a curve or between two curves, filled or hatched), `points` (with projections on
  the axes) and `text`.
- Expressions are ordinary math in `x` (`2x e^(-x)`, `ln(x)/x`, `sqrt(x + 1)`), read by
  SymPy. A curve is cut at every singularity, so the two branches of `1/x` are never
  joined. Axes in the middle, in a box or on the left; ticks by step or explicit, such as
  multiples of π; equal axes; a legend; inline labels placed on the visible part of a curve.
- **Checked:** every expression can be read and uses only `x`, intervals go upwards, an
  asymptote has what its orientation needs, a tangent's function is differentiable at its
  point.
- **Facts:** the computed `y_range`, and per function its `derivative`, `zeros`, local
  extrema, `singularities` and `y_intercept`; the equation of every tangent; the signed
  integral and the area of every region (exact for polynomials and rational functions);
  the equations of the asymptotes.

### `geometry2d`: plane geometry by construction

<p align="center">
  <img src="docs/gallery/geometry2d/complete.png" alt="Circumscribed circle of a triangle with its two perpendicular bisectors" height="260">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "config": {"scale": 1, "grid": false, "axes": false, "decimals": 2},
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
      "type": "draw_circles", "circles": ["c"],
      "labels": {"c": "\\mathcal{C}"},
      "style": {"color": "blue"}
    },
    {
      "type": "draw_lines", "lines": ["m1", "m2"],
      "style": {"color": "gray", "line": "dashed", "thickness": "thin"}
    },
    {
      "type": "draw_polygon", "vertices": ["A", "B", "C"],
      "style": {"thickness": "thick", "fill": "blue!10", "opacity": 0.6}
    },
    {"type": "mark_right_angle", "angle": ["B", "I", "O"]},
    {"type": "mark_right_angle", "angle": ["C", "J", "O"]},
    {"type": "mark_equal", "segments": [["A", "I"], ["I", "B"]], "ticks": 1},
    {"type": "mark_equal", "segments": [["B", "J"], ["J", "C"]], "ticks": 2},
    {"type": "draw_segments", "segments": [["O", "A"]], "style": {"color": "red", "line": "dashed"}},
    {"type": "label_segment", "segment": ["O", "A"], "text": "R", "side": "right", "color": "red"},
    {"type": "draw_points", "points": ["A", "B", "C", "O", "I", "J"]}
  ],
  "style": {
    "c": {"color": "blue!80!black", "width": 1.4, "fill": "blue!5"},
    "m_1": {"color": "gray", "line": "dash_dot"},
    "m_2": {"color": "gray", "line": "dash_dot"},
    "ABC": {"color": "black", "fill": "orange!15", "width": 1.4},
    "OA": {"color": "red!80!black", "label": "r", "width": 1.2},
    "right_angle": {"color": "green!50!black"},
    "equal_marks": {"color": "violet"},
    "points": {"color": "black", "size": 1.2},
    "O": {"color": "red!80!black"}
  }
}
```

</details>

**Required:** `steps`, a list of constructions in the order of a compass-and-ruler drawing. Everything else has a
default.

- **Direction and place:** a label goes `above`, `below left`... with `label_position`; the points themselves are
  where you put them or where the construction does.
- **Show or hide:** `"right_angle": false`, `"equal_marks": false`, `"m_1": false` or `"I": false` hides one element;
  nothing else moves.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `grid`, `axes`, `circles`, `c`, `points`, `C`, `m_1`, `m_2`, `polygon`, `ABC`, `right_angle`,
  `equal_marks`, `AI`, `IB`, `BJ`, `JC`, `segments`, `OA`, `segment_labels`, `R`, `A`, `B`, `O`, `I`, `J`.
- Construction steps compute every point exactly: `point`, `polar_point`, `midpoint`,
  `point_on_line`, `point_on_circle`, `projection`, `reflection`, `rotation`,
  `translation`, `homothety`, `intersection` (lines and circles), `triangle_center`
  (centroid, orthocentre, circumcentre, incentre), `third_vertex` (from angles or sides),
  `square`, `rectangle`, `parallelogram`, `regular_polygon`; and the lines and circles
  `line`, `parallel`, `perpendicular`, `perpendicular_bisector`, `angle_bisector`,
  `tangent`, `tangents_from`, `circle`, `circle_diameter`, `circumcircle`, `incircle`.
- Drawing steps say what to show: `draw_points` (names placed in the widest free gap),
  `draw_segments`, `draw_polygon`, `draw_lines`, `draw_rays`, `draw_circles`, `draw_arc`,
  `draw_sector`, `draw_vectors`, `mark_angle`, `mark_right_angle`, `mark_equal`,
  `label_segment` and `text`.
- **Checked:** ids defined once and before use, objects of the right kind, distinct points
  where a line needs two, objects that really meet, non-degenerate triangles, the triangle
  inequality, a point on its circle for a tangent, and a right-angle mark only on an angle
  of 90 degrees.
- **Facts:** coordinates of every point, line equations, centre, radius, circumference and
  area of every circle, lengths of segments, perimeter and area of polygons, measures of
  marked angles, coordinates of vectors.

### `chart`: statistical charts and periodic signals

<p align="center">
  <img src="docs/gallery/chart/complete.png" alt="Grouped bars of two classes, one of them hatched in another colour" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "config": {
    "title": "Average grade by subject", "y_label": "Grade (out of 20)", "y_range": [0, 20],
    "y_step": 4, "width": 11, "height": 7, "grid": true, "legend": true,
    "legend_position": "below", "decimals": 2
  },
  "chart": {
    "type": "bar",
    "categories": ["Maths", "Physics", "Biology", "History", "English"],
    "series": [
      {"name": "Class A", "values": [12.5, 11, 14.2, 13, 15.1]},
      {"name": "Class B", "values": [14, 12.8, 11.5, 12.2, 13.4]}
    ],
    "stacked": false, "horizontal": false, "bar_width": 0.7, "value_labels": true
  },
  "style": {
    "class_a": {"fill": "teal!55", "color": "teal!60!black"},
    "class_b": {"fill": "orange!55", "color": "orange!60!black"},
    "value_labels": {"size": 7},
    "grid": {"color": "gray!40", "line": "dotted"},
    "axis": {"width": 0.8},
    "y_label": {"label": "Average (out of 20)", "color": "gray!50!black"},
    "title": {"size": 13, "bold": true},
    "legend": {"size": 9}
  }
}
```

</details>

**Required:** the `chart` with its `type` and its data: `categories` and `series` for bars, `values` for a histogram,
`labels` and `values` for a pie. Everything else has a default.

- **Direction and place:** `"horizontal": true` lays the bars down, `stacked` piles them up, `legend_position` moves
  the legend.
- **Show or hide:** `"value_labels": false`, `"grid": false`, `"legend": false`, `"history": false` (one category) or
  `"class_b": false` (one series).
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `grid`, `axis`, `ticks`, `x_axis`, `y_axis`, `tick_labels`, `bars`, `maths`, `series_1`, `physics`,
  `biology`, `history`, `english`, `series`, `class_a`, `value_labels`, `series_2`, `class_b`, `axis_labels`,
  `y_label`, `title`, `legend`, `legend_1`, `legend_2`.
- Chart types: `bar` (grouped, stacked or horizontal), `stem` (diagrams of a discrete
  variable), `histogram` (equal or unequal classes, with the frequency polygon), `line`,
  `scatter` (with the least-squares line), `boxplot` (three quartile methods), `pie` and
  donut, and `periodic` signals (sine, cosine, square, triangle, sawtooth, damped sine and
  cosine with their envelopes) with period and phase-shift marks.
- Every statistic is computed in Python before drawing, so the figure and the facts agree.
  Text fields take math between dollars; the rest is written as plain text.
- **Checked:** one value per category, classes with an upper bound above the lower one,
  values of zero or more in stacked bars, at least two distinct x values for a regression,
  five box-plot numbers in order, two signals of the same period for a phase shift, ranges
  that go upwards.
- **Facts:** totals, means, standard deviations, medians and modes; per histogram class its
  height and relative frequency; regression slope, intercept, r and r²; the five numbers of
  every box plot; percentages and angles of every slice; amplitude, period, frequency,
  phase, RMS value or time constant of every signal, and the phase difference between two.

### `variation`: variation tables

<p align="center">
  <img src="docs/gallery/variation/complete.png" alt="Variation table of a rational function with coloured arrows and signs" height="200">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "labels": {"x": 1, "f'(x)": 1, "f(x)": 2.5},
  "x_values": ["-\\infty", "1", "2", "3", "+\\infty"],
  "lines": [
    {"type": "sign", "contents": ["+", "-", "-", "+"], "separators": ["", "z", "d", "z", ""]},
    {
      "type": "variation",
      "points": [
        {"type": "start", "y": "-\\infty"},
        {"type": "max", "y": "1"},
        {"type": "discontinuity", "y_left": "-\\infty", "y_right": "+\\infty"},
        {"type": "min", "y": "5"},
        {"type": "end", "y": "+\\infty"}
      ]
    }
  ],
  "style": {
    "rising": {"color": "green!50!black", "width": 1.6},
    "falling": {"color": "red!80!black", "width": 1.6},
    "plus": {"color": "green!50!black", "bold": true},
    "minus": {"color": "red!80!black", "bold": true},
    "function_values": {"color": "blue!80!black"},
    "double_bars": {"width": 1.2}, "row_titles": {"size": 11}, "frame": {"width": 0.8}
  }
}
```

</details>

**Required:** `labels`, `x_values` and `lines` (the sign of the derivative, then the variations). Everything else has
a default.

- **Direction and place:** an arrow goes up or down as the values say; a contradiction is refused.
- **Show or hide:** `"arrows": false` or `"function_values": false` leaves the table to fill in, `"value_2": false`
  hides one value.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `row_titles`, `title_0`, `title_1`, `title_2`, `frame`, `x_values`, `x_value_1`, `x_value_2`, `signs`,
  `plus`, `sign_1`, `marks`, `zeros`, `minus`, `sign_2`, `double_bars`, `function_values`, `value_1`, `value_2`,
  `arrows`, `rising`, `arrow_1`, `falling`, `arrow_2`... `rockcompass elements variation` lists them all.
- Rows: one optional derivative sign row and exactly one variation row. Point types:
  `start`, `end`, `min`, `max`, `discontinuity` (with `y_left` and `y_right`),
  `forbidden_start` and `forbidden_end` (a double bar at a bound of the domain).
- `labels` sets the label and height of every row; `intermediate_values` marks a value
  such as α on an arrow (intermediate value theorem).
- The derivative row is optional: without it, the arrows are deduced from the extrema and
  the values.
- **Checked:** one variation row and at most one sign row, one label per row, one point
  per x value, one sign per interval, a `max` where the sign goes from + to −
  and a `min` where it goes from − to +, intermediate values inside the x range.
- **Repaired automatically:** a separator list that is two items short (missing bounds)
  is padded; separators are rebuilt from the point types; `0` becomes `z`; a
  discontinuity always gets a double bar.
- **Facts:** `increasing_on`, `decreasing_on`, `extrema`, `vertical_asymptotes`, `limits`.

### `sign`: sign tables

<p align="center">
  <img src="docs/gallery/sign/complete.png" alt="Sign table of a quotient with coloured signs" height="170">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "studied_function": "f(x) = \\frac{x-1}{x+2}",
  "x_values": ["-\\infty", "-2", "1", "+\\infty"],
  "lines": [
    {"label": "x-1", "height": 1, "contents": ["-", "-", "+"], "separators": ["", "t", "z", ""]},
    {"label": "x+2", "contents": ["-", "+", "+"], "separators": ["", "z", "t", ""]},
    {
      "label": "\\frac{x-1}{x+2}", "height": 1.5, "contents": ["+", "-", "+"],
      "separators": ["", "d", "z", ""], "is_conclusion": true
    }
  ],
  "style": {
    "plus": {"color": "green!50!black", "size": 13},
    "minus": {"color": "red!80!black", "size": 13},
    "zeros": {"color": "blue!80!black"},
    "double_bars": {"color": "red!80!black"},
    "row_titles": {"color": "black", "size": 11},
    "frame": {"width": 0.8}
  }
}
```

</details>

**Required:** `x_values` and `lines`, each with its `contents` and its `separators`. Everything else has a default.

- **Direction and place:** signs are the ones you give: they are checked against the expressions.
- **Show or hide:** `"signs": false` leaves the table to fill in, `"zeros": false`, `"title_1": false` or
  `"x_value_2": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `row_titles`, `title_0`, `x`, `title_1`, `x_1`, `x+2`, `frame`, `x_values`, `x_value_1`, `x_value_2`,
  `signs`, `minus`, `plus`, `sign_1`, `marks`, `separators`, `sign_2`, `zeros`, `sign_3`, `double_bars`...
  `rockcompass elements sign` lists them all.
- Signs: `+`, `-`, and `h` for a hatched interval where the expression is not defined.
- Separators under each x value: `z` (or `0`) for a zero, `d` for a forbidden value
  (double bar), `t` for a plain dotted line, `""` for nothing.
- A row with `is_conclusion: true` is the sign of the whole expression.
- **Checked:** at least two x values, one sign per interval and one separator per x value
  in every row.
- **Automatic layout:** the width of the label column grows with the longest label.
- **Facts:** `expression`, `zeros`, `forbidden_values`, `positive_on`, `negative_on`.

### `circuit`: electrical circuits, drawn and solved

<p align="center">
  <img src="docs/gallery/circuit/complete.png" alt="Battery and four receivers, solved: each current in red, one resistor and the lamp filled" height="200">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "results": true, "digits": 3, "language": "en", "symbols": "european",
  "decimal_comma": false,
  "series": [
    {"component": "battery", "label": "E", "quantity": "12 V"},
    {"component": "resistor", "label": "R_1", "quantity": "100 Ω", "current": "I_1"},
    {
      "parallel": [
        {"component": "resistor", "label": "R_2", "quantity": "300 Ω", "current": "I_2"},
        {
          "series": [
            {"component": "resistor", "label": "R_3", "quantity": "100 Ω", "current": "I_3"},
            {"component": "lamp", "label": "L", "quantity": "50 Ω"}
          ]
        }
      ]
    }
  ],
  "style": {
    "wires": {"width": 0.9},
    "E": {"color": "blue!80!black"},
    "R_1": {"fill": "orange!35"},
    "R_2": {"color": "green!45!black"},
    "L": {"fill": "yellow!60"},
    "currents": {"color": "red!80!black"},
    "I_1": {"label": "I"}, "values": {"size": 9}
  }
}
```

</details>

**Required:** `series`, the components a loop meets, with a `parallel` where it splits. Any other circuit is given by
its `nodes` and `branches`. Everything else has a default.

- **Direction and place:** components are placed in the order of the list. A branch is drawn from `from_node` to
  `to_node`: swap them to turn a battery, a diode or the arrow of a current.
- **Show or hide:** `"values": false` leaves the names only, `"I_2": false` hides one arrow, `"L": false` one
  component, `"results": ["I_1"]` keeps one result.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `wires`, `generator`, `battery`, `E`, `resistor`, `R_1`, `currents`, `I_1`, `R_2`, `I_2`, `R_3`,
  `results`, `I_3`, `lamp`, `L`, `junctions`, `node_c`, `node_d`.
- `"symbols": "american"` draws zigzag resistors; `"unknown": ["R_2"]`, or `"?"` as a value,
  writes `R_2 = ?`; `title`, `language` and `monochrome` as in the other tools.
- Each branch joins two nodes through one component:
  `resistor`, `variable_resistor`, `potentiometer`, `photoresistor`, `thermistor`, `capacitor`,
  `polarized_capacitor`, `inductor`, `lamp`, `motor`, `diode`, `led`, `zener`, `fuse`, `battery`,
  `cell`, `ac_generator`, `square_generator`, `current_source`, `ammeter`, `voltmeter`,
  `galvanometer`, `ohmmeter`, `switch_open`, `switch_closed`, `push_button`, `box`, `wire`.
- Give the values (`quantity`), as numbers in SI units or as texts, `"4.7 kΩ"`, and the circuit is **solved**: every current,
  voltage and power, in direct current or, with `config.frequency`, in the sinusoidal regime.
  `config.results` writes the values of the arrows under the diagram and the readings beside the
  meters; `config.thevenin` gives the equivalent source: `"R"` for the generator that feeds R (the
  circuit without it), or two nodes for the source seen with everything included.
- Every value the solver uses is written on the figure, in the exercise as in the solution:
  internal resistances, frequency, cursor of a potentiometer, threshold of a diode.
- Each branch can carry a label, a value, a current arrow and a voltage arrow, in either
  direction. Voltages follow the receiver convention on receivers and the generator
  convention on sources. The + pole of a battery, its long plate, is at `to_node`.
- `special_markers` adds a ground or oscilloscope channels 1 and 2; `junction_dots` and
  `node_labels` mark and name nodes.
- **Checked:** every branch joins two existing, distinct nodes; node ids are unique;
  every problem is reported at once.
- **Facts:** `components` (count per type), `sources`, `independent_loops`,
  `connected_parts`, `open_switch`, and `solution` (or `not_solved` with the reason).

Any other circuit is given by its nodes and its branches:

<details>
<summary>Nodes and branches</summary>

```json
{
  "config": {"scale": 1.0},
  "nodes": [
    {"id": "A", "coords": [0, 3]},
    {"id": "B", "coords": [4, 3]},
    {"id": "C", "coords": [4, 0]},
    {"id": "D", "coords": [0, 0]}
  ],
  "branches": [
    {"from_node": "D", "to_node": "A", "component": "battery", "label": "E", "value": "6\\,\\mathrm{V}"},
    {"from_node": "A", "to_node": "B", "component": "switch_closed", "label": "K"},
    {"from_node": "B", "to_node": "C", "component": "resistor", "label": "R", "value": "100\\,\\Omega"},
    {"from_node": "C", "to_node": "D", "component": "lamp", "label": "L"}
  ],
  "node_labels": [
    {"node_id": "A", "label": "A", "position": "above left"},
    {"node_id": "B", "label": "B", "position": "above right"}
  ]
}
```

</details>

### What the electricity and magnetism tools share

The nine tools below take their data as people write them, and one exercise gives two figures, the
question and its answer:

- **Units:** a number in SI units, or a text: `"400 V"`, `"1,5 mT"`, `"5 mm"`, `"1.6 × 10^-19 C"`. A
  unit of another kind is refused.
- **One value from the others:** give the voltage and the field of a capacitor and its gap is computed;
  the same for a radius, a number of turns, an inductance. Data that disagree are refused.
- **Unknowns:** `"?"` as a value, or `"unknown": ["d"]`, writes `d = ?`.
- **Names:** `"labels": {"B": "B_0"}` renames what is written, `null` hides it.
- `statement` draws the exercise, even with a part of its data; `results` writes the answers;
  `qualitative` keeps the symbols alone; `grid`, `monochrome`, `title`, `width`, `digits` and
  `language` do what they say.

### `electric_field`: electric fields, with their lines computed

<p align="center">
  <img src="docs/gallery/electric_field/complete.png" alt="Field lines and equipotentials of two opposite charges, with field vectors at two points" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Field of a positive and a negative charge",
  "statement": false, "results": false, "width": 13, "digits": 3, "language": "en",
  "scene": {
    "type": "charges",
    "charges": [{"q": 2e-09, "at": [-3, 0]}, {"q": -2e-09, "at": [3, 0]}],
    "lines_per_charge": 12, "length_unit": "cm",
    "show": {
      "field_lines": true, "equipotentials": true, "potentials": true, "field_vectors": true,
      "contributions": true, "forces": false, "null_point": true, "values": true,
      "distances": false, "grid": false
    }
  },
  "style": {
    "field_lines": {"color": "orange!90!black", "width": 0.9, "count": 16},
    "equipotentials": {"color": "blue!60", "line": "dashed"},
    "potentials": {"size": 7, "color": "blue!80!black"},
    "positive": {"fill": "red!30"},
    "negative": {"fill": "blue!25"},
    "charges": {"size": 1.3}, "q_1": {"label": "q_A"}, "q_2": {"label": "q_B"},
    "frame": {"show": false}, "title": {"size": 10}
  }
}
```

</details>

**Required:** the `scene` with its `type`, and what makes the field (here the `charges`, with their value `q` and
their place `at`). Everything else has a default.

- **Direction and place:** field lines leave the positive charges and reach the negative ones: change the sign of `q`
  to turn them round. In a plane capacitor, `field_direction` and `orientation` turn everything.
- **Show or hide:** `show` turns off the lines, the equipotentials, the vectors or the values; `"potentials": false`,
  `"q_2": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `grid`, `equipotentials`, `potentials`, `field_lines`, `arrows`, `frame`, `charges`, `positive`,
  `charge_1`, `negative`, `charge_2`, `vectors`, `force`, `null_point`, `charge_names`, `q_1`, `q_2`, `data`, `d`,
  `title`.
- Scenes: `charges`, `capacitor`, `pendulum`, `dipole`. Field lines are integrated from Coulomb's law, their number
  proportional to each charge; equipotentials are level curves of the computed potential.
- `statement: true` draws the same exercise without its answers, `qualitative: true` writes symbols without numbers,
  `results: true` writes the computed values under the figure.
- **Checked:** no zero charge, no two charges at one place, points between the plates, an equilibrium whose data agree.
- **Facts:** forces, field and potential at each probe, points where the field vanishes, capacitance, charge, energy,
  the voltage that holds a drop still, angle, tension, couple.

### `charged_particle`: motion of a charged particle in electric and magnetic fields

<p align="center">
  <img src="docs/gallery/charged_particle/complete.png" alt="Electron accelerated, deflected by two plates, up to a fluorescent screen" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "An electron between two plates",
  "scene": {
    "type": "deflection",
    "particle": "electron",
    "accelerating_voltage": "1 kV",
    "voltage": "80 V",
    "gap": 2,
    "length": 6,
    "screen_distance": 12,
    "length_unit": "cm",
    "deviation": "up",
    "enters_from": "left",
    "gun": true,
    "show": {"trajectory": true, "field": true, "force": true, "exit_angle": true,
             "deflections": true, "axes": false}
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "particle": {"color": "blue!80!black", "size": 1.2, "label": "e^-"},
    "trajectory": {"color": "red!80!black", "width": 1.4, "line": "solid"},
    "velocity": {"color": "blue", "length": 0.95, "position": "above"},
    "force": {"color": "violet", "width": 1.4, "length": 0.8},
    "field_lines": {"color": "orange", "count": 4},
    "plates": {"fill": "gray!40"},
    "signs": {"size": 1.2},
    "tangent": {"color": "gray", "line": "dashed"},
    "screen": {"color": "black", "width": 1.6},
    "screen_name": {"label": "fluorescent screen", "italic": true},
    "S": {"position": "above", "shift": [0, 1]},
    "dimensions": {"color": "gray!60!black", "write": "both"},
    "text": {"size": 9},
    "results": ["E", "v_0", "v_S"]
  }
}
```

</details>

**Required:** the `scene` with its `type` and the data of the exercise (here a voltage, a gap, a length and the speed or
the accelerating voltage). Everything else has a default: write only what you want to change.

- **Direction:** `deviation` sends the particle `up` or `down` and the signs of the plates follow, `enters_from` draws the
  figure from the right. The physics is computed again, never mirrored.
- **Show or hide:** `false` on any name hides it (`"gun": false`, `"dimensions": false`, `"text": false`), `true` draws what
  is off by default (`"axes": true`).
- **Look:** each name takes a colour, or `color`, `fill`, `width`, `line`, `size`, `length`, `label`, `write`, `position`,
  `shift`... See [Style](#style-the-look-of-every-element).
- **Names in this scene:** `particle`, `gun`, `trajectory`, `velocity`, `force`, `electric_field`, `field_lines`, `plates`,
  `signs`, `axis`, `tangent`, `exit_angle`, `exit_deflection`, `screen`, `screen_name`, `impact`, `dimensions`,
  `extension_lines`, `axes`, and every symbol written: `F`, `E`, `S`, `O`, `d`, `L`, `D`, `Y`, `y_S`, `alpha`, `U`, `U_0`.
- **Scenes:** `deflection`, `magnetic`, `spectrograph`, `velocity_selector`, `cyclotron`, `hall`. A particle is a name
  (`electron`, `proton`, `alpha`...) or a charge and a mass.
- **Checked:** a particle that meets a plate stops there; a speed above a tenth of that of light is reported.
- **Facts:** speed, energy, acceleration, deflections, angles, radius, period, impacts of isotopes, selected speed,
  cyclotron frequency and energy, Hall voltage and carrier density.


### `magnetic_field`: magnetic fields of currents and magnets

<p align="center">
  <img src="docs/gallery/magnetic_field/complete.png" alt="Magnetic field of two parallel wires that attract each other" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "statement": false, "results": true, "width": 13, "digits": 3, "language": "en",
  "scene": {
    "type": "wires",
    "wires": [{"at": [-2, 0], "current": 5, "direction": "out"}, {"at": [2, 0], "current": 5}],
    "lines": 6, "length_unit": "cm",
    "show": {"field_lines": true, "contributions": true, "forces": true, "currents": true}
  },
  "style": {
    "field_lines": {"color": "teal", "width": 0.9},
    "wires": {"fill": "orange!40", "size": 1.3},
    "F_1": {"color": "blue", "width": 2},
    "F_2": {"color": "blue", "width": 2},
    "wire_names": {"color": "red!80!black"},
    "I_2": {"label": "I'"},
    "frame": {"color": "gray!50", "line": "dashed"},
    "results": {"color": "blue"}
  }
}
```

</details>

**Required:** the `scene` with its `type` and its data (here the `wires`, each with its place `at` and its `current`).
Everything else has a default.

- **Direction and place:** each wire has its `direction` (`out` or `in`); the lines turn and the forces attract or
  repel accordingly. `coil_direction` turns a coil.
- **Show or hide:** `show` turns off the lines, the forces or the currents; `"F_2": false`, `"data": false` or
  `"wire_names": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `magnetic_field`, `arrows`, `field_lines`, `frame`, `symbols`, `current`, `wires`, `wire_1`, `wire_2`,
  `vectors`, `force`, `F_1`, `F_2`, `wire_names`, `I_1`, `I_2`, `data`, `d`, `results`, `F_1/L`, `F_2/L`.
- Scenes: `wires`, `coils`, `magnets`, `compass`. The field of coils is exact, off the axis too (elliptic integrals);
  the poles of magnets are a model that gives the shape of the lines.
- A long solenoid follows the school formula `mu0 N I / L`, a short one the formula with its radius; `formula` chooses
  (`"long"` or `"exact"`), and the results show the one used.
- **Facts:** field at each point with the part of each wire, force between wires, field at the centre of a coil beside
  the long-solenoid formula, north face, inductance, deviation of the compass.

### `laplace_force`: the force of a magnetic field on a current

<p align="center">
  <img src="docs/gallery/laplace_force/complete.png" alt="Rod pushed along two rails by the Laplace force, with a friction force" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "A rod pushed along two rails",
  "scene": {
    "type": "rails",
    "current": "5 A",
    "field": "0.2 T",
    "length": 20,
    "distance": 10,
    "length_unit": "cm",
    "mass": "20 g",
    "friction": "0.05 N",
    "direction": "out",
    "force_direction": "right",
    "orientation": "horizontal",
    "generator_side": "left",
    "rod_position": "middle"
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 13,
  "language": "en",
  "style": {
    "force": {"color": "blue", "width": 2, "length": 2, "head": 1.2, "position": "above"},
    "F": {"label": "F_L"},
    "friction": {"color": "brown", "length": 0.9},
    "current": {"color": "red!80!black"},
    "magnetic_field": {"color": "teal"},
    "field_symbols": {"show": true, "spacing": 0.85, "size": 1},
    "background": {"fill": "teal!6"},
    "rod": {"fill": "orange!45", "width": 0.8},
    "rails": {"color": "black", "width": 1.6},
    "generator": true,
    "final_position": {"color": "gray", "line": "dashed"},
    "dimensions": {"color": "gray!60!black", "write": "both"},
    "text": {"size": 9, "font": "serif"},
    "results": ["F", "a", "v"]
  }
}
```

</details>

**Required:** the `scene` with its `type` and the data of the exercise (here the current, the field and the length).
Everything else has a default: write only what you want to change.

- **Direction:** give `force_direction` and the current follows, or `current_direction` and the force follows, for a field
  `out` or `in`. `orientation` stands the rails upright, `generator_side` and `rod_position` place the rest.
- **Show or hide:** `false` on any name hides it (`"generator": false`, `"current": false`, `"text": false`).
- **Look:** each name takes a colour, or `color`, `fill`, `width`, `line`, `size`, `length`, `label`, `write`, `position`,
  `shift`... See [Style](#style-the-look-of-every-element).
- **Names in this scene:** `rails`, `rod`, `generator`, `current`, `current_arrows`, `force`, `friction`, `magnetic_field`,
  `field_symbols`, `background`, `application_point`, `final_position`, `dimensions`, and every symbol written: `F`, `f`,
  `I`, `B`, `E`, `L`, `x`, `m`.
- **Scenes:** `rails`, `inclined_rails`, `hanging_rod`, `pivoted_rod`, `barlow_wheel`, `coil`, `balance`,
  `parallel_conductors`. Directions follow from I L x B.
- **Checked:** in an equilibrium, leave out the datum to find: it is computed. When all are given and disagree, an error
  says so.
- **Facts:** force and direction, acceleration, speed, work, angle, reaction, tension, moments, power, deviation.


### `induction`: electromagnetic induction

<p align="center">
  <img src="docs/gallery/induction/complete.png" alt="Rod moving on rails in a magnetic field, with the induced current and the braking force" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "statement": false, "results": true, "width": 13, "digits": 3, "language": "en",
  "scene": {
    "type": "moving_rod", "field": 0.5, "length": 20, "length_unit": "cm", "speed": 4,
    "resistance": 0.8, "direction": "in", "motion": "right", "open_circuit": false
  },
  "style": {
    "rod": {"fill": "orange!50", "width": 0.8},
    "rails": {"width": 1.6},
    "v": {"color": "green!50!black", "width": 2, "length": 1.8},
    "F_L": {"color": "blue", "width": 2, "label": "F"},
    "I": {"color": "red!80!black"},
    "field_symbols": {"color": "teal", "spacing": 1},
    "background": {"fill": "teal!5"},
    "resistor": {"fill": "yellow!40"},
    "results": ["e", "I", "F_L"]
  }
}
```

</details>

**Required:** the `scene` with its `type` and its data (here `field`, `length` and `speed`). Everything else has a
default.

- **Direction and place:** `direction` sends the field `out` or `in`, `motion` moves the rod `left` or `right`; the
  current and the force follow from Lenz's law.
- **Show or hide:** `"F_L": false` hides the force, `"field_symbols": false` the crosses, `"resistor": false` one
  part, `"results": ["e", "I"]` keeps two results.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `background`, `rails`, `wires`, `components`, `resistor`, `R`, `rod`, `vectors`, `velocity`, `motion`,
  `v`, `arrows`, `current`, `current_arrows`, `I`, `force`, `F_L`, `magnetic_field`, `B`, `dimensions`, `L`,
  `field_symbols`, `results`, `e`, `P`.
- Scenes: `moving_rod`, `magnet_coil`, `moving_loop`, `rotating_coil`, `changing_field`, `self_induction`,
  `transformer`. Signals are drawn against time from e = -dPhi/dt; in a statement their axes stay empty.
- **Checked:** times that increase, turns and voltages of a transformer that agree.
- **Facts:** flux, emf, current and its direction, braking force, limit speed, peak and RMS values, induced faces,
  ratio, powers.

### `ac_circuit`: alternating current

<p align="center">
  <img src="docs/gallery/ac_circuit/complete.png" alt="Voltage phasors of a series RLC circuit, with the phase angle" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "statement": false, "results": true, "width": 13, "digits": 3, "language": "en",
  "scene": {
    "resistance": 60, "inductance": 0.4, "coil_resistance": 0, "capacitance": 4e-05,
    "voltage": 120, "type": "phasors", "frequency": 50, "association": "series",
    "scale": "voltages"
  },
  "style": {
    "U_R": {"color": "orange!85!black", "width": 2},
    "U_L": {"color": "blue", "width": 2},
    "U_C": {"color": "green!50!black", "width": 2},
    "U": {"color": "red!80!black", "width": 2.4, "head": 1.2},
    "I": {"color": "gray", "length": 3},
    "varphi": {"fill": "yellow!40", "label_size": 12},
    "reference_axis": {"line": "dashed"},
    "results": ["Z", "varphi", "I"]
  }
}
```

</details>

**Required:** the `scene` with its `type`, and the data of the circuit (here `resistance`, `inductance`,
`capacitance`, `voltage` and `frequency`). Everything else has a default.

- **Direction and place:** `scale` sets what the arrows stand for (`voltages` or `impedances`), `association` puts the
  parts in series or in parallel, and the phasors turn as they should.
- **Show or hide:** `"data": false` takes the data off, `"results": ["varphi"]` keeps one result, `"values": false`
  leaves the symbols only.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `reference_axis`, `I`, `vectors`, `second`, `U_R`, `magnetic_field`, `U_L`, `electric_field`, `U_C`,
  `path`, `U`, `angles`, `varphi`, `points`, `O`, `data`, `R`, `L`, `C`, `f`, `results`, `Z`.
- Scenes: `phasors`, `signals`, `resonance`, `power`, `three_phase`. `voltage` and `current` are RMS values.
- In series the current is the reference, in parallel the voltage; a real coil has its `coil_resistance`.
- **Checked:** the values each scene needs; the error names the missing one.
- **Facts:** impedance, reactances, current, phase, powers, time shift, resonance frequency, bandwidth, quality
  factor, capacitor that corrects a power factor, line and phase values.

### `transient`: RC, RL and RLC circuits

<p align="center">
  <img src="docs/gallery/transient/complete.png" alt="Charge of a capacitor: the circuit, the voltage and the current" height="220">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "statement": false, "results": true, "width": 13, "digits": 3, "language": "en",
  "scene": {
    "type": "rc", "process": "charge", "emf": 12, "resistance": 10000, "capacitance": 0.0001,
    "curves": ["u_C", "i"], "view": "both",
    "show": {"tangent": true, "marks": true, "circuit": true}
  },
  "style": {
    "curve_u_c": {"color": "blue!80!black", "width": 1.8},
    "curve_i": {"color": "red!80!black", "width": 1.8},
    "tangent": {"color": "orange!90!black", "line": "dashed"},
    "guides": {"color": "gray", "line": "dotted"},
    "tau": {"color": "black", "label_size": 12},
    "grid": true,
    "C": {"color": "blue!80!black"},
    "R": {"fill": "yellow!40"},
    "generator": {"color": "green!45!black"},
    "results": ["tau", "I_0"]
  }
}
```

</details>

**Required:** the `scene` with its `type` and its data (here `emf`, `resistance` and `capacitance`). Everything else
has a default.

- **Direction and place:** `process` is the `charge` or the `discharge`; `view` draws the circuit, the graph or both.
- **Show or hide:** `show` turns off the tangent, the marks or the circuit; `"tau": false`, `"curve_i": false` hides
  one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `circuit`, `wires`, `components`, `generator`, `limit`, `E`, `resistor`, `R`, `capacitor`, `C`, `arrows`,
  `current`, `axis_names`, `y_axis_name`, `grid`, `ticks`, `x_axis_name`, `curves`, `curve_u_c`, `guides`, `tangent`,
  `points`, `marks`, `tau`, `curve_i`, `results`... `rockcompass elements transient` lists them all.
- Scenes: `rc`, `rl`, `rlc`. The circuit is drawn beside the curves, or above them on a narrow page.
- The tangent at the origin, the 63 % mark, the envelope and the pseudo-period can each be switched off with `show`.
- In a statement the axes are empty, without a scale that would give the answer away.
- **Facts:** time constant, half-life, largest current, charge and energy, periods, critical resistance, regime,
  logarithmic decrement.

### `oscilloscope`: the screen of an oscilloscope

<p align="center">
  <img src="docs/gallery/oscilloscope/complete.png" alt="Two sine signals on the screen of an oscilloscope, with their time shift" height="280">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "statement": false, "results": true, "width": 9, "digits": 3, "language": "en",
  "channels": [
    {
      "shape": "sine", "amplitude": 6, "volts_per_div": 2, "offset": 0, "phase": 0,
      "position": 0, "label": "u"
    },
    {"amplitude": 4, "volts_per_div": 2, "phase": -45, "label": "u_C"}
  ],
  "frequency": 250, "time_per_div": 0.0005, "mode": "time",
  "show": {"trace": true, "settings": true, "measures": true, "names": true},
  "style": {
    "screen": {"fill": "cyan!8"},
    "signal_1": {"color": "blue!80!black", "width": 2},
    "signal_2": {"color": "orange!90!black", "width": 2},
    "grid": {"color": "cyan!50!gray"},
    "axes": {"color": "gray"},
    "Delta_t": {"color": "red!80!black"},
    "U_m": {"color": "blue!80!black"},
    "settings": {"size": 8}, "results": ["T", "f", "varphi"]
  }
}
```

</details>

**Required:** `channels`, each with its `shape` and its `amplitude`, or the measured divisions. Everything else has a
default.

- **Direction and place:** `position` moves a trace up or down on the screen, `phase` moves it in time (a delay when
  it is negative).
- **Show or hide:** `show` turns off the traces, the settings, the measures or the names; `"Delta_t": false`,
  `"grid": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `background`, `screen`, `grid`, `axes`, `graduations`, `frame`, `curves`, `signals`, `path`, `signal_1`,
  `second`, `signal_2`, `dimensions`, `measures`, `U_m`, `extension_lines`, `Delta_t`, `channel_names`, `name_1`,
  `Y_1`, `name_2`, `Y_2`, `settings`, `results`, `T`, `f`... `rockcompass elements oscilloscope` lists them all.
- Signals are given in volts and hertz, or as read on the screen, in divisions. A setting left out is chosen in
  the 1, 2, 5 series.
- `mode: "xy"` draws channel 2 against channel 1.
- **Facts:** peak, peak-to-peak, mean and RMS values, period and frequency, time shift and phase, and a note when a
  signal leaves the screen.

### `dipole_characteristic`: characteristics and operating points

<p align="center">
  <img src="docs/gallery/dipole_characteristic/complete.png" alt="Characteristics of a generator, an LED and a resistor, with the operating point" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "statement": false, "results": true, "width": 11, "digits": 3, "language": "en",
  "dipoles": [
    {"kind": "generator", "resistance": 5, "emf": 5, "label": "G"},
    {"kind": "led", "resistance": 10, "threshold": 1.8, "label": "\\text{LED}"},
    {"kind": "resistor", "resistance": 100, "label": "R"}
  ],
  "axes": "I(U)", "series": "R + \\text{LED}", "voltage_range": [0, 6],
  "current_range": [0, 0.05],
  "show": {"curves": true, "operating_point": true, "intercepts": true, "grid": true},
  "style": {
    "G": {"color": "blue!80!black", "width": 1.8},
    "LED": {"color": "red!80!black", "width": 1.8, "label": "LED"},
    "R": {"color": "gray", "line": "dashed"},
    "R+LED": {"color": "orange!90!black", "width": 1.8},
    "P": {"color": "black", "fill": "yellow", "size": 1.6},
    "guides": {"line": "dotted"}, "grid": {"color": "gray!30"}, "results": ["U_P", "I_P"]
  }
}
```

</details>

**Required:** `dipoles`, each with its `kind` and its data, or its measured points. Everything else has a default.

- **Direction and place:** `axes` puts the voltage or the current across (`I(U)` or `U(I)`), `series` adds two
  dipoles.
- **Show or hide:** `show` turns off the curves, the operating point, the intercepts or the grid; `"R": false` hides a
  curve, `"guides": false` the dashed lines.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `grid`, `axes`, `ticks`, `axis_names`, `x_axis_name`, `U`, `y_axis_name`, `I`, `dipole_1`, `curves`,
  `curve_names`, `G`, `dipole_2`, `LED`, `dipole_3`, `R`, `series`, `R+LED`, `points`, `intercepts`, `E`, `guides`,
  `operating_point`, `P`, `tick_labels`, `results`... `rockcompass elements dipole_characteristic` lists them all.
- `axes` puts the current or the voltage on the vertical axis; `series` adds receivers in series.
- `measured` with `fit: true` draws the least squares line and gives R, or E and r.
- **Facts:** short-circuit current, fitted values with R2, resistance of a lamp at each point, voltage, current and
  power at each operating point.

### `graph`: graphs

<p align="center">
  <img src="docs/gallery/graph/complete.png" alt="Weighted directed graph with coloured vertices and a red path" height="220">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "nodes": [
    {"id": "a", "label": "a", "x": 0, "y": 2},
    {"id": "b", "label": "b", "x": 2, "y": 3.5},
    {"id": "c", "label": "c", "x": 5, "y": 3.5},
    {"id": "d", "label": "d", "x": 2.5, "y": 2},
    {"id": "e", "label": "e", "x": 1.5, "y": 0},
    {"id": "f", "label": "f", "x": 4, "y": 0},
    {"id": "g", "label": "g", "x": 6, "y": 0.5},
    {"id": "h", "label": "h", "x": 6, "y": 2.5}
  ],
  "edges": [
    {"source": "a", "target": "b", "weight": "8", "directed": true},
    {"source": "a", "target": "d", "weight": "3"},
    {"source": "a", "target": "e", "weight": "2"},
    {"source": "b", "target": "d", "weight": "1"},
    {"source": "c", "target": "b", "weight": "1", "style_options": "bend right=15"},
    {"source": "d", "target": "c", "weight": "3"},
    {"source": "d", "target": "f", "weight": "2"},
    {"source": "f", "target": "e", "weight": "7", "style_options": "bend left=15"},
    {"source": "f", "target": "g", "weight": "1"},
    {"source": "f", "target": "h", "weight": "3"},
    {"source": "h", "target": "c", "weight": "5"},
    {"source": "g", "target": "h", "weight": "1"}
  ],
  "style": {
    "preset": "Normal",
    "vertices": {"fill": "cyan!15", "color": "cyan!50!black"},
    "a": {"fill": "green!35"},
    "h": {"fill": "red!30", "label": "H"},
    "edges": {"color": "gray!60!black"},
    "edge_a_d": {"color": "red!80!black", "width": 2},
    "edge_d_f": {"color": "red!80!black", "width": 2},
    "edge_f_h": {"color": "red!80!black", "width": 2}
  }
}
```

</details>

**Required:** `nodes` and `edges`. Without `x` and `y`, the vertices are placed for you. Everything else has a
default.

- **Direction and place:** `directed` puts an arrow from `source` to `target`; `style_options` bends an edge
  (`bend left=15`).
- **Show or hide:** `"weights": false` hides the weights, `"edge_a_b": false` one edge, `"h": false` one vertex.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `vertices`, `a`, `b`, `c`, `d`, `e`, `f`, `g`, `h`, `edges`, `edge_a_b`, `edge_a_d`, `edge_a_e`,
  `edge_b_d`, `edge_c_b`, `edge_d_c`, `edge_d_f`, `edge_f_e`, `edge_f_g`, `edge_f_h`, `edge_h_c`, `edge_g_h`,
  `weights`.
- Three looks: `Normal`, `Art` and `Shade`. Edges may be directed or not, weighted or not,
  and take any TikZ option such as `bend left=20`.
- **Checked:** vertex ids are unique and every edge joins two existing vertices.
- **Facts:** `vertices`, `edges`, `directed`, `degree` (or `out_degree` and `in_degree`),
  `total_weight`.

### `school_map`: outline maps for geography

<p align="center">
  <img src="docs/gallery/school_map/complete.png" alt="Map of Cameroon with its rivers in blue and its cities" height="400">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "map": "cameroon", "title": "Main cities and rivers of Cameroon",
  "cities": [
    {"place": "Yaoundé"},
    {"place": "Douala"},
    {"place": "Garoua"},
    {"place": "Maroua"},
    {"place": "Bamenda"},
    {"place": "Bafoussam"},
    {"place": "Ngaoundéré"},
    {"place": "Bertoua"},
    {"place": "Ebolowa"},
    {"place": "Buea"},
    {"place": "Kribi"}
  ],
  "statement": false,
  "show": {
    "borders": true, "place_names": false, "rivers": true, "lakes": true, "graticule": true,
    "legend": true
  },
  "width": 11,
  "style": {
    "preset": "blank", "land": {"fill": "yellow!12"}, "sea": {"fill": "cyan!20"},
    "context": {"fill": "gray!12"},
    "rivers": {"color": "blue!70", "width": 0.9},
    "sanaga": {"width": 2},
    "cities": {"fill": "red!70", "size": 1.2},
    "capitals": {"fill": "black"},
    "douala": {"fill": "orange", "size": 1.6},
    "graticule": {"color": "gray!40"},
    "source": false,
    "title": {"size": 12, "bold": true}
  }
}
```

</details>

**Required:** nothing: `map` is the `world`, `africa` or `cameroon`. Places go in `cities`, `highlights` and `labels`.
Everything else has a default.

- **Direction and place:** `region` or `bounds` frames a part of the map; `position` places the name of a city around
  its dot.
- **Show or hide:** `show` turns off the rivers, the lakes, the borders, the graticule or the names; `"kribi": false`
  hides one city, `"sanaga": false` one river.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `sea`, `context`, `republic_of_the_congo`, `democratic_republic_of_the_congo`, `lakes`, `rivers`,
  `areas`, `land`, `borders`, `sanaga`, `graticule`, `cities`, `capitals`, `yaounde`, `douala`, `garoua`, `maroua`,
  `bamenda`, `bafoussam`, `ngaoundere`, `bertoua`, `ebolowa`, `buea`, `kribi`, `title`, `source`...
  `rockcompass elements school_map` lists them all.
- Three base maps: the world (Equal Earth projection), Africa and the ten regions of
  Cameroon (Lambert azimuthal equal-area), as vector outlines from
  [Natural Earth](https://www.naturalearthdata.com), which is in the public domain.
- Places by English or French name or ISO code: countries, Cameroon regions, rivers,
  lakes, capitals and cities, or any point by longitude and latitude.
- Numbered or lettered places to locate: inside the place, or outside with a leader line
  when it is small; `"statement": true` leaves blank lines in the legend, the solution
  names them.
- Highlighted countries in colour, place names, rivers and lakes, graticule with degrees,
  north arrow and a scale bar computed in km; a `blank` style for printing.
- **Facts:** the scale (`km_per_cm`, `1:...`), the numbered places with their names, the
  cities with their coordinates and the great-circle distances between them.

### `stereonet`: stereographic projection for structural geology

<p align="center">
  <img src="docs/gallery/stereonet/complete.png" alt="Schmidt net with a bedding plane, two faults, their intersections and a line" height="300">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Bedding and two faults", "net": "schmidt", "hemisphere": "lower",
  "notation": "dip_direction/dip",
  "planes": [
    {"dip_direction": 120, "dip": 30, "label": "S0"},
    {"dip_direction": 240, "dip": 60, "label": "F1"},
    {"dip_direction": 10, "dip": 75, "label": "F2", "draw": "both"}
  ],
  "lines": [{"trend": 300, "plunge": 20, "label": "L1"}],
  "plane_style": "great_circle", "intersections": true, "statement": false, "grid_step": 10,
  "radius": 4.5,
  "show": {
    "grid": true, "labels": true, "ticks": true, "azimuths": false, "table": true,
    "legend": true, "center": true
  },
  "style": {
    "S_0": {"color": "green!50!black", "width": 2},
    "F_1": {"color": "red!80!black", "width": 1.6},
    "F_2": {"color": "orange!90!black", "width": 1.6, "line": "dashed"},
    "intersections": {"color": "black", "size": 1.3},
    "L_1": {"color": "blue", "size": 1.4},
    "grid": {"color": "gray!30"}, "outer_circle": {"width": 1.6}, "north": {"bold": true},
    "title": {"size": 12, "bold": true}
  }
}
```

</details>

**Required:** nothing but what you plot: `planes`, `lines`, `poles` or measurements. Everything else has a default.

- **Direction and place:** each plane has its `dip_direction` and `dip`, or its `strike`, as `notation` says;
  `hemisphere` is the lower or the upper one.
- **Show or hide:** `show` turns off the grid, the ticks, the names, the table or the legend; `"F_2": false`,
  `"intersections": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `grid`, `ticks`, `azimuths`, `north`, `center`, `planes`, `S_0`, `F_1`, `F_2`, `great_circles`, `labels`,
  `poles`, `measured_lines`, `L_1`, `intersections`, `I_1`, `I_2`, `I_3`, `outer_circle`, `label_s0`, `label_f1`,
  `net_name`, `table`, `title`... `rockcompass elements stereonet` lists them all.
- Schmidt (equal-area) or Wulff (equal-angle) net, lower or upper hemisphere, with its
  grid every 10, 5 or 2 degrees.
- Planes as `"120/30"` (dip direction/dip), `"030/30"` with the right-hand rule, or
  `"N30E/40SE"`; lines as trend/plunge. Planes drawn as great circles, poles or both.
- Computed: poles, lines of intersection and angles between planes, the mean of a set
  with Fisher `k` and the 95 % cone, the best-fit girdle and its axis (the fold axis of a
  pi diagram), and density contours by the exponential Kamb method.
- `"statement": true` leaves the net empty with the measurements to plot and blanks for
  the results.
- **Facts:** planes with their poles, intersections, and for each set the mean,
  eigenvalues, Woodcock shape, girdle, contour levels and density maximum.

### `rose_diagram`: roses of directions

<p align="center">
  <img src="docs/gallery/rose_diagram/complete.png" alt="Rose of the directions of palaeocurrents with its mean direction" height="300">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Palaeocurrents from cross-bedding",
  "values": [
    252, 281, 227, 275, 244, 243, 297, 254, 249, 268, 278, 249, 265, 226, 241, 239, 217, 212, 209, 244,
    246, 242, 252, 217, 248, 256, 269, 229, 240, 200, 237, 195, 215, 278, 195, 270, 258, 242, 261, 263,
    276, 244, 235, 235, 225, 249, 230, 277
  ],
  "label": "Current directions", "axial": false, "bin_width": 30, "scale": "area",
  "unit": "count", "color": "orange", "statement": false, "radius": 4,
  "show": {"circles": true, "spokes": true, "azimuths": true, "mean": true, "table": true, "values": true},
  "style": {
    "petals": {"fill": "teal!35", "color": "teal!60!black"},
    "modal_class": {"fill": "orange!70"},
    "mean": {"color": "red!80!black", "width": 2},
    "circles": {"color": "gray!50", "line": "dotted"},
    "spokes": {"color": "gray!30"}, "values": {"size": 8},
    "north": {"bold": true, "size": 11},
    "title": {"size": 12, "bold": true}
  }
}
```

</details>

**Required:** `values`, the azimuths in degrees (or the counts of each class). Everything else has a default.

- **Direction and place:** north is up and azimuths turn clockwise; `axial` draws each direction on both sides.
- **Show or hide:** `show` turns off the circles, the spokes, the azimuths, the mean or the table;
  `"petal_240": false` hides one class.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `spokes`, `circles`, `petals`, `petal_180`, `value_180`, `petal_210`, `value_210`, `modal_class`,
  `table`, `mean`, `outer_circle`, `ticks`, `azimuths`, `azimuth_30`, `azimuth_60`, `north`, `circle_labels`,
  `measurements`, `class_width`, `scale`, `resultant`, `title`... `rockcompass elements rose_diagram` lists them all.
- Axes (strikes, symmetric rose over 0 to 180) or oriented directions over 360 degrees.
- Classes of 5 to 45 degrees, optional weights such as fracture lengths, petals linear
  or equal-area, scale in counts or percent with round circles.
- **Facts:** the count and percentage of every class, the modal class, the mean
  direction (doubled angles for axes) and the mean resultant length.

### `ternary`: ternary diagrams and classification triangles

<p align="center">
  <img src="docs/gallery/ternary/complete.png" alt="QAPF diagram of a granitoid suite with coloured fields and named points" height="380">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Modal compositions of a granitoid suite",
  "template": "qapf_plutonic",
  "points": [
    {"values": [34, 38, 28, 0], "label": "G1", "position": "above left"},
    {"values": [28, 22, 50, 0], "label": "G2", "position": "above right"},
    {"values": [24, 9, 67, 0], "label": "G3", "position": "above left"},
    {"values": [26, 2, 72, 0], "label": "T1", "position": "above right"},
    {"values": [12, 40, 48, 0], "label": "M1", "position": "above right"},
    {"values": [3, 6, 91, 0], "label": "D1", "position": "above left"},
    {"values": [2, 78, 20, 0], "label": "S1", "position": "above left"},
    {"values": [0, 55, 10, 35], "label": "N1", "position": "above right"}
  ],
  "connect": false, "color": "red", "marker": "dot", "statement": false,
  "show": {"fields": true, "field_labels": "auto", "fill": true, "table": true, "point_labels": true},
  "style": {
    "granodiorite": {"fill": "orange!45"},
    "monzogranite": {"fill": "red!25"},
    "tonalite": {"fill": "yellow!50"},
    "boundaries": {"color": "gray!70!black"},
    "points": {"color": "blue!80!black", "size": 1.4},
    "T_1": {"color": "red!80!black"},
    "point_labels": {"bold": true}, "apices": {"size": 13}, "frame": {"width": 1.6},
    "title": {"size": 12, "bold": true}
  }
}
```

</details>

**Required:** `template` or `apices`, and `points` with their `values`. Everything else has a default.

- **Direction and place:** `position` moves the name of a point; `connect` joins the points in the order of the list.
- **Show or hide:** `show` turns off the names of the fields, the table or the names of the points;
  `"foidolite": false`, `"S_1": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `field_labels`, `key`, `field_fills`, `fields`, `quartzolite`, `quartz_rich_granitoid`,
  `alkali_feldspar_granite`, `syenogranite`, `monzogranite`, `granodiorite`, `tonalite`,
  `quartz_alkali_feldspar_syenite`, `quartz_syenite`, `quartz_monzonite`, `quartz_monzodiorite_quartz_monzogabbro`,
  `quartz_diorite_quartz_gabbro_quartz_anorthosite`, `alkali_feldspar_syenite`, `syenite`, `monzonite`,
  `monzodiorite_monzogabbro`, `diorite_gabbro_anorthosite`, `foid_bearing_alkali_feldspar_syenite`,
  `foid_bearing_syenite`, `foid_bearing_monzonite`, `foid_bearing_monzodiorite_monzogabbro`,
  `foid_bearing_diorite_gabbro_anorthosite`... `rockcompass elements ternary` lists them all.
- Templates: the QAPF double triangle of Streckeisen for plutonic and volcanic rocks
  (IUGS field numbers and names), Folk's classification of sandstones, Shepard's
  sand-silt-clay triangle, the USDA soil texture triangle, or any three components
  (`"apices": ["SiO2", "CaO", "Al2O3"]`) with fields of your own.
- Points as named components (`{"sand": 40, "silt": 40, "clay": 20}`), lists or
  `"20/40/40"`, in any amounts: they are normalised to 100 %. Each point is placed and
  its field is named in the table.
- Tie-lines, trends joined by arrows, grid and percentages along the edges, formulas
  written with subscripts.
- `"statement": true` draws the diagram and the compositions with blanks for the names;
  the student plots and names the points.
- **Facts:** the normalised composition of each point, its field (number and name),
  the ratio P / (A + P) on QAPF, and the points that fall in no field.

### `stratigraphic_log`: sedimentary logs and stratigraphic columns

<p align="center">
  <img src="docs/gallery/stratigraphic_log/complete.png" alt="Stratigraphic column of a rift basin with its ages, series and formations" height="420">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Synthetic stratigraphic column of a rift basin",
  "location": "Formation thicknesses in metres (teaching example)",
  "layers": [
    {
      "thickness": 300, "lithology": "basement", "mix": "mixed", "name": "Basement",
      "system": "Precambrian"
    },
    {
      "thickness": 450, "lithology": "conglomerate", "secondary": "sandstone",
      "mix": "interbedded", "beds": 6, "base_contact": "unconformity", "system": "Cretaceous",
      "series": "Lower Cretaceous", "formation": "Lower Clastics", "age_base": 130
    },
    {
      "thickness": 250, "lithology": "halite", "secondary": "anhydrite", "mix": "interbedded",
      "system": "Cretaceous", "series": "Lower Cretaceous", "formation": "Salt",
      "age_top": 112
    },
    {
      "thickness": 600, "lithology": "limestone", "secondary": "marl", "mix": "interbedded",
      "system": "Cretaceous", "series": "Upper Cretaceous", "formation": "Platform"
    },
    {
      "thickness": 0, "lithology": "covered", "mix": "mixed", "age_base": 66, "age_top": 56,
      "hiatus": true, "label": "Paleocene missing"
    },
    {
      "thickness": 500, "lithology": "shale", "base_contact": "unconformity",
      "system": "Paleogene", "series": "Eocene", "formation": "Marine Shales", "age_base": 56
    },
    {
      "thickness": 350, "lithology": "sandstone", "system": "Neogene", "series": "Miocene",
      "formation": "Deltaic Sands"
    },
    {"thickness": 150, "lithology": "sand", "system": "Quaternary", "formation": "Recent"}
  ],
  "order": "bottom_up", "unit": "m", "axis": "height", "origin": 0, "symbols": "usgs",
  "colors": true, "language": "en", "grain_scale": "none", "statement": false, "height": 16,
  "column_width": 3, "description_width": 5.5, "curve_width": 2.6, "min_thickness": 0.12,
  "show": {
    "chronostratigraphy": true, "lithostratigraphy": true, "axis": true, "grain_axis": true,
    "structures": false, "description": false, "facies": true, "environment": true,
    "legend": true, "names": true, "headers": true, "thickness": false, "color": true,
    "ages": true
  },
  "style": {
    "limestone": {"fill": "cyan!35"},
    "sandstone": {"fill": "yellow!50"},
    "shale": {"fill": "green!25"}, "basement": {"fill": "red!25"},
    "unconformity": {"color": "red!80!black", "width": 1.8},
    "outline": {"width": 1.4},
    "ages": {"color": "blue!80!black"},
    "formation": {"fill": "gray!8"},
    "headers": {"bold": true},
    "title": {"size": 13, "bold": true}
  }
}
```

</details>

**Required:** `layers`, each with its `thickness` and its `lithology`. Everything else has a default.

- **Direction and place:** `order` reads the list from the bottom or from the top, `axis` counts heights or depths.
- **Show or hide:** `show` turns off the ages, the names, the legend, the headers or the colours; `"series": false`,
  `"layer_3": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `ages`, `chronostratigraphy`, `lithostratigraphy`, `axis`, `names`, `structures`, `facies`, `system`,
  `headers`, `series`, `formation`, `layers`, `legend`, `basement`, `conglomerate`, `layer_2`, `sandstone`, `halite`,
  `layer_3`, `limestone`, `shale`, `sand`, `outline`, `contacts`, `unconformity`, `title`...
  `rockcompass elements stratigraphic_log` lists them all.
- Layers from the base to the top (or `"order": "top_down"` for a well), in m, cm, km
  or ft, with a height or a depth scale from any origin.
- The width of each layer follows its grain size, on the clastic scale (clay to
  boulder), the Dunham scale for carbonates, both, or none for a plain stratigraphic
  column. `grain_top` draws a graded bed with a sloping side.
- About fifty lithologies with USGS (FGDC) or francophone patterns, simplified;
  mixed (`"limestone+shale"`) and interbedded (`"sandstone/shale"`) layers, lenses and
  nodules; French names accepted (`gres`, `calcaire`, `marne`...).
- Contacts: sharp, gradational, erosional, unconformity, fault, uncertain; hiatuses with
  the missing time.
- Margins built from the data: ages in Ma, system, series and stage in ICS colours,
  formation and member, samples and marks, bed numbers, trends (fining, coarsening,
  deepening, transgressive...), 32 structures and 28 fossils as symbols, up to four
  curves (gamma ray, isotopes...), facies, environment and description, then an
  automatic legend. Headers and legend in English or French.
- `"statement": true` leaves the lithology, grain sizes, structures, trends and legend
  blank (or the columns you list in `blank`) for the student to draw or interpret.
- **Facts:** thickness and share of each lithology, sand share and sand-to-shale ratio,
  carbonate share, exposed share, surfaces, hiatuses and missing time, graded beds and
  fining- or coarsening-upward sequences, extent of each stage, formation, facies and
  environment, and sedimentation rates when ages are given.

### `cross_section`: topographic profiles and geological cross-sections

<p align="center">
  <img src="docs/gallery/cross_section/complete.png" alt="Geological cross-section of a graben, with its own colours and thick red faults" height="260">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "A graben between two normal faults", "start_label": "A", "end_label": "A'",
  "distance_unit": "m", "elevation_unit": "m",
  "profile": [
    {"x": 0, "z": 520},
    {"x": 400, "z": 530},
    {"x": 800, "z": 545},
    {"x": 1200, "z": 520},
    {"x": 1600, "z": 470},
    {"x": 2000, "z": 450},
    {"x": 2400, "z": 455},
    {"x": 2800, "z": 490},
    {"x": 3200, "z": 540},
    {"x": 3600, "z": 560},
    {"x": 4000, "z": 555}
  ],
  "azimuth": 90,
  "units": [
    {"name": "B", "lithology": "granite", "label": "Granite basement"},
    {"name": "S", "lithology": "sandstone", "label": "Sandstones", "thickness": 120},
    {"name": "C", "lithology": "claystone", "label": "Claystones", "thickness": 90},
    {"name": "L", "lithology": "limestone", "label": "Limestones", "thickness": 100},
    {"name": "Q", "lithology": "sand", "label": "Alluvium"}
  ],
  "units_order": "oldest_first",
  "contacts": [
    {"dip": 6, "dip_direction": 90, "x": 300, "base_of": "L"},
    {"dip": 6, "dip_direction": 90, "x": 3500, "base_of": "L"}
  ],
  "faults": [
    {"dip": 65, "dip_direction": 90, "x": 1150, "kind": "normal", "throw": 150, "label": "F1"},
    {"dip": 65, "dip_direction": 270, "x": 2900, "kind": "normal", "throw": 150, "label": "F2"}
  ],
  "wells": [{"x": 2000, "label": "Borehole S1"}],
  "width": 16, "symbols": "usgs", "language": "en", "colors": true, "statement": false,
  "show": {
    "grid": true, "slopes": false, "points": false, "legend": true, "scale_bar": true,
    "exaggeration": true, "surface_dips": true, "labels": true, "right_axis": true,
    "surface_geology": true
  },
  "style": {
    "preset": "smooth", "granite": {"fill": "red!25"},
    "sandstone": {"fill": "yellow!45"},
    "claystone": {"fill": "green!25"},
    "limestone": {"fill": "cyan!30"},
    "sand": {"fill": "orange!30"},
    "faults": {"color": "red!80!black", "width": 1.8},
    "F_1": {"label": "West fault"}, "topography": {"width": 1.6}, "wells": {"color": "blue"},
    "title": {"size": 13, "bold": true}
  }
}
```

</details>

**Required:** `profile`, the points of the ground (or a `dem`). The geology comes from `units` with their `contacts`,
`faults`, `intrusions` and `wells`. Everything else has a default.

- **Direction and place:** `azimuth` is the bearing of the line from left to right: every dip is projected on it. A
  fault dips towards its `dip_direction` and moves by its `kind` and its `throw`.
- **Show or hide:** `show` turns off the grid, the legend, the scale bar or the right axis; `"surface_dips": false` or
  `"wells": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `grid`, `units`, `granite`, `legend`, `B`, `sandstone`, `S`, `claystone`, `C`, `limestone`, `L`, `sand`,
  `Q`, `contacts`, `base_s`, `labels`, `faults`, `F_1`, `F_2`, `topography`, `wells`, `borehole_s1`, `axis`,
  `tick_labels`, `ends`, `title`... `rockcompass elements cross_section` lists them all.
- The tool goes as far as the inputs allow: a topographic profile from points read on
  a map or from a DEM (GeoTIFF, ESRI ASCII grid or an inline grid) sampled along a
  line; a geological cross-section when the units and their contacts are added; a
  whole section read from a vector geological map (GeoJSON, shapefile or GeoPackage,
  read in pure Python with no GDAL) with its faults and dip measurements.
- Distances in m, km or cm on the map with its scale; elevations in m or ft; round
  horizontal and vertical scales, vertical exaggeration chosen or given, scale bar,
  places (summits, villages, rivers, roads), profile points and slopes in per cent.
- Apparent dips computed from the true dips and the azimuth of the line; boundaries
  bent through their outcrops (smooth or chevron folds), similar folds for boundaries
  seen once, bases drawn from the thicknesses when they never crop out.
- Normal, reverse, thrust, vertical and unknown faults with their throw given or
  measured from the contacts; unconformities that cut the older boundaries; dykes and
  intrusive bodies; boreholes with the depth of every boundary they cross.
- USGS or francophone patterns from `stratigraphic_log`, axes, notes and legend in
  English or French.
- `"statement": true` leaves the section below the surface blank (outcrops and dips
  stay), or, for a profile, gives blank graph paper with the profile points on a strip.
- **Facts:** what each missing input would add; length, azimuth and direction; lowest
  and highest points, relief, true length, mean and steepest slopes, climb and descent;
  scales and exaggeration; outcrops; each contact with its true and apparent dip; each
  fault with its hanging wall, throw and downthrown side; true thicknesses measured
  between contacts; well tops; and warnings for data that contradict each other.

### `grain_size`: particle-size curves, the plasticity chart and soil classes

<p align="center">
  <img src="docs/gallery/grain_size/complete.png" alt="Grain-size curve of a sandy soil with its histogram, table and results" height="380">
</p>

<details>
<summary>Full JSON</summary>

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

</details>

**Required:** `samples`, each with its `sieves` (masses retained, or percentages) or its hydrometer points. Everything
else has a default.

- **Direction and place:** `direction` runs the sizes `increasing` or `decreasing` to the right, `standard` chooses
  the limits of the fractions.
- **Show or hide:** `show` turns off the points, the D values, the fractions, the table, the histogram or the results;
  `"D_30": false` hides one of them.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `plasticity_chart`, `grid`, `minor_grid`, `fractions`, `cobbles`, `coarse_gravel`, `medium_gravel`,
  `fine_gravel`, `coarse_sand`, `curves`, `soils`, `S_1`, `points`, `S1_points`, `d_values`, `histogram`, `axis`,
  `tick_labels`, `legend`, `bars`, `S1_bars`, `zones`, `title`, `results`, `table`, `headers`...
  `rockcompass elements grain_size` lists them all.
- One to six samples from the masses retained on each sieve (with the pan, the total
  and the washed masses) or from the percentages passing, with ASTM sieve names
  accepted, and hydrometer points below the finest sieve.
- Semi-logarithmic chart with sizes increasing or decreasing, the size classes of
  NF EN ISO 14688, ASTM or Wentworth along the top, ASTM sieve numbers, the percent
  retained on the right axis, a histogram of each interval and the sieve table.
- D10, D30 and D60 read on a monotone curve, and a box of results under the chart.
- The Casagrande chart with the A-line, the U-line and the CL-ML zone beside the
  curve as soon as limits are given, or alone when only the limits are known; labels
  and zones in English or French (LCPC names).
- `"statement": true` gives the sieve table with its masses and blank percentage
  columns, a blank chart and a blank plasticity chart.
- **Facts:** the sieve table and the mass loss; Dmax and D5 to D95; Cu, Cc and the
  grading; Trask sorting and Hazen permeability; fractions in three standards;
  Folk and Ward parameters and moments in phi; plasticity index, position on the
  chart, activity, consistency and liquidity indices; USCS symbol and group name,
  AASHTO group and group index, GTR class (A, B, C, D) with the candidate classes and
  the missing test when the data do not settle it.

### `punnett_square`: Punnett squares and genetic crosses

<p align="center">
  <img src="docs/gallery/punnett_square/complete.png" alt="Dihybrid cross of peas with a colour for each phenotype" height="300">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Dihybrid cross of peas (Mendel)", "parents": ["RrYy", "RrYy"],
  "genes": [
    {
      "symbol": "R", "name": "seed shape", "mode": "complete", "dominant": "round",
      "recessive": "wrinkled"
    },
    {"symbol": "Y", "name": "seed colour", "dominant": "yellow", "recessive": "green"}
  ],
  "merge_gametes": true, "statement": false,
  "show": {"gametes": true, "phenotypes": true, "colors": true, "ratios": true, "probabilities": false},
  "style": {
    "round_yellow": {"fill": "yellow!45"},
    "round_green": {"fill": "green!30"},
    "wrinkled_yellow": {"fill": "orange!30"},
    "wrinkled_green": {"fill": "teal!30"},
    "genotypes": {"bold": true},
    "phenotypes": {"size": 7, "italic": true, "color": "black"},
    "gametes": {"color": "blue!80!black"},
    "frame": {"width": 1.6}, "grid": {"color": "gray"}, "title": {"size": 12}
  }
}
```

</details>

**Required:** `parents`, two genotypes. Everything else has a default.

- **Direction and place:** the first parent is written above, the second on the left; swap them in the list to
  exchange the gametes.
- **Show or hide:** `show` turns off the gametes, the phenotypes, the colours or the ratios; `"genotypes": false`
  leaves the table to fill in.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `gametes`, `colors`, `ratios`, `round_yellow`, `phenotypes`, `genotypes`, `probabilities`, `RRYY`,
  `phenotype_round_yellow`, `RRYy`, `RrYY`, `RrYy`, `round_green`, `RRyy`, `phenotype_round_green`, `rryy`,
  `wrinkled_yellow`, `rrYY`, `phenotype_wrinkled_yellow`, `rrYy`, `wrinkled_green`, `phenotype_wrinkled_green`,
  `grid`, `frame`, `parents`, `title`... `rockcompass elements punnett_square` lists them all.
- Genotypes written as in class: `"AaBb"`, `"Aa x aa"`, `"XAXa"` and `"XaY"` for an
  X-linked gene, `[["IA", "i"]]` for multiple alleles; one to three genes.
- The gametes of each parent with their frequencies, every offspring in its cell with
  its phenotype and colour, and the table of probabilities with the genotypic and
  phenotypic ratios (3:1, 1:2:1, 9:3:3:1, 1:1:1:1...).
- Complete and incomplete dominance, codominance, multiple alleles (ABO blood groups)
  and X-linked genes with the sex of each offspring.
- `"statement": true` draws the gametes and an empty square with blanks for the
  genotypes, phenotypes and ratios.
- **Facts:** gametes, cells, the probability of every genotype and phenotype and the
  two ratios.

### `pedigree`: family trees with the analysis of the mode of inheritance

<p align="center">
  <img src="docs/gallery/pedigree/complete.png" alt="Family tree of albinism with coloured affected persons and their genotypes" height="300">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Albinism: genotypes deduced for an autosomal recessive trait",
  "trait": "albinism",
  "individuals": [
    {"id": "g1", "sex": "male"},
    {"id": "g2", "sex": "female"},
    {"id": "a", "sex": "male", "father": "g1", "mother": "g2"},
    {"id": "w", "sex": "female"},
    {"id": "b", "sex": "female", "father": "g1", "mother": "g2"},
    {"id": "h", "sex": "male"},
    {"id": "e", "sex": "male", "father": "g1", "mother": "g2"},
    {"id": "c1", "sex": "male", "affected": true, "proband": true, "father": "a", "mother": "w"},
    {"id": "c2", "sex": "female", "father": "a", "mother": "w"},
    {"id": "c3", "sex": "female", "affected": true, "father": "a", "mother": "w"},
    {"id": "c4", "sex": "male", "father": "h", "mother": "b"},
    {"id": "c5", "sex": "female", "father": "h", "mother": "b"}
  ],
  "inheritance": "autosomal_recessive", "symbol": "A", "color": "black", "statement": false,
  "show": {
    "numbers": true, "generations": true, "names": true, "genotypes": "auto", "legend": true,
    "carrier_style": "auto"
  },
  "style": {
    "affected": {"fill": "orange!70"},
    "male": {"color": "blue!70!black"},
    "female": {"color": "red!60!black"},
    "couples": {"width": 1.2},
    "descent": {"color": "gray!60!black"},
    "genotypes": {"color": "violet", "size": 8},
    "numbers": {"size": 7, "color": "gray"},
    "generations": {"bold": true}, "c_1": {"width": 1.8},
    "title": {"size": 12, "bold": true}
  }
}
```

</details>

**Required:** `individuals`, each with its `id`, its `sex`, and the `father` and `mother` of the children. Everything
else has a default.

- **Direction and place:** generations go from top to bottom and siblings from left to right in the order of the list.
- **Show or hide:** `show` turns off the numbers, the generations, the genotypes or the legend; `"mode": false`,
  `"c_4": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `couples`, `descent`, `individuals`, `g_1`, `a`, `h`, `e`, `c_4`, `legend`, `male`, `numbers`, `names`,
  `genotypes`, `genotype_g1`, `label_g1`, `g_2`, `w`, `b`, `c_2`, `female`, `genotype_g2`, `label_g2`, `affected`,
  `proband`, `generations`, `title`... `rockcompass elements pedigree` lists them all.
- Individuals with their sex, parents and phenotype; carriers, deceased people,
  the proband, couples of relatives (double line) and childless couples.
- Generations laid out by the tool, siblings kept together, people who marry in
  placed beside their spouse, children centred under their parents; Roman numerals
  and numbers (II-3) as in class.
- The six modes (autosomal recessive and dominant, X-linked recessive and dominant,
  Y-linked, mitochondrial) tested exactly against the tree, with the individual that
  rules each one out ("III-3 is an affected daughter of an unaffected father").
- With `"inheritance"`, the genotype of every individual deduced and written under
  its symbol (`Aa`, `A_`, `XHXh`).
- `"statement": true` draws the tree alone for an exercise.
- **Facts:** numbers and generations, the possible modes with their reasons and the
  possible genotypes of everyone.

### `climate_chart`: climate diagrams (Gaussen, Walter and Lieth)

<p align="center">
  <img src="docs/gallery/climate_chart/complete.png" alt="Climate diagram of Douala with blue bars and a thick red temperature curve" height="280">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "station": "Douala, Cameroon", "location": "4.0 N, 13 m, approximate normals",
  "temperature": [27, 27.4, 27.2, 26.9, 26.6, 25.7, 24.6, 24.6, 25.2, 25.6, 26.3, 26.8],
  "precipitation": [51, 77, 191, 233, 326, 416, 695, 712, 597, 423, 140, 56],
  "ratio": 2, "precipitation_style": "bars", "compress": "auto", "start_month": 1,
  "latitude": 4, "hemisphere": "auto", "statement": false, "width": 12, "height": 7,
  "show": {"dry_season": true, "values": false, "table": true, "summary": true, "koppen": true, "grid": true},
  "style": {
    "bars": {"fill": "cyan!45", "color": "cyan!50!black"},
    "temperature_curve": {"color": "red!80!black", "width": 1.8},
    "temperature_points": {"fill": "white", "color": "red!80!black"},
    "temperature_axis": {"color": "red!80!black"},
    "precipitation_axis": {"color": "cyan!50!black"},
    "grid": {"color": "gray!40", "line": "dotted"},
    "title": {"size": 13, "bold": true},
    "table": {"size": 8}
  }
}
```

</details>

**Required:** `temperature` and `precipitation`: twelve monthly means each, from January. Everything else has a
default.

- **Direction and place:** `start_month` starts the year in any month (7 in the southern hemisphere), `compress`
  shortens the rains above 100 mm.
- **Show or hide:** `show` turns on the values and off the table, the summary, the Köppen type or the dry season;
  `"bar_july": false` hides one month.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `legend`, `dry_season`, `grid`, `axis`, `precipitation`, `precipitation_axis`, `temperature`,
  `temperature_axis`, `break_line`, `months`, `table`, `header`, `temperature_row`, `precipitation_row`,
  `month_january`, `month_february`, `ticks`, `frame`, `precipitation_title`, `bars`, `bar_january`, `bar_february`,
  `summary`, `koppen`, `title`, `year`... `rockcompass elements climate_chart` lists them all.

Twelve monthly temperatures and precipitation totals give the diagram on axes
scaled P = 2T, the dry months (P < 2T) shaded, or filled between the curves
with `"precipitation_style": "line"`, the annual mean and total, and the
Koppen-Geiger type computed from the data (Af, Am, Aw, BWh, BSk, Csa, Cfb,
Dfb, ET...). Very wet months are drawn at one tenth of the scale above
100 mm, as Walter and Lieth did. A southern station can start its year in
July, and `"statement": true` gives the table and empty axes for an exercise.

### `age_pyramid`: population pyramids

<p align="center">
  <img src="docs/gallery/age_pyramid/complete.png" alt="Population pyramid with coloured bars and the values at their ends" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Population pyramid of Cameroon", "subtitle": "around 2020, approximate values",
  "male": [7.9, 7, 6.3, 5.6, 4.8, 4, 3.4, 2.9, 2.3, 1.8, 1.4, 1.1, 0.8, 0.6, 0.4, 0.25, 0.2],
  "female": [7.7, 6.9, 6.2, 5.5, 4.8, 4.1, 3.5, 2.9, 2.3, 1.8, 1.5, 1.2, 0.9, 0.7, 0.5, 0.3, 0.3],
  "unit": "percent", "display": "auto", "open_width": 10, "labels": ["Men", "Women"],
  "colors": ["teal", "orange"], "statement": false, "width": 12, "height": 8,
  "show": {"values": false, "summary": true, "table": false, "legend": true, "grid": true},
  "style": {
    "male": {"fill": "teal!55", "color": "teal!60!black"},
    "female": {"fill": "orange!60", "color": "orange!60!black"},
    "age_0_4": {"width": 1.2},
    "values": {"show": true, "size": 7},
    "grid": {"color": "gray!50", "line": "dotted"},
    "male_title": {"label": "Men"},
    "female_title": {"label": "Women"},
    "title": {"size": 13, "bold": true},
    "summary": {"italic": true}
  }
}
```

</details>

**Required:** the two lists `male` and `female`, from the youngest age group to the oldest, of the same length.
Everything else has a default.

- **Direction and place:** men are on the left, as is usual; `labels` renames the two sides and `display` writes
  numbers or per cent.
- **Show or hide:** `show` turns on the values, the table and the legend; `"age_0_4": false` hides one age group,
  `"grid": false` the grid.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `grid`, `axis`, `tick_labels`, `axis_title`, `ages`, `age_0_4`, `age_5_9`, `male`, `male_title`,
  `female`, `female_title`, `bars`, `male_0_4`, `female_0_4`, `summary`, `subtitle`, `title`, `legend`, `table`...
  `rockcompass elements age_pyramid` lists them all.

Males on the left, females on the right, in counts or per cent. The figure
gives the shares under 15 and over 65, the median age and the sex ratio;
`facts` adds the dependency ratios, the mean age and a reading of the shape
(expansive, stationary or constrictive). The outline of another year or
place can be drawn over the bars.

### `truth_table`: truth tables

<p align="center">
  <img src="docs/gallery/truth_table/complete.png" alt="Truth table of a majority vote with its true rows in green" height="260">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Majority of three voters", "variables": ["A", "B", "C"],
  "outputs": [{"name": "M", "expression": "AB + AC + BC"}],
  "values": "01", "statement": false,
  "show": {"index": true, "steps": true, "minimal": true, "canonical": false, "pos": false, "highlight": true},
  "style": {
    "header": {"fill": "gray!20", "bold": true},
    "highlight": {"show": true, "fill": "green!25"},
    "column_m": {"bold": true},
    "intermediate": {"color": "gray!60!black"},
    "indices": {"color": "gray", "size": 8},
    "inputs": {"color": "blue!80!black"},
    "title": {"size": 12, "bold": true}
  }
}
```

</details>

**Required:** `outputs`, each with its `expression`, or its `minterms` with `variables`. Everything else has a
default.

- **Direction and place:** `values` writes 0 and 1, T and F, or true and false.
- **Show or hide:** `show` turns off the index, the intermediate columns or the simplified form; `"M": false` leaves
  the output to fill in.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `intermediate`, `header`, `indices`, `inputs`, `column_a`, `A`, `column_b`, `B`, `C`, `cells`, `row_1`,
  `row_2`, `outputs`, `M`, `highlight`, `rules`, `results`, `expressions`, `title`...
  `rockcompass elements truth_table` lists them all.

Outputs are given as expressions (`A'B + AC`, `A xor B`, `not (A and B)`) or
as minterms with don't-cares. Rows follow the binary order, so row `i` is
minterm `i`. Intermediate columns help follow an expression step by step,
and under the table come the canonical forms and the simplified sum of
products and product of sums. The same expression syntax serves the other
three logic tools.

### `karnaugh_map`: Karnaugh maps

<p align="center">
  <img src="docs/gallery/karnaugh_map/complete.png" alt="Karnaugh map of four variables with two coloured groups and a don't-care" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Don't-care cells widen the groups", "name": "F", "variables": ["A", "B", "C", "D"],
  "minterms": [1, 2, 3, 7, 11, 15], "dont_cares": [0, 5], "form": "sop", "statement": false,
  "cell": 1.1,
  "show": {"values": true, "zeros": true, "groups": true, "result": true, "indices": true},
  "style": {
    "ones": {"bold": true, "color": "black"},
    "zeros": {"color": "gray!60"},
    "dont_cares": {"fill": "yellow!40"},
    "indices": {"color": "gray", "size": 6},
    "group_1": {"color": "red!80!black", "width": 1.6},
    "group_2": {"color": "blue!80!black", "width": 1.6, "line": "dashed"},
    "row_codes": {"color": "violet"},
    "column_codes": {"color": "violet"},
    "title": {"size": 12, "bold": true}
  }
}
```

</details>

**Required:** `variables` and `minterms` (or `maxterms`, or an `expression`). Everything else has a default.

- **Direction and place:** `form` groups the ones (`sop`) or the zeros (`pos`).
- **Show or hide:** `show` turns off the zeros, the groups, the indices or the result; `"group_2": false` hides one
  group.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `cells`, `dont_cares`, `cell_0`, `cell_5`, `times`, `indices`, `index_0`, `ones`, `index_1`, `zeros`,
  `grid`, `frame`, `column_codes`, `row_codes`, `corner`, `variables`, `row_variables`, `AB`, `column_variables`,
  `CD`, `groups`, `group_1`, `group_2`, `result`, `F`, `title`... `rockcompass elements karnaugh_map` lists them all.

Maps of 2 to 4 variables in Gray code. The groups of a minimal cover
(Quine-McCluskey prime implicants and an exact search) are circled in
colour, including those that wrap round the edges or take the four corners,
and each term of the result is written in the colour of its group. With
`form: "pos"` the zeros are grouped into a product of sums.

### `logic_diagram`: logic gate diagrams

<p align="center">
  <img src="docs/gallery/logic_diagram/complete.png" alt="Full adder with a colour for each kind of gate" height="220">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Full adder", "variables": ["A", "B", "Cin"],
  "outputs": [
    {"name": "S", "expression": "A xor B xor Cin"},
    {"name": "Cout", "expression": "A.B + Cin.(A xor B)"}
  ],
  "simplify": false, "gates": "any", "statement": false,
  "show": {"labels": true, "result": true, "rails": true},
  "style": {
    "preset": "european",
    "xor_gate": {"fill": "violet!18"},
    "and_gate": {"fill": "cyan!20"},
    "or_gate": {"fill": "orange!25"},
    "gates": {"width": 1},
    "wires": {"color": "gray!50!black"},
    "A": {"color": "red!80!black"},
    "cin": {"color": "blue!80!black"},
    "S": {"label": "sum", "bold": true},
    "junctions": {"size": 1.4}, "title": {"size": 12}
  }
}
```

</details>

**Required:** `outputs`, each with its `name` and its `expression`. Everything else has a default.

- **Direction and place:** the signals run from left to right; `style` draws ANSI, IEC or IEEE symbols.
- **Show or hide:** `show` turns off the names of the gates, the result or the input rails; `"gate_2": false` or
  `"junctions": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `rails`, `A`, `B`, `cin`, `gates`, `xor_gate`, `gate_1`, `wires`, `junctions`, `gate_labels`, `outputs`,
  `S`, `and_gate`, `or_gate`, `AcdotB`, `AoplusB`, `cincdot_aoplusb`, `cout`, `title`...
  `rockcompass elements logic_diagram` lists them all.

Input rails with their complements, the gates of each output in columns,
the expression written at each output. The expression is drawn as written,
simplified, or converted to NAND gates only or NOR gates only, with ANSI,
IEC or IEEE symbols. `facts` counts the gates and their inputs.

### `timing_diagram`: timing diagrams

<p align="center">
  <img src="docs/gallery/timing_diagram/complete.png" alt="D flip-flop with coloured signals and its active edges" height="220">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "D flip-flop on the rising edge",
  "signals": [
    {"name": "CLK", "clock": true, "period": 4, "start": 0},
    {"name": "D", "wave": "0001111100011111000011", "period": 2, "start": 0}
  ],
  "outputs": [
    {
      "name": "Q",
      "flip_flop": {"type": "D", "d": "D", "clock": "CLK", "edge": "rising", "initial": "x"}
    }
  ],
  "statement": false, "width": 12, "row_height": 1,
  "show": {"grid": true, "edges": true, "values": false, "time": false},
  "style": {
    "CLK": {"color": "gray!60!black", "width": 1.4},
    "D": {"color": "blue!80!black", "width": 1.8},
    "Q": {"color": "red!80!black", "width": 1.8, "label": "Q_1"},
    "active_edges": {"color": "green!50!black", "line": "dashed"},
    "unknown_state": {"fill": "yellow!40"},
    "signal_names": {"bold": true}, "grid": {"color": "gray!30"}, "title": {"size": 12}
  }
}
```

</details>

**Required:** `signals`, each with a `wave`, or a `clock` with its period. `outputs` come from `gates` or a
`flip_flop`. Everything else has a default.

- **Direction and place:** `edge` takes the rising or the falling edge of the clock; `order` of the signals is that of
  the list.
- **Show or hide:** `show` turns off the grid, the edges or the time; `"Q": false` leaves an empty line to fill in.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `title`, `grid`, `separator`, `signal_names`, `signals`, `inputs`, `CLK`, `active_edges`, `D`, `outputs`,
  `Q`, `unknown_state`, `time`.

Inputs are waves (`"0011.10x"`) or clocks; outputs are expressions of the
signals or D, T, JK and SR flip-flops on the rising or falling edge of a
clock or of another flip-flop (ripple counters). Unknown levels are hatched,
the active edges are marked, and with `statement: true` the outputs are left
blank to be drawn. `facts` gives every wave and the sequence of states.

### `timeline`: history timelines

<p align="center">
  <img src="docs/gallery/timeline/complete.png" alt="Timeline of ancient Rome with three coloured periods and its events" height="200">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Ancient Rome", "start": -800, "end": 600,
  "periods": [
    {"name": "Kingdom", "start": -753, "end": -509, "color": "brown"},
    {"name": "Republic", "start": -509, "end": -27, "color": "blue"},
    {"name": "Empire", "start": -27, "end": 476, "color": "purple"}
  ],
  "events": [
    {"year": -753, "title": "Founding of Rome", "subtitle": "according to legend", "position": "auto"},
    {"year": -509, "title": "Last king expelled"},
    {"year": -264, "title": "First Punic War begins"},
    {"year": -44, "title": "Caesar assassinated"},
    {"year": -27, "title": "Augustus, first emperor"},
    {"year": 313, "title": "Edict of Milan"},
    {"year": 476, "title": "Fall of the Western Empire"}
  ],
  "era": "bc_ad", "statement": false,
  "show": {
    "event_titles": true, "event_years": true, "period_names": true, "period_years": true,
    "graduations": true
  },
  "width": 16,
  "style": {
    "kingdom": {"fill": "brown!35"},
    "republic": {"fill": "blue!25"},
    "empire": {"fill": "violet!30"},
    "period_labels": {"bold": true, "color": "black"},
    "events": {"color": "gray!50!black"},
    "event_4": {"color": "red!80!black"},
    "event_years": {"bold": true}, "stems": {"line": "dotted"}, "time_arrow": {"width": 1.6},
    "title": {"size": 14, "bold": true}
  }
}
```

</details>

**Required:** `start` and `end`, then `periods` and `events`. Everything else has a default.

- **Direction and place:** time goes to the right; `position` puts an event above or below the ribbon.
- **Show or hide:** `show` turns off the titles, the years or the graduations; `"event_3": false`, `"kingdom": false`
  hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `period_names`, `period_years`, `ribbon`, `time_arrow`, `ticks`, `graduations`, `year_800_bce`,
  `year_600_bce`, `events`, `event_1`, `founding_of_rome`, `event_2`, `last_king_expelled`, `first_punic_war_begins`,
  `caesar_assassinated`, `augustus_first_emperor`, `edict_of_milan`, `fall_of_the_western_empire`, `stems`, `periods`,
  `kingdom`, `republic`, `empire`, `period_labels`, `pins`, `title`... `rockcompass elements timeline` lists them all.
- Periods as coloured bands, on several rows when they overlap, cut with an arrow at the
  edge of the axis; events as pins with their year or exact date (`"1945-05-08"` is
  written 8 May 1945).
- The tool chooses the graduations and places every label on the side and at the level
  where it overlaps no other label and no stem crosses it; names too long for their band
  go to a numbered legend.
- Years before the common era as 753 BC, 753 BCE or -753; durations and intervals counted
  without a year 0.
- `"statement": true` numbers the events and periods in chronological order and leaves
  their titles, dates and names blank; the facts keep the answers.

### `table`: tables of values and data tables

<p align="center">
  <img src="docs/gallery/table/complete.png" alt="Table of test scores with a coloured header and one row in evidence" height="180">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "bold_header": true,
  "table_config": {"column_alignments": "lccc", "title": "Test scores of a class of 40 students"},
  "rows": [
    {"type": "header", "cells": ["Score range", "Count", "Frequency (%)", "Cumulative count"]},
    {"type": "data_row", "cells": ["[0, 25)", "4", "10", "4"]},
    {"type": "data_row", "cells": ["[25, 50)", "12", "30", "16"]},
    {"type": "data_row", "cells": ["[50, 75)", "18", "45", "34"]},
    {"type": "data_row", "cells": ["[75, 100]", "6", "15", "40"]},
    {"type": "footer", "cells": ["Total", "40", "100", ""]}
  ],
  "style": {
    "preset": "modern",
    "header": {"fill": "blue!70!black", "color": "white", "bold": true},
    "row_3": {"fill": "yellow!35"},
    "B_4": {"color": "red!80!black", "bold": true},
    "column_4": {"italic": true}, "footer": {"fill": "gray!15"}, "A_1": {"label": "Score"},
    "title": {"size": 12}
  }
}
```

</details>

**Required:** `rows`, each with its `type` and its `cells`. Everything else has a default.

- **Direction and place:** `column_alignments` sets each column (`l`, `c`, `r`).
- **Show or hide:** `"B_2": false` empties one cell, `"row_4": false` one row, `"column_4": false` one column: a table
  to fill in.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `title`, `header`, `row_1`, `column_1`, `A_1`, `column_2`, `B_1`, `C_1`, `D_1`, `cells`, `row_2`, `A_2`,
  `B_2`, `C_2`, `D_2`, `A_3`, `B_3`, `C_3`, `D_3`, `A_4`, `B_4`, `C_4`, `D_4`, `A_5`, `B_5`, `footer`...
  `rockcompass elements table` lists them all.
- Two styles: `modern` (horizontal rules, as in scientific papers) and `classic_grid`
  (every cell framed, as in school exercises). Optional title and column alignments,
  header rows in bold (`bold_header`), footer rows separated by a rule.
- Cells starting with `$` are LaTeX math; any other cell is escaped plain text.
- **Checked:** every row has the same number of cells and one alignment per column.
- **Facts:** `columns`, `header_rows`, `data_rows`, `footer_rows`, and under
  `numeric_columns` the `sum`, `mean`, `min` and `max` of every numeric column.

### `optics`: geometrical optics with computed images

<p align="center">
  <img src="docs/gallery/optics/complete.png" alt="Real image of an object by a converging lens, with three coloured rays" height="220">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "config": {"width": 14, "y_scale": 1, "unit": "cm", "grid": false, "decimals": 2},
  "scene": {
    "type": "lenses",
    "lenses": [
      {
        "id": "L", "kind": "converging", "focal_length": 3, "at": 0, "label": "L",
        "center_label": "O", "focus_labels": ["F", "F'"], "show_foci": true,
        "show_double_foci": true
      }
    ],
    "object": {"at": -7, "height": 2, "labels": ["A", "B"]},
    "object_color": "blue",
    "rays": {
      "parallel": true, "center": true, "focus": true, "arrows": true,
      "construction_points": false, "colors": ["red", "orange!90!black", "teal"]
    },
    "images": {"show": true, "projection_lines": false, "color": "green!50!black"},
    "exercise_mode": false, "axis_label": "\\Delta"
  },
  "style": {
    "L": {"color": "cyan!50!black", "width": 1.8},
    "object": {"color": "blue!80!black", "width": 2.2},
    "image": {"color": "green!50!black", "width": 2.2},
    "parallel_ray": {"color": "red!80!black", "width": 1.2},
    "center_ray": {"color": "orange!90!black", "width": 1.2},
    "focus_ray": {"color": "violet", "width": 1.2, "line": "dashed"},
    "foci": {"size": 1.3}, "double_foci": false, "axis": {"color": "gray"}
  }
}
```

</details>

**Required:** the `scene` with its `type`, its lens or mirror, and the `object`. Everything else has a default.

- **Direction and place:** light goes from left to right; `at` puts the object on either side of the lens, `height`
  below the axis when it is negative.
- **Show or hide:** `rays` turns each ray off; `"double_foci": false`, `"image": false` or `"axis": false` hides one
  element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `grid`, `axis`, `Delta`, `lenses`, `lens_1`, `L`, `center`, `O`, `foci`, `F`, `F'`, `double_foci`,
  `focal_planes`, `object`, `B`, `rays`, `ray_1`, `parallel_ray`, `ray_2`, `center_ray`, `ray_3`, `focus_ray`,
  `construction_points`, `images`, `image`, `A'`... `rockcompass elements optics` lists them all.
- Four scenes: `lenses` (one lens or a system: magnifier, microscope, astronomical
  telescope, with an object or a source at infinity), `mirror` (plane, concave, convex),
  `refraction` (two media, reflected and refracted rays, total internal reflection) and
  `prism` (one ray or several colours).
- Nothing is placed by hand: images come from the conjugation formula, rays are traced
  lens after lens with their characteristic rays, angles come from Snell's law.
- **Checked:** the object is in front of the first lens or the mirror, lenses are in
  order at distinct positions with unique ids, a lens scene has an object or a source
  at infinity but not both, a spherical mirror has a focal length.
- **Facts:** per lens its focal length, foci, vergence, image (position, height, real or
  virtual) and magnification; for a system the final image, total magnification and
  angular magnification; for a mirror the image and magnification; for refraction the
  angles, deviation, critical angle and `total_internal_reflection`.

### `geometry3d`: space geometry with real hidden lines

<p align="center">
  <img src="docs/gallery/geometry3d/complete.png" alt="Regular pyramid with its height, a coloured body and dashed hidden edges" height="240">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "config": {
    "view": {"projection": "cavalier", "angle": 30, "ratio": 0.5, "azimuth": 30, "elevation": 20},
    "scale": 1, "unit": "cm", "labels": true, "hidden_style": "dashed", "decimals": 2
  },
  "steps": [
    {"type": "point", "id": "A", "at": [0, 0, 0]},
    {"type": "point", "id": "B", "at": [4, 0, 0]},
    {"type": "point", "id": "C", "at": [4, 4, 0]},
    {"type": "point", "id": "D", "at": [0, 4, 0]},
    {"type": "pyramid", "id": "P", "base": ["A", "B", "C", "D"], "apex": "S", "height": 5},
    {"type": "projection", "id": "H", "point": "S", "onto": ["A", "B", "C"], "label_position": "below"},
    {"type": "segment", "points": ["S", "H"]},
    {"type": "segment", "points": ["A", "C"]},
    {"type": "segment", "points": ["B", "D"]},
    {"type": "right_angle", "at": "H", "between": ["S", "B"]},
    {"type": "measure", "name": "SA", "distance": ["S", "A"]},
    {"type": "measure", "name": "angle_SA_base", "angle": ["S", "A", "A", "B", "C"]}
  ],
  "style": {
    "P": {"fill": "cyan!40"}, "edges": {"width": 1.1},
    "hidden_edges": {"color": "gray", "line": "dotted"},
    "SH": {"color": "red!80!black", "width": 1.4},
    "right_angle": {"color": "red!80!black"},
    "SA": {"color": "blue!80!black", "width": 1.6},
    "S": {"color": "red!80!black", "label": "S"},
    "H": {"label": "O"}
  }
}
```

</details>

**Required:** `steps`: the points, then the solids and what is drawn on them. Everything else has a default.

- **Direction and place:** `config.view` turns the solid: `projection`, `angle` and `ratio` for a cavalier view,
  `azimuth` and `elevation` for the others. Hidden edges follow.
- **Show or hide:** `"hidden_edges": false`, `"SH": false` or `"A": false` hides one element; `labels` in `config`
  turns off every name.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `solids`, `pyramid`, `P`, `edges`, `hidden_edges`, `DC`, `CB`, `BA`, `AD`, `BS`, `SA`, `CS`, `DS`,
  `segments`, `SH`, `AC`, `BD`, `right_angle`, `points`, `H`, `A`, `B`, `C`, `D`, `S`.
- Solids: cube, cuboid, prism, pyramid, frustum, tetrahedron, cylinder, cone and sphere.
  Points built on them: midpoints, centroids, projections, intersections. Plane
  sections, vectors, planes and a coordinate system, seen from any view.
- You never say which edges are hidden: RockCompass projects the scene and finds the
  hidden part of every line (edges, segments inside a solid, section outlines, several
  solids at once), so hidden parts are dashed.
- **Checked:** names are unique, polyhedra are convex with flat faces, a section of a
  cylinder or a cone is perpendicular to its axis, an intersection or a projection that
  does not exist is refused.
- **Facts:** `points`, per solid its volume, surface area, edge lengths and space
  diagonal, per section its vertices, shape, side lengths, perimeter and area, and every
  measure with an exact form such as `4*sqrt(3)` when the value allows one.

### `chemistry`: molecules, equations and reaction schemes

<p align="center">
  <img src="docs/gallery/chemistry/complete.png" alt="Equation of an esterification with skeletal formulas and coloured oxygen atoms" height="150">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "config": {"display": "skeletal", "aromatic": "kekule", "columns": 4, "show_formula": false},
  "scene": {
    "type": "reaction",
    "stages": [
      [
        {"smiles": "CC(=O)O", "label": "ethanoic acid", "rotate": 0, "flip": false},
        {"smiles": "CCO", "label": "ethanol", "rotate": 0, "flip": false}
      ],
      [
        {"smiles": "CC(=O)OCC", "label": "ethyl ethanoate", "rotate": 0, "flip": false},
        {"formula": "H2O", "label": "water", "rotate": 0, "flip": false}
      ]
    ],
    "arrows": [{"kind": "<=>", "above": "H2SO4", "below": "heat", "length": 1.8}],
    "check_balance": true
  },
  "style": {
    "bonds": {"width": 1}, "O": {"color": "red!80!black"},
    "ethanoic_acid": {"color": "blue!70!black"},
    "arrow_1": {"color": "gray!50!black", "width": 1.2},
    "conditions": {"color": "violet", "size": 8},
    "plus": {"size": 14}, "captions": {"italic": true},
    "name_ethyl_ethanoate": {"bold": true}
  }
}
```

</details>

**Required:** the `scene`: `molecules`, an `equation`, or a `reaction` with its `stages` and `arrows`. A molecule is a
`smiles` or a `formula`. Everything else has a default.

- **Direction and place:** `rotate` turns a molecule and `flip` mirrors it; the `kind` of an arrow is `->`, `<=>`,
  `<->`...
- **Show or hide:** `"captions": false` hides the names, `"conditions": false` what is written on the arrow,
  `"water": false` one molecule.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `molecules`, `C2H4O2`, `ethanoic_acid`, `bonds`, `single_bonds`, `bond_c_c`, `C2H6O`, `ethanol`,
  `C4H8O2`, `ethyl_ethanoate`, `bond_1`, `double_bonds`, `bond_c_o`, `bond_2`, `atoms`, `O`, `atom_3`, `atom_4`,
  `plus`, `arrows`, `arrow_1`, `conditions`, `above_1`, `H2O`, `captions`, `name_ethyl_ethanoate`...
  `rockcompass elements chemistry` lists them all.
- Three scenes: `molecules` (a grid of labelled structures), `equation` (written as text,
  checked atom by atom and charge by charge, balanced on request) and `reaction` (stages
  joined by arrows `->`, `<=>`, `<->`, `<-` or the retrosynthesis arrow `=>`, with
  conditions above and below).
- A structure is a SMILES, a formula or raw chemfig code. RockCompass parses the SMILES
  and lays the molecule out itself: regular rings, fused and spiro rings, 120-degree
  zigzag or straight chains, ions and salts. It draws it as a skeletal, condensed or
  developed formula, with Kekulé bonds or aromatic circles.
- **Checked:** each structure has exactly one source, a SMILES has closed rings and
  branches, existing elements and possible valences, a reaction has one arrow fewer than
  stages, an equation asked to be balanced has a unique balance.
- **Facts:** per molecule its formula, molar mass, atoms, rings, aromatic rings, double
  and triple bonds, unsaturation, charge and functional groups (acids, esters, amides,
  amines, alcohols, phenols, ketones, aldehydes, nitriles, halides and more); per
  equation the species, the atom and charge balance, the coefficients and the mass of
  each side; per reaction the balance between the first and last stages.

### What the chemistry tools share

Concentrations, volumes, times and energies are numbers or texts with their unit (`"0,1 mol/L"`, `"25 mL"`,
`"10 min"`, `"50 kJ/mol"`). `"?"` in place of a value makes it the unknown, `statement: true` keeps the data and leaves
the answers out, `qualitative: true` draws the shapes without numbers, `language: "fr"` and `monochrome: true` work
everywhere, and what enters a computation is written on the figure.

### `titration`: titration curves

<p align="center">
  <img src="docs/gallery/titration/complete.png" alt="Titration of ethanoic acid with the parallel tangents, the equivalence and the colour range of phenolphthalein" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Titration of ethanoic acid by sodium hydroxide",
  "scene": {
    "type": "acid_base",
    "analyte": {"species": "CH3COOH", "concentration": "0.1 mol/L", "volume": "10 mL"},
    "titrant": {"species": "NaOH", "concentration": "0.1 mol/L"},
    "volume_max": "20 mL",
    "x_step": "2 mL",
    "y_range": [0, 14],
    "y_step": 2,
    "indicators": ["phenolphthalein"],
    "show": {
      "curve": true,
      "points": false,
      "equivalence": true,
      "values": true,
      "half_equivalence": true,
      "tangents": true,
      "derivative": false,
      "species": true,
      "grid": true
    }
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "curve": {"color": "blue!70!black", "width": 1.8},
    "tangents": {"color": "orange!90!black", "line": "dashed", "width": 0.8},
    "equivalence_point": {"color": "red!80!black", "size": 1.3},
    "equivalence_guides": {"color": "red!80!black", "line": "dotted"},
    "half_equivalence_guides": {"color": "teal", "line": "dotted"},
    "V_E": {"color": "red!80!black"},
    "indicators": {"opacity": 0.8},
    "grid": {"color": "gray!30", "width": 0.3},
    "axis_names": {"size": 11},
    "tick_labels": {"size": 8},
    "text": {"size": 9, "font": "serif"},
    "results": ["V_E", "pH_E"]
  }
}
```

</details>

**Required:** the `scene` with its `type`, the `analyte` and the `titrant` (here two concentrations and one volume),
or `measurements`. Everything else has a default: write only what you want to change.

- **Data:** a value left out is found: the concentration of the `analyte` from `measurements` or from
  `equivalence_volume`, the volumes from the rest.
- **Graduations:** `x_step`, `y_step`, `volume_max` and `y_range` set the axes.
- **Show or hide:** the `show` object switches the constructions on: `tangents`, `derivative`, `half_equivalence`,
  `species`, `points`, `grid`. `false` on any name of the style hides it.
- **Look:** each name takes a colour, or `color`, `fill`, `width`, `line`, `size`, `marker`, `label`, `position`,
  `shift`... See [Style](#style-the-look-of-every-element).
- **Names in this scene:** `curve`, `measurements`, `equivalence_point`, `equivalence_guides`,
  `half_equivalence_point`, `half_equivalence_guides`, `tangents` (`tangent_1`, `tangent_2`), `middle_parallel`,
  `perpendicular`, `contact_points`, `derivative_curve`, `indicators`, `indicator_names`, `species`, `legend`, and
  every symbol written: `V_E`, `pH_E`, `pK_a`, `E`.
- **Scenes:** `acid_base` (one acid or base with one or several acidities, or a list in `analyte` to compare up to
  three curves), `conductivity` (two straight lines), `redox` (the potential).
- **Checked:** the curve comes from the charge balance of the whole solution, dilution included, not from three pieces
  of formula.
- **Facts:** equivalence volumes and pH, the concentration found, the indicators that suit, the reaction.

### `acid_base_diagram`: predominance, distribution and pKa scales

<p align="center">
  <img src="docs/gallery/acid_base_diagram/complete.png" alt="Percentages of the three forms of glycine against pH, read at pH 3 and pH 9" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "The three forms of glycine",
  "scene": {
    "type": "distribution",
    "acid": {"species": "glycine"},
    "pH": [3, 9],
    "ph_range": [0, 14],
    "x_step": 1,
    "y_step": 20,
    "crossings": true,
    "grid": true
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "curve_1": {"color": "red!80!black", "width": 1.8},
    "curve_2": {"color": "gray!80!black", "width": 1.8},
    "curve_3": {"color": "blue!75!black", "width": 1.8},
    "ph_lines": {"color": "orange!90!black", "line": "dashed"},
    "crossing_points": {"color": "black", "size": 1.3},
    "grid": {"color": "gray!30", "width": 0.3},
    "axis_names": {"size": 11},
    "tick_labels": {"size": 8},
    "text": {"size": 9, "font": "serif"}
  }
}
```

</details>

**Required:** the `scene` with its `type` and the `acid` (or `acids`, or the `couples` of a scale). Everything else
has a default: write only what you want to change.

- **Data:** the pKa of the usual acids are known; `pKa` and `forms` give those of another acid. `pH` reads the diagram
  at one or several values.
- **Direction:** `direction` turns a pKa scale upside down, its arrows drawn again; `x_step`, `y_step` and `ph_range`
  set the graduations.
- **Show or hide:** `crossings`, `transition`, `grid`; `false` on any name of the style hides it
  (`"percentages": false`).
- **Look:** each name takes a colour, or `color`, `fill`, `width`, `line`, `size`, `label`, `position`, `shift`... See
  [Style](#style-the-look-of-every-element).
- **Names in this scene:** `curve_1`, `curve_2`..., `curve_names`, `crossing_points`, `crossing_guides`, `pka_labels`,
  `ph_lines`, `ph_labels`, `reading_points`, `percentages`, `axes`, `grid`, `tick_labels`, and every symbol written:
  `pK_a1`, `pH_1`.
- **Scenes:** `predominance` (the domains of one or several acids, colours of an indicator), `distribution` (the
  percentage of every form), `pka_scale` (couples ranked, a reaction by the gamma rule).
- **Facts:** the form that dominates and the percentages at a pH, the constant of a reaction.

### `reaction_kinetics`: rates, orders and activation energies

<p align="center">
  <img src="docs/gallery/reaction_kinetics/complete.png" alt="Concentration of hydrogen peroxide against time through measured points, with two tangents and the half-life" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Hydrogen peroxide left in a solution",
  "scene": {
    "type": "progress",
    "species": "H2O2",
    "unit": "mmol/L",
    "time_unit": "min",
    "measurements": [[0, 80], [5, 61], [10, 47], [15, 37], [20, 29], [30, 18], [40, 11.5], [60, 4.8]],
    "final": 0,
    "duration": 60,
    "tangents": [0, 20],
    "x_step": 10,
    "y_step": 20,
    "show": {
      "curve": true,
      "points": true,
      "half_life": true,
      "limit": false,
      "grid": true
    }
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "curve": {"color": "blue!70!black", "width": 1.8},
    "measurements": {"color": "black", "marker": "cross", "size": 1.2},
    "tangent_1": {"color": "red!80!black", "width": 0.9},
    "tangent_2": {"color": "teal", "width": 0.9},
    "half_life_guides": {"color": "orange!90!black", "line": "dashed"},
    "grid": {"color": "gray!30", "width": 0.3},
    "axis_names": {"size": 11},
    "tick_labels": {"size": 8},
    "text": {"size": 9, "font": "serif"}
  }
}
```

</details>

**Required:** the `scene` with its `type`, and either `measurements` or a rate law (`order`, `k` or `half_life`,
`initial`). Everything else has a default: write only what you want to change.

- **Data:** `tangents` lists the times where a rate is read; `final` is the value the curve tends to.
- **Graduations:** `x_step`, `y_step` and `duration` set the axes.
- **Show or hide:** the `show` object: `half_life`, `limit`, `points`, `curve`, `grid`. `false` on any name of the
  style hides it.
- **Look:** each name takes a colour, or `color`, `width`, `line`, `size`, `marker`, `label`, `position`, `shift`...
  See [Style](#style-the-look-of-every-element).
- **Names in this scene:** `curve` (`curve_1`... for several), `product_curve`, `measurements`, `tangents`
  (`tangent_1`, `tangent_2`), `contact_points`, `rate_labels`, `half_life_guides`, `half_life_points`, `legend`,
  `axes`, `grid`, `tick_labels`, and every symbol written: `v_1`, `t_1/2`.
- **Scenes:** `progress` (a concentration against time), `linear` (the graphs that test the orders 0, 1 and 2),
  `arrhenius` (the activation energy), `boltzmann` (the energies of the molecules).
- **Facts:** k, half-lives, rates, R² of each order, Ea and A.

### `energy_profile`: energy profiles and enthalpy cycles

<p align="center">
  <img src="docs/gallery/energy_profile/complete.png" alt="Energy profile of a reaction with and without a catalyst, with its activation energies and enthalpy" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Hydrogen peroxide, with and without a catalyst",
  "scene": {
    "type": "profile",
    "reactants": "2 H2O2",
    "products": "2 H2O + O2",
    "activation_energy": 75,
    "enthalpy": -196,
    "catalysed": {"activation_energy": 56, "label": "with iodide ions"},
    "quantity": "energy",
    "reactants_energy": 0,
    "y_step": 50,
    "show": {
      "activation_energy": true,
      "reverse": false,
      "enthalpy": true,
      "transition_state": true
    }
  },
  "statement": false,
  "qualitative": false,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "curve": {"color": "black", "width": 1.8},
    "catalysed_curve": {"color": "teal", "width": 1.6, "line": "dashed"},
    "activation_arrow": {"color": "red!80!black", "width": 1.1},
    "catalysed_arrow": {"color": "teal", "width": 1.1},
    "enthalpy_arrow": {"color": "blue!70!black", "width": 1.1},
    "transition_state_names": {"italic": true},
    "guides": {"color": "gray!60", "line": "dotted"},
    "axis_names": {"size": 11},
    "tick_labels": {"size": 8},
    "text": {"size": 9, "font": "serif"}
  }
}
```

</details>

**Required:** the `scene` with its `type`; every energy has a default height, so a profile without numbers can be
drawn. Everything else has a default: write only what you want to change.

- **Data:** of Ea, Ea' and ΔH, two give the third. `catalysed` adds the path with a catalyst, `steps` draws the
  intermediates.
- **Graduations:** `y_step` writes values on the axis, from `reactants_energy`.
- **Show or hide:** the `show` object: `activation_energy`, `reverse`, `enthalpy`, `transition_state`. `false` on any
  name of the style hides it.
- **Look:** each name takes a colour, or `color`, `width`, `line`, `head`, `label`, `write`, `position`, `shift`...
  See [Style](#style-the-look-of-every-element).
- **Names in this scene:** `curve`, `catalysed_curve`, `activation_arrow`, `catalysed_arrow`, `reverse_arrow`,
  `enthalpy_arrow`, `guides`, `reactants`, `products`, `intermediates`, `transition_state_names`, `legend`, `axes`,
  `tick_labels`, and every symbol written: `E_a`, `Delta_rH`.
- **Scenes:** `profile`, and `cycle`, which computes the enthalpy left out of a Hess, bond energy or Born-Haber cycle.
- **Facts:** every enthalpy and barrier, the rate-determining step.

### `electrochemical_cell`: cells, electrolysis and potential scales

<p align="center">
  <img src="docs/gallery/electrochemical_cell/complete.png" alt="Daniell cell with its salt bridge, its half-equations and its emf" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "A Daniell cell",
  "scene": {
    "type": "galvanic",
    "left": {"couple": "Zn2+/Zn", "concentration": "0.1 mol/L", "solution": "ZnSO4"},
    "right": {"couple": "Cu2+/Cu", "concentration": "1 mol/L", "solution": "CuSO4"},
    "separator": "bridge",
    "bridge": "KNO3",
    "load": "voltmeter",
    "show": {
      "electrons": true,
      "current": true,
      "ions": true,
      "polarity": true,
      "names": true,
      "equations": true,
      "notation": true,
      "potentials": true
    }
  },
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 14,
  "language": "en",
  "style": {
    "electrode_left": {"fill": "gray!45"},
    "electrode_right": {"fill": "orange!70!brown"},
    "solution_left": {"fill": "gray!12"},
    "solution_right": {"fill": "blue!28"},
    "bridge": {"fill": "yellow!35"},
    "glassware": {"width": 1.1},
    "wires": {"width": 1.2},
    "electron_arrows": {"color": "blue!75!black", "width": 1.2, "head": 1.2},
    "current_arrows": {"color": "red!80!black", "width": 1.2, "head": 1.2},
    "signs": {"size": 1.2},
    "role_names": {"bold": true},
    "text": {"size": 9, "font": "serif"}
  }
}
```

</details>

**Required:** the `scene` with its `type` and the two couples, `left` and `right` (the `electrolyte` or `metal` of an
electrolysis). Everything else has a default: write only what you want to change.

- **Data:** half-equations, polarity, the way of the electrons and Nernst's equation are worked out from the two
  couples. `emf` with a concentration left out gives the concentration.
- **Direction:** exchange `left` and `right`, and every sign and arrow follows; `direction` turns a potential scale
  upside down.
- **Show or hide:** the `show` object: `electrons`, `current`, `ions`, `polarity`, `names`, `equations`, `notation`,
  `potentials`. `false` on any name of the style hides it.
- **Look:** each name takes a colour, or `color`, `fill`, `width`, `line`, `size`, `head`, `label`, `position`,
  `shift`... See [Style](#style-the-look-of-every-element).
- **Names in this scene:** `electrode_left`, `electrode_right`, `electrode_names`, `solution_left`, `solution_right`,
  `beakers`, `glassware`, `bridge`, `bridge_name`, `bridge_ion_arrows`, `porous_wall`, `wires`, `meter`,
  `electron_arrows`, `current_arrows`, `signs`, `role_names` (`anode`, `cathode`), `ions`, `concentrations`,
  `potentials`, `half_equations`, `notation`, `equation`.
- **Scenes:** `galvanic`, `electrolysis` (the reactions at the electrodes, masses and gases), `potential_scale`
  (couples ranked, the gamma rule).
- **Facts:** emf, potentials, reaction and constant, charge, masses, volumes.

### `lab_apparatus`: laboratory setups

<p align="center">
  <img src="docs/gallery/lab_apparatus/complete.png" alt="Heating under reflux with every part named, water in blue and red" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Making an ester under reflux",
  "scene": {
    "type": "reflux",
    "contents": "CH3COOH + C2H5OH",
    "contents_color": "yellow",
    "heating": "mantle",
    "guard": false
  },
  "parts": "names",
  "mirror": false,
  "statement": false,
  "results": false,
  "width": 13,
  "language": "en",
  "style": {
    "glassware": {"width": 1.1},
    "condenser": {"label": "bulb condenser"},
    "cooling_water": {"fill": "cyan!18"},
    "solution": {"fill": "yellow!45"},
    "water_in_arrow": {"color": "blue!75!black", "width": 1.2},
    "water_out_arrow": {"color": "red!75!black", "width": 1.2},
    "heating_mantle": {"fill": "gray!35"},
    "stand": {"fill": "gray!55"},
    "clamp": {"label_position": "left"},
    "boiling_chips": {"show": true, "fill": "black!50"},
    "part_names": {"size": 9, "color": "black"},
    "leaders": {"color": "gray!70", "width": 0.4},
    "leader_dots": {"size": 1}
  }
}
```

</details>

**Required:** the `scene` with its `type`. Everything else has a default: write only what you want to change.

- **Direction:** `mirror` puts the stand on the other side; the names and the way of the water are drawn again.
- **Show or hide:** `parts` writes the `names`, `numbers` with a key, or nothing (`none`). `false` on any name hides
  the part and its label (`"stand": false`, `"boiling_chips": false`).
- **Look:** each name takes a colour, or `color`, `fill`, `width`, `line`, `size`, and `label`, `position`, `shift`
  for what is written beside it. See [Style](#style-the-look-of-every-element).
- **Names in this scene:** `condenser`, `round_bottom_flask`, `heating_mantle`, `lab_jack`, `stand`, `clamp`,
  `boiling_chips`, `solution`, `cooling_water`, `water_in_arrow`, `water_out_arrow`, and the groups `glassware`,
  `support`, `heating`, `small_parts`, `contents`, `arrows`, `part_names`, `part_numbers`, `leaders`, `leader_dots`.
- **Scenes:** `titration`, `reflux`, `distillation`, `filtration`, `vacuum_filtration`, `separating_funnel`,
  `gas_collection`, `dilution` (its four steps, with the volume to take).
- **Facts:** the key, the dilution factor, the liquid on top.

### `stereochemistry`: molecules in space

<p align="center">
  <img src="docs/gallery/stereochemistry/complete.png" alt="The two enantiomers of lactic acid with the ranks of their groups and the way they turn" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "The two enantiomers of lactic acid",
  "scene": {
    "type": "center",
    "molecule": "lactic acid",
    "configuration": "R",
    "pair": true,
    "wedge": "right",
    "show_priorities": true,
    "show_rotation": true,
    "show_configuration": true
  },
  "statement": false,
  "width": 13,
  "language": "en",
  "style": {
    "bonds": {"width": 1.1},
    "wedge": {"color": "black", "size": 1.1},
    "hashed_bond": {"color": "gray!80!black", "count": 8},
    "group_OH": {"color": "red!80!black", "bold": true},
    "group_COOH": {"color": "blue!70!black"},
    "group_CH3": {"color": "black"},
    "priority_badges": {"color": "orange!90!black", "size": 1},
    "rotation_arrow": {"color": "teal", "width": 1, "head": 1.1},
    "mirror": {"color": "gray", "line": "dashed"},
    "mirror_name": {"italic": true},
    "molecule_name": {"size": 10},
    "text": {"size": 10, "font": "serif"}
  }
}
```

</details>

**Required:** the `scene` with its `type` and a `molecule`, or its groups. Everything else has a default: write only
what you want to change.

- **Data:** R and S, Z and E come from the Cahn-Ingold-Prelog rules applied to the structure drawn; many molecules
  have a name.
- **Direction:** `wedge: "left"` puts the bonds that leave the page on the other side: two groups change places and
  the configuration stays.
- **Show or hide:** `show_priorities`, `show_rotation`, `show_configuration`; `false` on any name of the style hides
  it.
- **Look:** each name takes a colour, or `color`, `fill`, `width`, `line`, `size`, `count`, `bold`, `label`,
  `shift`... See [Style](#style-the-look-of-every-element).
- **Names in this scene:** `bonds`, `bond`, `wedge`, `hashed_bond`, `groups`, each group by its formula (`group_OH`,
  `group_COOH`) or its place (`group_up`, `group_front`), `priority_badges`, `rotation_arrow`, `mirror`,
  `mirror_name`, `configuration`, `molecule_name`.
- **Scenes:** `center` (a carbon with wedges), `fischer`, `newman`, `rotation` (the energy against the angle),
  `alkene`, `chair`.
- **Facts:** configurations, priorities, meso compounds, stereoisomers, energies of the conformations.

### `beam`: beams, reactions, shear force and bending moment

<p align="center">
  <img src="docs/gallery/beam/complete.png" alt="Simply supported beam with its shear and moment diagrams in two colours" height="300">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Simply supported beam", "length": 6, "length_unit": "m", "force_unit": "kN",
  "supports": [{"name": "A", "x": 0, "type": "pin"}, {"name": "B", "x": 6, "type": "roller"}],
  "point_loads": [{"name": "F", "x": 2, "value": 20}],
  "distributed_loads": [{"name": "q", "x_start": 0, "x_end": 6, "q_start": 10, "q_end": 10}],
  "show": {
    "load_values": true, "dimensions": true, "reactions": "values", "shear": "drawn",
    "moment": "drawn", "deflection": "none", "values": true, "max_moment": true
  },
  "moment_positive_down": true, "shear_convention": "left", "shear_symbol": "V",
  "decimal_sign": ".", "decimals": 2,
  "style": {
    "beam": {"fill": "gray!25"},
    "F": {"color": "red!80!black", "width": 2, "length": 1.6},
    "q": {"color": "blue!80!black", "fill": "blue!10", "label": "g"},
    "reactions": {"color": "green!50!black"},
    "shear": {"color": "orange!90!black", "fill": "orange!25"},
    "moment": {"color": "violet", "fill": "violet!15"},
    "M_max": {"bold": true},
    "dimensions": {"color": "gray"},
    "title": {"size": 13}
  }
}
```

</details>

**Required:** `length` and `supports`. The loads go in `point_loads`, `distributed_loads` and `couples`. Everything
else has a default.

- **Direction and place:** a negative `value` turns a force upwards; `moment_positive_down` draws the moments on
  either side of the axis and `shear_convention` changes the sign of V.
- **Show or hide:** `show` chooses the diagrams and the reactions (`values`, `names`, `none`); `"dimensions": false`
  or `"F": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `beam`, `supports`, `ground`, `support_a`, `support_b`, `loads`, `point_loads`, `F`, `distributed_loads`,
  `q`, `support_names`, `A`, `B`, `reactions`, `R_A`, `R_B`, `dimensions`, `title`, `diagrams`, `shear`, `moment`,
  `axis`, `diagram_names`, `shear_zeros`, `maximum`, `M_max`... `rockcompass elements beam` lists them all.
- Pin, roller and fixed supports; point loads, uniform, triangular and trapezoidal
  loads, couples. The beam is drawn with its dimensions, and under it the shear force
  V(x), the bending moment M(x) and, on request, the deflected shape, all aligned.
- Statically determinate and indeterminate beams are solved the same way: a propped
  cantilever, a beam fixed at both ends or a continuous beam over several supports.
- Made for exercises: the beam alone with its supports and loads for a teacher's
  statement, or everything drawn for the solution. Reactions can be named without values,
  diagrams can be left out or blank for the student, load values can be hidden. Decimal comma and `T(x)` are available
  for French courses.
- Drawn with the drafting kernel shared by the engineering tools (ISO 128 lines, ISO 129
  dimensions, texts placed without overlaps).
- **Checked:** the beam is stable, supports and loads lie on it, a fixed support is at an
  end, names and positions of supports are unique, a distributed load does not change
  direction.
- **Facts:** `reactions` (with the moment of a fixed end), `degree_of_indeterminacy`,
  `total_load`, shear and moment on each side of every key point, `max_moment`,
  `max_sagging_moment`, `max_hogging_moment`, `max_shear`, `zero_shear_at`, and
  `max_deflection` (EI times the deflection, or the deflection itself when `EI` is given).

### `steel_frame`: trusses and portal frames, solved by the method of joints

<p align="center">
  <img src="docs/gallery/steel_frame/complete.png" alt="Pratt roof truss with its compressed chord in blue and its bottom chord in red" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "structure": "truss", "span": 12, "shape": "pitched", "truss": "pratt", "panels": 6,
  "slope": 25,
  "profiles": {
    "top_chord": "L 70×70×7", "bottom_chord": "L 60×60×6", "verticals": "L 40×40×4",
    "diagonals": "L 50×50×5"
  },
  "panel_point_load": 10,
  "show": {
    "dimensions": true, "profiles": true, "node_numbers": true, "member_labels": false,
    "loads": true, "reactions": "values", "forces": true
  },
  "decimal_sign": ".",
  "style": {
    "top_chord": {"color": "blue!80!black", "width": 2.4},
    "bottom_chord": {"color": "red!80!black", "width": 2.4},
    "verticals": {"color": "gray!60!black"},
    "diagonals": {"color": "orange!80!black", "width": 1.4},
    "loads": {"color": "green!45!black"},
    "nodes": {"fill": "white"}, "member_forces": {"size": 7}, "node_numbers": {"bold": true},
    "V_A": {"color": "violet"}, "V_B": {"color": "violet"},
    "dimensions": {"color": "gray"}
  }
}
```

</details>

**Required:** `span`; `shape`, `truss`, `panels` and `slope` have a default. The loads go in `panel_point_load` or
`loads`. Everything else has a default.

- **Direction and place:** loads go down; a negative value lifts the roof. `truss` sends the diagonals one way
  (`pratt`) or the other (`howe`).
- **Show or hide:** `show` turns off the loads, the node numbers, the forces or the profiles; `"b_18": false`,
  `"V_B": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `members`, `bottom_chord`, `b_1`, `b_2`, `top_chord`, `verticals`, `diagonals`, `nodes`, `ground`,
  `supports`, `dimensions`, `loads`, `load_1`, `load_3`, `V_A`, `V_B`, `node_numbers`, `node_1`, `forces`,
  `member_forces`, `force_b1`, `force_b2`, `member_labels`, `dimension_1`, `dimension_2`, `extension_lines`...
  `rockcompass elements steel_frame` lists them all.
- Pitched trusses and parallel-chord girders in Pratt, Howe or Warren patterns, and
  portal frames carrying a truss or solid-web rafters on pinned or fixed column bases.
- Joints and members are numbered left to right, so a statement can quote them; give
  loads on joints, or one load at every top-chord joint as purlins carry a roof.
- The truss is solved by the method of joints: reactions, the force in every member
  (+ tension, - compression), the largest tension and compression, zero-force members.
- The statement or its solution: reactions as named arrows ($V_A$, $H_A$, $V_B$) or with
  their values, member forces on or off, or the frame alone without loads.
- Lengths, slope and, for sections of the `steel_profile` catalogue, masses per member
  family and in total.
- **Checked:** even panels for a pitched truss, patterns that fit the shape, loads on
  existing joints, section families that the structure has, and m + r = 2j.
- **Facts:** `members` (count, lengths, total length, section, mass), `total_mass_kg`,
  `determinacy`, `reactions_kN`, `member_forces_kN`, `max_tension_kN`,
  `max_compression_kN`, `zero_force_members`.

### `steel_profile`: steel sections with their computed properties

<p align="center">
  <img src="docs/gallery/steel_profile/complete.png" alt="Section of an IPE 400 beam filled in blue, with its dimensions and properties" height="260">
</p>

<details>
<summary>Full JSON</summary>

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

</details>

**Required:** `profiles`, one name or several (`IPE 400`, `HEA 200`, `UPN 120`, `L 80x80x8`). Everything else has a
default.

- **Direction and place:** the section stands on its strong axis; several profiles are drawn side by side.
- **Show or hide:** `show` turns off the dimensions, the axes, the centroid, the properties or the radii;
  `"dimension_2": false`, `"z": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `hatching`, `sections`, `IPE_400`, `center_lines`, `axes`, `y`, `z`, `principal_axes`, `dimensions`,
  `dimension_1`, `dimension_2`, `radii`, `labels`, `leaders`, `r`, `centroid`, `names`, `name_ipe_400`, `properties`,
  `A`, `m`, `I_y`, `I_z`, `title`, `scale`... `rockcompass elements steel_profile` lists them all.
- Give only the designations: IPE 80 to 600, HEA 100 to 500, HEB 100 to 300, UPN 80 to
  300 and equal-leg angles from L 20x20x3 to L 120x120x12. The dimensions come from the
  standard catalogue.
- The true outline is drawn, root radii and sloped UPN flanges included, hatched as
  steel, with its dimensions, centroidal axes, the centroid distance of channels and
  angles, and on request the principal axes of an angle and the root radii.
- Area, mass per metre, Iy, Iz, Wel,y, Wel,z and radii of gyration are integrated over
  that outline: they agree with the published tables within about 2 %.
- All the sections of a figure share one scale, so their sizes compare at a glance; a
  much smaller section gets its own scale, written under its name.
- **Checked:** every designation is in the catalogue (the error lists the available
  ones), at most four sections per figure.
- **Facts:** for each section its `dimensions_mm`, `area_cm2`, `mass_kg_per_m`,
  `Iy_cm4`, `Iz_cm4`, `Wel_y_cm3`, `Wel_z_cm3`, `iy_cm`, `iz_cm`, the centroid distance
  of channels and angles, and `Iu_cm4`, `Iv_cm4`, `iv_cm` for angles.

### `reinforced_concrete`: reinforcement drawings with their steel areas

<p align="center">
  <img src="docs/gallery/reinforced_concrete/complete.png" alt="Section and elevation of a reinforced concrete beam, bars in red and stirrups in blue" height="220">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "element": "beam", "view": "section_and_elevation", "section_name": "A", "width": 20,
  "height": 40, "length": 400, "support_width": 20, "blinding": true,
  "bottom": [{"count": 3, "diameter": 14}],
  "top": {"count": 2, "diameter": 10},
  "stirrups": {"diameter": 6, "first": 7, "spacings": [{"count": 3, "spacing": 12}, {"spacing": 20}]},
  "show": {"dimensions": true, "bar_labels": true, "stirrup_spacing": true, "steel_area": false},
  "bar_notation": "phi", "decimal_sign": ".",
  "style": {
    "concrete": {"fill": "gray!15"},
    "stirrups": {"color": "blue!80!black", "width": 1.4},
    "bottom_1_bars": {"color": "red!80!black", "fill": "red!80!black"},
    "top_bars": {"color": "orange!90!black", "fill": "orange!90!black"},
    "bar_labels": {"bold": true},
    "dimensions": {"color": "gray!60!black"},
    "supports": {"fill": "brown!25"},
    "view_names": {"size": 11}
  }
}
```

</details>

**Required:** nothing: `element` is a `beam`, a `column` or a `footing` and every size has a default; `bottom`, `top`
and `stirrups` give the steel. Everything else has a default.

- **Direction and place:** `view` draws the section, the elevation or both; `top` and `bottom` say where the bars go.
- **Show or hide:** `show` turns off the dimensions, the names of the bars or the spacings; `"stirrups": false`,
  `"concrete": {"fill": "none"}`.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `concrete`, `stirrups`, `bottom_1_bars`, `top_bars`, `bars`, `labels`, `leaders`, `bar_labels`,
  `dimensions`, `dimension_1`, `dimension_2`, `view_names`, `scale`, `steel_area`, `hatching`, `supports`,
  `break_line`, `center_lines`, `axis_name`, `section_marks`, `stirrup_spacing`...
  `rockcompass elements reinforced_concrete` lists them all.
- Beams (section, elevation or both, up to three bottom layers and top bars),
  rectangular or circular columns with their ties, and pad footings (section and plan of
  the bottom mesh, starter bars), in centimetres with bar diameters in millimetres.
- Bars are placed inside the cover and the stirrups; stirrups follow your spacing runs
  from each support to mid-span and are drawn at their true positions, with the chain of
  spacings under the elevation. Long beams are drawn as a half elevation.
- A footing mesh is given by its bar count or by a maximum spacing.
- Bar marks in the notation you use: `3 Ø14`, `3 HA 14`, `3H14` or `3T14`.
- **Checked:** clear spacing between bars (at least the diameter and 2 cm), minimum and
  even bar counts in columns, mesh spacing up to 25 cm, cover, the column smaller than
  its footing, and fields that do not belong to the element.
- **Facts:** steel areas, effective depth d, steel ratio, clear spacings, stirrup and tie
  counts, and for a footing the true spacing of each mesh.

### `building_plan`: floor plans and foundation plans, with their quantities

<p align="center">
  <img src="docs/gallery/building_plan/complete.png" alt="Floor plan of a two-bedroom house with coloured rooms, doors and dimensions" height="300">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "figure": "plan", "title": "Two-bedroom house",
  "rooms": [
    {"name": "Living room", "x0": 0, "y0": 0, "x1": 5, "y1": 4},
    {"name": "Kitchen", "x0": 5, "y0": 0, "x1": 8, "y1": 2.5},
    {"name": "Shower", "x0": 5, "y0": 2.5, "x1": 8, "y1": 4},
    {"name": "Bedroom 1", "x0": 0, "y0": 4, "x1": 4, "y1": 7.5},
    {"name": "Bedroom 2", "x0": 4, "y0": 4, "x1": 8, "y1": 7.5}
  ],
  "openings": [
    {
      "room": "Living room", "side": "south", "position": 1.8, "width": 0.9, "type": "door",
      "hinge": "left", "opens_inside": true, "sill": 1
    },
    {
      "room": "Living room", "side": "west", "position": 1.2, "width": 1.2, "type": "window",
      "hinge": "left", "opens_inside": true, "sill": 1
    },
    {
      "room": "Living room", "side": "east", "position": 1, "width": 0.8, "type": "door",
      "opens_inside": false
    },
    {"room": "Kitchen", "side": "south", "position": 1, "width": 1, "type": "window"},
    {"room": "Shower", "side": "east", "position": 0.4, "width": 0.6, "type": "window"},
    {"room": "Shower", "side": "south", "position": 0.3, "width": 0.7, "type": "door", "hinge": "right"},
    {"room": "Bedroom 1", "side": "south", "position": 2.6, "width": 0.8, "type": "door"},
    {"room": "Bedroom 1", "side": "north", "position": 1.4, "width": 1.2, "type": "window"},
    {
      "room": "Bedroom 2", "side": "south", "position": 0.3, "width": 0.8, "type": "door",
      "hinge": "right"
    },
    {"room": "Bedroom 2", "side": "north", "position": 1.4, "width": 1.2, "type": "window"}
  ],
  "exterior_wall": 0.2, "interior_wall": 0.15, "wall_height": 3, "footing_width": 0.6,
  "footing_depth": 0.3,
  "show": {"dimensions": true, "room_names": true, "areas": true, "opening_widths": false, "north": true},
  "decimal_sign": ".",
  "style": {
    "exterior_walls": {"fill": "gray!70"},
    "interior_walls": {"fill": "gray!35"},
    "living_room": {"fill": "yellow!18"},
    "kitchen": {"fill": "orange!18"},
    "shower": {"fill": "cyan!18"},
    "bedroom_1": {"fill": "green!12"},
    "bedroom_2": {"fill": "green!12", "label": "Children"},
    "doors": {"color": "brown"}, "windows": {"color": "blue"}, "room_names": {"bold": true},
    "areas": {"color": "gray!60!black"},
    "dimensions": {"color": "gray!70!black"}
  }
}
```

</details>

**Required:** `rooms`, each with its corners in metres. Doors and windows go in `openings`. Everything else has a
default.

- **Direction and place:** a door opens where you say: `side` is the wall, `hinge` its end (`left` or `right`),
  `opens_inside` the room it opens into.
- **Show or hide:** `show` turns off the dimensions, the areas, the room names or the north; `"door_2": false` or
  `"kitchen": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `rooms`, `living_room`, `kitchen`, `shower`, `bedroom_1`, `bedroom_2`, `walls`, `exterior_walls`,
  `interior_walls`, `openings`, `doors`, `door_1`, `door_2`, `swing`, `opening_widths`, `windows`, `window_1`,
  `window_2`, `room_names`, `areas`, `dimensions`, `extension_lines`, `dimension_1`, `dimension_2`, `north`,
  `title`... `rockcompass elements building_plan` lists them all.
- Rooms are rectangles given by the axes of their walls; the tool finds the exterior
  walls and the partitions, closes the corners and the junctions.
- Doors open with their swing (two leaves when wide), windows show their glass; room
  names and floor areas in the rooms; chained dimensions at the wall axes and overall
  dimensions; a north arrow.
- A foundation plan draws the outline of the strip footings under every wall.
- For a statement, hide the areas and write the widths of the openings.
- **Checked:** rooms that do not overlap, unique names, openings on their wall and clear
  of the corners, no two openings on one wall overlapping.
- **Facts:** `rooms` (inside dimensions and area), `total_floor_area_m2`,
  `gross_floor_area_m2`, `overall_dimensions_m`, `exterior_walls_length_m`,
  `partitions_length_m`, `openings`, `walls` (gross, openings, net areas) and
  `foundations` (footing length and concrete).

### `building_section`: floors, flat roofs and timber trusses, with parts to name

<p align="center">
  <img src="docs/gallery/building_section/complete.png" alt="Section through a solid slab floor, with coloured materials and named parts" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "kind": "solid_slab_floor", "labels": "names", "dimensions": true,
  "title": "Solid slab floor on a load-bearing wall",
  "decimal_sign": ".", "slab_thickness": 15, "floor_finish": "tiles", "show_wall": true,
  "style": {
    "slab": {"fill": "gray!30"},
    "bars": {"color": "red!80!black", "fill": "red!80!black"},
    "screed": {"fill": "yellow!35"},
    "tiles": {"fill": "orange!60"}, "wall": {"fill": "brown!30"},
    "label_bars": {"label": "steel mesh", "color": "red!80!black"},
    "leaders": {"color": "gray", "width": 0.4},
    "dimensions": {"color": "blue!70!black"},
    "title": {"size": 12, "bold": true}
  }
}
```

</details>

**Required:** nothing: `kind` chooses the detail (`solid_slab_floor`, `beam_block_floor`, `batten_floor`, `flat_roof`,
`roof_truss`) and every size has a default. Everything else has a default.

- **Direction and place:** the slab spans to the right of its wall; `show_wall` takes the wall off.
- **Show or hide:** `labels` writes names, numbers or nothing; `"screed": false`, `"label_bars": false` or
  `"dimensions": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `wall`, `slab`, `bars`, `screed`, `tiles`, `break_line`, `dimensions`, `units`, `labels`, `label_tiles`,
  `label_screed`, `leaders`, `title`... `rockcompass elements building_section` lists them all.
- Five schematic sections of construction technology: rib-and-block floor, solid slab
  floor, timber floor on battens, flat roof with its layers, timber king post truss.
- Circled numbers for the student to name, or the names written for the lesson and the
  solution; the usual dimensions.
- **Checked:** known roof layers, put back in physical order; an upstand needs a
  waterproofing layer; a field of another kind is refused.
- **Facts:** `part_numbers` (the answer to "name the parts"), floor designation and
  depth, joists or battens per metre, fall and thicknesses of a screed to falls, rafter
  length and pitch of a truss.

### `wiring_diagram`: circuits of a dwelling

<p align="center">
  <img src="docs/gallery/wiring_diagram/complete.png" alt="Two-way switching with the lamp on and every conductor in its colour" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "One lamp from two places",
  "circuit": "two_way",
  "view": "multi_line",
  "state": [1, 1],
  "lamps": 1,
  "standard": "NF",
  "rating": 16,
  "section": 1.5,
  "lamp_power": "60 W",
  "voltage": "230 V",
  "orientation": "horizontal",
  "mirror": false,
  "earth": true,
  "show_ratings": true,
  "show_names": true,
  "show_conductors": true,
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 15,
  "language": "en",
  "style": {
    "live": {"color": "brown", "label": "L"},
    "neutral": {"color": "blue!75!black"},
    "earth": {"color": "green!60!black", "second_color": "yellow"},
    "travellers": {"color": "orange!90!black"},
    "switched_live": {"color": "violet"},
    "energised": {"width": 2},
    "lit_lamp": {"fill": "yellow!70"},
    "device_frames": {"color": "gray", "line": "dashed"},
    "contacts": {"width": 1.4},
    "terminals": {"size": 1.1, "fill": "white"},
    "S1": {"label": "S1"},
    "device_references": {"bold": true, "size": 9},
    "device_names": {"italic": true},
    "ratings": {"color": "red!80!black"}
  }
}
```

</details>

**Required:** the `circuit`. Everything else has a default: write only what you want to change.

- **Data:** `state` gives the positions of the switches: the live path is thicker and the lamps that are on are
  filled. Ratings and sections follow `standard`: `NF` (France, the default), `BS` (United Kingdom) or `none`.
- **Direction:** `mirror` puts the supply on the right; `orientation: "vertical"` draws the `developed` view from top
  to bottom.
- **Show or hide:** `earth`, `show_ratings`, `show_names`, `show_conductors`; `false` on any name of the style hides
  it (`"conductors": false` leaves the devices to wire).
- **Look:** each name takes a colour, or `color`, `second_color`, `fill`, `width`, `line`, `size`, `label`,
  `position`, `shift`... See [Style](#style-the-look-of-every-element).
- **Names:** `live`, `neutral`, `earth`, `travellers` (`traveller_1`, `traveller_2`), `switched_live`, `control_wire`,
  `energised`, `conductors`, `conductor_names`, `junctions`; `switch`, `two_way_switch`, `lamps`, `lit_lamp`,
  `sockets`, `relays`, `coils`, `breakers`, each device by its mark (`S1`, `E1`, `Q1`), `device_frames`, `contacts`,
  `terminals`, `device_references`, `device_names`, `ratings`, `sections`.
- **Views:** `multi_line` (every conductor), `single_line` (one line with the number of conductors), `developed` (the
  principle).
- **Facts:** the truth table of the switches, the conductors at each device, remarks when a limit is passed.

These are teaching diagrams, not documents of conformity: the [guide](src/rockcompass/tools/wiring_diagram/guide.md)
lists the sources and what is not checked.

### `distribution_board`: the board of a dwelling

<p align="center">
  <img src="docs/gallery/distribution_board/complete.png" alt="Single-line diagram of a small board: main breaker, two residual current devices and five circuits" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "The board of a small flat",
  "view": "single_line",
  "direction": "down",
  "standard": "NF",
  "main_rating": 45,
  "main_sensitivity": 500,
  "voltage": "230 V",
  "groups": [
    {
      "name": "kitchen",
      "rating": 63,
      "type": "A",
      "sensitivity": 30,
      "circuits": [
        {"kind": "cooker", "rating": 32, "section": 6},
        {"kind": "washing_machine", "rating": 20, "section": 2.5},
        {"kind": "sockets", "points": 8, "rating": 20, "section": 2.5}
      ]
    },
    {
      "name": "rooms",
      "rating": 63,
      "type": "AC",
      "sensitivity": 30,
      "circuits": [
        {"kind": "lighting", "points": 8, "rating": 16, "section": 1.5},
        {"kind": "water_heater", "rating": 20, "section": 2.5, "power": "2200 W"}
      ]
    }
  ],
  "show_numbers": true,
  "show_sections": true,
  "show_points": true,
  "statement": false,
  "results": true,
  "digits": 3,
  "width": 16,
  "language": "en",
  "style": {
    "busbar": {"width": 2.6, "color": "orange!80!black"},
    "supply": {"width": 1.4},
    "main_name": {"label": "main breaker"},
    "rcd": {"color": "blue!70!black"},
    "breakers": {"width": 1.1},
    "cooker": {"color": "red!75!black"},
    "lighting": {"color": "teal"},
    "circuit_wires": {"width": 1.2},
    "conductor_strokes": {"show": true, "size": 1},
    "ratings": {"bold": true},
    "sections": {"color": "gray!80!black"},
    "circuit_names": {"size": 8, "italic": true}
  }
}
```

</details>

**Required:** the `circuits`, or the `groups` that hold them. Everything else has a default: write only what you want
to change.

- **Data:** the list of the circuits is enough: ratings, sections and residual current devices are filled in from the
  `standard`.
- **Direction:** `direction: "up"` feeds the board from below, the circuits going up.
- **Show or hide:** `show_numbers`, `show_sections`, `show_points`; `false` on any name of the style hides it
  (`"main_breaker": false`).
- **Look:** each name takes a colour, or `color`, `fill`, `width`, `line`, `size`, `label`, `rotate`, `position`,
  `shift`... See [Style](#style-the-look-of-every-element).
- **Names:** `supply`, `busbar`, `circuit_wires`, `conductor_strokes`; `main_breaker`, `main_name`, `rcd` (`F1`,
  `F2`), `breakers` (`Q1`, `Q2`...); a whole circuit by its kind (`lighting`, `cooker`) or its number (`circuit_1`);
  `device_references`, `ratings`, `sections`, `rcd_types`, `sensitivities`, `circuit_names`, `point_counts`; on the
  panel `enclosure`, `rails`, `modules`, `levers`.
- **Views:** `single_line`, and `panel`, the front of the board module by module.
- **Facts:** every breaker, the currents, the rating each residual current device needs, and remarks: too many points,
  a section too small, a wrong type.

A teaching diagram, as above.

### `electrical_plan`: the installation on the plan

<p align="center">
  <img src="docs/gallery/electrical_plan/complete.png" alt="Plan of a bedroom and a hall with coloured lights, switches, sockets and a legend on the right" height="230">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Lights and sockets of a bedroom and its hall",
  "standard": "NF",
  "rooms": [
    {"name": "Bedroom", "x0": 0, "y0": 0, "x1": 4, "y1": 3.5, "lights": 1, "sockets": 3},
    {"name": "Hall", "x0": 4, "y0": 0, "x1": 6.5, "y1": 3.5, "lights": 1}
  ],
  "openings": [
    {"room": "Bedroom", "side": "east", "position": 1.2, "width": 0.8, "type": "door", "hinge": "left", "opens_inside": true},
    {"room": "Bedroom", "side": "west", "position": 1.4, "width": 1.2, "type": "window"},
    {"room": "Hall", "side": "south", "position": 0.8, "width": 0.9, "type": "door"}
  ],
  "devices": [
    {"kind": "socket", "room": "Hall", "side": "north", "position": 1.2, "circuit": "2"}
  ],
  "exterior_wall": 0.2,
  "interior_wall": 0.1,
  "show_links": true,
  "show_references": true,
  "show_room_names": true,
  "dimensions": true,
  "legend": true,
  "statement": false,
  "width": 15,
  "language": "en",
  "style": {
    "walls": {"fill": "gray!70"},
    "floor_1": {"fill": "yellow!12"},
    "floor_2": {"fill": "blue!6"},
    "doors": {"color": "brown"},
    "windows": {"color": "blue!60!black"},
    "lights": {"color": "orange!90!black", "size": 1.1},
    "sockets": {"color": "blue!75!black"},
    "switch": {"color": "red!80!black"},
    "links": {"color": "red!60!black", "line": "dashed", "width": 0.7},
    "room_names": {"size": 10},
    "device_references": {"size": 8},
    "dimensions": {"color": "gray!80!black"},
    "legend": {"position": "right"}
  }
}
```

</details>

**Required:** the `rooms`, with their corners. `"lights": 1, "sockets": 4` in a room is enough for the rest.
Everything else has a default: write only what you want to change.

- **Data:** switches go beside the doors, sockets along the walls; `devices` places them where you want. Rooms and
  openings are those of `building_plan`.
- **Show or hide:** `show_links`, `show_references`, `show_room_names`, `dimensions`, `legend` (with no device, a plan
  to complete); `false` on any name of the style hides it (`"swing": false`).
- **Look:** each name takes a colour, or `color`, `fill`, `width`, `line`, `size`, `label`, `position`, `shift`... The
  `legend` goes to a side with `position`. See [Style](#style-the-look-of-every-element).
- **Names:** `walls` (`exterior_walls`, `interior_walls`), `floors` (`floor_1`, or `floor_hall` by the name of the
  room), `doors`, `swing`, `windows`, `dimensions`; `lights`, `switch`, `sockets` and each kind (`two_way_switch`,
  `cooker_socket`, `smoke_detector`), each device by its mark (`E1`, `S1`, `X1`), `links` (`link_S1`),
  `device_references`, `circuit_names`, `room_names` (`room_1`), `legend`, `key_names`.
- **Facts:** devices of each room, lights of each switch, points of each circuit, remarks.

A teaching diagram, as above: places and heights are not checked.

### `sheet_metal`: developments of sheet metal parts

<p align="center">
  <img src="docs/gallery/sheet_metal/complete.png" alt="Frustum and its development, with coloured generatrices" height="260">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "part": "frustum", "figure": "part_and_development", "thickness": 3,
  "diameter_type": "outside", "generatrices": 16, "height": 300, "large_diameter": 500,
  "small_diameter": 150,
  "show": {"dimensions": true, "generatrices": true, "values": true, "table": false},
  "decimal_sign": ".",
  "style": {
    "development": {"fill": "cyan!15", "color": "blue!80!black", "width": 1.6},
    "elevation": {"fill": "gray!12"},
    "generatrices": {"color": "orange!80!black", "width": 0.5},
    "generatrix_numbers": {"size": 7, "color": "orange!60!black"},
    "center_lines": {"color": "red!70!black"},
    "dimensions": {"color": "gray!60!black"},
    "construction_lines": {"color": "gray", "line": "dashed"},
    "view_names": {"bold": true},
    "theta": {"color": "red!80!black"}
  }
}
```

</details>

**Required:** `part`; each part has its sizes (here `height`, `large_diameter` and `small_diameter`). Everything else
has a default.

- **Direction and place:** `figure` draws the part, its development or both.
- **Show or hide:** `show` turns off the dimensions, the generatrices or their numbers; `"construction_lines": false`,
  `"dimension_4": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `elevation`, `center_lines`, `generatrices`, `dimensions`, `varnothing`, `dimension_3`, `plan_view`,
  `generatrix_numbers`, `view_names`, `development`, `construction_lines`, `points`, `S`, `dimension_4`,
  `dimension_5`, `sector_angle`, `theta`, `scale`.
- Six parts of plate work: cylindrical shell, cylinder cut by an oblique plane, frustum of
  a cone, branch pipe on a main pipe, segmented elbow and a part bent in a press brake.
- The part in elevation with a half plan divided into numbered generatrices, and its
  development drawn from the computed values, always on the mean diameter; diameters
  may be given as mean, inside or outside diameters.
- A table of the generatrix lengths on request; for a statement, `"values": false`
  draws the development and leaves R, r, theta and the lengths to compute.
- **Checked:** the fields of each part, a sheet thinner than the part, a frustum, a
  branch and an elbow that can be built, n flats and n - 1 bends.
- **Facts:** mean diameters, developed length and generatrix lengths; for a frustum the
  slant height, radii R and r and the sector angle theta; for an elbow the cut angle;
  for a bent part the bend allowances, the developed length and the blank.

### `project_schedule`: PERT, MPM and Gantt

<p align="center">
  <img src="docs/gallery/project_schedule/complete.png" alt="Gantt chart of a building site with its critical path in red" height="260">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "tasks": [
    {"id": "A", "duration": 2, "workers": 3, "label": "Site setup"},
    {"id": "B", "duration": 4, "predecessors": ["A"], "workers": 5, "label": "Earthworks"},
    {"id": "C", "duration": 6, "predecessors": ["A"], "workers": 1, "label": "Order of steel"},
    {"id": "D", "duration": 5, "predecessors": ["B"], "workers": 6, "label": "Foundations"},
    {"id": "E", "duration": 3, "predecessors": ["B"], "workers": 4, "label": "Drainage"},
    {"id": "F", "duration": 4, "predecessors": ["C", "D"], "workers": 5, "label": "Steel frame"},
    {"id": "G", "duration": 3, "predecessors": ["D", "E"], "workers": 4, "label": "Ground slab"},
    {"id": "H", "duration": 3, "predecessors": ["F"], "workers": 3, "label": "Roofing"},
    {"id": "I", "duration": 2, "predecessors": ["G", "H"], "workers": 2, "label": "Finishes"}
  ],
  "duration_unit": "days", "figure": "gantt", "solution": true,
  "show": {
    "durations": true, "dates": true, "critical_path": true, "floats": true, "bars": true,
    "curve": true, "ranks": true, "workers": true, "labels": true
  },
  "calendar": {"start": "2027-01-25", "working_days": ["mon", "tue", "wed", "thu", "fri"]},
  "gantt_schedule": "earliest", "rank_column": true, "decimal_sign": ".",
  "style": {
    "bars": {"fill": "cyan!35", "color": "cyan!50!black"},
    "critical_path": {"fill": "red!45", "color": "red!70!black"},
    "floats": {"color": "gray", "line": "dotted"},
    "C": {"fill": "yellow!50"}, "grid": {"color": "gray!35"}, "months": {"bold": true},
    "task_names": {"size": 8}, "legend": {"size": 8}
  }
}
```

</details>

**Required:** `tasks`, each with its `id`, its `duration` and its `predecessors`. Everything else has a default.

- **Direction and place:** `gantt_schedule` places the bars at the `earliest` or at the `latest` dates; `calendar`
  gives real days.
- **Show or hide:** `show` turns off the floats, the critical path, the dates or the names; `"E": false` hides one
  task, `"months": false` a header.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `descriptions`, `bars`, `critical_path`, `grid`, `frame`, `rows`, `time_axis`, `tasks_title`, `days`,
  `months`, `tasks`, `A`, `B`, `C`, `D`, `E`, `F`, `G`, `H`, `I`, `task_names`, `floats`, `float_c`, `float_e`,
  `float_g`, `legend`.
- Tasks with their predecessors, durations and workers; one call per figure: the
  precedence table, the table of ranks, the PERT network (activity on arrow), the MPM
  network (activity on node), the Gantt chart and the workload histogram.
- Computed: ranks, earliest and latest dates, total and free floats, critical tasks and
  every critical path, the dummy tasks of the PERT network, workers per unit of time,
  and real dates over working days when a calendar is given.
- Each figure is a statement by default (empty dates, blank Gantt grid, empty ranks) and
  the full solution with `"solution": true`; cycles and unknown predecessors are
  rejected with the cycle named.

### `mechanical_drawing`: views of a machined part

<p align="center">
  <img src="docs/gallery/mechanical_drawing/complete.png" alt="Flange in section and seen from above, with blue hatching and red centre lines" height="300">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "name": "Flange", "material": "cast_iron",
  "base": {"type": "disc", "diameter": 160, "thickness": 15, "chamfer": 0},
  "features": [
    {"type": "bore", "diameter": 80, "start_angle": 0},
    {"type": "hole_circle", "diameter": 12, "count": 8, "pitch_diameter": 120, "start_angle": 22.5}
  ],
  "views": ["front", "top"], "section": true,
  "show": {"hidden_edges": true, "dimensions": true, "axes": true, "title_block": true, "mass": true},
  "decimal_sign": ".",
  "style": {
    "outlines": {"width": 1.6},
    "hatching": {"color": "blue!70!black", "width": 0.4},
    "center_lines": {"color": "red!80!black"},
    "dimensions": {"color": "gray!60!black"},
    "view_names": {"bold": true},
    "section_marks": {"color": "red!80!black"},
    "title_block": {"fill": "yellow!15"}
  }
}
```

</details>

**Required:** `base`, the starting solid. The machining goes in `features`. Everything else has a default.

- **Direction and place:** `views` lists the faces to draw (`front`, `top`, `left`, `right`, `iso`...), in first-angle
  projection.
- **Show or hide:** `show` turns off the hidden edges, the dimensions, the axes, the title block or the mass;
  `"section_marks": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `front_view`, `hatching`, `top_view`, `outlines`, `hidden_edges`, `view_names`, `center_lines`,
  `section_marks`, `dimensions`, `dimension_1`, `varnothing`, `labels`, `leaders`, `title_block`.
- A block, a flat disc or a stepped shaft, with drilled and counterbored holes,
  counterbores, a central bore, circles of holes, pockets, slots, bosses, grooves and
  keyways: the part is described by its features, never by lines.
- The solid is built and every view is computed from it in first-angle projection:
  front, top, left, right, bottom and isometric views, hidden edges dashed, the section
  A-A hatched and marked on the top view, axes and centre lines.
- Dimensions taken from the parameters (overall sizes, hole positions in chains, notes
  per group of equal holes, shaft diameters and step lengths), and a title block with
  the standard scale and the mass.
- For a statement, `blank_views` lays out empty frames for the student to draw, and
  `"mass": false` leaves the mass to compute.
- **Checked:** each feature on a base that can take it, inside the part and shallower
  than it, counterbores wider and shallower than their holes, holes of a circle apart,
  grooves and keyways on one step and clear of the chamfers.
- **Facts:** overall dimensions, volume and mass from the density of the material, the
  list of holes, the views drawn and those left blank.

### `foundation_section`: wall foundations with their bill of quantities

<p align="center">
  <img src="docs/gallery/foundation_section/complete.png" alt="Section through a wall and its strip footing, with a colour for each material" height="300">
</p>

<details>
<summary>Full JSON</summary>

```json
{
  "title": "Section through a facade wall", "lean_thickness": 5, "lean_overhang": 5,
  "footing_width": 60, "footing_height": 20, "wall_thickness": 20, "wall_height": 320,
  "wall_material": "blocks", "ring_beam_height": 20, "ground_above_footing": 10,
  "trench_overwidth": 0, "labels": "names", "dimensions": true, "wall_length": 24,
  "cement_reinforced": 350, "cement_lean": 150, "cement_bag": 50, "decimal_sign": ".",
  "style": {
    "footing": {"fill": "gray!35"}, "lean": {"fill": "gray!15"}, "wall": {"fill": "orange!25"},
    "ring_beam": {"fill": "red!25"},
    "backfill": {"fill": "brown!20"},
    "ground": {"color": "brown!70!black"},
    "label_wall": {"label": "block wall"},
    "label_footing": {"bold": true},
    "dimensions": {"color": "blue!70!black"},
    "title": {"size": 12, "bold": true}
  }
}
```

</details>

**Required:** nothing: every size has a default. Give `wall_length` to get the quantities. Everything else has a
default.

- **Direction and place:** the ground is on the left of the wall; `floor` adds a slab on the other side.
- **Show or hide:** `labels` writes names, numbers or nothing; `"trench": false`, `"backfill": false` or
  `"dimensions": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`, `size`, `label`, `write`,
  `position`... See [Style](#style-the-look-of-every-element).
- **Names:** `ground`, `trench`, `hatching`, `backfill`, `lean`, `footing`, `wall`, `ring_beam`, `break_mark`,
  `leaders`, `labels`, `label_lean`, `label_footing`, `label_sloped_top`, `label_ring_beam`, `dimensions`,
  `dimension_1`, `dimension_2`, `extension_lines`, `ground_name`, `title`, `scale`...
  `rockcompass elements foundation_section` lists them all.
- The cross-section of a quantity surveying exercise: blinding, footing with a sloped
  top, wall in blocks, bricks, rubble stone or concrete, ring beam, trench, backfill,
  natural ground and a slab on hardcore, dimensioned in cm at a standard scale.
- A tall wall is drawn broken, its true height dimensioned.
- Parts named with leader lines, or numbered so that a statement can say "compute the
  volume of part 2".
- **Checked:** the wall is thinner than the footing, the natural ground lies between
  the footing and the top of the wall.
- **Facts:** trench width and depth, volumes of excavation, blinding, footing, sloped
  top, ring beam, reinforced concrete, backfill and surplus spoil, masonry area and
  number of units, cement in kg and in bags, slab and hardcore per metre.

## Examples and tests

### Examples

Every tool ships with ready-made specifications, 503 in all, written to be used as they
are or as a starting point. They live next to each tool, in
`src/rockcompass/tools/<tool>/examples/`, and are reached from anywhere:

```bash
rockcompass example beam                       # the names of the beam examples
rockcompass example beam simply_supported      # one of them, as JSON
rockcompass example beam simply_supported | rockcompass draw beam - -o beam.png --facts
```

```python
import rockcompass as rc

specs = rc.examples("ternary")                 # {name: specification}
figure = rc.draw("ternary", specs["qapf_granitoids"])
```

The [gallery](docs/gallery/README.md) shows every example with its JSON and its facts, one page per tool.
It is rebuilt by `python scripts/build_gallery.py`, which draws each example to PNG and
SVG.

### Tests

The test suite has about 1,900 tests:

- every tool has its own file in [`tests/`](tests), which checks the validation, the
  computed facts against values worked out by hand, and the TikZ produced;
- every example and every JSON block of this README is validated and drawn
  ([`tests/test_examples.py`](tests/test_examples.py),
  [`tests/test_readme.py`](tests/test_readme.py));
- the command line, the MCP server, the agent skill, the choice of the engine and
  `rockcompass setup` have their own tests.

```bash
pip install -e ".[test,mcp,typst]"
pytest                # tests that compile are skipped when their engine is missing
```

Three scripts check the two engines on every example: `scripts/scene_bench.py` (the LaTeX
figure unchanged against a git revision, and how far Typst is from it),
`scripts/text_fuzz.py --engine typst` (hostile text in every field, compiled by Typst) and
`scripts/build_engine_comparison.py` (the pictures and measurements of
[LaTeX or Typst](#latex-or-typst)).

Four workflows check RockCompass on GitHub:

| Workflow | When | What it checks |
| --- | --- | --- |
| [`ci.yml`](.github/workflows/ci.yml) | every push and pull request | the whole suite on Python 3.9 to 3.13 |
| [`release.yml`](.github/workflows/release.yml) | every push to `second` and `main`, and before publishing | builds the three packages, installs `rockcompass[mcp]` in a fresh Python on Windows, macOS (Intel and Apple silicon) and Linux (x86-64 and ARM64), cuts the network and draws every tool |
| [`tex-bundle.yml`](.github/workflows/tex-bundle.yml) | when the LaTeX preamble changes | compiles all the examples with Tectonic, then again with the network cut on the five systems |
| [`install-check.yml`](.github/workflows/install-check.yml) | when the rendering code changes | measures the time and size of an installation on each system |
## Writing your own tool

A tool is a Pydantic model for its specification and a class that turns it into a
figure. Register it and every function and command of RockCompass can use it.

```python
import rockcompass as rc
from rockcompass import BaseTool, Spec, register
from rockcompass.render import safe_text


class LabelSpec(Spec):
    text: str
    width: float = 3.0


@register
class LabelTool(BaseTool):
    name = "label"
    summary = "A framed text label."
    spec_model = LabelSpec
    reads_tikz = True          # Typst draws it too, from this TikZ

    def to_tikz(self, spec: LabelSpec) -> str:
        return (
            "\\begin{tikzpicture}\n"
            f"\\node[draw, rounded corners, text width={spec.width}cm, align=center] {{{safe_text(spec.text)}}};\n"
            "\\end{tikzpicture}"
        )

    def facts(self, spec: LabelSpec) -> dict:
        return {"characters": len(spec.text)}


rc.draw("label", {"text": "Hello, RockCompass!"}).save("label.png")
```

`Spec` forbids unknown fields, so a misspelled key is reported instead of being ignored,
and it accepts the other spellings of each field name described in
[Field names](#field-names). Type colour fields as `Color` and anchors as `Anchor`
(from `rockcompass.tools._base`), and put free text through `safe_text`, `safe_math` or
`safe_mixed` from `rockcompass.render.escape`.
With `reads_tikz`, Typst draws the tool from its TikZ when RockCompass's reader knows every
command it uses; otherwise the figure falls back to LaTeX with a `RockCompassWarning`. A tool
can instead implement `to_scene` and describe its figure once, as a scene
(`rockcompass.scene`), which is written as TikZ for LaTeX and as Typst for Typst.
A tool may also set `aliases` and `domain`, and ship a `guide.md` and an `examples/`
folder of JSON files next to its module; `guide()` and `examples()` read them from there.
The LaTeX preamble (TikZ, PGFPlots, tkz-tab, tkz-euclide, tkz-graph, CircuiTikZ, chemfig,
mhchem, tikz-3dplot) is in
[`render/preamble.py`](src/rockcompass/render/preamble.py).

## Roadmap

Not built yet:

- more tools: molecular genetics (transcription, translation, mutations, linkage maps,
  gels, restriction maps), rectified and smoothed signals, probability trees,
  shortest paths, and a second geology pack (Hjulstrom diagram, time scale, hypsometric curve, P-T paths);
- `describe()`: a figure from a sentence in plain language, through a language model that
  fills a specification which RockCompass then validates;
- figure from a photo: a photographed diagram (a blackboard, an old exam) is recognised
  and redrawn with the matching RockCompass tool, exact and editable;
- integration in [RockTranslate](https://github.com/PerfectWin7777/rocktranslate).

## Development

```bash
git clone https://github.com/PerfectWin7777/rockcompass.git
cd rockcompass
pip install -e ".[test,mcp,typst]"
pytest                                # compile tests are skipped when their engine is missing
python scripts/build_gallery.py       # regenerate docs/gallery
python scripts/build_pipeline_diagram.py docs/assets/pipeline.svg   # regenerate the diagram
python scripts/measure_install.py downloads --out docs/assets/engines/downloads.json
python scripts/build_engine_comparison.py --readme   # LaTeX/Typst pictures and measurements
```

Branches follow the same flow as RockTranslate:

| Branch | Role |
| --- | --- |
| `dev` | Day-to-day development. Every push runs the tests. |
| `second` | Staging. Builds the three packages exactly as a release would and tests their installation. |
| `main` | Releases. Pushing builds and tests the packages; publishing is started by hand. |

The repository builds three distributions: `rockcompass-core` (the root
`pyproject.toml`), `rockcompass-tex` (built by `scripts/build_packages.py` from
[`packaging/rockcompass-tex/`](packaging/rockcompass-tex), one wheel for each system)
and `rockcompass` (the package that depends on the other two). A release is published
from `main` by running the Release workflow by hand with `publish` ticked: it publishes
to PyPI through trusted publishing and creates the GitHub release. Pre-release versions
(`.dev`, `a`, `b`, `rc`) never create a GitHub release.

The logo, icon, favicons and social preview live in `docs/assets/`. They are plain SVG
generated by `scripts/brand/make_brand.py` (Inter Display, SIL Open Font License), with
PNG copies for places that do not show SVG.

## License

[MIT](LICENSE) © 2026 Tony Winter (PerfectWin)

The outlines, rivers, lakes and cities of `school_map` come from
[Natural Earth](https://www.naturalearthdata.com), which is in the public domain; they
are simplified by [`scripts/build_map_data.py`](scripts/build_map_data.py).
