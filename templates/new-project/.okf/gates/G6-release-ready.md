---
type: Project Gate
title: G6 Release Ready
description: Qualified requirements may be accepted after human G6.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/gates/G6-release-ready.md
tags: [okf, gate, G6]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:bootstrap-launch, at: 2026-09-20T10:00:00+01:00 }
gate_id: G6
assessment_status: not_assessed
disposition: open
evidence:
  - .okf/project.md
---

# Gate

Qualified requirements may be accepted after human G6.

# Assessment

Agents may set `assessment_status` only.

# Disposition

Only a `human:` actor may pass, conditionally pass, or waive this gate.
