# V-Model Requirements and Project Gates

New or returning? Start with **[docs/okf-v-model-refresher.md](okf-v-model-refresher.md)** (folders, IDs, References vs requirements, OKF as the V-model container). This page is the compact profile spec.

This project adds a reusable V-model profile on top of OKF v0.2.

## Layers

| Requirement | Test |
|---|---|
| `STK-###` stakeholder | `AT-###` acceptance |
| `SYS-###` system | `ST-###` system |
| `SUB-###` subsystem | `IT-###` integration |
| `CMP-###` component | `CT-###` component |

Requirements declare `derived_from`, `verified_by`, owner, lifecycle, assumptions, dependencies, risks, and related evidence. Component requirements also declare `implemented_in`. Tests declare `verifies`, procedure, expected result, evidence, and `result`.

A **Qualification Strategy** (`.okf/qualification/QS-###`) lists every `req_id` in `qualifies` and a method (`test`, `analysis`, `inspection`, `demonstration`). Methods live on the strategy, not on Requirement YAML. A requirement is verified when its paired test `result` is `passed` (or a human waiver names it). It is accepted only after a human disposes G6. The strategy itself must not use `verification_status: accepted`.

Work in two **zones**. The problem zone holds requirements, qualification, experience, and tests (G0–G3). The solution zone holds System Models, features, and solution architecture (G4–G7). A **System Model** (`.okf/models/SM-###`) has `model_kind` `architecture`, `data`, `behavior`, or `interface` and `realizes` SYS/SUB/CMP IDs only. Models do not accept requirements. Mermaid does not pass G4.

## Gates

G0 Charter through G7 Learn live under `.okf/gates/`. Agents and Forge may set `assessment_status`. Only `human:` actors may set `disposition` to `passed`, `conditional`, or `waived`.

`okf-dispatch` will not start builder work until G5 is passed, conditional, or covered by a non-expired human waiver (`--waiver-gate-id`).

## Commands

```bash
scripts/okf-traceability
scripts/okf-traceability --format json --check
scripts/okf-traceability --query coverage
scripts/okf-traceability --query lineage --id SYS-001
scripts/okf-traceability --query orphans
scripts/okf-traceability --query stale_paths
scripts/okf-snapshot --output /tmp/okf-v-model-snapshot.html
scripts/okf-visualize --profile v-model --format json
scripts/okf-validate --strict
scripts/okf-req-lint
```

Set `okf.v_model: required` in `project.config.yaml` to demand IDs on every Requirement and Test Case, G0–G7 concepts, Qualification Strategy coverage of every `req_id`, and System Model realization of every SYS/SUB/CMP.

## Trackers

Share one `external_ids.correlation_id`. Linear and Jira keys are aliases. v1 does not sync issues.

## Customer profiles (stakeholder intake)

The encompassing **Statement of Need** lives in `.okf/project.md` (not `NEED-###`). Constraints are `CST-###` under `.okf/constraints/`. Material changes go through `.okf/changes/change-log.md` and `CR-###` (`.okf/workflows/change-control.md`).

Before drafting new `STK-###` requirements or marketing copy, run one prompt in each tool and ingest **one artefact each**. Each artefact must contain an **array of likely profiles** (P-01…):

| Tool | Prompt | Artefact |
|---|---|---|
| ChatGPT | `.okf/prompts/chatgpt-customer-profile.md` | `.okf/references/customer-profile-chatgpt.md` |
| Perplexity | `.okf/prompts/perplexity-customer-profile.md` | `.okf/references/customer-profile-perplexity.md` |

Cursor must open both artefacts when identifying stakeholder outcomes. Workflow: `.okf/workflows/customer-profile-stakeholder-intake.md`.

Programme shape for this repo and later copies: `.okf/references/chatgpt-requirements-engineering-programme.md` (unverified template + field map). Do not promote its candidate IDs without a human request.

## Adversarial quality (G2)

Before a human disposes G2, run three ChatGPT and three Perplexity attacks:

| Tool | Prompts | Artefact |
|---|---|---|
| ChatGPT | `.okf/prompts/chatgpt-adversarial-requirements-quality.md` | `.okf/references/adversarial-review-chatgpt.md` |
| Perplexity | `.okf/prompts/perplexity-adversarial-requirements-quality.md` | `.okf/references/adversarial-review-perplexity.md` |

Workflow: `.okf/workflows/adversarial-requirements-quality.md`. Findings stay unverified until a human patches the target requirement or test.

## Language and problem-domain intake

Author `# Requirement` from `.okf/language/boilerplates.md`. `scripts/okf-req-lint` reports missing `shall`, STK solution bias, and ambiguous words; it does not fail `okf-validate`. Stakeholder category coverage lives on `.okf/workflows/customer-profile-stakeholder-intake.md`. Constraint prompts: `.okf/references/constraint-coverage.md` (unverified taxonomy; no `CON-###` IDs).

## Skills

- `okf-gate-steward`
- `okf-traceability-auditor`
- `okf-attention-graph`
- `okf-requirements-auditor` (layered checks)
