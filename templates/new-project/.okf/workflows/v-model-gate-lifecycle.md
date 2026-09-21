---
type: Workflow
title: V-Model Gate Lifecycle
description: Assess, dispose, and enforce G0–G7 before OKF dispatch implementation.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/workflows/v-model-gate-lifecycle.md
tags: [okf, workflow, gates, v-model, dispatch]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T19:30:00+01:00 }
---

# Purpose

Operate Project Gates without letting agents or Forge pass them.

# Applies To

Planning, promotion, and any `okf-dispatch` builder enqueue.

# Required Behaviour

1. Assess readiness with `scripts/okf-traceability` and Forge stage tools. Write `assessment_status` and `assessed_by`.
2. A human integrator sets `disposition` to `passed`, `conditional`, or `waived` on `.okf/gates/G*.md`.
3. Waivers require `waiver_reason`, `waiver_expires`, and `disposition_by: human:…`.
4. `scripts/okf-dispatch init-pipeline` and `enqueue --role builder` call the G5 preflight.
5. Override only with `--waiver-gate-id` pointing at an existing non-expired human waiver.

# Prohibited Behaviour

- Agents must not write `disposition` pass/conditional/waive.
- Forge packets must not be copied as `disposition: passed`.
- `verification_status: accepted` on a `Project Gate` is rejected.

# Gate checklist

- G0 Charter: purpose, scope, owner in `.okf/project.md`
- G1 Evidence: each STK has sources or evidence, including both customer-profile artefacts when used
- G2 Requirements: STK/SYS testable with paired tests, a Qualification Strategy, and controlled-language review (`scripts/okf-req-lint`); adversarial reviews recommended before human disposition
- G3 Experience: journeys, mock-ups, or customer-profile artefacts linked from STK/SYS
- G4 Solution: every SYS/SUB/CMP realized by a System Model; human disposition required; mermaid does not pass the gate
- G5 Delivery Ready: every CMP has a CT, a derived chain to an STK, and QS coverage; no orphans
- G6 Release Ready: CT/IT/ST/AT evidence passed or human-waived per the Qualification Strategy; human disposition required before acceptance
- G7 Learn: operational evidence and gates to reopen

# Related Material

- `.okf/decisions/0005-v-model-project-gates.md`
- `skills/okf-gate-steward/SKILL.md`
- `docs/okf-v-model-gates.md`
