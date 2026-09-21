---
type: Reference
title: Problem-domain requirements engineering
description: Tidied problem-domain brief mapped to this repo. Unverified; not accepted requirements.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: false
resource: .okf/references/problem-domain-requirements.md
tags: [okf, reference, problem-domain, unverified]
applies_to: [cursor, claude, codex, perplexity, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:external-brief-ingest, at: 2026-09-19T21:34:00+01:00 }
engineering_zone: problem
sources:
  - id: pd-brief
    resource: /Users/dv/Projects/testrunner/requirements-engineering-problem-domain.md
    title: Requirements Engineering in the Problem Domain (external draft)
  - id: decision-0006
    resource: .okf/decisions/0006-problem-solution-zones.md
    title: Problem and solution zones
---

# Status

Unverified Reference. Use the field map. Do not create `NEED-###`, `SCN-###`, or `SHR-###` IDs.

# Take forward here

- Problem vs solution questions (outcomes first). Already encoded as zones.
- Statement of need as `.okf/project.md` + G0, not a requirement layer.
- Stakeholder coverage categories on customer-profile intake (G1).
- Use scenarios as G3 evidence (journeys in profiles or related docs), not a new type.
- STK wording as capability boilerplates (`The <role> shall be able to …`).
- Qualification stays on `Qualification Strategy`.
- Handoff to solution is G4 plus System Models; raise a review rather than silently editing STK.

# Do not implement from this brief

Stakeholder register type, operational-role type, immutable PDB baselines, `PD-*` rule IDs as a second validator, `requirements problem` CLI, Slice C problem view.
