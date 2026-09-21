---
type: Workflow
title: Adversarial Requirements Quality Review
description: Run ChatGPT and Perplexity adversarial prompts against OKF requirements to harden acceptance criteria, tests, and traceability.
status: stable
lifecycle_stage: test
owner: project
source_of_truth: true
resource: .okf/workflows/adversarial-requirements-quality.md
tags: [okf, workflow, adversarial, quality, v-model]
applies_to: [cursor, perplexity, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T20:40:00+01:00 }
---

# Purpose

Qualify requirements before G2/G5 by attacking them. Each tool produces **one** findings artefact from **three** prompts.

| Producer | Prompts | Artefact |
|----------|---------|----------|
| ChatGPT | `.okf/prompts/chatgpt-adversarial-requirements-quality.md` | `.okf/references/adversarial-review-chatgpt.md` |
| Perplexity MODE A | `.okf/prompts/perplexity-adversarial-requirements-quality.md` | `.okf/references/adversarial-review-perplexity.md` |

# When to run

- After a new STK/SYS (or any layered requirement) is drafted
- Before asking a human to dispose G2
- When rewriting acceptance criteria or test procedures
- After ingesting an external programme or customer-profile brief

# Required Behaviour

1. Attach current `.okf/requirements/` and paired tests. Do not attach only the programme Reference.
2. Run all three ChatGPT attacks, then all three Perplexity attacks.
3. Cursor replaces the two artefact files. Keep both unverified.
4. For each accepted finding, patch the target `req_id` or `test_id` (sharper AC, procedure, `verified_by` / `verifies`).
5. Re-run `scripts/okf-traceability --check` and `scripts/okf-validate --strict`.
6. Record the review in `.okf/log.md`. Do not change gate `disposition`.

# Prohibited Behaviour

- Do not treat findings as accepted requirements.
- Do not invent IDs or silently drop `verified_by`.
- Do not mark tests `result: passed` because an adversarial prompt ran.
- Do not adopt cited IEEE or other standards unless a Decision says so.

# Related Material

- `.okf/gates/G2-requirements.md`
- `skills/okf-requirements-auditor/SKILL.md`
- `skills/okf-traceability-auditor/SKILL.md`
