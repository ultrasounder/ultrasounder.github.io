---
title: impedance-toolkit
kicker: Field solver
status: Stable
repo: https://github.com/ultrasounder/impedance-toolkit
order: 2
tracks: [hardware]
stack: [Python, NumPy, SciPy, openpyxl]
summary: >-
  An independent 2D finite-volume field solver for PCB impedance and loss. Give
  it a stackup and target impedances; it returns line widths and spacings, loss
  per inch, and a fab-format workbook.
metric_label: Validated against the fab
metric: "Within 0.15% of the fab's own solved values on inner striplines and 1.1% on outer microstrip, on a 14-layer TU-862HF stackup."
---

## What it does

- **Solves geometry for target impedances.** Trace width, and spacing for differential pairs, on every signal layer of a stackup described in one JSON file.
- **Computes loss per inch.** The dielectric term is field-solved from Df; the conductor term includes copper roughness through a closed-form approximation (±20%).
- **Builds the fab workbook.** Five sheets: stackup, routing, backdrill, notes and sources, and the impedance calculation.

It models the exact 2D cross-section: trapezoidal etch, per-layer Dk, different resin above and below a trace, solder mask, and odd/even modes for coupled lines.

## Calibrate before you trust it

The toolkit is not a replacement for the fab's solver; the fab remains the release authority. The workflow is to calibrate against values you already trust, then use it to check and iterate:

```bash
python validate.py --config stackup_tu862hf_14L.json \
                   --cases validation_cases.json --out validation.json
python solve_impedance.py --config stackup_tu862hf_14L.json --out results.json
python loss.py --config stackup_tu862hf_14L.json --layer 3 \
    --width 5.1 --space 7 --freq 2.5,4,8 --length 6 --rq 0.4
```

If the errors are too large, adjust in order: the Dk values (a systematic offset means Dk is wrong, not the model), then etch-back, then solder-mask thickness on outer layers. Inner layers should land within about 0.5% and outer layers within about 1%; anything tighter is fitting noise.

## What it does not model

Frequency-dependent Dk, glass-weave skew, plating variation across the panel, via and pad discontinuities, crosstalk between pairs, and resin starvation under heavy copper. Saying so up front is part of the tool.

{% include todo.html text="Add a sentence on why you built it (for example, to check a fab's stackup proposal independently) and one screenshot of the workbook's Impedance Calc sheet." %}
