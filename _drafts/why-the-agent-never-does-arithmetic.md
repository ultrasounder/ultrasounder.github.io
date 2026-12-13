---
title: "Why my triage agent never does arithmetic"
dek: "Deterministic tools, schema-validated verdicts and a gate the model can't override: the design rules behind LinkTriage."
tags: ["AI agents", "evals", "LinkTriage"]
---

<!-- DRAFT. Not published until you move it to _posts/ as YYYY-MM-DD-why-the-agent-never-does-arithmetic.md
     (see README.md, "Publish a note"). Preview drafts locally with: bundle exec jekyll serve --drafts -->

## Outline

- The failure mode: plausible numbers that came from nowhere
- Deterministic tools for every number; the model explains
- INSUFFICIENT_DATA as a first-class verdict
- How numeric fidelity is checked in evals

{% include todo.html text="Write this note. Keep it to what you measured or ran yourself, with public data only." %}
