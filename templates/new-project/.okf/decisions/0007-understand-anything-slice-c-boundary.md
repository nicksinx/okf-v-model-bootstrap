---
type: Decision
title: Understand Anything is reference-only for Slice C
description: Slice C stays on OKF plus okf-traceability projections. Stock Understand Anything KnowledgeGraph is not the view model.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/decisions/0007-understand-anything-slice-c-boundary.md
tags: [okf, decision, slice-c, understand-anything]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T22:45:00+01:00 }
verified:
  - { by: human:project-owner, at: 2026-09-19T22:30:00+01:00, result: accepted Option D }
related:
  - .okf/decisions/0003-curated-okf-integration-boundary.md
  - .okf/decisions/0005-v-model-project-gates.md
  - .okf/architecture/v-model-traceability-graph.md
  - docs/reviews/understand-anything-slice-c-findings.md
---

# Decision

For Slice C, treat Understand Anything as a **reference** (interaction and test patterns only). Do not adapt live OKF graphs into the stock `KnowledgeGraph` schema. Do not maintain an engineering-kind fork of Understand Anything in v1. Keep the graph of record in `.okf` and the typed overlay in `scripts/okf-traceability`. Human-facing v1 is text/JSON tables, CLI `--query`, `okf-visualize --profile v-model`, and `scripts/okf-snapshot` as **projections**.

This decision does not authorise a React workbench, a UA package dependency, or writes to `.ua/`.

# Context

A review compared four reuse options against CST-002, decision 0003, and WP-AT1 generated edges (`id`, exact type, `provenance.class`). The stock UA schema uses closed node/edge enums, drops invalid edges, has no edge identity or provenance, and persists graphs under `.ua/`. The project owner accepted Option D on 2026-09-19.

# Options Considered

1. **A — Thin adapter** into unchanged UA `KnowledgeGraph`.
2. **B — Maintained fork** with an `engineering` kind and new unions.
3. **C — Extract** dashboard/algorithms into a project-owned view model.
4. **D — Reference only**; implement independently against OKF JSON.

# Rationale

Option A is **disqualified**: typed OKF edges are dropped or collapsed to `related`/`tested_by`. Option B is **disqualified** for v1: large test-locked change surface and second-store risk. Option D matches current architecture and Slice C lite. Option C remains a **later** boundary (project-owned VM + optional MIT-attributed algorithm copies), not a dashboard import.

# Consequences

- No `@understand-anything/*` dependency unless a later accepted decision says otherwise.
- Agents must not treat UA or visualize HTML as coverage or gate evidence.
- Visualize v-model HTML and `okf-snapshot` must print the same n/N objects as `okf-traceability --query`.
- STK-002 and SYS-005 are now authored Requirements; snapshot plus tables remain projections, not gate authority.

# Reversal Conditions

A human accepts a Requirement + QS + tests for a workbench **and** either UA adds lossless engineering types upstream, or a project VM is specified without using UA as SoT.

# Related Concepts

- `.okf/constraints/CST-002-human-gate-disposition.md`
- `docs/reviews/understand-anything-okf-mapping.md`
- `docs/reviews/understand-anything-slice-c-plan.md`
