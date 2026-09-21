---
type: Reference
title: Requirements Engineering Programme Template
description: Tidied ChatGPT programme brief aligned to this repo's agreed V-model, gates, and OKF field names. Unverified template for later projects; not accepted requirements.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: false
resource: .okf/references/chatgpt-requirements-engineering-programme.md
tags: [okf, reference, chatgpt, v-model, programme, template, unverified]
applies_to: [cursor, claude, codex, perplexity, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:chatgpt-programme-ingest, at: 2026-09-19T20:35:00+01:00 }
sources:
  - id: chatgpt-brief
    resource: /Users/dv/Projects/testrunner/requirements-engineering-graph-program.md
    title: ChatGPT Requirements Engineering and Traceability Programme (external draft)
  - id: project-brief
    resource: .okf/project.md
    title: Agreed project purpose and scope
  - id: decision-0005
    resource: .okf/decisions/0005-v-model-project-gates.md
    title: V-model project gates
---

# Status

This is an **unverified Reference**. It is a reusable programme template after alignment with agreed repo contracts. It is **not** a source of accepted STK/SYS requirements and must not overwrite customer-profile artefacts.

Cursor and future projects should copy the structure below, then write real requirements as OKF concepts using the field map.

# Agreed contracts (do not contradict)

These already apply in this repository. The template restates them; it does not replace them.

- Requirement type stays `Requirement`. Test type stays `Test Case`. Gates are `Project Gate`.
- Layers and pairing: `STK`↔`AT`, `SYS`↔`ST`, `SUB`↔`IT`, `CMP`↔`CT`.
- Statement of need lives in `.okf/project.md` and G0. There is **no** `NEED-###` requirement layer.
- Frontmatter uses `req_id`, `requirement_layer`, `derived_from`, `verified_by`, `test_id`, `test_layer`, `verifies`, `implemented_in`, `external_ids`.
- OKF `status` is `draft` | `stable` | `deprecated`. Trust uses `verification_status`. Tests use `result`. Gates use `assessment_status` plus human `disposition`.
- Agents and Forge may **assess**. Only `human:` may set gate `disposition` to passed, conditional, or waived.
- `okf-dispatch` builder work waits for G5 passed, conditional, or an unexpired human waiver.
- Jira and Linear keys are aliases of `external_ids.correlation_id`. No live sync in v1.
- Customer-profile intake is required for new STK work: ChatGPT and Perplexity each produce one artefact (see `.okf/workflows/customer-profile-stakeholder-intake.md`).
- Visual graphs (`okf-visualize`, `okf-traceability`) are projections. Authoritative artefacts stay in `.okf/`.
- Dogfood and validate in this repo first. Do not treat `nicksinx/bootstrap` as in-scope until a later, separate approval.
- Inferred graph edges are proposals until review. Agents do not approve their own baselines.

# Field map

Use the OKF column when authoring or ingesting. Do not introduce the ChatGPT names as a second schema.

| ChatGPT brief name | OKF / this repo | Notes |
|---|---|---|
| `id` | `req_id` or `test_id` or `gate_id` | Prefix rules unchanged |
| `level` | `requirement_layer` or `test_layer` | `stakeholder` / `system` / `subsystem` / `component` or matching test layer |
| `statement` | body `# Requirement` | Keep human-readable prose |
| `qualification.verified_by` | `verified_by` | On the requirement |
| `qualification.method` | `methods` on `Qualification Strategy` | `.okf/qualification/QS-###`; not a Requirement YAML field |
| system / architecture / data model | `System Model` (`sm_id`, `model_kind`, `realizes`) | `.okf/models/SM-###`; SYS/SUB/CMP only; solution zone |
| `external_refs` | `external_ids` | `correlation_id`, `linear`, `jira` |
| `approver` | `disposition_by` on gates; `owner` on concepts | Must be `human:` to pass/waive a gate |
| `VALIDATED_BY` | `verified_by` from STK to AT | Same bidirectional pair; do not add a second edge type yet |
| `IMPLEMENTED_BY` | `implemented_in` | Repo-relative paths on CMP |
| `NEED-###` | `.okf/project.md` + G0 | Not a requirement ID |
| Graph status "Approved/Implemented/Accepted" | computed from gate `disposition`, test `result`, and `verification_status` | Do not extend OKF `status` enum |
| Change request object | `Change Request` `CR-###` + `.okf/changes/change-log.md` | Process is in v1; do not also create SYS-003 unless asked |
| Edge provenance `explicit/extracted/inferred` | generated JSON `provenance.class` (default `explicit`) | Authored on frontmatter fields; inferred is never auto-promoted (SYS-004 field map) |
| `NEED-###` / `SCN-###` / `SHR-###` | `.okf/project.md`, G3 evidence, `STK-###` | Do not add those ID prefixes |
| `CON-###` | `Constraint` `CST-###` | `.okf/constraints/`; not a requirement ID |
| boilerplates / `shall` | `# Requirement` + `.okf/language/boilerplates.md` | Advisory lint via `scripts/okf-req-lint` |

# Programme shape (three slices)

Ordered slices for this product and for later copies of the template:

1. **Slice A — Requirements engineering.** Recursive decompose-and-review from STK to CMP. Test intent is written with the requirement. Fail closed on orphans, cycles, layer mismatch, and non-human gate pass.
2. **Slice B — Graph engineering.** Typed edges from intent to tests and `implemented_in` code paths. Attention ranking for gaps. Inferred links stay unreviewed.
3. **Slice C — Human knowledge graph.** Read-only matrix and graph views over the same validated data. Not a second editor and not a v1 web app.

```text
Authoritative OKF concepts
  -> okf-validate + okf-traceability
  -> typed graph / attention list
  -> human matrix or visualize HTML
```

## Slice A (aligned)

Hierarchy: STK → SYS → SUB → CMP. Tests: AT / ST / IT / CT. Lower-level difficulty raises a review; it must not silently edit the parent.

Gates G0–G7 match `.okf/gates/` and `docs/okf-v-model-gates.md` (Charter, Evidence, Requirements, Experience, Solution, Delivery Ready, Release Ready, Learn).

**Already in this repo:** profile fields, validator, `scripts/okf-traceability`, G5 dispatch preflight, dogfood IDs STK-001 through CMP-002, fixtures under `tests/okf_traceability/`.

**Template authoring checklist (every new requirement):**

- `req_id`, layer, `derived_from` (empty only on STK), `verified_by`
- `acceptance_criteria`, owner, assumptions, dependencies, risks, `related`
- CMP: `implemented_in`
- STK: both customer-profile artefact paths in `related`
- Paired test with `verifies` pointing back
- After draft, run `.okf/workflows/adversarial-requirements-quality.md` before G2

## Slice B (aligned, partial)

Canonical questions the graph must answer: why this code exists; which tests verify a requirement; what is unverified; what is orphaned.

**Already in this repo:** `derived_from`, `verified_by`/`verifies`, `implemented_in`, `gate_covers`, generated edge ids, default `provenance.class: explicit`, `attention[]`, lineage/coverage/orphan/stale_paths/explain_attention queries, `okf-visualize --profile v-model`.

**Not in v1 (do not implement from this Reference alone):** AST/LSP indexers, revision-qualified symbol IDs, a separate property-graph store, `AFFECTS`/`BLOCKS` edge types.

## Slice C (deferred projection)

Humans need outcome, coverage, gate, and attention views. **v1** is `scripts/okf-traceability` plus visualize HTML/JSON. A dedicated query API, seven interactive views, and UI e2e/perf suites are **out of v1** and must not be copied in as accepted features.

# Operating rules (agents)

- Inspect existing OKF, schemas, and scripts before adding a parallel model.
- Complete and validate Slice A contracts before depending on Slice B/C extras.
- Prefer deterministic validation output. Do not claim byte-identity unless a test asserts it.
- Never store secrets in OKF, fixtures, or graph exports.
- Customer profiles and this programme brief stay unverified until human review.

# Work packages for later copies of this template

| Package | Intent | This repo (2026-09-19) |
|---|---|---|
| WP0 Assessment | Map architecture, fixtures, green baseline | **Done** — do not re-open as empty-repo discovery |
| WP1 Slice A model | IDs, layers, gates, validator | **Done** for the agreed field set |
| WP2 Slice A workflow | Authoring, matrix, G5 preflight | **Done** for dispatch + traceability CLI |
| WP3 Slice B graph core | Typed edges + queries | **Elementary done** — generated ids, provenance default, lineage/coverage/orphan CLI |
| WP4 Slice B code links | Stale path / symbol mapping | **File-level done**; AST/LSP still deferred |
| WP5 Slice C review UI | Visual product | **Lite done** — CLI queries + visualize HTML tables; no UA workbench |
| WP6 Hardening | Adversarial + demo project | In progress via fixture tests |
| WP7 Bootstrap upstream | `nicksinx/bootstrap` | **Not started**; this repo's `templates/new-project/` may receive copies |

# Candidate IDs (not created, not promoted)

Do not add these files unless a human asks to promote a specific ID. They name real gaps only.

| Candidate | Layer | Gap | Notes |
|---|---|---|---|
| STK-002 | stakeholder | A reviewer can see coverage, blockers, and gate status without opening every concept | Slice C lite; satisfied in part by `okf-traceability`; do not require a web UI |
| SYS-003 | system | A material requirement or test change identifies affected descendants and marks related gates for reassessment | Process now uses Change Log + CR-###; do not also create SYS-003 unless asked |
| SYS-004 | system | Requirement–test–code edges record provenance (`explicit` / `extracted` / `inferred`) and stay unreviewed until human review | Generated JSON default `explicit`; not a Requirement file |
| SUB-002 | subsystem | `implemented_in` paths that are missing, renamed, or outside the repo are reported | File existence checked; no AST |
| CMP-003 | component | Traceability JSON for the same bundle revision is deterministic | Asserted in `tests/okf_traceability` |

**Explicitly not candidates:** `NEED-###`; replacing OKF `status` with a 15-value graph enum; Jira-as-inventory vs Linear-as-delivery as accepted policy.

# Already allocated IDs (do not duplicate)

- STK-001 / AT-001 — reusable V-model
- SYS-001 / ST-001 — OKF encoding
- SYS-002 / ST-002 — bootstrap operational readiness
- SUB-001 / IT-001 — validator and G5 dispatch
- CMP-001 / CT-001 — fail-closed checker
- CMP-002 / CT-002 — dispatch preflight

# Non-goals (v1)

- Editing `nicksinx/bootstrap` or Project-1
- Live tracker sync
- Automatic gate or requirement approval
- Universal multi-language code analysis
- Using this Reference or ChatGPT chat as curated truth

# Cursor ingest notes

When copying this template into a new OKF project:

1. Keep it under `.okf/references/` with `verification_status: unverified` until reviewed.
2. Author STK/SYS from `.okf/project.md` and the two customer-profile artefacts, not from this file's candidate table.
3. Reuse existing IDs if this product repo is the target.
4. Run `scripts/okf-validate --strict` after any promotion.
