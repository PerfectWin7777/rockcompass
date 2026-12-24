# stereochemistry

Molecules in space: an asymmetric carbon with wedges and its mirror image, Fischer projections of sugars and amino acids, Newman projections, the energy of a rotation, Z and E isomers, cyclohexane chairs. R, S, Z and E are computed from the groups.

[All the tools](../README.md) · [Guide of `stereochemistry`](../../../src/rockcompass/tools/stereochemistry/guide.md)

[Axial equatorial](#axial-equatorial) · [But 2 ene isomers](#but-2-ene-isomers) · [Butane newman french](#butane-newman-french) · [Butane rotation energy](#butane-rotation-energy) · [Complete](#complete) · [D glucose](#d-glucose) · [Fructose mirror](#fructose-mirror) · [L alanine french](#l-alanine-french) · [Lactic acid pair french](#lactic-acid-pair-french) · [Methylcyclohexane flip french](#methylcyclohexane-flip-french) · [Priorities and rotation](#priorities-and-rotation) · [Tartaric acid isomers french](#tartaric-acid-isomers-french) · [Z e priorities](#z-e-priorities)

## Axial equatorial

![stereochemistry / axial_equatorial](axial_equatorial.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "width": 8,
  "scene": {
    "type": "chair",
    "show_numbers": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{}
```

</details>

## But 2 ene isomers

![stereochemistry / but_2_ene_isomers](but_2_ene_isomers.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "alkene",
    "label": "but-2-ene",
    "pair": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "left": [
    "CH3",
    "H"
  ],
  "right": [
    "CH3",
    "H"
  ],
  "configuration": "Z",
  "first_on_each_carbon": [
    "CH3",
    "CH3"
  ]
}
```

</details>

## Butane newman french

![stereochemistry / butane_newman_french](butane_newman_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "width": 14,
  "scene": {
    "type": "newman",
    "molecule": "butane",
    "angles": [
      0,
      60,
      120,
      180
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "front": [
    "CH3",
    "H",
    "H"
  ],
  "back": [
    "CH3",
    "H",
    "H"
  ],
  "conformations": [
    {
      "angle_deg": 0.0,
      "conformation": "eclipsed",
      "strain_kJ_per_mol": 19.0
    },
    {
      "angle_deg": 60.0,
      "conformation": "gauche",
      "strain_kJ_per_mol": 3.8
    },
    {
      "angle_deg": 120.0,
      "conformation": "eclipsed",
      "strain_kJ_per_mol": 16.0
    },
    {
      "angle_deg": 180.0,
      "conformation": "anti",
      "strain_kJ_per_mol": 0.0
    }
  ]
}
```

</details>

## Butane rotation energy

![stereochemistry / butane_rotation_energy](butane_rotation_energy.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "width": 14,
  "scene": {
    "type": "rotation",
    "molecule": "butane"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "energies_kJ_per_mol": {
    "0": 19.0,
    "60": 3.8,
    "120": 16.0,
    "180": 0.0,
    "240": 16.0,
    "300": 3.8
  },
  "conformations": {
    "0": "eclipsed",
    "60": "gauche",
    "120": "eclipsed",
    "180": "anti",
    "240": "eclipsed",
    "300": "gauche"
  },
  "barrier_kJ_per_mol": 19.0,
  "source": "strain of eclipsed and gauche groups: H/H 4.0, H/CH3 6.0, CH3/CH3 11.0, gauche CH3/CH3 3.8 kJ/mol (OpenStax, Organic Chemistry)"
}
```

</details>

## Complete

![stereochemistry / complete](complete.png)

<details><summary>Specification (JSON)</summary>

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
    "bonds": {
      "width": 1.1
    },
    "wedge": {
      "color": "black",
      "size": 1.1
    },
    "hashed_bond": {
      "color": "gray!80!black",
      "count": 8
    },
    "group_OH": {
      "color": "red!80!black",
      "bold": true
    },
    "group_COOH": {
      "color": "blue!70!black"
    },
    "group_CH3": {
      "color": "black"
    },
    "priority_badges": {
      "color": "orange!90!black",
      "size": 1
    },
    "rotation_arrow": {
      "color": "teal",
      "width": 1,
      "head": 1.1
    },
    "mirror": {
      "color": "gray",
      "line": "dashed"
    },
    "mirror_name": {
      "italic": true
    },
    "molecule_name": {
      "size": 10
    },
    "text": {
      "size": 10,
      "font": "serif"
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "groups": {
    "up": "CH3",
    "left": "COOH",
    "front": "OH",
    "back": "H"
  },
  "configuration": "R",
  "chiral": true,
  "priorities": [
    "OH",
    "COOH",
    "CH3",
    "H"
  ],
  "mirror_image": "S",
  "relation": "enantiomers"
}
```

</details>

## D glucose

![stereochemistry / d_glucose](d_glucose.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "width": 7,
  "scene": {
    "type": "fischer",
    "molecule": "D-glucose",
    "show_numbers": true,
    "show_series": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "molecule": "glucose",
  "configuration": "(2R,3S,4R,5R)",
  "series": "D",
  "meso": false,
  "asymmetric_carbons": 4
}
```

</details>

## Fructose mirror

![stereochemistry / fructose_mirror](fructose_mirror.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "fischer",
    "molecule": "D-fructose",
    "pair": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "molecule": "fructose",
  "configuration": "(3S,4R,5R)",
  "series": "D",
  "meso": false,
  "asymmetric_carbons": 3,
  "mirror_image": "(3R,4S,5S)",
  "relation": "enantiomers"
}
```

</details>

## L alanine french

![stereochemistry / l_alanine_french](l_alanine_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "width": 6,
  "scene": {
    "type": "fischer",
    "molecule": "L-alanine"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "molecule": "alanine",
  "configuration": "(S)",
  "series": "L",
  "meso": false,
  "asymmetric_carbons": 1
}
```

</details>

## Lactic acid pair french

![stereochemistry / lactic_acid_pair_french](lactic_acid_pair_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "center",
    "molecule": "lactic acid",
    "configuration": "R",
    "pair": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "groups": {
    "up": "CH3",
    "left": "COOH",
    "front": "OH",
    "back": "H"
  },
  "configuration": "R",
  "chiral": true,
  "priorities": [
    "OH",
    "COOH",
    "CH3",
    "H"
  ],
  "mirror_image": "S",
  "relation": "enantiomers"
}
```

</details>

## Methylcyclohexane flip french

![stereochemistry / methylcyclohexane_flip_french](methylcyclohexane_flip_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "chair",
    "substituents": [
      {
        "position": 1,
        "group": "CH3",
        "place": "axial"
      }
    ],
    "flip": true,
    "show_hydrogens": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "substituents": [
    {
      "position": 1,
      "group": "CH3",
      "side": "up",
      "first_chair": "axial",
      "other_chair": "equatorial"
    }
  ],
  "more_stable": "other chair",
  "reason": "the chair with fewer axial groups: an axial group touches the axial hydrogens of the same side"
}
```

</details>

## Priorities and rotation

![stereochemistry / priorities_and_rotation](priorities_and_rotation.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "center",
    "groups": [
      "H",
      "Br",
      "C2H5",
      "CH3"
    ],
    "configuration": "S",
    "show_priorities": true,
    "show_rotation": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "groups": {
    "up": "CH3",
    "left": "Br",
    "front": "C2H5",
    "back": "H"
  },
  "configuration": "S",
  "chiral": true,
  "priorities": [
    "Br",
    "C2H5",
    "CH3",
    "H"
  ]
}
```

</details>

## Tartaric acid isomers french

![stereochemistry / tartaric_acid_isomers_french](tartaric_acid_isomers_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "fischer",
    "molecule": "tartaric acid",
    "all_isomers": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "molecule": "tartaric acid",
  "configuration": "(2R,3R)",
  "series": "L",
  "meso": false,
  "asymmetric_carbons": 2,
  "stereoisomers": [
    {
      "configuration": "(2R,3R)",
      "meso": false
    },
    {
      "configuration": "(2S,3S)",
      "meso": false
    },
    {
      "configuration": "(2R,3S)",
      "meso": true
    }
  ],
  "count": 3
}
```

</details>

## Z e priorities

![stereochemistry / z_e_priorities](z_e_priorities.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "width": 7,
  "scene": {
    "type": "alkene",
    "left": [
      "Cl",
      "CH3"
    ],
    "right": [
      "CH2OH",
      "COOH"
    ],
    "show_priorities": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "left": [
    "Cl",
    "CH3"
  ],
  "right": [
    "CH2OH",
    "COOH"
  ],
  "configuration": "E",
  "first_on_each_carbon": [
    "Cl",
    "COOH"
  ]
}
```

</details>
