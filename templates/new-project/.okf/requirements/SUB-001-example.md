---
type: Requirement
title: Example subsystem validation
description: Shared validation and dispatch refuse incomplete traceability and unpassed G5.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/requirements/SUB-001-example.md
tags: [okf, requirement, SUB-001]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:bootstrap-launch, at: 2026-09-20T10:00:00+01:00 }
req_id: SUB-001
requirement_layer: subsystem
derived_from: [SYS-001]
verified_by: [IT-001]
acceptance_criteria:
  - okf-dispatch blocks builder work unless G5 is human-passed, conditional, or waived.
external_ids:
  correlation_id: example:SUB-001
  linear: []
  jira: []
---

# Intent

Example subsystem. Replace when the product has a real subsystem boundary.

# Requirement

The subsystem shall share validation and `okf-dispatch` G5 preflight.

# Verification

IT-001.
