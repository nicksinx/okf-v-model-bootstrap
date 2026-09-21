---
type: Reference
title: Customer Profile Array (ChatGPT)
description: Placeholder for the ChatGPT-generated array of likely customer profiles. Replace after the prompt is run.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: false
resource: .okf/references/customer-profile-chatgpt.md
tags: [okf, customer-profile, chatgpt, stakeholder, unverified]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T21:46:00+01:00 }
sources:
  - id: project-brief
    resource: .okf/project.md
    title: Project purpose, statement of need, and scope
---

# Status

Pending generation. Run `.okf/prompts/chatgpt-customer-profile.md` in ChatGPT, then replace this file with an **array** of profiles (P-01…).

Until replaced, this path is a reserved slot, not stakeholder or marketing evidence.

# Profile array

| id | category | role | buying_or_use_trigger | design_implication | marketing_line |
|---|---|---|---|---|---|
| P-01 | TBD | TBD | TBD | TBD | TBD |

# Cross-profile conflicts

TBD.

# Anti-personas and out of scope

TBD.

# Outcomes that become stakeholder requirements

TBD.

# Risks and sensitivities

Generated profile arrays can sound like a market study. Do not copy them into `source_of_truth` STK text or public marketing until a human reviews this artefact.

# Assumptions

No ChatGPT output has been ingested yet.

# Cursor ingest notes

After ingest, add this file to each new STK `related` list. Use the array to steer design emphasis and draft marketing lines. Keep `verification_status: unverified` until review.
