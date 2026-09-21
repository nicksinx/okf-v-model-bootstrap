---
type: Requirement
title: Example system encoding of the V-model
description: Replace with the first system requirement derived from STK-001.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/requirements/SYS-001-example.md
tags: [okf, requirement, SYS-001]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:bootstrap-launch, at: 2026-09-20T10:00:00+01:00 }
req_id: SYS-001
requirement_layer: system
derived_from: [STK-001]
verified_by: [ST-001]
acceptance_criteria:
  - The bundle stores layered requirement and test IDs.
related:
  - docs/okf-v-model-refresher.md
external_ids:
  correlation_id: example:SYS-001
  linear: []
  jira: []
---

# Intent

Example system requirement. Replace with product-specific behaviour.

# Requirement

The system shall encode layered requirements, paired tests, and G0–G7 gate records in OKF.

# Acceptance Criteria

1. `okf-traceability --check` runs against this bundle.

# Verification

ST-001.
