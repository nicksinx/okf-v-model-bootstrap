---
type: Architecture
title: V-Model Traceability Graph
description: Typed requirement, test, gate, and code-path graph used for coverage and attention ranking.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/architecture/v-model-traceability-graph.md
tags: [okf, architecture, v-model, graph]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T19:30:00+01:00 }
---

# Context

`scripts/okf-visualize` previously exported only Markdown-link edges. Coverage gaps, test progress, and code loci were invisible to both humans and agents.

# Current Design

OKF frontmatter is the graph of record:

- `derived_from` — requirement decomposition
- `verified_by` / `verifies` — bidirectional requirement–test edges
- `qualifies` / `qualified_by` — Qualification Strategy to requirement coverage
- `realizes` / `realized_by` — System Model to SYS/SUB/CMP requirements
- `implemented_in` — component requirement to repository paths
- `gate_covers` — gates to the requirement/test sets they constrain
- `external_ids.correlation_id` — shared tracker key

`scripts/okf-traceability` emits a matrix, generated typed edges, and an `attention[]` list. Each generated edge has a stable id (`edge:<source>:<target>:<type>`) and `provenance.class` defaulting to `explicit`. Authored frontmatter remains the source of truth; there is no `EDGE-###` concept type.

Elementary queries (text table or JSON): `--query lineage --id REQ-ID`, `--query coverage`, `--query orphans`, `--query stale_paths`, `--query explain_attention`. Coverage prints n/N with scope. Lineage is `derived_from` reachability, not confirmed change impact.

`scripts/okf-visualize --profile v-model` is a projection, not a second store. HTML prints coverage, matrix, attention, orphan, and stale-path tables from the same `queries` object as `okf-traceability --query`. The canvas is optional navigation. Colour is never the only status signal. Understand Anything is reference-only (decision 0007); do not load this overlay into its `KnowledgeGraph`.

# Constraints

- Understand-Anything graphs are optional navigation, not gate authority.
- `.okf/forge/` runtime JSON is not a node source until promoted.
- Orphan requirements, orphan tests, cycles, and layer mismatches fail closed.

# Attention ranking

1. Orphan or one-sided traceability, a req_id missing from every Qualification Strategy, or a SYS/SUB/CMP missing from every System Model
2. Layer mismatch
3. Failed or blocked tests without waiver
4. Component requirements missing `implemented_in`, or `implemented_in` paths that do not exist in the repo
5. Stale concepts on an open chain
6. G5 not human-disposed

# Related Concepts

- `.okf/decisions/0005-v-model-project-gates.md`
- `.okf/decisions/0006-problem-solution-zones.md`
- `.okf/workflows/attention-graph-engineering.md`
- `docs/okf-v-model-gates.md`
- `docs/okf-v-model-refresher.md`
