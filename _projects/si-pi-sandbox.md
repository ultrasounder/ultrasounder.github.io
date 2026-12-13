---
title: SI/PI sandbox
kicker: Lab notebook
status: Lab notebook
repo: https://github.com/ultrasounder/python-sims
order: 3
tracks: [hardware]
stack: [Python, scikit-rf, NumPy, SciPy, Matplotlib, pyaedt (HFSS)]
summary: >-
  Worked signal- and power-integrity experiments in Python: an IEEE 802.3ck
  reference channel, stripline loss, via discontinuities, HFSS automation,
  PDN impedance and capacitor anti-resonance, plus Touchstone coupon metrics.
---

## What's in it

| Experiment | Files | What it shows |
| --- | --- | --- |
| IEEE 802.3ck reference channel | `phase1_load_channel.py` | Load a 4-port Touchstone file with scikit-rf, convert it to mixed mode, and plot differential insertion loss, return loss and group delay. |
| Stripline loss | `sparams.py` | Conductor and dielectric loss for an 85 Ω stripline in a low-loss laminate, out to 20 GHz, past the PCIe Gen4 Nyquist frequency. |
| Capacitive via | `via.py` | The reflection from a 0.6 pF via discontinuity on a 10-inch, 85 Ω line. |
| Differential vias in HFSS | `build_via.py` | Parametric differential-via geometry built in HFSS through pyaedt. |
| PDN impedance | `pdn.py`, `capacitance.py`, `parallel_capacitance.py` | VRM, bulk and MLCC impedance, self-resonance, and why capacitor banks are paralleled. |
| Anti-resonance | `anti_resonance_transfer_function.py`, `anti_resonance_analysis.md` | A step-by-step derivation of the parallel LC peak between two capacitor banks. |
| Coupon metrics | [`snp_calc.py`](https://github.com/ultrasounder/scripts) | From HFSS Touchstone files: loss and delay per inch, return loss, Z0 by S-parameter extraction and TDR plateau, mixed-mode SDD21/SCC21, and NEXT/FEXT on three coupled lines. |

## Reference channel

![Six panels from the IEEE 802.3ck reference channel analysis: differential insertion loss, return loss, group delay, phase, insertion loss on a log scale, and insertion-loss ripple]({{ '/assets/img/projects/ieee-8023ck-channel.png' | relative_url }})

The first pass at any channel: insertion loss against frequency, return loss to see where the impedance discontinuities are, and group delay and ripple to see what the equalizer will have to undo.

{% include todo.html text="Before featuring the PDN plots: in anti_resonance_transfer_function.png the anti-resonance marker sits at the 10 GHz end of the sweep, not at the peak between the two self-resonances. Fix the peak search (look only between the bulk and MLCC SRFs) and regenerate. Also add a README to python-sims." %}
