---
name: okf-traceability-auditor
description: Audit V-model requirement-to-test traceability and produce a fail-closed gap list. Use before G5 review, release, or when okf-validate reports layered ID errors.
---

# OKF Traceability Auditor

## Commands

```bash
scripts/okf-traceability
scripts/okf-traceability --format json --check
scripts/okf-traceability --query lineage --id SYS-001
scripts/okf-traceability --query coverage
scripts/okf-traceability --query orphans
scripts/okf-traceability --query stale_paths
scripts/okf-traceability --query explain_attention
scripts/okf-validate --strict
```

## Checklist

- Every `req_id` / `test_id` is unique and matches its layer.
- `verified_by` and `verifies` are bidirectional.
- `derived_from` is acyclic and every CMP reaches an STK.
- No orphan requirements or tests.
- Layer pairing is STK↔AT, SYS↔ST, SUB↔IT, CMP↔CT.
- Every `req_id` appears in a Qualification Strategy `qualifies` list with a method.
- Every SYS, SUB, and CMP appears in a System Model `realizes` list. STK is never realized.
- `external_ids.correlation_id` is unique when present.
- Generated edges have unique `edge:<source>:<target>:<type>` ids and `provenance.class` `explicit` unless later extracted.
- CMP `implemented_in` paths exist in the repository.

## Output

Lead with fail-closed errors from `--check`. Then summarize the matrix (`gap_class`) and recommended OKF patches. Do not mark gates passed.

When acceptance criteria or procedures are in doubt, also run `.okf/workflows/adversarial-requirements-quality.md` and ingest the two unverified finding artefacts.
