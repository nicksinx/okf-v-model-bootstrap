---
type: Test Case
title: Example acceptance test
description: Example AT-001 paired with STK-001.
status: draft
lifecycle_stage: test
owner: project
source_of_truth: true
resource: .okf/tests/AT-001-example.md
tags: [okf, test, AT-001]
applies_to: [codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:bootstrap-launch, at: 2026-09-20T10:00:00+01:00 }
test_id: AT-001
test_layer: acceptance
verifies: [STK-001]
procedure: scripts/okf-traceability --format json
expected_result: Command exits 0 or documents the gap.
evidence: .okf/log.md
result: unrun
external_ids:
  correlation_id: example:AT-001
  linear: []
  jira: []
---

# Test Objective

Example acceptance test for STK-001. Replace with the real procedure.

# Procedure

`scripts/okf-traceability --format json`

# Expected Result

Replace with the expected result.

# Evidence

`.okf/log.md`.
