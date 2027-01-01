# Changelog

All notable changes to RockCompass are listed here. Versions follow
[PEP 440](https://peps.python.org/pep-0440/).

## Unreleased

### Added

- `language` (`"en"`, `"fr"`) and `decimal_sign` at the top of the specification of every tool: the
  words of the figure in French, its numbers with a comma.
- `mechanics`: `statement` leaves out the forces, components, reactions and accelerations that the
  reader has to find; the steps `profile` (relief, cliff) and `track` (circular arc), which carry
  blocks and balls; the radius of the body of an `orbit`.
- `lab_apparatus`: the scene `calorimeter`.
- `laplace_force`: `rod_name` names the ends of the rod on the rails.
- `transient`: `show.curve` gives the curve in a `statement`; the time constant alone is enough for
  the voltages of an RC circuit.
- `plot`: a coordinate of a point may be an expression, `"e^(-2)"`.
- `geometry2d`: a `label_segment` can go `"above"` or `"below"`.

### Changed

- `chart`: without `legend_position`, the legend goes where it hides no data, instead of always at the
  north east.
- `circuit` refuses a voltmeter connected across a plain wire, and warns of components drawn on each
  other.
- `graph`: a name of three letters or more is upright text, all the vertices have the same size, and
  the graph is spread out when long names need more room.

### Fixed

- Accented words in `\text{...}` were printed as source code.
- `graph`: a weight no longer covers a vertex, another weight or an edge.
- `mechanics`, `geometry2d` and `geometry3d`: a step can use an object defined further down, and an id
  is accepted for coordinates in `mechanics`. The names of points keep clear of the hatching, and the
  tension of a rope pulls on a beam.
- `geometry3d`: the hidden sides of a section are dashed; names keep off the edges.
- `geometry2d`: the origin is named once, the measures and the names keep clear of the lines and of
  the numbers of the axes.
- `plot`: the label of an asymptote stays in the frame, and the value of a point on an axis is not
  written twice.
- `optics`: the index is not written again when the name of the medium gives it.
- `charged_particle`: `show.deflections` in a qualitative figure draws the screen.

- In a `stratigraphic_log`, the style of a rock no longer reaches the one mixed with it: colouring the
  limestone of a limestone and marl alternation leaves the marl as it is in the legend, and hiding a
  rock leaves the beds, the lenses, the nodules or the symbols of the other. The name of a layer still
  styles the whole layer.

## 0.3.1

### Fixed

- A colour asked for in the style (`fill`) goes under the pattern of what it colours, and no longer
  replaces or covers it:
  - rocks keep their symbols in `stratigraphic_log` and in the legends of `stratigraphic_log` and
    `cross_section`; a lens keeps its own colour when its bed is coloured; with `colors: false`, a
    rock takes the colour asked for;
  - concrete, masonry, insulation and steel keep their hatching in `building_section`,
    `foundation_section`, `reinforced_concrete`, `steel_frame` and `steel_profile`;
  - the dots of a field coming out of the page stay visible in coloured rings (`laplace_force`,
    `induction`, `charged_particle`);
  - so do the hatched intervals of a sign table, the unknown state of a timing diagram and the
    areas hatched in `plot`, `geometry2d` and `geometry3d`.
- The style of a rock in a `cross_section` reaches its symbols in the section, as in the legend: its
  `color`, its `opacity`, and `"show": false`, which left them alone in an empty layer.
- The `fill` of the contacts of a `cross_section` no longer covers its intrusions, and the one of the
  frames of an `acid_base_diagram` no longer covers the domains.

## 0.3.0

### Added

- Five tools for electromagnetism, in LaTeX and in Typst, with the physics computed and returned
  as facts, statements without their answers, French, black and white, and a print width:
  - `electric_field`: point charges, field lines and equipotentials, field at a point, Coulomb
    forces, plane capacitor, charged pendulum, dipole;
  - `charged_particle`: electric and magnetic deflection, mass spectrograph, velocity selector,
    cyclotron, Hall effect;
  - `magnetic_field`: wires, loops, Helmholtz coils, solenoids (school formula or exact one, written
    with the result), magnets, compass;
  - `laplace_force`: rods on rails, hanging and pivoted rods, Barlow's wheel, coils, moving coil
    meter, Cotton's balance, parallel conductors;
  - `induction`: rod on rails, Lenz's law, frame through a field, alternator, changing field,
    self-induction, transformer.
- Four tools for electricity, on the same terms:
  - `ac_circuit`: phasors in series and in parallel, impedances, u(t) and i(t) with their shift,
    power, resonance and bandwidth, power factor correction, three-phase systems;
  - `transient`: charge and discharge of a capacitor, current in a coil, free oscillations of an
    RLC circuit in its three regimes, energies;
  - `oscilloscope`: one or two signals on a screen of 10 by 8 divisions, readings, Lissajous
    figures;
  - `dipole_characteristic`: current-voltage curves, measured points with their fitted line,
    operating points.
- Seven tools for chemistry, on the same terms:
  - `titration`: pH, conductivity and potential curves computed from the charge balance or drawn
    through measured points, equivalence, parallel tangents, derivative, indicators;
  - `acid_base_diagram`: predominance, distribution curves, pKa scales with the gamma rule;
  - `reaction_kinetics`: orders 0, 1 and 2, half-lives, tangents, Arrhenius lines, energies of the
    molecules;
  - `energy_profile`: one or several steps, with a catalyst, Hess and Born-Haber cycles;
  - `electrochemical_cell`: cells and their emf (Nernst), electrolysis (Faraday), potential scales;
  - `lab_apparatus`: titration, reflux, distillation, filtrations, separating funnel, gas over water,
    dilution, with parts named, numbered or bare;
  - `stereochemistry`: wedges, Fischer, Newman, energy of a rotation, Z and E isomers, chairs, with
    R, S, Z and E computed by the Cahn-Ingold-Prelog rules.
- Three tools for the electrical installation of a dwelling, teaching diagrams with the usual values
  of NF C 15-100 (France, the default) or BS 7671 (United Kingdom), or your own:
  - `wiring_diagram`: single, double and two-way switching, intermediate switches, impulse relay,
    timer, sockets, with every conductor, on a single line or as the principle, and the truth table
    of the switches;
  - `distribution_board`: residual current devices, breakers, ratings and sections, as a single-line
    diagram or from the front, with remarks when a limit is passed;
  - `electrical_plan`: lights, switches, sockets and board on the plan of the rooms, placed by the
    tool when their places are not given.
- The way these figures go, and their graduations: `mirror` for an assembly of glassware or a wiring
  diagram, `orientation: vertical` for a developed diagram, `direction` for a distribution board fed
  from below and for the pKa and potential scales, `x_step` and `y_step` for the titration, kinetics
  and distribution graphs, values on the axis of an energy profile. Texts stay upright and arrows are
  drawn again, not turned over.
- `stereochemistry`: `wedge` chooses the side of the bonds that leave the page; the configuration stays the same.
- The look of every element, in the 57 tools: `style` names the elements of a figure and sets their
  colour, fill, width, line, size, arrow heads, label, position, or hides them, in LaTeX and in Typst.
  `rockcompass elements TOOL SPEC.json` and `rc.elements(tool, spec)` list the names of a figure; groups
  (`text`, `lines`, `vectors`, `dimensions`...) reach several at once; `theme` keeps a style for a whole
  book, with four built in (`mono`, `mute`, `symbols`, `blanks`). A name that does not exist is refused.
  Without a style the figures are the same as before.
- Every tool has a `complete` example with its main fields and a style: the README shows it, folded
  under its figure, with what is required, how to turn the figure round and the names of its elements.
- README: the preview, the quick start, the worked examples and the comparison of the engines show the figures in
  colour, each with the JSON that draws it.
- A page of [figures changed on request](docs/customise/README.md), by subject, before and after, with the JSON of each,
  and a section "Change anything" in the README.
- `circuit` solves the circuits it draws when the components have a numerical `quantity`: currents,
  voltages and powers of every branch in direct current (diodes, Zener diodes and motors included)
  and in the sinusoidal regime, readings of the meters, equivalent source between two nodes or as a component sees
  it. Whatever the solver uses is written on the figure, in the exercise as in the solution.
- The electricity and magnetism tools read values with their unit (`"400 V"`, `"1,5 mT"`, `"5 mm"`),
  compute one value from the others, write `d = ?` for an unknown (`"?"` or `unknown`), rename or hide
  what they write (`labels`), draw an exercise with a part of its data and a grid on their graphs.
- `circuit`: circuits in series and in parallel without coordinates (`series`), American symbols, a
  title, unknown values, values with their unit in `quantity`.
- `circuit`: twelve more components (potentiometer, photoresistor, thermistor, polarized capacitor,
  cell, current source, square wave generator, Zener diode, galvanometer, ohmmeter, push button,
  box), in LaTeX and in Typst.

### Fixed

- `style`: a `fill` keeps what is drawn inside the shape: the dot or the cross of a current, the holes of a socket, the bars of a
  ring beam, the balls of a heating mantle, the half of a scale bar. The `fill` of a frame or of an outer circle goes under the figure.
- Typst: a transparent `cyan`, `magenta` or `yellow` has the same shade as with LaTeX (it was a brighter one).
- `graph`: the weight of a short edge is beside it; it hid the line and its arrow head.
- `geometry2d`: a point on a side (a midpoint, a foot) has its name beside the side, not on it.
- `plot`: a graduation of the axes moves off a curve that runs through it.
- `foundation_section`: the ground level stands clear of the depth dimension.
- `sheet_metal`: the apex S is off the arc of the angle, and the numbers 0 and n of the plan view past the end of the axis.
- `ternary`: the names of the points avoid the names of the fields and the sides of the triangle, unless you give their `position`.
- `rose_diagram`: the value of the largest circle is written inside the circle.
- `mechanical_drawing`: the leaders of a bore and of a circle of holes go between the holes, without crossing each other.
- `stratigraphic_log`, `cross_section`, `pedigree`, `timeline`: the texts of a legend are no longer justified, nor hyphenated by LaTeX.
- A Greek capital that TeX has no command for (`Α`, `Β`, `Ε`...) is drawn as its Latin twin; it was dropped.
- `rockcompass-tex` 0.17.0.2 holds every size, weight and family of the fonts, in text and in
  mathematics: a bold or sans serif label compiles with the network cut.
- `mechanics`: the axis y leaves an inclined plane that rises to the left too (it went into the ground), and the names of
  the vectors, their components and the centre of mass stand clear of the lines and of each other.
- `steel_frame`, `foundation_section`, `sheet_metal`, `steel_profile`: loads, slope, ground level and dimensions no longer
  cross a line.
- `cross_section`: the names of the faults, the dips and the rocks no longer cross the top of the frame.
- `karnaugh_map` wrote `F = 0` when its groups were hidden (`"show": {"groups": false}`).
- `fill=none` on a filled outline was drawn black by the Typst engine.
- Figures can be drawn from several threads: the first drawings of a server no longer race for the
  registry, and pdfium is used by one thread at a time.
- Gallery: a page for each tool and a short table of the tools. As a single page it had grown past
  what GitHub displays, and the last tools of the list were missing from it.
- `grain_size`, `stratigraphic_log` and `cross_section` write decimal commas in French figures;
  `decimal_sign` chooses the other sign.
- Print layout: the chemistry and installation figures stop at the width where a line would run through a label,
  as they already did for labels that overlap, and say so.
- Print layout: a figure whose height was at its limit could stop above the width asked for.
- Typst: a decimal comma written `{,}` in a formula is no longer followed by a space.

- `plot`: a print width no longer fails with "'PlotSpec' object has no attribute 'width'".
- `beam`: in a narrow print layout, the moment and the reaction of a fixed end are written beside
  the wall, one under the other, instead of on each other; the names of the supports avoid the
  loads, the title stays above them, and extension lines stop around the texts.
- Print layout: a line that runs through a label is now seen. The page is looked at without its
  text and `facts["layout"]["crossed_labels"]` counts the labels that a line crosses at the print
  width but not at the natural size; `overlaps` still counts texts that touch.

## 0.2.1

### Fixed

- `circuit`: batteries were drawn with their poles reversed, with LaTeX and with Typst, in every
  version up to 0.2.0. The long thin plate, the + pole, is now at `to_node`, in agreement with
  the voltage arrow and with the current that leaves the battery.
  **Your figures change:** every `battery` is turned round. A description that goes from the -
  pole to the + pole, like the examples of the guide, is now drawn right with no change. If you
  had swapped `from_node` and `to_node` to get the right picture, swap them back; a `forward`
  `current` or `voltage` on the battery then points to its + pole.
- `circuit`, LaTeX only: a `forward` current on a `battery` or an `ac_generator` was drawn towards
  `from_node`. It now goes from `from_node` to `to_node`, as the guide says and as Typst already
  drew it. `backward` is unchanged.

## 0.2.0

### Added

- Print layout ([#2](https://github.com/PerfectWin7777/rockcompass/issues/2)): `print_width`
  (width of the exported file, margin included) and `font_size` (size of the normal text, the
  other sizes keep their ratio), with `fit` and `allow_overlap`. Only the geometry follows the
  width: text, line widths, arrow tips and markers keep their physical size. The width is found
  by measuring the PDF, with LaTeX and with Typst; each tool says how: its coordinates are scaled,
  charts, optics, timelines, timing diagrams, cross-sections, stereonets and roses are laid out again at the width, technical drawings take the
  largest standard scale that fits (their printed scale stays true), and tables only take the
  font size. Labels that were apart are not pushed onto each other, and symbols do not shrink
  below a readable size: the figure stops at the narrowest readable width, with a warning and
  `facts["layout"]["min_width_mm"]`. Given in the call (`draw(..., print_width=, font_size=,
  layout=)`, `Figure.save(..., print_width=)`, `Figure.with_layout`), in the specification under
  the reserved key `"layout"` (in every tool's schema), or in a profile (`rc.Layout.load`,
  `profile=`); the call wins over the specification, which wins over the profile. CLI:
  `--print-width`, `--font-size`, `--fit`, `--allow-overlap`, `--layout FILE`. MCP:
  `draw_figure(print_width=, font_size=)`. Without a layout every figure is unchanged.
  Technical drawings step every view down the standard scales together, keep their arrow tips
  shorter than the arrows and their labels clear of the lines; a reinforced concrete sheet puts
  its section under its elevation when they do not fit side by side. A stratigraphic log fits
  its column, description and curves (new `curve_width` field), stands its grain-size names
  upright and writes every other code when the column gets narrow. Characters are matched by
  their text when looking for labels pushed onto each other, so a label whose text changes with
  the width (a drawing scale) is not taken for a collision.
- Arabic labels, alone or next to English and math. A label that starts with an Arabic word is
  laid out right to left (math labels keep their math, in right-to-left order). A figure with
  Arabic is drawn with Typst when it can, else with LuaLaTeX (babel, `bidi=basic`), with a
  warning; pdfLaTeX and Tectonic give a clear error. The Amiri font (SIL OFL 1.1) ships with the
  package. The text fuzz gives Arabic to every field when it runs with LuaLaTeX or Typst.

- A second rendering engine, Typst, beside LaTeX (still the default). `draw(..., engine="typst")`,
  `rockcompass draw --engine typst` or the `ROCKCOMPASS_ENGINE=typst` environment variable pick
  it. `pip install rockcompass` brings it (see below); `pip install "rockcompass-core[typst]"`
  gives Typst alone, with no LaTeX. A tool that has no Typst
  version yet is drawn with LaTeX, with a `RockCompassWarning`.
- `rockcompass.scene`: an engine-neutral description of a figure (paths, nodes, scopes, clips,
  tables, with TikZ-style options). A tool that implements `to_scene` is written as TikZ for
  LaTeX and as Typst for Typst, from the same code.
- `Figure.typ()` and `.typ` in `Figure.save` give the Typst source; `Figure.scene` holds the
  scene. With Typst, SVG comes straight from Typst.
- The Typst drawing layer (`rc.typ`, MIT), the Typst packages it uses (all MIT or Apache-2.0)
  and the Latin Modern fonts (GUST Font License) ship inside the package: nothing is downloaded
  at render time and system fonts are not used. Each Latin Modern design size is shipped as its
  own family (renamed, as the licence asks), so Typst picks the same 8, 9 or 12 pt design LaTeX
  does and text widths match LaTeX to within about half a percent.
- Typst versions of `stereonet`, `ternary`, `sign` and `plot`. With LaTeX their output is
  unchanged, byte for byte in the rendered image. `plot` gets a pgfplots-like axis drawn by
  RockCompass itself (automatic ticks, number format, grid, legend, smooth curves), and `sign`
  rebuilds the tkz-tab layout, so neither needs pgfplots or tkz-tab under Typst.
- A TikZ reader (`rockcompass.scene.reader`) that turns a tool's own TikZ back into a scene, so
  a tool drawn in TikZ gets a Typst version without being rewritten. 26 more tools draw with
  Typst this way (age_pyramid, beam, building_plan, building_section, climate_chart,
  cross_section, foundation_section, geometry2d, geometry3d, grain_size, karnaugh_map,
  mechanical_drawing, mechanics, optics, pedigree, project_schedule, punnett_square,
  reinforced_concrete, rose_diagram, school_map, sheet_metal, steel_frame, steel_profile,
  stratigraphic_log, timeline, timing_diagram). The reader follows TikZ closely: relative
  points, grids, arcs, plots, nodes along paths (they take the path's colour and font), lines
  that stop at node borders, `current bounding box`, units that `x=` does not scale, colorlet
  and tikzset, the `>=` default tip, zigzag, snake and arrow markings, and tables (p{} columns,
  `\hline\hline`, nested tabulars, rules that take their width). TikZ it cannot read yet makes
  that figure fall back to LaTeX with a `RockCompassWarning`. `truth_table` and `table` follow
  (shifted anchors such as `([yshift=-8pt]T.south)`, `||` double rules, `\rowcolor`,
  `\\[2pt]` line breaks, a `table` float with its `\caption*`): 28 tools in all.
- `logic_diagram` draws with Typst: the reader knows circuitikz's `american`, `european` and
  `ieeestd` logic gates (and, nand, or, nor, xor, xnor, not, any number of inputs, scaled or
  stretched) with their anchors, perpendicular coordinates such as
  `([xshift=-2mm]g.in 1 |- 0,-1)` and `$(a)!0.5!(b)$`. The gates are RockCompass's own drawing,
  matched to circuitikz's outlines to within 0.1 pt. 29 tools in all.
- `variation` draws with Typst: like `sign`, it rebuilds the tkz-tab layout (value boxes at the
  top or bottom of the row, double bars, forbidden intervals, arrows between the boxes,
  intermediate values with their dotted arrow) instead of reading tkz-tab. 34 of the 38 tools
  now draw with Typst.
- Scenes can join nodes whose size only the engine knows: `Scene.link` draws a straight line
  that stops at a node's border (TikZ's `(a) -- (b)`), and a node can sit on the line between
  two others (`Between`: a fraction of the way, or where it crosses a vertical). Typst finds
  these points once the nodes are laid out. The `latex'` arrow tip is drawn too.
- `graph` draws with Typst, as tkz-graph draws it: the `Normal`, `Shade` and `Art` vertex styles
  (with PGF's `ball color` shading), straight and bent edges, loops (`loop above`...), and weights
  placed along the edge with `pos`, `near start`, `above`... 35 of the 38 tools now draw with
  Typst. Links can be curves (`bend`, `out`/`in`, `looseness`, `min distance`) and carry text.
- `chart` draws with Typst on the plot axis: bars (grouped, stacked), stems, histograms, lines,
  scatter plots with regression lines, box plots, periodic signals, shaded spans and pies, with
  the PGFPlots legend (its spacing, line and area images, `below` as one row). 36 of the 38
  tools now draw with Typst.
- `circuit` draws with Typst: the 16 components (resistor, capacitor, inductor, battery,
  generator, switches, motor, lamp, diode, LED, meters, fuse) are RockCompass's own drawing,
  matched to circuitikz's outlines, with circuitikz's placement of names, voltage arrows and
  current arrows on every side of a branch. 37 of the 38 tools now draw with Typst.
- Under Typst, a node inside a `transform shape` scope is scaled with it, text included.
- `chemistry` draws with Typst: molecules in their grid, equations and reaction schemes. mhchem's
  formulas, charges, fractions and reaction arrows (`->`, `<-`, `<->`, `<=>`, `<=>>`, `<<=>`, with
  text above and below) are set as mhchem sets them, by RockCompass's own code. A molecule given
  as chemfig code is still drawn by chemfig, so that figure is drawn with LaTeX, with a
  `RockCompassWarning`. All 38 tools now draw with Typst.
- Scenes: `Matrix` (TikZ's `\matrix`, its columns and rows sized by the engine), a point that
  takes its height from another (`Ref(..., y_of=...)`, TikZ's `(a |- b)`), node text that mixes
  pictures and lines (`[picture, r"\\[1.5mm] caption"]`), a picture set on its centre, and the
  `Straight Barb` (whole or half) and `Implies` arrow tips.
- Under Typst, text inside a formula (a label set as `$\text{...}$`, a value of a variation
  table) is set by RockCompass and not by mitex when it holds escaped specials, accents, math
  or `\char`: hostile text in every field now compiles with Typst too (776 failures before).
- Typst text follows TeX more closely: a number as a lone subscript (`H$_{2}$`) is set in roman
  at the script size and lowered as TeX lowers it, scripts with no nucleus are stacked, a lone
  `$+$` or `$-$` has the height TeX gives it, and text of 6 pt has 5 pt scripts.
- Under Typst, the default `->` tip now has arrows.meta's exact Computer Modern shape and size
  (measured from pgf's output), and a double line sizes its tip by its whole width.
- Clips inside a clip that is not a rectangle, and pattern fills inside one, are cut to the
  clips in force (pyclipper, MIT, now part of the `typst` extra) and drawn outside them. Typst
  draws such a clip as a tiling, and the PDF viewers built on pdfium (Chrome's, Edge's) place a
  tiling inside another tiling wrongly: geological cross-sections lost their patterns there.
- The Typst text translation reproduces more of TeX: italic correction after `\textit`,
  `\textsuperscript` set as a math script, `\scalebox`, `\shortstack`, `text depth` and
  `text height`, the first and last line of a `text width` paragraph, and CMYK colours as
  xcolor mixes them (`cyan!10` is the same colour in both engines).
- `scripts/scene_bench.py` renders every example of the ported tools with both engines, checks
  the LaTeX image is unchanged against a git reference and scores how far Typst is from LaTeX
  (a blurred difference, and the share of ink only one engine draws, which catches a missing
  hairline or hatching).
- `rockcompass doctor` reports the Typst engine and how many tools it draws.
- With Typst installed and no LaTeX engine, Typst is the default engine, for the Python API, the
  CLI and the MCP server; `engine=`, `ROCKCOMPASS_ENGINE` and `ROCKCOMPASS_LATEX` still choose.
  `rockcompass doctor` counts Typst as a rendering engine then (exit code 0). A molecule given as
  chemfig code still needs LaTeX: in this mode it raises a `LatexNotFoundError` saying so. With
  neither engine, the error and `doctor` give both ways to install one. When Typst is
  installed and LaTeX is asked for but missing, the error says how to draw with Typst instead.
  Every message that says how to install Typst gives `pip install "rockcompass-core[typst]"`,
  which adds Typst to any install without pulling in LaTeX.
- `pip install rockcompass` installs the Typst engine too, so both engines work at once (LaTeX
  stays the default), on the systems typst has wheels for: Windows x64, macOS, Linux x86-64 and
  ARM64, the same as rockcompass-tex. pyclipper comes with it on Windows and macOS; on Linux,
  where it has no musllinux wheel, it comes with `pip install "rockcompass[typst]"`, so a plain
  install never builds anything. `rockcompass-core` stays light, with Typst in its `typst` extra.
  `rockcompass doctor` says when pyclipper is missing, and when the installed typst-py is not a
  version RockCompass is tested with.
- `scripts/build_engine_comparison.py` draws every example with pdfLaTeX, Tectonic and Typst,
  writes the README's LaTeX/Typst pictures (fixed examples and the largest gaps) and
  measurements (difference, time, file sizes), and rewrites that part of the README.
  `scripts/measure_install.py downloads` measures what each install downloads.
- README: a "LaTeX or Typst" section with ten figures drawn by both engines and the
  measurements, installation by case (LaTeX only, Typst only, both, your own TeX) and how to
  choose or switch the engine; the pipeline diagram shows both engines.

### Fixed

- Under Typst, a prime next to a subscript (`F_1'`, `F'_1`, the image focus of a lens) is set
  above the subscript as TeX sets it, not after it.
- `chemistry`: in a reaction scheme, the letters of the atoms (O, OH, N...) were moved off their
  atoms, half their width to the right, so a bond could run through them. The molecule took the
  `anchor=west` of the node that holds it.
- Typst: a table column followed by `@{...}` lost that right-hand spacing.
- `logic_diagram`: a gate with four inputs or more stopped LaTeX with an unknown `height` key;
  such gates are now drawn taller so their pins keep some room (IEEE gates keep their size).
- `logic_diagram`: wires from three or more gates into one gate all turned at the same place, so
  their vertical runs lay on top of each other and read as joined; each now turns at its own
  place. Gates fed by one or two gates are drawn as before.
- `logic_diagram`: in the `european` style the NOT box overlapped the input rail to its left; it
  now sits centred between the rails.
- `geometry3d`: the default unit-vector labels `\vec{\imath}` and `\vec{\jmath}` were printed
  as literal text; `\imath` and `\jmath` are now accepted in math labels.

## 0.1.1

### Added

- SVG export built in, in pure Python: no dvisvgm or pdftocairo needed. Glyphs become
  outlines, hatching becomes real clipped lines, gradients, clipping and transparency
  are kept. If it fails on a PDF, RockCompass warns and falls back to dvisvgm or
  pdftocairo when one is installed. `figure.svg(converter=...)`,
  `figure.save(..., svg_converter=...)` and `rockcompass draw --svg-converter` pick
  the converter.
- `scripts/svg_bench.py` compares the SVG with the PDF on every tool example.
- `scripts/engine_bench.py` compares every tool example between two LaTeX engines; the
  CI runs it for Tectonic and LuaLaTeX against pdfLaTeX.
- Field names are read in their usual other spellings: camelCase, kebab-case, spaces,
  capitals, plural or singular, British spellings and a few plain synonyms (`text` and
  `label`, `position` and `pos`). A name is renamed only when it fits exactly one field;
  the schema and the output keep the one canonical name.
- Colours accept any case, spaces, common names (`grey`, `navy`, `gold`) and hex codes,
  which become the closest xcolor mix.
- `scripts/text_fuzz.py` puts hostile text in every text field of every tool example and
  compiles the result; the CI runs it with pdfLaTeX, LuaLaTeX and Tectonic.

### Fixed

- No text can break the compilation any more. Before, 1533 hostile texts broke a figure
  across the 258 examples: math labels with unbalanced braces, commas and slashes in
  sign and variation tables, `...` read as a range in axis ticks, node and point names
  with special characters, raw colours and TikZ options, emoji and ideograms. Free text
  is now escaped, math is checked and printed as text when it is not safe, colours,
  options and anchors are checked against what they may be, and LaTeX names are made
  internally.
- Tectonic left the balls of the `Shade` graph style white: the shading was drawn
  outside its form. Shadings are now drawn from the start of their form with XeTeX.
- LuaLaTeX and Tectonic printed the multiplication sign as OE and the degree sign as an
  accented capital (steel angle designations, roof slopes). Non-ASCII characters of the
  figure source are now written as LaTeX commands for every engine.

### Changed

- New dependencies: pypdf and fontTools.
- `rockcompass doctor` reports SVG as built in and lists the external converters found.

## 0.1.0

First release, extracted from the figure engine of Hevra and rewritten in English.

### Added

- Thirty-eight tools, each with a guide and runnable JSON examples:
  - `mechanics`: inclines, blocks, pulleys and ropes wound along true tangents, springs,
    rods, beams on fixed, pin and roller supports with point and distributed loads,
    couples, vectors and components, projectile and orbit scenes, floating bodies;
  - `plot`: graphs of functions read with SymPy, cut at their singularities, with
    asymptotes, tangents, areas and marked points;
  - `geometry2d`: plane geometry by construction, computed exactly in Python;
  - `chart`: bar, stem, histogram, line, scatter, box and pie charts, and periodic or
    damped signals;
  - `variation` (variation tables), `sign` (sign tables), `circuit` (electrical
    circuits), `graph` (graphs) and `table` (tables of values and data tables).
  - `optics`: thin lenses and systems of lenses (magnifier, microscope, telescope) with
    images from the conjugation formula, plane and spherical mirrors, refraction with
    total internal reflection, prisms with dispersion;
  - `geometry3d`: solids, points built on them, plane sections, vectors and axes, with
    hidden lines computed by projection for any view;
  - `chemistry`: molecules from SMILES laid out in 2D (fused and spiro rings, zigzag
    chains) and drawn as skeletal, condensed or developed formulas, chemical equations
    checked and balanced atom by atom, reaction schemes with conditions on the arrows;
  - `beam`: beams on pin, roller and fixed supports under point, distributed and
    triangular loads and couples, with the reactions, the shear force, bending moment
    and deflection diagrams, for statically determinate and indeterminate beams
    (propped cantilevers, fixed ends, continuous beams);
  - `steel_profile`: dimensioned cross-sections of IPE, HEA, HEB, UPN and equal-angle
    sections from the standard catalogue, with area, mass, second moments of area,
    section moduli and radii of gyration integrated over the true outline;
  - `steel_frame`: pitched trusses, parallel-chord girders (Pratt, Howe, Warren) and
    portal frames, with member lengths and masses, and the reactions and member forces
    of a loaded truss by the method of joints;
  - `reinforced_concrete`: reinforcement drawings of beams, rectangular and circular
    columns and pad footings (sections, elevations with stirrups at their true spacing,
    footing mesh plans), with detailing checks and the steel areas, effective depth and
    stirrup counts as facts;
  - `foundation_section`: cross-sections of walls on strip footings (blinding, sloped
    top, ring beam, trench, backfill, slab on hardcore), with the bill of quantities:
    excavation, concrete, backfill, masonry units and cement;
  - `building_plan`: floor plans and foundation plans from rooms and openings, with doors,
    windows, chained dimensions, floor areas, wall areas and footing concrete;
  - `building_section`: schematic sections of rib-and-block, solid slab and timber floors,
    flat roofs and timber trusses, with numbered parts and the values of the solution.
  - `sheet_metal`: developments of cylindrical shells, oblique cuts, frustums, branch
    pipes, segmented elbows and bent parts on the mean diameter, with generatrix tables,
    sector radii and angles, bend allowances and blanks;
  - `mechanical_drawing`: machined parts (blocks, discs, stepped shafts with holes,
    counterbores, bores, circles of holes, pockets, slots, bosses, grooves and keyways)
    in first-angle views with exact hidden edges, a section A-A, an isometric view,
    dimensions and a title block, with the volume and the mass; blank views for
    statements.
  - `project_schedule`: precedence and ranks tables, PERT networks with their dummy
    tasks, MPM networks, Gantt charts on real working days and workload histograms,
    with ranks, dates, floats and critical paths computed; statement or solution.
  - `timeline`: history timelines with periods as bands and events placed to scale by year
    or exact date, labels kept apart, years before the common era, durations without a
    year 0, and numbered statements.
  - `school_map`: vector outline maps of the world, Africa and the regions of Cameroon
    from Natural Earth (public domain), with numbered places to locate (countries,
    regions, rivers, lakes, cities, points), highlights, graticule, north arrow and a
    computed scale bar; statement or solution.
  - `stereonet`: Schmidt and Wulff nets with planes, poles and lines, lines of
    intersection and angles, Fisher mean and cone of confidence, best-fit girdle and
    fold axis, and density contours by the exponential Kamb method; statement or
    solution.
  - `stratigraphic_log`: sedimentary logs and stratigraphic columns from the base to the
    top, with the width set by the grain size (clastic and Dunham scales), USGS or
    francophone lithology patterns, mixed and interbedded layers, lenses and nodules,
    graded beds, sharp, gradational, erosional, unconformable, faulted and uncertain
    contacts, hiatuses, ICS-coloured chronostratigraphy, formations, samples, trends,
    structures and fossils, gamma-ray and other curves, facies, environments and an
    automatic legend in English or French; lithology shares, sand-to-shale ratio,
    grain-size sequences, missing time and sedimentation rates computed; statement or
    solution.
  - `cross_section`: topographic profiles and geological cross-sections built as far as
    the inputs allow, from profile points, a DEM (GeoTIFF, ASCII grid or inline grid) or
    a vector geological map (GeoJSON, shapefile, GeoPackage, read without GDAL); apparent
    dips, folds through the outcrops, thicknesses, faults with given or measured throws,
    unconformities, dykes, intrusive bodies and well tops computed; statement or
    solution.
  - `grain_size`: particle-size curves from sieve masses or percentages and hydrometer
    points, with D10, D30, D60, Cu, Cc, the grading, fractions in three standards,
    Folk and Ward parameters, the Casagrande plasticity chart, and the USCS, AASHTO and
    GTR soil classes (candidates and the missing test when the data do not settle
    them); English or French; statement or solution.
  - `rose_diagram`: rose diagrams of axes or oriented directions, with weights, linear
    or equal-area petals, the modal class, the mean direction and resultant; statement
    or solution.
  - `ternary`: ternary diagrams with the QAPF double triangle (plutonic and volcanic),
    Folk's sandstones, Shepard's sand-silt-clay, the USDA soil texture triangle or any
    three components; every point normalised, placed and named in its field, tie-lines
    and trends; statement or solution.
  - `punnett_square`: Punnett squares for one to three genes, with the gametes and
    their frequencies, cells coloured by phenotype and the genotypic and phenotypic
    ratios; complete and incomplete dominance, codominance, multiple alleles (ABO) and
    X-linked genes; statement or solution.
  - `pedigree`: family trees with the standard symbols, generations laid out and
    numbered, the six modes of inheritance tested against the tree with the individual
    that rules each one out, and the genotypes deduced for a chosen mode; statement or
    solution.
  - `climate_chart`: climate diagrams of a station on axes scaled P = 2T (Gaussen), with
    the dry months shaded or filled between the curves, the Walter and Lieth reduced
    scale above 100 mm, minimum and maximum temperatures, the annual totals and the
    Koppen-Geiger climate type; statement or solution.
  - `age_pyramid`: population pyramids by age and sex in counts or per cent, with the
    shares under 15 and over 65, the dependency ratios, the median age, the sex ratio,
    a reading of the shape and the outline of another year to compare; statement or
    solution.
  - `truth_table`: truth tables of Boolean expressions or minterms with don't-cares,
    intermediate columns, the canonical forms and the simplified sum of products and
    product of sums; statement or solution.
  - `karnaugh_map`: Karnaugh maps of 2 to 4 variables in Gray code, with the groups of a
    minimal cover circled in colour, wrapping round the edges and corners, as a sum of
    products or a product of sums; statement or solution.
  - `logic_diagram`: gate diagrams with input rails, as written, simplified, or with NAND
    or NOR gates only, in ANSI, IEC or IEEE symbols, with the gate count; statement or
    solution.
  - `timing_diagram`: timing diagrams of waves and clocks, with outputs from gates or D, T,
    JK and SR flip-flops on rising or falling edges, ripple counters and unknown levels;
    statement or solution.
- `steel_frame`: `show.reactions` draws the support reactions with their values, as named
  arrows to be computed, or not at all, so a truss can be drawn as a statement.
- A drafting kernel for the engineering tools (`rockcompass.drafting`): ISO 128 lines,
  ISO 129 dimensions, standard hatching, support symbols, title blocks, standard
  scales, and text placement without overlaps.
- An MCP server (`rockcompass mcp`, extra `rockcompass[mcp]`) with seven tools: list the
  drawing tools, read a guide, get examples and the JSON Schema, validate, get the LaTeX
  source, and render with a preview image, the facts and the saved file. It works with
  the `mcp` package 1.25 and later, including 2.x, and writes PNG, PDF, SVG, JPG, WebP,
  LaTeX or TikZ files.
- An agent skill (`rockcompass skill FOLDER`): `SKILL.md`, the guide of every tool and the
  examples, written from the installed package. A copy is kept in `skills/rockcompass/`.
- Validation of every specification with Pydantic; unknown fields are rejected and every
  problem is reported at once, with the closest correct name when a field or a tool name
  is misspelt.
- Computed facts for every tool: support reactions, resultants, accelerations,
  projectile range and orbital period; zeros, extrema, tangents and areas of functions;
  lengths, angles and areas of constructions; volumes, sections and exact distances in
  space; images and magnifications of lenses and mirrors, refraction angles; formulas,
  molar masses, functional groups and balanced coefficients in chemistry; means, quartiles, regressions and signal
  periods; sign intervals, extrema and limits, circuit loops, graph degrees, table column
  statistics.
- The `Figure` object: TikZ body, standalone LaTeX document, PDF, PNG (optionally
  transparent), JPG, WebP and SVG, compiled once and cached; an unknown file extension
  raises `OutputFormatError`.
- Tectonic as a third LaTeX engine, after `pdflatex` and `lualatex`.
- Three packages on PyPI: `rockcompass` installs everything, including Tectonic and the
  LaTeX files RockCompass uses (package `rockcompass-tex`, one build per system), so the
  first figure needs no LaTeX installation and no network; `rockcompass-core` is the
  library alone, for people who already have TeX Live, MiKTeX or TinyTeX.
- `rockcompass setup`: shows what is missing to render figures, and with `--install`
  fixes it: the missing packages through `tlmgr` (TeX Live) or MiKTeX's own installer,
  or Tectonic downloaded from its official release and checked against a known SHA-256
  (`--with tectonic` or `--with tex` chooses).
- `rockcompass doctor` lists the engines found (with the TeX distribution), the
  Tectonic in use and where it comes from, the missing LaTeX packages, the output
  formats available and the MCP server, and says which command fixes what is missing.
- Variation tables without a derivative row (arrows deduced from the values).
- Automatic repairs in variation tables (padded separators, `0` as `z`, double bars at
  discontinuities) and an automatic label column width in sign and variation tables.
- Command line: `list`, `draw`, `validate`, `tikz`, `guide`, `schema`, `example`,
  `doctor`, `setup`, `mcp`, `skill`. A specification can be a file, `-` for standard input, or the
  JSON text itself; tool names are accepted without their underscores.
- A tool registry with aliases, open to your own tools through `@register`.
- A gallery of every example, generated by `scripts/build_gallery.py`.

### Changed compared with Hevra

- Table captions are unnumbered and the bold header is an explicit option
  (`bold_header`); the table style is part of the specification.
- In sign tables the separator `0` is drawn as a zero (`z`).
- Open intervals in facts are written `(a, b)`.
- Field aliases in French were removed.
- `geometry2d` computes every point in Python and writes plain TikZ instead of
  delegating constructions to tkz-euclide; `plot` reads expressions with SymPy.
- `mechanics` was rewritten around named objects; the electromagnetism elements of
  Hevra (charged plates, field regions, screens, particle beams, rails) are not part of
  it yet.
