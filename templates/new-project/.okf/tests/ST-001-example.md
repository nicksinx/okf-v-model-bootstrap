---
type: Test Case
title: Example system test
description: Example ST-001 paired with SYS-001.
status: draft
lifecycle_stage: test
owner: project
source_of_truth: true
resource: .okf/tests/ST-001-example.md
tags: [okf, test, ST-001]
applies_to: [codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:bootstrap-launch, at: 2026-09-20T10:00:00+01:00 }
test_id: ST-001
test_layer: system
verifies: [SYS-001]
procedure: scripts/okf-traceability --check
expected_result: Command exits 0 or documents the gap.
evidence: .okf/log.md
result: unrun
external_ids:
  correlation_id: example:ST-001
  linear: []
  jira: []
---

# Test Objective

Example system test for SYS-001. Replace with the real procedure.

# Procedure

`scripts/okf-traceability --check`

# Expected Result

Replace with the expected result.

# Evidence

`.okf/log.md`.
