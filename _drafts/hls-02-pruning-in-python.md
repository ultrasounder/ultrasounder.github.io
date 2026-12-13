---
title: "Pruning in Python before touching HLS"
dek: "Use parameter counts, multiplication counts and repeated training runs to eliminate expensive designs before synthesis."
tags: ["Keras", "CNN", "MACs"]
series: hls-hackathon
---

<!-- DRAFT. Not published until you move it to _posts/ as YYYY-MM-DD-hls-02-pruning-in-python.md
     (see README.md, "Publish a note"). Preview drafts locally with: bundle exec jekyll serve --drafts -->

## Outline

- Counting parameters and MACs per layer in Python
- Repeated training runs: separating real accuracy changes from noise
- The shortlist that went to synthesis, and why

{% include todo.html text="Write this note. Keep it to what you measured or ran yourself, with public data only." %}
