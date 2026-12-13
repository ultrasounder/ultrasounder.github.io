---
title: "PCIe lane margining with pcilmr on a home PC"
dek: "Receiver lane margining with public tools on hardware you own: what it measures, how to run it safely, and how to read the output."
tags: ["PCIe", "lane margining", "pcilmr"]
---

<!-- DRAFT. Not published until you move it to _posts/ as YYYY-MM-DD-pcilmr-on-a-home-pc.md
     (see README.md, "Publish a note"). Preview drafts locally with: bundle exec jekyll serve --drafts -->

## Outline

- What lane margining at the receiver is, and which link speeds support it
- Running pciutils' pcilmr on a non-boot NVMe link (and why not the boot drive)
- Reading the output: time and voltage margin per lane, both directions
- From one capture to a run bundle LinkTriage can read

{% include todo.html text="Write this note. Keep it to what you measured or ran yourself, with public data only." %}
