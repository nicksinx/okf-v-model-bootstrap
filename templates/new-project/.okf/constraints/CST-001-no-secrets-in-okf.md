---
type: Constraint
title: CST-001 No secrets in OKF
description: OKF must not store secrets, credentials, or unnecessary personal data.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/constraints/CST-001-no-secrets-in-okf.md
tags: [okf, constraint, CST-001, security]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T21:46:00+01:00 }
constraint_id: CST-001
constraint_category: security_privacy
source_type: inherited
constrains: [project]
---

# Constraint

The project shall not store secrets, credentials, private keys, access tokens, or unnecessary personal data in `.okf`, fixtures, graph exports, customer-profile arrays, or marketing drafts.

# Rationale

Profile arrays and change records will be copied across agents. Secrets in those artefacts would spread.

# Impact on change

Any CR that adds a data store, telemetry, or profile field must reassess this constraint.
