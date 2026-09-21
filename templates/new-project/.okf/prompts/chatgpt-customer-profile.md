---
type: Reference
title: ChatGPT Customer Profile Prompt
description: Copy-paste ChatGPT prompt that produces a customer-profile array in the shared schema without prescribed roles.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/prompts/chatgpt-customer-profile.md
tags: [okf, prompt, chatgpt, customer-profile, stakeholder]
applies_to: [cursor, perplexity, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T23:15:00+01:00 }
---

# Purpose

Generate **one** ChatGPT artefact that contains an **array of likely profiles** using `.okf/prompts/customer-profile-shared-schema.md`. Cursor saves it as `.okf/references/customer-profile-chatgpt.md`. Roles are **discovered**, not listed here.

ChatGPT does not write the repository. Cursor or Codex ingests the output.

# How to run

1. Open ChatGPT (GPT-5 or the current reasoning model).
2. Attach or paste `.okf/project.md` and `.okf/prompts/customer-profile-shared-schema.md`.
3. Paste the message below.
4. Return the Markdown to Cursor. Replace `.okf/references/customer-profile-chatgpt.md`.
5. Run `scripts/okf-validate`.

# First message

```text
You are producing a single project artefact that contains an ARRAY of likely
customer and stakeholder profiles for an OKF V-model project.

Project name: ai-reqs---graph-engineering-knowledge-mapping-layer
Read the attached .okf/project.md (Statement of Need, scope, constraints) and
.okf/prompts/customer-profile-shared-schema.md. Use only that brief plus general
product-management practice. Do not invent citations, companies, quotes, or
market statistics. If evidence is missing, say so under Assumptions.

Do not collapse everyone into one persona. Produce 6–10 distinct profiles.
Do not use a prescribed role list. Infer each role and a free-text category
from the brief. Do not copy example job titles from this prompt.

Each profile must say how it should change PRODUCT DESIGN and MARKETING COPY.
Design implications stay in the problem zone unless the brief names an
external constraint.

Output exactly one Markdown file. No preamble. Cursor will save it to:
.okf/references/customer-profile-chatgpt.md

Follow the shared schema headings, table columns (including basis), and
per-profile fields exactly. For this producer, basis is brief or inference.

Frontmatter:

---
type: Reference
title: Customer Profile Array (ChatGPT)
description: Array of likely customer and stakeholder profiles for design and marketing.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: false
resource: .okf/references/customer-profile-chatgpt.md
tags: [okf, customer-profile, chatgpt, stakeholder]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: YYYY-MM-DD
generated: { by: process:chatgpt-customer-profile, at: ISO-8601 }
sources:
  - id: project-brief
    resource: .okf/project.md
    title: Project purpose and scope
---

Market and buyer context: state that no web research was run.
Cursor ingest notes: name 2–4 discovered profiles to steer STK first.
Do not write solution architecture from a profile.
```

# Related

- `.okf/prompts/customer-profile-shared-schema.md`
- `.okf/prompts/perplexity-customer-profile.md`
- `.okf/references/customer-profile-chatgpt.md`
- `.okf/workflows/customer-profile-stakeholder-intake.md`
