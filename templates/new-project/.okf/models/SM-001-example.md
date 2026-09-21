---
type: System Model
title: SM-001 example architecture
description: Example solution-zone model realizing the example SYS/SUB/CMP chain.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/models/SM-001-example.md
tags: [okf, system-model, SM-001]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:bootstrap-launch, at: 2026-09-20T10:00:00+01:00 }
sm_id: SM-001
model_kind: architecture
realizes:
  - SYS-001
  - SYS-002
  - SUB-001
  - CMP-001
---

# Model

Example architecture. Replace `realizes` when new SYS/SUB/CMP IDs are authored. Do not list STK IDs. Do not set `verification_status: accepted`.
