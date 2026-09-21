---
type: Constraint
title: CST-002 Human-only gate disposition
description: Agents and CI must not pass, conditionally pass, or waive G0–G7.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/constraints/CST-002-human-gate-disposition.md
tags: [okf, constraint, CST-002]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:bootstrap-launch, at: 2026-09-20T10:00:00+01:00 }
constraint_id: CST-002
constraint_category: legal_policy
source_type: inherited
constrains: [project]
---

# Constraint

Only a `human:` actor may set Project Gate `disposition` to passed, conditional, or waived.
