---
type: Architecture
title: Requirement-to-code binding register
description: Agents and humans share one reviewed binding artefact for explicit requirement-to-symbol links. SCIP indexes remain disposable caches.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/architecture/requirement-code-bindings.md
tags: [okf, architecture, slice-b, bindings]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T23:56:00+01:00 }
related:
  - .okf/decisions/0008-composable-scip-first.md
  - .okf/references/requirement-code-bindings.md
---

# Decision (design, not a production indexer)

Keep **three layers**:

1. **Authored file paths** — CMP `implemented_in` (already fail-closed). Fallback for unsupported languages.
2. **Reviewed binding register** — `.okf/references/requirement-code-bindings.md`. One formatted table plus YAML `bindings` for agents. This is the artefact you review and keep.
3. **Generated SCIP cache** — revision-scoped symbols. Never curated SoT. Never copied into the register without human review.

# Why not only CMP frontmatter

Scattering SCIP symbols across every CMP makes a single review impossible and tempts agents to treat indexer output as accepted. A register is one path, one diff, one `verification_status`.

# Why not only the SCIP index

Agents can query an index, but you asked for a **retained, formatted artefact**. Indexes are rebuilt, dirty, and unreviewed. The register cites a **clean commit** and a stable symbol id when a human accepts the row.

# Agent contract

Agents **read** `bindings[]` (req_id, symbol_id, revision, provenance, review_state). They may **propose** rows in a handoff. They must not set `review_state: reviewed` or write generated summaries as facts. Inferred rows stay `inferred` / `unreviewed`.

# Stable identity

Prefer a durable `symbol_id` (SCIP symbol string plus repo and indexer version). Renames produce a **new row** or an explicit successor field; they must not silently overwrite the old id.
