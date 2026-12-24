# oscilloscope

The screen of an oscilloscope with one or two signals (sine, square, triangle, sawtooth, rectified), its sensitivities and time base, the period, peak and phase shift read on it, or a Lissajous figure.

[All the tools](../README.md) · [Guide of `oscilloscope`](../../../src/rockcompass/tools/oscilloscope/guide.md)

[Complete](#complete) · [Half rectified french](#half-rectified-french) · [Lissajous ellipse](#lissajous-ellipse) · [Lissajous three two](#lissajous-three-two) · [Phase shift rc](#phase-shift-rc) · [Rectified and dc](#rectified-and-dc) · [Sine readings](#sine-readings) · [Square and triangle](#square-and-triangle) · [Statement french](#statement-french)

## Complete

![oscilloscope / complete](complete.png)

<details><summary>Specification (JSON)</summary>

```json
{
  "statement": false,
  "results": true,
  "width": 9,
  "digits": 3,
  "language": "en",
  "channels": [
    {
      "shape": "sine",
      "amplitude": 6,
      "volts_per_div": 2,
      "offset": 0,
      "phase": 0,
      "position": 0,
      "label": "u"
    },
    {
      "amplitude": 4,
      "volts_per_div": 2,
      "phase": -45,
      "label": "u_C"
    }
  ],
  "frequency": 250,
  "time_per_div": 0.0005,
  "mode": "time",
  "show": {
    "trace": true,
    "settings": true,
    "measures": true,
    "names": true
  },
  "style": {
    "screen": {
      "fill": "cyan!8"
    },
    "signal_1": {
      "color": "blue!80!black",
      "width": 2
    },
    "signal_2": {
      "color": "orange!90!black",
      "width": 2
    },
    "grid": {
      "color": "cyan!50!gray"
    },
    "axes": {
      "color": "gray"
    },
    "Delta_t": {
      "color": "red!80!black"
    },
    "U_m": {
      "color": "blue!80!black"
    },
    "settings": {
      "size": 8
    },
    "results": [
      "T",
      "f",
      "varphi"
    ]
  }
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

## Half rectified french

![oscilloscope / half_rectified_french](half_rectified_french.png)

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

## Lissajous ellipse

![oscilloscope / lissajous_ellipse](lissajous_ellipse.png)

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

## Lissajous three two

![oscilloscope / lissajous_three_two](lissajous_three_two.png)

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

## Phase shift rc

![oscilloscope / phase_shift_rc](phase_shift_rc.png)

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

## Rectified and dc

![oscilloscope / rectified_and_dc](rectified_and_dc.png)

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

## Sine readings

![oscilloscope / sine_readings](sine_readings.png)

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

## Square and triangle

![oscilloscope / square_and_triangle](square_and_triangle.png)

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

## Statement french

![oscilloscope / statement_french](statement_french.png)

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
