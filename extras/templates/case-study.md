---
# Copy this file to _work/<short-name>.md (lowercase, hyphens). The file name
# becomes the URL: _work/my-story.md -> /work/my-story/
title: "One sentence that names the problem, not the technology"
short_title: "3–5 word label for lists"
company: Company Name
role: "Your title at the time"
period: "2026"            # or "2021 – 2025"
order: 8                  # position in lists (1 = first)
featured: false           # true = shown on the home page (keep it to about four)
tracks: [hardware]        # hardware, ai, or both: [hardware, ai]
summary: >-
  Two or three sentences: the situation, what you did, what changed.
outcome: "One line with the result. Numbers only if you can share them."
skills: [Skill one, Skill two, Tool three]
nda: true                 # adds the "details are generalized" note
approach:                 # optional numbered cards; remove if unused
  - title: Step one
    text: "What you did and why."
  - title: Step two
    text: "What you did and why."
---

## The problem

What was wrong, who it affected, and why it mattered.

## Approach

{% include steps.html items=page.approach %}

## What the data showed

## Result

{% include todo.html text="Anything you still need to fill in goes in a TODO box like this one. It shows only in local preview." %}

## Takeaways
