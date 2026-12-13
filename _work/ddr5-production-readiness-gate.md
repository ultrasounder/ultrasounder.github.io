---
title: "Framing a DDR5 production-readiness gate, and building the data case"
short_title: "DDR5 production-readiness gate"
company: Cisco Systems
role: "Electrical Systems Engineer, SI/PI and hardware validation"
period: "2026"
order: 2
featured: true
tracks: [hardware]
summary: >-
  The hardware director needed a go/no-go on DDR5. I framed the gate as margin
  at the settings that ship rather than an on-die-termination sweep, then built
  the case: a re-baseline on the new BIOS, termination values decoded from
  boot-loader logs, and a check that the default termination has headroom.
outcome: "Worst-edge read margin up 50% on the new BIOS (repeated 3×); default termination shown to be impedance-matched with headroom."
skills: [DDR5, read/write Vref margining, ODT, BIOS/AGESA, BMC serial console, boot-loader logs]
nda: true
approach:
  - title: Re-baseline
    text: "Re-ran DDR5 read/write Vref margining on the new BIOS release, three times, against the silicon vendor's pass/fail criteria."
  - title: Decode termination
    text: "Captured boot-loader logs over the BMC serial console and, with the silicon vendor, decoded the termination values the platform actually resolved."
  - title: Check headroom
    text: "Showed the default termination is impedance-matched with headroom."
---

## The decision

Before a platform ships, someone has to decide whether its memory has enough margin. The hardware director needed that decision for DDR5, and the open question was what the gate should actually measure.

One option was an on-die-termination (ODT) sweep. A sweep characterizes the design space, but production ships with one set of BIOS settings, so a sweep answers a different question from the one being asked.

## Framing the gate

I proposed that the gate measure **margin at the shipping BIOS settings**, judged against the silicon vendor's pass/fail criteria. That keeps the gate tied to what customers will run, and it can be repeated on every BIOS and AGESA release.

## Building the data case

{% include steps.html items=page.approach %}

The re-baseline mattered: on the new BIOS, the worst-edge read margin improved by 50%, and it held across three repeats. Margins move with firmware, so a result from an older release can't stand in for the current one.

{% include todo.html text="Add the decision and its date (gate passed, conditions, follow-ups), and how long the work took compared with the sweep it replaced." %}

## What I took from it

- Ask which decision the data supports before choosing the experiment.
- Re-baseline on every BIOS/AGESA release; margins are a property of the firmware as much as the board.
- The boot-loader log over the BMC console is an underused source of truth for what the platform actually configured.
