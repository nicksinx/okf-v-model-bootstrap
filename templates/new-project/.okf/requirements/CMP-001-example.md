---
type: Requirement
title: Example component traceability checker
description: okf_traceability validates IDs, pairing, and acyclicity.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/requirements/CMP-001-example.md
tags: [okf, requirement, CMP-001]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:bootstrap-launch, at: 2026-09-20T10:00:00+01:00 }
req_id: CMP-001
requirement_layer: component
derived_from: [SUB-001]
verified_by: [CT-001]
implemented_in:
  - scripts/lib/okf_traceability.py
acceptance_criteria:
  - Fail-closed tests exist under tests/okf_traceability/.
external_ids:
  correlation_id: example:CMP-001
  linear: []
  jira: []
---

# Intent

Example component. Replace `implemented_in` when the real module exists.

# Requirement

The component shall validate V-model IDs, pairing, bidirectionality, and acyclicity.

# Verification

CT-001.
