---
type: Project Gate
title: G5 Delivery Ready
description: Traceability is complete; dispatch blocked until a human passes G5.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/gates/G5-delivery-ready.md
tags: [okf, gate, G5]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:bootstrap-launch, at: 2026-09-20T10:00:00+01:00 }
gate_id: G5
assessment_status: not_assessed
disposition: open
evidence:
  - .okf/project.md
---

# Gate

Traceability is complete; dispatch blocked until a human passes G5.

# Assessment

Agents may set `assessment_status` only.

# Disposition

Only a `human:` actor may pass, conditionally pass, or waive this gate.
