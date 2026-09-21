---
type: Reference
title: Customer Profile Array (Perplexity)
description: Placeholder for the Perplexity-generated cited array of likely customer profiles. Replace after the prompt is run.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: false
resource: .okf/references/customer-profile-perplexity.md
tags: [okf, customer-profile, perplexity, stakeholder, unverified]
applies_to: [cursor, claude, codex, perplexity, local-agent]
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

Pending generation. Run `.okf/prompts/perplexity-customer-profile.md` in Perplexity MODE A, then replace this file with a **cited array** of profiles (P-01…).

Until replaced, this path is a reserved slot, not accepted market evidence.

# Market and buyer context

TBD after Perplexity run.

# Profile array

| id | category | role | buying_or_use_trigger | design_implication | marketing_line | citation |
|---|---|---|---|---|---|---|
| P-01 | TBD | TBD | TBD | TBD | TBD | TBD |

# Cross-profile conflicts

TBD.

# Outcomes that become stakeholder requirements

TBD.

# Competing or adjacent practices

TBD.

# Risks of using this research unreviewed

Unverified web claims must not become accepted STK wording or published marketing.

# Cursor ingest notes

After ingest, add this file to each new STK `related` list. Compare the array with the ChatGPT artefact. Do not set `source_of_truth: true` without integrator review.
