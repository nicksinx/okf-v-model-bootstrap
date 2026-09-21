---
type: Reference
title: Solution-domain requirements engineering
description: Tidied solution-domain brief mapped to this repo. Unverified; not accepted requirements.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: false
resource: .okf/references/solution-domain-requirements.md
tags: [okf, reference, solution-domain, unverified]
applies_to: [cursor, claude, codex, perplexity, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:external-brief-ingest, at: 2026-09-19T21:34:00+01:00 }
engineering_zone: solution
sources:
  - id: sd-brief
    resource: /Users/dv/Projects/testrunner/requirements-engineering-solution-domain.md
    title: Requirements Engineering in the Solution Domain (external draft)
  - id: decision-0006
    resource: .okf/decisions/0006-problem-solution-zones.md
    title: Problem and solution zones
---

# Status

Unverified Reference. Map solution modelling onto existing `System Model` and `Decision` types.

# Take forward here

- Levelled cycle (review inputs → model → derive → qualify → baseline) as the zone workflow already states.
- `DERIVED_FROM` = requirement `derived_from`. Allocation of design = `realizes` on System Models, not a second parent link.
- Design decisions stay `Decision` concepts (0005/0006 pattern).
- Architecture / data / behavior / interface = `model_kind` on SM-###.
- Four functionality classes (internal, interface, human, safeguard) as required sections on architecture models.
- If SYS analysis finds a STK gap, open a review or handoff; do not rewrite STK.

# Do not implement from this brief

`INFO-###`, `IF-###`, `DEC-SOL-###` namespaces, mode/transaction types, collective-satisfaction graph edges, `SD-*` second validator, `requirements solution` CLI, Slice C architecture UI.
