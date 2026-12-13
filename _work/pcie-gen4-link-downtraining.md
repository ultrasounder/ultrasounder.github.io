---
title: "A Gen4 boot-SSD link that fell back to Gen1 at the hot, low-voltage corner"
short_title: "Gen4 link downtraining to Gen1"
company: Cisco Systems
role: "Electrical Systems Engineer, SI/PI and hardware validation"
period: "2026"
order: 1
featured: true
tracks: [hardware, ai]
summary: >-
  A PCIe Gen4 x4 boot SSD trained down to Gen1 at the high-temperature,
  low-voltage corner. A four-instrument playbook isolated the weak direction,
  the supplier confirmed the connector was rated only for Gen3, and a Gen4-rated
  part is now being qualified with end-to-end channel simulation.
outcome: "Weak direction isolated (CPU transmit → SSD receive). Gen4-rated replacement connector in qualification."
skills: [PCIe Gen4, lane margining, eye scans, TX equalization, AER, IBIS-AMI, MATLAB Serial Link Designer, Allegro extraction, environmental chamber]
nda: true
approach:
  - title: Lane margining
    text: "Receiver margining in both link directions, per lane, at BER <span class=\"nowrap\">1e-9</span> to <span class=\"nowrap\">1e-11</span>, at each corner."
  - title: Eye scans
    text: "Per-lane eye scans to see the shape of the lost margin, not just a pass/fail number."
  - title: Equalization stress loop
    text: "Repeated link retraining to stress equalization and see how consistently the link recovers."
  - title: AER capture
    text: "Advanced Error Reporting counters before and after every run, tying lost margin to real link errors."
---

## The problem

On an AMD EPYC Embedded server platform, the boot SSD's PCIe Gen4 x4 link downtrained to Gen1 at the high-temperature, low-voltage corner. A drive running at Gen1 still boots. That makes this kind of failure easy to miss in a quick test, and it needs to be caught before production.

{% include todo.html text="Add when and how it was found (which build stage, which test) and what was at stake, without naming the program." %}

## Approach: four instruments, one question

The question was which direction of the link runs out of margin first, and why. Each instrument answers a different part of it, and together they make an escalation that holds up the first time:

{% include steps.html items=page.approach %}

## What the data showed

The loss was not symmetric. The CPU-transmit-to-SSD-receive direction was the weak one, and it was the one that collapsed at the corner. That focused the investigation on the path into the SSD.

Working through the parts in that path with the supplier confirmed that the M.2 connector on the board was rated only for Gen3. That became the leading root-cause hypothesis and the basis for escalating to a Gen4-rated part.

{% include todo.html text="Add the before/after numbers you can share publicly (for example, margin in UI at the corner for each direction), or describe them qualitatively." %}

## Qualifying the fix before building boards

A rating on a datasheet isn't proof. To qualify the Gen4-rated connector as a drop-in replacement, I:

- reviewed the supplier's signal-integrity test report against the channel's needs, and
- built an end-to-end Gen4 channel simulation in MATLAB Serial Link Designer: the CPU's IBIS-AMI model, the board channel extracted from Allegro, and the connector model.

{% include todo.html text="When qualification closes, add the result: simulated margin with the old and new connector, and the lab confirmation at the corner." %}

## Takeaways

- Margin both directions. A link is two channels, and the weak one is rarely the one you test first.
- Treat connector speed ratings as part of the channel budget, especially on M.2.
- Keep the instruments in one playbook so the evidence for an escalation is complete on the first send.

The open-source version of this triage workflow, built with public tools and my own hardware, is [LinkTriage]({{ '/projects/linktriage/' | relative_url }}).
