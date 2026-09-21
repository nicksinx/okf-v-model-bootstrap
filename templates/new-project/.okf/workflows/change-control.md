---
type: Workflow
title: Change Control
description: Record material changes in the Change Log, assess constraint and model impact, and reopen affected gates.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/workflows/change-control.md
tags: [okf, workflow, change, constraints, v-model]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T21:46:00+01:00 }
---

# Purpose

Keep the Statement of Need stable and make every material change reviewable.

# Required Behaviour

1. Open `.okf/project.md` Statement of Need and `.okf/changes/change-log.md`.
2. If the change is material (need, STK/SYS/SUB/CMP, QS, System Model, Constraint, gate evidence, or public marketing claim), add `.okf/changes/CR-###-*.md` with `type: Change Request`, `change_id`, `affects`, and impact notes.
3. `affects` must list every touched `req_id`, `sm_id`, `qs_id`, `constraint_id`, and `gate_id`.
4. Walk constraints in `.okf/constraints/`. If a CST `constrains` the project or a listed req_id, name it on the CR.
5. Do not silently edit a parent requirement. Raise the CR and wait for human disposition.
6. Mark affected gates for reassessment (`assessment_status`). Do not pass gates.
7. Append a row to `.okf/changes/change-log.md`.
8. Run `scripts/okf-traceability --check` and `scripts/okf-validate --strict`.

# Prohibited Behaviour

- Accepting a CR as an agent (`disposition` accepted/rejected requires `disposition_by: human:…`).
- Treating a customer-profile array update as accepted STK or published marketing without a CR when copy is already in use.
- Using `verification_status: accepted` on the Change Log.

# Related Material

- `.okf/project.md`
- `.okf/changes/change-log.md`
- `.okf/constraints/`
- `.okf/decisions/0005-v-model-project-gates.md`
