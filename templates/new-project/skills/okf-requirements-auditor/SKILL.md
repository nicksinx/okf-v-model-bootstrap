---
name: okf-requirements-auditor
description: Audit Open Knowledge Format requirements and feature concepts for implementation readiness. Use when an agent needs to review .okf/requirements or .okf/features for clarity, acceptance criteria, dependencies, risks, verification status, traceability, contradictions, or missing test expectations.
---

# OKF Requirements Auditor

Use this skill before implementation planning, release review, or requirements cleanup.

## Audit Checklist

For each relevant requirement or feature, check:

- Binding `shall` in `# Requirement`, using `.okf/language/boilerplates.md`.
- Clear intent or user value.
- Specific requirement or behaviour.
- Testable acceptance criteria.
- Explicit dependencies.
- Known risks and mitigations.
- Verification plan or evidence.
- Citations for external claims.
- Links to related decisions, architecture, tests, and handoffs.
- Status, lifecycle stage, sensitivity, and verification status.
- V-model fields when present: `req_id`, `requirement_layer`, `derived_from`, `verified_by`.
- Layer pairing (STK↔AT, SYS↔ST, SUB↔IT, CMP↔CT) and a chain from each CMP to an STK.
- No orphan requirements or one-sided `verified_by` / `verifies` edges.
- Each `req_id` is listed on a Qualification Strategy with a method; do not treat the requirement as accepted until the strategy row is executed and G6 is human-disposed.
- Each SYS, SUB, and CMP is realized by a System Model before G4; do not write solution structure into STK statements.
- CMP `implemented_in` paths exist.
- Each STK lists `.okf/references/customer-profile-chatgpt.md` and `.okf/references/customer-profile-perplexity.md` in `related` (or explains a waiver). Treat those References as `Needs verification` until reviewed.

Run `scripts/okf-traceability --check`, `scripts/okf-traceability --query stale_paths`, and `scripts/okf-req-lint` before calling a layered requirement Ready.

Before G2, run `.okf/workflows/adversarial-requirements-quality.md`. Treat ChatGPT and Perplexity finding artefacts as `Needs verification` until a human accepts rewrites of acceptance criteria or test procedures.

## Readiness Labels

Use these labels in the audit result:

- `Ready`: clear, traceable, and testable.
- `Needs clarification`: missing detail blocks implementation.
- `Needs verification`: plausible but unsupported by review, citation, or tests.
- `Conflicts`: contradicts another active concept.
- `Unsafe`: deprecated, stale, unsupported, or sensitive in a way that blocks use.

## Output

Lead with blocking issues. Include file paths and the exact sections that need work.

When possible, propose a short OKF patch plan rather than rewriting requirements wholesale.

Do not silently promote draft or unverified requirements to accepted status.
