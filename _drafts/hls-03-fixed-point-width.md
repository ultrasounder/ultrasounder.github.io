---
title: "How few bits can a small CNN survive on?"
dek: "Fixed-point width, fractional bits, overflow, saturation, rounding, and the accuracy trade-off."
tags: ["fixed point", "quantization", "precision"]
series: hls-hackathon
---

<!-- DRAFT. Not published until you move it to _posts/ as YYYY-MM-DD-hls-03-fixed-point-width.md
     (see README.md, "Publish a note"). Preview drafts locally with: bundle exec jekyll serve --drafts -->

## Outline

- Integer vs fractional bits, and where overflow bites
- Saturation and rounding modes
- Accuracy against total width: the measured curve

{% include todo.html text="Write this note. Keep it to what you measured or ran yourself, with public data only." %}
