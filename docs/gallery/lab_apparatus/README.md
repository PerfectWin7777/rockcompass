# lab_apparatus

Laboratory assemblies in section, their parts named or numbered: titration with a burette and a meter, heating under reflux, simple and fractional distillation, filtration, separating funnel, collection of a gas, steps of a dilution, calorimeter.

[All the tools](../README.md) · [Guide of `lab_apparatus`](../../../src/rockcompass/tools/lab_apparatus/guide.md)

[Buchner french](#buchner-french) · [Calorimeter french](#calorimeter-french) · [Complete](#complete) · [Dilution french](#dilution-french) · [Filtration](#filtration) · [Fractional distillation](#fractional-distillation) · [Hydrogen over water](#hydrogen-over-water) · [Indicator titration french](#indicator-titration-french) · [Ph titration](#ph-titration) · [Reflux french](#reflux-french) · [Reflux numbered](#reflux-numbered) · [Separating funnel french](#separating-funnel-french) · [Steam distillation french](#steam-distillation-french)

## Buchner french

![lab_apparatus / buchner_french](buchner_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "width": 14,
  "scene": {
    "type": "vacuum_filtration",
    "contents": "aspirine",
    "filtrate": "eau"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "assembly": "vacuum_filtration"
}
```

</details>

## Calorimeter french

![lab_apparatus / calorimeter_french](calorimeter_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "calorimeter",
    "contents": "eau, 200 g",
    "body": "bloc de cuivre, 100 g",
    "temperature": 24.5
  },
  "language": "fr",
  "width": 13
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "assembly": "calorimeter"
}
```

</details>

## Complete

![lab_apparatus / complete](complete.png)

<details><summary>Specification (JSON)</summary>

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
    "glassware": {
      "width": 1.1
    },
    "condenser": {
      "label": "bulb condenser"
    },
    "cooling_water": {
      "fill": "cyan!18"
    },
    "solution": {
      "fill": "yellow!45"
    },
    "water_in_arrow": {
      "color": "blue!75!black",
      "width": 1.2
    },
    "water_out_arrow": {
      "color": "red!75!black",
      "width": 1.2
    },
    "heating_mantle": {
      "fill": "gray!35"
    },
    "stand": {
      "fill": "gray!55"
    },
    "clamp": {
      "label_position": "left"
    },
    "boiling_chips": {
      "show": true,
      "fill": "black!50"
    },
    "part_names": {
      "size": 9,
      "color": "black"
    },
    "leaders": {
      "color": "gray!70",
      "width": 0.4
    },
    "leader_dots": {
      "size": 1
    }
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "assembly": "reflux"
}
```

</details>

## Dilution french

![lab_apparatus / dilution_french](dilution_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "results": true,
  "width": 14,
  "scene": {
    "type": "dilution",
    "species": "CuSO4",
    "stock": 0.5,
    "concentration": 0.05,
    "volume": 100
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "assembly": "dilution",
  "stock_mol_L": 0.5,
  "concentration_mol_L": 0.05,
  "volume_mL": 100.0,
  "pipette_mL": 10.0,
  "computed": "pipette",
  "dilution_factor": 10.0
}
```

</details>

## Filtration

![lab_apparatus / filtration](filtration.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "filtration",
    "contents": "BaSO4",
    "filtrate": "NaCl"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "assembly": "filtration"
}
```

</details>

## Fractional distillation

![lab_apparatus / fractional_distillation](fractional_distillation.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "width": 15,
  "scene": {
    "type": "distillation",
    "contents": "ethanol + water",
    "distillate": "ethanol",
    "temperature": 78
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "assembly": "distillation"
}
```

</details>

## Hydrogen over water

![lab_apparatus / hydrogen_over_water](hydrogen_over_water.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "width": 14,
  "scene": {
    "type": "gas_collection",
    "contents": "Zn",
    "funnel": "HCl",
    "gas": "H2",
    "volume": 45
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "assembly": "gas_collection"
}
```

</details>

## Indicator titration french

![lab_apparatus / indicator_titration_french](indicator_titration_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "titration",
    "vessel": "conical_flask",
    "probe": "none",
    "burette": "KMnO4",
    "beaker": "Fe^2+ + H2SO4",
    "volume_added": 6
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "assembly": "titration"
}
```

</details>

## Ph titration

![lab_apparatus / ph_titration](ph_titration.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "scene": {
    "type": "titration",
    "burette": "NaOH, 0.10 mol/L",
    "beaker": "CH3COOH, 20 mL",
    "reading": "4.76",
    "volume_added": 10
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "assembly": "titration"
}
```

</details>

## Reflux french

![lab_apparatus / reflux_french](reflux_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "reflux",
    "contents": "CH3COOH + C2H5OH"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "assembly": "reflux"
}
```

</details>

## Reflux numbered

![lab_apparatus / reflux_numbered](reflux_numbered.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "parts": "numbers",
  "results": true,
  "width": 9,
  "scene": {
    "type": "reflux"
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "assembly": "reflux",
  "key": {
    "1": "water out",
    "2": "clamp",
    "3": "stand",
    "4": "reflux condenser",
    "5": "water in",
    "6": "round-bottom flask",
    "7": "reaction mixture",
    "8": "boiling chips",
    "9": "heating mantle",
    "10": "lab jack"
  }
}
```

</details>

## Separating funnel french

![lab_apparatus / separating_funnel_french](separating_funnel_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "scene": {
    "type": "separating_funnel",
    "layers": [
      {
        "name": "dichlorométhane + I2",
        "density": 1.33,
        "color": "violet"
      },
      {
        "name": "eau",
        "density": 1.0,
        "color": "colourless"
      }
    ]
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "assembly": "separating_funnel",
  "upper_layer": "eau",
  "lower_layer": "dichlorométhane + I2"
}
```

</details>

## Steam distillation french

![lab_apparatus / steam_distillation_french](steam_distillation_french.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "language": "fr",
  "width": 15,
  "scene": {
    "type": "distillation",
    "column": false,
    "contents": "eau + lavande",
    "layers": true
  }
}
```

</details>

<details><summary>Computed facts</summary>

```json
{
  "assembly": "distillation"
}
```

</details>
