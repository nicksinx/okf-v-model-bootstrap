---
type: Workflow
title: Attention Graph Engineering
description: How agents walk typed OKF edges to find coverage gaps and corresponding code.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/workflows/attention-graph-engineering.md
tags: [okf, workflow, graph, attention, v-model]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T19:30:00+01:00 }
---

# Purpose

Give agents a deterministic walk from a project gap to the requirement, test, and code path that need attention.

# Applies To

Reviews, tester packets, incident triage, and G7 learning.

# Required Behaviour

1. Run `scripts/okf-traceability --format json` or `scripts/okf-visualize --profile v-model --format html`. Use `--query explain_attention`, `lineage`, `coverage`, `orphans`, or `stale_paths`. Visualize HTML tables must match those query totals.
2. Read `attention[]` in rank order. Do not invent extra gaps.
3. For each item, open the requirement concept, its `verified_by` tests, and `implemented_in` paths.
4. Record evidence on the test concept (`result`, `evidence`) rather than only in chat.
5. If the gap is a missing edge, add or repair OKF frontmatter; do not start implementation until G5 allows it.

# Walk

```text
attention item → req_id / test_id → concept path → implemented_in → tests → gate
```

# Prohibited Behaviour

- Do not treat Markdown-only visualize edges as coverage.
- Do not treat Forge workspace JSON as the attention source.
- Do not mark gates passed after closing a gap.

# Related Material

- `.okf/architecture/v-model-traceability-graph.md`
- `skills/okf-attention-graph/SKILL.md`
- `skills/okf-traceability-auditor/SKILL.md`
