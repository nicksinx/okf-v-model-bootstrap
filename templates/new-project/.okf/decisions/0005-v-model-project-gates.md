---
type: Decision
title: V-Model Project Gates
description: Layered requirements and tests with human-only G0–G7 dispositions; dispatch blocked until G5.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/decisions/0005-v-model-project-gates.md
tags: [okf, decision, v-model, gates, traceability]
applies_to: [cursor, claude, codex, local-agent, mcp]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T19:30:00+01:00 }
---

# Decision

Adopt the requirements-to-testing V-model as an OKF profile extension. Requirements decompose downward (STK → SYS → SUB → CMP). Tests verify upward (CT → IT → ST → AT). Project gates G0–G7 record readiness. Forge and agents may set `assessment_status`. Only a `human:` actor may set `disposition` to `passed`, `conditional`, or `waived`. `okf-dispatch` must not enqueue builder work until G5 is passed, conditional, or covered by a non-expired human waiver.

# Context

The scaffold had generic Requirement and Test Case prose, a Markdown-link graph, and unguarded `init-pipeline`. Stakeholders need reusable gates, a coverage matrix, and an attention graph for humans and agents.

# Options Considered

1. New OKF concept types per layer.
2. Keep `Requirement` / `Test Case` types and add profile fields (`req_id`, `test_id`, layers, edges).
3. Let Forge packets be the source of gate pass/fail.

# Rationale

Option 2 preserves OKF v0.2 unknown-field compatibility. Option 3 would let unsigned runtime state become project truth.

# Consequences

- Strict validation rejects orphans, cycles, layer mismatches, non-human gate dispositions, and (when `v_model` is required) any `req_id` not listed on a Qualification Strategy.
- Templates copy the same engine so future projects can set `okf.v_model: required`.
- Jira and Linear keys are aliases of `external_ids.correlation_id` only.

# Reversal Conditions

Revisit if a later OKF spec standardizes requirement IDs and gate types incompatibly.

# Related Concepts

- `.okf/architecture/v-model-traceability-graph.md`
- `.okf/workflows/v-model-gate-lifecycle.md`
- `.okf/workflows/qualification-strategy.md`
- `.okf/decisions/0006-problem-solution-zones.md`
- `.okf/workflows/attention-graph-engineering.md`
- `docs/okf-v-model-gates.md`
