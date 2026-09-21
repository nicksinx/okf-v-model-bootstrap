---
type: Reference
title: Requirement boilerplates
description: Versioned wording patterns for STK/SYS/SUB/CMP. Advisory authoring aid.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/language/boilerplates.md
tags: [okf, language, boilerplate, v-model]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T21:34:00+01:00 }
---

# Binding vs non-binding

Use `shall` for a requirement that will be qualified and accepted. Use `should` / `may` / `will` only in Intent or notes. Priority is not encoded in the modal.

# Stakeholder (problem zone)

```text
The <stakeholder role> shall be able to <capability> [while <operational condition>].
```

# System / subsystem / component (solution-facing obligations)

```text
The <system|subsystem|component> shall <function> <object> [when <trigger>] [within <measure>] [while <condition>].
```

```text
The <system> shall not <prohibited behaviour> [while <condition>].
```

# Rules

- One principal `shall` per requirement. Split compound `and`/`or` obligations.
- STK must not name databases, APIs, frameworks, or modules unless they are an externally imposed constraint cited in `sources`.
- Performance needs a comparator, value, and unit in acceptance criteria.
- Rendered text lives in `# Requirement`. Do not store a parallel statement schema.
