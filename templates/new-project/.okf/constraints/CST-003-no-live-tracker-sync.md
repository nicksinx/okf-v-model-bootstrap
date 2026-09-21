---
type: Constraint
title: CST-003 No live tracker sync
description: Jira and Linear keys are aliases only; v1 does not sync issues.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/constraints/CST-003-no-live-tracker-sync.md
tags: [okf, constraint, CST-003]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:bootstrap-launch, at: 2026-09-20T10:00:00+01:00 }
constraint_id: CST-003
constraint_category: interoperability
source_type: decision_introduced
constrains: [project]
---

# Constraint

`external_ids` may hold Linear or Jira keys. The generated project shall not sync live tracker state in v1.
