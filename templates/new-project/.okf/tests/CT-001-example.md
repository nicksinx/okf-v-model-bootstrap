---
type: Test Case
title: Example component test
description: Example CT-001 paired with CMP-001.
status: draft
lifecycle_stage: test
owner: project
source_of_truth: true
resource: .okf/tests/CT-001-example.md
tags: [okf, test, CT-001]
applies_to: [codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:bootstrap-launch, at: 2026-09-20T10:00:00+01:00 }
test_id: CT-001
test_layer: component
verifies: [CMP-001]
procedure: python3 -m unittest tests.okf_traceability.test_traceability
expected_result: Command exits 0 or documents the gap.
evidence: .okf/log.md
result: unrun
external_ids:
  correlation_id: example:CT-001
  linear: []
  jira: []
---

# Test Objective

Example component test for CMP-001. Replace with the real procedure.

# Procedure

`python3 -m unittest tests.okf_traceability.test_traceability`

# Expected Result

Replace with the expected result.

# Evidence

`.okf/log.md`.
