---
type: Workflow
title: Controlled Requirements Language
description: Author requirements from boilerplates and run advisory language lint before G2.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/workflows/controlled-requirements-language.md
tags: [okf, workflow, language, boilerplate, v-model]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T21:34:00+01:00 }
---

# Purpose

Keep requirement statements identifiable, level-appropriate, and testable without a second YAML statement schema.

# Required Behaviour

1. Pick a pattern from `.okf/language/boilerplates.md` that matches `requirement_layer`.
2. Write one binding `shall` in `# Requirement`.
3. Link parents, acceptance criteria, QS method, and a paired test.
4. For SYS/SUB/CMP, scan `.okf/references/constraint-coverage.md` and record applicable constraints as risks, assumptions, or linked requirements.
5. Run `scripts/okf-req-lint`. Findings are advisory unless a human treats one as a G2 blocker.
6. Run adversarial quality prompts before asking a human to dispose G2.

# Prohibited Behaviour

- Using `should` or `may` as the only modal on a requirement that will be accepted.
- Encoding priority in the modal verb.
- Overwriting a reviewed `# Requirement` by re-rendering a template.
- Treating lint output as legal, safety, or acceptance evidence.
