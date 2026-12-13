---
title: "From margin logs to production verdicts: validation tooling built with AI assistants"
short_title: "Validation data pipeline"
company: Cisco Systems
role: "Electrical Systems Engineer, SI/PI and hardware validation"
period: "2026"
order: 4
featured: false
tracks: [ai, hardware]
summary: >-
  Python tools that grade margin-search output against vendor criteria into
  multi-tab Excel summaries, and an eye-scan plotter that writes annotated
  heatmaps and eye metrics as JSON. Built with AI coding assistants on a lab
  toolchain I brought up end to end.
outcome: "Margin data graded into raw values, margins, ratios and verdicts automatically; eye metrics exported as JSON for downstream tools."
skills: [Python, parsing, automated pass/fail grading, Excel reporting, heatmaps, JSON, Ubuntu Server, kernel parameters, AI coding assistants]
nda: true
approach:
  - title: Parse
    text: "Read margin-search output into structured records."
  - title: Grade
    text: "Score each result against the silicon vendor's pass/fail criteria."
  - title: Report
    text: "Write multi-tab Excel summaries: raw values, margins, ratios and verdicts."
  - title: Visualize
    text: "Plot eye scans as annotated heatmaps and export eye height and width as JSON."
---

## The problem

Margin data arrives as raw tool output: many lanes, both directions, several corners, every BIOS release. Grading it by hand is slow and inconsistent, and the verdict a director sees should not depend on who copied which number into a spreadsheet.

{% include todo.html text="Add a generic before/after: how long a run took to analyze and write up by hand, versus with the tools." %}

## What I built

{% include steps.html items=page.approach %}

I built these with AI coding assistants (Claude and ChatGPT), and I run debug the same way: LLM-guided, step-by-step evidence collection and log analysis, with every AI-drafted step checked before it runs.

## The lab under it

None of this works without a lab toolchain that behaves. I brought it up end to end: Ubuntu Server, remote-executor services, debug-controller networking, and kernel-parameter conflicts between the memory and PCIe tools. When tools, PHY firmware or BIOS misbehaved, I worked the issues directly with silicon-vendor field engineers.

## Where it goes next

The tools above belong to my employer. The open, public version of the same idea, from raw link data to a schema-validated verdict with cited evidence, is [LinkTriage]({{ '/projects/linktriage/' | relative_url }}).
