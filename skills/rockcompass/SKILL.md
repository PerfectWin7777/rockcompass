---
name: rockcompass
description: Draw exact scientific and teaching figures (sign and variation tables, function plots, statistical charts, graphs, solved electrical circuits, AC phasors, RC/RL/RLC transients, plane and space geometry, mechanics and optics diagrams, electric and magnetic fields, induction, molecules and chemical equations, beam shear and moment diagrams, steel sections, trusses, reinforced concrete, building plans, foundation and building sections, sheet metal developments, machined parts, PERT and Gantt schedules, history timelines, school maps, stereonets, rose diagrams, ternary diagrams, stratigraphic logs, geological cross-sections, grain-size curves and soil classes, Punnett squares, pedigrees, climate diagrams, age pyramids, truth tables, Karnaugh maps, logic gates, timing diagrams) from a JSON specification with the rockcompass Python package, and get the values it computes. Use it when the user wants a figure, diagram, table or schematic for a course, an exercise, a paper or a report, or its LaTeX/TikZ source.
---

# RockCompass

RockCompass turns a JSON specification into an exact figure, rendered with
LaTeX (TikZ) to PNG, PDF or SVG, and returns the **facts**: the values it
computed (roots and extrema, images of a lens, currents, volumes, section
shapes, distances...). You describe *what* to draw; RockCompass computes
*where* everything goes, so the figure is right by construction.

## Setup

```bash
pip install rockcompass        # Python 3.9+
rockcompass doctor             # checks LaTeX, which rendering needs
```

Rendering PNG, PDF and SVG needs a LaTeX distribution (TeX Live, MiKTeX or
MacTeX). Without one, `validate`, the facts and the LaTeX source (`tikz`)
still work. If `rockcompass` is not installed and you cannot install it, say
so instead of drawing the figure another way.

## Workflow

1. Pick the tool from the table below.
2. Read its reference, `references/<tool>.md`, before writing anything. It
   gives every field, the rules, the facts and a complete example. Examples
   that already work are in `examples/<tool>/`.
3. Write the specification to a JSON file and render it:

   ```bash
   rockcompass draw <tool> spec.json -o figure.png --facts
   ```

   `-o` picks the format by extension: `.png`, `.pdf`, `.svg`, `.jpg`,
   `.webp`, `.tex` (a complete document) or `.tikz` (the picture only, to
   paste into a document). `--dpi 300` sets the PNG resolution. SVG is
   converted in pure Python (glyphs as paths, hatching as real clipped
   lines, gradients as SVG gradients), so it opens and edits the same in
   Inkscape, Illustrator or a browser; `--svg-converter dvisvgm` picks an
   external converter instead.
   For a book, a paper or a slide, give the space the figure goes into:
   `--print-width 80mm --font-size 9` (or `"layout": {"print_width":
   "80mm", "font_size": 9}` in the specification). The file is then that
   wide, margin included, with its normal text in 9 pt: only the geometry
   follows the width, so labels stay readable. If the figure cannot get that
   narrow without labels overlapping, it stops at the narrowest readable width
   and the facts say so (`layout.min_width_mm`).
4. If the specification is refused, the message lists every problem with
   where it is (`steps.3 (section): ...`). Fix those fields and run again.
5. Read the facts printed by `--facts` and check them against the question
   before you rely on the figure or quote a value.

From Python:

```python
import rockcompass as rc

fig = rc.draw("geometry3d", spec)   # dict or JSON string
fig.save("cube.png", dpi=300)
print(fig.facts)
print(fig.tikz)
```

Other commands: `rockcompass list`, `rockcompass guide <tool>`,
`rockcompass example <tool> [name]`, `rockcompass validate <tool> spec.json`,
`rockcompass tikz <tool> spec.json [--full]`, `rockcompass schema <tool>`.

## Rules

- Give the data, not the drawing: a function, a construction, a circuit, a
  lens and an object. Do not compute coordinates, images, roots or hidden
  edges yourself when the tool does it.
- Follow the reference exactly: unknown fields are refused, not ignored.
- Write labels in the language of the user, Arabic included (RockCompass
  then draws with Typst or LuaLaTeX by itself); formulas in LaTeX math
  (`"f'(x)"`, `"\\vec{u}"`).
- One figure per specification. For several figures, run several specs.

## Tools

| Tool | Domain | Draws | Reference |
| --- | --- | --- | --- |
| `ac_circuit` | physics | The sinusoidal regime: Fresnel's phasors of RLC circuits, voltage and current against time, resonance and bandwidth, triangle of powers and power factor correction, balanced three-phase systems, with impedances, phases, currents and powers computed. | [references/ac_circuit.md](references/ac_circuit.md) |
| `age_pyramid` | geography | Population pyramids by age and sex, in counts or per cent, with the shares under 15 and over 65, dependency ratio, median age and sex ratio, and the outline of another year to compare | [references/age_pyramid.md](references/age_pyramid.md) |
| `beam` | engineering | Beams on supports: reactions, shear force, bending moment and deflection diagrams. | [references/beam.md](references/beam.md) |
| `building_plan` | engineering | Floor plan or foundation plan of a building from its rooms and openings: walls, doors with their swing, windows, chained dimensions, floor areas and quantities. | [references/building_plan.md](references/building_plan.md) |
| `building_section` | engineering | Schematic sections of floors (rib and block, solid slab, timber), flat roofs and timber trusses, with numbered parts to name. | [references/building_section.md](references/building_section.md) |
| `charged_particle` | physics | Charged particles in electric and magnetic fields: deflection between plates and on a screen, circles in a magnetic field, mass spectrograph, velocity selector, cyclotron and Hall effect, with speeds, radii and deflections computed. | [references/charged_particle.md](references/charged_particle.md) |
| `chart` | statistics | Statistical charts (bars, stems, histograms, lines, scatter with regression, box plots, pies) and periodic signals. | [references/chart.md](references/chart.md) |
| `chemistry` | chemistry | Chemistry: molecules drawn from SMILES (skeletal, condensed or developed formulas, laid out by RockCompass), chemical equations checked and balanced, and reaction schemes with conditions, with formulas, molar masses and functional groups computed. | [references/chemistry.md](references/chemistry.md) |
| `circuit` | physics | Electrical circuits: resistors, capacitors, coils, sources, meters, switches, oscilloscope. | [references/circuit.md](references/circuit.md) |
| `climate_chart` | geography | Climate diagrams of a station: monthly precipitation and temperature on axes scaled P = 2T (Gaussen), the dry months, annual totals and the Koppen-Geiger climate type | [references/climate_chart.md](references/climate_chart.md) |
| `cross_section` | geology | Topographic profiles and geological cross-sections, built from what is given: points or a DEM for the profile; contacts with dips, faults, unconformities, dykes and wells for the section; or a vector geological map that the tool reads along the line | [references/cross_section.md](references/cross_section.md) |
| `dipole_characteristic` | physics | Current-voltage characteristics: resistors, generators, motors and electrolysers, diodes, LEDs, Zener diodes, lamps, measured points with their fitted line, receivers in series, and the operating point computed where a generator meets a receiver. | [references/dipole_characteristic.md](references/dipole_characteristic.md) |
| `electric_field` | physics | Electric fields: field lines, equipotentials and Coulomb forces of point charges, the field at any point, a plane capacitor with a charged drop, a charged pendulum in equilibrium, a dipole and its couple. | [references/electric_field.md](references/electric_field.md) |
| `foundation_section` | engineering | Cross-section of a wall on a strip footing (blinding, footing, wall, ring beam, trench, backfill, slab), with the quantities of a bill of quantities. | [references/foundation_section.md](references/foundation_section.md) |
| `geometry2d` | mathematics | Plane geometry constructions (points, lines, circles, triangles, transformations) with measures. | [references/geometry2d.md](references/geometry2d.md) |
| `geometry3d` | mathematics | Space geometry: cubes, prisms, pyramids, cylinders, cones and spheres with their hidden edges computed, sections by a plane, projections, intersections, planes and vectors, with volumes, areas, distances and angles. | [references/geometry3d.md](references/geometry3d.md) |
| `grain_size` | geology | Particle-size distribution curves from a sieve analysis (masses or percentages) and hydrometer points: D10, D30, D60, Cu, Cc, fractions, Folk and Ward parameters, the Casagrande plasticity chart, and the USCS, AASHTO and GTR classes; statement or solution. | [references/grain_size.md](references/grain_size.md) |
| `graph` | mathematics | Graphs (vertices and edges), directed or not, weighted or not. | [references/graph.md](references/graph.md) |
| `induction` | physics | Electromagnetic induction: rod on rails, magnet and coil (Lenz's law), frame that crosses a field, alternator, coil in a changing field, self-induction, transformer, with fluxes, emfs, currents and forces computed and drawn against time. | [references/induction.md](references/induction.md) |
| `karnaugh_map` | computing | Karnaugh maps of 2 to 4 variables in Gray code: the ones, zeros and don't cares, the groups of a minimal sum of products or product of sums circled in colour, wrapping round the edges | [references/karnaugh_map.md](references/karnaugh_map.md) |
| `laplace_force` | physics | The force of a magnetic field on a current: rod on horizontal or inclined rails, hanging and pivoted rods in equilibrium, Barlow's wheel, couple on a coil, moving coil meter, Cotton's balance, parallel conductors, with forces, angles and moments computed. | [references/laplace_force.md](references/laplace_force.md) |
| `logic_diagram` | computing | Logic gate diagrams of Boolean expressions with input rails and their complements, in ANSI, IEC or IEEE symbols, as written, simplified, or with NAND or NOR gates only | [references/logic_diagram.md](references/logic_diagram.md) |
| `magnetic_field` | physics | Magnetic fields: field lines of straight wires, loops, solenoids, Helmholtz coils, bar and horseshoe magnets, the field at any point, the curve along an axis, compass needles and the Earth's field. | [references/magnetic_field.md](references/magnetic_field.md) |
| `mechanical_drawing` | engineering | Machined parts described by their features (block, disc or stepped shaft; holes, counterbores, bores, pockets, slots, bosses, grooves, keyways), drawn in first-angle views with hidden edges, a section and dimensions, with the mass computed. | [references/mechanical_drawing.md](references/mechanical_drawing.md) |
| `mechanics` | physics | Mechanics diagrams: inclines, blocks, pulleys and ropes, springs, beams and supports, forces, projectiles and orbits, with components, resultants and support reactions computed. | [references/mechanics.md](references/mechanics.md) |
| `optics` | physics | Geometrical optics: thin lenses and lens systems with their characteristic rays and images, plane and spherical mirrors, refraction at a boundary and prisms, with images, magnifications and angles computed. | [references/optics.md](references/optics.md) |
| `oscilloscope` | physics | The screen of an oscilloscope with one or two signals (sine, square, triangle, sawtooth, rectified), its sensitivities and time base, the period, peak and phase shift read on it, or a Lissajous figure. | [references/oscilloscope.md](references/oscilloscope.md) |
| `pedigree` | biology | Pedigrees in genetics: generations laid out and numbered, standard symbols, the modes of inheritance that can explain the tree and the genotypes deduced for a chosen mode | [references/pedigree.md](references/pedigree.md) |
| `plot` | mathematics | Graphs of functions: curves, asymptotes, tangents, areas, points, with PGFPlots. | [references/plot.md](references/plot.md) |
| `project_schedule` | engineering | Project planning: precedence and ranks tables, PERT and MPM networks, Gantt charts and workload histograms, with dates, floats and the critical path computed. | [references/project_schedule.md](references/project_schedule.md) |
| `punnett_square` | biology | Punnett squares of genetic crosses: gametes, offspring, genotypic and phenotypic ratios, with dominance, incomplete dominance, codominance, multiple alleles and X-linked genes | [references/punnett_square.md](references/punnett_square.md) |
| `reinforced_concrete` | engineering | Reinforcement drawings of beams, columns and pad footings, with bars placed and checked. | [references/reinforced_concrete.md](references/reinforced_concrete.md) |
| `rose_diagram` | geology | Rose diagrams of fractures, lineations or currents: counts and percentages per class, modal class, mean direction and resultant, linear or equal-area petals. | [references/rose_diagram.md](references/rose_diagram.md) |
| `school_map` | humanities | Outline maps of the world, Africa and Cameroon (regions) from Natural Earth: places to locate, highlighted countries, rivers, lakes, cities, graticule, north arrow and scale bar. | [references/school_map.md](references/school_map.md) |
| `sheet_metal` | engineering | Sheet metal parts and their developments: cylinders, oblique cuts, frustums, branch pipes, segmented elbows and bent parts, with radii, sector angle and generatrix lengths computed. | [references/sheet_metal.md](references/sheet_metal.md) |
| `sign` | mathematics | Sign tables: the sign of each factor and of the whole expression. | [references/sign.md](references/sign.md) |
| `steel_frame` | engineering | Roof trusses and portal frames: geometry, lengths, masses and member forces by the method of joints. | [references/steel_frame.md](references/steel_frame.md) |
| `steel_profile` | engineering | Dimensioned cross-sections of IPE, HEA, HEB, UPN and angle sections, with their computed properties. | [references/steel_profile.md](references/steel_profile.md) |
| `stereonet` | geology | Schmidt and Wulff nets: planes as great circles and poles, lines, intersections and angles, mean orientation with Fisher statistics, girdle and fold axis, density contours. | [references/stereonet.md](references/stereonet.md) |
| `stratigraphic_log` | geology | Sedimentary logs and stratigraphic columns: layers from the base with lithology patterns (USGS or francophone), grain-size widths, contacts, structures, fossils, the time scale and units in the margin, curves, trends and an automatic legend | [references/stratigraphic_log.md](references/stratigraphic_log.md) |
| `table` | general | Tables of values and data tables, with rules or a full grid. | [references/table.md](references/table.md) |
| `ternary` | geology | Ternary diagrams: QAPF (plutonic, volcanic), Folk sandstones, Shepard sediments, USDA soil texture or any three components, with every point placed and named | [references/ternary.md](references/ternary.md) |
| `timeline` | humanities | History timelines: periods as coloured bands and dated events placed to scale, labels kept apart, years before the common era, and numbered blanks for statements. | [references/timeline.md](references/timeline.md) |
| `timing_diagram` | computing | Timing diagrams of logic signals: inputs and clocks as waves, outputs computed from gates or D, T, JK and SR flip-flops on rising or falling edges, blank outputs for exercises | [references/timing_diagram.md](references/timing_diagram.md) |
| `transient` | physics | Transient regimes: charge and discharge of a capacitor, current in a coil, free oscillations of an RLC circuit (damped, critical, aperiodic), with time constants, periods and energies computed and the curves of voltages and currents. | [references/transient.md](references/transient.md) |
| `truth_table` | computing | Truth tables of Boolean expressions or minterms, with intermediate columns, don't cares, the canonical forms and the simplified sum of products and product of sums | [references/truth_table.md](references/truth_table.md) |
| `variation` | mathematics | Variation tables: derivative sign, arrows, extrema, asymptotes, forbidden values. | [references/variation.md](references/variation.md) |

Written by rockcompass 0.2.0. Regenerate this folder with
`rockcompass skill <folder>` after upgrading the package.
