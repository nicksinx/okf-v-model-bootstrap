---
type: Project
title: OKF V-model Bootstrap Kit
description: Reusable OKF project scaffold with adapters, scripts, shared skills, and five-service LLM ops setup.
status: stable
lifecycle_stage: build
owner: project
source_of_truth: true
resource: .okf/project.md
tags: [okf, software-development, agentic-workflows, shared-skills, perplexity]
applies_to: [cursor, claude, codex, chatgpt, xcode-claude, perplexity, ollama, mcp, local-agent]
sensitivity: internal
verification_status: reviewed
stale_after: 2026-11-16
generated: { by: process:bootstrap-v02-migration, at: 2026-06-24T15:54:09+01:00 }
---

# OKF V-model Bootstrap Kit

## Statement of Need

Operators need a reusable project-creation launcher that ships OKF, Forge dispatch, and V-model slices A/B/C as the default generated scaffold, without importing a dogfood product's accepted requirements or passed gates.

## Purpose

This kit is a project-creation launcher that ships OKF + Forge dispatch plus V-model slices A/B/C as the default generated scaffold.

The kit provides:

- A primary `.okf` bundle for curated project context.
- Thin tool adapters for Codex, Claude Code, Cursor, and Perplexity.
- Helper scripts for validation, handoffs, and context packs.
- Bundled OKF skills for project-local use and Codex installation.
- Four Perplexity-specific project skills for Desktop Pro research and overflow.
- Xcode-connected Claude Agent setup material for Apple-platform dispatch work.
- Template OKF files for future projects.
- A continuous-improvement repository for lessons learned over the life of a project.
- Optional bounded OpenWiki, read-only OKF MCP, and local attested-computation pilots.

## Scope

In scope:

- Human-readable Markdown OKF concepts with local profile frontmatter.
- Agent operating rules for reading, updating, validating, and handing off OKF context.
- Installable Codex skills under `skills/`.
- Local scripts under `scripts/`.
- Perplexity custom-instruction, project-file, and project-skill setup docs.
- Five-service setup order: Cursor, Codex, Claude Code, Xcode, Perplexity.
- Manual Perplexity overflow behavior when a primary runner is blocked.
- Lessons learned, retrospectives, and improvement actions under `.okf/improvements/`.
- Disabled-by-default or opt-in integration pilots that preserve the curated OKF write boundary.

Out of scope:

- Replacing source code, tests, issue trackers, OpenAPI documents, formal contracts, or secrets management.
- Proprietary knowledge platforms.
- Write-capable, remote, or production-hosted OKF MCP services.
- Automated OpenWiki-to-OKF promotion and standardized production attestation.

## Operating Model

OKF is the source of curated context. It references executable or authoritative artifacts rather than replacing them.

Tool adapters remain thin and point agents back to `.okf`.

Durable project knowledge should not live only in chat.

Perplexity Desktop Pro is service 5 for cited deep research into `.okf/references/` and a manual overflow substitute when Cursor, Codex, Claude Code, or Xcode is blocked. It never writes the repository directly; Cursor or Codex ingests Perplexity output and validates.
