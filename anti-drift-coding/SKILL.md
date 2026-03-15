---
name: anti-drift-coding
description: Lean workflow for personal vibe coding that prevents drift without forcing heavyweight ceremony on every task. Use when a user wants disciplined implementation, source-backed decisions when external behavior matters, focused review of related code before edits, modular planning for larger changes, clean refactors instead of patch stacking, and compact verification or restart notes with minimal token burn.
---

# Anti Drift Coding

## Overview

Use this skill to keep implementation work grounded in the real codebase while spending the fewest tokens that still keep the change honest. Start with the lightest mode that fits the task and escalate only when the scope or risk grows.

## Mode Selection

- `Quick`: small bug fix or bounded feature, usually one or two files, no schema change, no new dependency, no architecture movement.
- `Standard`: several related files, one subsystem, moderate risk, or some external behavior that should be verified.
- `Deep`: cross-module work, refactor or rebuild, schema or contract change, unclear ownership, or an already drifting codebase.

Default to `Quick`. Escalate instead of front-loading the heaviest process.

## Operating Rules

- Restate the requested outcome in one compact block before coding.
- Read the touched code first. Expand outward only until the change boundary is understood.
- Check authoritative sources only when exact external behavior, version differences, or recent changes matter, or when the user explicitly asks for research.
- Keep outputs terse. Use short bullets, compact tables, and narrow file inventories instead of long prose.
- Add diagrams only for `Deep` work or when the flow is confusing enough that a sketch will prevent drift.
- Prefer a coherent refactor over accumulating compatibility shims or patch-on-patch branching.
- After coding, do a brief drift check against the original goal and call out any remaining risk.
- Leave a restart summary only when the work is unfinished, the context is large, or the user wants a handoff.

## Default Deliverables

- `Quick`: goal, touched files, implementation note, verification note
- `Standard`: mini requirement packet, compact related-file inventory, implementation note, focused tests
- `Deep`: requirement packet, broader inventory, module plan or diagram, drift review, workflow tests, restart summary

Load [references/workflow.md](references/workflow.md) for per-mode checklists, escalation rules, and token-saving heuristics.
Load [references/templates.md](references/templates.md) when you need compact scaffolds for `Quick`, `Standard`, or `Deep` outputs.
