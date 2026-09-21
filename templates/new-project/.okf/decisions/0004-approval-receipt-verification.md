---
type: Decision
title: Approval Receipt Verification
description: Accepted Decisions that claim Forge approval require lineage plus forge-verify-receipt when cryptographic approval is claimed.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/decisions/0004-approval-receipt-verification.md
tags: [okf, decision, forge, approval, receipts]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: accepted
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T19:30:00+01:00 }
---

# Decision

Do not set `verification_status: accepted` on a Decision that claims Forge approval unless integrator review is complete and approval-receipt fields are present. Cryptographic authenticity is checked with `forge-verify-receipt` (or the equivalent Forge tool), not by `scripts/okf-validate` alone.

# Context

Cursor promotion rules and `scripts/okf_dispatch_schema.py` already require `forge_approval_receipt_id` and related scope fields when an accepted Decision claims Forge approval. This concept was missing from the launched bundle.

# Options Considered

1. Treat Python OKF validation as cryptographic proof of approval.
2. Require receipt **presence and scope** in OKF validation, and require `forge-verify-receipt` before human acceptance.
3. Allow agents to mark Forge Decisions accepted without receipts.

# Rationale

Option 2 matches Option C (OKF substrate, Forge lifecycle engine) and keeps fail-closed promotion without pretending `okf-validate` verifies ed25519 signatures.

# Consequences

- Decisions that claim Forge approval after promotion must include lineage and receipt identifiers.
- `scripts/okf-validate` fails closed on missing receipt fields; operators still run `forge-verify-receipt` before acceptance.
- Project Gate dispositions remain a separate human act (decision 0005).

# Reversal Conditions

Revisit if OKF gains a standardized signed-receipt ABI that the validator can verify locally.

# Related Concepts

- `.okf/decisions/0002-okf-forge-integration.md`
- `.okf/decisions/0005-v-model-project-gates.md`
- `scripts/okf_dispatch_schema.py`
