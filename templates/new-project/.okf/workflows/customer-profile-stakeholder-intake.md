---
type: Workflow
title: Customer Profile Stakeholder Intake
description: Generate ChatGPT and Perplexity artefacts that each contain an array of likely profiles, then use both for STK, design emphasis, and marketing copy.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/workflows/customer-profile-stakeholder-intake.md
tags: [okf, workflow, customer-profile, stakeholder, v-model]
applies_to: [cursor, perplexity, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T19:45:00+01:00 }
---

# Purpose

Produce two complementary artefacts, each containing an **array of likely profiles** in `.okf/prompts/customer-profile-shared-schema.md`. Do not prescribe roles in the prompts. Use the arrays for STK drafting, design emphasis, and marketing copy. They are not accepted requirements.

| Producer | Prompt | Artefact |
|----------|--------|----------|
| ChatGPT | `.okf/prompts/chatgpt-customer-profile.md` | `.okf/references/customer-profile-chatgpt.md` |
| Perplexity MODE A | `.okf/prompts/perplexity-customer-profile.md` | `.okf/references/customer-profile-perplexity.md` |

# Required Behaviour

1. Run each prompt once per intake cycle. Do not merge the two outputs into one file.
2. Cursor or Codex replaces the artefact files. New runs stay `verification_status: unverified` and `source_of_truth: false` until a human reviews them. The 2026-09-19 ChatGPT and Perplexity arrays are human-verified as profile evidence; they are still not STK text.
3. When drafting or revising an `STK-###` requirement, or marketing copy, Cursor must open both artefacts plus `.okf/project.md` Statement of Need.
4. Each STK must list both artefact paths in `related` (and in `sources` when a claim is taken from them).
5. Candidate "shall be able to" lines and marketing lines are **hints**. They become STK or published copy only after a human agrees.
5a. Keep the array (P-01…). Do not collapse profiles into one persona. Record cross-profile conflicts.
6. G1 evidence and G3 experience should cite the artefacts once they contain generated content, not only the placeholders.
7. Run `scripts/okf-validate` after ingest.

# Stakeholder coverage (problem domain)

Before treating G1 as ready, record which categories were considered. Exclusion needs a one-line rationale. Do not invent a stakeholder-register concept type.

Use these categories as a **coverage checklist after** generation, not as role titles to force into the prompt.

| Category | Considered? |
|---|---|
| Sponsors and budget holders | Yes — ChatGPT P-01; Perplexity buyer roles |
| Direct users / operators | Yes — ChatGPT P-02; Perplexity P-03/P-04 |
| Indirect users or beneficiaries | Yes — ChatGPT P-03 |
| Affected non-users | Yes — ChatGPT P-04/P-09; Perplexity P-05/P-10 |
| Operators and service managers | Yes — ChatGPT P-05; Perplexity P-08 |
| Maintenance and support | Yes — ChatGPT P-06 |
| Safety, security, or privacy authorities | Yes — ChatGPT P-07; Perplexity P-10 |
| Data subjects / information governors | Yes — ChatGPT P-08 |
| Regulators or standards bodies | Yes — ChatGPT P-09; Perplexity P-06 |
| Delivery and technical advisors (feasibility only) | Yes — ChatGPT P-10; Perplexity P-09 |

Preferred questions stay in the problem zone: what outcome, who is affected, under what conditions, what would be acceptable. Screens, APIs, and components belong in solution modelling unless they are an external constraint.

# How Cursor uses the artefacts

```text
project.md Statement of Need
        + ChatGPT profile array + Perplexity profile array
        → candidate outcomes, design emphasis, marketing lines
        → human-selected STK-###
        → paired AT-###
```

Prefer ChatGPT for operator/job synthesis from the project brief. Prefer Perplexity for cited market and adjacent-practice context. If the two conflict, record the conflict in the STK and do not silently pick one.

# Prohibited Behaviour

- Do not treat either artefact as accepted requirements.
- Do not let Perplexity or ChatGPT write `.okf/` directly.
- Do not promote unverified market claims into `source_of_truth: true` STK text.

After profiles exist, use `.okf/references/chatgpt-requirements-engineering-programme.md` only as an unverified programme template (field map + slice order). Do not copy its candidate ID table into `.okf/requirements/` unless a human promotes a specific ID.

# Related Material

- `.okf/gates/G1-evidence.md`
- `.okf/gates/G3-experience.md`
- `skills/okf-concept-writer/SKILL.md`
- `docs/okf-v-model-gates.md`
