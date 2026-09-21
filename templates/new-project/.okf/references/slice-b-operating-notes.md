---
type: Reference
title: Slice B and Slice C operating notes
description: Pins for Python SCIP-first overlay, dirty-tree policy, and held tools.
status: draft
lifecycle_stage: planning
owner: project
source_of_truth: false
resource: .okf/references/slice-b-operating-notes.md
tags: [okf, reference, slice-b]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: unverified
stale_after: 2026-12-18
generated: { by: process:bootstrap-launch, at: 2026-09-20T10:00:00+01:00 }
---

# Slice B lite (default in this bootstrap)

Python SCIP on this tree is optional until `scripts/okf-scip-index` is run. Three layers: `implemented_in` → reviewed register → gitignored `.okf-runtime/scip/`. `code_bindings` / `suspects` stay potential until a human confirms impact.

Held: Trustfall, Graft, in-toto, SARIF, AST/LSP, production npm SCIP.
