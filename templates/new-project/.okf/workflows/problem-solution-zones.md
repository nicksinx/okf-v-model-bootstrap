---
type: Workflow
title: Problem and Solution Zones
description: Keep requirements engineering in the problem zone and realize qualified SYS/SUB/CMP with System Models in the solution zone.
status: stable
lifecycle_stage: planning
owner: project
source_of_truth: true
resource: .okf/workflows/problem-solution-zones.md
tags: [okf, workflow, zones, system-model, v-model]
applies_to: [cursor, claude, codex, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-12-18
generated: { by: process:concept-authoring, at: 2026-09-19T21:00:00+01:00 }
---

# Purpose

Cross from qualified requirements to system modelling without mixing problem statements and design.

# Zone map

| Zone | Artefacts | Gates |
|---|---|---|
| Problem | Requirement, Qualification Strategy, customer-profile References, paired tests | G0–G3 |
| Solution | System Model, Feature, solution Architecture | G4–G7 |

Inference is the default. Set `engineering_zone: problem` or `solution` only to override. Decisions inherit from `related` or set the field explicitly.

# Required Behaviour

1. Finish qualification rows (QS + paired tests) before treating a SYS/SUB/CMP as ready to model.
2. Add `.okf/models/SM-###-*.md` with `type: System Model`, `sm_id`, `model_kind` (`architecture`, `data`, `behavior`, `interface`), and `realizes`.
3. List only SYS, SUB, and CMP IDs in `realizes`. Never list STK.
4. Keep mermaid or other views in the model body or `views` paths. Architecture models must assess internal, interface, human, and safeguard functionality. Do not invent a second requirement schema.
5. Do not write `implemented_in` or run `okf-dispatch` builder work from problem-zone concepts alone.
6. Assess G4 when every SYS/SUB/CMP that will be built is realized. Only a human disposes G4.
7. Do not set `verification_status: accepted` on a System Model.

# Prohibited Behaviour

- Writing solution structure into STK statements.
- Accepting a requirement because a model exists.
- Auto-passing G4 from mermaid or CI.
- Promoting unpromoted programme candidate IDs into `realizes`.

# Related Material

- `.okf/decisions/0006-problem-solution-zones.md`
- `.okf/models/SM-001-v-model-architecture.md`
- `.okf/models/SM-002-okf-data-model.md`
- `.okf/gates/G4-solution.md`
- `docs/okf-v-model-gates.md`
