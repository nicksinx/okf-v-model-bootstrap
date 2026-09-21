---
type: Workflow
title: Qualification Strategy
description: Author and keep a Qualification Strategy that names how each requirement will be verified before it can be accepted.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/workflows/qualification-strategy.md
tags: [okf, workflow, qualification, v-model]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T20:47:00+01:00 }
---

# Purpose

Create a Qualification Strategy Document before treating requirements as verified or accepted.

# Applies To

G2 (testability), G5 (planned qualification), G6 (executed qualification), and any new `req_id`.

# Required Behaviour

1. Add or update `.okf/qualification/QS-###-*.md` with `type: Qualification Strategy`, `qs_id`, `qualifies`, and `methods`.
2. List every `req_id` that will be verified. `okf.v_model: required` fails closed if any Requirement is missing from all `qualifies` lists.
3. Choose one method per requirement: `test`, `analysis`, `inspection`, or `demonstration`. Default is `test` with a paired AT/ST/IT/CT.
4. Keep method text on the strategy. Do not invent a second `qualification.method` field on Requirement YAML.
5. Record procedure, expected result, and evidence on the paired Test Case. Point the strategy table at those IDs.
6. Mark a requirement verified only when the paired test `result` is `passed` or a human waiver names that req_id.
7. Mark a requirement accepted only after a human disposes G6. Do not set `verification_status: accepted` on the Qualification Strategy.

# Prohibited Behaviour

- Accepting a requirement that is not listed in any `qualifies` list.
- Letting agents or CI set G6 `disposition` to passed.
- Promoting unpromoted candidate IDs into `qualifies`.

# Related Material

- `.okf/qualification/QS-001-example.md`
- `docs/okf-v-model-gates.md`
