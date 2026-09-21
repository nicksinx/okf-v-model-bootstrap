---
type: Workflow
title: Authority and projection review framework
description: Recheck whether humans can distinguish authoritative, generated, inferred, and stale knowledge as delivery continues. Defers STK-004.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/workflows/authority-review-framework.md
tags: [okf, workflow, slice-a, STK-004]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T23:56:00+01:00 }
---

# Purpose

STK-004 is **not authored** yet. Revisit it when projections, bindings, or indexes make the distinction easier to confirm.

# When to run

- After `okf-snapshot` or visualize changes how status is shown.
- After the first reviewed row in `.okf/references/requirement-code-bindings.md`.
- After QSP-B1 or any generated cache is used in a handoff.
- Before G2 disposition if a human still cannot tell authored vs generated vs inferred vs stale.

# Checklist

1. Open a snapshot and a raw requirement. Can a reviewer see `source_of_truth`, `verification_status`, `provenance.class`, and `gap_class` as **text** (not colour only)?

Check 1 requires **all four** fields as words on the snapshot **and** on the requirement file. A raw requirement already has `source_of_truth` and `verification_status`. `okf-snapshot` and visualize v-model tables print `source_of_truth`, `verification_status`, `gap_class`, and hop `provenance.class` as labelled text (not colour only). Re-run this checklist if those columns are removed.
2. Are inferred or extracted bindings labelled, and not on the requirement `shall`?
3. Are stale `implemented_in` paths still fail-closed?
4. Does any UI or index imply gate pass or requirement acceptance?

If three or more checks fail in the same increment, author STK-004 + a paired test. If they pass, leave STK-004 unpromoted and record the date in `.okf/log.md`.

Last run: 2026-09-20 — snapshot/visualize print source_of_truth, verification_status, provenance.class, and gap_class as text. Checks 1–4 pass. STK-004 remains unpromoted (no three-check failure).
