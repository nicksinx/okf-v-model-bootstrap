---
type: Qualification Strategy
title: QS-001 Example qualification
description: Testing strategy for the example V-model chain.
status: draft
lifecycle_stage: test
owner: project
source_of_truth: true
resource: .okf/qualification/QS-001-example.md
tags: [okf, qualification, QS-001]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:bootstrap-launch, at: 2026-09-20T10:00:00+01:00 }
qs_id: QS-001
qualifies:
  - STK-001
  - SYS-001
  - SYS-002
  - SUB-001
  - CMP-001
methods:
  STK-001: test
  SYS-001: test
  SYS-002: test
  SUB-001: test
  CMP-001: test
related:
  - .okf/workflows/qualification-strategy.md
---

# Intent

Name how each `req_id` will be verified before it can be accepted.

# Strategy by requirement

| req_id | Method | Verified by | Procedure |
|---|---|---|---|
| STK-001 | test | AT-001 | `scripts/okf-traceability --format json` |
| SYS-001 | test | ST-001 | `scripts/okf-traceability --check` |
| SYS-002 | test | ST-002 | `scripts/okf-validate --strict` |
| SUB-001 | test | IT-001 | Dispatch G5 preflight tests |
| CMP-001 | test | CT-001 | Traceability unittests |

# Verification vs acceptance

Verified when the paired test `result` is `passed`. Accepted only after a human disposes G6. Do not set `verification_status: accepted` on this strategy.
