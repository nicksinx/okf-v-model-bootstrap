---
type: Reference
title: ChatGPT Adversarial Requirements Quality Prompts
description: Three ChatGPT attacks on project requirements for ambiguity, broken traceability, and weak acceptance or test plans.
status: stable
lifecycle_stage: test
owner: project
source_of_truth: true
resource: .okf/prompts/chatgpt-adversarial-requirements-quality.md
tags: [okf, prompt, chatgpt, adversarial, quality, acceptance, traceability]
applies_to: [cursor, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T20:40:00+01:00 }
---

# Purpose

Run **three** adversarial ChatGPT passes against the current OKF requirements and tests. Cursor saves **one** findings artefact at `.okf/references/adversarial-review-chatgpt.md`.

ChatGPT does not write the repository. Findings stay `verification_status: unverified` until a human accepts a patch.

# Attach

- `.okf/project.md`
- `.okf/requirements/` (all `STK`/`SYS`/`SUB`/`CMP` files)
- Matching tests under `.okf/tests/`
- `.okf/references/chatgpt-requirements-engineering-programme.md` (field map only)
- `scripts/okf-traceability` output if available

Do not attach secrets. Use only repo-relative IDs (`req_id`, `test_id`).

# Shared output contract

Each pass appends findings to the same artefact. Every finding must use:

```text
### F-CHATGPT-<n>
- attack: ambiguity | traceability | acceptance-or-test
- target: REQ-or-TEST-id
- quote: exact phrase from the concept
- defect: what a hostile reader or tester could misinterpret
- rewrite: one sharper acceptance criterion or test procedure
- traceability: required verified_by / verifies pair, or "missing"
```

Rules: do not invent `req_id` values that are not in the bundle. Do not pass gates. Do not treat candidate IDs in the programme Reference as existing requirements.

# Prompt 1 — Ambiguity attack

```text
You are a hostile requirements qualifier. Your job is to break the requirements, not to be helpful.

Read every Requirement concept I attached. For each req_id, attack the Intent, Requirement, and Acceptance Criteria.

Flag words such as robust, clear, quickly, reusable, appropriate, as needed, support, enable, easy, complete, and any unstated actor or environment.

For each defect, show how two competent implementers could build different things and both claim pass.

Output only the findings using the F-CHATGPT-* contract. attack: ambiguity.
If a requirement is already testable, say so in one line and skip a fake finding.
```

# Prompt 2 — Traceability attack

```text
You are a hostile traceability auditor. Assume every missing or one-sided link is a defect.

Using only the attached concepts:
- Every STK must have AT, SYS/ST, SUB/IT, CMP/CT.
- derived_from must reach an STK for every SYS/SUB/CMP.
- verified_by and verifies must name each other.
- CMP must have implemented_in paths that a tester could open.

Attack: orphan requirements, orphan tests, layer mismatches, circular derivation, tests whose procedure cannot fail, and acceptance criteria with no verified_by test.

Output only F-CHATGPT-* findings. attack: traceability.
Do not create new IDs. If the bundle is complete, list each pair you checked and mark it intact.
```

# Prompt 3 — Acceptance and test-plan attack

```text
You are a hostile independent tester writing the first failed test for each requirement.

For each req_id and its verified_by test_id:
- Rewrite acceptance criteria as observable pass/fail statements (who, what, command or artefact, expected result).
- Rewrite the test procedure as numbered steps a stranger could run.
- Name one negative or adversarial case the current procedure would miss (orphan, mismatch, expired waiver, placeholder text, or silent pass).
- If expected_result cannot fail, that is a defect.

Output only F-CHATGPT-* findings. attack: acceptance-or-test.
Do not mark tests result: passed. Do not approve G2.
```

# After the three passes

Ask ChatGPT to merge the three outputs into one Markdown file with frontmatter for `.okf/references/adversarial-review-chatgpt.md` (`type: Reference`, `verification_status: unverified`, `source_of_truth: false`). Cursor replaces that file, runs `scripts/okf-validate`, and files OKF patches only for human-accepted findings.

# Related

- `.okf/prompts/perplexity-adversarial-requirements-quality.md`
- `.okf/workflows/adversarial-requirements-quality.md`
