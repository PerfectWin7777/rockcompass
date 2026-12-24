# <img src="../assets/rockcompass_icon.png" width="36" align="center" alt=""> RockCompass gallery

Every figure on this page was drawn by RockCompass from the JSON shown under it,
with `rockcompass draw <tool> <spec.json> -o figure.png`. The same JSON files ship
with the package: `rockcompass example <tool> <name>` prints any of them.

Regenerate this page with `python scripts/build_gallery.py`.

| Tool | Examples |
| --- | --- |
| [`ac_circuit`](#ac_circuit) | [Impedance triangle french](#ac_circuit-impedance-triangle-french), [Instantaneous power](#ac_circuit-instantaneous-power), [Parallel rlc phasors](#ac_circuit-parallel-rlc-phasors), [Phase shift signals](#ac_circuit-phase-shift-signals), [Power factor correction](#ac_circuit-power-factor-correction), [Resonance curve](#ac_circuit-resonance-curve), [Resonance two resistances](#ac_circuit-resonance-two-resistances), [Series rlc phasors](#ac_circuit-series-rlc-phasors), [Three phase star](#ac_circuit-three-phase-star), [Workshop powers french](#ac_circuit-workshop-powers-french) |
| [`age_pyramid`](#age_pyramid) | [Cameroon expansive](#age_pyramid-cameroon-expansive), [Country in thousands](#age_pyramid-country-in-thousands), [Japan constrictive](#age_pyramid-japan-constrictive), [Pyramid statement](#age_pyramid-pyramid-statement), [Town comparison](#age_pyramid-town-comparison) |
| [`beam`](#beam) | [Cantilever triangular](#beam-cantilever-triangular), [Continuous beam](#beam-continuous-beam), [Exercise statement](#beam-exercise-statement), [Fixed both ends comma](#beam-fixed-both-ends-comma), [Overhang couple](#beam-overhang-couple), [Propped cantilever](#beam-propped-cantilever), [Simply supported](#beam-simply-supported) |
| [`building_plan`](#building_plan) | [Foundation plan](#building_plan-foundation-plan), [L shaped statement comma](#building_plan-l-shaped-statement-comma), [Two bedroom house](#building_plan-two-bedroom-house) |
| [`building_section`](#building_section) | [Accessible flat roof](#building_section-accessible-flat-roof), [Flat roof statement](#building_section-flat-roof-statement), [Rib and block numbers](#building_section-rib-and-block-numbers), [Solid slab names](#building_section-solid-slab-names), [Timber floor insulated](#building_section-timber-floor-insulated), [Timber truss names](#building_section-timber-truss-names) |
| [`charged_particle`](#charged_particle) | [Cyclotron proton](#charged_particle-cyclotron-proton), [Electron full circle](#charged_particle-electron-full-circle), [Electron screen](#charged_particle-electron-screen), [Electron strip screen](#charged_particle-electron-strip-screen), [Hall effect copper](#charged_particle-hall-effect-copper), [Particle hits the plate](#charged_particle-particle-hits-the-plate), [Potassium isotopes](#charged_particle-potassium-isotopes), [Proton half circle](#charged_particle-proton-half-circle), [Proton statement french](#charged_particle-proton-statement-french), [Wien filter](#charged_particle-wien-filter), [Wien filter principle](#charged_particle-wien-filter-principle) |
| [`chart`](#chart) | [Boxplots](#chart-boxplots), [Damped oscillation](#chart-damped-oscillation), [Donut energy](#chart-donut-energy), [Grouped bars](#chart-grouped-bars), [Histogram unequal classes](#chart-histogram-unequal-classes), [Histogram with polygon](#chart-histogram-with-polygon), [Horizontal bars](#chart-horizontal-bars), [Pie budget](#chart-pie-budget), [Rlc phase shift](#chart-rlc-phase-shift), [Scatter regression](#chart-scatter-regression), [Square and triangle](#chart-square-and-triangle), [Stacked bars](#chart-stacked-bars), [Stem children](#chart-stem-children), [Temperature lines](#chart-temperature-lines) |
| [`chemistry`](#chemistry) | [Aromatic circles](#chemistry-aromatic-circles), [Chemfig passthrough](#chemistry-chemfig-passthrough), [Combustion balanced](#chemistry-combustion-balanced), [Condensed formulas](#chemistry-condensed-formulas), [Developed formulas](#chemistry-developed-formulas), [Drugs](#chemistry-drugs), [Equilibrium](#chemistry-equilibrium), [Esterification](#chemistry-esterification), [Functional groups](#chemistry-functional-groups), [Ions and salts](#chemistry-ions-and-salts), [Redox permanganate](#chemistry-redox-permanganate), [Two step synthesis](#chemistry-two-step-synthesis) |
| [`circuit`](#circuit) | [Ac rlc solved](#circuit-ac-rlc-solved), [American symbols unknown](#circuit-american-symbols-unknown), [Led and resistor](#circuit-led-and-resistor), [Meters and lamps](#circuit-meters-and-lamps), [Mixed circuit no coordinates](#circuit-mixed-circuit-no-coordinates), [Parallel motor](#circuit-parallel-motor), [Potentiometer divider](#circuit-potentiometer-divider), [Rc charging](#circuit-rc-charging), [Rlc oscilloscope](#circuit-rlc-oscilloscope), [Series lamp](#circuit-series-lamp), [Two meshes solved](#circuit-two-meshes-solved), [Wheatstone bridge](#circuit-wheatstone-bridge) |
| [`climate_chart`](#climate_chart) | [Cairo desert](#climate_chart-cairo-desert), [Climate statement](#climate_chart-climate-statement), [Douala monsoon](#climate_chart-douala-monsoon), [Maroua gaussen](#climate_chart-maroua-gaussen), [Moscow continental](#climate_chart-moscow-continental), [Paris oceanic](#climate_chart-paris-oceanic), [Sydney southern](#climate_chart-sydney-southern), [Yaounde savanna](#climate_chart-yaounde-savanna) |
| [`cross_section`](#cross_section) | [Folded section](#cross_section-folded-section), [Folded section french](#cross_section-folded-section-french), [Graben normal faults](#cross_section-graben-normal-faults), [Section from map](#cross_section-section-from-map), [Statement draw section](#cross_section-statement-draw-section), [Topographic profile map](#cross_section-topographic-profile-map), [Topographic profile statement](#cross_section-topographic-profile-statement), [Unconformity pluton dyke](#cross_section-unconformity-pluton-dyke) |
| [`dipole_characteristic`](#dipole_characteristic) | [Battery and resistor](#dipole_characteristic-battery-and-resistor), [Diode threshold](#dipole_characteristic-diode-threshold), [Lamp operating point french](#dipole_characteristic-lamp-operating-point-french), [Led with its resistor](#dipole_characteristic-led-with-its-resistor), [Measured generator fit](#dipole_characteristic-measured-generator-fit), [Motor and generator statement](#dipole_characteristic-motor-and-generator-statement), [Resistor measured french](#dipole_characteristic-resistor-measured-french), [Zener diode](#dipole_characteristic-zener-diode) |
| [`electric_field`](#electric_field) | [Capacitor gap to find french](#electric_field-capacitor-gap-to-find-french), [Capacitor potentials](#electric_field-capacitor-potentials), [Charged pendulum](#electric_field-charged-pendulum), [Dipole couple](#electric_field-dipole-couple), [Dipole field](#electric_field-dipole-field), [Field at a point](#electric_field-field-at-a-point), [Millikan drop](#electric_field-millikan-drop), [Quadrupole](#electric_field-quadrupole), [Rod statement french](#electric_field-rod-statement-french), [Triangle statement](#electric_field-triangle-statement), [Two like charges](#electric_field-two-like-charges) |
| [`foundation_section`](#foundation_section) | [Block wall quantities](#foundation_section-block-wall-quantities), [Concrete wall slab comma](#foundation_section-concrete-wall-slab-comma), [Numbered statement](#foundation_section-numbered-statement), [Rubble wall flat footing](#foundation_section-rubble-wall-flat-footing) |
| [`geometry2d`](#geometry2d) | [Circumcircle](#geometry2d-circumcircle), [Hexagon and sector](#geometry2d-hexagon-and-sector), [Incircle and bisectors](#geometry2d-incircle-and-bisectors), [Pythagoras](#geometry2d-pythagoras), [Rotation](#geometry2d-rotation), [Tangents from a point](#geometry2d-tangents-from-a-point), [Vectors parallelogram](#geometry2d-vectors-parallelogram) |
| [`geometry3d`](#geometry3d) | [Axes plane](#geometry3d-axes-plane), [Cone section](#geometry3d-cone-section), [Cube diagonal](#geometry3d-cube-diagonal), [Cube section](#geometry3d-cube-section), [Cylinder](#geometry3d-cylinder), [Frustum](#geometry3d-frustum), [Prism](#geometry3d-prism), [Pyramid](#geometry3d-pyramid), [Sphere](#geometry3d-sphere), [Tetrahedron](#geometry3d-tetrahedron), [Vectors](#geometry3d-vectors) |
| [`grain_size`](#grain_size) | [Beach sand folk ward](#grain_size-beach-sand-folk-ward), [Clay hydrometer and gravel](#grain_size-clay-hydrometer-and-gravel), [Fine soils french chart](#grain_size-fine-soils-french-chart), [Lateritic gravel gtr](#grain_size-lateritic-gravel-gtr), [Road materials astm](#grain_size-road-materials-astm), [Sandy soil sieve masses](#grain_size-sandy-soil-sieve-masses), [Statement sieve analysis](#grain_size-statement-sieve-analysis) |
| [`graph`](#graph) | [Directed cycle](#graph-directed-cycle), [Undirected k4](#graph-undirected-k4), [Weighted digraph](#graph-weighted-digraph) |
| [`induction`](#induction) | [Alternator](#induction-alternator), [Changing field](#induction-changing-field), [Lenz magnet away](#induction-lenz-magnet-away), [Lenz magnet towards](#induction-lenz-magnet-towards), [Limit speed french](#induction-limit-speed-french), [Loop statement french](#induction-loop-statement-french), [Loop through a field](#induction-loop-through-a-field), [Moving rod](#induction-moving-rod), [Self induction french](#induction-self-induction-french), [Transformer](#induction-transformer), [Triangular flux](#induction-triangular-flux) |
| [`karnaugh_map`](#karnaugh_map) | [Four variable wrap](#karnaugh_map-four-variable-wrap), [Karnaugh statement](#karnaugh_map-karnaugh-statement), [Product of sums](#karnaugh_map-product-of-sums), [Seven segment a](#karnaugh_map-seven-segment-a), [Three variables](#karnaugh_map-three-variables), [With dont cares](#karnaugh_map-with-dont-cares) |
| [`laplace_force`](#laplace_force) | [Barlow wheel](#laplace_force-barlow-wheel), [Cotton balance](#laplace_force-cotton-balance), [Cotton balance statement](#laplace_force-cotton-balance-statement), [Couple on a coil](#laplace_force-couple-on-a-coil), [Hanging rod](#laplace_force-hanging-rod), [Inclined rails french](#laplace_force-inclined-rails-french), [Moving coil meter](#laplace_force-moving-coil-meter), [Parallel conductors](#laplace_force-parallel-conductors), [Pivoted rod mercury](#laplace_force-pivoted-rod-mercury), [Rod on rails](#laplace_force-rod-on-rails) |
| [`logic_diagram`](#logic_diagram) | [Full adder](#logic_diagram-full-adder), [Ieee terminals](#logic_diagram-ieee-terminals), [Logic statement](#logic_diagram-logic-statement), [Nand only](#logic_diagram-nand-only), [Nor only xor](#logic_diagram-nor-only-xor), [Sum of products](#logic_diagram-sum-of-products) |
| [`magnetic_field`](#magnetic_field) | [Bar magnet needles](#magnetic_field-bar-magnet-needles), [Compass in a solenoid](#magnetic_field-compass-in-a-solenoid), [Current loop](#magnetic_field-current-loop), [Helmholtz coils](#magnetic_field-helmholtz-coils), [Horseshoe magnet](#magnetic_field-horseshoe-magnet), [Opposite wires field](#magnetic_field-opposite-wires-field), [Parallel wires same current](#magnetic_field-parallel-wires-same-current), [Solenoid](#magnetic_field-solenoid), [Solenoid statement](#magnetic_field-solenoid-statement), [Straight wire](#magnetic_field-straight-wire), [Two magnets repel](#magnetic_field-two-magnets-repel) |
| [`mechanical_drawing`](#mechanical_drawing) | [Bracket statement](#mechanical_drawing-bracket-statement), [Cover counterbored circle](#mechanical_drawing-cover-counterbored-circle), [Flange section](#mechanical_drawing-flange-section), [Guide plate iso comma](#mechanical_drawing-guide-plate-iso-comma), [Shaft with keyway](#mechanical_drawing-shaft-with-keyway), [Spindle grooves](#mechanical_drawing-spindle-grooves), [Support with boss](#mechanical_drawing-support-with-boss) |
| [`mechanics`](#mechanics) | [Atwood machine](#mechanics-atwood-machine), [Cantilever](#mechanics-cantilever), [Floating block](#mechanics-floating-block), [Free body incline](#mechanics-free-body-incline), [Incline pulley](#mechanics-incline-pulley), [Pendulum](#mechanics-pendulum), [Projectile](#mechanics-projectile), [Satellite](#mechanics-satellite), [Simply supported beam](#mechanics-simply-supported-beam), [Spring oscillator](#mechanics-spring-oscillator) |
| [`optics`](#optics) | [Astronomical telescope](#optics-astronomical-telescope), [Concave mirror](#optics-concave-mirror), [Converging real image](#optics-converging-real-image), [Convex mirror](#optics-convex-mirror), [Diverging lens](#optics-diverging-lens), [Exercise blank](#optics-exercise-blank), [Magnifier](#optics-magnifier), [Microscope](#optics-microscope), [Plane mirror](#optics-plane-mirror), [Prism](#optics-prism), [Prism dispersion](#optics-prism-dispersion), [Refraction air water](#optics-refraction-air-water), [Total internal reflection](#optics-total-internal-reflection) |
| [`oscilloscope`](#oscilloscope) | [Half rectified french](#oscilloscope-half-rectified-french), [Lissajous ellipse](#oscilloscope-lissajous-ellipse), [Lissajous three two](#oscilloscope-lissajous-three-two), [Phase shift rc](#oscilloscope-phase-shift-rc), [Rectified and dc](#oscilloscope-rectified-and-dc), [Sine readings](#oscilloscope-sine-readings), [Square and triangle](#oscilloscope-square-and-triangle), [Statement french](#oscilloscope-statement-french) |
| [`pedigree`](#pedigree) | [Albinism analysis](#pedigree-albinism-analysis), [Albinism genotypes](#pedigree-albinism-genotypes), [Cousin marriage](#pedigree-cousin-marriage), [Haemophilia x linked](#pedigree-haemophilia-x-linked), [Huntington dominant](#pedigree-huntington-dominant), [Mitochondrial leber](#pedigree-mitochondrial-leber), [Pedigree statement](#pedigree-pedigree-statement) |
| [`plot`](#plot) | [Area between curves](#plot-area-between-curves), [Exponential logarithm](#plot-exponential-logarithm), [Polynomial study](#plot-polynomial-study), [Rational asymptotes](#plot-rational-asymptotes), [Tangent and area](#plot-tangent-and-area), [Trigonometric](#plot-trigonometric) |
| [`project_schedule`](#project_schedule) | [House mpm weeks comma](#project_schedule-house-mpm-weeks-comma), [Site gantt blank calendar](#project_schedule-site-gantt-blank-calendar), [Site gantt solution](#project_schedule-site-gantt-solution), [Site pert solution](#project_schedule-site-pert-solution), [Site pert statement](#project_schedule-site-pert-statement), [Site precedence table](#project_schedule-site-precedence-table), [Site ranks solution](#project_schedule-site-ranks-solution), [Site workload latest](#project_schedule-site-workload-latest) |
| [`punnett_square`](#punnett_square) | [Abo blood groups](#punnett_square-abo-blood-groups), [Dihybrid peas](#punnett_square-dihybrid-peas), [Dihybrid statement](#punnett_square-dihybrid-statement), [Drosophila eye colour](#punnett_square-drosophila-eye-colour), [Haemophilia carrier](#punnett_square-haemophilia-carrier), [Monohybrid cross](#punnett_square-monohybrid-cross), [Snapdragon incomplete dominance](#punnett_square-snapdragon-incomplete-dominance), [Testcross](#punnett_square-testcross) |
| [`reinforced_concrete`](#reinforced_concrete) | [Beam section elevation](#reinforced_concrete-beam-section-elevation), [Beam two layers ha](#reinforced_concrete-beam-two-layers-ha), [Circular column](#reinforced_concrete-circular-column), [Column eight bars uk](#reinforced_concrete-column-eight-bars-uk), [Column section elevation](#reinforced_concrete-column-section-elevation), [Footing plan statement](#reinforced_concrete-footing-plan-statement), [Footing section plan](#reinforced_concrete-footing-section-plan) |
| [`rose_diagram`](#rose_diagram) | [Palaeocurrents](#rose_diagram-palaeocurrents), [Quarry joints](#rose_diagram-quarry-joints), [Quarry joints statement](#rose_diagram-quarry-joints-statement) |
| [`school_map`](#school_map) | [Africa countries solution](#school_map-africa-countries-solution), [Africa countries statement](#school_map-africa-countries-statement), [Africa rivers lakes](#school_map-africa-rivers-lakes), [Cameroon cities rivers](#school_map-cameroon-cities-rivers), [Cameroon regions solution](#school_map-cameroon-regions-solution), [Cameroon regions statement](#school_map-cameroon-regions-statement), [World capitals](#school_map-world-capitals) |
| [`sheet_metal`](#sheet_metal) | [Bent part comma](#sheet_metal-bent-part-comma), [Branch pipe](#sheet_metal-branch-pipe), [Cylinder inside diameter](#sheet_metal-cylinder-inside-diameter), [Elbow three elements](#sheet_metal-elbow-three-elements), [Frustum outside diameters](#sheet_metal-frustum-outside-diameters), [Frustum statement](#sheet_metal-frustum-statement), [Oblique cylinder table](#sheet_metal-oblique-cylinder-table) |
| [`sign`](#sign) | [Hatched domain](#sign-hatched-domain), [Quadratic product](#sign-quadratic-product), [Rational function](#sign-rational-function) |
| [`steel_frame`](#steel_frame) | [Howe statement](#steel_frame-howe-statement), [Portal frame rafters](#steel_frame-portal-frame-rafters), [Portal frame truss](#steel_frame-portal-frame-truss), [Pratt girder comma](#steel_frame-pratt-girder-comma), [Roof truss forces](#steel_frame-roof-truss-forces), [Warren method of joints](#steel_frame-warren-method-of-joints) |
| [`steel_profile`](#steel_profile) | [Angles](#steel_profile-angles), [Catalogue extract](#steel_profile-catalogue-extract), [Channel blank](#steel_profile-channel-blank), [Comparison](#steel_profile-comparison), [Hea heb](#steel_profile-hea-heb), [Ipe properties](#steel_profile-ipe-properties) |
| [`stereonet`](#stereonet) | [Faults intersections](#stereonet-faults-intersections), [Faults statement](#stereonet-faults-statement), [Fold pi diagram](#stereonet-fold-pi-diagram), [Joint sets contours](#stereonet-joint-sets-contours), [Lineation mean cone](#stereonet-lineation-mean-cone) |
| [`stratigraphic_log`](#stratigraphic_log) | [Carbonate well french](#stratigraphic_log-carbonate-well-french), [Deltaic coarsening upward](#stratigraphic_log-deltaic-coarsening-upward), [Field log unconformities](#stratigraphic_log-field-log-unconformities), [Fluvial fining upward](#stratigraphic_log-fluvial-fining-upward), [Lithology catalogue french](#stratigraphic_log-lithology-catalogue-french), [Lithology catalogue usgs](#stratigraphic_log-lithology-catalogue-usgs), [Statement draw the log](#stratigraphic_log-statement-draw-the-log), [Statement interpret](#stratigraphic_log-statement-interpret), [Stratigraphic column](#stratigraphic_log-stratigraphic-column), [Volcanic sequence paleosols](#stratigraphic_log-volcanic-sequence-paleosols) |
| [`table`](#table) | [Grade distribution](#table-grade-distribution), [Material properties](#table-material-properties), [Values of a function](#table-values-of-a-function) |
| [`ternary`](#ternary) | [Cas system](#ternary-cas-system), [Folk sandstones](#ternary-folk-sandstones), [Qapf granitoids](#ternary-qapf-granitoids), [Qapf statement](#ternary-qapf-statement), [Qapf volcanic series](#ternary-qapf-volcanic-series), [Shepard estuary](#ternary-shepard-estuary), [Usda soil statement](#ternary-usda-soil-statement), [Usda soil textures](#ternary-usda-soil-textures) |
| [`timeline`](#timeline) | [African independence name events](#timeline-african-independence-name-events), [Ancient rome bc](#timeline-ancient-rome-bc), [Ancient rome statement](#timeline-ancient-rome-statement), [Cold war dates](#timeline-cold-war-dates), [French revolution days](#timeline-french-revolution-days), [Great periods bce ce](#timeline-great-periods-bce-ce) |
| [`timing_diagram`](#timing_diagram) | [Counter t flip flops](#timing_diagram-counter-t-flip-flops), [D flip flop](#timing_diagram-d-flip-flop), [Gates half adder](#timing_diagram-gates-half-adder), [Jk falling edge](#timing_diagram-jk-falling-edge), [Ripple divider](#timing_diagram-ripple-divider), [Timing statement](#timing_diagram-timing-statement) |
| [`transient`](#transient) | [Lc energies french](#transient-lc-energies-french), [Rc capacitance to find](#transient-rc-capacitance-to-find), [Rc charge](#transient-rc-charge), [Rc discharge french](#transient-rc-discharge-french), [Rc square wave](#transient-rc-square-wave), [Rc statement](#transient-rc-statement), [Rc three resistances french](#transient-rc-three-resistances-french), [Rl current settles](#transient-rl-current-settles), [Rl on and off french](#transient-rl-on-and-off-french), [Rlc damped](#transient-rlc-damped), [Rlc three regimes](#transient-rlc-three-regimes) |
| [`truth_table`](#truth_table) | [Alarm true false](#truth_table-alarm-true-false), [De morgan](#truth_table-de-morgan), [From minterms](#truth_table-from-minterms), [Full adder](#truth_table-full-adder), [Majority vote](#truth_table-majority-vote), [Truth statement](#truth_table-truth-statement) |
| [`variation`](#variation) | [Cubic inflection](#variation-cubic-inflection), [Intermediate value theorem](#variation-intermediate-value-theorem), [Logarithm](#variation-logarithm), [Rational asymptote](#variation-rational-asymptote), [Square without derivative](#variation-square-without-derivative) |

## ac_circuit

The sinusoidal regime: Fresnel's phasors of RLC circuits, voltage and current against time, resonance and bandwidth, triangle of powers and power factor correction, balanced three-phase systems, with impedances, phases, currents and powers computed.

<a id="ac_circuit-impedance-triangle-french"></a>
### Impedance triangle french

![ac_circuit / impedance_triangle_french](ac_circuit/impedance_triangle_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "phasors",
    "scale": "impedances",
    "R": 40,
    "L": 0.2,
    "r": 12,
    "U": 24,
    "f": 50
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "phasors",
  "association": "series",
  "formulas": {
    "impedance": "Z = sqrt((R + r)^2 + (L w - 1/(C w))^2)",
    "phase": "tan(phi) = (L w - 1/(C w)) / (R + r)"
  },
  "omega_rad_per_s": 314.2,
  "impedance_ohm": 81.56,
  "current_A": 0.2943,
  "voltage_V": 24.0,
  "phase_of_voltage_over_current_deg": 50.39,
  "character": "inductive, i lags behind u",
  "power_factor": 0.6376,
  "active_power_W": 4.503,
  "reactive_power_var": 5.441,
  "apparent_power_VA": 7.062,
  "inductive_reactance_ohm": 62.83,
  "vectors": [
    {
      "name": "R",
      "value": 40.0,
      "unit": "ohm",
      "angle_deg": 0.0
    },
    {
      "name": "r",
      "value": 12.0,
      "unit": "ohm",
      "angle_deg": 0.0
    },
    {
      "name": "L w",
      "value": 62.83,
      "unit": "ohm",
      "angle_deg": 90.0
    }
  ],
  "voltage_across_the_coil_V": 18.82
}
```

</details>

<a id="ac_circuit-instantaneous-power"></a>
### Instantaneous power

![ac_circuit / instantaneous_power](ac_circuit/instantaneous_power.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "signals",
    "voltage": 230,
    "current": 2,
    "phase": 40,
    "frequency": 50,
    "show_power": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "signals",
  "formulas": {
    "voltage": "u = U sqrt(2) cos(w t + phi)",
    "current": "i = I sqrt(2) cos(w t)",
    "shift": "dt = phi T / 360"
  },
  "omega_rad_per_s": 314.2,
  "impedance_ohm": 115.0,
  "current_A": 2.0,
  "voltage_V": 230.0,
  "phase_of_voltage_over_current_deg": 40.0,
  "character": "inductive, i lags behind u",
  "power_factor": 0.766,
  "active_power_W": 352.4,
  "reactive_power_var": 295.7,
  "apparent_power_VA": 460.0,
  "period_s": 0.02,
  "peak_voltage_V": 325.3,
  "peak_current_A": 2.828,
  "time_shift_s": 0.002222
}
```

</details>

<a id="ac_circuit-parallel-rlc-phasors"></a>
### Parallel rlc phasors

![ac_circuit / parallel_rlc_phasors](ac_circuit/parallel_rlc_phasors.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "phasors",
    "association": "parallel",
    "R": 100,
    "L": 0.2,
    "C": 2e-05,
    "U": 230,
    "f": 50
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "phasors",
  "association": "parallel",
  "formulas": {
    "admittance": "1/Z = 1/R + 1/(r + j L w) + j C w"
  },
  "omega_rad_per_s": 314.2,
  "impedance_ohm": 72.02,
  "current_A": 3.193,
  "voltage_V": 230.0,
  "phase_of_voltage_over_current_deg": 43.93,
  "character": "inductive, i lags behind u",
  "power_factor": 0.7202,
  "active_power_W": 529.0,
  "reactive_power_var": 509.5,
  "apparent_power_VA": 734.5,
  "inductive_reactance_ohm": 62.83,
  "capacitive_reactance_ohm": 159.2,
  "resonance_frequency_Hz": 79.58,
  "vectors": [
    {
      "name": "I_R",
      "value": 2.3,
      "unit": "A",
      "angle_deg": 0.0
    },
    {
      "name": "I_L",
      "value": 3.661,
      "unit": "A",
      "angle_deg": -90.0
    },
    {
      "name": "I_C",
      "value": 1.445,
      "unit": "A",
      "angle_deg": 90.0
    }
  ]
}
```

</details>

<a id="ac_circuit-phase-shift-signals"></a>
### Phase shift signals

![ac_circuit / phase_shift_signals](ac_circuit/phase_shift_signals.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "signals",
    "R": 100,
    "L": 0.25,
    "U": 12,
    "f": 50
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "signals",
  "formulas": {
    "voltage": "u = U sqrt(2) cos(w t + phi)",
    "current": "i = I sqrt(2) cos(w t)",
    "shift": "dt = phi T / 360"
  },
  "omega_rad_per_s": 314.2,
  "impedance_ohm": 127.2,
  "current_A": 0.09437,
  "voltage_V": 12.0,
  "phase_of_voltage_over_current_deg": 38.15,
  "character": "inductive, i lags behind u",
  "power_factor": 0.7864,
  "active_power_W": 0.8906,
  "reactive_power_var": 0.6995,
  "apparent_power_VA": 1.132,
  "inductive_reactance_ohm": 78.54,
  "period_s": 0.02,
  "peak_voltage_V": 16.97,
  "peak_current_A": 0.1335,
  "time_shift_s": 0.002119
}
```

</details>

<a id="ac_circuit-power-factor-correction"></a>
### Power factor correction

![ac_circuit / power_factor_correction](ac_circuit/power_factor_correction.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "power",
    "loads": [
      {
        "power": 4000,
        "power_factor": 0.7
      }
    ],
    "voltage": 230,
    "target_power_factor": 0.93
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "power",
  "formulas": {
    "active": "P = U I cos(phi)",
    "reactive": "Q = U I sin(phi) = P tan(phi)",
    "apparent": "S = U I = sqrt(P^2 + Q^2)",
    "capacitor": "C = (Q - Q') / (w U^2)"
  },
  "active_power_W": 4000.0,
  "reactive_power_var": 4081.0,
  "apparent_power_VA": 5714.0,
  "power_factor": 0.7,
  "phase_deg": 45.57,
  "line_current_A": 24.84,
  "after_correction": {
    "power_factor": 0.93,
    "reactive_power_var": 1581.0,
    "capacitor_power_var": 2500.0,
    "capacitance_F": 0.0001504,
    "line_current_A": 18.7
  }
}
```

</details>

<a id="ac_circuit-resonance-curve"></a>
### Resonance curve

![ac_circuit / resonance_curve](ac_circuit/resonance_curve.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "resonance",
    "R": 40,
    "L": 0.1,
    "C": 1e-06,
    "U": 6
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "resonance",
  "formulas": {
    "resonance": "L C w0^2 = 1, f0 = 1 / (2 pi sqrt(L C))",
    "bandwidth": "df = R / (2 pi L)",
    "quality": "Q = f0 / df"
  },
  "resonance_frequency_Hz": 503.3,
  "curves": [
    {
      "resistance_ohm": 40.0,
      "current_at_resonance_A": 0.15,
      "quality_factor": 7.906,
      "bandwidth_Hz": 63.66,
      "limits_Hz": [
        472.5,
        536.1
      ],
      "resonance": "sharp",
      "voltage_across_C_at_resonance_V": 47.43
    }
  ]
}
```

</details>

<a id="ac_circuit-resonance-two-resistances"></a>
### Resonance two resistances

![ac_circuit / resonance_two_resistances](ac_circuit/resonance_two_resistances.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "resonance",
    "R": 50,
    "L": 0.1,
    "C": 1e-06,
    "U": 6,
    "other_resistances": [
      120,
      250
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "resonance",
  "formulas": {
    "resonance": "L C w0^2 = 1, f0 = 1 / (2 pi sqrt(L C))",
    "bandwidth": "df = R / (2 pi L)",
    "quality": "Q = f0 / df"
  },
  "resonance_frequency_Hz": 503.3,
  "curves": [
    {
      "resistance_ohm": 50.0,
      "current_at_resonance_A": 0.12,
      "quality_factor": 6.325,
      "bandwidth_Hz": 79.58,
      "limits_Hz": [
        465.1,
        544.7
      ],
      "resonance": "sharp",
      "voltage_across_C_at_resonance_V": 37.95
    },
    {
      "resistance_ohm": 120.0,
      "current_at_resonance_A": 0.05,
      "quality_factor": 2.635,
      "bandwidth_Hz": 191.0,
      "limits_Hz": [
        416.8,
        607.8
      ],
      "resonance": "flat",
      "voltage_across_C_at_resonance_V": 15.81
    },
    {
      "resistance_ohm": 250.0,
      "current_at_resonance_A": 0.024,
      "quality_factor": 1.265,
      "bandwidth_Hz": 397.9,
      "limits_Hz": [
        342.2,
        740.1
      ],
      "resonance": "flat",
      "voltage_across_C_at_resonance_V": 7.589
    }
  ]
}
```

</details>

<a id="ac_circuit-series-rlc-phasors"></a>
### Series rlc phasors

![ac_circuit / series_rlc_phasors](ac_circuit/series_rlc_phasors.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "phasors",
    "R": 60,
    "L": 0.4,
    "C": 4e-05,
    "U": 120,
    "f": 50
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "phasors",
  "association": "series",
  "formulas": {
    "impedance": "Z = sqrt((R + r)^2 + (L w - 1/(C w))^2)",
    "phase": "tan(phi) = (L w - 1/(C w)) / (R + r)"
  },
  "omega_rad_per_s": 314.2,
  "impedance_ohm": 75.66,
  "current_A": 1.586,
  "voltage_V": 120.0,
  "phase_of_voltage_over_current_deg": 37.53,
  "character": "inductive, i lags behind u",
  "power_factor": 0.7931,
  "active_power_W": 150.9,
  "reactive_power_var": 115.9,
  "apparent_power_VA": 190.3,
  "inductive_reactance_ohm": 125.7,
  "capacitive_reactance_ohm": 79.58,
  "resonance_frequency_Hz": 39.79,
  "vectors": [
    {
      "name": "U_R",
      "value": 95.17,
      "unit": "V",
      "angle_deg": 0.0
    },
    {
      "name": "U_L",
      "value": 199.3,
      "unit": "V",
      "angle_deg": 90.0
    },
    {
      "name": "U_C",
      "value": 126.2,
      "unit": "V",
      "angle_deg": -90.0
    }
  ]
}
```

</details>

<a id="ac_circuit-three-phase-star"></a>
### Three phase star

![ac_circuit / three_phase_star](ac_circuit/three_phase_star.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "three_phase",
    "phase_voltage": 230,
    "impedance": 46,
    "power_factor": 0.8
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "three_phase",
  "connection": "star",
  "formulas": {
    "voltages": "U = sqrt(3) V",
    "power": "P = sqrt(3) U I cos(phi)",
    "currents": "star: I = J = V / Z"
  },
  "phase_voltage_V": 230.0,
  "line_voltage_V": 398.4,
  "branch_current_A": 5.0,
  "line_current_A": 5.0,
  "active_power_W": 2760.0,
  "apparent_power_VA": 3450.0,
  "reactive_power_var": 2070.0
}
```

</details>

<a id="ac_circuit-workshop-powers-french"></a>
### Workshop powers french

![ac_circuit / workshop_powers_french](ac_circuit/workshop_powers_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "power",
    "voltage": 230,
    "loads": [
      {
        "P": 2000,
        "cos_phi": 0.75
      },
      {
        "P": 1500,
        "cos_phi": 1
      },
      {
        "P": 1000,
        "cos_phi": 0.6
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "power",
  "formulas": {
    "active": "P = U I cos(phi)",
    "reactive": "Q = U I sin(phi) = P tan(phi)",
    "apparent": "S = U I = sqrt(P^2 + Q^2)",
    "capacitor": "C = (Q - Q') / (w U^2)"
  },
  "active_power_W": 4500.0,
  "reactive_power_var": 3097.0,
  "apparent_power_VA": 5463.0,
  "power_factor": 0.8237,
  "phase_deg": 34.54,
  "loads": [
    {
      "name": "1",
      "P_W": 2000.0,
      "Q_var": 1764.0
    },
    {
      "name": "2",
      "P_W": 1500.0,
      "Q_var": 0.0
    },
    {
      "name": "3",
      "P_W": 1000.0,
      "Q_var": 1333.0
    }
  ],
  "line_current_A": 23.75
}
```

</details>

## age_pyramid

Population pyramids by age and sex, in counts or per cent, with the shares under 15 and over 65, dependency ratio, median age and sex ratio, and the outline of another year to compare

<a id="age_pyramid-cameroon-expansive"></a>
### Cameroon expansive

![age_pyramid / cameroon_expansive](age_pyramid/cameroon_expansive.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Population pyramid of Cameroon",
  "subtitle": "around 2020, approximate values",
  "unit": "percent",
  "male": [
    7.9,
    7.0,
    6.3,
    5.6,
    4.8,
    4.0,
    3.4,
    2.9,
    2.3,
    1.8,
    1.4,
    1.1,
    0.8,
    0.6,
    0.4,
    0.25,
    0.2
  ],
  "female": [
    7.7,
    6.9,
    6.2,
    5.5,
    4.8,
    4.1,
    3.5,
    2.9,
    2.3,
    1.8,
    1.5,
    1.2,
    0.9,
    0.7,
    0.5,
    0.3,
    0.3
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "groups": 17,
  "unit": "percent",
  "total": 101.85,
  "male_total": 50.75,
  "female_total": 51.1,
  "sex_ratio": 99.3,
  "percent_under_15": 41.2,
  "percent_15_64": 55.6,
  "percent_65_and_over": 3.2,
  "dependency_ratio": 79.9,
  "young_dependency_ratio": 74.2,
  "old_dependency_ratio": 5.7,
  "median_age": 19.0,
  "median_age_male": 18.7,
  "median_age_female": 19.3,
  "mean_age": 23.3,
  "largest_group": "0-4",
  "shape": "expansive",
  "open_group_width_assumed": 10.0
}
```

</details>

<a id="age_pyramid-country-in-thousands"></a>
### Country in thousands

![age_pyramid / country_in_thousands](age_pyramid/country_in_thousands.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "An imaginary country",
  "subtitle": "census counts in thousands, illustrative",
  "unit": "count",
  "unit_label": "thousands",
  "display": "count",
  "male": [
    1210,
    1150,
    1090,
    1020,
    940,
    860,
    780,
    700,
    620,
    540,
    450,
    370,
    290,
    220,
    150,
    90,
    60
  ],
  "female": [
    1180,
    1130,
    1070,
    1010,
    940,
    870,
    790,
    720,
    640,
    560,
    480,
    400,
    320,
    250,
    180,
    120,
    90
  ],
  "show": {
    "table": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "groups": 17,
  "unit": "count",
  "total": 21290.0,
  "male_total": 10540.0,
  "female_total": 10750.0,
  "sex_ratio": 98.0,
  "percent_under_15": 32.1,
  "percent_15_64": 62.5,
  "percent_65_and_over": 5.4,
  "dependency_ratio": 60.1,
  "young_dependency_ratio": 51.4,
  "old_dependency_ratio": 8.7,
  "median_age": 24.7,
  "median_age_male": 24.3,
  "median_age_female": 25.3,
  "mean_age": 28.3,
  "largest_group": "0-4",
  "shape": "expansive",
  "open_group_width_assumed": 10.0
}
```

</details>

<a id="age_pyramid-japan-constrictive"></a>
### Japan constrictive

![age_pyramid / japan_constrictive](age_pyramid/japan_constrictive.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Population pyramid of Japan",
  "subtitle": "around 2020, approximate values",
  "unit": "percent",
  "male": [
    1.8,
    2.0,
    2.1,
    2.2,
    2.5,
    2.5,
    2.6,
    2.9,
    3.3,
    3.9,
    3.5,
    3.1,
    2.9,
    3.3,
    3.6,
    2.5,
    3.3
  ],
  "female": [
    1.7,
    1.9,
    2.0,
    2.1,
    2.4,
    2.4,
    2.5,
    2.8,
    3.2,
    3.8,
    3.5,
    3.1,
    3.0,
    3.5,
    4.1,
    3.1,
    6.0
  ],
  "colors": [
    "teal",
    "orange"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "groups": 17,
  "unit": "percent",
  "total": 99.1,
  "male_total": 48.0,
  "female_total": 51.1,
  "sex_ratio": 93.9,
  "percent_under_15": 11.6,
  "percent_15_64": 58.7,
  "percent_65_and_over": 29.7,
  "dependency_ratio": 70.3,
  "young_dependency_ratio": 19.8,
  "old_dependency_ratio": 50.5,
  "median_age": 49.3,
  "median_age_male": 47.7,
  "median_age_female": 51.1,
  "mean_age": 48.1,
  "largest_group": "80+",
  "shape": "constrictive",
  "open_group_width_assumed": 10.0
}
```

</details>

<a id="age_pyramid-pyramid-statement"></a>
### Pyramid statement

![age_pyramid / pyramid_statement](age_pyramid/pyramid_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: draw the age pyramid of this village",
  "subtitle": "illustrative counts",
  "unit": "count",
  "groups": [
    "0-14",
    "15-29",
    "30-44",
    "45-59",
    "60-74",
    "75+"
  ],
  "male": [
    410,
    330,
    240,
    170,
    90,
    30
  ],
  "female": [
    400,
    340,
    250,
    180,
    110,
    50
  ],
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "groups": 6,
  "unit": "count",
  "total": 2600.0,
  "male_total": 1270.0,
  "female_total": 1330.0,
  "sex_ratio": 95.5,
  "percent_under_15": 31.2,
  "percent_15_64": 60.6,
  "percent_65_and_over": 8.2,
  "dependency_ratio": 64.9,
  "young_dependency_ratio": 51.4,
  "old_dependency_ratio": 13.5,
  "median_age": 26.0,
  "median_age_male": 25.2,
  "median_age_female": 26.7,
  "mean_age": 29.9,
  "largest_group": "0-14",
  "shape": "expansive",
  "open_group_width_assumed": 10.0
}
```

</details>

<a id="age_pyramid-town-comparison"></a>
### Town comparison

![age_pyramid / town_comparison](age_pyramid/town_comparison.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "An imaginary town, 2000 and 2025",
  "subtitle": "2025",
  "unit": "count",
  "unit_label": "people",
  "groups": [
    "0-9",
    "10-19",
    "20-29",
    "30-39",
    "40-49",
    "50-59",
    "60-69",
    "70-79",
    "80+"
  ],
  "male": [
    1180,
    1250,
    1100,
    1210,
    1290,
    1150,
    980,
    620,
    310
  ],
  "female": [
    1120,
    1190,
    1080,
    1230,
    1320,
    1210,
    1080,
    760,
    520
  ],
  "compare": {
    "label": "2000",
    "male": [
      1520,
      1480,
      1350,
      1300,
      1120,
      860,
      610,
      380,
      150
    ],
    "female": [
      1460,
      1430,
      1330,
      1310,
      1150,
      900,
      700,
      480,
      260
    ]
  },
  "show": {
    "values": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "groups": 9,
  "unit": "count",
  "total": 18600.0,
  "male_total": 9090.0,
  "female_total": 9510.0,
  "sex_ratio": 95.6,
  "percent_under_15": 18.9,
  "percent_15_64": 63.7,
  "percent_65_and_over": 17.4,
  "dependency_ratio": 57.1,
  "young_dependency_ratio": 29.7,
  "old_dependency_ratio": 27.4,
  "median_age": 39.8,
  "median_age_male": 38.4,
  "median_age_female": 41.0,
  "mean_age": 40.0,
  "largest_group": "40-49",
  "shape": "stationary",
  "open_group_width_assumed": 10.0,
  "compare": {
    "label": "2000",
    "total": 17790.0,
    "percent_under_15": 24.9,
    "percent_65_and_over": 10.8,
    "median_age": 31.2,
    "change_percent": 4.6
  }
}
```

</details>

## beam

Beams on supports: reactions, shear force, bending moment and deflection diagrams.

<a id="beam-cantilever-triangular"></a>
### Cantilever triangular

![beam / cantilever_triangular](beam/cantilever_triangular.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "length": 3,
  "supports": [
    {
      "name": "A",
      "x": 0,
      "type": "fixed"
    }
  ],
  "point_loads": [
    {
      "name": "P",
      "x": 3,
      "value": 10
    }
  ],
  "distributed_loads": [
    {
      "x_start": 0,
      "x_end": 3,
      "q_start": 0,
      "q_end": 6
    }
  ],
  "show": {
    "reactions": "values"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": false,
  "degree_of_indeterminacy": 0,
  "total_load": 19.0,
  "reactions": {
    "A": {
      "x": 0.0,
      "type": "fixed",
      "vertical": 19.0,
      "moment": 48.0
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 19.0
    },
    {
      "x": 3.0,
      "left": 10.0
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": -48.0
    },
    {
      "x": 3.0,
      "left": 0.0
    }
  ],
  "max_moment": {
    "value": -48.0,
    "x": 0.0
  },
  "max_hogging_moment": {
    "value": -48.0,
    "x": 0.0
  },
  "max_shear": 19.0,
  "max_deflection": {
    "x": 3.0,
    "EI_times_deflection": -134.55
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>

<a id="beam-continuous-beam"></a>
### Continuous beam

![beam / continuous_beam](beam/continuous_beam.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Continuous beam over three supports",
  "length": 10,
  "supports": [
    {
      "name": "A",
      "x": 0,
      "type": "pin"
    },
    {
      "name": "B",
      "x": 5,
      "type": "roller"
    },
    {
      "name": "C",
      "x": 10,
      "type": "roller"
    }
  ],
  "point_loads": [
    {
      "name": "P",
      "x": 7.5,
      "value": 40
    }
  ],
  "distributed_loads": [
    {
      "name": "q",
      "x_start": 0,
      "x_end": 5,
      "q_start": 12
    }
  ],
  "EI": 35000,
  "show": {
    "reactions": "values",
    "deflection": "drawn"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": true,
  "degree_of_indeterminacy": 1,
  "total_load": 100.0,
  "reactions": {
    "A": {
      "x": 0.0,
      "type": "pin",
      "vertical": 22.5
    },
    "B": {
      "x": 5.0,
      "type": "roller",
      "vertical": 65.0
    },
    "C": {
      "x": 10.0,
      "type": "roller",
      "vertical": 12.5
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 22.5
    },
    {
      "x": 5.0,
      "left": -37.5,
      "right": 27.5
    },
    {
      "x": 7.5,
      "left": 27.5,
      "right": -12.5
    },
    {
      "x": 10.0,
      "left": -12.5
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": 0.0
    },
    {
      "x": 5.0,
      "left": -37.5,
      "right": -37.5
    },
    {
      "x": 7.5,
      "left": 31.25,
      "right": 31.25
    },
    {
      "x": 10.0,
      "left": 0.0
    }
  ],
  "max_moment": {
    "value": -37.5,
    "x": 5.0
  },
  "max_sagging_moment": {
    "value": 31.25,
    "x": 7.5
  },
  "max_hogging_moment": {
    "value": -37.5,
    "x": 5.0
  },
  "max_shear": 37.5,
  "zero_shear_at": [
    1.875
  ],
  "max_deflection": {
    "x": 7.7639,
    "EI_times_deflection": -46.5847,
    "value": -0.00133099,
    "unit": "m",
    "value_mm": -1.331
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>

<a id="beam-exercise-statement"></a>
### Exercise statement

![beam / exercise_statement](beam/exercise_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "length": 6,
  "supports": [
    {
      "name": "A",
      "x": 0,
      "type": "pin"
    },
    {
      "name": "B",
      "x": 6,
      "type": "roller"
    }
  ],
  "point_loads": [
    {
      "name": "F",
      "x": 2,
      "value": 20
    }
  ],
  "distributed_loads": [
    {
      "name": "q",
      "x_start": 0,
      "x_end": 6,
      "q_start": 10
    }
  ],
  "show": {
    "reactions": "unknown",
    "shear": "none",
    "moment": "none"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": false,
  "degree_of_indeterminacy": 0,
  "total_load": 80.0,
  "reactions": {
    "A": {
      "x": 0.0,
      "type": "pin",
      "vertical": 43.3333
    },
    "B": {
      "x": 6.0,
      "type": "roller",
      "vertical": 36.6667
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 43.3333
    },
    {
      "x": 2.0,
      "left": 23.3333,
      "right": 3.3333
    },
    {
      "x": 6.0,
      "left": -36.6667
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": 0.0
    },
    {
      "x": 2.0,
      "left": 66.6667,
      "right": 66.6667
    },
    {
      "x": 6.0,
      "left": 0.0
    }
  ],
  "max_moment": {
    "value": 67.2222,
    "x": 2.3333
  },
  "max_sagging_moment": {
    "value": 67.2222,
    "x": 2.3333
  },
  "max_shear": 43.3333,
  "zero_shear_at": [
    2.3333
  ],
  "max_deflection": {
    "x": 2.9149,
    "EI_times_deflection": -245.6534
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>

<a id="beam-fixed-both-ends-comma"></a>
### Fixed both ends comma

![beam / fixed_both_ends_comma](beam/fixed_both_ends_comma.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "length": 5,
  "supports": [
    {
      "name": "A",
      "x": 0,
      "type": "fixed"
    },
    {
      "name": "B",
      "x": 5,
      "type": "fixed"
    }
  ],
  "point_loads": [
    {
      "name": "P",
      "x": 2,
      "value": 25
    }
  ],
  "show": {
    "reactions": "values"
  },
  "shear_symbol": "T",
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": true,
  "degree_of_indeterminacy": 2,
  "total_load": 25.0,
  "reactions": {
    "A": {
      "x": 0.0,
      "type": "fixed",
      "vertical": 16.2,
      "moment": 18.0
    },
    "B": {
      "x": 5.0,
      "type": "fixed",
      "vertical": 8.8,
      "moment": -12.0
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 16.2
    },
    {
      "x": 2.0,
      "left": 16.2,
      "right": -8.8
    },
    {
      "x": 5.0,
      "left": -8.8
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": -18.0
    },
    {
      "x": 2.0,
      "left": 14.4,
      "right": 14.4
    },
    {
      "x": 5.0,
      "left": -12.0
    }
  ],
  "max_moment": {
    "value": -18.0,
    "x": 0.0
  },
  "max_sagging_moment": {
    "value": 14.4,
    "x": 2.0
  },
  "max_hogging_moment": {
    "value": -18.0,
    "x": 0.0
  },
  "max_shear": 16.2,
  "max_deflection": {
    "x": 2.2727,
    "EI_times_deflection": -14.876
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>

<a id="beam-overhang-couple"></a>
### Overhang couple

![beam / overhang_couple](beam/overhang_couple.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "length": 8,
  "supports": [
    {
      "name": "A",
      "x": 1,
      "type": "pin"
    },
    {
      "name": "B",
      "x": 6,
      "type": "roller"
    }
  ],
  "point_loads": [
    {
      "name": "F",
      "x": 8,
      "value": 12
    }
  ],
  "distributed_loads": [
    {
      "name": "q",
      "x_start": 1,
      "x_end": 6,
      "q_start": 8
    }
  ],
  "couples": [
    {
      "name": "C",
      "x": 3.5,
      "value": 15
    }
  ],
  "show": {
    "reactions": "values",
    "moment": "blank"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": false,
  "degree_of_indeterminacy": 0,
  "total_load": 52.0,
  "reactions": {
    "A": {
      "x": 1.0,
      "type": "pin",
      "vertical": 18.2
    },
    "B": {
      "x": 6.0,
      "type": "roller",
      "vertical": 33.8
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 0.0
    },
    {
      "x": 1.0,
      "left": 0.0,
      "right": 18.2
    },
    {
      "x": 3.5,
      "left": -1.8,
      "right": -1.8
    },
    {
      "x": 6.0,
      "left": -21.8,
      "right": 12.0
    },
    {
      "x": 8.0,
      "left": 12.0
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": 0.0
    },
    {
      "x": 1.0,
      "left": 0.0,
      "right": 0.0
    },
    {
      "x": 3.5,
      "left": 20.5,
      "right": 5.5
    },
    {
      "x": 6.0,
      "left": -24.0,
      "right": -24.0
    },
    {
      "x": 8.0,
      "left": 0.0
    }
  ],
  "max_moment": {
    "value": -24.0,
    "x": 6.0
  },
  "max_sagging_moment": {
    "value": 20.7025,
    "x": 3.275
  },
  "max_hogging_moment": {
    "value": -24.0,
    "x": 6.0
  },
  "max_shear": 21.8,
  "zero_shear_at": [
    3.275
  ],
  "max_deflection": {
    "x": 8.0,
    "EI_times_deflection": -34.9167
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>

<a id="beam-propped-cantilever"></a>
### Propped cantilever

![beam / propped_cantilever](beam/propped_cantilever.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Propped cantilever (statically indeterminate)",
  "length": 6,
  "supports": [
    {
      "name": "A",
      "x": 0,
      "type": "fixed"
    },
    {
      "name": "B",
      "x": 6,
      "type": "roller"
    }
  ],
  "distributed_loads": [
    {
      "name": "q",
      "x_start": 0,
      "x_end": 6,
      "q_start": 10
    }
  ],
  "EI": 20000,
  "show": {
    "reactions": "values",
    "deflection": "drawn"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": true,
  "degree_of_indeterminacy": 1,
  "total_load": 60.0,
  "reactions": {
    "A": {
      "x": 0.0,
      "type": "fixed",
      "vertical": 37.5,
      "moment": 45.0
    },
    "B": {
      "x": 6.0,
      "type": "roller",
      "vertical": 22.5
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 37.5
    },
    {
      "x": 6.0,
      "left": -22.5
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": -45.0
    },
    {
      "x": 6.0,
      "left": 0.0
    }
  ],
  "max_moment": {
    "value": -45.0,
    "x": 0.0
  },
  "max_sagging_moment": {
    "value": 25.3125,
    "x": 3.75
  },
  "max_hogging_moment": {
    "value": -45.0,
    "x": 0.0
  },
  "max_shear": 37.5,
  "zero_shear_at": [
    3.75
  ],
  "max_deflection": {
    "x": 3.4708,
    "EI_times_deflection": -70.1929,
    "value": -0.00350965,
    "unit": "m",
    "value_mm": -3.5096
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>

<a id="beam-simply-supported"></a>
### Simply supported

![beam / simply_supported](beam/simply_supported.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Simply supported beam",
  "length": 6,
  "supports": [
    {
      "name": "A",
      "x": 0,
      "type": "pin"
    },
    {
      "name": "B",
      "x": 6,
      "type": "roller"
    }
  ],
  "point_loads": [
    {
      "name": "F",
      "x": 2,
      "value": 20
    }
  ],
  "distributed_loads": [
    {
      "name": "q",
      "x_start": 0,
      "x_end": 6,
      "q_start": 10
    }
  ],
  "show": {
    "reactions": "values"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "force": "kN",
    "length": "m",
    "moment": "kN*m"
  },
  "statically_indeterminate": false,
  "degree_of_indeterminacy": 0,
  "total_load": 80.0,
  "reactions": {
    "A": {
      "x": 0.0,
      "type": "pin",
      "vertical": 43.3333
    },
    "B": {
      "x": 6.0,
      "type": "roller",
      "vertical": 36.6667
    }
  },
  "shear_at_key_points": [
    {
      "x": 0.0,
      "right": 43.3333
    },
    {
      "x": 2.0,
      "left": 23.3333,
      "right": 3.3333
    },
    {
      "x": 6.0,
      "left": -36.6667
    }
  ],
  "moment_at_key_points": [
    {
      "x": 0.0,
      "right": 0.0
    },
    {
      "x": 2.0,
      "left": 66.6667,
      "right": 66.6667
    },
    {
      "x": 6.0,
      "left": 0.0
    }
  ],
  "max_moment": {
    "value": 67.2222,
    "x": 2.3333
  },
  "max_sagging_moment": {
    "value": 67.2222,
    "x": 2.3333
  },
  "max_shear": 43.3333,
  "zero_shear_at": [
    2.3333
  ],
  "max_deflection": {
    "x": 2.9149,
    "EI_times_deflection": -245.6534
  },
  "conventions": "V(x) is the sum of the forces left of the section, upward positive; M(x) is positive when the bottom fibre is in tension; deflection is positive upward"
}
```

</details>

## building_plan

Floor plan or foundation plan of a building from its rooms and openings: walls, doors with their swing, windows, chained dimensions, floor areas and quantities.

<a id="building_plan-foundation-plan"></a>
### Foundation plan

![building_plan / foundation_plan](building_plan/foundation_plan.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "figure": "foundations",
  "title": "Two-bedroom house: foundation plan",
  "rooms": [
    {
      "name": "Living room",
      "x0": 0,
      "y0": 0,
      "x1": 5,
      "y1": 4
    },
    {
      "name": "Kitchen",
      "x0": 5,
      "y0": 0,
      "x1": 8,
      "y1": 2.5
    },
    {
      "name": "Shower",
      "x0": 5,
      "y0": 2.5,
      "x1": 8,
      "y1": 4
    },
    {
      "name": "Bedroom 1",
      "x0": 0,
      "y0": 4,
      "x1": 4,
      "y1": 7.5
    },
    {
      "name": "Bedroom 2",
      "x0": 4,
      "y0": 4,
      "x1": 8,
      "y1": 7.5
    }
  ],
  "footing_width": 0.6,
  "footing_depth": 0.3,
  "show": {
    "areas": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "m",
  "rooms": {
    "Living room": {
      "inner_dimensions_m": [
        4.83,
        3.82
      ],
      "area_m2": 18.46
    },
    "Kitchen": {
      "inner_dimensions_m": [
        2.83,
        2.32
      ],
      "area_m2": 6.57
    },
    "Shower": {
      "inner_dimensions_m": [
        2.83,
        1.35
      ],
      "area_m2": 3.81
    },
    "Bedroom 1": {
      "inner_dimensions_m": [
        3.82,
        3.33
      ],
      "area_m2": 12.72
    },
    "Bedroom 2": {
      "inner_dimensions_m": [
        3.83,
        3.33
      ],
      "area_m2": 12.72
    }
  },
  "total_floor_area_m2": 54.28,
  "gross_floor_area_m2": 63.14,
  "overall_dimensions_m": [
    8.2,
    7.7
  ],
  "exterior_walls_length_m": 31.0,
  "partitions_length_m": 18.5,
  "openings": {},
  "walls": {
    "height_m": 3.0,
    "gross_area_m2": 148.5,
    "openings_area_m2": 0.0,
    "net_area_m2": 148.5
  },
  "foundations": {
    "footings_length_m": 49.5,
    "width_m": 0.6,
    "depth_m": 0.3,
    "concrete_m3": 8.91,
    "note": "volumes on the length measured at the wall axes"
  }
}
```

</details>

<a id="building_plan-l-shaped-statement-comma"></a>
### L shaped statement comma

![building_plan / l_shaped_statement_comma](building_plan/l_shaped_statement_comma.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Compute the floor areas of this flat",
  "rooms": [
    {
      "name": "Lounge",
      "x0": 0,
      "y0": 0,
      "x1": 6,
      "y1": 4.5
    },
    {
      "name": "Bedroom",
      "x0": 0,
      "y0": 4.5,
      "x1": 3.5,
      "y1": 8
    },
    {
      "name": "Bathroom",
      "x0": 3.5,
      "y0": 4.5,
      "x1": 6,
      "y1": 6.5
    },
    {
      "name": "Kitchen",
      "x0": 6,
      "y0": 0,
      "x1": 9,
      "y1": 3
    }
  ],
  "openings": [
    {
      "room": "Lounge",
      "side": "south",
      "position": 2.0,
      "width": 2.4,
      "type": "french_window"
    },
    {
      "room": "Lounge",
      "side": "west",
      "position": 1.5,
      "width": 1.0,
      "type": "window"
    },
    {
      "room": "Lounge",
      "side": "east",
      "position": 1.0,
      "width": 0.9,
      "type": "door",
      "opens_inside": false
    },
    {
      "room": "Lounge",
      "side": "east",
      "position": 3.4,
      "width": 0.9,
      "type": "door"
    },
    {
      "room": "Bedroom",
      "side": "south",
      "position": 2.3,
      "width": 0.8,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom",
      "side": "west",
      "position": 1.2,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Bathroom",
      "side": "south",
      "position": 1.2,
      "width": 0.7,
      "type": "door"
    },
    {
      "room": "Bathroom",
      "side": "north",
      "position": 0.8,
      "width": 0.6,
      "type": "window",
      "sill": 1.6,
      "height": 0.6
    },
    {
      "room": "Kitchen",
      "side": "east",
      "position": 0.9,
      "width": 1.2,
      "type": "window"
    }
  ],
  "exterior_wall": 0.25,
  "interior_wall": 0.1,
  "decimal_sign": ",",
  "show": {
    "areas": false,
    "opening_widths": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "m",
  "rooms": {
    "Lounge": {
      "inner_dimensions_m": [
        5.75,
        4.33
      ],
      "area_m2": 24.87
    },
    "Bedroom": {
      "inner_dimensions_m": [
        3.25,
        3.33
      ],
      "area_m2": 10.81
    },
    "Bathroom": {
      "inner_dimensions_m": [
        2.33,
        1.83
      ],
      "area_m2": 4.24
    },
    "Kitchen": {
      "inner_dimensions_m": [
        2.83,
        2.75
      ],
      "area_m2": 7.77
    }
  },
  "total_floor_area_m2": 47.69,
  "gross_floor_area_m2": 57.56,
  "overall_dimensions_m": [
    9.25,
    8.25
  ],
  "exterior_walls_length_m": 34.0,
  "partitions_length_m": 11.0,
  "openings": {
    "french_window": 1,
    "window": 4,
    "door": 4
  },
  "walls": {
    "height_m": 3.0,
    "gross_area_m2": 135.0,
    "openings_area_m2": 16.65,
    "net_area_m2": 118.35
  }
}
```

</details>

<a id="building_plan-two-bedroom-house"></a>
### Two bedroom house

![building_plan / two_bedroom_house](building_plan/two_bedroom_house.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Two-bedroom house",
  "rooms": [
    {
      "name": "Living room",
      "x0": 0,
      "y0": 0,
      "x1": 5,
      "y1": 4
    },
    {
      "name": "Kitchen",
      "x0": 5,
      "y0": 0,
      "x1": 8,
      "y1": 2.5
    },
    {
      "name": "Shower",
      "x0": 5,
      "y0": 2.5,
      "x1": 8,
      "y1": 4
    },
    {
      "name": "Bedroom 1",
      "x0": 0,
      "y0": 4,
      "x1": 4,
      "y1": 7.5
    },
    {
      "name": "Bedroom 2",
      "x0": 4,
      "y0": 4,
      "x1": 8,
      "y1": 7.5
    }
  ],
  "openings": [
    {
      "room": "Living room",
      "side": "south",
      "position": 1.8,
      "width": 0.9,
      "type": "door"
    },
    {
      "room": "Living room",
      "side": "west",
      "position": 1.2,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Living room",
      "side": "east",
      "position": 1.0,
      "width": 0.8,
      "type": "door",
      "opens_inside": false
    },
    {
      "room": "Kitchen",
      "side": "south",
      "position": 1.0,
      "width": 1.0,
      "type": "window"
    },
    {
      "room": "Shower",
      "side": "east",
      "position": 0.4,
      "width": 0.6,
      "type": "window"
    },
    {
      "room": "Shower",
      "side": "south",
      "position": 0.3,
      "width": 0.7,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom 1",
      "side": "south",
      "position": 2.6,
      "width": 0.8,
      "type": "door"
    },
    {
      "room": "Bedroom 1",
      "side": "north",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    },
    {
      "room": "Bedroom 2",
      "side": "south",
      "position": 0.3,
      "width": 0.8,
      "type": "door",
      "hinge": "right"
    },
    {
      "room": "Bedroom 2",
      "side": "north",
      "position": 1.4,
      "width": 1.2,
      "type": "window"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "m",
  "rooms": {
    "Living room": {
      "inner_dimensions_m": [
        4.83,
        3.82
      ],
      "area_m2": 18.46
    },
    "Kitchen": {
      "inner_dimensions_m": [
        2.83,
        2.32
      ],
      "area_m2": 6.57
    },
    "Shower": {
      "inner_dimensions_m": [
        2.83,
        1.35
      ],
      "area_m2": 3.81
    },
    "Bedroom 1": {
      "inner_dimensions_m": [
        3.82,
        3.33
      ],
      "area_m2": 12.72
    },
    "Bedroom 2": {
      "inner_dimensions_m": [
        3.83,
        3.33
      ],
      "area_m2": 12.72
    }
  },
  "total_floor_area_m2": 54.28,
  "gross_floor_area_m2": 63.14,
  "overall_dimensions_m": [
    8.2,
    7.7
  ],
  "exterior_walls_length_m": 31.0,
  "partitions_length_m": 18.5,
  "openings": {
    "door": 5,
    "window": 5
  },
  "walls": {
    "height_m": 3.0,
    "gross_area_m2": 148.5,
    "openings_area_m2": 14.64,
    "net_area_m2": 133.86
  }
}
```

</details>

## building_section

Schematic sections of floors (rib and block, solid slab, timber), flat roofs and timber trusses, with numbered parts to name.

<a id="building_section-accessible-flat-roof"></a>
### Accessible flat roof

![building_section / accessible_flat_roof](building_section/accessible_flat_roof.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "kind": "flat_roof",
  "labels": "names",
  "protection": "paving",
  "roof_layers": [
    "screed_to_falls",
    "vapour_barrier",
    "insulation",
    "waterproofing",
    "protection"
  ],
  "slope_percent": 1.5,
  "roof_length": 10,
  "title": "Accessible flat roof"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "section": "flat_roof",
  "part_numbers": {
    "1": "roof slab",
    "2": "screed to falls",
    "3": "vapour barrier",
    "4": "thermal insulation",
    "5": "waterproofing membrane",
    "6": "protection (paving slabs)",
    "7": "waterproofing upstand",
    "8": "parapet",
    "9": "wall"
  },
  "layers_bottom_to_top": [
    "roof slab",
    "screed to falls",
    "vapour barrier",
    "thermal insulation",
    "waterproofing membrane",
    "protection (paving slabs)"
  ],
  "roof": "accessible",
  "slope_percent": 1.5,
  "screed_to_falls": {
    "fall_cm": 15.0,
    "thickness_low_cm": 4,
    "thickness_high_cm": 19.0,
    "mean_thickness_cm": 11.5,
    "length_along_fall_m": 10.0
  },
  "upstand": "at least 15 cm above the protection (usual rule)"
}
```

</details>

<a id="building_section-flat-roof-statement"></a>
### Flat roof statement

![building_section / flat_roof_statement](building_section/flat_roof_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "kind": "flat_roof",
  "slope_percent": 2,
  "roof_length": 7.5,
  "min_thickness": 4
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "section": "flat_roof",
  "part_numbers": {
    "1": "roof slab",
    "2": "screed to falls",
    "3": "thermal insulation",
    "4": "waterproofing membrane",
    "5": "protection (gravel)",
    "6": "waterproofing upstand",
    "7": "parapet",
    "8": "wall"
  },
  "layers_bottom_to_top": [
    "roof slab",
    "screed to falls",
    "thermal insulation",
    "waterproofing membrane",
    "protection (gravel)"
  ],
  "roof": "non-accessible",
  "slope_percent": 2.0,
  "screed_to_falls": {
    "fall_cm": 15.0,
    "thickness_low_cm": 4.0,
    "thickness_high_cm": 19.0,
    "mean_thickness_cm": 11.5,
    "length_along_fall_m": 7.5
  },
  "upstand": "at least 15 cm above the protection (usual rule)"
}
```

</details>

<a id="building_section-rib-and-block-numbers"></a>
### Rib and block numbers

![building_section / rib_and_block_numbers](building_section/rib_and_block_numbers.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "kind": "rib_and_block_floor",
  "block_height": 16,
  "topping": 4,
  "joist_spacing": 60
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "section": "rib_and_block_floor",
  "part_numbers": {
    "1": "concrete topping",
    "2": "welded mesh",
    "3": "hollow block",
    "4": "precast joist",
    "5": "ring beam",
    "6": "load-bearing wall"
  },
  "designation": "16+4",
  "total_depth_cm": 20.0,
  "joist_spacing_cm": 60.0,
  "joists_per_metre": 1.67,
  "topping_concrete_m3_per_m2": 0.04
}
```

</details>

<a id="building_section-solid-slab-names"></a>
### Solid slab names

![building_section / solid_slab_names](building_section/solid_slab_names.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "kind": "solid_slab_floor",
  "labels": "names",
  "slab_thickness": 15,
  "floor_finish": "tiles",
  "title": "Solid slab floor on a load-bearing wall"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "section": "solid_slab_floor",
  "part_numbers": {
    "1": "floor tiles",
    "2": "mortar bed",
    "3": "reinforced concrete slab",
    "4": "bottom reinforcement",
    "5": "load-bearing wall"
  },
  "slab_thickness_cm": 15.0,
  "concrete_m3_per_m2": 0.15
}
```

</details>

<a id="building_section-timber-floor-insulated"></a>
### Timber floor insulated

![building_section / timber_floor_insulated](building_section/timber_floor_insulated.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "kind": "timber_floor",
  "labels": "names",
  "batten_insulation": true,
  "batten_spacing": 45,
  "board_thickness": 2.2
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "section": "timber_floor",
  "part_numbers": {
    "1": "floorboards",
    "2": "batten",
    "3": "insulation",
    "4": "base (slab or screed)"
  },
  "total_depth_cm": 7.2,
  "batten_spacing_cm": 45.0,
  "battens_per_metre": 2.22
}
```

</details>

<a id="building_section-timber-truss-names"></a>
### Timber truss names

![building_section / timber_truss_names](building_section/timber_truss_names.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "kind": "timber_truss",
  "labels": "names",
  "span": 9,
  "rise": 3.2,
  "purlins_per_side": 3,
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "section": "timber_truss",
  "part_numbers": {
    "1": "tie beam",
    "2": "principal rafter",
    "3": "king post",
    "4": "strut",
    "5": "purlin",
    "6": "ridge purlin",
    "7": "supporting wall"
  },
  "span_m": 9.0,
  "rise_m": 3.2,
  "rafter_length_m": 5.522,
  "pitch_deg": 35.4,
  "slope_percent": 71.1,
  "purlins": 7
}
```

</details>

## charged_particle

Charged particles in electric and magnetic fields: deflection between plates and on a screen, circles in a magnetic field, mass spectrograph, velocity selector, cyclotron and Hall effect, with speeds, radii and deflections computed.

<a id="charged_particle-cyclotron-proton"></a>
### Cyclotron proton

![charged_particle / cyclotron_proton](charged_particle/cyclotron_proton.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "cyclotron",
    "particle": "proton",
    "field": 1.5,
    "voltage": 40000,
    "radius": 50,
    "turns": 3
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "cyclotron",
  "length_unit": "cm",
  "formulas": {
    "frequency": "f = |q| B / (2 pi m), whatever the radius",
    "energy_per_crossing": "|q| U",
    "final_speed": "v = |q| B R / m",
    "radius": "R_n is proportional to sqrt(n)"
  },
  "particle": "p",
  "charge_C": 1.602e-19,
  "mass_kg": 1.673e-27,
  "speed_m_per_s": 71840000.0,
  "kinetic_energy_J": 4.316e-12,
  "kinetic_energy_eV": 26940000.0,
  "relativity_note": "v is 24 % of the speed of light: the classical formulas used here are only approximate.",
  "frequency_Hz": 22870000.0,
  "final_energy_MeV": 26.94,
  "gap_crossings": 674,
  "real_turns": 336.8,
  "drawn_turns": 3.0
}
```

</details>

<a id="charged_particle-electron-full-circle"></a>
### Electron full circle

![charged_particle / electron_full_circle](charged_particle/electron_full_circle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "qualitative": true,
  "scene": {
    "type": "magnetic",
    "particle": "electron",
    "region": "plane",
    "direction": "in"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnetic",
  "length_unit": "cm",
  "region": "plane",
  "rotation": "clockwise",
  "path": "full circle",
  "formulas": {
    "force": "F = |q| v B, towards the centre",
    "radius": "R = m v / (|q| B)",
    "period": "T = 2 pi m / (|q| B)",
    "work": "the magnetic force does no work: v stays constant",
    "deviation": "sin(theta) = l / R"
  }
}
```

</details>

<a id="charged_particle-electron-screen"></a>
### Electron screen

![charged_particle / electron_screen](charged_particle/electron_screen.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "deflection",
    "particle": "electron",
    "accelerating_voltage": 1000,
    "voltage": 80,
    "gap": 2,
    "length": 6,
    "screen_distance": 15,
    "gun": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "deflection",
  "length_unit": "cm",
  "force_towards": "top plate",
  "path": "parabola between the plates, straight line after",
  "formulas": {
    "field": "E = U / d",
    "acceleration": "a = |q| U / (m d)",
    "trajectory": "y = |q| U x^2 / (2 m d v0^2)",
    "exit_deflection": "y_S = |q| U L^2 / (2 m d v0^2)",
    "exit_angle": "tan(alpha) = |q| U L / (m d v0^2)",
    "screen_deflection": "Y = |q| U L (L/2 + D) / (m d v0^2)",
    "speed": "v0 = sqrt(2 |q| U0 / m)"
  },
  "particle": "e^-",
  "charge_C": -1.602e-19,
  "mass_kg": 9.109e-31,
  "speed_m_per_s": 18760000.0,
  "kinetic_energy_J": 1.602e-16,
  "kinetic_energy_eV": 1000.0,
  "field_V_per_m": 4000.0,
  "force_N": 6.409e-16,
  "acceleration_m_per_s2": 703500000000000.0,
  "force_to_weight": 71720000000000.0,
  "hits_plate": false,
  "time_between_plates_s": 3.199e-09,
  "exit_deflection": 0.36,
  "exit_angle_deg": 6.843,
  "exit_vy_m_per_s": 2251000.0,
  "exit_speed_m_per_s": 18890000.0,
  "energy_gained_J": 2.307e-18,
  "largest_voltage_to_get_out_V": 222.2,
  "screen_deflection": 2.16,
  "deflection_per_volt": 0.027
}
```

</details>

<a id="charged_particle-electron-strip-screen"></a>
### Electron strip screen

![charged_particle / electron_strip_screen](charged_particle/electron_strip_screen.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "magnetic",
    "particle": "electron",
    "accelerating_voltage": 2000,
    "field": 0.002,
    "direction": "in",
    "region": "strip",
    "strip_width": 3,
    "screen_distance": 12
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnetic",
  "length_unit": "cm",
  "region": "strip",
  "rotation": "clockwise",
  "path": "arc of circle",
  "formulas": {
    "force": "F = |q| v B, towards the centre",
    "radius": "R = m v / (|q| B)",
    "period": "T = 2 pi m / (|q| B)",
    "work": "the magnetic force does no work: v stays constant",
    "deviation": "sin(theta) = l / R"
  },
  "particle": "e^-",
  "charge_C": -1.602e-19,
  "mass_kg": 9.109e-31,
  "speed_m_per_s": 26520000.0,
  "kinetic_energy_J": 3.204e-16,
  "kinetic_energy_eV": 2000.0,
  "field_T": 0.002,
  "force_N": 8.499e-15,
  "radius": 7.54,
  "period_s": 1.786e-08,
  "frequency_Hz": 55980000.0,
  "time_in_field_s": 1.163e-09,
  "deviation_deg": 23.44,
  "largest_speed_for_a_half_turn_m_per_s": 10550000.0,
  "screen_deflection": 4.525
}
```

</details>

<a id="charged_particle-hall-effect-copper"></a>
### Hall effect copper

![charged_particle / hall_effect_copper](charged_particle/hall_effect_copper.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "hall",
    "material": "copper",
    "current": 5,
    "field": 1.2,
    "thickness": 0.1,
    "width_of_plate": 10,
    "density": 8.5e+28
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "hall",
  "carriers": "electrons",
  "carriers_pushed_to": "top edge",
  "positive_edge": "bottom",
  "formulas": {
    "hall_voltage": "U_H = I B / (n e b), b the thickness along B",
    "force": "F = e v B",
    "hall_field": "E_H = v B"
  },
  "hall_voltage_V": 4.406e-06,
  "carrier_density_per_m3": 8.5e+28,
  "hall_coefficient_m3_per_C": -7.343e-11,
  "drift_speed_m_per_s": 0.0003671,
  "hall_field_V_per_m": 0.0004406,
  "magnetic_force_N": 7.059e-23
}
```

</details>

<a id="charged_particle-particle-hits-the-plate"></a>
### Particle hits the plate

![charged_particle / particle_hits_the_plate](charged_particle/particle_hits_the_plate.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "deflection",
    "particle": "electron",
    "speed": 10000000.0,
    "voltage": 200,
    "gap": 4,
    "length": 12,
    "positive_plate": "bottom"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "deflection",
  "length_unit": "cm",
  "force_towards": "bottom plate",
  "path": "parabola between the plates, straight line after",
  "formulas": {
    "field": "E = U / d",
    "acceleration": "a = |q| U / (m d)",
    "trajectory": "y = |q| U x^2 / (2 m d v0^2)",
    "exit_deflection": "y_S = |q| U L^2 / (2 m d v0^2)",
    "exit_angle": "tan(alpha) = |q| U L / (m d v0^2)",
    "screen_deflection": "Y = |q| U L (L/2 + D) / (m d v0^2)",
    "speed": "v0 = sqrt(2 |q| U0 / m)"
  },
  "particle": "e^-",
  "charge_C": -1.602e-19,
  "mass_kg": 9.109e-31,
  "speed_m_per_s": 10000000.0,
  "kinetic_energy_J": 4.555e-17,
  "kinetic_energy_eV": 284.3,
  "field_V_per_m": 5000.0,
  "force_N": 8.011e-16,
  "acceleration_m_per_s2": 879400000000000.0,
  "force_to_weight": 89640000000000.0,
  "hits_plate": true,
  "time_between_plates_s": 6.744e-09,
  "impact_x": 6.744,
  "smallest_speed_to_get_out_m_per_s": 17790000.0
}
```

</details>

<a id="charged_particle-potassium-isotopes"></a>
### Potassium isotopes

![charged_particle / potassium_isotopes](charged_particle/potassium_isotopes.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Separating two isotopes of potassium",
  "scene": {
    "type": "spectrograph",
    "ions": [
      {
        "charge_number": 1,
        "mass_u": 38.964,
        "label": "{}^{39}\\mathrm{K}^+"
      },
      {
        "charge_number": 1,
        "mass_u": 40.962,
        "label": "{}^{41}\\mathrm{K}^+"
      }
    ],
    "accelerating_voltage": 1000,
    "field": 0.1
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "spectrograph",
  "length_unit": "cm",
  "field_direction": "in",
  "impacts_side": "right",
  "formulas": {
    "speed": "v = sqrt(2 |q| U / m)",
    "radius": "R = (1/B) sqrt(2 m U / |q|)",
    "impact": "OI = 2 R",
    "ratio": "R1 / R2 = sqrt(m1 / m2) for the same charge"
  },
  "ions": [
    {
      "ion": "{}^{39}\\mathrm{K}^+",
      "mass_kg": 6.47e-26,
      "charge_C": 1.602e-19,
      "speed_m_per_s": 70370.0,
      "radius": 28.42,
      "impact_distance": 56.84
    },
    {
      "ion": "{}^{41}\\mathrm{K}^+",
      "mass_kg": 6.802e-26,
      "charge_C": 1.602e-19,
      "speed_m_per_s": 68640.0,
      "radius": 29.14,
      "impact_distance": 58.28
    }
  ],
  "separations": [
    {
      "between": [
        "{}^{39}\\mathrm{K}^+",
        "{}^{41}\\mathrm{K}^+"
      ],
      "distance": 1.439
    }
  ]
}
```

</details>

<a id="charged_particle-proton-half-circle"></a>
### Proton half circle

![charged_particle / proton_half_circle](charged_particle/proton_half_circle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "magnetic",
    "particle": "proton",
    "speed": 2000000.0,
    "field": 0.5,
    "direction": "out"
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnetic",
  "length_unit": "cm",
  "region": "half_plane",
  "rotation": "clockwise",
  "path": "half circle",
  "formulas": {
    "force": "F = |q| v B, towards the centre",
    "radius": "R = m v / (|q| B)",
    "period": "T = 2 pi m / (|q| B)",
    "work": "the magnetic force does no work: v stays constant",
    "deviation": "sin(theta) = l / R"
  },
  "particle": "p",
  "charge_C": 1.602e-19,
  "mass_kg": 1.673e-27,
  "speed_m_per_s": 2000000.0,
  "kinetic_energy_J": 3.345e-15,
  "kinetic_energy_eV": 20880.0,
  "field_T": 0.5,
  "force_N": 1.602e-13,
  "radius": 4.176,
  "period_s": 1.312e-07,
  "frequency_Hz": 7623000.0,
  "time_in_field_s": 6.559e-08,
  "deviation_deg": 180.0,
  "exit_distance": 8.352
}
```

</details>

<a id="charged_particle-proton-statement-french"></a>
### Proton statement french

![charged_particle / proton_statement_french](charged_particle/proton_statement_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "statement": true,
  "scene": {
    "type": "deflection",
    "particle": "proton",
    "speed": 500000,
    "voltage": 400,
    "gap": 4,
    "length": 10
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "deflection",
  "length_unit": "cm",
  "force_towards": "bottom plate",
  "path": "parabola between the plates, straight line after",
  "formulas": {
    "field": "E = U / d",
    "acceleration": "a = |q| U / (m d)",
    "trajectory": "y = |q| U x^2 / (2 m d v0^2)",
    "exit_deflection": "y_S = |q| U L^2 / (2 m d v0^2)",
    "exit_angle": "tan(alpha) = |q| U L / (m d v0^2)",
    "screen_deflection": "Y = |q| U L (L/2 + D) / (m d v0^2)",
    "speed": "v0 = sqrt(2 |q| U0 / m)"
  },
  "particle": "p",
  "charge_C": 1.602e-19,
  "mass_kg": 1.673e-27,
  "speed_m_per_s": 500000.0,
  "kinetic_energy_J": 2.091e-16,
  "kinetic_energy_eV": 1305.0,
  "field_V_per_m": 10000.0,
  "force_N": 1.602e-15,
  "acceleration_m_per_s2": 957900000000.0,
  "force_to_weight": 97640000000.0,
  "hits_plate": false,
  "time_between_plates_s": 2e-07,
  "exit_deflection": 1.916,
  "exit_angle_deg": 20.96,
  "exit_vy_m_per_s": 191600.0,
  "exit_speed_m_per_s": 535400.0,
  "energy_gained_J": 3.069e-17,
  "largest_voltage_to_get_out_V": 417.6
}
```

</details>

<a id="charged_particle-wien-filter"></a>
### Wien filter

![charged_particle / wien_filter](charged_particle/wien_filter.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "velocity_selector",
    "particle": "proton",
    "voltage": 2000,
    "gap": 4,
    "length": 20,
    "field": 0.1,
    "speeds": [
      470000,
      500000,
      530000
    ]
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "velocity_selector",
  "length_unit": "cm",
  "field_direction": "in",
  "forces_opposed": true,
  "formulas": {
    "electric_force": "F_E = |q| E",
    "magnetic_force": "F_B = |q| v B",
    "selected_speed": "v = E / B"
  },
  "particle": "p",
  "charge_C": 1.602e-19,
  "mass_kg": 1.673e-27,
  "electric_field_V_per_m": 50000.0,
  "field_T": 0.1,
  "selected_speed_m_per_s": 500000.0,
  "particles": [
    {
      "speed_m_per_s": 470000.0,
      "electric_force_N": 8.011e-15,
      "magnetic_force_N": 7.53e-15,
      "bends_towards": "bottom",
      "exit_deflection": 0.5607
    },
    {
      "speed_m_per_s": 500000.0,
      "electric_force_N": 8.011e-15,
      "magnetic_force_N": 8.011e-15,
      "bends_towards": "straight",
      "exit_deflection": 0.0
    },
    {
      "speed_m_per_s": 530000.0,
      "electric_force_N": 8.011e-15,
      "magnetic_force_N": 8.492e-15,
      "bends_towards": "top",
      "exit_deflection": 0.5455
    }
  ]
}
```

</details>

<a id="charged_particle-wien-filter-principle"></a>
### Wien filter principle

![charged_particle / wien_filter_principle](charged_particle/wien_filter_principle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "qualitative": true,
  "scene": {
    "type": "velocity_selector",
    "particle": "electron",
    "positive_plate": "bottom"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "velocity_selector",
  "length_unit": "cm",
  "field_direction": "out",
  "forces_opposed": true,
  "formulas": {
    "electric_force": "F_E = |q| E",
    "magnetic_force": "F_B = |q| v B",
    "selected_speed": "v = E / B"
  }
}
```

</details>

## chart

Statistical charts (bars, stems, histograms, lines, scatter with regression, box plots, pies) and periodic signals.

<a id="chart-boxplots"></a>
### Boxplots

![chart / boxplots](chart/boxplots.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Grades of two classes",
    "x_label": "Grade (out of 20)"
  },
  "chart": {
    "type": "boxplot",
    "outliers": true,
    "show_mean": true,
    "series": [
      {
        "name": "Class A",
        "values": [
          3,
          8,
          9,
          10,
          10,
          11,
          12,
          12,
          13,
          13,
          14,
          15,
          16
        ]
      },
      {
        "name": "Class B",
        "values": [
          6,
          7,
          8,
          9,
          11,
          12,
          12,
          14,
          15,
          17,
          18,
          19
        ]
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "boxplot",
  "quartile_method": "tukey",
  "series": [
    {
      "name": "Class A",
      "minimum": 3.0,
      "q1": 9.5,
      "median": 12.0,
      "q3": 13.5,
      "maximum": 16.0,
      "interquartile_range": 4.0,
      "range": 13.0,
      "mean": 11.230769,
      "count": 13,
      "whiskers": [
        8.0,
        16.0
      ],
      "outliers": [
        3.0
      ]
    },
    {
      "name": "Class B",
      "minimum": 6.0,
      "q1": 8.5,
      "median": 12.0,
      "q3": 16.0,
      "maximum": 19.0,
      "interquartile_range": 7.5,
      "range": 13.0,
      "mean": 12.333333,
      "count": 12,
      "whiskers": [
        6.0,
        19.0
      ],
      "outliers": []
    }
  ]
}
```

</details>

<a id="chart-damped-oscillation"></a>
### Damped oscillation

![chart / damped_oscillation](chart/damped_oscillation.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Damped oscillations of an RLC circuit",
    "y_label": "$u_C$ (V)",
    "legend": false
  },
  "chart": {
    "type": "periodic",
    "periods": 6,
    "signals": [
      {
        "amplitude": 5,
        "period": 0.002,
        "waveform": "cosine",
        "damping": 0.004,
        "envelope": true
      }
    ],
    "period_mark": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "periodic",
  "time_unit": "ms",
  "signals": [
    {
      "name": null,
      "waveform": "cosine",
      "amplitude": 5.0,
      "peak_to_peak": 10.0,
      "period": 0.002,
      "frequency": 500.0,
      "angular_frequency": 3141.592654,
      "phase_rad": 0.0,
      "phase_deg": 0.0,
      "offset": 0.0,
      "damping_time_constant": 0.004
    }
  ]
}
```

</details>

<a id="chart-donut-energy"></a>
### Donut energy

![chart / donut_energy](chart/donut_energy.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Energy mix",
    "palette": [
      "blue!60",
      "orange!80",
      "green!50!black",
      "gray!60"
    ]
  },
  "chart": {
    "type": "pie",
    "donut": true,
    "angles": true,
    "slices": [
      {
        "label": "Hydro",
        "value": 55
      },
      {
        "label": "Solar",
        "value": 20
      },
      {
        "label": "Wind",
        "value": 10
      },
      {
        "label": "Gas",
        "value": 15
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "pie",
  "total": 100.0,
  "slices": [
    {
      "label": "Hydro",
      "value": 55.0,
      "percentage": 55.0,
      "angle": 198.0
    },
    {
      "label": "Solar",
      "value": 20.0,
      "percentage": 20.0,
      "angle": 72.0
    },
    {
      "label": "Wind",
      "value": 10.0,
      "percentage": 10.0,
      "angle": 36.0
    },
    {
      "label": "Gas",
      "value": 15.0,
      "percentage": 15.0,
      "angle": 54.0
    }
  ]
}
```

</details>

<a id="chart-grouped-bars"></a>
### Grouped bars

![chart / grouped_bars](chart/grouped_bars.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Average grade by subject",
    "y_label": "Grade (out of 20)",
    "y_range": [
      0,
      20
    ],
    "y_step": 4,
    "legend_position": "below"
  },
  "chart": {
    "type": "bar",
    "categories": [
      "Maths",
      "Physics",
      "Biology",
      "History",
      "English"
    ],
    "series": [
      {
        "name": "Class A",
        "values": [
          12.5,
          11,
          14.2,
          13,
          15.1
        ]
      },
      {
        "name": "Class B",
        "values": [
          14,
          12.8,
          11.5,
          12.2,
          13.4
        ]
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "bar",
  "series": [
    {
      "name": "Class A",
      "count": 5.0,
      "total": 65.8,
      "mean": 13.16,
      "standard_deviation": 1.412232,
      "minimum": 11.0,
      "maximum": 15.1,
      "largest_category": "English"
    },
    {
      "name": "Class B",
      "count": 5.0,
      "total": 63.9,
      "mean": 12.78,
      "standard_deviation": 0.877268,
      "minimum": 11.5,
      "maximum": 14.0,
      "largest_category": "Maths"
    }
  ],
  "category_totals": {
    "Maths": 26.5,
    "Physics": 23.8,
    "Biology": 25.7,
    "History": 25.2,
    "English": 28.5
  }
}
```

</details>

<a id="chart-histogram-unequal-classes"></a>
### Histogram unequal classes

![chart / histogram_unequal_classes](chart/histogram_unequal_classes.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Ages of the members of a sports club",
    "x_label": "Age (years)"
  },
  "chart": {
    "type": "histogram",
    "classes": [
      {
        "lower": 10,
        "upper": 15,
        "count": 20
      },
      {
        "lower": 15,
        "upper": 20,
        "count": 35
      },
      {
        "lower": 20,
        "upper": 30,
        "count": 40
      },
      {
        "lower": 30,
        "upper": 50,
        "count": 30
      },
      {
        "lower": 50,
        "upper": 70,
        "count": 12
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "histogram",
  "heights": "density",
  "classes": [
    {
      "class": [
        10.0,
        15.0
      ],
      "count": 20.0,
      "width": 5.0,
      "height": 4.0,
      "relative_frequency": 0.145985
    },
    {
      "class": [
        15.0,
        20.0
      ],
      "count": 35.0,
      "width": 5.0,
      "height": 7.0,
      "relative_frequency": 0.255474
    },
    {
      "class": [
        20.0,
        30.0
      ],
      "count": 40.0,
      "width": 10.0,
      "height": 4.0,
      "relative_frequency": 0.291971
    },
    {
      "class": [
        30.0,
        50.0
      ],
      "count": 30.0,
      "width": 20.0,
      "height": 1.5,
      "relative_frequency": 0.218978
    },
    {
      "class": [
        50.0,
        70.0
      ],
      "count": 12.0,
      "width": 20.0,
      "height": 0.6,
      "relative_frequency": 0.087591
    }
  ],
  "total": 137.0,
  "mean": 27.609489,
  "standard_deviation": 13.672621,
  "modal_class": [
    15.0,
    20.0
  ]
}
```

</details>

<a id="chart-histogram-with-polygon"></a>
### Histogram with polygon

![chart / histogram_with_polygon](chart/histogram_with_polygon.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Heights of 100 students",
    "x_label": "Height (cm)",
    "y_step": 5
  },
  "chart": {
    "type": "histogram",
    "color": "orange!40",
    "polygon": true,
    "classes": [
      {
        "lower": 150,
        "upper": 155,
        "count": 6
      },
      {
        "lower": 155,
        "upper": 160,
        "count": 14
      },
      {
        "lower": 160,
        "upper": 165,
        "count": 24
      },
      {
        "lower": 165,
        "upper": 170,
        "count": 28
      },
      {
        "lower": 170,
        "upper": 175,
        "count": 18
      },
      {
        "lower": 175,
        "upper": 180,
        "count": 10
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "histogram",
  "heights": "count",
  "classes": [
    {
      "class": [
        150.0,
        155.0
      ],
      "count": 6.0,
      "width": 5.0,
      "height": 6.0,
      "relative_frequency": 0.06
    },
    {
      "class": [
        155.0,
        160.0
      ],
      "count": 14.0,
      "width": 5.0,
      "height": 14.0,
      "relative_frequency": 0.14
    },
    {
      "class": [
        160.0,
        165.0
      ],
      "count": 24.0,
      "width": 5.0,
      "height": 24.0,
      "relative_frequency": 0.24
    },
    {
      "class": [
        165.0,
        170.0
      ],
      "count": 28.0,
      "width": 5.0,
      "height": 28.0,
      "relative_frequency": 0.28
    },
    {
      "class": [
        170.0,
        175.0
      ],
      "count": 18.0,
      "width": 5.0,
      "height": 18.0,
      "relative_frequency": 0.18
    },
    {
      "class": [
        175.0,
        180.0
      ],
      "count": 10.0,
      "width": 5.0,
      "height": 10.0,
      "relative_frequency": 0.1
    }
  ],
  "total": 100.0,
  "mean": 165.9,
  "standard_deviation": 6.74092,
  "modal_class": [
    165.0,
    170.0
  ]
}
```

</details>

<a id="chart-horizontal-bars"></a>
### Horizontal bars

![chart / horizontal_bars](chart/horizontal_bars.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Most spoken languages (millions of speakers)",
    "grid": true,
    "decimals": 0
  },
  "chart": {
    "type": "bar",
    "horizontal": true,
    "categories": [
      "English",
      "Mandarin Chinese",
      "Hindi",
      "Spanish",
      "French",
      "Arabic"
    ],
    "series": [
      {
        "values": [
          1515,
          1140,
          609,
          560,
          312,
          335
        ],
        "color": "teal!70"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "bar",
  "series": [
    {
      "name": null,
      "count": 6.0,
      "total": 4471.0,
      "mean": 745.166667,
      "standard_deviation": 439.172486,
      "minimum": 312.0,
      "maximum": 1515.0,
      "largest_category": "English"
    }
  ]
}
```

</details>

<a id="chart-pie-budget"></a>
### Pie budget

![chart / pie_budget](chart/pie_budget.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Monthly budget of a household"
  },
  "chart": {
    "type": "pie",
    "slices": [
      {
        "label": "Housing",
        "value": 450
      },
      {
        "label": "Food",
        "value": 300
      },
      {
        "label": "Transport",
        "value": 150
      },
      {
        "label": "Education",
        "value": 120
      },
      {
        "label": "Leisure",
        "value": 60
      },
      {
        "label": "Savings",
        "value": 20
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "pie",
  "total": 1100.0,
  "slices": [
    {
      "label": "Housing",
      "value": 450.0,
      "percentage": 40.909091,
      "angle": 147.272727
    },
    {
      "label": "Food",
      "value": 300.0,
      "percentage": 27.272727,
      "angle": 98.181818
    },
    {
      "label": "Transport",
      "value": 150.0,
      "percentage": 13.636364,
      "angle": 49.090909
    },
    {
      "label": "Education",
      "value": 120.0,
      "percentage": 10.909091,
      "angle": 39.272727
    },
    {
      "label": "Leisure",
      "value": 60.0,
      "percentage": 5.454545,
      "angle": 19.636364
    },
    {
      "label": "Savings",
      "value": 20.0,
      "percentage": 1.818182,
      "angle": 6.545455
    }
  ]
}
```

</details>

<a id="chart-rlc-phase-shift"></a>
### Rlc phase shift

![chart / rlc_phase_shift](chart/rlc_phase_shift.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Voltage and current in an RLC circuit",
    "y_label": "$u$ (V), $i$ (A)",
    "legend_position": "outer north east"
  },
  "chart": {
    "type": "periodic",
    "signals": [
      {
        "name": "$u(t)$",
        "amplitude": 10,
        "frequency": 50
      },
      {
        "name": "$i(t)$",
        "amplitude": 6,
        "frequency": 50,
        "phase": -0.7854
      }
    ],
    "amplitude_lines": true,
    "phase_shift": {
      "between": [
        "$u(t)$",
        "$i(t)$"
      ]
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "periodic",
  "time_unit": "ms",
  "signals": [
    {
      "name": "$u(t)$",
      "waveform": "sine",
      "amplitude": 10.0,
      "peak_to_peak": 20.0,
      "period": 0.02,
      "frequency": 50.0,
      "angular_frequency": 314.159265,
      "phase_rad": 0.0,
      "phase_deg": 0.0,
      "offset": 0.0,
      "rms": 7.071068
    },
    {
      "name": "$i(t)$",
      "waveform": "sine",
      "amplitude": 6.0,
      "peak_to_peak": 12.0,
      "period": 0.02,
      "frequency": 50.0,
      "angular_frequency": 314.159265,
      "phase_rad": -0.7854,
      "phase_deg": -45.000105,
      "offset": 0.0,
      "rms": 4.242641
    }
  ],
  "phase_shift": {
    "between": [
      "$u(t)$",
      "$i(t)$"
    ],
    "phase_difference_rad": 0.7854,
    "phase_difference_deg": 45.000105,
    "time_shift": 0.0025,
    "lagging": "$i(t)$"
  }
}
```

</details>

<a id="chart-scatter-regression"></a>
### Scatter regression

![chart / scatter_regression](chart/scatter_regression.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Study time and exam grade",
    "x_label": "Hours of study per week",
    "y_label": "Grade (out of 20)",
    "legend_position": "south east"
  },
  "chart": {
    "type": "scatter",
    "series": [
      {
        "name": "Students",
        "points": [
          [
            2,
            7.5
          ],
          [
            3,
            9
          ],
          [
            4,
            8.5
          ],
          [
            5,
            11
          ],
          [
            6,
            10.5
          ],
          [
            7,
            13
          ],
          [
            8,
            12
          ],
          [
            9,
            14.5
          ],
          [
            10,
            15
          ],
          [
            12,
            16.5
          ]
        ]
      }
    ],
    "regression": {
      "show": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "scatter",
  "count": 10,
  "mean_x": 6.6,
  "mean_y": 11.75,
  "regression": {
    "slope": 0.909091,
    "intercept": 5.75,
    "equation": "y = 0.91x + 5.75",
    "correlation": 0.973214,
    "r_squared": 0.947146,
    "mean_point": [
      6.6,
      11.75
    ]
  }
}
```

</details>

<a id="chart-square-and-triangle"></a>
### Square and triangle

![chart / square_and_triangle](chart/square_and_triangle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Signals from a function generator",
    "y_label": "$u$ (V)",
    "legend_position": "outer north east"
  },
  "chart": {
    "type": "periodic",
    "periods": 3,
    "signals": [
      {
        "name": "square",
        "waveform": "square",
        "amplitude": 4,
        "frequency": 1000
      },
      {
        "name": "triangle",
        "waveform": "triangle",
        "amplitude": 2.5,
        "frequency": 1000,
        "offset": 0
      }
    ],
    "period_mark": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "periodic",
  "time_unit": "ms",
  "signals": [
    {
      "name": "square",
      "waveform": "square",
      "amplitude": 4.0,
      "peak_to_peak": 8.0,
      "period": 0.001,
      "frequency": 1000.0,
      "angular_frequency": 6283.185307,
      "phase_rad": 0.0,
      "phase_deg": 0.0,
      "offset": 0.0,
      "rms": 4.0
    },
    {
      "name": "triangle",
      "waveform": "triangle",
      "amplitude": 2.5,
      "peak_to_peak": 5.0,
      "period": 0.001,
      "frequency": 1000.0,
      "angular_frequency": 6283.185307,
      "phase_rad": 0.0,
      "phase_deg": 0.0,
      "offset": 0.0,
      "rms": 1.443376
    }
  ]
}
```

</details>

<a id="chart-stacked-bars"></a>
### Stacked bars

![chart / stacked_bars](chart/stacked_bars.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Electricity production (TWh)",
    "y_label": "TWh",
    "legend_position": "outer north east",
    "decimals": 0
  },
  "chart": {
    "type": "bar",
    "stacked": true,
    "bar_width": 0.6,
    "categories": [
      "2010",
      "2015",
      "2020",
      "2025"
    ],
    "series": [
      {
        "name": "Hydro",
        "values": [
          52,
          58,
          63,
          71
        ],
        "color": "blue!60"
      },
      {
        "name": "Solar",
        "values": [
          2,
          9,
          21,
          38
        ],
        "color": "orange!80"
      },
      {
        "name": "Gas",
        "values": [
          40,
          37,
          30,
          22
        ],
        "color": "gray!60"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "bar",
  "series": [
    {
      "name": "Hydro",
      "count": 4.0,
      "total": 244.0,
      "mean": 61.0,
      "standard_deviation": 6.964194,
      "minimum": 52.0,
      "maximum": 71.0,
      "largest_category": "2025"
    },
    {
      "name": "Solar",
      "count": 4.0,
      "total": 70.0,
      "mean": 17.5,
      "standard_deviation": 13.647344,
      "minimum": 2.0,
      "maximum": 38.0,
      "largest_category": "2025"
    },
    {
      "name": "Gas",
      "count": 4.0,
      "total": 129.0,
      "mean": 32.25,
      "standard_deviation": 6.941722,
      "minimum": 22.0,
      "maximum": 40.0,
      "largest_category": "2010"
    }
  ],
  "category_totals": {
    "2010": 94.0,
    "2015": 104.0,
    "2020": 114.0,
    "2025": 131.0
  }
}
```

</details>

<a id="chart-stem-children"></a>
### Stem children

![chart / stem_children](chart/stem_children.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Number of children per family",
    "x_label": "Number of children",
    "y_label": "Number of families"
  },
  "chart": {
    "type": "stem",
    "x": [
      0,
      1,
      2,
      3,
      4,
      5
    ],
    "series": [
      {
        "values": [
          12,
          25,
          31,
          18,
          9,
          5
        ]
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "stem",
  "series": [
    {
      "name": null,
      "total": 100.0,
      "mean": 2.02,
      "variance": 1.7196,
      "standard_deviation": 1.311335,
      "median": 2.0,
      "mode": 2.0
    }
  ]
}
```

</details>

<a id="chart-temperature-lines"></a>
### Temperature lines

![chart / temperature_lines](chart/temperature_lines.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "Average monthly temperature",
    "x_label": "Month",
    "y_label": "Temperature ($^\\circ$C)",
    "x_step": 1,
    "legend_position": "south east"
  },
  "chart": {
    "type": "line",
    "series": [
      {
        "name": "Douala",
        "points": [
          [
            1,
            27.2
          ],
          [
            2,
            27.6
          ],
          [
            3,
            27.3
          ],
          [
            4,
            27.0
          ],
          [
            5,
            26.6
          ],
          [
            6,
            25.6
          ],
          [
            7,
            24.6
          ],
          [
            8,
            24.5
          ],
          [
            9,
            25.2
          ],
          [
            10,
            25.8
          ],
          [
            11,
            26.6
          ],
          [
            12,
            27.0
          ]
        ]
      },
      {
        "name": "Paris",
        "points": [
          [
            1,
            5.0
          ],
          [
            2,
            5.8
          ],
          [
            3,
            8.9
          ],
          [
            4,
            11.8
          ],
          [
            5,
            15.4
          ],
          [
            6,
            18.6
          ],
          [
            7,
            20.8
          ],
          [
            8,
            20.6
          ],
          [
            9,
            17.3
          ],
          [
            10,
            13.2
          ],
          [
            11,
            8.4
          ],
          [
            12,
            5.6
          ]
        ],
        "mark": "square*",
        "line": "dashed"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "type": "line",
  "series": [
    {
      "name": "Douala",
      "count": 12,
      "mean": 26.25,
      "maximum": [
        2.0,
        27.6
      ],
      "minimum": [
        8.0,
        24.5
      ]
    },
    {
      "name": "Paris",
      "count": 12,
      "mean": 12.616667,
      "maximum": [
        7.0,
        20.8
      ],
      "minimum": [
        1.0,
        5.0
      ]
    }
  ]
}
```

</details>

## chemistry

Chemistry: molecules drawn from SMILES (skeletal, condensed or developed formulas, laid out by RockCompass), chemical equations checked and balanced, and reaction schemes with conditions, with formulas, molar masses and functional groups computed.

<a id="chemistry-aromatic-circles"></a>
### Aromatic circles

![chemistry / aromatic_circles](chemistry/aromatic_circles.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "aromatic": "circle",
    "columns": 4
  },
  "scene": {
    "type": "molecules",
    "molecules": [
      {
        "smiles": "c1ccccc1",
        "label": "benzene"
      },
      {
        "smiles": "Cc1ccccc1",
        "label": "toluene"
      },
      {
        "smiles": "c1ccc2ccccc2c1",
        "label": "naphthalene"
      },
      {
        "smiles": "c1ccncc1",
        "label": "pyridine"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "molecules",
  "molecules": [
    {
      "label": "benzene",
      "smiles": "c1ccccc1",
      "formula": "C6H6",
      "molar_mass": 78.114,
      "atoms": {
        "C": 6,
        "H": 6
      },
      "rings": 1,
      "aromatic_rings": 1,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 4,
      "charge": 0,
      "functional_groups": [
        "aromatic ring"
      ]
    },
    {
      "label": "toluene",
      "smiles": "Cc1ccccc1",
      "formula": "C7H8",
      "molar_mass": 92.141,
      "atoms": {
        "C": 7,
        "H": 8
      },
      "rings": 1,
      "aromatic_rings": 1,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 4,
      "charge": 0,
      "functional_groups": [
        "aromatic ring"
      ]
    },
    {
      "label": "naphthalene",
      "smiles": "c1ccc2ccccc2c1",
      "formula": "C10H8",
      "molar_mass": 128.174,
      "atoms": {
        "C": 10,
        "H": 8
      },
      "rings": 2,
      "aromatic_rings": 2,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 7,
      "charge": 0,
      "functional_groups": [
        "aromatic ring"
      ]
    },
    {
      "label": "pyridine",
      "smiles": "c1ccncc1",
      "formula": "C5H5N",
      "molar_mass": 79.102,
      "atoms": {
        "C": 5,
        "H": 5,
        "N": 1
      },
      "rings": 1,
      "aromatic_rings": 1,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 4,
      "charge": 0,
      "functional_groups": [
        "aromatic ring"
      ]
    }
  ]
}
```

</details>

<a id="chemistry-chemfig-passthrough"></a>
### Chemfig passthrough

![chemistry / chemfig_passthrough](chemistry/chemfig_passthrough.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "molecules",
    "molecules": [
      {
        "chemfig": "*6(-=-(-OH)=-=)",
        "label": "phenol (chemfig code)"
      },
      {
        "smiles": "Oc1ccccc1",
        "label": "phenol (SMILES)"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "molecules",
  "molecules": [
    {
      "label": "phenol (chemfig code)",
      "source": "chemfig"
    },
    {
      "label": "phenol (SMILES)",
      "smiles": "Oc1ccccc1",
      "formula": "C6H6O",
      "molar_mass": 94.113,
      "atoms": {
        "C": 6,
        "H": 6,
        "O": 1
      },
      "rings": 1,
      "aromatic_rings": 1,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 4,
      "charge": 0,
      "functional_groups": [
        "phenol",
        "aromatic ring"
      ]
    }
  ]
}
```

</details>

<a id="chemistry-combustion-balanced"></a>
### Combustion balanced

![chemistry / combustion_balanced](chemistry/combustion_balanced.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "equation",
    "equation": "C3H8(g) + O2(g) -> CO2(g) + H2O(l)",
    "balance": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "equation",
  "species": [
    {
      "species": "C3H8",
      "charge": 0,
      "formula": "C3H8",
      "molar_mass": 44.097,
      "state": "g",
      "coefficient": 1
    },
    {
      "species": "O2",
      "charge": 0,
      "formula": "O2",
      "molar_mass": 31.998,
      "state": "g",
      "coefficient": 5
    },
    {
      "species": "CO2",
      "charge": 0,
      "formula": "CO2",
      "molar_mass": 44.009,
      "state": "g",
      "coefficient": 3
    },
    {
      "species": "H2O",
      "charge": 0,
      "formula": "H2O",
      "molar_mass": 18.015,
      "state": "l",
      "coefficient": 4
    }
  ],
  "atoms": {
    "C": {
      "left": 3,
      "right": 3
    },
    "H": {
      "left": 8,
      "right": 8
    },
    "O": {
      "left": 10,
      "right": 10
    }
  },
  "charge": {
    "left": 0,
    "right": 0
  },
  "balanced": true,
  "unbalanced_elements": [],
  "coefficients": [
    1,
    5,
    3,
    4
  ],
  "mass": {
    "reactants": 204.087,
    "products": 204.087
  }
}
```

</details>

<a id="chemistry-condensed-formulas"></a>
### Condensed formulas

![chemistry / condensed_formulas](chemistry/condensed_formulas.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "display": "condensed",
    "columns": 2
  },
  "scene": {
    "type": "molecules",
    "molecules": [
      {
        "smiles": "CCCO",
        "label": "propan-1-ol"
      },
      {
        "smiles": "CC(C)CO",
        "label": "2-methylpropan-1-ol"
      },
      {
        "smiles": "CC(C)(C)O",
        "label": "2-methylpropan-2-ol"
      },
      {
        "smiles": "CCC(=O)OC",
        "label": "methyl propanoate"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "molecules",
  "molecules": [
    {
      "label": "propan-1-ol",
      "smiles": "CCCO",
      "formula": "C3H8O",
      "molar_mass": 60.096,
      "atoms": {
        "C": 3,
        "H": 8,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "alcohol"
      ]
    },
    {
      "label": "2-methylpropan-1-ol",
      "smiles": "CC(C)CO",
      "formula": "C4H10O",
      "molar_mass": 74.123,
      "atoms": {
        "C": 4,
        "H": 10,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "alcohol"
      ]
    },
    {
      "label": "2-methylpropan-2-ol",
      "smiles": "CC(C)(C)O",
      "formula": "C4H10O",
      "molar_mass": 74.123,
      "atoms": {
        "C": 4,
        "H": 10,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "alcohol"
      ]
    },
    {
      "label": "methyl propanoate",
      "smiles": "CCC(=O)OC",
      "formula": "C4H8O2",
      "molar_mass": 88.106,
      "atoms": {
        "C": 4,
        "H": 8,
        "O": 2
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "ester"
      ]
    }
  ]
}
```

</details>

<a id="chemistry-developed-formulas"></a>
### Developed formulas

![chemistry / developed_formulas](chemistry/developed_formulas.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "display": "developed",
    "columns": 3
  },
  "scene": {
    "type": "molecules",
    "molecules": [
      {
        "smiles": "CC",
        "label": "ethane"
      },
      {
        "smiles": "C=C",
        "label": "ethene"
      },
      {
        "smiles": "C#C",
        "label": "ethyne"
      },
      {
        "smiles": "CO",
        "label": "methanol"
      },
      {
        "smiles": "C=O",
        "label": "methanal"
      },
      {
        "smiles": "CN",
        "label": "methylamine"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "molecules",
  "molecules": [
    {
      "label": "ethane",
      "smiles": "CC",
      "formula": "C2H6",
      "molar_mass": 30.07,
      "atoms": {
        "C": 2,
        "H": 6
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": []
    },
    {
      "label": "ethene",
      "smiles": "C=C",
      "formula": "C2H4",
      "molar_mass": 28.054,
      "atoms": {
        "C": 2,
        "H": 4
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "alkene"
      ]
    },
    {
      "label": "ethyne",
      "smiles": "C#C",
      "formula": "C2H2",
      "molar_mass": 26.038,
      "atoms": {
        "C": 2,
        "H": 2
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 1,
      "unsaturation": 2,
      "charge": 0,
      "functional_groups": [
        "alkyne"
      ]
    },
    {
      "label": "methanol",
      "smiles": "CO",
      "formula": "CH4O",
      "molar_mass": 32.042,
      "atoms": {
        "C": 1,
        "H": 4,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "alcohol"
      ]
    },
    {
      "label": "methanal",
      "smiles": "C=O",
      "formula": "CH2O",
      "molar_mass": 30.026,
      "atoms": {
        "C": 1,
        "H": 2,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "aldehyde"
      ]
    },
    {
      "label": "methylamine",
      "smiles": "CN",
      "formula": "CH5N",
      "molar_mass": 31.058,
      "atoms": {
        "C": 1,
        "H": 5,
        "N": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "primary amine"
      ]
    }
  ]
}
```

</details>

<a id="chemistry-drugs"></a>
### Drugs

![chemistry / drugs](chemistry/drugs.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "columns": 3
  },
  "scene": {
    "type": "molecules",
    "molecules": [
      {
        "smiles": "CC(=O)Oc1ccccc1C(=O)O",
        "label": "aspirin"
      },
      {
        "smiles": "CC(=O)Nc1ccc(O)cc1",
        "label": "paracetamol"
      },
      {
        "smiles": "CN1C=NC2=C1C(=O)N(C(=O)N2C)C",
        "label": "caffeine"
      },
      {
        "smiles": "CC(C)Cc1ccc(cc1)C(C)C(=O)O",
        "label": "ibuprofen"
      },
      {
        "smiles": "CC12CCC3C(CCC4=CC(=O)CCC34C)C1CCC2O",
        "label": "testosterone"
      },
      {
        "smiles": "OC1C(O)C(O)C(CO)OC1O",
        "label": "glucose (ring form)"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "molecules",
  "molecules": [
    {
      "label": "aspirin",
      "smiles": "CC(=O)Oc1ccccc1C(=O)O",
      "formula": "C9H8O4",
      "molar_mass": 180.159,
      "atoms": {
        "C": 9,
        "H": 8,
        "O": 4
      },
      "rings": 1,
      "aromatic_rings": 1,
      "double_bonds": 2,
      "triple_bonds": 0,
      "unsaturation": 6,
      "charge": 0,
      "functional_groups": [
        "carboxylic acid",
        "ester",
        "aromatic ring"
      ]
    },
    {
      "label": "paracetamol",
      "smiles": "CC(=O)Nc1ccc(O)cc1",
      "formula": "C8H9NO2",
      "molar_mass": 151.165,
      "atoms": {
        "C": 8,
        "H": 9,
        "N": 1,
        "O": 2
      },
      "rings": 1,
      "aromatic_rings": 1,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 5,
      "charge": 0,
      "functional_groups": [
        "amide",
        "phenol",
        "aromatic ring"
      ]
    },
    {
      "label": "caffeine",
      "smiles": "CN1C=NC2=C1C(=O)N(C(=O)N2C)C",
      "formula": "C8H10N4O2",
      "molar_mass": 194.194,
      "atoms": {
        "C": 8,
        "H": 10,
        "N": 4,
        "O": 2
      },
      "rings": 2,
      "aromatic_rings": 0,
      "double_bonds": 4,
      "triple_bonds": 0,
      "unsaturation": 6,
      "charge": 0,
      "functional_groups": [
        "amide",
        "tertiary amine",
        "imine",
        "alkene"
      ]
    },
    {
      "label": "ibuprofen",
      "smiles": "CC(C)Cc1ccc(cc1)C(C)C(=O)O",
      "formula": "C13H18O2",
      "molar_mass": 206.285,
      "atoms": {
        "C": 13,
        "H": 18,
        "O": 2
      },
      "rings": 1,
      "aromatic_rings": 1,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 5,
      "charge": 0,
      "functional_groups": [
        "carboxylic acid",
        "aromatic ring"
      ]
    },
    {
      "label": "testosterone",
      "smiles": "CC12CCC3C(CCC4=CC(=O)CCC34C)C1CCC2O",
      "formula": "C19H28O2",
      "molar_mass": 288.431,
      "atoms": {
        "C": 19,
        "H": 28,
        "O": 2
      },
      "rings": 4,
      "aromatic_rings": 0,
      "double_bonds": 2,
      "triple_bonds": 0,
      "unsaturation": 6,
      "charge": 0,
      "functional_groups": [
        "ketone",
        "alcohol",
        "alkene"
      ]
    },
    {
      "label": "glucose (ring form)",
      "smiles": "OC1C(O)C(O)C(CO)OC1O",
      "formula": "C6H12O6",
      "molar_mass": 180.156,
      "atoms": {
        "C": 6,
        "H": 12,
        "O": 6
      },
      "rings": 1,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "alcohol",
        "ether"
      ]
    }
  ]
}
```

</details>

<a id="chemistry-equilibrium"></a>
### Equilibrium

![chemistry / equilibrium](chemistry/equilibrium.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "equation",
    "equation": "N2(g) + 3 H2(g) <=>[Fe][450 °C, 200 bar] 2 NH3(g)"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "equation",
  "species": [
    {
      "species": "N2",
      "charge": 0,
      "formula": "N2",
      "molar_mass": 28.014,
      "state": "g",
      "coefficient": 1
    },
    {
      "species": "H2",
      "charge": 0,
      "formula": "H2",
      "molar_mass": 2.016,
      "state": "g",
      "coefficient": 3
    },
    {
      "species": "NH3",
      "charge": 0,
      "formula": "H3N",
      "molar_mass": 17.031,
      "state": "g",
      "coefficient": 2
    }
  ],
  "atoms": {
    "H": {
      "left": 6,
      "right": 6
    },
    "N": {
      "left": 2,
      "right": 2
    }
  },
  "charge": {
    "left": 0,
    "right": 0
  },
  "balanced": true,
  "unbalanced_elements": [],
  "mass": {
    "reactants": 34.062,
    "products": 34.062
  }
}
```

</details>

<a id="chemistry-esterification"></a>
### Esterification

![chemistry / esterification](chemistry/esterification.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "reaction",
    "stages": [
      [
        {
          "smiles": "CC(=O)O",
          "label": "ethanoic acid"
        },
        {
          "smiles": "CCO",
          "label": "ethanol"
        }
      ],
      [
        {
          "smiles": "CC(=O)OCC",
          "label": "ethyl ethanoate"
        },
        {
          "formula": "H2O",
          "label": "water"
        }
      ]
    ],
    "arrows": [
      {
        "kind": "<=>",
        "above": "H2SO4",
        "below": "heat"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "reaction",
  "stages": [
    [
      {
        "label": "ethanoic acid",
        "smiles": "CC(=O)O",
        "formula": "C2H4O2",
        "molar_mass": 60.052,
        "atoms": {
          "C": 2,
          "H": 4,
          "O": 2
        },
        "rings": 0,
        "aromatic_rings": 0,
        "double_bonds": 1,
        "triple_bonds": 0,
        "unsaturation": 1,
        "charge": 0,
        "functional_groups": [
          "carboxylic acid"
        ]
      },
      {
        "label": "ethanol",
        "smiles": "CCO",
        "formula": "C2H6O",
        "molar_mass": 46.069,
        "atoms": {
          "C": 2,
          "H": 6,
          "O": 1
        },
        "rings": 0,
        "aromatic_rings": 0,
        "double_bonds": 0,
        "triple_bonds": 0,
        "unsaturation": 0,
        "charge": 0,
        "functional_groups": [
          "alcohol"
        ]
      }
    ],
    [
      {
        "label": "ethyl ethanoate",
        "smiles": "CC(=O)OCC",
        "formula": "C4H8O2",
        "molar_mass": 88.106,
        "atoms": {
          "C": 4,
          "H": 8,
          "O": 2
        },
        "rings": 0,
        "aromatic_rings": 0,
        "double_bonds": 1,
        "triple_bonds": 0,
        "unsaturation": 1,
        "charge": 0,
        "functional_groups": [
          "ester"
        ]
      },
      {
        "label": "water",
        "formula": "H2O",
        "molar_mass": 18.015,
        "charge": 0
      }
    ]
  ],
  "arrows": [
    "<=>"
  ],
  "balance": {
    "atoms": {
      "C": {
        "left": 4,
        "right": 4
      },
      "H": {
        "left": 10,
        "right": 10
      },
      "O": {
        "left": 3,
        "right": 3
      }
    },
    "charge": {
      "left": 0,
      "right": 0
    },
    "balanced": true,
    "unbalanced_elements": []
  }
}
```

</details>

<a id="chemistry-functional-groups"></a>
### Functional groups

![chemistry / functional_groups](chemistry/functional_groups.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "columns": 4,
    "show_formula": true
  },
  "scene": {
    "type": "molecules",
    "molecules": [
      {
        "smiles": "CCO",
        "label": "ethanol"
      },
      {
        "smiles": "CC=O",
        "label": "ethanal"
      },
      {
        "smiles": "CC(C)=O",
        "label": "propanone"
      },
      {
        "smiles": "CC(=O)O",
        "label": "ethanoic acid"
      },
      {
        "smiles": "CC(=O)OCC",
        "label": "ethyl ethanoate"
      },
      {
        "smiles": "CC(N)=O",
        "label": "ethanamide"
      },
      {
        "smiles": "CCN",
        "label": "ethanamine"
      },
      {
        "smiles": "CCOCC",
        "label": "ethoxyethane"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "molecules",
  "molecules": [
    {
      "label": "ethanol",
      "smiles": "CCO",
      "formula": "C2H6O",
      "molar_mass": 46.069,
      "atoms": {
        "C": 2,
        "H": 6,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "alcohol"
      ]
    },
    {
      "label": "ethanal",
      "smiles": "CC=O",
      "formula": "C2H4O",
      "molar_mass": 44.053,
      "atoms": {
        "C": 2,
        "H": 4,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "aldehyde"
      ]
    },
    {
      "label": "propanone",
      "smiles": "CC(C)=O",
      "formula": "C3H6O",
      "molar_mass": 58.08,
      "atoms": {
        "C": 3,
        "H": 6,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "ketone"
      ]
    },
    {
      "label": "ethanoic acid",
      "smiles": "CC(=O)O",
      "formula": "C2H4O2",
      "molar_mass": 60.052,
      "atoms": {
        "C": 2,
        "H": 4,
        "O": 2
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "carboxylic acid"
      ]
    },
    {
      "label": "ethyl ethanoate",
      "smiles": "CC(=O)OCC",
      "formula": "C4H8O2",
      "molar_mass": 88.106,
      "atoms": {
        "C": 4,
        "H": 8,
        "O": 2
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "ester"
      ]
    },
    {
      "label": "ethanamide",
      "smiles": "CC(N)=O",
      "formula": "C2H5NO",
      "molar_mass": 59.068,
      "atoms": {
        "C": 2,
        "H": 5,
        "N": 1,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "amide"
      ]
    },
    {
      "label": "ethanamine",
      "smiles": "CCN",
      "formula": "C2H7N",
      "molar_mass": 45.085,
      "atoms": {
        "C": 2,
        "H": 7,
        "N": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "primary amine"
      ]
    },
    {
      "label": "ethoxyethane",
      "smiles": "CCOCC",
      "formula": "C4H10O",
      "molar_mass": 74.123,
      "atoms": {
        "C": 4,
        "H": 10,
        "O": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 0,
      "functional_groups": [
        "ether"
      ]
    }
  ]
}
```

</details>

<a id="chemistry-ions-and-salts"></a>
### Ions and salts

![chemistry / ions_and_salts](chemistry/ions_and_salts.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "columns": 4
  },
  "scene": {
    "type": "molecules",
    "molecules": [
      {
        "smiles": "[NH4+]",
        "label": "ammonium"
      },
      {
        "smiles": "CC(=O)[O-].[Na+]",
        "label": "sodium ethanoate"
      },
      {
        "smiles": "C[N+](=O)[O-]",
        "label": "nitromethane"
      },
      {
        "formula": "SO4^2-",
        "label": "sulfate ion"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "molecules",
  "molecules": [
    {
      "label": "ammonium",
      "smiles": "[NH4+]",
      "formula": "H4N",
      "molar_mass": 18.039,
      "atoms": {
        "H": 4,
        "N": 1
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 0,
      "triple_bonds": 0,
      "unsaturation": 0,
      "charge": 1,
      "functional_groups": []
    },
    {
      "label": "sodium ethanoate",
      "smiles": "CC(=O)[O-].[Na+]",
      "formula": "C2H3NaO2",
      "molar_mass": 82.034,
      "atoms": {
        "C": 2,
        "H": 3,
        "Na": 1,
        "O": 2
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "carboxylate"
      ]
    },
    {
      "label": "nitromethane",
      "smiles": "C[N+](=O)[O-]",
      "formula": "CH3NO2",
      "molar_mass": 61.04,
      "atoms": {
        "C": 1,
        "H": 3,
        "N": 1,
        "O": 2
      },
      "rings": 0,
      "aromatic_rings": 0,
      "double_bonds": 1,
      "triple_bonds": 0,
      "unsaturation": 1,
      "charge": 0,
      "functional_groups": [
        "nitro"
      ]
    },
    {
      "label": "sulfate ion",
      "formula": "O4S",
      "molar_mass": 96.056,
      "charge": -2
    }
  ]
}
```

</details>

<a id="chemistry-redox-permanganate"></a>
### Redox permanganate

![chemistry / redox_permanganate](chemistry/redox_permanganate.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "equation",
    "equation": "MnO4^- + Fe^2+ + H^+ -> Mn^2+ + Fe^3+ + H2O",
    "balance": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "equation",
  "species": [
    {
      "species": "MnO4^-",
      "charge": -1,
      "formula": "MnO4",
      "molar_mass": 118.934,
      "coefficient": 1
    },
    {
      "species": "Fe^2+",
      "charge": 2,
      "formula": "Fe",
      "molar_mass": 55.845,
      "coefficient": 5
    },
    {
      "species": "H^+",
      "charge": 1,
      "formula": "H",
      "molar_mass": 1.008,
      "coefficient": 8
    },
    {
      "species": "Mn^2+",
      "charge": 2,
      "formula": "Mn",
      "molar_mass": 54.938,
      "coefficient": 1
    },
    {
      "species": "Fe^3+",
      "charge": 3,
      "formula": "Fe",
      "molar_mass": 55.845,
      "coefficient": 5
    },
    {
      "species": "H2O",
      "charge": 0,
      "formula": "H2O",
      "molar_mass": 18.015,
      "coefficient": 4
    }
  ],
  "atoms": {
    "Fe": {
      "left": 5,
      "right": 5
    },
    "H": {
      "left": 8,
      "right": 8
    },
    "Mn": {
      "left": 1,
      "right": 1
    },
    "O": {
      "left": 4,
      "right": 4
    }
  },
  "charge": {
    "left": 17,
    "right": 17
  },
  "balanced": true,
  "unbalanced_elements": [],
  "coefficients": [
    1,
    5,
    8,
    1,
    5,
    4
  ],
  "mass": {
    "reactants": 406.223,
    "products": 406.223
  }
}
```

</details>

<a id="chemistry-two-step-synthesis"></a>
### Two step synthesis

![chemistry / two_step_synthesis](chemistry/two_step_synthesis.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "reaction",
    "stages": [
      [
        {
          "smiles": "c1ccccc1",
          "label": "benzene"
        }
      ],
      [
        {
          "smiles": "[O-][N+](=O)c1ccccc1",
          "label": "nitrobenzene"
        }
      ],
      [
        {
          "smiles": "Nc1ccccc1",
          "label": "aniline"
        }
      ]
    ],
    "arrows": [
      {
        "kind": "->",
        "above": "HNO3",
        "below": "H2SO4, 50 °C"
      },
      {
        "kind": "->",
        "above": "Sn, HCl",
        "below": "then NaOH"
      }
    ],
    "check_balance": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "reaction",
  "stages": [
    [
      {
        "label": "benzene",
        "smiles": "c1ccccc1",
        "formula": "C6H6",
        "molar_mass": 78.114,
        "atoms": {
          "C": 6,
          "H": 6
        },
        "rings": 1,
        "aromatic_rings": 1,
        "double_bonds": 0,
        "triple_bonds": 0,
        "unsaturation": 4,
        "charge": 0,
        "functional_groups": [
          "aromatic ring"
        ]
      }
    ],
    [
      {
        "label": "nitrobenzene",
        "smiles": "[O-][N+](=O)c1ccccc1",
        "formula": "C6H5NO2",
        "molar_mass": 123.111,
        "atoms": {
          "C": 6,
          "H": 5,
          "N": 1,
          "O": 2
        },
        "rings": 1,
        "aromatic_rings": 1,
        "double_bonds": 1,
        "triple_bonds": 0,
        "unsaturation": 5,
        "charge": 0,
        "functional_groups": [
          "nitro",
          "aromatic ring"
        ]
      }
    ],
    [
      {
        "label": "aniline",
        "smiles": "Nc1ccccc1",
        "formula": "C6H7N",
        "molar_mass": 93.129,
        "atoms": {
          "C": 6,
          "H": 7,
          "N": 1
        },
        "rings": 1,
        "aromatic_rings": 1,
        "double_bonds": 0,
        "triple_bonds": 0,
        "unsaturation": 4,
        "charge": 0,
        "functional_groups": [
          "primary amine",
          "aromatic ring"
        ]
      }
    ]
  ],
  "arrows": [
    "->",
    "->"
  ]
}
```

</details>

## circuit

Electrical circuits: resistors, capacitors, coils, sources, meters, switches, oscilloscope.

<a id="circuit-ac-rlc-solved"></a>
### Ac rlc solved

![circuit / ac_rlc_solved](circuit/ac_rlc_solved.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "results": true,
    "frequency": 50
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3.2
      ]
    },
    {
      "id": "B",
      "coords": [
        4,
        3.2
      ]
    },
    {
      "id": "C",
      "coords": [
        8,
        3.2
      ]
    },
    {
      "id": "D",
      "coords": [
        8,
        0
      ]
    },
    {
      "id": "F",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "F",
      "to_node": "A",
      "component": "ac_generator",
      "label": "U",
      "quantity": 230
    },
    {
      "from_node": "A",
      "to_node": "B",
      "component": "resistor",
      "label": "R",
      "quantity": 100,
      "current": {
        "label": "I",
        "direction": "forward"
      },
      "voltage": {
        "label": "U_R",
        "direction": "forward"
      }
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "inductor",
      "label": "L",
      "quantity": 0.5,
      "internal_resistance": 10,
      "voltage": {
        "label": "U_L",
        "direction": "forward"
      }
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "capacitor",
      "label": "C",
      "quantity": 2e-05,
      "voltage": {
        "label": "U_C",
        "direction": "forward"
      }
    },
    {
      "from_node": "D",
      "to_node": "F",
      "component": "wire"
    }
  ],
  "special_markers": [
    {
      "at_node": "F",
      "marker_type": "ground"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "ac_generator": 1,
    "capacitor": 1,
    "inductor": 1,
    "resistor": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "sinusoidal, RMS values",
    "branches": [
      {
        "branch": "U",
        "from": "F",
        "to": "A",
        "component": "ac_generator",
        "current_A": 2.091,
        "current_phase_deg": 1.081,
        "voltage_V": 230.0,
        "voltage_phase_deg": 180.0,
        "power_supplied_W": 480.7
      },
      {
        "branch": "R",
        "from": "A",
        "to": "B",
        "component": "resistor",
        "current_A": 2.091,
        "current_phase_deg": 1.081,
        "voltage_V": 209.1,
        "voltage_phase_deg": 1.081,
        "power_received_W": 437.0
      },
      {
        "branch": "L",
        "from": "B",
        "to": "C",
        "component": "inductor",
        "current_A": 2.091,
        "current_phase_deg": 1.081,
        "voltage_V": 329.0,
        "voltage_phase_deg": 87.44,
        "power_received_W": 43.7
      },
      {
        "branch": "C",
        "from": "C",
        "to": "D",
        "component": "capacitor",
        "current_A": 2.091,
        "current_phase_deg": 1.081,
        "voltage_V": 332.7,
        "voltage_phase_deg": -88.92
      }
    ],
    "potentials_V": {
      "A": 230.0,
      "B": 21.35,
      "C": 332.7,
      "D": 0.0,
      "F": 0.0
    },
    "power_supplied_W": 480.7,
    "frequency_Hz": 50.0,
    "impedance_ohm": 110.0,
    "phase_of_voltage_over_current_deg": -1.081,
    "apparent_power_VA": 480.8,
    "reactive_power_var": -9.07,
    "power_factor": 0.9998
  }
}
```

</details>

<a id="circuit-american-symbols-unknown"></a>
### American symbols unknown

![circuit / american_symbols_unknown](circuit/american_symbols_unknown.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Find the resistance",
  "symbols": "american",
  "series": [
    {
      "component": "battery",
      "label": "V_S",
      "quantity": "9 V"
    },
    {
      "component": "ammeter",
      "value": "30\\,\\mathrm{mA}"
    },
    {
      "component": "resistor",
      "label": "R_1",
      "quantity": "120 Ω"
    },
    {
      "component": "resistor",
      "label": "R_2",
      "quantity": "?"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "ammeter": 1,
    "battery": 1,
    "resistor": 2
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false,
  "not_solved": "R_2 has no value"
}
```

</details>

<a id="circuit-led-and-resistor"></a>
### Led and resistor

![circuit / led_and_resistor](circuit/led_and_resistor.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "results": true
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "B",
      "coords": [
        4,
        3
      ]
    },
    {
      "id": "C",
      "coords": [
        4,
        0
      ]
    },
    {
      "id": "D",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "D",
      "to_node": "A",
      "component": "battery",
      "label": "E",
      "quantity": 9
    },
    {
      "from_node": "A",
      "to_node": "B",
      "component": "resistor",
      "label": "R",
      "quantity": 470,
      "current": {
        "label": "I",
        "direction": "forward"
      },
      "voltage": {
        "label": "U_R",
        "direction": "forward"
      }
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "led",
      "label": "D",
      "quantity": 1.8,
      "voltage": {
        "label": "U_D",
        "direction": "forward"
      }
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "wire"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "led": 1,
    "resistor": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "direct current, steady state",
    "branches": [
      {
        "branch": "E",
        "from": "D",
        "to": "A",
        "component": "battery",
        "current_A": 0.01532,
        "voltage_V": -9.0,
        "power_supplied_W": 0.1379
      },
      {
        "branch": "R",
        "from": "A",
        "to": "B",
        "component": "resistor",
        "current_A": 0.01532,
        "voltage_V": 7.2,
        "power_received_W": 0.1103
      },
      {
        "branch": "D",
        "from": "B",
        "to": "C",
        "component": "led",
        "current_A": 0.01532,
        "voltage_V": 1.8,
        "power_received_W": 0.02757,
        "state": "conducting"
      }
    ],
    "potentials_V": {
      "A": 9.0,
      "B": 1.8,
      "C": 0.0,
      "D": 0.0
    },
    "power_supplied_W": 0.1379
  }
}
```

</details>

<a id="circuit-meters-and-lamps"></a>
### Meters and lamps

![circuit / meters_and_lamps](circuit/meters_and_lamps.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "results": true
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3.4
      ]
    },
    {
      "id": "B",
      "coords": [
        3.2,
        3.4
      ]
    },
    {
      "id": "C",
      "coords": [
        5.6,
        3.4
      ]
    },
    {
      "id": "D",
      "coords": [
        10,
        3.4
      ]
    },
    {
      "id": "E",
      "coords": [
        10,
        0
      ]
    },
    {
      "id": "G",
      "coords": [
        5.6,
        0
      ]
    },
    {
      "id": "F",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "F",
      "to_node": "A",
      "component": "cell",
      "label": "E",
      "quantity": 4.5,
      "internal_resistance": 1.5
    },
    {
      "from_node": "A",
      "to_node": "B",
      "component": "switch_closed",
      "label": "K"
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "ammeter"
    },
    {
      "from_node": "C",
      "to_node": "G",
      "component": "lamp",
      "label": "L_1",
      "quantity": 30
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "wire"
    },
    {
      "from_node": "D",
      "to_node": "E",
      "component": "lamp",
      "label": "L_2",
      "quantity": 20,
      "voltage": {
        "label": "U",
        "direction": "forward"
      }
    },
    {
      "from_node": "E",
      "to_node": "G",
      "component": "wire"
    },
    {
      "from_node": "G",
      "to_node": "F",
      "component": "wire"
    }
  ],
  "junction_dots": [
    "C",
    "G"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "ammeter": 1,
    "cell": 1,
    "lamp": 2,
    "switch_closed": 1
  },
  "sources": 1,
  "independent_loops": 2,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "direct current, steady state",
    "branches": [
      {
        "branch": "E",
        "from": "F",
        "to": "A",
        "component": "cell",
        "current_A": 0.3333,
        "voltage_V": -4.0,
        "power_supplied_W": 1.333
      },
      {
        "branch": "K",
        "from": "A",
        "to": "B",
        "component": "switch_closed",
        "current_A": 0.3333,
        "voltage_V": 0.0
      },
      {
        "branch": "ammeter_1",
        "from": "B",
        "to": "C",
        "component": "ammeter",
        "current_A": 0.3333,
        "voltage_V": 0.0
      },
      {
        "branch": "L_1",
        "from": "C",
        "to": "G",
        "component": "lamp",
        "current_A": 0.1333,
        "voltage_V": 4.0,
        "power_received_W": 0.5333
      },
      {
        "branch": "L_2",
        "from": "D",
        "to": "E",
        "component": "lamp",
        "current_A": 0.2,
        "voltage_V": 4.0,
        "power_received_W": 0.8
      }
    ],
    "potentials_V": {
      "A": 4.0,
      "B": 4.0,
      "C": 4.0,
      "D": 4.0,
      "E": 0.0,
      "G": 0.0,
      "F": 0.0
    },
    "power_supplied_W": 1.333,
    "equivalent_resistance_ohm": 12.0
  }
}
```

</details>

<a id="circuit-mixed-circuit-no-coordinates"></a>
### Mixed circuit no coordinates

![circuit / mixed_circuit_no_coordinates](circuit/mixed_circuit_no_coordinates.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "series": [
    {
      "component": "battery",
      "label": "E",
      "quantity": "12 V"
    },
    {
      "component": "resistor",
      "label": "R_1",
      "quantity": "100 Ω",
      "current": "I_1"
    },
    {
      "parallel": [
        {
          "component": "resistor",
          "label": "R_2",
          "quantity": "300 Ω",
          "current": "I_2"
        },
        {
          "series": [
            {
              "component": "resistor",
              "label": "R_3",
              "quantity": "100 Ω",
              "current": "I_3"
            },
            {
              "component": "lamp",
              "label": "L",
              "quantity": "50 Ω"
            }
          ]
        }
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "lamp": 1,
    "resistor": 3
  },
  "sources": 1,
  "independent_loops": 2,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "direct current, steady state",
    "branches": [
      {
        "branch": "E",
        "from": "A",
        "to": "B",
        "component": "battery",
        "current_A": 0.06,
        "voltage_V": -12.0,
        "power_supplied_W": 0.72
      },
      {
        "branch": "R_1",
        "from": "B",
        "to": "C",
        "component": "resistor",
        "current_A": 0.06,
        "voltage_V": 6.0,
        "power_received_W": 0.36
      },
      {
        "branch": "R_2",
        "from": "C",
        "to": "D",
        "component": "resistor",
        "current_A": 0.02,
        "voltage_V": 6.0,
        "power_received_W": 0.12
      },
      {
        "branch": "R_3",
        "from": "E",
        "to": "G",
        "component": "resistor",
        "current_A": 0.04,
        "voltage_V": 4.0,
        "power_received_W": 0.16
      },
      {
        "branch": "L",
        "from": "G",
        "to": "F",
        "component": "lamp",
        "current_A": 0.04,
        "voltage_V": 2.0,
        "power_received_W": 0.08
      }
    ],
    "potentials_V": {
      "A": 0.0,
      "B": 12.0,
      "C": 6.0,
      "D": 0.0,
      "E": 6.0,
      "F": 0.0,
      "G": 2.0
    },
    "power_supplied_W": 0.72,
    "equivalent_resistance_ohm": 200.0
  }
}
```

</details>

<a id="circuit-parallel-motor"></a>
### Parallel motor

![circuit / parallel_motor](circuit/parallel_motor.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 1.1
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "N1",
      "coords": [
        3,
        3
      ]
    },
    {
      "id": "C",
      "coords": [
        6,
        3
      ]
    },
    {
      "id": "D",
      "coords": [
        6,
        0
      ]
    },
    {
      "id": "N2",
      "coords": [
        3,
        0
      ]
    },
    {
      "id": "F",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "F",
      "to_node": "A",
      "component": "battery",
      "label": "E",
      "value": "12\\,\\mathrm{V}"
    },
    {
      "from_node": "A",
      "to_node": "N1",
      "component": "switch_closed",
      "label": "K",
      "current": {
        "label": "I",
        "direction": "forward"
      }
    },
    {
      "from_node": "N1",
      "to_node": "C",
      "component": "wire"
    },
    {
      "from_node": "N1",
      "to_node": "N2",
      "component": "motor",
      "label": "M"
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "resistor",
      "label": "R",
      "value": "100\\,\\Omega",
      "voltage": {
        "label": "U_R",
        "direction": "backward"
      }
    },
    {
      "from_node": "D",
      "to_node": "N2",
      "component": "wire"
    },
    {
      "from_node": "N2",
      "to_node": "F",
      "component": "wire"
    }
  ],
  "junction_dots": [
    "N1",
    "N2"
  ],
  "node_labels": [
    {
      "node_id": "N1",
      "label": "N_1",
      "position": "above"
    },
    {
      "node_id": "N2",
      "label": "N_2",
      "position": "below"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "motor": 1,
    "resistor": 1,
    "switch_closed": 1
  },
  "sources": 1,
  "independent_loops": 2,
  "connected_parts": 1,
  "open_switch": false,
  "not_solved": "M has no value"
}
```

</details>

<a id="circuit-potentiometer-divider"></a>
### Potentiometer divider

![circuit / potentiometer_divider](circuit/potentiometer_divider.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "results": true,
    "thevenin": "R"
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        4
      ]
    },
    {
      "id": "B",
      "coords": [
        3.4,
        4
      ]
    },
    {
      "id": "G",
      "coords": [
        3.4,
        0
      ]
    },
    {
      "id": "F",
      "coords": [
        0,
        0
      ]
    },
    {
      "id": "C",
      "coords": [
        5,
        2
      ]
    },
    {
      "id": "D",
      "coords": [
        7.4,
        2
      ]
    },
    {
      "id": "H",
      "coords": [
        7.4,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "F",
      "to_node": "A",
      "component": "battery",
      "label": "E",
      "quantity": 12
    },
    {
      "from_node": "A",
      "to_node": "B",
      "component": "wire"
    },
    {
      "from_node": "B",
      "to_node": "G",
      "component": "potentiometer",
      "label": "P",
      "quantity": 1000,
      "wiper": "C",
      "position": 0.5
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "wire"
    },
    {
      "from_node": "D",
      "to_node": "H",
      "component": "resistor",
      "label": "R",
      "quantity": 1000,
      "voltage": {
        "label": "U",
        "direction": "forward"
      }
    },
    {
      "from_node": "H",
      "to_node": "G",
      "component": "wire"
    },
    {
      "from_node": "G",
      "to_node": "F",
      "component": "wire"
    }
  ],
  "junction_dots": [
    "G"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "potentiometer": 1,
    "resistor": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "direct current, steady state",
    "branches": [
      {
        "branch": "E",
        "from": "F",
        "to": "A",
        "component": "battery",
        "current_A": 0.0144,
        "voltage_V": -12.0,
        "power_supplied_W": 0.1728
      },
      {
        "branch": "P",
        "from": "B",
        "to": "G",
        "component": "potentiometer",
        "current_A": 0.0144,
        "current_after_the_wiper_A": 0.0096,
        "voltage_V": 12.0
      },
      {
        "branch": "R",
        "from": "D",
        "to": "H",
        "component": "resistor",
        "current_A": 0.0048,
        "voltage_V": 4.8,
        "power_received_W": 0.02304
      }
    ],
    "potentials_V": {
      "A": 12.0,
      "B": 12.0,
      "G": 0.0,
      "F": 0.0,
      "C": 4.8,
      "D": 4.8,
      "H": 0.0
    },
    "power_supplied_W": 0.1728,
    "equivalent_resistance_ohm": 833.3,
    "thevenin": {
      "between": [
        "D",
        "H"
      ],
      "emf_V": 6.0,
      "resistance_ohm": 250.0,
      "seen_by": "R",
      "short_circuit_current_A": 0.024
    }
  }
}
```

</details>

<a id="circuit-rc-charging"></a>
### Rc charging

![circuit / rc_charging](circuit/rc_charging.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "nodes": [
    {
      "id": "P",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "Q",
      "coords": [
        4,
        3
      ]
    },
    {
      "id": "S",
      "coords": [
        4,
        0
      ]
    },
    {
      "id": "N",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "N",
      "to_node": "P",
      "component": "battery",
      "label": "E",
      "value": "12\\,\\mathrm{V}"
    },
    {
      "from_node": "P",
      "to_node": "Q",
      "component": "switch_open",
      "label": "K"
    },
    {
      "from_node": "Q",
      "to_node": "S",
      "component": "resistor",
      "label": "R",
      "current": {
        "label": "i",
        "direction": "forward"
      },
      "voltage": {
        "label": "u_R",
        "direction": "forward"
      }
    },
    {
      "from_node": "S",
      "to_node": "N",
      "component": "capacitor",
      "label": "C",
      "voltage": {
        "label": "u_C",
        "direction": "forward"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "capacitor": 1,
    "resistor": 1,
    "switch_open": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": true,
  "not_solved": "R has no value"
}
```

</details>

<a id="circuit-rlc-oscilloscope"></a>
### Rlc oscilloscope

![circuit / rlc_oscilloscope](circuit/rlc_oscilloscope.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 1.0
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "B",
      "coords": [
        4,
        3
      ]
    },
    {
      "id": "C",
      "coords": [
        8,
        3
      ]
    },
    {
      "id": "D",
      "coords": [
        8,
        0
      ]
    },
    {
      "id": "M",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "A",
      "to_node": "B",
      "component": "resistor",
      "label": "R",
      "value": "50\\,\\Omega",
      "current": {
        "label": "i(t)",
        "direction": "forward"
      },
      "voltage": {
        "label": "u_R(t)",
        "direction": "forward"
      }
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "inductor",
      "label": "L",
      "value": "0.1\\,\\mathrm{H}"
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "capacitor",
      "label": "C",
      "value": "10\\,\\mu\\mathrm{F}"
    },
    {
      "from_node": "D",
      "to_node": "M",
      "component": "wire"
    },
    {
      "from_node": "M",
      "to_node": "A",
      "component": "ac_generator",
      "label": "\\text{Signal generator}"
    }
  ],
  "special_markers": [
    {
      "at_node": "M",
      "marker_type": "ground"
    },
    {
      "at_node": "A",
      "marker_type": "oscilloscope_ch1"
    },
    {
      "at_node": "B",
      "marker_type": "oscilloscope_ch2"
    }
  ],
  "node_labels": [
    {
      "node_id": "A",
      "label": "A",
      "position": "left"
    },
    {
      "node_id": "B",
      "label": "B",
      "position": "below"
    },
    {
      "node_id": "M",
      "label": "M",
      "position": "left"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "ac_generator": 1,
    "capacitor": 1,
    "inductor": 1,
    "resistor": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false,
  "not_solved": "\\text{Signal generator} has no value"
}
```

</details>

<a id="circuit-series-lamp"></a>
### Series lamp

![circuit / series_lamp](circuit/series_lamp.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 1.0
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3
      ]
    },
    {
      "id": "B",
      "coords": [
        4,
        3
      ]
    },
    {
      "id": "C",
      "coords": [
        4,
        0
      ]
    },
    {
      "id": "D",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "D",
      "to_node": "A",
      "component": "battery",
      "label": "E",
      "value": "6\\,\\mathrm{V}"
    },
    {
      "from_node": "A",
      "to_node": "B",
      "component": "switch_closed",
      "label": "K"
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "resistor",
      "label": "R",
      "value": "100\\,\\Omega"
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "lamp",
      "label": "L"
    }
  ],
  "node_labels": [
    {
      "node_id": "A",
      "label": "A",
      "position": "above left"
    },
    {
      "node_id": "B",
      "label": "B",
      "position": "above right"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "lamp": 1,
    "resistor": 1,
    "switch_closed": 1
  },
  "sources": 1,
  "independent_loops": 1,
  "connected_parts": 1,
  "open_switch": false,
  "not_solved": "L has no value"
}
```

</details>

<a id="circuit-two-meshes-solved"></a>
### Two meshes solved

![circuit / two_meshes_solved](circuit/two_meshes_solved.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "results": true
  },
  "nodes": [
    {
      "id": "A",
      "coords": [
        0,
        3.2
      ]
    },
    {
      "id": "B",
      "coords": [
        4.4,
        3.2
      ]
    },
    {
      "id": "C",
      "coords": [
        9.2,
        3.2
      ]
    },
    {
      "id": "D",
      "coords": [
        9.2,
        0
      ]
    },
    {
      "id": "E",
      "coords": [
        4.4,
        0
      ]
    },
    {
      "id": "F",
      "coords": [
        0,
        0
      ]
    }
  ],
  "branches": [
    {
      "from_node": "F",
      "to_node": "A",
      "component": "battery",
      "label": "E_1",
      "quantity": 12,
      "internal_resistance": 1
    },
    {
      "from_node": "A",
      "to_node": "B",
      "component": "resistor",
      "label": "R_1",
      "quantity": 100,
      "current": {
        "label": "I_1"
      }
    },
    {
      "from_node": "B",
      "to_node": "C",
      "component": "resistor",
      "label": "R_2",
      "quantity": 220,
      "current": {
        "label": "I_2",
        "direction": "backward"
      }
    },
    {
      "from_node": "D",
      "to_node": "C",
      "component": "battery",
      "label": "E_2",
      "quantity": 6
    },
    {
      "from_node": "B",
      "to_node": "E",
      "component": "resistor",
      "label": "R_3",
      "quantity": 150,
      "current": {
        "label": "I_3"
      },
      "voltage": {
        "label": "U_3"
      }
    },
    {
      "from_node": "F",
      "to_node": "E"
    },
    {
      "from_node": "E",
      "to_node": "D"
    }
  ],
  "junction_dots": [
    "B",
    "E"
  ],
  "node_labels": [
    {
      "node_id": "B",
      "label": "A",
      "position": "above"
    },
    {
      "node_id": "E",
      "label": "B",
      "position": "below"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 2,
    "resistor": 3
  },
  "sources": 2,
  "independent_loops": 2,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "direct current, steady state",
    "branches": [
      {
        "branch": "E_1",
        "from": "F",
        "to": "A",
        "component": "battery",
        "current_A": 0.05031,
        "voltage_V": -11.95,
        "power_supplied_W": 0.6011
      },
      {
        "branch": "R_1",
        "from": "A",
        "to": "B",
        "component": "resistor",
        "current_A": 0.05031,
        "voltage_V": 5.031,
        "power_received_W": 0.2531
      },
      {
        "branch": "R_2",
        "from": "B",
        "to": "C",
        "component": "resistor",
        "current_A": 0.004178,
        "voltage_V": 0.9191,
        "power_received_W": 0.00384
      },
      {
        "branch": "E_2",
        "from": "D",
        "to": "C",
        "component": "battery",
        "current_A": -0.004178,
        "voltage_V": -6.0,
        "power_supplied_W": -0.02507
      },
      {
        "branch": "R_3",
        "from": "B",
        "to": "E",
        "component": "resistor",
        "current_A": 0.04613,
        "voltage_V": 6.919,
        "power_received_W": 0.3192
      }
    ],
    "potentials_V": {
      "A": 11.95,
      "B": 6.919,
      "C": 6.0,
      "D": 0.0,
      "E": 0.0,
      "F": 0.0
    },
    "power_supplied_W": 0.5761
  }
}
```

</details>

<a id="circuit-wheatstone-bridge"></a>
### Wheatstone bridge

![circuit / wheatstone_bridge](circuit/wheatstone_bridge.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "results": true
  },
  "nodes": [
    {
      "id": "P",
      "coords": [
        0,
        0
      ]
    },
    {
      "id": "C",
      "coords": [
        4,
        2.8
      ]
    },
    {
      "id": "Q",
      "coords": [
        8,
        0
      ]
    },
    {
      "id": "D",
      "coords": [
        4,
        -2.8
      ]
    },
    {
      "id": "M",
      "coords": [
        0,
        -4.6
      ]
    },
    {
      "id": "N",
      "coords": [
        8,
        -4.6
      ]
    }
  ],
  "branches": [
    {
      "from_node": "P",
      "to_node": "C",
      "component": "resistor",
      "label": "R_1",
      "quantity": 100
    },
    {
      "from_node": "C",
      "to_node": "Q",
      "component": "resistor",
      "label": "R_2",
      "quantity": 200
    },
    {
      "from_node": "P",
      "to_node": "D",
      "component": "resistor",
      "label": "R_3",
      "quantity": 150
    },
    {
      "from_node": "D",
      "to_node": "Q",
      "component": "thermistor",
      "label": "R_4",
      "quantity": 320
    },
    {
      "from_node": "C",
      "to_node": "D",
      "component": "galvanometer",
      "current": {
        "label": "I_G",
        "direction": "forward"
      }
    },
    {
      "from_node": "N",
      "to_node": "M",
      "component": "battery",
      "label": "E",
      "quantity": 6
    },
    {
      "from_node": "M",
      "to_node": "P",
      "component": "wire"
    },
    {
      "from_node": "Q",
      "to_node": "N",
      "component": "wire"
    }
  ],
  "junction_dots": [
    "P",
    "Q",
    "C",
    "D"
  ],
  "node_labels": [
    {
      "node_id": "P",
      "label": "A",
      "position": "left"
    },
    {
      "node_id": "Q",
      "label": "B",
      "position": "right"
    },
    {
      "node_id": "C",
      "label": "C",
      "position": "above"
    },
    {
      "node_id": "D",
      "label": "D",
      "position": "below"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "components": {
    "battery": 1,
    "galvanometer": 1,
    "resistor": 3,
    "thermistor": 1
  },
  "sources": 1,
  "independent_loops": 3,
  "connected_parts": 1,
  "open_switch": false,
  "solution": {
    "regime": "direct current, steady state",
    "branches": [
      {
        "branch": "R_1",
        "from": "P",
        "to": "C",
        "component": "resistor",
        "current_A": 0.01966,
        "voltage_V": 1.966,
        "power_received_W": 0.03867
      },
      {
        "branch": "R_2",
        "from": "C",
        "to": "Q",
        "component": "resistor",
        "current_A": 0.02017,
        "voltage_V": 4.034,
        "power_received_W": 0.08135
      },
      {
        "branch": "R_3",
        "from": "P",
        "to": "D",
        "component": "resistor",
        "current_A": 0.01311,
        "voltage_V": 1.966,
        "power_received_W": 0.02578
      },
      {
        "branch": "R_4",
        "from": "D",
        "to": "Q",
        "component": "thermistor",
        "current_A": 0.01261,
        "voltage_V": 4.034,
        "power_received_W": 0.05084
      },
      {
        "branch": "galvanometer_1",
        "from": "C",
        "to": "D",
        "component": "galvanometer",
        "current_A": -0.0005042,
        "voltage_V": 0.0
      },
      {
        "branch": "E",
        "from": "N",
        "to": "M",
        "component": "battery",
        "current_A": 0.03277,
        "voltage_V": -6.0,
        "power_supplied_W": 0.1966
      }
    ],
    "potentials_V": {
      "P": 6.0,
      "C": 4.034,
      "Q": 0.0,
      "D": 4.034,
      "M": 6.0,
      "N": 0.0
    },
    "power_supplied_W": 0.1966,
    "equivalent_resistance_ohm": 183.1
  }
}
```

</details>

## climate_chart

Climate diagrams of a station: monthly precipitation and temperature on axes scaled P = 2T (Gaussen), the dry months, annual totals and the Koppen-Geiger climate type

<a id="climate_chart-cairo-desert"></a>
### Cairo desert

![climate_chart / cairo_desert](climate_chart/cairo_desert.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Cairo, Egypt",
  "location": "30.1 N, approximate normals",
  "latitude": 30.1,
  "temperature": [
    14.0,
    15.2,
    17.5,
    21.3,
    24.8,
    27.4,
    28.0,
    28.0,
    26.3,
    23.9,
    19.4,
    15.6
  ],
  "precipitation": [
    5,
    4,
    4,
    1,
    0,
    0,
    0,
    0,
    0,
    1,
    3,
    6
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Cairo, Egypt",
  "mean_temperature": 21.8,
  "annual_range": 14.0,
  "warmest_month": "July",
  "coldest_month": "January",
  "annual_precipitation": 24.0,
  "wettest_month": "December",
  "driest_month": "May",
  "ratio": 2.0,
  "dry_months": [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
  ],
  "dry_month_count": 12,
  "dry_seasons": [
    [
      "January",
      "December"
    ]
  ],
  "hemisphere": "north",
  "koppen": "BWh",
  "koppen_name": "hot desert"
}
```

</details>

<a id="climate_chart-climate-statement"></a>
### Climate statement

![climate_chart / climate_statement](climate_chart/climate_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: draw the climate diagram of Garoua (Cameroon)",
  "station": "Garoua",
  "latitude": 9.3,
  "temperature": [
    26.4,
    28.9,
    31.9,
    32.9,
    30.6,
    27.8,
    26.3,
    25.9,
    26.3,
    27.4,
    27.6,
    26.4
  ],
  "precipitation": [
    0,
    0,
    3,
    30,
    110,
    155,
    190,
    240,
    190,
    60,
    2,
    0
  ],
  "compress": "none",
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Garoua",
  "mean_temperature": 28.2,
  "annual_range": 7.0,
  "warmest_month": "April",
  "coldest_month": "August",
  "annual_precipitation": 980.0,
  "wettest_month": "August",
  "driest_month": "January",
  "ratio": 2.0,
  "dry_months": [
    "January",
    "February",
    "March",
    "April",
    "November",
    "December"
  ],
  "dry_month_count": 6,
  "dry_seasons": [
    [
      "November",
      "April"
    ]
  ],
  "hemisphere": "north",
  "koppen": "Aw",
  "koppen_name": "tropical savanna"
}
```

</details>

<a id="climate_chart-douala-monsoon"></a>
### Douala monsoon

![climate_chart / douala_monsoon](climate_chart/douala_monsoon.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Douala, Cameroon",
  "location": "4.0 N, 13 m, approximate normals",
  "latitude": 4.0,
  "temperature": [
    27.0,
    27.4,
    27.2,
    26.9,
    26.6,
    25.7,
    24.6,
    24.6,
    25.2,
    25.6,
    26.3,
    26.8
  ],
  "precipitation": [
    51,
    77,
    191,
    233,
    326,
    416,
    695,
    712,
    597,
    423,
    140,
    56
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Douala, Cameroon",
  "mean_temperature": 26.2,
  "annual_range": 2.8,
  "warmest_month": "February",
  "coldest_month": "July",
  "annual_precipitation": 3917.0,
  "wettest_month": "August",
  "driest_month": "January",
  "ratio": 2.0,
  "dry_months": [
    "January"
  ],
  "dry_month_count": 1,
  "dry_seasons": [
    [
      "January",
      "January"
    ]
  ],
  "hemisphere": "north",
  "koppen": "Am",
  "koppen_name": "tropical monsoon"
}
```

</details>

<a id="climate_chart-maroua-gaussen"></a>
### Maroua gaussen

![climate_chart / maroua_gaussen](climate_chart/maroua_gaussen.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Maroua, Cameroon",
  "location": "10.6 N, 420 m, approximate normals",
  "latitude": 10.6,
  "temperature": [
    25.3,
    27.9,
    31.4,
    33.4,
    31.6,
    28.6,
    26.6,
    25.8,
    26.5,
    27.6,
    26.9,
    25.3
  ],
  "precipitation": [
    0,
    0,
    3,
    22,
    66,
    117,
    193,
    250,
    140,
    33,
    1,
    0
  ],
  "precipitation_style": "line",
  "compress": "none"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Maroua, Cameroon",
  "mean_temperature": 28.1,
  "annual_range": 8.1,
  "warmest_month": "April",
  "coldest_month": "January",
  "annual_precipitation": 825.0,
  "wettest_month": "August",
  "driest_month": "January",
  "ratio": 2.0,
  "dry_months": [
    "January",
    "February",
    "March",
    "April",
    "October",
    "November",
    "December"
  ],
  "dry_month_count": 7,
  "dry_seasons": [
    [
      "October",
      "April"
    ]
  ],
  "hemisphere": "north",
  "koppen": "BSh",
  "koppen_name": "hot steppe"
}
```

</details>

<a id="climate_chart-moscow-continental"></a>
### Moscow continental

![climate_chart / moscow_continental](climate_chart/moscow_continental.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Moscow, Russia",
  "location": "55.8 N, approximate normals",
  "latitude": 55.8,
  "temperature": [
    -6.2,
    -5.9,
    -0.7,
    6.9,
    13.4,
    17.2,
    19.2,
    17.0,
    11.3,
    5.4,
    -0.4,
    -4.4
  ],
  "precipitation": [
    53,
    44,
    39,
    37,
    61,
    78,
    84,
    78,
    66,
    71,
    55,
    52
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Moscow, Russia",
  "mean_temperature": 6.1,
  "annual_range": 25.4,
  "warmest_month": "July",
  "coldest_month": "January",
  "annual_precipitation": 718.0,
  "wettest_month": "July",
  "driest_month": "April",
  "ratio": 2.0,
  "dry_months": [],
  "dry_month_count": 0,
  "dry_seasons": [],
  "hemisphere": "north",
  "koppen": "Dfb",
  "koppen_name": "humid continental, warm summer"
}
```

</details>

<a id="climate_chart-paris-oceanic"></a>
### Paris oceanic

![climate_chart / paris_oceanic](climate_chart/paris_oceanic.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Paris, France",
  "location": "48.8 N, approximate normals",
  "latitude": 48.8,
  "temperature": [
    5.0,
    5.6,
    8.8,
    11.5,
    15.2,
    18.3,
    20.5,
    20.3,
    16.9,
    13.0,
    8.3,
    5.5
  ],
  "precipitation": [
    51,
    41,
    48,
    52,
    63,
    50,
    62,
    53,
    48,
    62,
    51,
    58
  ],
  "precipitation_style": "line",
  "t_min": [
    2.7,
    2.8,
    5.3,
    7.3,
    10.9,
    13.8,
    15.8,
    15.7,
    12.7,
    9.6,
    5.8,
    3.4
  ],
  "t_max": [
    7.2,
    8.3,
    12.2,
    15.6,
    19.6,
    22.7,
    25.2,
    25.0,
    21.1,
    16.3,
    10.8,
    7.5
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Paris, France",
  "mean_temperature": 12.4,
  "annual_range": 15.5,
  "warmest_month": "July",
  "coldest_month": "January",
  "annual_precipitation": 639.0,
  "wettest_month": "May",
  "driest_month": "February",
  "ratio": 2.0,
  "dry_months": [],
  "dry_month_count": 0,
  "dry_seasons": [],
  "hemisphere": "north",
  "koppen": "Cfb",
  "koppen_name": "temperate oceanic"
}
```

</details>

<a id="climate_chart-sydney-southern"></a>
### Sydney southern

![climate_chart / sydney_southern](climate_chart/sydney_southern.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Sydney, Australia",
  "location": "33.9 S, approximate normals, year from July",
  "latitude": -33.9,
  "temperature": [
    23.0,
    22.9,
    21.7,
    19.1,
    16.3,
    13.9,
    13.0,
    14.1,
    16.4,
    18.5,
    20.3,
    22.0
  ],
  "precipitation": [
    101,
    118,
    130,
    127,
    123,
    130,
    98,
    80,
    69,
    77,
    84,
    77
  ],
  "start_month": 7
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Sydney, Australia",
  "mean_temperature": 18.4,
  "annual_range": 10.0,
  "warmest_month": "January",
  "coldest_month": "July",
  "annual_precipitation": 1214.0,
  "wettest_month": "March",
  "driest_month": "September",
  "ratio": 2.0,
  "dry_months": [],
  "dry_month_count": 0,
  "dry_seasons": [],
  "hemisphere": "south",
  "koppen": "Cfa",
  "koppen_name": "humid subtropical"
}
```

</details>

<a id="climate_chart-yaounde-savanna"></a>
### Yaounde savanna

![climate_chart / yaounde_savanna](climate_chart/yaounde_savanna.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "station": "Yaounde, Cameroon",
  "location": "3.9 N, 760 m, approximate normals",
  "latitude": 3.9,
  "temperature": [
    24.4,
    25.0,
    24.7,
    24.4,
    24.0,
    23.2,
    22.3,
    22.4,
    22.9,
    23.0,
    23.8,
    24.1
  ],
  "precipitation": [
    16,
    46,
    136,
    176,
    200,
    152,
    63,
    87,
    215,
    293,
    122,
    23
  ],
  "show": {
    "values": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "station": "Yaounde, Cameroon",
  "mean_temperature": 23.7,
  "annual_range": 2.7,
  "warmest_month": "February",
  "coldest_month": "July",
  "annual_precipitation": 1529.0,
  "wettest_month": "October",
  "driest_month": "January",
  "ratio": 2.0,
  "dry_months": [
    "January",
    "February",
    "December"
  ],
  "dry_month_count": 3,
  "dry_seasons": [
    [
      "December",
      "February"
    ]
  ],
  "hemisphere": "north",
  "koppen": "Aw",
  "koppen_name": "tropical savanna"
}
```

</details>

## cross_section

Topographic profiles and geological cross-sections, built from what is given: points or a DEM for the profile; contacts with dips, faults, unconformities, dykes and wells for the section; or a vector geological map that the tool reads along the line

<a id="cross_section-folded-section"></a>
### Folded section

![cross_section / folded_section](cross_section/folded_section.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Folded sedimentary cover",
  "location": "Exercise area, 1:25 000",
  "distance_unit": "km",
  "azimuth": 135,
  "start_label": "A",
  "end_label": "B",
  "profile": [
    [
      0,
      310
    ],
    [
      0.5,
      340
    ],
    [
      1.0,
      395
    ],
    [
      1.5,
      430
    ],
    [
      2.0,
      415
    ],
    [
      2.5,
      370
    ],
    [
      3.0,
      330
    ],
    [
      3.5,
      345
    ],
    [
      4.0,
      390
    ],
    [
      4.5,
      440
    ],
    [
      5.0,
      470
    ],
    [
      5.5,
      450
    ],
    [
      6.0,
      400
    ]
  ],
  "units": [
    {
      "name": "t1",
      "lithology": "shale",
      "label": "Black shales",
      "age": "Silurian",
      "thickness": 180
    },
    {
      "name": "t2",
      "lithology": "sandstone",
      "label": "Quartz sandstones",
      "age": "Devonian"
    },
    {
      "name": "t3",
      "lithology": "limestone",
      "label": "Reef limestones",
      "age": "Carboniferous"
    },
    {
      "name": "t4",
      "lithology": "marl",
      "label": "Marls",
      "age": "Carboniferous"
    }
  ],
  "contacts": [
    {
      "x": 0.35,
      "base_of": "t2",
      "dip": 35,
      "dip_direction": 135
    },
    {
      "x": 1.1,
      "base_of": "t3",
      "dip": 30,
      "dip_direction": 135
    },
    {
      "x": 1.9,
      "base_of": "t4",
      "dip": 25,
      "dip_direction": 135
    },
    {
      "x": 3.9,
      "base_of": "t4",
      "dip": 30,
      "dip_direction": 315
    },
    {
      "x": 4.6,
      "base_of": "t3",
      "dip": 40,
      "dip_direction": 315
    },
    {
      "x": 5.6,
      "base_of": "t2",
      "dip": 30,
      "dip_direction": 315
    }
  ],
  "places": [
    {
      "x": 3.0,
      "label": "Stream",
      "kind": "river"
    },
    {
      "x": 5.0,
      "label": "Ridge",
      "kind": "summit"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 2,
  "level_name": "geological cross-section",
  "inputs": [
    "profile",
    "contacts"
  ],
  "missing": [
    "the line on a vector geological map ('line' and 'map'), to find the contacts automatically"
  ],
  "length": 6.0,
  "distance_unit": "km",
  "length_m": 6000.0,
  "azimuth": 135.0,
  "direction": "NW to SE",
  "topography": {
    "points": 13,
    "min_elevation": 310.0,
    "min_at": 0.0,
    "max_elevation": 470.0,
    "max_at": 5.0,
    "relief": 160.0,
    "elevation_unit": "m",
    "start_elevation": 310.0,
    "end_elevation": 400.0,
    "true_length": 6.018,
    "mean_slope_percent": 7.2,
    "overall_gradient_percent": 1.5,
    "steepest_slope_percent": 11.0,
    "steepest_slope_degrees": 6.3,
    "steepest_between": [
      0.5,
      1.0
    ],
    "total_climb": 260.0,
    "total_descent": 170.0,
    "segments": [
      {
        "from": 0.0,
        "to": 0.5,
        "slope_percent": 6.0
      },
      {
        "from": 0.5,
        "to": 1.0,
        "slope_percent": 11.0
      },
      {
        "from": 1.0,
        "to": 1.5,
        "slope_percent": 7.0
      },
      {
        "from": 1.5,
        "to": 2.0,
        "slope_percent": -3.0
      },
      {
        "from": 2.0,
        "to": 2.5,
        "slope_percent": -9.0
      },
      {
        "from": 2.5,
        "to": 3.0,
        "slope_percent": -8.0
      },
      {
        "from": 3.0,
        "to": 3.5,
        "slope_percent": 3.0
      },
      {
        "from": 3.5,
        "to": 4.0,
        "slope_percent": 9.0
      },
      {
        "from": 4.0,
        "to": 4.5,
        "slope_percent": 10.0
      },
      {
        "from": 4.5,
        "to": 5.0,
        "slope_percent": 6.0
      },
      {
        "from": 5.0,
        "to": 5.5,
        "slope_percent": -4.0
      },
      {
        "from": 5.5,
        "to": 6.0,
        "slope_percent": -10.0
      }
    ]
  },
  "vertical_exaggeration": 1.0,
  "horizontal_scale": "1:40 000",
  "vertical_scale": "1:40 000",
  "bottom": -800.0,
  "outcrops": [
    {
      "unit": "t1",
      "from": 0.0,
      "to": 0.343,
      "width": 0.343
    },
    {
      "unit": "t2",
      "from": 0.343,
      "to": 1.099,
      "width": 0.755
    },
    {
      "unit": "t3",
      "from": 1.099,
      "to": 1.897,
      "width": 0.798
    },
    {
      "unit": "t4",
      "from": 1.897,
      "to": 3.897,
      "width": 2.0
    },
    {
      "unit": "t3",
      "from": 3.897,
      "to": 4.592,
      "width": 0.695
    },
    {
      "unit": "t2",
      "from": 4.592,
      "to": 5.597,
      "width": 1.004
    },
    {
      "unit": "t1",
      "from": 5.597,
      "to": 6.0,
      "width": 0.403
    }
  ],
  "contacts": [
    {
      "at": 0.35,
      "base_of": "t2",
      "elevation": 331.0,
      "dip": 35.0,
      "apparent_dip": 35.0,
      "dips_toward": "B",
      "source": "spec"
    },
    {
      "at": 1.1,
      "base_of": "t3",
      "elevation": 402.0,
      "dip": 30.0,
      "apparent_dip": 30.0,
      "dips_toward": "B",
      "source": "spec"
    },
    {
      "at": 1.9,
      "base_of": "t4",
      "elevation": 418.0,
      "dip": 25.0,
      "apparent_dip": 25.0,
      "dips_toward": "B",
      "source": "spec"
    },
    {
      "at": 3.9,
      "base_of": "t4",
      "elevation": 381.0,
      "dip": 30.0,
      "apparent_dip": 30.0,
      "dips_toward": "A",
      "source": "spec"
    },
    {
      "at": 4.6,
      "base_of": "t3",
      "elevation": 446.0,
      "dip": 40.0,
      "apparent_dip": 40.0,
      "dips_toward": "A",
      "source": "spec"
    },
    {
      "at": 5.6,
      "base_of": "t2",
      "elevation": 440.0,
      "dip": 30.0,
      "apparent_dip": 30.0,
      "dips_toward": "A",
      "source": "spec"
    }
  ],
  "thicknesses": [
    {
      "unit": "t2",
      "measured": 461.6,
      "given": null,
      "from_contacts": 2
    },
    {
      "unit": "t3",
      "measured": 362.5,
      "given": null,
      "from_contacts": 2
    }
  ],
  "units_in_section": [
    "t1",
    "t2",
    "t3",
    "t4"
  ]
}
```

</details>

<a id="cross_section-folded-section-french"></a>
### Folded section french

![cross_section / folded_section_french](cross_section/folded_section_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Syncline (French symbols and legend)",
  "location": "Exercise area, 1:25 000",
  "distance_unit": "km",
  "azimuth": 135,
  "start_label": "A",
  "end_label": "B",
  "profile": [
    [
      0,
      310
    ],
    [
      0.5,
      340
    ],
    [
      1.0,
      395
    ],
    [
      1.5,
      430
    ],
    [
      2.0,
      415
    ],
    [
      2.5,
      370
    ],
    [
      3.0,
      330
    ],
    [
      3.5,
      345
    ],
    [
      4.0,
      390
    ],
    [
      4.5,
      440
    ],
    [
      5.0,
      470
    ],
    [
      5.5,
      450
    ],
    [
      6.0,
      400
    ]
  ],
  "units": [
    {
      "name": "t1",
      "lithology": "shale",
      "label": "Black shales",
      "age": "Silurian",
      "thickness": 180
    },
    {
      "name": "t2",
      "lithology": "sandstone",
      "label": "Quartz sandstones",
      "age": "Devonian"
    },
    {
      "name": "t3",
      "lithology": "limestone",
      "label": "Reef limestones",
      "age": "Carboniferous"
    },
    {
      "name": "t4",
      "lithology": "marl",
      "label": "Marls",
      "age": "Carboniferous"
    }
  ],
  "contacts": [
    {
      "x": 0.35,
      "base_of": "t2",
      "dip": 35,
      "dip_direction": 135
    },
    {
      "x": 1.1,
      "base_of": "t3",
      "dip": 30,
      "dip_direction": 135
    },
    {
      "x": 1.9,
      "base_of": "t4",
      "dip": 25,
      "dip_direction": 135
    },
    {
      "x": 3.9,
      "base_of": "t4",
      "dip": 30,
      "dip_direction": 315
    },
    {
      "x": 4.6,
      "base_of": "t3",
      "dip": 40,
      "dip_direction": 315
    },
    {
      "x": 5.6,
      "base_of": "t2",
      "dip": 30,
      "dip_direction": 315
    }
  ],
  "places": [
    {
      "x": 3.0,
      "label": "Stream",
      "kind": "river"
    },
    {
      "x": 5.0,
      "label": "Ridge",
      "kind": "summit"
    }
  ],
  "language": "fr",
  "symbols": "french",
  "style": "kink"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 2,
  "level_name": "geological cross-section",
  "inputs": [
    "profile",
    "contacts"
  ],
  "missing": [
    "the line on a vector geological map ('line' and 'map'), to find the contacts automatically"
  ],
  "length": 6.0,
  "distance_unit": "km",
  "length_m": 6000.0,
  "azimuth": 135.0,
  "direction": "NW to SE",
  "topography": {
    "points": 13,
    "min_elevation": 310.0,
    "min_at": 0.0,
    "max_elevation": 470.0,
    "max_at": 5.0,
    "relief": 160.0,
    "elevation_unit": "m",
    "start_elevation": 310.0,
    "end_elevation": 400.0,
    "true_length": 6.018,
    "mean_slope_percent": 7.2,
    "overall_gradient_percent": 1.5,
    "steepest_slope_percent": 11.0,
    "steepest_slope_degrees": 6.3,
    "steepest_between": [
      0.5,
      1.0
    ],
    "total_climb": 260.0,
    "total_descent": 170.0,
    "segments": [
      {
        "from": 0.0,
        "to": 0.5,
        "slope_percent": 6.0
      },
      {
        "from": 0.5,
        "to": 1.0,
        "slope_percent": 11.0
      },
      {
        "from": 1.0,
        "to": 1.5,
        "slope_percent": 7.0
      },
      {
        "from": 1.5,
        "to": 2.0,
        "slope_percent": -3.0
      },
      {
        "from": 2.0,
        "to": 2.5,
        "slope_percent": -9.0
      },
      {
        "from": 2.5,
        "to": 3.0,
        "slope_percent": -8.0
      },
      {
        "from": 3.0,
        "to": 3.5,
        "slope_percent": 3.0
      },
      {
        "from": 3.5,
        "to": 4.0,
        "slope_percent": 9.0
      },
      {
        "from": 4.0,
        "to": 4.5,
        "slope_percent": 10.0
      },
      {
        "from": 4.5,
        "to": 5.0,
        "slope_percent": 6.0
      },
      {
        "from": 5.0,
        "to": 5.5,
        "slope_percent": -4.0
      },
      {
        "from": 5.5,
        "to": 6.0,
        "slope_percent": -10.0
      }
    ]
  },
  "vertical_exaggeration": 1.0,
  "horizontal_scale": "1:40 000",
  "vertical_scale": "1:40 000",
  "bottom": -1000.0,
  "outcrops": [
    {
      "unit": "t1",
      "from": 0.0,
      "to": 0.343,
      "width": 0.343
    },
    {
      "unit": "t2",
      "from": 0.343,
      "to": 1.099,
      "width": 0.755
    },
    {
      "unit": "t3",
      "from": 1.099,
      "to": 1.897,
      "width": 0.798
    },
    {
      "unit": "t4",
      "from": 1.897,
      "to": 3.897,
      "width": 2.0
    },
    {
      "unit": "t3",
      "from": 3.897,
      "to": 4.592,
      "width": 0.695
    },
    {
      "unit": "t2",
      "from": 4.592,
      "to": 5.597,
      "width": 1.004
    },
    {
      "unit": "t1",
      "from": 5.597,
      "to": 6.0,
      "width": 0.403
    }
  ],
  "contacts": [
    {
      "at": 0.35,
      "base_of": "t2",
      "elevation": 331.0,
      "dip": 35.0,
      "apparent_dip": 35.0,
      "dips_toward": "B",
      "source": "spec"
    },
    {
      "at": 1.1,
      "base_of": "t3",
      "elevation": 402.0,
      "dip": 30.0,
      "apparent_dip": 30.0,
      "dips_toward": "B",
      "source": "spec"
    },
    {
      "at": 1.9,
      "base_of": "t4",
      "elevation": 418.0,
      "dip": 25.0,
      "apparent_dip": 25.0,
      "dips_toward": "B",
      "source": "spec"
    },
    {
      "at": 3.9,
      "base_of": "t4",
      "elevation": 381.0,
      "dip": 30.0,
      "apparent_dip": 30.0,
      "dips_toward": "A",
      "source": "spec"
    },
    {
      "at": 4.6,
      "base_of": "t3",
      "elevation": 446.0,
      "dip": 40.0,
      "apparent_dip": 40.0,
      "dips_toward": "A",
      "source": "spec"
    },
    {
      "at": 5.6,
      "base_of": "t2",
      "elevation": 440.0,
      "dip": 30.0,
      "apparent_dip": 30.0,
      "dips_toward": "A",
      "source": "spec"
    }
  ],
  "thicknesses": [
    {
      "unit": "t2",
      "measured": 496.8,
      "given": null,
      "from_contacts": 2
    },
    {
      "unit": "t3",
      "measured": 407.0,
      "given": null,
      "from_contacts": 2
    }
  ],
  "units_in_section": [
    "t1",
    "t2",
    "t3",
    "t4"
  ]
}
```

</details>

<a id="cross_section-graben-normal-faults"></a>
### Graben normal faults

![cross_section / graben_normal_faults](cross_section/graben_normal_faults.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "A graben between two normal faults",
  "distance_unit": "m",
  "azimuth": 90,
  "profile": [
    [
      0,
      520
    ],
    [
      400,
      530
    ],
    [
      800,
      545
    ],
    [
      1200,
      520
    ],
    [
      1600,
      470
    ],
    [
      2000,
      450
    ],
    [
      2400,
      455
    ],
    [
      2800,
      490
    ],
    [
      3200,
      540
    ],
    [
      3600,
      560
    ],
    [
      4000,
      555
    ]
  ],
  "units": [
    {
      "name": "B",
      "lithology": "granite",
      "label": "Granite basement"
    },
    {
      "name": "S",
      "lithology": "sandstone",
      "label": "Sandstones",
      "thickness": 120
    },
    {
      "name": "C",
      "lithology": "claystone",
      "label": "Claystones",
      "thickness": 90
    },
    {
      "name": "L",
      "lithology": "limestone",
      "label": "Limestones",
      "thickness": 100
    },
    {
      "name": "Q",
      "lithology": "sand",
      "label": "Alluvium"
    }
  ],
  "contacts": [
    {
      "x": 300,
      "base_of": "L",
      "dip": 6,
      "dip_direction": 90
    },
    {
      "x": 3500,
      "base_of": "L",
      "dip": 6,
      "dip_direction": 90
    }
  ],
  "faults": [
    {
      "x": 1150,
      "dip": 65,
      "dip_direction": 90,
      "kind": "normal",
      "throw": 150,
      "label": "F1"
    },
    {
      "x": 2900,
      "dip": 65,
      "dip_direction": 270,
      "kind": "normal",
      "throw": 150,
      "label": "F2"
    }
  ],
  "wells": [
    {
      "x": 2000,
      "label": "Borehole S1"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 2,
  "level_name": "geological cross-section",
  "inputs": [
    "profile",
    "contacts",
    "faults"
  ],
  "missing": [
    "the line on a vector geological map ('line' and 'map'), to find the contacts automatically"
  ],
  "length": 4000.0,
  "distance_unit": "m",
  "length_m": 4000.0,
  "azimuth": 90.0,
  "direction": "W to E",
  "topography": {
    "points": 11,
    "min_elevation": 450.0,
    "min_at": 2000.0,
    "max_elevation": 560.0,
    "max_at": 3600.0,
    "relief": 110.0,
    "elevation_unit": "m",
    "start_elevation": 520.0,
    "end_elevation": 555.0,
    "true_length": 4010.003,
    "mean_slope_percent": 5.9,
    "overall_gradient_percent": 0.88,
    "steepest_slope_percent": 12.5,
    "steepest_slope_degrees": 7.1,
    "steepest_between": [
      1200.0,
      1600.0
    ],
    "total_climb": 135.0,
    "total_descent": 100.0,
    "segments": [
      {
        "from": 0.0,
        "to": 400.0,
        "slope_percent": 2.5
      },
      {
        "from": 400.0,
        "to": 800.0,
        "slope_percent": 3.8
      },
      {
        "from": 800.0,
        "to": 1200.0,
        "slope_percent": -6.2
      },
      {
        "from": 1200.0,
        "to": 1600.0,
        "slope_percent": -12.5
      },
      {
        "from": 1600.0,
        "to": 2000.0,
        "slope_percent": -5.0
      },
      {
        "from": 2000.0,
        "to": 2400.0,
        "slope_percent": 1.2
      },
      {
        "from": 2400.0,
        "to": 2800.0,
        "slope_percent": 8.8
      },
      {
        "from": 2800.0,
        "to": 3200.0,
        "slope_percent": 12.5
      },
      {
        "from": 3200.0,
        "to": 3600.0,
        "slope_percent": 5.0
      },
      {
        "from": 3600.0,
        "to": 4000.0,
        "slope_percent": -1.2
      }
    ]
  },
  "vertical_exaggeration": 1.0,
  "horizontal_scale": "1:25 000",
  "vertical_scale": "1:25 000",
  "bottom": -400.0,
  "outcrops": [
    {
      "unit": "C",
      "from": 0.0,
      "to": 297.568,
      "width": 297.568
    },
    {
      "unit": "L",
      "from": 297.568,
      "to": 1144.492,
      "width": 846.924
    },
    {
      "unit": "Q",
      "from": 1144.492,
      "to": 2895.565,
      "width": 1751.073
    },
    {
      "unit": "S",
      "from": 2895.565,
      "to": 3004.292,
      "width": 108.727
    },
    {
      "unit": "C",
      "from": 3004.292,
      "to": 3496.423,
      "width": 492.132
    },
    {
      "unit": "L",
      "from": 3496.423,
      "to": 4000.0,
      "width": 503.577
    }
  ],
  "contacts": [
    {
      "at": 300.0,
      "base_of": "L",
      "elevation": 527.5,
      "dip": 6.0,
      "apparent_dip": 6.0,
      "dips_toward": "A'",
      "source": "spec"
    },
    {
      "at": 3500.0,
      "base_of": "L",
      "elevation": 555.0,
      "dip": 6.0,
      "apparent_dip": 6.0,
      "dips_toward": "A'",
      "source": "spec"
    }
  ],
  "faults": [
    {
      "at": 1150.0,
      "kind": "normal",
      "dip": 65.0,
      "apparent_dip": 65.0,
      "dips_toward": "A'",
      "hanging_wall": "end side",
      "throw": 150.0,
      "downthrown_side": "end side"
    },
    {
      "at": 2900.0,
      "kind": "normal",
      "dip": 65.0,
      "apparent_dip": 65.0,
      "dips_toward": "A",
      "hanging_wall": "start side",
      "throw": 150.0,
      "downthrown_side": "start side"
    }
  ],
  "wells": [
    {
      "label": "Borehole S1",
      "at": 2000.0,
      "collar_elevation": 450.0,
      "tops": [
        {
          "depth": 150.6,
          "elevation": 299.4,
          "top_of": "L",
          "base_of": "Q"
        },
        {
          "depth": 251.2,
          "elevation": 198.8,
          "top_of": "C",
          "base_of": "L"
        },
        {
          "depth": 341.7,
          "elevation": 108.3,
          "top_of": "S",
          "base_of": "C"
        },
        {
          "depth": 462.3,
          "elevation": -12.3,
          "top_of": "B",
          "base_of": "S"
        }
      ]
    }
  ],
  "units_in_section": [
    "B",
    "S",
    "C",
    "L",
    "Q"
  ]
}
```

</details>

<a id="cross_section-section-from-map"></a>
### Section from map

![cross_section / section_from_map](cross_section/section_from_map.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Section A-A' from the DEM and the geological map",
  "location": "Synthetic map, UTM metres",
  "dem": {
    "grid": {
      "origin": [
        500025.0,
        449975.0
      ],
      "cell": 250.0,
      "values": [
        [
          604,
          641,
          673,
          699,
          715,
          721,
          715,
          698,
          672,
          639,
          602,
          565,
          531,
          504,
          487,
          481,
          486,
          503,
          530,
          563,
          600,
          637,
          670,
          697
        ],
        [
          607,
          643,
          676,
          702,
          718,
          724,
          719,
          703,
          678,
          646,
          609,
          572,
          537,
          509,
          491,
          484,
          489,
          506,
          532,
          566,
          603,
          639,
          673,
          699
        ],
        [
          609,
          646,
          679,
          705,
          721,
          728,
          724,
          710,
          687,
          656,
          620,
          582,
          545,
          515,
          495,
          487,
          492,
          509,
          535,
          568,
          605,
          642,
          675,
          702
        ],
        [
          612,
          648,
          681,
          707,
          725,
          733,
          731,
          720,
          700,
          673,
          638,
          598,
          559,
          525,
          502,
          492,
          496,
          512,
          538,
          571,
          608,
          644,
          678,
          704
        ],
        [
          614,
          651,
          684,
          711,
          729,
          739,
          741,
          735,
          721,
          697,
          664,
          622,
          578,
          539,
          511,
          498,
          499,
          515,
          540,
          573,
          610,
          647,
          680,
          707
        ],
        [
          617,
          653,
          687,
          714,
          734,
          747,
          753,
          755,
          748,
          731,
          699,
          655,
          604,
          557,
          522,
          505,
          504,
          518,
          543,
          576,
          613,
          649,
          683,
          709
        ],
        [
          619,
          656,
          690,
          717,
          739,
          755,
          769,
          778,
          782,
          772,
          743,
          694,
          636,
          579,
          536,
          513,
          509,
          521,
          546,
          578,
          615,
          652,
          685,
          712
        ],
        [
          622,
          659,
          692,
          721,
          745,
          765,
          785,
          804,
          818,
          816,
          789,
          737,
          670,
          603,
          551,
          521,
          514,
          524,
          548,
          581,
          618,
          654,
          688,
          714
        ],
        [
          624,
          661,
          695,
          725,
          750,
          774,
          800,
          828,
          851,
          856,
          832,
          776,
          701,
          624,
          564,
          529,
          518,
          528,
          551,
          583,
          620,
          657,
          690,
          717
        ],
        [
          627,
          664,
          698,
          728,
          754,
          781,
          811,
          845,
          874,
          885,
          862,
          804,
          723,
          640,
          574,
          535,
          522,
          531,
          554,
          586,
          623,
          659,
          693,
          719
        ],
        [
          629,
          666,
          700,
          730,
          757,
          784,
          816,
          852,
          883,
          895,
          873,
          814,
          731,
          647,
          579,
          539,
          525,
          533,
          556,
          589,
          625,
          662,
          695,
          722
        ],
        [
          632,
          669,
          703,
          733,
          759,
          785,
          814,
          847,
          876,
          886,
          863,
          805,
          725,
          643,
          578,
          540,
          527,
          536,
          559,
          591,
          628,
          664,
          698,
          724
        ],
        [
          634,
          671,
          705,
          734,
          759,
          783,
          807,
          834,
          855,
          859,
          835,
          780,
          706,
          631,
          572,
          538,
          528,
          538,
          561,
          593,
          630,
          667,
          700,
          727
        ],
        [
          637,
          674,
          707,
          736,
          759,
          779,
          797,
          815,
          826,
          823,
          796,
          744,
          678,
          613,
          563,
          535,
          528,
          539,
          563,
          596,
          633,
          669,
          703,
          729
        ],
        [
          639,
          676,
          709,
          737,
          758,
          774,
          786,
          794,
          795,
          784,
          754,
          706,
          649,
          595,
          554,
          531,
          528,
          541,
          566,
          598,
          635,
          672,
          705,
          732
        ],
        [
          642,
          678,
          712,
          739,
          758,
          770,
          776,
          776,
          768,
          749,
          717,
          673,
          624,
          579,
          545,
          529,
          528,
          543,
          568,
          601,
          638,
          674,
          708,
          734
        ],
        [
          644,
          681,
          714,
          740,
          759,
          768,
          769,
          762,
          747,
          722,
          688,
          647,
          604,
          566,
          539,
          527,
          529,
          544,
          570,
          603,
          640,
          677,
          710,
          737
        ],
        [
          647,
          683,
          716,
          742,
          760,
          767,
          765,
          753,
          733,
          704,
          669,
          630,
          591,
          558,
          536,
          527,
          530,
          546,
          573,
          606,
          643,
          679,
          713,
          739
        ],
        [
          649,
          686,
          719,
          745,
          761,
          767,
          763,
          749,
          725,
          694,
          658,
          620,
          584,
          554,
          535,
          527,
          532,
          549,
          575,
          608,
          645,
          682,
          715,
          742
        ],
        [
          652,
          688,
          721,
          747,
          763,
          769,
          763,
          747,
          722,
          689,
          653,
          615,
          581,
          553,
          535,
          529,
          534,
          551,
          577,
          611,
          648,
          684,
          718,
          744
        ]
      ]
    }
  },
  "line": {
    "start": [
      500200,
      447500
    ],
    "end": [
      505800,
      447500
    ]
  },
  "map": {
    "features": {
      "type": "FeatureCollection",
      "features": [
        {
          "type": "Feature",
          "properties": {
            "CODE": "Gn"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  500000,
                  445000
                ],
                [
                  501300,
                  445000
                ],
                [
                  501300,
                  450000
                ],
                [
                  500000,
                  450000
                ],
                [
                  500000,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Sst"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  501300,
                  445000
                ],
                [
                  502100,
                  445000
                ],
                [
                  502100,
                  450000
                ],
                [
                  501300,
                  450000
                ],
                [
                  501300,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Mrl"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  502100,
                  445000
                ],
                [
                  502900,
                  445000
                ],
                [
                  502900,
                  450000
                ],
                [
                  502100,
                  450000
                ],
                [
                  502100,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Lst"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  502900,
                  445000
                ],
                [
                  503600,
                  445000
                ],
                [
                  503600,
                  450000
                ],
                [
                  502900,
                  450000
                ],
                [
                  502900,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Mrl"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  503600,
                  445000
                ],
                [
                  504300,
                  445000
                ],
                [
                  504300,
                  450000
                ],
                [
                  503600,
                  450000
                ],
                [
                  503600,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Sst"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  504300,
                  445000
                ],
                [
                  505200,
                  445000
                ],
                [
                  505200,
                  450000
                ],
                [
                  504300,
                  450000
                ],
                [
                  504300,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Gn"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  505200,
                  445000
                ],
                [
                  506000,
                  445000
                ],
                [
                  506000,
                  450000
                ],
                [
                  505200,
                  450000
                ],
                [
                  505200,
                  445000
                ]
              ]
            ]
          }
        }
      ]
    },
    "measurements": [
      {
        "x": 501250,
        "y": 447600,
        "dip": 35,
        "dip_direction": 90
      },
      {
        "x": 502150,
        "y": 447400,
        "dip": 30,
        "dip_direction": 95
      },
      {
        "x": 502950,
        "y": 447500,
        "dip": 25,
        "dip_direction": 90
      },
      {
        "x": 503650,
        "y": 447500,
        "dip": 25,
        "dip_direction": 270
      },
      {
        "x": 504250,
        "y": 447600,
        "dip": 30,
        "dip_direction": 265
      },
      {
        "x": 505150,
        "y": 447500,
        "dip": 40,
        "dip_direction": 270
      }
    ],
    "faults": {
      "type": "FeatureCollection",
      "features": [
        {
          "type": "Feature",
          "properties": {
            "dip": 70,
            "dip_direction": 90,
            "kind": "reverse"
          },
          "geometry": {
            "type": "LineString",
            "coordinates": [
              [
                504800,
                445000
              ],
              [
                504800,
                450000
              ]
            ]
          }
        }
      ]
    }
  },
  "units": [
    {
      "name": "Gn",
      "lithology": "gneiss",
      "label": "Basement gneiss",
      "age": "Precambrian"
    },
    {
      "name": "Sst",
      "lithology": "sandstone",
      "age": "Cretaceous"
    },
    {
      "name": "Mrl",
      "lithology": "marl",
      "thickness": 200,
      "age": "Cretaceous"
    },
    {
      "name": "Lst",
      "lithology": "limestone",
      "age": "Paleocene"
    }
  ],
  "distance_unit": "km",
  "wells": [
    {
      "x": 2.8,
      "label": "BH1"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 3,
  "level_name": "geological cross-section from a map",
  "inputs": [
    "dem",
    "map"
  ],
  "missing": [],
  "length": 5.6,
  "distance_unit": "km",
  "length_m": 5600.0,
  "azimuth": 90.0,
  "direction": "W to E",
  "topography": {
    "points": 300,
    "min_elevation": 524.9,
    "min_at": 3.821,
    "max_elevation": 893.7,
    "max_at": 2.079,
    "relief": 368.7,
    "elevation_unit": "m",
    "start_elevation": 654.7,
    "end_elevation": 721.7,
    "true_length": 5.674,
    "mean_slope_percent": 14.4,
    "overall_gradient_percent": 1.2,
    "steepest_slope_percent": 33.6,
    "steepest_slope_degrees": 18.6,
    "steepest_between": [
      2.922,
      2.94
    ],
    "total_climb": 435.7,
    "total_descent": 368.7
  },
  "vertical_exaggeration": 1.0,
  "horizontal_scale": "1:40 000",
  "vertical_scale": "1:40 000",
  "bottom": -750.0,
  "outcrops": [
    {
      "unit": "Gn",
      "from": 0.0,
      "to": 1.1,
      "width": 1.1
    },
    {
      "unit": "Sst",
      "from": 1.1,
      "to": 1.9,
      "width": 0.8
    },
    {
      "unit": "Mrl",
      "from": 1.9,
      "to": 2.7,
      "width": 0.8
    },
    {
      "unit": "Lst",
      "from": 2.7,
      "to": 3.4,
      "width": 0.7
    },
    {
      "unit": "Mrl",
      "from": 3.4,
      "to": 4.1,
      "width": 0.7
    },
    {
      "unit": "Sst",
      "from": 4.1,
      "to": 5.0,
      "width": 0.9
    },
    {
      "unit": "Gn",
      "from": 5.0,
      "to": 5.6,
      "width": 0.6
    }
  ],
  "contacts": [
    {
      "at": 1.1,
      "base_of": "Sst",
      "elevation": 786.9,
      "dip": 35.0,
      "apparent_dip": 35.0,
      "dips_toward": "A'",
      "source": "map"
    },
    {
      "at": 1.9,
      "base_of": "Mrl",
      "elevation": 885.7,
      "dip": 30.0,
      "apparent_dip": 29.9,
      "dips_toward": "A'",
      "source": "map"
    },
    {
      "at": 2.7,
      "base_of": "Lst",
      "elevation": 771.6,
      "dip": 25.0,
      "apparent_dip": 25.0,
      "dips_toward": "A'",
      "source": "map"
    },
    {
      "at": 3.4,
      "base_of": "Lst",
      "elevation": 566.5,
      "dip": 25.0,
      "apparent_dip": 25.0,
      "dips_toward": "A",
      "source": "map"
    },
    {
      "at": 4.1,
      "base_of": "Mrl",
      "elevation": 535.1,
      "dip": 30.0,
      "apparent_dip": 29.9,
      "dips_toward": "A",
      "source": "map"
    },
    {
      "at": 5.0,
      "base_of": "Sst",
      "elevation": 650.6,
      "dip": 40.0,
      "apparent_dip": 40.0,
      "dips_toward": "A",
      "source": "map"
    }
  ],
  "faults": [
    {
      "at": 4.6,
      "kind": "reverse",
      "dip": 70.0,
      "apparent_dip": 70.0,
      "dips_toward": "A'",
      "hanging_wall": "end side",
      "throw": 51.2,
      "downthrown_side": "start side"
    }
  ],
  "wells": [
    {
      "label": "BH1",
      "at": 2.8,
      "collar_elevation": 738.5,
      "tops": [
        {
          "depth": 18.2,
          "elevation": 720.3,
          "top_of": "Mrl",
          "base_of": "Lst"
        },
        {
          "depth": 286.7,
          "elevation": 451.8,
          "top_of": "Sst",
          "base_of": "Mrl"
        },
        {
          "depth": 845.6,
          "elevation": -107.1,
          "top_of": "Gn",
          "base_of": "Sst"
        }
      ]
    }
  ],
  "thicknesses": [
    {
      "unit": "Sst",
      "measured": 484.7,
      "given": null,
      "from_contacts": 2
    },
    {
      "unit": "Mrl",
      "measured": 243.9,
      "given": 200.0,
      "from_contacts": 2
    }
  ],
  "units_in_section": [
    "Gn",
    "Sst",
    "Mrl",
    "Lst"
  ]
}
```

</details>

<a id="cross_section-statement-draw-section"></a>
### Statement draw section

![cross_section / statement_draw_section](cross_section/statement_draw_section.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Draw the cross-section along A-A'",
  "location": "Synthetic map, UTM metres",
  "dem": {
    "grid": {
      "origin": [
        500025.0,
        449975.0
      ],
      "cell": 250.0,
      "values": [
        [
          604,
          641,
          673,
          699,
          715,
          721,
          715,
          698,
          672,
          639,
          602,
          565,
          531,
          504,
          487,
          481,
          486,
          503,
          530,
          563,
          600,
          637,
          670,
          697
        ],
        [
          607,
          643,
          676,
          702,
          718,
          724,
          719,
          703,
          678,
          646,
          609,
          572,
          537,
          509,
          491,
          484,
          489,
          506,
          532,
          566,
          603,
          639,
          673,
          699
        ],
        [
          609,
          646,
          679,
          705,
          721,
          728,
          724,
          710,
          687,
          656,
          620,
          582,
          545,
          515,
          495,
          487,
          492,
          509,
          535,
          568,
          605,
          642,
          675,
          702
        ],
        [
          612,
          648,
          681,
          707,
          725,
          733,
          731,
          720,
          700,
          673,
          638,
          598,
          559,
          525,
          502,
          492,
          496,
          512,
          538,
          571,
          608,
          644,
          678,
          704
        ],
        [
          614,
          651,
          684,
          711,
          729,
          739,
          741,
          735,
          721,
          697,
          664,
          622,
          578,
          539,
          511,
          498,
          499,
          515,
          540,
          573,
          610,
          647,
          680,
          707
        ],
        [
          617,
          653,
          687,
          714,
          734,
          747,
          753,
          755,
          748,
          731,
          699,
          655,
          604,
          557,
          522,
          505,
          504,
          518,
          543,
          576,
          613,
          649,
          683,
          709
        ],
        [
          619,
          656,
          690,
          717,
          739,
          755,
          769,
          778,
          782,
          772,
          743,
          694,
          636,
          579,
          536,
          513,
          509,
          521,
          546,
          578,
          615,
          652,
          685,
          712
        ],
        [
          622,
          659,
          692,
          721,
          745,
          765,
          785,
          804,
          818,
          816,
          789,
          737,
          670,
          603,
          551,
          521,
          514,
          524,
          548,
          581,
          618,
          654,
          688,
          714
        ],
        [
          624,
          661,
          695,
          725,
          750,
          774,
          800,
          828,
          851,
          856,
          832,
          776,
          701,
          624,
          564,
          529,
          518,
          528,
          551,
          583,
          620,
          657,
          690,
          717
        ],
        [
          627,
          664,
          698,
          728,
          754,
          781,
          811,
          845,
          874,
          885,
          862,
          804,
          723,
          640,
          574,
          535,
          522,
          531,
          554,
          586,
          623,
          659,
          693,
          719
        ],
        [
          629,
          666,
          700,
          730,
          757,
          784,
          816,
          852,
          883,
          895,
          873,
          814,
          731,
          647,
          579,
          539,
          525,
          533,
          556,
          589,
          625,
          662,
          695,
          722
        ],
        [
          632,
          669,
          703,
          733,
          759,
          785,
          814,
          847,
          876,
          886,
          863,
          805,
          725,
          643,
          578,
          540,
          527,
          536,
          559,
          591,
          628,
          664,
          698,
          724
        ],
        [
          634,
          671,
          705,
          734,
          759,
          783,
          807,
          834,
          855,
          859,
          835,
          780,
          706,
          631,
          572,
          538,
          528,
          538,
          561,
          593,
          630,
          667,
          700,
          727
        ],
        [
          637,
          674,
          707,
          736,
          759,
          779,
          797,
          815,
          826,
          823,
          796,
          744,
          678,
          613,
          563,
          535,
          528,
          539,
          563,
          596,
          633,
          669,
          703,
          729
        ],
        [
          639,
          676,
          709,
          737,
          758,
          774,
          786,
          794,
          795,
          784,
          754,
          706,
          649,
          595,
          554,
          531,
          528,
          541,
          566,
          598,
          635,
          672,
          705,
          732
        ],
        [
          642,
          678,
          712,
          739,
          758,
          770,
          776,
          776,
          768,
          749,
          717,
          673,
          624,
          579,
          545,
          529,
          528,
          543,
          568,
          601,
          638,
          674,
          708,
          734
        ],
        [
          644,
          681,
          714,
          740,
          759,
          768,
          769,
          762,
          747,
          722,
          688,
          647,
          604,
          566,
          539,
          527,
          529,
          544,
          570,
          603,
          640,
          677,
          710,
          737
        ],
        [
          647,
          683,
          716,
          742,
          760,
          767,
          765,
          753,
          733,
          704,
          669,
          630,
          591,
          558,
          536,
          527,
          530,
          546,
          573,
          606,
          643,
          679,
          713,
          739
        ],
        [
          649,
          686,
          719,
          745,
          761,
          767,
          763,
          749,
          725,
          694,
          658,
          620,
          584,
          554,
          535,
          527,
          532,
          549,
          575,
          608,
          645,
          682,
          715,
          742
        ],
        [
          652,
          688,
          721,
          747,
          763,
          769,
          763,
          747,
          722,
          689,
          653,
          615,
          581,
          553,
          535,
          529,
          534,
          551,
          577,
          611,
          648,
          684,
          718,
          744
        ]
      ]
    }
  },
  "line": {
    "start": [
      500200,
      447500
    ],
    "end": [
      505800,
      447500
    ]
  },
  "map": {
    "features": {
      "type": "FeatureCollection",
      "features": [
        {
          "type": "Feature",
          "properties": {
            "CODE": "Gn"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  500000,
                  445000
                ],
                [
                  501300,
                  445000
                ],
                [
                  501300,
                  450000
                ],
                [
                  500000,
                  450000
                ],
                [
                  500000,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Sst"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  501300,
                  445000
                ],
                [
                  502100,
                  445000
                ],
                [
                  502100,
                  450000
                ],
                [
                  501300,
                  450000
                ],
                [
                  501300,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Mrl"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  502100,
                  445000
                ],
                [
                  502900,
                  445000
                ],
                [
                  502900,
                  450000
                ],
                [
                  502100,
                  450000
                ],
                [
                  502100,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Lst"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  502900,
                  445000
                ],
                [
                  503600,
                  445000
                ],
                [
                  503600,
                  450000
                ],
                [
                  502900,
                  450000
                ],
                [
                  502900,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Mrl"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  503600,
                  445000
                ],
                [
                  504300,
                  445000
                ],
                [
                  504300,
                  450000
                ],
                [
                  503600,
                  450000
                ],
                [
                  503600,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Sst"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  504300,
                  445000
                ],
                [
                  505200,
                  445000
                ],
                [
                  505200,
                  450000
                ],
                [
                  504300,
                  450000
                ],
                [
                  504300,
                  445000
                ]
              ]
            ]
          }
        },
        {
          "type": "Feature",
          "properties": {
            "CODE": "Gn"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [
                  505200,
                  445000
                ],
                [
                  506000,
                  445000
                ],
                [
                  506000,
                  450000
                ],
                [
                  505200,
                  450000
                ],
                [
                  505200,
                  445000
                ]
              ]
            ]
          }
        }
      ]
    },
    "measurements": [
      {
        "x": 501250,
        "y": 447600,
        "dip": 35,
        "dip_direction": 90
      },
      {
        "x": 502150,
        "y": 447400,
        "dip": 30,
        "dip_direction": 95
      },
      {
        "x": 502950,
        "y": 447500,
        "dip": 25,
        "dip_direction": 90
      },
      {
        "x": 503650,
        "y": 447500,
        "dip": 25,
        "dip_direction": 270
      },
      {
        "x": 504250,
        "y": 447600,
        "dip": 30,
        "dip_direction": 265
      },
      {
        "x": 505150,
        "y": 447500,
        "dip": 40,
        "dip_direction": 270
      }
    ],
    "faults": {
      "type": "FeatureCollection",
      "features": [
        {
          "type": "Feature",
          "properties": {
            "dip": 70,
            "dip_direction": 90,
            "kind": "reverse"
          },
          "geometry": {
            "type": "LineString",
            "coordinates": [
              [
                504800,
                445000
              ],
              [
                504800,
                450000
              ]
            ]
          }
        }
      ]
    }
  },
  "units": [
    {
      "name": "Gn",
      "lithology": "gneiss",
      "label": "Basement gneiss",
      "age": "Precambrian"
    },
    {
      "name": "Sst",
      "lithology": "sandstone",
      "age": "Cretaceous"
    },
    {
      "name": "Mrl",
      "lithology": "marl",
      "thickness": 200,
      "age": "Cretaceous"
    },
    {
      "name": "Lst",
      "lithology": "limestone",
      "age": "Paleocene"
    }
  ],
  "distance_unit": "km",
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 3,
  "level_name": "geological cross-section from a map",
  "inputs": [
    "dem",
    "map"
  ],
  "missing": [],
  "length": 5.6,
  "distance_unit": "km",
  "length_m": 5600.0,
  "azimuth": 90.0,
  "direction": "W to E",
  "topography": {
    "points": 300,
    "min_elevation": 524.9,
    "min_at": 3.821,
    "max_elevation": 893.7,
    "max_at": 2.079,
    "relief": 368.7,
    "elevation_unit": "m",
    "start_elevation": 654.7,
    "end_elevation": 721.7,
    "true_length": 5.674,
    "mean_slope_percent": 14.4,
    "overall_gradient_percent": 1.2,
    "steepest_slope_percent": 33.6,
    "steepest_slope_degrees": 18.6,
    "steepest_between": [
      2.922,
      2.94
    ],
    "total_climb": 435.7,
    "total_descent": 368.7
  },
  "vertical_exaggeration": 1.0,
  "horizontal_scale": "1:40 000",
  "vertical_scale": "1:40 000",
  "bottom": -750.0,
  "outcrops": [
    {
      "unit": "Gn",
      "from": 0.0,
      "to": 1.1,
      "width": 1.1
    },
    {
      "unit": "Sst",
      "from": 1.1,
      "to": 1.9,
      "width": 0.8
    },
    {
      "unit": "Mrl",
      "from": 1.9,
      "to": 2.7,
      "width": 0.8
    },
    {
      "unit": "Lst",
      "from": 2.7,
      "to": 3.4,
      "width": 0.7
    },
    {
      "unit": "Mrl",
      "from": 3.4,
      "to": 4.1,
      "width": 0.7
    },
    {
      "unit": "Sst",
      "from": 4.1,
      "to": 5.0,
      "width": 0.9
    },
    {
      "unit": "Gn",
      "from": 5.0,
      "to": 5.6,
      "width": 0.6
    }
  ],
  "contacts": [
    {
      "at": 1.1,
      "base_of": "Sst",
      "elevation": 786.9,
      "dip": 35.0,
      "apparent_dip": 35.0,
      "dips_toward": "A'",
      "source": "map"
    },
    {
      "at": 1.9,
      "base_of": "Mrl",
      "elevation": 885.7,
      "dip": 30.0,
      "apparent_dip": 29.9,
      "dips_toward": "A'",
      "source": "map"
    },
    {
      "at": 2.7,
      "base_of": "Lst",
      "elevation": 771.6,
      "dip": 25.0,
      "apparent_dip": 25.0,
      "dips_toward": "A'",
      "source": "map"
    },
    {
      "at": 3.4,
      "base_of": "Lst",
      "elevation": 566.5,
      "dip": 25.0,
      "apparent_dip": 25.0,
      "dips_toward": "A",
      "source": "map"
    },
    {
      "at": 4.1,
      "base_of": "Mrl",
      "elevation": 535.1,
      "dip": 30.0,
      "apparent_dip": 29.9,
      "dips_toward": "A",
      "source": "map"
    },
    {
      "at": 5.0,
      "base_of": "Sst",
      "elevation": 650.6,
      "dip": 40.0,
      "apparent_dip": 40.0,
      "dips_toward": "A",
      "source": "map"
    }
  ],
  "faults": [
    {
      "at": 4.6,
      "kind": "reverse",
      "dip": 70.0,
      "apparent_dip": 70.0,
      "dips_toward": "A'",
      "hanging_wall": "end side",
      "throw": 51.2,
      "downthrown_side": "start side"
    }
  ],
  "thicknesses": [
    {
      "unit": "Sst",
      "measured": 484.7,
      "given": null,
      "from_contacts": 2
    },
    {
      "unit": "Mrl",
      "measured": 243.9,
      "given": 200.0,
      "from_contacts": 2
    }
  ],
  "units_in_section": [
    "Gn",
    "Sst",
    "Mrl",
    "Lst"
  ]
}
```

</details>

<a id="cross_section-topographic-profile-map"></a>
### Topographic profile map

![cross_section / topographic_profile_map](cross_section/topographic_profile_map.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Topographic profile A-A'",
  "distance_unit": "map_cm",
  "map_scale": 50000,
  "azimuth": 120,
  "profile": [
    [
      0,
      620
    ],
    [
      0.6,
      640
    ],
    [
      1.2,
      680
    ],
    [
      1.7,
      720,
      "Signal"
    ],
    [
      2.3,
      700
    ],
    [
      2.9,
      660
    ],
    [
      3.4,
      640
    ],
    [
      3.9,
      600
    ],
    [
      4.6,
      580
    ],
    [
      5.2,
      600
    ],
    [
      5.9,
      640
    ],
    [
      6.5,
      700
    ],
    [
      7.0,
      760
    ],
    [
      7.4,
      800
    ],
    [
      8.0,
      760
    ],
    [
      8.7,
      700
    ],
    [
      9.3,
      660
    ],
    [
      10.0,
      640
    ]
  ],
  "places": [
    {
      "x": 4.6,
      "label": "River Nkam",
      "kind": "river"
    },
    {
      "x": 7.4,
      "label": "Hill 800",
      "kind": "summit"
    },
    {
      "x": 2.9,
      "label": "Village",
      "kind": "village"
    }
  ],
  "show": {
    "slopes": true,
    "points": true
  },
  "location": "Map at 1:50 000"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 1,
  "level_name": "topographic profile",
  "inputs": [
    "profile"
  ],
  "missing": [
    "the contacts crossed by the line with their dips ('units' and 'contacts'), or a geological map ('map') with dip measurements, to draw the geological section"
  ],
  "length": 10.0,
  "distance_unit": "cm on the map",
  "length_m": 5000.0,
  "azimuth": 120.0,
  "direction": "WNW to ESE",
  "topography": {
    "points": 18,
    "min_elevation": 580.0,
    "min_at": 4.6,
    "max_elevation": 800.0,
    "max_at": 7.4,
    "relief": 220.0,
    "elevation_unit": "m",
    "start_elevation": 620.0,
    "end_elevation": 640.0,
    "true_length": 10.091,
    "mean_slope_percent": 12.4,
    "overall_gradient_percent": 0.4,
    "steepest_slope_percent": 24.0,
    "steepest_slope_degrees": 13.5,
    "steepest_between": [
      6.5,
      7.0
    ],
    "total_climb": 320.0,
    "total_descent": 300.0,
    "segments": [
      {
        "from": 0.0,
        "to": 0.6,
        "slope_percent": 6.7
      },
      {
        "from": 0.6,
        "to": 1.2,
        "slope_percent": 13.3
      },
      {
        "from": 1.2,
        "to": 1.7,
        "slope_percent": 16.0
      },
      {
        "from": 1.7,
        "to": 2.3,
        "slope_percent": -6.7
      },
      {
        "from": 2.3,
        "to": 2.9,
        "slope_percent": -13.3
      },
      {
        "from": 2.9,
        "to": 3.4,
        "slope_percent": -8.0
      },
      {
        "from": 3.4,
        "to": 3.9,
        "slope_percent": -16.0
      },
      {
        "from": 3.9,
        "to": 4.6,
        "slope_percent": -5.7
      },
      {
        "from": 4.6,
        "to": 5.2,
        "slope_percent": 6.7
      },
      {
        "from": 5.2,
        "to": 5.9,
        "slope_percent": 11.4
      },
      {
        "from": 5.9,
        "to": 6.5,
        "slope_percent": 20.0
      },
      {
        "from": 6.5,
        "to": 7.0,
        "slope_percent": 24.0
      },
      {
        "from": 7.0,
        "to": 7.4,
        "slope_percent": 20.0
      },
      {
        "from": 7.4,
        "to": 8.0,
        "slope_percent": -13.3
      },
      {
        "from": 8.0,
        "to": 8.7,
        "slope_percent": -17.1
      },
      {
        "from": 8.7,
        "to": 9.3,
        "slope_percent": -13.3
      },
      {
        "from": 9.3,
        "to": 10.0,
        "slope_percent": -5.7
      }
    ]
  },
  "vertical_exaggeration": 5.0,
  "horizontal_scale": "1:50 000",
  "vertical_scale": "1:10 000",
  "bottom": 500.0
}
```

</details>

<a id="cross_section-topographic-profile-statement"></a>
### Topographic profile statement

![cross_section / topographic_profile_statement](cross_section/topographic_profile_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Draw the topographic profile A-A'",
  "distance_unit": "map_cm",
  "map_scale": 50000,
  "azimuth": 120,
  "profile": [
    [
      0,
      620
    ],
    [
      0.6,
      640
    ],
    [
      1.2,
      680
    ],
    [
      1.7,
      720,
      "Signal"
    ],
    [
      2.3,
      700
    ],
    [
      2.9,
      660
    ],
    [
      3.4,
      640
    ],
    [
      3.9,
      600
    ],
    [
      4.6,
      580
    ],
    [
      5.2,
      600
    ],
    [
      5.9,
      640
    ],
    [
      6.5,
      700
    ],
    [
      7.0,
      760
    ],
    [
      7.4,
      800
    ],
    [
      8.0,
      760
    ],
    [
      8.7,
      700
    ],
    [
      9.3,
      660
    ],
    [
      10.0,
      640
    ]
  ],
  "places": [
    {
      "x": 4.6,
      "label": "River Nkam",
      "kind": "river"
    },
    {
      "x": 7.4,
      "label": "Hill 800",
      "kind": "summit"
    },
    {
      "x": 2.9,
      "label": "Village",
      "kind": "village"
    }
  ],
  "show": {
    "slopes": true,
    "points": true
  },
  "location": "Map at 1:50 000",
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 1,
  "level_name": "topographic profile",
  "inputs": [
    "profile"
  ],
  "missing": [
    "the contacts crossed by the line with their dips ('units' and 'contacts'), or a geological map ('map') with dip measurements, to draw the geological section"
  ],
  "length": 10.0,
  "distance_unit": "cm on the map",
  "length_m": 5000.0,
  "azimuth": 120.0,
  "direction": "WNW to ESE",
  "topography": {
    "points": 18,
    "min_elevation": 580.0,
    "min_at": 4.6,
    "max_elevation": 800.0,
    "max_at": 7.4,
    "relief": 220.0,
    "elevation_unit": "m",
    "start_elevation": 620.0,
    "end_elevation": 640.0,
    "true_length": 10.091,
    "mean_slope_percent": 12.4,
    "overall_gradient_percent": 0.4,
    "steepest_slope_percent": 24.0,
    "steepest_slope_degrees": 13.5,
    "steepest_between": [
      6.5,
      7.0
    ],
    "total_climb": 320.0,
    "total_descent": 300.0,
    "segments": [
      {
        "from": 0.0,
        "to": 0.6,
        "slope_percent": 6.7
      },
      {
        "from": 0.6,
        "to": 1.2,
        "slope_percent": 13.3
      },
      {
        "from": 1.2,
        "to": 1.7,
        "slope_percent": 16.0
      },
      {
        "from": 1.7,
        "to": 2.3,
        "slope_percent": -6.7
      },
      {
        "from": 2.3,
        "to": 2.9,
        "slope_percent": -13.3
      },
      {
        "from": 2.9,
        "to": 3.4,
        "slope_percent": -8.0
      },
      {
        "from": 3.4,
        "to": 3.9,
        "slope_percent": -16.0
      },
      {
        "from": 3.9,
        "to": 4.6,
        "slope_percent": -5.7
      },
      {
        "from": 4.6,
        "to": 5.2,
        "slope_percent": 6.7
      },
      {
        "from": 5.2,
        "to": 5.9,
        "slope_percent": 11.4
      },
      {
        "from": 5.9,
        "to": 6.5,
        "slope_percent": 20.0
      },
      {
        "from": 6.5,
        "to": 7.0,
        "slope_percent": 24.0
      },
      {
        "from": 7.0,
        "to": 7.4,
        "slope_percent": 20.0
      },
      {
        "from": 7.4,
        "to": 8.0,
        "slope_percent": -13.3
      },
      {
        "from": 8.0,
        "to": 8.7,
        "slope_percent": -17.1
      },
      {
        "from": 8.7,
        "to": 9.3,
        "slope_percent": -13.3
      },
      {
        "from": 9.3,
        "to": 10.0,
        "slope_percent": -5.7
      }
    ]
  },
  "vertical_exaggeration": 5.0,
  "horizontal_scale": "1:50 000",
  "vertical_scale": "1:10 000",
  "bottom": 500.0
}
```

</details>

<a id="cross_section-unconformity-pluton-dyke"></a>
### Unconformity pluton dyke

![cross_section / unconformity_pluton_dyke](cross_section/unconformity_pluton_dyke.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Angular unconformity, pluton and dyke",
  "distance_unit": "km",
  "azimuth": "N60E",
  "profile": [
    [
      0,
      820
    ],
    [
      0.5,
      860
    ],
    [
      1.0,
      930
    ],
    [
      1.5,
      1010
    ],
    [
      2.0,
      1060
    ],
    [
      2.5,
      1040
    ],
    [
      3.0,
      980
    ],
    [
      3.5,
      960
    ],
    [
      4.0,
      990
    ],
    [
      4.5,
      1050
    ],
    [
      5.0,
      1080
    ]
  ],
  "units": [
    {
      "name": "P1",
      "lithology": "schist",
      "label": "Micaschists",
      "age": "Precambrian"
    },
    {
      "name": "P2",
      "lithology": "quartzite",
      "label": "Quartzites",
      "age": "Cambrian"
    },
    {
      "name": "P3",
      "lithology": "slate",
      "label": "Slates",
      "age": "Ordovician"
    },
    {
      "name": "K1",
      "lithology": "conglomerate",
      "label": "Basal conglomerate",
      "age": "Cretaceous",
      "unconformity": true,
      "thickness": 40
    },
    {
      "name": "K2",
      "lithology": "sandstone",
      "label": "Sandstones",
      "age": "Cretaceous"
    },
    {
      "name": "G",
      "lithology": "granite",
      "label": "Granite pluton"
    },
    {
      "name": "D",
      "lithology": "basalt",
      "label": "Dolerite dyke"
    }
  ],
  "contacts": [
    {
      "x": 0.6,
      "base_of": "P3",
      "dip": 50,
      "dip_direction": 240
    },
    {
      "x": 1.2,
      "base_of": "P2",
      "dip": 50,
      "dip_direction": 240
    },
    {
      "x": 1.85,
      "base_of": "K2",
      "dip": 3,
      "dip_direction": 60
    },
    {
      "x": 4.3,
      "base_of": "K2",
      "dip": 3,
      "dip_direction": 60
    }
  ],
  "bodies": [
    {
      "unit": "G",
      "points": [
        [
          2.8,
          500
        ],
        [
          3.1,
          650
        ],
        [
          3.5,
          760
        ],
        [
          3.9,
          800
        ],
        [
          4.3,
          700
        ],
        [
          4.6,
          560
        ],
        [
          4.8,
          450
        ],
        [
          2.7,
          450
        ]
      ]
    }
  ],
  "dykes": [
    {
      "x": 1.0,
      "width": 0.04,
      "unit": "D",
      "dip": 80,
      "dip_direction": 60
    }
  ],
  "wells": [
    {
      "x": 3.2,
      "label": "W1",
      "depth": 600
    }
  ],
  "bottom": 400
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "level": 2,
  "level_name": "geological cross-section",
  "inputs": [
    "profile",
    "contacts"
  ],
  "missing": [
    "the line on a vector geological map ('line' and 'map'), to find the contacts automatically"
  ],
  "length": 5.0,
  "distance_unit": "km",
  "length_m": 5000.0,
  "azimuth": 60.0,
  "direction": "WSW to ENE",
  "topography": {
    "points": 11,
    "min_elevation": 820.0,
    "min_at": 0.0,
    "max_elevation": 1080.0,
    "max_at": 5.0,
    "relief": 260.0,
    "elevation_unit": "m",
    "start_elevation": 820.0,
    "end_elevation": 1080.0,
    "true_length": 5.025,
    "mean_slope_percent": 9.2,
    "overall_gradient_percent": 5.2,
    "steepest_slope_percent": 16.0,
    "steepest_slope_degrees": 9.1,
    "steepest_between": [
      1.0,
      1.5
    ],
    "total_climb": 360.0,
    "total_descent": 100.0,
    "segments": [
      {
        "from": 0.0,
        "to": 0.5,
        "slope_percent": 8.0
      },
      {
        "from": 0.5,
        "to": 1.0,
        "slope_percent": 14.0
      },
      {
        "from": 1.0,
        "to": 1.5,
        "slope_percent": 16.0
      },
      {
        "from": 1.5,
        "to": 2.0,
        "slope_percent": 10.0
      },
      {
        "from": 2.0,
        "to": 2.5,
        "slope_percent": -4.0
      },
      {
        "from": 2.5,
        "to": 3.0,
        "slope_percent": -12.0
      },
      {
        "from": 3.0,
        "to": 3.5,
        "slope_percent": -4.0
      },
      {
        "from": 3.5,
        "to": 4.0,
        "slope_percent": 6.0
      },
      {
        "from": 4.0,
        "to": 4.5,
        "slope_percent": 12.0
      },
      {
        "from": 4.5,
        "to": 5.0,
        "slope_percent": 6.0
      }
    ]
  },
  "vertical_exaggeration": 2.0,
  "horizontal_scale": "1:40 000",
  "vertical_scale": "1:20 000",
  "bottom": 400.0,
  "outcrops": [
    {
      "unit": "P3",
      "from": 0.0,
      "to": 0.594,
      "width": 0.594
    },
    {
      "unit": "P2",
      "from": 0.594,
      "to": 1.195,
      "width": 0.601
    },
    {
      "unit": "P1",
      "from": 1.195,
      "to": 1.581,
      "width": 0.386
    },
    {
      "unit": "K1",
      "from": 1.581,
      "to": 1.845,
      "width": 0.265
    },
    {
      "unit": "K2",
      "from": 1.845,
      "to": 2.582,
      "width": 0.737
    },
    {
      "unit": "K1",
      "from": 2.582,
      "to": 2.89,
      "width": 0.308
    },
    {
      "unit": "P1",
      "from": 2.89,
      "to": 4.049,
      "width": 1.159
    },
    {
      "unit": "K1",
      "from": 4.049,
      "to": 4.299,
      "width": 0.25
    },
    {
      "unit": "K2",
      "from": 4.299,
      "to": 5.0,
      "width": 0.701
    }
  ],
  "contacts": [
    {
      "at": 0.6,
      "base_of": "P3",
      "elevation": 874.0,
      "dip": 50.0,
      "apparent_dip": 50.0,
      "dips_toward": "A",
      "source": "spec"
    },
    {
      "at": 1.2,
      "base_of": "P2",
      "elevation": 962.0,
      "dip": 50.0,
      "apparent_dip": 50.0,
      "dips_toward": "A",
      "source": "spec"
    },
    {
      "at": 1.85,
      "base_of": "K2",
      "elevation": 1045.0,
      "dip": 3.0,
      "apparent_dip": 3.0,
      "dips_toward": "A'",
      "source": "spec"
    },
    {
      "at": 4.3,
      "base_of": "K2",
      "elevation": 1026.0,
      "dip": 3.0,
      "apparent_dip": 3.0,
      "dips_toward": "A'",
      "source": "spec"
    }
  ],
  "wells": [
    {
      "label": "W1",
      "at": 3.2,
      "collar_elevation": 972.0,
      "tops": [
        {
          "depth": 294.5,
          "elevation": 677.5,
          "top_of": "G"
        },
        {
          "depth": 522.0,
          "elevation": 450.0,
          "base_of": "G"
        }
      ]
    }
  ],
  "thicknesses": [
    {
      "unit": "P2",
      "measured": 403.1,
      "given": null,
      "from_contacts": 1
    }
  ],
  "units_in_section": [
    "P1",
    "P2",
    "P3",
    "K1",
    "K2"
  ],
  "units_not_in_section": [
    "G",
    "D"
  ],
  "unconformities": [
    "base of K1"
  ],
  "warnings": [
    "the vertical scale is exaggerated 2 times: dips look steeper than they are"
  ]
}
```

</details>

## dipole_characteristic

Current-voltage characteristics: resistors, generators, motors and electrolysers, diodes, LEDs, Zener diodes, lamps, measured points with their fitted line, receivers in series, and the operating point computed where a generator meets a receiver.

<a id="dipole_characteristic-battery-and-resistor"></a>
### Battery and resistor

![dipole_characteristic / battery_and_resistor](dipole_characteristic/battery_and_resistor.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "dipoles": [
    {
      "kind": "generator",
      "emf": 4.5,
      "resistance": 1.5,
      "label": "\\text{battery}"
    },
    {
      "kind": "resistor",
      "resistance": 3,
      "label": "R"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "I(U)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "\\text{battery}",
      "kind": "generator",
      "short_circuit_current_A": 3.0
    },
    {
      "dipole": "R",
      "kind": "resistor"
    }
  ],
  "operating_points": [
    {
      "generator": "\\text{battery}",
      "receiver": "R",
      "voltage_V": 3.0,
      "current_A": 1.0,
      "power_W": 3.0
    }
  ]
}
```

</details>

<a id="dipole_characteristic-diode-threshold"></a>
### Diode threshold

![dipole_characteristic / diode_threshold](dipole_characteristic/diode_threshold.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "voltage_range": [
    -1,
    1.5
  ],
  "current_range": [
    -0.02,
    0.1
  ],
  "dipoles": [
    {
      "kind": "diode",
      "threshold": 0.6,
      "resistance": 5,
      "label": "\\text{diode}"
    },
    {
      "kind": "resistor",
      "resistance": 15,
      "label": "R"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "I(U)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "\\text{diode}",
      "kind": "diode"
    },
    {
      "dipole": "R",
      "kind": "resistor"
    }
  ]
}
```

</details>

<a id="dipole_characteristic-lamp-operating-point-french"></a>
### Lamp operating point french

![dipole_characteristic / lamp_operating_point_french](dipole_characteristic/lamp_operating_point_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "dipoles": [
    {
      "kind": "generator",
      "emf": 6,
      "resistance": 5,
      "label": "\\text{pile}"
    },
    {
      "kind": "lamp",
      "points": [
        [
          0.5,
          0.12
        ],
        [
          1,
          0.2
        ],
        [
          2,
          0.32
        ],
        [
          3,
          0.41
        ],
        [
          4,
          0.48
        ],
        [
          5,
          0.54
        ],
        [
          6,
          0.59
        ]
      ],
      "label": "\\text{lampe}"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "I(U)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "\\text{pile}",
      "kind": "generator",
      "short_circuit_current_A": 1.2
    },
    {
      "dipole": "\\text{lampe}",
      "kind": "lamp",
      "resistances_ohm": [
        {
          "at_V": 0.5,
          "R": 4.167
        },
        {
          "at_V": 1.0,
          "R": 5.0
        },
        {
          "at_V": 2.0,
          "R": 6.25
        },
        {
          "at_V": 3.0,
          "R": 7.317
        },
        {
          "at_V": 4.0,
          "R": 8.333
        },
        {
          "at_V": 5.0,
          "R": 9.259
        },
        {
          "at_V": 6.0,
          "R": 10.17
        }
      ]
    }
  ],
  "operating_points": [
    {
      "generator": "\\text{pile}",
      "receiver": "\\text{lampe}",
      "voltage_V": 3.699,
      "current_A": 0.4603,
      "power_W": 1.702
    }
  ]
}
```

</details>

<a id="dipole_characteristic-led-with-its-resistor"></a>
### Led with its resistor

![dipole_characteristic / led_with_its_resistor](dipole_characteristic/led_with_its_resistor.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "voltage_range": [
    0,
    6
  ],
  "current_range": [
    0,
    0.05
  ],
  "series": "R + \\text{LED}",
  "dipoles": [
    {
      "kind": "generator",
      "emf": 5,
      "resistance": 5,
      "label": "G"
    },
    {
      "kind": "led",
      "threshold": 1.8,
      "resistance": 10,
      "label": "\\text{LED}"
    },
    {
      "kind": "resistor",
      "resistance": 100,
      "label": "R"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "I(U)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "G",
      "kind": "generator",
      "short_circuit_current_A": 1.0
    },
    {
      "dipole": "\\text{LED}",
      "kind": "led"
    },
    {
      "dipole": "R",
      "kind": "resistor"
    }
  ],
  "operating_points": [
    {
      "generator": "G",
      "receiver": "R + \\text{LED}",
      "voltage_V": 4.861,
      "current_A": 0.02783,
      "power_W": 0.1353
    }
  ]
}
```

</details>

<a id="dipole_characteristic-measured-generator-fit"></a>
### Measured generator fit

![dipole_characteristic / measured_generator_fit](dipole_characteristic/measured_generator_fit.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "axes": "U(I)",
  "dipoles": [
    {
      "kind": "measured",
      "fit": true,
      "points": [
        [
          4.5,
          0
        ],
        [
          4.38,
          0.1
        ],
        [
          4.27,
          0.2
        ],
        [
          4.14,
          0.3
        ],
        [
          4.03,
          0.4
        ],
        [
          3.9,
          0.5
        ]
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "U(I)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "measured_1",
      "kind": "measured",
      "fit": "generator: U = E - r I",
      "emf_V": 4.502,
      "internal_resistance_ohm": 1.194,
      "R2": 0.9995
    }
  ]
}
```

</details>

<a id="dipole_characteristic-motor-and-generator-statement"></a>
### Motor and generator statement

![dipole_characteristic / motor_and_generator_statement](dipole_characteristic/motor_and_generator_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": true,
  "dipoles": [
    {
      "kind": "generator",
      "emf": 12,
      "resistance": 2
    },
    {
      "kind": "receiver",
      "emf": 6,
      "resistance": 3,
      "label": "\\text{motor}"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "I(U)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "generator_1",
      "kind": "generator",
      "short_circuit_current_A": 6.0
    },
    {
      "dipole": "\\text{motor}",
      "kind": "receiver"
    }
  ],
  "operating_points": [
    {
      "generator": "generator_1",
      "receiver": "\\text{motor}",
      "voltage_V": 9.6,
      "current_A": 1.2,
      "power_W": 11.52
    }
  ]
}
```

</details>

<a id="dipole_characteristic-resistor-measured-french"></a>
### Resistor measured french

![dipole_characteristic / resistor_measured_french](dipole_characteristic/resistor_measured_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "axes": "U(I)",
  "dipoles": [
    {
      "kind": "measured",
      "fit": true,
      "points": [
        [
          0,
          0
        ],
        [
          1.02,
          0.0045
        ],
        [
          2.05,
          0.0091
        ],
        [
          2.9,
          0.0133
        ],
        [
          4.1,
          0.0182
        ],
        [
          5.0,
          0.0225
        ]
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "U(I)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "measured_1",
      "kind": "measured",
      "fit": "U = E' + R I",
      "resistance_ohm": 222.4,
      "voltage_at_zero_current_V": 0.005534,
      "R2": 0.9996
    }
  ]
}
```

</details>

<a id="dipole_characteristic-zener-diode"></a>
### Zener diode

![dipole_characteristic / zener_diode](dipole_characteristic/zener_diode.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "voltage_range": [
    -7,
    2
  ],
  "current_range": [
    -0.05,
    0.05
  ],
  "dipoles": [
    {
      "kind": "zener",
      "threshold": 5.1,
      "resistance": 5,
      "label": "\\text{Zener}"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axes": "I(U)",
  "formulas": {
    "generator": "U = E - r I",
    "receiver": "U = E' + r' I",
    "resistor": "U = R I",
    "operating_point": "same U and same I on both curves"
  },
  "dipoles": [
    {
      "dipole": "\\text{Zener}",
      "kind": "zener"
    }
  ]
}
```

</details>

## electric_field

Electric fields: field lines, equipotentials and Coulomb forces of point charges, the field at any point, a plane capacitor with a charged drop, a charged pendulum in equilibrium, a dipole and its couple.

<a id="electric_field-capacitor-gap-to-find-french"></a>
### Capacitor gap to find french

![electric_field / capacitor_gap_to_find_french](electric_field/capacitor_gap_to_find_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "capacitor",
    "U": "400 V",
    "E": "10 000 V/m",
    "plate_labels": [
      "A",
      "B"
    ],
    "show": {
      "circuit": true
    }
  },
  "statement": true,
  "unknown": [
    "d"
  ],
  "language": "fr"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "capacitor",
  "length_unit": "cm",
  "field_direction": "from the top plate to the other",
  "formulas": {
    "field": "E = U / d",
    "potential": "V = E x (from the negative plate)",
    "capacitance": "C = eps0 epsr S / d",
    "charge": "Q = C U",
    "energy": "W = C U^2 / 2"
  },
  "field_V_per_m": 10000.0,
  "computed_from_the_others": {
    "d": {
      "value": 4.0,
      "unit": "cm"
    }
  }
}
```

</details>

<a id="electric_field-capacitor-potentials"></a>
### Capacitor potentials

![electric_field / capacitor_potentials](electric_field/capacitor_potentials.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "capacitor",
    "voltage": 400,
    "gap": 4,
    "area": 250,
    "points": [
      {
        "distance": 1,
        "label": "A",
        "along": 0.35
      },
      {
        "distance": 3,
        "label": "B",
        "along": 0.55
      }
    ],
    "show": {
      "equipotentials": true,
      "circuit": true
    }
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "capacitor",
  "length_unit": "cm",
  "field_direction": "from the top plate to the other",
  "formulas": {
    "field": "E = U / d",
    "potential": "V = E x (from the negative plate)",
    "capacitance": "C = eps0 epsr S / d",
    "charge": "Q = C U",
    "energy": "W = C U^2 / 2"
  },
  "field_V_per_m": 10000.0,
  "capacitance_F": 5.534e-12,
  "charge_C": 2.214e-09,
  "energy_J": 4.427e-07,
  "points": [
    {
      "name": "A",
      "potential_V": 100.0
    },
    {
      "name": "B",
      "potential_V": 300.0
    }
  ]
}
```

</details>

<a id="electric_field-charged-pendulum"></a>
### Charged pendulum

![electric_field / charged_pendulum](electric_field/charged_pendulum.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "pendulum",
    "charge": 2e-08,
    "mass": 0.001,
    "voltage": 30000,
    "gap": 10,
    "show": {
      "force_triangle": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "pendulum",
  "support": "thread",
  "charge_sign": "+",
  "leans_to": "right",
  "formulas": {
    "equilibrium": "P + T + F = 0",
    "angle": "tan(alpha) = |q| E / (m g)"
  },
  "charge_C": 2e-08,
  "mass_kg": 0.001,
  "field_V_per_m": 300000.0,
  "angle_deg": 31.48,
  "weight_N": 0.0098,
  "electric_force_N": 0.006,
  "tension_N": 0.01149,
  "computed": [
    "electric_field",
    "angle"
  ]
}
```

</details>

<a id="electric_field-dipole-couple"></a>
### Dipole couple

![electric_field / dipole_couple](electric_field/dipole_couple.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "dipole",
    "charge": 1.6e-19,
    "separation": 0.2,
    "length_unit": "nm",
    "electric_field": 1000000.0,
    "angle": 50
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "dipole",
  "angle_deg": 50.0,
  "turns": "clockwise",
  "equilibrium": {
    "stable": "p along E (0 degrees)",
    "unstable": "p opposite to E (180 degrees)"
  },
  "formulas": {
    "moment": "p = q d",
    "couple": "C = p E sin(theta)",
    "energy": "W = -p E cos(theta)"
  },
  "dipole_moment_C_m": 3.2e-29,
  "couple_N_m": 2.451e-23,
  "energy_J": -2.057e-23,
  "force_on_each_charge_N": 1.6e-13
}
```

</details>

<a id="electric_field-dipole-field"></a>
### Dipole field

![electric_field / dipole_field](electric_field/dipole_field.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Field of a positive and a negative charge",
  "scene": {
    "type": "charges",
    "charges": [
      {
        "q": 2e-09,
        "at": [
          -3,
          0
        ]
      },
      {
        "q": -2e-09,
        "at": [
          3,
          0
        ]
      }
    ],
    "show": {
      "equipotentials": true,
      "forces": false
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "charges",
  "length_unit": "cm",
  "charges": [
    {
      "name": "q_1",
      "q_C": 2e-09,
      "at": [
        -3.0,
        0.0
      ]
    },
    {
      "name": "q_2",
      "q_C": -2e-09,
      "at": [
        3.0,
        0.0
      ]
    }
  ],
  "total_charge_C": 0.0,
  "formulas": {
    "field": "E = k |q| / r^2",
    "potential": "V = k q / r",
    "force": "F = k |q1 q2| / r^2",
    "k": "8.99e9 N m^2 / C^2"
  },
  "pairs": [
    {
      "between": [
        "q_1",
        "q_2"
      ],
      "distance": 6.0,
      "F_N": 9.986e-06,
      "potential_energy_J": -5.992e-07,
      "kind": "attraction"
    }
  ],
  "forces": [
    {
      "on": "q_1",
      "Fx_N": 9.986e-06,
      "Fy_N": 0.0,
      "F_N": 9.986e-06,
      "angle_deg": 0.0
    },
    {
      "on": "q_2",
      "Fx_N": -9.986e-06,
      "Fy_N": -0.0,
      "F_N": 9.986e-06,
      "angle_deg": -180.0
    }
  ]
}
```

</details>

<a id="electric_field-field-at-a-point"></a>
### Field at a point

![electric_field / field_at_a_point](electric_field/field_at_a_point.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "charges",
    "charges": [
      {
        "q": 3e-09,
        "at": [
          0,
          0
        ],
        "label": "q_A"
      },
      {
        "q": -2e-09,
        "at": [
          6,
          0
        ],
        "label": "q_B"
      }
    ],
    "probes": [
      {
        "at": [
          2.5,
          3.5
        ],
        "label": "M"
      }
    ],
    "show": {
      "field_lines": false,
      "forces": false,
      "distances": true,
      "grid": true
    }
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "charges",
  "length_unit": "cm",
  "charges": [
    {
      "name": "q_A",
      "q_C": 3e-09,
      "at": [
        0.0,
        0.0
      ]
    },
    {
      "name": "q_B",
      "q_C": -2e-09,
      "at": [
        6.0,
        0.0
      ]
    }
  ],
  "total_charge_C": 1e-09,
  "formulas": {
    "field": "E = k |q| / r^2",
    "potential": "V = k q / r",
    "force": "F = k |q1 q2| / r^2",
    "k": "8.99e9 N m^2 / C^2"
  },
  "pairs": [
    {
      "between": [
        "q_A",
        "q_B"
      ],
      "distance": 6.0,
      "F_N": 1.498e-05,
      "potential_energy_J": -8.988e-07,
      "kind": "attraction"
    }
  ],
  "forces": [
    {
      "on": "q_A",
      "Fx_N": 1.498e-05,
      "Fy_N": 0.0,
      "F_N": 1.498e-05,
      "angle_deg": 0.0
    },
    {
      "on": "q_B",
      "Fx_N": -1.498e-05,
      "Fy_N": -0.0,
      "F_N": 1.498e-05,
      "angle_deg": -180.0
    }
  ],
  "probes": [
    {
      "name": "M",
      "at": [
        2.5,
        3.5
      ],
      "angle_deg": 26.03,
      "Ex_V_per_m": 13660.0,
      "Ey_V_per_m": 6672.0,
      "E_V_per_m": 15200.0,
      "V_volt": 263.7,
      "contributions": [
        {
          "from": "q_A",
          "E_V_per_m": 14570.0
        },
        {
          "from": "q_B",
          "E_V_per_m": 7337.0
        }
      ]
    }
  ],
  "field_is_zero_at": [
    [
      32.7,
      0.0
    ]
  ]
}
```

</details>

<a id="electric_field-millikan-drop"></a>
### Millikan drop

![electric_field / millikan_drop](electric_field/millikan_drop.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "capacitor",
    "voltage": 612.5,
    "gap": 1.5,
    "body": {
      "q": -4.8e-19,
      "mass": 2e-15,
      "label": "q"
    }
  },
  "digits": 4
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "capacitor",
  "length_unit": "cm",
  "field_direction": "from the top plate to the other",
  "formulas": {
    "field": "E = U / d",
    "potential": "V = E x (from the negative plate)",
    "capacitance": "C = eps0 epsr S / d",
    "charge": "Q = C U",
    "energy": "W = C U^2 / 2"
  },
  "field_V_per_m": 40830.0,
  "electric_force_towards": "top",
  "electric_force_N": 1.96e-14,
  "weight_N": 1.96e-14,
  "net_force_up_N": 0.0,
  "in_equilibrium": true,
  "voltage_for_equilibrium_V": 612.5
}
```

</details>

<a id="electric_field-quadrupole"></a>
### Quadrupole

![electric_field / quadrupole](electric_field/quadrupole.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "qualitative": true,
  "scene": {
    "type": "charges",
    "lines_per_charge": 12,
    "charges": [
      {
        "q": 1,
        "at": [
          -2,
          -2
        ]
      },
      {
        "q": -1,
        "at": [
          2,
          -2
        ]
      },
      {
        "q": 1,
        "at": [
          2,
          2
        ]
      },
      {
        "q": -1,
        "at": [
          -2,
          2
        ]
      }
    ],
    "show": {
      "forces": false
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "charges",
  "length_unit": "cm",
  "charges": [
    {
      "name": "q_1",
      "q_C": 1.0,
      "at": [
        -2.0,
        -2.0
      ]
    },
    {
      "name": "q_2",
      "q_C": -1.0,
      "at": [
        2.0,
        -2.0
      ]
    },
    {
      "name": "q_3",
      "q_C": 1.0,
      "at": [
        2.0,
        2.0
      ]
    },
    {
      "name": "q_4",
      "q_C": -1.0,
      "at": [
        -2.0,
        2.0
      ]
    }
  ],
  "total_charge_C": 0.0,
  "formulas": {
    "field": "E = k |q| / r^2",
    "potential": "V = k q / r",
    "force": "F = k |q1 q2| / r^2",
    "k": "8.99e9 N m^2 / C^2"
  },
  "pairs": [
    {
      "between": [
        "q_1",
        "q_2"
      ],
      "kind": "attraction"
    },
    {
      "between": [
        "q_1",
        "q_3"
      ],
      "kind": "repulsion"
    },
    {
      "between": [
        "q_1",
        "q_4"
      ],
      "kind": "attraction"
    },
    {
      "between": [
        "q_2",
        "q_3"
      ],
      "kind": "attraction"
    },
    {
      "between": [
        "q_2",
        "q_4"
      ],
      "kind": "repulsion"
    },
    {
      "between": [
        "q_3",
        "q_4"
      ],
      "kind": "attraction"
    }
  ],
  "forces": [
    {
      "on": "q_1",
      "angle_deg": 45.0
    },
    {
      "on": "q_2",
      "angle_deg": 135.0
    },
    {
      "on": "q_3",
      "angle_deg": -135.0
    },
    {
      "on": "q_4",
      "angle_deg": -45.0
    }
  ],
  "field_is_zero_at": [
    [
      -8.864e-18,
      2.224e-17
    ]
  ]
}
```

</details>

<a id="electric_field-rod-statement-french"></a>
### Rod statement french

![electric_field / rod_statement_french](electric_field/rod_statement_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "statement": true,
  "scene": {
    "type": "pendulum",
    "support": "rod",
    "charge": -0.0002,
    "electric_field": 500,
    "field_direction": "left",
    "angle": 25,
    "g": 10
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "pendulum",
  "support": "rod",
  "charge_sign": "-",
  "leans_to": "right",
  "formulas": {
    "equilibrium": "moments about O: F L cos(a) = P (L/2) sin(a)",
    "angle": "tan(alpha) = 2 |q| E / (m g)"
  },
  "charge_C": -0.0002,
  "mass_kg": 0.04289,
  "field_V_per_m": 500.0,
  "angle_deg": 25.0,
  "weight_N": 0.4289,
  "electric_force_N": 0.1,
  "reaction_at_O_N": 0.4404,
  "computed": [
    "mass"
  ]
}
```

</details>

<a id="electric_field-triangle-statement"></a>
### Triangle statement

![electric_field / triangle_statement](electric_field/triangle_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": true,
  "scene": {
    "type": "charges",
    "charges": [
      {
        "q": 1e-06,
        "at": [
          0,
          0
        ],
        "label": "q_A"
      },
      {
        "q": 1e-06,
        "at": [
          6,
          0
        ],
        "label": "q_B"
      },
      {
        "q": -2e-06,
        "at": [
          3,
          5.196
        ],
        "label": "q_C"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "charges",
  "length_unit": "cm",
  "charges": [
    {
      "name": "q_A",
      "q_C": 1e-06,
      "at": [
        0.0,
        0.0
      ]
    },
    {
      "name": "q_B",
      "q_C": 1e-06,
      "at": [
        6.0,
        0.0
      ]
    },
    {
      "name": "q_C",
      "q_C": -2e-06,
      "at": [
        3.0,
        5.196
      ]
    }
  ],
  "total_charge_C": 0.0,
  "formulas": {
    "field": "E = k |q| / r^2",
    "potential": "V = k q / r",
    "force": "F = k |q1 q2| / r^2",
    "k": "8.99e9 N m^2 / C^2"
  },
  "pairs": [
    {
      "between": [
        "q_A",
        "q_B"
      ],
      "distance": 6.0,
      "F_N": 2.497,
      "potential_energy_J": 0.1498,
      "kind": "repulsion"
    },
    {
      "between": [
        "q_A",
        "q_C"
      ],
      "distance": 6.0,
      "F_N": 4.993,
      "potential_energy_J": -0.2996,
      "kind": "attraction"
    },
    {
      "between": [
        "q_B",
        "q_C"
      ],
      "distance": 6.0,
      "F_N": 4.993,
      "potential_energy_J": -0.2996,
      "kind": "attraction"
    }
  ],
  "forces": [
    {
      "on": "q_A",
      "Fx_N": 0.0001648,
      "Fy_N": 4.324,
      "F_N": 4.324,
      "angle_deg": 90.0
    },
    {
      "on": "q_B",
      "Fx_N": -0.0001648,
      "Fy_N": 4.324,
      "F_N": 4.324,
      "angle_deg": 90.0
    },
    {
      "on": "q_C",
      "Fx_N": -0.0,
      "Fy_N": -8.649,
      "F_N": 8.649,
      "angle_deg": -90.0
    }
  ],
  "field_is_zero_at": [
    [
      3.0,
      -0.8305
    ]
  ]
}
```

</details>

<a id="electric_field-two-like-charges"></a>
### Two like charges

![electric_field / two_like_charges](electric_field/two_like_charges.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "charges",
    "charges": [
      {
        "q": 4e-09,
        "at": [
          -3,
          0
        ],
        "label": "q_A"
      },
      {
        "q": 1e-09,
        "at": [
          3,
          0
        ],
        "label": "q_B"
      }
    ],
    "show": {
      "forces": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "charges",
  "length_unit": "cm",
  "charges": [
    {
      "name": "q_A",
      "q_C": 4e-09,
      "at": [
        -3.0,
        0.0
      ]
    },
    {
      "name": "q_B",
      "q_C": 1e-09,
      "at": [
        3.0,
        0.0
      ]
    }
  ],
  "total_charge_C": 5e-09,
  "formulas": {
    "field": "E = k |q| / r^2",
    "potential": "V = k q / r",
    "force": "F = k |q1 q2| / r^2",
    "k": "8.99e9 N m^2 / C^2"
  },
  "pairs": [
    {
      "between": [
        "q_A",
        "q_B"
      ],
      "distance": 6.0,
      "F_N": 9.986e-06,
      "potential_energy_J": 5.992e-07,
      "kind": "repulsion"
    }
  ],
  "forces": [
    {
      "on": "q_A",
      "Fx_N": -9.986e-06,
      "Fy_N": 0.0,
      "F_N": 9.986e-06,
      "angle_deg": 180.0
    },
    {
      "on": "q_B",
      "Fx_N": 9.986e-06,
      "Fy_N": 0.0,
      "F_N": 9.986e-06,
      "angle_deg": 0.0
    }
  ],
  "field_is_zero_at": [
    [
      1.0,
      0.0
    ]
  ]
}
```

</details>

## foundation_section

Cross-section of a wall on a strip footing (blinding, footing, wall, ring beam, trench, backfill, slab), with the quantities of a bill of quantities.

<a id="foundation_section-block-wall-quantities"></a>
### Block wall quantities

![foundation_section / block_wall_quantities](foundation_section/block_wall_quantities.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Section through a facade wall",
  "footing_width": 60,
  "footing_height": 20,
  "sloped_top_height": 15,
  "wall_thickness": 20,
  "wall_height": 320,
  "ring_beam_height": 20,
  "ground_above_footing": 10,
  "wall_length": 24
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "sizes": "cm",
    "lengths": "m",
    "areas": "m2",
    "volumes": "m3",
    "cement": "kg"
  },
  "wall_length_m": 24.0,
  "trench_width_m": 0.7,
  "trench_depth_m": 0.5,
  "volumes_m3": {
    "excavation": 8.4,
    "lean_concrete": 0.84,
    "footing": 2.88,
    "sloped_top": 1.44,
    "ring_beam": 0.96,
    "reinforced_concrete_total": 5.28,
    "backfill": 2.76,
    "surplus_spoil": 5.64
  },
  "masonry_area_m2": 76.8,
  "units_per_m2": 12.5,
  "masonry_units": 960,
  "cement_kg": 1974.0,
  "cement_bags": 40,
  "note": "Volumes for the whole wall length. Reinforced concrete = footing + sloped top + ring beam, at 350 kg of cement per m3; blinding at 150 kg/m3. Backfill = trench under the natural ground minus what the concrete and the wall fill. No bulking or wastage factor is applied."
}
```

</details>

<a id="foundation_section-concrete-wall-slab-comma"></a>
### Concrete wall slab comma

![foundation_section / concrete_wall_slab_comma](foundation_section/concrete_wall_slab_comma.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Basement wall with ground-floor slab",
  "footing_width": 100,
  "footing_height": 30,
  "sloped_top_height": 12.5,
  "wall_thickness": 20,
  "wall_material": "concrete",
  "wall_height": 280,
  "ring_beam_height": 25,
  "ground_above_footing": 60,
  "trench_overwidth": 20,
  "slab": {
    "side": "right",
    "hardcore": 20,
    "thickness": 12,
    "width": 110
  },
  "wall_length": 9.6,
  "cement_bag": 25,
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "sizes": "cm",
    "lengths": "m",
    "areas": "m2",
    "volumes": "m3",
    "cement": "kg"
  },
  "wall_length_m": 9.6,
  "trench_width_m": 1.5,
  "trench_depth_m": 1.075,
  "volumes_m3": {
    "excavation": 15.48,
    "lean_concrete": 0.528,
    "footing": 2.88,
    "sloped_top": 0.72,
    "ring_beam": 0.48,
    "concrete_wall": 5.376,
    "reinforced_concrete_total": 9.456,
    "backfill": 10.2,
    "surplus_spoil": 5.28
  },
  "slab_m3_per_m": 0.132,
  "hardcore_m3_per_m": 0.22,
  "cement_kg": 3388.8,
  "cement_bags": 136,
  "note": "Volumes for the whole wall length. Reinforced concrete = footing + sloped top + ring beam + concrete wall, at 350 kg of cement per m3; blinding at 150 kg/m3. Backfill = trench under the natural ground minus what the concrete and the wall fill. No bulking or wastage factor is applied."
}
```

</details>

<a id="foundation_section-numbered-statement"></a>
### Numbered statement

![foundation_section / numbered_statement](foundation_section/numbered_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Section A-A",
  "footing_width": 80,
  "footing_height": 25,
  "sloped_top_height": 10,
  "wall_thickness": 15,
  "wall_material": "bricks",
  "units_per_m2": 60,
  "wall_height": 45,
  "ground_above_footing": 20,
  "trench_overwidth": 15,
  "slab": {
    "side": "left",
    "hardcore": 15,
    "thickness": 10,
    "width": 90
  },
  "labels": "numbers",
  "wall_length": 18.5
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "sizes": "cm",
    "lengths": "m",
    "areas": "m2",
    "volumes": "m3",
    "cement": "kg"
  },
  "wall_length_m": 18.5,
  "trench_width_m": 1.2,
  "trench_depth_m": 0.6,
  "volumes_m3": {
    "excavation": 13.32,
    "lean_concrete": 0.8325,
    "footing": 3.7,
    "sloped_top": 0.8788,
    "ring_beam": 0.555,
    "reinforced_concrete_total": 5.1338,
    "backfill": 7.3538,
    "surplus_spoil": 5.9663
  },
  "masonry_area_m2": 8.325,
  "units_per_m2": 60.0,
  "masonry_units": 500,
  "slab_m3_per_m": 0.09,
  "hardcore_m3_per_m": 0.135,
  "cement_kg": 1921.69,
  "cement_bags": 39,
  "part_numbers": {
    "1": "lean concrete",
    "2": "footing",
    "3": "sloped top",
    "4": "brick wall",
    "5": "ring beam",
    "6": "backfill",
    "7": "hardcore",
    "8": "slab on grade"
  },
  "note": "Volumes for the whole wall length. Reinforced concrete = footing + sloped top + ring beam, at 350 kg of cement per m3; blinding at 150 kg/m3. Backfill = trench under the natural ground minus what the concrete and the wall fill. No bulking or wastage factor is applied."
}
```

</details>

<a id="foundation_section-rubble-wall-flat-footing"></a>
### Rubble wall flat footing

![foundation_section / rubble_wall_flat_footing](foundation_section/rubble_wall_flat_footing.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Rubble stone wall on a flat footing",
  "lean_thickness": 10,
  "lean_overhang": 10,
  "footing_width": 90,
  "footing_height": 30,
  "sloped_top_height": 0,
  "wall_thickness": 40,
  "wall_material": "rubble",
  "wall_height": 150,
  "ring_beam_height": 0,
  "ground_above_footing": 40,
  "wall_length": 12
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "units": {
    "sizes": "cm",
    "lengths": "m",
    "areas": "m2",
    "volumes": "m3",
    "cement": "kg"
  },
  "wall_length_m": 12.0,
  "trench_width_m": 1.1,
  "trench_depth_m": 0.8,
  "volumes_m3": {
    "excavation": 10.56,
    "lean_concrete": 1.32,
    "footing": 3.24,
    "sloped_top": 0.0,
    "ring_beam": 0.0,
    "reinforced_concrete_total": 3.24,
    "backfill": 4.08,
    "surplus_spoil": 6.48
  },
  "masonry_area_m2": 18.0,
  "cement_kg": 1332.0,
  "cement_bags": 27,
  "note": "Volumes for the whole wall length. Reinforced concrete = footing + sloped top + ring beam, at 350 kg of cement per m3; blinding at 150 kg/m3. Backfill = trench under the natural ground minus what the concrete and the wall fill. No bulking or wastage factor is applied."
}
```

</details>

## geometry2d

Plane geometry constructions (points, lines, circles, triangles, transformations) with measures.

<a id="geometry2d-circumcircle"></a>
### Circumcircle

![geometry2d / circumcircle](geometry2d/circumcircle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        6,
        0
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        1.6,
        4
      ]
    },
    {
      "type": "perpendicular_bisector",
      "id": "m1",
      "of": [
        "A",
        "B"
      ]
    },
    {
      "type": "perpendicular_bisector",
      "id": "m2",
      "of": [
        "B",
        "C"
      ]
    },
    {
      "type": "intersection",
      "ids": [
        "O"
      ],
      "of": [
        "m1",
        "m2"
      ]
    },
    {
      "type": "circumcircle",
      "id": "c",
      "triangle": [
        "A",
        "B",
        "C"
      ]
    },
    {
      "type": "midpoint",
      "id": "I",
      "of": [
        "A",
        "B"
      ]
    },
    {
      "type": "midpoint",
      "id": "J",
      "of": [
        "B",
        "C"
      ]
    },
    {
      "type": "draw_circles",
      "circles": [
        "c"
      ],
      "labels": {
        "c": "\\mathcal{C}"
      },
      "style": {
        "color": "blue"
      }
    },
    {
      "type": "draw_lines",
      "lines": [
        "m1",
        "m2"
      ],
      "style": {
        "color": "gray",
        "line": "dashed",
        "thickness": "thin"
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C"
      ],
      "style": {
        "thickness": "thick",
        "fill": "blue!10",
        "opacity": 0.6
      }
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "B",
        "I",
        "O"
      ]
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "C",
        "J",
        "O"
      ]
    },
    {
      "type": "mark_equal",
      "segments": [
        [
          "A",
          "I"
        ],
        [
          "I",
          "B"
        ]
      ],
      "ticks": 1
    },
    {
      "type": "mark_equal",
      "segments": [
        [
          "B",
          "J"
        ],
        [
          "J",
          "C"
        ]
      ],
      "ticks": 2
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "O",
          "A"
        ]
      ],
      "style": {
        "color": "red",
        "line": "dashed"
      }
    },
    {
      "type": "label_segment",
      "segment": [
        "O",
        "A"
      ],
      "text": "R",
      "side": "right",
      "color": "red"
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C",
        "O",
        "I",
        "J"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "A": [
      0.0,
      0.0
    ],
    "B": [
      6.0,
      0.0
    ],
    "C": [
      1.6,
      4.0
    ],
    "O": [
      3.0,
      1.12
    ],
    "I": [
      3.0,
      0.0
    ],
    "J": [
      3.8,
      2.0
    ]
  },
  "lines": {
    "m1": "x = 3",
    "m2": "y = 1.1 x - 2.18"
  },
  "circles": {
    "c": {
      "center": [
        3.0,
        1.12
      ],
      "radius": 3.2022,
      "circumference": 20.1203,
      "area": 32.2151
    }
  },
  "segments": {
    "AI": 3.0,
    "IB": 3.0,
    "BJ": 2.9732,
    "JC": 2.9732,
    "OA": 3.2022
  },
  "polygons": [
    {
      "vertices": "ABC",
      "perimeter": 16.2546,
      "area": 12.0
    }
  ],
  "angles": {
    "BIO": 90.0,
    "CJO": 90.0
  }
}
```

</details>

<a id="geometry2d-hexagon-and-sector"></a>
### Hexagon and sector

![geometry2d / hexagon_and_sector](geometry2d/hexagon_and_sector.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "unit": "cm"
  },
  "steps": [
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "regular_polygon",
      "ids": [
        "A",
        "B",
        "C",
        "D",
        "E",
        "F"
      ],
      "center": "O",
      "radius": 3,
      "start_angle": 0
    },
    {
      "type": "circle",
      "id": "c",
      "center": "O",
      "through": "A"
    },
    {
      "type": "draw_sector",
      "center": "O",
      "start": "A",
      "end": "B",
      "style": {
        "color": "orange",
        "fill": "orange",
        "opacity": 0.3
      }
    },
    {
      "type": "draw_circles",
      "circles": [
        "c"
      ],
      "style": {
        "color": "gray"
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C",
        "D",
        "E",
        "F"
      ],
      "style": {
        "color": "blue",
        "thickness": "thick"
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "O",
          "A"
        ],
        [
          "O",
          "B"
        ]
      ],
      "style": {
        "color": "orange!70!black"
      }
    },
    {
      "type": "mark_angle",
      "angle": [
        "A",
        "O",
        "B"
      ],
      "label": "measure",
      "radius": 0.7
    },
    {
      "type": "mark_equal",
      "segments": [
        [
          "A",
          "B"
        ],
        [
          "B",
          "C"
        ],
        [
          "C",
          "D"
        ],
        [
          "D",
          "E"
        ],
        [
          "E",
          "F"
        ],
        [
          "F",
          "A"
        ]
      ]
    },
    {
      "type": "label_segment",
      "segment": [
        "O",
        "A"
      ],
      "text": "length",
      "side": "right"
    },
    {
      "type": "draw_points",
      "points": [
        "O",
        "A",
        "B",
        "C",
        "D",
        "E",
        "F"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "O": [
      0.0,
      0.0
    ],
    "A": [
      3.0,
      0.0
    ],
    "B": [
      1.5,
      2.5981
    ],
    "C": [
      -1.5,
      2.5981
    ],
    "D": [
      -3.0,
      0.0
    ],
    "E": [
      -1.5,
      -2.5981
    ],
    "F": [
      1.5,
      -2.5981
    ]
  },
  "circles": {
    "c": {
      "center": [
        0.0,
        0.0
      ],
      "radius": 3.0,
      "circumference": 18.8496,
      "area": 28.2743
    }
  },
  "segments": {
    "OA": 3.0,
    "OB": 3.0,
    "AB": 3.0,
    "BC": 3.0,
    "CD": 3.0,
    "DE": 3.0,
    "EF": 3.0,
    "FA": 3.0
  },
  "polygons": [
    {
      "vertices": "ABCDEF",
      "perimeter": 18.0,
      "area": 23.3827
    }
  ],
  "angles": {
    "AOB": 60.0
  }
}
```

</details>

<a id="geometry2d-incircle-and-bisectors"></a>
### Incircle and bisectors

![geometry2d / incircle_and_bisectors](geometry2d/incircle_and_bisectors.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        7,
        0
      ]
    },
    {
      "type": "third_vertex",
      "id": "C",
      "base": [
        "A",
        "B"
      ],
      "kind": "angles",
      "angles": [
        64,
        48
      ]
    },
    {
      "type": "angle_bisector",
      "id": "dA",
      "angle": [
        "B",
        "A",
        "C"
      ]
    },
    {
      "type": "angle_bisector",
      "id": "dB",
      "angle": [
        "A",
        "B",
        "C"
      ]
    },
    {
      "type": "intersection",
      "ids": [
        "I"
      ],
      "of": [
        "dA",
        "dB"
      ]
    },
    {
      "type": "incircle",
      "id": "w",
      "triangle": [
        "A",
        "B",
        "C"
      ]
    },
    {
      "type": "line",
      "id": "AB",
      "through": [
        "A",
        "B"
      ]
    },
    {
      "type": "projection",
      "id": "H",
      "point": "I",
      "line": "AB"
    },
    {
      "type": "draw_circles",
      "circles": [
        "w"
      ],
      "style": {
        "color": "teal",
        "thickness": "thick",
        "fill": "teal",
        "opacity": 0.08
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C"
      ],
      "style": {
        "thickness": "thick"
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "A",
          "I"
        ],
        [
          "B",
          "I"
        ]
      ],
      "style": {
        "color": "gray",
        "line": "dashed"
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "I",
          "H"
        ]
      ],
      "style": {
        "color": "teal"
      }
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "I",
        "H",
        "B"
      ],
      "color": "teal"
    },
    {
      "type": "mark_angle",
      "angle": [
        "B",
        "A",
        "I"
      ],
      "radius": 1.1,
      "color": "blue"
    },
    {
      "type": "mark_angle",
      "angle": [
        "I",
        "A",
        "C"
      ],
      "radius": 1.1,
      "color": "blue"
    },
    {
      "type": "mark_angle",
      "angle": [
        "A",
        "B",
        "I"
      ],
      "radius": 0.9,
      "arcs": 2,
      "color": "red"
    },
    {
      "type": "mark_angle",
      "angle": [
        "I",
        "B",
        "C"
      ],
      "radius": 0.9,
      "arcs": 2,
      "color": "red"
    },
    {
      "type": "label_segment",
      "segment": [
        "I",
        "H"
      ],
      "text": "r",
      "side": "left",
      "color": "teal"
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C",
        "I",
        "H"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "A": [
      0.0,
      0.0
    ],
    "B": [
      7.0,
      0.0
    ],
    "C": [
      2.4595,
      5.0427
    ],
    "I": [
      2.9124,
      1.8199
    ],
    "H": [
      2.9124,
      0.0
    ]
  },
  "lines": {
    "dA": "y = 0.6249 x",
    "dB": "y = -0.4452 x + 3.1166",
    "AB": "y = 0"
  },
  "circles": {
    "w": {
      "center": [
        2.9124,
        1.8199
      ],
      "radius": 1.8199,
      "circumference": 11.4348,
      "area": 10.405
    }
  },
  "segments": {
    "AI": 3.4343,
    "BI": 4.4744,
    "IH": 1.8199
  },
  "polygons": [
    {
      "vertices": "ABC",
      "perimeter": 19.3962,
      "area": 17.6496
    }
  ],
  "angles": {
    "IHB": 90.0,
    "BAI": 32.0,
    "IAC": 32.0,
    "ABI": 24.0,
    "IBC": 24.0
  }
}
```

</details>

<a id="geometry2d-pythagoras"></a>
### Pythagoras

![geometry2d / pythagoras](geometry2d/pythagoras.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "scale": 0.7
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        4,
        0
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        0,
        3
      ]
    },
    {
      "type": "square",
      "ids": [
        "B1",
        "A1"
      ],
      "base": [
        "A",
        "B"
      ],
      "side": "right"
    },
    {
      "type": "square",
      "ids": [
        "A2",
        "C2"
      ],
      "base": [
        "C",
        "A"
      ],
      "side": "right"
    },
    {
      "type": "square",
      "ids": [
        "C3",
        "B3"
      ],
      "base": [
        "B",
        "C"
      ],
      "side": "right"
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "B1",
        "A1"
      ],
      "style": {
        "color": "blue",
        "fill": "blue",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "C",
        "A",
        "A2",
        "C2"
      ],
      "style": {
        "color": "red",
        "fill": "red",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "B",
        "C",
        "C3",
        "B3"
      ],
      "style": {
        "color": "teal",
        "fill": "teal",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C"
      ],
      "style": {
        "thickness": "very thick"
      }
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "B",
        "A",
        "C"
      ],
      "size": 0.3
    },
    {
      "type": "text",
      "text": "$a^2 = 16$",
      "at": [
        2,
        -2
      ],
      "color": "blue"
    },
    {
      "type": "text",
      "text": "$b^2 = 9$",
      "at": [
        -1.5,
        1.5
      ],
      "color": "red"
    },
    {
      "type": "text",
      "text": "$c^2 = 25$",
      "at": [
        3.5,
        3.5
      ],
      "color": "teal"
    },
    {
      "type": "label_segment",
      "segment": [
        "A",
        "B"
      ],
      "text": "a",
      "side": "left"
    },
    {
      "type": "label_segment",
      "segment": [
        "C",
        "A"
      ],
      "text": "b",
      "side": "left"
    },
    {
      "type": "label_segment",
      "segment": [
        "B",
        "C"
      ],
      "text": "c",
      "side": "left"
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C"
      ],
      "positions": {
        "A": "below left"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "A": [
      0.0,
      0.0
    ],
    "B": [
      4.0,
      0.0
    ],
    "C": [
      0.0,
      3.0
    ],
    "B1": [
      4.0,
      -4.0
    ],
    "A1": [
      0.0,
      -4.0
    ],
    "A2": [
      -3.0,
      0.0
    ],
    "C2": [
      -3.0,
      3.0
    ],
    "C3": [
      3.0,
      7.0
    ],
    "B3": [
      7.0,
      4.0
    ]
  },
  "segments": {
    "AB": 4.0,
    "CA": 3.0,
    "BC": 5.0
  },
  "polygons": [
    {
      "vertices": "ABB1A1",
      "perimeter": 16.0,
      "area": 16.0
    },
    {
      "vertices": "CAA2C2",
      "perimeter": 12.0,
      "area": 9.0
    },
    {
      "vertices": "BCC3B3",
      "perimeter": 20.0,
      "area": 25.0
    },
    {
      "vertices": "ABC",
      "perimeter": 12.0,
      "area": 6.0
    }
  ],
  "angles": {
    "BAC": 90.0
  }
}
```

</details>

<a id="geometry2d-rotation"></a>
### Rotation

![geometry2d / rotation](geometry2d/rotation.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "grid": true,
    "axes": true,
    "window": [
      [
        -5,
        -1
      ],
      [
        5,
        5
      ]
    ],
    "scale": 0.8
  },
  "steps": [
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "A",
      "at": [
        2,
        1
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        4,
        1
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        2,
        3
      ]
    },
    {
      "type": "rotation",
      "id": "A'",
      "point": "A",
      "center": "O",
      "angle": 90
    },
    {
      "type": "rotation",
      "id": "B'",
      "point": "B",
      "center": "O",
      "angle": 90
    },
    {
      "type": "rotation",
      "id": "C'",
      "point": "C",
      "center": "O",
      "angle": 90
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C"
      ],
      "style": {
        "color": "blue",
        "thickness": "thick",
        "fill": "blue",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A'",
        "B'",
        "C'"
      ],
      "style": {
        "color": "red",
        "thickness": "thick",
        "fill": "red",
        "opacity": 0.15
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "O",
          "B"
        ],
        [
          "O",
          "B'"
        ]
      ],
      "style": {
        "color": "gray",
        "line": "dashed",
        "thickness": "thin"
      }
    },
    {
      "type": "draw_arc",
      "center": "O",
      "start": "B",
      "end": "B'",
      "style": {
        "color": "gray",
        "line": "dotted"
      }
    },
    {
      "type": "mark_angle",
      "angle": [
        "B",
        "O",
        "B'"
      ],
      "label": "90^\\circ",
      "radius": 0.7
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C",
        "A'",
        "B'",
        "C'"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "O": [
      0.0,
      0.0
    ],
    "A": [
      2.0,
      1.0
    ],
    "B": [
      4.0,
      1.0
    ],
    "C": [
      2.0,
      3.0
    ],
    "A'": [
      -1.0,
      2.0
    ],
    "B'": [
      -1.0,
      4.0
    ],
    "C'": [
      -3.0,
      2.0
    ]
  },
  "segments": {
    "OB": 4.1231,
    "OB'": 4.1231
  },
  "polygons": [
    {
      "vertices": "ABC",
      "perimeter": 6.8284,
      "area": 2.0
    },
    {
      "vertices": "A'B'C'",
      "perimeter": 6.8284,
      "area": 2.0
    }
  ],
  "angles": {
    "BOB'": 90.0
  }
}
```

</details>

<a id="geometry2d-tangents-from-a-point"></a>
### Tangents from a point

![geometry2d / tangents_from_a_point](geometry2d/tangents_from_a_point.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "unit": "cm",
    "decimals": 2
  },
  "steps": [
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "circle",
      "id": "c",
      "center": "O",
      "radius": 2
    },
    {
      "type": "point",
      "id": "P",
      "at": [
        5,
        1
      ]
    },
    {
      "type": "tangents_from",
      "ids": [
        "T1",
        "T2"
      ],
      "circle": "c",
      "point": "P"
    },
    {
      "type": "draw_circles",
      "circles": [
        "c"
      ],
      "labels": {
        "c": "\\mathcal{C}"
      },
      "style": {
        "color": "blue",
        "thickness": "thick"
      }
    },
    {
      "type": "draw_rays",
      "rays": [
        [
          "P",
          "T1"
        ],
        [
          "P",
          "T2"
        ]
      ],
      "style": {
        "color": "red"
      }
    },
    {
      "type": "draw_segments",
      "segments": [
        [
          "O",
          "T1"
        ],
        [
          "O",
          "T2"
        ],
        [
          "O",
          "P"
        ]
      ],
      "style": {
        "line": "dashed",
        "color": "gray"
      }
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "O",
        "T1",
        "P"
      ]
    },
    {
      "type": "mark_right_angle",
      "angle": [
        "O",
        "T2",
        "P"
      ]
    },
    {
      "type": "label_segment",
      "segment": [
        "P",
        "T1"
      ],
      "text": "length",
      "side": "right"
    },
    {
      "type": "mark_angle",
      "angle": [
        "T1",
        "P",
        "T2"
      ],
      "label": "measure",
      "radius": 0.9,
      "fill": "orange"
    },
    {
      "type": "draw_points",
      "points": [
        "O",
        "P",
        "T1",
        "T2"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "O": [
      0.0,
      0.0
    ],
    "P": [
      5.0,
      1.0
    ],
    "T1": [
      0.4084,
      1.9579
    ],
    "T2": [
      1.13,
      -1.6502
    ]
  },
  "circles": {
    "c": {
      "center": [
        0.0,
        0.0
      ],
      "radius": 2.0,
      "circumference": 12.5664,
      "area": 12.5664
    }
  },
  "segments": {
    "OT1": 2.0,
    "OT2": 2.0,
    "OP": 5.099,
    "PT1": 4.6904
  },
  "angles": {
    "OT1P": 90.0,
    "OT2P": 90.0,
    "T1PT2": 46.1869
  }
}
```

</details>

<a id="geometry2d-vectors-parallelogram"></a>
### Vectors parallelogram

![geometry2d / vectors_parallelogram](geometry2d/vectors_parallelogram.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "grid": true
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        4,
        1
      ]
    },
    {
      "type": "point",
      "id": "D",
      "at": [
        1,
        3
      ]
    },
    {
      "type": "parallelogram",
      "id": "C",
      "vertices": [
        "B",
        "A",
        "D"
      ]
    },
    {
      "type": "draw_polygon",
      "vertices": [
        "A",
        "B",
        "C",
        "D"
      ],
      "style": {
        "color": "gray",
        "line": "dashed",
        "fill": "orange",
        "opacity": 0.12
      }
    },
    {
      "type": "draw_vectors",
      "vectors": [
        [
          "A",
          "B"
        ],
        [
          "A",
          "D"
        ]
      ],
      "labels": [
        "\\vec{u}",
        "\\vec{v}"
      ],
      "style": {
        "color": "blue",
        "thickness": "thick"
      }
    },
    {
      "type": "draw_vectors",
      "vectors": [
        [
          "A",
          "C"
        ]
      ],
      "labels": [
        "\\vec{u} + \\vec{v}"
      ],
      "style": {
        "color": "red",
        "thickness": "thick"
      }
    },
    {
      "type": "draw_points",
      "points": [
        "A",
        "B",
        "C",
        "D"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "points": {
    "A": [
      0.0,
      0.0
    ],
    "B": [
      4.0,
      1.0
    ],
    "D": [
      1.0,
      3.0
    ],
    "C": [
      5.0,
      4.0
    ]
  },
  "polygons": [
    {
      "vertices": "ABCD",
      "perimeter": 14.5708,
      "area": 11.0
    }
  ],
  "vectors": {
    "AB": [
      4.0,
      1.0
    ],
    "AD": [
      1.0,
      3.0
    ],
    "AC": [
      5.0,
      4.0
    ]
  }
}
```

</details>

## geometry3d

Space geometry: cubes, prisms, pyramids, cylinders, cones and spheres with their hidden edges computed, sections by a plane, projections, intersections, planes and vectors, with volumes, areas, distances and angles.

<a id="geometry3d-axes-plane"></a>
### Axes plane

![geometry3d / axes_plane](geometry3d/axes_plane.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "view": {
      "projection": "orthographic",
      "azimuth": 25,
      "elevation": 22
    },
    "axes": {
      "length": [
        5,
        5,
        4.5
      ]
    }
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        3,
        0,
        0
      ],
      "dot": true
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        0,
        4,
        0
      ],
      "dot": true
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        0,
        0,
        3
      ],
      "dot": true
    },
    {
      "type": "face",
      "points": [
        "A",
        "B",
        "C"
      ],
      "fill": "blue",
      "opacity": 0.15,
      "outline": true
    },
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0,
        0
      ],
      "label": ""
    },
    {
      "type": "projection",
      "id": "H",
      "point": "O",
      "onto": [
        "A",
        "B",
        "C"
      ]
    },
    {
      "type": "segment",
      "points": [
        "O",
        "H"
      ],
      "style": {
        "color": "red!80!black",
        "visibility": "visible"
      }
    },
    {
      "type": "measure",
      "name": "distance_O_ABC",
      "distance": [
        "O",
        "A",
        "B",
        "C"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "A": [
      3.0,
      0.0,
      0.0
    ],
    "B": [
      0.0,
      4.0,
      0.0
    ],
    "C": [
      0.0,
      0.0,
      3.0
    ],
    "O": [
      0.0,
      0.0,
      0.0
    ],
    "H": [
      1.170732,
      0.878049,
      1.170732
    ]
  },
  "segments": {
    "OH": 1.874085
  },
  "measures": {
    "distance_O_ABC": {
      "value": 1.874085,
      "exact": "12*sqrt(41)/41"
    }
  }
}
```

</details>

<a id="geometry3d-cone-section"></a>
### Cone section

![geometry3d / cone_section](geometry3d/cone_section.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "cone",
      "id": "cone",
      "radius": 2.5,
      "height": 5
    },
    {
      "type": "point",
      "id": "K",
      "at": [
        0,
        0,
        2
      ]
    },
    {
      "type": "point",
      "id": "K1",
      "at": [
        1,
        0,
        2
      ],
      "label": ""
    },
    {
      "type": "point",
      "id": "K2",
      "at": [
        0,
        1,
        2
      ],
      "label": ""
    },
    {
      "type": "section",
      "id": "disc",
      "solid": "cone",
      "plane": [
        "K",
        "K1",
        "K2"
      ],
      "fill": "orange"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "O": [
      0.0,
      0.0,
      0.0
    ],
    "S": [
      0.0,
      0.0,
      5.0
    ],
    "A": [
      2.5,
      0.0,
      0.0
    ],
    "K": [
      0.0,
      0.0,
      2.0
    ],
    "K1": [
      1.0,
      0.0,
      2.0
    ],
    "K2": [
      0.0,
      1.0,
      2.0
    ]
  },
  "solids": {
    "cone": {
      "kind": "cone",
      "radius": 2.5,
      "height": 5.0,
      "volume": 32.724923,
      "slant_height": 5.59017,
      "lateral_area": 43.905092,
      "surface_area": 63.540046,
      "half_apex_angle_deg": 26.565051
    }
  },
  "sections": {
    "disc": {
      "shape": "circle",
      "center": [
        0.0,
        0.0,
        2.0
      ],
      "radius": 1.5,
      "area": 7.068583,
      "height_from_base": 2.0,
      "reduction_ratio": 0.6
    }
  }
}
```

</details>

<a id="geometry3d-cube-diagonal"></a>
### Cube diagonal

![geometry3d / cube_diagonal](geometry3d/cube_diagonal.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "cube",
      "id": "cube",
      "side": 4,
      "style": {
        "fill": "blue!30"
      }
    },
    {
      "type": "segment",
      "points": [
        "A",
        "G"
      ],
      "style": {
        "color": "red!80!black"
      }
    },
    {
      "type": "section",
      "id": "t",
      "solid": "cube",
      "plane": [
        "E",
        "B",
        "D"
      ],
      "fill": "orange"
    },
    {
      "type": "intersection",
      "id": "M",
      "line": [
        "A",
        "G"
      ],
      "with": [
        "E",
        "B",
        "D"
      ],
      "label_position": "right"
    },
    {
      "type": "measure",
      "name": "AG",
      "distance": [
        "A",
        "G"
      ]
    },
    {
      "type": "measure",
      "name": "AM",
      "distance": [
        "A",
        "M"
      ]
    },
    {
      "type": "measure",
      "name": "angle_AG_EBD",
      "angle": [
        "A",
        "G",
        "E",
        "B",
        "D"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "A": [
      0.0,
      0.0,
      0.0
    ],
    "B": [
      4.0,
      0.0,
      0.0
    ],
    "C": [
      4.0,
      4.0,
      0.0
    ],
    "D": [
      0.0,
      4.0,
      0.0
    ],
    "E": [
      0.0,
      0.0,
      4.0
    ],
    "F": [
      4.0,
      0.0,
      4.0
    ],
    "G": [
      4.0,
      4.0,
      4.0
    ],
    "H": [
      0.0,
      4.0,
      4.0
    ],
    "M": [
      1.333333,
      1.333333,
      1.333333
    ]
  },
  "solids": {
    "cube": {
      "kind": "cube",
      "vertices": 8,
      "edges": 12,
      "faces": 6,
      "volume": 64.0,
      "surface_area": 96.0,
      "edge_lengths": {
        "DC": 4.0,
        "CB": 4.0,
        "BA": 4.0,
        "AD": 4.0,
        "EF": 4.0,
        "FG": 4.0,
        "GH": 4.0,
        "HE": 4.0,
        "BF": 4.0,
        "EA": 4.0,
        "CG": 4.0,
        "DH": 4.0
      },
      "space_diagonal": 6.928203
    }
  },
  "sections": {
    "t": {
      "vertices": [
        "B",
        "D",
        "E"
      ],
      "coordinates": [
        [
          4.0,
          0.0,
          0.0
        ],
        [
          0.0,
          4.0,
          0.0
        ],
        [
          0.0,
          0.0,
          4.0
        ]
      ],
      "sides": 3,
      "shape": "equilateral triangle",
      "side_lengths": [
        5.656854,
        5.656854,
        5.656854
      ],
      "perimeter": 16.970563,
      "area": 13.856406
    }
  },
  "segments": {
    "AG": 6.928203
  },
  "measures": {
    "AG": {
      "value": 6.928203,
      "exact": "4*sqrt(3)"
    },
    "AM": {
      "value": 2.309401,
      "exact": "4*sqrt(3)/3"
    },
    "angle_AG_EBD": {
      "value": 90.0
    }
  }
}
```

</details>

<a id="geometry3d-cube-section"></a>
### Cube section

![geometry3d / cube_section](geometry3d/cube_section.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "cube",
      "id": "cube",
      "side": 4
    },
    {
      "type": "midpoint",
      "id": "I",
      "of": [
        "B",
        "F"
      ]
    },
    {
      "type": "midpoint",
      "id": "J",
      "of": [
        "E",
        "H"
      ]
    },
    {
      "type": "midpoint",
      "id": "K",
      "of": [
        "B",
        "C"
      ]
    },
    {
      "type": "section",
      "id": "hexagon",
      "solid": "cube",
      "plane": [
        "I",
        "J",
        "K"
      ],
      "names": [
        "L",
        "M",
        "N"
      ]
    },
    {
      "type": "measure",
      "name": "IK",
      "distance": [
        "I",
        "K"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "A": [
      0.0,
      0.0,
      0.0
    ],
    "B": [
      4.0,
      0.0,
      0.0
    ],
    "C": [
      4.0,
      4.0,
      0.0
    ],
    "D": [
      0.0,
      4.0,
      0.0
    ],
    "E": [
      0.0,
      0.0,
      4.0
    ],
    "F": [
      4.0,
      0.0,
      4.0
    ],
    "G": [
      4.0,
      4.0,
      4.0
    ],
    "H": [
      0.0,
      4.0,
      4.0
    ],
    "I": [
      4.0,
      0.0,
      2.0
    ],
    "J": [
      0.0,
      2.0,
      4.0
    ],
    "K": [
      4.0,
      2.0,
      0.0
    ],
    "L": [
      0.0,
      4.0,
      2.0
    ],
    "M": [
      2.0,
      4.0,
      0.0
    ],
    "N": [
      2.0,
      0.0,
      4.0
    ]
  },
  "solids": {
    "cube": {
      "kind": "cube",
      "vertices": 8,
      "edges": 12,
      "faces": 6,
      "volume": 64.0,
      "surface_area": 96.0,
      "edge_lengths": {
        "DC": 4.0,
        "CB": 4.0,
        "BA": 4.0,
        "AD": 4.0,
        "EF": 4.0,
        "FG": 4.0,
        "GH": 4.0,
        "HE": 4.0,
        "BF": 4.0,
        "EA": 4.0,
        "CG": 4.0,
        "DH": 4.0
      },
      "space_diagonal": 6.928203
    }
  },
  "sections": {
    "hexagon": {
      "vertices": [
        "J",
        "L",
        "M",
        "K",
        "I",
        "N"
      ],
      "coordinates": [
        [
          0.0,
          2.0,
          4.0
        ],
        [
          0.0,
          4.0,
          2.0
        ],
        [
          2.0,
          4.0,
          0.0
        ],
        [
          4.0,
          2.0,
          0.0
        ],
        [
          4.0,
          0.0,
          2.0
        ],
        [
          2.0,
          0.0,
          4.0
        ]
      ],
      "sides": 6,
      "shape": "regular hexagon",
      "side_lengths": [
        2.828427,
        2.828427,
        2.828427,
        2.828427,
        2.828427,
        2.828427
      ],
      "perimeter": 16.970563,
      "area": 20.78461
    }
  },
  "measures": {
    "IK": {
      "value": 2.828427,
      "exact": "2*sqrt(2)"
    }
  }
}
```

</details>

<a id="geometry3d-cylinder"></a>
### Cylinder

![geometry3d / cylinder](geometry3d/cylinder.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "cylinder",
      "id": "cyl",
      "radius": 2,
      "height": 5,
      "style": {
        "fill": "blue!20"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "O": [
      0.0,
      0.0,
      0.0
    ],
    "O'": [
      0.0,
      0.0,
      5.0
    ],
    "A": [
      2.0,
      0.0,
      0.0
    ]
  },
  "solids": {
    "cyl": {
      "kind": "cylinder",
      "radius": 2.0,
      "height": 5.0,
      "volume": 62.831853,
      "lateral_area": 62.831853,
      "surface_area": 87.964594
    }
  }
}
```

</details>

<a id="geometry3d-frustum"></a>
### Frustum

![geometry3d / frustum](geometry3d/frustum.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "cone",
      "id": "f",
      "radius": 3,
      "top_radius": 1.5,
      "height": 3,
      "names": [
        "O",
        "O'",
        "A"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "O": [
      0.0,
      0.0,
      0.0
    ],
    "O'": [
      0.0,
      0.0,
      3.0
    ],
    "A": [
      3.0,
      0.0,
      0.0
    ]
  },
  "solids": {
    "f": {
      "kind": "cone_frustum",
      "radius": 3.0,
      "height": 3.0,
      "volume": 49.480084,
      "slant_height": 3.354102,
      "lateral_area": 47.417499,
      "surface_area": 82.760417,
      "top_radius": 1.5
    }
  }
}
```

</details>

<a id="geometry3d-prism"></a>
### Prism

![geometry3d / prism](geometry3d/prism.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "regular_polygon",
      "id": "base",
      "sides": 6,
      "radius": 2,
      "rotation": 0
    },
    {
      "type": "prism",
      "id": "P",
      "base": [
        "A",
        "B",
        "C",
        "D",
        "E",
        "F"
      ],
      "vector": [
        0,
        0,
        4
      ],
      "style": {
        "fill": "teal!40"
      }
    }
  ],
  "config": {
    "view": {
      "projection": "orthographic",
      "azimuth": 20,
      "elevation": 25
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "A": [
      2.0,
      0.0,
      0.0
    ],
    "B": [
      1.0,
      1.732051,
      0.0
    ],
    "C": [
      -1.0,
      1.732051,
      0.0
    ],
    "D": [
      -2.0,
      0.0,
      0.0
    ],
    "E": [
      -1.0,
      -1.732051,
      0.0
    ],
    "F": [
      1.0,
      -1.732051,
      0.0
    ],
    "A'": [
      2.0,
      0.0,
      4.0
    ],
    "B'": [
      1.0,
      1.732051,
      4.0
    ],
    "C'": [
      -1.0,
      1.732051,
      4.0
    ],
    "D'": [
      -2.0,
      0.0,
      4.0
    ],
    "E'": [
      -1.0,
      -1.732051,
      4.0
    ],
    "F'": [
      1.0,
      -1.732051,
      4.0
    ]
  },
  "solids": {
    "P": {
      "kind": "prism",
      "vertices": 12,
      "edges": 18,
      "faces": 8,
      "volume": 41.569219,
      "surface_area": 68.78461,
      "edge_lengths": {
        "FE": 2.0,
        "ED": 2.0,
        "DC": 2.0,
        "CB": 2.0,
        "BA": 2.0,
        "AF": 2.0,
        "A'B'": 2.0,
        "B'C'": 2.0,
        "C'D'": 2.0,
        "D'E'": 2.0,
        "E'F'": 2.0,
        "F'A'": 2.0,
        "BB'": 4.0,
        "A'A": 4.0,
        "CC'": 4.0,
        "DD'": 4.0,
        "EE'": 4.0,
        "FF'": 4.0
      },
      "base_area": 10.392305,
      "height": 4.0
    }
  }
}
```

</details>

<a id="geometry3d-pyramid"></a>
### Pyramid

![geometry3d / pyramid](geometry3d/pyramid.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        4,
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        4,
        4,
        0
      ]
    },
    {
      "type": "point",
      "id": "D",
      "at": [
        0,
        4,
        0
      ]
    },
    {
      "type": "pyramid",
      "id": "P",
      "base": [
        "A",
        "B",
        "C",
        "D"
      ],
      "apex": "S",
      "height": 5
    },
    {
      "type": "projection",
      "id": "H",
      "point": "S",
      "onto": [
        "A",
        "B",
        "C"
      ],
      "label_position": "below"
    },
    {
      "type": "segment",
      "points": [
        "S",
        "H"
      ]
    },
    {
      "type": "segment",
      "points": [
        "A",
        "C"
      ]
    },
    {
      "type": "segment",
      "points": [
        "B",
        "D"
      ]
    },
    {
      "type": "right_angle",
      "at": "H",
      "between": [
        "S",
        "B"
      ]
    },
    {
      "type": "measure",
      "name": "SA",
      "distance": [
        "S",
        "A"
      ]
    },
    {
      "type": "measure",
      "name": "angle_SA_base",
      "angle": [
        "S",
        "A",
        "A",
        "B",
        "C"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "A": [
      0.0,
      0.0,
      0.0
    ],
    "B": [
      4.0,
      0.0,
      0.0
    ],
    "C": [
      4.0,
      4.0,
      0.0
    ],
    "D": [
      0.0,
      4.0,
      0.0
    ],
    "S": [
      2.0,
      2.0,
      5.0
    ],
    "H": [
      2.0,
      2.0,
      0.0
    ]
  },
  "solids": {
    "P": {
      "kind": "pyramid",
      "vertices": 5,
      "edges": 8,
      "faces": 5,
      "volume": 26.666667,
      "surface_area": 59.081318,
      "edge_lengths": {
        "DC": 4.0,
        "CB": 4.0,
        "BA": 4.0,
        "AD": 4.0,
        "BS": 5.744563,
        "SA": 5.744563,
        "CS": 5.744563,
        "DS": 5.744563
      },
      "base_area": 16.0,
      "height": 5.0
    }
  },
  "segments": {
    "SH": 5.0,
    "AC": 5.656854,
    "BD": 5.656854
  },
  "measures": {
    "SA": {
      "value": 5.744563,
      "exact": "sqrt(33)"
    },
    "angle_SA_base": {
      "value": 60.503792
    }
  }
}
```

</details>

<a id="geometry3d-sphere"></a>
### Sphere

![geometry3d / sphere](geometry3d/sphere.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "view": {
      "projection": "orthographic",
      "azimuth": 30,
      "elevation": 20
    }
  },
  "steps": [
    {
      "type": "sphere",
      "id": "ball",
      "radius": 3,
      "style": {
        "fill": "gray!25"
      }
    },
    {
      "type": "point",
      "id": "P",
      "at": [
        0,
        0,
        1.5
      ],
      "label": ""
    },
    {
      "type": "point",
      "id": "Q",
      "at": [
        1,
        0,
        1.5
      ],
      "label": ""
    },
    {
      "type": "point",
      "id": "R",
      "at": [
        0,
        1,
        1.5
      ],
      "label": ""
    },
    {
      "type": "section",
      "id": "cap",
      "solid": "ball",
      "plane": [
        "P",
        "Q",
        "R"
      ],
      "fill": "red"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "O": [
      0.0,
      0.0,
      0.0
    ],
    "A": [
      3.0,
      0.0,
      0.0
    ],
    "P": [
      0.0,
      0.0,
      1.5
    ],
    "Q": [
      1.0,
      0.0,
      1.5
    ],
    "R": [
      0.0,
      1.0,
      1.5
    ]
  },
  "solids": {
    "ball": {
      "kind": "sphere",
      "radius": 3.0,
      "volume": 113.097336,
      "surface_area": 113.097336
    }
  },
  "sections": {
    "cap": {
      "shape": "circle",
      "center": [
        0.0,
        0.0,
        1.5
      ],
      "radius": 2.598076,
      "area": 21.20575,
      "distance_to_center": 1.5
    }
  }
}
```

</details>

<a id="geometry3d-tetrahedron"></a>
### Tetrahedron

![geometry3d / tetrahedron](geometry3d/tetrahedron.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "view": {
      "projection": "orthographic",
      "azimuth": -25,
      "elevation": 18
    }
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        4,
        0,
        0
      ]
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        2,
        3.4641,
        0
      ]
    },
    {
      "type": "pyramid",
      "id": "T",
      "base": [
        "A",
        "B",
        "C"
      ],
      "apex": "D",
      "apex_at": [
        2,
        1.1547,
        3.266
      ]
    },
    {
      "type": "centroid",
      "id": "G",
      "of": [
        "A",
        "B",
        "C"
      ]
    },
    {
      "type": "segment",
      "points": [
        "D",
        "G"
      ],
      "style": {
        "color": "red!80!black"
      }
    },
    {
      "type": "measure",
      "name": "height",
      "distance": [
        "D",
        "A",
        "B",
        "C"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "A": [
      0.0,
      0.0,
      0.0
    ],
    "B": [
      4.0,
      0.0,
      0.0
    ],
    "C": [
      2.0,
      3.4641,
      0.0
    ],
    "D": [
      2.0,
      1.1547,
      3.266
    ],
    "G": [
      2.0,
      1.1547,
      0.0
    ]
  },
  "solids": {
    "T": {
      "kind": "tetrahedron",
      "vertices": 4,
      "edges": 6,
      "faces": 4,
      "volume": 7.5425,
      "surface_area": 27.712882,
      "edge_lengths": {
        "CB": 3.999999,
        "BA": 4.0,
        "AC": 3.999999,
        "BD": 4.000011,
        "DA": 4.000011,
        "CD": 4.000011
      },
      "base_area": 6.9282,
      "height": 3.266
    }
  },
  "segments": {
    "DG": 3.266
  },
  "measures": {
    "height": {
      "value": 3.266
    }
  }
}
```

</details>

<a id="geometry3d-vectors"></a>
### Vectors

![geometry3d / vectors](geometry3d/vectors.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "view": {
      "projection": "orthographic",
      "azimuth": 35,
      "elevation": 20
    },
    "axes": {
      "unit_vectors": true,
      "length": [
        1,
        1,
        1
      ]
    },
    "scale": 1.5
  },
  "steps": [
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0,
        0
      ],
      "label": ""
    },
    {
      "type": "point",
      "id": "M",
      "at": [
        2,
        3,
        2.5
      ],
      "dot": true
    },
    {
      "type": "vector",
      "id": "u",
      "start": "O",
      "end": "M",
      "label": "\\vec{u}"
    },
    {
      "type": "point",
      "id": "m",
      "at": [
        2,
        3,
        0
      ],
      "label": "M'"
    },
    {
      "type": "segment",
      "points": [
        "M",
        "m"
      ],
      "style": {
        "line": "dashed",
        "thickness": "thin"
      }
    },
    {
      "type": "point",
      "id": "mx",
      "at": [
        2,
        0,
        0
      ],
      "label": ""
    },
    {
      "type": "point",
      "id": "my",
      "at": [
        0,
        3,
        0
      ],
      "label": ""
    },
    {
      "type": "segment",
      "points": [
        "mx",
        "m",
        "my"
      ],
      "style": {
        "line": "dashed",
        "thickness": "thin"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "cm",
  "points": {
    "O": [
      0.0,
      0.0,
      0.0
    ],
    "M": [
      2.0,
      3.0,
      2.5
    ],
    "m": [
      2.0,
      3.0,
      0.0
    ],
    "mx": [
      2.0,
      0.0,
      0.0
    ],
    "my": [
      0.0,
      3.0,
      0.0
    ]
  },
  "segments": {
    "Mm": 2.5,
    "mxm": 3.0,
    "mmy": 2.0
  },
  "vectors": {
    "u": {
      "components": [
        2.0,
        3.0,
        2.5
      ],
      "norm": 4.387482
    }
  }
}
```

</details>

## grain_size

Particle-size distribution curves from a sieve analysis (masses or percentages) and hydrometer points: D10, D30, D60, Cu, Cc, fractions, Folk and Ward parameters, the Casagrande plasticity chart, and the USCS, AASHTO and GTR classes; statement or solution.

<a id="grain_size-beach-sand-folk-ward"></a>
### Beach sand folk ward

![grain_size / beach_sand_folk_ward](grain_size/beach_sand_folk_ward.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Beach sand",
  "standard": "wentworth",
  "folk_ward": true,
  "classification": [],
  "samples": [
    {
      "name": "Beach",
      "total_mass": 250,
      "sieves": [
        [
          2,
          0
        ],
        [
          1.4,
          1.2
        ],
        [
          1,
          4.8
        ],
        [
          0.71,
          18.5
        ],
        [
          0.5,
          52.3
        ],
        [
          0.355,
          71.0
        ],
        [
          0.25,
          55.4
        ],
        [
          0.18,
          30.1
        ],
        [
          0.125,
          12.2
        ],
        [
          0.09,
          3.1
        ],
        [
          0.063,
          0.9
        ]
      ],
      "pan": 0.3
    }
  ],
  "show": {
    "histogram": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "wentworth",
  "classification": [],
  "samples": [
    {
      "name": "Beach",
      "total_mass": 250.0,
      "sieved_mass": 249.8,
      "table": [
        {
          "size": 2.0,
          "retained": 0.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 1.4,
          "retained": 1.2,
          "retained_percent": 0.48,
          "cumulative_retained_percent": 0.48,
          "passing": 99.52
        },
        {
          "size": 1.0,
          "retained": 4.8,
          "retained_percent": 1.92,
          "cumulative_retained_percent": 2.4,
          "passing": 97.6
        },
        {
          "size": 0.71,
          "retained": 18.5,
          "retained_percent": 7.4,
          "cumulative_retained_percent": 9.8,
          "passing": 90.2
        },
        {
          "size": 0.5,
          "retained": 52.3,
          "retained_percent": 20.92,
          "cumulative_retained_percent": 30.72,
          "passing": 69.28
        },
        {
          "size": 0.355,
          "retained": 71.0,
          "retained_percent": 28.4,
          "cumulative_retained_percent": 59.12,
          "passing": 40.88
        },
        {
          "size": 0.25,
          "retained": 55.4,
          "retained_percent": 22.16,
          "cumulative_retained_percent": 81.28,
          "passing": 18.72
        },
        {
          "size": 0.18,
          "retained": 30.1,
          "retained_percent": 12.04,
          "cumulative_retained_percent": 93.32,
          "passing": 6.68
        },
        {
          "size": 0.125,
          "retained": 12.2,
          "retained_percent": 4.88,
          "cumulative_retained_percent": 98.2,
          "passing": 1.8
        },
        {
          "size": 0.09,
          "retained": 3.1,
          "retained_percent": 1.24,
          "cumulative_retained_percent": 99.44,
          "passing": 0.56
        },
        {
          "size": 0.063,
          "retained": 0.9,
          "retained_percent": 0.36,
          "cumulative_retained_percent": 99.8,
          "passing": 0.2
        },
        {
          "size": 0.0,
          "retained": 0.3,
          "retained_percent": 0.12,
          "cumulative_retained_percent": 99.92,
          "passing": 0.0
        }
      ],
      "dmax_mm": 2.0,
      "percentiles_mm": {
        "D5": 0.166,
        "D10": 0.202,
        "D15": 0.231,
        "D16": 0.236,
        "D25": 0.28,
        "D30": 0.304,
        "D50": 0.397,
        "D60": 0.445,
        "D75": 0.543,
        "D84": 0.626,
        "D85": 0.637,
        "D90": 0.707,
        "D95": 0.84
      },
      "cu": 2.2,
      "cc": 1.02,
      "grading": "poorly graded",
      "trask_sorting": 1.39,
      "hazen_permeability_m_per_s": 0.000408,
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 0.0,
        "sand": 99.8,
        "silt": null,
        "clay": null
      },
      "fractions_other_standards": {
        "afnor": {
          "cobbles and boulders": 0.0,
          "gravel": 0.0,
          "sand": 99.8,
          "silt": null,
          "clay": null,
          "silt and clay": 0.2
        },
        "astm": {
          "cobbles and boulders": 0.0,
          "gravel": 0.0,
          "sand": 99.68,
          "fines": 0.316
        }
      },
      "passing_percent": {
        "80um": 0.368,
        "75um": 0.316,
        "2mm": 100.0,
        "4.75mm": 100.0,
        "0.425mm": 55.93
      },
      "folk_ward": {
        "phi": {
          "phi5": 0.251,
          "phi16": 0.676,
          "phi25": 0.882,
          "phi50": 1.332,
          "phi75": 1.835,
          "phi84": 2.083,
          "phi95": 2.587
        },
        "mean_phi": 1.364,
        "mean_mm": 0.3886,
        "mean_class": "medium sand",
        "median_phi": 1.332,
        "sorting": 0.706,
        "sorting_class": "moderately well sorted",
        "skewness": 0.071,
        "skewness_class": "symmetrical",
        "kurtosis": 1.004,
        "kurtosis_class": "mesokurtic"
      },
      "moments": {
        "mean_phi": 1.371,
        "sorting": 0.734,
        "skewness": 0.245,
        "kurtosis": 3.426,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    }
  ]
}
```

</details>

<a id="grain_size-clay-hydrometer-and-gravel"></a>
### Clay hydrometer and gravel

![grain_size / clay_hydrometer_and_gravel](grain_size/clay_hydrometer_and_gravel.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Clayey soil and a well-graded gravel",
  "samples": [
    {
      "name": "Clay A",
      "passing": [
        [
          2,
          100
        ],
        [
          1,
          98
        ],
        [
          0.4,
          95
        ],
        [
          0.2,
          91
        ],
        [
          0.08,
          84
        ]
      ],
      "hydrometer": [
        [
          0.05,
          78
        ],
        [
          0.02,
          63
        ],
        [
          0.01,
          52
        ],
        [
          0.005,
          41
        ],
        [
          0.002,
          30
        ],
        [
          0.001,
          22
        ]
      ],
      "liquid_limit": 48,
      "plastic_limit": 22
    },
    {
      "name": "Gravel B",
      "passing": [
        [
          63,
          100
        ],
        [
          40,
          92
        ],
        [
          20,
          70
        ],
        [
          10,
          50
        ],
        [
          5,
          36
        ],
        [
          2,
          24
        ],
        [
          1,
          16
        ],
        [
          0.4,
          9
        ],
        [
          0.2,
          6
        ],
        [
          0.08,
          3
        ]
      ],
      "non_plastic": true
    }
  ],
  "classification": [
    "uscs",
    "aashto",
    "gtr"
  ],
  "show": {
    "histogram": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "afnor",
  "classification": [
    "uscs",
    "aashto",
    "gtr"
  ],
  "samples": [
    {
      "name": "Clay A",
      "table": [
        {
          "size": 2.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 1.0,
          "retained_percent": 2.0,
          "cumulative_retained_percent": 2.0,
          "passing": 98.0
        },
        {
          "size": 0.4,
          "retained_percent": 3.0,
          "cumulative_retained_percent": 5.0,
          "passing": 95.0
        },
        {
          "size": 0.2,
          "retained_percent": 4.0,
          "cumulative_retained_percent": 9.0,
          "passing": 91.0
        },
        {
          "size": 0.08,
          "retained_percent": 7.0,
          "cumulative_retained_percent": 16.0,
          "passing": 84.0
        }
      ],
      "dmax_mm": 2.0,
      "percentiles_mm": {
        "D25": 0.0013,
        "D30": 0.002,
        "D50": 0.00884,
        "D60": 0.0166,
        "D75": 0.0411,
        "D84": 0.08,
        "D85": 0.0886,
        "D90": 0.172,
        "D95": 0.4
      },
      "cu": null,
      "cc": null,
      "cu_note": "the curve stops at 22.0 % passing, above 10 %: D10, Cu and Cc need a finer sieve or a hydrometer test",
      "trask_sorting": 5.63,
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 0.0,
        "sand": 18.79,
        "silt": 51.21,
        "clay": 30.0
      },
      "fractions_other_standards": {
        "astm": {
          "cobbles and boulders": 0.0,
          "gravel": 0.0,
          "sand": 16.69,
          "fines": 83.31
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 0.0,
          "sand": 18.9,
          "silt": 43.35,
          "clay": 37.75
        }
      },
      "passing_percent": {
        "80um": 84.0,
        "75um": 83.31,
        "2mm": 100.0,
        "4.75mm": 100.0,
        "0.425mm": 95.27,
        "2um": 30.0
      },
      "plasticity": {
        "liquid_limit": 48.0,
        "plastic_limit": 22.0,
        "plasticity_index": 26.0,
        "a_line_pi": 20.4,
        "position": "above the A-line",
        "chart_zone": "CL",
        "plasticity": "highly plastic",
        "activity": 0.867,
        "activity_class": "normal"
      },
      "uscs": {
        "fines": 83.3,
        "sand": 16.7,
        "gravel": 0.0,
        "symbol": "CL",
        "name": "lean clay with sand"
      },
      "aashto": {
        "group": "A-7-6",
        "group_index": 23,
        "description": "clayey soil"
      },
      "gtr": {
        "dmax": 2.0,
        "passing_80um": 84.0,
        "passing_2mm": 100.0,
        "class": "A3",
        "basis": "Ip",
        "name": "clays and marly clays, very plastic silts"
      },
      "folk_ward": {
        "phi": {
          "phi5": 1.322,
          "phi16": 3.644,
          "phi25": 4.605,
          "phi50": 6.822,
          "phi75": 9.589
        },
        "percentiles_off_the_curve": [
          "phi84",
          "phi95"
        ]
      },
      "moments": {
        "mean_phi": 1.822,
        "sorting": 1.231,
        "skewness": -0.629,
        "kurtosis": 2.074,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    },
    {
      "name": "Gravel B",
      "table": [
        {
          "size": 63.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 40.0,
          "retained_percent": 8.0,
          "cumulative_retained_percent": 8.0,
          "passing": 92.0
        },
        {
          "size": 20.0,
          "retained_percent": 22.0,
          "cumulative_retained_percent": 30.0,
          "passing": 70.0
        },
        {
          "size": 10.0,
          "retained_percent": 20.0,
          "cumulative_retained_percent": 50.0,
          "passing": 50.0
        },
        {
          "size": 5.0,
          "retained_percent": 14.0,
          "cumulative_retained_percent": 64.0,
          "passing": 36.0
        },
        {
          "size": 2.0,
          "retained_percent": 12.0,
          "cumulative_retained_percent": 76.0,
          "passing": 24.0
        },
        {
          "size": 1.0,
          "retained_percent": 8.0,
          "cumulative_retained_percent": 84.0,
          "passing": 16.0
        },
        {
          "size": 0.4,
          "retained_percent": 7.0,
          "cumulative_retained_percent": 91.0,
          "passing": 9.0
        },
        {
          "size": 0.2,
          "retained_percent": 3.0,
          "cumulative_retained_percent": 94.0,
          "passing": 6.0
        },
        {
          "size": 0.08,
          "retained_percent": 3.0,
          "cumulative_retained_percent": 97.0,
          "passing": 3.0
        }
      ],
      "dmax_mm": 63.0,
      "percentiles_mm": {
        "D5": 0.151,
        "D10": 0.47,
        "D15": 0.898,
        "D16": 1.0,
        "D25": 2.17,
        "D30": 3.29,
        "D50": 10.0,
        "D60": 14.38,
        "D75": 23.37,
        "D84": 30.49,
        "D85": 31.44,
        "D90": 37.07,
        "D95": 46.17
      },
      "cu": 30.63,
      "cc": 1.6,
      "grading": "well graded",
      "trask_sorting": 3.28,
      "hazen_note": "Hazen's k = 0.01 D10^2 (m/s) holds for clean uniform sands only (0.1 <= D10 <= 3 mm, Cu < 5)",
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 76.0,
        "sand": null,
        "sand down to 0.08 mm": 21.0,
        "finer than 0.08 mm": 3.0,
        "silt": null,
        "clay": null
      },
      "fractions_other_standards": {
        "astm": {
          "cobbles and boulders": 0.0,
          "gravel": 64.84,
          "sand": null,
          "sand down to 0.08 mm": 32.16,
          "finer than 0.08 mm": 3.0,
          "fines": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 76.0,
          "sand": null,
          "sand down to 0.08 mm": 21.0,
          "finer than 0.08 mm": 3.0,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 3.0,
        "2mm": 24.0,
        "4.75mm": 35.16,
        "0.425mm": 9.37
      },
      "plasticity": {
        "liquid_limit": null,
        "plastic_limit": null,
        "plasticity_index": 0.0,
        "non_plastic": true
      },
      "uscs": {
        "fines": 3.0,
        "sand": 32.2,
        "gravel": 64.8,
        "note": "the 80 um sieve stands in for 0.075 mm",
        "symbol": "GW",
        "name": "well-graded gravel with sand"
      },
      "aashto": {
        "group": "A-1-a",
        "group_index": 0,
        "description": "stone fragments, gravel and sand",
        "note": "the 80 um sieve stands in for 0.075 mm"
      },
      "gtr": {
        "dmax": 63.0,
        "passing_80um": 3.0,
        "passing_2mm": 24.0,
        "fraction_0_50": 96.3,
        "c_note": "C1 when the 0/50 mm fraction is above 60 to 80 %, C2 below",
        "fraction_0_50_class": [
          "D2",
          "B3",
          "B4"
        ],
        "class": "C1",
        "name": "coarse soil with fines",
        "missing": "the class of the 0/50 mm fraction (VBS (methylene blue value))"
      },
      "folk_ward": {
        "phi": {
          "phi5": -5.529,
          "phi16": -4.93,
          "phi25": -4.547,
          "phi50": -3.322,
          "phi75": -1.119,
          "phi84": 0.0,
          "phi95": 2.731
        },
        "mean_phi": -2.751,
        "mean_mm": 6.7306,
        "mean_class": "pebbles",
        "median_phi": -3.322,
        "sorting": 2.484,
        "sorting_class": "very poorly sorted",
        "skewness": 0.407,
        "skewness_class": "very fine skewed",
        "kurtosis": 0.988,
        "kurtosis_class": "mesokurtic"
      },
      "moments": {
        "mean_phi": -2.805,
        "sorting": 2.229,
        "skewness": 0.839,
        "kurtosis": 2.885,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    }
  ]
}
```

</details>

<a id="grain_size-fine-soils-french-chart"></a>
### Fine soils french chart

![grain_size / fine_soils_french_chart](grain_size/fine_soils_french_chart.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Fine soils on the Casagrande chart",
  "language": "fr",
  "samples": [
    {
      "name": "Clay A",
      "liquid_limit": 62,
      "plastic_limit": 27
    },
    {
      "name": "Silt B",
      "liquid_limit": 35,
      "plastic_limit": 27
    },
    {
      "name": "Clay C",
      "liquid_limit": 30,
      "plastic_limit": 14
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "afnor",
  "classification": [
    "uscs",
    "gtr"
  ],
  "samples": [
    {
      "name": "Clay A",
      "plasticity": {
        "liquid_limit": 62.0,
        "plastic_limit": 27.0,
        "plasticity_index": 35.0,
        "a_line_pi": 30.7,
        "position": "above the A-line",
        "chart_zone": "CH",
        "plasticity": "highly plastic"
      },
      "uscs": {
        "symbol": "CH",
        "name": "fat clay",
        "basis": "limits only (no grading)"
      },
      "gtr": {
        "class": null,
        "missing": "the grading (Dmax and the passing at 80 um)",
        "if_fine": "A3"
      }
    },
    {
      "name": "Silt B",
      "plasticity": {
        "liquid_limit": 35.0,
        "plastic_limit": 27.0,
        "plasticity_index": 8.0,
        "a_line_pi": 10.9,
        "position": "below the A-line",
        "chart_zone": "ML",
        "plasticity": "plastic"
      },
      "uscs": {
        "symbol": "ML",
        "name": "silt",
        "basis": "limits only (no grading)"
      },
      "gtr": {
        "class": null,
        "missing": "the grading (Dmax and the passing at 80 um)",
        "if_fine": "A1"
      }
    },
    {
      "name": "Clay C",
      "plasticity": {
        "liquid_limit": 30.0,
        "plastic_limit": 14.0,
        "plasticity_index": 16.0,
        "a_line_pi": 7.3,
        "position": "above the A-line",
        "chart_zone": "CL",
        "plasticity": "plastic"
      },
      "uscs": {
        "symbol": "CL",
        "name": "lean clay",
        "basis": "limits only (no grading)"
      },
      "gtr": {
        "class": null,
        "missing": "the grading (Dmax and the passing at 80 um)",
        "if_fine": "A2"
      }
    }
  ]
}
```

</details>

<a id="grain_size-lateritic-gravel-gtr"></a>
### Lateritic gravel gtr

![grain_size / lateritic_gravel_gtr](grain_size/lateritic_gravel_gtr.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Lateritic gravel, Douala (GTR)",
  "language": "fr",
  "classification": [
    "gtr",
    "uscs"
  ],
  "samples": [
    {
      "name": "Laterite",
      "total_mass": 5000,
      "sieves": [
        [
          31.5,
          0
        ],
        [
          20,
          410
        ],
        [
          10,
          980
        ],
        [
          5,
          720
        ],
        [
          2,
          610
        ],
        [
          1,
          330
        ],
        [
          0.4,
          410
        ],
        [
          0.2,
          250
        ],
        [
          0.08,
          290
        ]
      ],
      "pan": 995,
      "liquid_limit": 41,
      "plastic_limit": 24,
      "vbs": 1.8
    }
  ],
  "show": {
    "table": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "afnor",
  "classification": [
    "gtr",
    "uscs"
  ],
  "samples": [
    {
      "name": "Laterite",
      "total_mass": 5000.0,
      "sieved_mass": 4995.0,
      "table": [
        {
          "size": 31.5,
          "retained": 0.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 20.0,
          "retained": 410.0,
          "retained_percent": 8.2,
          "cumulative_retained_percent": 8.2,
          "passing": 91.8
        },
        {
          "size": 10.0,
          "retained": 980.0,
          "retained_percent": 19.6,
          "cumulative_retained_percent": 27.8,
          "passing": 72.2
        },
        {
          "size": 5.0,
          "retained": 720.0,
          "retained_percent": 14.4,
          "cumulative_retained_percent": 42.2,
          "passing": 57.8
        },
        {
          "size": 2.0,
          "retained": 610.0,
          "retained_percent": 12.2,
          "cumulative_retained_percent": 54.4,
          "passing": 45.6
        },
        {
          "size": 1.0,
          "retained": 330.0,
          "retained_percent": 6.6,
          "cumulative_retained_percent": 61.0,
          "passing": 39.0
        },
        {
          "size": 0.4,
          "retained": 410.0,
          "retained_percent": 8.2,
          "cumulative_retained_percent": 69.2,
          "passing": 30.8
        },
        {
          "size": 0.2,
          "retained": 250.0,
          "retained_percent": 5.0,
          "cumulative_retained_percent": 74.2,
          "passing": 25.8
        },
        {
          "size": 0.08,
          "retained": 290.0,
          "retained_percent": 5.8,
          "cumulative_retained_percent": 80.0,
          "passing": 20.0
        },
        {
          "size": 0.0,
          "retained": 995.0,
          "retained_percent": 19.9,
          "cumulative_retained_percent": 99.9,
          "passing": 0.0
        }
      ],
      "dmax_mm": 31.5,
      "percentiles_mm": {
        "D25": 0.177,
        "D30": 0.361,
        "D50": 2.91,
        "D60": 5.66,
        "D75": 11.13,
        "D84": 15.05,
        "D85": 15.56,
        "D90": 18.59,
        "D95": 23.43
      },
      "cu": null,
      "cc": null,
      "cu_note": "the curve stops at 20.0 % passing, above 10 %: D10, Cu and Cc need a finer sieve or a hydrometer test",
      "trask_sorting": 7.92,
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 54.4,
        "sand": null,
        "sand down to 0.08 mm": 25.6,
        "finer than 0.08 mm": 20.0,
        "silt": null,
        "clay": null
      },
      "fractions_other_standards": {
        "astm": {
          "cobbles and boulders": 0.0,
          "gravel": 43.06,
          "sand": null,
          "sand down to 0.08 mm": 36.94,
          "finer than 0.08 mm": 20.0,
          "fines": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 54.4,
          "sand": null,
          "sand down to 0.08 mm": 25.6,
          "finer than 0.08 mm": 20.0,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 20.0,
        "2mm": 45.6,
        "4.75mm": 56.94,
        "0.425mm": 31.3
      },
      "plasticity": {
        "liquid_limit": 41.0,
        "plastic_limit": 24.0,
        "plasticity_index": 17.0,
        "a_line_pi": 15.3,
        "position": "above the A-line",
        "chart_zone": "CL",
        "plasticity": "highly plastic"
      },
      "vbs": 1.8,
      "uscs": {
        "fines": 20.0,
        "sand": 36.9,
        "gravel": 43.1,
        "note": "the 80 um sieve stands in for 0.075 mm",
        "symbol": "GC",
        "name": "clayey gravel with sand"
      },
      "gtr": {
        "dmax": 31.5,
        "passing_80um": 20.0,
        "passing_2mm": 45.6,
        "class": "B6",
        "name": "clayey to very clayey sands and gravels"
      },
      "folk_ward": {
        "phi": {
          "phi5": -4.55,
          "phi16": -3.911,
          "phi25": -3.476,
          "phi50": -1.54,
          "phi75": 2.495
        },
        "percentiles_off_the_curve": [
          "phi84",
          "phi95"
        ]
      },
      "moments": {
        "mean_phi": -0.63,
        "sorting": 3.144,
        "skewness": 0.385,
        "kurtosis": 1.644,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    }
  ]
}
```

</details>

<a id="grain_size-road-materials-astm"></a>
### Road materials astm

![grain_size / road_materials_astm](grain_size/road_materials_astm.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Road materials (ASTM sieves)",
  "standard": "astm",
  "direction": "decreasing",
  "classification": [
    "uscs",
    "aashto"
  ],
  "samples": [
    {
      "name": "Crushed stone",
      "passing": [
        [
          "1.5in",
          100
        ],
        [
          "1in",
          88
        ],
        [
          "3/4in",
          76
        ],
        [
          "3/8in",
          55
        ],
        [
          "no4",
          41
        ],
        [
          "no10",
          28
        ],
        [
          "no40",
          14
        ],
        [
          "no200",
          6
        ]
      ],
      "liquid_limit": 22,
      "plastic_limit": 19
    },
    {
      "name": "River sand",
      "passing": [
        [
          "3/8in",
          100
        ],
        [
          "no4",
          97
        ],
        [
          "no10",
          88
        ],
        [
          "no40",
          62
        ],
        [
          "no100",
          14
        ],
        [
          "no200",
          4
        ]
      ],
      "non_plastic": true
    },
    {
      "name": "Silty clay",
      "passing": [
        [
          "no10",
          100
        ],
        [
          "no40",
          96
        ],
        [
          "no200",
          72
        ]
      ],
      "liquid_limit": 36,
      "plastic_limit": 21
    }
  ],
  "show": {
    "sieve_numbers": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "astm",
  "classification": [
    "uscs",
    "aashto"
  ],
  "samples": [
    {
      "name": "Crushed stone",
      "table": [
        {
          "size": 37.5,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 25.0,
          "retained_percent": 12.0,
          "cumulative_retained_percent": 12.0,
          "passing": 88.0
        },
        {
          "size": 19.0,
          "retained_percent": 12.0,
          "cumulative_retained_percent": 24.0,
          "passing": 76.0
        },
        {
          "size": 9.5,
          "retained_percent": 21.0,
          "cumulative_retained_percent": 45.0,
          "passing": 55.0
        },
        {
          "size": 4.75,
          "retained_percent": 14.0,
          "cumulative_retained_percent": 59.0,
          "passing": 41.0
        },
        {
          "size": 2.0,
          "retained_percent": 13.0,
          "cumulative_retained_percent": 72.0,
          "passing": 28.0
        },
        {
          "size": 0.425,
          "retained_percent": 14.0,
          "cumulative_retained_percent": 86.0,
          "passing": 14.0
        },
        {
          "size": 0.075,
          "retained_percent": 8.0,
          "cumulative_retained_percent": 94.0,
          "passing": 6.0
        }
      ],
      "dmax_mm": 37.5,
      "percentiles_mm": {
        "D10": 0.2,
        "D15": 0.491,
        "D16": 0.563,
        "D25": 1.54,
        "D30": 2.34,
        "D50": 7.65,
        "D60": 11.49,
        "D75": 18.49,
        "D84": 22.74,
        "D85": 23.25,
        "D90": 26.48,
        "D95": 31.34
      },
      "cu": 57.31,
      "cc": 2.38,
      "grading": "well graded",
      "trask_sorting": 3.47,
      "hazen_note": "Hazen's k = 0.01 D10^2 (m/s) holds for clean uniform sands only (0.1 <= D10 <= 3 mm, Cu < 5)",
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 59.0,
        "sand": 35.0,
        "fines": 6.0
      },
      "fractions_other_standards": {
        "afnor": {
          "cobbles and boulders": 0.0,
          "gravel": 72.0,
          "sand": null,
          "sand down to 0.075 mm": 22.0,
          "finer than 0.075 mm": 6.0,
          "silt": null,
          "clay": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 72.0,
          "sand": null,
          "sand down to 0.075 mm": 22.0,
          "finer than 0.075 mm": 6.0,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 6.29,
        "75um": 6.0,
        "2mm": 28.0,
        "4.75mm": 41.0,
        "0.425mm": 14.0
      },
      "plasticity": {
        "liquid_limit": 22.0,
        "plastic_limit": 19.0,
        "plasticity_index": 3.0,
        "a_line_pi": 1.5,
        "position": "above the A-line",
        "chart_zone": "ML",
        "plasticity": "slightly plastic"
      },
      "uscs": {
        "fines": 6.0,
        "sand": 35.0,
        "gravel": 59.0,
        "symbol": "GW-GM",
        "name": "well-graded gravel with silt and sand",
        "dual": true
      },
      "aashto": {
        "group": "A-1-a",
        "group_index": 0,
        "description": "stone fragments, gravel and sand"
      },
      "folk_ward": {
        "phi": {
          "phi5": -4.97,
          "phi16": -4.507,
          "phi25": -4.209,
          "phi50": -2.936,
          "phi75": -0.621,
          "phi84": 0.829
        },
        "mean_phi": -2.205,
        "mean_mm": 4.6104,
        "mean_class": "pebbles",
        "median_phi": -2.936,
        "graphic_sorting": 2.668,
        "percentiles_off_the_curve": [
          "phi95"
        ]
      },
      "moments": {
        "mean_phi": -2.44,
        "sorting": 2.199,
        "skewness": 0.866,
        "kurtosis": 2.745,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    },
    {
      "name": "River sand",
      "table": [
        {
          "size": 9.5,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 4.75,
          "retained_percent": 3.0,
          "cumulative_retained_percent": 3.0,
          "passing": 97.0
        },
        {
          "size": 2.0,
          "retained_percent": 9.0,
          "cumulative_retained_percent": 12.0,
          "passing": 88.0
        },
        {
          "size": 0.425,
          "retained_percent": 26.0,
          "cumulative_retained_percent": 38.0,
          "passing": 62.0
        },
        {
          "size": 0.15,
          "retained_percent": 48.0,
          "cumulative_retained_percent": 86.0,
          "passing": 14.0
        },
        {
          "size": 0.075,
          "retained_percent": 10.0,
          "cumulative_retained_percent": 96.0,
          "passing": 4.0
        }
      ],
      "dmax_mm": 9.5,
      "percentiles_mm": {
        "D5": 0.0811,
        "D10": 0.126,
        "D15": 0.155,
        "D16": 0.159,
        "D25": 0.197,
        "D30": 0.218,
        "D50": 0.319,
        "D60": 0.401,
        "D75": 0.737,
        "D84": 1.45,
        "D85": 1.58,
        "D90": 2.33,
        "D95": 3.72
      },
      "cu": 3.17,
      "cc": 0.936,
      "grading": "poorly graded",
      "trask_sorting": 1.93,
      "hazen_permeability_m_per_s": 0.00016,
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 3.0,
        "sand": 93.0,
        "fines": 4.0
      },
      "fractions_other_standards": {
        "afnor": {
          "cobbles and boulders": 0.0,
          "gravel": 12.0,
          "sand": null,
          "sand down to 0.075 mm": 84.0,
          "finer than 0.075 mm": 4.0,
          "silt": null,
          "clay": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 12.0,
          "sand": null,
          "sand down to 0.075 mm": 84.0,
          "finer than 0.075 mm": 4.0,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 4.84,
        "75um": 4.0,
        "2mm": 88.0,
        "4.75mm": 97.0,
        "0.425mm": 62.0
      },
      "plasticity": {
        "liquid_limit": null,
        "plastic_limit": null,
        "plasticity_index": 0.0,
        "non_plastic": true
      },
      "uscs": {
        "fines": 4.0,
        "sand": 93.0,
        "gravel": 3.0,
        "symbol": "SP",
        "name": "poorly graded sand"
      },
      "aashto": {
        "group": "A-3",
        "group_index": 0,
        "description": "fine sand"
      },
      "folk_ward": {
        "phi": {
          "phi5": -1.896,
          "phi16": -0.533,
          "phi25": 0.44,
          "phi50": 1.651,
          "phi75": 2.343,
          "phi84": 2.649,
          "phi95": 3.625
        },
        "mean_phi": 1.255,
        "mean_mm": 0.4189,
        "mean_class": "medium sand",
        "median_phi": 1.651,
        "sorting": 1.632,
        "sorting_class": "poorly sorted",
        "skewness": -0.329,
        "skewness_class": "very coarse skewed",
        "kurtosis": 1.189,
        "kurtosis_class": "leptokurtic"
      },
      "moments": {
        "mean_phi": 1.124,
        "sorting": 1.512,
        "skewness": -0.789,
        "kurtosis": 2.866,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    },
    {
      "name": "Silty clay",
      "table": [
        {
          "size": 2.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 0.425,
          "retained_percent": 4.0,
          "cumulative_retained_percent": 4.0,
          "passing": 96.0
        },
        {
          "size": 0.075,
          "retained_percent": 24.0,
          "cumulative_retained_percent": 28.0,
          "passing": 72.0
        }
      ],
      "dmax_mm": 2.0,
      "percentiles_mm": {
        "D75": 0.0922,
        "D84": 0.163,
        "D85": 0.174,
        "D90": 0.244,
        "D95": 0.377
      },
      "cu": null,
      "cc": null,
      "cu_note": "the curve stops at 72.0 % passing, above 10 %: D10, Cu and Cc need a finer sieve or a hydrometer test",
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 0.0,
        "sand": 28.0,
        "fines": 72.0
      },
      "fractions_other_standards": {
        "afnor": {
          "cobbles and boulders": 0.0,
          "gravel": 0.0,
          "sand": null,
          "sand down to 0.075 mm": 28.0,
          "finer than 0.075 mm": 72.0,
          "silt": null,
          "clay": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 0.0,
          "sand": null,
          "sand down to 0.075 mm": 28.0,
          "finer than 0.075 mm": 72.0,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 72.91,
        "75um": 72.0,
        "2mm": 100.0,
        "4.75mm": 100.0,
        "0.425mm": 96.0
      },
      "plasticity": {
        "liquid_limit": 36.0,
        "plastic_limit": 21.0,
        "plasticity_index": 15.0,
        "a_line_pi": 11.7,
        "position": "above the A-line",
        "chart_zone": "CL",
        "plasticity": "plastic"
      },
      "uscs": {
        "fines": 72.0,
        "sand": 28.0,
        "gravel": 0.0,
        "symbol": "CL",
        "name": "lean clay with sand"
      },
      "aashto": {
        "group": "A-6",
        "group_index": 10,
        "description": "clayey soil"
      },
      "folk_ward": {
        "phi": {
          "phi5": 1.409,
          "phi16": 2.615,
          "phi25": 3.439
        },
        "percentiles_off_the_curve": [
          "phi50",
          "phi75",
          "phi84",
          "phi95"
        ]
      },
      "moments": {
        "mean_phi": 2.147,
        "sorting": 0.829,
        "skewness": -2.041,
        "kurtosis": 5.167,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    }
  ]
}
```

</details>

<a id="grain_size-sandy-soil-sieve-masses"></a>
### Sandy soil sieve masses

![grain_size / sandy_soil_sieve_masses](grain_size/sandy_soil_sieve_masses.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Sandy soil: sieve analysis by masses",
  "samples": [
    {
      "name": "S1",
      "total_mass": 2000,
      "sieves": [
        [
          20,
          0
        ],
        [
          10,
          85
        ],
        [
          5,
          210
        ],
        [
          2,
          330
        ],
        [
          1,
          280
        ],
        [
          0.5,
          300
        ],
        [
          0.25,
          260
        ],
        [
          0.125,
          180
        ],
        [
          0.08,
          95
        ]
      ],
      "pan": 255,
      "liquid_limit": 32,
      "plastic_limit": 21
    }
  ],
  "show": {
    "table": true,
    "histogram": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "afnor",
  "classification": [
    "uscs",
    "gtr"
  ],
  "samples": [
    {
      "name": "S1",
      "total_mass": 2000.0,
      "sieved_mass": 1995.0,
      "table": [
        {
          "size": 20.0,
          "retained": 0.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 10.0,
          "retained": 85.0,
          "retained_percent": 4.25,
          "cumulative_retained_percent": 4.25,
          "passing": 95.75
        },
        {
          "size": 5.0,
          "retained": 210.0,
          "retained_percent": 10.5,
          "cumulative_retained_percent": 14.75,
          "passing": 85.25
        },
        {
          "size": 2.0,
          "retained": 330.0,
          "retained_percent": 16.5,
          "cumulative_retained_percent": 31.25,
          "passing": 68.75
        },
        {
          "size": 1.0,
          "retained": 280.0,
          "retained_percent": 14.0,
          "cumulative_retained_percent": 45.25,
          "passing": 54.75
        },
        {
          "size": 0.5,
          "retained": 300.0,
          "retained_percent": 15.0,
          "cumulative_retained_percent": 60.25,
          "passing": 39.75
        },
        {
          "size": 0.25,
          "retained": 260.0,
          "retained_percent": 13.0,
          "cumulative_retained_percent": 73.25,
          "passing": 26.75
        },
        {
          "size": 0.125,
          "retained": 180.0,
          "retained_percent": 9.0,
          "cumulative_retained_percent": 82.25,
          "passing": 17.75
        },
        {
          "size": 0.08,
          "retained": 95.0,
          "retained_percent": 4.75,
          "cumulative_retained_percent": 87.0,
          "passing": 13.0
        },
        {
          "size": 0.0,
          "retained": 255.0,
          "retained_percent": 12.75,
          "cumulative_retained_percent": 99.75,
          "passing": 0.0
        }
      ],
      "dmax_mm": 20.0,
      "percentiles_mm": {
        "D15": 0.097,
        "D16": 0.107,
        "D25": 0.223,
        "D30": 0.303,
        "D50": 0.803,
        "D60": 1.29,
        "D75": 2.79,
        "D84": 4.64,
        "D85": 4.93,
        "D90": 6.64,
        "D95": 9.36
      },
      "cu": null,
      "cc": null,
      "cu_note": "the curve stops at 13.0 % passing, above 10 %: D10, Cu and Cc need a finer sieve or a hydrometer test",
      "trask_sorting": 3.54,
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 31.25,
        "sand": null,
        "sand down to 0.08 mm": 55.75,
        "finer than 0.08 mm": 13.0,
        "silt": null,
        "clay": null
      },
      "fractions_other_standards": {
        "astm": {
          "cobbles and boulders": 0.0,
          "gravel": 15.61,
          "sand": null,
          "sand down to 0.08 mm": 71.39,
          "finer than 0.08 mm": 13.0,
          "fines": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 31.25,
          "sand": null,
          "sand down to 0.08 mm": 55.75,
          "finer than 0.08 mm": 13.0,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 13.0,
        "2mm": 68.75,
        "4.75mm": 84.39,
        "0.425mm": 36.48
      },
      "plasticity": {
        "liquid_limit": 32.0,
        "plastic_limit": 21.0,
        "plasticity_index": 11.0,
        "a_line_pi": 8.8,
        "position": "above the A-line",
        "chart_zone": "CL",
        "plasticity": "plastic"
      },
      "uscs": {
        "fines": 13.0,
        "sand": 71.4,
        "gravel": 15.6,
        "note": "the 80 um sieve stands in for 0.075 mm",
        "symbol": "SC",
        "name": "clayey sand with gravel"
      },
      "gtr": {
        "dmax": 20.0,
        "passing_80um": 13.0,
        "passing_2mm": 68.7,
        "class": "B5",
        "name": "very silty sands and gravels"
      },
      "folk_ward": {
        "phi": {
          "phi5": -3.226,
          "phi16": -2.214,
          "phi25": -1.48,
          "phi50": 0.317,
          "phi75": 2.167,
          "phi84": 3.227
        },
        "mean_phi": 0.443,
        "mean_mm": 0.7355,
        "mean_class": "coarse sand",
        "median_phi": 0.317,
        "graphic_sorting": 2.72,
        "percentiles_off_the_curve": [
          "phi95"
        ]
      },
      "moments": {
        "mean_phi": 0.379,
        "sorting": 2.329,
        "skewness": 0.076,
        "kurtosis": 1.991,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    }
  ]
}
```

</details>

<a id="grain_size-statement-sieve-analysis"></a>
### Statement sieve analysis

![grain_size / statement_sieve_analysis](grain_size/statement_sieve_analysis.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: sieve analysis",
  "statement": true,
  "samples": [
    {
      "name": "Sample 1",
      "total_mass": 1500,
      "sieves": [
        [
          10,
          0
        ],
        [
          5,
          45
        ],
        [
          2,
          160
        ],
        [
          1,
          270
        ],
        [
          0.5,
          330
        ],
        [
          0.25,
          290
        ],
        [
          0.125,
          200
        ],
        [
          0.08,
          90
        ]
      ],
      "pan": 110,
      "liquid_limit": 28,
      "plastic_limit": 19
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "standard": "afnor",
  "classification": [
    "uscs",
    "gtr"
  ],
  "samples": [
    {
      "name": "Sample 1",
      "total_mass": 1500.0,
      "sieved_mass": 1495.0,
      "table": [
        {
          "size": 10.0,
          "retained": 0.0,
          "retained_percent": 0.0,
          "cumulative_retained_percent": 0.0,
          "passing": 100.0
        },
        {
          "size": 5.0,
          "retained": 45.0,
          "retained_percent": 3.0,
          "cumulative_retained_percent": 3.0,
          "passing": 97.0
        },
        {
          "size": 2.0,
          "retained": 160.0,
          "retained_percent": 10.667,
          "cumulative_retained_percent": 13.667,
          "passing": 86.333
        },
        {
          "size": 1.0,
          "retained": 270.0,
          "retained_percent": 18.0,
          "cumulative_retained_percent": 31.667,
          "passing": 68.333
        },
        {
          "size": 0.5,
          "retained": 330.0,
          "retained_percent": 22.0,
          "cumulative_retained_percent": 53.667,
          "passing": 46.333
        },
        {
          "size": 0.25,
          "retained": 290.0,
          "retained_percent": 19.333,
          "cumulative_retained_percent": 73.0,
          "passing": 27.0
        },
        {
          "size": 0.125,
          "retained": 200.0,
          "retained_percent": 13.333,
          "cumulative_retained_percent": 86.333,
          "passing": 13.667
        },
        {
          "size": 0.08,
          "retained": 90.0,
          "retained_percent": 6.0,
          "cumulative_retained_percent": 92.333,
          "passing": 7.667
        },
        {
          "size": 0.0,
          "retained": 110.0,
          "retained_percent": 7.333,
          "cumulative_retained_percent": 99.667,
          "passing": 0.0
        }
      ],
      "dmax_mm": 10.0,
      "percentiles_mm": {
        "D10": 0.0961,
        "D15": 0.136,
        "D16": 0.144,
        "D25": 0.229,
        "D30": 0.282,
        "D50": 0.563,
        "D60": 0.765,
        "D75": 1.26,
        "D84": 1.79,
        "D85": 1.87,
        "D90": 2.5,
        "D95": 3.93
      },
      "cu": 7.96,
      "cc": 1.08,
      "grading": "well graded",
      "trask_sorting": 2.35,
      "hazen_note": "Hazen's k = 0.01 D10^2 (m/s) holds for clean uniform sands only (0.1 <= D10 <= 3 mm, Cu < 5)",
      "fractions_percent": {
        "cobbles and boulders": 0.0,
        "gravel": 13.67,
        "sand": null,
        "sand down to 0.08 mm": 78.67,
        "finer than 0.08 mm": 7.67,
        "silt": null,
        "clay": null
      },
      "fractions_other_standards": {
        "astm": {
          "cobbles and boulders": 0.0,
          "gravel": 3.41,
          "sand": null,
          "sand down to 0.08 mm": 88.92,
          "finer than 0.08 mm": 7.67,
          "fines": null
        },
        "wentworth": {
          "cobbles and boulders": 0.0,
          "gravel": 13.67,
          "sand": null,
          "sand down to 0.08 mm": 78.67,
          "finer than 0.08 mm": 7.67,
          "silt": null,
          "clay": null
        }
      },
      "passing_percent": {
        "80um": 7.67,
        "2mm": 86.33,
        "4.75mm": 96.59,
        "0.425mm": 41.49
      },
      "plasticity": {
        "liquid_limit": 28.0,
        "plastic_limit": 19.0,
        "plasticity_index": 9.0,
        "a_line_pi": 5.8,
        "position": "above the A-line",
        "chart_zone": "CL",
        "plasticity": "plastic"
      },
      "uscs": {
        "fines": 7.7,
        "sand": 88.9,
        "gravel": 3.4,
        "note": "the 80 um sieve stands in for 0.075 mm",
        "symbol": "SW-SC",
        "name": "well-graded sand with clay",
        "dual": true
      },
      "gtr": {
        "dmax": 10.0,
        "passing_80um": 7.7,
        "passing_2mm": 86.3,
        "class": null,
        "candidates": [
          "D1",
          "B1",
          "B2"
        ],
        "missing": "VBS (methylene blue value)"
      },
      "folk_ward": {
        "phi": {
          "phi5": -1.973,
          "phi16": -0.836,
          "phi25": -0.333,
          "phi50": 0.828,
          "phi75": 2.126,
          "phi84": 2.798
        },
        "mean_phi": 0.93,
        "mean_mm": 0.5248,
        "mean_class": "coarse sand",
        "median_phi": 0.828,
        "graphic_sorting": 1.817,
        "percentiles_off_the_curve": [
          "phi95"
        ]
      },
      "moments": {
        "mean_phi": 0.888,
        "sorting": 1.746,
        "skewness": 0.04,
        "kurtosis": 2.391,
        "note": "class midpoints; the top and pan classes are taken one phi wide"
      }
    }
  ]
}
```

</details>

## graph

Graphs (vertices and edges), directed or not, weighted or not.

<a id="graph-directed-cycle"></a>
### Directed cycle

![graph / directed_cycle](graph/directed_cycle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "Normal",
  "nodes": [
    {
      "id": "A",
      "label": "A",
      "x": 0,
      "y": 0
    },
    {
      "id": "B",
      "label": "B",
      "x": 4,
      "y": 0
    },
    {
      "id": "C",
      "label": "C",
      "x": 2,
      "y": 3
    }
  ],
  "edges": [
    {
      "source": "A",
      "target": "B"
    },
    {
      "source": "B",
      "target": "C"
    },
    {
      "source": "C",
      "target": "A",
      "style_options": "bend right=20"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vertices": 3,
  "edges": 3,
  "directed": true,
  "degree": {
    "A": 2,
    "B": 2,
    "C": 2
  },
  "out_degree": {
    "A": 1,
    "B": 1,
    "C": 1
  },
  "in_degree": {
    "A": 1,
    "B": 1,
    "C": 1
  }
}
```

</details>

<a id="graph-undirected-k4"></a>
### Undirected k4

![graph / undirected_k4](graph/undirected_k4.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "Shade",
  "nodes": [
    {
      "id": "v1",
      "label": "v_1",
      "x": 0,
      "y": 0
    },
    {
      "id": "v2",
      "label": "v_2",
      "x": 3,
      "y": 0
    },
    {
      "id": "v3",
      "label": "v_3",
      "x": 3,
      "y": 3
    },
    {
      "id": "v4",
      "label": "v_4",
      "x": 0,
      "y": 3
    }
  ],
  "edges": [
    {
      "source": "v1",
      "target": "v2",
      "directed": false
    },
    {
      "source": "v2",
      "target": "v3",
      "directed": false
    },
    {
      "source": "v3",
      "target": "v4",
      "directed": false
    },
    {
      "source": "v4",
      "target": "v1",
      "directed": false
    },
    {
      "source": "v1",
      "target": "v3",
      "directed": false
    },
    {
      "source": "v2",
      "target": "v4",
      "directed": false
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vertices": 4,
  "edges": 6,
  "directed": false,
  "degree": {
    "v1": 3,
    "v2": 3,
    "v3": 3,
    "v4": 3
  }
}
```

</details>

<a id="graph-weighted-digraph"></a>
### Weighted digraph

![graph / weighted_digraph](graph/weighted_digraph.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "Normal",
  "nodes": [
    {
      "id": "a",
      "label": "a",
      "x": 0,
      "y": 2
    },
    {
      "id": "b",
      "label": "b",
      "x": 2,
      "y": 3.5
    },
    {
      "id": "c",
      "label": "c",
      "x": 5,
      "y": 3.5
    },
    {
      "id": "d",
      "label": "d",
      "x": 2.5,
      "y": 2
    },
    {
      "id": "e",
      "label": "e",
      "x": 1.5,
      "y": 0
    },
    {
      "id": "f",
      "label": "f",
      "x": 4,
      "y": 0
    },
    {
      "id": "g",
      "label": "g",
      "x": 6,
      "y": 0.5
    },
    {
      "id": "h",
      "label": "h",
      "x": 6,
      "y": 2.5
    }
  ],
  "edges": [
    {
      "source": "a",
      "target": "b",
      "weight": "8"
    },
    {
      "source": "a",
      "target": "d",
      "weight": "3"
    },
    {
      "source": "a",
      "target": "e",
      "weight": "2"
    },
    {
      "source": "b",
      "target": "d",
      "weight": "1"
    },
    {
      "source": "c",
      "target": "b",
      "weight": "1",
      "style_options": "bend right=15"
    },
    {
      "source": "d",
      "target": "c",
      "weight": "3"
    },
    {
      "source": "d",
      "target": "f",
      "weight": "2"
    },
    {
      "source": "f",
      "target": "e",
      "weight": "7",
      "style_options": "bend left=15"
    },
    {
      "source": "f",
      "target": "g",
      "weight": "1"
    },
    {
      "source": "f",
      "target": "h",
      "weight": "3"
    },
    {
      "source": "h",
      "target": "c",
      "weight": "5"
    },
    {
      "source": "g",
      "target": "h",
      "weight": "1"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vertices": 8,
  "edges": 12,
  "directed": true,
  "degree": {
    "a": 3,
    "b": 3,
    "c": 3,
    "d": 4,
    "e": 2,
    "f": 4,
    "g": 2,
    "h": 3
  },
  "out_degree": {
    "a": 3,
    "b": 1,
    "c": 1,
    "d": 2,
    "e": 0,
    "f": 3,
    "g": 1,
    "h": 1
  },
  "in_degree": {
    "a": 0,
    "b": 2,
    "c": 2,
    "d": 2,
    "e": 2,
    "f": 1,
    "g": 1,
    "h": 2
  },
  "total_weight": 37.0
}
```

</details>

## induction

Electromagnetic induction: rod on rails, magnet and coil (Lenz's law), frame that crosses a field, alternator, coil in a changing field, self-induction, transformer, with fluxes, emfs, currents and forces computed and drawn against time.

<a id="induction-alternator"></a>
### Alternator

![induction / alternator](induction/alternator.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "rotating_coil",
    "field": 0.2,
    "turns": 100,
    "area": 50,
    "speed_rpm": 3000,
    "resistance": 50
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rotating_coil",
  "formulas": {
    "flux": "Phi = N B S cos(omega t + phi0)",
    "emf": "e = N B S omega sin(omega t + phi0)",
    "peak": "Em = N B S omega",
    "rms": "E = Em / sqrt(2)"
  },
  "omega_rad_per_s": 314.2,
  "frequency_Hz": 50.0,
  "period_s": 0.02,
  "largest_flux_Wb": 0.1,
  "peak_emf_V": 31.42,
  "rms_emf_V": 22.21,
  "rms_current_A": 0.4443,
  "mean_power_W": 9.87
}
```

</details>

<a id="induction-changing-field"></a>
### Changing field

![induction / changing_field](induction/changing_field.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "changing_field",
    "points": [
      [
        0,
        0
      ],
      [
        2,
        0.4
      ],
      [
        5,
        0.4
      ],
      [
        6,
        0
      ]
    ],
    "turns": 200,
    "area": 25,
    "resistance": 10
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "changing_field",
  "formulas": {
    "flux": "Phi = N B S cos(theta)",
    "emf": "e = -N S cos(theta) dB/dt"
  },
  "pieces": [
    {
      "from_s": 0.0,
      "to_s": 2.0,
      "emf_V": -0.1,
      "current_A": -0.01
    },
    {
      "from_s": 2.0,
      "to_s": 5.0,
      "emf_V": -0.0,
      "current_A": -0.0
    },
    {
      "from_s": 5.0,
      "to_s": 6.0,
      "emf_V": 0.2,
      "current_A": 0.02
    }
  ],
  "largest_flux_Wb": 0.2
}
```

</details>

<a id="induction-lenz-magnet-away"></a>
### Lenz magnet away

![induction / lenz_magnet_away](induction/lenz_magnet_away.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "magnet_coil",
    "pole": "N",
    "motion": "away",
    "turns": 500,
    "flux_change": 2e-05,
    "duration": 0.1,
    "resistance": 20
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnet_coil",
  "face_near_the_magnet": "S",
  "effect": "the coil attracts the magnet",
  "current_on_the_front_of_the_coil": "down",
  "formulas": {
    "emf": "e = -N dPhi/dt"
  },
  "mean_emf_V": 0.1,
  "mean_current_A": 0.005
}
```

</details>

<a id="induction-lenz-magnet-towards"></a>
### Lenz magnet towards

![induction / lenz_magnet_towards](induction/lenz_magnet_towards.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "magnet_coil",
    "pole": "N",
    "motion": "towards"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnet_coil",
  "face_near_the_magnet": "N",
  "effect": "the coil repels the magnet",
  "current_on_the_front_of_the_coil": "up",
  "formulas": {
    "emf": "e = -N dPhi/dt"
  }
}
```

</details>

<a id="induction-limit-speed-french"></a>
### Limit speed french

![induction / limit_speed_french](induction/limit_speed_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "moving_rod",
    "field": 1,
    "length": 50,
    "pulling_force": 0.2,
    "mass": 0.05,
    "resistance": 2,
    "direction": "out"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "moving_rod",
  "current_in_the_rod": "down",
  "loop_current": "clockwise",
  "force_direction": "left",
  "formulas": {
    "emf": "|e| = B L v",
    "current": "I = |e| / R",
    "force": "F = I L B = B^2 L^2 v / R",
    "power": "P = |e| I = F v"
  },
  "speed_m_per_s": 1.6,
  "emf_V": 0.8,
  "current_A": 0.4,
  "force_N": 0.2,
  "power_W": 0.32,
  "time_constant_s": 0.4
}
```

</details>

<a id="induction-loop-statement-french"></a>
### Loop statement french

![induction / loop_statement_french](induction/loop_statement_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "statement": true,
  "scene": {
    "type": "moving_loop",
    "field": 0.4,
    "loop_width": 10,
    "loop_height": 10,
    "region": 30,
    "speed": 0.5,
    "direction": "out"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "moving_loop",
  "positive_way": "counterclockwise",
  "current_while_entering": "clockwise",
  "current_while_leaving": "counterclockwise",
  "formulas": {
    "flux": "Phi = N B b x",
    "emf": "|e| = N B b v",
    "force": "F = N I b B, against the motion"
  },
  "largest_flux_Wb": 0.004,
  "emf_V": 0.02,
  "times_s": {
    "fully_in": 0.2,
    "starts_to_leave": 0.6,
    "out": 0.8
  }
}
```

</details>

<a id="induction-loop-through-a-field"></a>
### Loop through a field

![induction / loop_through_a_field](induction/loop_through_a_field.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "moving_loop",
    "field": 0.4,
    "loop_width": 4,
    "loop_height": 5,
    "region": 12,
    "speed": 0.2,
    "resistance": 0.05,
    "direction": "in"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "moving_loop",
  "positive_way": "counterclockwise",
  "current_while_entering": "counterclockwise",
  "current_while_leaving": "clockwise",
  "formulas": {
    "flux": "Phi = N B b x",
    "emf": "|e| = N B b v",
    "force": "F = N I b B, against the motion"
  },
  "largest_flux_Wb": 0.0008,
  "emf_V": 0.004,
  "times_s": {
    "fully_in": 0.2,
    "starts_to_leave": 0.6,
    "out": 0.8
  },
  "current_A": 0.08,
  "force_N": 0.0016,
  "energy_J": 0.000128
}
```

</details>

<a id="induction-moving-rod"></a>
### Moving rod

![induction / moving_rod](induction/moving_rod.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "moving_rod",
    "field": 0.5,
    "length": 20,
    "speed": 4,
    "resistance": 0.8,
    "direction": "in"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "moving_rod",
  "current_in_the_rod": "up",
  "loop_current": "counterclockwise",
  "force_direction": "left",
  "formulas": {
    "emf": "|e| = B L v",
    "current": "I = |e| / R",
    "force": "F = I L B = B^2 L^2 v / R",
    "power": "P = |e| I = F v"
  },
  "speed_m_per_s": 4.0,
  "emf_V": 0.4,
  "current_A": 0.5,
  "force_N": 0.05,
  "power_W": 0.2
}
```

</details>

<a id="induction-self-induction-french"></a>
### Self induction french

![induction / self_induction_french](induction/self_induction_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "self_induction",
    "points": [
      [
        0,
        0
      ],
      [
        10,
        0.2
      ],
      [
        15,
        0.2
      ],
      [
        20,
        -0.2
      ],
      [
        30,
        0
      ]
    ],
    "inductance": 0.05,
    "resistance": 5,
    "quantity": "voltage"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "self_induction",
  "formulas": {
    "emf": "e = -L di/dt",
    "voltage": "u = r i + L di/dt",
    "energy": "E = L i^2 / 2"
  },
  "pieces": [
    {
      "from_s": 0.0,
      "to_s": 0.01,
      "emf_V": -1.0
    },
    {
      "from_s": 0.01,
      "to_s": 0.015,
      "emf_V": -0.0
    },
    {
      "from_s": 0.015,
      "to_s": 0.02,
      "emf_V": 4.0
    },
    {
      "from_s": 0.02,
      "to_s": 0.03,
      "emf_V": -1.0
    }
  ],
  "largest_energy_J": 0.001
}
```

</details>

<a id="induction-transformer"></a>
### Transformer

![induction / transformer](induction/transformer.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "transformer",
    "primary_turns": 1000,
    "secondary_turns": 50,
    "primary_voltage": 220,
    "load": 22,
    "efficiency": 0.95
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "transformer",
  "formulas": {
    "ratio": "m = N2 / N1 = U2 / U1",
    "ideal": "I1 / I2 = N2 / N1",
    "efficiency": "eta = P2 / P1"
  },
  "ratio": 0.05,
  "kind": "step-down",
  "N1": 1000,
  "N2": 50,
  "U1_V": 220.0,
  "U2_V": 11.0,
  "I1_A": 0.02632,
  "I2_A": 0.5,
  "P1_W": 5.789,
  "P2_W": 5.5
}
```

</details>

<a id="induction-triangular-flux"></a>
### Triangular flux

![induction / triangular_flux](induction/triangular_flux.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "changing_field",
    "quantity": "flux",
    "turns": 200,
    "points": [
      [
        "0 s",
        "0 Wb"
      ],
      [
        "20 ms",
        "1 mWb"
      ],
      [
        "40 ms",
        0
      ]
    ]
  },
  "grid": true,
  "labels": {
    "e": "e(t)"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "changing_field",
  "formulas": {
    "flux": "Phi = N B S cos(theta)",
    "emf": "e = -N S cos(theta) dB/dt"
  },
  "pieces": [
    {
      "from_s": 0.0,
      "to_s": 0.02,
      "emf_V": -10.0
    },
    {
      "from_s": 0.02,
      "to_s": 0.04,
      "emf_V": 10.0
    }
  ],
  "largest_flux_Wb": 0.2
}
```

</details>

## karnaugh_map

Karnaugh maps of 2 to 4 variables in Gray code: the ones, zeros and don't cares, the groups of a minimal sum of products or product of sums circled in colour, wrapping round the edges

<a id="karnaugh_map-four-variable-wrap"></a>
### Four variable wrap

![karnaugh_map / four_variable_wrap](karnaugh_map/four_variable_wrap.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Four corners and wrapped edges",
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    0,
    2,
    5,
    7,
    8,
    10,
    13,
    15
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    0,
    2,
    5,
    7,
    8,
    10,
    13,
    15
  ],
  "maxterms": [
    1,
    3,
    4,
    6,
    9,
    11,
    12,
    14
  ],
  "dont_cares": [],
  "canonical_sop": "sum m(0, 2, 5, 7, 8, 10, 13, 15)",
  "canonical_pos": "product M(1, 3, 4, 6, 9, 11, 12, 14)",
  "minimal_sop": "BD + B'D'",
  "minimal_pos": "(B' + D).(B + D')",
  "terms": 2,
  "literals": 4,
  "form": "sop",
  "rows": [
    "A",
    "B"
  ],
  "columns": [
    "C",
    "D"
  ],
  "groups": [
    {
      "term": "BD",
      "cells": [
        5,
        7,
        13,
        15
      ],
      "size": 4,
      "literals": 2
    },
    {
      "term": "B'D'",
      "cells": [
        0,
        2,
        8,
        10
      ],
      "size": 4,
      "literals": 2
    }
  ],
  "result": "BD + B'D'"
}
```

</details>

<a id="karnaugh_map-karnaugh-statement"></a>
### Karnaugh statement

![karnaugh_map / karnaugh_statement](karnaugh_map/karnaugh_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: fill the map and simplify F",
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    4,
    5,
    6,
    7,
    12,
    13
  ],
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    4,
    5,
    6,
    7,
    12,
    13
  ],
  "maxterms": [
    0,
    1,
    2,
    3,
    8,
    9,
    10,
    11,
    14,
    15
  ],
  "dont_cares": [],
  "canonical_sop": "sum m(4, 5, 6, 7, 12, 13)",
  "canonical_pos": "product M(0, 1, 2, 3, 8, 9, 10, 11, 14, 15)",
  "minimal_sop": "A'B + BC'",
  "minimal_pos": "B.(A' + C')",
  "terms": 2,
  "literals": 4,
  "form": "sop",
  "rows": [
    "A",
    "B"
  ],
  "columns": [
    "C",
    "D"
  ],
  "groups": [
    {
      "term": "A'B",
      "cells": [
        4,
        5,
        6,
        7
      ],
      "size": 4,
      "literals": 2
    },
    {
      "term": "BC'",
      "cells": [
        4,
        5,
        12,
        13
      ],
      "size": 4,
      "literals": 2
    }
  ],
  "result": "A'B + BC'"
}
```

</details>

<a id="karnaugh_map-product-of-sums"></a>
### Product of sums

![karnaugh_map / product_of_sums](karnaugh_map/product_of_sums.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Grouping the zeros: product of sums",
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    0,
    1,
    2,
    5,
    8,
    9,
    10
  ],
  "form": "pos"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    0,
    1,
    2,
    5,
    8,
    9,
    10
  ],
  "maxterms": [
    3,
    4,
    6,
    7,
    11,
    12,
    13,
    14,
    15
  ],
  "dont_cares": [],
  "canonical_sop": "sum m(0, 1, 2, 5, 8, 9, 10)",
  "canonical_pos": "product M(3, 4, 6, 7, 11, 12, 13, 14, 15)",
  "minimal_sop": "B'D' + B'C' + A'C'D",
  "minimal_pos": "(A' + B').(B' + D).(C' + D')",
  "terms": 3,
  "literals": 7,
  "form": "pos",
  "rows": [
    "A",
    "B"
  ],
  "columns": [
    "C",
    "D"
  ],
  "groups": [
    {
      "term": "(A' + B')",
      "cells": [
        12,
        13,
        14,
        15
      ],
      "size": 4,
      "literals": 2
    },
    {
      "term": "(B' + D)",
      "cells": [
        4,
        6,
        12,
        14
      ],
      "size": 4,
      "literals": 2
    },
    {
      "term": "(C' + D')",
      "cells": [
        3,
        7,
        11,
        15
      ],
      "size": 4,
      "literals": 2
    }
  ],
  "result": "(A' + B').(B' + D).(C' + D')"
}
```

</details>

<a id="karnaugh_map-seven-segment-a"></a>
### Seven segment a

![karnaugh_map / seven_segment_a](karnaugh_map/seven_segment_a.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Segment a of a BCD seven-segment decoder",
  "name": "a",
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    0,
    2,
    3,
    5,
    6,
    7,
    8,
    9
  ],
  "dont_cares": [
    10,
    11,
    12,
    13,
    14,
    15
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    0,
    2,
    3,
    5,
    6,
    7,
    8,
    9
  ],
  "maxterms": [
    1,
    4
  ],
  "dont_cares": [
    10,
    11,
    12,
    13,
    14,
    15
  ],
  "canonical_sop": "sum m(0, 2, 3, 5, 6, 7, 8, 9) + d(10, 11, 12, 13, 14, 15)",
  "canonical_pos": "product M(1, 4)",
  "minimal_sop": "A + C + BD + B'D'",
  "minimal_pos": "(B' + C + D).(A + B + C + D')",
  "terms": 4,
  "literals": 6,
  "form": "sop",
  "rows": [
    "A",
    "B"
  ],
  "columns": [
    "C",
    "D"
  ],
  "groups": [
    {
      "term": "A",
      "cells": [
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15
      ],
      "size": 8,
      "literals": 1
    },
    {
      "term": "C",
      "cells": [
        2,
        3,
        6,
        7,
        10,
        11,
        14,
        15
      ],
      "size": 8,
      "literals": 1
    },
    {
      "term": "BD",
      "cells": [
        5,
        7,
        13,
        15
      ],
      "size": 4,
      "literals": 2
    },
    {
      "term": "B'D'",
      "cells": [
        0,
        2,
        8,
        10
      ],
      "size": 4,
      "literals": 2
    }
  ],
  "result": "A + C + BD + B'D'"
}
```

</details>

<a id="karnaugh_map-three-variables"></a>
### Three variables

![karnaugh_map / three_variables](karnaugh_map/three_variables.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "F",
  "expression": "A'B + AC + BC'"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C"
  ],
  "minterms": [
    2,
    3,
    5,
    6,
    7
  ],
  "maxterms": [
    0,
    1,
    4
  ],
  "dont_cares": [],
  "canonical_sop": "sum m(2, 3, 5, 6, 7)",
  "canonical_pos": "product M(0, 1, 4)",
  "minimal_sop": "B + AC",
  "minimal_pos": "(A + B).(B + C)",
  "terms": 2,
  "literals": 3,
  "form": "sop",
  "rows": [
    "A"
  ],
  "columns": [
    "B",
    "C"
  ],
  "groups": [
    {
      "term": "B",
      "cells": [
        2,
        3,
        6,
        7
      ],
      "size": 4,
      "literals": 1
    },
    {
      "term": "AC",
      "cells": [
        5,
        7
      ],
      "size": 2,
      "literals": 2
    }
  ],
  "result": "B + AC"
}
```

</details>

<a id="karnaugh_map-with-dont-cares"></a>
### With dont cares

![karnaugh_map / with_dont_cares](karnaugh_map/with_dont_cares.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Don't-care cells widen the groups",
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    1,
    2,
    3,
    7,
    11,
    15
  ],
  "dont_cares": [
    0,
    5
  ],
  "show": {
    "indices": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C",
    "D"
  ],
  "minterms": [
    1,
    2,
    3,
    7,
    11,
    15
  ],
  "maxterms": [
    4,
    6,
    8,
    9,
    10,
    12,
    13,
    14
  ],
  "dont_cares": [
    0,
    5
  ],
  "canonical_sop": "sum m(1, 2, 3, 7, 11, 15) + d(0, 5)",
  "canonical_pos": "product M(4, 6, 8, 9, 10, 12, 13, 14)",
  "minimal_sop": "CD + A'B'",
  "minimal_pos": "(A' + C).(A' + D).(B' + D)",
  "terms": 2,
  "literals": 4,
  "form": "sop",
  "rows": [
    "A",
    "B"
  ],
  "columns": [
    "C",
    "D"
  ],
  "groups": [
    {
      "term": "CD",
      "cells": [
        3,
        7,
        11,
        15
      ],
      "size": 4,
      "literals": 2
    },
    {
      "term": "A'B'",
      "cells": [
        0,
        1,
        2,
        3
      ],
      "size": 4,
      "literals": 2
    }
  ],
  "result": "CD + A'B'"
}
```

</details>

## laplace_force

The force of a magnetic field on a current: rod on horizontal or inclined rails, hanging and pivoted rods in equilibrium, Barlow's wheel, couple on a coil, moving coil meter, Cotton's balance, parallel conductors, with forces, angles and moments computed.

<a id="laplace_force-barlow-wheel"></a>
### Barlow wheel

![laplace_force / barlow_wheel](laplace_force/barlow_wheel.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "barlow_wheel",
    "current": 12,
    "field": 0.05,
    "radius": 10,
    "speed_rpm": 90
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "barlow_wheel",
  "force_direction": "left",
  "turns": "clockwise",
  "formulas": {
    "force": "F = I R B, at the middle of the radius",
    "moment": "M = I B R^2 / 2",
    "power": "P = M omega",
    "emf": "e = B omega R^2 / 2"
  },
  "force_N": 0.06,
  "moment_N_m": 0.003,
  "power_W": 0.02827,
  "back_emf_V": 0.002356
}
```

</details>

<a id="laplace_force-cotton-balance"></a>
### Cotton balance

![laplace_force / cotton_balance](laplace_force/cotton_balance.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "balance",
    "current": 10,
    "length": 2,
    "mass": 0.0016,
    "arm_field": 1,
    "arm_mass": 1
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "balance",
  "current_in_the_conductor": "right",
  "force_direction": "down",
  "formulas": {
    "equilibrium": "I L B d1 = m g d2"
  },
  "force_N": 0.01568,
  "weight_N": 0.01568,
  "in_equilibrium": true,
  "computed": {
    "field": 0.0784
  }
}
```

</details>

<a id="laplace_force-cotton-balance-statement"></a>
### Cotton balance statement

![laplace_force / cotton_balance_statement](laplace_force/cotton_balance_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "statement": true,
  "scene": {
    "type": "balance",
    "current": 10,
    "length": 2,
    "mass": 0.0008,
    "arm_field": 1,
    "arm_mass": 1
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "balance",
  "current_in_the_conductor": "right",
  "force_direction": "down",
  "formulas": {
    "equilibrium": "I L B d1 = m g d2"
  },
  "force_N": 0.00784,
  "weight_N": 0.00784,
  "in_equilibrium": true,
  "computed": {
    "field": 0.0392
  }
}
```

</details>

<a id="laplace_force-couple-on-a-coil"></a>
### Couple on a coil

![laplace_force / couple_on_a_coil](laplace_force/couple_on_a_coil.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "coil",
    "turns": 50,
    "current": 0.4,
    "field": 0.3,
    "height": 6,
    "coil_width": 4,
    "angle": 55
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "coil",
  "turns": 50,
  "formulas": {
    "force": "F = N I a B on each side",
    "moment": "M = N I S B sin(theta)",
    "stable_equilibrium": "theta = 0: the flux through the coil is largest"
  },
  "area_m2": 0.0024,
  "force_N": 0.36,
  "moment_N_m": 0.0118,
  "magnetic_moment_A_m2": 0.048,
  "largest_moment_N_m": 0.0144,
  "flux_Wb": 0.02065
}
```

</details>

<a id="laplace_force-hanging-rod"></a>
### Hanging rod

![laplace_force / hanging_rod](laplace_force/hanging_rod.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "hanging_rod",
    "current": 6,
    "field": 0.12,
    "length": 10,
    "mass": 0.012
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "hanging_rod",
  "leans_to": "right",
  "formulas": {
    "equilibrium": "P + T + F = 0",
    "angle": "tan(alpha) = I L B / (m g)"
  },
  "angle_deg": 31.48,
  "weight_N": 0.1176,
  "force_N": 0.072,
  "total_tension_N": 0.1379
}
```

</details>

<a id="laplace_force-inclined-rails-french"></a>
### Inclined rails french

![laplace_force / inclined_rails_french](laplace_force/inclined_rails_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "inclined_rails",
    "field": 0.5,
    "length": 12,
    "mass": 0.015,
    "angle": 20
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "inclined_rails",
  "angle_deg": 20.0,
  "formulas": {
    "equilibrium": "P + R + F = 0",
    "force": "I L B = m g tan(alpha)"
  },
  "weight_N": 0.147,
  "force_N": 0.0535,
  "force_for_equilibrium_N": 0.0535,
  "reaction_N": 0.1564,
  "in_equilibrium": true,
  "computed": {
    "current": 0.8917
  }
}
```

</details>

<a id="laplace_force-moving-coil-meter"></a>
### Moving coil meter

![laplace_force / moving_coil_meter](laplace_force/moving_coil_meter.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "coil",
    "radial_field": true,
    "turns": 100,
    "current": 0.002,
    "field": 0.2,
    "height": 3,
    "coil_width": 2,
    "torsion_constant": 4.8e-05
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "coil",
  "turns": 100,
  "formulas": {
    "force": "F = N I a B on each side",
    "moment": "M = N I S B, whatever the angle",
    "equilibrium": "N I S B = C alpha"
  },
  "area_m2": 0.0006,
  "force_N": 0.0012,
  "moment_N_m": 2.4e-05,
  "magnetic_moment_A_m2": 0.00012,
  "largest_moment_N_m": 2.4e-05,
  "deviation_deg": 28.65,
  "sensitivity_rad_per_A": 250.0
}
```

</details>

<a id="laplace_force-parallel-conductors"></a>
### Parallel conductors

![laplace_force / parallel_conductors](laplace_force/parallel_conductors.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "parallel_conductors",
    "current_1": 15,
    "current_2": 10,
    "distance": 5,
    "length": 50,
    "same_direction": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "parallel_conductors",
  "kind": "repulsion",
  "formulas": {
    "field": "B1 = mu0 I1 / (2 pi d)",
    "force": "F = mu0 I1 I2 L / (2 pi d)"
  },
  "field_of_1_on_2_T": 6e-05,
  "field_of_2_on_1_T": 4e-05,
  "force_N": 0.0003,
  "force_per_metre_N": 0.0006
}
```

</details>

<a id="laplace_force-pivoted-rod-mercury"></a>
### Pivoted rod mercury

![laplace_force / pivoted_rod_mercury](laplace_force/pivoted_rod_mercury.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "pivoted_rod",
    "length": 30,
    "band_top": 14,
    "band_height": 5,
    "current": 8,
    "field": 0.05,
    "mass": 0.01,
    "current_direction": "up"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "pivoted_rod",
  "leans_to": "right",
  "formulas": {
    "force": "F = I l B, l the part of the rod in the field",
    "moments": "F OM = m g (L/2) sin(alpha)"
  },
  "force_N": 0.02059,
  "weight_N": 0.098,
  "angle_deg": 13.77,
  "small_angle_estimate_deg": 12.97,
  "length_in_field": 5.148,
  "OM": 16.99
}
```

</details>

<a id="laplace_force-rod-on-rails"></a>
### Rod on rails

![laplace_force / rod_on_rails](laplace_force/rod_on_rails.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "rails",
    "current": 5,
    "field": 0.2,
    "length": 20,
    "mass": 0.02,
    "direction": "out",
    "current_direction": "up",
    "distance": 10,
    "friction": 0.05
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rails",
  "force_direction": "right",
  "formulas": {
    "force": "F = I L B",
    "motion": "m a = F - f",
    "speed": "v = sqrt(2 a x)",
    "work": "W = F x"
  },
  "current_A": 5.0,
  "force_N": 0.2,
  "work_J": 0.02,
  "moves": true,
  "acceleration_m_per_s2": 7.5,
  "final_speed_m_per_s": 1.225,
  "time_s": 0.1633
}
```

</details>

## logic_diagram

Logic gate diagrams of Boolean expressions with input rails and their complements, in ANSI, IEC or IEEE symbols, as written, simplified, or with NAND or NOR gates only

<a id="logic_diagram-full-adder"></a>
### Full adder

![logic_diagram / full_adder](logic_diagram/full_adder.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Full adder",
  "variables": [
    "A",
    "B",
    "Cin"
  ],
  "outputs": {
    "S": "A xor B xor Cin",
    "Cout": "A.B + Cin.(A xor B)"
  },
  "style": "european",
  "show": {
    "labels": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "Cin"
  ],
  "outputs": {
    "S": "A xor B xor Cin",
    "Cout": "A.B + Cin.(A xor B)"
  },
  "gates": {
    "and": 2,
    "or": 1,
    "xor": 2
  },
  "gate_count": 5,
  "gate_inputs": 11,
  "inverted_inputs": [],
  "levels": 3
}
```

</details>

<a id="logic_diagram-ieee-terminals"></a>
### Ieee terminals

![logic_diagram / ieee_terminals](logic_diagram/ieee_terminals.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "expression": "not (A and B) xor C",
  "style": "ieee",
  "show": {
    "rails": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C"
  ],
  "outputs": {
    "F": "(A.B)' xor C"
  },
  "gates": {
    "nand": 1,
    "xor": 1
  },
  "gate_count": 2,
  "gate_inputs": 4,
  "inverted_inputs": [],
  "levels": 2
}
```

</details>

<a id="logic_diagram-logic-statement"></a>
### Logic statement

![logic_diagram / logic_statement](logic_diagram/logic_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: write the output of this circuit",
  "expression": "(A + B).C'",
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C"
  ],
  "outputs": {
    "F": "(A + B).C'"
  },
  "gates": {
    "and": 1,
    "not": 1,
    "or": 1
  },
  "gate_count": 3,
  "gate_inputs": 4,
  "inverted_inputs": [
    "C"
  ],
  "levels": 3
}
```

</details>

<a id="logic_diagram-nand-only"></a>
### Nand only

![logic_diagram / nand_only](logic_diagram/nand_only.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "The same function with NAND gates only",
  "expression": "A'B + AC + BC'",
  "gates": "nand"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C"
  ],
  "outputs": {
    "F": "B + AC"
  },
  "gates": {
    "nand": 3
  },
  "gate_count": 3,
  "gate_inputs": 4,
  "inverted_inputs": [
    "B"
  ],
  "levels": 3
}
```

</details>

<a id="logic_diagram-nor-only-xor"></a>
### Nor only xor

![logic_diagram / nor_only_xor](logic_diagram/nor_only_xor.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exclusive OR with NOR gates only",
  "expression": "A xor B",
  "gates": "nor"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B"
  ],
  "outputs": {
    "F": "(A' + B').(A + B)"
  },
  "gates": {
    "nor": 5
  },
  "gate_count": 5,
  "gate_inputs": 6,
  "inverted_inputs": [
    "A",
    "B"
  ],
  "levels": 3
}
```

</details>

<a id="logic_diagram-sum-of-products"></a>
### Sum of products

![logic_diagram / sum_of_products](logic_diagram/sum_of_products.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "expression": "A'B + AC + BC'"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C"
  ],
  "outputs": {
    "F": "A'.B + A.C + B.C'"
  },
  "gates": {
    "and": 3,
    "not": 2,
    "or": 1
  },
  "gate_count": 6,
  "gate_inputs": 9,
  "inverted_inputs": [
    "A",
    "C"
  ],
  "levels": 3
}
```

</details>

## magnetic_field

Magnetic fields: field lines of straight wires, loops, solenoids, Helmholtz coils, bar and horseshoe magnets, the field at any point, the curve along an axis, compass needles and the Earth's field.

<a id="magnetic_field-bar-magnet-needles"></a>
### Bar magnet needles

![magnetic_field / bar_magnet_needles](magnetic_field/bar_magnet_needles.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "magnets",
    "magnets": [
      {}
    ],
    "needles": [
      [
        0,
        2.1
      ],
      [
        3.6,
        0
      ],
      [
        2.9,
        1.7
      ],
      [
        -2.9,
        -1.7
      ]
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnets",
  "rule": "outside a magnet the field lines go from the north pole to the south pole; a needle points along the field",
  "model": "poles as spread magnetic charges: the shape of the lines, not a measured field",
  "needles": [
    {
      "at": [
        0.0,
        2.1
      ],
      "angle_deg": -180.0
    },
    {
      "at": [
        3.6,
        0.0
      ],
      "angle_deg": 3.44e-17
    },
    {
      "at": [
        2.9,
        1.7
      ],
      "angle_deg": 60.12
    },
    {
      "at": [
        -2.9,
        -1.7
      ],
      "angle_deg": 60.12
    }
  ]
}
```

</details>

<a id="magnetic_field-compass-in-a-solenoid"></a>
### Compass in a solenoid

![magnetic_field / compass_in_a_solenoid](magnetic_field/compass_in_a_solenoid.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "compass",
    "turns": 100,
    "current": 0.05,
    "length": 40,
    "earth_field": 2e-05
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "compass",
  "turns_towards": "east",
  "formulas": {
    "deviation": "tan(theta) = B / B_H",
    "total": "B_t = sqrt(B^2 + B_H^2)"
  },
  "coil_field_T": 1.571e-05,
  "coil_field_from": "B = mu0 N I / L (long solenoid)",
  "earth_field_T": 2e-05,
  "deviation_deg": 38.15,
  "total_field_T": 2.543e-05
}
```

</details>

<a id="magnetic_field-current-loop"></a>
### Current loop

![magnetic_field / current_loop](magnetic_field/current_loop.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "coils",
    "radius": 5,
    "current": 3,
    "lines": 6
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "coils",
  "length_unit": "cm",
  "coils": [
    {
      "kind": "loop",
      "north_face": "right",
      "B_centre_T": 3.77e-05
    }
  ],
  "formulas": {
    "loop": "B = mu0 N I / (2 R) at the centre",
    "solenoid": "B = mu0 n I, n = N / L, inside a long solenoid",
    "short_solenoid": "B = mu0 N I / sqrt(L^2 + 4 R^2) at the centre",
    "right_hand": "the field leaves by the north face"
  },
  "B_written": {
    "value_T": 3.77e-05,
    "formula": "loop"
  }
}
```

</details>

<a id="magnetic_field-helmholtz-coils"></a>
### Helmholtz coils

![magnetic_field / helmholtz_coils](magnetic_field/helmholtz_coils.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Helmholtz coils",
  "scene": {
    "type": "coils",
    "coils": [
      {
        "radius": 6.5,
        "turns": 130,
        "current": 1,
        "position": -3.25
      },
      {
        "radius": 6.5,
        "turns": 130,
        "current": 1,
        "position": 3.25
      }
    ],
    "lines": 6,
    "show": {
      "graph": true
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "coils",
  "length_unit": "cm",
  "coils": [
    {
      "kind": "flat coil",
      "north_face": "right",
      "B_centre_T": 0.001257
    },
    {
      "kind": "flat coil",
      "north_face": "right",
      "B_centre_T": 0.001257
    }
  ],
  "formulas": {
    "loop": "B = mu0 N I / (2 R) at the centre",
    "solenoid": "B = mu0 n I, n = N / L, inside a long solenoid",
    "short_solenoid": "B = mu0 N I / sqrt(L^2 + 4 R^2) at the centre",
    "right_hand": "the field leaves by the north face"
  },
  "B_in_the_middle_T": 0.001798
}
```

</details>

<a id="magnetic_field-horseshoe-magnet"></a>
### Horseshoe magnet

![magnetic_field / horseshoe_magnet](magnetic_field/horseshoe_magnet.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "magnets",
    "magnets": [
      {
        "kind": "horseshoe"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnets",
  "rule": "outside a magnet the field lines go from the north pole to the south pole; a needle points along the field",
  "model": "poles as spread magnetic charges: the shape of the lines, not a measured field"
}
```

</details>

<a id="magnetic_field-opposite-wires-field"></a>
### Opposite wires field

![magnetic_field / opposite_wires_field](magnetic_field/opposite_wires_field.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "wires",
    "wires": [
      {
        "at": [
          -3,
          0
        ],
        "current": 20
      },
      {
        "at": [
          3,
          0
        ],
        "current": 20,
        "direction": "in"
      }
    ],
    "points": [
      {
        "at": [
          0,
          3
        ],
        "label": "M"
      }
    ],
    "show": {
      "field_lines": false
    }
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "wires",
  "length_unit": "cm",
  "wires": [
    {
      "name": "I_1",
      "current_A": 20.0,
      "direction": "out",
      "field_turns": "counterclockwise"
    },
    {
      "name": "I_2",
      "current_A": 20.0,
      "direction": "in",
      "field_turns": "clockwise"
    }
  ],
  "formulas": {
    "field": "B = mu0 I / (2 pi r)",
    "force_per_metre": "F/L = mu0 I1 I2 / (2 pi d)"
  },
  "points": [
    {
      "name": "M",
      "at": [
        0.0,
        3.0
      ],
      "angle_deg": 90.0,
      "Bx_T": 0.0,
      "By_T": 0.0001333,
      "B_T": 0.0001333,
      "contributions": [
        {
          "from": "I_1",
          "B_T": 9.428e-05
        },
        {
          "from": "I_2",
          "B_T": 9.428e-05
        }
      ]
    }
  ],
  "forces": [
    {
      "between": [
        "I_1",
        "I_2"
      ],
      "kind": "repulsion",
      "force_per_metre_N": 0.001333
    }
  ]
}
```

</details>

<a id="magnetic_field-parallel-wires-same-current"></a>
### Parallel wires same current

![magnetic_field / parallel_wires_same_current](magnetic_field/parallel_wires_same_current.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "wires",
    "wires": [
      {
        "at": [
          -2,
          0
        ],
        "current": 5
      },
      {
        "at": [
          2,
          0
        ],
        "current": 5
      }
    ],
    "show": {
      "forces": true
    }
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "wires",
  "length_unit": "cm",
  "wires": [
    {
      "name": "I_1",
      "current_A": 5.0,
      "direction": "out",
      "field_turns": "counterclockwise"
    },
    {
      "name": "I_2",
      "current_A": 5.0,
      "direction": "out",
      "field_turns": "counterclockwise"
    }
  ],
  "formulas": {
    "field": "B = mu0 I / (2 pi r)",
    "force_per_metre": "F/L = mu0 I1 I2 / (2 pi d)"
  },
  "forces": [
    {
      "between": [
        "I_1",
        "I_2"
      ],
      "kind": "attraction",
      "force_per_metre_N": 0.000125
    }
  ]
}
```

</details>

<a id="magnetic_field-solenoid"></a>
### Solenoid

![magnetic_field / solenoid](magnetic_field/solenoid.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "coils",
    "radius": 2.5,
    "length": 20,
    "turns": 400,
    "current": 2
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "coils",
  "length_unit": "cm",
  "coils": [
    {
      "kind": "solenoid",
      "north_face": "right",
      "length_to_diameter": 4.0,
      "B_centre_T": 0.004876,
      "turns_per_metre": 2000.0,
      "B_long_solenoid_T": 0.005027,
      "self_inductance_H": 0.001974
    }
  ],
  "formulas": {
    "loop": "B = mu0 N I / (2 R) at the centre",
    "solenoid": "B = mu0 n I, n = N / L, inside a long solenoid",
    "short_solenoid": "B = mu0 N I / sqrt(L^2 + 4 R^2) at the centre",
    "right_hand": "the field leaves by the north face"
  },
  "B_written": {
    "value_T": 0.004876,
    "formula": "short_solenoid"
  }
}
```

</details>

<a id="magnetic_field-solenoid-statement"></a>
### Solenoid statement

![magnetic_field / solenoid_statement](magnetic_field/solenoid_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": true,
  "scene": {
    "type": "coils",
    "radius": 3,
    "length": 25,
    "turns": 500,
    "current": 1.5,
    "top_current": "in"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "coils",
  "length_unit": "cm",
  "coils": [
    {
      "kind": "solenoid",
      "north_face": "left",
      "length_to_diameter": 4.167,
      "B_centre_T": 0.003666,
      "turns_per_metre": 2000.0,
      "B_long_solenoid_T": 0.00377,
      "self_inductance_H": 0.003553
    }
  ],
  "formulas": {
    "loop": "B = mu0 N I / (2 R) at the centre",
    "solenoid": "B = mu0 n I, n = N / L, inside a long solenoid",
    "short_solenoid": "B = mu0 N I / sqrt(L^2 + 4 R^2) at the centre",
    "right_hand": "the field leaves by the north face"
  },
  "B_written": {
    "value_T": 0.003666,
    "formula": "short_solenoid"
  }
}
```

</details>

<a id="magnetic_field-straight-wire"></a>
### Straight wire

![magnetic_field / straight_wire](magnetic_field/straight_wire.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "wires",
    "wires": [
      {
        "current": 10
      }
    ],
    "points": [
      {
        "at": [
          1.6,
          1.2
        ],
        "label": "M"
      }
    ],
    "x_range": [
      -3,
      3
    ],
    "y_range": [
      -2.4,
      2.4
    ]
  },
  "results": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "wires",
  "length_unit": "cm",
  "wires": [
    {
      "name": "I",
      "current_A": 10.0,
      "direction": "out",
      "field_turns": "counterclockwise"
    }
  ],
  "formulas": {
    "field": "B = mu0 I / (2 pi r)",
    "force_per_metre": "F/L = mu0 I1 I2 / (2 pi d)"
  },
  "points": [
    {
      "name": "M",
      "at": [
        1.6,
        1.2
      ],
      "angle_deg": 126.9,
      "Bx_T": -6e-05,
      "By_T": 8e-05,
      "B_T": 0.0001,
      "contributions": [
        {
          "from": "I",
          "B_T": 0.0001
        }
      ]
    }
  ]
}
```

</details>

<a id="magnetic_field-two-magnets-repel"></a>
### Two magnets repel

![magnetic_field / two_magnets_repel](magnetic_field/two_magnets_repel.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "magnets",
    "magnets": [
      {
        "at": [
          -3.2,
          0
        ],
        "length": 3.6
      },
      {
        "at": [
          3.2,
          0
        ],
        "length": 3.6,
        "angle": 180
      }
    ],
    "lines": 12
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "magnets",
  "rule": "outside a magnet the field lines go from the north pole to the south pole; a needle points along the field",
  "model": "poles as spread magnetic charges: the shape of the lines, not a measured field",
  "interaction": "repulsion"
}
```

</details>

## mechanical_drawing

Machined parts described by their features (block, disc or stepped shaft; holes, counterbores, bores, pockets, slots, bosses, grooves, keyways), drawn in first-angle views with hidden edges, a section and dimensions, with the mass computed.

<a id="mechanical_drawing-bracket-statement"></a>
### Bracket statement

![mechanical_drawing / bracket_statement](mechanical_drawing/bracket_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Bracket",
  "base": {
    "type": "block",
    "length": 100,
    "width": 60,
    "height": 12
  },
  "features": [
    {
      "type": "hole",
      "x": 20,
      "y": 30,
      "diameter": 10,
      "depth": 8
    },
    {
      "type": "counterbore",
      "x": 80,
      "y": 30,
      "diameter": 20,
      "depth": 4
    },
    {
      "type": "boss",
      "x": 50,
      "y": 30,
      "length": 20,
      "width": 20,
      "height": 25
    }
  ],
  "views": [
    "front",
    "top",
    "left"
  ],
  "blank_views": [
    "left"
  ],
  "show": {
    "mass": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Bracket",
  "material": "steel",
  "density_kg_m3": 7850,
  "overall_dimensions_mm": [
    100.0,
    60.0,
    37.0
  ],
  "volume_cm3": 80.11,
  "mass_kg": 0.629,
  "views": [
    "front",
    "top",
    "left"
  ],
  "blank_views": [
    "left"
  ],
  "holes": [
    "diameter 10 at x = 20, y = 30, depth 8",
    "counterbore diameter 20 depth 4 at x = 80, y = 30"
  ]
}
```

</details>

<a id="mechanical_drawing-cover-counterbored-circle"></a>
### Cover counterbored circle

![mechanical_drawing / cover_counterbored_circle](mechanical_drawing/cover_counterbored_circle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Cover",
  "material": "brass",
  "base": {
    "type": "disc",
    "diameter": 120,
    "thickness": 18
  },
  "features": [
    {
      "type": "bore",
      "diameter": 40
    },
    {
      "type": "hole_circle",
      "count": 6,
      "diameter": 9,
      "pitch_diameter": 90,
      "counterbore_diameter": 15,
      "counterbore_depth": 9
    }
  ],
  "views": [
    "front",
    "top",
    "bottom"
  ],
  "section": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Cover",
  "material": "brass",
  "density_kg_m3": 8500,
  "overall_dimensions_mm": [
    120.0,
    120.0,
    18.0
  ],
  "volume_cm3": 167.98,
  "mass_kg": 1.428,
  "views": [
    "front",
    "top",
    "bottom",
    "section A-A (front view)"
  ],
  "holes": [
    "central bore diameter 40",
    "6 holes diameter 9 on a pitch circle of 90, counterbored diameter 15 depth 9"
  ]
}
```

</details>

<a id="mechanical_drawing-flange-section"></a>
### Flange section

![mechanical_drawing / flange_section](mechanical_drawing/flange_section.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Flange",
  "material": "cast_iron",
  "base": {
    "type": "disc",
    "diameter": 160,
    "thickness": 15
  },
  "features": [
    {
      "type": "bore",
      "diameter": 80
    },
    {
      "type": "hole_circle",
      "count": 8,
      "diameter": 12,
      "pitch_diameter": 120,
      "start_angle": 22.5
    }
  ],
  "views": [
    "front",
    "top"
  ],
  "section": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Flange",
  "material": "cast_iron",
  "density_kg_m3": 7200,
  "overall_dimensions_mm": [
    160.0,
    160.0,
    15.0
  ],
  "volume_cm3": 212.62,
  "mass_kg": 1.531,
  "views": [
    "front",
    "top",
    "section A-A (front view)"
  ],
  "holes": [
    "central bore diameter 80",
    "8 holes diameter 12 on a pitch circle of 120"
  ]
}
```

</details>

<a id="mechanical_drawing-guide-plate-iso-comma"></a>
### Guide plate iso comma

![mechanical_drawing / guide_plate_iso_comma](mechanical_drawing/guide_plate_iso_comma.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Guide plate",
  "material": "aluminium",
  "base": {
    "type": "block",
    "length": 140,
    "width": 90,
    "height": 20
  },
  "features": [
    {
      "type": "hole",
      "x": 20,
      "y": 20,
      "diameter": 9,
      "counterbore_diameter": 15,
      "counterbore_depth": 8
    },
    {
      "type": "hole",
      "x": 120,
      "y": 20,
      "diameter": 9,
      "counterbore_diameter": 15,
      "counterbore_depth": 8
    },
    {
      "type": "hole",
      "x": 20,
      "y": 70,
      "diameter": 9,
      "counterbore_diameter": 15,
      "counterbore_depth": 8
    },
    {
      "type": "hole",
      "x": 120,
      "y": 70,
      "diameter": 9,
      "counterbore_diameter": 15,
      "counterbore_depth": 8
    },
    {
      "type": "pocket",
      "x": 70,
      "y": 45,
      "length": 50,
      "width": 30,
      "depth": 8
    },
    {
      "type": "slot",
      "x": 70,
      "width": 16,
      "depth": 6
    }
  ],
  "views": [
    "front",
    "top",
    "left",
    "iso"
  ],
  "section": true,
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Guide plate",
  "material": "aluminium",
  "density_kg_m3": 2700,
  "overall_dimensions_mm": [
    140.0,
    90.0,
    20.0
  ],
  "volume_cm3": 225.53,
  "mass_kg": 0.609,
  "views": [
    "front",
    "top",
    "left",
    "iso",
    "section A-A (front view)"
  ],
  "holes": [
    "diameter 9 at x = 20, y = 20, through, counterbored diameter 15 depth 8",
    "diameter 9 at x = 120, y = 20, through, counterbored diameter 15 depth 8",
    "diameter 9 at x = 20, y = 70, through, counterbored diameter 15 depth 8",
    "diameter 9 at x = 120, y = 70, through, counterbored diameter 15 depth 8"
  ]
}
```

</details>

<a id="mechanical_drawing-shaft-with-keyway"></a>
### Shaft with keyway

![mechanical_drawing / shaft_with_keyway](mechanical_drawing/shaft_with_keyway.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Shaft",
  "material": "C35",
  "base": {
    "type": "shaft",
    "chamfer": 1,
    "segments": [
      {
        "length": 40,
        "diameter": 30
      },
      {
        "length": 70,
        "diameter": 40
      },
      {
        "length": 35,
        "diameter": 25
      }
    ]
  },
  "features": [
    {
      "type": "keyway",
      "x": 75,
      "length": 40,
      "width": 12,
      "depth": 5
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Shaft",
  "material": "C35",
  "density_kg_m3": 7850,
  "overall_dimensions_mm": [
    145.0,
    40.0,
    40.0
  ],
  "volume_cm3": 131.08,
  "mass_kg": 1.029,
  "views": [
    "front",
    "top",
    "left"
  ]
}
```

</details>

<a id="mechanical_drawing-spindle-grooves"></a>
### Spindle grooves

![mechanical_drawing / spindle_grooves](mechanical_drawing/spindle_grooves.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Spindle",
  "material": "C35",
  "base": {
    "type": "shaft",
    "chamfer": 1.5,
    "segments": [
      {
        "length": 30,
        "diameter": 20
      },
      {
        "length": 50,
        "diameter": 32
      },
      {
        "length": 25,
        "diameter": 26
      },
      {
        "length": 30,
        "diameter": 20
      }
    ]
  },
  "features": [
    {
      "type": "groove",
      "x": 79,
      "width": 2,
      "depth": 1.5
    },
    {
      "type": "groove",
      "x": 102,
      "width": 2,
      "depth": 1
    },
    {
      "type": "keyway",
      "x": 45,
      "length": 25,
      "width": 10,
      "depth": 4
    }
  ],
  "views": [
    "front",
    "right",
    "iso"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Spindle",
  "material": "C35",
  "density_kg_m3": 7850,
  "overall_dimensions_mm": [
    135.0,
    32.0,
    32.0
  ],
  "volume_cm3": 70.82,
  "mass_kg": 0.556,
  "views": [
    "front",
    "right",
    "iso"
  ]
}
```

</details>

<a id="mechanical_drawing-support-with-boss"></a>
### Support with boss

![mechanical_drawing / support_with_boss](mechanical_drawing/support_with_boss.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "name": "Support",
  "base": {
    "type": "block",
    "length": 120,
    "width": 80,
    "height": 15
  },
  "features": [
    {
      "type": "hole",
      "x": 18,
      "y": 22,
      "diameter": 12
    },
    {
      "type": "hole",
      "x": 102,
      "y": 22,
      "diameter": 12
    },
    {
      "type": "boss",
      "x": 60,
      "y": 60,
      "length": 70,
      "width": 15,
      "height": 40
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "unit": "mm",
  "part": "Support",
  "material": "steel",
  "density_kg_m3": 7850,
  "overall_dimensions_mm": [
    120.0,
    80.0,
    55.0
  ],
  "volume_cm3": 182.61,
  "mass_kg": 1.433,
  "views": [
    "front",
    "top",
    "left"
  ],
  "holes": [
    "diameter 12 at x = 18, y = 22, through",
    "diameter 12 at x = 102, y = 22, through"
  ]
}
```

</details>

## mechanics

Mechanics diagrams: inclines, blocks, pulleys and ropes, springs, beams and supports, forces, projectiles and orbits, with components, resultants and support reactions computed.

<a id="mechanics-atwood-machine"></a>
### Atwood machine

![mechanics / atwood_machine](mechanics/atwood_machine.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "ceiling",
      "id": "top",
      "at": [
        0,
        1.2
      ],
      "width": 2
    },
    {
      "type": "pulley",
      "id": "P",
      "at": [
        0,
        0
      ],
      "radius": 0.55,
      "mount": "top"
    },
    {
      "type": "ball",
      "id": "A",
      "hang_from": "P",
      "side": "left",
      "drop": 2.4,
      "radius": 0.32,
      "label": "m_A",
      "label_position": "left",
      "mass": 2
    },
    {
      "type": "ball",
      "id": "B",
      "hang_from": "P",
      "side": "right",
      "drop": 3.4,
      "radius": 0.28,
      "label": "m_B",
      "mass": 1.5
    },
    {
      "type": "rope",
      "id": "r",
      "path": [
        "A",
        "P",
        "B"
      ]
    },
    {
      "type": "vector",
      "id": "PA",
      "on": "A",
      "direction": "down",
      "value": 19.62,
      "label": "\\vec{P}_A",
      "label_position": "left"
    },
    {
      "type": "vector",
      "id": "TA",
      "on": "A",
      "at": "rope",
      "direction": "toward",
      "toward": "r",
      "value": 16.8,
      "label": "\\vec{T}",
      "label_position": "left"
    },
    {
      "type": "vector",
      "id": "PB",
      "on": "B",
      "direction": "down",
      "value": 14.72,
      "label": "\\vec{P}_B",
      "label_position": "right"
    },
    {
      "type": "vector",
      "id": "TB",
      "on": "B",
      "at": "rope",
      "direction": "toward",
      "toward": "r",
      "value": 16.8,
      "label": "\\vec{T}",
      "label_position": "right"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ropes": {
    "r": {
      "path": [
        "A",
        "P",
        "B"
      ],
      "drawn_length": 6.927876,
      "pulleys": {
        "P": {
          "wrap_deg": 180.0,
          "sense": "clockwise"
        }
      }
    }
  },
  "vectors": {
    "PA": {
      "on": "A",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 19.62,
      "x": 0.0,
      "y": -19.62
    },
    "TA": {
      "on": "A",
      "kind": "force",
      "direction_deg": 90.0,
      "value": 16.8,
      "x": 0.0,
      "y": 16.8
    },
    "PB": {
      "on": "B",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 14.72,
      "x": 0.0,
      "y": -14.72
    },
    "TB": {
      "on": "B",
      "kind": "force",
      "direction_deg": 90.0,
      "value": 16.8,
      "x": 0.0,
      "y": 16.8
    }
  },
  "bodies": {
    "A": {
      "mass": 2.0,
      "weight": 19.62,
      "forces": [
        "PA",
        "TA"
      ],
      "resultant_x": 0.0,
      "resultant_y": -2.82,
      "resultant": 2.82,
      "resultant_direction_deg": -90.0,
      "balanced": false,
      "acceleration": 1.41
    },
    "B": {
      "mass": 1.5,
      "weight": 14.715,
      "forces": [
        "PB",
        "TB"
      ],
      "resultant_x": 0.0,
      "resultant_y": 2.08,
      "resultant": 2.08,
      "resultant_direction_deg": 90.0,
      "balanced": false,
      "acceleration": 1.386667
    }
  }
}
```

</details>

<a id="mechanics-cantilever"></a>
### Cantilever

![mechanics / cantilever](mechanics/cantilever.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "force_unit": "kN"
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ],
      "label": "A",
      "label_position": "below right"
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        5,
        0
      ],
      "label": "B",
      "label_position": "above right"
    },
    {
      "type": "beam",
      "id": "AB",
      "between": [
        "A",
        "B"
      ],
      "length_value": 3,
      "show_reactions": true
    },
    {
      "type": "support",
      "id": "fix",
      "at": "A",
      "kind": "fixed",
      "size": 0.9
    },
    {
      "type": "vector",
      "id": "F",
      "on": "AB",
      "at": "B",
      "direction": "down",
      "value": 6,
      "label": "\\vec{F}",
      "label_position": "right"
    },
    {
      "type": "dimension",
      "between": [
        "A",
        "B"
      ],
      "text": "3 m",
      "offset": -1.0
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vectors": {
    "F": {
      "on": "AB",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 6.0,
      "x": 0.0,
      "y": -6.0
    }
  },
  "beams": {
    "AB": {
      "length": 3.0,
      "loads": [
        "F"
      ],
      "supports": [
        "fix"
      ],
      "status": "solved",
      "reactions": {
        "fix": {
          "x": 0.0,
          "y": 6.0,
          "moment": 18.0,
          "magnitude": 6.0
        }
      },
      "total_load_x": 0.0,
      "total_load_y": -6.0
    }
  }
}
```

</details>

<a id="mechanics-floating-block"></a>
### Floating block

![mechanics / floating_block](mechanics/floating_block.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "fluid",
      "id": "tank",
      "corner": [
        0,
        0
      ],
      "size": [
        5,
        3.4
      ],
      "level": 2.4,
      "label": "water"
    },
    {
      "type": "block",
      "id": "C",
      "at": [
        2.5,
        2.2
      ],
      "width": 1.6,
      "height": 1.0,
      "label": "C"
    },
    {
      "type": "vector",
      "id": "W",
      "on": "C",
      "direction": "down",
      "value": 6,
      "label": "\\vec{P}",
      "label_position": "right"
    },
    {
      "type": "vector",
      "id": "A",
      "on": "C",
      "direction": "up",
      "value": 6,
      "label": "\\vec{\\Pi}_A",
      "label_position": "right"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vectors": {
    "W": {
      "on": "C",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 6.0,
      "x": 0.0,
      "y": -6.0
    },
    "A": {
      "on": "C",
      "kind": "force",
      "direction_deg": 90.0,
      "value": 6.0,
      "x": 0.0,
      "y": 6.0
    }
  },
  "bodies": {
    "C": {
      "forces": [
        "W",
        "A"
      ],
      "resultant_x": 0.0,
      "resultant_y": 0.0,
      "resultant": 0.0,
      "resultant_direction_deg": null,
      "balanced": true,
      "submerged_fraction": 0.7
    }
  }
}
```

</details>

<a id="mechanics-free-body-incline"></a>
### Free body incline

![mechanics / free_body_incline](mechanics/free_body_incline.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "incline",
      "id": "plane",
      "foot": [
        0,
        0
      ],
      "angle": 25,
      "length": 7,
      "angle_label": "\\alpha"
    },
    {
      "type": "block",
      "id": "S",
      "on": "plane",
      "position": 3.6,
      "width": 1.6,
      "height": 1,
      "label": "S",
      "mass": 3
    },
    {
      "type": "axes",
      "id": "frame",
      "origin": "S",
      "labels": [
        "x",
        "y"
      ],
      "length": 2.2,
      "both_ways": true
    },
    {
      "type": "vector",
      "id": "W",
      "on": "S",
      "direction": "down",
      "value": 29.43,
      "label": "\\vec{P}"
    },
    {
      "type": "components",
      "vector": "W",
      "axes": "frame",
      "labels": [
        "\\vec{P}_x",
        "\\vec{P}_y"
      ]
    },
    {
      "type": "vector",
      "id": "N",
      "on": "S",
      "at": "contact",
      "direction": "normal",
      "value": 26.67,
      "label": "\\vec{R}_n"
    },
    {
      "type": "vector",
      "id": "f",
      "on": "S",
      "at": "contact",
      "direction": "up_slope",
      "value": 8,
      "label": "\\vec{f}"
    },
    {
      "type": "center_of_mass",
      "on": "S"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "inclines": {
    "plane": {
      "angle_deg": 25.0,
      "slope_length": 7.0,
      "height": 2.958328,
      "base": 6.344155
    }
  },
  "vectors": {
    "W": {
      "on": "S",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 29.43,
      "x": 0.0,
      "y": -29.43,
      "along_slope": -12.437655,
      "normal": -26.672638
    },
    "N": {
      "on": "S",
      "kind": "force",
      "direction_deg": 115.0,
      "value": 26.67,
      "x": -11.271229,
      "y": 24.171229,
      "along_slope": 0.0,
      "normal": 26.67
    },
    "f": {
      "on": "S",
      "kind": "force",
      "direction_deg": 25.0,
      "value": 8.0,
      "x": 7.250462,
      "y": 3.380946,
      "along_slope": 8.0,
      "normal": 0.0
    }
  },
  "components": {
    "W": {
      "axes": "frame",
      "first": -12.437655,
      "second": -26.672638
    }
  },
  "bodies": {
    "S": {
      "mass": 3.0,
      "weight": 29.43,
      "forces": [
        "W",
        "N",
        "f"
      ],
      "resultant_x": -4.020767,
      "resultant_y": -1.877825,
      "resultant": 4.437656,
      "resultant_direction_deg": -154.965938,
      "balanced": false,
      "resultant_along_slope": -4.437655,
      "resultant_normal": -0.002638,
      "acceleration": 1.479219
    }
  }
}
```

</details>

<a id="mechanics-incline-pulley"></a>
### Incline pulley

![mechanics / incline_pulley](mechanics/incline_pulley.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "force_unit": "N"
  },
  "steps": [
    {
      "type": "incline",
      "id": "plane",
      "foot": [
        0,
        0
      ],
      "angle": 30,
      "length": 6
    },
    {
      "type": "block",
      "id": "A",
      "on": "plane",
      "position": 2.8,
      "label": "m_1",
      "mass": 2
    },
    {
      "type": "pulley",
      "id": "P",
      "top_of": "plane",
      "label": "(P)"
    },
    {
      "type": "ball",
      "id": "B",
      "hang_from": "P",
      "side": "right",
      "drop": 2.2,
      "radius": 0.3,
      "label": "m_2",
      "mass": 1.5
    },
    {
      "type": "rope",
      "id": "r",
      "path": [
        "A",
        "P",
        "B"
      ]
    },
    {
      "type": "vector",
      "id": "P1",
      "on": "A",
      "direction": "down",
      "value": 19.62,
      "label": "\\vec{P}_1"
    },
    {
      "type": "vector",
      "id": "R1",
      "on": "A",
      "at": "contact",
      "direction": "normal",
      "value": 16.99,
      "label": "\\vec{R}"
    },
    {
      "type": "vector",
      "id": "T1",
      "on": "A",
      "at": "rope",
      "direction": "toward",
      "toward": "r",
      "value": 12.5,
      "label": "\\vec{T}_1"
    },
    {
      "type": "vector",
      "id": "P2",
      "on": "B",
      "direction": "down",
      "value": 14.72,
      "label": "\\vec{P}_2"
    },
    {
      "type": "vector",
      "id": "T2",
      "on": "B",
      "at": "rope",
      "direction": "toward",
      "toward": "r",
      "value": 12.5,
      "label": "\\vec{T}_2",
      "label_position": "left"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "inclines": {
    "plane": {
      "angle_deg": 30.0,
      "slope_length": 6.0,
      "height": 3.0,
      "base": 5.196152
    }
  },
  "ropes": {
    "r": {
      "path": [
        "A",
        "P",
        "B"
      ],
      "drawn_length": 6.017181,
      "pulleys": {
        "P": {
          "wrap_deg": 120.0,
          "sense": "clockwise"
        }
      }
    }
  },
  "vectors": {
    "P1": {
      "on": "A",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 19.62,
      "x": 0.0,
      "y": -19.62,
      "along_slope": -9.81,
      "normal": -16.991418
    },
    "R1": {
      "on": "A",
      "kind": "force",
      "direction_deg": 120.0,
      "value": 16.99,
      "x": -8.495,
      "y": 14.713772,
      "along_slope": 0.0,
      "normal": 16.99
    },
    "T1": {
      "on": "A",
      "kind": "force",
      "direction_deg": 30.0,
      "value": 12.5,
      "x": 10.825318,
      "y": 6.25,
      "along_slope": 12.5,
      "normal": 0.0
    },
    "P2": {
      "on": "B",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 14.72,
      "x": 0.0,
      "y": -14.72
    },
    "T2": {
      "on": "B",
      "kind": "force",
      "direction_deg": 90.0,
      "value": 12.5,
      "x": 0.0,
      "y": 12.5
    }
  },
  "bodies": {
    "A": {
      "mass": 2.0,
      "weight": 19.62,
      "forces": [
        "P1",
        "R1",
        "T1"
      ],
      "resultant_x": 2.330318,
      "resultant_y": 1.343772,
      "resultant": 2.69,
      "resultant_direction_deg": 29.969788,
      "balanced": false,
      "resultant_along_slope": 2.69,
      "resultant_normal": -0.001418,
      "acceleration": 1.345
    },
    "B": {
      "mass": 1.5,
      "weight": 14.715,
      "forces": [
        "P2",
        "T2"
      ],
      "resultant_x": 0.0,
      "resultant_y": -2.22,
      "resultant": 2.22,
      "resultant_direction_deg": -90.0,
      "balanced": false,
      "acceleration": 1.48
    }
  }
}
```

</details>

<a id="mechanics-pendulum"></a>
### Pendulum

![mechanics / pendulum](mechanics/pendulum.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "ceiling",
      "id": "c",
      "at": [
        0,
        0
      ],
      "width": 2.4
    },
    {
      "type": "point",
      "id": "O",
      "at": [
        0,
        0
      ],
      "label": "O",
      "label_position": "below left"
    },
    {
      "type": "point",
      "id": "M",
      "at": [
        1.71,
        -3.76
      ]
    },
    {
      "type": "ball",
      "id": "bob",
      "at": [
        1.71,
        -3.76
      ],
      "radius": 0.28,
      "label": "M",
      "label_position": "right"
    },
    {
      "type": "rod",
      "id": "arm",
      "between": [
        "O",
        "bob"
      ],
      "label": "\\ell"
    },
    {
      "type": "angle",
      "at": "O",
      "between": [
        -90,
        -65.5
      ],
      "label": "\\theta",
      "radius": 1.3,
      "reference_line": true
    },
    {
      "type": "vector",
      "id": "W",
      "on": "bob",
      "direction": "down",
      "length": 1.5,
      "label": "\\vec{P}"
    },
    {
      "type": "vector",
      "id": "T",
      "on": "bob",
      "direction": "toward",
      "toward": "O",
      "length": 1.3,
      "label": "\\vec{T}",
      "label_position": "left"
    },
    {
      "type": "trajectory",
      "points": [
        [
          -1.746,
          -3.744
        ],
        [
          -1.413,
          -3.881
        ],
        [
          -1.069,
          -3.99
        ],
        [
          -0.717,
          -4.068
        ],
        [
          -0.36,
          -4.115
        ],
        [
          0.0,
          -4.131
        ],
        [
          0.36,
          -4.115
        ],
        [
          0.717,
          -4.068
        ],
        [
          1.069,
          -3.99
        ],
        [
          1.413,
          -3.881
        ],
        [
          1.746,
          -3.744
        ]
      ],
      "arrow": false
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vectors": {
    "W": {
      "on": "bob",
      "kind": "force",
      "direction_deg": -90.0
    },
    "T": {
      "on": "bob",
      "kind": "force",
      "direction_deg": 114.455435
    }
  }
}
```

</details>

<a id="mechanics-projectile"></a>
### Projectile

![mechanics / projectile](mechanics/projectile.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "projectile",
      "id": "shot",
      "speed": 15,
      "angle": 50,
      "height": 2,
      "width": 9
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "projectiles": {
    "shot": {
      "speed": 15.0,
      "angle_deg": 50.0,
      "launch_height": 2.0,
      "g": 9.81,
      "time_of_flight": 2.505391,
      "range": 24.156519,
      "max_height": 8.729634,
      "time_to_apex": 1.171322,
      "impact_speed": 16.255461,
      "impact_angle_below_horizontal_deg": 53.61963,
      "equation": "y = 2.0 + 1.191754 x - 0.052762 x^2",
      "drawing_scale_cm_per_m": 0.37257
    }
  }
}
```

</details>

<a id="mechanics-satellite"></a>
### Satellite

![mechanics / satellite](mechanics/satellite.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "orbit",
      "id": "orb",
      "body_radius": 1.3,
      "orbit_radius": 2.6,
      "satellite_angle": 35,
      "velocity_label": "\\vec{v}",
      "force_label": "\\vec{F}",
      "show_altitude": true,
      "show_radius": false,
      "central_mass": 5.97e+24,
      "orbit_radius_value": 6771000.0
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "orbits": {
    "orb": {
      "orbit_radius": 6771000.0,
      "central_mass": 5.97e+24,
      "speed": 7671.033155,
      "period": 5545.986682,
      "gravitational_field": 8.690703
    }
  }
}
```

</details>

<a id="mechanics-simply-supported-beam"></a>
### Simply supported beam

![mechanics / simply_supported_beam](mechanics/simply_supported_beam.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "force_unit": "kN"
  },
  "steps": [
    {
      "type": "point",
      "id": "A",
      "at": [
        0,
        0
      ],
      "label": "A",
      "label_position": "above left"
    },
    {
      "type": "point",
      "id": "B",
      "at": [
        8,
        0
      ],
      "label": "B",
      "label_position": "above right"
    },
    {
      "type": "point",
      "id": "C",
      "at": [
        2,
        0
      ]
    },
    {
      "type": "beam",
      "id": "AB",
      "between": [
        "A",
        "B"
      ],
      "length_value": 8,
      "show_reactions": true
    },
    {
      "type": "support",
      "id": "sA",
      "at": "A",
      "kind": "pin"
    },
    {
      "type": "support",
      "id": "sB",
      "at": "B",
      "kind": "roller"
    },
    {
      "type": "vector",
      "id": "F",
      "on": "AB",
      "at": "C",
      "direction": "down",
      "value": 10,
      "label": "\\vec{F}",
      "label_position": "left"
    },
    {
      "type": "load",
      "id": "q",
      "beam": "AB",
      "span": [
        0.5,
        1
      ],
      "value": 2,
      "label": "$q = 2$ kN/m"
    },
    {
      "type": "dimension",
      "between": [
        "A",
        "C"
      ],
      "text": "2 m",
      "offset": -1.2
    },
    {
      "type": "dimension",
      "between": [
        "A",
        "B"
      ],
      "text": "8 m",
      "offset": -1.9
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "vectors": {
    "F": {
      "on": "AB",
      "kind": "force",
      "direction_deg": -90.0,
      "value": 10.0,
      "x": 0.0,
      "y": -10.0
    }
  },
  "beams": {
    "AB": {
      "length": 8.0,
      "loads": [
        "F",
        "q"
      ],
      "supports": [
        "sA",
        "sB"
      ],
      "status": "solved",
      "reactions": {
        "sA": {
          "x": 0.0,
          "y": 9.5,
          "magnitude": 9.5
        },
        "sB": {
          "x": 0.0,
          "y": 8.5,
          "magnitude": 8.5
        }
      },
      "total_load_x": 0.0,
      "total_load_y": -18.0
    }
  }
}
```

</details>

<a id="mechanics-spring-oscillator"></a>
### Spring oscillator

![mechanics / spring_oscillator](mechanics/spring_oscillator.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "steps": [
    {
      "type": "ground",
      "id": "floor",
      "y": 0
    },
    {
      "type": "wall",
      "id": "w",
      "x": 0,
      "y_range": [
        0,
        1.8
      ],
      "side": "left"
    },
    {
      "type": "block",
      "id": "M",
      "on": "floor",
      "position": 4,
      "label": "m",
      "width": 1.2,
      "height": 1
    },
    {
      "type": "spring",
      "id": "k",
      "between": [
        "w",
        "M"
      ],
      "coils": 9,
      "label": "k",
      "stiffness": 40,
      "rest_length": 0.25,
      "length_value": 0.32
    },
    {
      "type": "vector",
      "id": "W",
      "on": "M",
      "direction": "down",
      "length": 1.2,
      "label": "\\vec{P}"
    },
    {
      "type": "vector",
      "id": "R",
      "on": "M",
      "at": "contact",
      "direction": "up",
      "length": 1.2,
      "label": "\\vec{R}",
      "label_position": "right"
    },
    {
      "type": "vector",
      "id": "T",
      "on": "M",
      "at": "back",
      "direction": "left",
      "length": 0.8,
      "label": "\\vec{T}",
      "label_position": "above"
    },
    {
      "type": "axes",
      "id": "ax",
      "origin": [
        0,
        -0.7
      ],
      "labels": [
        "x",
        "y"
      ],
      "length": 5.5,
      "draw": "x"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "springs": {
    "k": {
      "between": [
        "w",
        "M"
      ],
      "drawn_length": 3.4,
      "length": 0.32,
      "rest_length": 0.25,
      "extension": 0.07,
      "force": 2.8,
      "state": "stretched"
    }
  },
  "vectors": {
    "W": {
      "on": "M",
      "kind": "force",
      "direction_deg": -90.0
    },
    "R": {
      "on": "M",
      "kind": "force",
      "direction_deg": 90.0
    },
    "T": {
      "on": "M",
      "kind": "force",
      "direction_deg": 180.0
    }
  }
}
```

</details>

## optics

Geometrical optics: thin lenses and lens systems with their characteristic rays and images, plane and spherical mirrors, refraction at a boundary and prisms, with images, magnifications and angles computed.

<a id="optics-astronomical-telescope"></a>
### Astronomical telescope

![optics / astronomical_telescope](optics/astronomical_telescope.png)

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

<a id="optics-concave-mirror"></a>
### Concave mirror

![optics / concave_mirror](optics/concave_mirror.png)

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

<a id="optics-converging-real-image"></a>
### Converging real image

![optics / converging_real_image](optics/converging_real_image.png)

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

<a id="optics-convex-mirror"></a>
### Convex mirror

![optics / convex_mirror](optics/convex_mirror.png)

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

<a id="optics-diverging-lens"></a>
### Diverging lens

![optics / diverging_lens](optics/diverging_lens.png)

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

<a id="optics-exercise-blank"></a>
### Exercise blank

![optics / exercise_blank](optics/exercise_blank.png)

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

<a id="optics-magnifier"></a>
### Magnifier

![optics / magnifier](optics/magnifier.png)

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

<a id="optics-microscope"></a>
### Microscope

![optics / microscope](optics/microscope.png)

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

<a id="optics-plane-mirror"></a>
### Plane mirror

![optics / plane_mirror](optics/plane_mirror.png)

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

<a id="optics-prism"></a>
### Prism

![optics / prism](optics/prism.png)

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

<a id="optics-prism-dispersion"></a>
### Prism dispersion

![optics / prism_dispersion](optics/prism_dispersion.png)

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

<a id="optics-refraction-air-water"></a>
### Refraction air water

![optics / refraction_air_water](optics/refraction_air_water.png)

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

<a id="optics-total-internal-reflection"></a>
### Total internal reflection

![optics / total_internal_reflection](optics/total_internal_reflection.png)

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

## oscilloscope

The screen of an oscilloscope with one or two signals (sine, square, triangle, sawtooth, rectified), its sensitivities and time base, the period, peak and phase shift read on it, or a Lissajous figure.

<a id="oscilloscope-half-rectified-french"></a>
### Half rectified french

![oscilloscope / half_rectified_french](oscilloscope/half_rectified_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "frequency": 50,
  "channels": [
    {
      "amplitude": 10,
      "volts_per_div": 5,
      "position": 2,
      "label": "u"
    },
    {
      "shape": "half_rectified",
      "amplitude": 9.4,
      "volts_per_div": 5,
      "position": -2,
      "label": "u_R"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "mode": "time",
  "formulas": {
    "period": "T = divisions x time base",
    "peak": "Um = divisions x sensitivity",
    "rms": "U = Um / sqrt(2) for a sine",
    "phase": "phi = 360 dt / T"
  },
  "time_per_div_s": 0.005,
  "channels": [
    {
      "channel": 1,
      "shape": "sine",
      "volts_per_div": 5.0,
      "peak_V": 10.0,
      "peak_div": 2.0,
      "mean_V": 0.0,
      "rms_V": 7.071,
      "peak_to_peak_V": 20.0,
      "period_s": 0.02,
      "period_div": 4.0,
      "frequency_Hz": 50.0
    },
    {
      "channel": 2,
      "shape": "half_rectified",
      "volts_per_div": 5.0,
      "peak_V": 9.4,
      "peak_div": 1.88,
      "mean_V": 2.992,
      "rms_V": 4.7,
      "peak_to_peak_V": 9.4,
      "period_s": 0.02,
      "period_div": 4.0,
      "frequency_Hz": 50.0
    }
  ],
  "phase_of_1_over_2_deg": 0.0,
  "time_shift_s": 0.0,
  "time_shift_div": 0.0
}
```

</details>

<a id="oscilloscope-lissajous-ellipse"></a>
### Lissajous ellipse

![oscilloscope / lissajous_ellipse](oscilloscope/lissajous_ellipse.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "mode": "xy",
  "frequency": 100,
  "channels": [
    {
      "amplitude": 4,
      "volts_per_div": 1
    },
    {
      "amplitude": 3,
      "volts_per_div": 1,
      "phase": 50
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "mode": "xy",
  "formulas": {
    "period": "T = divisions x time base",
    "peak": "Um = divisions x sensitivity",
    "rms": "U = Um / sqrt(2) for a sine",
    "phase": "phi = 360 dt / T"
  },
  "time_per_div_s": 0.005,
  "channels": [
    {
      "channel": 1,
      "shape": "sine",
      "volts_per_div": 1.0,
      "peak_V": 4.0,
      "peak_div": 4.0,
      "mean_V": 0.0,
      "rms_V": 2.828,
      "peak_to_peak_V": 8.0,
      "period_s": 0.01,
      "period_div": 2.0,
      "frequency_Hz": 100.0
    },
    {
      "channel": 2,
      "shape": "sine",
      "volts_per_div": 1.0,
      "peak_V": 3.0,
      "peak_div": 3.0,
      "mean_V": 0.0,
      "rms_V": 2.121,
      "peak_to_peak_V": 6.0,
      "period_s": 0.01,
      "period_div": 2.0,
      "frequency_Hz": 100.0
    }
  ],
  "phase_of_1_over_2_deg": -50.0,
  "time_shift_s": 0.001389,
  "time_shift_div": 0.2778,
  "frequency_ratio_2_over_1": 1.0,
  "lissajous": "an ellipse"
}
```

</details>

<a id="oscilloscope-lissajous-three-two"></a>
### Lissajous three two

![oscilloscope / lissajous_three_two](oscilloscope/lissajous_three_two.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "mode": "xy",
  "frequency": 200,
  "channels": [
    {
      "amplitude": 4,
      "volts_per_div": 1
    },
    {
      "amplitude": 3.5,
      "volts_per_div": 1,
      "frequency": 300,
      "phase": 90
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "mode": "xy",
  "formulas": {
    "period": "T = divisions x time base",
    "peak": "Um = divisions x sensitivity",
    "rms": "U = Um / sqrt(2) for a sine",
    "phase": "phi = 360 dt / T"
  },
  "time_per_div_s": 0.002,
  "channels": [
    {
      "channel": 1,
      "shape": "sine",
      "volts_per_div": 1.0,
      "peak_V": 4.0,
      "peak_div": 4.0,
      "mean_V": 0.0,
      "rms_V": 2.828,
      "peak_to_peak_V": 8.0,
      "period_s": 0.005,
      "period_div": 2.5,
      "frequency_Hz": 200.0
    },
    {
      "channel": 2,
      "shape": "sine",
      "volts_per_div": 1.0,
      "peak_V": 3.5,
      "peak_div": 3.5,
      "mean_V": 0.0,
      "rms_V": 2.475,
      "peak_to_peak_V": 7.0,
      "period_s": 0.003333,
      "period_div": 1.667,
      "frequency_Hz": 300.0
    }
  ],
  "frequency_ratio_2_over_1": 1.5
}
```

</details>

<a id="oscilloscope-phase-shift-rc"></a>
### Phase shift rc

![oscilloscope / phase_shift_rc](oscilloscope/phase_shift_rc.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "frequency": 250,
  "time_per_div": 0.0005,
  "channels": [
    {
      "amplitude": 6,
      "volts_per_div": 2,
      "label": "u"
    },
    {
      "amplitude": 4,
      "volts_per_div": 2,
      "phase": -45,
      "label": "u_C"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "mode": "time",
  "formulas": {
    "period": "T = divisions x time base",
    "peak": "Um = divisions x sensitivity",
    "rms": "U = Um / sqrt(2) for a sine",
    "phase": "phi = 360 dt / T"
  },
  "time_per_div_s": 0.0005,
  "channels": [
    {
      "channel": 1,
      "shape": "sine",
      "volts_per_div": 2.0,
      "peak_V": 6.0,
      "peak_div": 3.0,
      "mean_V": 0.0,
      "rms_V": 4.243,
      "peak_to_peak_V": 12.0,
      "period_s": 0.004,
      "period_div": 8.0,
      "frequency_Hz": 250.0
    },
    {
      "channel": 2,
      "shape": "sine",
      "volts_per_div": 2.0,
      "peak_V": 4.0,
      "peak_div": 2.0,
      "mean_V": 0.0,
      "rms_V": 2.828,
      "peak_to_peak_V": 8.0,
      "period_s": 0.004,
      "period_div": 8.0,
      "frequency_Hz": 250.0
    }
  ],
  "phase_of_1_over_2_deg": 45.0,
  "time_shift_s": 0.0005,
  "time_shift_div": 1.0
}
```

</details>

<a id="oscilloscope-rectified-and-dc"></a>
### Rectified and dc

![oscilloscope / rectified_and_dc](oscilloscope/rectified_and_dc.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "frequency": 50,
  "channels": [
    {
      "shape": "rectified",
      "amplitude": 12,
      "volts_per_div": 5
    },
    {
      "shape": "dc",
      "amplitude": 7.6,
      "volts_per_div": 5
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "mode": "time",
  "formulas": {
    "period": "T = divisions x time base",
    "peak": "Um = divisions x sensitivity",
    "rms": "U = Um / sqrt(2) for a sine",
    "phase": "phi = 360 dt / T"
  },
  "time_per_div_s": 0.005,
  "channels": [
    {
      "channel": 1,
      "shape": "rectified",
      "volts_per_div": 5.0,
      "peak_V": 12.0,
      "peak_div": 2.4,
      "mean_V": 7.639,
      "rms_V": 8.485,
      "peak_to_peak_V": 12.0,
      "period_s": 0.01,
      "period_div": 2.0,
      "frequency_Hz": 100.0
    },
    {
      "channel": 2,
      "shape": "dc",
      "volts_per_div": 5.0,
      "peak_V": 7.6,
      "peak_div": 1.52,
      "mean_V": 7.6,
      "rms_V": 7.6
    }
  ]
}
```

</details>

<a id="oscilloscope-sine-readings"></a>
### Sine readings

![oscilloscope / sine_readings](oscilloscope/sine_readings.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "channels": [
    {
      "amplitude_div": 3,
      "volts_per_div": 2
    }
  ],
  "period_div": 4,
  "time_per_div": 0.005
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "mode": "time",
  "formulas": {
    "period": "T = divisions x time base",
    "peak": "Um = divisions x sensitivity",
    "rms": "U = Um / sqrt(2) for a sine",
    "phase": "phi = 360 dt / T"
  },
  "time_per_div_s": 0.005,
  "channels": [
    {
      "channel": 1,
      "shape": "sine",
      "volts_per_div": 2.0,
      "peak_V": 6.0,
      "peak_div": 3.0,
      "mean_V": 0.0,
      "rms_V": 4.243,
      "peak_to_peak_V": 12.0,
      "period_s": 0.02,
      "period_div": 4.0,
      "frequency_Hz": 50.0
    }
  ]
}
```

</details>

<a id="oscilloscope-square-and-triangle"></a>
### Square and triangle

![oscilloscope / square_and_triangle](oscilloscope/square_and_triangle.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "frequency": 1000,
  "channels": [
    {
      "shape": "square",
      "amplitude": 5,
      "volts_per_div": 5,
      "position": 2
    },
    {
      "shape": "triangle",
      "amplitude": 1,
      "volts_per_div": 0.5,
      "position": -1.8
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "mode": "time",
  "formulas": {
    "period": "T = divisions x time base",
    "peak": "Um = divisions x sensitivity",
    "rms": "U = Um / sqrt(2) for a sine",
    "phase": "phi = 360 dt / T"
  },
  "time_per_div_s": 0.0005,
  "channels": [
    {
      "channel": 1,
      "shape": "square",
      "volts_per_div": 5.0,
      "peak_V": 5.0,
      "peak_div": 1.0,
      "mean_V": 0.0,
      "rms_V": 5.0,
      "peak_to_peak_V": 10.0,
      "period_s": 0.001,
      "period_div": 2.0,
      "frequency_Hz": 1000.0
    },
    {
      "channel": 2,
      "shape": "triangle",
      "volts_per_div": 0.5,
      "peak_V": 1.0,
      "peak_div": 2.0,
      "mean_V": 0.0,
      "rms_V": 0.5774,
      "peak_to_peak_V": 2.0,
      "period_s": 0.001,
      "period_div": 2.0,
      "frequency_Hz": 1000.0
    }
  ],
  "phase_of_1_over_2_deg": 0.0,
  "time_shift_s": 0.0,
  "time_shift_div": 0.0
}
```

</details>

<a id="oscilloscope-statement-french"></a>
### Statement french

![oscilloscope / statement_french](oscilloscope/statement_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "statement": true,
  "period_div": 5,
  "time_per_div": 0.002,
  "channels": [
    {
      "amplitude_div": 2.5,
      "volts_per_div": 0.5
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "mode": "time",
  "formulas": {
    "period": "T = divisions x time base",
    "peak": "Um = divisions x sensitivity",
    "rms": "U = Um / sqrt(2) for a sine",
    "phase": "phi = 360 dt / T"
  },
  "time_per_div_s": 0.002,
  "channels": [
    {
      "channel": 1,
      "shape": "sine",
      "volts_per_div": 0.5,
      "peak_V": 1.25,
      "peak_div": 2.5,
      "mean_V": 0.0,
      "rms_V": 0.8839,
      "peak_to_peak_V": 2.5,
      "period_s": 0.01,
      "period_div": 5.0,
      "frequency_Hz": 100.0
    }
  ]
}
```

</details>

## pedigree

Pedigrees in genetics: generations laid out and numbered, standard symbols, the modes of inheritance that can explain the tree and the genotypes deduced for a chosen mode

<a id="pedigree-albinism-analysis"></a>
### Albinism analysis

![pedigree / albinism_analysis](pedigree/albinism_analysis.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Albinism in a family: which modes of inheritance are possible?",
  "trait": "albinism",
  "individuals": [
    {
      "id": "g1",
      "sex": "male"
    },
    {
      "id": "g2",
      "sex": "female"
    },
    {
      "id": "a",
      "sex": "male",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "w",
      "sex": "female"
    },
    {
      "id": "b",
      "sex": "female",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "h",
      "sex": "male"
    },
    {
      "id": "e",
      "sex": "male",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "c1",
      "sex": "male",
      "father": "a",
      "mother": "w",
      "affected": true,
      "proband": true
    },
    {
      "id": "c2",
      "sex": "female",
      "father": "a",
      "mother": "w"
    },
    {
      "id": "c3",
      "sex": "female",
      "father": "a",
      "mother": "w",
      "affected": true
    },
    {
      "id": "c4",
      "sex": "male",
      "father": "h",
      "mother": "b"
    },
    {
      "id": "c5",
      "sex": "female",
      "father": "h",
      "mother": "b"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "albinism",
  "generations": 3,
  "individuals": [
    {
      "id": "g1",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "g2",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a",
      "number": "II-1",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "w",
      "number": "II-2",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "b",
      "number": "II-3",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "h",
      "number": "II-4",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "e",
      "number": "II-5",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "c1",
      "number": "III-1",
      "generation": "III",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c2",
      "number": "III-2",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c3",
      "number": "III-3",
      "generation": "III",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c4",
      "number": "III-4",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    },
    {
      "id": "c5",
      "number": "III-5",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-1",
      "II-2"
    ],
    [
      "II-4",
      "II-3"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": false,
      "reason": "III-1 is affected but neither parent is"
    },
    "X-linked recessive": {
      "possible": false,
      "reason": "III-3 is an affected daughter of an unaffected father"
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "III-1 is an affected son of an unaffected mother"
    },
    "Y-linked": {
      "possible": false,
      "reason": "III-3 is an affected female"
    },
    "mitochondrial": {
      "possible": false,
      "reason": "III-1 and the mother II-2 differ, but a child gets the mother's mitochondria"
    }
  },
  "possible_modes": [
    "autosomal recessive"
  ]
}
```

</details>

<a id="pedigree-albinism-genotypes"></a>
### Albinism genotypes

![pedigree / albinism_genotypes](pedigree/albinism_genotypes.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Albinism: genotypes deduced for an autosomal recessive trait",
  "trait": "albinism",
  "inheritance": "autosomal_recessive",
  "individuals": [
    {
      "id": "g1",
      "sex": "male"
    },
    {
      "id": "g2",
      "sex": "female"
    },
    {
      "id": "a",
      "sex": "male",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "w",
      "sex": "female"
    },
    {
      "id": "b",
      "sex": "female",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "h",
      "sex": "male"
    },
    {
      "id": "e",
      "sex": "male",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "c1",
      "sex": "male",
      "father": "a",
      "mother": "w",
      "affected": true,
      "proband": true
    },
    {
      "id": "c2",
      "sex": "female",
      "father": "a",
      "mother": "w"
    },
    {
      "id": "c3",
      "sex": "female",
      "father": "a",
      "mother": "w",
      "affected": true
    },
    {
      "id": "c4",
      "sex": "male",
      "father": "h",
      "mother": "b"
    },
    {
      "id": "c5",
      "sex": "female",
      "father": "h",
      "mother": "b"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "albinism",
  "generations": 3,
  "individuals": [
    {
      "id": "g1",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "g2",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a",
      "number": "II-1",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "w",
      "number": "II-2",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "b",
      "number": "II-3",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "h",
      "number": "II-4",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "e",
      "number": "II-5",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "c1",
      "number": "III-1",
      "generation": "III",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c2",
      "number": "III-2",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c3",
      "number": "III-3",
      "generation": "III",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c4",
      "number": "III-4",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    },
    {
      "id": "c5",
      "number": "III-5",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-1",
      "II-2"
    ],
    [
      "II-4",
      "II-3"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": false,
      "reason": "III-1 is affected but neither parent is"
    },
    "X-linked recessive": {
      "possible": false,
      "reason": "III-3 is an affected daughter of an unaffected father"
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "III-1 is an affected son of an unaffected mother"
    },
    "Y-linked": {
      "possible": false,
      "reason": "III-3 is an affected female"
    },
    "mitochondrial": {
      "possible": false,
      "reason": "III-1 and the mother II-2 differ, but a child gets the mother's mitochondria"
    }
  },
  "possible_modes": [
    "autosomal recessive"
  ],
  "inheritance": "autosomal recessive",
  "inheritance_possible": true,
  "genotypes": {
    "I-1": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "I-2": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-1": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "II-2": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "II-3": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-4": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-5": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-1": {
      "possible": [
        "aa"
      ],
      "label": "aa"
    },
    "III-2": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-3": {
      "possible": [
        "aa"
      ],
      "label": "aa"
    },
    "III-4": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-5": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    }
  }
}
```

</details>

<a id="pedigree-cousin-marriage"></a>
### Cousin marriage

![pedigree / cousin_marriage](pedigree/cousin_marriage.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "A recessive disease revealed by a marriage between first cousins",
  "trait": "the disease",
  "inheritance": "autosomal_recessive",
  "color": "blue",
  "couples": [
    {
      "partners": [
        "c1",
        "c2"
      ],
      "consanguineous": true
    }
  ],
  "individuals": [
    {
      "id": "g1",
      "sex": "male"
    },
    {
      "id": "g2",
      "sex": "female"
    },
    {
      "id": "s1",
      "sex": "male",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "w1",
      "sex": "female"
    },
    {
      "id": "s2",
      "sex": "female",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "h2",
      "sex": "male"
    },
    {
      "id": "c0",
      "sex": "female",
      "father": "s1",
      "mother": "w1"
    },
    {
      "id": "c1",
      "sex": "male",
      "father": "s1",
      "mother": "w1"
    },
    {
      "id": "c2",
      "sex": "female",
      "father": "h2",
      "mother": "s2"
    },
    {
      "id": "c3",
      "sex": "male",
      "father": "h2",
      "mother": "s2"
    },
    {
      "id": "d1",
      "sex": "male",
      "father": "c1",
      "mother": "c2"
    },
    {
      "id": "d2",
      "sex": "female",
      "father": "c1",
      "mother": "c2",
      "affected": true,
      "proband": true
    },
    {
      "id": "d3",
      "sex": "male",
      "father": "c1",
      "mother": "c2"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "the disease",
  "generations": 4,
  "individuals": [
    {
      "id": "g1",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "g2",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "s1",
      "number": "II-1",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "w1",
      "number": "II-2",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "s2",
      "number": "II-3",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "h2",
      "number": "II-4",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "c0",
      "number": "III-1",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c1",
      "number": "III-2",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c2",
      "number": "III-3",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    },
    {
      "id": "c3",
      "number": "III-4",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    },
    {
      "id": "d1",
      "number": "IV-1",
      "generation": "IV",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "III-2",
      "mother": "III-3",
      "name": null
    },
    {
      "id": "d2",
      "number": "IV-2",
      "generation": "IV",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "III-2",
      "mother": "III-3",
      "name": null
    },
    {
      "id": "d3",
      "number": "IV-3",
      "generation": "IV",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "III-2",
      "mother": "III-3",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-1",
      "II-2"
    ],
    [
      "II-4",
      "II-3"
    ],
    [
      "III-2",
      "III-3"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": false,
      "reason": "IV-2 is affected but neither parent is"
    },
    "X-linked recessive": {
      "possible": false,
      "reason": "IV-2 is an affected daughter of an unaffected father"
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "IV-2 is affected but neither parent is"
    },
    "Y-linked": {
      "possible": false,
      "reason": "IV-2 is an affected female"
    },
    "mitochondrial": {
      "possible": false,
      "reason": "IV-2 and the mother III-3 differ, but a child gets the mother's mitochondria"
    }
  },
  "possible_modes": [
    "autosomal recessive"
  ],
  "inheritance": "autosomal recessive",
  "inheritance_possible": true,
  "genotypes": {
    "I-1": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "I-2": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-1": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-2": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-3": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "II-4": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-1": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-2": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "III-3": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "III-4": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "IV-1": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "IV-2": {
      "possible": [
        "aa"
      ],
      "label": "aa"
    },
    "IV-3": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    }
  }
}
```

</details>

<a id="pedigree-haemophilia-x-linked"></a>
### Haemophilia x linked

![pedigree / haemophilia_x_linked](pedigree/haemophilia_x_linked.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Haemophilia A: an X-linked recessive disease",
  "trait": "haemophilia",
  "symbol": "H",
  "inheritance": "x_linked_recessive",
  "color": "red",
  "individuals": [
    {
      "id": "f1",
      "sex": "male",
      "deceased": true
    },
    {
      "id": "m1",
      "sex": "female",
      "carrier": true,
      "deceased": true
    },
    {
      "id": "s1",
      "sex": "male",
      "father": "f1",
      "mother": "m1",
      "affected": true
    },
    {
      "id": "d1",
      "sex": "female",
      "father": "f1",
      "mother": "m1"
    },
    {
      "id": "h1",
      "sex": "male"
    },
    {
      "id": "d2",
      "sex": "female",
      "father": "f1",
      "mother": "m1"
    },
    {
      "id": "h2",
      "sex": "male"
    },
    {
      "id": "s2",
      "sex": "male",
      "father": "f1",
      "mother": "m1"
    },
    {
      "id": "k1",
      "sex": "male",
      "father": "h1",
      "mother": "d1",
      "affected": true,
      "proband": true
    },
    {
      "id": "k2",
      "sex": "female",
      "father": "h1",
      "mother": "d1"
    },
    {
      "id": "k3",
      "sex": "male",
      "father": "h1",
      "mother": "d1"
    },
    {
      "id": "k4",
      "sex": "female",
      "father": "h2",
      "mother": "d2"
    },
    {
      "id": "k5",
      "sex": "male",
      "father": "h2",
      "mother": "d2"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "haemophilia",
  "generations": 3,
  "individuals": [
    {
      "id": "f1",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": true,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "m1",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": false,
      "carrier": true,
      "deceased": true,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "s1",
      "number": "II-1",
      "generation": "II",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "d1",
      "number": "II-2",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "h1",
      "number": "II-3",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "d2",
      "number": "II-4",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "h2",
      "number": "II-5",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "s2",
      "number": "II-6",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "k1",
      "number": "III-1",
      "generation": "III",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-3",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "k2",
      "number": "III-2",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-3",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "k3",
      "number": "III-3",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-3",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "k4",
      "number": "III-4",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-5",
      "mother": "II-4",
      "name": null
    },
    {
      "id": "k5",
      "number": "III-5",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-5",
      "mother": "II-4",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-3",
      "II-2"
    ],
    [
      "II-5",
      "II-4"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": false,
      "reason": "I-2 is a healthy carrier, which this mode does not allow"
    },
    "X-linked recessive": {
      "possible": true,
      "reason": null
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "I-2 is a healthy carrier, which this mode does not allow"
    },
    "Y-linked": {
      "possible": false,
      "reason": "I-2 is a healthy carrier, which this mode does not allow"
    },
    "mitochondrial": {
      "possible": false,
      "reason": "I-2 is a healthy carrier, which this mode does not allow"
    }
  },
  "possible_modes": [
    "autosomal recessive",
    "X-linked recessive"
  ],
  "inheritance": "X-linked recessive",
  "inheritance_possible": true,
  "genotypes": {
    "I-1": {
      "possible": [
        "XHY"
      ],
      "label": "XHY"
    },
    "I-2": {
      "possible": [
        "XHXh"
      ],
      "label": "XHXh"
    },
    "II-1": {
      "possible": [
        "XhY"
      ],
      "label": "XhY"
    },
    "II-2": {
      "possible": [
        "XHXh"
      ],
      "label": "XHXh"
    },
    "II-3": {
      "possible": [
        "XHY"
      ],
      "label": "XHY"
    },
    "II-4": {
      "possible": [
        "XHXH",
        "XHXh"
      ],
      "label": "XHX_"
    },
    "II-5": {
      "possible": [
        "XHY"
      ],
      "label": "XHY"
    },
    "II-6": {
      "possible": [
        "XHY"
      ],
      "label": "XHY"
    },
    "III-1": {
      "possible": [
        "XhY"
      ],
      "label": "XhY"
    },
    "III-2": {
      "possible": [
        "XHXH",
        "XHXh"
      ],
      "label": "XHX_"
    },
    "III-3": {
      "possible": [
        "XHY"
      ],
      "label": "XHY"
    },
    "III-4": {
      "possible": [
        "XHXH",
        "XHXh"
      ],
      "label": "XHX_"
    },
    "III-5": {
      "possible": [
        "XHY"
      ],
      "label": "XHY"
    }
  }
}
```

</details>

<a id="pedigree-huntington-dominant"></a>
### Huntington dominant

![pedigree / huntington_dominant](pedigree/huntington_dominant.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Huntington's disease: an autosomal dominant disease",
  "trait": "Huntington's disease",
  "symbol": "H",
  "inheritance": "autosomal_dominant",
  "individuals": [
    {
      "id": "p1",
      "sex": "male",
      "affected": true,
      "deceased": true
    },
    {
      "id": "p2",
      "sex": "female",
      "deceased": true
    },
    {
      "id": "a1",
      "sex": "female",
      "father": "p1",
      "mother": "p2",
      "affected": true
    },
    {
      "id": "a1h",
      "sex": "male"
    },
    {
      "id": "a2",
      "sex": "male",
      "father": "p1",
      "mother": "p2"
    },
    {
      "id": "a2w",
      "sex": "female"
    },
    {
      "id": "a3",
      "sex": "male",
      "father": "p1",
      "mother": "p2",
      "affected": true
    },
    {
      "id": "a3w",
      "sex": "female"
    },
    {
      "id": "b1",
      "sex": "male",
      "father": "a1h",
      "mother": "a1",
      "affected": true
    },
    {
      "id": "b2",
      "sex": "female",
      "father": "a1h",
      "mother": "a1"
    },
    {
      "id": "b3",
      "sex": "female",
      "father": "a2",
      "mother": "a2w"
    },
    {
      "id": "b4",
      "sex": "male",
      "father": "a3",
      "mother": "a3w"
    },
    {
      "id": "b5",
      "sex": "female",
      "father": "a3",
      "mother": "a3w",
      "affected": true,
      "proband": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "Huntington's disease",
  "generations": 3,
  "individuals": [
    {
      "id": "p1",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": true,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "p2",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": true,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a1",
      "number": "II-1",
      "generation": "II",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "a1h",
      "number": "II-2",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a2",
      "number": "II-3",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "a2w",
      "number": "II-4",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a3",
      "number": "II-5",
      "generation": "II",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "a3w",
      "number": "II-6",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "b1",
      "number": "III-1",
      "generation": "III",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-2",
      "mother": "II-1",
      "name": null
    },
    {
      "id": "b2",
      "number": "III-2",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-2",
      "mother": "II-1",
      "name": null
    },
    {
      "id": "b3",
      "number": "III-3",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-3",
      "mother": "II-4",
      "name": null
    },
    {
      "id": "b4",
      "number": "III-4",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-5",
      "mother": "II-6",
      "name": null
    },
    {
      "id": "b5",
      "number": "III-5",
      "generation": "III",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-5",
      "mother": "II-6",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-2",
      "II-1"
    ],
    [
      "II-3",
      "II-4"
    ],
    [
      "II-5",
      "II-6"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": true,
      "reason": null
    },
    "X-linked recessive": {
      "possible": true,
      "reason": null
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "II-5 is an affected son of an unaffected mother"
    },
    "Y-linked": {
      "possible": false,
      "reason": "II-1 is an affected female"
    },
    "mitochondrial": {
      "possible": false,
      "reason": "II-1 and the mother I-2 differ, but a child gets the mother's mitochondria"
    }
  },
  "possible_modes": [
    "autosomal recessive",
    "autosomal dominant",
    "X-linked recessive"
  ],
  "inheritance": "autosomal dominant",
  "inheritance_possible": true,
  "genotypes": {
    "I-1": {
      "possible": [
        "Hh"
      ],
      "label": "Hh"
    },
    "I-2": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "II-1": {
      "possible": [
        "Hh"
      ],
      "label": "Hh"
    },
    "II-2": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "II-3": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "II-4": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "II-5": {
      "possible": [
        "Hh"
      ],
      "label": "Hh"
    },
    "II-6": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "III-1": {
      "possible": [
        "Hh"
      ],
      "label": "Hh"
    },
    "III-2": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "III-3": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "III-4": {
      "possible": [
        "hh"
      ],
      "label": "hh"
    },
    "III-5": {
      "possible": [
        "Hh"
      ],
      "label": "Hh"
    }
  }
}
```

</details>

<a id="pedigree-mitochondrial-leber"></a>
### Mitochondrial leber

![pedigree / mitochondrial_leber](pedigree/mitochondrial_leber.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Leber's optic neuropathy: transmitted by the mother only",
  "trait": "the neuropathy",
  "inheritance": "mitochondrial",
  "color": "purple",
  "individuals": [
    {
      "id": "f",
      "sex": "male"
    },
    {
      "id": "m",
      "sex": "female",
      "affected": true
    },
    {
      "id": "a",
      "sex": "female",
      "father": "f",
      "mother": "m",
      "affected": true
    },
    {
      "id": "ah",
      "sex": "male"
    },
    {
      "id": "b",
      "sex": "male",
      "father": "f",
      "mother": "m",
      "affected": true
    },
    {
      "id": "bw",
      "sex": "female"
    },
    {
      "id": "a1",
      "sex": "male",
      "father": "ah",
      "mother": "a",
      "affected": true
    },
    {
      "id": "a2",
      "sex": "female",
      "father": "ah",
      "mother": "a",
      "affected": true
    },
    {
      "id": "b1",
      "sex": "female",
      "father": "b",
      "mother": "bw"
    },
    {
      "id": "b2",
      "sex": "male",
      "father": "b",
      "mother": "bw"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "the neuropathy",
  "generations": 3,
  "individuals": [
    {
      "id": "f",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "m",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a",
      "number": "II-1",
      "generation": "II",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "ah",
      "number": "II-2",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "b",
      "number": "II-3",
      "generation": "II",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "bw",
      "number": "II-4",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a1",
      "number": "III-1",
      "generation": "III",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-2",
      "mother": "II-1",
      "name": null
    },
    {
      "id": "a2",
      "number": "III-2",
      "generation": "III",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-2",
      "mother": "II-1",
      "name": null
    },
    {
      "id": "b1",
      "number": "III-3",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-3",
      "mother": "II-4",
      "name": null
    },
    {
      "id": "b2",
      "number": "III-4",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-3",
      "mother": "II-4",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-2",
      "II-1"
    ],
    [
      "II-3",
      "II-4"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": true,
      "reason": null
    },
    "X-linked recessive": {
      "possible": false,
      "reason": "II-1 is an affected daughter of an unaffected father"
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "III-3 is an unaffected daughter of an affected father"
    },
    "Y-linked": {
      "possible": false,
      "reason": "I-2 is an affected female"
    },
    "mitochondrial": {
      "possible": true,
      "reason": null
    }
  },
  "possible_modes": [
    "autosomal recessive",
    "autosomal dominant",
    "mitochondrial"
  ],
  "inheritance": "mitochondrial",
  "inheritance_possible": true,
  "genotypes": {
    "I-1": {
      "possible": [
        "M-"
      ],
      "label": ""
    },
    "I-2": {
      "possible": [
        "M+"
      ],
      "label": ""
    },
    "II-1": {
      "possible": [
        "M+"
      ],
      "label": ""
    },
    "II-2": {
      "possible": [
        "M-"
      ],
      "label": ""
    },
    "II-3": {
      "possible": [
        "M+"
      ],
      "label": ""
    },
    "II-4": {
      "possible": [
        "M-"
      ],
      "label": ""
    },
    "III-1": {
      "possible": [
        "M+"
      ],
      "label": ""
    },
    "III-2": {
      "possible": [
        "M+"
      ],
      "label": ""
    },
    "III-3": {
      "possible": [
        "M-"
      ],
      "label": ""
    },
    "III-4": {
      "possible": [
        "M-"
      ],
      "label": ""
    }
  }
}
```

</details>

<a id="pedigree-pedigree-statement"></a>
### Pedigree statement

![pedigree / pedigree_statement](pedigree/pedigree_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: find the mode of inheritance and the genotypes",
  "trait": "the disease",
  "statement": true,
  "inheritance": "autosomal_recessive",
  "individuals": [
    {
      "id": "g1",
      "sex": "male"
    },
    {
      "id": "g2",
      "sex": "female"
    },
    {
      "id": "a",
      "sex": "male",
      "father": "g1",
      "mother": "g2"
    },
    {
      "id": "w",
      "sex": "female"
    },
    {
      "id": "b",
      "sex": "female",
      "father": "g1",
      "mother": "g2",
      "affected": true
    },
    {
      "id": "h",
      "sex": "male"
    },
    {
      "id": "c1",
      "sex": "female",
      "father": "a",
      "mother": "w"
    },
    {
      "id": "c2",
      "sex": "male",
      "father": "a",
      "mother": "w",
      "affected": true
    },
    {
      "id": "c3",
      "sex": "male",
      "father": "h",
      "mother": "b"
    },
    {
      "id": "c4",
      "sex": "female",
      "father": "h",
      "mother": "b"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "trait": "the disease",
  "generations": 3,
  "individuals": [
    {
      "id": "g1",
      "number": "I-1",
      "generation": "I",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "g2",
      "number": "I-2",
      "generation": "I",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "a",
      "number": "II-1",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "w",
      "number": "II-2",
      "generation": "II",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "b",
      "number": "II-3",
      "generation": "II",
      "sex": "female",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "I-1",
      "mother": "I-2",
      "name": null
    },
    {
      "id": "h",
      "number": "II-4",
      "generation": "II",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": null,
      "mother": null,
      "name": null
    },
    {
      "id": "c1",
      "number": "III-1",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c2",
      "number": "III-2",
      "generation": "III",
      "sex": "male",
      "affected": true,
      "carrier": false,
      "deceased": false,
      "father": "II-1",
      "mother": "II-2",
      "name": null
    },
    {
      "id": "c3",
      "number": "III-3",
      "generation": "III",
      "sex": "male",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    },
    {
      "id": "c4",
      "number": "III-4",
      "generation": "III",
      "sex": "female",
      "affected": false,
      "carrier": false,
      "deceased": false,
      "father": "II-4",
      "mother": "II-3",
      "name": null
    }
  ],
  "couples": [
    [
      "I-1",
      "I-2"
    ],
    [
      "II-1",
      "II-2"
    ],
    [
      "II-4",
      "II-3"
    ]
  ],
  "modes": {
    "autosomal recessive": {
      "possible": true,
      "reason": null
    },
    "autosomal dominant": {
      "possible": false,
      "reason": "II-3 is affected but neither parent is"
    },
    "X-linked recessive": {
      "possible": false,
      "reason": "II-3 is an affected daughter of an unaffected father"
    },
    "X-linked dominant": {
      "possible": false,
      "reason": "II-3 is affected but neither parent is"
    },
    "Y-linked": {
      "possible": false,
      "reason": "II-3 is an affected female"
    },
    "mitochondrial": {
      "possible": false,
      "reason": "II-3 and the mother I-2 differ, but a child gets the mother's mitochondria"
    }
  },
  "possible_modes": [
    "autosomal recessive"
  ],
  "inheritance": "autosomal recessive",
  "inheritance_possible": true,
  "genotypes": {
    "I-1": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "I-2": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "II-1": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "II-2": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "II-3": {
      "possible": [
        "aa"
      ],
      "label": "aa"
    },
    "II-4": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-1": {
      "possible": [
        "AA",
        "Aa"
      ],
      "label": "A_"
    },
    "III-2": {
      "possible": [
        "aa"
      ],
      "label": "aa"
    },
    "III-3": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    },
    "III-4": {
      "possible": [
        "Aa"
      ],
      "label": "Aa"
    }
  }
}
```

</details>

## plot

Graphs of functions: curves, asymptotes, tangents, areas, points, with PGFPlots.

<a id="plot-area-between-curves"></a>
### Area between curves

![plot / area_between_curves](plot/area_between_curves.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "x_range": [
      -0.2,
      1.4
    ],
    "y_range": [
      -0.2,
      1.4
    ],
    "x_step": 0.5,
    "y_step": 0.5,
    "equal_axes": true,
    "width": 8
  },
  "elements": [
    {
      "type": "area",
      "expression": "sqrt(x)",
      "lower_expression": "x^2",
      "domain": [
        0,
        1
      ],
      "label": "\\mathcal{A}",
      "style": {
        "color": "teal",
        "fill": "teal",
        "opacity": 0.2,
        "thickness": "thin"
      }
    },
    {
      "type": "function",
      "expression": "sqrt(x)",
      "domain": [
        0,
        1.4
      ],
      "label": {
        "text": "y = \\sqrt{x}",
        "pos": 0.55,
        "anchor": "above left"
      }
    },
    {
      "type": "function",
      "expression": "x^2",
      "domain": [
        -0.2,
        1.18
      ],
      "label": {
        "text": "y = x^2",
        "pos": 0.97,
        "anchor": "right"
      },
      "style": {
        "color": "red"
      }
    },
    {
      "type": "points",
      "coordinates": [
        [
          0,
          0
        ],
        [
          1,
          1
        ]
      ],
      "labels": [
        "O",
        "A(1, 1)"
      ],
      "label_anchor": "below right"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "x_range": [
    -0.2,
    1.4
  ],
  "y_range": [
    -0.2,
    1.4
  ],
  "functions": [
    {
      "expression": "\\sqrt{x}",
      "domain": [
        0.0,
        1.4
      ],
      "derivative": "\\frac{1}{2 \\sqrt{x}}",
      "zeros": [
        {
          "x": 0.0,
          "exact": "0"
        }
      ],
      "local_minima": [],
      "local_maxima": [],
      "singularities": [],
      "y_intercept": 0.0
    },
    {
      "expression": "x^{2}",
      "domain": [
        -0.2,
        1.18
      ],
      "derivative": "2 x",
      "zeros": [
        {
          "x": 0.0,
          "exact": "0"
        }
      ],
      "local_minima": [
        {
          "x": 0.0,
          "y": 0.0,
          "x_exact": "0"
        }
      ],
      "local_maxima": [],
      "singularities": [],
      "y_intercept": 0.0
    }
  ],
  "areas": [
    {
      "between": [
        "\\sqrt{x}",
        "x^{2}"
      ],
      "interval": [
        0.0,
        1.0
      ],
      "integral": 0.3333,
      "area": 0.3333
    }
  ]
}
```

</details>

<a id="plot-exponential-logarithm"></a>
### Exponential logarithm

![plot / exponential_logarithm](plot/exponential_logarithm.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "x_range": [
      -3,
      5
    ],
    "y_range": [
      -3,
      5
    ],
    "x_step": 1,
    "y_step": 1,
    "equal_axes": true,
    "width": 9
  },
  "elements": [
    {
      "type": "function",
      "expression": "e^x",
      "domain": [
        -3,
        1.6
      ],
      "label": {
        "text": "y = e^x",
        "pos": 0.85,
        "anchor": "left"
      },
      "style": {
        "color": "blue"
      }
    },
    {
      "type": "function",
      "expression": "ln(x)",
      "domain": [
        0.04,
        5
      ],
      "label": {
        "text": "y = \\ln x",
        "pos": 0.85,
        "anchor": "below"
      },
      "style": {
        "color": "red"
      }
    },
    {
      "type": "function",
      "expression": "x",
      "label": {
        "text": "y = x",
        "pos": 0.95,
        "anchor": "above left"
      },
      "style": {
        "color": "gray",
        "line": "dotted",
        "thickness": "semithick"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "x_range": [
    -3.0,
    5.0
  ],
  "y_range": [
    -3.0,
    5.0
  ],
  "functions": [
    {
      "expression": "e^{x}",
      "domain": [
        -3.0,
        1.6
      ],
      "derivative": "e^{x}",
      "zeros": [],
      "local_minima": [],
      "local_maxima": [],
      "singularities": [],
      "y_intercept": 1.0
    },
    {
      "expression": "\\ln{\\left(x \\right)}",
      "domain": [
        0.04,
        5.0
      ],
      "derivative": "\\frac{1}{x}",
      "zeros": [
        {
          "x": 1.0,
          "exact": "1"
        }
      ],
      "local_minima": [],
      "local_maxima": [],
      "singularities": []
    },
    {
      "expression": "x",
      "domain": [
        -3.0,
        5.0
      ],
      "derivative": "1",
      "zeros": [
        {
          "x": 0.0,
          "exact": "0"
        }
      ],
      "local_minima": [],
      "local_maxima": [],
      "singularities": [],
      "y_intercept": 0.0
    }
  ]
}
```

</details>

<a id="plot-polynomial-study"></a>
### Polynomial study

![plot / polynomial_study](plot/polynomial_study.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "title": "$f(x) = x^3 - 3x + 1$",
    "x_range": [
      -2.5,
      2.5
    ],
    "y_range": [
      -3,
      5
    ],
    "x_step": 1,
    "y_step": 1
  },
  "elements": [
    {
      "type": "function",
      "expression": "x^3 - 3x + 1",
      "label": {
        "text": "\\mathcal{C}_f",
        "pos": 0.92,
        "anchor": "right"
      }
    },
    {
      "type": "points",
      "coordinates": [
        [
          -1,
          3
        ]
      ],
      "labels": [
        "M(-1, 3)"
      ],
      "label_anchor": "above",
      "projections": true,
      "style": {
        "color": "red"
      }
    },
    {
      "type": "points",
      "coordinates": [
        [
          1,
          -1
        ]
      ],
      "labels": [
        "m(1, -1)"
      ],
      "label_anchor": "below right",
      "projections": true,
      "style": {
        "color": "red"
      }
    },
    {
      "type": "tangent",
      "expression": "x^3 - 3x + 1",
      "at_x": 0,
      "domain": [
        -1.2,
        1.4
      ],
      "style": {
        "color": "teal",
        "line": "dashed"
      },
      "label": {
        "text": "T_0",
        "pos": 1.0,
        "anchor": "right"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "x_range": [
    -2.5,
    2.5
  ],
  "y_range": [
    -3.0,
    5.0
  ],
  "functions": [
    {
      "expression": "x^{3} - 3 x + 1",
      "domain": [
        -2.5,
        2.5
      ],
      "derivative": "3 x^{2} - 3",
      "zeros": [
        {
          "x": -1.8794
        },
        {
          "x": 0.3473
        },
        {
          "x": 1.5321
        }
      ],
      "local_minima": [
        {
          "x": 1.0,
          "y": -1.0,
          "x_exact": "1"
        }
      ],
      "local_maxima": [
        {
          "x": -1.0,
          "y": 3.0,
          "x_exact": "-1"
        }
      ],
      "singularities": [],
      "y_intercept": 1.0
    }
  ],
  "tangents": [
    {
      "function": "x^{3} - 3 x + 1",
      "at_x": 0.0,
      "point": [
        0.0,
        1.0
      ],
      "slope": -3.0,
      "equation": "y = - 3 x + 1"
    }
  ]
}
```

</details>

<a id="plot-rational-asymptotes"></a>
### Rational asymptotes

![plot / rational_asymptotes](plot/rational_asymptotes.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "x_range": [
      -4,
      6
    ],
    "y_range": [
      -8,
      12
    ],
    "x_step": 1,
    "y_step": 2
  },
  "elements": [
    {
      "type": "function",
      "expression": "(x^2 + 1)/(x - 1)",
      "label": {
        "text": "\\mathcal{C}_f",
        "pos": 0.9,
        "anchor": "above left"
      }
    },
    {
      "type": "asymptote",
      "orientation": "vertical",
      "position": 1,
      "label": {
        "text": "x = 1",
        "pos": 0.97,
        "anchor": "right"
      }
    },
    {
      "type": "asymptote",
      "orientation": "oblique",
      "expression": "x + 1",
      "label": {
        "text": "y = x + 1",
        "pos": 0.97,
        "anchor": "below right"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "x_range": [
    -4.0,
    6.0
  ],
  "y_range": [
    -8.0,
    12.0
  ],
  "functions": [
    {
      "expression": "\\frac{x^{2} + 1}{x - 1}",
      "domain": [
        -4.0,
        6.0
      ],
      "derivative": "\\frac{- x^{2} + 2 x \\left(x - 1\\right) - 1}{\\left(x - 1\\right)^{2}}",
      "zeros": [],
      "local_minima": [
        {
          "x": 2.4142,
          "y": 4.8284,
          "x_exact": "1 + \\sqrt{2}"
        }
      ],
      "local_maxima": [
        {
          "x": -0.4142,
          "y": -0.8284,
          "x_exact": "1 - \\sqrt{2}"
        }
      ],
      "singularities": [
        1.0
      ],
      "y_intercept": -1.0
    }
  ],
  "asymptotes": [
    "x = 1",
    "y = x + 1"
  ]
}
```

</details>

<a id="plot-tangent-and-area"></a>
### Tangent and area

![plot / tangent_and_area](plot/tangent_and_area.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "x_range": [
      -1,
      4
    ],
    "y_range": [
      -1,
      7
    ],
    "x_step": 1,
    "y_step": 1
  },
  "elements": [
    {
      "type": "area",
      "expression": "x^2 - 2x + 3",
      "domain": [
        0,
        2
      ],
      "label": "\\mathcal{A}",
      "style": {
        "color": "blue",
        "fill": "blue",
        "opacity": 0.15,
        "hatch": "north east lines",
        "thickness": "thin"
      }
    },
    {
      "type": "function",
      "expression": "x^2 - 2x + 3",
      "label": {
        "text": "\\mathcal{C}_f",
        "pos": 0.95,
        "anchor": "left"
      }
    },
    {
      "type": "tangent",
      "expression": "x^2 - 2x + 3",
      "at_x": 2.5,
      "domain": [
        1.2,
        3.6
      ],
      "label": {
        "text": "T",
        "pos": 0.95,
        "anchor": "right"
      }
    },
    {
      "type": "points",
      "coordinates": [
        [
          1,
          2
        ]
      ],
      "labels": [
        "S(1, 2)"
      ],
      "label_anchor": "below",
      "projections": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "x_range": [
    -1.0,
    4.0
  ],
  "y_range": [
    -1.0,
    7.0
  ],
  "functions": [
    {
      "expression": "x^{2} - 2 x + 3",
      "domain": [
        -1.0,
        4.0
      ],
      "derivative": "2 x - 2",
      "zeros": [],
      "local_minima": [
        {
          "x": 1.0,
          "y": 2.0,
          "x_exact": "1"
        }
      ],
      "local_maxima": [],
      "singularities": [],
      "y_intercept": 3.0
    }
  ],
  "tangents": [
    {
      "function": "x^{2} - 2 x + 3",
      "at_x": 2.5,
      "point": [
        2.5,
        4.25
      ],
      "slope": 3.0,
      "equation": "y = 3 x - \\frac{13}{4}"
    }
  ],
  "areas": [
    {
      "between": [
        "x^{2} - 2 x + 3",
        "0"
      ],
      "interval": [
        0.0,
        2.0
      ],
      "integral": 4.6667,
      "area": 4.6667,
      "integral_exact": "\\frac{14}{3}"
    }
  ]
}
```

</details>

<a id="plot-trigonometric"></a>
### Trigonometric

![plot / trigonometric](plot/trigonometric.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "config": {
    "x_range": [
      -6.8,
      6.8
    ],
    "y_range": [
      -1.6,
      1.6
    ],
    "y_step": 0.5,
    "x_ticks": [
      [
        -6.28319,
        "-2\\pi"
      ],
      [
        -4.71239,
        "-\\frac{3\\pi}{2}"
      ],
      [
        -3.14159,
        "-\\pi"
      ],
      [
        -1.5708,
        "-\\frac{\\pi}{2}"
      ],
      [
        1.5708,
        "\\frac{\\pi}{2}"
      ],
      [
        3.14159,
        "\\pi"
      ],
      [
        4.71239,
        "\\frac{3\\pi}{2}"
      ],
      [
        6.28319,
        "2\\pi"
      ]
    ],
    "legend": true,
    "legend_position": "outer north east",
    "width": 12,
    "height": 5
  },
  "elements": [
    {
      "type": "function",
      "expression": "sin(x)",
      "legend": "$\\sin x$",
      "style": {
        "color": "blue"
      }
    },
    {
      "type": "function",
      "expression": "cos(x)",
      "legend": "$\\cos x$",
      "style": {
        "color": "red",
        "line": "dashed"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "x_range": [
    -6.8,
    6.8
  ],
  "y_range": [
    -1.6,
    1.6
  ],
  "functions": [
    {
      "expression": "\\sin{\\left(x \\right)}",
      "domain": [
        -6.8,
        6.8
      ],
      "derivative": "\\cos{\\left(x \\right)}",
      "zeros": [
        {
          "x": -6.2832,
          "exact": "- 2 \\pi"
        },
        {
          "x": -3.1416,
          "exact": "- \\pi"
        },
        {
          "x": 0.0,
          "exact": "0"
        },
        {
          "x": 3.1416,
          "exact": "\\pi"
        },
        {
          "x": 6.2832,
          "exact": "2 \\pi"
        }
      ],
      "local_minima": [
        {
          "x": -1.5708,
          "y": -1.0,
          "x_exact": "- \\frac{\\pi}{2}"
        },
        {
          "x": 4.7124,
          "y": -1.0,
          "x_exact": "\\frac{3 \\pi}{2}"
        }
      ],
      "local_maxima": [
        {
          "x": -4.7124,
          "y": 1.0,
          "x_exact": "- \\frac{3 \\pi}{2}"
        },
        {
          "x": 1.5708,
          "y": 1.0,
          "x_exact": "\\frac{\\pi}{2}"
        }
      ],
      "singularities": [],
      "y_intercept": 0.0
    },
    {
      "expression": "\\cos{\\left(x \\right)}",
      "domain": [
        -6.8,
        6.8
      ],
      "derivative": "- \\sin{\\left(x \\right)}",
      "zeros": [
        {
          "x": -4.7124,
          "exact": "- \\frac{3 \\pi}{2}"
        },
        {
          "x": -1.5708,
          "exact": "- \\frac{\\pi}{2}"
        },
        {
          "x": 1.5708,
          "exact": "\\frac{\\pi}{2}"
        },
        {
          "x": 4.7124,
          "exact": "\\frac{3 \\pi}{2}"
        }
      ],
      "local_minima": [
        {
          "x": -3.1416,
          "y": -1.0,
          "x_exact": "- \\pi"
        },
        {
          "x": 3.1416,
          "y": -1.0,
          "x_exact": "\\pi"
        }
      ],
      "local_maxima": [
        {
          "x": -6.2832,
          "y": 1.0,
          "x_exact": "- 2 \\pi"
        },
        {
          "x": 0.0,
          "y": 1.0,
          "x_exact": "0"
        },
        {
          "x": 6.2832,
          "y": 1.0,
          "x_exact": "2 \\pi"
        }
      ],
      "singularities": [],
      "y_intercept": 1.0
    }
  ]
}
```

</details>

## project_schedule

Project planning: precedence and ranks tables, PERT and MPM networks, Gantt charts and workload histograms, with dates, floats and the critical path computed.

<a id="project_schedule-house-mpm-weeks-comma"></a>
### House mpm weeks comma

![project_schedule / house_mpm_weeks_comma](project_schedule/house_mpm_weeks_comma.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "T1",
      "label": "Foundations",
      "duration": 2
    },
    {
      "id": "T2",
      "label": "Walls",
      "duration": 3.5,
      "predecessors": "T1"
    },
    {
      "id": "T3",
      "label": "Networks in the slab",
      "duration": 1,
      "predecessors": "T1"
    },
    {
      "id": "T4",
      "label": "Roof",
      "duration": 2,
      "predecessors": "T2"
    },
    {
      "id": "T5",
      "label": "Plumbing",
      "duration": 1.5,
      "predecessors": [
        "T2",
        "T3"
      ]
    },
    {
      "id": "T6",
      "label": "Electricity",
      "duration": 1.5,
      "predecessors": "T2"
    },
    {
      "id": "T7",
      "label": "Plastering",
      "duration": 2,
      "predecessors": [
        "T4",
        "T5",
        "T6"
      ]
    },
    {
      "id": "T8",
      "label": "Painting",
      "duration": 1.5,
      "predecessors": "T7"
    }
  ],
  "figure": "mpm",
  "duration_unit": "weeks",
  "solution": true,
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "T1"
    ],
    "2": [
      "T2",
      "T3"
    ],
    "3": [
      "T4",
      "T5",
      "T6"
    ],
    "4": [
      "T7"
    ],
    "5": [
      "T8"
    ]
  },
  "total_duration": 11,
  "critical_tasks": [
    "T1",
    "T2",
    "T4",
    "T7",
    "T8"
  ],
  "critical_paths": [
    [
      "T1",
      "T2",
      "T4",
      "T7",
      "T8"
    ]
  ],
  "dates": {
    "T1": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "T2": {
      "earliest_start": 2,
      "earliest_finish": 5.5,
      "latest_start": 2,
      "latest_finish": 5.5,
      "total_float": 0,
      "free_float": 0
    },
    "T3": {
      "earliest_start": 2,
      "earliest_finish": 3,
      "latest_start": 5,
      "latest_finish": 6,
      "total_float": 3,
      "free_float": 2.5
    },
    "T4": {
      "earliest_start": 5.5,
      "earliest_finish": 7.5,
      "latest_start": 5.5,
      "latest_finish": 7.5,
      "total_float": 0,
      "free_float": 0
    },
    "T5": {
      "earliest_start": 5.5,
      "earliest_finish": 7,
      "latest_start": 6,
      "latest_finish": 7.5,
      "total_float": 0.5,
      "free_float": 0.5
    },
    "T6": {
      "earliest_start": 5.5,
      "earliest_finish": 7,
      "latest_start": 6,
      "latest_finish": 7.5,
      "total_float": 0.5,
      "free_float": 0.5
    },
    "T7": {
      "earliest_start": 7.5,
      "earliest_finish": 9.5,
      "latest_start": 7.5,
      "latest_finish": 9.5,
      "total_float": 0,
      "free_float": 0
    },
    "T8": {
      "earliest_start": 9.5,
      "earliest_finish": 11,
      "latest_start": 9.5,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "weeks"
}
```

</details>

<a id="project_schedule-site-gantt-blank-calendar"></a>
### Site gantt blank calendar

![project_schedule / site_gantt_blank_calendar](project_schedule/site_gantt_blank_calendar.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "label": "Site setup",
      "duration": 2,
      "workers": 3
    },
    {
      "id": "B",
      "label": "Earthworks",
      "duration": 4,
      "predecessors": "A",
      "workers": 5
    },
    {
      "id": "C",
      "label": "Order of steel",
      "duration": 6,
      "predecessors": "A",
      "workers": 1
    },
    {
      "id": "D",
      "label": "Foundations",
      "duration": 5,
      "predecessors": "B",
      "workers": 6
    },
    {
      "id": "E",
      "label": "Drainage",
      "duration": 3,
      "predecessors": "B",
      "workers": 4
    },
    {
      "id": "F",
      "label": "Steel frame",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5
    },
    {
      "id": "G",
      "label": "Ground slab",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4
    },
    {
      "id": "H",
      "label": "Roofing",
      "duration": 3,
      "predecessors": "F",
      "workers": 3
    },
    {
      "id": "I",
      "label": "Finishes",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2
    }
  ],
  "figure": "gantt",
  "calendar": {
    "start": "2027-01-25"
  },
  "show": {
    "bars": false,
    "labels": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "workload": [
    3,
    3,
    6,
    6,
    6,
    6,
    11,
    11,
    10,
    6,
    6,
    9,
    9,
    9,
    5,
    3,
    3,
    3,
    2,
    2
  ],
  "peak_workers": 11,
  "start_date": "2027-01-25",
  "end_date": "2027-02-19"
}
```

</details>

<a id="project_schedule-site-gantt-solution"></a>
### Site gantt solution

![project_schedule / site_gantt_solution](project_schedule/site_gantt_solution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "label": "Site setup",
      "duration": 2,
      "workers": 3
    },
    {
      "id": "B",
      "label": "Earthworks",
      "duration": 4,
      "predecessors": "A",
      "workers": 5
    },
    {
      "id": "C",
      "label": "Order of steel",
      "duration": 6,
      "predecessors": "A",
      "workers": 1
    },
    {
      "id": "D",
      "label": "Foundations",
      "duration": 5,
      "predecessors": "B",
      "workers": 6
    },
    {
      "id": "E",
      "label": "Drainage",
      "duration": 3,
      "predecessors": "B",
      "workers": 4
    },
    {
      "id": "F",
      "label": "Steel frame",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5
    },
    {
      "id": "G",
      "label": "Ground slab",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4
    },
    {
      "id": "H",
      "label": "Roofing",
      "duration": 3,
      "predecessors": "F",
      "workers": 3
    },
    {
      "id": "I",
      "label": "Finishes",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2
    }
  ],
  "figure": "gantt",
  "calendar": {
    "start": "2027-01-25"
  },
  "solution": true,
  "show": {
    "labels": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "workload": [
    3,
    3,
    6,
    6,
    6,
    6,
    11,
    11,
    10,
    6,
    6,
    9,
    9,
    9,
    5,
    3,
    3,
    3,
    2,
    2
  ],
  "peak_workers": 11,
  "start_date": "2027-01-25",
  "end_date": "2027-02-19"
}
```

</details>

<a id="project_schedule-site-pert-solution"></a>
### Site pert solution

![project_schedule / site_pert_solution](project_schedule/site_pert_solution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "label": "Site setup",
      "duration": 2,
      "workers": 3
    },
    {
      "id": "B",
      "label": "Earthworks",
      "duration": 4,
      "predecessors": "A",
      "workers": 5
    },
    {
      "id": "C",
      "label": "Order of steel",
      "duration": 6,
      "predecessors": "A",
      "workers": 1
    },
    {
      "id": "D",
      "label": "Foundations",
      "duration": 5,
      "predecessors": "B",
      "workers": 6
    },
    {
      "id": "E",
      "label": "Drainage",
      "duration": 3,
      "predecessors": "B",
      "workers": 4
    },
    {
      "id": "F",
      "label": "Steel frame",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5
    },
    {
      "id": "G",
      "label": "Ground slab",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4
    },
    {
      "id": "H",
      "label": "Roofing",
      "duration": 3,
      "predecessors": "F",
      "workers": 3
    },
    {
      "id": "I",
      "label": "Finishes",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2
    }
  ],
  "figure": "pert",
  "solution": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "events": 9,
  "dummy_tasks": 2,
  "workload": [
    3,
    3,
    6,
    6,
    6,
    6,
    11,
    11,
    10,
    6,
    6,
    9,
    9,
    9,
    5,
    3,
    3,
    3,
    2,
    2
  ],
  "peak_workers": 11
}
```

</details>

<a id="project_schedule-site-pert-statement"></a>
### Site pert statement

![project_schedule / site_pert_statement](project_schedule/site_pert_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "label": "Site setup",
      "duration": 2,
      "workers": 3
    },
    {
      "id": "B",
      "label": "Earthworks",
      "duration": 4,
      "predecessors": "A",
      "workers": 5
    },
    {
      "id": "C",
      "label": "Order of steel",
      "duration": 6,
      "predecessors": "A",
      "workers": 1
    },
    {
      "id": "D",
      "label": "Foundations",
      "duration": 5,
      "predecessors": "B",
      "workers": 6
    },
    {
      "id": "E",
      "label": "Drainage",
      "duration": 3,
      "predecessors": "B",
      "workers": 4
    },
    {
      "id": "F",
      "label": "Steel frame",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5
    },
    {
      "id": "G",
      "label": "Ground slab",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4
    },
    {
      "id": "H",
      "label": "Roofing",
      "duration": 3,
      "predecessors": "F",
      "workers": 3
    },
    {
      "id": "I",
      "label": "Finishes",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2
    }
  ],
  "figure": "pert"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "events": 9,
  "dummy_tasks": 2,
  "workload": [
    3,
    3,
    6,
    6,
    6,
    6,
    11,
    11,
    10,
    6,
    6,
    9,
    9,
    9,
    5,
    3,
    3,
    3,
    2,
    2
  ],
  "peak_workers": 11
}
```

</details>

<a id="project_schedule-site-precedence-table"></a>
### Site precedence table

![project_schedule / site_precedence_table](project_schedule/site_precedence_table.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "label": "Site setup",
      "duration": 2,
      "workers": 3
    },
    {
      "id": "B",
      "label": "Earthworks",
      "duration": 4,
      "predecessors": "A",
      "workers": 5
    },
    {
      "id": "C",
      "label": "Order of steel",
      "duration": 6,
      "predecessors": "A",
      "workers": 1
    },
    {
      "id": "D",
      "label": "Foundations",
      "duration": 5,
      "predecessors": "B",
      "workers": 6
    },
    {
      "id": "E",
      "label": "Drainage",
      "duration": 3,
      "predecessors": "B",
      "workers": 4
    },
    {
      "id": "F",
      "label": "Steel frame",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5
    },
    {
      "id": "G",
      "label": "Ground slab",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4
    },
    {
      "id": "H",
      "label": "Roofing",
      "duration": 3,
      "predecessors": "F",
      "workers": 3
    },
    {
      "id": "I",
      "label": "Finishes",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2
    }
  ],
  "figure": "precedence_table",
  "show": {
    "labels": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "workload": [
    3,
    3,
    6,
    6,
    6,
    6,
    11,
    11,
    10,
    6,
    6,
    9,
    9,
    9,
    5,
    3,
    3,
    3,
    2,
    2
  ],
  "peak_workers": 11
}
```

</details>

<a id="project_schedule-site-ranks-solution"></a>
### Site ranks solution

![project_schedule / site_ranks_solution](project_schedule/site_ranks_solution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "label": "Site setup",
      "duration": 2,
      "workers": 3
    },
    {
      "id": "B",
      "label": "Earthworks",
      "duration": 4,
      "predecessors": "A",
      "workers": 5
    },
    {
      "id": "C",
      "label": "Order of steel",
      "duration": 6,
      "predecessors": "A",
      "workers": 1
    },
    {
      "id": "D",
      "label": "Foundations",
      "duration": 5,
      "predecessors": "B",
      "workers": 6
    },
    {
      "id": "E",
      "label": "Drainage",
      "duration": 3,
      "predecessors": "B",
      "workers": 4
    },
    {
      "id": "F",
      "label": "Steel frame",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5
    },
    {
      "id": "G",
      "label": "Ground slab",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4
    },
    {
      "id": "H",
      "label": "Roofing",
      "duration": 3,
      "predecessors": "F",
      "workers": 3
    },
    {
      "id": "I",
      "label": "Finishes",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2
    }
  ],
  "figure": "ranks_table",
  "solution": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "workload": [
    3,
    3,
    6,
    6,
    6,
    6,
    11,
    11,
    10,
    6,
    6,
    9,
    9,
    9,
    5,
    3,
    3,
    3,
    2,
    2
  ],
  "peak_workers": 11
}
```

</details>

<a id="project_schedule-site-workload-latest"></a>
### Site workload latest

![project_schedule / site_workload_latest](project_schedule/site_workload_latest.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "tasks": [
    {
      "id": "A",
      "label": "Site setup",
      "duration": 2,
      "workers": 3
    },
    {
      "id": "B",
      "label": "Earthworks",
      "duration": 4,
      "predecessors": "A",
      "workers": 5
    },
    {
      "id": "C",
      "label": "Order of steel",
      "duration": 6,
      "predecessors": "A",
      "workers": 1
    },
    {
      "id": "D",
      "label": "Foundations",
      "duration": 5,
      "predecessors": "B",
      "workers": 6
    },
    {
      "id": "E",
      "label": "Drainage",
      "duration": 3,
      "predecessors": "B",
      "workers": 4
    },
    {
      "id": "F",
      "label": "Steel frame",
      "duration": 4,
      "predecessors": [
        "C",
        "D"
      ],
      "workers": 5
    },
    {
      "id": "G",
      "label": "Ground slab",
      "duration": 3,
      "predecessors": [
        "D",
        "E"
      ],
      "workers": 4
    },
    {
      "id": "H",
      "label": "Roofing",
      "duration": 3,
      "predecessors": "F",
      "workers": 3
    },
    {
      "id": "I",
      "label": "Finishes",
      "duration": 2,
      "predecessors": [
        "G",
        "H"
      ],
      "workers": 2
    }
  ],
  "figure": "workload",
  "gantt_schedule": "latest",
  "solution": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "ranks": {
    "1": [
      "A"
    ],
    "2": [
      "B",
      "C"
    ],
    "3": [
      "D",
      "E"
    ],
    "4": [
      "F",
      "G"
    ],
    "5": [
      "H"
    ],
    "6": [
      "I"
    ]
  },
  "total_duration": 20,
  "critical_tasks": [
    "A",
    "B",
    "D",
    "F",
    "H",
    "I"
  ],
  "critical_paths": [
    [
      "A",
      "B",
      "D",
      "F",
      "H",
      "I"
    ]
  ],
  "dates": {
    "A": {
      "earliest_start": 0,
      "earliest_finish": 2,
      "latest_start": 0,
      "latest_finish": 2,
      "total_float": 0,
      "free_float": 0
    },
    "B": {
      "earliest_start": 2,
      "earliest_finish": 6,
      "latest_start": 2,
      "latest_finish": 6,
      "total_float": 0,
      "free_float": 0
    },
    "C": {
      "earliest_start": 2,
      "earliest_finish": 8,
      "latest_start": 5,
      "latest_finish": 11,
      "total_float": 3,
      "free_float": 3
    },
    "D": {
      "earliest_start": 6,
      "earliest_finish": 11,
      "latest_start": 6,
      "latest_finish": 11,
      "total_float": 0,
      "free_float": 0
    },
    "E": {
      "earliest_start": 6,
      "earliest_finish": 9,
      "latest_start": 12,
      "latest_finish": 15,
      "total_float": 6,
      "free_float": 2
    },
    "F": {
      "earliest_start": 11,
      "earliest_finish": 15,
      "latest_start": 11,
      "latest_finish": 15,
      "total_float": 0,
      "free_float": 0
    },
    "G": {
      "earliest_start": 11,
      "earliest_finish": 14,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 4,
      "free_float": 4
    },
    "H": {
      "earliest_start": 15,
      "earliest_finish": 18,
      "latest_start": 15,
      "latest_finish": 18,
      "total_float": 0,
      "free_float": 0
    },
    "I": {
      "earliest_start": 18,
      "earliest_finish": 20,
      "latest_start": 18,
      "latest_finish": 20,
      "total_float": 0,
      "free_float": 0
    }
  },
  "unit": "days",
  "workload": [
    3,
    3,
    5,
    5,
    5,
    6,
    7,
    7,
    7,
    7,
    7,
    5,
    9,
    9,
    9,
    7,
    7,
    7,
    2,
    2
  ],
  "peak_workers": 9
}
```

</details>

## punnett_square

Punnett squares of genetic crosses: gametes, offspring, genotypic and phenotypic ratios, with dominance, incomplete dominance, codominance, multiple alleles and X-linked genes

<a id="punnett_square-abo-blood-groups"></a>
### Abo blood groups

![punnett_square / abo_blood_groups](punnett_square/abo_blood_groups.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "ABO blood groups: multiple alleles and codominance",
  "parents": [
    [
      [
        "IA",
        "i"
      ]
    ],
    [
      [
        "IB",
        "i"
      ]
    ]
  ],
  "parent_labels": [
    "Mother",
    "Father"
  ],
  "genes": [
    {
      "symbol": "I",
      "name": "blood group",
      "alleles": [
        "IA",
        "IB",
        "i"
      ],
      "codominant": [
        [
          "IA",
          "IB"
        ]
      ],
      "phenotypes": {
        "IA": "A",
        "IB": "B",
        "i": "O"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Mother",
      "genotype": "IAi",
      "sex": null,
      "phenotype": "A"
    },
    {
      "label": "Father",
      "genotype": "IBi",
      "sex": null,
      "phenotype": "B"
    }
  ],
  "genes": [
    {
      "key": "I",
      "x_linked": false,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "IA",
        "frequency": "1/2"
      },
      {
        "gamete": "i",
        "frequency": "1/2"
      }
    ],
    [
      {
        "gamete": "IB",
        "frequency": "1/2"
      },
      {
        "gamete": "i",
        "frequency": "1/2"
      }
    ]
  ],
  "square_size": [
    2,
    2
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "IAIB",
      "phenotype": "AB",
      "probability": "1/4"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "IAi",
      "phenotype": "A",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "IBi",
      "phenotype": "B",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "ii",
      "phenotype": "O",
      "probability": "1/4"
    }
  ],
  "genotypes": [
    {
      "genotype": "IAIB",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "IAi",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "IBi",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "ii",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "AB",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "A",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "B",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "O",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:1:1:1",
  "phenotypic_ratio": "1:1:1:1"
}
```

</details>

<a id="punnett_square-dihybrid-peas"></a>
### Dihybrid peas

![punnett_square / dihybrid_peas](punnett_square/dihybrid_peas.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Dihybrid cross of peas (Mendel)",
  "parents": [
    "RrYy",
    "RrYy"
  ],
  "genes": [
    {
      "symbol": "R",
      "name": "seed shape",
      "dominant": "round",
      "recessive": "wrinkled"
    },
    {
      "symbol": "Y",
      "name": "seed colour",
      "dominant": "yellow",
      "recessive": "green"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Parent 1",
      "genotype": "RrYy",
      "sex": null,
      "phenotype": "round, yellow"
    },
    {
      "label": "Parent 2",
      "genotype": "RrYy",
      "sex": null,
      "phenotype": "round, yellow"
    }
  ],
  "genes": [
    {
      "key": "R",
      "x_linked": false,
      "mode": "complete"
    },
    {
      "key": "Y",
      "x_linked": false,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "RY",
        "frequency": "1/4"
      },
      {
        "gamete": "Ry",
        "frequency": "1/4"
      },
      {
        "gamete": "rY",
        "frequency": "1/4"
      },
      {
        "gamete": "ry",
        "frequency": "1/4"
      }
    ],
    [
      {
        "gamete": "RY",
        "frequency": "1/4"
      },
      {
        "gamete": "Ry",
        "frequency": "1/4"
      },
      {
        "gamete": "rY",
        "frequency": "1/4"
      },
      {
        "gamete": "ry",
        "frequency": "1/4"
      }
    ]
  ],
  "square_size": [
    4,
    4
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "RRYY",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "RRYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 1,
      "col": 3,
      "genotype": "RrYY",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 1,
      "col": 4,
      "genotype": "RrYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "RRYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "RRyy",
      "phenotype": "round, green",
      "probability": "1/16"
    },
    {
      "row": 2,
      "col": 3,
      "genotype": "RrYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 2,
      "col": 4,
      "genotype": "Rryy",
      "phenotype": "round, green",
      "probability": "1/16"
    },
    {
      "row": 3,
      "col": 1,
      "genotype": "RrYY",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 3,
      "col": 2,
      "genotype": "RrYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 3,
      "col": 3,
      "genotype": "rrYY",
      "phenotype": "wrinkled, yellow",
      "probability": "1/16"
    },
    {
      "row": 3,
      "col": 4,
      "genotype": "rrYy",
      "phenotype": "wrinkled, yellow",
      "probability": "1/16"
    },
    {
      "row": 4,
      "col": 1,
      "genotype": "RrYy",
      "phenotype": "round, yellow",
      "probability": "1/16"
    },
    {
      "row": 4,
      "col": 2,
      "genotype": "Rryy",
      "phenotype": "round, green",
      "probability": "1/16"
    },
    {
      "row": 4,
      "col": 3,
      "genotype": "rrYy",
      "phenotype": "wrinkled, yellow",
      "probability": "1/16"
    },
    {
      "row": 4,
      "col": 4,
      "genotype": "rryy",
      "phenotype": "wrinkled, green",
      "probability": "1/16"
    }
  ],
  "genotypes": [
    {
      "genotype": "RRYY",
      "probability": "1/16",
      "ratio": 1
    },
    {
      "genotype": "RRYy",
      "probability": "1/8",
      "ratio": 2
    },
    {
      "genotype": "RRyy",
      "probability": "1/16",
      "ratio": 1
    },
    {
      "genotype": "RrYY",
      "probability": "1/8",
      "ratio": 2
    },
    {
      "genotype": "RrYy",
      "probability": "1/4",
      "ratio": 4
    },
    {
      "genotype": "Rryy",
      "probability": "1/8",
      "ratio": 2
    },
    {
      "genotype": "rrYY",
      "probability": "1/16",
      "ratio": 1
    },
    {
      "genotype": "rrYy",
      "probability": "1/8",
      "ratio": 2
    },
    {
      "genotype": "rryy",
      "probability": "1/16",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "round, yellow",
      "probability": "9/16",
      "ratio": 9
    },
    {
      "phenotype": "round, green",
      "probability": "3/16",
      "ratio": 3
    },
    {
      "phenotype": "wrinkled, yellow",
      "probability": "3/16",
      "ratio": 3
    },
    {
      "phenotype": "wrinkled, green",
      "probability": "1/16",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:2:1:2:4:2:1:2:1",
  "phenotypic_ratio": "9:3:3:1"
}
```

</details>

<a id="punnett_square-dihybrid-statement"></a>
### Dihybrid statement

![punnett_square / dihybrid_statement](punnett_square/dihybrid_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: complete the square and give the ratios",
  "parents": [
    "AaBb",
    "Aabb"
  ],
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Parent 1",
      "genotype": "AaBb",
      "sex": null,
      "phenotype": "[A B]"
    },
    {
      "label": "Parent 2",
      "genotype": "Aabb",
      "sex": null,
      "phenotype": "[A b]"
    }
  ],
  "genes": [
    {
      "key": "A",
      "x_linked": false,
      "mode": "complete"
    },
    {
      "key": "B",
      "x_linked": false,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "AB",
        "frequency": "1/4"
      },
      {
        "gamete": "Ab",
        "frequency": "1/4"
      },
      {
        "gamete": "aB",
        "frequency": "1/4"
      },
      {
        "gamete": "ab",
        "frequency": "1/4"
      }
    ],
    [
      {
        "gamete": "Ab",
        "frequency": "1/2"
      },
      {
        "gamete": "ab",
        "frequency": "1/2"
      }
    ]
  ],
  "square_size": [
    4,
    2
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "AABb",
      "phenotype": "[A B]",
      "probability": "1/8"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "AaBb",
      "phenotype": "[A B]",
      "probability": "1/8"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "AAbb",
      "phenotype": "[A b]",
      "probability": "1/8"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "Aabb",
      "phenotype": "[A b]",
      "probability": "1/8"
    },
    {
      "row": 3,
      "col": 1,
      "genotype": "AaBb",
      "phenotype": "[A B]",
      "probability": "1/8"
    },
    {
      "row": 3,
      "col": 2,
      "genotype": "aaBb",
      "phenotype": "[a B]",
      "probability": "1/8"
    },
    {
      "row": 4,
      "col": 1,
      "genotype": "Aabb",
      "phenotype": "[A b]",
      "probability": "1/8"
    },
    {
      "row": 4,
      "col": 2,
      "genotype": "aabb",
      "phenotype": "[a b]",
      "probability": "1/8"
    }
  ],
  "genotypes": [
    {
      "genotype": "AABb",
      "probability": "1/8",
      "ratio": 1
    },
    {
      "genotype": "AAbb",
      "probability": "1/8",
      "ratio": 1
    },
    {
      "genotype": "AaBb",
      "probability": "1/4",
      "ratio": 2
    },
    {
      "genotype": "Aabb",
      "probability": "1/4",
      "ratio": 2
    },
    {
      "genotype": "aaBb",
      "probability": "1/8",
      "ratio": 1
    },
    {
      "genotype": "aabb",
      "probability": "1/8",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "[A B]",
      "probability": "3/8",
      "ratio": 3
    },
    {
      "phenotype": "[A b]",
      "probability": "3/8",
      "ratio": 3
    },
    {
      "phenotype": "[a B]",
      "probability": "1/8",
      "ratio": 1
    },
    {
      "phenotype": "[a b]",
      "probability": "1/8",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:1:2:2:1:1",
  "phenotypic_ratio": "3:3:1:1"
}
```

</details>

<a id="punnett_square-drosophila-eye-colour"></a>
### Drosophila eye colour

![punnett_square / drosophila_eye_colour](punnett_square/drosophila_eye_colour.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "X-linked eye colour in Drosophila",
  "parents": [
    "XRXr",
    "XrY"
  ],
  "genes": [
    {
      "symbol": "X",
      "name": "eye colour",
      "dominant": "red eyes",
      "recessive": "white eyes"
    }
  ],
  "show": {
    "probabilities": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Mother",
      "genotype": "XRXr",
      "sex": "female",
      "phenotype": "female red eyes"
    },
    {
      "label": "Father",
      "genotype": "XrY",
      "sex": "male",
      "phenotype": "male white eyes"
    }
  ],
  "genes": [
    {
      "key": "X",
      "x_linked": true,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "XR",
        "frequency": "1/2"
      },
      {
        "gamete": "Xr",
        "frequency": "1/2"
      }
    ],
    [
      {
        "gamete": "Xr",
        "frequency": "1/2"
      },
      {
        "gamete": "Y",
        "frequency": "1/2"
      }
    ]
  ],
  "square_size": [
    2,
    2
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "XRXr",
      "phenotype": "female red eyes",
      "probability": "1/4"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "XRY",
      "phenotype": "male red eyes",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "XrXr",
      "phenotype": "female white eyes",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "XrY",
      "phenotype": "male white eyes",
      "probability": "1/4"
    }
  ],
  "genotypes": [
    {
      "genotype": "XRXr",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "XRY",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "XrXr",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "XrY",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "female red eyes",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "male red eyes",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "female white eyes",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "male white eyes",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:1:1:1",
  "phenotypic_ratio": "1:1:1:1"
}
```

</details>

<a id="punnett_square-haemophilia-carrier"></a>
### Haemophilia carrier

![punnett_square / haemophilia_carrier](punnett_square/haemophilia_carrier.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Haemophilia: carrier mother and healthy father",
  "parents": [
    "XHXh",
    "XHY"
  ],
  "genes": [
    {
      "symbol": "X",
      "name": "blood clotting",
      "dominant": "healthy",
      "recessive": "haemophilia"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Mother",
      "genotype": "XHXh",
      "sex": "female",
      "phenotype": "female healthy"
    },
    {
      "label": "Father",
      "genotype": "XHY",
      "sex": "male",
      "phenotype": "male healthy"
    }
  ],
  "genes": [
    {
      "key": "X",
      "x_linked": true,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "XH",
        "frequency": "1/2"
      },
      {
        "gamete": "Xh",
        "frequency": "1/2"
      }
    ],
    [
      {
        "gamete": "XH",
        "frequency": "1/2"
      },
      {
        "gamete": "Y",
        "frequency": "1/2"
      }
    ]
  ],
  "square_size": [
    2,
    2
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "XHXH",
      "phenotype": "female healthy",
      "probability": "1/4"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "XHY",
      "phenotype": "male healthy",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "XHXh",
      "phenotype": "female healthy",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "XhY",
      "phenotype": "male haemophilia",
      "probability": "1/4"
    }
  ],
  "genotypes": [
    {
      "genotype": "XHXH",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "XHXh",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "XHY",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "XhY",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "female healthy",
      "probability": "1/2",
      "ratio": 2
    },
    {
      "phenotype": "male healthy",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "male haemophilia",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:1:1:1",
  "phenotypic_ratio": "2:1:1"
}
```

</details>

<a id="punnett_square-monohybrid-cross"></a>
### Monohybrid cross

![punnett_square / monohybrid_cross](punnett_square/monohybrid_cross.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Monohybrid cross: two heterozygous pea plants",
  "parents": "Pp x Pp",
  "genes": [
    {
      "symbol": "P",
      "name": "flower colour",
      "dominant": "purple",
      "recessive": "white"
    }
  ],
  "show": {
    "probabilities": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Parent 1",
      "genotype": "Pp",
      "sex": null,
      "phenotype": "purple"
    },
    {
      "label": "Parent 2",
      "genotype": "Pp",
      "sex": null,
      "phenotype": "purple"
    }
  ],
  "genes": [
    {
      "key": "P",
      "x_linked": false,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "P",
        "frequency": "1/2"
      },
      {
        "gamete": "p",
        "frequency": "1/2"
      }
    ],
    [
      {
        "gamete": "P",
        "frequency": "1/2"
      },
      {
        "gamete": "p",
        "frequency": "1/2"
      }
    ]
  ],
  "square_size": [
    2,
    2
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "PP",
      "phenotype": "purple",
      "probability": "1/4"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "Pp",
      "phenotype": "purple",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "Pp",
      "phenotype": "purple",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "pp",
      "phenotype": "white",
      "probability": "1/4"
    }
  ],
  "genotypes": [
    {
      "genotype": "PP",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "Pp",
      "probability": "1/2",
      "ratio": 2
    },
    {
      "genotype": "pp",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "purple",
      "probability": "3/4",
      "ratio": 3
    },
    {
      "phenotype": "white",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:2:1",
  "phenotypic_ratio": "3:1"
}
```

</details>

<a id="punnett_square-snapdragon-incomplete-dominance"></a>
### Snapdragon incomplete dominance

![punnett_square / snapdragon_incomplete_dominance](punnett_square/snapdragon_incomplete_dominance.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Incomplete dominance: snapdragon flower colour",
  "parents": "Rr x Rr",
  "genes": [
    {
      "symbol": "R",
      "name": "flower colour",
      "mode": "incomplete",
      "dominant": "red",
      "intermediate": "pink",
      "recessive": "white"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Parent 1",
      "genotype": "Rr",
      "sex": null,
      "phenotype": "pink"
    },
    {
      "label": "Parent 2",
      "genotype": "Rr",
      "sex": null,
      "phenotype": "pink"
    }
  ],
  "genes": [
    {
      "key": "R",
      "x_linked": false,
      "mode": "incomplete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "R",
        "frequency": "1/2"
      },
      {
        "gamete": "r",
        "frequency": "1/2"
      }
    ],
    [
      {
        "gamete": "R",
        "frequency": "1/2"
      },
      {
        "gamete": "r",
        "frequency": "1/2"
      }
    ]
  ],
  "square_size": [
    2,
    2
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "RR",
      "phenotype": "red",
      "probability": "1/4"
    },
    {
      "row": 1,
      "col": 2,
      "genotype": "Rr",
      "phenotype": "pink",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "Rr",
      "phenotype": "pink",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 2,
      "genotype": "rr",
      "phenotype": "white",
      "probability": "1/4"
    }
  ],
  "genotypes": [
    {
      "genotype": "RR",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "Rr",
      "probability": "1/2",
      "ratio": 2
    },
    {
      "genotype": "rr",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "pink",
      "probability": "1/2",
      "ratio": 2
    },
    {
      "phenotype": "red",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "white",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:2:1",
  "phenotypic_ratio": "2:1:1"
}
```

</details>

<a id="punnett_square-testcross"></a>
### Testcross

![punnett_square / testcross](punnett_square/testcross.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Testcross of a double heterozygote",
  "parents": [
    "RrYy",
    "rryy"
  ],
  "parent_labels": [
    "Tested plant",
    "Tester"
  ],
  "genes": [
    {
      "symbol": "R",
      "dominant": "round",
      "recessive": "wrinkled"
    },
    {
      "symbol": "Y",
      "dominant": "yellow",
      "recessive": "green"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "parents": [
    {
      "label": "Tested plant",
      "genotype": "RrYy",
      "sex": null,
      "phenotype": "round, yellow"
    },
    {
      "label": "Tester",
      "genotype": "rryy",
      "sex": null,
      "phenotype": "wrinkled, green"
    }
  ],
  "genes": [
    {
      "key": "R",
      "x_linked": false,
      "mode": "complete"
    },
    {
      "key": "Y",
      "x_linked": false,
      "mode": "complete"
    }
  ],
  "gametes": [
    [
      {
        "gamete": "RY",
        "frequency": "1/4"
      },
      {
        "gamete": "Ry",
        "frequency": "1/4"
      },
      {
        "gamete": "rY",
        "frequency": "1/4"
      },
      {
        "gamete": "ry",
        "frequency": "1/4"
      }
    ],
    [
      {
        "gamete": "ry",
        "frequency": "1"
      }
    ]
  ],
  "square_size": [
    4,
    1
  ],
  "cells": [
    {
      "row": 1,
      "col": 1,
      "genotype": "RrYy",
      "phenotype": "round, yellow",
      "probability": "1/4"
    },
    {
      "row": 2,
      "col": 1,
      "genotype": "Rryy",
      "phenotype": "round, green",
      "probability": "1/4"
    },
    {
      "row": 3,
      "col": 1,
      "genotype": "rrYy",
      "phenotype": "wrinkled, yellow",
      "probability": "1/4"
    },
    {
      "row": 4,
      "col": 1,
      "genotype": "rryy",
      "phenotype": "wrinkled, green",
      "probability": "1/4"
    }
  ],
  "genotypes": [
    {
      "genotype": "RrYy",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "Rryy",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "rrYy",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "genotype": "rryy",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "phenotypes": [
    {
      "phenotype": "round, yellow",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "round, green",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "wrinkled, yellow",
      "probability": "1/4",
      "ratio": 1
    },
    {
      "phenotype": "wrinkled, green",
      "probability": "1/4",
      "ratio": 1
    }
  ],
  "genotypic_ratio": "1:1:1:1",
  "phenotypic_ratio": "1:1:1:1"
}
```

</details>

## reinforced_concrete

Reinforcement drawings of beams, columns and pad footings, with bars placed and checked.

<a id="reinforced_concrete-beam-section-elevation"></a>
### Beam section elevation

![reinforced_concrete / beam_section_elevation](reinforced_concrete/beam_section_elevation.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "element": "beam",
  "view": "section_and_elevation",
  "width": 20,
  "height": 40,
  "length": 400,
  "bottom": [
    {
      "count": 3,
      "diameter": 14
    }
  ],
  "top": {
    "count": 2,
    "diameter": 10
  },
  "stirrups": {
    "diameter": 6,
    "first": 7,
    "spacings": [
      {
        "count": 3,
        "spacing": 12
      },
      {
        "spacing": 20
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "beam",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 3.0,
  "bottom_bars": [
    {
      "layer": 1,
      "bars": "3 Ø14",
      "area_cm2": 4.62
    }
  ],
  "As_bottom_cm2": 4.62,
  "top_bars": {
    "bars": "2 Ø10",
    "area_cm2": 1.57
  },
  "effective_depth_d_cm": 35.7,
  "steel_ratio_As_over_bd_percent": 0.65,
  "clear_spacing_cm": {
    "layer 1": 4.3,
    "top": 10.8
  },
  "stirrups": "Ø6",
  "clear_span_cm": 400.0,
  "number_of_stirrups": 22
}
```

</details>

<a id="reinforced_concrete-beam-two-layers-ha"></a>
### Beam two layers ha

![reinforced_concrete / beam_two_layers_ha](reinforced_concrete/beam_two_layers_ha.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Beam 30 x 60, solution",
  "element": "beam",
  "view": "section_and_elevation",
  "width": 30,
  "height": 60,
  "length": 500,
  "support_width": 30,
  "bottom": [
    {
      "count": 4,
      "diameter": 20
    },
    {
      "count": 2,
      "diameter": 16
    }
  ],
  "top": {
    "count": 2,
    "diameter": 12
  },
  "stirrups": {
    "diameter": 8,
    "first": 5,
    "spacings": [
      {
        "count": 5,
        "spacing": 10
      },
      {
        "count": 4,
        "spacing": 15
      },
      {
        "spacing": 25
      }
    ]
  },
  "show": {
    "steel_area": true
  },
  "bar_notation": "HA",
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "beam",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 3.0,
  "bottom_bars": [
    {
      "layer": 1,
      "bars": "4 HA 20",
      "area_cm2": 12.57
    },
    {
      "layer": 2,
      "bars": "2 HA 16",
      "area_cm2": 4.02
    }
  ],
  "As_bottom_cm2": 16.59,
  "top_bars": {
    "bars": "2 HA 12",
    "area_cm2": 2.26
  },
  "effective_depth_d_cm": 54.28,
  "steel_ratio_As_over_bd_percent": 1.02,
  "clear_spacing_cm": {
    "layer 1": 4.8,
    "layer 2": 19.2,
    "top": 20.0
  },
  "stirrups": "HA 8",
  "clear_span_cm": 500.0,
  "number_of_stirrups": 30
}
```

</details>

<a id="reinforced_concrete-circular-column"></a>
### Circular column

![reinforced_concrete / circular_column](reinforced_concrete/circular_column.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "element": "column",
  "view": "section",
  "width": 40,
  "height": 40,
  "circular": true,
  "longitudinal": {
    "count": 8,
    "diameter": 16
  },
  "stirrups": {
    "diameter": 8
  },
  "show": {
    "steel_area": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "column",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 3.0,
  "longitudinal_bars": {
    "bars": "8 Ø16",
    "area_cm2": 16.08
  },
  "concrete_area_cm2": 1256.64,
  "steel_ratio_percent": 1.28,
  "clear_spacing_cm": {
    "between bars": 10.2
  },
  "ties": "Ø8"
}
```

</details>

<a id="reinforced_concrete-column-eight-bars-uk"></a>
### Column eight bars uk

![reinforced_concrete / column_eight_bars_uk](reinforced_concrete/column_eight_bars_uk.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "element": "column",
  "view": "section_and_elevation",
  "width": 30,
  "height": 40,
  "length": 280,
  "longitudinal": {
    "count": 8,
    "diameter": 16
  },
  "stirrups": {
    "diameter": 8,
    "first": 5,
    "spacings": [
      {
        "count": 4,
        "spacing": 10
      },
      {
        "spacing": 20
      }
    ]
  },
  "bar_notation": "H"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "column",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 3.0,
  "longitudinal_bars": {
    "bars": "8H16",
    "area_cm2": 16.08
  },
  "concrete_area_cm2": 1200.0,
  "steel_ratio_percent": 1.34,
  "clear_spacing_cm": {
    "between bars": 8.8
  },
  "ties": "H8",
  "number_of_ties": 16
}
```

</details>

<a id="reinforced_concrete-column-section-elevation"></a>
### Column section elevation

![reinforced_concrete / column_section_elevation](reinforced_concrete/column_section_elevation.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "element": "column",
  "view": "section_and_elevation",
  "width": 25,
  "height": 25,
  "length": 300,
  "longitudinal": {
    "count": 4,
    "diameter": 12
  },
  "stirrups": {
    "diameter": 6,
    "spacings": [
      {
        "spacing": 15
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "column",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 3.0,
  "longitudinal_bars": {
    "bars": "4 Ø12",
    "area_cm2": 4.52
  },
  "concrete_area_cm2": 625.0,
  "steel_ratio_percent": 0.72,
  "clear_spacing_cm": {
    "between bars": 15.4
  },
  "ties": "Ø6",
  "number_of_ties": 20
}
```

</details>

<a id="reinforced_concrete-footing-plan-statement"></a>
### Footing plan statement

![reinforced_concrete / footing_plan_statement](reinforced_concrete/footing_plan_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Pad footing under a 30 x 30 column",
  "element": "footing",
  "view": "plan",
  "length": 160,
  "width": 140,
  "height": 35,
  "column_width": 30,
  "column_depth": 30,
  "mesh_a": {
    "diameter": 14,
    "spacing": 15
  },
  "mesh_b": {
    "diameter": 12,
    "spacing": 15
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "footing",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 5.0,
  "bars_parallel_to_A": {
    "bars": "10 Ø14",
    "count": 10,
    "area_cm2": 15.39,
    "spacing_cm": 14.29
  },
  "bars_parallel_to_B": {
    "bars": "11 Ø12",
    "count": 11,
    "area_cm2": 12.44,
    "spacing_cm": 14.88
  },
  "dimensions_cm": {
    "A": 160.0,
    "B": 140.0,
    "thickness": 35.0,
    "column": [
      30.0,
      30.0
    ]
  }
}
```

</details>

<a id="reinforced_concrete-footing-section-plan"></a>
### Footing section plan

![reinforced_concrete / footing_section_plan](reinforced_concrete/footing_section_plan.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "element": "footing",
  "view": "section_and_plan",
  "length": 120,
  "width": 100,
  "height": 30,
  "column_width": 25,
  "column_depth": 25,
  "mesh_a": {
    "diameter": 12,
    "spacing": 15
  },
  "mesh_b": {
    "count": 8,
    "diameter": 12
  },
  "starters": {
    "count": 4,
    "diameter": 12
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "element": "footing",
  "units": "cm (bar diameters in mm)",
  "cover_cm": 5.0,
  "bars_parallel_to_A": {
    "bars": "7 Ø12",
    "count": 7,
    "area_cm2": 7.92,
    "spacing_cm": 14.8
  },
  "bars_parallel_to_B": {
    "bars": "8 Ø12",
    "count": 8,
    "area_cm2": 9.05,
    "spacing_cm": 15.54
  },
  "dimensions_cm": {
    "A": 120.0,
    "B": 100.0,
    "thickness": 30.0,
    "column": [
      25.0,
      25.0
    ]
  },
  "starter_bars": "4 Ø12"
}
```

</details>

## rose_diagram

Rose diagrams of fractures, lineations or currents: counts and percentages per class, modal class, mean direction and resultant, linear or equal-area petals.

<a id="rose_diagram-palaeocurrents"></a>
### Palaeocurrents

![rose_diagram / palaeocurrents](rose_diagram/palaeocurrents.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Palaeocurrents from cross-bedding",
  "label": "Current directions",
  "values": [
    252,
    281,
    227,
    275,
    244,
    243,
    297,
    254,
    249,
    268,
    278,
    249,
    265,
    226,
    241,
    239,
    217,
    212,
    209,
    244,
    246,
    242,
    252,
    217,
    248,
    256,
    269,
    229,
    240,
    200,
    237,
    195,
    215,
    278,
    195,
    270,
    258,
    242,
    261,
    263,
    276,
    244,
    235,
    235,
    225,
    249,
    230,
    277
  ],
  "axial": false,
  "bin_width": 30,
  "unit": "count",
  "scale": "area",
  "color": "orange",
  "show": {
    "values": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "n": 48,
  "axial": false,
  "bin_width": 30,
  "classes": [
    {
      "from": 0,
      "to": 30,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 30,
      "to": 60,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 60,
      "to": 90,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 90,
      "to": 120,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 120,
      "to": 150,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 150,
      "to": 180,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 180,
      "to": 210,
      "count": 4.0,
      "percent": 8.33
    },
    {
      "from": 210,
      "to": 240,
      "count": 13.0,
      "percent": 27.08
    },
    {
      "from": 240,
      "to": 270,
      "count": 23.0,
      "percent": 47.92
    },
    {
      "from": 270,
      "to": 300,
      "count": 8.0,
      "percent": 16.67
    },
    {
      "from": 300,
      "to": 330,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 330,
      "to": 360,
      "count": 0.0,
      "percent": 0.0
    }
  ],
  "modal_class": [
    "240-270"
  ],
  "mean_direction": 245.0,
  "mean_resultant_length": 0.92,
  "circular_variance": 0.08
}
```

</details>

<a id="rose_diagram-quarry-joints"></a>
### Quarry joints

![rose_diagram / quarry_joints](rose_diagram/quarry_joints.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Joints of the Mbalmayo quarry",
  "label": "Joint strikes",
  "values": [
    33,
    39,
    33,
    32,
    28,
    33,
    44,
    38,
    43,
    37,
    38,
    36,
    22,
    42,
    39,
    39,
    21,
    21,
    28,
    31,
    37,
    35,
    39,
    30,
    37,
    38,
    30,
    49,
    39,
    45,
    30,
    29,
    32,
    34,
    40,
    37,
    31,
    27,
    31,
    45,
    112,
    122,
    124,
    105,
    120,
    133,
    100,
    117,
    119,
    112,
    125,
    119,
    105,
    128,
    127,
    129,
    134,
    124,
    121,
    107,
    126,
    114,
    115,
    107,
    110,
    151,
    170,
    85,
    120,
    11,
    126,
    116,
    179,
    148,
    51
  ],
  "show": {
    "values": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "n": 75,
  "axial": true,
  "bin_width": 10,
  "classes": [
    {
      "from": 0,
      "to": 10,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 10,
      "to": 20,
      "count": 1.0,
      "percent": 1.33
    },
    {
      "from": 20,
      "to": 30,
      "count": 7.0,
      "percent": 9.33
    },
    {
      "from": 30,
      "to": 40,
      "count": 26.0,
      "percent": 34.67
    },
    {
      "from": 40,
      "to": 50,
      "count": 7.0,
      "percent": 9.33
    },
    {
      "from": 50,
      "to": 60,
      "count": 1.0,
      "percent": 1.33
    },
    {
      "from": 60,
      "to": 70,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 70,
      "to": 80,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 80,
      "to": 90,
      "count": 1.0,
      "percent": 1.33
    },
    {
      "from": 90,
      "to": 100,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 100,
      "to": 110,
      "count": 5.0,
      "percent": 6.67
    },
    {
      "from": 110,
      "to": 120,
      "count": 9.0,
      "percent": 12.0
    },
    {
      "from": 120,
      "to": 130,
      "count": 12.0,
      "percent": 16.0
    },
    {
      "from": 130,
      "to": 140,
      "count": 2.0,
      "percent": 2.67
    },
    {
      "from": 140,
      "to": 150,
      "count": 1.0,
      "percent": 1.33
    },
    {
      "from": 150,
      "to": 160,
      "count": 1.0,
      "percent": 1.33
    },
    {
      "from": 160,
      "to": 170,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 170,
      "to": 180,
      "count": 2.0,
      "percent": 2.67
    }
  ],
  "modal_class": [
    "030-040"
  ],
  "mean_direction": 41.5,
  "mean_resultant_length": 0.182,
  "circular_variance": 0.818,
  "mean_axis": "041-221"
}
```

</details>

<a id="rose_diagram-quarry-joints-statement"></a>
### Quarry joints statement

![rose_diagram / quarry_joints_statement](rose_diagram/quarry_joints_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: draw the rose of the joints",
  "label": "Joint strikes",
  "values": [
    33,
    32,
    44,
    37,
    22,
    39,
    28,
    35,
    37,
    49,
    30,
    34,
    31,
    45,
    124,
    133,
    119,
    119,
    127,
    124,
    126,
    107,
    170,
    11,
    179
  ],
  "bin_width": 20,
  "unit": "count",
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "n": 25,
  "axial": true,
  "bin_width": 20,
  "classes": [
    {
      "from": 0,
      "to": 20,
      "count": 1.0,
      "percent": 4.0
    },
    {
      "from": 20,
      "to": 40,
      "count": 11.0,
      "percent": 44.0
    },
    {
      "from": 40,
      "to": 60,
      "count": 3.0,
      "percent": 12.0
    },
    {
      "from": 60,
      "to": 80,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 80,
      "to": 100,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 100,
      "to": 120,
      "count": 3.0,
      "percent": 12.0
    },
    {
      "from": 120,
      "to": 140,
      "count": 5.0,
      "percent": 20.0
    },
    {
      "from": 140,
      "to": 160,
      "count": 0.0,
      "percent": 0.0
    },
    {
      "from": 160,
      "to": 180,
      "count": 2.0,
      "percent": 8.0
    }
  ],
  "modal_class": [
    "020-040"
  ],
  "mean_direction": 27.6,
  "mean_resultant_length": 0.283,
  "circular_variance": 0.717,
  "mean_axis": "028-208"
}
```

</details>

## school_map

Outline maps of the world, Africa and Cameroon (regions) from Natural Earth: places to locate, highlighted countries, rivers, lakes, cities, graticule, north arrow and scale bar.

<a id="school_map-africa-countries-solution"></a>
### Africa countries solution

![school_map / africa_countries_solution](school_map/africa_countries_solution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "africa",
  "title": "Twelve countries of Africa",
  "statement": false,
  "highlight": [
    "Cameroon"
  ],
  "markers": [
    "Nigeria",
    "Chad",
    "Egypt",
    "Algeria",
    "Democratic Republic of the Congo",
    "Kenya",
    "South Africa",
    "Madagascar",
    "Senegal",
    "Ethiopia",
    "Gabon",
    "Rwanda"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "africa",
  "projection": "Lambert azimuthal equal-area",
  "source": "Natural Earth (public domain)",
  "km_per_cm": 601.8,
  "scale": "1:60,000,000",
  "highlighted": [
    "Cameroon"
  ],
  "markers": [
    {
      "label": "1",
      "name": "Nigeria",
      "kind": "country"
    },
    {
      "label": "2",
      "name": "Chad",
      "kind": "country"
    },
    {
      "label": "3",
      "name": "Egypt",
      "kind": "country"
    },
    {
      "label": "4",
      "name": "Algeria",
      "kind": "country"
    },
    {
      "label": "5",
      "name": "Democratic Republic of the Congo",
      "kind": "country"
    },
    {
      "label": "6",
      "name": "Kenya",
      "kind": "country"
    },
    {
      "label": "7",
      "name": "South Africa",
      "kind": "country"
    },
    {
      "label": "8",
      "name": "Madagascar",
      "kind": "country"
    },
    {
      "label": "9",
      "name": "Senegal",
      "kind": "country"
    },
    {
      "label": "10",
      "name": "Ethiopia",
      "kind": "country"
    },
    {
      "label": "11",
      "name": "Gabon",
      "kind": "country"
    },
    {
      "label": "12",
      "name": "Rwanda",
      "kind": "country"
    }
  ]
}
```

</details>

<a id="school_map-africa-countries-statement"></a>
### Africa countries statement

![school_map / africa_countries_statement](school_map/africa_countries_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "africa",
  "title": "Locate these countries",
  "statement": true,
  "highlight": [
    "Cameroon"
  ],
  "markers": [
    "Nigeria",
    "Chad",
    "Egypt",
    "Algeria",
    "Democratic Republic of the Congo",
    "Kenya",
    "South Africa",
    "Madagascar",
    "Senegal",
    "Ethiopia",
    "Gabon",
    "Rwanda"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "africa",
  "projection": "Lambert azimuthal equal-area",
  "source": "Natural Earth (public domain)",
  "km_per_cm": 601.8,
  "scale": "1:60,000,000",
  "highlighted": [
    "Cameroon"
  ],
  "markers": [
    {
      "label": "1",
      "name": "Nigeria",
      "kind": "country"
    },
    {
      "label": "2",
      "name": "Chad",
      "kind": "country"
    },
    {
      "label": "3",
      "name": "Egypt",
      "kind": "country"
    },
    {
      "label": "4",
      "name": "Algeria",
      "kind": "country"
    },
    {
      "label": "5",
      "name": "Democratic Republic of the Congo",
      "kind": "country"
    },
    {
      "label": "6",
      "name": "Kenya",
      "kind": "country"
    },
    {
      "label": "7",
      "name": "South Africa",
      "kind": "country"
    },
    {
      "label": "8",
      "name": "Madagascar",
      "kind": "country"
    },
    {
      "label": "9",
      "name": "Senegal",
      "kind": "country"
    },
    {
      "label": "10",
      "name": "Ethiopia",
      "kind": "country"
    },
    {
      "label": "11",
      "name": "Gabon",
      "kind": "country"
    },
    {
      "label": "12",
      "name": "Rwanda",
      "kind": "country"
    }
  ]
}
```

</details>

<a id="school_map-africa-rivers-lakes"></a>
### Africa rivers lakes

![school_map / africa_rivers_lakes](school_map/africa_rivers_lakes.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "africa",
  "title": "Great rivers and lakes of Africa",
  "markers": [
    "Nile River",
    "Congo River",
    "Niger River",
    "Zambezi River",
    "Orange River",
    "Senegal River",
    "Lake Victoria",
    "Lake Tanganyika",
    "Lake Chad"
  ],
  "marker_style": "letters",
  "show": {
    "rivers": true,
    "lakes": true,
    "borders": false,
    "graticule": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "africa",
  "projection": "Lambert azimuthal equal-area",
  "source": "Natural Earth (public domain)",
  "km_per_cm": 601.8,
  "scale": "1:60,000,000",
  "markers": [
    {
      "label": "A",
      "name": "Nile",
      "kind": "river"
    },
    {
      "label": "B",
      "name": "Congo River",
      "kind": "river"
    },
    {
      "label": "C",
      "name": "Niger River",
      "kind": "river"
    },
    {
      "label": "D",
      "name": "Zambezi River",
      "kind": "river"
    },
    {
      "label": "E",
      "name": "Orange River",
      "kind": "river"
    },
    {
      "label": "F",
      "name": "Senegal River",
      "kind": "river"
    },
    {
      "label": "G",
      "name": "Lake Victoria",
      "kind": "lake"
    },
    {
      "label": "H",
      "name": "Lake Tanganyika",
      "kind": "lake"
    },
    {
      "label": "I",
      "name": "Lake Chad",
      "kind": "lake"
    }
  ]
}
```

</details>

<a id="school_map-cameroon-cities-rivers"></a>
### Cameroon cities rivers

![school_map / cameroon_cities_rivers](school_map/cameroon_cities_rivers.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "cameroon",
  "title": "Main cities and rivers of Cameroon",
  "style": "blank",
  "cities": [
    "Yaoundé",
    "Douala",
    "Garoua",
    "Maroua",
    "Bamenda",
    "Bafoussam",
    "Ngaoundéré",
    "Bertoua",
    "Ebolowa",
    "Buea",
    "Kribi"
  ],
  "show": {
    "borders": false,
    "rivers": true,
    "lakes": true,
    "graticule": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "cameroon",
  "projection": "Lambert azimuthal equal-area",
  "source": "Natural Earth (public domain)",
  "km_per_cm": 100.2,
  "scale": "1:10,000,000",
  "cities": [
    {
      "name": "Yaoundé",
      "lon": 11.515,
      "lat": 3.869
    },
    {
      "name": "Douala",
      "lon": 9.708,
      "lat": 4.062
    },
    {
      "name": "Garoua",
      "lon": 13.39,
      "lat": 9.3
    },
    {
      "name": "Maroua",
      "lon": 14.325,
      "lat": 10.596
    },
    {
      "name": "Bamenda",
      "lon": 10.15,
      "lat": 5.96
    },
    {
      "name": "Bafoussam",
      "lon": 10.41,
      "lat": 5.49
    },
    {
      "name": "Ngaoundéré",
      "lon": 13.58,
      "lat": 7.32
    },
    {
      "name": "Bertoua",
      "lon": 13.68,
      "lat": 4.58
    },
    {
      "name": "Ebolowa",
      "lon": 11.15,
      "lat": 2.9
    },
    {
      "name": "Buea",
      "lon": 9.231,
      "lat": 4.155
    },
    {
      "name": "Kribi",
      "lon": 9.91,
      "lat": 2.94
    }
  ]
}
```

</details>

<a id="school_map-cameroon-regions-solution"></a>
### Cameroon regions solution

![school_map / cameroon_regions_solution](school_map/cameroon_regions_solution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "cameroon",
  "title": "The ten regions of Cameroon",
  "statement": false,
  "markers": [
    "Far North",
    "North",
    "Adamawa",
    "Northwest",
    "Southwest",
    "West",
    "Littoral",
    "Centre",
    "East",
    "South"
  ],
  "cities": [
    "Yaoundé"
  ],
  "show": {
    "lakes": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "cameroon",
  "projection": "Lambert azimuthal equal-area",
  "source": "Natural Earth (public domain)",
  "km_per_cm": 100.2,
  "scale": "1:10,000,000",
  "markers": [
    {
      "label": "1",
      "name": "Far North",
      "kind": "region"
    },
    {
      "label": "2",
      "name": "North",
      "kind": "region"
    },
    {
      "label": "3",
      "name": "Adamawa",
      "kind": "region"
    },
    {
      "label": "4",
      "name": "Northwest",
      "kind": "region"
    },
    {
      "label": "5",
      "name": "Southwest",
      "kind": "region"
    },
    {
      "label": "6",
      "name": "West",
      "kind": "region"
    },
    {
      "label": "7",
      "name": "Littoral",
      "kind": "region"
    },
    {
      "label": "8",
      "name": "Centre",
      "kind": "region"
    },
    {
      "label": "9",
      "name": "East",
      "kind": "region"
    },
    {
      "label": "10",
      "name": "South",
      "kind": "region"
    }
  ],
  "cities": [
    {
      "name": "Yaoundé",
      "lon": 11.515,
      "lat": 3.869
    }
  ]
}
```

</details>

<a id="school_map-cameroon-regions-statement"></a>
### Cameroon regions statement

![school_map / cameroon_regions_statement](school_map/cameroon_regions_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "cameroon",
  "title": "Name the ten regions of Cameroon",
  "statement": true,
  "markers": [
    "Far North",
    "North",
    "Adamawa",
    "Northwest",
    "Southwest",
    "West",
    "Littoral",
    "Centre",
    "East",
    "South"
  ],
  "cities": [
    "Yaoundé"
  ],
  "show": {
    "lakes": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "cameroon",
  "projection": "Lambert azimuthal equal-area",
  "source": "Natural Earth (public domain)",
  "km_per_cm": 100.2,
  "scale": "1:10,000,000",
  "markers": [
    {
      "label": "1",
      "name": "Far North",
      "kind": "region"
    },
    {
      "label": "2",
      "name": "North",
      "kind": "region"
    },
    {
      "label": "3",
      "name": "Adamawa",
      "kind": "region"
    },
    {
      "label": "4",
      "name": "Northwest",
      "kind": "region"
    },
    {
      "label": "5",
      "name": "Southwest",
      "kind": "region"
    },
    {
      "label": "6",
      "name": "West",
      "kind": "region"
    },
    {
      "label": "7",
      "name": "Littoral",
      "kind": "region"
    },
    {
      "label": "8",
      "name": "Centre",
      "kind": "region"
    },
    {
      "label": "9",
      "name": "East",
      "kind": "region"
    },
    {
      "label": "10",
      "name": "South",
      "kind": "region"
    }
  ],
  "cities": [
    {
      "name": "Yaoundé",
      "lon": 11.515,
      "lat": 3.869
    }
  ]
}
```

</details>

<a id="school_map-world-capitals"></a>
### World capitals

![school_map / world_capitals](school_map/world_capitals.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "map": "world",
  "title": "Some capitals of the world",
  "highlight": [
    {
      "place": "Cameroon",
      "color": "green"
    }
  ],
  "cities": [
    "Yaoundé",
    "Paris",
    "Washington, D.C.",
    "Brasília",
    "Beijing",
    "Moscow",
    "Canberra",
    "New Delhi",
    "Cairo",
    "Tokyo"
  ],
  "show": {
    "graticule": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "map": "world",
  "projection": "Equal Earth",
  "source": "Natural Earth (public domain)",
  "highlighted": [
    "Cameroon"
  ],
  "cities": [
    {
      "name": "Yaoundé",
      "lon": 11.515,
      "lat": 3.869
    },
    {
      "name": "Paris",
      "lon": 2.331,
      "lat": 48.869
    },
    {
      "name": "Washington,  D.C.",
      "lon": -77.011,
      "lat": 38.901
    },
    {
      "name": "Brasília",
      "lon": -47.918,
      "lat": -15.781
    },
    {
      "name": "Beijing",
      "lon": 116.386,
      "lat": 39.931
    },
    {
      "name": "Moscow",
      "lon": 37.614,
      "lat": 55.754
    },
    {
      "name": "Canberra",
      "lon": 149.129,
      "lat": -35.283
    },
    {
      "name": "New Delhi",
      "lon": 77.2,
      "lat": 28.6
    },
    {
      "name": "Cairo",
      "lon": 31.248,
      "lat": 30.052
    },
    {
      "name": "Tokyo",
      "lon": 139.749,
      "lat": 35.687
    }
  ]
}
```

</details>

## sheet_metal

Sheet metal parts and their developments: cylinders, oblique cuts, frustums, branch pipes, segmented elbows and bent parts, with radii, sector angle and generatrix lengths computed.

<a id="sheet_metal-bent-part-comma"></a>
### Bent part comma

![sheet_metal / bent_part_comma](sheet_metal/bent_part_comma.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Channel bent in a press brake",
  "part": "bent_part",
  "straight_lengths": [
    40,
    60,
    30
  ],
  "bend_angles": [
    90,
    -90
  ],
  "thickness": 3,
  "inner_radius": 4,
  "width": 50,
  "decimal_sign": ","
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "bent_part",
  "unit": "mm",
  "thickness_mm": 3.0,
  "developed_length_mm": 147.3,
  "neutral_radius_mm": 5.5,
  "bend_allowances_mm": [
    8.6,
    8.6
  ],
  "flat_lengths_mm": [
    40.0,
    60.0,
    30.0
  ],
  "blank_mm": [
    147.3,
    50.0
  ]
}
```

</details>

<a id="sheet_metal-branch-pipe"></a>
### Branch pipe

![sheet_metal / branch_pipe](sheet_metal/branch_pipe.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "part": "branch",
  "diameter": 100,
  "main_diameter": 200,
  "height": 220,
  "thickness": 2,
  "show": {
    "table": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "branch",
  "unit": "mm",
  "thickness_mm": 2.0,
  "mean_diameter_mm": 100.0,
  "developed_length_mm": 314.2,
  "generatrix_lengths_mm": {
    "0": 133.4,
    "1": 129.9,
    "2": 123.2,
    "3": 120.0,
    "4": 123.2,
    "5": 129.9,
    "6": 133.4
  },
  "main_mean_diameter_mm": 200.0
}
```

</details>

<a id="sheet_metal-cylinder-inside-diameter"></a>
### Cylinder inside diameter

![sheet_metal / cylinder_inside_diameter](sheet_metal/cylinder_inside_diameter.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "part": "cylinder",
  "diameter": 300,
  "height": 400,
  "thickness": 4,
  "diameter_type": "inside",
  "figure": "development"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "cylinder",
  "unit": "mm",
  "thickness_mm": 4.0,
  "mean_diameter_mm": 304.0,
  "developed_length_mm": 955.0,
  "generatrix_lengths_mm": {
    "0": 400.0,
    "1": 400.0,
    "2": 400.0,
    "3": 400.0,
    "4": 400.0,
    "5": 400.0,
    "6": 400.0
  },
  "blank_mm": [
    955.0,
    400.0
  ]
}
```

</details>

<a id="sheet_metal-elbow-three-elements"></a>
### Elbow three elements

![sheet_metal / elbow_three_elements](sheet_metal/elbow_three_elements.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "part": "elbow",
  "diameter": 150,
  "bend_radius": 250,
  "bend_angle": 90,
  "elements": 3
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "elbow",
  "unit": "mm",
  "thickness_mm": 2.0,
  "mean_diameter_mm": 150.0,
  "developed_length_mm": 471.2,
  "generatrix_lengths_mm": {
    "0": 72.5,
    "1": 76.6,
    "2": 88.0,
    "3": 103.6,
    "4": 119.1,
    "5": 130.5,
    "6": 134.6
  },
  "cut_angle_beta_deg": 22.5,
  "elements": 3,
  "half_elements": 2,
  "full_elements": 1,
  "note": "generatrix lengths of a half-element; a full element is twice these lengths"
}
```

</details>

<a id="sheet_metal-frustum-outside-diameters"></a>
### Frustum outside diameters

![sheet_metal / frustum_outside_diameters](sheet_metal/frustum_outside_diameters.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "part": "frustum",
  "large_diameter": 500,
  "small_diameter": 150,
  "height": 300,
  "thickness": 3,
  "diameter_type": "outside",
  "generatrices": 16
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "frustum",
  "unit": "mm",
  "thickness_mm": 3.0,
  "mean_diameters_mm": [
    497.0,
    147.0
  ],
  "slant_height_g_mm": 347.3,
  "development_outer_radius_R_mm": 493.2,
  "development_inner_radius_r_mm": 145.9,
  "sector_angle_theta_deg": 181.39
}
```

</details>

<a id="sheet_metal-frustum-statement"></a>
### Frustum statement

![sheet_metal / frustum_statement](sheet_metal/frustum_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Hopper: develop the frustum",
  "part": "frustum",
  "large_diameter": 400,
  "small_diameter": 200,
  "height": 250,
  "show": {
    "values": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "frustum",
  "unit": "mm",
  "thickness_mm": 2.0,
  "mean_diameters_mm": [
    400.0,
    200.0
  ],
  "slant_height_g_mm": 269.3,
  "development_outer_radius_R_mm": 538.5,
  "development_inner_radius_r_mm": 269.3,
  "sector_angle_theta_deg": 133.7
}
```

</details>

<a id="sheet_metal-oblique-cylinder-table"></a>
### Oblique cylinder table

![sheet_metal / oblique_cylinder_table](sheet_metal/oblique_cylinder_table.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "part": "oblique_cylinder",
  "diameter": 160,
  "min_height": 60,
  "cut_angle": 30,
  "show": {
    "table": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "part": "oblique_cylinder",
  "unit": "mm",
  "thickness_mm": 2.0,
  "mean_diameter_mm": 160.0,
  "developed_length_mm": 502.7,
  "generatrix_lengths_mm": {
    "0": 60.0,
    "1": 66.2,
    "2": 83.1,
    "3": 106.2,
    "4": 129.3,
    "5": 146.2,
    "6": 152.4
  }
}
```

</details>

## sign

Sign tables: the sign of each factor and of the whole expression.

<a id="sign-hatched-domain"></a>
### Hatched domain

![sign / hatched_domain](sign/hatched_domain.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "options": [
    "lgt=2.5",
    "espcl=2"
  ],
  "studied_function": "h(x) = \\sqrt{x^2-1}",
  "x_values": [
    "-\\infty",
    "-1",
    "1",
    "+\\infty"
  ],
  "lines": [
    {
      "label": "x^2-1",
      "contents": [
        "+",
        "-",
        "+"
      ],
      "separators": [
        "",
        "z",
        "z",
        ""
      ]
    },
    {
      "label": "\\sqrt{x^2-1}",
      "height": 1.2,
      "contents": [
        "+",
        "h",
        "+"
      ],
      "separators": [
        "",
        "z",
        "z",
        ""
      ],
      "is_conclusion": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "expression": "h(x) = \\sqrt{x^2-1}",
  "zeros": [
    "-1",
    "1"
  ],
  "forbidden_values": [],
  "positive_on": [
    "(-\\infty, -1)",
    "(1, +\\infty)"
  ],
  "negative_on": []
}
```

</details>

<a id="sign-quadratic-product"></a>
### Quadratic product

![sign / quadratic_product](sign/quadratic_product.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "studied_function": "g(x) = (x+3)(2-x)",
  "x_values": [
    "-\\infty",
    "-3",
    "2",
    "+\\infty"
  ],
  "lines": [
    {
      "label": "x+3",
      "contents": [
        "-",
        "+",
        "+"
      ],
      "separators": [
        "",
        "z",
        "t",
        ""
      ]
    },
    {
      "label": "2-x",
      "contents": [
        "+",
        "+",
        "-"
      ],
      "separators": [
        "",
        "t",
        "z",
        ""
      ]
    },
    {
      "label": "(x+3)(2-x)",
      "contents": [
        "-",
        "+",
        "-"
      ],
      "separators": [
        "",
        "z",
        "z",
        ""
      ],
      "is_conclusion": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "expression": "g(x) = (x+3)(2-x)",
  "zeros": [
    "-3",
    "2"
  ],
  "forbidden_values": [],
  "positive_on": [
    "(-3, 2)"
  ],
  "negative_on": [
    "(-\\infty, -3)",
    "(2, +\\infty)"
  ]
}
```

</details>

<a id="sign-rational-function"></a>
### Rational function

![sign / rational_function](sign/rational_function.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "studied_function": "f(x) = \\frac{x-1}{x+2}",
  "x_values": [
    "-\\infty",
    "-2",
    "1",
    "+\\infty"
  ],
  "lines": [
    {
      "label": "x-1",
      "contents": [
        "-",
        "-",
        "+"
      ],
      "separators": [
        "",
        "t",
        "z",
        ""
      ]
    },
    {
      "label": "x+2",
      "contents": [
        "-",
        "+",
        "+"
      ],
      "separators": [
        "",
        "z",
        "t",
        ""
      ]
    },
    {
      "label": "\\frac{x-1}{x+2}",
      "height": 1.5,
      "contents": [
        "+",
        "-",
        "+"
      ],
      "separators": [
        "",
        "d",
        "z",
        ""
      ],
      "is_conclusion": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "expression": "f(x) = \\frac{x-1}{x+2}",
  "zeros": [
    "1"
  ],
  "forbidden_values": [
    "-2"
  ],
  "positive_on": [
    "(-\\infty, -2)",
    "(1, +\\infty)"
  ],
  "negative_on": [
    "(-2, 1)"
  ]
}
```

</details>

## steel_frame

Roof trusses and portal frames: geometry, lengths, masses and member forces by the method of joints.

<a id="steel_frame-howe-statement"></a>
### Howe statement

![steel_frame / howe_statement](steel_frame/howe_statement.png)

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

<a id="steel_frame-portal-frame-rafters"></a>
### Portal frame rafters

![steel_frame / portal_frame_rafters](steel_frame/portal_frame_rafters.png)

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

<a id="steel_frame-portal-frame-truss"></a>
### Portal frame truss

![steel_frame / portal_frame_truss](steel_frame/portal_frame_truss.png)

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

<a id="steel_frame-pratt-girder-comma"></a>
### Pratt girder comma

![steel_frame / pratt_girder_comma](steel_frame/pratt_girder_comma.png)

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

<a id="steel_frame-roof-truss-forces"></a>
### Roof truss forces

![steel_frame / roof_truss_forces](steel_frame/roof_truss_forces.png)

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

<a id="steel_frame-warren-method-of-joints"></a>
### Warren method of joints

![steel_frame / warren_method_of_joints](steel_frame/warren_method_of_joints.png)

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

## steel_profile

Dimensioned cross-sections of IPE, HEA, HEB, UPN and angle sections, with their computed properties.

<a id="steel_profile-angles"></a>
### Angles

![steel_profile / angles](steel_profile/angles.png)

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

<a id="steel_profile-catalogue-extract"></a>
### Catalogue extract

![steel_profile / catalogue_extract](steel_profile/catalogue_extract.png)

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

<a id="steel_profile-channel-blank"></a>
### Channel blank

![steel_profile / channel_blank](steel_profile/channel_blank.png)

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

<a id="steel_profile-comparison"></a>
### Comparison

![steel_profile / comparison](steel_profile/comparison.png)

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

<a id="steel_profile-hea-heb"></a>
### Hea heb

![steel_profile / hea_heb](steel_profile/hea_heb.png)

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

<a id="steel_profile-ipe-properties"></a>
### Ipe properties

![steel_profile / ipe_properties](steel_profile/ipe_properties.png)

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

## stereonet

Schmidt and Wulff nets: planes as great circles and poles, lines, intersections and angles, mean orientation with Fisher statistics, girdle and fold axis, density contours.

<a id="stereonet-faults-intersections"></a>
### Faults intersections

![stereonet / faults_intersections](stereonet/faults_intersections.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Bedding and two faults",
  "planes": [
    {
      "orientation": "120/30",
      "label": "S0"
    },
    {
      "orientation": "240/60",
      "label": "F1"
    },
    {
      "orientation": "010/75",
      "label": "F2",
      "draw": "both"
    }
  ],
  "lines": [
    {
      "orientation": "300/20",
      "label": "L1"
    }
  ],
  "intersections": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "net": "Schmidt (equal-area)",
  "hemisphere": "lower",
  "notation": "dip_direction/dip",
  "planes": [
    {
      "label": "S0",
      "dip_direction": 120.0,
      "dip": 30.0,
      "strike_rhr": 30.0,
      "pole_trend": 300.0,
      "pole_plunge": 60.0
    },
    {
      "label": "F1",
      "dip_direction": 240.0,
      "dip": 60.0,
      "strike_rhr": 150.0,
      "pole_trend": 60.0,
      "pole_plunge": 30.0
    },
    {
      "label": "F2",
      "dip_direction": 10.0,
      "dip": 75.0,
      "strike_rhr": 280.0,
      "pole_trend": 190.0,
      "pole_plunge": 15.0
    }
  ],
  "lines": [
    {
      "label": "L1",
      "trend": 300.0,
      "plunge": 20.0
    }
  ],
  "intersections": [
    {
      "name": "I1",
      "planes": [
        "S0",
        "F1"
      ],
      "trend": 163.9,
      "plunge": 22.6,
      "angle_between_planes": 77.5,
      "parallel": false
    },
    {
      "name": "I2",
      "planes": [
        "S0",
        "F2"
      ],
      "trend": 92.1,
      "plunge": 27.0,
      "angle_between_planes": 86.6,
      "parallel": false
    },
    {
      "name": "I3",
      "planes": [
        "F1",
        "F2"
      ],
      "trend": 295.3,
      "plunge": 44.6,
      "angle_between_planes": 65.9,
      "parallel": false
    }
  ]
}
```

</details>

<a id="stereonet-faults-statement"></a>
### Faults statement

![stereonet / faults_statement](stereonet/faults_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: plot the planes and find their intersections",
  "planes": [
    {
      "orientation": "120/30",
      "label": "S0"
    },
    {
      "orientation": "240/60",
      "label": "F1"
    },
    {
      "orientation": "010/75",
      "label": "F2",
      "draw": "both"
    }
  ],
  "lines": [
    {
      "orientation": "300/20",
      "label": "L1"
    }
  ],
  "intersections": true,
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "net": "Schmidt (equal-area)",
  "hemisphere": "lower",
  "notation": "dip_direction/dip",
  "planes": [
    {
      "label": "S0",
      "dip_direction": 120.0,
      "dip": 30.0,
      "strike_rhr": 30.0,
      "pole_trend": 300.0,
      "pole_plunge": 60.0
    },
    {
      "label": "F1",
      "dip_direction": 240.0,
      "dip": 60.0,
      "strike_rhr": 150.0,
      "pole_trend": 60.0,
      "pole_plunge": 30.0
    },
    {
      "label": "F2",
      "dip_direction": 10.0,
      "dip": 75.0,
      "strike_rhr": 280.0,
      "pole_trend": 190.0,
      "pole_plunge": 15.0
    }
  ],
  "lines": [
    {
      "label": "L1",
      "trend": 300.0,
      "plunge": 20.0
    }
  ],
  "intersections": [
    {
      "name": "I1",
      "planes": [
        "S0",
        "F1"
      ],
      "trend": 163.9,
      "plunge": 22.6,
      "angle_between_planes": 77.5,
      "parallel": false
    },
    {
      "name": "I2",
      "planes": [
        "S0",
        "F2"
      ],
      "trend": 92.1,
      "plunge": 27.0,
      "angle_between_planes": 86.6,
      "parallel": false
    },
    {
      "name": "I3",
      "planes": [
        "F1",
        "F2"
      ],
      "trend": 295.3,
      "plunge": 44.6,
      "angle_between_planes": 65.9,
      "parallel": false
    }
  ]
}
```

</details>

<a id="stereonet-fold-pi-diagram"></a>
### Fold pi diagram

![stereonet / fold_pi_diagram](stereonet/fold_pi_diagram.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Bedding around a fold: pi diagram",
  "datasets": [
    {
      "label": "Bedding S0",
      "values": [
        "118/24",
        "111/15",
        "304/34",
        "287/23",
        "123/27",
        "114/67",
        "302/60",
        "295/29",
        "296/15",
        "292/21",
        "307/27",
        "300/52",
        "111/61",
        "126/36",
        "301/24",
        "298/13",
        "299/41",
        "116/50",
        "114/35",
        "294/21",
        "296/55",
        "116/29",
        "301/52",
        "289/24",
        "298/66",
        "301/52",
        "307/54",
        "301/68",
        "119/62",
        "125/37",
        "119/25",
        "121/13",
        "310/32",
        "120/36",
        "122/35",
        "122/54",
        "294/46",
        "297/12",
        "297/56",
        "296/22",
        "122/35",
        "308/49",
        "301/60",
        "122/25",
        "303/56",
        "297/13",
        "311/44",
        "117/62",
        "103/40",
        "128/44",
        "304/30",
        "109/59",
        "296/49",
        "307/40",
        "136/68",
        "305/18",
        "128/50",
        "291/38",
        "300/55",
        "121/65"
      ],
      "contours": true,
      "girdle": true
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "net": "Schmidt (equal-area)",
  "hemisphere": "lower",
  "notation": "dip_direction/dip",
  "datasets": [
    {
      "label": "Bedding S0",
      "kind": "planes",
      "n": 60,
      "mean_pole": {
        "trend": 122.6,
        "plunge": 83.7
      },
      "mean_plane": {
        "dip_direction": 302.6,
        "dip": 6.3
      },
      "resultant_length": 44.271,
      "fisher_kappa": 3.75,
      "alpha95": 11.0,
      "eigenvalues": [
        0.595,
        0.4,
        0.005
      ],
      "shape_K": 0.09,
      "girdle_plane": {
        "dip_direction": 210.0,
        "dip": 89.8
      },
      "girdle_axis": {
        "trend": 30.0,
        "plunge": 0.2
      },
      "contours": {
        "method": "exponential Kamb (Vollmer 1995)",
        "k": 15.33,
        "unit": "multiples of a uniform distribution (% per 1 % area)",
        "levels": [
          1.0,
          2.0,
          3.0,
          4.0,
          5.0
        ],
        "max_density": 5.16,
        "max_at": {
          "trend": 120.5,
          "plunge": 48.3
        }
      }
    }
  ]
}
```

</details>

<a id="stereonet-joint-sets-contours"></a>
### Joint sets contours

![stereonet / joint_sets_contours](stereonet/joint_sets_contours.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Two joint sets in a granite",
  "datasets": [
    {
      "label": "Joints",
      "values": [
        "101/82",
        "117/77",
        "101/80",
        "113/87",
        "101/72",
        "115/83",
        "121/86",
        "109/78",
        "128/78",
        "105/73",
        "111/81",
        "108/80",
        "112/84",
        "118/81",
        "097/84",
        "100/79",
        "100/80",
        "105/81",
        "133/80",
        "116/72",
        "108/84",
        "109/82",
        "111/74",
        "114/75",
        "123/77",
        "115/80",
        "117/76",
        "117/79",
        "119/84",
        "111/75",
        "115/83",
        "121/78",
        "114/83",
        "112/81",
        "111/76",
        "103/78",
        "114/89",
        "117/86",
        "115/84",
        "111/85",
        "122/78",
        "105/90",
        "112/86",
        "116/73",
        "127/90",
        "212/61",
        "211/48",
        "209/58",
        "220/61",
        "211/66",
        "203/61",
        "220/53",
        "194/48",
        "212/59",
        "224/47",
        "210/60",
        "209/36",
        "217/73",
        "219/48",
        "206/57",
        "232/60",
        "211/67",
        "209/70",
        "204/51",
        "216/66",
        "216/57",
        "194/49",
        "205/51",
        "215/52",
        "217/56",
        "207/56",
        "214/62",
        "206/53",
        "198/68",
        "223/54"
      ],
      "contours": true,
      "color": "purple"
    }
  ],
  "planes": [
    {
      "orientation": "110/80",
      "label": "J1",
      "color": "black"
    },
    {
      "orientation": "210/55",
      "label": "J2",
      "color": "black"
    }
  ],
  "intersections": true,
  "show": {
    "azimuths": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "net": "Schmidt (equal-area)",
  "hemisphere": "lower",
  "notation": "dip_direction/dip",
  "planes": [
    {
      "label": "J1",
      "dip_direction": 110.0,
      "dip": 80.0,
      "strike_rhr": 20.0,
      "pole_trend": 290.0,
      "pole_plunge": 10.0
    },
    {
      "label": "J2",
      "dip_direction": 210.0,
      "dip": 55.0,
      "strike_rhr": 120.0,
      "pole_trend": 30.0,
      "pole_plunge": 35.0
    }
  ],
  "intersections": [
    {
      "name": "I1",
      "planes": [
        "J1",
        "J2"
      ],
      "trend": 186.6,
      "plunge": 52.7,
      "angle_between_planes": 87.7,
      "parallel": false
    }
  ],
  "datasets": [
    {
      "label": "Joints",
      "kind": "planes",
      "n": 75,
      "mean_pole": {
        "trend": 96.9,
        "plunge": 0.4
      },
      "mean_plane": {
        "dip_direction": 276.9,
        "dip": 89.6
      },
      "resultant_length": 49.875,
      "fisher_kappa": 2.95,
      "alpha95": 11.7,
      "eigenvalues": [
        0.593,
        0.393,
        0.014
      ],
      "shape_K": 0.12,
      "girdle_plane": {
        "dip_direction": 8.6,
        "dip": 35.0
      },
      "girdle_axis": {
        "trend": 188.6,
        "plunge": 55.0
      },
      "contours": {
        "method": "exponential Kamb (Vollmer 1995)",
        "k": 18.67,
        "unit": "multiples of a uniform distribution (% per 1 % area)",
        "levels": [
          2.0,
          4.0,
          6.0,
          8.0
        ],
        "max_density": 9.16,
        "max_at": {
          "trend": 293.0,
          "plunge": 9.5
        }
      }
    }
  ]
}
```

</details>

<a id="stereonet-lineation-mean-cone"></a>
### Lineation mean cone

![stereonet / lineation_mean_cone](stereonet/lineation_mean_cone.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Stretching lineation on a Wulff net",
  "net": "wulff",
  "planes": [
    {
      "orientation": "N30W/60NE",
      "label": "S1"
    }
  ],
  "datasets": [
    {
      "kind": "lines",
      "label": "Stretching lineation",
      "values": [
        "040/30",
        "035/25",
        "048/35",
        "030/28",
        "044/22",
        "052/31",
        "038/40",
        "041/27",
        "046/33",
        "036/30"
      ],
      "mean": true,
      "cone": true,
      "marker": "triangle",
      "color": "red"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "net": "Wulff (equal-angle)",
  "hemisphere": "lower",
  "notation": "dip_direction/dip",
  "planes": [
    {
      "label": "S1",
      "dip_direction": 60.0,
      "dip": 60.0,
      "strike_rhr": 330.0,
      "pole_trend": 240.0,
      "pole_plunge": 30.0
    }
  ],
  "datasets": [
    {
      "label": "Stretching lineation",
      "kind": "lines",
      "n": 10,
      "mean_line": {
        "trend": 40.9,
        "plunge": 30.2
      },
      "resultant_length": 9.919,
      "fisher_kappa": 111.17,
      "alpha95": 4.6,
      "eigenvalues": [
        0.984,
        0.01,
        0.006
      ],
      "shape_K": 10.05,
      "girdle_plane": {
        "dip_direction": 90.4,
        "dip": 41.9
      },
      "girdle_axis": {
        "trend": 270.4,
        "plunge": 48.1
      }
    }
  ]
}
```

</details>

## stratigraphic_log

Sedimentary logs and stratigraphic columns: layers from the base with lithology patterns (USGS or francophone), grain-size widths, contacts, structures, fossils, the time scale and units in the margin, curves, trends and an automatic legend

<a id="stratigraphic_log-carbonate-well-french"></a>
### Carbonate well french

![stratigraphic_log / carbonate_well_french](stratigraphic_log/carbonate_well_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Well DB-2, composite log",
  "location": "Offshore carbonate platform (synthetic data)",
  "order": "top_down",
  "axis": "depth",
  "origin": 1200,
  "symbols": "french",
  "language": "fr",
  "layers": [
    {
      "thickness": 12,
      "lithology": "marl",
      "grain": "lime_mudstone",
      "series": "Miocene",
      "stage": "Burdigalian",
      "facies": "F1",
      "environment": "Basin",
      "description": "Grey marl with planktonic foraminifera",
      "fossils": [
        "foraminifera"
      ]
    },
    {
      "thickness": 8,
      "lithology": "limestone",
      "secondary": "chert",
      "mix": "nodules",
      "grain": "wackestone",
      "series": "Miocene",
      "stage": "Aquitanian",
      "facies": "F2",
      "environment": "Slope",
      "description": "Limestone with chert nodules",
      "base_contact": "gradational"
    },
    {
      "thickness": 10,
      "lithology": "bioclastic_limestone",
      "grain": "packstone",
      "grain_top": "wackestone",
      "series": "Oligocene",
      "stage": "Chattian",
      "facies": "F3",
      "environment": "Outer platform",
      "description": "Bioclastic packstone, fining up",
      "fossils": [
        "nummulite",
        "echinoid"
      ],
      "structures": [
        "bioturbation"
      ],
      "base_contact": "unconformity",
      "age_base": 28.1,
      "age_top": 23.0
    },
    {
      "thickness": 9,
      "lithology": "oolitic_limestone",
      "grain": "grainstone",
      "series": "Oligocene",
      "stage": "Rupelian",
      "facies": "F4",
      "environment": "Oolitic shoal",
      "structures": [
        "cross_bedding",
        "herringbone"
      ],
      "description": "Oolitic grainstone with cross-bedding",
      "age_base": 33.9
    },
    {
      "thickness": 6,
      "lithology": "reef_limestone",
      "grain": "boundstone",
      "series": "Eocene",
      "stage": "Priabonian",
      "facies": "F5",
      "environment": "Reef",
      "fossils": [
        "colonial_coral",
        "algae"
      ],
      "description": "Coral boundstone",
      "base_contact": "fault"
    },
    {
      "thickness": 5,
      "lithology": "dolomite",
      "secondary": "anhydrite",
      "mix": "lenses",
      "ratio": 0.4,
      "grain": "crystalline",
      "series": "Eocene",
      "stage": "Bartonian",
      "facies": "F6",
      "environment": "Sabkha",
      "structures": [
        "fenestrae",
        "stylolites"
      ],
      "description": "Dolomite with anhydrite lenses",
      "base_contact": "uncertain"
    },
    {
      "thickness": 4,
      "lithology": "covered",
      "description": "No core"
    }
  ],
  "curves": [
    {
      "name": "GR",
      "unit": "API",
      "fill": true,
      "points": [
        [
          0,
          20
        ],
        [
          4,
          25
        ],
        [
          8,
          40
        ],
        [
          9,
          30
        ],
        [
          13,
          22
        ],
        [
          18,
          18
        ],
        [
          22,
          30
        ],
        [
          26,
          25
        ],
        [
          30,
          45
        ],
        [
          34,
          60
        ],
        [
          38,
          70
        ],
        [
          42,
          75
        ],
        [
          46,
          80
        ],
        [
          50,
          85
        ],
        [
          54,
          95
        ]
      ]
    },
    {
      "name": "d13C",
      "unit": "permil",
      "style": "line_points",
      "points": [
        [
          5,
          1.2
        ],
        [
          12,
          1.8
        ],
        [
          20,
          2.1
        ],
        [
          28,
          2.6
        ],
        [
          36,
          1.9
        ],
        [
          44,
          1.1
        ],
        [
          50,
          0.8
        ]
      ]
    }
  ],
  "marks": [
    {
      "height": 30,
      "label": "C-12",
      "kind": "sample"
    },
    {
      "height": 15,
      "kind": "photo",
      "label": "P3"
    }
  ],
  "trends": [
    {
      "base": 0,
      "top": 15,
      "kind": "shallowing"
    },
    {
      "base": 15,
      "top": 54,
      "kind": "deepening",
      "label": "T-R cycle"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 54.0,
  "unit": "m",
  "beds": 7,
  "scale": "0.296 cm per m on average",
  "scale_label": "depth",
  "base_value": 1254.0,
  "top_value": 1200.0,
  "lithologies": {
    "marl": {
      "thickness": 12.0,
      "percent_of_section": 22.2
    },
    "bioclastic_limestone": {
      "thickness": 10.0,
      "percent_of_section": 18.5
    },
    "oolitic_limestone": {
      "thickness": 9.0,
      "percent_of_section": 16.7
    },
    "limestone": {
      "thickness": 8.0,
      "percent_of_section": 14.8
    },
    "reef_limestone": {
      "thickness": 6.0,
      "percent_of_section": 11.1
    },
    "dolomite": {
      "thickness": 5.0,
      "percent_of_section": 9.3
    },
    "covered": {
      "thickness": 4.0,
      "percent_of_section": 7.4
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 1254.0,
      "top": 1250.0,
      "thickness": 4.0,
      "lithology": "covered"
    },
    {
      "bed": 2,
      "base": 1250.0,
      "top": 1245.0,
      "thickness": 5.0,
      "lithology": "dolomite",
      "secondary": "anhydrite (lenses)",
      "grain": "crystalline",
      "base_contact": "uncertain"
    },
    {
      "bed": 3,
      "base": 1245.0,
      "top": 1239.0,
      "thickness": 6.0,
      "lithology": "reef_limestone",
      "grain": "boundstone",
      "base_contact": "fault"
    },
    {
      "bed": 4,
      "base": 1239.0,
      "top": 1230.0,
      "thickness": 9.0,
      "lithology": "oolitic_limestone",
      "grain": "grainstone"
    },
    {
      "bed": 5,
      "base": 1230.0,
      "top": 1220.0,
      "thickness": 10.0,
      "lithology": "bioclastic_limestone",
      "grain": "packstone to wackestone",
      "grading": "fining upward",
      "base_contact": "unconformity"
    },
    {
      "bed": 6,
      "base": 1220.0,
      "top": 1212.0,
      "thickness": 8.0,
      "lithology": "limestone",
      "secondary": "chert (nodules)",
      "grain": "wackestone",
      "base_contact": "gradational"
    },
    {
      "bed": 7,
      "base": 1212.0,
      "top": 1200.0,
      "thickness": 12.0,
      "lithology": "marl",
      "grain": "lime_mudstone"
    }
  ],
  "covered_thickness": 4.0,
  "exposed_percent": 92.6,
  "carbonate_percent": 92.6,
  "surfaces": [
    {
      "height": 1245.0,
      "contact": "fault",
      "above_bed": 2
    },
    {
      "height": 1230.0,
      "contact": "unconformity",
      "above_bed": 4
    }
  ],
  "graded_beds": [
    {
      "bed": 5,
      "trend": "fining upward"
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        3,
        7
      ],
      "base": 1245.0,
      "top": 1200.0,
      "trend": "fining upward"
    }
  ],
  "series": [
    {
      "name": "Eocene",
      "base": 1250.0,
      "top": 1239.0,
      "thickness": 11.0
    },
    {
      "name": "Oligocene",
      "base": 1239.0,
      "top": 1220.0,
      "thickness": 19.0
    },
    {
      "name": "Miocene",
      "base": 1220.0,
      "top": 1200.0,
      "thickness": 20.0
    }
  ],
  "stages": [
    {
      "name": "Bartonian",
      "base": 1250.0,
      "top": 1245.0,
      "thickness": 5.0
    },
    {
      "name": "Priabonian",
      "base": 1245.0,
      "top": 1239.0,
      "thickness": 6.0
    },
    {
      "name": "Rupelian",
      "base": 1239.0,
      "top": 1230.0,
      "thickness": 9.0
    },
    {
      "name": "Chattian",
      "base": 1230.0,
      "top": 1220.0,
      "thickness": 10.0
    },
    {
      "name": "Aquitanian",
      "base": 1220.0,
      "top": 1212.0,
      "thickness": 8.0
    },
    {
      "name": "Burdigalian",
      "base": 1212.0,
      "top": 1200.0,
      "thickness": 12.0
    }
  ],
  "facies": [
    {
      "name": "F6",
      "base": 1250.0,
      "top": 1245.0,
      "thickness": 5.0
    },
    {
      "name": "F5",
      "base": 1245.0,
      "top": 1239.0,
      "thickness": 6.0
    },
    {
      "name": "F4",
      "base": 1239.0,
      "top": 1230.0,
      "thickness": 9.0
    },
    {
      "name": "F3",
      "base": 1230.0,
      "top": 1220.0,
      "thickness": 10.0
    },
    {
      "name": "F2",
      "base": 1220.0,
      "top": 1212.0,
      "thickness": 8.0
    },
    {
      "name": "F1",
      "base": 1212.0,
      "top": 1200.0,
      "thickness": 12.0
    }
  ],
  "environments": [
    {
      "name": "Sabkha",
      "base": 1250.0,
      "top": 1245.0,
      "thickness": 5.0
    },
    {
      "name": "Reef",
      "base": 1245.0,
      "top": 1239.0,
      "thickness": 6.0
    },
    {
      "name": "Oolitic shoal",
      "base": 1239.0,
      "top": 1230.0,
      "thickness": 9.0
    },
    {
      "name": "Outer platform",
      "base": 1230.0,
      "top": 1220.0,
      "thickness": 10.0
    },
    {
      "name": "Slope",
      "base": 1220.0,
      "top": 1212.0,
      "thickness": 8.0
    },
    {
      "name": "Basin",
      "base": 1212.0,
      "top": 1200.0,
      "thickness": 12.0
    }
  ],
  "sedimentation_rates": [
    {
      "from": 1239.0,
      "to": 1230.0,
      "thickness": 9.0,
      "duration_myr": 5.8,
      "rate_per_myr": 1.552,
      "rate_unit": "m/Myr"
    },
    {
      "from": 1230.0,
      "to": 1220.0,
      "thickness": 10.0,
      "duration_myr": 5.1,
      "rate_per_myr": 1.961,
      "rate_unit": "m/Myr"
    }
  ],
  "marks": [
    {
      "height": 1224.0,
      "kind": "sample",
      "label": "C-12"
    },
    {
      "height": 1239.0,
      "kind": "photo",
      "label": "P3"
    }
  ]
}
```

</details>

<a id="stratigraphic_log-deltaic-coarsening-upward"></a>
### Deltaic coarsening upward

![stratigraphic_log / deltaic_coarsening_upward](stratigraphic_log/deltaic_coarsening_upward.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Prograding delta, two parasequences",
  "location": "Deltaic wedge (synthetic data)",
  "layers": [
    {
      "thickness": 6,
      "lithology": "shale",
      "grain": "clay",
      "fossils": [
        "foraminifera",
        "bivalve"
      ],
      "structures": [
        "planar_lamination"
      ],
      "facies": "Prodelta",
      "environment": "Offshore",
      "description": "Grey prodelta shale"
    },
    {
      "thickness": 4,
      "lithology": "shale/siltstone",
      "beds": 8,
      "grain": "silt",
      "structures": [
        "bioturbation",
        "lenticular"
      ],
      "facies": "Distal front",
      "environment": "Delta front",
      "description": "Heterolithic shale and siltstone"
    },
    {
      "thickness": 5,
      "lithology": "sandstone",
      "grain": "very_fine",
      "grain_top": "medium",
      "structures": [
        "hummocky",
        "wave_ripples"
      ],
      "facies": "Proximal front",
      "environment": "Delta front",
      "description": "Coarsening-up sandstone with hummocks"
    },
    {
      "thickness": 3,
      "lithology": "sandstone",
      "grain": "medium",
      "grain_top": "coarse",
      "structures": [
        "trough_cross_bedding"
      ],
      "base_contact": "erosional",
      "facies": "Distributary channel",
      "environment": "Delta plain",
      "description": "Channel sandstone"
    },
    {
      "thickness": 1,
      "lithology": "coal",
      "facies": "Swamp",
      "environment": "Delta plain",
      "description": "Coal, flooding surface on top"
    },
    {
      "thickness": 5,
      "lithology": "shale",
      "grain": "clay",
      "fossils": [
        "ammonite"
      ],
      "facies": "Prodelta",
      "environment": "Offshore",
      "base_contact": "sharp",
      "description": "Marine shale above the flooding surface"
    },
    {
      "thickness": 6,
      "lithology": "siltstone",
      "grain": "silt",
      "grain_top": "fine",
      "structures": [
        "bioturbation",
        "flaser"
      ],
      "facies": "Distal front",
      "environment": "Delta front",
      "description": "Silty to sandy heterolithics"
    }
  ],
  "curves": [
    {
      "name": "GR",
      "unit": "API",
      "fill": true,
      "reverse": false,
      "points": [
        [
          0,
          110
        ],
        [
          3,
          115
        ],
        [
          6,
          105
        ],
        [
          8,
          95
        ],
        [
          10,
          85
        ],
        [
          12,
          65
        ],
        [
          14,
          50
        ],
        [
          16,
          40
        ],
        [
          18,
          35
        ],
        [
          19,
          30
        ],
        [
          20,
          120
        ],
        [
          22,
          118
        ],
        [
          24,
          110
        ],
        [
          26,
          90
        ],
        [
          28,
          75
        ],
        [
          30,
          68
        ]
      ]
    }
  ],
  "trends": [
    {
      "base": 0,
      "top": 19,
      "kind": "coarsening",
      "label": "Parasequence 1"
    },
    {
      "base": 20,
      "top": 30,
      "kind": "coarsening",
      "label": "Parasequence 2"
    },
    {
      "base": 0,
      "top": 20,
      "kind": "shallowing"
    }
  ],
  "marks": [
    {
      "height": 20,
      "label": "Flooding surface",
      "kind": "key_bed"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 30.0,
  "unit": "m",
  "beds": 7,
  "scale": "0.533 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 30.0,
  "lithologies": {
    "shale": {
      "thickness": 13.0,
      "percent_of_section": 43.3
    },
    "siltstone": {
      "thickness": 8.0,
      "percent_of_section": 26.7
    },
    "sandstone": {
      "thickness": 8.0,
      "percent_of_section": 26.7
    },
    "coal": {
      "thickness": 1.0,
      "percent_of_section": 3.3
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 6.0,
      "thickness": 6.0,
      "lithology": "shale",
      "grain": "clay"
    },
    {
      "bed": 2,
      "base": 6.0,
      "top": 10.0,
      "thickness": 4.0,
      "lithology": "shale",
      "secondary": "siltstone (interbedded)",
      "grain": "silt"
    },
    {
      "bed": 3,
      "base": 10.0,
      "top": 15.0,
      "thickness": 5.0,
      "lithology": "sandstone",
      "grain": "very_fine to medium",
      "grading": "coarsening upward"
    },
    {
      "bed": 4,
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0,
      "lithology": "sandstone",
      "grain": "medium to coarse",
      "grading": "coarsening upward",
      "base_contact": "erosional"
    },
    {
      "bed": 5,
      "base": 18.0,
      "top": 19.0,
      "thickness": 1.0,
      "lithology": "coal"
    },
    {
      "bed": 6,
      "base": 19.0,
      "top": 24.0,
      "thickness": 5.0,
      "lithology": "shale",
      "grain": "clay",
      "base_contact": "sharp"
    },
    {
      "bed": 7,
      "base": 24.0,
      "top": 30.0,
      "thickness": 6.0,
      "lithology": "siltstone",
      "grain": "silt to fine",
      "grading": "coarsening upward"
    }
  ],
  "sand_percent_of_clastics": 27.6,
  "sand_to_shale_ratio": 0.381,
  "surfaces": [
    {
      "height": 15.0,
      "contact": "erosional",
      "above_bed": 3
    }
  ],
  "graded_beds": [
    {
      "bed": 3,
      "trend": "coarsening upward"
    },
    {
      "bed": 4,
      "trend": "coarsening upward"
    },
    {
      "bed": 7,
      "trend": "coarsening upward"
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        1,
        4
      ],
      "base": 0.0,
      "top": 18.0,
      "trend": "coarsening upward"
    }
  ],
  "facies": [
    {
      "name": "Prodelta",
      "base": 0.0,
      "top": 6.0,
      "thickness": 6.0
    },
    {
      "name": "Distal front",
      "base": 6.0,
      "top": 10.0,
      "thickness": 4.0
    },
    {
      "name": "Proximal front",
      "base": 10.0,
      "top": 15.0,
      "thickness": 5.0
    },
    {
      "name": "Distributary channel",
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0
    },
    {
      "name": "Swamp",
      "base": 18.0,
      "top": 19.0,
      "thickness": 1.0
    },
    {
      "name": "Prodelta",
      "base": 19.0,
      "top": 24.0,
      "thickness": 5.0
    },
    {
      "name": "Distal front",
      "base": 24.0,
      "top": 30.0,
      "thickness": 6.0
    }
  ],
  "environments": [
    {
      "name": "Offshore",
      "base": 0.0,
      "top": 6.0,
      "thickness": 6.0
    },
    {
      "name": "Delta front",
      "base": 6.0,
      "top": 15.0,
      "thickness": 9.0
    },
    {
      "name": "Delta plain",
      "base": 15.0,
      "top": 19.0,
      "thickness": 4.0
    },
    {
      "name": "Offshore",
      "base": 19.0,
      "top": 24.0,
      "thickness": 5.0
    },
    {
      "name": "Delta front",
      "base": 24.0,
      "top": 30.0,
      "thickness": 6.0
    }
  ],
  "marks": [
    {
      "height": 20.0,
      "kind": "key_bed",
      "label": "Flooding surface"
    }
  ]
}
```

</details>

<a id="stratigraphic_log-field-log-unconformities"></a>
### Field log unconformities

![stratigraphic_log / field_log_unconformities](stratigraphic_log/field_log_unconformities.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Field log, Mungo River section",
  "location": "Douala Basin, Cameroon (teaching example)",
  "layers": [
    {
      "thickness": 4,
      "lithology": "granite",
      "description": "Weathered granite basement",
      "system": "Precambrian"
    },
    {
      "hiatus": "Paleozoic to Lower Cretaceous missing"
    },
    {
      "thickness": 6,
      "lithology": "conglomerate",
      "grain": "pebble",
      "grain_top": "coarse",
      "base_contact": "unconformity",
      "structures": [
        "imbrication",
        "trough_cross_bedding"
      ],
      "description": "Polygenic conglomerate, rounded quartz pebbles, fining up into coarse sandstone",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "stage": "Albian",
      "formation": "Mundeck",
      "color": "reddish"
    },
    {
      "thickness": 5,
      "lithology": "sandstone",
      "grain": "medium",
      "structures": [
        "cross_bedding",
        "current_ripples"
      ],
      "fossils": [
        "wood"
      ],
      "description": "Cross-bedded medium sandstone with plant debris",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "stage": "Albian",
      "formation": "Mundeck"
    },
    {
      "thickness": 3,
      "lithology": "sandstone/shale",
      "grain": "fine",
      "beds": 6,
      "description": "Fine sandstone and shale alternations",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Cenomanian",
      "formation": "Logbaba",
      "base_contact": "erosional"
    },
    {
      "thickness": 4,
      "lithology": "shale",
      "grain": "clay",
      "fossils": [
        "ammonite",
        "bivalve"
      ],
      "structures": [
        "planar_lamination"
      ],
      "description": "Dark laminated shale with ammonites",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba"
    },
    {
      "thickness": 2.5,
      "lithology": "limestone+shale",
      "grain": "wackestone",
      "fossils": [
        "foraminifera"
      ],
      "description": "Argillaceous limestone",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba",
      "base_contact": "gradational"
    },
    {
      "thickness": 1,
      "lithology": "coal",
      "description": "Coal seam",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba"
    },
    {
      "thickness": 5,
      "lithology": "marl",
      "grain": "clay",
      "structures": [
        "bioturbation"
      ],
      "description": "Grey marl, bioturbated",
      "system": "Paleogene",
      "series": "Paleocene",
      "formation": "N'Kapa",
      "base_contact": "unconformity"
    }
  ],
  "marks": [
    {
      "height": 12,
      "label": "MG-1"
    },
    {
      "height": 20.5,
      "label": "MG-2",
      "kind": "fossil_bed"
    }
  ],
  "trends": [
    {
      "base": 4,
      "top": 15,
      "kind": "fining"
    },
    {
      "base": 15,
      "top": 24.5,
      "kind": "transgressive"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 30.5,
  "unit": "m",
  "beds": 8,
  "scale": "0.525 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 30.5,
  "lithologies": {
    "sandstone": {
      "thickness": 6.5,
      "percent_of_section": 21.3
    },
    "shale": {
      "thickness": 6.25,
      "percent_of_section": 20.5
    },
    "conglomerate": {
      "thickness": 6.0,
      "percent_of_section": 19.7
    },
    "marl": {
      "thickness": 5.0,
      "percent_of_section": 16.4
    },
    "granite": {
      "thickness": 4.0,
      "percent_of_section": 13.1
    },
    "limestone": {
      "thickness": 1.75,
      "percent_of_section": 5.7
    },
    "coal": {
      "thickness": 1.0,
      "percent_of_section": 3.3
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 4.0,
      "thickness": 4.0,
      "lithology": "granite"
    },
    {
      "bed": 2,
      "base": 4.0,
      "top": 10.0,
      "thickness": 6.0,
      "lithology": "conglomerate",
      "grain": "pebble to coarse",
      "grading": "fining upward",
      "base_contact": "unconformity"
    },
    {
      "bed": 3,
      "base": 10.0,
      "top": 15.0,
      "thickness": 5.0,
      "lithology": "sandstone",
      "grain": "medium"
    },
    {
      "bed": 4,
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0,
      "lithology": "sandstone",
      "secondary": "shale (interbedded)",
      "grain": "fine",
      "base_contact": "erosional"
    },
    {
      "bed": 5,
      "base": 18.0,
      "top": 22.0,
      "thickness": 4.0,
      "lithology": "shale",
      "grain": "clay"
    },
    {
      "bed": 6,
      "base": 22.0,
      "top": 24.5,
      "thickness": 2.5,
      "lithology": "limestone",
      "secondary": "shale (mixed)",
      "grain": "wackestone",
      "base_contact": "gradational"
    },
    {
      "bed": 7,
      "base": 24.5,
      "top": 25.5,
      "thickness": 1.0,
      "lithology": "coal"
    },
    {
      "bed": 8,
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0,
      "lithology": "marl",
      "grain": "clay",
      "base_contact": "unconformity"
    }
  ],
  "sand_percent_of_clastics": 66.7,
  "sand_to_shale_ratio": 2.0,
  "carbonate_percent": 22.1,
  "surfaces": [
    {
      "height": 4.0,
      "contact": "unconformity",
      "above_bed": 1
    },
    {
      "height": 15.0,
      "contact": "erosional",
      "above_bed": 3
    },
    {
      "height": 25.5,
      "contact": "unconformity",
      "above_bed": 7
    }
  ],
  "hiatuses": [
    {
      "height": 4.0,
      "between_beds": [
        1,
        2
      ],
      "label": "Paleozoic to Lower Cretaceous missing"
    }
  ],
  "graded_beds": [
    {
      "bed": 2,
      "trend": "fining upward"
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        1,
        5
      ],
      "base": 0.0,
      "top": 22.0,
      "trend": "fining upward"
    }
  ],
  "systems": [
    {
      "name": "Precambrian",
      "base": 0.0,
      "top": 4.0,
      "thickness": 4.0
    },
    {
      "name": "Cretaceous",
      "base": 4.0,
      "top": 25.5,
      "thickness": 21.5
    },
    {
      "name": "Paleogene",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "series": [
    {
      "name": "Lower Cretaceous",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Upper Cretaceous",
      "base": 15.0,
      "top": 25.5,
      "thickness": 10.5
    },
    {
      "name": "Paleocene",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "stages": [
    {
      "name": "Albian",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Cenomanian",
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0
    },
    {
      "name": "Turonian",
      "base": 18.0,
      "top": 25.5,
      "thickness": 7.5
    }
  ],
  "formations": [
    {
      "name": "Mundeck",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Logbaba",
      "base": 15.0,
      "top": 25.5,
      "thickness": 10.5
    },
    {
      "name": "N'Kapa",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "marks": [
    {
      "height": 12.0,
      "kind": "sample",
      "label": "MG-1"
    },
    {
      "height": 20.5,
      "kind": "fossil_bed",
      "label": "MG-2"
    }
  ]
}
```

</details>

<a id="stratigraphic_log-fluvial-fining-upward"></a>
### Fluvial fining upward

![stratigraphic_log / fluvial_fining_upward](stratigraphic_log/fluvial_fining_upward.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Fluvial channel cycles",
  "location": "Braided to meandering river (synthetic data)",
  "unit": "m",
  "layers": [
    {
      "thickness": 1.2,
      "lithology": "conglomerate",
      "grain": "pebble",
      "grain_top": "granule",
      "base_contact": "erosional",
      "structures": [
        "imbrication",
        "mud_clasts"
      ],
      "description": "Channel lag, quartz pebbles and mud clasts",
      "name": "1"
    },
    {
      "thickness": 2.0,
      "lithology": "sandstone",
      "grain": "coarse",
      "grain_top": "medium",
      "structures": [
        "trough_cross_bedding"
      ],
      "description": "Trough cross-bedded sandstone",
      "name": "2"
    },
    {
      "thickness": 1.3,
      "lithology": "sandstone",
      "grain": "fine",
      "grain_top": "very_fine",
      "structures": [
        "current_ripples",
        "climbing_ripples"
      ],
      "description": "Rippled fine sandstone, point-bar top",
      "name": "3"
    },
    {
      "thickness": 2.5,
      "lithology": "mudstone",
      "grain": "clay",
      "structures": [
        "rootlets",
        "mud_cracks"
      ],
      "fossils": [
        "leaf"
      ],
      "description": "Red floodplain mudstone with roots",
      "name": "4"
    },
    {
      "thickness": 0.8,
      "lithology": "conglomerate",
      "grain": "granule",
      "base_contact": "erosional",
      "structures": [
        "mud_clasts"
      ],
      "description": "Second channel lag",
      "name": "5"
    },
    {
      "thickness": 1.8,
      "lithology": "sandstone",
      "grain": "medium",
      "grain_top": "fine",
      "structures": [
        "cross_bedding",
        "planar_lamination"
      ],
      "description": "Cross-bedded sandstone",
      "name": "6"
    },
    {
      "thickness": 1.0,
      "lithology": "siltstone/mudstone",
      "beds": 5,
      "grain": "silt",
      "structures": [
        "wavy_bedding"
      ],
      "description": "Levee silts and muds",
      "name": "7"
    },
    {
      "thickness": 2.2,
      "lithology": "mudstone",
      "secondary": "coal",
      "mix": "lenses",
      "ratio": 0.2,
      "grain": "clay",
      "fossils": [
        "plant"
      ],
      "structures": [
        "rootlets"
      ],
      "description": "Swamp mudstone with coaly lenses",
      "name": "8"
    }
  ],
  "trends": [
    {
      "base": 0,
      "top": 7,
      "kind": "fining",
      "label": "Cycle 1"
    },
    {
      "base": 7,
      "top": 12.8,
      "kind": "fining",
      "label": "Cycle 2"
    }
  ],
  "marks": [
    {
      "height": 2.1,
      "label": "palaeocurrent 045",
      "kind": "note"
    },
    {
      "height": 9.5,
      "label": "S-4",
      "kind": "sample"
    }
  ],
  "show": {
    "thickness": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 12.8,
  "unit": "m",
  "beds": 8,
  "scale": "1.25 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 12.8,
  "lithologies": {
    "mudstone": {
      "thickness": 5.2,
      "percent_of_section": 40.6
    },
    "sandstone": {
      "thickness": 5.1,
      "percent_of_section": 39.8
    },
    "conglomerate": {
      "thickness": 2.0,
      "percent_of_section": 15.6
    },
    "siltstone": {
      "thickness": 0.5,
      "percent_of_section": 3.9
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 1.2,
      "thickness": 1.2,
      "lithology": "conglomerate",
      "grain": "pebble to granule",
      "grading": "fining upward",
      "base_contact": "erosional",
      "name": "1"
    },
    {
      "bed": 2,
      "base": 1.2,
      "top": 3.2,
      "thickness": 2.0,
      "lithology": "sandstone",
      "grain": "coarse to medium",
      "grading": "fining upward",
      "name": "2"
    },
    {
      "bed": 3,
      "base": 3.2,
      "top": 4.5,
      "thickness": 1.3,
      "lithology": "sandstone",
      "grain": "fine to very_fine",
      "grading": "fining upward",
      "name": "3"
    },
    {
      "bed": 4,
      "base": 4.5,
      "top": 7.0,
      "thickness": 2.5,
      "lithology": "mudstone",
      "grain": "clay",
      "name": "4"
    },
    {
      "bed": 5,
      "base": 7.0,
      "top": 7.8,
      "thickness": 0.8,
      "lithology": "conglomerate",
      "grain": "granule",
      "base_contact": "erosional",
      "name": "5"
    },
    {
      "bed": 6,
      "base": 7.8,
      "top": 9.6,
      "thickness": 1.8,
      "lithology": "sandstone",
      "grain": "medium to fine",
      "grading": "fining upward",
      "name": "6"
    },
    {
      "bed": 7,
      "base": 9.6,
      "top": 10.6,
      "thickness": 1.0,
      "lithology": "siltstone",
      "secondary": "mudstone (interbedded)",
      "grain": "silt",
      "name": "7"
    },
    {
      "bed": 8,
      "base": 10.6,
      "top": 12.8,
      "thickness": 2.2,
      "lithology": "mudstone",
      "secondary": "coal (lenses)",
      "grain": "clay",
      "name": "8"
    }
  ],
  "sand_percent_of_clastics": 55.5,
  "sand_to_shale_ratio": 1.246,
  "surfaces": [
    {
      "height": 0.0,
      "contact": "erosional",
      "above_bed": 0
    },
    {
      "height": 7.0,
      "contact": "erosional",
      "above_bed": 4
    }
  ],
  "graded_beds": [
    {
      "bed": 1,
      "trend": "fining upward"
    },
    {
      "bed": 2,
      "trend": "fining upward"
    },
    {
      "bed": 3,
      "trend": "fining upward"
    },
    {
      "bed": 6,
      "trend": "fining upward"
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        1,
        4
      ],
      "base": 0.0,
      "top": 7.0,
      "trend": "fining upward"
    },
    {
      "beds": [
        5,
        8
      ],
      "base": 7.0,
      "top": 12.8,
      "trend": "fining upward"
    }
  ],
  "marks": [
    {
      "height": 2.1,
      "kind": "note",
      "label": "palaeocurrent 045"
    },
    {
      "height": 9.5,
      "kind": "sample",
      "label": "S-4"
    }
  ]
}
```

</details>

<a id="stratigraphic_log-lithology-catalogue-french"></a>
### Lithology catalogue french

![stratigraphic_log / lithology_catalogue_french](stratigraphic_log/lithology_catalogue_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Lithology patterns",
  "layers": [
    {
      "thickness": 1,
      "lithology": "claystone",
      "description": "claystone"
    },
    {
      "thickness": 1,
      "lithology": "shale",
      "description": "shale"
    },
    {
      "thickness": 1,
      "lithology": "mudstone",
      "description": "mudstone"
    },
    {
      "thickness": 1,
      "lithology": "siltstone",
      "description": "siltstone"
    },
    {
      "thickness": 1,
      "lithology": "sandstone",
      "description": "sandstone"
    },
    {
      "thickness": 1,
      "lithology": "conglomerate",
      "description": "conglomerate"
    },
    {
      "thickness": 1,
      "lithology": "breccia",
      "description": "breccia"
    },
    {
      "thickness": 1,
      "lithology": "arkose",
      "description": "arkose"
    },
    {
      "thickness": 1,
      "lithology": "greywacke",
      "description": "greywacke"
    },
    {
      "thickness": 1,
      "lithology": "clay",
      "description": "clay"
    },
    {
      "thickness": 1,
      "lithology": "silt",
      "description": "silt"
    },
    {
      "thickness": 1,
      "lithology": "sand",
      "description": "sand"
    },
    {
      "thickness": 1,
      "lithology": "gravel",
      "description": "gravel"
    },
    {
      "thickness": 1,
      "lithology": "soil",
      "description": "soil"
    },
    {
      "thickness": 1,
      "lithology": "laterite",
      "description": "laterite"
    },
    {
      "thickness": 1,
      "lithology": "till",
      "description": "till"
    },
    {
      "thickness": 1,
      "lithology": "limestone",
      "description": "limestone"
    },
    {
      "thickness": 1,
      "lithology": "chalk",
      "description": "chalk"
    },
    {
      "thickness": 1,
      "lithology": "dolomite",
      "description": "dolomite"
    },
    {
      "thickness": 1,
      "lithology": "marl",
      "description": "marl"
    },
    {
      "thickness": 1,
      "lithology": "oolitic_limestone",
      "description": "oolitic limestone"
    },
    {
      "thickness": 1,
      "lithology": "bioclastic_limestone",
      "description": "bioclastic limestone"
    },
    {
      "thickness": 1,
      "lithology": "reef_limestone",
      "description": "reef limestone"
    },
    {
      "thickness": 1,
      "lithology": "travertine",
      "description": "travertine"
    },
    {
      "thickness": 1,
      "lithology": "gypsum",
      "description": "gypsum"
    },
    {
      "thickness": 1,
      "lithology": "anhydrite",
      "description": "anhydrite"
    },
    {
      "thickness": 1,
      "lithology": "halite",
      "description": "halite"
    },
    {
      "thickness": 1,
      "lithology": "chert",
      "description": "chert"
    },
    {
      "thickness": 1,
      "lithology": "ironstone",
      "description": "ironstone"
    },
    {
      "thickness": 1,
      "lithology": "phosphorite",
      "description": "phosphorite"
    },
    {
      "thickness": 1,
      "lithology": "coal",
      "description": "coal"
    },
    {
      "thickness": 1,
      "lithology": "lignite",
      "description": "lignite"
    },
    {
      "thickness": 1,
      "lithology": "black_shale",
      "description": "black shale"
    },
    {
      "thickness": 1,
      "lithology": "tuff",
      "description": "tuff"
    },
    {
      "thickness": 1,
      "lithology": "basalt",
      "description": "basalt"
    },
    {
      "thickness": 1,
      "lithology": "andesite",
      "description": "andesite"
    },
    {
      "thickness": 1,
      "lithology": "rhyolite",
      "description": "rhyolite"
    },
    {
      "thickness": 1,
      "lithology": "volcanic_breccia",
      "description": "volcanic breccia"
    },
    {
      "thickness": 1,
      "lithology": "granite",
      "description": "granite"
    },
    {
      "thickness": 1,
      "lithology": "gabbro",
      "description": "gabbro"
    },
    {
      "thickness": 1,
      "lithology": "diorite",
      "description": "diorite"
    },
    {
      "thickness": 1,
      "lithology": "schist",
      "description": "schist"
    },
    {
      "thickness": 1,
      "lithology": "gneiss",
      "description": "gneiss"
    },
    {
      "thickness": 1,
      "lithology": "quartzite",
      "description": "quartzite"
    },
    {
      "thickness": 1,
      "lithology": "marble",
      "description": "marble"
    },
    {
      "thickness": 1,
      "lithology": "slate",
      "description": "slate"
    },
    {
      "thickness": 1,
      "lithology": "basement",
      "description": "basement"
    },
    {
      "thickness": 1,
      "lithology": "covered",
      "description": "covered"
    }
  ],
  "grain_scale": "none",
  "column_width": 2.5,
  "height": 34,
  "show": {
    "legend": false
  },
  "symbols": "french",
  "language": "fr"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 48.0,
  "unit": "m",
  "beds": 48,
  "scale": "0.708 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 48.0,
  "lithologies": {
    "claystone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "shale": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "mudstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "siltstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "sandstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "conglomerate": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "breccia": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "arkose": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "greywacke": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "clay": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "silt": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "sand": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gravel": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "soil": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "laterite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "till": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "chalk": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "dolomite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "marl": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "oolitic_limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "bioclastic_limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "reef_limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "travertine": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gypsum": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "anhydrite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "halite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "chert": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "ironstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "phosphorite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "coal": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "lignite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "black_shale": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "tuff": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "basalt": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "andesite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "rhyolite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "volcanic_breccia": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "granite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gabbro": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "diorite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "schist": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gneiss": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "quartzite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "marble": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "slate": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "basement": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "covered": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 1.0,
      "thickness": 1.0,
      "lithology": "claystone"
    },
    {
      "bed": 2,
      "base": 1.0,
      "top": 2.0,
      "thickness": 1.0,
      "lithology": "shale"
    },
    {
      "bed": 3,
      "base": 2.0,
      "top": 3.0,
      "thickness": 1.0,
      "lithology": "mudstone"
    },
    {
      "bed": 4,
      "base": 3.0,
      "top": 4.0,
      "thickness": 1.0,
      "lithology": "siltstone"
    },
    {
      "bed": 5,
      "base": 4.0,
      "top": 5.0,
      "thickness": 1.0,
      "lithology": "sandstone"
    },
    {
      "bed": 6,
      "base": 5.0,
      "top": 6.0,
      "thickness": 1.0,
      "lithology": "conglomerate"
    },
    {
      "bed": 7,
      "base": 6.0,
      "top": 7.0,
      "thickness": 1.0,
      "lithology": "breccia"
    },
    {
      "bed": 8,
      "base": 7.0,
      "top": 8.0,
      "thickness": 1.0,
      "lithology": "arkose"
    },
    {
      "bed": 9,
      "base": 8.0,
      "top": 9.0,
      "thickness": 1.0,
      "lithology": "greywacke"
    },
    {
      "bed": 10,
      "base": 9.0,
      "top": 10.0,
      "thickness": 1.0,
      "lithology": "clay"
    },
    {
      "bed": 11,
      "base": 10.0,
      "top": 11.0,
      "thickness": 1.0,
      "lithology": "silt"
    },
    {
      "bed": 12,
      "base": 11.0,
      "top": 12.0,
      "thickness": 1.0,
      "lithology": "sand"
    },
    {
      "bed": 13,
      "base": 12.0,
      "top": 13.0,
      "thickness": 1.0,
      "lithology": "gravel"
    },
    {
      "bed": 14,
      "base": 13.0,
      "top": 14.0,
      "thickness": 1.0,
      "lithology": "soil"
    },
    {
      "bed": 15,
      "base": 14.0,
      "top": 15.0,
      "thickness": 1.0,
      "lithology": "laterite"
    },
    {
      "bed": 16,
      "base": 15.0,
      "top": 16.0,
      "thickness": 1.0,
      "lithology": "till"
    },
    {
      "bed": 17,
      "base": 16.0,
      "top": 17.0,
      "thickness": 1.0,
      "lithology": "limestone"
    },
    {
      "bed": 18,
      "base": 17.0,
      "top": 18.0,
      "thickness": 1.0,
      "lithology": "chalk"
    },
    {
      "bed": 19,
      "base": 18.0,
      "top": 19.0,
      "thickness": 1.0,
      "lithology": "dolomite"
    },
    {
      "bed": 20,
      "base": 19.0,
      "top": 20.0,
      "thickness": 1.0,
      "lithology": "marl"
    },
    {
      "bed": 21,
      "base": 20.0,
      "top": 21.0,
      "thickness": 1.0,
      "lithology": "oolitic_limestone"
    },
    {
      "bed": 22,
      "base": 21.0,
      "top": 22.0,
      "thickness": 1.0,
      "lithology": "bioclastic_limestone"
    },
    {
      "bed": 23,
      "base": 22.0,
      "top": 23.0,
      "thickness": 1.0,
      "lithology": "reef_limestone"
    },
    {
      "bed": 24,
      "base": 23.0,
      "top": 24.0,
      "thickness": 1.0,
      "lithology": "travertine"
    },
    {
      "bed": 25,
      "base": 24.0,
      "top": 25.0,
      "thickness": 1.0,
      "lithology": "gypsum"
    },
    {
      "bed": 26,
      "base": 25.0,
      "top": 26.0,
      "thickness": 1.0,
      "lithology": "anhydrite"
    },
    {
      "bed": 27,
      "base": 26.0,
      "top": 27.0,
      "thickness": 1.0,
      "lithology": "halite"
    },
    {
      "bed": 28,
      "base": 27.0,
      "top": 28.0,
      "thickness": 1.0,
      "lithology": "chert"
    },
    {
      "bed": 29,
      "base": 28.0,
      "top": 29.0,
      "thickness": 1.0,
      "lithology": "ironstone"
    },
    {
      "bed": 30,
      "base": 29.0,
      "top": 30.0,
      "thickness": 1.0,
      "lithology": "phosphorite"
    },
    {
      "bed": 31,
      "base": 30.0,
      "top": 31.0,
      "thickness": 1.0,
      "lithology": "coal"
    },
    {
      "bed": 32,
      "base": 31.0,
      "top": 32.0,
      "thickness": 1.0,
      "lithology": "lignite"
    },
    {
      "bed": 33,
      "base": 32.0,
      "top": 33.0,
      "thickness": 1.0,
      "lithology": "black_shale"
    },
    {
      "bed": 34,
      "base": 33.0,
      "top": 34.0,
      "thickness": 1.0,
      "lithology": "tuff"
    },
    {
      "bed": 35,
      "base": 34.0,
      "top": 35.0,
      "thickness": 1.0,
      "lithology": "basalt"
    },
    {
      "bed": 36,
      "base": 35.0,
      "top": 36.0,
      "thickness": 1.0,
      "lithology": "andesite"
    },
    {
      "bed": 37,
      "base": 36.0,
      "top": 37.0,
      "thickness": 1.0,
      "lithology": "rhyolite"
    },
    {
      "bed": 38,
      "base": 37.0,
      "top": 38.0,
      "thickness": 1.0,
      "lithology": "volcanic_breccia"
    },
    {
      "bed": 39,
      "base": 38.0,
      "top": 39.0,
      "thickness": 1.0,
      "lithology": "granite"
    },
    {
      "bed": 40,
      "base": 39.0,
      "top": 40.0,
      "thickness": 1.0,
      "lithology": "gabbro"
    },
    {
      "bed": 41,
      "base": 40.0,
      "top": 41.0,
      "thickness": 1.0,
      "lithology": "diorite"
    },
    {
      "bed": 42,
      "base": 41.0,
      "top": 42.0,
      "thickness": 1.0,
      "lithology": "schist"
    },
    {
      "bed": 43,
      "base": 42.0,
      "top": 43.0,
      "thickness": 1.0,
      "lithology": "gneiss"
    },
    {
      "bed": 44,
      "base": 43.0,
      "top": 44.0,
      "thickness": 1.0,
      "lithology": "quartzite"
    },
    {
      "bed": 45,
      "base": 44.0,
      "top": 45.0,
      "thickness": 1.0,
      "lithology": "marble"
    },
    {
      "bed": 46,
      "base": 45.0,
      "top": 46.0,
      "thickness": 1.0,
      "lithology": "slate"
    },
    {
      "bed": 47,
      "base": 46.0,
      "top": 47.0,
      "thickness": 1.0,
      "lithology": "basement"
    },
    {
      "bed": 48,
      "base": 47.0,
      "top": 48.0,
      "thickness": 1.0,
      "lithology": "covered"
    }
  ],
  "covered_thickness": 1.0,
  "exposed_percent": 97.9,
  "sand_percent_of_clastics": 50.0,
  "sand_to_shale_ratio": 1.0,
  "carbonate_percent": 16.7,
  "grain_size_sequences": [
    {
      "beds": [
        2,
        6
      ],
      "base": 1.0,
      "top": 6.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        7,
        10
      ],
      "base": 6.0,
      "top": 10.0,
      "trend": "fining upward"
    },
    {
      "beds": [
        10,
        13
      ],
      "base": 9.0,
      "top": 13.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        14,
        16
      ],
      "base": 13.0,
      "top": 16.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        16,
        18
      ],
      "base": 15.0,
      "top": 18.0,
      "trend": "fining upward"
    },
    {
      "beds": [
        23,
        25
      ],
      "base": 22.0,
      "top": 25.0,
      "trend": "fining upward"
    },
    {
      "beds": [
        33,
        35
      ],
      "base": 32.0,
      "top": 35.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        37,
        39
      ],
      "base": 36.0,
      "top": 39.0,
      "trend": "coarsening upward"
    }
  ]
}
```

</details>

<a id="stratigraphic_log-lithology-catalogue-usgs"></a>
### Lithology catalogue usgs

![stratigraphic_log / lithology_catalogue_usgs](stratigraphic_log/lithology_catalogue_usgs.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Lithology patterns (USGS)",
  "layers": [
    {
      "thickness": 1,
      "lithology": "claystone",
      "description": "claystone"
    },
    {
      "thickness": 1,
      "lithology": "shale",
      "description": "shale"
    },
    {
      "thickness": 1,
      "lithology": "mudstone",
      "description": "mudstone"
    },
    {
      "thickness": 1,
      "lithology": "siltstone",
      "description": "siltstone"
    },
    {
      "thickness": 1,
      "lithology": "sandstone",
      "description": "sandstone"
    },
    {
      "thickness": 1,
      "lithology": "conglomerate",
      "description": "conglomerate"
    },
    {
      "thickness": 1,
      "lithology": "breccia",
      "description": "breccia"
    },
    {
      "thickness": 1,
      "lithology": "arkose",
      "description": "arkose"
    },
    {
      "thickness": 1,
      "lithology": "greywacke",
      "description": "greywacke"
    },
    {
      "thickness": 1,
      "lithology": "clay",
      "description": "clay"
    },
    {
      "thickness": 1,
      "lithology": "silt",
      "description": "silt"
    },
    {
      "thickness": 1,
      "lithology": "sand",
      "description": "sand"
    },
    {
      "thickness": 1,
      "lithology": "gravel",
      "description": "gravel"
    },
    {
      "thickness": 1,
      "lithology": "soil",
      "description": "soil"
    },
    {
      "thickness": 1,
      "lithology": "laterite",
      "description": "laterite"
    },
    {
      "thickness": 1,
      "lithology": "till",
      "description": "till"
    },
    {
      "thickness": 1,
      "lithology": "limestone",
      "description": "limestone"
    },
    {
      "thickness": 1,
      "lithology": "chalk",
      "description": "chalk"
    },
    {
      "thickness": 1,
      "lithology": "dolomite",
      "description": "dolomite"
    },
    {
      "thickness": 1,
      "lithology": "marl",
      "description": "marl"
    },
    {
      "thickness": 1,
      "lithology": "oolitic_limestone",
      "description": "oolitic limestone"
    },
    {
      "thickness": 1,
      "lithology": "bioclastic_limestone",
      "description": "bioclastic limestone"
    },
    {
      "thickness": 1,
      "lithology": "reef_limestone",
      "description": "reef limestone"
    },
    {
      "thickness": 1,
      "lithology": "travertine",
      "description": "travertine"
    },
    {
      "thickness": 1,
      "lithology": "gypsum",
      "description": "gypsum"
    },
    {
      "thickness": 1,
      "lithology": "anhydrite",
      "description": "anhydrite"
    },
    {
      "thickness": 1,
      "lithology": "halite",
      "description": "halite"
    },
    {
      "thickness": 1,
      "lithology": "chert",
      "description": "chert"
    },
    {
      "thickness": 1,
      "lithology": "ironstone",
      "description": "ironstone"
    },
    {
      "thickness": 1,
      "lithology": "phosphorite",
      "description": "phosphorite"
    },
    {
      "thickness": 1,
      "lithology": "coal",
      "description": "coal"
    },
    {
      "thickness": 1,
      "lithology": "lignite",
      "description": "lignite"
    },
    {
      "thickness": 1,
      "lithology": "black_shale",
      "description": "black shale"
    },
    {
      "thickness": 1,
      "lithology": "tuff",
      "description": "tuff"
    },
    {
      "thickness": 1,
      "lithology": "basalt",
      "description": "basalt"
    },
    {
      "thickness": 1,
      "lithology": "andesite",
      "description": "andesite"
    },
    {
      "thickness": 1,
      "lithology": "rhyolite",
      "description": "rhyolite"
    },
    {
      "thickness": 1,
      "lithology": "volcanic_breccia",
      "description": "volcanic breccia"
    },
    {
      "thickness": 1,
      "lithology": "granite",
      "description": "granite"
    },
    {
      "thickness": 1,
      "lithology": "gabbro",
      "description": "gabbro"
    },
    {
      "thickness": 1,
      "lithology": "diorite",
      "description": "diorite"
    },
    {
      "thickness": 1,
      "lithology": "schist",
      "description": "schist"
    },
    {
      "thickness": 1,
      "lithology": "gneiss",
      "description": "gneiss"
    },
    {
      "thickness": 1,
      "lithology": "quartzite",
      "description": "quartzite"
    },
    {
      "thickness": 1,
      "lithology": "marble",
      "description": "marble"
    },
    {
      "thickness": 1,
      "lithology": "slate",
      "description": "slate"
    },
    {
      "thickness": 1,
      "lithology": "basement",
      "description": "basement"
    },
    {
      "thickness": 1,
      "lithology": "covered",
      "description": "covered"
    }
  ],
  "grain_scale": "none",
  "column_width": 2.5,
  "height": 34,
  "show": {
    "legend": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 48.0,
  "unit": "m",
  "beds": 48,
  "scale": "0.708 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 48.0,
  "lithologies": {
    "claystone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "shale": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "mudstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "siltstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "sandstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "conglomerate": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "breccia": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "arkose": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "greywacke": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "clay": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "silt": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "sand": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gravel": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "soil": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "laterite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "till": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "chalk": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "dolomite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "marl": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "oolitic_limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "bioclastic_limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "reef_limestone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "travertine": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gypsum": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "anhydrite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "halite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "chert": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "ironstone": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "phosphorite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "coal": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "lignite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "black_shale": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "tuff": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "basalt": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "andesite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "rhyolite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "volcanic_breccia": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "granite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gabbro": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "diorite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "schist": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "gneiss": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "quartzite": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "marble": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "slate": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "basement": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    },
    "covered": {
      "thickness": 1.0,
      "percent_of_section": 2.1
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 1.0,
      "thickness": 1.0,
      "lithology": "claystone"
    },
    {
      "bed": 2,
      "base": 1.0,
      "top": 2.0,
      "thickness": 1.0,
      "lithology": "shale"
    },
    {
      "bed": 3,
      "base": 2.0,
      "top": 3.0,
      "thickness": 1.0,
      "lithology": "mudstone"
    },
    {
      "bed": 4,
      "base": 3.0,
      "top": 4.0,
      "thickness": 1.0,
      "lithology": "siltstone"
    },
    {
      "bed": 5,
      "base": 4.0,
      "top": 5.0,
      "thickness": 1.0,
      "lithology": "sandstone"
    },
    {
      "bed": 6,
      "base": 5.0,
      "top": 6.0,
      "thickness": 1.0,
      "lithology": "conglomerate"
    },
    {
      "bed": 7,
      "base": 6.0,
      "top": 7.0,
      "thickness": 1.0,
      "lithology": "breccia"
    },
    {
      "bed": 8,
      "base": 7.0,
      "top": 8.0,
      "thickness": 1.0,
      "lithology": "arkose"
    },
    {
      "bed": 9,
      "base": 8.0,
      "top": 9.0,
      "thickness": 1.0,
      "lithology": "greywacke"
    },
    {
      "bed": 10,
      "base": 9.0,
      "top": 10.0,
      "thickness": 1.0,
      "lithology": "clay"
    },
    {
      "bed": 11,
      "base": 10.0,
      "top": 11.0,
      "thickness": 1.0,
      "lithology": "silt"
    },
    {
      "bed": 12,
      "base": 11.0,
      "top": 12.0,
      "thickness": 1.0,
      "lithology": "sand"
    },
    {
      "bed": 13,
      "base": 12.0,
      "top": 13.0,
      "thickness": 1.0,
      "lithology": "gravel"
    },
    {
      "bed": 14,
      "base": 13.0,
      "top": 14.0,
      "thickness": 1.0,
      "lithology": "soil"
    },
    {
      "bed": 15,
      "base": 14.0,
      "top": 15.0,
      "thickness": 1.0,
      "lithology": "laterite"
    },
    {
      "bed": 16,
      "base": 15.0,
      "top": 16.0,
      "thickness": 1.0,
      "lithology": "till"
    },
    {
      "bed": 17,
      "base": 16.0,
      "top": 17.0,
      "thickness": 1.0,
      "lithology": "limestone"
    },
    {
      "bed": 18,
      "base": 17.0,
      "top": 18.0,
      "thickness": 1.0,
      "lithology": "chalk"
    },
    {
      "bed": 19,
      "base": 18.0,
      "top": 19.0,
      "thickness": 1.0,
      "lithology": "dolomite"
    },
    {
      "bed": 20,
      "base": 19.0,
      "top": 20.0,
      "thickness": 1.0,
      "lithology": "marl"
    },
    {
      "bed": 21,
      "base": 20.0,
      "top": 21.0,
      "thickness": 1.0,
      "lithology": "oolitic_limestone"
    },
    {
      "bed": 22,
      "base": 21.0,
      "top": 22.0,
      "thickness": 1.0,
      "lithology": "bioclastic_limestone"
    },
    {
      "bed": 23,
      "base": 22.0,
      "top": 23.0,
      "thickness": 1.0,
      "lithology": "reef_limestone"
    },
    {
      "bed": 24,
      "base": 23.0,
      "top": 24.0,
      "thickness": 1.0,
      "lithology": "travertine"
    },
    {
      "bed": 25,
      "base": 24.0,
      "top": 25.0,
      "thickness": 1.0,
      "lithology": "gypsum"
    },
    {
      "bed": 26,
      "base": 25.0,
      "top": 26.0,
      "thickness": 1.0,
      "lithology": "anhydrite"
    },
    {
      "bed": 27,
      "base": 26.0,
      "top": 27.0,
      "thickness": 1.0,
      "lithology": "halite"
    },
    {
      "bed": 28,
      "base": 27.0,
      "top": 28.0,
      "thickness": 1.0,
      "lithology": "chert"
    },
    {
      "bed": 29,
      "base": 28.0,
      "top": 29.0,
      "thickness": 1.0,
      "lithology": "ironstone"
    },
    {
      "bed": 30,
      "base": 29.0,
      "top": 30.0,
      "thickness": 1.0,
      "lithology": "phosphorite"
    },
    {
      "bed": 31,
      "base": 30.0,
      "top": 31.0,
      "thickness": 1.0,
      "lithology": "coal"
    },
    {
      "bed": 32,
      "base": 31.0,
      "top": 32.0,
      "thickness": 1.0,
      "lithology": "lignite"
    },
    {
      "bed": 33,
      "base": 32.0,
      "top": 33.0,
      "thickness": 1.0,
      "lithology": "black_shale"
    },
    {
      "bed": 34,
      "base": 33.0,
      "top": 34.0,
      "thickness": 1.0,
      "lithology": "tuff"
    },
    {
      "bed": 35,
      "base": 34.0,
      "top": 35.0,
      "thickness": 1.0,
      "lithology": "basalt"
    },
    {
      "bed": 36,
      "base": 35.0,
      "top": 36.0,
      "thickness": 1.0,
      "lithology": "andesite"
    },
    {
      "bed": 37,
      "base": 36.0,
      "top": 37.0,
      "thickness": 1.0,
      "lithology": "rhyolite"
    },
    {
      "bed": 38,
      "base": 37.0,
      "top": 38.0,
      "thickness": 1.0,
      "lithology": "volcanic_breccia"
    },
    {
      "bed": 39,
      "base": 38.0,
      "top": 39.0,
      "thickness": 1.0,
      "lithology": "granite"
    },
    {
      "bed": 40,
      "base": 39.0,
      "top": 40.0,
      "thickness": 1.0,
      "lithology": "gabbro"
    },
    {
      "bed": 41,
      "base": 40.0,
      "top": 41.0,
      "thickness": 1.0,
      "lithology": "diorite"
    },
    {
      "bed": 42,
      "base": 41.0,
      "top": 42.0,
      "thickness": 1.0,
      "lithology": "schist"
    },
    {
      "bed": 43,
      "base": 42.0,
      "top": 43.0,
      "thickness": 1.0,
      "lithology": "gneiss"
    },
    {
      "bed": 44,
      "base": 43.0,
      "top": 44.0,
      "thickness": 1.0,
      "lithology": "quartzite"
    },
    {
      "bed": 45,
      "base": 44.0,
      "top": 45.0,
      "thickness": 1.0,
      "lithology": "marble"
    },
    {
      "bed": 46,
      "base": 45.0,
      "top": 46.0,
      "thickness": 1.0,
      "lithology": "slate"
    },
    {
      "bed": 47,
      "base": 46.0,
      "top": 47.0,
      "thickness": 1.0,
      "lithology": "basement"
    },
    {
      "bed": 48,
      "base": 47.0,
      "top": 48.0,
      "thickness": 1.0,
      "lithology": "covered"
    }
  ],
  "covered_thickness": 1.0,
  "exposed_percent": 97.9,
  "sand_percent_of_clastics": 50.0,
  "sand_to_shale_ratio": 1.0,
  "carbonate_percent": 16.7,
  "grain_size_sequences": [
    {
      "beds": [
        2,
        6
      ],
      "base": 1.0,
      "top": 6.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        7,
        10
      ],
      "base": 6.0,
      "top": 10.0,
      "trend": "fining upward"
    },
    {
      "beds": [
        10,
        13
      ],
      "base": 9.0,
      "top": 13.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        14,
        16
      ],
      "base": 13.0,
      "top": 16.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        16,
        18
      ],
      "base": 15.0,
      "top": 18.0,
      "trend": "fining upward"
    },
    {
      "beds": [
        23,
        25
      ],
      "base": 22.0,
      "top": 25.0,
      "trend": "fining upward"
    },
    {
      "beds": [
        33,
        35
      ],
      "base": 32.0,
      "top": 35.0,
      "trend": "coarsening upward"
    },
    {
      "beds": [
        37,
        39
      ],
      "base": 36.0,
      "top": 39.0,
      "trend": "coarsening upward"
    }
  ]
}
```

</details>

<a id="stratigraphic_log-statement-draw-the-log"></a>
### Statement draw the log

![stratigraphic_log / statement_draw_the_log](stratigraphic_log/statement_draw_the_log.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Draw the log of the Mungo River section",
  "location": "Douala Basin, Cameroon (teaching example)",
  "layers": [
    {
      "thickness": 4,
      "lithology": "granite",
      "description": "Weathered granite basement",
      "system": "Precambrian"
    },
    {
      "hiatus": "Paleozoic to Lower Cretaceous missing"
    },
    {
      "thickness": 6,
      "lithology": "conglomerate",
      "grain": "pebble",
      "grain_top": "coarse",
      "base_contact": "unconformity",
      "structures": [
        "imbrication",
        "trough_cross_bedding"
      ],
      "description": "Polygenic conglomerate, rounded quartz pebbles, fining up into coarse sandstone",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "stage": "Albian",
      "formation": "Mundeck",
      "color": "reddish"
    },
    {
      "thickness": 5,
      "lithology": "sandstone",
      "grain": "medium",
      "structures": [
        "cross_bedding",
        "current_ripples"
      ],
      "fossils": [
        "wood"
      ],
      "description": "Cross-bedded medium sandstone with plant debris",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "stage": "Albian",
      "formation": "Mundeck"
    },
    {
      "thickness": 3,
      "lithology": "sandstone/shale",
      "grain": "fine",
      "beds": 6,
      "description": "Fine sandstone and shale alternations",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Cenomanian",
      "formation": "Logbaba",
      "base_contact": "erosional"
    },
    {
      "thickness": 4,
      "lithology": "shale",
      "grain": "clay",
      "fossils": [
        "ammonite",
        "bivalve"
      ],
      "structures": [
        "planar_lamination"
      ],
      "description": "Dark laminated shale with ammonites",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba"
    },
    {
      "thickness": 2.5,
      "lithology": "limestone+shale",
      "grain": "wackestone",
      "fossils": [
        "foraminifera"
      ],
      "description": "Argillaceous limestone",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba",
      "base_contact": "gradational"
    },
    {
      "thickness": 1,
      "lithology": "coal",
      "description": "Coal seam",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba"
    },
    {
      "thickness": 5,
      "lithology": "marl",
      "grain": "clay",
      "structures": [
        "bioturbation"
      ],
      "description": "Grey marl, bioturbated",
      "system": "Paleogene",
      "series": "Paleocene",
      "formation": "N'Kapa",
      "base_contact": "unconformity"
    }
  ],
  "marks": [
    {
      "height": 12,
      "label": "MG-1"
    },
    {
      "height": 20.5,
      "label": "MG-2",
      "kind": "fossil_bed"
    }
  ],
  "trends": [
    {
      "base": 4,
      "top": 15,
      "kind": "fining"
    },
    {
      "base": 15,
      "top": 24.5,
      "kind": "transgressive"
    }
  ],
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 30.5,
  "unit": "m",
  "beds": 8,
  "scale": "0.525 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 30.5,
  "lithologies": {
    "sandstone": {
      "thickness": 6.5,
      "percent_of_section": 21.3
    },
    "shale": {
      "thickness": 6.25,
      "percent_of_section": 20.5
    },
    "conglomerate": {
      "thickness": 6.0,
      "percent_of_section": 19.7
    },
    "marl": {
      "thickness": 5.0,
      "percent_of_section": 16.4
    },
    "granite": {
      "thickness": 4.0,
      "percent_of_section": 13.1
    },
    "limestone": {
      "thickness": 1.75,
      "percent_of_section": 5.7
    },
    "coal": {
      "thickness": 1.0,
      "percent_of_section": 3.3
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 4.0,
      "thickness": 4.0,
      "lithology": "granite"
    },
    {
      "bed": 2,
      "base": 4.0,
      "top": 10.0,
      "thickness": 6.0,
      "lithology": "conglomerate",
      "grain": "pebble to coarse",
      "grading": "fining upward",
      "base_contact": "unconformity"
    },
    {
      "bed": 3,
      "base": 10.0,
      "top": 15.0,
      "thickness": 5.0,
      "lithology": "sandstone",
      "grain": "medium"
    },
    {
      "bed": 4,
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0,
      "lithology": "sandstone",
      "secondary": "shale (interbedded)",
      "grain": "fine",
      "base_contact": "erosional"
    },
    {
      "bed": 5,
      "base": 18.0,
      "top": 22.0,
      "thickness": 4.0,
      "lithology": "shale",
      "grain": "clay"
    },
    {
      "bed": 6,
      "base": 22.0,
      "top": 24.5,
      "thickness": 2.5,
      "lithology": "limestone",
      "secondary": "shale (mixed)",
      "grain": "wackestone",
      "base_contact": "gradational"
    },
    {
      "bed": 7,
      "base": 24.5,
      "top": 25.5,
      "thickness": 1.0,
      "lithology": "coal"
    },
    {
      "bed": 8,
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0,
      "lithology": "marl",
      "grain": "clay",
      "base_contact": "unconformity"
    }
  ],
  "sand_percent_of_clastics": 66.7,
  "sand_to_shale_ratio": 2.0,
  "carbonate_percent": 22.1,
  "surfaces": [
    {
      "height": 4.0,
      "contact": "unconformity",
      "above_bed": 1
    },
    {
      "height": 15.0,
      "contact": "erosional",
      "above_bed": 3
    },
    {
      "height": 25.5,
      "contact": "unconformity",
      "above_bed": 7
    }
  ],
  "hiatuses": [
    {
      "height": 4.0,
      "between_beds": [
        1,
        2
      ],
      "label": "Paleozoic to Lower Cretaceous missing"
    }
  ],
  "graded_beds": [
    {
      "bed": 2,
      "trend": "fining upward"
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        1,
        5
      ],
      "base": 0.0,
      "top": 22.0,
      "trend": "fining upward"
    }
  ],
  "systems": [
    {
      "name": "Precambrian",
      "base": 0.0,
      "top": 4.0,
      "thickness": 4.0
    },
    {
      "name": "Cretaceous",
      "base": 4.0,
      "top": 25.5,
      "thickness": 21.5
    },
    {
      "name": "Paleogene",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "series": [
    {
      "name": "Lower Cretaceous",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Upper Cretaceous",
      "base": 15.0,
      "top": 25.5,
      "thickness": 10.5
    },
    {
      "name": "Paleocene",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "stages": [
    {
      "name": "Albian",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Cenomanian",
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0
    },
    {
      "name": "Turonian",
      "base": 18.0,
      "top": 25.5,
      "thickness": 7.5
    }
  ],
  "formations": [
    {
      "name": "Mundeck",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Logbaba",
      "base": 15.0,
      "top": 25.5,
      "thickness": 10.5
    },
    {
      "name": "N'Kapa",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "marks": [
    {
      "height": 12.0,
      "kind": "sample",
      "label": "MG-1"
    },
    {
      "height": 20.5,
      "kind": "fossil_bed",
      "label": "MG-2"
    }
  ]
}
```

</details>

<a id="stratigraphic_log-statement-interpret"></a>
### Statement interpret

![stratigraphic_log / statement_interpret](stratigraphic_log/statement_interpret.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Interpret this log",
  "location": "Douala Basin, Cameroon (teaching example)",
  "layers": [
    {
      "thickness": 4,
      "lithology": "granite",
      "description": "Weathered granite basement",
      "system": "Precambrian"
    },
    {
      "hiatus": "Paleozoic to Lower Cretaceous missing"
    },
    {
      "thickness": 6,
      "lithology": "conglomerate",
      "grain": "pebble",
      "grain_top": "coarse",
      "base_contact": "unconformity",
      "structures": [
        "imbrication",
        "trough_cross_bedding"
      ],
      "description": "Polygenic conglomerate, rounded quartz pebbles, fining up into coarse sandstone",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "stage": "Albian",
      "formation": "Mundeck",
      "color": "reddish"
    },
    {
      "thickness": 5,
      "lithology": "sandstone",
      "grain": "medium",
      "structures": [
        "cross_bedding",
        "current_ripples"
      ],
      "fossils": [
        "wood"
      ],
      "description": "Cross-bedded medium sandstone with plant debris",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "stage": "Albian",
      "formation": "Mundeck"
    },
    {
      "thickness": 3,
      "lithology": "sandstone/shale",
      "grain": "fine",
      "beds": 6,
      "description": "Fine sandstone and shale alternations",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Cenomanian",
      "formation": "Logbaba",
      "base_contact": "erosional"
    },
    {
      "thickness": 4,
      "lithology": "shale",
      "grain": "clay",
      "fossils": [
        "ammonite",
        "bivalve"
      ],
      "structures": [
        "planar_lamination"
      ],
      "description": "Dark laminated shale with ammonites",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba"
    },
    {
      "thickness": 2.5,
      "lithology": "limestone+shale",
      "grain": "wackestone",
      "fossils": [
        "foraminifera"
      ],
      "description": "Argillaceous limestone",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba",
      "base_contact": "gradational"
    },
    {
      "thickness": 1,
      "lithology": "coal",
      "description": "Coal seam",
      "system": "Cretaceous",
      "series": "Upper Cretaceous",
      "stage": "Turonian",
      "formation": "Logbaba"
    },
    {
      "thickness": 5,
      "lithology": "marl",
      "grain": "clay",
      "structures": [
        "bioturbation"
      ],
      "description": "Grey marl, bioturbated",
      "system": "Paleogene",
      "series": "Paleocene",
      "formation": "N'Kapa",
      "base_contact": "unconformity"
    }
  ],
  "marks": [
    {
      "height": 12,
      "label": "MG-1"
    },
    {
      "height": 20.5,
      "label": "MG-2",
      "kind": "fossil_bed"
    }
  ],
  "trends": [
    {
      "base": 4,
      "top": 15,
      "kind": "fining"
    },
    {
      "base": 15,
      "top": 24.5,
      "kind": "transgressive"
    }
  ],
  "statement": true,
  "blank": [
    "description",
    "facies",
    "structures"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 30.5,
  "unit": "m",
  "beds": 8,
  "scale": "0.525 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 30.5,
  "lithologies": {
    "sandstone": {
      "thickness": 6.5,
      "percent_of_section": 21.3
    },
    "shale": {
      "thickness": 6.25,
      "percent_of_section": 20.5
    },
    "conglomerate": {
      "thickness": 6.0,
      "percent_of_section": 19.7
    },
    "marl": {
      "thickness": 5.0,
      "percent_of_section": 16.4
    },
    "granite": {
      "thickness": 4.0,
      "percent_of_section": 13.1
    },
    "limestone": {
      "thickness": 1.75,
      "percent_of_section": 5.7
    },
    "coal": {
      "thickness": 1.0,
      "percent_of_section": 3.3
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 4.0,
      "thickness": 4.0,
      "lithology": "granite"
    },
    {
      "bed": 2,
      "base": 4.0,
      "top": 10.0,
      "thickness": 6.0,
      "lithology": "conglomerate",
      "grain": "pebble to coarse",
      "grading": "fining upward",
      "base_contact": "unconformity"
    },
    {
      "bed": 3,
      "base": 10.0,
      "top": 15.0,
      "thickness": 5.0,
      "lithology": "sandstone",
      "grain": "medium"
    },
    {
      "bed": 4,
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0,
      "lithology": "sandstone",
      "secondary": "shale (interbedded)",
      "grain": "fine",
      "base_contact": "erosional"
    },
    {
      "bed": 5,
      "base": 18.0,
      "top": 22.0,
      "thickness": 4.0,
      "lithology": "shale",
      "grain": "clay"
    },
    {
      "bed": 6,
      "base": 22.0,
      "top": 24.5,
      "thickness": 2.5,
      "lithology": "limestone",
      "secondary": "shale (mixed)",
      "grain": "wackestone",
      "base_contact": "gradational"
    },
    {
      "bed": 7,
      "base": 24.5,
      "top": 25.5,
      "thickness": 1.0,
      "lithology": "coal"
    },
    {
      "bed": 8,
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0,
      "lithology": "marl",
      "grain": "clay",
      "base_contact": "unconformity"
    }
  ],
  "sand_percent_of_clastics": 66.7,
  "sand_to_shale_ratio": 2.0,
  "carbonate_percent": 22.1,
  "surfaces": [
    {
      "height": 4.0,
      "contact": "unconformity",
      "above_bed": 1
    },
    {
      "height": 15.0,
      "contact": "erosional",
      "above_bed": 3
    },
    {
      "height": 25.5,
      "contact": "unconformity",
      "above_bed": 7
    }
  ],
  "hiatuses": [
    {
      "height": 4.0,
      "between_beds": [
        1,
        2
      ],
      "label": "Paleozoic to Lower Cretaceous missing"
    }
  ],
  "graded_beds": [
    {
      "bed": 2,
      "trend": "fining upward"
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        1,
        5
      ],
      "base": 0.0,
      "top": 22.0,
      "trend": "fining upward"
    }
  ],
  "systems": [
    {
      "name": "Precambrian",
      "base": 0.0,
      "top": 4.0,
      "thickness": 4.0
    },
    {
      "name": "Cretaceous",
      "base": 4.0,
      "top": 25.5,
      "thickness": 21.5
    },
    {
      "name": "Paleogene",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "series": [
    {
      "name": "Lower Cretaceous",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Upper Cretaceous",
      "base": 15.0,
      "top": 25.5,
      "thickness": 10.5
    },
    {
      "name": "Paleocene",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "stages": [
    {
      "name": "Albian",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Cenomanian",
      "base": 15.0,
      "top": 18.0,
      "thickness": 3.0
    },
    {
      "name": "Turonian",
      "base": 18.0,
      "top": 25.5,
      "thickness": 7.5
    }
  ],
  "formations": [
    {
      "name": "Mundeck",
      "base": 4.0,
      "top": 15.0,
      "thickness": 11.0
    },
    {
      "name": "Logbaba",
      "base": 15.0,
      "top": 25.5,
      "thickness": 10.5
    },
    {
      "name": "N'Kapa",
      "base": 25.5,
      "top": 30.5,
      "thickness": 5.0
    }
  ],
  "marks": [
    {
      "height": 12.0,
      "kind": "sample",
      "label": "MG-1"
    },
    {
      "height": 20.5,
      "kind": "fossil_bed",
      "label": "MG-2"
    }
  ]
}
```

</details>

<a id="stratigraphic_log-stratigraphic-column"></a>
### Stratigraphic column

![stratigraphic_log / stratigraphic_column](stratigraphic_log/stratigraphic_column.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Synthetic stratigraphic column of a rift basin",
  "location": "Formation thicknesses in metres (teaching example)",
  "grain_scale": "none",
  "column_width": 3,
  "layers": [
    {
      "thickness": 300,
      "lithology": "basement",
      "name": "Basement",
      "system": "Precambrian"
    },
    {
      "thickness": 450,
      "lithology": "conglomerate/sandstone",
      "beds": 6,
      "base_contact": "unconformity",
      "formation": "Lower Clastics",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "age_base": 130
    },
    {
      "thickness": 250,
      "lithology": "halite",
      "secondary": "anhydrite",
      "mix": "interbedded",
      "formation": "Salt",
      "system": "Cretaceous",
      "series": "Lower Cretaceous",
      "age_top": 112
    },
    {
      "thickness": 600,
      "lithology": "limestone",
      "secondary": "marl",
      "mix": "interbedded",
      "formation": "Platform",
      "system": "Cretaceous",
      "series": "Upper Cretaceous"
    },
    {
      "hiatus": "Paleocene missing",
      "age_base": 66,
      "age_top": 56
    },
    {
      "thickness": 500,
      "lithology": "shale",
      "formation": "Marine Shales",
      "system": "Paleogene",
      "series": "Eocene",
      "base_contact": "unconformity",
      "age_base": 56
    },
    {
      "thickness": 350,
      "lithology": "sandstone",
      "formation": "Deltaic Sands",
      "system": "Neogene",
      "series": "Miocene"
    },
    {
      "thickness": 150,
      "lithology": "sand",
      "formation": "Recent",
      "system": "Quaternary"
    }
  ],
  "show": {
    "description": false,
    "structures": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 2600.0,
  "unit": "m",
  "beds": 7,
  "scale": "0.00615 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 2600.0,
  "lithologies": {
    "sandstone": {
      "thickness": 575.0,
      "percent_of_section": 22.1
    },
    "shale": {
      "thickness": 500.0,
      "percent_of_section": 19.2
    },
    "basement": {
      "thickness": 300.0,
      "percent_of_section": 11.5
    },
    "limestone": {
      "thickness": 300.0,
      "percent_of_section": 11.5
    },
    "marl": {
      "thickness": 300.0,
      "percent_of_section": 11.5
    },
    "conglomerate": {
      "thickness": 225.0,
      "percent_of_section": 8.7
    },
    "sand": {
      "thickness": 150.0,
      "percent_of_section": 5.8
    },
    "halite": {
      "thickness": 125.0,
      "percent_of_section": 4.8
    },
    "anhydrite": {
      "thickness": 125.0,
      "percent_of_section": 4.8
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 300.0,
      "thickness": 300.0,
      "lithology": "basement",
      "name": "Basement"
    },
    {
      "bed": 2,
      "base": 300.0,
      "top": 750.0,
      "thickness": 450.0,
      "lithology": "conglomerate",
      "secondary": "sandstone (interbedded)",
      "base_contact": "unconformity"
    },
    {
      "bed": 3,
      "base": 750.0,
      "top": 1000.0,
      "thickness": 250.0,
      "lithology": "halite",
      "secondary": "anhydrite (interbedded)"
    },
    {
      "bed": 4,
      "base": 1000.0,
      "top": 1600.0,
      "thickness": 600.0,
      "lithology": "limestone",
      "secondary": "marl (interbedded)"
    },
    {
      "bed": 5,
      "base": 1600.0,
      "top": 2100.0,
      "thickness": 500.0,
      "lithology": "shale",
      "base_contact": "unconformity"
    },
    {
      "bed": 6,
      "base": 2100.0,
      "top": 2450.0,
      "thickness": 350.0,
      "lithology": "sandstone"
    },
    {
      "bed": 7,
      "base": 2450.0,
      "top": 2600.0,
      "thickness": 150.0,
      "lithology": "sand"
    }
  ],
  "sand_percent_of_clastics": 65.5,
  "sand_to_shale_ratio": 1.9,
  "carbonate_percent": 23.1,
  "surfaces": [
    {
      "height": 300.0,
      "contact": "unconformity",
      "above_bed": 1
    },
    {
      "height": 1600.0,
      "contact": "unconformity",
      "above_bed": 4
    }
  ],
  "hiatuses": [
    {
      "height": 1600.0,
      "between_beds": [
        4,
        5
      ],
      "label": "Paleocene missing",
      "missing_time_myr": 10.0
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        1,
        3
      ],
      "base": 0.0,
      "top": 1000.0,
      "trend": "fining upward"
    }
  ],
  "systems": [
    {
      "name": "Precambrian",
      "base": 0.0,
      "top": 300.0,
      "thickness": 300.0
    },
    {
      "name": "Cretaceous",
      "base": 300.0,
      "top": 1600.0,
      "thickness": 1300.0
    },
    {
      "name": "Paleogene",
      "base": 1600.0,
      "top": 2100.0,
      "thickness": 500.0
    },
    {
      "name": "Neogene",
      "base": 2100.0,
      "top": 2450.0,
      "thickness": 350.0
    },
    {
      "name": "Quaternary",
      "base": 2450.0,
      "top": 2600.0,
      "thickness": 150.0
    }
  ],
  "series": [
    {
      "name": "Lower Cretaceous",
      "base": 300.0,
      "top": 1000.0,
      "thickness": 700.0
    },
    {
      "name": "Upper Cretaceous",
      "base": 1000.0,
      "top": 1600.0,
      "thickness": 600.0
    },
    {
      "name": "Eocene",
      "base": 1600.0,
      "top": 2100.0,
      "thickness": 500.0
    },
    {
      "name": "Miocene",
      "base": 2100.0,
      "top": 2450.0,
      "thickness": 350.0
    }
  ],
  "formations": [
    {
      "name": "Lower Clastics",
      "base": 300.0,
      "top": 750.0,
      "thickness": 450.0
    },
    {
      "name": "Salt",
      "base": 750.0,
      "top": 1000.0,
      "thickness": 250.0
    },
    {
      "name": "Platform",
      "base": 1000.0,
      "top": 1600.0,
      "thickness": 600.0
    },
    {
      "name": "Marine Shales",
      "base": 1600.0,
      "top": 2100.0,
      "thickness": 500.0
    },
    {
      "name": "Deltaic Sands",
      "base": 2100.0,
      "top": 2450.0,
      "thickness": 350.0
    },
    {
      "name": "Recent",
      "base": 2450.0,
      "top": 2600.0,
      "thickness": 150.0
    }
  ],
  "sedimentation_rates": [
    {
      "from": 300.0,
      "to": 1000.0,
      "thickness": 700.0,
      "duration_myr": 18.0,
      "rate_per_myr": 38.889,
      "rate_unit": "m/Myr"
    },
    {
      "from": 1000.0,
      "to": 1600.0,
      "thickness": 600.0,
      "duration_myr": 56.0,
      "rate_per_myr": 10.714,
      "rate_unit": "m/Myr"
    }
  ]
}
```

</details>

<a id="stratigraphic_log-volcanic-sequence-paleosols"></a>
### Volcanic sequence paleosols

![stratigraphic_log / volcanic_sequence_paleosols](stratigraphic_log/volcanic_sequence_paleosols.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Lava pile with soils, Mount Cameroon flank",
  "location": "Teaching example (thicknesses invented)",
  "layers": [
    {
      "thickness": 3,
      "lithology": "gneiss",
      "description": "Pan-African gneiss basement",
      "name": "G"
    },
    {
      "thickness": 2,
      "lithology": "tuff",
      "grain": "fine",
      "structures": [
        "planar_lamination"
      ],
      "base_contact": "unconformity",
      "description": "Ash-fall tuff"
    },
    {
      "thickness": 6,
      "lithology": "basalt",
      "description": "Flow 1, vesicular top",
      "name": "F1"
    },
    {
      "thickness": 1,
      "lithology": "soil",
      "structures": [
        "rootlets"
      ],
      "description": "Red paleosol on flow 1"
    },
    {
      "thickness": 4,
      "lithology": "volcanic_breccia",
      "grain": "cobble",
      "description": "Scoria and block breccia"
    },
    {
      "thickness": 5,
      "lithology": "basalt",
      "description": "Flow 2, columnar jointing",
      "name": "F2"
    },
    {
      "thickness": 1.5,
      "lithology": "soil",
      "structures": [
        "rootlets"
      ],
      "fossils": [
        "plant"
      ],
      "description": "Brown paleosol on flow 2"
    },
    {
      "thickness": 4,
      "lithology": "andesite",
      "description": "Flow 3",
      "name": "F3",
      "base_contact": "sharp"
    },
    {
      "thickness": 3,
      "lithology": "laterite",
      "structures": [
        "concretions"
      ],
      "description": "Ferruginous laterite with pisoliths",
      "color": "red brown"
    }
  ],
  "grain_scale": "clastic",
  "marks": [
    {
      "height": 12,
      "label": "K-Ar 1",
      "kind": "sample"
    },
    {
      "height": 18,
      "label": "K-Ar 2",
      "kind": "sample"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "total_thickness": 29.5,
  "unit": "m",
  "beds": 9,
  "scale": "0.542 cm per m on average",
  "scale_label": "height",
  "base_value": 0.0,
  "top_value": 29.5,
  "lithologies": {
    "basalt": {
      "thickness": 11.0,
      "percent_of_section": 37.3
    },
    "volcanic_breccia": {
      "thickness": 4.0,
      "percent_of_section": 13.6
    },
    "andesite": {
      "thickness": 4.0,
      "percent_of_section": 13.6
    },
    "gneiss": {
      "thickness": 3.0,
      "percent_of_section": 10.2
    },
    "laterite": {
      "thickness": 3.0,
      "percent_of_section": 10.2
    },
    "soil": {
      "thickness": 2.5,
      "percent_of_section": 8.5
    },
    "tuff": {
      "thickness": 2.0,
      "percent_of_section": 6.8
    }
  },
  "layers": [
    {
      "bed": 1,
      "base": 0.0,
      "top": 3.0,
      "thickness": 3.0,
      "lithology": "gneiss",
      "name": "G"
    },
    {
      "bed": 2,
      "base": 3.0,
      "top": 5.0,
      "thickness": 2.0,
      "lithology": "tuff",
      "grain": "fine",
      "base_contact": "unconformity"
    },
    {
      "bed": 3,
      "base": 5.0,
      "top": 11.0,
      "thickness": 6.0,
      "lithology": "basalt",
      "name": "F1"
    },
    {
      "bed": 4,
      "base": 11.0,
      "top": 12.0,
      "thickness": 1.0,
      "lithology": "soil"
    },
    {
      "bed": 5,
      "base": 12.0,
      "top": 16.0,
      "thickness": 4.0,
      "lithology": "volcanic_breccia",
      "grain": "cobble"
    },
    {
      "bed": 6,
      "base": 16.0,
      "top": 21.0,
      "thickness": 5.0,
      "lithology": "basalt",
      "name": "F2"
    },
    {
      "bed": 7,
      "base": 21.0,
      "top": 22.5,
      "thickness": 1.5,
      "lithology": "soil"
    },
    {
      "bed": 8,
      "base": 22.5,
      "top": 26.5,
      "thickness": 4.0,
      "lithology": "andesite",
      "base_contact": "sharp",
      "name": "F3"
    },
    {
      "bed": 9,
      "base": 26.5,
      "top": 29.5,
      "thickness": 3.0,
      "lithology": "laterite"
    }
  ],
  "surfaces": [
    {
      "height": 3.0,
      "contact": "unconformity",
      "above_bed": 1
    }
  ],
  "grain_size_sequences": [
    {
      "beds": [
        5,
        7
      ],
      "base": 12.0,
      "top": 22.5,
      "trend": "fining upward"
    }
  ],
  "marks": [
    {
      "height": 12.0,
      "kind": "sample",
      "label": "K-Ar 1"
    },
    {
      "height": 18.0,
      "kind": "sample",
      "label": "K-Ar 2"
    }
  ]
}
```

</details>

## table

Tables of values and data tables, with rules or a full grid.

<a id="table-grade-distribution"></a>
### Grade distribution

![table / grade_distribution](table/grade_distribution.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "modern",
  "table_config": {
    "title": "Test scores of a class of 40 students",
    "column_alignments": "lccc"
  },
  "rows": [
    {
      "type": "header",
      "cells": [
        "Score range",
        "Count",
        "Frequency (%)",
        "Cumulative count"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[0, 25)",
        "4",
        "10",
        "4"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[25, 50)",
        "12",
        "30",
        "16"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[50, 75)",
        "18",
        "45",
        "34"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "[75, 100]",
        "6",
        "15",
        "40"
      ]
    },
    {
      "type": "footer",
      "cells": [
        "Total",
        "40",
        "100",
        ""
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "columns": 4,
  "header_rows": 1,
  "data_rows": 4,
  "footer_rows": 1,
  "numeric_columns": {
    "Count": {
      "sum": 40.0,
      "mean": 10.0,
      "min": 4.0,
      "max": 18.0
    },
    "Frequency (%)": {
      "sum": 100.0,
      "mean": 25.0,
      "min": 10.0,
      "max": 45.0
    },
    "Cumulative count": {
      "sum": 94.0,
      "mean": 23.5,
      "min": 4.0,
      "max": 40.0
    }
  }
}
```

</details>

<a id="table-material-properties"></a>
### Material properties

![table / material_properties](table/material_properties.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "modern",
  "table_config": {
    "title": "Mechanical properties of common materials",
    "column_alignments": "lrrr"
  },
  "rows": [
    {
      "type": "header",
      "cells": [
        "Material",
        "$E$ (GPa)",
        "$\\rho$ (kg/m$^3$)",
        "$\\sigma_y$ (MPa)"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "Structural steel S235",
        "210",
        "7850",
        "235"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "Aluminium 6061-T6",
        "69",
        "2700",
        "276"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "Titanium Ti-6Al-4V",
        "114",
        "4430",
        "880"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "Copper C11000 (annealed)",
        "117",
        "8940",
        "69"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "columns": 4,
  "header_rows": 1,
  "data_rows": 4,
  "footer_rows": 0,
  "numeric_columns": {
    "$E$ (GPa)": {
      "sum": 510.0,
      "mean": 127.5,
      "min": 69.0,
      "max": 210.0
    },
    "$\\rho$ (kg/m$^3$)": {
      "sum": 23920.0,
      "mean": 5980.0,
      "min": 2700.0,
      "max": 8940.0
    },
    "$\\sigma_y$ (MPa)": {
      "sum": 1460.0,
      "mean": 365.0,
      "min": 69.0,
      "max": 880.0
    }
  }
}
```

</details>

<a id="table-values-of-a-function"></a>
### Values of a function

![table / values_of_a_function](table/values_of_a_function.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "style": "classic_grid",
  "rows": [
    {
      "type": "header",
      "cells": [
        "$x$",
        "$-2$",
        "$-1$",
        "$0$",
        "$1$",
        "$2$",
        "$3$"
      ]
    },
    {
      "type": "data_row",
      "cells": [
        "$f(x) = x^2 - 2x$",
        "$8$",
        "$3$",
        "$0$",
        "$-1$",
        "$0$",
        "$3$"
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "columns": 7,
  "header_rows": 1,
  "data_rows": 1,
  "footer_rows": 0,
  "numeric_columns": {
    "$-2$": {
      "sum": 8.0,
      "mean": 8.0,
      "min": 8.0,
      "max": 8.0
    },
    "$-1$": {
      "sum": 3.0,
      "mean": 3.0,
      "min": 3.0,
      "max": 3.0
    },
    "$0$": {
      "sum": 0.0,
      "mean": 0.0,
      "min": 0.0,
      "max": 0.0
    },
    "$1$": {
      "sum": -1.0,
      "mean": -1.0,
      "min": -1.0,
      "max": -1.0
    },
    "$2$": {
      "sum": 0.0,
      "mean": 0.0,
      "min": 0.0,
      "max": 0.0
    },
    "$3$": {
      "sum": 3.0,
      "mean": 3.0,
      "min": 3.0,
      "max": 3.0
    }
  }
}
```

</details>

## ternary

Ternary diagrams: QAPF (plutonic, volcanic), Folk sandstones, Shepard sediments, USDA soil texture or any three components, with every point placed and named

<a id="ternary-cas-system"></a>
### Cas system

![ternary / cas_system](ternary/cas_system.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Phases of the CaO-Al2O3-SiO2 system (mol %)",
  "apices": [
    "SiO2",
    "CaO",
    "Al2O3"
  ],
  "points": [
    {
      "label": "quartz",
      "values": [
        1,
        0,
        0
      ],
      "position": "right"
    },
    {
      "label": "wollastonite",
      "values": [
        1,
        1,
        0
      ],
      "position": "left"
    },
    {
      "label": "larnite",
      "values": [
        1,
        2,
        0
      ],
      "position": "left"
    },
    {
      "label": "lime",
      "values": [
        0,
        1,
        0
      ],
      "position": "above left"
    },
    {
      "label": "anorthite",
      "values": [
        2,
        1,
        1
      ]
    },
    {
      "label": "gehlenite",
      "values": [
        1,
        2,
        1
      ],
      "position": "below"
    },
    {
      "label": "mullite",
      "values": [
        2,
        0,
        3
      ],
      "position": "right"
    },
    {
      "label": "corundum",
      "values": [
        0,
        0,
        1
      ],
      "position": "above right"
    }
  ],
  "lines": [
    {
      "from": [
        1,
        0,
        0
      ],
      "to": [
        2,
        1,
        1
      ],
      "style": "dashed"
    },
    {
      "from": [
        1,
        1,
        0
      ],
      "to": [
        2,
        1,
        1
      ],
      "style": "dashed"
    },
    {
      "from": [
        2,
        1,
        1
      ],
      "to": [
        2,
        0,
        3
      ],
      "style": "dashed"
    },
    {
      "from": [
        1,
        1,
        0
      ],
      "to": [
        1,
        2,
        1
      ],
      "style": "dashed"
    },
    {
      "from": [
        2,
        1,
        1
      ],
      "to": [
        1,
        2,
        1
      ],
      "style": "dashed"
    },
    {
      "from": [
        1,
        0,
        0
      ],
      "to": [
        2,
        0,
        3
      ],
      "style": "dashed"
    }
  ],
  "color": "blue",
  "marker": "square",
  "show": {
    "ticks": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "custom",
  "title": "Phases of the CaO-Al2O3-SiO2 system (mol %)",
  "components": [
    "SiO2",
    "CaO",
    "Al2O3"
  ],
  "apices": [
    "SiO2",
    "CaO",
    "Al2O3"
  ],
  "ratio": null,
  "fields": [],
  "points": [
    {
      "label": "quartz",
      "composition": {
        "SiO2": 100.0,
        "CaO": 0.0,
        "Al2O3": 0.0
      },
      "raw_total": 1.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        0.0,
        7.794
      ]
    },
    {
      "label": "wollastonite",
      "composition": {
        "SiO2": 50.0,
        "CaO": 50.0,
        "Al2O3": 0.0
      },
      "raw_total": 2.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        -2.25,
        3.897
      ]
    },
    {
      "label": "larnite",
      "composition": {
        "SiO2": 33.333,
        "CaO": 66.667,
        "Al2O3": 0.0
      },
      "raw_total": 3.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        -3.0,
        2.598
      ]
    },
    {
      "label": "lime",
      "composition": {
        "SiO2": 0.0,
        "CaO": 100.0,
        "Al2O3": 0.0
      },
      "raw_total": 1.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        -4.5,
        0.0
      ]
    },
    {
      "label": "anorthite",
      "composition": {
        "SiO2": 50.0,
        "CaO": 25.0,
        "Al2O3": 25.0
      },
      "raw_total": 4.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        0.0,
        3.897
      ]
    },
    {
      "label": "gehlenite",
      "composition": {
        "SiO2": 25.0,
        "CaO": 50.0,
        "Al2O3": 25.0
      },
      "raw_total": 4.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        -1.125,
        1.949
      ]
    },
    {
      "label": "mullite",
      "composition": {
        "SiO2": 40.0,
        "CaO": 0.0,
        "Al2O3": 60.0
      },
      "raw_total": 5.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        2.7,
        3.118
      ]
    },
    {
      "label": "corundum",
      "composition": {
        "SiO2": 0.0,
        "CaO": 0.0,
        "Al2O3": 100.0
      },
      "raw_total": 1.0,
      "field_id": null,
      "field": null,
      "position_cm": [
        4.5,
        0.0
      ]
    }
  ],
  "unclassified": []
}
```

</details>

<a id="ternary-folk-sandstones"></a>
### Folk sandstones

![ternary / folk_sandstones](ternary/folk_sandstones.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Point counts of sandstones (Folk, 1980)",
  "template": "folk_sandstone",
  "points": [
    {
      "label": "A",
      "Q": 97,
      "F": 2,
      "R": 1,
      "position": "above left"
    },
    {
      "label": "B",
      "Q": 86,
      "F": 10,
      "R": 4
    },
    {
      "label": "C",
      "Q": 80,
      "F": 4,
      "R": 16
    },
    {
      "label": "D",
      "Q": 55,
      "F": 38,
      "R": 7
    },
    {
      "label": "E",
      "Q": 45,
      "F": 33,
      "R": 22
    },
    {
      "label": "F",
      "Q": 50,
      "F": 18,
      "R": 32
    },
    {
      "label": "G",
      "Q": 30,
      "F": 10,
      "R": 60
    }
  ],
  "color": "brown",
  "marker": "circle"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "folk_sandstone",
  "title": "Classification of sandstones (Folk, 1980)",
  "components": [
    "Q",
    "F",
    "R"
  ],
  "apices": [
    "Q",
    "F",
    "R"
  ],
  "ratio": "R / (F + R)",
  "fields": [
    {
      "id": "1",
      "name": "quartzarenite"
    },
    {
      "id": "2",
      "name": "subarkose"
    },
    {
      "id": "3",
      "name": "sublitharenite"
    },
    {
      "id": "4",
      "name": "arkose"
    },
    {
      "id": "5",
      "name": "lithic arkose"
    },
    {
      "id": "6",
      "name": "feldspathic litharenite"
    },
    {
      "id": "7",
      "name": "litharenite"
    }
  ],
  "points": [
    {
      "label": "A",
      "composition": {
        "Q": 97.0,
        "F": 2.0,
        "R": 1.0
      },
      "raw_total": 100.0,
      "field_id": "1",
      "field": "quartzarenite",
      "position_cm": [
        -0.045,
        7.56
      ],
      "ratio": 33.333
    },
    {
      "label": "B",
      "composition": {
        "Q": 86.0,
        "F": 10.0,
        "R": 4.0
      },
      "raw_total": 100.0,
      "field_id": "2",
      "field": "subarkose",
      "position_cm": [
        -0.27,
        6.703
      ],
      "ratio": 28.571
    },
    {
      "label": "C",
      "composition": {
        "Q": 80.0,
        "F": 4.0,
        "R": 16.0
      },
      "raw_total": 100.0,
      "field_id": "3",
      "field": "sublitharenite",
      "position_cm": [
        0.54,
        6.235
      ],
      "ratio": 80.0
    },
    {
      "label": "D",
      "composition": {
        "Q": 55.0,
        "F": 38.0,
        "R": 7.0
      },
      "raw_total": 100.0,
      "field_id": "4",
      "field": "arkose",
      "position_cm": [
        -1.395,
        4.287
      ],
      "ratio": 15.556
    },
    {
      "label": "E",
      "composition": {
        "Q": 45.0,
        "F": 33.0,
        "R": 22.0
      },
      "raw_total": 100.0,
      "field_id": "5",
      "field": "lithic arkose",
      "position_cm": [
        -0.495,
        3.507
      ],
      "ratio": 40.0
    },
    {
      "label": "F",
      "composition": {
        "Q": 50.0,
        "F": 18.0,
        "R": 32.0
      },
      "raw_total": 100.0,
      "field_id": "6",
      "field": "feldspathic litharenite",
      "position_cm": [
        0.63,
        3.897
      ],
      "ratio": 64.0
    },
    {
      "label": "G",
      "composition": {
        "Q": 30.0,
        "F": 10.0,
        "R": 60.0
      },
      "raw_total": 100.0,
      "field_id": "7",
      "field": "litharenite",
      "position_cm": [
        2.25,
        2.338
      ],
      "ratio": 85.714
    }
  ],
  "unclassified": []
}
```

</details>

<a id="ternary-qapf-granitoids"></a>
### Qapf granitoids

![ternary / qapf_granitoids](ternary/qapf_granitoids.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Modal compositions of a granitoid suite",
  "template": "qapf_plutonic",
  "points": [
    {
      "label": "G1",
      "Q": 34,
      "A": 38,
      "P": 28
    },
    {
      "label": "G2",
      "Q": 28,
      "A": 22,
      "P": 50
    },
    {
      "label": "G3",
      "Q": 24,
      "A": 9,
      "P": 67,
      "position": "above left"
    },
    {
      "label": "T1",
      "Q": 26,
      "A": 2,
      "P": 72,
      "position": "below right"
    },
    {
      "label": "M1",
      "Q": 12,
      "A": 40,
      "P": 48
    },
    {
      "label": "D1",
      "Q": 3,
      "A": 6,
      "P": 91,
      "position": "above left"
    },
    {
      "label": "S1",
      "Q": 2,
      "A": 78,
      "P": 20
    },
    {
      "label": "N1",
      "A": 55,
      "P": 10,
      "F": 35
    }
  ],
  "color": "red"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "qapf_plutonic",
  "title": "QAPF diagram, plutonic rocks",
  "components": [
    "Q",
    "A",
    "P",
    "F"
  ],
  "apices": [
    "Q",
    "A",
    "P",
    "F"
  ],
  "ratio": "P / (A + P)",
  "fields": [
    {
      "id": "1a",
      "name": "quartzolite"
    },
    {
      "id": "1b",
      "name": "quartz-rich granitoid"
    },
    {
      "id": "2",
      "name": "alkali-feldspar granite"
    },
    {
      "id": "3a",
      "name": "syenogranite"
    },
    {
      "id": "3b",
      "name": "monzogranite"
    },
    {
      "id": "4",
      "name": "granodiorite"
    },
    {
      "id": "5",
      "name": "tonalite"
    },
    {
      "id": "6*",
      "name": "quartz alkali-feldspar syenite"
    },
    {
      "id": "7*",
      "name": "quartz syenite"
    },
    {
      "id": "8*",
      "name": "quartz monzonite"
    },
    {
      "id": "9*",
      "name": "quartz monzodiorite / quartz monzogabbro"
    },
    {
      "id": "10*",
      "name": "quartz diorite / quartz gabbro / quartz anorthosite"
    },
    {
      "id": "6",
      "name": "alkali-feldspar syenite"
    },
    {
      "id": "7",
      "name": "syenite"
    },
    {
      "id": "8",
      "name": "monzonite"
    },
    {
      "id": "9",
      "name": "monzodiorite / monzogabbro"
    },
    {
      "id": "10",
      "name": "diorite / gabbro / anorthosite"
    },
    {
      "id": "6'",
      "name": "foid-bearing alkali-feldspar syenite"
    },
    {
      "id": "7'",
      "name": "foid-bearing syenite"
    },
    {
      "id": "8'",
      "name": "foid-bearing monzonite"
    },
    {
      "id": "9'",
      "name": "foid-bearing monzodiorite / monzogabbro"
    },
    {
      "id": "10'",
      "name": "foid-bearing diorite / gabbro / anorthosite"
    },
    {
      "id": "11",
      "name": "foid syenite"
    },
    {
      "id": "12",
      "name": "foid monzosyenite"
    },
    {
      "id": "13",
      "name": "foid monzodiorite / foid monzogabbro"
    },
    {
      "id": "14",
      "name": "foid diorite / foid gabbro"
    },
    {
      "id": "15",
      "name": "foidolite"
    }
  ],
  "points": [
    {
      "label": "G1",
      "composition": {
        "Q": 34.0,
        "A": 38.0,
        "P": 28.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "3b",
      "field": "monzogranite",
      "position_cm": [
        -0.375,
        2.208
      ],
      "P_over_A_plus_P": 42.424,
      "triangle": "QAP"
    },
    {
      "label": "G2",
      "composition": {
        "Q": 28.0,
        "A": 22.0,
        "P": 50.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "4",
      "field": "granodiorite",
      "position_cm": [
        1.05,
        1.819
      ],
      "P_over_A_plus_P": 69.444,
      "triangle": "QAP"
    },
    {
      "label": "G3",
      "composition": {
        "Q": 24.0,
        "A": 9.0,
        "P": 67.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "4",
      "field": "granodiorite",
      "position_cm": [
        2.175,
        1.559
      ],
      "P_over_A_plus_P": 88.158,
      "triangle": "QAP"
    },
    {
      "label": "T1",
      "composition": {
        "Q": 26.0,
        "A": 2.0,
        "P": 72.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "5",
      "field": "tonalite",
      "position_cm": [
        2.625,
        1.689
      ],
      "P_over_A_plus_P": 97.297,
      "triangle": "QAP"
    },
    {
      "label": "M1",
      "composition": {
        "Q": 12.0,
        "A": 40.0,
        "P": 48.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "8*",
      "field": "quartz monzonite",
      "position_cm": [
        0.3,
        0.779
      ],
      "P_over_A_plus_P": 54.545,
      "triangle": "QAP"
    },
    {
      "label": "D1",
      "composition": {
        "Q": 3.0,
        "A": 6.0,
        "P": 91.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "10",
      "field": "diorite / gabbro / anorthosite",
      "position_cm": [
        3.188,
        0.195
      ],
      "P_over_A_plus_P": 93.814,
      "triangle": "QAP"
    },
    {
      "label": "S1",
      "composition": {
        "Q": 2.0,
        "A": 78.0,
        "P": 20.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "7",
      "field": "syenite",
      "position_cm": [
        -2.175,
        0.13
      ],
      "P_over_A_plus_P": 20.408,
      "triangle": "QAP"
    },
    {
      "label": "N1",
      "composition": {
        "Q": 0.0,
        "A": 55.0,
        "P": 10.0,
        "F": 35.0
      },
      "raw_total": 100.0,
      "field_id": "12",
      "field": "foid monzosyenite",
      "position_cm": [
        -1.688,
        -2.273
      ],
      "P_over_A_plus_P": 15.385,
      "triangle": "FAP"
    }
  ],
  "unclassified": []
}
```

</details>

<a id="ternary-qapf-statement"></a>
### Qapf statement

![ternary / qapf_statement](ternary/qapf_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: name these plutonic rocks",
  "template": "qapf_plutonic",
  "statement": true,
  "points": [
    {
      "label": "R1",
      "Q": 30,
      "A": 30,
      "P": 40
    },
    {
      "label": "R2",
      "Q": 25,
      "A": 5,
      "P": 70
    },
    {
      "label": "R3",
      "Q": 1,
      "A": 45,
      "P": 54
    },
    {
      "label": "R4",
      "Q": 0,
      "A": 4,
      "P": 96
    },
    {
      "label": "R5",
      "A": 70,
      "P": 5,
      "F": 25
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "qapf_plutonic",
  "title": "QAPF diagram, plutonic rocks",
  "components": [
    "Q",
    "A",
    "P",
    "F"
  ],
  "apices": [
    "Q",
    "A",
    "P",
    "F"
  ],
  "ratio": "P / (A + P)",
  "fields": [
    {
      "id": "1a",
      "name": "quartzolite"
    },
    {
      "id": "1b",
      "name": "quartz-rich granitoid"
    },
    {
      "id": "2",
      "name": "alkali-feldspar granite"
    },
    {
      "id": "3a",
      "name": "syenogranite"
    },
    {
      "id": "3b",
      "name": "monzogranite"
    },
    {
      "id": "4",
      "name": "granodiorite"
    },
    {
      "id": "5",
      "name": "tonalite"
    },
    {
      "id": "6*",
      "name": "quartz alkali-feldspar syenite"
    },
    {
      "id": "7*",
      "name": "quartz syenite"
    },
    {
      "id": "8*",
      "name": "quartz monzonite"
    },
    {
      "id": "9*",
      "name": "quartz monzodiorite / quartz monzogabbro"
    },
    {
      "id": "10*",
      "name": "quartz diorite / quartz gabbro / quartz anorthosite"
    },
    {
      "id": "6",
      "name": "alkali-feldspar syenite"
    },
    {
      "id": "7",
      "name": "syenite"
    },
    {
      "id": "8",
      "name": "monzonite"
    },
    {
      "id": "9",
      "name": "monzodiorite / monzogabbro"
    },
    {
      "id": "10",
      "name": "diorite / gabbro / anorthosite"
    },
    {
      "id": "6'",
      "name": "foid-bearing alkali-feldspar syenite"
    },
    {
      "id": "7'",
      "name": "foid-bearing syenite"
    },
    {
      "id": "8'",
      "name": "foid-bearing monzonite"
    },
    {
      "id": "9'",
      "name": "foid-bearing monzodiorite / monzogabbro"
    },
    {
      "id": "10'",
      "name": "foid-bearing diorite / gabbro / anorthosite"
    },
    {
      "id": "11",
      "name": "foid syenite"
    },
    {
      "id": "12",
      "name": "foid monzosyenite"
    },
    {
      "id": "13",
      "name": "foid monzodiorite / foid monzogabbro"
    },
    {
      "id": "14",
      "name": "foid diorite / foid gabbro"
    },
    {
      "id": "15",
      "name": "foidolite"
    }
  ],
  "points": [
    {
      "label": "R1",
      "composition": {
        "Q": 30.0,
        "A": 30.0,
        "P": 40.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "3b",
      "field": "monzogranite",
      "position_cm": [
        0.375,
        1.949
      ],
      "P_over_A_plus_P": 57.143,
      "triangle": "QAP"
    },
    {
      "label": "R2",
      "composition": {
        "Q": 25.0,
        "A": 5.0,
        "P": 70.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "5",
      "field": "tonalite",
      "position_cm": [
        2.437,
        1.624
      ],
      "P_over_A_plus_P": 93.333,
      "triangle": "QAP"
    },
    {
      "label": "R3",
      "composition": {
        "Q": 1.0,
        "A": 45.0,
        "P": 54.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "8",
      "field": "monzonite",
      "position_cm": [
        0.338,
        0.065
      ],
      "P_over_A_plus_P": 54.545,
      "triangle": "QAP"
    },
    {
      "label": "R4",
      "composition": {
        "Q": 0.0,
        "A": 4.0,
        "P": 96.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "10",
      "field": "diorite / gabbro / anorthosite",
      "position_cm": [
        3.45,
        0.0
      ],
      "P_over_A_plus_P": 96.0,
      "triangle": "QAP"
    },
    {
      "label": "R5",
      "composition": {
        "Q": 0.0,
        "A": 70.0,
        "P": 5.0,
        "F": 25.0
      },
      "raw_total": 100.0,
      "field_id": "11",
      "field": "foid syenite",
      "position_cm": [
        -2.437,
        -1.624
      ],
      "P_over_A_plus_P": 6.667,
      "triangle": "FAP"
    }
  ],
  "unclassified": []
}
```

</details>

<a id="ternary-qapf-volcanic-series"></a>
### Qapf volcanic series

![ternary / qapf_volcanic_series](ternary/qapf_volcanic_series.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Lavas of an alkaline volcano",
  "template": "qapf_volcanic",
  "points": [
    {
      "label": "L1",
      "Q": 2,
      "A": 8,
      "P": 90,
      "position": "above left"
    },
    {
      "label": "L2",
      "A": 8,
      "P": 72,
      "F": 20
    },
    {
      "label": "L3",
      "A": 30,
      "P": 45,
      "F": 25
    },
    {
      "label": "L4",
      "A": 55,
      "P": 15,
      "F": 30
    },
    {
      "label": "L5",
      "A": 62,
      "P": 3,
      "F": 35
    }
  ],
  "connect": true,
  "color": "orange",
  "marker": "triangle"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "qapf_volcanic",
  "title": "QAPF diagram, volcanic rocks",
  "components": [
    "Q",
    "A",
    "P",
    "F"
  ],
  "apices": [
    "Q",
    "A",
    "P",
    "F"
  ],
  "ratio": "P / (A + P)",
  "fields": [
    {
      "id": "2",
      "name": "alkali-feldspar rhyolite"
    },
    {
      "id": "3",
      "name": "rhyolite"
    },
    {
      "id": "4-5",
      "name": "dacite"
    },
    {
      "id": "6*",
      "name": "quartz alkali-feldspar trachyte"
    },
    {
      "id": "7*",
      "name": "quartz trachyte"
    },
    {
      "id": "8*",
      "name": "quartz latite"
    },
    {
      "id": "6",
      "name": "alkali-feldspar trachyte"
    },
    {
      "id": "7",
      "name": "trachyte"
    },
    {
      "id": "8",
      "name": "latite"
    },
    {
      "id": "6'",
      "name": "foid-bearing alkali-feldspar trachyte"
    },
    {
      "id": "7'",
      "name": "foid-bearing trachyte"
    },
    {
      "id": "8'",
      "name": "foid-bearing latite"
    },
    {
      "id": "9-10",
      "name": "andesite / basalt"
    },
    {
      "id": "11",
      "name": "phonolite"
    },
    {
      "id": "12",
      "name": "tephritic phonolite"
    },
    {
      "id": "13",
      "name": "phonolitic basanite / phonolitic tephrite"
    },
    {
      "id": "14",
      "name": "basanite / tephrite"
    },
    {
      "id": "15a",
      "name": "phonolitic foidite"
    },
    {
      "id": "15b",
      "name": "tephritic foidite"
    },
    {
      "id": "15c",
      "name": "foidite"
    }
  ],
  "points": [
    {
      "label": "L1",
      "composition": {
        "Q": 2.0,
        "A": 8.0,
        "P": 90.0,
        "F": 0.0
      },
      "raw_total": 100.0,
      "field_id": "9-10",
      "field": "andesite / basalt",
      "position_cm": [
        3.075,
        0.13
      ],
      "P_over_A_plus_P": 91.837,
      "triangle": "QAP"
    },
    {
      "label": "L2",
      "composition": {
        "Q": 0.0,
        "A": 8.0,
        "P": 72.0,
        "F": 20.0
      },
      "raw_total": 100.0,
      "field_id": "14",
      "field": "basanite / tephrite",
      "position_cm": [
        2.4,
        -1.299
      ],
      "P_over_A_plus_P": 90.0,
      "triangle": "FAP"
    },
    {
      "label": "L3",
      "composition": {
        "Q": 0.0,
        "A": 30.0,
        "P": 45.0,
        "F": 25.0
      },
      "raw_total": 100.0,
      "field_id": "13",
      "field": "phonolitic basanite / phonolitic tephrite",
      "position_cm": [
        0.563,
        -1.624
      ],
      "P_over_A_plus_P": 60.0,
      "triangle": "FAP"
    },
    {
      "label": "L4",
      "composition": {
        "Q": 0.0,
        "A": 55.0,
        "P": 15.0,
        "F": 30.0
      },
      "raw_total": 100.0,
      "field_id": "12",
      "field": "tephritic phonolite",
      "position_cm": [
        -1.5,
        -1.949
      ],
      "P_over_A_plus_P": 21.429,
      "triangle": "FAP"
    },
    {
      "label": "L5",
      "composition": {
        "Q": 0.0,
        "A": 62.0,
        "P": 3.0,
        "F": 35.0
      },
      "raw_total": 100.0,
      "field_id": "11",
      "field": "phonolite",
      "position_cm": [
        -2.212,
        -2.273
      ],
      "P_over_A_plus_P": 4.615,
      "triangle": "FAP"
    }
  ],
  "unclassified": []
}
```

</details>

<a id="ternary-shepard-estuary"></a>
### Shepard estuary

![ternary / shepard_estuary](ternary/shepard_estuary.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Surface sediments of an estuary",
  "template": "shepard",
  "points": [
    {
      "label": "E1",
      "sand": 88,
      "silt": 8,
      "clay": 4
    },
    {
      "label": "E2",
      "sand": 62,
      "silt": 28,
      "clay": 10
    },
    {
      "label": "E3",
      "sand": 40,
      "silt": 42,
      "clay": 18
    },
    {
      "label": "E4",
      "sand": 22,
      "silt": 50,
      "clay": 28
    },
    {
      "label": "E5",
      "sand": 12,
      "silt": 45,
      "clay": 43
    },
    {
      "label": "E6",
      "sand": 5,
      "silt": 35,
      "clay": 60
    }
  ],
  "connect": true,
  "color": "teal"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "shepard",
  "title": "Sand-silt-clay classification (Shepard, 1954)",
  "components": [
    "sand",
    "silt",
    "clay"
  ],
  "apices": [
    "Sand",
    "Silt",
    "Clay"
  ],
  "ratio": null,
  "fields": [
    {
      "id": "1",
      "name": "sand"
    },
    {
      "id": "2",
      "name": "silt"
    },
    {
      "id": "3",
      "name": "clay"
    },
    {
      "id": "4",
      "name": "silty sand"
    },
    {
      "id": "5",
      "name": "clayey sand"
    },
    {
      "id": "6",
      "name": "sandy silt"
    },
    {
      "id": "7",
      "name": "clayey silt"
    },
    {
      "id": "8",
      "name": "sandy clay"
    },
    {
      "id": "9",
      "name": "silty clay"
    },
    {
      "id": "10",
      "name": "sand-silt-clay"
    }
  ],
  "points": [
    {
      "label": "E1",
      "composition": {
        "sand": 88.0,
        "silt": 8.0,
        "clay": 4.0
      },
      "raw_total": 100.0,
      "field_id": "1",
      "field": "sand",
      "position_cm": [
        -0.18,
        6.859
      ]
    },
    {
      "label": "E2",
      "composition": {
        "sand": 62.0,
        "silt": 28.0,
        "clay": 10.0
      },
      "raw_total": 100.0,
      "field_id": "4",
      "field": "silty sand",
      "position_cm": [
        -0.81,
        4.832
      ]
    },
    {
      "label": "E3",
      "composition": {
        "sand": 40.0,
        "silt": 42.0,
        "clay": 18.0
      },
      "raw_total": 100.0,
      "field_id": "6",
      "field": "sandy silt",
      "position_cm": [
        -1.08,
        3.118
      ]
    },
    {
      "label": "E4",
      "composition": {
        "sand": 22.0,
        "silt": 50.0,
        "clay": 28.0
      },
      "raw_total": 100.0,
      "field_id": "10",
      "field": "sand-silt-clay",
      "position_cm": [
        -0.99,
        1.715
      ]
    },
    {
      "label": "E5",
      "composition": {
        "sand": 12.0,
        "silt": 45.0,
        "clay": 43.0
      },
      "raw_total": 100.0,
      "field_id": "7",
      "field": "clayey silt",
      "position_cm": [
        -0.09,
        0.935
      ]
    },
    {
      "label": "E6",
      "composition": {
        "sand": 5.0,
        "silt": 35.0,
        "clay": 60.0
      },
      "raw_total": 100.0,
      "field_id": "9",
      "field": "silty clay",
      "position_cm": [
        1.125,
        0.39
      ]
    }
  ],
  "unclassified": []
}
```

</details>

<a id="ternary-usda-soil-statement"></a>
### Usda soil statement

![ternary / usda_soil_statement](ternary/usda_soil_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: find the texture class of each sample",
  "template": "usda_soil",
  "statement": true,
  "show": {
    "field_labels": "none"
  },
  "points": [
    {
      "label": "S1",
      "sand": 35,
      "silt": 35,
      "clay": 30
    },
    {
      "label": "S2",
      "sand": 10,
      "silt": 60,
      "clay": 30
    },
    {
      "label": "S3",
      "sand": 65,
      "silt": 25,
      "clay": 10
    },
    {
      "label": "S4",
      "sand": 15,
      "silt": 82,
      "clay": 3
    },
    {
      "label": "S5",
      "sand": 20,
      "silt": 25,
      "clay": 55
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "usda_soil",
  "title": "USDA soil texture triangle",
  "components": [
    "clay",
    "sand",
    "silt"
  ],
  "apices": [
    "Clay",
    "Sand",
    "Silt"
  ],
  "ratio": null,
  "fields": [
    {
      "id": "1",
      "name": "sand"
    },
    {
      "id": "2",
      "name": "loamy sand"
    },
    {
      "id": "3",
      "name": "sandy loam"
    },
    {
      "id": "4",
      "name": "loam"
    },
    {
      "id": "5",
      "name": "silt loam"
    },
    {
      "id": "6",
      "name": "silt"
    },
    {
      "id": "7",
      "name": "sandy clay loam"
    },
    {
      "id": "8",
      "name": "clay loam"
    },
    {
      "id": "9",
      "name": "silty clay loam"
    },
    {
      "id": "10",
      "name": "sandy clay"
    },
    {
      "id": "11",
      "name": "silty clay"
    },
    {
      "id": "12",
      "name": "clay"
    }
  ],
  "points": [
    {
      "label": "S1",
      "composition": {
        "clay": 30.0,
        "sand": 35.0,
        "silt": 35.0
      },
      "raw_total": 100.0,
      "field_id": "8",
      "field": "clay loam",
      "position_cm": [
        0.0,
        2.338
      ]
    },
    {
      "label": "S2",
      "composition": {
        "clay": 30.0,
        "sand": 10.0,
        "silt": 60.0
      },
      "raw_total": 100.0,
      "field_id": "9",
      "field": "silty clay loam",
      "position_cm": [
        2.25,
        2.338
      ]
    },
    {
      "label": "S3",
      "composition": {
        "clay": 10.0,
        "sand": 65.0,
        "silt": 25.0
      },
      "raw_total": 100.0,
      "field_id": "3",
      "field": "sandy loam",
      "position_cm": [
        -1.8,
        0.779
      ]
    },
    {
      "label": "S4",
      "composition": {
        "clay": 3.0,
        "sand": 15.0,
        "silt": 82.0
      },
      "raw_total": 100.0,
      "field_id": "6",
      "field": "silt",
      "position_cm": [
        3.015,
        0.234
      ]
    },
    {
      "label": "S5",
      "composition": {
        "clay": 55.0,
        "sand": 20.0,
        "silt": 25.0
      },
      "raw_total": 100.0,
      "field_id": "12",
      "field": "clay",
      "position_cm": [
        0.225,
        4.287
      ]
    }
  ],
  "unclassified": []
}
```

</details>

<a id="ternary-usda-soil-textures"></a>
### Usda soil textures

![ternary / usda_soil_textures](ternary/usda_soil_textures.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Texture of five soil horizons",
  "template": "usda_soil",
  "points": [
    {
      "label": "Ap",
      "sand": 42,
      "silt": 38,
      "clay": 20
    },
    {
      "label": "E",
      "sand": 18,
      "silt": 66,
      "clay": 16
    },
    {
      "label": "Bt",
      "sand": 24,
      "silt": 34,
      "clay": 42
    },
    {
      "label": "BC",
      "sand": 58,
      "silt": 17,
      "clay": 25
    },
    {
      "label": "C",
      "sand": 78,
      "silt": 14,
      "clay": 8
    }
  ],
  "color": "green",
  "marker": "square"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "template": "usda_soil",
  "title": "USDA soil texture triangle",
  "components": [
    "clay",
    "sand",
    "silt"
  ],
  "apices": [
    "Clay",
    "Sand",
    "Silt"
  ],
  "ratio": null,
  "fields": [
    {
      "id": "1",
      "name": "sand"
    },
    {
      "id": "2",
      "name": "loamy sand"
    },
    {
      "id": "3",
      "name": "sandy loam"
    },
    {
      "id": "4",
      "name": "loam"
    },
    {
      "id": "5",
      "name": "silt loam"
    },
    {
      "id": "6",
      "name": "silt"
    },
    {
      "id": "7",
      "name": "sandy clay loam"
    },
    {
      "id": "8",
      "name": "clay loam"
    },
    {
      "id": "9",
      "name": "silty clay loam"
    },
    {
      "id": "10",
      "name": "sandy clay"
    },
    {
      "id": "11",
      "name": "silty clay"
    },
    {
      "id": "12",
      "name": "clay"
    }
  ],
  "points": [
    {
      "label": "Ap",
      "composition": {
        "clay": 20.0,
        "sand": 42.0,
        "silt": 38.0
      },
      "raw_total": 100.0,
      "field_id": "4",
      "field": "loam",
      "position_cm": [
        -0.18,
        1.559
      ]
    },
    {
      "label": "E",
      "composition": {
        "clay": 16.0,
        "sand": 18.0,
        "silt": 66.0
      },
      "raw_total": 100.0,
      "field_id": "5",
      "field": "silt loam",
      "position_cm": [
        2.16,
        1.247
      ]
    },
    {
      "label": "Bt",
      "composition": {
        "clay": 42.0,
        "sand": 24.0,
        "silt": 34.0
      },
      "raw_total": 100.0,
      "field_id": "12",
      "field": "clay",
      "position_cm": [
        0.45,
        3.274
      ]
    },
    {
      "label": "BC",
      "composition": {
        "clay": 25.0,
        "sand": 58.0,
        "silt": 17.0
      },
      "raw_total": 100.0,
      "field_id": "7",
      "field": "sandy clay loam",
      "position_cm": [
        -1.845,
        1.949
      ]
    },
    {
      "label": "C",
      "composition": {
        "clay": 8.0,
        "sand": 78.0,
        "silt": 14.0
      },
      "raw_total": 100.0,
      "field_id": "3",
      "field": "sandy loam",
      "position_cm": [
        -2.88,
        0.624
      ]
    }
  ],
  "unclassified": []
}
```

</details>

## timeline

History timelines: periods as coloured bands and dated events placed to scale, labels kept apart, years before the common era, and numbered blanks for statements.

<a id="timeline-african-independence-name-events"></a>
### African independence name events

![timeline / african_independence_name_events](timeline/african_independence_name_events.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Independence in Africa",
  "start": 1950,
  "end": 1970,
  "step": 2,
  "events": [
    {
      "date": "1957-03-06",
      "title": "Independence of Ghana"
    },
    {
      "date": "1958-10-02",
      "title": "Independence of Guinea"
    },
    {
      "date": "1960-01-01",
      "title": "Independence of Cameroon"
    },
    {
      "date": "1960-10-01",
      "title": "Independence of Nigeria"
    },
    {
      "date": "1962-07-05",
      "title": "Independence of Algeria"
    },
    {
      "date": "1963-05-25",
      "title": "Organisation of African Unity"
    },
    {
      "date": "1963-12-12",
      "title": "Independence of Kenya"
    }
  ],
  "show": {
    "event_titles": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axis": {
    "start": "1950",
    "end": "1970",
    "step_years": 2,
    "cm_per_year": 0.8
  },
  "events": [
    {
      "number": 1,
      "title": "Independence of Ghana",
      "date": "6 March 1957",
      "year": 1957.1767
    },
    {
      "number": 2,
      "title": "Independence of Guinea",
      "date": "2 October 1958",
      "year": 1958.7521
    },
    {
      "number": 3,
      "title": "Independence of Cameroon",
      "date": "1 January 1960",
      "year": 1960.0014
    },
    {
      "number": 4,
      "title": "Independence of Nigeria",
      "date": "1 October 1960",
      "year": 1960.75
    },
    {
      "number": 5,
      "title": "Independence of Algeria",
      "date": "5 July 1962",
      "year": 1962.5082
    },
    {
      "number": 6,
      "title": "Organisation of African Unity",
      "date": "25 May 1963",
      "year": 1963.3959
    },
    {
      "number": 7,
      "title": "Independence of Kenya",
      "date": "12 December 1963",
      "year": 1963.9466
    }
  ],
  "periods": [],
  "years_between_events": [
    {
      "from": 1,
      "to": 2,
      "years": 1
    },
    {
      "from": 2,
      "to": 3,
      "years": 2
    },
    {
      "from": 3,
      "to": 4,
      "years": 0
    },
    {
      "from": 4,
      "to": 5,
      "years": 2
    },
    {
      "from": 5,
      "to": 6,
      "years": 1
    },
    {
      "from": 6,
      "to": 7,
      "years": 0
    }
  ]
}
```

</details>

<a id="timeline-ancient-rome-bc"></a>
### Ancient rome bc

![timeline / ancient_rome_bc](timeline/ancient_rome_bc.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Ancient Rome",
  "start": -800,
  "end": 600,
  "periods": [
    {
      "name": "Kingdom",
      "start": -753,
      "end": -509,
      "color": "brown"
    },
    {
      "name": "Republic",
      "start": -509,
      "end": -27,
      "color": "blue"
    },
    {
      "name": "Empire",
      "start": -27,
      "end": 476,
      "color": "purple"
    }
  ],
  "events": [
    {
      "year": -753,
      "title": "Founding of Rome",
      "subtitle": "according to legend"
    },
    {
      "year": -509,
      "title": "Last king expelled"
    },
    {
      "year": -264,
      "title": "First Punic War begins"
    },
    {
      "year": -44,
      "title": "Caesar assassinated"
    },
    {
      "year": -27,
      "title": "Augustus, first emperor"
    },
    {
      "year": 313,
      "title": "Edict of Milan"
    },
    {
      "year": 476,
      "title": "Fall of the Western Empire"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axis": {
    "start": "800 BC",
    "end": "600",
    "step_years": 200,
    "cm_per_year": 0.01143
  },
  "events": [
    {
      "number": 1,
      "title": "Founding of Rome",
      "date": "753 BC",
      "year": -753.0
    },
    {
      "number": 2,
      "title": "Last king expelled",
      "date": "509 BC",
      "year": -509.0
    },
    {
      "number": 3,
      "title": "First Punic War begins",
      "date": "264 BC",
      "year": -264.0
    },
    {
      "number": 4,
      "title": "Caesar assassinated",
      "date": "44 BC",
      "year": -44.0
    },
    {
      "number": 5,
      "title": "Augustus, first emperor",
      "date": "27 BC",
      "year": -27.0
    },
    {
      "number": 6,
      "title": "Edict of Milan",
      "date": "313",
      "year": 313.0
    },
    {
      "number": 7,
      "title": "Fall of the Western Empire",
      "date": "476",
      "year": 476.0
    }
  ],
  "periods": [
    {
      "number": 1,
      "name": "Kingdom",
      "start": "753 BC",
      "end": "509 BC",
      "duration_years": 244.0
    },
    {
      "number": 2,
      "name": "Republic",
      "start": "509 BC",
      "end": "27 BC",
      "duration_years": 482.0
    },
    {
      "number": 3,
      "name": "Empire",
      "start": "27 BC",
      "end": "476",
      "duration_years": 502.0
    }
  ],
  "years_between_events": [
    {
      "from": 1,
      "to": 2,
      "years": 244.0
    },
    {
      "from": 2,
      "to": 3,
      "years": 245.0
    },
    {
      "from": 3,
      "to": 4,
      "years": 220.0
    },
    {
      "from": 4,
      "to": 5,
      "years": 17.0
    },
    {
      "from": 5,
      "to": 6,
      "years": 339.0
    },
    {
      "from": 6,
      "to": 7,
      "years": 163.0
    }
  ]
}
```

</details>

<a id="timeline-ancient-rome-statement"></a>
### Ancient rome statement

![timeline / ancient_rome_statement](timeline/ancient_rome_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Ancient Rome",
  "start": -800,
  "end": 600,
  "periods": [
    {
      "name": "Kingdom",
      "start": -753,
      "end": -509,
      "color": "brown"
    },
    {
      "name": "Republic",
      "start": -509,
      "end": -27,
      "color": "blue"
    },
    {
      "name": "Empire",
      "start": -27,
      "end": 476,
      "color": "purple"
    }
  ],
  "events": [
    {
      "year": -753,
      "title": "Founding of Rome",
      "subtitle": "according to legend"
    },
    {
      "year": -509,
      "title": "Last king expelled"
    },
    {
      "year": -264,
      "title": "First Punic War begins"
    },
    {
      "year": -44,
      "title": "Caesar assassinated"
    },
    {
      "year": -27,
      "title": "Augustus, first emperor"
    },
    {
      "year": 313,
      "title": "Edict of Milan"
    },
    {
      "year": 476,
      "title": "Fall of the Western Empire"
    }
  ],
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axis": {
    "start": "800 BC",
    "end": "600",
    "step_years": 200,
    "cm_per_year": 0.01143
  },
  "events": [
    {
      "number": 1,
      "title": "Founding of Rome",
      "date": "753 BC",
      "year": -753.0
    },
    {
      "number": 2,
      "title": "Last king expelled",
      "date": "509 BC",
      "year": -509.0
    },
    {
      "number": 3,
      "title": "First Punic War begins",
      "date": "264 BC",
      "year": -264.0
    },
    {
      "number": 4,
      "title": "Caesar assassinated",
      "date": "44 BC",
      "year": -44.0
    },
    {
      "number": 5,
      "title": "Augustus, first emperor",
      "date": "27 BC",
      "year": -27.0
    },
    {
      "number": 6,
      "title": "Edict of Milan",
      "date": "313",
      "year": 313.0
    },
    {
      "number": 7,
      "title": "Fall of the Western Empire",
      "date": "476",
      "year": 476.0
    }
  ],
  "periods": [
    {
      "number": 1,
      "name": "Kingdom",
      "start": "753 BC",
      "end": "509 BC",
      "duration_years": 244.0
    },
    {
      "number": 2,
      "name": "Republic",
      "start": "509 BC",
      "end": "27 BC",
      "duration_years": 482.0
    },
    {
      "number": 3,
      "name": "Empire",
      "start": "27 BC",
      "end": "476",
      "duration_years": 502.0
    }
  ],
  "years_between_events": [
    {
      "from": 1,
      "to": 2,
      "years": 244.0
    },
    {
      "from": 2,
      "to": 3,
      "years": 245.0
    },
    {
      "from": 3,
      "to": 4,
      "years": 220.0
    },
    {
      "from": 4,
      "to": 5,
      "years": 17.0
    },
    {
      "from": 5,
      "to": 6,
      "years": 339.0
    },
    {
      "from": 6,
      "to": 7,
      "years": 163.0
    }
  ]
}
```

</details>

<a id="timeline-cold-war-dates"></a>
### Cold war dates

![timeline / cold_war_dates](timeline/cold_war_dates.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "The world from 1935 to 1965",
  "start": 1935,
  "end": 1965,
  "periods": [
    {
      "name": "Second World War",
      "start": 1939,
      "end": 1945
    },
    {
      "name": "Cold War",
      "start": 1947,
      "end": 1991
    },
    {
      "name": "Korean War",
      "start": 1950,
      "end": 1953
    }
  ],
  "events": [
    {
      "date": "1939-09-01",
      "title": "Germany invades Poland"
    },
    {
      "date": "1941-12-07",
      "title": "Pearl Harbor"
    },
    {
      "date": "1945-05-08",
      "title": "Surrender of Germany"
    },
    {
      "date": "1945-06-26",
      "title": "Charter of the United Nations",
      "subtitle": "San Francisco"
    },
    {
      "year": 1948,
      "title": "Berlin blockade"
    },
    {
      "year": 1949,
      "title": "NATO founded"
    },
    {
      "year": 1955,
      "title": "Warsaw Pact"
    },
    {
      "year": 1957,
      "title": "Sputnik 1"
    },
    {
      "date": "1961-08-13",
      "title": "Berlin Wall built"
    },
    {
      "date": "1962-10",
      "title": "Cuban missile crisis"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axis": {
    "start": "1935",
    "end": "1965",
    "step_years": 5,
    "cm_per_year": 0.53333
  },
  "events": [
    {
      "number": 1,
      "title": "Germany invades Poland",
      "date": "1 September 1939",
      "year": 1939.6671
    },
    {
      "number": 2,
      "title": "Pearl Harbor",
      "date": "7 December 1941",
      "year": 1941.9329
    },
    {
      "number": 3,
      "title": "Surrender of Germany",
      "date": "8 May 1945",
      "year": 1945.3493
    },
    {
      "number": 4,
      "title": "Charter of the United Nations",
      "date": "26 June 1945",
      "year": 1945.4836
    },
    {
      "number": 5,
      "title": "Berlin blockade",
      "date": "1948",
      "year": 1948.0
    },
    {
      "number": 6,
      "title": "NATO founded",
      "date": "1949",
      "year": 1949.0
    },
    {
      "number": 7,
      "title": "Warsaw Pact",
      "date": "1955",
      "year": 1955.0
    },
    {
      "number": 8,
      "title": "Sputnik 1",
      "date": "1957",
      "year": 1957.0
    },
    {
      "number": 9,
      "title": "Berlin Wall built",
      "date": "13 August 1961",
      "year": 1961.6151
    },
    {
      "number": 10,
      "title": "Cuban missile crisis",
      "date": "October 1962",
      "year": 1962.7917
    }
  ],
  "periods": [
    {
      "number": 1,
      "name": "Second World War",
      "start": "1939",
      "end": "1945",
      "duration_years": 6.0
    },
    {
      "number": 2,
      "name": "Cold War",
      "start": "1947",
      "end": "1991",
      "duration_years": 44.0
    },
    {
      "number": 3,
      "name": "Korean War",
      "start": "1950",
      "end": "1953",
      "duration_years": 3.0
    }
  ],
  "years_between_events": [
    {
      "from": 1,
      "to": 2,
      "years": 2
    },
    {
      "from": 2,
      "to": 3,
      "years": 4
    },
    {
      "from": 3,
      "to": 4,
      "years": 0
    },
    {
      "from": 4,
      "to": 5,
      "years": 3.0
    },
    {
      "from": 5,
      "to": 6,
      "years": 1.0
    },
    {
      "from": 6,
      "to": 7,
      "years": 6.0
    },
    {
      "from": 7,
      "to": 8,
      "years": 2.0
    },
    {
      "from": 8,
      "to": 9,
      "years": 4.0
    },
    {
      "from": 9,
      "to": 10,
      "years": 1
    }
  ]
}
```

</details>

<a id="timeline-french-revolution-days"></a>
### French revolution days

![timeline / french_revolution_days](timeline/french_revolution_days.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "From the Revolution to the Empire",
  "start": 1788,
  "end": 1816,
  "periods": [
    {
      "name": "Constitutional monarchy",
      "start": 1789,
      "end": 1792
    },
    {
      "name": "First Republic",
      "start": 1792,
      "end": 1804
    },
    {
      "name": "First Empire",
      "start": 1804,
      "end": 1815
    }
  ],
  "events": [
    {
      "date": "1789-07-14",
      "title": "Storming of the Bastille"
    },
    {
      "date": "1789-08-26",
      "title": "Declaration of the Rights of Man"
    },
    {
      "date": "1793-01-21",
      "title": "Execution of Louis XVI"
    },
    {
      "date": "1799-11-09",
      "title": "Coup of 18 Brumaire"
    },
    {
      "date": "1804-12-02",
      "title": "Coronation of Napoleon"
    },
    {
      "date": "1815-06-18",
      "title": "Battle of Waterloo"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axis": {
    "start": "1788",
    "end": "1816",
    "step_years": 5,
    "cm_per_year": 0.57143
  },
  "events": [
    {
      "number": 1,
      "title": "Storming of the Bastille",
      "date": "14 July 1789",
      "year": 1789.5329
    },
    {
      "number": 2,
      "title": "Declaration of the Rights of Man",
      "date": "26 August 1789",
      "year": 1789.6507
    },
    {
      "number": 3,
      "title": "Execution of Louis XVI",
      "date": "21 January 1793",
      "year": 1793.0562
    },
    {
      "number": 4,
      "title": "Coup of 18 Brumaire",
      "date": "9 November 1799",
      "year": 1799.8562
    },
    {
      "number": 5,
      "title": "Coronation of Napoleon",
      "date": "2 December 1804",
      "year": 1804.9194
    },
    {
      "number": 6,
      "title": "Battle of Waterloo",
      "date": "18 June 1815",
      "year": 1815.4616
    }
  ],
  "periods": [
    {
      "number": 1,
      "name": "Constitutional monarchy",
      "start": "1789",
      "end": "1792",
      "duration_years": 3.0
    },
    {
      "number": 2,
      "name": "First Republic",
      "start": "1792",
      "end": "1804",
      "duration_years": 12.0
    },
    {
      "number": 3,
      "name": "First Empire",
      "start": "1804",
      "end": "1815",
      "duration_years": 11.0
    }
  ],
  "years_between_events": [
    {
      "from": 1,
      "to": 2,
      "years": 0
    },
    {
      "from": 2,
      "to": 3,
      "years": 4
    },
    {
      "from": 3,
      "to": 4,
      "years": 6
    },
    {
      "from": 4,
      "to": 5,
      "years": 5
    },
    {
      "from": 5,
      "to": 6,
      "years": 11
    }
  ]
}
```

</details>

<a id="timeline-great-periods-bce-ce"></a>
### Great periods bce ce

![timeline / great_periods_bce_ce](timeline/great_periods_bce_ce.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "The great periods of history",
  "start": -10000,
  "end": 2025,
  "era": "bce_ce",
  "periods": [
    {
      "name": "Neolithic",
      "start": -10000,
      "end": -3300,
      "color": "olive"
    },
    {
      "name": "Antiquity",
      "start": -3300,
      "end": 476,
      "color": "brown"
    },
    {
      "name": "Middle Ages",
      "start": 476,
      "end": 1492,
      "color": "blue"
    },
    {
      "name": "Early modern period",
      "start": 1492,
      "end": 1789,
      "color": "teal"
    },
    {
      "name": "Modern period",
      "start": 1789,
      "end": 2025,
      "color": "purple"
    }
  ],
  "events": [
    {
      "year": -9500,
      "title": "First farming"
    },
    {
      "year": -3300,
      "title": "Invention of writing"
    },
    {
      "year": 476,
      "title": "Fall of Rome"
    },
    {
      "year": 1492,
      "title": "Columbus reaches America"
    },
    {
      "year": 1789,
      "title": "French Revolution"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "axis": {
    "start": "10000 BCE",
    "end": "2025",
    "step_years": 2000,
    "cm_per_year": 0.00133
  },
  "events": [
    {
      "number": 1,
      "title": "First farming",
      "date": "9500 BCE",
      "year": -9500.0
    },
    {
      "number": 2,
      "title": "Invention of writing",
      "date": "3300 BCE",
      "year": -3300.0
    },
    {
      "number": 3,
      "title": "Fall of Rome",
      "date": "476",
      "year": 476.0
    },
    {
      "number": 4,
      "title": "Columbus reaches America",
      "date": "1492",
      "year": 1492.0
    },
    {
      "number": 5,
      "title": "French Revolution",
      "date": "1789",
      "year": 1789.0
    }
  ],
  "periods": [
    {
      "number": 1,
      "name": "Neolithic",
      "start": "10000 BCE",
      "end": "3300 BCE",
      "duration_years": 6700.0
    },
    {
      "number": 2,
      "name": "Antiquity",
      "start": "3300 BCE",
      "end": "476",
      "duration_years": 3775.0
    },
    {
      "number": 3,
      "name": "Middle Ages",
      "start": "476",
      "end": "1492",
      "duration_years": 1016.0
    },
    {
      "number": 4,
      "name": "Early modern period",
      "start": "1492",
      "end": "1789",
      "duration_years": 297.0
    },
    {
      "number": 5,
      "name": "Modern period",
      "start": "1789",
      "end": "2025",
      "duration_years": 236.0
    }
  ],
  "years_between_events": [
    {
      "from": 1,
      "to": 2,
      "years": 6200.0
    },
    {
      "from": 2,
      "to": 3,
      "years": 3775.0
    },
    {
      "from": 3,
      "to": 4,
      "years": 1016.0
    },
    {
      "from": 4,
      "to": 5,
      "years": 297.0
    }
  ]
}
```

</details>

## timing_diagram

Timing diagrams of logic signals: inputs and clocks as waves, outputs computed from gates or D, T, JK and SR flip-flops on rising or falling edges, blank outputs for exercises

<a id="timing_diagram-counter-t-flip-flops"></a>
### Counter t flip flops

![timing_diagram / counter_t_flip_flops](timing_diagram/counter_t_flip_flops.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "3-bit counter with T flip-flops",
  "clock": {
    "name": "CLK"
  },
  "outputs": [
    {
      "name": "Q0",
      "type": "T",
      "t": "1"
    },
    {
      "name": "Q1",
      "type": "T",
      "t": "Q0"
    },
    {
      "name": "Q2",
      "type": "T",
      "t": "Q0.Q1"
    }
  ],
  "steps": 18
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "steps": 18,
  "waves": {
    "CLK": "010101010101010101",
    "Q0": "011001100110011001",
    "Q1": "000111100001111000",
    "Q2": "000000011111111000"
  },
  "clock": {
    "name": "CLK",
    "period_slots": 2,
    "rising_edges": [
      1,
      3,
      5,
      7,
      9,
      11,
      13,
      15,
      17
    ],
    "falling_edges": [
      2,
      4,
      6,
      8,
      10,
      12,
      14,
      16
    ]
  },
  "flip_flops": {
    "Q0": {
      "type": "T",
      "clock": "CLK",
      "edge": "rising",
      "inputs": {
        "T": "1"
      },
      "states_after_edges": "101010101"
    },
    "Q1": {
      "type": "T",
      "clock": "CLK",
      "edge": "rising",
      "inputs": {
        "T": "Q0"
      },
      "states_after_edges": "011001100"
    },
    "Q2": {
      "type": "T",
      "clock": "CLK",
      "edge": "rising",
      "inputs": {
        "T": "Q0.Q1"
      },
      "states_after_edges": "000111100"
    }
  },
  "state_sequence": {
    "bits_msb_first": [
      "Q2",
      "Q1",
      "Q0"
    ],
    "values": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      0,
      1
    ]
  }
}
```

</details>

<a id="timing_diagram-d-flip-flop"></a>
### D flip flop

![timing_diagram / d_flip_flop](timing_diagram/d_flip_flop.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "D flip-flop on the rising edge",
  "clock": {
    "name": "CLK",
    "period": 4
  },
  "signals": {
    "D": "0001111100011111000011"
  },
  "outputs": [
    {
      "name": "Q",
      "flip_flop": {
        "type": "D",
        "d": "D",
        "initial": "x"
      }
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "steps": 22,
  "waves": {
    "CLK": "0011001100110011001100",
    "D": "0001111100011111000011",
    "Q": "xx00001111000011110000"
  },
  "clock": {
    "name": "CLK",
    "period_slots": 4,
    "rising_edges": [
      2,
      6,
      10,
      14,
      18
    ],
    "falling_edges": [
      4,
      8,
      12,
      16,
      20
    ]
  },
  "flip_flops": {
    "Q": {
      "type": "D",
      "clock": "CLK",
      "edge": "rising",
      "inputs": {
        "D": "D"
      },
      "states_after_edges": "01010"
    }
  }
}
```

</details>

<a id="timing_diagram-gates-half-adder"></a>
### Gates half adder

![timing_diagram / gates_half_adder](timing_diagram/gates_half_adder.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Half adder: sum and carry",
  "signals": {
    "A": "0011001101",
    "B": "0101010111"
  },
  "outputs": {
    "S": "A xor B",
    "C": "A.B"
  },
  "show": {
    "values": true,
    "time": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "steps": 10,
  "waves": {
    "A": "0011001101",
    "B": "0101010111",
    "S": "0110011010",
    "C": "0001000101"
  },
  "expressions": {
    "S": "A xor B",
    "C": "A.B"
  }
}
```

</details>

<a id="timing_diagram-jk-falling-edge"></a>
### Jk falling edge

![timing_diagram / jk_falling_edge](timing_diagram/jk_falling_edge.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "JK flip-flop on the falling edge",
  "clock": "H",
  "signals": {
    "J": "1111000011111111",
    "K": "0000111111110000"
  },
  "outputs": {
    "Q": {
      "type": "JK",
      "j": "J",
      "k": "K",
      "edge": "falling"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "steps": 16,
  "waves": {
    "H": "0101010101010101",
    "J": "1111000011111111",
    "K": "0000111111110000",
    "Q": "0011110000110011"
  },
  "clock": {
    "name": "H",
    "period_slots": 2,
    "rising_edges": [
      1,
      3,
      5,
      7,
      9,
      11,
      13,
      15
    ],
    "falling_edges": [
      2,
      4,
      6,
      8,
      10,
      12,
      14
    ]
  },
  "flip_flops": {
    "Q": {
      "type": "JK",
      "clock": "H",
      "edge": "falling",
      "inputs": {
        "J": "J",
        "K": "K"
      },
      "states_after_edges": "1100101"
    }
  }
}
```

</details>

<a id="timing_diagram-ripple-divider"></a>
### Ripple divider

![timing_diagram / ripple_divider](timing_diagram/ripple_divider.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Ripple counter: dividing the clock by 2 and by 4",
  "clock": {
    "name": "CLK"
  },
  "outputs": [
    {
      "name": "Q1",
      "type": "D",
      "d": "Q1'"
    },
    {
      "name": "Q2",
      "type": "D",
      "d": "Q2'",
      "clock": "Q1",
      "edge": "falling"
    }
  ],
  "steps": 18
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "steps": 18,
  "waves": {
    "CLK": "010101010101010101",
    "Q1": "011001100110011001",
    "Q2": "000111100001111000"
  },
  "clock": {
    "name": "CLK",
    "period_slots": 2,
    "rising_edges": [
      1,
      3,
      5,
      7,
      9,
      11,
      13,
      15,
      17
    ],
    "falling_edges": [
      2,
      4,
      6,
      8,
      10,
      12,
      14,
      16
    ]
  },
  "flip_flops": {
    "Q1": {
      "type": "D",
      "clock": "CLK",
      "edge": "rising",
      "inputs": {
        "D": "Q1'"
      },
      "states_after_edges": "101010101"
    },
    "Q2": {
      "type": "D",
      "clock": "Q1",
      "edge": "falling",
      "inputs": {
        "D": "Q2'"
      },
      "states_after_edges": "1010"
    }
  },
  "state_sequence": {
    "bits_msb_first": [
      "Q2",
      "Q1"
    ],
    "values": [
      0,
      1,
      2,
      3,
      0,
      1,
      2,
      3,
      0,
      1
    ]
  }
}
```

</details>

<a id="timing_diagram-timing-statement"></a>
### Timing statement

![timing_diagram / timing_statement](timing_diagram/timing_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: draw Q, the D flip-flop starting at 0",
  "clock": {
    "name": "CLK",
    "period": 4
  },
  "signals": {
    "D": "0001111100000111111100"
  },
  "outputs": [
    {
      "name": "Q",
      "flip_flop": {
        "type": "D",
        "d": "D"
      }
    }
  ],
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "steps": 22,
  "waves": {
    "CLK": "0011001100110011001100",
    "D": "0001111100000111111100",
    "Q": "0000001111000011111111"
  },
  "clock": {
    "name": "CLK",
    "period_slots": 4,
    "rising_edges": [
      2,
      6,
      10,
      14,
      18
    ],
    "falling_edges": [
      4,
      8,
      12,
      16,
      20
    ]
  },
  "flip_flops": {
    "Q": {
      "type": "D",
      "clock": "CLK",
      "edge": "rising",
      "inputs": {
        "D": "D"
      },
      "states_after_edges": "01011"
    }
  }
}
```

</details>

## transient

Transient regimes: charge and discharge of a capacitor, current in a coil, free oscillations of an RLC circuit (damped, critical, aperiodic), with time constants, periods and energies computed and the curves of voltages and currents.

<a id="transient-lc-energies-french"></a>
### Lc energies french

![transient / lc_energies_french](transient/lc_energies_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "rlc",
    "U0": 6,
    "L": 0.2,
    "C": 5e-06,
    "curves": [
      "u_C",
      "i",
      "energies"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rlc",
  "regime": "undamped oscillations",
  "formulas": {
    "period": "T0 = 2 pi sqrt(L C)",
    "critical_resistance": "Rc = 2 sqrt(L / C)",
    "equation": "L C u'' + R C u' + u = 0",
    "energy": "W = C u^2 / 2 + L i^2 / 2"
  },
  "natural_period_s": 0.006283,
  "natural_frequency_Hz": 159.2,
  "critical_resistance_ohm": 400.0,
  "initial_energy_J": 9e-05,
  "period_s": 0.006283,
  "largest_current_A": 0.03
}
```

</details>

<a id="transient-rc-capacitance-to-find"></a>
### Rc capacitance to find

![transient / rc_capacitance_to_find](transient/rc_capacitance_to_find.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "rc",
    "process": "discharge",
    "E": "10 V",
    "R": "20 kΩ",
    "C": "100 µF",
    "curves": [
      "u_C"
    ],
    "points": [
      [
        0,
        10
      ],
      [
        1,
        6.1
      ],
      [
        2,
        3.7
      ],
      [
        3,
        2.2
      ],
      [
        4,
        1.4
      ],
      [
        6,
        0.5
      ]
    ],
    "view": "graph",
    "show": {
      "tangent": false,
      "marks": false
    }
  },
  "grid": true,
  "unknown": [
    "C"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rc",
  "process": "discharge",
  "formulas": {
    "time_constant": "tau = R C",
    "charge": "u_C = E (1 - exp(-t/tau)), i = (E/R) exp(-t/tau)",
    "discharge": "u_C = E exp(-t/tau), i = -(E/R) exp(-t/tau)",
    "energy": "W = C E^2 / 2"
  },
  "time_constant_s": 2.0,
  "largest_current_A": 0.0005,
  "u_C_at_tau_V": 3.679,
  "charge_at_99_percent_after_s": 9.21,
  "largest_charge_C": 0.001,
  "energy_stored_J": 0.005,
  "half_life_s": 1.386
}
```

</details>

<a id="transient-rc-charge"></a>
### Rc charge

![transient / rc_charge](transient/rc_charge.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "rc",
    "E": 12,
    "R": 10000,
    "C": 0.0001
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rc",
  "process": "charge",
  "formulas": {
    "time_constant": "tau = R C",
    "charge": "u_C = E (1 - exp(-t/tau)), i = (E/R) exp(-t/tau)",
    "discharge": "u_C = E exp(-t/tau), i = -(E/R) exp(-t/tau)",
    "energy": "W = C E^2 / 2"
  },
  "time_constant_s": 1.0,
  "largest_current_A": 0.0012,
  "u_C_at_tau_V": 7.585,
  "charge_at_99_percent_after_s": 4.605,
  "largest_charge_C": 0.0012,
  "energy_stored_J": 0.0072,
  "half_life_s": 0.6931
}
```

</details>

<a id="transient-rc-discharge-french"></a>
### Rc discharge french

![transient / rc_discharge_french](transient/rc_discharge_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "scene": {
    "type": "rc",
    "process": "discharge",
    "E": 6,
    "R": 2200,
    "tau": 0.0484,
    "curves": [
      "u_C"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rc",
  "process": "discharge",
  "formulas": {
    "time_constant": "tau = R C",
    "charge": "u_C = E (1 - exp(-t/tau)), i = (E/R) exp(-t/tau)",
    "discharge": "u_C = E exp(-t/tau), i = -(E/R) exp(-t/tau)",
    "energy": "W = C E^2 / 2"
  },
  "time_constant_s": 0.0484,
  "largest_current_A": 0.002727,
  "u_C_at_tau_V": 2.207,
  "charge_at_99_percent_after_s": 0.2229,
  "largest_charge_C": 0.000132,
  "energy_stored_J": 0.000396,
  "half_life_s": 0.03355,
  "computed": {
    "capacitance": 2.2e-05
  }
}
```

</details>

<a id="transient-rc-square-wave"></a>
### Rc square wave

![transient / rc_square_wave](transient/rc_square_wave.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "rc",
    "process": "charge_discharge",
    "E": 5,
    "R": 1000,
    "C": 1e-06,
    "curves": [
      "u_C",
      "i"
    ],
    "show": {
      "tangent": false
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rc",
  "process": "charge_discharge",
  "formulas": {
    "time_constant": "tau = R C",
    "charge": "u_C = E (1 - exp(-t/tau)), i = (E/R) exp(-t/tau)",
    "discharge": "u_C = E exp(-t/tau), i = -(E/R) exp(-t/tau)",
    "energy": "W = C E^2 / 2"
  },
  "time_constant_s": 0.001,
  "largest_current_A": 0.005,
  "u_C_at_tau_V": 3.161,
  "charge_at_99_percent_after_s": 0.004605,
  "largest_charge_C": 5e-06,
  "energy_stored_J": 1.25e-05,
  "half_life_s": 0.0006931
}
```

</details>

<a id="transient-rc-statement"></a>
### Rc statement

![transient / rc_statement](transient/rc_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": true,
  "scene": {
    "type": "rc",
    "E": 9,
    "R": 4700,
    "C": 2.2e-05,
    "curves": [
      "u_C",
      "i"
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rc",
  "process": "charge",
  "formulas": {
    "time_constant": "tau = R C",
    "charge": "u_C = E (1 - exp(-t/tau)), i = (E/R) exp(-t/tau)",
    "discharge": "u_C = E exp(-t/tau), i = -(E/R) exp(-t/tau)",
    "energy": "W = C E^2 / 2"
  },
  "time_constant_s": 0.1034,
  "largest_current_A": 0.001915,
  "u_C_at_tau_V": 5.689,
  "charge_at_99_percent_after_s": 0.4762,
  "largest_charge_C": 0.000198,
  "energy_stored_J": 0.000891,
  "half_life_s": 0.07167
}
```

</details>

<a id="transient-rc-three-resistances-french"></a>
### Rc three resistances french

![transient / rc_three_resistances_french](transient/rc_three_resistances_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "rc",
    "E": "6 V",
    "R": "1 kΩ",
    "other_resistances": [
      "2 kΩ",
      "5 kΩ"
    ],
    "C": "1 µF",
    "curves": [
      "u_C"
    ]
  },
  "grid": true,
  "language": "fr"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rc",
  "process": "charge",
  "formulas": {
    "time_constant": "tau = R C",
    "charge": "u_C = E (1 - exp(-t/tau)), i = (E/R) exp(-t/tau)",
    "discharge": "u_C = E exp(-t/tau), i = -(E/R) exp(-t/tau)",
    "energy": "W = C E^2 / 2"
  },
  "time_constant_s": 0.001,
  "largest_current_A": 0.006,
  "u_C_at_tau_V": 3.793,
  "charge_at_99_percent_after_s": 0.004605,
  "largest_charge_C": 6e-06,
  "energy_stored_J": 1.8e-05,
  "half_life_s": 0.0006931,
  "other_resistances": [
    {
      "resistance_ohm": 2000.0,
      "time_constant_s": 0.002
    },
    {
      "resistance_ohm": 5000.0,
      "time_constant_s": 0.005
    }
  ]
}
```

</details>

<a id="transient-rl-current-settles"></a>
### Rl current settles

![transient / rl_current_settles](transient/rl_current_settles.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "rl",
    "E": 6,
    "R": 50,
    "r": 10,
    "L": 0.3
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rl",
  "process": "on",
  "formulas": {
    "time_constant": "tau = L / (R + r)",
    "on": "i = (E/(R + r)) (1 - exp(-t/tau))",
    "off": "i = (E/(R + r)) exp(-t/tau)",
    "energy": "W = L I^2 / 2"
  },
  "time_constant_s": 0.005,
  "steady_current_A": 0.1,
  "current_at_tau_A": 0.06321,
  "energy_stored_J": 0.0015,
  "settled_99_percent_after_s": 0.02303,
  "steady_voltage_of_the_coil_V": 1.0
}
```

</details>

<a id="transient-rl-on-and-off-french"></a>
### Rl on and off french

![transient / rl_on_and_off_french](transient/rl_on_and_off_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "type": "rl",
  "process": "on_off",
  "emf": 12,
  "resistance": 100,
  "inductance": 0.5,
  "curves": [
    "i"
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rl",
  "process": "on_off",
  "formulas": {
    "time_constant": "tau = L / (R + r)",
    "on": "i = (E/(R + r)) (1 - exp(-t/tau))",
    "off": "i = (E/(R + r)) exp(-t/tau)",
    "energy": "W = L I^2 / 2"
  },
  "time_constant_s": 0.005,
  "steady_current_A": 0.12,
  "current_at_tau_A": 0.07585,
  "energy_stored_J": 0.0036,
  "settled_99_percent_after_s": 0.02303
}
```

</details>

<a id="transient-rlc-damped"></a>
### Rlc damped

![transient / rlc_damped](transient/rlc_damped.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "results": true,
  "scene": {
    "type": "rlc",
    "U0": 10,
    "R": 40,
    "L": 0.1,
    "C": 1e-06
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rlc",
  "regime": "damped oscillations",
  "formulas": {
    "period": "T0 = 2 pi sqrt(L C)",
    "critical_resistance": "Rc = 2 sqrt(L / C)",
    "equation": "L C u'' + R C u' + u = 0",
    "energy": "W = C u^2 / 2 + L i^2 / 2"
  },
  "natural_period_s": 0.001987,
  "natural_frequency_Hz": 503.3,
  "critical_resistance_ohm": 632.5,
  "initial_energy_J": 5e-05,
  "pseudo_period_s": 0.001991,
  "logarithmic_decrement": 0.3982,
  "maxima_V": [
    6.715,
    4.51,
    3.028
  ],
  "largest_current_A": 0.02874
}
```

</details>

<a id="transient-rlc-three-regimes"></a>
### Rlc three regimes

![transient / rlc_three_regimes](transient/rlc_three_regimes.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "rlc",
    "U0": 10,
    "R": 80,
    "L": 0.1,
    "C": 1e-06,
    "other_resistances": [
      632.46,
      2000
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "scene": "rlc",
  "regime": "damped oscillations",
  "formulas": {
    "period": "T0 = 2 pi sqrt(L C)",
    "critical_resistance": "Rc = 2 sqrt(L / C)",
    "equation": "L C u'' + R C u' + u = 0",
    "energy": "W = C u^2 / 2 + L i^2 / 2"
  },
  "natural_period_s": 0.001987,
  "natural_frequency_Hz": 503.3,
  "critical_resistance_ohm": 632.5,
  "initial_energy_J": 5e-05,
  "pseudo_period_s": 0.002003,
  "logarithmic_decrement": 0.8012,
  "maxima_V": [
    4.488,
    2.014,
    0.9039
  ],
  "largest_current_A": 0.0263,
  "other_resistances": [
    {
      "resistance_ohm": 632.46,
      "regime": "critical"
    },
    {
      "resistance_ohm": 2000.0,
      "regime": "aperiodic"
    }
  ]
}
```

</details>

## truth_table

Truth tables of Boolean expressions or minterms, with intermediate columns, don't cares, the canonical forms and the simplified sum of products and product of sums

<a id="truth_table-alarm-true-false"></a>
### Alarm true false

![truth_table / alarm_true_false](truth_table/alarm_true_false.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Car alarm: door open (D), engine on (E), belt fastened (B)",
  "variables": [
    "D",
    "E",
    "B"
  ],
  "outputs": {
    "Alarm": "D.E + E.B'"
  },
  "values": "TF"
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "D",
    "E",
    "B"
  ],
  "rows": 8,
  "outputs": {
    "Alarm": {
      "minterms": [
        2,
        6,
        7
      ],
      "maxterms": [
        0,
        1,
        3,
        4,
        5
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(2, 6, 7)",
      "canonical_pos": "product M(0, 1, 3, 4, 5)",
      "minimal_sop": "DE + EB'",
      "minimal_pos": "E.(D + B')",
      "terms": 2,
      "literals": 4
    }
  }
}
```

</details>

<a id="truth_table-de-morgan"></a>
### De morgan

![truth_table / de_morgan](truth_table/de_morgan.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "De Morgan's law: NOT (A AND B) = NOT A OR NOT B",
  "variables": [
    "A",
    "B"
  ],
  "outputs": {
    "X": "(A.B)'",
    "Y": "A' + B'"
  },
  "columns": [
    "A.B",
    "A'",
    "B'"
  ],
  "show": {
    "minimal": false,
    "highlight": false
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B"
  ],
  "rows": 4,
  "outputs": {
    "X": {
      "minterms": [
        0,
        1,
        2
      ],
      "maxterms": [
        3
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(0, 1, 2)",
      "canonical_pos": "product M(3)",
      "minimal_sop": "A' + B'",
      "minimal_pos": "(A' + B')",
      "terms": 2,
      "literals": 2
    },
    "Y": {
      "minterms": [
        0,
        1,
        2
      ],
      "maxterms": [
        3
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(0, 1, 2)",
      "canonical_pos": "product M(3)",
      "minimal_sop": "A' + B'",
      "minimal_pos": "(A' + B')",
      "terms": 2,
      "literals": 2
    }
  }
}
```

</details>

<a id="truth_table-from-minterms"></a>
### From minterms

![truth_table / from_minterms](truth_table/from_minterms.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "A function given by its minterms, with a don't-care",
  "variables": [
    "A",
    "B",
    "C"
  ],
  "outputs": [
    {
      "name": "F",
      "minterms": [
        1,
        3,
        4,
        6
      ],
      "dont_cares": [
        7
      ]
    }
  ],
  "show": {
    "canonical": true,
    "pos": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C"
  ],
  "rows": 8,
  "outputs": {
    "F": {
      "minterms": [
        1,
        3,
        4,
        6
      ],
      "maxterms": [
        0,
        2,
        5
      ],
      "dont_cares": [
        7
      ],
      "canonical_sop": "sum m(1, 3, 4, 6) + d(7)",
      "canonical_pos": "product M(0, 2, 5)",
      "minimal_sop": "AC' + A'C",
      "minimal_pos": "(A' + C').(A + C)",
      "terms": 2,
      "literals": 4
    }
  }
}
```

</details>

<a id="truth_table-full-adder"></a>
### Full adder

![truth_table / full_adder](truth_table/full_adder.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Full adder",
  "variables": [
    "A",
    "B",
    "Cin"
  ],
  "outputs": {
    "S": "A xor B xor Cin",
    "Cout": "A.B + Cin.(A xor B)"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "Cin"
  ],
  "rows": 8,
  "outputs": {
    "S": {
      "minterms": [
        1,
        2,
        4,
        7
      ],
      "maxterms": [
        0,
        3,
        5,
        6
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(1, 2, 4, 7)",
      "canonical_pos": "product M(0, 3, 5, 6)",
      "minimal_sop": "A.B.Cin + A.B'.Cin' + A'.B.Cin' + A'.B'.Cin",
      "minimal_pos": "(A' + B' + Cin).(A' + B + Cin').(A + B' + Cin').(A + B + Cin)",
      "terms": 4,
      "literals": 12
    },
    "Cout": {
      "minterms": [
        3,
        5,
        6,
        7
      ],
      "maxterms": [
        0,
        1,
        2,
        4
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(3, 5, 6, 7)",
      "canonical_pos": "product M(0, 1, 2, 4)",
      "minimal_sop": "A.B + A.Cin + B.Cin",
      "minimal_pos": "(A + B).(A + Cin).(B + Cin)",
      "terms": 3,
      "literals": 6
    }
  }
}
```

</details>

<a id="truth_table-majority-vote"></a>
### Majority vote

![truth_table / majority_vote](truth_table/majority_vote.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Majority of three voters",
  "variables": [
    "A",
    "B",
    "C"
  ],
  "outputs": [
    {
      "name": "M",
      "expression": "AB + AC + BC"
    }
  ],
  "show": {
    "steps": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C"
  ],
  "rows": 8,
  "outputs": {
    "M": {
      "minterms": [
        3,
        5,
        6,
        7
      ],
      "maxterms": [
        0,
        1,
        2,
        4
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(3, 5, 6, 7)",
      "canonical_pos": "product M(0, 1, 2, 4)",
      "minimal_sop": "AB + AC + BC",
      "minimal_pos": "(A + B).(A + C).(B + C)",
      "terms": 3,
      "literals": 6
    }
  }
}
```

</details>

<a id="truth_table-truth-statement"></a>
### Truth statement

![truth_table / truth_statement](truth_table/truth_statement.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "title": "Exercise: complete the truth table",
  "variables": [
    "A",
    "B",
    "C"
  ],
  "outputs": {
    "F": "A'B + AC'"
  },
  "statement": true
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "variables": [
    "A",
    "B",
    "C"
  ],
  "rows": 8,
  "outputs": {
    "F": {
      "minterms": [
        2,
        3,
        4,
        6
      ],
      "maxterms": [
        0,
        1,
        5,
        7
      ],
      "dont_cares": [],
      "canonical_sop": "sum m(2, 3, 4, 6)",
      "canonical_pos": "product M(0, 1, 5, 7)",
      "minimal_sop": "AC' + A'B",
      "minimal_pos": "(A' + C').(A + B)",
      "terms": 2,
      "literals": 4
    }
  }
}
```

</details>

## variation

Variation tables: derivative sign, arrows, extrema, asymptotes, forbidden values.

<a id="variation-cubic-inflection"></a>
### Cubic inflection

![variation / cubic_inflection](variation/cubic_inflection.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f'(x)": 1,
    "f(x)": 2.5
  },
  "x_values": [
    "-\\infty",
    "+\\infty"
  ],
  "lines": [
    {
      "type": "sign",
      "contents": [
        "+"
      ],
      "separators": [
        "",
        ""
      ]
    },
    {
      "type": "variation",
      "points": [
        {
          "type": "start",
          "y": "-\\infty"
        },
        {
          "type": "end",
          "y": "+\\infty"
        }
      ]
    }
  ],
  "intermediate_values": [
    {
      "on_interval": [
        "-\\infty",
        "+\\infty"
      ],
      "position": 0.5,
      "point_x": "0",
      "point_y": "0"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(-\\infty, +\\infty)"
  ],
  "decreasing_on": [],
  "extrema": [],
  "vertical_asymptotes": [],
  "limits": {
    "x -> -\\infty": "-\\infty",
    "x -> +\\infty": "+\\infty"
  }
}
```

</details>

<a id="variation-intermediate-value-theorem"></a>
### Intermediate value theorem

![variation / intermediate_value_theorem](variation/intermediate_value_theorem.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f'(x)": 1,
    "f(x) = 3x^2-2x-1": 2.5
  },
  "x_values": [
    "-1",
    "\\frac{1}{3}",
    "2"
  ],
  "lines": [
    {
      "type": "sign",
      "contents": [
        "-",
        "+"
      ],
      "separators": [
        "",
        "z",
        ""
      ]
    },
    {
      "type": "variation",
      "points": [
        {
          "type": "start",
          "y": "4"
        },
        {
          "type": "min",
          "y": "-\\frac{4}{3}"
        },
        {
          "type": "end",
          "y": "7"
        }
      ]
    }
  ],
  "intermediate_values": [
    {
      "on_interval": [
        "\\frac{1}{3}",
        "2"
      ],
      "position": 0.45,
      "point_x": "\\alpha",
      "point_y": "0"
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(\\frac{1}{3}, 2)"
  ],
  "decreasing_on": [
    "(-1, \\frac{1}{3})"
  ],
  "extrema": [
    {
      "type": "local minimum",
      "x": "\\frac{1}{3}",
      "value": "-\\frac{4}{3}"
    }
  ],
  "vertical_asymptotes": [],
  "limits": {}
}
```

</details>

<a id="variation-logarithm"></a>
### Logarithm

![variation / logarithm](variation/logarithm.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f'(x)": 1,
    "f(x) = \\ln x - x": 2.5
  },
  "x_values": [
    "0",
    "1",
    "+\\infty"
  ],
  "lines": [
    {
      "type": "sign",
      "contents": [
        "+",
        "-"
      ],
      "separators": [
        "d",
        "z",
        ""
      ]
    },
    {
      "type": "variation",
      "points": [
        {
          "type": "forbidden_start",
          "y": "-\\infty"
        },
        {
          "type": "max",
          "y": "-1"
        },
        {
          "type": "end",
          "y": "-\\infty"
        }
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(0, 1)"
  ],
  "decreasing_on": [
    "(1, +\\infty)"
  ],
  "extrema": [
    {
      "type": "local maximum",
      "x": "1",
      "value": "-1"
    }
  ],
  "vertical_asymptotes": [],
  "limits": {
    "x -> +\\infty": "-\\infty",
    "x -> 0^+": "-\\infty"
  }
}
```

</details>

<a id="variation-rational-asymptote"></a>
### Rational asymptote

![variation / rational_asymptote](variation/rational_asymptote.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f'(x)": 1,
    "f(x)": 2.5
  },
  "x_values": [
    "-\\infty",
    "1",
    "2",
    "3",
    "+\\infty"
  ],
  "lines": [
    {
      "type": "sign",
      "contents": [
        "+",
        "-",
        "-",
        "+"
      ],
      "separators": [
        "",
        "z",
        "d",
        "z",
        ""
      ]
    },
    {
      "type": "variation",
      "points": [
        {
          "type": "start",
          "y": "-\\infty"
        },
        {
          "type": "max",
          "y": "1"
        },
        {
          "type": "discontinuity",
          "y_left": "-\\infty",
          "y_right": "+\\infty"
        },
        {
          "type": "min",
          "y": "5"
        },
        {
          "type": "end",
          "y": "+\\infty"
        }
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(-\\infty, 1)",
    "(3, +\\infty)"
  ],
  "decreasing_on": [
    "(1, 2)",
    "(2, 3)"
  ],
  "extrema": [
    {
      "type": "local maximum",
      "x": "1",
      "value": "1"
    },
    {
      "type": "local minimum",
      "x": "3",
      "value": "5"
    }
  ],
  "vertical_asymptotes": [
    "2"
  ],
  "limits": {
    "x -> -\\infty": "-\\infty",
    "x -> +\\infty": "+\\infty",
    "x -> 2^-": "-\\infty",
    "x -> 2^+": "+\\infty"
  }
}
```

</details>

<a id="variation-square-without-derivative"></a>
### Square without derivative

![variation / square_without_derivative](variation/square_without_derivative.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "labels": {
    "x": 1,
    "f(x) = x^2": 2
  },
  "x_values": [
    "-3",
    "0",
    "3"
  ],
  "lines": [
    {
      "type": "variation",
      "points": [
        {
          "type": "start",
          "y": "9"
        },
        {
          "type": "min",
          "y": "0"
        },
        {
          "type": "end",
          "y": "9"
        }
      ]
    }
  ]
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "increasing_on": [
    "(0, 3)"
  ],
  "decreasing_on": [
    "(-3, 0)"
  ],
  "extrema": [
    {
      "type": "local minimum",
      "x": "0",
      "value": "0"
    }
  ],
  "vertical_asymptotes": [],
  "limits": {}
}
```

</details>
