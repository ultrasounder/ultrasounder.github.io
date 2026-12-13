---
title: "The embedded computing platform for an FDA-regulated diagnostics instrument"
short_title: "Diagnostics instrument platform"
company: Cepheid
role: "Staff Electrical Engineer, GeneXpert molecular diagnostics"
period: "2021 – 2025"
order: 5
featured: false
tracks: [hardware]
summary: >-
  Architected the computing platform for a molecular-diagnostics instrument: a
  Windows IoT PC linked over Gigabit Ethernet to an embedded Linux
  system-on-module carrier. Designed the HDI carrier board and took it through
  EVT/DVT and IEC 61010-1 compliance.
outcome: "Platform architected and carried through EVT/DVT, EMI/EMC and IEC 61010-1 safety compliance."
skills: [system architecture, Gigabit Ethernet, embedded Linux SoM, Altium HDI, I2C/SPI, ADC/DAC, EVT/DVT, EMI/EMC, IEC 61010-1, Agile PLM]
nda: true
approach:
  - title: Architecture
    text: "Windows IoT Enterprise LTSC PC (11-inch display, SATA SSD, USB 3.0) linked over Gigabit Ethernet to an embedded Linux SoM running the core diagnostic logic."
  - title: Carrier board
    text: "HDI design in Altium: power supplies, and I2C/SPI interfaces linking thermistor and photodiode sensors to ADCs and DACs."
  - title: Bring-up
    text: "Prototype bring-up with the firmware team, debugging with oscilloscopes and logic analyzers."
  - title: Release and compliance
    text: "EVT/DVT PCBA releases with NPI, BOMs in Agile PLM, EMI/EMC and IEC 61010-1 testing with external labs."
---

## The brief

A molecular-diagnostics instrument needs a computing platform that runs a user interface and, separately, the diagnostic logic that drives the measurement. In a regulated product, every interface between those parts has to be designed, documented and tested.

{% include todo.html text="Add the constraints that shaped the architecture (why split UI and diagnostic logic, why Gigabit Ethernet between them), in terms you can share publicly." %}

## What I designed

{% include steps.html items=page.approach %}

I led the Gigabit Ethernet integration between the PC and the system-on-module.

## Taking it through a regulated release

Medical hardware is released in stages. I released EVT and DVT PCBA revisions with the NPI team, maintained BOMs in Agile PLM for contract-manufacturer builds, and ran EMI/EMC and electrical-safety compliance testing with external labs to IEC 61010-1.

{% include todo.html text="Add one concrete problem from bring-up or compliance and how you solved it." %}

## What carries over

Regulated work trains traceability and statistical evidence, which is exactly what a production-readiness gate needs. The data-center version of this discipline is the [DDR5 gate]({{ '/work/ddr5-production-readiness-gate/' | relative_url }}).
