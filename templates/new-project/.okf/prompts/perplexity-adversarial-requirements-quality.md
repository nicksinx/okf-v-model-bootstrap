---
type: Reference
title: Perplexity Adversarial Requirements Quality Prompts
description: Three cited Perplexity MODE A attacks on project requirements for V&V practice, contradictions, and untestable acceptance.
status: stable
lifecycle_stage: test
owner: project
source_of_truth: true
resource: .okf/prompts/perplexity-adversarial-requirements-quality.md
tags: [okf, prompt, perplexity, adversarial, quality, acceptance, traceability]
applies_to: [perplexity, cursor, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T20:40:00+01:00 }
---

# Purpose

Run **three** adversarial Perplexity MODE A passes against the current OKF requirements and tests. Cursor saves **one** cited findings artefact at `.okf/references/adversarial-review-perplexity.md`.

Perplexity does not write the repository. Follow okf-citation-steward: cite external practice claims; do not invent standards adoption. Keep `verification_status: unverified`.

# Attach

- `.okf/project.md`
- `.okf/requirements/` and paired `.okf/tests/`
- `.okf/decisions/0005-v-model-project-gates.md`
- `docs/okf-v-model-gates.md`

# Shared output contract

```text
### F-PPLX-<n>
- attack: vv-practice | contradiction | untestable-acceptance
- target: REQ-or-TEST-id
- quote: exact phrase from the concept
- defect: why this fails independent qualification
- source: cited practice or "bundle-only"
- rewrite: one sharper acceptance criterion or test procedure
- traceability: verified_by / verifies pair, or "missing"
```

Do not invent `req_id` values. Do not treat IEEE or other standards as project obligations unless `.okf` already says so. Cite them only as comparison.

# Prompt 1 — V&V practice attack

```text
MODE A — RESEARCH

You are a hostile independent V&V reviewer. Compare the attached OKF requirements and tests to published verification-and-validation practice for layered requirements and bidirectional traceability (cite sources).

Do not claim this project must adopt those standards. Use them only to show where the attached acceptance criteria or test procedures would fail an independent qualifier.

For each attached req_id, produce F-PPLX-* findings. attack: vv-practice.
Prefer primary sources. No invented quotations.
```

# Prompt 2 — Contradiction and silent-pass attack

```text
MODE A — RESEARCH

You are looking for contradictions: requirement vs test, requirement vs decision 0005, requirement vs docs/okf-v-model-gates.md, and two requirements that cannot both be true.

Also flag procedures that cannot fail (validate-only happy path, "should exist" with no negative case).

Output only F-PPLX-* findings. attack: contradiction.
Cite a source only when you use an external claim. Otherwise source: bundle-only.
```

# Prompt 3 — Untestable acceptance attack

```text
MODE A — RESEARCH

For each acceptance criterion and paired test, ask: can a stranger run this tomorrow and get an unambiguous pass or fail?

Attack missing actor, missing command, missing fixture, missing expected artefact, missing fail condition, and criteria that restate the title.

Propose one adversarial test step per target (orphan link, layer mismatch, expired G5 waiver, placeholder customer profile, one-sided verifies).

Output only F-PPLX-* findings. attack: untestable-acceptance.
```

# After the three passes

Merge into one Markdown file for `.okf/references/adversarial-review-perplexity.md` with `sources[]` for every external citation. Cursor ingests, validates, and patches concepts only after human review.

# Related

- `.okf/prompts/chatgpt-adversarial-requirements-quality.md`
- `.okf/workflows/adversarial-requirements-quality.md`
- `.okf/workflows/perplexity-research-cycle.md`
