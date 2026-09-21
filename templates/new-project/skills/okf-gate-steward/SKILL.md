---
name: okf-gate-steward
description: Assess Project Gates G0–G7 without passing them. Use when an agent checks V-model gate readiness, writes assessment_status, or explains why G5 blocks dispatch.
---

# OKF Gate Steward

Forge and agents **assess**. Only an accountable human/integrator **passes**, **conditionally passes**, or **waives** a gate.

## Assess

1. Read `.okf/gates/G0-charter.md` through `G7-learn.md`.
2. Run `scripts/okf-traceability --format json`.
3. Compare the active gate to `.okf/workflows/v-model-gate-lifecycle.md`.
4. Set `assessment_status` to `ready` or `blocked` and `assessed_by` to the current actor.
5. Leave `disposition` unchanged unless the user is a human integrator who explicitly instructed a disposition.

## Dispose (human only)

If the user is recording a human decision:

- `disposition_by` must be `human:<id>`
- `disposition_at` is required
- `waived` also requires `waiver_reason` and `waiver_expires`

Never write `verification_status: accepted` on a Project Gate.

## Dispatch

`scripts/okf-dispatch init-pipeline` and `enqueue --role builder` fail until G5 is passed, conditional, or covered by a non-expired human waiver. Do not invent `--waiver-gate-id` for an open gate.
