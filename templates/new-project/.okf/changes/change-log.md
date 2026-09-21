---
type: Change Log
title: Project change log
description: Register of material changes to need, requirements, models, constraints, and gates.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/changes/change-log.md
tags: [okf, change-log, v-model]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T21:46:00+01:00 }
---

# Change Log

This is the project change-log artefact cited from `.okf/project.md`. Add a `CR-###` concept under `.okf/changes/` for each material change. Do not silently edit parent requirements.

| change_id | title | disposition | affects |
|---|---|---|---|
| — | No change requests yet | — | — |

# Process

Follow `.okf/workflows/change-control.md`. Agents may draft a CR and assess impact. Only a `human:` actor may set CR disposition to accepted or rejected.

# Impact checklist

For every CR, list affected `req_id`, `sm_id`, `qs_id`, `constraint_id`, and `gate_id` values. Reassess G2–G6 when those artefacts change.
