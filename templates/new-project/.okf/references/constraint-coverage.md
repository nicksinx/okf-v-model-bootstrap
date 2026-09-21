---
type: Reference
title: Constraint coverage and quality
description: Tidied constraint-taxonomy brief mapped to this repo. Unverified; not accepted requirements.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: false
resource: .okf/references/constraint-coverage.md
tags: [okf, reference, constraints, unverified]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:external-brief-ingest, at: 2026-09-19T21:34:00+01:00 }
sources:
  - id: con-brief
    resource: /Users/dv/Projects/testrunner/requirements-constraint-coverage-and-quality.md
    title: Constraint Coverage and Requirements Quality (external draft)
---

# Status

Unverified Reference. Do not create `CON-###` requirement IDs.

# Take forward here

Record durable constraints as `type: Constraint` with `constraint_id: CST-###` under `.okf/constraints/`. They are not requirement IDs. `constrains` lists `project` and/or `req_id` values. Scan this taxonomy when authoring CST rows. Change requests must name affected CST IDs.

| Category | Ask |
|---|---|
| Performance | How fast, how often, to what tolerance? |
| Capacity | How much at once or over time? |
| Availability | What must remain available, and how does failure look? |
| Interoperability | What must be exchanged, with whom? |
| Operability | Under which operating conditions? |
| Sustainability | What must be maintained over the life of the product? |
| Security and privacy | What protections apply? |
| Legal and policy | Which external obligations apply? |
| Safety | What harm must be prevented? |
| Accessibility | Who must be able to use it, and how? |
| Data quality | Completeness, freshness, lineage? |

Empty means not assessed, not not applicable. Human review owns legal and safety claims.

# Do not implement from this brief

A fail-closed capability-by-constraint matrix, quality scores, or a second constraint schema.
