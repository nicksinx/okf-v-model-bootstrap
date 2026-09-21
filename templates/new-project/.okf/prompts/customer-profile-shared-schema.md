---
type: Reference
title: Customer Profile Shared Output Schema
description: Shared Markdown shape for ChatGPT and Perplexity customer-profile arrays. Roles are not prescribed.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/prompts/customer-profile-shared-schema.md
tags: [okf, prompt, customer-profile, schema]
applies_to: [cursor, perplexity, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T23:15:00+01:00 }
---

# Purpose

Both customer-profile prompts must emit the **same body structure** so Cursor can compare arrays without remapping headings. **Do not prescribe role titles.** Infer roles from the brief (ChatGPT) or cited research (Perplexity). Category is a free string (for example sponsor, operator, authority). Do not treat the intake workflow table as a closed role list.

# Shared table

```markdown
| id | category | role | buying_or_use_trigger | design_implication | marketing_line | basis |
|---|---|---|---|---|---|---|
| P-01 | … | … | … | … | … | brief / inference / [^source-1] |
```

`id` is `P-01` … `P-10`. `role` is discovered, not chosen from a prompt list. `basis` is `brief`, `inference`, or a footnote id. Perplexity must also put the same footnote in `sources[]`.

# Shared headings (in this order)

1. `# Market and buyer context` — ChatGPT states that no market research was run if that is true. Perplexity cites sources.
2. `# Profile array` — table, then `## P-01 <discovered role>` for each row.
3. `# Cross-profile conflicts`
4. `# Anti-personas and out of scope`
5. `# Outcomes that become stakeholder requirements`
6. `# Competing or adjacent practices`
7. `# Risks and sensitivities`
8. `# Assumptions`
9. `# Cursor ingest notes`

# Shared fields under each `## P-nn`

- Interest and success measure
- Jobs to be done (trigger, outcome, current workaround)
- Candidate outcomes as `The <role> shall be able to …` (hints, not STK)
- Constraints they care about
- Design implication (problem zone unless the brief names an external constraint)
- Marketing copy (value, proof, phrase to avoid)
- Representation risk if this group is missing

# Shared rules

- 6–10 profiles. Do not blend into one persona.
- Do not invent citations, quotes, or statistics.
- Do not write screens, APIs, or accepted requirements.
- Keep `source_of_truth: false` on the generated artefact until a human reviews it.
