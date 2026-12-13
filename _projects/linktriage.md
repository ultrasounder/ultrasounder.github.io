---
title: LinkTriage
kicker: AI agent
status: In progress
started: "November 2026"
repo: https://github.com/ultrasounder/linktriage
order: 1
tracks: [ai, hardware]
stack: [Python 3.11, Claude API, JSON Schema, pydantic, pytest, uv, MCP (planned)]
summary: >-
  An AI agent for PCIe link-health triage. It turns lane-margining, link-status,
  AER and Redfish inventory data into schema-validated PASS, MARGINAL, FAIL or
  INSUFFICIENT_DATA verdicts with cited evidence and draft escalation packets.
metric_label: Where it stands
metric: "Agent loop, schema contracts, retries and audit trail built and tested offline. Tools, evals and the case study come next."
pipeline:
  - title: Run bundle
    text: "One link's margining results, link status and AER counters, validated against a JSON Schema before the agent sees them."
  - title: Read-only tools
    text: "Deterministic Python parses, converts units, computes margins and checks limits. Inventory comes from Redfish."
  - title: Agent loop
    text: "The model chooses tools and interprets results, with a cap of 12 steps."
  - title: Verdict
    text: "A schema-valid report is the only way to finish. The model can never upgrade the deterministic gate's verdict."
  - title: Human review
    text: "Anything that would act (re-run, change settings, declare readiness, contact anyone) becomes a request for review."
---

## Why build it

Link triage is evidence work. Margins per lane and per direction, link status, AER counters, inventory and firmware versions all have to be collected, checked against criteria and written up before an escalation goes out. LinkTriage automates the assembly and the first-pass verdict to cut time to root cause, while an engineer keeps the judgment.

It's built the way I'd want any production agent built: over 30 days in four checkpoints (audit, evals, deployment, review), with the write-up drawn only from the repo's own evidence.

## How it is designed

{% include steps.html items=page.pipeline %}

## Rules the system enforces in code

- **The model never does arithmetic.** Parsing, unit conversion, margins, limit checks, downtrain detection and statistics are deterministic Python with unit tests. Every number in a report is copied from a tool result.
- **The deterministic gate sets the floor.** A FAIL, MARGINAL or INSUFFICIENT_DATA from the gate can't be upgraded by the model; the validator enforces it, not just the prompt.
- **No write tools.** Every tool is read-only.
- **Humans own the labels and limits.** Golden-set labels and limit values change only with my sign-off.
- **Everything is logged.** Every model call, tool call, result, error and retry goes to a JSONL audit trail with model id and token counts.
- **Public and personal data only.** Public tools, my own hardware and synthetic data. A confidentiality scan runs on every commit.

## Built so far

As of the first merge (30 November 2026):

- The agent loop: one step is one model call, and a run ends only on a schema-valid report or at the 12-step cap. Invalid reports, unknown tools and bad arguments go back to the model as errors instead of being accepted.
- A small model-client interface with a fake client that replays scripted turns, so the whole loop is tested offline.
- The report tool's input schema is generated from the JSON Schema contract, so the contract file stays the single source of truth.
- Retries with exponential backoff and jitter (1, 2, 4, 8 s, capped at 16 s), as the only retry layer.
- The JSONL audit trail and the pre-commit confidentiality scan.

## What's next

- **Tools and guardrails:** Redfish inventory from DMTF's mockup server, search over a small knowledge base, and parsers for `pcilmr`, `lspci` and AER captures from my own PC.
- **Recovery:** repair-then-escalate for invalid output, failure-mode tests, checkpoint and resume.
- **Evals:** a 20-case golden set (7 normal, 5 edge, 3 incomplete, 2 ambiguous, 3 high-risk) scored on verdict, escalation, tool use, citations, schema validity and numeric fidelity, with every run logged with pass rate, cost per run and p50/p95 latency.
- **Serving:** the tools exposed over MCP.
- **Case study:** pain point, why AI, architecture, iterations, evals and economics, plus a three-minute demo.

## Results

{% include todo.html text="At each checkpoint, paste the latest row of evals/history.csv here as a small table: cases, pass rate, numeric-fidelity failures, escalation precision and recall, cost per run, p50/p95 latency." %}

Eval results will be published here as each checkpoint lands.
