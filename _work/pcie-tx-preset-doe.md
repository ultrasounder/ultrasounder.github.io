---
title: "A staged DoE for PCIe transmit presets, and the AI-drafted mistake it caught"
short_title: "PCIe TX-preset DoE"
company: Cisco Systems
role: "Electrical Systems Engineer, SI/PI and hardware validation"
period: "2026"
order: 3
featured: true
tracks: [hardware, ai]
summary: >-
  A per-root-port sweep of PCIe transmit presets P0–P9, staged with A/B
  baselines and trial IDs and coordinated with a silicon-vendor BIOS patch and
  environmental-chamber time. Cross-checking the AI-drafted plan caught a
  reversed preset-direction mapping before it reached the chamber.
outcome: "Reversed preset-direction mapping caught before execution; every chamber run traceable to a trial ID."
skills: [PCIe TX presets, design of experiments, A/B baselines, environmental chamber, BIOS coordination, AI-assisted test planning]
nda: true
approach:
  - title: A/B baselines
    text: "Baselines on the current settings, so every change is compared against the same reference."
  - title: Per-root-port sweep
    text: "Transmit presets P0–P9 on each root port, every run tagged with a trial ID."
  - title: BIOS patch
    text: "A silicon-vendor BIOS patch, coordinated through the BIOS team."
  - title: Chamber
    text: "Environmental-chamber testing at the corners."
---

## Why a staged design of experiments

Chamber time is scarce, and a full sweep of every preset on every root port at every corner is expensive. Staging the experiment lets each stage decide what the next one needs to test, and the A/B baselines keep every stage comparable.

{% include steps.html items=page.approach %}

{% include todo.html text="Describe your actual stages (what had to be true to move a setting forward) and the result you can share: which presets, how much margin, what changed in BIOS." %}

## Running it with AI in the loop

I draft test plans with an AI assistant and cross-check them before anything runs. In one draft of this DoE, the cross-check found that the preset-direction mapping was reversed, so settings meant for one direction of the link were mapped to the other. Run as drafted, the experiment would have tested a different configuration from the one being recorded.

Catching it cost minutes at the desk instead of chamber time and a mislabeled dataset. It also became a standing rule for how I use AI on test plans: **the AI drafts, and the engineer verifies against the spec before execution.**

## What I took from it

- Trial IDs and A/B baselines make each run traceable, which matters most when a vendor patch lands mid-experiment.
- AI is fast at drafting test plans and confident when it is wrong. The cross-check is part of the method, not an afterthought.
