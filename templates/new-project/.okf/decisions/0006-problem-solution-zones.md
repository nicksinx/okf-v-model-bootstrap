---
type: Decision
title: Problem and Solution Zones
description: Requirements engineering stays in the problem zone; System Models realize SYS/SUB/CMP in the solution zone before G4.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/decisions/0006-problem-solution-zones.md
tags: [okf, decision, v-model, zones, system-model]
applies_to: [cursor, claude, codex, local-agent, mcp]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T21:00:00+01:00 }
engineering_zone: solution
---

# Decision

Operate each OKF project in two zones. The **problem zone** holds stakeholder outcomes, layered requirements, qualification, experience evidence, and paired tests. The **solution zone** holds System Models (architecture, data, behavior, interface), features, and solution architecture. SYS, SUB, and CMP requirements that will be built must appear on at least one System Model `realizes` list before a human disposes G4. STK requirements stay problem-only and must not be realized. Models do not accept requirements. `okf-dispatch` builder work still waits for G5.

# Context

Qualification names how a requirement will be verified. It does not allocate subsystems, data, or interfaces.

# Options Considered

1. Tag existing Architecture and Decision concepts with a zone field only.
2. Add an OKF-native `System Model` type (`SM-###`) with `model_kind` and `realizes`, plus inferred zones.
3. Treat external SysML or PlantUML files as the authority.

# Rationale

Option 2 matches Qualification Strategy: a process artefact, fail-closed IDs, portable unknown fields.

# Consequences

- When `okf.v_model` is required, every SYS/SUB/CMP must be realized by a System Model.
- Optional `engineering_zone` overrides inference.
- Presence of mermaid does not pass G4.

# Reversal Conditions

Revisit if a later OKF spec standardizes system-model types incompatibly.

# Related Concepts

- `.okf/workflows/problem-solution-zones.md`
- `.okf/decisions/0005-v-model-project-gates.md`
- `docs/okf-v-model-gates.md`
