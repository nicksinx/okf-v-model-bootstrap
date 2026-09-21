---
type: Reference
title: OKF and V-model refresher
description: Operator help for where requirements live, ID naming, References vs truth, and how OKF encodes the V-model. Review when the profile changes.
status: stable
lifecycle_stage: operate
owner: project
source_of_truth: true
resource: docs/okf-v-model-refresher.md
tags: [okf, v-model, refresher, operator-guide, naming]
applies_to: [cursor, claude, codex, xcode-claude, perplexity, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-20T07:49:00+01:00 }
related:
  - docs/okf-v-model-gates.md
  - docs/okf-ways-of-working-brief.md
  - .okf/project.md
  - .okf/architecture/v-model-traceability-graph.md
  - .okf/language/boilerplates.md
---

# OKF and V-model refresher

Read this if you are new to this way of working, or if you have not used it recently. It is a map, not a second requirements store.

Worked examples below come from the **graph-engineering knowledge-mapping** dogfood repo (`ai-reqs---graph-engineering-knowledge-mapping-layer`). New scaffolds keep the same **folders and ID rules**. Your live IDs are in `.okf/requirements/index.md`; do not assume SYS-003 or SCIP exists unless those files are in *this* tree.

Gate and layer rules in depth: `docs/okf-v-model-gates.md`. Five-service day-to-day ops: `docs/okf-ways-of-working-brief.md`.

## What OKF is, and what the V-model is

**OKF** (Open Knowledge Format) is the project's curated Markdown graph. Durable facts live as concepts under `.okf/` with YAML frontmatter. Agents and humans read the same files. Chat is not the record.

The **V-model** is the requirements-engineering shape this profile encodes *inside* OKF:

- Need and stakeholder outcomes on the left (problem).
- Design allocation and code on the right (solution).
- Tests on the matching layer, verifying back up the V.

OKF is the **container**. The V-model is the **typed contents** (IDs, edges, gates, qualification, models). You do not keep a parallel requirements tool as graph of record.

```text
Need (SON)     →  STK  →  SYS  →  SUB  →  CMP  →  code (implemented_in)
                    ↑       ↑       ↑       ↑
                   AT      ST      IT      CT
```

Qualification (`QS-###`) says *how* each requirement will be shown true. System Models (`SM-###`) say *where* SYS/SUB/CMP sit in the solution. Gates (`G0`–`G7`) are human checkpoints. Generated indexes, HTML snapshots, and SCIP envelopes are **projections or caches**, not a second graph.

## Where to look (start here)

| You want | Open |
|---|---|
| What this project is for | `.okf/project.md` (Statement of Need, `need_id`) |
| Navigation | `.okf/index.md`, then that folder's `index.md` |
| **Requirements** | `.okf/requirements/` — every `type: Requirement` |
| Paired tests | `.okf/tests/` — `AT`/`ST`/`IT`/`CT` |
| How we will qualify them | `.okf/qualification/` |
| Solution allocation | `.okf/models/` |
| Constraints (not req IDs) | `.okf/constraints/` |
| Change history | `.okf/changes/change-log.md` and `CR-###` files |
| Gates | `.okf/gates/G0-charter.md` … `G7-learn.md` |
| Decisions | `.okf/decisions/` |
| Research and intake drafts | `.okf/references/` |
| How to author `shall` | `.okf/language/boilerplates.md` |
| Paused work | `.okf/handoffs/` |
| Code that implements a CMP | `implemented_in` paths on the CMP file (for example `scripts/okf-scip-index`) |

The **filename is a slug**. The **ID is frontmatter** (`req_id`, `test_id`, …). In the dogfood repo, SYS-002 lives in `.okf/requirements/bootstrap-operational-readiness.md`.

List current requirements:

```bash
ls .okf/requirements
/usr/bin/python3 scripts/okf-traceability --check
```

## Naming conventions

IDs are `PREFIX-###` (three digits). Do not invent extra requirement layers.

| Prefix | What it is | Typical folder | Notes |
|---|---|---|---|
| `SON-###` | Statement of Need identity | `.okf/project.md` `need_id` | Not a Requirement file. Not `NEED-###`. |
| `STK-###` | Stakeholder requirement | `.okf/requirements/` | `stems_from: [SON-###]`. **Must not** use `derived_from`. |
| `SYS-###` | System requirement | `.okf/requirements/` | `derived_from` a STK (or another SYS if you decompose). |
| `SUB-###` | Subsystem requirement | `.okf/requirements/` | `derived_from` SYS. |
| `CMP-###` | Component requirement | `.okf/requirements/` | `derived_from` SUB. Must list `implemented_in` paths that exist. |
| `AT-###` | Acceptance test | `.okf/tests/` | `verifies` STK. |
| `ST-###` | System test | `.okf/tests/` | `verifies` SYS. |
| `IT-###` | Integration test | `.okf/tests/` | `verifies` SUB. |
| `CT-###` | Component test | `.okf/tests/` | `verifies` CMP. |
| `QS-###` | Qualification Strategy | `.okf/qualification/` | Every `req_id` must appear in `qualifies`. |
| `SM-###` | System Model | `.okf/models/` | `realizes` SYS/SUB/CMP **only** (never STK). |
| `CST-###` | Constraint | `.okf/constraints/` | Not a requirement. Do not use `CON-###`. |
| `CR-###` | Change Request | `.okf/changes/` | Only `human:` accepts or rejects. |
| `G0`–`G7` | Project Gate | `.okf/gates/` | Assess vs dispose (see below). |
| `P-01`… | Customer profile slot | inside a Reference array | Evidence for design/marketing, not STK. |

**Do not author** `NEED-###` requirement files, `EDGE-###` concepts, or `CON-###` requirement IDs. Generated traceability edges look like `edge:SYS-001:ST-001:verified_by` in JSON only.

Tracker aliases sit on `external_ids` (`correlation_id`, empty `linear` / `jira` lists). This profile does not live-sync Jira or Linear.

### Requirement wording

- One principal **shall** in `# Requirement`.
- STK: `The <role> shall be able to …`
- SYS/SUB/CMP: `The <system|subsystem|component> shall …`
- `should` / `may` belong in Intent or notes, not as the binding statement.

`scripts/okf-req-lint` is advisory. It does not replace `okf-validate`.

## References (and what they are not)

`.okf/references/` holds **cited or ingested material** that is not yet (or not ever) a requirement: vendor research, customer-profile arrays, programme templates, landscape scans.

| Field | Typical on a draft Reference | Typical on an accepted Requirement |
|---|---|---|
| `type` | `Reference` | `Requirement` |
| `source_of_truth` | `false` | `true` |
| `verification_status` | `unverified` until a human reviews | `accepted` only after human + G6 rules |

A **reviewed** customer-profile array is still not STK. Copy a claim into a Requirement only when a human asks to author that `req_id`. Candidate IDs in a programme Reference stay unpromoted until then.

`related` on a Requirement **points at** files. `sources` plus footnotes are for **externally sourced claims**. Do not treat `related` as traceability; that is `derived_from` / `verified_by` / `stems_from`.

Decisions (`0001-….md`) are chosen policy. Architecture notes describe the graph. Neither replaces a `shall`.

## Relationships: OKF fields that make the V

Frontmatter **is** the graph of record (see `.okf/architecture/v-model-traceability-graph.md`).

| Edge | From → to | Meaning |
|---|---|---|
| `stems_from` | STK → SON | This outcome exists because of the need. |
| `derived_from` | SYS/SUB/CMP → parent req | Decomposition down the left of the V. |
| `verified_by` / `verifies` | Requirement ↔ Test | Pairing; must be bidirectional. |
| `qualifies` | QS → req_id | Planned verification method. |
| `realizes` | SM → SYS/SUB/CMP | Solution allocation. |
| `implemented_in` | CMP → repo paths | Where the component lives. |
| `affects` | CR → IDs | Change impact. |
| `constrains` | CST → `project` and/or req_ids | Limits on design and change. |

**Zones** (decision 0006):

| Zone | Lives here | Gates |
|---|---|---|
| Problem | Need, STK/SYS/SUB/CMP text, QS, tests, customer-profile References | G0–G3 |
| Solution | System Models, features, solution architecture | G4–G7 |

Do not put databases, APIs, or modules in STK unless they are an external constraint with `sources`.

### Trust words people mix up

| Word | Who sets it | Means |
|---|---|---|
| Test `result: passed` | Evidence / tester | The paired test ran (or was waived). The requirement is **verified**, not yet accepted. |
| Requirement `verification_status: accepted` | `human:` only | Human accepted veracity **after** G6 is human-disposed. |
| Gate `assessment_status` | Agents or humans | Readiness opinion (`not_assessed`, `ready`, …). |
| Gate `disposition` | `human:` only | `passed` / `conditional` / `waived`. Green CI does not pass a gate. |
| Envelope `provenance.class: extracted` | SCIP runner | Generated cache. Not accepted OKF. Not gate authority. |

`okf-dispatch` will not start builder work until G5 is passed, conditional, or covered by a non-expired human waiver.

## Worked example (graph-engineering dogfood repo)

**Need.** `SON-001` on `.okf/project.md`: operators need one reusable way to state a need, derive layered requirements, qualify them, model a solution, and see coverage — without agents passing gates.

**Stakeholder → system → subsystem → component (core checker).**

```text
SON-001
  └── STK-001  (.okf/requirements/STK-001-reusable-v-model.md)
        └── SYS-001  (OKF encodes the V-model)
              └── SUB-001  (validator + dispatch share G5)
                    ├── CMP-001  (traceability checker)
                    └── CMP-002  (dispatch G5 preflight)
```

Tests: AT-001, ST-001, IT-001, CT-001, CT-002. Qualification rows: `.okf/qualification/QS-001-v-model.md`. Allocation: `.okf/models/SM-001-v-model-architecture.md`.

**Same need, different chain (generated code index — Slice B).**

```text
STK-001
  └── SYS-003  (SCIP code-fact envelope)
        └── SUB-002  (local scip-python adapter)
              └── CMP-003  (writes only .okf-runtime/scip/)
```

Tests: ST-003, IT-002, CT-003. The runner `scripts/okf-scip-index` writes a gitignored index plus `index.envelope.json`. That envelope is **extracted**. Curated truth stays in `.okf/requirements/SYS-003-scip-code-fact-envelope.md`.

**Progress view (not a second store).** SYS-005 + `scripts/okf-snapshot` project SON/STK/SYS and SUB/CMP maps to HTML. Colour is never the only status signal.

**What was allowed to stay a Reference.** Customer-profile arrays under `.okf/references/customer-profile-*.md` steer design copy. They were not promoted to STK by default. Landscape research for SCIP stayed in references until a human asked for SYS-003.

## Day-one loop on a new project

1. Write or confirm `## Statement of Need` and `need_id: SON-###` on `.okf/project.md`.
2. Replace example STK/SYS/SUB/CMP and tests; keep pairing (`verified_by` ↔ `verifies`).
3. Put every `req_id` on a Qualification Strategy. Realize every SYS/SUB/CMP on a System Model.
4. Record constraints as `CST-###`. Material edits go through `CR-###`.
5. Run:

```bash
/usr/bin/python3 scripts/okf-req-lint
/usr/bin/python3 scripts/okf-index --write
/usr/bin/python3 scripts/okf-validate --strict
/usr/bin/python3 scripts/okf-traceability --check
```

6. Humans dispose gates. Agents assess only.

Set `okf.v_model: required` in `project.config.yaml` so missing IDs, QS rows, or SM `realizes` fail closed.

## What not to do

- Do not treat chat, Forge runtime JSON (`.okf/forge/`), SCIP cache, or HTML snapshots as graph of record.
- Do not pass, conditionally pass, or waive a gate unless you are recording a `human:` actor who actually did so.
- Do not accept a CR as an agent.
- Do not store secrets in `.okf`.
- Do not promote Reference candidate IDs into Requirement files without a human request.
- Do not add a second requirements schema (extra YAML for methods, EDGE concepts, NEED layer).

## Periodic review (keep this file true)

`stale_after` on this concept is a **review deadline**, not permission to delete or silently rewrite it.

**Review when** any of these change: layer names, folder layout, gate rules, what may be `accepted`, Reference vs Requirement rules, or the example chains in this repo.

**Checklist**

1. Walk `.okf/requirements/index.md` and this file's example IDs. Remove or update examples that no longer exist.
2. Diff this file against `docs/okf-v-model-gates.md` and `.okf/architecture/v-model-traceability-graph.md`.
3. Confirm prohibited IDs (`NEED-###`, `CON-###`, `EDGE-###`) still match current skills.
4. Update `generated.at` and `stale_after` (about ninety days out, or to the next planned profile review).
5. Copy the same file into `templates/new-project/docs/okf-v-model-refresher.md` when the scaffold should teach the same map.
6. Append `.okf/log.md`. Run `scripts/okf-validate --strict`.

## Related material

- `.okf/project.md` — SON-001
- `docs/okf-v-model-gates.md` — layers, gates, commands
- `docs/okf-ways-of-working-brief.md` — services, dispatch, Perplexity
- `.okf/workflows/qualification-strategy.md`
- `.okf/workflows/problem-solution-zones.md`
- `.okf/workflows/change-control.md`
- `.okf/language/boilerplates.md`
- `.okf/architecture/v-model-traceability-graph.md`
