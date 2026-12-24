# <img src="../assets/rockcompass_icon.png" width="36" align="center" alt=""> RockCompass gallery

57 tools, 445 figures. The page of a tool shows each of its
figures with the JSON that produced it and the facts it computed. The same JSON files ship with the
package: `rockcompass example <tool> <name>` prints one, `rockcompass draw <tool> <spec.json> -o figure.png`
draws it.

Regenerate these pages with `python scripts/build_gallery.py`.

[Biology](#biology) · [Chemistry](#chemistry) · [Computing](#computing) · [Engineering](#engineering) · [General](#general) · [Geography](#geography) · [Geology](#geology) · [Humanities](#humanities) · [Mathematics](#mathematics) · [Physics](#physics) · [Statistics](#statistics)

## Biology

| | Tool | What it draws | Figures |
| --- | --- | --- | --- |
| <a href="pedigree/README.md"><img src="pedigree/albinism_analysis.png" alt="pedigree" height="90"></a> | [`pedigree`](pedigree/README.md) | Pedigrees in genetics: generations laid out and numbered, standard symbols, the modes of inheritance that can explain the tree and the genotypes deduced for a chosen mode | 7 |
| <a href="punnett_square/README.md"><img src="punnett_square/dihybrid_peas.png" alt="punnett_square" height="90"></a> | [`punnett_square`](punnett_square/README.md) | Punnett squares of genetic crosses: gametes, offspring, genotypic and phenotypic ratios, with dominance, incomplete dominance, codominance, multiple alleles and X-linked genes | 8 |

## Chemistry

| | Tool | What it draws | Figures |
| --- | --- | --- | --- |
| <a href="acid_base_diagram/README.md"><img src="acid_base_diagram/phosphoric_distribution.png" alt="acid_base_diagram" height="90"></a> | [`acid_base_diagram`](acid_base_diagram/README.md) | Acid-base diagrams: predominance domains on a pH axis, distribution curves of the forms of a polyacid with the percentages at a pH, colours of an indicator, and a pKa scale with the gamma rule and the constant of the reaction. | 8 |
| <a href="chemistry/README.md"><img src="chemistry/drugs.png" alt="chemistry" height="90"></a> | [`chemistry`](chemistry/README.md) | Chemistry: molecules drawn from SMILES (skeletal, condensed or developed formulas, laid out by RockCompass), chemical equations checked and balanced, and reaction schemes with conditions, with formulas, molar masses and functional groups computed. | 12 |
| <a href="electrochemical_cell/README.md"><img src="electrochemical_cell/daniell_cell.png" alt="electrochemical_cell" height="90"></a> | [`electrochemical_cell`](electrochemical_cell/README.md) | Electrochemistry: galvanic cells with their salt bridge, polarity, electrons, half-equations and emf (Nernst), electrolysis with its products and Faraday's law, and the scale of standard potentials with the gamma rule. | 10 |
| <a href="energy_profile/README.md"><img src="energy_profile/born_haber_sodium_chloride.png" alt="energy_profile" height="90"></a> | [`energy_profile`](energy_profile/README.md) | Energies of a reaction: its profile with the activation energies, the enthalpy, several steps and a catalysed path, and enthalpy cycles (Hess, Born-Haber, bond energies) where the missing value is computed. | 7 |
| <a href="lab_apparatus/README.md"><img src="lab_apparatus/fractional_distillation.png" alt="lab_apparatus" height="90"></a> | [`lab_apparatus`](lab_apparatus/README.md) | Laboratory assemblies in section, their parts named or numbered: titration with a burette and a meter, heating under reflux, simple and fractional distillation, filtration, separating funnel, collection of a gas, steps of a dilution. | 11 |
| <a href="reaction_kinetics/README.md"><img src="reaction_kinetics/first_order_half_lives.png" alt="reaction_kinetics" height="90"></a> | [`reaction_kinetics`](reaction_kinetics/README.md) | Chemical kinetics: a concentration against time for orders 0, 1 and 2 or through measured points, half-lives, the rate from a tangent, other temperatures or concentrations, the straight line that tells the order, Arrhenius plots and the Maxwell-Boltzmann distribution of energies. | 9 |
| <a href="stereochemistry/README.md"><img src="stereochemistry/fructose_mirror.png" alt="stereochemistry" height="90"></a> | [`stereochemistry`](stereochemistry/README.md) | Molecules in space: an asymmetric carbon with wedges and its mirror image, Fischer projections of sugars and amino acids, Newman projections, the energy of a rotation, Z and E isomers, cyclohexane chairs. R, S, Z and E are computed from the groups. | 12 |
| <a href="titration/README.md"><img src="titration/phosphoric_acid.png" alt="titration" height="90"></a> | [`titration`](titration/README.md) | Titration curves computed from the solutions: pH (strong and weak acids and bases, polyacids, mixtures), conductivity and electrode potential, with the equivalence, the method of tangents, the derivative, the half-equivalence, coloured indicators, measured points and the unknown concentration. | 10 |

## Computing

| | Tool | What it draws | Figures |
| --- | --- | --- | --- |
| <a href="karnaugh_map/README.md"><img src="karnaugh_map/four_variable_wrap.png" alt="karnaugh_map" height="90"></a> | [`karnaugh_map`](karnaugh_map/README.md) | Karnaugh maps of 2 to 4 variables in Gray code: the ones, zeros and don't cares, the groups of a minimal sum of products or product of sums circled in colour, wrapping round the edges | 6 |
| <a href="logic_diagram/README.md"><img src="logic_diagram/sum_of_products.png" alt="logic_diagram" height="90"></a> | [`logic_diagram`](logic_diagram/README.md) | Logic gate diagrams of Boolean expressions with input rails and their complements, in ANSI, IEC or IEEE symbols, as written, simplified, or with NAND or NOR gates only | 6 |
| <a href="timing_diagram/README.md"><img src="timing_diagram/counter_t_flip_flops.png" alt="timing_diagram" height="90"></a> | [`timing_diagram`](timing_diagram/README.md) | Timing diagrams of logic signals: inputs and clocks as waves, outputs computed from gates or D, T, JK and SR flip-flops on rising or falling edges, blank outputs for exercises | 6 |
| <a href="truth_table/README.md"><img src="truth_table/full_adder.png" alt="truth_table" height="90"></a> | [`truth_table`](truth_table/README.md) | Truth tables of Boolean expressions or minterms, with intermediate columns, don't cares, the canonical forms and the simplified sum of products and product of sums | 6 |

## Engineering

| | Tool | What it draws | Figures |
| --- | --- | --- | --- |
| <a href="beam/README.md"><img src="beam/simply_supported.png" alt="beam" height="90"></a> | [`beam`](beam/README.md) | Beams on supports: reactions, shear force, bending moment and deflection diagrams. | 7 |
| <a href="building_plan/README.md"><img src="building_plan/two_bedroom_house.png" alt="building_plan" height="90"></a> | [`building_plan`](building_plan/README.md) | Floor plan or foundation plan of a building from its rooms and openings: walls, doors with their swing, windows, chained dimensions, floor areas and quantities. | 3 |
| <a href="building_section/README.md"><img src="building_section/flat_roof_statement.png" alt="building_section" height="90"></a> | [`building_section`](building_section/README.md) | Schematic sections of floors (rib and block, solid slab, timber), flat roofs and timber trusses, with numbered parts to name. | 6 |
| <a href="distribution_board/README.md"><img src="distribution_board/uk_consumer_unit.png" alt="distribution_board" height="90"></a> | [`distribution_board`](distribution_board/README.md) | Distribution board of a dwelling: main breaker, residual current devices, breakers, cable sections and circuits, as a single-line diagram or seen from the front. Ratings and sections come from the usual circuits of the standard chosen, or from the user. | 5 |
| <a href="electrical_plan/README.md"><img src="electrical_plan/bedroom_two_way.png" alt="electrical_plan" height="90"></a> | [`electrical_plan`](electrical_plan/README.md) | Electrical plan of a dwelling: lights, switches, sockets, board and detectors with their symbols on the plan of the rooms, dashed links from the switches to their lights, legend and counts. Places not given are found: switches at the doors, sockets spread. | 4 |
| <a href="foundation_section/README.md"><img src="foundation_section/block_wall_quantities.png" alt="foundation_section" height="90"></a> | [`foundation_section`](foundation_section/README.md) | Cross-section of a wall on a strip footing (blinding, footing, wall, ring beam, trench, backfill, slab), with the quantities of a bill of quantities. | 4 |
| <a href="mechanical_drawing/README.md"><img src="mechanical_drawing/support_with_boss.png" alt="mechanical_drawing" height="90"></a> | [`mechanical_drawing`](mechanical_drawing/README.md) | Machined parts described by their features (block, disc or stepped shaft; holes, counterbores, bores, pockets, slots, bosses, grooves, keyways), drawn in first-angle views with hidden edges, a section and dimensions, with the mass computed. | 7 |
| <a href="project_schedule/README.md"><img src="project_schedule/site_gantt_solution.png" alt="project_schedule" height="90"></a> | [`project_schedule`](project_schedule/README.md) | Project planning: precedence and ranks tables, PERT and MPM networks, Gantt charts and workload histograms, with dates, floats and the critical path computed. | 8 |
| <a href="reinforced_concrete/README.md"><img src="reinforced_concrete/beam_section_elevation.png" alt="reinforced_concrete" height="90"></a> | [`reinforced_concrete`](reinforced_concrete/README.md) | Reinforcement drawings of beams, columns and pad footings, with bars placed and checked. | 7 |
| <a href="sheet_metal/README.md"><img src="sheet_metal/frustum_outside_diameters.png" alt="sheet_metal" height="90"></a> | [`sheet_metal`](sheet_metal/README.md) | Sheet metal parts and their developments: cylinders, oblique cuts, frustums, branch pipes, segmented elbows and bent parts, with radii, sector angle and generatrix lengths computed. | 7 |
| <a href="steel_frame/README.md"><img src="steel_frame/roof_truss_forces.png" alt="steel_frame" height="90"></a> | [`steel_frame`](steel_frame/README.md) | Roof trusses and portal frames: geometry, lengths, masses and member forces by the method of joints. | 6 |
| <a href="steel_profile/README.md"><img src="steel_profile/comparison.png" alt="steel_profile" height="90"></a> | [`steel_profile`](steel_profile/README.md) | Dimensioned cross-sections of IPE, HEA, HEB, UPN and angle sections, with their computed properties. | 6 |
| <a href="wiring_diagram/README.md"><img src="wiring_diagram/two_way_lit.png" alt="wiring_diagram" height="90"></a> | [`wiring_diagram`](wiring_diagram/README.md) | Circuits of a dwelling: single, double and two-way switching, intermediate switches, impulse relay, timer, sockets; every conductor, a single line with the number of conductors, or the principle. The positions of the switches tell which lamps are on. | 12 |

## General

| | Tool | What it draws | Figures |
| --- | --- | --- | --- |
| <a href="table/README.md"><img src="table/values_of_a_function.png" alt="table" height="90"></a> | [`table`](table/README.md) | Tables of values and data tables, with rules or a full grid. | 3 |

## Geography

| | Tool | What it draws | Figures |
| --- | --- | --- | --- |
| <a href="age_pyramid/README.md"><img src="age_pyramid/cameroon_expansive.png" alt="age_pyramid" height="90"></a> | [`age_pyramid`](age_pyramid/README.md) | Population pyramids by age and sex, in counts or per cent, with the shares under 15 and over 65, dependency ratio, median age and sex ratio, and the outline of another year to compare | 5 |
| <a href="climate_chart/README.md"><img src="climate_chart/douala_monsoon.png" alt="climate_chart" height="90"></a> | [`climate_chart`](climate_chart/README.md) | Climate diagrams of a station: monthly precipitation and temperature on axes scaled P = 2T (Gaussen), the dry months, annual totals and the Koppen-Geiger climate type | 8 |

## Geology

| | Tool | What it draws | Figures |
| --- | --- | --- | --- |
| <a href="cross_section/README.md"><img src="cross_section/section_from_map.png" alt="cross_section" height="90"></a> | [`cross_section`](cross_section/README.md) | Topographic profiles and geological cross-sections, built from what is given: points or a DEM for the profile; contacts with dips, faults, unconformities, dykes and wells for the section; or a vector geological map that the tool reads along the line | 8 |
| <a href="grain_size/README.md"><img src="grain_size/sandy_soil_sieve_masses.png" alt="grain_size" height="90"></a> | [`grain_size`](grain_size/README.md) | Particle-size distribution curves from a sieve analysis (masses or percentages) and hydrometer points: D10, D30, D60, Cu, Cc, fractions, Folk and Ward parameters, the Casagrande plasticity chart, and the USCS, AASHTO and GTR classes; statement or solution. | 7 |
| <a href="rose_diagram/README.md"><img src="rose_diagram/quarry_joints.png" alt="rose_diagram" height="90"></a> | [`rose_diagram`](rose_diagram/README.md) | Rose diagrams of fractures, lineations or currents: counts and percentages per class, modal class, mean direction and resultant, linear or equal-area petals. | 3 |
| <a href="stereonet/README.md"><img src="stereonet/fold_pi_diagram.png" alt="stereonet" height="90"></a> | [`stereonet`](stereonet/README.md) | Schmidt and Wulff nets: planes as great circles and poles, lines, intersections and angles, mean orientation with Fisher statistics, girdle and fold axis, density contours. | 5 |
| <a href="stratigraphic_log/README.md"><img src="stratigraphic_log/field_log_unconformities.png" alt="stratigraphic_log" height="90"></a> | [`stratigraphic_log`](stratigraphic_log/README.md) | Sedimentary logs and stratigraphic columns: layers from the base with lithology patterns (USGS or francophone), grain-size widths, contacts, structures, fossils, the time scale and units in the margin, curves, trends and an automatic legend | 10 |
| <a href="ternary/README.md"><img src="ternary/qapf_granitoids.png" alt="ternary" height="90"></a> | [`ternary`](ternary/README.md) | Ternary diagrams: QAPF (plutonic, volcanic), Folk sandstones, Shepard sediments, USDA soil texture or any three components, with every point placed and named | 8 |

## Humanities

| | Tool | What it draws | Figures |
| --- | --- | --- | --- |
| <a href="school_map/README.md"><img src="school_map/cameroon_regions_statement.png" alt="school_map" height="90"></a> | [`school_map`](school_map/README.md) | Outline maps of the world, Africa and Cameroon (regions) from Natural Earth: places to locate, highlighted countries, rivers, lakes, cities, graticule, north arrow and scale bar. | 7 |
| <a href="timeline/README.md"><img src="timeline/cold_war_dates.png" alt="timeline" height="90"></a> | [`timeline`](timeline/README.md) | History timelines: periods as coloured bands and dated events placed to scale, labels kept apart, years before the common era, and numbered blanks for statements. | 6 |

## Mathematics

| | Tool | What it draws | Figures |
| --- | --- | --- | --- |
| <a href="geometry2d/README.md"><img src="geometry2d/circumcircle.png" alt="geometry2d" height="90"></a> | [`geometry2d`](geometry2d/README.md) | Plane geometry constructions (points, lines, circles, triangles, transformations) with measures. | 7 |
| <a href="geometry3d/README.md"><img src="geometry3d/cube_section.png" alt="geometry3d" height="90"></a> | [`geometry3d`](geometry3d/README.md) | Space geometry: cubes, prisms, pyramids, cylinders, cones and spheres with their hidden edges computed, sections by a plane, projections, intersections, planes and vectors, with volumes, areas, distances and angles. | 11 |
| <a href="graph/README.md"><img src="graph/weighted_digraph.png" alt="graph" height="90"></a> | [`graph`](graph/README.md) | Graphs (vertices and edges), directed or not, weighted or not. | 3 |
| <a href="plot/README.md"><img src="plot/tangent_and_area.png" alt="plot" height="90"></a> | [`plot`](plot/README.md) | Graphs of functions: curves, asymptotes, tangents, areas, points, with PGFPlots. | 6 |
| <a href="sign/README.md"><img src="sign/rational_function.png" alt="sign" height="90"></a> | [`sign`](sign/README.md) | Sign tables: the sign of each factor and of the whole expression. | 3 |
| <a href="variation/README.md"><img src="variation/rational_asymptote.png" alt="variation" height="90"></a> | [`variation`](variation/README.md) | Variation tables: derivative sign, arrows, extrema, asymptotes, forbidden values. | 5 |

## Physics

| | Tool | What it draws | Figures |
| --- | --- | --- | --- |
| <a href="ac_circuit/README.md"><img src="ac_circuit/series_rlc_phasors.png" alt="ac_circuit" height="90"></a> | [`ac_circuit`](ac_circuit/README.md) | The sinusoidal regime: Fresnel's phasors of RLC circuits, voltage and current against time, resonance and bandwidth, triangle of powers and power factor correction, balanced three-phase systems, with impedances, phases, currents and powers computed. | 10 |
| <a href="charged_particle/README.md"><img src="charged_particle/potassium_isotopes.png" alt="charged_particle" height="90"></a> | [`charged_particle`](charged_particle/README.md) | Charged particles in electric and magnetic fields: deflection between plates and on a screen, circles in a magnetic field, mass spectrograph, velocity selector, cyclotron and Hall effect, with speeds, radii and deflections computed. | 11 |
| <a href="circuit/README.md"><img src="circuit/rlc_oscilloscope.png" alt="circuit" height="90"></a> | [`circuit`](circuit/README.md) | Electrical circuits: resistors, capacitors, coils, sources, meters, switches, oscilloscope. | 12 |
| <a href="dipole_characteristic/README.md"><img src="dipole_characteristic/led_with_its_resistor.png" alt="dipole_characteristic" height="90"></a> | [`dipole_characteristic`](dipole_characteristic/README.md) | Current-voltage characteristics: resistors, generators, motors and electrolysers, diodes, LEDs, Zener diodes, lamps, measured points with their fitted line, receivers in series, and the operating point computed where a generator meets a receiver. | 8 |
| <a href="electric_field/README.md"><img src="electric_field/dipole_field.png" alt="electric_field" height="90"></a> | [`electric_field`](electric_field/README.md) | Electric fields: field lines, equipotentials and Coulomb forces of point charges, the field at any point, a plane capacitor with a charged drop, a charged pendulum in equilibrium, a dipole and its couple. | 11 |
| <a href="induction/README.md"><img src="induction/loop_through_a_field.png" alt="induction" height="90"></a> | [`induction`](induction/README.md) | Electromagnetic induction: rod on rails, magnet and coil (Lenz's law), frame that crosses a field, alternator, coil in a changing field, self-induction, transformer, with fluxes, emfs, currents and forces computed and drawn against time. | 11 |
| <a href="laplace_force/README.md"><img src="laplace_force/moving_coil_meter.png" alt="laplace_force" height="90"></a> | [`laplace_force`](laplace_force/README.md) | The force of a magnetic field on a current: rod on horizontal or inclined rails, hanging and pivoted rods in equilibrium, Barlow's wheel, couple on a coil, moving coil meter, Cotton's balance, parallel conductors, with forces, angles and moments computed. | 10 |
| <a href="magnetic_field/README.md"><img src="magnetic_field/helmholtz_coils.png" alt="magnetic_field" height="90"></a> | [`magnetic_field`](magnetic_field/README.md) | Magnetic fields: field lines of straight wires, loops, solenoids, Helmholtz coils, bar and horseshoe magnets, the field at any point, the curve along an axis, compass needles and the Earth's field. | 11 |
| <a href="mechanics/README.md"><img src="mechanics/incline_pulley.png" alt="mechanics" height="90"></a> | [`mechanics`](mechanics/README.md) | Mechanics diagrams: inclines, blocks, pulleys and ropes, springs, beams and supports, forces, projectiles and orbits, with components, resultants and support reactions computed. | 10 |
| <a href="optics/README.md"><img src="optics/microscope.png" alt="optics" height="90"></a> | [`optics`](optics/README.md) | Geometrical optics: thin lenses and lens systems with their characteristic rays and images, plane and spherical mirrors, refraction at a boundary and prisms, with images, magnifications and angles computed. | 13 |
| <a href="oscilloscope/README.md"><img src="oscilloscope/phase_shift_rc.png" alt="oscilloscope" height="90"></a> | [`oscilloscope`](oscilloscope/README.md) | The screen of an oscilloscope with one or two signals (sine, square, triangle, sawtooth, rectified), its sensitivities and time base, the period, peak and phase shift read on it, or a Lissajous figure. | 8 |
| <a href="transient/README.md"><img src="transient/rc_charge.png" alt="transient" height="90"></a> | [`transient`](transient/README.md) | Transient regimes: charge and discharge of a capacitor, current in a coil, free oscillations of an RLC circuit (damped, critical, aperiodic), with time constants, periods and energies computed and the curves of voltages and currents. | 11 |

## Statistics

| | Tool | What it draws | Figures |
| --- | --- | --- | --- |
| <a href="chart/README.md"><img src="chart/histogram_with_polygon.png" alt="chart" height="90"></a> | [`chart`](chart/README.md) | Statistical charts (bars, stems, histograms, lines, scatter with regression, box plots, pies) and periodic signals. | 14 |
