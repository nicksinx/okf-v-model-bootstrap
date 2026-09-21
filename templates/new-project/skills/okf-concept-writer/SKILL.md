---
name: okf-concept-writer
description: Create or update Open Knowledge Format concept documents for software and agentic projects. Use when an agent needs to add requirements, features, architecture notes, decisions, workflows, risks, tests, qualification strategies, system models, releases, handoffs, references, agent rules, or tool adapters inside an .okf bundle.
---

# OKF Concept Writer

Use this skill when durable project knowledge should be added to or updated in `.okf`, including lessons learned and continuous-improvement concepts.

## Frontmatter

Every concept document should include:

```yaml
---
type: Requirement
title: Human-readable title
description: One-sentence summary.
status: draft
generated: { by: process:concept-authoring, at: 2026-08-16T10:00:00Z }
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/requirements/example.md
tags: [okf]
applies_to: [codex, local-agent]
sensitivity: internal
verification_status: unverified
---
```

Use `status: draft`, `stable`, or `deprecated`. Use `generated.by` and `verified[].by` actors that follow the OKF convention. Add `stale_after` when a concept has a known review horizon. Preserve unknown frontmatter fields when editing existing concepts.

Do not put concept metadata on `index.md` or `log.md`. Only the bundle-root index may carry `okf_version: "0.2"`; logs use date headings and no frontmatter.

## Section Templates

For V-model requirements, also set:

```yaml
req_id: STK-001
requirement_layer: stakeholder
derived_from: []
verified_by: [AT-001]
external_ids: { correlation_id: "proj:STK-001", linear: [], jira: [] }
```

CMP requirements must include `implemented_in` paths that exist in the repository. Use `SYS`/`SUB`/`CMP` IDs for lower layers and non-empty `derived_from`. Do not author `EDGE-###` records; generated edge ids live only in `okf-traceability` JSON.

When drafting `STK-###` requirements or marketing copy, read `.okf/project.md` Statement of Need and both customer-profile **arrays** first:

- `.okf/references/customer-profile-chatgpt.md` (from `.okf/prompts/chatgpt-customer-profile.md`)
- `.okf/references/customer-profile-perplexity.md` (from `.okf/prompts/perplexity-customer-profile.md`)

List both paths in `related`. Copy claims into `sources` only when used. Do not treat profile text as STK. After human review, arrays may be `verification_status: reviewed` while `source_of_truth: false`. Follow `.okf/prompts/customer-profile-shared-schema.md` and `.okf/workflows/customer-profile-stakeholder-intake.md`. Proposed IDs stay in `docs/reviews/slice-a-profile-requirements-plan.md` until a human asks to author files.

Write `# Requirement` from `.okf/language/boilerplates.md`. STK uses `The <role> shall be able to …`. SYS/SUB/CMP use `The <element> shall …`. Run `scripts/okf-req-lint`. Follow `.okf/workflows/controlled-requirements-language.md`. Scan `.okf/references/constraint-coverage.md` for SYS/SUB/CMP.

For requirements, include:

- `# Intent`
- `# Requirement`
- `# Acceptance Criteria`
- `# Dependencies`
- `# Risks`
- `# Verification`
- `sources` frontmatter entries and keyed Markdown footnotes for externally sourced claims

For V-model tests, set `test_id`, `test_layer`, `verifies`, `procedure`, `expected_result`, `evidence`, and `result`. After drafting or changing acceptance criteria, run the adversarial quality prompts (`.okf/workflows/adversarial-requirements-quality.md`) before treating the criteria as G2-ready.

For Project Gates, set `gate_id`, `assessment_status`, and `disposition`. Only a `human:` actor may set `disposition` to passed, conditional, or waived.

For Qualification Strategies, write `.okf/qualification/QS-###-*.md` with `qs_id`, `qualifies`, and `methods` (`test`, `analysis`, `inspection`, `demonstration`). Every `req_id` that will be verified must appear in `qualifies`. Do not set `verification_status: accepted` on the strategy. Follow `.okf/workflows/qualification-strategy.md`.

For System Models, write `.okf/models/SM-###-*.md` with `sm_id`, `model_kind` (`architecture`, `data`, `behavior`, `interface`), and `realizes` (SYS/SUB/CMP only). Keep requirements in the problem zone; models stay in the solution zone. Do not set `verification_status: accepted` on the model. Follow `.okf/workflows/problem-solution-zones.md`.

For Constraints, write `.okf/constraints/CST-###-*.md` with `constraint_id`, `constraint_category`, and `constrains` (`project` and/or req_ids). Do not use `CON-###` as a requirement ID.

For change control, keep `.okf/changes/change-log.md` and add `Change Request` files (`change_id: CR-###`, `affects`). Only `human:` may accept or reject a CR. Follow `.okf/workflows/change-control.md`. The Project concept must include `statement_of_need` or `## Statement of Need`, and when `okf.v_model` is required a `need_id` (`SON-###`). STK requirements use `stems_from: [SON-###]` and must not use `derived_from`. Do not author `NEED-###` requirement files.

For features, include:

- `# User Value`
- `# Scope`
- `# Out of Scope`
- `# Behaviour`
- `# UX Notes`
- `# Data / API Impact`
- `# Test Expectations`
- `# Related Concepts`

For decisions, include:

- `# Decision`
- `# Context`
- `# Options Considered`
- `# Rationale`
- `# Consequences`
- `# Reversal Conditions`
- `# Related Concepts`

For handoffs, include:

- `# Current State`
- `# Completed Work`
- `# Decisions Made`
- `# Files Changed`
- `# Known Issues`
- `# Next Recommended Actions`
- `# Validation Needed`
- `# Context Pack`

For improvements, lessons learned, and retrospectives, include:

- `# Observation`
- `# Context`
- `# Impact`
- `# Recommendation`
- `# Action Items`
- `# Related Concepts`
- `# Review Cadence`

## Writing Rules

Keep concepts human-readable. Link to source files, tests, APIs, issues, and external references instead of copying large authoritative artifacts into OKF.

Omit `verified` for uncertain material. Add a verification event only when the named actor actually checked the concept. The Project Bootstrap `verification_status` field may remain as a local workflow extension, but it does not replace the v0.2 trust tier derived from `verified`.

Store continuous-improvement concepts under `.okf/improvements/` and promote accepted improvements into templates, scripts, skills, adapters, or agent rules.

Never store secrets in OKF.
