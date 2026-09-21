---
type: Reference
title: Perplexity Customer Profile Prompt
description: Copy-paste Perplexity MODE A prompt that produces a cited customer-profile array in the shared schema without prescribed roles.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/prompts/perplexity-customer-profile.md
tags: [okf, prompt, perplexity, customer-profile, stakeholder]
applies_to: [perplexity, cursor, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T23:15:00+01:00 }
---

# Purpose

Generate **one** cited Perplexity artefact using `.okf/prompts/customer-profile-shared-schema.md`. Cursor saves it as `.okf/references/customer-profile-perplexity.md`. Roles are **discovered** from research, not listed here.

Perplexity does not write the repository. Cursor or Codex ingests the output.

# How to run

1. Use Perplexity Desktop Pro, **MODE A — RESEARCH**, model **Best** or **Sonar 2**.
2. Attach `.okf/project.md`, `.okf/prompts/customer-profile-shared-schema.md`, and this prompt.
3. Paste the message below.
4. Return the Markdown plus citations to Cursor. Replace `.okf/references/customer-profile-perplexity.md`.
5. Run `scripts/okf-validate`. Quote YAML `title` values that contain colons.

# First message

```text
MODE A — RESEARCH

Produce a single cited artefact that contains an ARRAY of likely customer and
stakeholder profiles for OKF project
ai-reqs---graph-engineering-knowledge-mapping-layer.

Read the attached .okf/project.md and
.okf/prompts/customer-profile-shared-schema.md.
Research comparable buyers, operators, affected parties, and authorities for
requirements engineering, V-model / V&V, ALM traceability, and AI-assisted
engineering-knowledge tools.

Do not output one blended persona. Produce 6–10 distinct profiles.
Do not use a prescribed role list. Infer each role and a free-text category
from cited research. Do not copy example job titles from this prompt.

Cite factual claims. Label inference. Follow okf-citation-steward:
- Every external claim needs a source.
- Do not invent quotes, vendors, or numbers.
- No secrets or personal data.

Output exactly one Markdown file. No preamble. Cursor will save it to:
.okf/references/customer-profile-perplexity.md

Follow the shared schema headings, table columns (including basis), and
per-profile fields exactly. For this producer, basis is a footnote id
such as [^source-1]. Add one sources[] entry per cited work. Quote titles
that contain colons.

Frontmatter:

---
type: Reference
title: Customer Profile Array (Perplexity)
description: Cited array of likely customer and stakeholder profiles for design and marketing.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: false
resource: .okf/references/customer-profile-perplexity.md
tags: [okf, customer-profile, perplexity, stakeholder]
applies_to: [cursor, claude, codex, perplexity, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: YYYY-MM-DD
generated: { by: process:perplexity-customer-profile, at: ISO-8601 }
sources:
  - id: source-1
    resource: https://example.com/replace
    title: "Replace with a real cited source"
---

Cursor ingest notes: name 2–4 discovered profiles to steer STK first.
Do not write solution architecture from a profile.
```

# Related

- `.okf/prompts/customer-profile-shared-schema.md`
- `.okf/prompts/chatgpt-customer-profile.md`
- `.okf/references/customer-profile-perplexity.md`
- `.okf/workflows/perplexity-research-cycle.md`
- `.okf/workflows/customer-profile-stakeholder-intake.md`
