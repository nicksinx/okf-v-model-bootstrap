---
type: Test Case
title: Example integration test
description: Example IT-001 paired with SUB-001.
status: draft
lifecycle_stage: test
owner: project
source_of_truth: true
resource: .okf/tests/IT-001-example.md
tags: [okf, test, IT-001]
applies_to: [codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:bootstrap-launch, at: 2026-09-20T10:00:00+01:00 }
test_id: IT-001
test_layer: integration
verifies: [SUB-001]
procedure: python3 -m unittest tests.okf_traceability.test_traceability.DispatchG5Tests
expected_result: Command exits 0 or documents the gap.
evidence: .okf/log.md
result: unrun
external_ids:
  correlation_id: example:IT-001
  linear: []
  jira: []
---

# Test Objective

Example integration test for SUB-001. Replace with the real procedure.

# Procedure

`python3 -m unittest tests.okf_traceability.test_traceability.DispatchG5Tests`

# Expected Result

Replace with the expected result.

# Evidence

`.okf/log.md`.
