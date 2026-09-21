---
type: Decision
title: Composable OKF plus SCIP-first code index
description: Slice B uses a composable architecture. OKF remains the sole graph of record. SCIP is the first code-index boundary behind a read-only adapter.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/decisions/0008-composable-scip-first.md
tags: [okf, decision, slice-b, scip]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T23:56:00+01:00 }
verified:
  - { by: human:project-owner, at: 2026-09-19T23:56:00+01:00, result: accepted composable SCIP-first }
related:
  - .okf/decisions/0003-curated-okf-integration-boundary.md
  - .okf/decisions/0007-understand-anything-slice-c-boundary.md
  - .okf/references/cursor-slice-b-github-review.md
  - .okf/references/slice-b-operating-notes.md
---

# Decision

Adopt a **composable** Slice B architecture. `.okf` remains the sole editable graph of record. Generated code indexes are disposable caches behind a project-owned adapter. **SCIP** is the first qualification candidate for language-agnostic symbol identity. No production SCIP (or indexer) npm dependency is added to the repository; the indexer may live under gitignored `.okf-runtime/scip-tools`.

Stable symbol identity is the preferred traceability policy over silent rename heuristics. Potential impact must stay distinct from confirmed impact.

# Context

Comparative review of Perplexity and ChatGPT GitHub landscapes recommended this direction. The project owner accepted it on 2026-09-19. Foundation-led adoption of Reqvire, StrictDoc, or Sphinx-Needs would create a second requirements model.

# Options Considered

1. Foundation-led (Reqvire or another requirements platform as SoT).
2. Composable OKF + SCIP-first adapters (selected).
3. Minimal one-language parser only, with no protocol.

# Rationale

Option 1 violates decision 0003. Option 2 closes the largest Slice B gap (revision-scoped symbols) without replacing OKF. Option 3 is the first increment of Option 2 once a language is chosen, not a competing end state.

# Consequences

- Indexes and query engines must not write curated `.okf`.
- Trustfall, Graft, in-toto, and SARIF stay queued per `.okf/references/slice-b-operating-notes.md`.
- StrictDoc, Sphinx-Needs, Reqvire, Glean, Kythe, Joern, and Understand Anything stay reference-only.
- First spike language is Python; fixture is this repository; cache is `.okf-runtime/scip/`.
- Dirty trees are refused for spikes/CI; interactive dirty indexes must set `dirty: true`.
- SYS-006 / SYS-007 remain deferred.
- Slice B SYS-003 / SUB-002 / CMP-003 are the minimum SCIP runner chain after QSP-B1. Production npm is still not a repository dependency.

# Reversal Conditions

A later human decision accepts a different foundation **and** proves a lossless read-only mapping that preserves OKF types, edge ids, and provenance.

# Related Concepts

- `.okf/architecture/requirement-code-bindings.md`
- `.okf/references/requirement-code-bindings.md`
