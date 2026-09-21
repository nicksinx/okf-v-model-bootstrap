---
type: Reference
title: Controlled requirements language
description: Tidied language and boilerplate brief mapped to this repo. Unverified; not accepted requirements.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: false
resource: .okf/references/controlled-requirements-language.md
tags: [okf, reference, language, boilerplate, unverified]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:external-brief-ingest, at: 2026-09-19T21:34:00+01:00 }
sources:
  - id: lang-brief
    resource: /Users/dv/Projects/testrunner/requirements-language-and-boilerplates.md
    title: Controlled Requirements Language and Boilerplates (external draft)
---

# Status

Unverified Reference. Statements stay in `# Requirement`. Optional `normative_strength` and `requirement_kind` may be added later; they are not required fields in v1.

# Take forward here

- Binding text uses `shall`. `should` / `may` / `will` are not acceptance obligations.
- STK boilerplate: `The <stakeholder> shall be able to <capability>`.
- SYS/SUB/CMP boilerplate: `The <system|subsystem|component> shall <function>`.
- Advisory lint for missing `shall`, ambiguity words, and STK solution bias (`scripts/okf-req-lint`).
- Qualification and tests stay on QS and Test Case concepts.

# Do not implement from this brief

Versioned boilerplate renderer that overwrites approved statements, free-text migration NLP, test-skeleton generation as evidence, `requirements templates` CLI as a second authoring store.
