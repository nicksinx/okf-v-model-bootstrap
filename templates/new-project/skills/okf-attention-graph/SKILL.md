---
name: okf-attention-graph
description: Walk the typed OKF V-model graph to find where humans or agents should focus, including corresponding code paths. Use when diagnosing coverage gaps, failed tests, or unmapped components.
---

# OKF Attention Graph

## Commands

```bash
scripts/okf-traceability --format json
scripts/okf-traceability --query explain_attention
scripts/okf-traceability --query stale_paths
scripts/okf-visualize --profile v-model --format html --output /tmp/okf-v-model.html
scripts/okf-snapshot --output /tmp/okf-v-model-snapshot.html
```

## Walk

1. Read `attention[]` in rank order.
2. Open the requirement or test concept named in the item.
3. Follow `verified_by` / `verifies`, then `qualifies` and `realizes` for SYS/SUB/CMP.
4. For component gaps, open each `implemented_in` path.
5. Update test `result` and `evidence` after investigation.
6. Do not treat Markdown-only visualize edges or `.okf/forge/` JSON as coverage.

Follow `.okf/workflows/attention-graph-engineering.md`.
